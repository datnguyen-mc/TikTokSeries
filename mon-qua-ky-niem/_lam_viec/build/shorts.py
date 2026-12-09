#!/usr/bin/env python3
"""Cắt shorts dọc 1080x1920 từ clip đã chuẩn hoá (build/norm). python3 build/shorts.py [số]"""
import glob, os, subprocess, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NORM = os.path.join(ROOT, 'build', 'norm'); OUT = os.path.join(os.path.dirname(ROOT), 'phim', 'shorts')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SHORTS = [
    ('01_hoa-don-hai-chiec-dong-ho', ['S03-C03', 'S03-C04', 'S03-C05', 'S05-C03', 'S05-C08'],
     'Hoá đơn 2 chiếc đồng hồ nam…\nnhưng anh chỉ có một người vợ'),
    ('02_con-co-phai-giu-bi-mat', ['S09-C02', 'S09-C03', 'S09-C04', 'S09-C05', 'S09-C06'],
     '"Con có phải giữ bí mật\ncho mẹ không ba?"'),
    ('03_mon-qua-ky-niem-10-nam', ['S14-C02', 'S14-C05', 'S14-C06', 'S14-C07', 'S14-C08'],
     'Quà kỷ niệm 10 năm của vợ…\nngười tình đeo chiếc y hệt'),
    ('04_lan-cuoi-voi-tu-cach-chong', ['S15-C01', 'S15-C02', 'S15-C03', 'S15-C04', 'S15-C05', 'S15-C06'],
     'Giữa tiệc 200 khách,\nanh trao vợ một phong bì đỏ'),
    ('05_phong-bi-do', ['S16-C02', 'S16-C03', 'S16-C04', 'S16-C05', 'S16-C06', 'S16-C07', 'S16-C08'],
     'Cô ta tưởng mình đã thắng…\ncho đến khi mở phong bì'),
]

def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode: sys.exit(p.stderr[-1500:])
    return p.stderr

def latest(cid):
    fs = [f for f in glob.glob(os.path.join(NORM, f'{cid}_*_v3.mp4'))]
    return max(fs, key=os.path.getmtime)

def tf(text):
    p = os.path.join(NORM, 'sh_' + hashlib.md5(text.encode()).hexdigest()[:10] + '.txt'); open(p, 'w').write(text); return p

def make(name, ids, hook):
    os.makedirs(OUT, exist_ok=True)
    lst = os.path.join(NORM, f'short_{name}.txt')
    open(lst, 'w').write(''.join(f"file '{latest(c)}'\n" for c in ids))
    joined = os.path.join(NORM, f'short_{name}_16x9.mp4')
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined])
    def lines(text, y0, size, color, step):
        out = []
        for i, ln in enumerate(text.split('\n')):
            out.append(f"drawtext=fontfile={FONT}:textfile={tf(ln)}:fontsize={size}:fontcolor={color}:borderw=4:"
                       f"bordercolor=black@0.85:x=(w-text_w)/2:y={y0 + i * step}")
        return ','.join(out)
    fc = ('[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.18[bg];'
          '[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,'
          + lines(hook, 330, 54, 'white', 78) + ',' + lines('MÓN QUÀ KỶ NIỆM\nXem full phim trên kênh', 1480, 44, '0xF2D27A', 62)
          + ',fade=t=in:d=0.3[v]')
    out = os.path.join(OUT, f'{name}.mp4')
    e = run(['ffmpeg', '-hide_banner', '-nostats', '-i', joined, '-vn', '-af', 'ebur128', '-f', 'null', '-'])
    import re as _re
    gain = round(-14.0 - float(_re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), 2)
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', joined, '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
         '-af', f'volume={gain}dB,alimiter=limit=0.74:attack=1:release=60:level=false', '-ar', '48000', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
         '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], stdout=subprocess.PIPE, text=True).stdout)
    print(f'{name}.mp4  {d:.1f}s', flush=True)

if __name__ == '__main__':
    sel = set(sys.argv[1:])
    for n, ids, h in SHORTS:
        if not sel or n[:2] in sel: make(n, ids, h)
