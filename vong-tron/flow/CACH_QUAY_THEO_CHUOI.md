# Cách quay theo chuỗi (clip gốc 5–10 giây rồi Kéo dài)

Bộ lệnh này thay cách quay cũ (mỗi shot một clip rời, 420 shot) bằng 93 chuỗi. Trong một chuỗi chỉ clip đầu được tạo mới; các clip sau là Kéo dài (Extend) của chính clip trước nó, nên Flow đọc lại hình và tiếng vừa quay: mặt, tóc, quần áo, ánh sáng, đồ vật và giọng nói được mang sang thay vì dựng lại từ đầu. Chỗ dễ lệch chỉ còn ở 93 điểm bắt đầu chuỗi thay vì ở mọi shot.

## Con số

273 clip trong 93 chuỗi: 93 clip gốc, 150 lần kéo dài có cắt sang góc mới, 30 lần kéo dài giữ nguyên góc. Tổng 1.745 giây quay (29,1 phút), ước sau dựng 25,6 phút. Tín dụng ở 720p: 1.745 × 3 = 5.235, cộng khoảng 10% tạo lại là 5.760. Đủ 262 câu thoại của kịch bản, mỗi câu đúng một lần.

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

1. Clip gốc (mã kết thúc bằng 1, ví dụ 01-B1): chọn Gemini Omni 1.2 Flash, 720p, 16:9, chế độ Ingredients, đặt đúng số giây, kèm các ảnh ghi ở dòng "Ảnh", dán lệnh, tạo.
2. Xem clip gốc. Đạt thì mở chính clip đó, bấm Extend (Kéo dài), đặt số giây của clip kế, kèm ảnh, dán lệnh của clip kế. Lặp đến hết chuỗi.
3. Tải bản cuối của chuỗi (một file liền). Đặt tên theo mã chuỗi, ví dụ VT 01-B.

Lệnh từng clip: `pNN/<mã>.txt`. Bản đọc và dán tay theo từng phần: `pNN/LENH_pNN.md`. Toàn bộ dưới dạng máy đọc: `manifest.json`. Bảng tổng: `BANG_CHUOI.md`.

## Kiểm sau mỗi chuỗi

So ranh từng clip trong file chuỗi với bảng: đúng số giây, có cắt ở chỗ lệnh ghi cắt và không cắt ở chỗ khác; đủ câu thoại, đúng người nói; đúng bên trái phải; đúng trạng thái đồ vật (vòng, đồng hồ, kính, tạp dề); không chữ, không phụ đề trong hình. Phần này Claude đo bằng máy như phim trước: dò chỗ cắt, dò tiếng nói, dựng bảng khung hình, rồi mới nhận chuỗi.

## Khi một clip hỏng

Clip gốc hỏng thì tạo lại clip gốc, chưa tốn gì của các clip sau. Một lần kéo dài hỏng thì chỉ làm lại lần kéo dài đó từ clip trước nó, tối đa hai lần. Nếu lần kéo dài có cắt góc vẫn không chịu cắt hoặc cắt sai, dùng bản dự phòng trong `du-phong/pNN/<mã>_goc.txt`: cùng nội dung nhưng viết thành clip gốc Ingredients, tạo nó như đầu một chuỗi mới rồi kéo dài tiếp từ đó.

## Điều chưa kiểm được

Các giới hạn của Kéo dài dùng ở đây (mỗi lần thêm 3–10 giây, một chuỗi tối đa khoảng 40 giây, kèm tối đa ba ảnh, 3 tín dụng mỗi giây ở 720p, chỉ có ở gói trả phí) lấy từ tài liệu của Google và từ FLOW_GUIDE.md, chưa bấm thử được vì trình duyệt đang đăng nhập tài khoản Flow miễn phí. Chưa biết chắc nhất là Kéo dài có chịu cắt sang góc mới ngay ở khung đầu hay không; 150 trên 273 clip dựa vào điều đó, nên mới có bản dự phòng và bước quay thử dưới đây.

## Quay thử trước khi chạy cả phim

Phần 1 có đủ bốn kiểu (9 clip, 59 giây, 177 tín dụng): clip gốc đặc tả, kéo dài giữ góc, kéo dài cắt sang cận, kéo dài cắt sang người chưa xuất hiện. Quay phần 1 trước, đo, chỉnh luật nếu cần, rồi mới chạy 26 phần còn lại. Bộ lệnh sinh từ mã (`_tools/chains.py` và `s1.py`–`s4.py`) nên đổi một luật là cả 273 lệnh đổi theo.
