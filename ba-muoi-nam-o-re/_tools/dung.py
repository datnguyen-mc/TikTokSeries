#!/usr/bin/env python3
"""Dựng phim Ba Mươi Năm Ở Rể từ các clip Flow đã tải về.
Dùng:  python3 dung.py <nguồn1|nguồn2...> <thư_mục_ra> [--qa] [--parts 1-27] [--jobs 2]
- Nguồn là zip hoặc thư mục; clip được giải nén vào <ra>/clips/<MÃ>.mp4. Bản sửa đặt ở <ra>/clips_fix/<MÃ>.mp4 (ưu tiên hơn).
- Bỏ bản hỏng có tiền tố x. Cắt mỗi clip theo edl.json (giữ [0, keep]).
- Tự dò viền đen/khung bo góc của từng clip, cắt bỏ và phóng lại đúng 16:9 (ghi vào <ra>/crops.json).
- Chuẩn hoá 1280x720 24fps, âm 48k stereo, loudnorm. Mỗi đoạn lưu <ra>/seg/<MÃ>_<cỡ nguồn>.mp4 (nguồn đổi thì tự làm lại).
- Nối từng phần <ra>/pNN.mp4 (làm lại khi danh sách đoạn đổi) rồi cả phim khi đủ 27 phần.
- --qa: chỉ xuất bảng ảnh kiểm tra (2 khung/clip, đã áp cắt viền) vào <ra>/qa/.
"""
import json, os, re, subprocess, sys, zipfile, shutil, time
T0 = time.time()
from concurrent.futures import ThreadPoolExecutor
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
EDL = json.load(open(os.path.join(HERE, '..', 'flow', 'edl.json')))
srcs_arg, out = [s for s in sys.argv[1].split('|') if s], os.path.abspath(sys.argv[2])
QA = '--qa' in sys.argv
BUDGET = float(sys.argv[sys.argv.index('--budget') + 1]) if '--budget' in sys.argv else 1e9
JOBS = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 2
parts = None
if '--parts' in sys.argv:
    a, b = sys.argv[sys.argv.index('--parts') + 1].split('-'); parts = set(range(int(a), int(b) + 1))
os.makedirs(out, exist_ok=True)
clipdir = os.path.join(out, 'clips'); os.makedirs(clipdir, exist_ok=True)
fixdir = os.path.join(out, 'clips_fix'); os.makedirs(fixdir, exist_ok=True)
ids = [e[0] for e in EDL]
pat = re.compile(r'^(\d\d-[A-E]\d)(?:[^0-9A-Za-z].*)?\.mp4$')

def scan_dir(d, found):
    for b in sorted(os.listdir(d)):
        m = pat.match(b)
        if m and m.group(1) in ids and m.group(1) not in found: found[m.group(1)] = os.path.join(d, b)

def find_sources():
    found = {}
    scan_dir(fixdir, found)
    for src in srcs_arg:
        if src.lower().endswith('.zip'):
            z = zipfile.ZipFile(src)
            for n in z.namelist():
                b = os.path.basename(n); m = pat.match(b)
                if m and m.group(1) in ids and m.group(1) not in found:
                    dst = os.path.join(clipdir, m.group(1) + '.mp4')
                    if not os.path.exists(dst):
                        with z.open(n) as f, open(dst + '.part', 'wb') as g: shutil.copyfileobj(f, g)
                        os.rename(dst + '.part', dst)
                    found[m.group(1)] = dst
        elif os.path.isdir(src):
            for root, _, files in os.walk(src):
                if os.path.abspath(root) == os.path.abspath(fixdir): continue
                for b in sorted(files):
                    m = pat.match(b)
                    if m and m.group(1) in ids and m.group(1) not in found: found[m.group(1)] = os.path.join(root, b)
    scan_dir(clipdir, found)
    return found

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise SystemExit('ffmpeg lỗi: ' + ' '.join(cmd[:8]) + '\n' + r.stderr[-800:])
    return r

def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except: return 0.0

def wh(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], capture_output=True, text=True)
    w, h = r.stdout.strip().split(',')[:2]; return int(w), int(h)

THR = 22
def _border(M, W, H):
    rows = np.percentile(M, 99, axis=1); cols = np.percentile(M, 99, axis=0)
    def lead(a, cap):
        n = 0
        while n < cap and a[n] < THR: n += 1
        return n
    capv, caph = int(H * 0.07), int(W * 0.07)
    t, b = lead(rows, capv), lead(rows[::-1], capv)
    l, r_ = lead(cols, caph), lead(cols[::-1], caph)
    def diag(y0, x0, dy, dx):
        k = 0
        while k < 60:
            y, x = y0 + dy * k, x0 + dx * k
            if M[max(0, y - 1):y + 2, max(0, x - 1):x + 2].max() >= THR: break
            k += 1
        return k
    ks = [diag(t, l, 1, 1), diag(t, W - 1 - r_, 1, -1), diag(H - 1 - b, l, -1, 1), diag(H - 1 - b, W - 1 - r_, -1, -1)]
    kc = 0
    if min(ks) >= 3 and max(ks) <= 2 * min(ks) + 4:
        # khung bo góc thật: cách góc một đoạn dọc theo mép thì ảnh phải sáng (khác viền tối/vignette của cảnh đêm)
        d = 3 * max(ks) + 12
        pts = [(t + 1, l + d), (t + d, l + 1), (t + 1, W - 1 - r_ - d), (t + d, W - 2 - r_),
               (H - 2 - b, l + d), (H - 1 - b - d, l + 1), (H - 2 - b, W - 1 - r_ - d), (H - 1 - b - d, W - 2 - r_)]
        if all(M[y, x] >= THR for y, x in pts): kc = max(ks)
    return t, b, l, r_, kc

def detect_crop(path, keep):
    """Trả về [w,h,x,y] cắt bỏ viền đen / góc bo (lấy viền lớn nhất qua 5 khung), đã đưa về 16:9; None nếu không cần."""
    W, H = wh(path); res = []
    for f in (0.05, 0.25, 0.5, 0.75, 0.95):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{keep * f:.2f}', '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True)
        if len(r.stdout) != W * H: continue
        M = np.frombuffer(r.stdout, np.uint8).reshape(H, W)
        if M[H // 4:3 * H // 4, W // 4:3 * W // 4].mean() < 25: continue  # khung tối/đang mờ dần: bỏ qua
        res.append(_border(M, W, H))
    if not res: return None
    t, b, l, r_, kc = [max(v[i] for v in res) for i in range(5)]
    if max(t, b, l, r_) <= 1 and kc <= 1: return None
    pad = 2
    e = kc + pad if kc > 1 else 0
    x0 = l + (pad if l else 0) + e; x1 = W - r_ - (pad if r_ else 0) - e
    y0 = t + (pad if t else 0) + e; y1 = H - b - (pad if b else 0) - e
    w, h = x1 - x0, y1 - y0
    if w * 9 > h * 16:
        nw = int(h * 16 / 9) // 2 * 2; x0 += (w - nw) // 2; w = nw
    else:
        nh = int(w * 9 / 16) // 2 * 2; y0 += (h - nh) // 2; h = nh
    w, h = w // 2 * 2, h // 2 * 2
    if w < W * 0.82: return None  # nghi cảnh tối, không cắt
    return [w, h, x0, y0]

def csig(c): return 'n' if not c else 'c%dx%d+%d+%d' % tuple(c)

srcs = find_sources()
missing = [i for i in ids if i not in srcs]
print('tìm thấy', len(srcs), '/', len(ids), 'clip; thiếu:', missing[:20], flush=True)
cpath = os.path.join(out, 'crops2.json')
crops = json.load(open(cpath)) if os.path.exists(cpath) else {}
def crop_for(cid, keep):
    key = f'{cid}:{os.path.getsize(srcs[cid])}'
    if key not in crops: crops[key] = detect_crop(srcs[cid], keep)
    return crops[key]
def save_crops():
    json.dump(crops, open(cpath + '.tmp', 'w'), indent=0); os.rename(cpath + '.tmp', cpath)

BASE = 'fps=24,format=yuv420p'
def vf_for(c):
    if c: return f'crop={c[0]}:{c[1]}:{c[2]}:{c[3]},scale=1280:720:flags=lanczos,setsar=1,' + BASE
    return 'scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,' + BASE

if QA:
    qd = os.path.join(out, 'qa'); os.makedirs(qd, exist_ok=True)
    tmpd = os.path.join(os.path.expanduser('~'), 'qa_tmp'); os.makedirs(tmpd, exist_ok=True)
    for pno in sorted({e[1] for e in EDL}):
        if parts and pno not in parts: continue
        rows = [e for e in EDL if e[1] == pno and e[0] in srcs]
        frames = []
        for cid, _, dur, keep in rows:
            c = crop_for(cid, keep)
            for k, t in enumerate((0.3, keep * 0.6)):
                f = os.path.join(tmpd, f'{cid}_{k}.jpg')
                lab = cid + ('*' if c else '')
                run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.2f}', '-i', srcs[cid], '-frames:v', '1', '-vf',
                     vf_for(c).replace(',' + BASE, '') + f",scale=480:-2,drawtext=text='{lab}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6", f])
                frames.append(f)
        lst = os.path.join(tmpd, f'p{pno:02d}.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in frames))
        n = len(frames); cols = 4; rws = (n + cols - 1) // cols
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'tile={cols}x{rws}', '-frames:v', '1', os.path.join(qd, f'sheet_p{pno:02d}.jpg')])
        for f in frames: os.remove(f)
        save_crops(); print('qa', pno, n, flush=True)
    sys.exit(0)

segdir = os.path.join(out, 'seg'); os.makedirs(segdir, exist_ok=True)
def make_seg(job):
    cid, keep, fi, fo = job
    if time.time() - T0 > BUDGET and f'{cid}:{os.path.getsize(srcs[cid])}' not in crops: return None
    c = crop_for(cid, keep)
    seg = os.path.join(segdir, f'{cid}_{os.path.getsize(srcs[cid])}_{csig(c)}.mp4')
    if os.path.exists(seg): return seg
    if time.time() - T0 > BUDGET: return None
    vf = vf_for(c) + (f',fade=t=in:st=0:d={fi}' if fi else '') + (f',fade=t=out:st={keep - fo:.2f}:d={fo}' if fo else '')
    af = f'aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-18:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d={max(fi, 0.02)},afade=t=out:st={keep - max(fo, 0.03):.2f}:d={max(fo, 0.03)}'
    tmp = seg[:-4] + '.tmp.mp4'
    run(['ffmpeg', '-y', '-v', 'error', '-i', srcs[cid], '-t', f'{keep:.2f}', '-vf', vf, '-af', af, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-threads', '2',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-video_track_timescale', '24000', tmp])
    os.rename(tmp, seg)
    return seg

partfiles = []
for pno in sorted({e[1] for e in EDL}):
    rows = [e for e in EDL if e[1] == pno]
    pf = os.path.join(out, f'p{pno:02d}.mp4')
    if parts and pno not in parts:
        if os.path.exists(pf): partfiles.append(pf)
        continue
    if any(e[0] not in srcs for e in rows): print('phần', pno, 'còn thiếu clip:', [e[0] for e in rows if e[0] not in srcs], flush=True); continue
    jobs = []
    for n, (cid, _, dur, keep) in enumerate(rows):
        real = probe(srcs[cid]); keep = min(keep, real - 0.04) if real else keep
        fi = 0.35 if n == 0 else 0; fo = 0.35 if n == len(rows) - 1 else 0
        if cid == EDL[-1][0]: fo = 1.0
        jobs.append((cid, keep, fi, fo))
    with ThreadPoolExecutor(JOBS) as ex: segs = list(ex.map(make_seg, jobs))
    save_crops()
    if None in segs: print('phần', pno, 'hết giờ, còn', segs.count(None), 'đoạn', flush=True); continue
    body = ''.join(f"file '{s}'\n" for s in segs)
    lst = os.path.join(segdir, f'p{pno:02d}.txt')
    if os.path.exists(pf) and os.path.exists(lst) and open(lst).read() == body:
        partfiles.append(pf); continue
    open(lst, 'w').write(body)
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', pf + '.tmp.mp4'])
    os.rename(pf + '.tmp.mp4', pf)
    partfiles.append(pf); print('phần', pno, len(segs), 'clip', round(probe(pf), 1), 's', flush=True)
if len(partfiles) == 27:
    body = ''.join(f"file '{p}'\n" for p in partfiles)
    lst = os.path.join(out, 'full.txt'); ff = os.path.join(out, 'BaMuoiNamORe_full.mp4')
    stale = not os.path.exists(ff) or any(os.path.getmtime(p) > os.path.getmtime(ff) for p in partfiles)
    if stale:
        open(lst, 'w').write(body)
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', ff + '.tmp.mp4'])
        os.rename(ff + '.tmp.mp4', ff)
    print('PHIM', round(probe(ff) / 60, 2), 'phút', ff, flush=True)
else:
    print('đủ', len(partfiles), '/27 phần', flush=True)
