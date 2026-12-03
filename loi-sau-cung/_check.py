import re, sys
from pathlib import Path
root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
txt = (root / 'KICH_BAN.md').read_text(encoding='utf-8')
NOT_SPEAKERS = {'CHÈN', 'THẺ CHỮ', 'THẺ KẾT', 'THẺ MỞ ĐẦU', 'TÊN PHIM'}
# tag -> (base age at Năm 0, min, max)
AGE = {'@Tin19': (19, 19, 23), '@Tin35': (19, 32, 37), '@Tin42': (19, 39, 44), '@Tin46': (19, 45, 46),
       '@Me46': (46, 46, 50), '@Me63': (46, 62, 64), '@Me72': (46, 70, 73),
       '@Thu22': (19, 22, 23), '@Thu36': (19, 32, 40), '@Thu44': (19, 42, 46),
       '@Tuan22': (19, 22, 23), '@Tuan35': (19, 34, 36), '@An20': (-5, 18, 22),
       '@CoHanh': (42, 64, 69), '@Khoa': (-4, 18, 22), '@Kha': (30, 50, 54), '@BaHai': (45, 62, 70),
       '@Mai': (6, 23, 23), '@OngTu': (60, 60, 60), '@Lam': (7, 28, 28), '@LuatSu': (32, 58, 59)}
BANNED = ['Hòa Bình', 'Hoà Bình', 'Shark', 'PeaceSoft', 'NextTech', 'Ngân Lượng', 'Vimo', 'mPOS', 'FastGo',
          'BoxMe', 'AntEx', 'Antex', 'Pips', 'Phó Đức Nam', 'Phương Oanh', 'Lan Hương', 'VTV', 'Thương vụ', 'Nguyễn']
BRANDS = ['Bitcoin', 'Facebook', 'Zalo', 'MoMo', 'Momo', 'VNPay', 'YouTube', 'TikTok', 'Google']
CITY = ['Hà Nội', 'Sài Gòn', 'Hồ Chí Minh', 'Hải Phòng', 'Đà Nẵng', 'Nam Định', 'Thái Bình']
scenes = re.split(r'(?m)^## CẢNH ', txt)[1:]
total, issues, code_tag, acts = 0, [], {}, {}
print(f"{'#':>2} {'tên':<22}{'dài':>5}{'thoại':>7}{'tỉ lệ':>7}{'câu':>5}{'max':>5}  năm")
for sc in scenes:
    head = sc.split('\n', 1)[0].strip()
    num, title = head.split(' · ', 1)
    body = sc.split('\n# ', 1)[0]
    m = re.search(r'\*\*Thời lượng:\*\* (\d+):(\d{2})', body)
    dur = int(m.group(1)) * 60 + int(m.group(2)); total += dur
    years = [int(y) for y in re.findall(r'Năm (\d+)', re.search(r'\*\*Thời điểm:\*\*(.*)', body).group(1))]
    lines = [(n, t) for n, t in re.findall(r'(?m)^\*\*([^*]+)\*\*(?: \*\([^)]*\)\*)?: (.+)$', body)
             if n.isupper() and n not in NOT_SPEAKERS]
    syl = [len(re.sub(r'[^\w\s]', ' ', t).split()) for n, t in lines]
    speech = sum(s / 3.2 + 0.5 for s in syl)
    ratio = speech / dur
    mx = max(syl) if syl else 0
    print(f"{num:>2} {title[:21]:<22}{dur:>5}{speech:>7.0f}{ratio:>7.0%}{len(lines):>5}{mx:>5}  {years}")
    if ratio > 0.80: issues.append(f'{num}: thoại chiếm {ratio:.0%} thời lượng')
    for (n, t), s in zip(lines, syl):
        if s > 20: issues.append(f'{num}: câu {s} âm tiết — {n}: {t[:60]}')
        for c in CITY:
            if c in t: issues.append(f'{num}: tên thành phố trong thoại: {c}')
    if '▶ Treo' not in body: issues.append(f'{num}: thiếu câu treo')
    for tag, code in re.findall(r'`(@\w+)` \[(\w+)\]', body):
        if code in code_tag and code_tag[code] != tag: issues.append(f'{num}: mã {code} dùng cho {tag} và {code_tag[code]}')
        code_tag.setdefault(code, tag)
    for tag in set(re.findall(r'`(@\w+)`', body)):
        if tag not in AGE: issues.append(f'{num}: tag lạ {tag}'); continue
        base, lo, hi = AGE[tag]
        ages = [base + y for y in years]
        if not any(lo <= a <= hi for a in ages): issues.append(f'{num}: {tag} tuổi {ages} ngoài khoảng {lo}-{hi}')
        if min(ages) < 18: issues.append(f'{num}: {tag} DƯỚI 18 TUỔI ({ages})')
for b in BANNED:
    for f in root.glob('*.md'):
        if b in f.read_text(encoding='utf-8'): issues.append(f'{f.name}: có từ cấm "{b}"')
for b in BRANDS:
    if b in txt: issues.append(f'KICH_BAN.md: có thương hiệu "{b}"')
print(f'\nTỔNG: {total} giây = {total//60}:{total%60:02d}  (~{round(total/5.5)} shot)')
print('Mã bộ đồ:', ', '.join(f'{c}={t}' for c, t in sorted(code_tag.items())))
print('\nVẤN ĐỀ:' if issues else '\nKhông có vấn đề.'); [print(' -', i) for i in issues]
