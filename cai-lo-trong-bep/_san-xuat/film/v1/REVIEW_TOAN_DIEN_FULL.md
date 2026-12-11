# Báo cáo Review Frame Toàn Diện — *Cái Lò Trong Bếp* (Bản Full V4)

- **File được kiểm chứng trực tiếp:** [Cai_Lo_Trong_Bep_FULL.mp4](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/phim/full/Cai_Lo_Trong_Bep_FULL.mp4)
- **Thời lượng & kích thước:** `26:33.2` (`1593,167s` · `38.236` khung hình · `477 MB` / `500,7 MB` thập phân · `1280×720` · `24fps`)
- **Phương pháp kiểm chứng:** Quét tự động toàn bộ `38.236` khung hình trực tiếp trên file MP4 thành phẩm (PTS/DTS, delta từng khung, đứng khung, nháy đen, chớp viền đen, nhảy khung nội bộ), đo âm lượng EBU R128 từng cảnh, kiểm Whisper trực tiếp các cụm VO/cắt ghép, và **duyệt mắt 100% cả 24 bảng khung hình gắn mốc giây thực tế** tại [full_audit_v5](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5).

> [!IMPORTANT]
> **Tổng kết chất lượng:** **255/270 phân đoạn (`94.4%`) ĐẠT SẠCH**, **10 lỗi siêu nhẹ** (xem thường khó nhận ra), và **chỉ còn 5 lỗi rõ** nằm ở clip gốc từ Google Flow (hiện đang bị chặn `BOT_CHECK` trên trình duyệt tự động). Kỹ thuật hình & tiếng đạt **100/100** — tuyệt đối hết giật khung hình.

---

## 1. Bảng điểm kỹ thuật & âm lượng toàn phim (kiểm chứng trực tiếp trên MP4 cuối)

| Hạng mục | Kết quả đo thực tế | Trạng thái |
|---|---|---|
| Tốc độ khung hình (`r_frame_rate` = `avg_frame_rate`) | `24/1 = 24/1` (CFR tuyệt đối, timescale `1/24000`) | ĐẠT |
| B-frames (`has_b_frames`) & bảng sắp khung (`ctts`) | `0` B-frame · `0` mục `ctts` | ĐẠT |
| Đồng bộ gói hình (`PTS == DTS`, `delta == 1000`) | **`0 / 38.236`** lỗi PTS/DTS · **`0`** khoảng hở khung | ĐẠT |
| Lỗi đứng khung / nháy đen / chớp viền đen | `0` đứng khung · `0` nháy đen · `0` chớp viền đen | ĐẠT |
| Gói âm thanh (`48 kHz stereo AAC 256k`) | `0` khoảng hở gói tiếng | ĐẠT |
| Âm lượng tổng (`EBU R128`) | **`-16,1 LUFS`** · True Peak **`-1,3 dBTP`** | ĐẠT |
| 8 shorts đồng bộ (`phim/shorts/*.mp4`) | `8/8` file đều `24/1=24/1`, `bf=0`, `ctts=0`, `0` lỗi PTS/tiếng, `-14,1` đến `-15,4 LUFS` | ĐẠT |

---

## 2. Tổng hợp 12 phần (Cold Open + Cảnh 01–11)

| Phần | Mốc giây trong bản FULL | Độ dài | Số shot | Âm lượng | Điểm | Đánh giá nhanh |
|---|---|---:|---:|---|---:|---|
| **Cold Open + Tựa phim** | `00:00.0–00:21.8` | `21.8s` | 5 | `-15.3 LUFS` / `-1.8 dBTP` | **9,5 / 10** | Móc xung đột ngay giây 2, cú twist giây 13, câu hỏi cao trào sạch người lạ giây 16, chuông lò + tựa phim giây 18,5. Chỉ 1 chi tiết siêu nhẹ ở mép trái 00:14 (tay áo kem). |
| **Cảnh 01 · Người lạ gõ cửa** | `00:21.8–01:56.1` | `94.4s` | 21 | `-16.9 LUFS` / `-1.8 dBTP` | **8,0 / 10** | Nhịp mở đầu nén gọn (12,3s vào thẳng đơn 60 cái), đã bỏ sạch 01-05 cầm bánh lơ lửng và crop sạch người lạ 01-18. Còn 3 lỗi gốc từ Flow cần lưu ý: 01-12 (ảnh nền trắng), 01-13 (Tấn đứng trong bếp sớm), 01-19 (2 thau nhôm). |
| **Cảnh 02 · Bốn triệu hai** | `01:56.1–04:10.5` | `134.4s` | 22 | `-15.0 LUFS` / `-1.9 dBTP` | **9,5 / 10** | 02-08 và 02-18 đã crop sạch người lạ; 02-17 liền khung sạch. Toàn cảnh 22 shot chỉ còn 1 lỗi siêu nhẹ 02-11 (nhích khung 03:00.4). |
| **Cảnh 03 · Ba hộp xôi** | `04:10.5–06:23.0` | `132.4s` | 23 | `-16.5 LUFS` / `-1.7 dBTP` | **10 / 10** | Sạch tuyệt đối 23/23 shot — ánh sáng, diễn xuất, đạo cụ 3 hộp xôi và tiếng chuông lò khớp hoàn hảo. |
| **Cảnh 04 · Vợ em đồng ý rồi** | `06:23.0–08:38.4` | `135.4s` | 23 | `-16.1 LUFS` / `-1.3 dBTP` | **9,0 / 10** | Mạch cảm xúc và VO loa điện thoại 04-A1 rơi đúng nhịp Liên ngước lên (07:15.5); 04-17 sạch người lạ. Có 4 chi tiết siêu nhẹ: 04-08 (Minh ngoài cửa), 04-09 (lặng nền 4,5s trước khi loa phát), 04-10 (tay áo kem mép trái), 04-20 (nhích góc nhẹ). |
| **Cảnh 05 · Nói kẹt xe đi** | `08:38.4–10:38.2` | `119.9s` | 20 | `-15.9 LUFS` / `-1.8 dBTP` | **10 / 10** | Sạch tuyệt đối 20/20 shot — thoại chị Ngọc 05-14 rõ, tin nhắn 05-17 dễ đọc, 05-19 cắt mượt. |
| **Cảnh 06 · Em hỏi anh ba lần** | `10:38.2–13:59.3` | `201.1s` | 31 | `-15.2 LUFS` / `-1.8 dBTP` | **8,8 / 10** | Đã cắt sạch lặp 06-06 và giữ trọn nhịp cao trào Liên đặt chìa khóa rời đi. Còn 1 lỗi nhảy khung rõ ở 06-11 (11:42.2) và 2 chi tiết siêu nhẹ (06-03, 06-31). |
| **Cảnh 07 · Trái trứng bảy lạng** | `13:59.3–15:57.8` | `118.4s` | 19 | `-16.1 LUFS` / `-1.9 dBTP` | **10 / 10** | Sạch tuyệt đối 19/19 shot — bối cảnh bếp Hương sáng ấm tách biệt hẳn bếp bà Thu, 07-15 cảm xúc rất mạnh, 07-17 đã cắt mượt. |
| **Cảnh 08 · Con ăn gì chưa** | `15:57.8–18:19.9` | `142.2s` | 24 | `-16.4 LUFS` / `-1.7 dBTP` | **8,8 / 10** | Sạch logo VTV (08-05), sạch nhảy bàn (08-23 + overlay tin nhắn sắc nét). Còn 1 lỗi rõ ở 08-21 (17:56.8–18:02.8: cửa dán chữ 福 đỏ + khay gỗ) và chi tiết khay gỗ ở 08-20. |
| **Cảnh 09 · Anh nói dối** | `18:19.9–21:01.0` | `161.1s` | 27 | `-16.5 LUFS` / `-1.8 dBTP` | **10 / 10** | Sạch tuyệt đối 27/27 shot — bản v3 của 09-07 không còn lặp chữ, nhịp hòa giải và gấp hộp rất mượt. |
| **Cảnh 10 · Chiều hôm sau · Đi chậm thôi** | `21:01.0–23:56.8` | `175.8s` | 28 | `-16.1 LUFS` / `-1.7 dBTP` | **9,6 / 10** | Đổi trang phục ngày 2 đồng bộ 100% (LI2, MI2, BT2, HU2), 10-14 cắt sạch, 10-27 đúng lò bạc trên xe đẩy. Chỉ 1 chi tiết rất nhỏ ở 10-03 (vài ổ bánh dưới xe đẩy). |
| **Cảnh 11 · Ba tuần sau · Nửa trái cam** | `23:56.8–26:33.2` | `156.4s` | 24 | `-18.0 LUFS` / `-1.4 dBTP` | **10 / 10** | Sạch tuyệt đối 24/24 shot — trang phục mới LI3 + BT3 đồng bộ, đủ cả 2 lò bạc & đen xuyên suốt, 11-09 đã crop sạch vai sai, VO 11-A1 rõ chữ, cảnh kết 15s đẩy nửa trái cam rất đẹp. |

---

## 3. Danh sách đầy đủ các lỗi còn sót (5 lỗi rõ + 10 lỗi siêu nhẹ) theo đúng mốc giây

### 3A. 5 lỗi rõ (đều là lỗi hình gốc từ Google Flow — chưa thay được do Flow chặn `BOT_CHECK`)

| # | Mốc giây chính xác | Shot | Cảnh | Mô tả lỗi cụ thể | Hướng xử lý |
|---:|---|---|---|---|---|
| 1 | `00:59.9–01:02.7` | `01-12` · Tấm ảnh | Cảnh 01 | Màn hình điện thoại hiện ảnh lò nền trắng kiểu TMĐT thay vì ảnh chụp trong bếp (đã nén gọn 2,8s) | Tạo lại bản v4 từ [CAN_TAO_10_SHOT_V4.md](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/CAN_TAO_10_SHOT_V4.md) |
| 2 | `01:02.7–01:08.7` | `01-13` · Chừa lại hai cái khay | Cảnh 01 | Anh Tấn đứng hẳn bên trong bếp (lệch vị trí so với 01-10/01-11 ngoài cửa và 01-16 mới bước vào) | Tạo lại bản v4 từ [CAN_TAO_10_SHOT_V4.md](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/CAN_TAO_10_SHOT_V4.md) |
| 3 | `01:33.7–01:40.7` | `01-19` · Nhấc cái thau | Cảnh 01 | Xuất hiện 2 cái thau nhôm cùng lúc trên sàn (1 cái cạnh anh Tấn, 1 cái bà Thu nhấc lên) | Tạo lại bản v4 từ [CAN_TAO_10_SHOT_V4.md](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/CAN_TAO_10_SHOT_V4.md) |
| 4 | `11:41.2–11:50.2` | `06-11` · Cái bàn sát cửa sổ | Cảnh 06 | Nhảy cắt góc máy rõ tại 11:42.2 (ratio=18.1) ngay đầu câu 'Ba mất...' nên không cắt bỏ được | Tạo lại bản v4 từ [CAN_TAO_10_SHOT_V4.md](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/CAN_TAO_10_SHOT_V4.md) |
| 5 | `17:56.8–18:02.8` | `08-21` · Về ăn với mẹ | Cảnh 08 | Sai bối cảnh nhà (khung cửa dán chữ '福' đỏ + bàn ăn khác nhà bà Thu) và khay bánh thành khay gỗ rỗng | Tạo lại bản v4 từ [CAN_TAO_10_SHOT_V4.md](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/CAN_TAO_10_SHOT_V4.md) |

### 3B. 10 lỗi siêu nhẹ (chấp nhận được khi đăng; ghi rõ để biết chính xác từng giây)

| # | Mốc giây chính xác | Shot | Cảnh | Chi tiết ghi nhận |
|---:|---|---|---|---|
| 1 | `00:12.5–00:15.8` | `_co_04` · Cold Open · Loa điện thoại 'Vợ em đồng ý rồi' | Cảnh 00 | Cắt mượt từ bấm điện thoại sang mặt Liên + giọng Minh 'Vợ em đồng ý rồi' cực đắt; mép trái 00:13.8–00:15.8 tay đưa máy mặc áo kem thay vì áo xanh rêu |
| 2 | `02:59.1–03:06.1` | `02-11` · Mỗi tháng tám trăm | Cảnh 02 | Nhích khung hình nhẹ tại 03:00.4 (ratio=10.2) giữa hai câu thoại; thoại và khẩu hình rõ |
| 3 | `07:03.0–07:08.0` | `04-08` · Cứ qua coi mà | Cảnh 04 | Minh đứng ngoài hẻm nói (trong khi 04-07 trước và 04-11 sau Minh đứng sau cửa lưới) |
| 4 | `07:08.0–07:13.0` | `04-09` · Bấm phát | Cảnh 04 | Hình anh Tấn bấm điện thoại sạch; 4,5s đầu (07:08.0–07:12.5) nền tắt tiếng hoàn toàn (-120 dB) trước khi loa điện thoại vang lên lúc 07:12.5 |
| 5 | `07:13.0–07:22.0` | `04-10` · Liên nghe | Cảnh 04 | Giọng Minh 'Vợ em đồng ý rồi' rơi cực chuẩn lúc Liên ngước lên (07:15.5); mép trái tay cầm điện thoại mặc áo kem thay vì áo xanh rêu |
| 6 | `08:17.0–08:21.0` | `04-20` · Em nhắn anh | Cảnh 04 | Nhích góc nhẹ lúc 08:18.8 ngay sau câu 'Dạ. Em nhắn anh.' |
| 7 | `10:50.2–10:56.2` | `06-03` · Mở lò sẵn | Cảnh 06 | Thoại sạch không lặp; nhích nhẹ mép lò bên phải lúc 10:52.2 |
| 8 | `13:53.9–13:58.9` | `06-31` · Bà Thu và hộp xôi | Cảnh 06 | Bàn bên phải xuất hiện thêm 1 chiếc lò nhỏ bật đèn cam trong khi lò bạc đã nằm trên kệ trái |
| 9 | `17:52.8–17:56.8` | `08-20` · Anh nhìn mẹ | Cảnh 08 | Minh cầm khay gỗ rỗng thay vì khay nhôm có bánh chuối (dù 08-18 trước và 08-22 sau là khay bánh nhôm) |
| 10 | `21:13.2–21:19.2` | `10-03` · Xe đẩy nhỏ | Cảnh 10 | Đúng trang phục mới Hương (HU2 áo nâu đất) & Liên (LI2 áo xanh rêu); xe đẩy dưới kệ có vài ổ bánh (sang 10-10 xe trống) |

> [!NOTE]
> **Ghi chú về `01-05` (Hai khay bột):** Cảnh cầm khay bột lơ lửng không hợp lý đã được **loại bỏ hoàn toàn** khỏi bản dựng (`skip: true`). Ở `00:34.1` (`01-07`), Liên xuất hiện cạnh bàn gỗ có sẵn khay bánh và sổ đặt phẳng trên bàn. Nếu sau này tạo được `CL_01-05_v4.mp4` đặt phẳng 2 khay trên bàn gỗ, chỉ cần bật lại `skip: false` là tự khớp vào `00:31.9`.

---

## 4. Bảng kiểm tra chi tiết TỪNG GIÂY · TỪNG SHOT (Toàn bộ 270 phân đoạn)

### Cold Open + Tựa phim (`00:00.0–00:21.8` · `21.8s` · `-15.3 LUFS` · Điểm: **9,5 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s00_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s00_p1.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `00:00.0–00:02.0` | `2.00s` | `_co_01` | Cold Open · Bánh trong lò + tiếng gõ cửa | ĐẠT | Bánh chuối đang nở trong lò bạc + 3 tiếng gõ cửa sắt dứt khoát lúc 00:01.0 |
| `00:02.0–00:10.0` | `8.00s` | `_co_02` | Cold Open · Anh Tấn đo cửa lấy lò | ĐẠT | Anh Tấn ngoài cửa lưới: 'Chị cho em hỏi lò nướng cô Thu bán...' rõ mặt, rõ thoại |
| `00:10.0–00:12.5` | `2.50s` | `_co_03` | Cold Open · Liên ngoái nhìn đèn đỏ lò | ĐẠT | Liên ngoái nhanh về chiếc lò đang sáng đèn đỏ phía sau |
| `00:12.5–00:15.8` | `3.25s` | `_co_04` | Cold Open · Loa điện thoại 'Vợ em đồng ý rồi' | *Lỗi siêu nhẹ* | Cắt mượt từ bấm điện thoại sang mặt Liên + giọng Minh 'Vợ em đồng ý rồi' cực đắt; mép trái 00:13.8–00:15.8 tay đưa máy mặc áo kem thay vì áo xanh rêu |
| `00:15.8–00:18.5` | `2.75s` | `_co_05` | Cold Open · 'Mẹ bán cái lò của con hả?' | ĐẠT | Liên: 'Mẹ bán cái lò của con hả?' — đã crop 86% loại sạch người lạ mép phải |
| `00:18.5–00:21.8` | `3.25s` | `TITLE` | Tựa phim · CÁI LÒ TRONG BẾP (+ tiếng chuông lò) | ĐẠT | Tựa 'CÁI LÒ TRONG BẾP' sắc nét trên nền đen + tiếng 'ting' chuông lò nướng lúc 00:18.6 |

### Cảnh 01 · Người lạ gõ cửa (`00:21.8–01:56.1` · `94.4s` · `-16.9 LUFS` · Điểm: **8,0 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s01_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s01_p1.jpg) · [full_s01_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s01_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `00:21.8–00:24.5` | `2.79s` | `01-01` | Hẻm sau mưa | ĐẠT | Hẻm Sài Gòn sau mưa + chữ '6 giờ 40 sáng' góc trái dưới gọn, dễ đọc (nén 2,8s) |
| `00:24.5–00:27.3` | `2.79s` | `01-02` | Núm hẹn giờ | ĐẠT | Tay vặn núm hẹn giờ + đèn đỏ sáng lên + miếng băng keo xanh rõ (nén 2,8s) |
| `00:27.3–00:29.6` | `2.29s` | `01-03` | Băng keo xanh | ĐẠT | Cận ngón tay chạm băng keo xanh cạnh núm nhiệt độ (nén 2,3s) |
| `00:29.6–00:31.8` | `2.21s` | `01-04` | Bánh trong lò | ĐẠT | Cận khay bánh chuối nở vàng trong ánh đèn cam của lò (nén 2,2s) |
| `00:31.8–00:34.0` | `2.21s` | `01-06` | Thau hứng nước | ĐẠT | Giọt nước dột rơi đúng giữa thau nhôm loang sóng (nén 2,2s; đã bỏ cảnh 01-05 cầm khay lơ lửng) |
| `00:34.0–00:42.6` | `8.58s` | `01-07` | Sáu mươi cái | ĐẠT | Liên đứng cạnh bàn gỗ có sẵn khay bánh + sổ, nghe điện thoại đơn 60 cái rõ mặt/thoại |
| `00:42.6–00:45.1` | `2.50s` | `01-08` | Dây vàng | ĐẠT | Tay gạt 3 hộp bánh buộc dây vàng trên bàn gỗ rõ đạo cụ (nén 2,5s) |
| `00:45.1–00:47.9` | `2.79s` | `01-09` | Tiếng gõ cửa | ĐẠT | Liên hạ máy, nghe 3 tiếng gõ cửa quay phắt sang phải — sạch hoàn toàn |
| `00:47.9–00:55.9` | `8.00s` | `01-10` | Người lạ | ĐẠT | Anh Tấn đứng ngoài cửa lưới với thước dây vàng, thoại khớp khẩu hình 100% |
| `00:55.9–00:59.9` | `4.00s` | `01-11` | Lò nướng nào | ĐẠT | Liên sững người ở cửa lưới: 'Lò nướng nào anh?' |
| `00:59.9–01:02.7` | `2.79s` | `01-12` | Tấm ảnh | **LỖI RÕ** | Màn hình điện thoại hiện ảnh lò nền trắng kiểu TMĐT thay vì ảnh chụp trong bếp (đã nén gọn 2,8s) |
| `01:02.7–01:08.7` | `6.00s` | `01-13` | Chừa lại hai cái khay | **LỖI RÕ** | Anh Tấn đứng hẳn bên trong bếp (lệch vị trí so với 01-10/01-11 ngoài cửa và 01-16 mới bước vào) |
| `01:08.7–01:13.7` | `5.00s` | `01-14` | Đèn đỏ | ĐẠT | Liên ngoái nhìn lại đèn đỏ của chiếc lò đang chạy trong bếp |
| `01:13.7–01:18.7` | `5.00s` | `01-15` | Bà Thu xuống | ĐẠT | Bà Thu đi cầu thang xuống cầm túi thuốc: 'Ủa, cô hẹn chín giờ mà.' |
| `01:18.7–01:24.7` | `6.00s` | `01-16` | Ghé đo | ĐẠT | Anh Tấn bước vào kéo thước dây vàng, thoại sạch |
| `01:24.7–01:28.7` | `4.00s` | `01-17` | Đo cửa | ĐẠT | Cận tay kéo thước dây đo khung cửa, đúng tay áo xanh rêu |
| `01:28.7–01:33.7` | `5.00s` | `01-18` | Mẹ bán cái lò | ĐẠT | Liên: 'Mẹ bán cái lò của con hả?' — đã crop 86% sạch hoàn toàn người lạ mép phải |
| `01:33.7–01:40.7` | `7.00s` | `01-19` | Nhấc cái thau | **LỖI RÕ** | Xuất hiện 2 cái thau nhôm cùng lúc trên sàn (1 cái cạnh anh Tấn, 1 cái bà Thu nhấc lên) |
| `01:40.7–01:46.7` | `6.00s` | `01-20` | Để người ta đo | ĐẠT | Bà Thu ôm thau nhôm: 'Để người ta đo xong đã. Nước tới chân rồi kìa.' |
| `01:46.7–01:50.7` | `4.00s` | `01-21` | Liên nhìn xuống | ĐẠT | Cận mặt Liên cụp mắt xuống sàn, cảm xúc tốt |
| `01:50.7–01:55.7` | `5.00s` | `01-22` | Giọt nước | ĐẠT | Giọt nước rơi chính giữa vệt ướt trên gạch bông nơi thau vừa nhấc đi — kết Cảnh 01 xuất sắc |
| `01:55.7–01:56.1` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 02 · Bốn triệu hai (`01:56.1–04:10.5` · `134.4s` · `-15.0 LUFS` · Điểm: **9,5 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s02_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s02_p1.jpg) · [full_s02_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s02_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `01:56.1–02:01.1` | `5.00s` | `02-01` | Kéo cửa lưới | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:01.1–02:07.1` | `6.00s` | `02-02` | Cái ly đong | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:07.1–02:11.1` | `4.00s` | `02-03` | Bán bao nhiêu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:11.1–02:17.1` | `6.00s` | `02-04` | Bốn triệu hai | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:17.1–02:24.1` | `7.00s` | `02-05` | Trả cọc lại | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:24.1–02:32.1` | `8.00s` | `02-06` | Dời đơn đi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:32.1–02:36.1` | `4.00s` | `02-07` | Trần nhà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:36.1–02:44.1` | `8.00s` | `02-08` | Hai triệu tiền nhà | ĐẠT | Đã crop 88% loại sạch hoàn toàn vai người lạ mép phải |
| `02:44.1–02:53.1` | `9.00s` | `02-09` | Để nguyên trong tủ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:53.1–02:59.1` | `6.00s` | `02-10` | Tắt bếp | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `02:59.1–03:06.1` | `7.00s` | `02-11` | Mỗi tháng tám trăm | *Lỗi siêu nhẹ* | Nhích khung hình nhẹ tại 03:00.4 (ratio=10.2) giữa hai câu thoại; thoại và khẩu hình rõ |
| `03:06.1–03:13.1` | `7.00s` | `02-12` | Đợi đúng ngày lương | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:13.1–03:20.1` | `7.00s` | `02-13` | Mẹ nhớ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:20.1–03:27.1` | `7.00s` | `02-14` | Chặt con gà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:27.1–03:31.1` | `4.00s` | `02-15` | Dọn bàn được mà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:31.1–03:37.1` | `6.00s` | `02-16` | Cái ổ cắm nóng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:37.1–03:42.1` | `5.00s` | `02-17` | Phích cắm ấm | ĐẠT | Đã đổi về bản v1 liền khung duy nhất (hết hẳn lỗi ghép đôi màn hình), tay chạm phích cắm ấm tự nhiên |
| `03:42.1–03:50.1` | `8.00s` | `02-18` | Mẹ nói với ai | ĐẠT | Đã crop 88% loại sạch hoàn toàn mặt người lạ mép phải |
| `03:50.1–03:55.1` | `5.00s` | `02-19` | Uống hết nước | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:55.1–03:59.1` | `4.00s` | `02-20` | Chồng con rồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `03:59.1–04:03.1` | `4.00s` | `02-21` | Liên đứng im | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:03.1–04:10.1` | `7.00s` | `02-22` | Dựng lại đôi dép | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:10.1–04:10.5` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 03 · Ba hộp xôi (`04:10.5–06:23.0` · `132.4s` · `-16.5 LUFS` · Điểm: **10 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s03_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s03_p1.jpg) · [full_s03_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s03_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `04:10.5–04:16.5` | `6.00s` | `03-01` | Ba hộp xôi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:16.5–04:23.5` | `7.00s` | `03-02` | Ăn miếng rồi uống thuốc | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:23.5–04:27.5` | `4.00s` | `03-03` | Anh biết chưa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:27.5–04:32.5` | `5.00s` | `03-04` | Đèn đỏ vẫn sáng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:32.5–04:38.5` | `6.00s` | `03-05` | Tính đăng thử | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:38.5–04:44.5` | `6.00s` | `03-06` | Con bảo cứ nhận cọc | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:44.5–04:49.5` | `5.00s` | `03-07` | Con tưởng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:49.5–04:55.5` | `6.00s` | `03-08` | Mẹ nhắn rõ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:55.5–04:59.5` | `4.00s` | `03-09` | Liên nghe | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `04:59.5–05:04.5` | `5.00s` | `03-10` | Dây thun đứt | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:04.5–05:09.5` | `5.00s` | `03-11` | Nói từ từ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:09.5–05:16.5` | `7.00s` | `03-12` | Vậy vô đây | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:16.5–05:21.5` | `5.00s` | `03-13` | Tối qua | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:21.5–05:26.5` | `5.00s` | `03-14` | Sáng em làm bánh | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:26.5–05:34.5` | `8.00s` | `03-15` | Trông mẻ thứ hai | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:34.5–05:39.5` | `5.00s` | `03-16` | Lúc đó anh biết chưa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:39.5–05:45.5` | `6.00s` | `03-17` | Cái muỗng cong | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:45.5–05:51.5` | `6.00s` | `03-18` | Anh tính sáng nói | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:51.5–05:55.5` | `4.00s` | `03-19` | Chuông lò | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `05:55.5–06:03.5` | `8.00s` | `03-20` | Bê khay nóng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:03.5–06:10.5` | `7.00s` | `03-21` | Giờ em thức rồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:10.5–06:18.5` | `8.00s` | `03-22` | Dừng một nhịp | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:18.5–06:22.5` | `4.00s` | `03-23` | Liên nhìn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:22.5–06:23.0` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 04 · Vợ em đồng ý rồi (`06:23.0–08:38.4` · `135.4s` · `-16.1 LUFS` · Điểm: **9,0 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s04_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s04_p1.jpg) · [full_s04_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s04_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `06:23.0–06:28.0` | `5.00s` | `04-01` | Tấn quay lại | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:28.0–06:33.0` | `5.00s` | `04-02` | Găng lò trên bậu cửa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:33.0–06:41.0` | `8.00s` | `04-03` | Xin hủy | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:41.0–06:45.0` | `4.00s` | `04-04` | Gọi anh Minh ra | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:45.0–06:53.0` | `8.00s` | `04-05` | Em từng tới nhà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:53.0–06:59.0` | `6.00s` | `04-06` | Em tìm cái khác | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `06:59.0–07:03.0` | `4.00s` | `04-07` | Sau cửa lưới | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `07:03.0–07:08.0` | `5.00s` | `04-08` | Cứ qua coi mà | *Lỗi siêu nhẹ* | Minh đứng ngoài hẻm nói (trong khi 04-07 trước và 04-11 sau Minh đứng sau cửa lưới) |
| `07:08.0–07:13.0` | `5.00s` | `04-09` | Bấm phát | *Lỗi siêu nhẹ* | Hình anh Tấn bấm điện thoại sạch; 4,5s đầu (07:08.0–07:12.5) nền tắt tiếng hoàn toàn (-120 dB) trước khi loa điện thoại vang lên lúc 07:12.5 |
| `07:13.0–07:22.0` | `9.00s` | `04-10` | Liên nghe | *Lỗi siêu nhẹ* | Giọng Minh 'Vợ em đồng ý rồi' rơi cực chuẩn lúc Liên ngước lên (07:15.5); mép trái tay cầm điện thoại mặc áo kem thay vì áo xanh rêu |
| `07:22.0–07:26.0` | `4.00s` | `04-11` | Bàn tay trên cửa lưới | ĐẠT | Bàn tay Minh đặt trên cửa lưới khựng lại khi tin nhắn thoại kết thúc |
| `07:26.0–07:30.0` | `4.00s` | `04-12` | Tắt loa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `07:30.0–07:37.0` | `7.00s` | `04-13` | Đồng ý hồi nào | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `07:37.0–07:43.0` | `6.00s` | `04-14` | Em sẽ đồng ý | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `07:43.0–07:49.0` | `6.00s` | `04-15` | Lúc nào để nghe | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `07:49.0–07:56.0` | `7.00s` | `04-16` | Thả tay | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `07:56.0–08:02.0` | `6.00s` | `04-17` | Cho cô tới chín giờ | ĐẠT | Bản v3 sạch hoàn toàn người lạ mép trái, bà Thu & Minh đúng trang phục |
| `08:02.0–08:09.0` | `7.00s` | `04-18` | Xe em đã gọi rồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:09.0–08:17.0` | `8.00s` | `04-19` | Hai trăm tiền xe | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:17.0–08:21.0` | `4.00s` | `04-20` | Em nhắn anh | *Lỗi siêu nhẹ* | Nhích góc nhẹ lúc 08:18.8 ngay sau câu 'Dạ. Em nhắn anh.' |
| `08:21.0–08:26.0` | `5.00s` | `04-21` | Tấn đi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:26.0–08:32.0` | `6.00s` | `04-22` | Để cửa mở | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:32.0–08:38.0` | `6.00s` | `04-23` | Chiếc lò đã tắt | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:38.0–08:38.4` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 05 · Nói kẹt xe đi (`08:38.4–10:38.2` · `119.9s` · `-15.9 LUFS` · Điểm: **10 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s05_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s05_p1.jpg) · [full_s05_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s05_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `08:38.4–08:44.4` | `6.00s` | `05-01` | Chia lại bột | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:44.4–08:50.4` | `6.00s` | `05-02` | Hộp gấp kiểu nào | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:50.4–08:55.4` | `5.00s` | `05-03` | Chuyển lại tiền cọc | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `08:55.4–09:02.4` | `7.00s` | `05-04` | Tới thứ sáu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:02.4–09:07.4` | `5.00s` | `05-05` | Khoản sửa xe | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:07.4–09:12.4` | `5.00s` | `05-06` | Minh không nói | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:12.4–09:18.4` | `6.00s` | `05-07` | Sao anh biết | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:18.4–09:24.4` | `6.00s` | `05-08` | Mẹ bấm mã hay sai | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:24.4–09:29.4` | `5.00s` | `05-09` | Liên nhìn anh | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:29.4–09:34.4` | `5.00s` | `05-10` | Điện thoại reo | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:34.4–09:39.4` | `5.00s` | `05-11` | Nói kẹt xe đi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:39.4–09:47.4` | `8.00s` | `05-12` | Bếp nhà em trục trặc | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:47.4–09:56.4` | `9.00s` | `05-13` | Mười giờ em gọi lại | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `09:56.4–10:05.4` | `9.00s` | `05-14` | Nghe chị Ngọc | ĐẠT | Tiếng chị Ngọc qua loa điện thoại rõ từng chữ ('Mười hai giờ chị còn xoay được...') |
| `10:05.4–10:09.4` | `4.00s` | `05-15` | Dạ em nhớ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `10:09.4–10:14.4` | `5.00s` | `05-16` | Cúp máy | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `10:14.4–10:20.4` | `6.00s` | `05-17` | Tin nhắn cũ | ĐẠT | Tin nhắn cũ overlay 'Tin nhắn cũ · Liên: Để em' căn giữa gọn, dễ đọc |
| `10:20.4–10:28.4` | `8.00s` | `05-18` | Gọi chị Hương | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `10:28.4–10:33.8` | `5.46s` | `05-19` | Gập nhầm mép | ĐẠT | Đã cắt bỏ nhảy khung đầu (trim_start=1,55s), Minh gấp hộp mượt |
| `10:33.8–10:37.8` | `4.00s` | `05-20` | Đường gấp trắng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `10:37.8–10:38.2` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 06 · Em hỏi anh ba lần (`10:38.2–13:59.3` · `201.1s` · `-15.2 LUFS` · Điểm: **8,8 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s06_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s06_p1.jpg) · [full_s06_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s06_p2.jpg) · [full_s06_p3.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s06_p3.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `10:38.2–10:44.2` | `6.00s` | `06-01` | Hương sang | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `10:44.2–10:50.2` | `6.00s` | `06-02` | Chuyện trong nhà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `10:50.2–10:56.2` | `6.00s` | `06-03` | Mở lò sẵn | *Lỗi siêu nhẹ* | Thoại sạch không lặp; nhích nhẹ mép lò bên phải lúc 10:52.2 |
| `10:56.2–11:01.2` | `5.00s` | `06-04` | Đặt nắp xuống | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:01.2–11:07.2` | `6.00s` | `06-05` | Giữ mép nắp | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:07.2–11:13.0` | `5.75s` | `06-06` | Hủy cả hai bên | ĐẠT | Đã cắt cứng tại 5,75s loại sạch 100% cụm lặp 'Cả hai bên hả?', Whisper xác nhận sạch hoàn toàn |
| `11:13.0–11:22.0` | `9.00s` | `06-07` | Thợ cứ tới coi mái | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:22.0–11:31.2` | `9.25s` | `06-08` | Chia nửa cái nhà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:31.2–11:35.2` | `4.00s` | `06-09` | Buông tay | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:35.2–11:41.2` | `6.00s` | `06-10` | Con nghe thiệt | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:41.2–11:50.2` | `9.00s` | `06-11` | Cái bàn sát cửa sổ | **LỖI RÕ** | Nhảy cắt góc máy rõ tại 11:42.2 (ratio=18.1) ngay đầu câu 'Ba mất...' nên không cắt bỏ được |
| `11:50.2–11:57.9` | `7.67s` | `06-12` | Mẹ nhớ bữa đó | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `11:57.9–12:04.9` | `7.00s` | `06-13` | Công chuyện có tự hết đâu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:04.9–12:10.9` | `6.00s` | `06-14` | Chuyện của mẹ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:10.9–12:15.9` | `5.00s` | `06-15` | Khóa chốt | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:15.9–12:24.9` | `9.00s` | `06-16` | Ngửa tay xin | ĐẠT | Bản v3 sạch hoàn toàn lỗi lặp chữ |
| `12:24.9–12:31.9` | `7.00s` | `06-17` | Đồ con kiếm tiền | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:31.9–12:37.9` | `6.00s` | `06-18` | Ai phải đứng trước cửa xin | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:37.9–12:43.9` | `6.00s` | `06-19` | Hai túi nguyên liệu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:43.9–12:50.9` | `7.00s` | `06-20` | Lát vợ chồng con tính | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:50.9–12:55.9` | `5.00s` | `06-21` | Anh nói với mẹ đi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `12:55.9–13:01.9` | `6.00s` | `06-22` | Bà đợi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:01.9–13:06.9` | `5.00s` | `06-23` | Để lát anh coi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:06.9–13:12.9` | `6.00s` | `06-24` | Liên đứng im | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:12.9–13:18.9` | `6.00s` | `06-25` | Chìa khóa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:18.9–13:26.9` | `8.00s` | `06-26` | Tối nay em ngủ bên chị Hương | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:26.9–13:31.9` | `5.00s` | `06-27` | Vì cái lò hả | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:31.9–13:38.9` | `7.00s` | `06-28` | Ba lần từ sáng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:38.9–13:44.9` | `6.00s` | `06-29` | Nhấc hai khay | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:44.9–13:53.9` | `9.00s` | `06-30` | Cửa lưới tự đóng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `13:53.9–13:58.9` | `5.00s` | `06-31` | Bà Thu và hộp xôi | *Lỗi siêu nhẹ* | Bàn bên phải xuất hiện thêm 1 chiếc lò nhỏ bật đèn cam trong khi lò bạc đã nằm trên kệ trái |
| `13:58.9–13:59.3` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 07 · Trái trứng bảy lạng (`13:59.3–15:57.8` · `118.4s` · `-16.1 LUFS` · Điểm: **10 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s07_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s07_p1.jpg) · [full_s07_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s07_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `13:59.3–14:04.3` | `5.00s` | `07-01` | Lò cửa kính tối | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:04.3–14:09.3` | `5.00s` | `07-02` | Chép mức nhiệt | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:09.3–14:16.3` | `7.00s` | `07-03` | Lửa dưới mạnh | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:16.3–14:21.3` | `5.00s` | `07-04` | Còn để bên kia | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:21.3–14:27.3` | `6.00s` | `07-05` | Tay em đang run | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:27.3–14:32.3` | `5.00s` | `07-06` | Chống tay lên bàn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:32.3–14:40.3` | `8.00s` | `07-07` | Ly nước | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:40.3–14:47.3` | `7.00s` | `07-08` | Đỡ tốn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:47.3–14:53.3` | `6.00s` | `07-09` | Đỡ tốn thiệt | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `14:53.3–15:00.3` | `7.00s` | `07-10` | Tính theo buổi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:00.3–15:06.3` | `6.00s` | `07-11` | Báo nhau | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:06.3–15:13.3` | `7.00s` | `07-12` | Thuê thử hai tuần | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:13.3–15:18.3` | `5.00s` | `07-13` | Ngăn dưới bàn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:18.3–15:27.3` | `9.00s` | `07-14` | Bảy lạng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:27.3–15:34.3` | `7.00s` | `07-15` | Bật cười | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:34.3–15:39.3` | `5.00s` | `07-16` | Vài giây | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:39.3–15:45.3` | `6.00s` | `07-17` | Nhắn Minh | ĐẠT | Đã cắt bỏ nhảy khung cuối (trim_end=6,00s), Liên xem điện thoại mượt |
| `15:45.3–15:52.3` | `7.00s` | `07-18` | Đẩy khay vào | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:52.3–15:57.3` | `5.00s` | `07-19` | Cài báo thức | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `15:57.3–15:57.8` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 08 · Con ăn gì chưa (`15:57.8–18:19.9` · `142.2s` · `-16.4 LUFS` · Điểm: **8,8 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s08_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s08_p1.jpg) · [full_s08_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s08_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `15:57.8–16:04.8` | `7.00s` | `08-01` | Phong bì dưới chồng áo | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:04.8–16:10.8` | `6.00s` | `08-02` | Một triệu hai | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:10.8–16:17.8` | `7.00s` | `08-03` | Tránh nắng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:17.8–16:24.8` | `7.00s` | `08-04` | Kê cao lên | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:24.8–16:32.8` | `8.00s` | `08-05` | Gọi Tấn | ĐẠT | Bản v3 sạch hoàn toàn logo VTV góc trên phải |
| `16:32.8–16:38.8` | `6.00s` | `08-06` | Năm phút | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:38.8–16:43.8` | `5.00s` | `08-07` | Kéo ghế ngồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:43.8–16:49.8` | `6.00s` | `08-08` | Hẹn rồi lật | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:49.8–16:56.8` | `7.00s` | `08-09` | Ảnh hỏi con hai lần | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `16:56.8–17:01.8` | `5.00s` | `08-10` | Mai cái mái ai lo | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:01.8–17:08.8` | `7.00s` | `08-11` | Số thợ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:08.8–17:14.8` | `6.00s` | `08-12` | Bấy nhiêu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:14.8–17:21.8` | `7.00s` | `08-13` | Mẹ tưởng con lo được | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:21.8–17:29.8` | `8.00s` | `08-14` | Cho mẹ yên | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:29.8–17:34.8` | `5.00s` | `08-15` | Hộp xôi nguội | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:34.8–17:39.8` | `5.00s` | `08-16` | Để nó đi luôn hả | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:39.8–17:44.8` | `5.00s` | `08-17` | Cô ấy hỏi con trước | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:44.8–17:48.8` | `4.00s` | `08-18` | Cầm khay bánh | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:48.8–17:52.8` | `4.00s` | `08-19` | Con ăn gì chưa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `17:52.8–17:56.8` | `4.00s` | `08-20` | Anh nhìn mẹ | *Lỗi siêu nhẹ* | Minh cầm khay gỗ rỗng thay vì khay nhôm có bánh chuối (dù 08-18 trước và 08-22 sau là khay bánh nhôm) |
| `17:56.8–18:02.8` | `6.00s` | `08-21` | Về ăn với mẹ | **LỖI RÕ** | Sai bối cảnh nhà (khung cửa dán chữ '福' đỏ + bàn ăn khác nhà bà Thu) và khay bánh thành khay gỗ rỗng |
| `18:02.8–18:08.8` | `6.00s` | `08-22` | Đổi tay xách khay | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:08.8–18:14.5` | `5.75s` | `08-23` | Tin nhắn hôm qua | ĐẠT | Đã cắt bỏ đoạn nhảy bàn đầu (trim_start=2,25s), overlay tin nhắn hôm qua căn giữa sắc nét |
| `18:14.5–18:19.5` | `5.00s` | `08-24` | Đặt điện thoại xuống | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:19.5–18:19.9` | `0.42s` | `BLK_10` | Cắt đen chuyển cảnh (0.42s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

### Cảnh 09 · Anh nói dối (`18:19.9–21:01.0` · `161.1s` · `-16.5 LUFS` · Điểm: **10 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s09_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s09_p1.jpg) · [full_s09_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s09_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `18:19.9–18:25.9` | `6.00s` | `09-01` | Gấp lại sáu hộp | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:25.9–18:31.9` | `6.00s` | `09-02` | Minh tới | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:31.9–18:36.9` | `5.00s` | `09-03` | Tin nhắn của Tấn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:36.9–18:41.9` | `5.00s` | `09-04` | Anh đã trả | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:41.9–18:45.9` | `4.00s` | `09-05` | Dạ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:45.9–18:51.9` | `6.00s` | `09-06` | Kéo ghế ra | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `18:51.9–18:58.9` | `7.00s` | `09-07` | Anh nói dối | ĐẠT | Bản v3 hết hoàn toàn lỗi lặp câu cao trào 'Anh nói dối' |
| `18:58.9–19:06.9` | `8.00s` | `09-08` | Tới sát cửa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:06.9–19:12.9` | `6.00s` | `09-09` | Hương ra sân | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:12.9–19:19.0` | `6.08s` | `09-10` | Em để lò chạy nhiều | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:19.0–19:25.0` | `6.00s` | `09-11` | Sơ suất chỗ nào | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:25.0–19:29.0` | `4.00s` | `09-12` | Anh biết | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:29.0–19:34.0` | `5.00s` | `09-13` | Giờ em nói anh mới biết | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:34.0–19:39.0` | `5.00s` | `09-14` | Gật đầu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:39.0–19:43.0` | `4.00s` | `09-15` | Mười giờ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:43.0–19:49.0` | `6.00s` | `09-16` | Em có lò rồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:49.0–19:56.0` | `7.00s` | `09-17` | Sáu mươi cái đủ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `19:56.0–20:02.0` | `6.00s` | `09-18` | Anh gấp được không | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:02.0–20:09.0` | `7.00s` | `09-19` | Gài hai tai giấy | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:09.0–20:17.0` | `8.00s` | `09-20` | Nắp khép đúng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:17.0–20:23.0` | `6.00s` | `09-21` | Em cần gì nhắn anh | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:23.0–20:33.0` | `10.00s` | `09-22` | Quyển sổ màu nâu | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:33.0–20:37.0` | `4.00s` | `09-23` | Ừ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:37.0–20:43.0` | `6.00s` | `09-24` | Chuông lò | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:43.0–20:48.0` | `5.00s` | `09-25` | Anh giữ chỗ này | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:48.0–20:56.0` | `8.00s` | `09-26` | Hơi nóng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `20:56.0–21:01.0` | `5.00s` | `09-27` | Minh ôm chồng hộp | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |

### Cảnh 10 · Chiều hôm sau · Đi chậm thôi (`21:01.0–23:56.8` · `175.8s` · `-16.1 LUFS` · Điểm: **9,6 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s10_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s10_p1.jpg) · [full_s10_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s10_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `21:01.0–21:03.2` | `2.21s` | `CARD_10` | Thẻ chữ · Chiều hôm sau | ĐẠT | Thẻ chữ chuyển thời gian sắc nét, fade vào/ra mượt |
| `21:03.2–21:08.2` | `5.00s` | `10-01` | Vệt phấn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:08.2–21:13.2` | `5.00s` | `10-02` | Chiếc lò đã nguội | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:13.2–21:19.2` | `6.00s` | `10-03` | Xe đẩy nhỏ | *Lỗi siêu nhẹ* | Đúng trang phục mới Hương (HU2 áo nâu đất) & Liên (LI2 áo xanh rêu); xe đẩy dưới kệ có vài ổ bánh (sang 10-10 xe trống) |
| `21:19.2–21:25.2` | `6.00s` | `10-04` | Khiêng từ dưới đáy | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:25.2–21:31.2` | `6.00s` | `10-05` | Túi nhỏ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:31.2–21:35.2` | `4.00s` | `10-06` | Cái chân cao su | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:35.2–21:40.2` | `5.00s` | `10-07` | Con tìm mấy tháng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:40.2–21:45.2` | `5.00s` | `10-08` | Dưới tủ gạo | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:45.2–21:51.2` | `6.00s` | `10-09` | Miếng bìa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `21:51.2–21:55.2` | `4.00s` | `10-10` | Hương ra ngoài chờ | ĐẠT | Đúng trang phục HU2, đẩy xe ra ngoài chờ mượt |
| `21:55.2–22:01.2` | `6.00s` | `10-11` | Lịch nướng | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:01.2–22:11.2` | `10.00s` | `10-12` | Mẹ mới đi hỏi thằng Minh | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:11.2–22:16.2` | `5.00s` | `10-13` | Liên nhìn bà | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:16.2–22:19.8` | `3.54s` | `10-14` | Mẹ xin lỗi con | ĐẠT | Đã cắt gọn tại 3,55s loại sạch nhảy khung cuối, câu 'Mẹ xin lỗi con' rõ và lắng |
| `22:19.8–22:28.8` | `9.00s` | `10-15` | Dời mấy cái tô | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:28.8–22:35.8` | `7.00s` | `10-16` | Kéo ghế ngồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:35.8–22:41.8` | `6.00s` | `10-17` | Đi liền | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:41.8–22:49.8` | `8.00s` | `10-18` | Cho xong chuyện | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:49.8–22:53.8` | `4.00s` | `10-19` | Nhìn vệt phấn | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `22:53.8–23:00.8` | `7.00s` | `10-20` | Thợ coi rồi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:00.8–23:06.8` | `6.00s` | `10-21` | Tờ báo giá | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:06.8–23:15.8` | `9.00s` | `10-22` | Lò con mang đi hôm nay | ĐẠT | Crop cố định bỏ chớp viền đen; Liên đứng dậy tự nhiên (không phải nhảy khung) |
| `23:15.8–23:23.8` | `8.00s` | `10-23` | Chèn khe cửa kính | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:23.8–23:28.8` | `5.00s` | `10-24` | Đi chậm thôi | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:28.8–23:36.8` | `8.00s` | `_EXTRA_10_24B` | Nối · Minh & Liên khiêng lò lên xe đẩy | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:36.8–23:43.8` | `7.00s` | `10-25` | Bánh xe mắc lại | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:43.8–23:51.8` | `8.00s` | `10-26` | Cùng nhấc | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `23:51.8–23:56.8` | `5.00s` | `10-27` | Buông tay | ĐẠT | Bản v3 đúng chiếc lò nướng bạc trên xe đẩy (hết lỗi xe bánh ngọt) |

### Cảnh 11 · Ba tuần sau · Nửa trái cam (`23:56.8–26:33.2` · `156.4s` · `-18.0 LUFS` · Điểm: **10 / 10**)
*Bảng ảnh đối chiếu trực tiếp từ bản FULL:* [full_s11_p1.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s11_p1.jpg) · [full_s11_p2.jpg](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/review/full_audit_v5/full_s11_p2.jpg)

| Mốc giây | Độ dài | Mã shot | Nội dung | Kết quả | Ghi chú review khung & tiếng |
|---|---:|---|---|---|---|
| `23:56.8–23:59.0` | `2.21s` | `CARD_11` | Thẻ chữ · Ba tuần sau | ĐẠT | Thẻ chữ chuyển thời gian sắc nét, fade vào/ra mượt |
| `23:59.0–24:05.0` | `6.00s` | `11-01` | Hai chiếc lò | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:05.0–24:09.0` | `4.00s` | `11-02` | Băng keo còn nguyên | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:09.0–24:13.0` | `4.00s` | `11-03` | Ngăn có khóa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:13.0–24:18.5` | `5.54s` | `11-04` | Cân bột | ĐẠT | Đúng trang phục mới LI3 (áo trắng ngà tạp dề xanh đậm) + đủ cả 2 lò bạc & đen; cắt bỏ nhảy góc đầu, lồng VO Minh rõ từng chữ |
| `24:18.5–24:24.5` | `6.00s` | `11-05` | Liên nghe | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:24.5–24:33.5` | `9.00s` | `11-06` | Nhắn lại | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:33.5–24:38.5` | `5.00s` | `11-07` | Tiếp tục cân | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:38.5–24:44.5` | `6.00s` | `11-08` | Túi cam | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:44.5–24:51.5` | `7.00s` | `11-09` | Mẹ vô được không | ĐẠT | Đã crop 78% loại sạch 100% vai áo hoa sai trang phục mép phải; bà Thu đứng ngoài ngạch cửa rất đẹp |
| `24:51.5–24:58.5` | `7.00s` | `11-10` | Cái ghế chất hộp | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `24:58.5–25:05.5` | `7.00s` | `11-11` | Mẹ ngồi đây | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:05.5–25:12.5` | `7.00s` | `11-12` | Trái có cuống khô | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:12.5–25:18.5` | `6.00s` | `11-13` | Hai cái trong tủ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:18.5–25:25.5` | `7.00s` | `11-14` | Thằng Minh ăn mất | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:25.5–25:31.5` | `6.00s` | `11-15` | Để riêng cho mẹ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:31.5–25:36.5` | `5.00s` | `11-16` | Có dư hả | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:36.5–25:42.5` | `6.00s` | `11-17` | Lật sổ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:42.5–25:49.5` | `7.00s` | `11-18` | Một cái cho mẹ | ĐẠT | Đúng LI3 + BT3 + hiển thị rõ cả 2 lò bạc & đen phía sau |
| `25:49.5–25:54.5` | `5.00s` | `11-19` | Cười nhẹ | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `25:54.5–25:59.2` | `4.67s` | `11-20` | Vỏ mỏng | ĐẠT | Đã cắt bỏ đoạn lật bếp đầu (trim_start=3,35s), bà Thu gọt cam và lau bàn mượt |
| `25:59.2–26:06.2` | `7.00s` | `11-21` | Cái đĩa | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `26:06.2–26:10.2` | `4.00s` | `11-22` | Chuông lò | ĐẠT | Cận lò bạc có băng keo xanh + đèn cam tắt đúng tiếng chuông 'ting' lúc 26:08.8 |
| `26:10.2–26:16.2` | `6.00s` | `11-23` | Mở lò | ĐẠT | Mặt, trang phục, bối cảnh, khung hình và thoại sạch |
| `26:16.2–26:31.2` | `15.00s` | `11-24` | Nửa trái cam | ĐẠT | Cảnh kết 15s xuất sắc: đủ LI3 + BT3 + khay bánh chuối + nửa trái cam đẩy qua bàn + cả 2 lò bạc & đen rồi cắt đen 2s |
| `26:31.2–26:33.2` | `2.00s` | `BLK_48` | Cắt đen chuyển cảnh (2.00s) | ĐẠT | Chuyển cảnh đen sạch, 0 nhiễu |

---

## 5. Kết luận & Khuyến nghị hành động

1. **Đã đủ chuẩn phát hành ngay nếu muốn đăng sớm:** Toàn bộ 5 cảnh trục cảm xúc chính (`Cảnh 03`, `Cảnh 05`, `Cảnh 07`, `Cảnh 09`, `Cảnh 11`) đạt **10/10 sạch tuyệt đối**, Cold Open `18,5s` rất bắt nhịp, kỹ thuật hình/tiếng CFR `0` lỗi trên `38.236` khung.
2. **Nếu muốn bản hoàn hảo 10/10 không tì vết:** Chỉ cần bạn tự tạo trên Chrome/Safari thường **đúng 5 clip lỗi rõ** (`01-12`, `01-13`, `01-19`, `06-11`, `08-21`, cộng thêm `01-05` nếu muốn có thêm cảnh đặt 2 khay bột trên bàn) theo prompt sẵn trong [CAN_TAO_10_SHOT_V4.md](file:///Users/iseul-a/Documents/TikTokSeries/cai-lo-trong-bep/_san-xuat/film/v1/CAN_TAO_10_SHOT_V4.md) và thả vào `film/v1/clips/` — ngoài ra mình có thể trộn thêm 1 lớp âm nền hẻm cực nhẹ (`-38 dB`) vào 4,5s đầu của `04-09` (`07:08.0–07:12.5`) để tiếng nền liền mạch tuyệt đối.