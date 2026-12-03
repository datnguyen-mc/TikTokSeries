# -*- coding: utf-8 -*-
"""Rà giấy tự động cho data.py: tag trong prompt khớp người trong shot, tuổi theo Năm, câu thoại dài, từ cấm, tổng thời lượng."""
import re, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data
from build import timeline, shot_secs
P, O, S = data.PEOPLE, data.OUTFITS, data.S
AGE = {'Tin19': (19, 19, 23), 'Tin35': (19, 32, 37), 'Tin42': (19, 39, 44), 'Tin46': (19, 45, 46), 'Thu22': (19, 22, 23), 'Thu36': (19, 32, 40), 'Thu44': (19, 42, 46),
       'Me46': (46, 46, 50), 'Me63': (46, 62, 64), 'Me72': (46, 70, 73), 'Tuan22': (19, 22, 23), 'Tuan35': (19, 34, 36), 'An20': (-5, 18, 22), 'Khoa': (-4, 18, 22),
       'CoHanh': (42, 63, 69), 'Kha': (30, 50, 54), 'BaHai': (45, 68, 72), 'Mai': (6, 23, 23), 'OngTu': (60, 60, 60), 'Lam': (7, 28, 28), 'LuatSu': (32, 57, 59)}
BAN = ['Hòa Bình', 'Shark', 'PeaceSoft', 'NextTech', 'Ngân Lượng', 'Vimo', 'AntEx', 'Pips', 'Phó Đức Nam', 'Phương Oanh', 'Lan Hương', 'VTV', 'Hà Nội', 'Sài Gòn', 'Bitcoin', 'Nguyễn']
iss = []; tot = 0
for sc in S:
    years = [int(y) for y in re.findall(r'Năm (\d+)', sc['when'])]
    secs_sc = 0
    for i, sh in enumerate(sc['shots'], 1):
        sid = f"{sc['num']}-{i:02d}"; name, mins, codes, cam, act, lines, extra, vi = sh
        tl = timeline(lines); secs = shot_secs(mins, tl); secs_sc += secs
        people = {O[c][0] if c in O else c for c in codes}
        for t in set(re.findall(r'@(\w+)', cam + ' ' + act)):
            if t not in people: iss.append(f'{sid}: prompt nhắc @{t} nhưng shot không có ({",".join(codes)})')
        for c in codes:
            p = O[c][0] if c in O else c
            if p in AGE and years:
                b, lo, hi = AGE[p]; ages = [b + y for y in years]
                if not any(lo <= a <= hi for a in ages): iss.append(f'{sid}: {p} tuổi {ages} ngoài {lo}-{hi}')
                if min(ages) < 18: iss.append(f'{sid}: {p} DƯỚI 18')
        for ln in lines:
            n = len(re.sub(r"[^\w\s]", " ", ln[1]).split())
            if n > 20: iss.append(f'{sid}: câu {n} âm tiết: {ln[1][:50]}')
            for b in BAN:
                if b in ln[1]: iss.append(f'{sid}: từ cấm trong thoại: {b}')
        if secs > 10: iss.append(f'{sid}: shot dài {secs}s')
    tot += secs_sc
    print(f"{sc['num']} {sc['title'][:24]:<24} {len(sc['shots']):>3} shot {secs_sc:>4}s")
print(f'TỔNG {len(S)} cảnh, {sum(len(s["shots"]) for s in S)} shot, {tot}s = {tot//60}:{tot%60:02d}')
print('\n'.join(iss) if iss else 'Không có lỗi.')
