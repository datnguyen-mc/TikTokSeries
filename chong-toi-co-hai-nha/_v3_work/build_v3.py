#!/usr/bin/env python3
"""Master V3 rebuild for 'Chồng Tôi Có Hai Nhà' combining 21 Google Flow replacements
+ precision FFmpeg edits, audio ducks, delogo, V2-style Vietnamese graphic cards,
and EBU R128 mastering (-14.5 LUFS, True Peak <= -1.5 dBTP).
"""
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2 = os.path.join(ROOT, 'phim', 'full', 'Chong_toi_co_hai_nha_FULL_V2.mp4')
FLOW = os.path.join(ROOT, '_v3_work', 'flow')
WORK = os.path.join(ROOT, '_v3_work', 'segs')
OUT_RAW = os.path.join(ROOT, '_v3_work', 'Chong_toi_co_hai_nha_FULL_V3_raw.mp4')
OUT_FINAL = os.path.join(ROOT, 'phim', 'full', 'Chong_toi_co_hai_nha_FULL_V3.mp4')
REPORT_PATH = os.path.join(ROOT, '_v3_work', 'v3_timeline_report.json')

W, H, FPS = 1280, 720, 24
VENC = [
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
    '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-r', str(FPS), '-video_track_timescale', '12288',
]
AENC = ['-c:a', 'aac', '-b:a', '224k', '-ar', '48000', '-ac', '2']
FONT_REG = '/System/Library/Fonts/Supplemental/Arial.ttf'
FONT_BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'

os.makedirs(WORK, exist_ok=True)


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        sys.exit('FFMPEG ERROR:\n' + ' '.join(cmd) + '\n' + p.stderr[-1800:])
    return p.stderr


def probe_dur(path):
    out = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
        stdout=subprocess.PIPE, text=True
    ).stdout.strip()
    return float(out)


def measure_lufs(path):
    err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', err)
    P = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', err)
    return (float(I[-1]) if I else -24.0), (float(P[-1]) if P else -3.0)


def make_card_png(tag, title, subtitle, align='bottom_right', accent=None):
    """Render crisp V2-style dark translucent Vietnamese graphic card (1280x720 RGBA)."""
    p = os.path.join(WORK, f'card_{tag}.png')
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f_sub = ImageFont.truetype(FONT_REG, 22)
    f_tit = ImageFont.truetype(FONT_BOLD, 28)
    f_acc = ImageFont.truetype(FONT_BOLD, 42)

    if align == 'bottom_left_time':
        f_t = ImageFont.truetype(FONT_BOLD, 26)
        bb = dr.textbbox((0, 0), title, font=f_t)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        pad_x, pad_y = 22, 12
        x0, y0 = 44, H - th - pad_y * 2 - 42
        dr.rounded_rectangle([x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2], radius=10, fill=(14, 16, 20, 210), outline=(255, 255, 255, 60), width=1)
        dr.text((x0 + pad_x - bb[0], y0 + pad_y - bb[1]), title, font=f_t, fill=(245, 245, 245, 255))
        im.save(p)
        return p

    if accent:  # Matching exact V2 P13/P26 ADN card style (bottom-right)
        bw, bh = 380, 96
        x0, y0 = W - bw - 36, H - bh - 32
        dr.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=10, fill=(14, 16, 20, 225), outline=(255, 255, 255, 50), width=1)
        f_small = ImageFont.truetype(FONT_REG, 17)
        f_mid = ImageFont.truetype(FONT_BOLD, 24)
        dr.text((x0 + 18, y0 + 12), subtitle, font=f_small, fill=(210, 215, 220, 255))
        dr.text((x0 + 18, y0 + 36), title, font=f_mid, fill=(255, 255, 255, 255))
        dr.text((x0 + 18, y0 + 66), 'Xác suất quan hệ cha-con', font=f_small, fill=(195, 200, 208, 255))
        bb = dr.textbbox((0, 0), accent, font=f_acc)
        dr.text((x0 + bw - (bb[2] - bb[0]) - 22, y0 + 24), accent, font=f_acc, fill=(255, 255, 255, 255))
        im.save(p)
        return p

    # Standard V2-style sleek bottom-center or bottom-right callout card
    bb1 = dr.textbbox((0, 0), title, font=f_tit)
    bb2 = dr.textbbox((0, 0), subtitle, font=f_sub) if subtitle else (0, 0, 0, 0)
    tw = max(bb1[2] - bb1[0], bb2[2] - bb2[0])
    th1 = bb1[3] - bb1[1]
    th2 = (bb2[3] - bb2[1]) if subtitle else 0
    pad_x, pad_y, gap = 26, 16, (10 if subtitle else 0)
    bw = tw + pad_x * 2
    bh = th1 + th2 + gap + pad_y * 2
    x0 = (W - bw) // 2 if align == 'bottom_center' else (W - bw - 40)
    y0 = H - bh - 36
    dr.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=12, fill=(12, 14, 18, 220), outline=(242, 210, 122, 140), width=2)
    dr.text((x0 + pad_x - bb1[0], y0 + pad_y - bb1[1]), title, font=f_tit, fill=(242, 210, 122, 255))
    if subtitle:
        dr.text((x0 + pad_x - bb2[0], y0 + pad_y + th1 + gap - bb2[1]), subtitle, font=f_sub, fill=(245, 245, 245, 255))
    im.save(p)
    return p


def seg_v2(idx, t0, t1, vf_extra=None, af_extra=None, overlay_png=None, ov_win=None):
    """Extract & normalize a segment directly from V2."""
    dur = round(t1 - t0, 4)
    assert dur > 0.05, f'Invalid dur {dur} for {idx}'
    dst = os.path.join(WORK, f'{idx:03d}_v2.mp4')
    base_vf = f'scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1'
    if vf_extra:
        base_vf = vf_extra + ',' + base_vf
    fade_a = f'afade=t=in:d=0.015,afade=t=out:st={max(0.0, dur - 0.02):.3f}:d=0.02'
    af = f'{af_extra},{fade_a}' if af_extra else fade_a
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{t0:.4f}', '-t', f'{dur:.4f}', '-i', V2]
    if overlay_png:
        en = f":enable='between(t,{ov_win[0]:.3f},{ov_win[1]:.3f})'" if ov_win else ''
        cmd += ['-i', overlay_png, '-filter_complex', f'[0:v]{base_vf}[b];[b][1:v]overlay=0:0{en}[v]', '-map', '[v]', '-map', '0:a:0', '-af', af]
    else:
        cmd += ['-vf', base_vf, '-af', af]
    run(cmd + VENC + AENC + [dst])
    return dst, dur


def seg_flow_replace_video_keep_v2_audio(idx, flow_file, f_start, v2_t0, v2_t1, speed=1.0, fade_out=None):
    """Use Flow clip video (trimmed/scaled cleanly) paired with EXACT original V2 audio bed."""
    dur = round(v2_t1 - v2_t0, 4)
    dst = os.path.join(WORK, f'{idx:03d}_fv.mp4')
    src = os.path.join(FLOW, flow_file)
    vf = f'setpts=PTS/{speed:.4f},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1' if speed != 1.0 else f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1'
    if fade_out:
        vf += f',fade=t=out:st={fade_out[0]:.3f}:d={fade_out[1]:.3f}'
    af = f'afade=t=in:d=0.015,afade=t=out:st={max(0.0, dur - 0.02):.3f}:d=0.02'
    cmd = [
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-ss', f'{f_start:.4f}', '-t', f'{dur * speed + 0.15:.4f}', '-i', src,
        '-ss', f'{v2_t0:.4f}', '-t', f'{dur:.4f}', '-i', V2,
        '-filter_complex', f'[0:v]{vf}[v]',
        '-map', '[v]', '-map', '1:a:0', '-t', f'{dur:.4f}', '-af', af,
    ]
    run(cmd + VENC + AENC + [dst])
    return dst, dur


def seg_flow_full(idx, flow_file, f_start, dur, target_lufs=-15.0, quiet_insert=False):
    """Use BOTH video and audio from a Flow clip, loudness-matched cleanly to V2."""
    dst = os.path.join(WORK, f'{idx:03d}_ff.mp4')
    src = os.path.join(FLOW, flow_file)
    lufs, tp = measure_lufs(src)
    if quiet_insert:
        gain = max(-6.0, min(10.0, -32.0 - lufs))
    else:
        gain = max(-10.0, min(10.0, target_lufs - lufs))
    gain = min(gain, -2.0 - tp)
    vf = f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1'
    af = f'volume={gain:.2f}dB,afade=t=in:d=0.02,afade=t=out:st={max(0.0, dur - 0.03):.3f}:d=0.03'
    cmd = [
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-ss', f'{f_start:.4f}', '-t', f'{dur:.4f}', '-i', src,
        '-vf', vf, '-af', af,
    ]
    run(cmd + VENC + AENC + [dst])
    return dst, dur


def _inpaint_box_pil(im, box, feather=8):
    """Smooth bilinear border-interpolated inpainting inside box=(x0,y0,x1,y1)."""
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    bw, bh = x1 - x0, y1 - y0
    if bw <= 4 or bh <= 4:
        return im
    top = im.crop((x0, max(0, y0 - 3), x1, y0)).resize((bw, 1), Image.BILINEAR)
    bot = im.crop((x0, y1, x1, min(im.height, y1 + 3))).resize((bw, 1), Image.BILINEAR)
    lft = im.crop((max(0, x0 - 3), y0, x0, y1)).resize((1, bh), Image.BILINEAR)
    rgt = im.crop((x1, y0, min(im.width, x1 + 3), y1)).resize((1, bh), Image.BILINEAR)
    tp, bp, lp, rp = top.load(), bot.load(), lft.load(), rgt.load()
    t_row = [tp[x, 0] for x in range(bw)]
    b_row = [bp[x, 0] for x in range(bw)]
    l_col = [lp[0, y] for y in range(bh)]
    r_col = [rp[0, y] for y in range(bh)]
    patch = Image.new('RGB', (bw, bh))
    pp = patch.load()
    for y in range(bh):
        vy = y / max(1, bh - 1)
        vy1 = 1.0 - vy
        lc, rc = l_col[y], r_col[y]
        wv_base = 1.0 / (min(vy, vy1) + 0.08)
        for x in range(bw):
            vx = x / max(1, bw - 1)
            vx1 = 1.0 - vx
            tc, bc = t_row[x], b_row[x]
            wh = 1.0 / (min(vx, vx1) + 0.08)
            wt = wv_base + wh
            pp[x, y] = (
                int((wv_base * (vy1 * tc[0] + vy * bc[0]) + wh * (vx1 * lc[0] + vx * rc[0])) / wt),
                int((wv_base * (vy1 * tc[1] + vy * bc[1]) + wh * (vx1 * lc[1] + vx * rc[1])) / wt),
                int((wv_base * (vy1 * tc[2] + vy * bc[2]) + wh * (vx1 * lc[2] + vx * rc[2])) / wt),
            )
    patch = patch.filter(ImageFilter.GaussianBlur(radius=1.5))
    mask = Image.new('L', (bw, bh), 255)
    md = ImageDraw.Draw(mask)
    for k in range(feather):
        val = int(255 * (k + 1) / (feather + 1))
        md.rectangle([k, k, bw - 1 - k, bh - 1 - k], outline=val)
    out = im.copy()
    out.paste(patch, (x0, y0), mask)
    return out


def seg_v2_inpaint(idx, t0, t1, keyframes, overlay_png=None, ov_win=None):
    """Extract V2 segment, cleanly inpaint tracked box per frame, optional graphic overlay, keep V2 audio."""
    dur = round(t1 - t0, 4)
    dst = os.path.join(WORK, f'{idx:03d}_inp.mp4')
    fdir = os.path.join(WORK, f'frames_{idx:03d}')
    if os.path.exists(fdir):
        shutil.rmtree(fdir)
    os.makedirs(fdir, exist_ok=True)
    run([
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-ss', f'{t0:.4f}', '-t', f'{dur:.4f}', '-i', V2,
        '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS}',
        os.path.join(fdir, 'f_%04d.png'),
    ])
    files = sorted(glob.glob(os.path.join(fdir, 'f_*.png')))
    def interp_box(t):
        if t <= keyframes[0][0]:
            return keyframes[0][1]
        if t >= keyframes[-1][0]:
            return keyframes[-1][1]
        for a, b in zip(keyframes, keyframes[1:]):
            if a[0] <= t <= b[0]:
                u = (t - a[0]) / max(1e-6, b[0] - a[0])
                return tuple(a[1][k] * (1.0 - u) + b[1][k] * u for k in range(4))
        return keyframes[-1][1]
    for fi, fp in enumerate(files):
        t = fi / FPS
        im = Image.open(fp).convert('RGB')
        im = _inpaint_box_pil(im, interp_box(t), feather=8)
        im.save(fp)
    af = f'afade=t=in:d=0.015,afade=t=out:st={max(0.0, dur - 0.02):.3f}:d=0.02'
    cmd = [
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-framerate', str(FPS), '-i', os.path.join(fdir, 'f_%04d.png'),
        '-ss', f'{t0:.4f}', '-t', f'{dur:.4f}', '-i', V2,
    ]
    if overlay_png:
        en = f":enable='between(t,{ov_win[0]:.3f},{ov_win[1]:.3f})'" if ov_win else ''
        cmd += [
            '-i', overlay_png,
            '-filter_complex', f'[0:v]setsar=1[b];[b][2:v]overlay=0:0{en}[v]',
            '-map', '[v]', '-map', '1:a:0', '-t', f'{dur:.4f}', '-af', af,
        ]
    else:
        cmd += ['-vf', 'setsar=1', '-map', '0:v:0', '-map', '1:a:0', '-t', f'{dur:.4f}', '-af', af]
    run(cmd + VENC + AENC + [dst])
    shutil.rmtree(fdir, ignore_errors=True)
    return dst, dur


def seg_locked_zoom(idx, frame_ts, v2_t0, v2_t1, z_end=1.07):
    """L09 fix: locked unmorphed phone photo frame with smooth gentle push-in + original V2 audio."""
    dur = round(v2_t1 - v2_t0, 4)
    dst = os.path.join(WORK, f'{idx:03d}_zoom.mp4')
    still = os.path.join(WORK, f'still_{idx:03d}.png')
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{frame_ts:.4f}', '-i', V2, '-frames:v', '1', still])
    nframes = int(round(dur * FPS))
    dz = (z_end - 1.0) / max(1, nframes)
    vf = (
        f"scale=2560:1440:flags=lanczos,"
        f"zoompan=z='min({z_end:.4f},1+{dz:.6f}*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nframes}:s={W}x{H}:fps={FPS},"
        f"setsar=1"
    )
    af = f'afade=t=in:d=0.015,afade=t=out:st={max(0.0, dur - 0.02):.3f}:d=0.02'
    cmd = [
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-i', still,
        '-ss', f'{v2_t0:.4f}', '-t', f'{dur:.4f}', '-i', V2,
        '-filter_complex', f'[0:v]{vf}[v]',
        '-map', '[v]', '-map', '1:a:0', '-t', f'{dur:.4f}', '-af', af,
    ]
    run(cmd + VENC + AENC + [dst])
    return dst, dur


def make_v2_card_crop_png(tag, v2_ts, box):
    """Extract pixel-exact existing V2 graphic card at v2_ts for seamless frame-0 alignment."""
    p = os.path.join(WORK, f'card_{tag}.png')
    tmp = os.path.join(WORK, f'_tmp_{tag}.png')
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{v2_ts:.3f}', '-i', V2, '-frames:v', '1', tmp])
    im = Image.open(tmp).convert('RGB')
    x0, y0, x1, y1 = box
    crop_card = im.crop((x0, y0, x1 + 1, y1 + 1))
    mask = Image.new('L', crop_card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, crop_card.width - 1, crop_card.height - 1], radius=10, fill=255)
    card_rgba = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    card_rgba.paste(crop_card, (x0, y0), mask)
    card_rgba.save(p)
    os.remove(tmp)
    return p


def main():
    # Pre-render all crisp V2-style Vietnamese graphic cards
    c_L01 = make_card_png('L01', 'Sáng hôm đó', '', align='bottom_left_time')
    c_L04 = make_card_png('L04', 'Sao kê ngân hàng', 'Ngày 15 hàng tháng · −30.000.000đ', align='bottom_center')
    c_L16 = make_card_png('L16', 'Mẫu xét nghiệm ADN', 'Mẫu 1: Tóc bé Bin   ·   Mẫu 2: Chiếc cốc của Đức', align='bottom_center')
    c_L17 = make_card_png('L17', 'Giấy chứng nhận nhà đất', 'Chủ sở hữu đứng tên: Bà Liên (Mẹ chồng)', align='bottom_center')
    c_L20 = make_v2_card_crop_png('L20', 713.200, (729, 543, 1279, 656))
    c_L26 = make_card_png('L26', 'Đăng ký doanh nghiệp', 'Giám đốc: Thảo — Công ty Vật liệu xây dựng', align='bottom_center')
    c_L40 = make_card_png('L40', 'Thiệp mời', 'Lễ nhận cháu đích tôn · Chủ nhật tuần này', align='bottom_center')
    c_L52 = make_card_png('L52', 'Thỏa thuận ly hôn', 'Trả lại căn nhà · Bé Na ở với mẹ', align='bottom_center')

    # Original V2 chapter starts (from REVIEW_V2.md) to track exact new V3 chapter timestamps!
    v2_chapters = [
        (1, 0.000, 'Chiếc tất khủng long'),
        (2, 55.250, 'Bảy mươi hai tháng'),
        (3, 111.667, 'Ngõ nhỏ có người gọi bố'),
        (4, 165.458, 'Cách năm mươi mét'),
        (5, 224.958, 'Bữa tối bồi dưỡng'),
        (6, 281.667, 'Bí mật của Na'),
        (7, 339.500, 'Chiếc vòng vàng'),
        (8, 395.000, 'Bạn thân trở về'),
        (9, 450.792, 'Sinh nhật Na'),
        (10, 525.292, 'Chiếc cốc ở bữa tiệc'),
        (11, 582.583, 'Căn nhà đứng tên ai'),
        (12, 642.083, 'Lời thú nhận'),
        (13, 697.417, 'Không phần trăm'),
        (14, 756.917, 'Người đàn ông lúc rạng sáng'),
        (15, 811.958, 'Công ty vật liệu'),
        (16, 871.458, 'Bàn tính trong bếp'),
        (17, 928.917, 'Cháu đích tôn'),
        (18, 987.167, 'Đêm mưa'),
        (19, 1045.000, 'Sáu năm trước'),
        (20, 1103.917, 'Ba giờ sáng'),
        (21, 1163.417, 'Ba mươi phần trăm'),
        (22, 1222.917, 'Thiệp mời'),
        (23, 1282.417, 'Món quà cho bà nội'),
        (24, 1341.917, 'Ván bài ở quán cà phê'),
        (25, 1395.833, 'Lễ nhận cháu'),
        (26, 1466.583, 'Sự thật trước bàn thờ'),
        (27, 1522.125, 'Lật bài'),
        (28, 1581.625, 'Nhà nào hả anh'),
        (29, 1630.708, 'Chữ ký cuối cùng'),
        (30, 1684.208, 'Đủ thật lòng'),
    ]

    # Build chronological segments (strictly monotonic, zero overlap!)
    # Each entry: (label, v2_anchor_start, builder_callable)
    ops = [
        # P01
        ('P01 S001-S003', 0.000, lambda i: seg_v2(i, 0.000, 15.000)),
        ('P01 S004 + L01 timecard', 15.000, lambda i: seg_v2(i, 15.000, 21.125, overlay_png=c_L01, ov_win=(0.15, 2.75))),
        ('P01 L02 S005 (F01 clean kitchen)', 21.125, lambda i: seg_flow_full(i, 'F01_L02_S005.mp4', 0.45, 2.65, target_lufs=-15.0)),
        ('P01 S006-S014', 22.625, lambda i: seg_v2(i, 22.625, 51.708)),
        ('P01 L03 S015 (F02 exact blue sock)', 51.708, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F02_L03_S015.mp4', 0.0, 51.708, 55.250)),

        # P02 - P03
        ('P02 S015 + L04 card', 55.250, lambda i: seg_v2(i, 55.250, 59.208, overlay_png=c_L04, ov_win=(0.30, 3.80))),
        ('P02 rest + P03 S029-S035', 59.208, lambda i: seg_v2(i, 59.208, 137.792)),
        ('P03 C1 S036-S037 (F03 clean Bin/Duc dialogue)', 137.792, lambda i: seg_flow_full(i, 'F03_C1_S036_S037.mp4', 0.0, 8.04, target_lufs=-14.5)),
        ('P03 S038-S041', 148.792, lambda i: seg_v2(i, 148.792, 161.292)),
        # CUT 161.292->162.000 (L05a S042 jump-cut)
        ('P03 S043', 162.000, lambda i: seg_v2(i, 162.000, 164.958)),
        # CUT 164.958->165.458 (L05b S044 0.5s flash)

        # P04
        ('P04 S045 dashboard ringing', 165.458, lambda i: seg_v2(i, 165.458, 168.917)),
        ('P04 L06a S046 (F04 dashboard call)', 168.917, lambda i: seg_flow_full(i, 'F04_L06_S046_S048.mp4', 0.0, 3.50, target_lufs=-15.5)),
        ('P04 S047', 172.417, lambda i: seg_v2(i, 172.417, 176.917)),
        ('P04 L06b S048 (F04 waiting at dash)', 176.917, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F04_L06_S046_S048.mp4', 2.45, 176.917, 180.458)),
        ('P04 S049-S050 + L49b spike dip', 180.458, lambda i: seg_v2(i, 180.458, 186.000, af_extra="volume='if(between(t,1.5,5.5),0.74,1)':eval=frame")),
        ('P04 rest + P05 S060-S063', 186.000, lambda i: seg_v2(i, 186.000, 234.167)),

        # P05 - P07
        ('P05 L07 S064 (F05 seated no apron)', 234.167, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F05_L07_S064.mp4', 0.0, 234.167, 237.208)),
        ('P05 rest + P06 S075-S082', 237.208, lambda i: seg_v2(i, 237.208, 310.000)),
        ('P06 L09 S083 (locked smooth zoom)', 310.000, lambda i: seg_locked_zoom(i, 310.50, 310.000, 314.458, z_end=1.07)),
        ('P06 rest + P07 pre-box', 314.458, lambda i: seg_v2(i, 314.458, 369.500)),
        ('P07 L10 S095 (inpaint ALEXA 35)', 369.500, lambda i: seg_v2_inpaint(
            i, 369.500, 372.500,
            keyframes=[
                (0.00, (694, 308, 746, 368)),
                (0.10, (696, 304, 748, 366)),
                (0.90, (726, 252, 834, 336)),
                (1.90, (736, 152, 912, 260)),
                (2.80, (754, 114, 944, 232)),
                (3.00, (758, 105, 952, 226)),
            ],
        )),
        ('P07 rest + P08 + P09 S115-S121', 372.500, lambda i: seg_v2(i, 372.500, 474.208)),

        # P09 - P11
        ('P09 L13 S122 (F06 empty hands)', 474.208, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F06_L13_S122.mp4', 0.0, 474.208, 477.792)),
        ('P09 rest + P10 S130-S133', 477.792, lambda i: seg_v2(i, 477.792, 535.125)),
        # CUT 535.125->538.125 (L15 S134 bokeh/jump-cut)
        ('P10 S135-S138', 538.125, lambda i: seg_v2(i, 538.125, 557.625)),
        ('P10 L16a cup swab insert (F07)', 557.625, lambda i: seg_flow_full(i, 'F07_L16_cup_swab.mp4', 0.0, 3.60, quiet_insert=True)),
        ('P10 S139', 557.625, lambda i: seg_v2(i, 557.625, 561.542)),
        ('P10 S140 + L16b labels card', 561.542, lambda i: seg_v2(i, 561.542, 565.083, overlay_png=c_L16, ov_win=(0.20, 3.35))),
        ('P10 rest + P11 pre-deed', 565.083, lambda i: seg_v2(i, 565.083, 606.125)),
        ('P11 S151 + L17 deed card', 606.125, lambda i: seg_v2(i, 606.125, 608.583, overlay_png=c_L17, ov_win=(0.10, 2.35))),

        # P11 rest - P12 (CUT L19 glitch tail 668.840->672.125 cleanly!)
        ('P11 rest + P12 S159-S164 (trimmed clean L19)', 608.583, lambda i: seg_v2(i, 608.583, 668.840)),
        # CUT 668.840->672.125 (L19 repeated "nó là ai à?" + mouth flap)
        ('P12 S165 Hanh response', 672.125, lambda i: seg_v2(i, 672.125, 676.083)),
        ('P12 L18a S166 (F08 seated shock)', 676.083, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F08_L18_S166_S168.mp4', 0.0, 676.083, 677.667)),
        ('P12 S167 Hanh silent', 677.667, lambda i: seg_v2(i, 677.667, 678.875)),
        ('P12 L18b S168 (F08 seated speaking)', 678.875, lambda i: seg_flow_full(i, 'F08_L18_S166_S168.mp4', 1.45, 4.10, target_lufs=-15.0)),
        ('P12 rest + P13 pre-DNA', 682.917, lambda i: seg_v2(i, 682.917, 712.417)),

        # P13 - P15 (inpaint ARRI + CUT L21 duplicate "Đức ạ" 746.550->748.417 cleanly!)
        ('P13 L20 S176 (inpaint ARRI + sync card)', 712.417, lambda i: seg_v2_inpaint(
            i, 712.417, 717.000,
            keyframes=[(0.0, (170, 72, 304, 158)), (5.0, (170, 72, 304, 158))],
            overlay_png=c_L20, ov_win=(0.0, 0.28),
        )),
        ('P13 S177-S180 (trimmed clean L21)', 717.000, lambda i: seg_v2(i, 717.000, 746.550)),
        # CUT 746.550->748.417 (L21 duplicate "Đức ạ" + mouth flap)
        ('P13 S181-S184 + P14 S185-S190', 748.417, lambda i: seg_v2(i, 748.417, 781.800)),
        # TRIM 781.800->785.417 (L22 static tail)
        ('P14 L23 S191-S192 (F09 windshield POV)', 785.417, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F09_L23_S191_S192.mp4', 0.50, 785.417, 790.042)),
        ('P14 rest + P15 S196-S200', 790.042, lambda i: seg_v2(i, 790.042, 825.708)),
        # CUT 825.708->826.958 (L24 S201 bg jump)
        ('P15 S202-S205', 826.958, lambda i: seg_v2(i, 826.958, 841.958)),
        ('P15 S206 + L26 company card', 841.958, lambda i: seg_v2(i, 841.958, 845.958, overlay_png=c_L26, ov_win=(0.20, 3.80))),

        # P15 rest - P17 (CUT L28 garbled "nhà nằm tôi" 936.900->939.500 cleanly!)
        ('P15 rest + P16 + P17 S225-S227 (trimmed clean L28)', 845.958, lambda i: seg_v2(i, 845.958, 936.900)),
        # CUT 936.900->939.500 (L28 garbled "nhà nằm tôi" + mouth flap)
        ('P17 S228-S231', 939.500, lambda i: seg_v2(i, 939.500, 957.708)),
        ('P17 L30a S232 (F10b seated stern)', 957.708, lambda i: seg_flow_full(i, 'F10b_L30_S232.mp4', 0.0, 4.95, target_lufs=-15.0)),
        ('P17 S233 trimmed before Sao nghiem (L29)', 962.667, lambda i: seg_v2(i, 962.667, 965.250)),
        # CUT 965.250->966.667 (L29 garbled tail)
        ('P17 L30b S234 (F11 seated shock)', 966.667, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F11_L30_S234.mp4', 0.0, 966.667, 972.708)),
        ('P17 S235-S236', 972.708, lambda i: seg_v2(i, 972.708, 982.708)),
        # CUT 982.708->984.900 (L30c S237 re-seated start)

        # P17 end - P18
        ('P17 S237 walking out + P18 S238-S244', 984.900, lambda i: seg_v2(i, 984.900, 1015.500)),
        ('P18 L31 S245 (F12 hug keeping plushie)', 1015.500, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F12_L31_S245.mp4', 0.0, 1015.500, 1020.958)),
        ('P18 S246-S247', 1020.958, lambda i: seg_v2(i, 1020.958, 1030.500)),
        ('P18 L32 S248 (F13 yellow hood UP)', 1030.500, lambda i: seg_flow_full(i, 'F13_L32_S248.mp4', 0.0, 6.00, target_lufs=-15.0)),
        ('P18 rest + P19', 1036.500, lambda i: seg_v2(i, 1036.500, 1103.917)),

        # P20
        # CUT 1103.917->1105.350 (L34 green WB jump half)
        ('P20 S265 blue + S266-S269', 1105.350, lambda i: seg_v2(i, 1105.350, 1121.917)),
        ('P20 L35a S270 (F14b Phong empty hands)', 1121.917, lambda i: seg_flow_full(i, 'F14b_L35_S270.mp4', 0.30, 4.42, target_lufs=-15.0)),
        ('P20 S271-S274', 1126.333, lambda i: seg_v2(i, 1126.333, 1143.375)),
        ('P20 L35b S275 (F15 Duc empty hands)', 1143.375, lambda i: seg_flow_full(i, 'F15_L35_S275.mp4', 0.0, 5.54, target_lufs=-15.0)),
        ('P20 rest + P21 S279-S291', 1148.917, lambda i: seg_v2(i, 1148.917, 1220.958)),

        # P21 end - P23
        # CUT 1220.958->1222.417 (L38 S292 container bg jump)
        ('P22 S293-S295', 1222.417, lambda i: seg_v2(i, 1222.417, 1235.583)),
        ('P22 L39 S296 (F16 lawyer nod reaction)', 1235.583, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F16_L39_S296.mp4', 0.50, 1235.583, 1237.917)),
        ('P22 S297-S301', 1237.917, lambda i: seg_v2(i, 1237.917, 1257.917)),
        ('P22 S302 + L40 invite card', 1257.917, lambda i: seg_v2(i, 1257.917, 1261.833, overlay_png=c_L40, ov_win=(0.20, 3.70))),
        # CUT 1290.900->1294.083 (L41 repeated "mà tránh mặt" + L42 silent bg jump S309)
        ('P22 rest + P23 S305-S308 (trimmed clean L41)', 1261.833, lambda i: seg_v2(i, 1261.833, 1290.900)),
        ('P23 S310-S316', 1294.083, lambda i: seg_v2(i, 1294.083, 1327.417)),
        ('P23 L46a S317 (F17 red gold-floral box)', 1327.417, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F17_L46_S317.mp4', 0.0, 1327.417, 1331.917, speed=0.89)),

        # P24 - P25
        ('P23 rest + P24 S319-S325', 1331.917, lambda i: seg_v2(i, 1331.917, 1371.917)),
        ('P24 L43 S326 (tight crop hand/paper)', 1371.917, lambda i: seg_v2(i, 1371.917, 1374.875, vf_extra='crop=iw/1.22:ih/1.22:(iw-iw/1.22)/2:(ih-ih/1.22)/2')),
        ('P24 rest + P25 S332', 1374.875, lambda i: seg_v2(i, 1374.875, 1403.250)),
        ('P25 C2 S333 (F18 clean Grandma speech)', 1403.250, lambda i: seg_flow_full(i, 'F18_C2_S333.mp4', 0.0, 5.67, target_lufs=-14.5)),
        ('P25 S334-S337', 1408.917, lambda i: seg_v2(i, 1408.917, 1424.583)),
        # CUT 1424.583->1425.833 (L44 S338 mismatched bowl dissolve)
        ('P25 S339-S344', 1425.833, lambda i: seg_v2(i, 1425.833, 1452.083)),
        # CUT 1452.083->1453.800 (L45 S345 double-handing hitch)
        ('P25 S345 handoff + S346', 1453.800, lambda i: seg_v2(i, 1453.800, 1466.583)),

        # P25->P26 bridge + P26 + P27
        ('P25->P26 L46b bridge (F19 entering altar room)', 1466.583, lambda i: seg_flow_full(i, 'F19_L46_bridge.mp4', 0.0, 4.00, quiet_insert=True)),
        ('P26 S347-S351', 1466.583, lambda i: seg_v2(i, 1466.583, 1490.250)),
        # CUT 1490.250->1492.625 (L47 S352 silent altar jump)
        ('P26 S353-S356 + L49a dip', 1492.625, lambda i: seg_v2(i, 1492.625, 1513.583, af_extra="volume='if(between(t,18.3,21.0),0.70,1)':eval=frame")),
        ('P26 L48 wide altar reveal Phong (F20)', 1513.583, lambda i: seg_flow_full(i, 'F20_L48_altar_wide.mp4', 0.0, 3.80, quiet_insert=True)),
        ('P26 S357-P27 S365 + L49a dip', 1513.583, lambda i: seg_v2(i, 1513.583, 1551.625, af_extra="volume='if(between(t,0.0,2.5),0.70,1)':eval=frame")),
        # CUT 1551.625->1552.125 (L51 S366 0.5s Thao bg jump)

        # P27 rest - P30
        ('P27 rest + P28 PASS', 1552.125, lambda i: seg_v2(i, 1552.125, 1630.708)),
        ('P29 S386 + L52 divorce terms card', 1630.708, lambda i: seg_v2(i, 1630.708, 1636.000, overlay_png=c_L52, ov_win=(0.30, 5.00))),
        ('P29 rest + P30 S397-S407', 1636.000, lambda i: seg_v2(i, 1636.000, 1734.833)),
        ('P30 L53 S408 (F21 ground-floor sunlit garden)', 1734.833, lambda i: seg_flow_replace_video_keep_v2_audio(i, 'F21_L53_S408.mp4', 0.0, 1734.833, 1741.375, fade_out=(5.85, 0.69))),
    ]

    print(f'Building {len(ops)} segments for FULL V3...', flush=True)
    concat_files = []
    timeline = []
    cur_t = 0.0
    for idx, (label, v2_t, fn) in enumerate(ops, 1):
        dst, est_d = fn(idx)
        actual_d = probe_dur(dst)
        timeline.append(dict(idx=idx, label=label, v2_start=v2_t, v3_start=round(cur_t, 3), dur=round(actual_d, 3), file=os.path.basename(dst)))
        concat_files.append(dst)
        print(f'[{idx:02d}/{len(ops)}] {cur_t:8.2f}s (+{actual_d:6.2f}s) | {label}', flush=True)
        cur_t += actual_d

    # Compute exact new V3 chapter start times
    v3_chapters = []
    for num, ch_v2_t, title in v2_chapters:
        # Find exact segment containing ch_v2_t
        v3_t = 0.0
        for row in timeline:
            if row['v2_start'] <= ch_v2_t:
                # Approximate offset inside unaltered V2 segment
                if row['label'].startswith('P') and '(F' not in row['label'] and 'insert' not in row['label']:
                    v3_t = row['v3_start'] + max(0.0, ch_v2_t - row['v2_start'])
                else:
                    v3_t = row['v3_start']
        # Special exact cases where chapter starts right on a cut/bridge
        if num == 20:
            v3_t = next(r['v3_start'] for r in timeline if r['label'].startswith('P20 S265'))
        elif num == 26:
            v3_t = next(r['v3_start'] for r in timeline if 'L46b bridge' in r['label'])
        v3_chapters.append(dict(part=num, title=title, v2_start=ch_v2_t, v3_start=round(v3_t, 2)))

    lst = os.path.join(WORK, 'concat_v3.txt')
    with open(lst, 'w') as fh:
        for p in concat_files:
            fh.write(f"file '{p}'\n")

    print('Concatenating raw V3...', flush=True)
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', OUT_RAW])

    raw_lufs, raw_tp = measure_lufs(OUT_RAW)
    gain = round(-14.5 - raw_lufs, 2)
    print(f'Raw V3 loudness: {raw_lufs:.2f} LUFS, Peak: {raw_tp:.2f} dBFS -> applying {gain:+.2f} dB + soft limiter (-1.5 dBTP)...', flush=True)
    run([
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-i', OUT_RAW, '-c:v', 'copy',
        '-af', f'volume={gain:.2f}dB,alimiter=limit=0.68:attack=1:release=60:level=false',
        '-c:a', 'aac', '-b:a', '224k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', OUT_FINAL
    ])

    fin_lufs, fin_tp = measure_lufs(OUT_FINAL)
    fin_dur = probe_dur(OUT_FINAL)
    report = dict(
        output=OUT_FINAL,
        duration_sec=round(fin_dur, 3),
        lufs=fin_lufs,
        true_peak_dbfs=fin_tp,
        chapters=v3_chapters,
        timeline=timeline,
    )
    json.dump(report, open(REPORT_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'\nDONE! {OUT_FINAL}')
    print(f'Duration: {int(fin_dur//60)}:{fin_dur%60:05.2f} ({fin_dur:.3f}s) | {fin_lufs:.2f} LUFS | Peak {fin_tp:.2f} dBFS')


if __name__ == '__main__':
    main()
