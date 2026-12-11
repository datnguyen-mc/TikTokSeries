# -*- coding: utf-8 -*-
"""Đóng gói lệnh quay riêng từng clip thành dữ liệu gọn cho bộ chạy trong trình duyệt (fx.js)."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse, core2 as C
R = parse.R
m = json.load(open(f'{R}/flow/manifest.json', encoding='utf-8'))
D = {'S': [], 'B': [], 'N': []}
def key(kind, txt):
    L = D[kind]
    if txt not in L: L.append(txt)
    return L.index(txt)
jobs = []
for c in m:
    sec = c['solo'].split('\n\n')
    head, sset, ppl, blk, cam, act, dlg, snd, end, avoid = sec
    assert head.startswith('One continuous') and sset.startswith('SET:') and blk.startswith('BLOCKING:') and cam.startswith('CAMERA:') and avoid.startswith('AVOID:')
    mem = C.SOLO_MEMORY in head
    mpos = re.match(r'BLOCKING: (.*?)\.(?: (.*))?$', blk, re.S)
    pos, extra = mpos.group(1), (mpos.group(2) or '')
    v = int(avoid == 'AVOID: ' + C.SOLO_AVOID_P)
    j = dict(id=c['id'], d=c['dur'], r=c['srefs'], m=int(mem), s=key('S', sset), b=key('B', pos), x=extra, p=ppl, c=cam[8:], a=act[8:], g=dlg, n=key('N', snd), v=v)
    # dựng lại để chắc khớp từng ký tự
    def build(j):
        h = f"One continuous {j['d']}-second shot, 16:9, a single unbroken take, no cuts. {C.SOLO_LOOK}" + (' ' + C.SOLO_MEMORY if j['m'] else '')
        bl = 'BLOCKING: ' + D['B'][j['b']] + '.' + (' ' + j['x'] if j['x'] else '')
        return '\n\n'.join([h, D['S'][j['s']], j['p'], bl, 'CAMERA: ' + j['c'], 'ACTION: ' + j['a'], j['g'], D['N'][j['n']],
                            'END: everyone holds pose and expression, mouths closed, for the final half second.', 'AVOID: ' + (C.SOLO_AVOID_P if j['v'] else C.SOLO_AVOID)])
    assert build(j) == c['solo'], c['id']
    jobs.append(j)
os.makedirs(f'{R}/flow/fx', exist_ok=True)
json.dump(dict(look=C.SOLO_LOOK, mem=C.SOLO_MEMORY, avoid=C.SOLO_AVOID, avoidP=C.SOLO_AVOID_P, **D), open(f'{R}/flow/fx/dict.json', 'w', encoding='utf-8'), ensure_ascii=False)
for n in sorted({c['part'] for c in m}):
    pj = [j for j in jobs if int(j['id'][:2]) == n]
    json.dump(pj, open(f'{R}/flow/fx/p{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False)
tot = sum(len(json.dumps(j, ensure_ascii=False)) for j in jobs)
print('jobs', len(jobs), 'chars', tot, 'avg', tot // len(jobs), 'dict', len(json.dumps(D, ensure_ascii=False)), {k: len(v) for k, v in D.items()})
