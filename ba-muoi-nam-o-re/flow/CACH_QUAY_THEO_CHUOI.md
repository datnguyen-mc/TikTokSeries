# Cách quay theo chuỗi — Ba Mươi Năm Ở Rể

Quay như phim Vòng Tròn: 100 chuỗi. Trong một chuỗi chỉ clip đầu tạo mới; các clip sau là Kéo dài (Extend) của chính clip trước, nên Flow đọc lại hình và tiếng vừa quay: mặt, tóc, quần áo, ánh sáng, đồ vật và giọng được mang sang thay vì dựng lại. Chỗ dễ lệch chỉ còn ở 100 điểm đầu chuỗi.

## Con số

311 clip trong 100 chuỗi: 100 clip gốc, 199 lần kéo dài cắt sang góc mới, 12 lần kéo dài giữ góc. Tổng 1.859 giây quay (31,0 phút), ước sau dựng 26,9 phút. Tín dụng ở 720p: 1.859 × 3 = 5.577, cộng khoảng 10% tạo lại là 6.130. Đủ 261 câu thoại của kịch bản cộng các câu nói nằm trong Móc và Câu treo: 286 dòng thoại trong lệnh, mỗi câu đúng một lần.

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

1. Clip gốc (mã kết thúc bằng 1, ví dụ 01-A1): chọn Gemini Omni 1.2 Flash, 720p, 16:9, chế độ Ingredients, đặt đúng số giây, kèm các ảnh ghi ở dòng "Ảnh", dán lệnh, tạo.
2. Xem clip gốc. Đạt thì mở chính clip đó, bấm Extend (Kéo dài), đặt số giây của clip kế, kèm ảnh, dán lệnh của clip kế. Lặp đến hết chuỗi.
3. Tải bản cuối của chuỗi (một file liền), đặt tên theo mã chuỗi, ví dụ BMNOR 01-A.

Lệnh từng clip: `pNN/<mã>.txt`. Bản dán tay theo phần: `pNN/LENH_pNN.md`. Bản máy đọc: `manifest.json`. Bảng tổng: `BANG_CHUOI.md`.

## Kiểm sau mỗi chuỗi

So ranh từng clip với bảng: đúng số giây, cắt đúng chỗ ghi cắt; đủ câu, đúng người nói; đúng trái phải; đúng trạng thái đồ vật (đồng hồ, khăn phủ bức Bách Hạc, tờ giấy, hộp gỗ); không chữ, không phụ đề. Phần này Claude đo bằng máy như phim trước rồi mới nhận chuỗi.

## Khi một clip hỏng

Clip gốc hỏng thì tạo lại clip gốc. Một lần kéo dài hỏng thì làm lại từ clip trước nó, tối đa hai lần. Nếu lần kéo dài có cắt góc vẫn không chịu cắt hoặc cắt sai, dùng bản dự phòng `du-phong/pNN/<mã>_goc.txt` (cùng nội dung, viết thành clip gốc Ingredients), tạo nó như đầu một chuỗi mới rồi kéo dài tiếp.

## Quay thử trước khi chạy cả phim

Phần 1 có clip gốc, kéo dài cắt sang góc mới (9 clip, 57 giây, 171 tín dụng). Quay phần 1 trước, đo, chỉnh luật nếu cần, rồi mới chạy 26 phần còn lại. Bộ lệnh sinh từ mã (`_tools/chains.py` và `s1.py`–`s4.py`), đổi một luật là cả 311 lệnh đổi theo.
