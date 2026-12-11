#!/usr/bin/env python3
"""Dựng bản mượt (v2) của Ba Mươi Năm Ở Rể.
Dùng: python3 dung2.py <thư_mục_dung> [--parts 1-27] [--budget 140] [--jobs 2]
Khác dung.py:
- Nguồn ưu tiên: clips_chain/ (bản nối khung) > clips_fix/ > clips/.
- flow/chain.json: danh sách clip được tạo từ khung cuối của clip trước. Với cặp nối:
  clip trước giữ trọn tới khung cuối, clip sau bỏ khung đầu (trùng) -> hình liền mạch.
- Hình: mỗi clip một đoạn video không tiếng (seg2/). Tiếng dựng riêng cho cả phần:
  mỗi clip giữ thêm đuôi tiếng (tối đa 0.3 s) chạy ngầm dưới đầu clip sau rồi tắt dần,
  clip sau vào tiếng mềm -> không còn hụt/giật tiếng nền ở điểm cắt.
- Chuyển phần: mờ đen 0.5 s ra/vào (hình và tiếng cùng lúc).
- Ra <dung>/v2/pNN.mp4 và <dung>/BaMuoiNamORe_full.mp4 (ghi đè bản cũ khi đủ 27 phần).
"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
EDL = json.load(open(os.path.join(ROOT, 'flow', 'edl.json')))
CH = set(json.load(open(os.path.join(ROOT, 'flow', 'chain.json')))) if os.path.exists(os.path.join(ROOT, 'flow', 'chain.json')) else set()
out = os.path.abspath(sys.argv[1])
BR = {}
bd = os.path.join(out, 'bridges')
if os.path.isdir(bd):
    for b in os.listdir(bd):
        m = re.match(r'^(\d\d-[A-E]\d)\.mp4$', b)
        if m: BR[m.group(1)] = os.path.join(bd, b)
BSPEED = 2.0
BT = {a: t for a, b, t, snd in json.load(open(os.path.join(ROOT, 'flow', 'fix', 'bridges_jobs.json')))} if os.path.exists(os.path.join(ROOT, 'flow', 'fix', 'bridges_jobs.json')) else {}
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
BUDGET = arg('--budget', 1e9); JOBS = arg('--jobs', 2)
parts = None
if '--parts' in sys.argv:
    a, b = sys.argv[sys.argv.index('--parts') + 1].split('-'); parts = set(range(int(a), int(b) + 1))
FPS = 24; FR = 1 / FPS
pat = re.compile(r'^(\d\d-[A-E]\d)\.mp4$')
srcs = {}
for d in ('clips', 'clips_fix', 'clips_chain'):
    p = os.path.join(out, d)
    if os.path.isdir(p):
        for b in os.listdir(p):
            m = pat.match(b)
            if m: srcs[m.group(1)] = os.path.join(p, b)
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise SystemExit('ffmpeg lỗi: ' + ' '.join(cmd[:8]) + '\n' + r.stderr[-1200:])
    return r
def probe(p, what='format=duration', sel=None):
    c = ['ffprobe', '-v', 'error'] + (['-select_streams', sel] if sel else []) + ['-show_entries', what, '-of', 'csv=p=0', p]
    try: return float(subprocess.run(c, capture_output=True, text=True).stdout.strip().split('\n')[0])
    except: return 0.0
crops = json.load(open(os.path.join(out, 'crops2.json')))
# hàm dò viền lấy từ dung.py (dùng chung bộ nhớ crops2.json)
src = open(os.path.join(HERE, 'dung.py')).read()
ns = {'np': np, 'subprocess': subprocess}
exec(src[src.index('THR = 22'):src.index('def csig')], ns)
def wh(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], capture_output=True, text=True)
    w, h = r.stdout.strip().split(',')[:2]; return int(w), int(h)
ns['detect_crop'].__globals__['wh'] = wh
def crop_for(cid, keep):
    key = f'{cid}:{os.path.getsize(srcs[cid])}'
    if key not in crops: crops[key] = ns['detect_crop'](srcs[cid], keep)
    return crops[key]
BASE = 'fps=24,format=yuv420p'
def vf_for(c):
    if c: return f'crop={c[0]}:{c[1]}:{c[2]}:{c[3]},scale=1280:720:flags=lanczos,setsar=1,' + BASE
    return 'scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,' + BASE
ids = [e[0] for e in EDL]
def plan(pno):
    rows = [e for e in EDL if e[1] == pno]; P = []
    for n, (cid, _, dur, keep) in enumerate(rows):
        real = probe(srcs[cid])
        nxt = rows[n + 1][0] if n + 1 < len(rows) else None
        ss = FR if cid in CH else 0.0                      # bỏ khung đầu trùng
        end = real - FR if (nxt in CH) else min(keep, real - 0.04)   # giữ tới khung cuối nếu clip sau nối khung
        prevb = n > 0 and rows[n - 1][0] in BR
        if prevb: ss = FR                                   # khung đầu trùng khung cuối cầu nối
        if cid in BR and nxt: end = min(BT[cid], real - FR) if cid in BT else real - FR   # cắt đúng khung đã dùng làm đầu cầu nối
        P.append(dict(cid=cid, ss=ss, end=end, real=real, first=n == 0, last=n == len(rows) - 1, src=srcs[cid], br=False))
        if cid in BR and nxt:
            br = probe(BR[cid])
            P.append(dict(cid='b' + cid, ss=FR, end=br - FR, real=br, first=False, last=False, src=BR[cid], br=True,
                          ca=crop_for(cid, end), cb=crop_for(nxt, probe(srcs[nxt]))))
    for i in range(len(P) - 1):
        if not P[i]['br'] and not P[i + 1]['br']: P[i]['dout'] = True; P[i + 1]['din'] = True   # nối cứng (đổi bối cảnh) -> nháy đen ngắn
    for c in P:
        if c['br']: c['tc'] = bridge_cut(c['src'], c['ss'], c['end'])
    return P
BCP = os.path.join(out, 'qa', 'bridge_cuts.json'); BCUT = json.load(open(BCP)) if os.path.exists(BCP) else {}
def bridge_cut(pth, ss, end):
    key = f'{os.path.basename(pth)}:{os.path.getsize(pth)}'
    if key not in BCUT:
        b = subprocess.run(['ffmpeg', '-v', 'error', '-i', pth, '-vf', 'scale=160:90,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
        a = np.frombuffer(b, np.uint8).reshape(-1, 90, 160).astype(np.float32); d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
        i = int(np.argmax(d)); nb = np.median(np.r_[d[max(0, i - 3):i], d[i + 1:i + 4]]) if len(d) > 2 else 0
        BCUT[key] = round((i + 1) / FPS, 4) if d[i] > 28 and d[i] > 2.2 * nb else None
        json.dump(BCUT, open(BCP + '.tmp', 'w')); os.rename(BCP + '.tmp', BCP)
    t = BCUT[key]
    return t - ss if t and (t - ss) > 0.5 and (end - t) > 0.5 else None
XD = 0.6   # hoà tan 0.6s nguồn = 0.3s sau khi tăng tốc 2x
DIP = 0.25
segdir = os.path.join(out, 'seg2'); os.makedirs(segdir, exist_ok=True)
def make_vseg(c):
    cid = c['cid']; c2 = None if c['br'] else crop_for(cid, c['end'])
    sp = BSPEED if c['br'] else 1.0
    tc = c.get('tc') if c['br'] else None
    nfr = max(1, round((c['end'] - c['ss'] - (XD if tc else 0)) * FPS / sp))
    seg = os.path.join(segdir, f"{cid}_{os.path.getsize(c['src'])}_{c['ss']:.3f}_{nfr}_{'z' if c.get('ca') or c.get('cb') else ''}{'f' if c['first'] else ''}{'l' if c['last'] else ''}{'x' if tc else ''}{'i' if c.get('din') else ''}{'o' if c.get('dout') else ''}.mp4")
    if os.path.exists(seg): return seg
    if time.time() - T0 > BUDGET: return None
    d = nfr / FPS
    if c['br'] and (c['ca'] or c['cb']):
        def zxy(cc): return (1280 / cc[0], cc[2], cc[3]) if cc else (1.0, 0, 0)
        (za, xa, ya), (zb, xb, yb) = zxy(c['ca']), zxy(c['cb']); N = max(1, nfr - 1)
        zp = (f"zoompan=z='{za:.5f}+({zb - za:.5f})*on/{N}':x='{xa}+({xb - xa})*on/{N}':y='{ya}+({yb - ya})*on/{N}':d=1:s=1280x720:fps=24,setsar=1,format=yuv420p")
        vf = f'setpts=PTS/{sp},fps=24,scale=1280:720,' + zp
    else:
        vf = (f'setpts=PTS/{sp},' if sp != 1 else '') + vf_for(c2)
    vf = vf + (',fade=t=in:st=0:d=0.5' if c['first'] else '') + (f',fade=t=out:st={d - 0.5:.3f}:d=0.5' if c['last'] else '')
    if c.get('din') and not c['first']: vf += f',fade=t=in:st=0:d={DIP}'
    if c.get('dout') and not c['last']: vf += f',fade=t=out:st={d - DIP:.3f}:d={DIP}'
    tmp = seg[:-4] + '.tmp.mp4'
    if tc:
        fc = (f"[0:v]split[x][y];[x]trim=end={tc:.4f},setpts=PTS-STARTPTS[a];[y]trim=start={tc:.4f},setpts=PTS-STARTPTS[b];"
              f"[a][b]xfade=transition=fade:duration={XD}:offset={tc - XD:.4f},{vf}[v]")
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f"{c['ss']:.3f}", '-i', c['src'], '-filter_complex', fc, '-map', '[v]', '-frames:v', str(nfr), '-an',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-threads', '2', '-video_track_timescale', '24000', tmp])
        os.rename(tmp, seg); return seg
    run(['ffmpeg', '-y', '-v', 'error', '-ss', f"{c['ss']:.3f}", '-i', c['src'], '-vf', vf, '-frames:v', str(nfr), '-an',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-threads', '2', '-video_track_timescale', '24000', tmp])
    os.rename(tmp, seg); return seg
TAIL = 0.30
def build_part(pno):
    P = plan(pno)
    with ThreadPoolExecutor(JOBS) as ex: segs = list(ex.map(make_vseg, P))
    if None in segs: return 'hết giờ'
    json.dump(crops, open(os.path.join(out, 'crops2.json.tmp'), 'w'), indent=0); os.rename(os.path.join(out, 'crops2.json.tmp'), os.path.join(out, 'crops2.json'))
    vd = os.path.join(out, 'v2'); os.makedirs(vd, exist_ok=True)
    lst = os.path.join(segdir, f'p{pno:02d}.txt'); open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    vonly = os.path.join(vd, f'p{pno:02d}.v.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vonly])
    # tiếng: mỗi clip đặt đúng thời điểm, kèm đuôi chạy ngầm dưới clip sau
    durs = [probe(s, 'stream=duration', 'v:0') for s in segs]
    starts = np.concatenate([[0], np.cumsum(durs)[:-1]])
    total = float(sum(durs)); ins = []; fl = []
    for k, (c, st, dd) in enumerate(zip(P, starts, durs)):
        ins += ['-ss', f"{c['ss']:.3f}", '-i', c['src']]
        tail = 0.0 if (c['last'] or c['br']) else max(0.0, min(TAIL, c['real'] - c['ss'] - dd * (BSPEED if c['br'] else 1) - 0.02))
        L = dd + tail
        fi = 0.5 if c['first'] else 0.06
        fo_d = 0.5 if c['last'] else max(0.06, tail)
        fo_st = L - fo_d
        pre = f"atempo={BSPEED},volume=0.6," if c['br'] else ''
        if c['br']: L = dd
        fl.append(f"[{k}:a]{pre}atrim=0:{L:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                  f"loudnorm=I=-18:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d={fi},afade=t=out:st={fo_st:.4f}:d={fo_d:.4f},"
                  f"adelay={int(round(st * 1000))}|{int(round(st * 1000))}[a{k}]")
    fl.append(''.join(f'[a{k}]' for k in range(len(P))) + f'amix=inputs={len(P)}:normalize=0:dropout_transition=0,atrim=0:{total:.4f}[aout]')
    pf = os.path.join(vd, f'p{pno:02d}.mp4')
    run(['ffmpeg', '-y', '-v', 'error', *ins, '-i', vonly, '-filter_complex', ';'.join(fl), '-map', f'{len(P)}:v', '-map', '[aout]',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', pf + '.tmp.mp4'])
    os.rename(pf + '.tmp.mp4', pf)
    return round(probe(pf), 2)
done = []
for pno in sorted({e[1] for e in EDL}):
    if parts and pno not in parts: continue
    if time.time() - T0 > BUDGET: print('hết giờ trước phần', pno, flush=True); break
    r = build_part(pno); print('phần', pno, r, flush=True)
vd = os.path.join(out, 'v2')
pf = [os.path.join(vd, f'p{n:02d}.mp4') for n in range(1, 28)]
if all(os.path.exists(p) for p in pf) and '--full' in sys.argv:
    lst = os.path.join(vd, 'full.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in pf))
    ff = os.path.join(out, 'BaMuoiNamORe_full.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', ff + '.tmp.mp4'])
    os.rename(ff + '.tmp.mp4', ff); print('PHIM', round(probe(ff) / 60, 2), 'phút', flush=True)
