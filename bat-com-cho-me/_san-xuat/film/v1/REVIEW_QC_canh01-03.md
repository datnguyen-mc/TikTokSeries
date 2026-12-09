# Bát Cơm Chờ Mẹ · Review QC cuối (cảnh 01–03)

*09/12/2026 · Review theo skill "Senior Film Director & Final QC Supervisor".*

**Bản được review:** `review/qc/BCM_review_01-03.mp4` (1:31). Bản này gồm 23 shot đã chọn, mỗi shot cắt đúng độ dài dựng (`cut_s` trong `shots.json`). Mọi timestamp bên dưới tính theo bản này.

**Cách soát:**
- Xem 182 khung hình (2 khung/giây) và soi riêng 26 khung ở độ phân giải gốc.
- Đo kỹ thuật bằng ffmpeg: khung đen (blackdetect), khung đứng hình (freezedetect), viền đen (đo độ sáng dải 14 px trên và dưới), độ to (EBU R128 và true peak).
- Đo mức âm trước và sau từng điểm cắt. Dò tiếng người bằng VAD so với mốc thoại trong kịch bản.

**Chưa soát được:** đúng chữ, chất giọng và khẩu hình theo từng âm tiết. VoiceStudio chỉ chép lời file nằm trong thư mục gốc của nó (OMNIVOICE_MCP_BASE_PATH), mà máy chưa đặt thư mục này. Vì vậy phần thoại dưới đây chỉ dựa trên hình (người nói có trong khung, miệng mở đúng lúc có tiếng) và mức âm. Mình không đoán nội dung câu.

**Mốc shot trong bản review:**

| Shot | Bắt đầu | Shot | Bắt đầu | Shot | Bắt đầu |
|---|---|---|---|---|---|
| 01-01 | 00:00.0 | 01-09 | 00:32.3 | 02-06 | 01:04.8 |
| 01-02 | 00:04.0 | 01-10 | 00:36.2 | 02-07 | 01:08.8 |
| 01-03 | 00:08.0 | 01-11 | 00:40.2 | 02-08 | 01:12.1 |
| 01-04 | 00:10.2 | 02-01 | 00:46.2 | 03-06 | 01:15.4 |
| 01-05 | 00:16.5 | 02-02 | 00:50.2 | 03-07 | 01:18.7 |
| 01-06 | 00:20.5 | 02-03 | 00:54.2 | 03-08 | 01:22.7 |
| 01-07 | 00:23.6 | 02-04 | 00:57.8 | 03-10 | 01:26.6 → 01:30.6 |
| 01-08 | 00:27.6 | 02-05 | 01:00.6 | | |

---

## 1. Review từng cảnh

| Cảnh | Khoảng | Diễn biến | Đánh giá |
|---|---|---|---|
| 01 · Bát cơm thứ tư | 00:00.0–00:46.2 | Nồi cơm sôi → Na bày bàn, úp "Phần mẹ" → Bin hỏi, Na nói dối → sới bài → Huệ ù, úp điện thoại con gọi → Long xin theo cửa → Huệ cười đếm tiền → bếp trống, bát cơm chờ. Mạch rõ, cắt xen bếp và sới bài đúng ý đồ | **MAJOR**: 2 shot có viền đen, 2 điểm cắt chặt tiếng, lồng bàn sai màu ở shot kết cảnh |
| 02 · Tiệm cầm đồ | 00:46.2–01:15.4 | Tủ vàng → Huệ đặt nhẫn cưới → Long hỏi → Huệ gắt → Long đưa phong bì → tay đặt lên tay → Huệ cười → Long tiễn. Rõ, nhịp tốt | **MINOR** |
| 03 · Bố về (mới có 4/10 shot) | 01:15.4–01:30.6 | Mới có hàn quai dép → Huệ về → kẹp tóc → bàn tay ngửa. Thiếu đoạn mở cảnh (03-01→03-05) và đoạn đưa lương (03-09) | **CRITICAL** (thiếu shot); trong phần đã có là **MAJOR** (sân nhà không khớp) |

Kiểm tra chung trên cả 23 shot:
- Không có khung đen hay khung đứng hình. Không có cắt ngầm giữa shot (đã dò scene-cut từng clip).
- Không có logo hay watermark.
- Mọi shot có thoại đều thấy người nói trong khung và miệng mở trong đúng khoảng có tiếng.

## 2. Nhất quán nhân vật

| Nhân vật | Shot có mặt | Kết luận |
|---|---|---|
| Chị Huệ | 01-05→01-10, 02-02→02-08, 03-07, 03-08 | **Đạt.** Tóc xoăn ngang vai, áo dạ đỏ, áo đen, khuyên tròn, tất đen, túi đen giữ nguyên suốt 3 cảnh. Mặt ở 02-04 thon hơn một chút, chấp nhận được |
| Na | 01-02, 01-03, 01-04 | **Đạt.** Áo vàng, tóc tết một bím dài |
| Bin | 01-04, 03-06 | **Đạt.** Bộ đồ xanh lá, mặt giữ |
| Anh Thật | 03-06, 03-08, 03-10 | **Đạt.** Sơ mi kẻ xanh, tóc ngắn, mặt giữ. Bộ áo công trình chưa có shot để so |
| Long | 01-09, 02-03, 02-05, 02-06, 02-08 | **MINOR.** Áo hoa văn đen-vàng, đồng hồ vàng, nhẫn giữ. Ở 01-09 (góc nghiêng, thiếu sáng) không thấy ria mép và tóc dài chạm gáy, còn ở cảnh 02 có ria, tóc vuốt ngắn |
| Bà Tư Liên | 01-08 | Chỉ một shot, chưa có gì để so |

## 3. Khung hình và camera

- Bố cục đúng ý kịch bản, máy đứng yên như yêu cầu "locked off". Không có shot rung, trôi hay nhảy trục.
- 01-05 cố ý để cánh quạt lướt che mặt. 01-07 cố ý cắt mặt Huệ để tập trung vào điện thoại.
- **Lỗi khung:** 01-03 có viền đen 1,25 s đầu rồi mất. 01-06 có viền đen suốt shot.
- **Lỗi AI:**
  - 02-06: tay Huệ bị tay Long "nuốt" từ giây 3,0 của clip.
  - 01-08: hạt trắng lấm tấm quanh điện thoại.
  - 01-11: lồng bàn đổi màu ngay trong shot.
  - Không thấy thừa ngón hay méo mặt.

## 4. Thoại và âm thanh

- **Mức âm từng shot lệch rất xa:** từ −11,1 LUFS (01-06) đến −40,8 LUFS (01-11). Shot có thoại nằm trong khoảng −13 đến −17 LUFS. Chưa cân mức thì người xem sẽ nghe tiếng giật mạnh khi chuyển shot.
- **Vượt đỉnh:** 01-08 (+0,1 dBTP) và 01-10 (+0,4 dBTP).
- **Cắt chặt tiếng:** 01-06 cắt ở 3,1 s khi tiếng reo đang ở −9 dB. 01-03 cắt ở 2,2 s khi còn tiếng (khoảng −32 dB).
- **Shot không thoại mà VAD vẫn báo có tiếng:** 01-01, 01-02, 01-05, 01-10, 02-01, 03-07. Mức âm và hình cho thấy đây là tiếng nồi sôi, quạt, phố, bước chân, chưa có dấu hiệu là lời nói thừa. Vẫn cần nghe một lượt.
- **Chưa kiểm tra được:** đúng chữ, giọng vùng miền và độ khớp khẩu hình từng âm tiết (xem phần đầu).

## 5. Mạch truyện và dựng

- Cài – trả của cảnh 01–02 lên đúng: bát cơm "Phần mẹ", lời nói dối "họp hội phụ nữ", Long "theo một cửa", nhẫn cưới, "Chị cần gì cứ qua em nhé".
- Từ cảnh 01 (tối thứ Năm) sang cảnh 02 (chiều thứ Sáu) đang cắt thẳng, chưa có thẻ thời gian.
- Huệ về nhà ban ngày ở cảnh 03 là đúng trục thời gian ("Sáng thứ Bảy"), không phải lỗi.
- Sân nhà anh Thật ở 03-06 và ở 03-08/03-10 là hai kiểu nhà khác nhau.

## 6. Kiểm tra kỹ thuật cuối

| Hạng mục | Kết quả |
|---|---|
| Khung đen, khung đứng hình | Không có |
| Glitch, rớt khung | Không thấy |
| Tỷ lệ khung | 01-03 và 01-06 bị viền đen (xem bảng lỗi) |
| Vượt đỉnh âm | 01-08 và 01-10 |
| Lệch tiếng và hình | Không thấy lệch toàn shot. Từng âm tiết chưa kiểm được |
| Phụ đề | Chưa có phụ đề, chưa soát |
| Logo, watermark | Không có. 02-06 có biển neon chữ viết tay mờ ở hậu cảnh |
| Đầu và cuối phim | Chưa có: đoạn tua trước 8 giây (từ cảnh 13) và đoạn kết (cảnh 18) chưa được tạo |

## 7. Bảng lỗi

| Timestamp | Cảnh | Hạng mục | Mô tả | Mức | Cách sửa |
|---|---|---|---|---|---|
| 00:00–01:31 | Toàn phim | Story | Mới có 3/18 cảnh. Cảnh 03 thiếu 03-01→03-05 (đã tạo trên Flow, chưa tải) và 03-09 (hỏng) | CRITICAL | Tạo và tải đủ theo `CON_LAI.md` |
| 00:08.0–00:09.3 | 01 (01-03) | Khung hình | Viền đen trên dưới khoảng 14 px trong 1,25 s đầu rồi biến mất, khung "nhảy" giữa shot | MAJOR | Khi dựng: crop 1280×656 từ y=32 rồi phóng lại 1280×720 cho cả shot |
| 00:08.0–00:10.2 | 01 (01-03) | Thoại | Câu "Phần mẹ." Có hai đoạn tiếng (0,0–0,7 s và 1,3–2,9 s trong clip), điểm cắt 2,2 s rơi giữa đoạn sau. Chưa xác định được câu thoại nằm ở đoạn nào, có nguy cơ cụt chữ | MAJOR | Nghe lại. Nếu câu ở đoạn sau thì nới cắt lên 3,0 s. Nếu vẫn cụt thì tạo lại 01-03 |
| 00:20.5 | 01 (01-05→01-06) | Âm thanh | Nhảy +19 LU (01-05 −30,4 LUFS → 01-06 −11,1 LUFS) | MAJOR | Cân mức từng shot (thoại khoảng −18, nền khoảng −28 LUFS) rồi chuẩn hoá cả phim −16 LUFS / −1,5 dBTP |
| 00:20.5–00:23.6 | 01 (01-06) | Khung hình | Viền đen trên dưới suốt shot (khung thật 1280×662) | MAJOR | Crop và phóng lại như 01-03 (khoảng 9 %, mặt vẫn trong khung) |
| 00:23.6 | 01 (01-06→01-07) | Âm thanh | Cắt ở 3,1 s khi tiếng reo đang ở −9 dB, tiếng bị chặt ngang | MAJOR | Nới cắt lên 3,3 s (tiếng tắt ở 3,25 s), fade-out 60 ms |
| 00:27.6–00:32.3 | 01 (01-08) | Continuity | Phòng khác 01-06/01-07/01-09: tường ấm, tranh đỏ, nón lá, giường chăn đỏ. Hai người chơi khác biến mất | MINOR | Giữ (đọc như góc khác của phòng), hoặc tạo lại với khung 01-06 làm ảnh tham chiếu |
| 00:29.0 | 01 (01-08) | Lỗi AI | Hạt trắng lấm tấm nhảy quanh điện thoại trên chiếu | MINOR | Chấp nhận, rất nhỏ và thoáng qua |
| 00:32.3–00:36.2 | 01 (01-09) | Nhân vật | Long nghiêng mặt không có ria, tóc dài chạm gáy; cảnh 02 có ria, tóc ngắn | MINOR | Chấp nhận (góc nghiêng, thiếu sáng). Nếu tạo lại thì dùng bản 636fe23f để so |
| 00:36.2–00:40.2 | 01 (01-10) | Continuity | Ngay sau 01-09 phòng trống trơn, người chơi và Long biến mất | MINOR | Hoà hình 0,3 s giữa 01-09 và 01-10 để báo thời gian trôi |
| 00:27.6 · 00:36.2 | 01 (01-08, 01-10) | Âm thanh | True peak +0,1 và +0,4 dBTP | MINOR | Limiter −1,5 dBTP khi xuất |
| 00:40.2–00:46.2 | 01 (01-11) | Đạo cụ | Lồng bàn là loại đan màu be, cuối shot ngả xanh nhạt. Ở 01-03 phần mẹ úp bằng lồng bàn nhựa xanh lá, nên hình ảnh chủ đề của phim bị sai đạo cụ | MAJOR | **Tạo lại 01-11.** Prompt đã sửa: khung 50 mm, lồng bàn xanh chiếm 1/3 dưới, ghi rõ "never a woven or beige cover" |
| 00:46.2 | 01→02 | Dựng | Cắt thẳng từ bếp tối thứ Năm sang tiệm chiều thứ Sáu, chưa có mốc thời gian | MINOR | Thẻ chữ "Chiều thứ Sáu" theo trục thời gian trong `CAU_CHUYEN.md` |
| 00:54.2–00:57.8 | 02 (02-03) | Khung hình | Long đứng ngoài đầu quầy cùng phía khách; ở 02-05 lại ngồi sau quầy | MINOR | Chấp nhận (hắn đi vòng vào quầy) |
| 01:04.8–01:08.8 | 02 (02-06) | Text | Biển neon chữ viết tay màu hồng ở hậu cảnh, mờ nhưng gần đọc được | MINOR | Làm mờ thêm vùng biển khi dựng |
| 01:07.8–01:08.8 | 02 (02-06) | Lỗi AI | Từ giây 3,0 của clip, tay Huệ bị tay Long "nuốt", đến 3,6 s chỉ còn vệt móng đỏ | MINOR | Cắt shot còn 3,0 s |
| 01:12.1–01:15.4 | 02 (02-08) | Story | Kịch bản ghi Huệ quay người ra về, hình là Huệ đứng yên đối diện Long | MINOR | Chấp nhận |
| 01:15.4–01:18.7 / 01:22.7–01:30.6 | 03 | Continuity | Sân ở 03-06 (giếng bơm tay, dây phơi dưới hiên, trụ cổng gạch, nắng vàng) khác sân ở 03-08/03-10 (nhà vữa bong, ngói cũ, sương mù), trong cùng một buổi sáng | MAJOR | Tải 03-01→03-05, chọn kiểu sân xuất hiện nhiều hơn, tạo lại shot lệch với khung của kiểu đó làm tham chiếu, rồi chỉnh màu về cùng tông |
| 01:26.6–01:30.6 | 03 (03-10) | Continuity | Một bà cụ áo xám lạ đi ngang hậu cảnh vào nhà. VAD báo có tiếng suốt clip | MINOR | **Đã đổi** sang bản b758902a (không có người lạ, im lặng) |

## 8. Kết luận

| Mục | Kết quả |
|---|---|
| Số cảnh đã kiểm tra | 3 (01, 02 đầy đủ; 03 mới có 4/10 shot), 23 shot |
| Tổng số lỗi | 19 |
| CRITICAL | 1 |
| MAJOR | 7 |
| MINOR | 11 |
| Bắt buộc sửa | 01 (01-03, 01-06, 01-11 và cân mức âm), 03 (đủ shot, sân nhà) |
| Giữ nguyên được | 02 (chỉ cần cắt 02-06 và làm mờ biển neon khi dựng) |
| Nhất quán nhân vật | 88/100: Huệ, Na, Bin, Thật giữ tốt; Long lệch nhẹ ở góc nghiêng |
| Chất lượng hình | 82/100: ánh sáng và bối cảnh đẹp, đúng chất phim; 2 shot viền đen, 1 đạo cụ đổi màu |
| Thoại và âm thanh | 60/100: mức âm lệch lớn, 2 điểm cắt chặt tiếng, chưa kiểm được chữ và khẩu hình |
| Dựng | 70/100: thứ tự và nhịp cảnh 01–02 tốt; thiếu thẻ thời gian, cảnh 03 chưa đủ |
| **Tổng thể (phần đã có)** | **72/100** |

**FINAL RELEASE DECISION: REVISION REQUIRED.** Phim mới có 3/18 cảnh, chưa thể phát hành. Phần đã có đạt về hình và nhân vật. Các lỗi MAJOR của cảnh 01 sửa được khi dựng, trừ 01-11 phải tạo lại.

## Quyết định dựng rút ra từ review (đã đưa vào `_tools/ghep_phim.py` ngày 09/12)

| Shot | Quyết định |
|---|---|
| 01-03 | Crop 1280×656 (y=32) rồi scale 1280×720. Cắt 2,2 s hoặc 3,0 s tuỳ kết quả nghe |
| 01-06 | Crop 1280×656 (y=32) rồi scale 1280×720. Cắt 3,3 s, fade-out âm 60 ms |
| 01-09 → 01-10 | Hoà hình 0,3 s |
| 01-11 | Chờ bản tạo lại. Tạm dùng đoạn 4,0–6,0 s của bản cũ |
| Đầu cảnh 02 | Thẻ chữ "Chiều thứ Sáu" |
| 02-06 | Cắt 3,0 s, làm mờ vùng biển neon |
| 03-10 | Dùng b758902a |
| Toàn phim | Cân mức từng shot, chuẩn hoá −16 LUFS / −1,5 dBTP (shorts −14 LUFS) |
