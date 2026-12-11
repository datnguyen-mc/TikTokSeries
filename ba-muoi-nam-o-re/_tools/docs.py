# -*- coding: utf-8 -*-
"""Ghi hai tài liệu đi kèm bộ lệnh: ảnh tham chiếu (có lệnh tạo ảnh) và cách quay theo chuỗi."""
import json, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse, core2 as C
import chains as M

OUT = M.OUT
m = json.load(open(f'{OUT}/manifest.json', encoding='utf-8'))
use = Counter(r for c in m for r in c['refs'])
AGE_FROM = {'BachNho': 'Bach'}   # bé Bách tạo từ ảnh Bách lớn để giống nhau

STILL = ('standing in a natural relaxed pose, three-quarter angle, face clearly visible; soft natural window light, natural skin texture with pores, no retouching; '
         'plain mid-grey studio backdrop; shot on ARRI Alexa with an 85mm lens, fine film grain. No text, no logo.')

# ───── ảnh tham chiếu ─────
L = [f'# Ảnh tham chiếu — {C.TITLE}', '',
     f'{len(use)} ảnh. Tạo bằng công cụ ảnh trên Flow và đặt đúng tên như dưới đây, vì lệnh từng clip gọi ảnh theo tên. Con số trong ngoặc là số clip dùng ảnh đó.', '',
     'Thứ tự tạo: ảnh đầu của mỗi người (bộ đồ ngày mừng thọ) tạo từ mô tả. Bộ đồ khác của cùng người tạo từ ảnh đầu để giữ mặt. '
     'Bản trẻ hơn (năm 1996, 2007, 2009) cũng tạo từ ảnh đầu, đổi tuổi, để người xem nhận ra cùng một người. '
     'Ảnh ông Vượng không đeo đồng hồ; chiếc đồng hồ vàng do lệnh từng clip điều khiển (có từ đầu phim, tháo ra ở phần 19).', '',
     'Không ảnh nào có chữ, biển hiệu hay địa danh.', '', '## Nhân vật', '']
first = {}
for code, Lk in C.LOOKS.items():
    who, name, desc = Lk[0], Lk[1], Lk[2]
    if name not in use: continue
    young = len(Lk) > 3 and Lk[3]
    face = M.face_of(who, code)
    if who not in first and not young and who not in AGE_FROM:
        first[who] = name
        L += [f'### {name}  ({use[name]} clip)', '```',
              f'Cinematic full-body character still of a real film actor for a premium contemporary Vietnamese family drama: {face}, wearing {desc}; {STILL}', '```', '']
        continue
    base = first.get(who) or first.get(AGE_FROM.get(who, ''))
    if base and (young or who in AGE_FROM):
        L += [f'### {name}  ({use[name]} clip)  ← tạo từ ảnh "{base}"', '```',
              f'The same person as the attached image, but younger: {face}. Keep the same bone structure, eyes, nose and any mole or dimple so the audience recognises them. '
              f'Wearing {desc}; {STILL}', '```', '']
    elif base:
        L += [f'### {name}  ({use[name]} clip)  ← tạo từ ảnh "{base}"', '```',
              f'Keep exactly the same person, face, hair and body as the attached image. Now wearing {desc}. Same plain mid-grey studio backdrop, full body, three-quarter angle, soft natural light, fine film grain. No text, no logo.', '```', '']
    else:
        first.setdefault(who, name)
        L += [f'### {name}  ({use[name]} clip)', '```',
              f'Cinematic full-body character still of a real film actor for a premium contemporary Vietnamese family drama: {face}, wearing {desc}; {STILL}', '```', '']
L += ['## Bối cảnh (không có người)', '']
seen = set()
for key, (short, desc, name, snd, layout) in C.PLACE.items():
    if name in seen or name not in use: continue
    seen.add(name)
    L += [f'### {name}  ({use[name]} clip)', '```',
          f'Empty film set for a premium contemporary Vietnamese family drama, no people at all: {desc}. Wide 24mm view that shows the whole layout. {layout} '
          'Realistic and lived-in, natural colours, soft natural light, fine film grain, 16:9. No people, no text, no signs, no logos, no recognisable real place.', '```', '']
L += ['## Đạo cụ', '']
for pk, (name, desc) in C.PROPS.items():
    if name not in use: continue
    L += [f'### {name}  ({use[name]} clip)', '```',
          f'Still of a film prop: {desc}; standing upright against a dark wooden wall, soft window light, warm-neutral colours, fine film grain. No hands, no text, no logo.', '```', '']
open(f'{OUT}/00_ANH_THAM_CHIEU.md', 'w', encoding='utf-8').write('\n'.join(L))
nchar = sum(1 for k in use if not k.startswith(('Bối', 'Đạo')))

# ───── cách quay ─────
ch = {}
for c in m: ch.setdefault(c['chain'], []).append(c)
raw = sum(c['dur'] for c in m)
nb = sum(c['mode'] == 'BASE' for c in m); ncut = sum(c['mode'] == 'CUT' for c in m); nh = sum(c['mode'] == 'HOLD' for c in m)
nline = sum(1 for p in parse.parts() for b in p['beats'] if b['k'] == 'line')
nsay = sum(len(c['lines']) for c in m)
p1 = [c for c in m if c['part'] == 1]
kinds = sorted({c['mode'] for c in p1})
VNK = {'BASE': 'clip gốc', 'CUT': 'kéo dài cắt sang góc mới', 'HOLD': 'kéo dài giữ góc'}
T = f'''# Cách quay theo chuỗi — {C.TITLE}

Quay như phim Vòng Tròn: {len(ch)} chuỗi. Trong một chuỗi chỉ clip đầu tạo mới; các clip sau là Kéo dài (Extend) của chính clip trước, nên Flow đọc lại hình và tiếng vừa quay: mặt, tóc, quần áo, ánh sáng, đồ vật và giọng được mang sang thay vì dựng lại. Chỗ dễ lệch chỉ còn ở {len(ch)} điểm đầu chuỗi.

## Con số

{len(m)} clip trong {len(ch)} chuỗi: {nb} clip gốc, {ncut} lần kéo dài cắt sang góc mới, {nh} lần kéo dài giữ góc. Tổng {M.vn(raw)} giây quay ({M.vn(raw / 60, 1)} phút), ước sau dựng {M.vn(M.est(m) / 60, 1)} phút. Tín dụng ở 720p: {M.vn(raw)} × 3 = {M.vn(raw * 3)}, cộng khoảng 10% tạo lại là {M.vn(round(raw * 3.3, -1))}. Đủ {nline} câu thoại của kịch bản cộng các câu nói nằm trong Móc và Câu treo: {nsay} dòng thoại trong lệnh, mỗi câu đúng một lần.

## Luật đã áp vào mọi lệnh

1. Mỗi clip 5–10 giây, một góc máy, không cắt giữa clip. Đổi góc ở đúng khung đầu của lần kéo dài, nên chỗ cắt trùng ranh clip.
2. Một chuỗi dài tối đa 40 giây; trước mỗi lần kéo dài chuỗi phải còn dưới 30 giây. Hết giới hạn, đổi bối cảnh hoặc nhảy thời gian thì mở chuỗi mới.
3. Clip gốc kèm ảnh bối cảnh và tối đa hai người (hoặc một người và đạo cụ). Clip kéo dài kèm tối đa ba ảnh: người trong khung trước, còn chỗ thì thêm bối cảnh. Cảnh đông người (từ năm người) dùng mô tả ngắn để lệnh không quá dài.
4. Người nào nói thì mặt người đó ở trong khung. Giọng ngoài khung chỉ ở chỗ kịch bản ghi rõ: thợ ảnh nói từ sau máy, bà Diệu gọi vọng từ trong nhà, tiếng ông Vượng qua cánh cửa xưởng.
5. Mỗi bối cảnh có luật trái phải cố định (gian thờ: sập bên trái, cửa bếp bên phải; mâm cơm: mâm trên giữa nhà, mâm dưới bên phải cạnh cửa bếp; xưởng: bàn đục sau, cửa bên phải). Luật được chép vào từng lệnh.
6. Trạng thái chạy xuyên phim tự gắn vào từng lệnh: đồng hồ vàng của ông Vượng có từ sáng, tháo ra ở phần 19 và không đeo lại; bức Bách Hạc phủ khăn đỏ đến phần 11.
7. Động tác AI hay làm hỏng (ngồi xuống, quỳ, đứng dậy, khuỵu xuống ghế) giấu sau chỗ cắt: clip bắt đầu khi nhân vật đã ở tư thế đó. Không có cảnh đánh, xô đẩy; thoại không có số tiền, không có chữ nợ, vay.
8. Thoại lấy thẳng từ KICH_BAN.md bằng máy. Mỗi câu có mốc giây, kết thúc trước cuối clip ít nhất 0,9 giây; nửa giây cuối mọi người giữ nguyên, ngậm miệng, để lần kéo dài sau nối vào không cụt chữ.
9. Không chữ trên hình: giấy chia nhà, lá thư, ảnh thờ đều mờ, không đọc được. Hồi tưởng không chèn chữ năm; người xem nhận ra qua màu ký ức và gương mặt trẻ.
10. Không địa danh cụ thể: không tên tỉnh, thành, làng có thật trong thoại hay trong lệnh; lệnh còn dặn Flow tránh địa danh và công trình nổi tiếng. `audit.py` chặn nếu lọt.

## Thao tác trên Flow cho một chuỗi

1. Clip gốc (mã kết thúc bằng 1, ví dụ {p1[0]['id']}): chọn Gemini Omni 1.2 Flash, 720p, 16:9, chế độ Ingredients, đặt đúng số giây, kèm các ảnh ghi ở dòng "Ảnh", dán lệnh, tạo.
2. Xem clip gốc. Đạt thì mở chính clip đó, bấm Extend (Kéo dài), đặt số giây của clip kế, kèm ảnh, dán lệnh của clip kế. Lặp đến hết chuỗi.
3. Tải bản cuối của chuỗi (một file liền), đặt tên theo mã chuỗi, ví dụ BMNOR {p1[0]['chain']}.

Lệnh từng clip: `pNN/<mã>.txt`. Bản dán tay theo phần: `pNN/LENH_pNN.md`. Bản máy đọc: `manifest.json`. Bảng tổng: `BANG_CHUOI.md`.

## Kiểm sau mỗi chuỗi

So ranh từng clip với bảng: đúng số giây, cắt đúng chỗ ghi cắt; đủ câu, đúng người nói; đúng trái phải; đúng trạng thái đồ vật (đồng hồ, khăn phủ bức Bách Hạc, tờ giấy, hộp gỗ); không chữ, không phụ đề. Phần này Claude đo bằng máy như phim trước rồi mới nhận chuỗi.

## Khi một clip hỏng

Clip gốc hỏng thì tạo lại clip gốc. Một lần kéo dài hỏng thì làm lại từ clip trước nó, tối đa hai lần. Nếu lần kéo dài có cắt góc vẫn không chịu cắt hoặc cắt sai, dùng bản dự phòng `du-phong/pNN/<mã>_goc.txt` (cùng nội dung, viết thành clip gốc Ingredients), tạo nó như đầu một chuỗi mới rồi kéo dài tiếp.

## Quay thử trước khi chạy cả phim

Phần 1 có {', '.join(VNK[k] for k in kinds)} ({len(p1)} clip, {sum(c['dur'] for c in p1)} giây, {sum(c['dur'] for c in p1) * 3} tín dụng). Quay phần 1 trước, đo, chỉnh luật nếu cần, rồi mới chạy {len({c['part'] for c in m}) - 1} phần còn lại. Bộ lệnh sinh từ mã (`_tools/chains.py` và `s1.py`–`s4.py`), đổi một luật là cả {len(m)} lệnh đổi theo.
'''
open(f'{OUT}/CACH_QUAY_THEO_CHUOI.md', 'w', encoding='utf-8').write(T)
print(len(use), 'ảnh:', nchar, 'nhân vật,', len(seen), 'bối cảnh,', sum(1 for k in use if k.startswith('Đạo')), 'đạo cụ')
