# -*- coding: utf-8 -*-
"""Kiểm tra độc lập bộ lệnh đã ghi (đọc manifest.json, so ngược với KICH_BAN.md)."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse, core2 as C
m = json.load(open(f'{parse.R}/flow/manifest.json', encoding='utf-8'))
bad = []
# 1. thoại: đủ, đúng người, đúng thứ tự
for p in parse.parts():
    M = [(l['who'], l['vi']) for c in m if c['part'] == p['num'] for l in c['lines']]
    ptr = 0
    for b in p['beats']:
        if b['k'] != 'line': continue
        acc = ''; ok = False
        while ptr < len(M):
            w, vi = M[ptr]
            cand = (acc + ' ' + vi).strip()
            if w == b['who'] and b['vi'].startswith(cand):
                acc = cand; ptr += 1
                if acc == b['vi']: ok = True; break
            elif acc: break
            else: ptr += 1
        if not ok: bad.append(f"P{p['num']} thiếu hoặc lệch thứ tự: {b['who']}: {b['vi'][:40]}")
# 2. cấu trúc chuỗi
ch = {}
for c in m: ch.setdefault(c['chain'], []).append(c)
for k, v in ch.items():
    if v[0]['mode'] != 'BASE' or any(x['mode'] == 'BASE' for x in v[1:]): bad.append(f'{k}: sai cấu trúc gốc/kéo dài')
    tot = 0
    for i, x in enumerate(v):
        if not 5 <= x['dur'] <= 10: bad.append(f"{x['id']}: {x['dur']}s")
        if i and tot >= 30: bad.append(f"{x['id']}: nguồn đã {tot}s")
        tot += x['dur']
    if tot > 40: bad.append(f'{k}: {tot}s')
# 3. từng lệnh
for c in m:
    P = c['prompt']
    if len(c['refs']) > (5 if c['mode'] == 'BASE' else 3) or not c['refs']: bad.append(f"{c['id']}: số ảnh {len(c['refs'])}")
    for r in c['refs']:
        if r not in P: bad.append(f"{c['id']}: ảnh {r} không được nhắc trong lệnh")
    if '"' in P: bad.append(f"{c['id']}: lệnh còn dấu ngoặc kép")
    if re.search(r'\bNone\b(?!\. Every mouth)', P) or '{' in P or '}' in P: bad.append(f"{c['id']}: lệnh có chữ lạ")
    for l in c['lines']:
        if P.count(f': {l["vi"]}\n') != 1: bad.append(f"{c['id']}: câu thoại không xuất hiện đúng một lần")
        if l['t1'] > c['dur'] - 0.9: bad.append(f"{c['id']}: thoại kết thúc {l['t1']}s sát cuối clip {c['dur']}s")
    tags = set(re.findall(r'@(\w+)', P.split('[ACTION]')[1].split('[DIALOGUE]')[0]))
    for t in tags - set(c.get('tags', c['who'])):
        seg = P.split('[ACTION]')[1].split('[DIALOGUE]')[0]
        if not re.search(rf'@{t}\b[^.]*\((off-screen|out of frame)|@{t} (has left|has gone)|@{t}\'s (hand|eyes|foot|arm)', seg): bad.append(f"{c['id']}: nhắc @{t} trong hành động nhưng không có trong khung")
    if re.search(r'\b(nợ|vay)\b|\d+ ?(triệu|nghìn|tỷ|đồng)', ' '.join(l['vi'] for l in c['lines'])): bad.append(f"{c['id']}: thoại có chữ dễ bị chặn")
# 4. không có địa danh cụ thể, cả trong kịch bản lẫn lệnh
for c in m:
    for P in [c['prompt']] + ([c['alt']] if c.get('alt') else []):
        g = C.PLACE_NAMES.search(P)
        if g: bad.append(f"{c['id']}: có địa danh cụ thể \"{g.group(0)}\"")
g = C.PLACE_NAMES.search(open(f'{parse.R}/KICH_BAN.md', encoding='utf-8').read())
if g: bad.append(f'KICH_BAN.md: có địa danh cụ thể "{g.group(0)}"')
print('clip', len(m), '· chuỗi', len(ch), '· lỗi', len(bad)); [print('  ✗', b) for b in bad]
# 4. dòng trạng thái theo thời gian (để soát bằng mắt)
if '-v' in sys.argv:
    last = {}
    for c in m:
        if c['tl'] != 'now': continue
        for w in c['who']:
            s = re.search(rf'- @{w} = [^\n]*?right now: ([^\n]*?)\. (Attached|No image)', c['prompt'])
            s = s.group(1) if s else '—'
            if last.get(w) != s: print(f"  {c['id']} {w}: {s}"); last[w] = s
