# -*- coding: utf-8 -*-
"""Ghi hai tài liệu đi kèm bộ lệnh: danh sách ảnh tham chiếu (có lệnh tạo ảnh) và cách quay theo chuỗi."""
import json, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse, core2 as C
import chains as M

OUT = M.OUT
m = json.load(open(f'{OUT}/manifest.json', encoding='utf-8'))
use = Counter(r for c in m for r in c['refs'])

# ───── ảnh tham chiếu ─────
L = ['# Ảnh tham chiếu — Bố Nuôi Bồ, Bồ Nuôi Con Trai', '',
     f'{len(use)} ảnh, tạo bằng công cụ ảnh trên Flow và đặt đúng tên như dưới đây, vì lệnh từng clip gọi ảnh theo tên. Bộ đồ đầu của mỗi người tạo từ mô tả; các bộ sau tạo từ ảnh bộ đầu để giữ mặt. Con số trong ngoặc là số clip dùng ảnh đó.', '',
     'Ảnh Diễm váy đỏ không kính, không túi; ảnh ông Thịnh sơ mi trắng không đồng hồ; ảnh bà Ngân áo lụa nâu không tạp dề, không vòng. Những thứ đổi theo thời điểm trong phim do lệnh từng clip điều khiển.', '', '## Nhân vật', '']
first = {}
for code, (who, name, desc) in C.LOOKS.items():
    if name not in use: continue
    if who not in first:
        first[who] = name
        L += [f'### {name}  ({use[name]} clip)', '```',
              f'Cinematic full-body character still of a real film actor for a premium contemporary Vietnamese family drama: {C.FACE[who]}, wearing {desc}; standing in a natural relaxed pose, three-quarter angle, face clearly visible; '
              'soft natural window light, natural skin texture with pores, no retouching; plain mid-grey studio backdrop; shot on ARRI Alexa with an 85mm lens, fine film grain. No text, no logo.', '```', '']
    else:
        L += [f'### {name}  ({use[name]} clip)  ← tạo từ ảnh "{first[who]}"', '```',
              f'Keep exactly the same person, face, hair and body as the attached image. Now wearing {desc}. Same plain mid-grey studio backdrop, full body, three-quarter angle, soft natural light, fine film grain. No text, no logo.', '```', '']
L += ['## Bối cảnh (không có người)', '']
seen = set()
for key, (short, desc, name, snd, layout) in C.PLACE.items():
    if name in seen or name not in use: continue
    seen.add(name)
    L += [f'### {name}  ({use[name]} clip)', '```',
          f'Empty film set for a premium contemporary Vietnamese family drama, no people at all: {desc}. Wide 24mm view that shows the whole layout. {layout} '
          'Realistic and lived-in, natural colours, soft natural light, fine film grain, 16:9. No people, no text, no signs, no logos.', '```', '']
L += ['## Đạo cụ', '', f'### {C.PROP_REF}  ({use[C.PROP_REF]} clip)', '```',
      f'Macro still of a film prop: {C.PROP_DESC}, lying on dark wood; soft window light, shallow focus, warm-neutral colours, fine film grain. No hands, no text, no logo.', '```', '']
open(f'{OUT}/00_ANH_THAM_CHIEU.md', 'w', encoding='utf-8').write('\n'.join(L))

# ───── cách quay ─────
ch = {}
for c in m: ch.setdefault(c['chain'], []).append(c)
raw = sum(c['dur'] for c in m)
nb = sum(c['mode'] == 'BASE' for c in m); ncut = sum(c['mode'] == 'CUT' for c in m); nh = sum(c['mode'] == 'HOLD' for c in m)
p1 = [c for c in m if c['part'] == 1]
T = f'''# Cách quay theo chuỗi (clip gốc 5–10 giây rồi Kéo dài)

Bộ lệnh này thay cách quay cũ (mỗi shot một clip rời, 420 shot) bằng {len(ch)} chuỗi. Trong một chuỗi chỉ clip đầu được tạo mới; các clip sau là Kéo dài (Extend) của chính clip trước nó, nên Flow đọc lại hình và tiếng vừa quay: mặt, tóc, quần áo, ánh sáng, đồ vật và giọng nói được mang sang thay vì dựng lại từ đầu. Chỗ dễ lệch chỉ còn ở {len(ch)} điểm bắt đầu chuỗi thay vì ở mọi shot.

## Con số

{len(m)} clip trong {len(ch)} chuỗi: {nb} clip gốc, {ncut} lần kéo dài có cắt sang góc mới, {nh} lần kéo dài giữ nguyên góc. Tổng {M.vn(raw)} giây quay ({M.vn(raw / 60, 1)} phút), ước sau dựng {M.vn(M.est(m) / 60, 1)} phút. Tín dụng ở 720p: {M.vn(raw)} × 3 = {M.vn(raw * 3)}, cộng khoảng 10% tạo lại là {M.vn(round(raw * 3.3, -1))}. Đủ 262 câu thoại của kịch bản, mỗi câu đúng một lần.

## Luật đã áp vào mọi lệnh

1. Mỗi clip 5–10 giây, một góc máy, không cắt giữa clip. Muốn đổi góc thì đổi ở đúng khung đầu của lần kéo dài, nên chỗ cắt luôn trùng ranh clip và dễ tỉa lúc dựng.
2. Một chuỗi dài tối đa 40 giây, và trước mỗi lần kéo dài chuỗi phải còn dưới 30 giây. Hết giới hạn, đổi bối cảnh hoặc nhảy thời gian thì mở chuỗi mới.
3. Clip gốc của mỗi chuỗi có tối đa hai người rõ mặt, kèm ảnh bối cảnh và ảnh của họ, nên mặt và quần áo được neo lại bằng ảnh gốc ở mỗi đầu chuỗi, không trôi dần. Ngoại lệ duy nhất là 12-D1 (ngoài ngõ sau, ba người): kèm ba ảnh người, không kèm ảnh bối cảnh.
4. Clip kéo dài kèm tối đa ba ảnh: những người có mặt trong khung, người vừa vào khung được ưu tiên; còn chỗ thì thêm ảnh bối cảnh.
5. Người nào nói thì mặt người đó phải ở trong khung. Chỉ có giọng ngoài khung ở những chỗ kịch bản ghi rõ (vọng từ buồng, qua điện thoại, ngoài cổng).
6. Mỗi bối cảnh có luật trái phải cố định (ví dụ ở cổng: khách luôn bên trái khung, người nhà bên phải; ở mâm cơm: bảy chỗ ngồi không đổi). Luật này được chép vào từng lệnh.
7. Thẻ trạng thái chạy xuyên phim và tự gắn vào từng lệnh: kính râm và túi của Diễm, đồng hồ của ông Thịnh rồi của Tú, tạp dề và tay áo che vòng của bà Ngân, chiếc vòng lộ ra từ phần 15, ba lô của Bảo.
8. Hành động AI hay làm hỏng (ngồi xuống, quỳ xuống, đứng dậy, nằm) được giấu sau chỗ cắt: clip bắt đầu khi nhân vật đã ở tư thế đó. Không có cảnh xô đẩy; thoại không có số tiền, không có chữ nợ, vay.
9. Thoại lấy thẳng từ KICH_BAN.md bằng máy nên không lệch kịch bản. Mỗi câu có mốc giây, kết thúc trước cuối clip ít nhất một giây, và nửa giây cuối mọi người giữ nguyên tư thế, ngậm miệng, để lần kéo dài sau nối vào không cụt chữ.
10. Chữ thời gian của hồi tưởng ("Năm tuần trước"…) chèn lúc dựng, không để Flow vẽ chữ.

## Thao tác trên Flow cho một chuỗi

1. Clip gốc (mã kết thúc bằng 1, ví dụ {p1[1]['id']}): chọn Gemini Omni 1.2 Flash, 720p, 16:9, chế độ Ingredients, đặt đúng số giây, kèm các ảnh ghi ở dòng "Ảnh", dán lệnh, tạo.
2. Xem clip gốc. Đạt thì mở chính clip đó, bấm Extend (Kéo dài), đặt số giây của clip kế, kèm ảnh, dán lệnh của clip kế. Lặp đến hết chuỗi.
3. Tải bản cuối của chuỗi (một file liền). Đặt tên theo mã chuỗi, ví dụ VT {p1[1]['chain']}.

Lệnh từng clip: `pNN/<mã>.txt`. Bản đọc và dán tay theo từng phần: `pNN/LENH_pNN.md`. Toàn bộ dưới dạng máy đọc: `manifest.json`. Bảng tổng: `BANG_CHUOI.md`.

## Kiểm sau mỗi chuỗi

So ranh từng clip trong file chuỗi với bảng: đúng số giây, có cắt ở chỗ lệnh ghi cắt và không cắt ở chỗ khác; đủ câu thoại, đúng người nói; đúng bên trái phải; đúng trạng thái đồ vật (vòng, đồng hồ, kính, tạp dề); không chữ, không phụ đề trong hình. Phần này Claude đo bằng máy như phim trước: dò chỗ cắt, dò tiếng nói, dựng bảng khung hình, rồi mới nhận chuỗi.

## Khi một clip hỏng

Clip gốc hỏng thì tạo lại clip gốc, chưa tốn gì của các clip sau. Một lần kéo dài hỏng thì chỉ làm lại lần kéo dài đó từ clip trước nó, tối đa hai lần. Nếu lần kéo dài có cắt góc vẫn không chịu cắt hoặc cắt sai, dùng bản dự phòng trong `du-phong/pNN/<mã>_goc.txt`: cùng nội dung nhưng viết thành clip gốc Ingredients, tạo nó như đầu một chuỗi mới rồi kéo dài tiếp từ đó.

## Điều chưa kiểm được

Các giới hạn của Kéo dài dùng ở đây (mỗi lần thêm 3–10 giây, một chuỗi tối đa khoảng 40 giây, kèm tối đa ba ảnh, 3 tín dụng mỗi giây ở 720p, chỉ có ở gói trả phí) lấy từ tài liệu của Google và từ FLOW_GUIDE.md, chưa bấm thử được vì trình duyệt đang đăng nhập tài khoản Flow miễn phí. Chưa biết chắc nhất là Kéo dài có chịu cắt sang góc mới ngay ở khung đầu hay không; 150 trên 273 clip dựa vào điều đó, nên mới có bản dự phòng và bước quay thử dưới đây.

## Quay thử trước khi chạy cả phim

Phần 1 có đủ bốn kiểu ({len(p1)} clip, {sum(c['dur'] for c in p1)} giây, {sum(c['dur'] for c in p1) * 3} tín dụng): clip gốc đặc tả, kéo dài giữ góc, kéo dài cắt sang cận, kéo dài cắt sang người chưa xuất hiện. Quay phần 1 trước, đo, chỉnh luật nếu cần, rồi mới chạy 26 phần còn lại. Bộ lệnh sinh từ mã (`_tools/chains.py` và `s1.py`–`s4.py`) nên đổi một luật là cả 273 lệnh đổi theo.
'''
open(f'{OUT}/CACH_QUAY_THEO_CHUOI.md', 'w', encoding='utf-8').write(T)
print(len(use), 'ảnh:', sum(1 for k in use if '·' in k and not k.startswith(('Bối', 'Đạo'))), 'nhân vật,', len(seen), 'bối cảnh, 1 đạo cụ')

