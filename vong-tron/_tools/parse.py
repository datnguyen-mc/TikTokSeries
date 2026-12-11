# -*- coding: utf-8 -*-
"""Đọc KICH_BAN.md thành danh sách nhịp (beat) để chia clip. Một nguồn duy nhất cho lời thoại."""
import re, os
R = os.path.expanduser('~/mnt/TikTokSeries/vong-tron')
SPK = {'DIỄM': 'Diem', 'HÀ': 'Ha', 'THỊNH': 'Thinh', 'NGÂN': 'Ngan', 'BẢO': 'Bao', 'BÀ NỘI': 'BaNoi', 'TÚ': 'Tu', 'LỘC': 'Loc', 'GIỌNG CON GÁI': 'CoGai'}


def parts():
    s = open(f'{R}/KICH_BAN.md', encoding='utf-8').read()
    body = re.split(r'\n## PHẦN ', s)[1:]
    body[-1] = body[-1].split('\n---')[0]
    out = []
    for b in body:
        head, *rest = b.split('\n')
        num, title = head.split(' · ', 1)
        meta = ''
        beats = []
        for l in rest:
            l = l.strip()
            if not l: continue
            if l.startswith('*') and not l.startswith('**'):
                meta = l.strip('*'); continue
            m = re.match(r'\*\*(Móc|Câu treo|Hết):\*\*\s*(.*)', l)
            if m:
                kind = {'Móc': 'hook', 'Câu treo': 'cliff', 'Hết': 'cliff'}[m.group(1)]
                beats.append(dict(k=kind, vi=m.group(2))); continue
            m = re.match(r'\*\*([A-ZÀ-Ỹ ]+?)(:)?\*\*\s*(\((.*?)\))?:?\s*(.*)', l)
            if m and m.group(1) in SPK:
                beats.append(dict(k='line', who=SPK[m.group(1)], note=m.group(4) or '', vi=m.group(5).strip())); continue
            beats.append(dict(k='act', vi=l))
        out.append(dict(num=int(num), title=title.strip(), meta=meta, beats=beats))
    return out


if __name__ == '__main__':
    n = 0
    for p in parts():
        print(f"\n## P{p['num']} {p['title']} | {p['meta']}")
        for i, b in enumerate(p['beats']):
            if b['k'] == 'line': n += 1
            else: print(f"  {i:2d} {b['k'][0].upper()} {b['vi']}")
    print('\ndòng thoại:', n)
