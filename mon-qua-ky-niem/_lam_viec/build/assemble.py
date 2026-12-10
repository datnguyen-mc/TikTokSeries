#!/usr/bin/env python3
"""Dựng phim "Món Quà Kỷ Niệm" từ các clip tải về từ Flow.

  python3 build/assemble.py <thư mục chứa clip .mp4> [--scenes 3-9] [--name ban-nhap]

- Nhận clip theo tên file có "MQ_Sxx-Cyy" (tên Flow đặt khi tải zip: <tiêu đề>_<mã>.mp4).
- Chuẩn hoá mọi clip về 1280x720, 24 hình/giây, âm thanh 48 kHz, cân âm lượng về -16 LUFS.
- Chèn thẻ chữ theo kịch bản, cảnh 15 mở bằng 5 clip của cảnh 1.
- Clip thiếu thì bỏ qua và ghi vào báo cáo, không dừng.
Kết quả: phim/full/mon-qua-ky-niem_<name>.mp4 và phim/full/mon-qua-ky-niem_<name>_baocao.txt
"""
import argparse, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1280, 720, 24
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
for f in ('/System/Library/Fonts/Supplemental/Arial.ttf', '/Library/Fonts/Arial.ttf'):
    if not os.path.exists(FONT) and os.path.exists(f):
        FONT = f
VENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
        '-r', str(FPS), '-video_track_timescale', '12288']
AENC = ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
TARGET_LUFS, PEAK_CEIL = -16.0, -1.5

CARD_BEFORE_SCENE = {4: 'Còn 6 ngày', 6: 'Còn 5 ngày', 8: 'Còn 4 ngày', 10: 'Còn 3 ngày',
                     12: 'Còn 1 ngày', 13: 'Đêm tiệc', 17: 'Một năm sau'}
CARD_AFTER_SCENE = {1: '7 ngày trước'}
END_CARD = 'Người bị phản bội mất một người.\nKẻ phản bội mất cả một mái nhà.'
OVERLAY = {'S03-C04': '2 đồng hồ nam – khách hàng: Trần Khánh Vy',
           'S05-C03': 'Huy: Anh ta không nghi gì đâu. Nhớ em.'}
# clip Flow quên đặt tiêu đề
ALIAS = {'vy_and_minh_talking': 'S02-C08'}
# sửa khi dựng: cắt bỏ đoạn đầu (giây) và phóng để bỏ viền đen / khung bo góc
TRIM_START = {'S03-C03': 3.35, 'S07-C07': 3.8, 'S15-C07': 2.0}
TRIM_END = {'S02-C08': 7.7, 'S12-C05': 4.05, 'S12-C08': 8.9, 'S15-C08': 6.5}  # cắt câu lặp / cú cắt / morph cuối clip
CUSTOM_CROP = {'S09-C04': 'crop=iw*0.80:ih*0.80:0:ih*0.14'}  # cắt mép phải người thừa, giữ Ly + đèn trăng tròn
BARS = os.path.join(ROOT, 'build', 'qc', 'bars.json')
ZOOM = {'S11-C04': 1.08}
try:
    for _k, _v in json.load(open(BARS)).items():
        ZOOM[_k] = max(ZOOM.get(_k, 1.0), round(720 / (_v['minh'] - 4), 3))
except FileNotFoundError:
    pass
DIALOGUE = set()
# S17-C04 đã thay bằng bản v4 Vy đứng ngoài cửa kính, không cần bỏ nữa
SKIP = set()


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode:
        sys.exit('LỖI ffmpeg:\n' + ' '.join(cmd) + '\n' + p.stderr[-1500:])
    return p.stderr


def find_clips(folder):
    found = {}
    for d, _, files in os.walk(folder):
        for f in files:
            if not f.lower().endswith('.mp4') or f.startswith('.'):
                continue
            m = re.search(r'mq[ _-]*s(\d\d)[ _-]*c(\d\d)', f, re.I)
            cid = f'S{m.group(1)}-C{m.group(2)}' if m else next(
                (v for k, v in ALIAS.items() if k in f.lower().replace(' ', '_')), None)
            if cid:
                found.setdefault(cid, []).append(os.path.join(d, f))
    for cid in found:
        found[cid].sort(key=os.path.getmtime, reverse=True)
    return found


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type',
                          '-of', 'json', path], stdout=subprocess.PIPE, text=True).stdout
    j = json.loads(out)
    return float(j['format']['duration']), any(s['codec_type'] == 'audio' for s in j['streams'])


def loudness(path):
    err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af',
               'loudnorm=print_format=json', '-f', 'null', '-'])
    j = json.loads(err[err.rindex('{'):err.rindex('}') + 1])
    return float(j['input_i']), float(j['input_tp'])


def textfile(work, text):
    p = os.path.join(work, 'txt_' + hashlib.md5(text.encode()).hexdigest()[:10] + '.txt')
    open(p, 'w', encoding='utf-8').write(text)
    return p


def has_drawtext():
    out = subprocess.run(['ffmpeg', '-hide_banner', '-filters'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True).stdout
    return ' drawtext ' in out


HAS_DRAWTEXT = has_drawtext()


def render_overlay_png(work, text, fontsize=34, box_pad=18, bottom_margin=70):
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(work, 'ov_' + hashlib.md5(f'{text}_{fontsize}'.encode()).hexdigest()[:10] + '.png')
    if os.path.exists(p):
        return p
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    fnt = ImageFont.truetype(FONT, fontsize)
    bbox = dr.multiline_textbbox((0, 0), text, font=fnt, align='center')
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (W - tw) // 2
    y = H - th - bottom_margin
    dr.rectangle([x - box_pad, y - box_pad, x + tw + box_pad, y + th + box_pad], fill=(0, 0, 0, int(255 * 0.55)))
    dr.multiline_text((x - bbox[0], y - bbox[1]), text, font=fnt, fill=(255, 255, 255, 255), align='center')
    im.save(p)
    return p


def render_card_png(work, text, size=56):
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(work, 'cardimg_' + hashlib.md5(f'{text}_{size}'.encode()).hexdigest()[:10] + '.png')
    if os.path.exists(p):
        return p
    im = Image.new('RGB', (W, H), (0, 0, 0))
    dr = ImageDraw.Draw(im)
    fnt = ImageFont.truetype(FONT, size)
    bbox = dr.multiline_textbbox((0, 0), text, font=fnt, spacing=22, align='center')
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (W - tw) // 2 - bbox[0]
    y = (H - th) // 2 - bbox[1]
    dr.multiline_text((x, y), text, font=fnt, fill=(255, 255, 255), spacing=22, align='center')
    im.save(p)
    return p


def normalize(src, dst, work, overlay=None, cid=''):
    dur, has_audio = probe(src)
    ss = TRIM_START.get(cid, 0.0)
    if cid in TRIM_END:
        dur = min(dur, TRIM_END[cid])
    dur -= ss
    gain, lufs = 0.0, None
    if has_audio:
        lufs, tp = loudness(src)
        if cid in DIALOGUE and lufs > -40:      # thoại: đưa về -16 LUFS
            gain = max(-12.0, min(12.0, TARGET_LUFS - lufs))
        elif lufs > -24:                         # chỉ tiếng nền: hạ khi quá to
            gain = -24 - lufs
        elif lufs < -30:                         # tiếng nền quá nhỏ (gần như câm): nâng nhẹ, tối đa +12 dB
            gain = min(12.0, -30 - lufs)
        gain = min(gain, PEAK_CEIL - tp)
    z = ZOOM.get(cid, 1.0)
    if cid in CUSTOM_CROP:
        pre = CUSTOM_CROP[cid] + ','
    elif z > 1.0:
        pre = f'crop=iw/{z}:ih/{z}:(iw-iw/{z})/2:(ih-ih/{z})/2,'
    else:
        pre = ''
    vf = (pre + f'scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,'
          f'fps={FPS},setsar=1')
    use_png_ov = bool(overlay) and not HAS_DRAWTEXT
    if overlay and HAS_DRAWTEXT:
        tf = textfile(work, overlay)
        vf += (f",drawtext=fontfile={FONT}:textfile={tf}:fontcolor=white:fontsize=34:"
               f"box=1:boxcolor=black@0.55:boxborderw=18:x=(w-text_w)/2:y=h-text_h-70:"
               f"enable='between(t,1.0,{max(2.0, dur - 1.0):.2f})'")
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + (['-ss', f'{ss:.2f}'] if ss else []) + ['-i', src] + (['-t', f'{dur:.3f}'] if cid in TRIM_END else [])
    if use_png_ov:
        ov_png = render_overlay_png(work, overlay)
        cmd += ['-i', ov_png]
        fc = f"[0:v]{vf}[base];[base][1:v]overlay=0:0:enable='between(t,1.0,{max(2.0, dur - 1.0):.2f})'[v]"
        if has_audio:
            af = f'volume={gain:.2f}dB,afade=t=in:d=0.02,afade=t=out:st={max(0, dur - 0.05):.3f}:d=0.05'
            cmd += ['-filter_complex', fc, '-map', '[v]', '-map', '0:a:0', '-af', af]
        else:
            cmd += ['-f', 'lavfi', '-t', f'{dur:.3f}', '-i', 'anullsrc=r=48000:cl=stereo',
                    '-filter_complex', fc, '-map', '[v]', '-map', '2:a:0', '-shortest']
    else:
        if has_audio:
            af = f'volume={gain:.2f}dB,afade=t=in:d=0.02,afade=t=out:st={max(0, dur - 0.05):.3f}:d=0.05'
            cmd += ['-vf', vf, '-af', af]
        else:
            cmd += ['-f', 'lavfi', '-t', f'{dur:.3f}', '-i', 'anullsrc=r=48000:cl=stereo', '-vf', vf,
                    '-map', '0:v:0', '-map', '1:a:0', '-shortest']
    run(cmd + VENC + AENC + [dst])
    return dur, lufs, gain


def card(text, dst, work, dur=2.4, size=56):
    if os.path.exists(dst) and os.path.getsize(dst) > 1000:
        d, _ = probe(dst)
        if abs(d - dur) < 0.2:
            return dur
    if HAS_DRAWTEXT:
        tf = textfile(work, text)
        vf = (f"drawtext=fontfile={FONT}:textfile={tf}:fontcolor=white:fontsize={size}:line_spacing=22:"
              f"x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:d=0.4,fade=t=out:st={dur - 0.4:.2f}:d=0.4")
        run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i',
             f'color=black:s={W}x{H}:r={FPS}:d={dur}', '-f', 'lavfi', '-t', str(dur), '-i',
             'anullsrc=r=48000:cl=stereo', '-vf', vf, '-shortest'] + VENC + AENC + [dst])
    else:
        img = render_card_png(work, text, size=size)
        vf = f"fade=t=in:d=0.4,fade=t=out:st={dur - 0.4:.2f}:d=0.4,fps={FPS},setsar=1"
        run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-loop', '1', '-t', str(dur), '-i', img,
             '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo',
             '-vf', vf, '-shortest'] + VENC + AENC + [dst])
    return dur


def parse_scenes(s):
    out = set()
    for part in s.split(','):
        a, _, b = part.partition('-')
        out.update(range(int(a), int(b or a) + 1))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('clips_dir')
    ap.add_argument('--scenes', default='1-17')
    ap.add_argument('--name', default='ban-nhap')
    a = ap.parse_args()
    scenes = parse_scenes(a.scenes)
    clips = json.load(open(os.path.join(ROOT, 'clips.json'), encoding='utf-8'))
    DIALOGUE.update(c['id'] for c in clips if c['dialogue'])
    by_scene = {}
    for c in clips:
        by_scene.setdefault(c['scene'], []).append(c['id'])
    found = find_clips(a.clips_dir)
    work = os.path.join(ROOT, 'build', 'norm')
    outdir = os.path.join(ROOT, 'phim', 'full')
    os.makedirs(work, exist_ok=True); os.makedirs(outdir, exist_ok=True)

    seq, report, missing, t = [], [], [], 0.0

    def add_card(text, **kw):
        nonlocal t
        dst = os.path.join(work, 'card_' + hashlib.md5(text.encode()).hexdigest()[:10] + '.mp4')
        d = card(text, dst, work, **kw)
        seq.append(dst); report.append(f'{t:8.1f}s  [chữ] {text!r}'.replace('\\n', ' / ')); t += d

    def add_clip(cid):
        nonlocal t
        if cid in SKIP:
            report.append(f'{t:8.1f}s  {cid}  BỎ (chủ ý)'); return
        if cid not in found:
            missing.append(cid); report.append(f'{t:8.1f}s  {cid}  THIẾU'); return
        src = found[cid][0]
        st = os.stat(src)
        tag = ''
        if cid in TRIM_END: tag += f'_e{TRIM_END[cid]}'
        if cid in TRIM_START and cid not in ('S03-C03', 'S07-C07'): tag += f'_s{TRIM_START[cid]}'
        if cid in CUSTOM_CROP: tag += '_crop'
        dst = os.path.join(work, f'{cid}_{int(st.st_mtime)}_{st.st_size}_v3{tag}.mp4')
        meta = dst + '.json'
        if os.path.exists(dst) and os.path.exists(meta):
            dur, lufs, gain = json.load(open(meta))
        else:
            dur, lufs, gain = normalize(src, dst, work, OVERLAY.get(cid), cid)
            json.dump([dur, lufs, gain], open(meta, 'w'))
        extra = f'  (+{len(found[cid]) - 1} bản khác)' if len(found[cid]) > 1 else ''
        lu = 'không tiếng' if lufs is None else f'{lufs:.1f} LUFS, chỉnh {gain:+.1f} dB'
        seq.append(dst); report.append(f'{t:8.1f}s  {cid}  {dur:.1f}s  {lu}{extra}'); t += dur

    for sc in scenes:
        report.append(f'--- Cảnh {sc} ---')
        if sc in CARD_BEFORE_SCENE:
            add_card(CARD_BEFORE_SCENE[sc])
        if sc == 15:
            for cid in by_scene[1]:
                add_clip(cid)
        for cid in by_scene[sc]:
            add_clip(cid)
        if sc in CARD_AFTER_SCENE:
            add_card(CARD_AFTER_SCENE[sc])
        if sc == 17:
            add_card(END_CARD, dur=5.0, size=44)

    if not any('card_' not in os.path.basename(s) for s in seq):
        sys.exit('Không tìm thấy clip nào trong ' + a.clips_dir)
    lst = os.path.join(work, 'concat.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in seq))
    out = os.path.join(outdir, f'{a.name}.mp4')
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
         '-c', 'copy', '-movflags', '+faststart', out])
    dur, _ = probe(out)
    head = [f'Món Quà Kỷ Niệm – {a.name}', f'Cảnh: {a.scenes}   Độ dài: {int(dur // 60)} phút {dur % 60:.0f} giây',
            f'Clip có: {sum(1 for s in seq if "card_" not in os.path.basename(s))}   Clip thiếu: {len(missing)}'
            + (' → ' + ', '.join(missing) if missing else ''), '']
    rp = out[:-4] + '_baocao.txt'
    open(rp, 'w', encoding='utf-8').write('\n'.join(head + report) + '\n')
    print('\n'.join(head)); print('->', out); print('->', rp)


if __name__ == '__main__':
    main()
