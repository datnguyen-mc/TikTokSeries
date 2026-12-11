# Gán mỗi file bridge (tên bất kỳ) vào đúng cặp (a->b) bằng so khớp khung đầu/cuối với F<a>/S<b>.
import json, os, re, subprocess, sys, time, zipfile
import numpy as np
T0 = time.time()
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'dung'); BUD = float(sys.argv[sys.argv.index('--budget')+1]) if '--budget' in sys.argv else 150
J = json.load(open(os.path.join(ROOT, 'flow', 'fix', 'bridges_jobs.json')))
srcs = {}
for d in ('clips', 'clips_fix'):
    for f in os.listdir(os.path.join(D, d)):
        m = re.match(r'^(\d\d-[A-E]\d)\.mp4$', f)
        if m: srcs[m.group(1)] = os.path.join(D, d, f)
W, H = 64, 36
def thumb(path, t, sseof=False):
    cmd = ['ffmpeg', '-v', 'error'] + (['-sseof', str(t)] if sseof else ['-ss', str(t)]) + ['-i', path, '-frames:v', '1', '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-']
    b = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).astype(np.float32) if len(b) == W*H else None
refp = os.path.join(D, 'qa', 'bridge_ref.npz')
ref = dict(np.load(refp)) if os.path.exists(refp) else {}
for a, b, t, snd in J:
    if time.time() - T0 > BUD: break
    if 'F'+a not in ref:
        x = thumb(srcs[a], t)
        if x is not None: ref['F'+a] = x
    if 'S'+b not in ref:
        x = thumb(srcs[b], 0.05)
        if x is not None: ref['S'+b] = x
np.savez(refp, **ref)
need = sum(('F'+a not in ref) + ('S'+b not in ref) for a, b, t, s in J)
print('ref', len(ref), 'missing', need)
if need or '--match' not in sys.argv: sys.exit(0)
raw = sys.argv[sys.argv.index('--match')+1]
mp = os.path.join(D, 'qa', 'bridge_map.json'); M = json.load(open(mp)) if os.path.exists(mp) else {}
out = os.path.join(D, 'bridges'); os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir(raw)):
    if not f.endswith('.mp4') or f in M: continue
    if time.time() - T0 > BUD: print('budget'); break
    p = os.path.join(raw, f)
    x0, x1 = thumb(p, 0.04), thumb(p, -0.1, sseof=True)
    if x0 is None or x1 is None: M[f] = {'err': 'decode'}; continue
    sc = sorted(((np.mean((x0-ref['F'+a])**2) + np.mean((x1-ref['S'+b])**2)) / 2, a, b) for a, b, t, s in J)
    best, a, b = sc[0]; second = sc[1][0]
    hint = re.match(r'^b(\d\d-[A-E]\d)_', f); hint = hint.group(1) if hint else None
    m0 = float(np.mean((x0-ref['F'+a])**2)); m1 = float(np.mean((x1-ref['S'+b])**2))
    M[f] = {'a': a, 'mse': round(float(best), 1) if max(m0, m1) < 400 else 9999, 'm0': round(m0, 1), 'm1': round(m1, 1), 'next': round(float(second), 1), 'hint': hint}
json.dump(M, open(mp, 'w'), indent=0)
# chọn file tốt nhất cho mỗi a, ghi vào bridges/<a>.mp4 (copy qua tmp + rename)
best = {}
for f, r in M.items():
    if 'a' in r and r['mse'] < 900 and (r['a'] not in best or r['mse'] < M[best[r['a']]]['mse']): best[r['a']] = f
import shutil
n = 0
for a, f in best.items():
    dst = os.path.join(out, a + '.mp4'); srcf = os.path.join(raw, f)
    if os.path.exists(dst) and os.path.getsize(dst) == os.path.getsize(srcf): continue
    tmp = os.path.join(out, '.tmp_' + a + '.mp4'); shutil.copyfile(srcf, tmp); os.rename(tmp, dst); n += 1
bad = {f: r for f, r in M.items() if 'a' in r and (r['hint'] and r['hint'] != r['a'] or r['mse'] >= 900)}
print('mapped', len(best), 'new', n, 'mismatch/weak', json.dumps(bad))
