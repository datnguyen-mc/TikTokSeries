# Báo Cáo Review Từng Khung Hình (24fps · 38.212 Khung) — *Cái Lò Trong Bếp* (Bản Full V5)

- **File kiểm chứng trực tiếp:** [Cai_Lo_Trong_Bep_FULL.mp4](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/phim/full/Cai_Lo_Trong_Bep_FULL.mp4) (`26:32.17` · `38.212` khung · `499,7 MB` · `1280×720` · `24fps`)
- **Phương pháp kiểm tra sâu (lượt 24fps đầy đủ):**
  1. Quét pixel liên tiếp từng cặp khung `(f-1 → f)` và nhảy cách 1 khung `(f-2 → f)` trên **toàn bộ 38.212 khung hình (đủ 24fps, không lấy mẫu thưa)** để bắt mọi lỗi khung lẻ, khung thừa tại biên cắt, đứng khung, nháy đen/trắng, lọt viền đen và nhảy khung nội bộ.
  2. Quét âm thanh độ phân giải **`50ms`** trên toàn bộ `1592,17s` để bắt mọi đoạn lặng số (`< -65 dB`), đỉnh quá ngưỡng và nguy cơ cắt hụt đầu/đuôi câu thoại.
  3. Trích xuất ảnh cận từng khung **`[f-2, f-1, f, f+1, f+2]`** tại toàn bộ 11 điểm nghi vấn từ chính MP4 cuối để duyệt mắt xác minh thật/giả: [forensic_jumps_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p1.jpg) · [forensic_jumps_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p2.jpg) · [proof_v5_final_from_full.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/proof_v5_final_from_full.jpg).

> [!IMPORTANT]
> **Kết luận tổng quát (38.212 khung):** Kỹ thuật đồng bộ khung & biên cắt đạt **100%** (`0` lỗi PTS/DTS, `0` khung dư biên cắt, `0` khung hỏng lẻ, `0` đứng khung, `0` nháy đen/trắng, `0` viền đen). Nhờ quét sâu 24fps + 50ms đã phát hiện thêm **4 vấn đề ẩn có thể vá sạch cục bộ ngay (0 tín dụng)** — gồm `02-16` (lò nâu tự hiện ra tại khung `5094`), `06-06` (đuôi câu lặp lọt `0,50s`), `_co_04` (`0,75s` lặng số `-180 dB`), và `06-08` (đuôi thoại hơi sát). Toàn bộ phim chỉ còn **1 lỗi rõ duy nhất từ clip gốc Flow (`01-13`)** và **6 lỗi siêu nhẹ**.

---

## 1. Kết quả quét tự động toàn bộ `38.212` khung hình (24fps)

| Tiêu chí quét trên 38.212 khung | Số lỗi phát hiện | Ghi chú |
|---|---:|---|
| Lỗi đồng bộ `PTS == DTS` & bước khung `1000` ticks | **0** | `24/1 = 24/1`, `bf = 0`, `ctts = 0`, hết giật tuyệt đối |
| Khung thừa/lạ ở đầu hoặc cuối shot (`FIRST/LAST_FRAME_STRAY`) | **0** | Toàn bộ 279 điểm cắt đều sạch tới đúng 1 khung |
| Khung hỏng/nháy 1 khung lẻ (`ONE_FRAME_GLITCH`) | **0** | Không có khung lỗi nén hay chớp ảnh tham chiếu |
| Đứng khung liên tiếp `>= 5` khung (`FROZEN_FRAMES`) | **0** | Mọi shot hình đều chuyển động tự nhiên |
| Nháy đen / nháy trắng bất thường (`DARK/WHITE_FLASH`) | **0** | Trừ các đoạn cắt đen chuyển cảnh chủ đích |
| Lọt viền đen 4 cạnh (`TOP_BOT / LEFT_RIGHT_BORDER`) | **0** | Toàn bộ 38.212 khung tràn full 16:9 |
| Điểm nhảy khung nội bộ thật sau khi duyệt mắt `f-2..f+2` | **5** | `02-11`, `02-16` *(lò pop-in)*, `04-20`, `06-03`, `10-22` *(6 điểm còn lại là chuyển động thật/overlay)* |
| Vấn đề âm thanh 50ms thật sau khi nghe/đo Whisper | **3** | `_co_04` (lặng số `-180 dB`), `06-06` (lọt đuôi lặp `0,5s`), `06-08` (đuôi hơi sát) |

---

## 2. 4 vấn đề MỚI phát hiện ở lượt quét sâu 24fps + 50ms (sửa sạch cục bộ được ngay)

| # | Mã shot | Khung / Mốc giây chính xác | Loại vấn đề | Mô tả chi tiết đo trực tiếp trên V5 FULL | Cách sửa cục bộ (0 tín dụng) |
|---:|---|---|---|---|---|
| 1 | **`02-16`** · Cái ổ cắm nóng | **`f=5093 → 5094`** (`03:32.21 → 03:32.25`) | **Lỗi hình rõ (MỚI)** | Giữa đúng 2 khung liên tiếp `5093 → 5094`, **1 chiếc lò màu nâu bật đèn bỗng tự xuất hiện** trên kệ mép trái (`x=0..220px`, xem hàng 2 [forensic_jumps_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p1.jpg)) | Crop gọn `80%` lệch phải (`crop=iw*0.80:ih*0.80:iw*0.20:ih*0.04`) — cắt sạch hoàn toàn lò pop-in mép trái, giữ bà Thu rõ nét |
| 2 | **`06-06`** · Hủy cả hai bên | **`11:12.50–11:13.00`** (`5,25s–5,75s` của shot) | **Lỗi tiếng rõ (MỚI)** | Câu gốc kết sạch ở `5,12s` (khoảng lặng `-43,9 dB` tại `5,15–5,20s`), nhưng đoạn `5,25–5,75s` vọt lên `-11,3 dB` — chính là âm tiết đầu câu lặp *"Cả hai..."* bị cắt cụt giữa chừng | Chỉnh cứng `trim_end=5.20s` (thay vì `5.75s`) → cắt đúng vào khoảng lặng `-43,9 dB`, sạch 100% |
| 3 | **`_co_04`** · Cold Open | **`00:12.55–00:13.30`** & **`00:15.10–00:15.75`** | **Lỗi tiếng nhẹ (MỚI)** | `0,75s` đầu và `0,65s` cuối đoạn bấm loa điện thoại trong Cold Open bị lặng số tuyệt đối `-180,0 dB` (khác với `04-09` trong Cảnh 04 đã có âm nền hẻm `-23,8 LUFS`) | Trộn lớp âm nền hiên nhà từ `04-01` (`-35 LUFS`) vào `_co_04` trong `build_cold_open()` |
| 4 | **`06-08`** · Chia nửa cái nhà | **`11:31.15–11:31.25`** (`9,15s–9,25s` của shot) | **Lỗi tiếng nhẹ (MỚI)** | Chữ *"không?"* kết ở `9,15s` (`-20,8 dB`), chỉ còn `0,10s` trước khi chuyển cảnh; trong khi clip gốc `CL_06-08_v1.mp4` dài tới `10,03s` | Đặt `trim_end=9.80s` để có thêm `0,55s` nhịp thở tự nhiên cuối câu |

---

## 3. Các vấn đề hình gốc từ Google Flow còn lại (chính xác từng frame & mốc giây)

### 3A. 1 lỗi rõ về liên tục bối cảnh (không thể sửa bằng crop/trim cục bộ)
| # | Mã shot | Khung / Mốc giây (V5) | Mô tả vấn đề | Trạng thái |
|---:|---|---|---|---|
| 1 | **`01-13`** · Chừa lại hai cái khay | **`f=1505..1648`** (`01:02.71–01:08.71`) | Anh Tấn đang đứng ngoài cửa lưới ở `01-10`/`01-11`, đến `01-13` bỗng đứng hẳn trong bếp trước khi bước vào đo ở `01-16` (`01:18.71`) | Prompt khóa chặt đã sẵn ở [01-13.txt](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/c01/01-13.txt) *(+ [01-05.txt](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/c01/01-05.txt) nếu muốn khôi phục cảnh đặt 2 khay bột trên bàn)* |

### 3B. 6 lỗi siêu nhẹ (đã xác minh trực tiếp bằng dải ảnh `f-2..f+2`)
| # | Mã shot | Khung / Mốc giây (V5) | Bằng chứng | Mô tả chính xác từng khung |
|---:|---|---|---|---|
| 1 | **`02-11`** · Mỗi tháng tám trăm | **`f=4329 → 4330`** (`03:00.42`, `MAD=7,89`, `ratio=17,7`) | Hàng 1 [forensic_jumps_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p1.jpg) | Nền cầu thang & khung cửa phía sau Liên dịch phải ~15px trong đúng 1 khung giữa câu thoại |
| 2 | **`04-08`** · Cứ qua coi mà | **`f=10152..10271`** (`07:03.00–07:08.00`) | [full_s04_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s04_p1.jpg) | Minh đứng ngoài hiên nói thay vì đứng sau cửa lưới như `04-07` trước và `04-11` sau |
| 3 | **`04-20`** · Em nhắn anh | **`f=11980 → 11981`** (`08:19.21`, `MAD=6,08`, `ratio=6,0`) | Hàng 4 [forensic_jumps_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p1.jpg) | Nền hẻm & tạp dề dịch nhẹ sang phải trong 1 khung giữa khoảng nghỉ 2 chữ *"Dạ"* / *"Em nhắn anh"* |
| 4 | **`06-03`** · Mở lò sẵn | **`f=15651 → 15652`** (`10:52.17`, `MAD=6,91`, `ratio=4,3`) | Hàng 5 [forensic_jumps_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p1.jpg) | Khung hình hơi phóng nhẹ ~4% vào trong đúng 1 khung giữa câu Hương nói |
| 5 | **`08-20`** · Anh nhìn mẹ | **`f=25724..25819`** (`17:51.83–17:55.83`) | [full_s08_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s08_p2.jpg) | Minh cầm khay gỗ trống thay vì khay nhôm có bánh chuối (trong khi `08-18` và `08-22` là khay nhôm) |
| 6 | **`10-22`** · Lò con mang đi hôm nay | **`f=33278 → 33279`** (`23:06.62`, `MAD=4,16`, `ratio=8,3`) | Hàng 4 [forensic_jumps_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/frame_audit_v5_24fps/forensic_jumps_p2.jpg) | *(Mới ghi nhận ở 24fps)* Đúng lúc Liên đứng dậy khỏi ghế, bếp ga & ghế đỏ hậu cảnh nhích ~8px trong 1 khung (rất khó thấy khi xem liên tục) |

---

## 4. 7 điểm máy quét báo nghi vấn nhưng đã duyệt mắt/nghe xác nhận ĐẠT SẠCH (báo động giả)

| Mã shot | Khung / Mốc giây | Lý do máy quét báo | Xác nhận thực tế sau khi duyệt `f-2..f+2` / âm thanh |
|---|---|---|---|
| `03-10` | `f=7266` (`05:02.75`) | `MAD=6,71` | ĐẠT — Dây thun đỏ bật đứt khỏi hộp xôi đúng kịch bản |
| `06-15` | `f=17546` (`12:11.08`) | `MAD=7,46` | ĐẠT — Bà Thu nhấc nhanh nắp khay nhôm |
| `06-30` | `f=19887` (`13:48.62`) | `ratio=7,1` | ĐẠT — Liên bước nhanh qua khung cửa lưới, chuyển động tự nhiên |
| `07-07` | `f=20963` (`14:33.46`) | `MAD=5,56` | ĐẠT — Liên nâng ly nước nhanh |
| `08-21` | `17:55.79` (`0,05s`) | `head_db=-19,2` | ĐẠT — Tiếng bước chân/cửa nhỏ đầu clip, không hụt thoại (*"Chưa, con đem bánh qua rồi về ăn với mẹ."* đầy đủ 100%) |
| `08-23` | `f=26121` (`18:08.38`) | `ratio=7,8` | ĐẠT — Đúng khung `0,60s` hộp chữ overlay tin nhắn *"Liên (hôm qua)..."* bật lên |
| `11-22` | `f=37625` (`26:07.71`) | `ratio=9,8` | ĐẠT — Đúng khung đèn cam trong lò tắt phụt khi chuông hẹn giờ kêu *ting* |

---

## 5. Xác nhận 8 bản vá V5 đã hoạt động hoàn hảo trên bản FULL cuối

Toàn bộ 8 hạng mục vá ở vòng V5 đều đã được kiểm chứng lại trên 38.212 khung (xem ảnh cắt trực tiếp tại [proof_v5_final_from_full.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/proof_v5_final_from_full.jpg)):
- `01-12` (`00:59.9–01:02.7`): Ảnh lò bạc thật có băng keo xanh bám mượt theo chuyển động điện thoại, `0` viền trắng, `0` nhảy khung.
- `01-19` (`01:33.7–01:40.7`): Sạch hoàn toàn thau nhôm thứ 2.
- `04-09`, `05-14`, `11-04`: Đều đã có âm nền thật (`0` cảnh báo `DEAD_SILENCE`).
- `_co_04` & `04-10`: Sạch hoàn toàn tay áo kem sai ở mép trái.
- `06-11` (`11:41.2–11:49.3`): Biến mất hoàn toàn khỏi danh sách `INTRA_JUMP`, giữ trọn 100% câu thoại *"Ba mất..."*.
- `06-31` (`13:52.9–13:57.9`): Sạch hoàn toàn chiếc lò nhỏ thừa bên bàn phải.
- `08-21` (`17:55.8–18:01.8`): Mảng tường sạch hoàn toàn, không còn dấu vết tờ lịch đỏ chữ 福.
- `10-03` (`21:12.2–21:18.2`): Sạch hoàn toàn mấy ổ bánh dưới xe đẩy.
