# Checklist biên tập trước khi giao phim (bắt buộc chạy mỗi lần xuất)

## 1. Đồng bộ hình – tiếng (lip-sync)
- [x] Mỗi đoạn: số khung hình × 1/24 = độ dài tiếng (cắt/đệm tiếng đúng bằng hình).
- [x] File nối: tổng khung hình hình ảnh = độ dài tiếng (940,083 s / 940,096 s).
- [x] Đối chiếu từng clip thoại với clip gốc Flow: lệch hình và lệch tiếng tại giây thứ 3 của clip.
  Kết quả: 64/64 clip thoại lệch tiếng 0,000 s; lệch hình 0 khung (3 clip ±1 khung do cảnh tĩnh, không phải lệch thật).

## 2. Liền mạch trước – sau (continuity)
- [x] Giờ trong ngày của cảnh xen khớp clip kế tiếp (ngày/đêm, mưa/nắng).
- [x] Trang phục, đạo cụ (mũ bảo hiểm, kính, váy, khăn) không đổi giữa các clip cùng cảnh.
- [x] Cửa niêm phong: băng keo chữ X ở mọi cảnh biệt thự.
- [x] Thứ tự thoại hợp logic (ai vào trước, ai hỏi – ai đáp).

## 3. Kỹ thuật
- [x] Âm lượng −14 LUFS, đỉnh −1,5 dBTP; nhạc nền tự hạ khi có thoại.
- [x] Letterbox che chữ "Thảo Điền, Sài Gòn" lẫn trong clip 01.1.
- [x] Phụ đề + chương nhúng sẵn; .srt riêng để đăng Facebook.

## 4. Khẩu hình bên trong từng clip Flow
- [x] Dò khuôn mặt (YuNet) + đo độ mở miệng từng khung, so với năng lượng giọng nói (_parts/lipsync3.py).
- [x] 17 clip bị máy đánh dấu nghi vấn → xem tay từng khung miệng kèm thanh âm lượng (_parts/strip.py):
  01.3 01.4 05.2 09.1 09.3 10.1 12.2 15.2 17.3 18.1 19.4 20.2 20.3 22.1 22.4 24.4 25.3 25.4.
  Kết luận: miệng người nói mở đúng lúc có tiếng, ngậm khi im. Các cờ đỏ là do máy bắt nhầm mặt người nghe
  ở góc qua vai, hoặc người nói đang ở ngoài khung hình (cảnh phản ứng) — không phải lệch khẩu hình.

## 5. Phụ đề
- [x] Căn lại từng câu theo tiếng thật trong clip (trước đây theo kịch bản, có câu trễ tới 0,9 s).
