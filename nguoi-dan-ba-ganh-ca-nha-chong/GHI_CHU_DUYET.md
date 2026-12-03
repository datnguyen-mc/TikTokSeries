# Người Đàn Bà Gánh Cả Nhà Chồng — Ghi chú duyệt (28/11/2026)

**Project Flow:** https://flow.google.com/project/9efb6377-c182-4e65-ac60-16a7aa9b45ee

## Đã xong vòng này (chưa tạo video)
- `KICH_BAN.md`: 20 phần, 285 shot, 18 phút 55 giây. Ước tính 3405 tín dụng nếu mỗi shot tạo 1 bản, 6810 nếu 2 bản.
- `flow/pNN/*.txt`: câu lệnh từng shot (chưa chạy).
- 31 nhân vật đã lưu trên Flow, tên khớp đúng câu lệnh: 19 bộ đồ nhân vật và 12 bối cảnh. Ảnh ở `refs/`, bảng duyệt: `refs/BANG_NHAN_VAT.jpg`, `refs/BANG_BOI_CANH.jpg`.

## Áp dụng kinh nghiệm phim "Cuốn Sách Trao Tay"
- Bối cảnh khóa bằng ảnh tham chiếu, mỗi bối cảnh một ảnh dùng cho mọi shot (tránh lỗi nhà sách lệch cảnh).
- Phòng ngủ vẽ lại cho cùng tường vôi gạch với gian nhà chính.
- Gỡ lịch treo tường ở gian nhà chính (tránh chữ trên hình).
- Câu chặn thêm: logo/phụ đề in, người xuất hiện hai lần, thừa tay, đạo cụ tự xuất hiện/biến mất/đổi màu, vạch rung kiểu hoạt hình, nháy sang ảnh thẻ nền xám, chữ trên sổ.
- Phong cách: khung 16:9 không viền đen, dàn cảnh có tiền cảnh và chiều sâu, kiểu phim liên hoan châu Á.

## Sửa logic kịch bản
1. P1: Hạnh nói một mình "Để phần anh ấy. Về còn có cái ăn." (Tùng không có nhà, câu cũ như nói với người vắng mặt).
2. P3: "Sang năm con đưa mẹ đi mổ tim" (bỏ "lên tỉnh", vì về sau mổ ở bệnh viện huyện).
3. P4: thêm "vài đêm sau" để nhẫn đã nằm trên tay Loan mà không mâu thuẫn với cảnh đếm tiền P3.
4. P9: bỏ chi tiết điện thoại trong túi "đổ chuông" khi chính Hạnh đang gọi đi.
5. P14: Loan mở cửa quán không còn "ngái ngủ" vì vừa ngồi sau xe Tùng.
6. P16: Hạnh xưng "Bác sĩ… em" với bác sĩ nữ trẻ (cũ: "Bác… cháu"); bác sĩ nói "Bà cụ không chờ được lâu nữa đâu"; Hạnh nói với Na "Mẹ nhờ người sang ngay" (không hứa về ngay rồi không về).
7. P17 xếp lại thời gian: đêm Hai Rong bế Bách lên trạm xá trước, sáng hôm sau mới vào quán (khớp câu "Con mày sốt cả đêm"). Sổ nợ là cuốn sổ của quán Loan (đã cài ở P2). Tùng bán xe máy và chạy trong mưa lên huyện.
8. P18: 20 triệu còn thiếu giờ có nguồn: Tùng đưa tiền bán xe cho bác sĩ, đèn phòng mổ bật sáng. Hạnh: "Em không giận anh nữa. Em chỉ không gánh nữa."
9. P19: Loan trả cả sổ đỏ ("Sổ đỏ nhà mẹ anh. Em không giữ nữa."), khép tuyến cầm nhà ở P10–P11.
10. P20: Tùng bày 5 bát đũa (đủ cả nhà), nhẫn đã đeo ở ngón út (đáp lại câu "Khi nào anh biết đường về thì đeo").

## Khác so với kế hoạch gốc
- 19 bộ đồ: bỏ áo bệnh viện của Hạnh; áo dài tím dùng ở P6 (đi ăn cỗ về, Hai Rong lỡ miệng).
- P8 Hạnh từ chối sổ tiết kiệm; P13 bà Thìn ép đưa (50 triệu = nửa ca mổ). Mổ 100 triệu, P16 còn thiếu 20 triệu.
- Vai phụ không có ảnh: cô Thắm, bác sĩ trạm xá, bác sĩ bệnh viện, ông trưởng thôn.

## Cần mày quyết khi bắt đầu tạo video
- Có gắn giọng cố định ("Chọn giọng nói") cho từng nhân vật không. Giọng có sẵn là giọng Gemini, chưa thử giọng Bắc; nên thử 1 shot trước.
