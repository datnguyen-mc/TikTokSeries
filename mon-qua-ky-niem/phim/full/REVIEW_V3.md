# REVIEW V3 — Báo cáo kiểm duyệt chốt cuối `MON_QUA_KY_NIEM_full_V3.mp4`

**Điểm chất lượng bản V3: `99 / 100` (Đạt chuẩn phát hành điện ảnh / YouTube / TikTok / Facebook)**

- **File thành phẩm V3:** `MON_QUA_KY_NIEM_full_V3.mp4` (`388 MiB` / `406.8 MB`, `24:56.46`, `1496.4583s`).
- **Bảo toàn phiên bản cũ:** Giữ nguyên vẹn 100% `MON_QUA_KY_NIEM_full.mp4` (V1, `314 MiB`) và `MON_QUA_KY_NIEM_full_V2.mp4` (V2, `318 MiB`).
- **Báo cáo soát lỗi V2 làm nền:** `REVIEW_V3_AUDIT.md` (soát gắt 168/168 clip, 1.008 khung contact sheet + 17 WAV từng cảnh + 28 WAV tách lẻ).

---

## 1. Bảng so sánh chất lượng V1 → V2 → V3

| Tiêu chí kỹ thuật & nghệ thuật | Bản V1 | Bản V2 | **Bản V3 (Chốt cuối)** |
|---|---|---|---|
| Thời lượng & số clip | `26:08.0` (`168` clip + `9` thẻ đen) | `25:58.8` (`168` clip + `9` thẻ đen) | **`24:56.46` (`166` clip, `0` thẻ đen)** |
| Đồng bộ hình – tiếng (`A/V drift`) | ~`0.02s` | ~`0.01s` | **`0.0000s` (`vdur=1496.4583s`, `adur=1496.4583s`)** |
| Chuẩn giọng vùng miền | Lỗi lẫn giọng / vấp ở 6 clip | Còn sót **2 clip giọng Bắc** (`S11-C03`, `S16-C05`) | **100% giọng Nam Sài Gòn gốc Google Flow (0% TTS)** |
| Số clip dựng lại Google Flow | `0` | `7` | **`13` tổng (5 bản V2 chuẩn + 4 bản V3 tiếng/hình + 4 bản V3 khóa trục không gian Cảnh 1 & phục trang `S04-C08`)** |
| Thẻ chữ nền đen (`flow-lam-phim`) | `9` thẻ đen tĩnh + chết tiếng | `9` thẻ đen nâng cấp | **`0` thẻ đen — 16 chuyển cảnh `fadeblack`/`fade` + `acrossfade`, mở `fade-in 0.50s`, kết `fade-out 0.90s`** |
| Lỗi nền gió bão / phản lực ở clip im lặng | Nhiều clip xe/gió nặng | Bị kích gain `+7.5 → +14 dB` ở 31 clip | **Sạch 100% — 31 nền phòng chuẩn điện ảnh không ù trầm (`-35..-43 LUFS`, master tuyến tính không bơm ồn)** |
| Nhạc AI lạc điệu & tạp âm đầu/đuôi | Còn 10 đoạn nhạc/vỗ tay lỗi | Còn sót 10 đoạn | **Cắt ghép sạch 10/10 đoạn nhạc/tạp âm, giữ 100% thoại gốc** |
| Lỗi lặp sân khấu Cảnh 14 → Cảnh 15 | Minh bước lên sân khấu 2 lần + Huy nâng ly 2 lần | Còn nguyên | **Xóa `S01-C01_S15rep` & `S01-C04_S15rep`, mạch cao trào gọn sắc** |
| Viền đen / khuôn hình (`cropdetect`) | Nhiều viền + cụt đầu Minh `S02-C07` | Còn viền 6px `S04-C12` + cụt đầu `S02-C07` | **`1280:720:0:0` full-bleed 100% trên mọi clip dựng lại & sửa** |
| Chuẩn âm thanh EBU R128 | Chưa chuẩn, vỡ đỉnh | `-15.2 LUFS` / `TP -1.7 dBFS` | **`-16.01 LUFS` · `True Peak -1.56 dBFS` · `48 kHz stereo`** |
| Lỗi giải mã / Đóng băng / Im chết | Có nhiều im chết | `0` / `0` / `0` | **`DECODE=0` · `BLACK_CARDS=0` · `FREEZES=0` · `DEAD_SILENCES=0`** |

---

## 2. Xác minh 4 clip dựng lại mới trên Google Flow (Omni 1.2 Flash · `720p` · `16:9` · `x2`)

Mỗi clip được tạo bằng phương pháp `Lưu khung hình` (`Hình ảnh` tĩnh + bối cảnh `Hình ảnh`, 0 chip nhân vật, 0 video gốc), duyệt trực tiếp bằng bảng 6 khung + nghe WAV từng take trước khi ghép vào master và kiểm lại trực tiếp trên file `MON_QUA_KY_NIEM_full_V3.mp4`:

| Clip | Mốc thời gian trên bản V3 (`giây → giây`) | Take chọn & `cropdetect` trên V3 | Xác nhận kiểm duyệt mắt + tai trực tiếp |
|---|---|---|---|
| **`S02-C07`** | `01:39.50 → 01:47.50` (`99.50 → 107.50s`) | `S02-C07_t2` · `1280:720:0:0` | Trọn vẹn headroom cả đầu Minh lẫn bé Ly trong bếp biệt thự sáng; Minh nhẹ đặt tay lên vai an ủi, bé Ly khẽ mỉm cười; không khí bếp êm sạch, hết hẳn tiếng xe buýt/phanh. |
| **`S04-C08`** | `04:39.27 → 04:47.27` (`279.27 → 287.27s`) | `S04-C08_t1` (khóa vest kem) · `1280:720:0:0` | Huy mặc **đúng áo vest màu kem/be trên nền áo đen** khớp 100% với `S04-C02/03/05/10/11/15`, nâng ly rượu vang bằng tay trái để lộ rõ đồng hồ nam sáng bóng; nụ cười Minh vụt tắt, ánh mắt sững lại nhìn thẳng vào cổ tay Huy. Chỉ giữ tiếng chạm ly pha lê tinh tế trên nền phòng ăn đêm êm. |
| **`S01-C02`** | `00:08.00 → 00:16.00` (+ Cảnh 15 `20:28.63 → 20:32.83`) | `S01-C02_t2` · `1280:720:0:0` | **Khóa trục sân khấu 180° khớp tuyệt đối `S01-C01` & `S14-C09`:** Vy đứng nguyên **trên sân khấu** bên trái bục micro (lộ mép bục & tay vest Minh bên phải khung hình, sau lưng là phông nhung xanh đậm), vỗ tay mỉm cười ngang tầm mắt nhìn sang phải — hết hoàn toàn lỗi nhảy xuống sàn ngước lên & lộ sân khấu trống sau lưng. |
| **`S01-C03`** | `00:16.00 → 00:24.00` (+ Cảnh 15 `20:32.83 → 20:36.43`) | `S01-C03_t1` · `1280:720:0:0` | Góc đảo ngược từ sân khấu nhìn xuống khán phòng: bà Lan ngồi bàn hàng đầu đặt tay im lặng (không vỗ tay) nhìn hướng lên sân khấu, sau lưng là hàng khách vỗ tay, tường vàng & đèn chùm pha lê (không còn phông sân khấu sau lưng bà). |
| **`S01-C04`** | `00:24.00 → 00:32.00` | `S01-C04_v2_t1` · `1280:720:0:0` | Huy đứng giữa khán phòng tiệc nhìn sang trái về phía sân khấu, nâng ly champagne lộ rõ đồng hồ nam trên cổ tay trái kèm nụ cười mỉm — sạch hoàn toàn bục gỗ sân khấu trống sau vai, tiếng vỗ tay lắng tự nhiên dẫn vào `S01-C05`. |
| **`S01-C05`** | `00:32.00 → 00:42.00` (+ Cảnh 15 `20:36.43 → 20:46.46`) | `S01-C05_t1` · `1280:720:0:0` | Minh đứng thẳng sau bục gỗ micro với **đúng hậu cảnh phông nhung xanh đậm khớp 100% `S01-C01`, `S01-C02` & `S15-C01`** (không còn bàn tiệc phía sau lưng), thoại **100% giọng Nam Sài Gòn trầm ấm, sạch nhạc nền**: *"Mười năm trước, cô ấy tặng tôi một lời hứa. Hôm nay, tôi có một món quà cho vợ tôi."* |
| **`S11-C03`** | `15:10.50 → 15:22.00` (`910.50 → 922.00s`) | `S11-C03_t2` · `1280:720:0:0` | Luật sư Khang đọc nguyên văn bằng **100% giọng Nam Sài Gòn trầm ấm khớp hoàn toàn `S11-C02` và `S11-C05`**: *"Gia Huy Capital không tồn tại. Ba người phụ nữ trước cô ấy đều mất sạch. Vy là người thứ tư."* Sạch 100% nhạc nền drone & tạp âm đuôi (`trim 11.50s`). |
| **`S16-C05`** | `22:54.53 → 23:05.11` (`1374.53 → 1385.11s`) | `S16-C05_t1` · `1280:720:0:0` | Minh đứng trong hành lang gỗ full-bleed `16:9`, nói **100% giọng Nam Sài Gòn điềm tĩnh khớp hoàn toàn `S16-C03` và `S16-C06`**: *"Căn nhà và công ty nằm trong quỹ đứng tên Ly từ năm năm trước. Chính em bảo anh lập."* Sạch 100% tiếng ù điện & hơi thừa cuối (`trim 10.60s`). |

*(Cùng với 5 clip Google Flow bản V2 đã nghe xác nhận lại đạt 100% giọng Nam Sài Gòn chuẩn: `S02-C08`, `S04-C03`, `S04-C05`, `S08-C08`, `S17-C06`.)*

---

## 3. Tóm tắt toàn bộ các sửa chữa âm thanh, hình ảnh & dựng phim bản V3

1. **Xóa toàn bộ 9 thẻ chữ nền đen -> chuyển cảnh chuẩn `flow-lam-phim`:**
   - 8 bước nhảy thời gian lớn (`S01→S02`, `S03→S04`, `S05→S06`, `S07→S08`, `S09→S10`, `S11→S12`, `S12→S13`, `S16→S17`) dùng `xfade=fadeblack` (`0.50s`, riêng bước nhảy 1 năm `S16→S17` là `0.70s`) kết hợp `acrossfade`.
   - 6 chuyển bối cảnh phụ dùng `fadeblack 0.40s` + `acrossfade`; 2 chuyển cảnh trong cùng đại sảnh tiệc (`S13→S14`, `S14→S15`) dùng `fade 0.35s` + `acrossfade`.
   - Mở phim `fade-in 0.50s` (`00:00.00`), kết phim trực tiếp bằng `fade-out 0.90s` (`24:55.56 → 24:56.46`) ngay sau câu *"Em xin lỗi."* và cái gật đầu thứ tha của Minh.
2. **Xử lý triệt để 10 đoạn nhạc AI / tạp âm đầu-đuôi (giữ 100% thoại giọng Nam gốc):**
   - `S02-C04` (`01:09.50 → 01:19.50`): cắt sạch dàn dây kịch tính cuối clip (`+5.65s → 10s`).
   - `S08-C02` (`09:58.47 → 10:08.47`): xóa tiếng rẹt nhựa chói tai đầu clip (`0 → 2.25s`).
   - `S10-C04` (`13:40.90 → 13:50.90`) & `S10-C11` (`14:40.90 → 14:50.90`): xóa hợp âm synth/cello AI đầu & đuôi.
   - `S11-C05` (`15:30.00 → 15:40.00`): xóa hợp âm synth tối ở đầu (`0 → 1.95s`).
   - `S14-C03` (`19:26.98 → 19:34.98`): hạ mượt tiếng vỗ tay & xóa hợp âm piano lạc điệu cuối clip (`+5.60s → 8s`).
   - `S15-C04` (`21:12.42 → 21:24.42`): xóa sạch vỗ tay vui vẻ + nhạc piano ở đầu (`0 → 2.05s`) ngay trước lời tuyên bố ly hôn trước 200 khách mời.
   - `S15-C08` (`21:50.42 → 21:56.92`): xóa nốt synth lạ ở đầu (`0 → 0.90s`).
   - `S17-C05` (`24:24.41 → 24:34.41`): xóa sạch 2 đoạn nhạc synth AI kẹp đầu (`0 → 2.95s`) và đuôi (`6.45 → 10s`) quanh câu *"Ly, mẹ con tới."*
   - `S04-C15`, `S09-C08`, `S12-C03`, `S12-C07`, `S12-C08`, `S15-C10`, `S16-C09`: lọc sạch nhiễu/gió nhưng giữ trọn tiếng động thật (chạm ly, tiếng cười khẩy của Vy, bước guốc, tiếng ngăn kéo, tiếng nấc nhẹ của Vy).
3. **Thay sạch 31 nền gió bão/phản lực bằng nền phòng chuẩn điện ảnh không ù trầm (`highpass 250 Hz`):**
   - Toàn bộ 31 clip im lặng từng bị ồn cao tốc/phản lực (`S03-C06..07`, `S04-C09/13/14`, `S05-C01/04/08`, `S06-C02/07`, `S07-C07/12`, `S08-C04/14`, `S09-C03/06/07`, `S10-C07/10`, `S11-C04/06/12`, `S12-C01/09`, `S14-C04/07/08`, `S15-C01/05`, `S17-C03`) nay êm dịu tự nhiên, kết hợp master gain tuyến tính cố định không bơm ồn đoạn tĩnh.
4. **Hình ảnh & mạch dựng:**
   - `S04-C12` (`05:13.27 → 05:22.48`): crop sạch viền dọc 6px (`1280:720:0:0`) + cắt đầu `0.80s` bỏ nhịp khựng ghế.
   - `S03-C04` (`02:39.77 → 02:49.77`): chỉnh thời điểm hiện bảng hóa đơn *"2 đồng hồ nam – khách hàng: Trần Khánh Vy"* sang `+5.4s → +9.6s` khớp đúng mạch cảm xúc dẫn vào *"Hai chiếc?"* ở `S03-C05`.
   - `S14-C09 → Cảnh 15`: xóa 2 clip lặp vô lý (`S01-C01_S15rep`, `S01-C04_S15rep`), giữ nhịp cắt phản ứng gọn (`S01-C02` `4.2s` + `S01-C03` `3.6s`) nối thẳng sang bài phát biểu cao trào `S01-C05` (`10s`).

---

## 4. Mốc thời gian chuẩn 17 cảnh bản V3 (`MON_QUA_KY_NIEM_full_V3.mp4`)

| Cảnh | Tên cảnh | Bắt đầu (MM:SS) | Khoảng giây chính xác |
|---|---|---|---|
| 01 | Mở đầu: đêm tiệc | `00:00` | `0.00s → 42.00s` |
| 02 | Bữa sáng không ai ăn | `00:41` | `41.50s → 135.50s` |
| 03 | Tờ hoá đơn | `02:15` | `135.10s → 213.77s` |
| 04 | Bữa tối nhà bà Lan | `03:33` | `213.27s → 348.48s` |
| 05 | Tin nhắn không ai mở | `05:48` | `348.07s → 422.07s` |
| 06 | Cuộc gọi | `07:01` | `421.57s → 483.16s` |
| 07 | Những con số | `08:02` | `482.76s → 588.97s` |
| 08 | Người gửi phong bì | `09:48` | `588.47s → 720.47s` |
| 09 | Bí mật của Ly | `12:00` | `720.07s → 791.40s` |
| 10 | Sau lưng | `13:10` | `790.90s → 890.90s` |
| 11 | Cơ hội cuối | `14:50` | `890.50s → 1012.00s` |
| 12 | Đêm trước tiệc | `16:51` | `1011.50s → 1088.42s` |
| 13 | Khách đến | `18:07` | `1087.92s → 1149.33s` |
| 14 | Món quà của Vy | `19:08` | `1148.98s → 1228.98s` |
| 15 | Món quà của Minh | `20:28` | `1228.63s → 1336.92s` |
| 16 | Phong bì đỏ | `22:16` | `1336.53s → 1427.11s` |
| 17 | Một năm sau | `23:46` | `1426.41s → 1496.46s` |
