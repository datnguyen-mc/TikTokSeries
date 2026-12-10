# Bát Cơm Chờ Mẹ · Review tổng thể và sửa (09/12/2026, vòng 2)

*Review theo skill `review-phim`. Bản được review: `dung-thu/BCM_dungthu.mp4`, gồm cảnh 01 → 04-03 (31 shot đã có). Phần còn lại của phim chưa được tạo.*

**Thông số bản mới:** 1:58.9 · 1280×720 · 24 fps · AAC 48 kHz stereo.

**Cách soát:**
- **Khung hình:** xem 5 khung mỗi shot (155 khung) và phóng 4 góc ở khung giữa mỗi shot để tìm logo, watermark, chữ lạ. Soát riêng các mốc: tên phim, thẻ thời gian, tên nhân vật, chuyển cảnh, cuối phim.
- **Đo bằng máy:** khung đen, khung đứng, khoảng lặng, độ to và true peak (EBU R128). Đo thêm mức âm ở đầu và đuôi từng shot, và âm nền (mức 20 %) của từng shot.
- **Chưa kiểm được: đúng chữ, chất giọng và khẩu hình theo âm tiết.**
  - Máy đã có whisper qua MakeMyClip, nhưng MakeMyClip chỉ nhận file nằm trong thư mục làm việc của nó (`Documents/Antigravity/jadevox-cinema-kit`). Thư mục này chưa nối với phiên làm việc, nên mình không chép tiếng vào đó được.
  - Ứng dụng MakeMyClip cũng mất kết nối giữa lượt này. Lệnh thêm bản dựng vào timeline của nó có thể đã chạy hoặc chưa.
  - Phần thoại dưới đây chỉ dựa trên hình: người nói có trong khung và miệng mở đúng lúc có tiếng.

**Mốc shot trong bản mới:**

| Shot | Bắt đầu | Shot | Bắt đầu | Shot | Bắt đầu |
|---|---|---|---|---|---|
| 01-01 | 00:00.0 | 02-01 | 00:43.5 | 03-03 | 01:22.3 |
| 01-02 | 00:04.0 | 02-02 | 00:47.5 | 03-04 | 01:24.8 |
| 01-03 | 00:08.0 | 02-03 | 00:51.5 | 03-05 | 01:28.4 |
| 01-04 | 00:10.7 | 02-04 | 00:55.2 | 03-06 | 01:32.4 |
| 01-05 | 00:17.0 | 02-05 | 00:58.0 | 03-07 | 01:35.7 |
| 01-06 | 00:21.0 | 02-06 | 01:02.2 | 03-08 | 01:39.7 |
| 01-07 | 00:24.3 | 02-07 | 01:05.2 | 03-10 | 01:43.6 |
| 01-08 | 00:28.3 | 02-08 | 01:08.5 | (đen) | 01:47.6 |
| 01-09 | 00:33.0 | (đen) | 01:11.8 | 04-01 | 01:48.1 |
| 01-10 | 00:37.0 | 03-01 | 01:12.3 | 04-02 | 01:51.7 |
| 01-11 | 00:41.0 | 03-02 | 01:18.3 | 04-03 | 01:55.6 → 01:58.9 |
| (đen) | 00:43.0 | | | | |

---

## Đã sửa trong vòng này (đo lại sau khi sửa)

| # | Lỗi ở bản trước | Mức | Đã sửa thế nào | Kết quả đo lại |
|---|---|---|---|---|
| 1 | Mở phim bằng 5,9 s màn đen im lặng (thẻ tên phim 3,5 s + thẻ thời gian 2,4 s) | MAJOR | Tên phim hiện chồng lên nồi cơm sôi (01-01), có tiếng ngay từ giây đầu. Thẻ "Tối thứ Năm, giữa tháng Mười" chồng lên 01-02 | Hình và tiếng bắt đầu từ 00:00; không còn khoảng lặng ở đầu phim |
| 2 | Mỗi lần chuyển cảnh có khoảng 2,9 s đen im lặng (0,5 s đen + thẻ đen 2,4 s), lặp 3 lần | MAJOR | Thẻ thời gian chồng lên shot đầu cảnh (góc trên trái, có nền mờ để đọc được trên trời sáng). Chuyển cảnh: mờ ra 0,3 s, đen 0,5 s, mờ vào 0,3 s | Phim gọn từ 2:12,1 xuống 1:58,9, không mất hình nào |
| 3 | Âm nền nhảy mạnh giữa các shot cùng cảnh: shot không thoại bị đẩy lên −27 LUFS nên nền ồn hơn shot thoại 15–20 dB (ví dụ tiệm cầm đồ: −24 → −44 dB) | MAJOR | Shot không thoại được cân theo âm nền giữa các câu thoại cùng cảnh (+6 dB cho tiếng động), giới hạn trong khoảng −32 … −20 LUFS | Độ dao động âm lượng (LRA) giảm từ 11,4 xuống 8,5 LU. Nền tiệm cầm đồ còn −39 … −50 dB |
| 4 | Hụt tiếng 80–180 ms ở điểm cắt | MINOR | Lấy 0,3 s âm nền ngay sau điểm cắt của shot trước, trộn vào đầu shot sau. Chỉ làm khi đoạn đuôi đó không có tiếng nói | Đã nối được 15 điểm cắt |
| 5 | True peak −1,1 dBTP, vượt mức −1,5 | MINOR | Chặn đỉnh chặt hơn | −16,1 LUFS · −1,6 dBTP |
| 6 | Cuối phim cắt cụt | MINOR | Mờ hình và tiếng 1,2 s | Đạt |
| 7 | 01-09 → 01-10: đang đông người, cắt sang phòng trống trơn | MINOR | Chèn một cú tối nhẹ 0,25 s để báo thời gian trôi (sới đã tan) | Đạt |
| 8 | Tên Na và thẻ thời gian cùng hiện ở 01-02 | MINOR | Chuyển tên Na sang 01-03 (cận mặt Na) | Đạt |

Vẫn giữ các sửa từ vòng 1: cắt viền đen ở 01-03 (viền khoảng 14 px) và 01-06 (khoảng 28 px); nới điểm cắt khi câu thoại chưa dứt (01-03, 01-06, 02-03, 04-01); làm mờ biển neon ở 02-06; chỉnh màu 03-06; dùng bản 03-10 không có người lạ.

## 1. Review từng cảnh

| Cảnh | Khoảng | Đánh giá | Ghi chú |
|---|---|---|---|
| 01 · Phần mẹ | 00:00.0–00:43.0 | MINOR (01-11 là MAJOR) | Mở bằng tên phim trên nồi cơm, nhịp cắt xen bếp và sới bài rõ. Còn lại: phòng ở 01-08 khác tông với 01-06/01-07/01-09; 01-11 chưa cho thấy bát cơm úp lồng bàn xanh |
| 02 · Nhẫn cưới | 00:43.5–01:11.8 | PASS / MINOR | Rõ, nhịp tốt. Long đứng ngoài quầy ở 02-03; 02-08 Huệ đứng yên chứ chưa quay đi |
| 03 · Bố về | 01:12.3–01:47.6 | MAJOR | Thiếu 03-09 (Huệ hỏi lương): 03-08 cắt thẳng sang 03-10, phong bì bị lấy đi mà người xem chưa biết vì sao |
| 04 · Bên kia rào tre (mới có 3/10 shot) | 01:48.1–01:58.9 | PASS trong phần đã có | Bà Sáu, rào tre, hướng nhìn 04-02 → 04-03 khớp |

## 2. Nhất quán nhân vật

| Nhân vật | Shot tham chiếu (lần rõ mặt đầu) | Kết luận |
|---|---|---|
| Na | 01-03 | **Đạt.** Áo vàng, tóc tết một bím ở 01-02→01-04. Đồng phục khăn quàng đỏ ở 03-02→03-04 đúng trục thời gian (sáng thứ Bảy) |
| Bin | 01-04 | **Đạt.** Bộ đồ xanh lá ở 01-04 và 03-06 |
| Chị Huệ | 01-06 | **Đạt.** Tóc xoăn ngang vai, áo dạ đỏ, khuyên tròn, tất đen giữ suốt 01→03 |
| Long | 02-05 | **MINOR.** 01-09 (nghiêng, thiếu sáng) không thấy ria, tóc dài chạm gáy |
| Anh Thật | 03-05 | **Đạt.** Áo công trình và mũ cam (03-01→03-05), rồi sơ mi kẻ (03-06→04-03), đúng kịch bản |
| Bà Sáu | 04-01 | **Đạt.** Áo nâu, khăn vấn đen, giữ ở 04-01/04-02 |
| Bà Tư Liên | 01-08 | Chỉ một shot |

## 3–6. Khung hình, thoại, mạch truyện, kỹ thuật

- **Khung hình:**
  - Không còn viền đen.
  - Không có khung đen hay khung đứng trong shot (chỉ có ở 3 khoảng đen chuyển cảnh, 0,5 s mỗi khoảng).
  - Không có logo hay watermark ở 4 góc.
  - Chữ trên hình gồm tên phim, 4 thẻ thời gian và 7 tên nhân vật; đã soát chính tả.
- **Thoại (soát theo hình):** cả 17 shot có thoại đều thấy người nói trong khung và miệng mở đúng lúc có tiếng. Đúng chữ, giọng và khẩu hình theo âm tiết thì chưa kiểm (xem phần đầu).
- **Âm thanh:** cả bản −16,1 LUFS, true peak −1,6 dBTP, LRA 8,5 LU. Không có đoạn vượt đỉnh.
- **Mạch truyện:**
  - Cài – trả của cảnh 01–02 lên đúng.
  - Trục thời gian hiển thị đúng: tối thứ Năm → chiều thứ Sáu → sáng thứ Bảy → trưa thứ Bảy.
  - Chỗ hổng duy nhất là 03-09.

## 7. Bảng lỗi còn lại

| Timestamp | Cảnh | Hạng mục | Mô tả | Mức | Cách sửa |
|---|---|---|---|---|---|
| 01:58.9 → hết | Toàn phim | Story | Mới có 4/18 cảnh (thiếu 03-09 và 04-04 → 18-12, tổng 138 shot) | CRITICAL | Tạo tay trên Flow theo `CON_LAI.md`, rồi chạy lại `ghep_phim.py` |
| 01:39.7–01:47.6 | 03 | Story | Thiếu 03-09: Huệ hỏi "Anh có lương chưa? Em đóng tiền hụi." nên phong bì ở 03-10 không có lý do | MAJOR | Tạo 03-09 (`c03/03-09.txt`) |
| 00:41.0–00:43.0 | 01 | Đạo cụ / Story | 01-11 chỉ thấy lồng bàn đan màu be trên bàn ăn; bát phần mẹ úp lồng bàn xanh ở 01-03 không có trong khung. Shot đang tạm dùng 2 s nên nhịp kết cảnh hơi gấp | MAJOR | Tạo lại 01-11 (prompt đã sửa: lồng bàn xanh chiếm 1/3 dưới khung) |
| 00:28.3–00:33.0 | 01 | Continuity | 01-08: phòng tông ấm, tranh đỏ, giường chăn đỏ, khác 01-06/01-07/01-09 | MINOR | Giữ, hoặc tạo lại với khung 01-06 làm ảnh tham chiếu |
| ≈00:29.7 | 01 | Lỗi AI | 01-08: hạt trắng lấm tấm quanh điện thoại | MINOR | Chấp nhận |
| 00:33.0–00:37.0 | 01 | Nhân vật | 01-09: Long không ria, tóc dài hơn cảnh 02 | MINOR | Chấp nhận, hoặc tạo lại cận mặt |
| 00:51.5–00:55.2 | 02 | Khung hình | 02-03: Long đứng ngoài đầu quầy, cùng phía khách | MINOR | Chấp nhận |
| 01:08.5–01:11.8 | 02 | Story | 02-08: Huệ đứng yên, chưa quay người ra về như kịch bản | MINOR | Chấp nhận |
| 01:24.8–01:28.4 · 01:32.4–01:35.7 | 03 | Continuity | 03-04 và 03-06 quay về phía cổng gạch, dây phơi (ngược hướng với 03-02/03-03/03-05/03-08). Đọc được như góc ngược của cùng một sân; 03-06 đã chỉnh màu cho dịu | MINOR | Giữ |
| 00:04.0 · 00:17.0 · 00:47.5 · 01:18.3 … | Nhiều | Âm thanh | Sau các shot dùng trọn 4 s (không còn tiếng thừa sau điểm cắt), đầu shot kế tiếp vẫn hụt nền 40–140 ms | MINOR | Chấp nhận; khi tạo lại có thể xin shot dài hơn 0,5 s |
| 00:08.0–00:10.7 · 01:28.4–01:32.4 · 01:48.1–01:51.7 | 01, 03, 04 | Thoại | 01-03 "Phần mẹ." (đã nới điểm cắt), 03-05 có tiếng người lẫn trong nền, 04-01 câu gọi qua rào: cần nghe để chắc không cụt hay thừa | Chưa kiểm | Nghe lại; nếu lỗi thì tạo lại shot đó |

## 8. Kết luận

| Mục | Kết quả |
|---|---|
| Số cảnh đã kiểm tra | 4 (01, 02 đầy đủ; 03 thiếu 1 shot; 04 mới có 3 shot) · 31 shot |
| Lỗi đã sửa trong vòng này | 8 (3 MAJOR, 5 MINOR) |
| Lỗi còn lại | 10 lỗi + 3 chỗ cần nghe |
| CRITICAL | 1 |
| MAJOR | 2 |
| MINOR | 7 |
| Bắt buộc sửa | Tạo các shot còn thiếu (trước hết 03-09), tạo lại 01-11 |
| Giữ nguyên được | Cảnh 02, cảnh 04 (phần đã có), phần còn lại của 01 và 03 |
| Nhất quán nhân vật | 90/100 |
| Chất lượng hình | 85/100 |
| Thoại và âm thanh | 72/100: mức âm và nền đã đều; đúng chữ và khẩu hình chưa kiểm |
| Dựng | 82/100: mở phim và chuyển cảnh đã gọn; còn hổng 03-09 |
| **Tổng thể (phần đã có)** | **79/100** (vòng 1: 72) |

**FINAL RELEASE DECISION: REVISION REQUIRED.** Phần đã có đạt chất lượng để giữ, nhưng phim mới có 4/18 cảnh nên chưa phát hành được.
