#!/usr/bin/env python3
"""Ghép các clip của một tập thành 1 file, cân âm lượng đều nhau.

Cách dùng:
  python3 stitch_episode.py OUT.mp4 clip-01.mp4 clip-02.mp4 ... [--trims '[[0,15],[0,15],[0,15],[0.5,15]]'] [--lufs -15.5]

- Mỗi clip được cắt theo (start, end) giây (mặc định 0–15); tiếng cắt theo đúng hình để khớp A/V.
- Cân mỗi clip về cùng độ to (mặc định −15,5 LUFS), fade 30 ms ở mỗi chỗ nối (không lụp bụp), limiter −1 dBFS.
- Xuất H.264 CRF 17 + AAC 192k, +faststart (đăng TikTok).
"""
import argparse, json, re, subprocess

ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('clips', nargs='+')
ap.add_argument('--trims', default=None); ap.add_argument('--lufs', type=float, default=-15.5)
a = ap.parse_args()
trims = json.loads(a.trims) if a.trims else [[0, 15.0]] * len(a.clips)
assert len(trims) == len(a.clips), 'số trims phải bằng số clip'

def lufs(f):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-vn', '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])

meas = [lufs(c) for c in a.clips]
gains = [round(a.lufs - m, 2) for m in meas]
fc = []
for i, (s, e) in enumerate(trims):
    fc.append(f"[{i}:v]trim=start={s}:end={e},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[{i}:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,volume={gains[i]}dB,"
              f"afade=t=in:d=0.03,afade=t=out:st={e - s - 0.03:.3f}:d=0.03[a{i}]")
n = len(a.clips)
fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a0]")
fc.append("[a0]alimiter=limit=0.89:level=0[a]")
cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error']
for c in a.clips: cmd += ['-i', c]
cmd += ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium',
        '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
        '-movflags', '+faststart', a.out]
subprocess.run(cmd, check=True)
print(json.dumps({'lufs_in': meas, 'gain_db': gains, 'trims': trims}, ensure_ascii=False))
