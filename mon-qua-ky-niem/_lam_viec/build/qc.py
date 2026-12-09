#!/usr/bin/env python3
"""QC kỹ thuật từng clip: python3 build/qc.py <clips_dir> <out_dir>
Ra: qc.json (thông số, đen, đứng hình, cắt cảnh, âm lượng), wav/ (16 kHz cho ASR), sheets/ (ảnh tờ liên hoàn mỗi cảnh)."""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FR = (0.08, 0.35, 0.62, 0.92); TW, TH = 320, 180

def sh(cmd):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

def find(folder):
    out = {}
    for d, _, fs in os.walk(folder):
        for f in fs:
            m = re.search(r'mq[ _-]*s(\d\d)[ _-]*c(\d\d)', f, re.I)
            if m and f.lower().endswith('.mp4'):
                out.setdefault(f'S{m.group(1)}-C{m.group(2)}', []).append(os.path.join(d, f))
    return out

def analyse(p, wav):
    j = json.loads(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate',
                       '-of', 'json', p]).stdout)
    v = next(s for s in j['streams'] if s['codec_type'] == 'video')
    has_a = any(s['codec_type'] == 'audio' for s in j['streams'])
    dur = float(j['format']['duration'])
    af = 'ebur128=peak=true,silencedetect=n=-40dB:d=0.8' if has_a else 'anullsink'
    r = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-filter_complex',
            "[0:v]blackdetect=d=0.25:pix_th=0.10,freezedetect=n=0.002:d=1.2,select='gt(scene,0.35)',showinfo[v]",
            '-map', '[v]', '-f', 'null', '-'] + (['-map', '0:a', '-af', 'ebur128=peak=true,silencedetect=n=-40dB:d=0.8', '-f', 'null', '-'] if has_a else []))
    e = r.stderr
    black = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', e)
    freeze = re.findall(r'freeze_start: ([\d.]+)', e)
    fend = re.findall(r'freeze_end: ([\d.]+)', e)
    cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', e)]
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); TP = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    sil = list(zip(re.findall(r'silence_start: ([\d.]+)', e), re.findall(r'silence_end: ([\d.]+)', e)))
    if has_a:
        sh(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', p, '-vn', '-ac', '1', '-ar', '16000', wav])
    return dict(dur=round(dur, 2), w=v['width'], h=v['height'], fps=v['r_frame_rate'], audio=has_a,
                black=[(float(a), float(b)) for a, b in black], freeze=list(zip(map(float, freeze), map(float, fend + ['end'] * (len(freeze) - len(fend))))) if freeze else [],
                cuts=[round(c, 2) for c in cuts], lufs=float(I[-1]) if I else None, tp=float(TP[-1]) if TP else None,
                silence=[(float(a), float(b)) for a, b in sil])

def frames(p, dur):
    ims = []
    for f in FR:
        r = subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', f'{dur * f:.2f}', '-i', p, '-frames:v', '1',
                            '-vf', f'scale={TW}:{TH}', '-f', 'image2pipe', '-vcodec', 'png', '-'], stdout=subprocess.PIPE)
        from io import BytesIO
        ims.append(Image.open(BytesIO(r.stdout)).convert('RGB') if r.stdout else Image.new('RGB', (TW, TH)))
    return ims

def main(src, out, scenes=None):
    clips = json.load(open(os.path.join(ROOT, 'clips.json'), encoding='utf-8'))
    found = find(src)
    os.makedirs(f'{out}/wav', exist_ok=True); os.makedirs(f'{out}/sheets', exist_ok=True)
    res = json.load(open(f'{out}/qc.json')) if os.path.exists(f'{out}/qc.json') else {}
    try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
    except Exception: font = ImageFont.load_default()
    by_sc = {}
    for c in clips: by_sc.setdefault(c['scene'], []).append(c)
    for sc, cl in sorted(by_sc.items()):
        if scenes and sc not in scenes: continue
        rows = []
        for c in cl:
            cid = c['id']
            if cid not in found:
                res[cid] = dict(missing=True); rows.append((cid, None)); continue
            p = sorted(found[cid], key=os.path.getmtime)[-1]
            key = f'{os.path.basename(p)}:{os.path.getsize(p)}'
            if res.get(cid, {}).get('key') != key:
                res[cid] = analyse(p, f'{out}/wav/{cid}.wav'); res[cid].update(key=key, file=os.path.basename(p), copies=len(found[cid]), plan=c['dur'])
            rows.append((cid, frames(p, res[cid]['dur'])))
        lab = 150
        sheet = Image.new('RGB', (lab + TW * 4, TH * len(rows)), (20, 20, 20)); d = ImageDraw.Draw(sheet)
        for i, (cid, ims) in enumerate(rows):
            d.text((8, i * TH + 8), cid, fill=(255, 255, 0), font=font)
            if ims is None:
                d.text((lab + 10, i * TH + 70), 'THIẾU CLIP', fill=(255, 60, 60), font=font); continue
            q = res[cid]; d.text((8, i * TH + 34), f"{q['dur']}s/{q['plan']}s", fill=(200, 200, 200), font=font)
            for k, im in enumerate(ims): sheet.paste(im, (lab + k * TW, i * TH))
        sheet.save(f'{out}/sheets/S{sc:02d}.jpg', quality=80)
        print('sheet', sc, len(rows), flush=True)
        json.dump(res, open(f'{out}/qc.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(res, open(f'{out}/qc.json', 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    sc = None
    if len(sys.argv) > 3:
        a, _, b = sys.argv[3].partition('-'); sc = set(range(int(a), int(b or a) + 1))
    main(sys.argv[1], sys.argv[2], sc)
