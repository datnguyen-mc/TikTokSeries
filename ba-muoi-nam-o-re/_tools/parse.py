# -*- coding: utf-8 -*-
"""Đọc KICH_BAN.md thành danh sách nhịp (beat) để chia clip. Một nguồn duy nhất cho lời thoại."""
import re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPK = {'KHIÊM': 'Khiem', 'THỤC': 'Thuc', 'CỤ ĐOAN': 'Doan', 'VƯỢNG': 'Vuong', 'DIỆU': 'Dieu', 'BÁCH': 'Bach', 'BÉ BÁCH': 'BachNho',
       'CHÂU': 'Chau', 'ÔNG TƯỜNG': 'Tuong', 'CỤ CHÍNH': 'Chinh', 'THỢ ẢNH': 'ThoAnh'}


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
            if l.startswith('**'): raise SystemExit(f'Không nhận ra người nói: {l[:60]}')
            beats.append(dict(k='act', vi=l))
        out.append(dict(num=int(num), title=title.strip(), meta=meta, beats=beats))
    return out


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    RATE = {'Khiem': 3.2, 'Thuc': 3.4, 'Doan': 2.9, 'Vuong': 3.6, 'Dieu': 3.9, 'Bach': 3.7, 'BachNho': 3.5, 'Chau': 3.5, 'Tuong': 3.3, 'Chinh': 2.8, 'ThoAnh': 3.9}
    syl = lambda t: len([w for w in re.split(r'\s+', re.sub(r"[^\w'À-ỹ\s]", ' ', t)) if w])
    tl = tb = tsp = 0; mx = []
    for p in parts():
        L = [b for b in p['beats'] if b['k'] == 'line']; B = [b for b in p['beats'] if b['k'] != 'line']
        sp = sum(syl(b['vi']) / RATE[b['who']] for b in L); est = sp + 1.2 * len(L) + 4 * len(B)
        tl += len(L); tb += len(B); tsp += sp
        mx += [(syl(b['vi']), p['num'], b['who'], b['vi'][:40]) for b in L if syl(b['vi']) > 24]
        print(f"P{p['num']:02d} {p['title'][:28]:28s} thoại {len(L):2d} nhịp {len(B):2d} ước {est/60:.2f} phút")
    print(f'TỔNG thoại {tl} · nhịp khác {tb} · lời nói {tsp/60:.1f} phút · ước sau dựng {(tsp + 1.2*tl + 4*tb)/60:.1f} phút')
    print('câu dài >24 âm tiết:', mx)
