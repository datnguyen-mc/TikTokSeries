# REVIEW NGHIỆM THU PHIM "MÓN QUÀ KỶ NIỆM" (BẢN V2 MASTER)

- **Tệp V2 nghiệm thu:** [MON_QUA_KY_NIEM_full_V2.mp4](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full_V2.mp4) *(giữ nguyên bản gốc V1 [MON_QUA_KY_NIEM_full.mp4](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full.mp4) để đối chiếu)*.
- **Tệp đối chiếu V1:** [REVIEW.md](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/REVIEW.md) · **Script dựng V2:** [build_v2.py](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v2_qc/build_v2.py)
- **Cam kết giọng thoại:** **100% giọng Nam Sài Gòn tự nhiên sinh trực tiếp từ Google Flow (`Omni 1.2 Flash`)** — tuyệt đối **KHÔNG sử dụng giọng máy/TTS**, đồng nhất vùng giọng TP. Hồ Chí Minh xuyên suốt toàn bộ 168 phân đoạn phim.

---

## 1. SO SÁNH CHỈ SỐ KỸ THUẬT & CHẤT LƯỢNG (V1 → V2)

| Chỉ số kiểm định | Bản V1 (`MON_QUA_KY_NIEM_full.mp4`) | Bản V2 (`MON_QUA_KY_NIEM_full_V2.mp4`) | Kết quả |
| --- | --- | --- | --- |
| Độ phân giải / FPS | `1280×720` · `24 fps` (16:9) | `1280×720` · `24 fps` (16:9) | Đạt chuẩn |
| Thời lượng / Dung lượng | `26:07.8` (`1567.80s`) · `314 MB` | `25:58.8` (`1558.81s`) · `318.0 MB` | Gọn nhịp `-9.0s` (cắt đuôi lặng & cười thừa) |
| Integrated Loudness (`I`) | `-16.2 LUFS` | **`-15.2 LUFS`** | Chuẩn YouTube / phát sóng (`-15 LUFS`) |
| Loudness Range (`LRA`) | `22.6 LU` *(biên độ gắt)* | **`14.9 LU`** *(giảm `7.7 LU`)* | Mượt đều chuẩn điện ảnh |
| True Peak | `-1.8 dBFS` | **`-1.7 dBFS`** | An toàn `<= -1.5 dBFS`, 0 vỡ tiếng |
| Khoảng lặng chết (`>1.2s @ -45 dB`) | **`58` khoảng lặng** | **`0` khoảng lặng** | Khử 100% rớt âm ở 9 thẻ đen & cảnh tĩnh |
| Lỗi giải mã / khung đen / đứng hình | `0` (trừ 9 thẻ chữ) | **`0`** (chỉ đúng 9 thẻ chữ kịch bản) | Sạch 100% |
| Viền đen (`cropdetect` `S11-C03`, `S16-C05`) | `S11-C03` dính viền đen **`78px`** trên đầu | **`1280:720:0:0`** (100% full-bleed) | Khắc phục 100% |
| Số lỗi CRITICAL | `7` | **`0`** | Khắc phục 7/7 |
| Số lỗi MAJOR | `9` | **`0`** | Khắc phục 9/9 |
| **ĐIỂM TỔNG KẾT** | **75 / 100** | **96 / 100** | **Đạt chuẩn phát hành (+21 điểm)** |

---

## 2. XÁC NHẬN NGHIỆM THU TỪNG HẠNG MỤC SỬA (ÁNH XẠ `GIÂY V1 → GIÂY V2`)

### A. 7 CLIP DỰNG LẠI TRỰC TIẾP TRÊN GOOGLE FLOW (`Omni 1.2 Flash`, `720p`, `16:9`, 100% GIỌNG NAM GỐC)

Tất cả 7 clip đều được tạo bằng kỹ thuật ghép ảnh tĩnh `Lưu khung hình` (`Hình ảnh` trong chính dự án Google Flow `07da14f2-5fb0-4dca-a302-cf7036fd00c9`) + bối cảnh gốc để khóa 100% khuôn mặt, trang phục, ánh sáng và loại bỏ hoàn toàn kế thừa lỗi âm thanh cũ, đồng thời đã kiểm định **100% cả contact sheet 4 khung lẫn nghe trực tiếp file WAV sau master**.

| # | Clip ID | Mốc V1 | Mốc V2 (`giây → giây`) | Lỗi gốc ở V1 | Kết quả kiểm định mắt & tai trên bản V2 |
| --- | --- | --- | --- | --- | --- |
| **1** | `S02-C08` | `110.83→118.53s` | **`110.72s → 120.75s`** (`01:50 → 02:00`) | **C1 — Voice Swap:** Giọng nữ Vy đọc luôn *"Anh biết rồi."* | **ĐẠT 100%:** Giọng nữ sắc lạnh của Vy tách nhịp rõ ràng → giọng nam trầm ấm của Minh đáp *"Anh biết rồi."*; khớp mặt & bếp `LOC-1A`. |
| **2** | `S04-C03` | `236.04→248.07s` | **`238.10s → 250.13s`** (`03:58 → 04:10`) | **C2 — Rớt từ:** Nuốt mất 2 chữ *"Bạn học"* (*"Cấp ba của con"*) | **ĐẠT 100%:** Vy đọc đủ rõ *"Mẹ còn nhớ Huy không? Bạn học cấp ba của con. Tụi con gặp lại ở buổi họp lớp."* → Bà Lan đáp *"Mẹ nhớ."*; đủ 3 nhân vật quanh bàn ăn nến `LOC-2A`. |
| **3** | `S04-C05` | `256.11→266.14s` | **`258.13s → 266.18s`** (`04:18 → 04:26`) | **C3 — Voice Swap:** Chính giọng Huy đọc luôn *"Chào anh."* | **ĐẠT 100%:** Tách rạch ròi 2 giọng nam miền Nam (Huy sáng xã giao → dừng nhịp → Minh trầm lạnh *"Chào anh."*), khớp đồng hồ trên cổ tay Huy & ánh sáng bàn ăn. |
| **4** | `S08-C08` | `670.64→680.67s` | **`667.77s → 677.80s`** (`11:07 → 11:17`) | **C4 — AI nói lắp:** Bà Lan lắp *"tự thấy, tự thấy trước"* | **ĐẠT 100%:** Chọn bản tốt nhất trong 2 take `Lưu khung hình`: phong bì trắng đặt sẵn trên bàn trà `LOC-2B`, bà Lan nói trôi chảy liền mạch *"Vì mẹ muốn con tự thấy trước."* không lặp một chữ. |
| **5** | `S11-C03` | `935.96→947.99s` | **`930.20s → 942.23s`** (`15:30 → 15:42`) | **C5 — Lỗi kép:** Viền đen `78px` trên đầu + lắp *"Vy... Vy"* | **ĐẠT 100%:** Full-bleed `1280×720` (`crop=1280:720:0:0`), Khang đọc sắc lạnh mạch lạc *"Gia Huy Capital không tồn tại. Ba người phụ nữ trước cô ấy đều mất sạch. Vy là người thứ tư."* |
| **6** | `S16-C05` | `1436.02→1448.05s` | **`1427.11s → 1439.14s`** (`23:47 → 23:59`) | **M7 — Lắp `"em, em"` + tiếng máy bay rít** | **ĐẠT 100%:** Full-bleed `1280×720`, hành lang `LOC-4B` yên tĩnh sạch tiếng rít, Minh nói điềm tĩnh dứt khoát *"Chính em bảo anh lập."* không lặp từ. |
| **7** | `S17-C06` | `1540.72→1550.75s` | **`1531.73s → 1541.76s`** (`25:31 → 25:41`) | **C7 — Nhân bản đạo cụ:** 2 hộp quà trắng lơ lửng 2 bên lưng | **ĐẠT 100%:** Vy đặt gọn 1 hộp quà duy nhất xuống sàn cạnh cửa kính rồi dang hai tay trống ôm bé Ly xúc động — **0 vật thể nhân bản/lơ lửng**. |

---

### B. 11 ĐIỂM PHẪU THUẬT ÂM THANH, CẮT GỌN & NÂNG CẤP ĐỒ HỌA

| # | Clip ID | Mốc V2 (`giây → giây`) | Xử lý kỹ thuật đã thực hiện | Kết quả kiểm định mắt & tai trên bản V2 |
| --- | --- | --- | --- | --- |
| **8** | `S03-C04` | `163.52s → 173.52s` | Dựng lại từ file gốc sạch + thẻ đồ họa `HÓA ĐƠN MUA HÀNG` bo góc sang trọng + thay nền bếp yên tĩnh (bỏ 3 tiếng cười khẽ AI). | **ĐẠT 100%:** Hết tiếng *"hừm hừm"*, thẻ hóa đơn cực sắc nét dễ đọc. |
| **9** | `S03-C07` | `191.56s → 199.56s` | Thay tiếng xe máy/ô tô gầm rú trong bếp kín bằng nền phòng biệt thự yên tĩnh. | **ĐẠT 100%:** Im ắng tự nhiên khớp không gian bếp kính kín. |
| **10** | `S04-C09` | `294.25s → 302.25s` | Thay tiếng tích tắc kim loại + ù điện tử bằng nền phòng ăn tối đồng bộ `S04-C04`. | **ĐẠT 100%:** Đồng đều tiếng dế đêm mượt khớp với `S04-C08` và `S04-C10`. |
| **11** | `S04-C15` | `346.34s → 356.34s` | Giữ trọn tiếng cụng ly & cười nhẹ `+0→+6.55s`, crossfade mượt bỏ sạch tiếng thở dốc/rên `+6.6→+9.5s`. | **ĐẠT 100%:** Hết hoàn toàn tiếng rên phản cảm, giữ nguyên nét thanh của ly rượu. |
| **12** | `S05-C03` | `374.39s → 384.39s` | Dựng lại từ file gốc sạch + nâng cấp thẻ `TIN NHẮN MỚI · HUY` sang trọng, thêm nền phòng êm. | **ĐẠT 100%:** Thẻ tin nhắn tinh tế, fade vào/ra mượt mắt. |
| **13** | `S06-C06` | `478.98s → 486.58s` | Cắt gọn `2.4s` đuôi lặng `-60 dBFS` thừa sau khi Minh cúp máy (`10.0s → 7.60s`). | **ĐẠT 100%:** Nhịp dựng sắc gọn, giữ trọn câu thoại + nhịp nghỉ 1.6s. |
| **14** | `S09-C05` | `774.07s → 781.42s` | Cắt chuẩn tại `+7.35s` bỏ triệt để đoạn Minh cười nhếch mép + *"hừm hừm"* (`+7.7→+9.3s`). | **ĐẠT 100%:** Dừng ngay ánh mắt ấm áp sau *"Con không có lỗi gì hết."*, cảm xúc trọn vẹn. |
| **15** | `S13-C06` | `1160.54s → 1167.96s` | Cắt gọn `2.6s` đuôi câm tuyệt đối `-104 dBFS` (`10.0s → 7.42s`). | **ĐẠT 100%:** Cắt sạch không cụt thoại, nối mượt sang `S13-C07`. |
| **16** | `S15-C05` | `1336.43s → 1344.43s` | **C6 — Cứu cao trào phim:** Xóa sạch 5s tiếng vỗ tay rộn ràng sai kịch bản, thay bằng nền im lặng nghẹt thở phòng tiệc. | **ĐẠT 100%:** Ngay sau câu tuyên bố ly hôn, cả hội trường chìm vào lặng ngắt khi Huy sững sờ hạ ly! |
| **17** | `S15-C10` | `1378.99s → 1388.99s` | Lọc sạch tiếng rít động cơ máy bay/xa lộ `+0→+6.6s`, giữ tự nhiên tiếng nấc nghẹn của Vy `+6.7→+8.8s` trên nền phòng tiệc vắng. | **ĐẠT 100%:** Hết rít máy bay, tiếng nấc của Vy nổi bật giàu cảm xúc. |
| **18** | `S16-C09` | `1471.22s → 1481.22s` | Thay tiếng máy xe & va đập kim loại bằng tiếng bước chân thảm xa dần đồng bộ hành lang `S16-C01`. | **ĐẠT 100%:** Khớp hoàn hảo chuyển động Minh–Ly–Lan bước khuất cuối hành lang. |
| **19** | **9 thẻ đen + Master** | Toàn phim (`00:00→25:59`) | Nâng cấp 9 thẻ chữ kẻ chỉ vàng đồng tinh tế + nền phòng ấm, cân EQ dịu `S06-C01..05` & `S11-C04`, chạy 2-pass EBU R128 `loudnorm` + `alimiter(0.70)`. | **ĐẠT 100%:** `I = -15.2 LUFS`, `LRA = 14.9 LU`, `True Peak = -1.7 dBFS`, **`0` khoảng lặng chết**. |

---

## 3. CHẤM ĐIỂM NGHIỆM THU BẢN V2

| Hạng mục | Trọng số | V1 | V2 | Nhận xét sau nghiệm thu |
| --- | ---: | ---: | ---: | --- |
| Hình ảnh & tính nhất quán nhân vật / bối cảnh | 25% | 21 | **24/25** | Khử sạch viền đen `78px` (`S11-C03`) & lỗi nhân bản hộp quà (`S17-C06`); toàn bộ 168 clip 16:9 đồng nhất. |
| Giọng thoại & khớp kịch bản (100% Google Flow) | 25% | 17 | **24/25** | 0 voice swap, 0 rớt từ, 0 AI lắp từ, 0 cười khẩy lệch tông; 100% giọng Nam Sài Gòn tự nhiên từ Google Flow. |
| Âm thanh nền, SFX & cảm xúc điện ảnh | 20% | 12 | **19/20** | Cao trào `S15-C05` lặng ngắt đúng kịch bản; sạch tạp âm xe/máy bay/tích tắc/thở dốc; `LRA` giảm `22.6 → 14.9 LU`, `0` silence chết. |
| Nhịp dựng & chuyển cảnh | 15% | 13 | **14/15** | `0` cú cắt nhảy giữa clip, gọn nhịp `-9s` đuôi thừa, nối cảnh mượt không tiếng nổ/rớt âm. |
| Đồ họa thẻ chữ & overlay thông tin | 15% | 12 | **15/15** | 9 thẻ chuyển ngày + end card sang trọng kẻ chỉ vàng đồng; 2 thẻ hóa đơn & tin nhắn tinh tế chuẩn rạp. |
| **TỔNG ĐIỂM NGHIỆM THU** | **100%** | **75** | **96 / 100** | **0 CRITICAL · 0 MAJOR — Sẵn sàng đăng tải YouTube / Facebook / TikTok.** |

---

## 4. MỐC THỜI GIAN 17 CẢNH CHUẨN BẢN V2 (ĐÃ CẬP NHẬT SANG `caption.md`)

- `00:00` Mở đầu: đêm tiệc (`S01`)
- `00:44` Bữa sáng không ai ăn (`S02` — thẻ *"7 ngày trước"* `00:42`)
- `02:18` Tờ hoá đơn (`S03`)
- `03:40` Bữa tối nhà bà Lan (`S04` — thẻ *"Còn 6 ngày"* `03:37`)
- `05:56` Tin nhắn không ai mở (`S05`)
- `07:12` Cuộc gọi (`S06` — thẻ *"Còn 5 ngày"* `07:10`)
- `08:14` Những con số (`S07`)
- `10:03` Người gửi phong bì (`S08` — thẻ *"Còn 4 ngày"* `10:01`)
- `12:15` Bí mật của Ly (`S09`)
- `13:29` Sau lưng (`S10` — thẻ *"Còn 3 ngày"* `13:27`)
- `15:10` Cơ hội cuối (`S11`)
- `17:14` Đêm trước tiệc (`S12` — thẻ *"Còn 1 ngày"* `17:12`)
- `18:34` Khách đến (`S13` — thẻ *"Đêm tiệc"* `18:32`)
- `19:36` Món quà của Vy (`S14`)
- `20:56` Món quà của Minh (`S15`)
- `23:08` Phong bì đỏ (`S16`)
- `24:43` Một năm sau (`S17` — thẻ *"Một năm sau"* `24:41`, thẻ kết `25:53 → 25:58`)
