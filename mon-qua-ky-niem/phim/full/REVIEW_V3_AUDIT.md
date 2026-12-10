# REVIEW V3 AUDIT — Soát gắt toàn bộ 168 clip bản V2 (`MON_QUA_KY_NIEM_full_V2.mp4`)

- **Phim kiểm tra:** `MON_QUA_KY_NIEM_full_V2.mp4` (`25:58.79`, `1558.787s`, `1280×720`, `24fps`, `168` clip + `9` thẻ chữ đen).
- **Phương pháp soát gắt (Zero-Mercy):**
  1. Quét tự động `select='gt(scene,0.30)'` toàn bộ 168 clip (0 mid-clip jump cuts) và `cropdetect` toàn bộ 168 clip (phát hiện 1 clip viền dọc `S04-C12`: `crop=1268:720:6:0`).
  2. Xem trực tiếp **17 bảng contact sheet 6 khung/clip** (`1.008` khung hình) đối chiếu khớp hành động, khuôn hình, đạo cụ, tính liên tục giữa các cảnh.
  3. Nghe trực tiếp **17 file WAV toàn bộ từng cảnh** + **28 file WAV tách lẻ từng clip nghi vấn**, đối chiếu giọng vùng miền (**100% giọng Nam Sài Gòn**), thoại đúng kịch bản (`KICH_BAN_TUNG_CLIP.md`), tạp âm giao thông/gió/tiếng ồn, và nhạc nền AI không kịch bản.
- **Tiêu chuẩn bản dựng V3 (`MON_QUA_KY_NIEM_full_V3.mp4`):**
  - **100% giọng Nam Sài Gòn gốc từ Google Flow (`Omni 1.2 Flash`)**, tuyệt đối **0% TTS / giọng máy**.
  - **Xóa toàn bộ 9 thẻ chữ nền đen** (`7 ngày trước`, `Còn 6 ngày`, ..., `Một năm sau`, thẻ kết), thay bằng **chuyển cảnh chuẩn `flow-lam-phim`**: `fadeblack` (dip-to-black `0.45s–0.50s`) + `acrossfade` âm thanh ở mọi bước nhảy thời gian/bối cảnh; `fade-in 0.50s` đầu phim & `fade-out 0.90s` cuối phim; giữ đúng 2 overlay manh mối cốt truyện (`S03-C04`, `S05-C03`).
  - **Xử lý triệt để lỗi hệ thống bản V2:** Bản V2 tăng gain `+7.5 → +14.0 dB` cho các clip im lặng (`[SIL]`), biến tiếng phòng êm thành **tiếng gió bão / động cơ phản lực** ở 24+ clip. Bản V3 đưa nền phòng yên tĩnh về chuẩn điện ảnh **`-32 đến -34 LUFS`** (thấp hơn thoại 15–17 dB) kết hợp thay sạch room-tone đúng bối cảnh.

---

## 1. Danh sách 4 clip BẮT BUỘC DỰNG LẠI TRÊN GOOGLE FLOW (`Omni 1.2 Flash`, `720p`, `16:9`, `x2`)

| # | Clip | Thời gian bản V2 (`giây → giây`) | Mức độ | Lỗi phát hiện chi tiết (mắt + tai) | Yêu cầu dựng lại trên Google Flow (V3) |
|---|---|---|---|---|---|
| 1 | **`S02-C07`** | `01:42.7 → 01:50.7` (`102.73 → 110.73s`, `8s`) | **CAO (Hình + Tiếng)** | **Cắt cụt đầu nhân vật:** Khi Minh bước sau lưng bé Ly đặt tay lên vai (`+6.1s → +7.5s`), toàn bộ phần đầu từ mũi trở lên của Minh bị cắt khỏi mép trên khung hình. Đồng thời có **tiếng xe buýt + rít phanh ngoài đường** vọng ầm ầm giữa bếp biệt thự kín. | Dựng lại `8s` (im lặng), trung cảnh đủ headroom thấy trọn đầu & gương mặt ấm áp của Minh đứng cạnh/sau bé Ly đang cúi mặt buồn bên đĩa bánh, Minh nhẹ đặt tay lên vai con. Không khí bếp sáng yên tĩnh, 0 tiếng xe/thoại/nhạc. |
| 2 | **`S04-C08`** | `04:46.2 → 04:54.2` (`286.25 → 294.25s`, `8s`) | **CAO (Liên tục + Tiếng)** | **Trùng lặp góc máy & chuyển động:** Do bản V2 tạo `S04-C05` từ video `S04-C08`, hai clip cách nhau 20 giây có cú đẩy máy (`push-in`) và bố cục bàn 2 người gần như y hệt nhau. Kèm **tiếng gió rít cao tốc + tiếng kim loại chát** trong phòng ăn nến. | Dựng lại `8s` (im lặng), góc máy **tĩnh / trung cận qua vai khác hẳn `S04-C05`**: Huy nâng ly rượu để lộ đồng hồ đeo tay y hệt hóa đơn; Minh ngồi đối diện ánh mắt sững lại nhìn chằm chằm vào chiếc đồng hồ trên cổ tay Huy. Phòng ăn đêm yên tĩnh, 0 gió rít/thoại/nhạc. |
| 3 | **`S11-C03`** | `15:30.2 → 15:42.2` (`930.20 → 942.23s`, `12s`) | **NGHIÊM TRỌNG (Sai giọng vùng miền + Nhạc AI)** | Bản dựng lại V2 bị **nhảy sang GIỌNG BẮC** (`"Gia Huy Capital không tồn tại. Ba người phụ nữ trước cô ấy đều mất sạch. Vy là người thứ tư."`), chỏi trực tiếp với Khang **giọng Nam** ngay ở `S11-C02` (trước 1s) và `S11-C05` (sau 8s)! Kèm **nhạc nền drone kinh dị/synth** không có trong kịch bản. | Dựng lại `12s`, cận cảnh luật sư Khang dưới đèn bàn vàng tại studio đêm. **100% GIỌNG NAM SÀI GÒN trầm điềm tĩnh khớp `S07` & `S11-C02`** (tuyệt đối không giọng Bắc), đúng nguyên văn thoại, **0 nhạc nền / 0 synth drone**. |
| 4 | **`S16-C05`** | `23:47.1 → 23:59.1` (`1427.11 → 1439.14s`, `12s`) | **NGHIÊM TRỌNG (Sai giọng vùng miền + Ù điện)** | Bản dựng lại V2 bị **nhảy sang GIỌNG BẮC** (`"Căn nhà và công ty nằm trong quỹ đứng tên Ly từ năm năm trước. Chính em bảo anh lập."`), chỏi ngay với Minh **giọng Nam** ở `S16-C03` và `S16-C06`! Kèm tiếng **ù máy/động cơ điện** lớn dưới nền giọng. | Dựng lại `12s`, trung cận Minh mặc tuxedo đen đứng trong hành lang gỗ khách sạn đêm, full-bleed `16:9` không viền đen. **100% GIỌNG NAM SÀI GÒN điềm tĩnh khớp `S16-C03` & `S16-C06`** (tuyệt đối không giọng Bắc), **0 tiếng ù / 0 nhạc nền**. |

---

## 2. Bảng soát chi tiết toàn bộ 17 cảnh (168 clip) theo đúng `giây → giây`

### Cảnh 1 · Mở phim: đêm tiệc (`00:00.0 → 00:42.2`, 5 clip)
- `S01-C01` (`0.0 → 8.0s`), `S01-C02` (`8.0 → 16.1s`), `S01-C03` (`16.1 → 24.1s`), `S01-C05` (`32.1 → 42.2s`): Hình đẹp, vỗ tay & giọng Nam Minh rõ nét. Thêm `fade-in 0.50s` mở phim.
- `S01-C04` (`24.1 → 32.1s`): V2 tăng `+14.0 dB` làm tiếng cụng ly/nền hơi sáng gắt -> V3 hạ chuẩn phòng tiệc yên `-30 LUFS`.
- **Thẻ đen `42.2 → 44.6s` (`"7 ngày trước"`):** **XÓA**, thay bằng chuyển cảnh `fadeblack 0.50s` + `acrossfade`.

### Cảnh 2 · Bữa sáng không ai ăn (`00:44.6 → 02:18.8`, 10 clip)
- `S02-C01..C03` (`44.6 → 72.6s`), `S02-C05..C06` (`82.7 → 102.7s`), `S02-C08` (`110.7 → 120.8s`, V2 giọng Nam chuẩn!), `S02-C09..C10` (`120.8 → 138.8s`): Hình & giọng Nam chuẩn, giữ nguyên.
- **`S02-C04` (`72.6 → 82.7s`):** **Lỗi nhạc AI** — sau câu `"Em không ăn tinh bột."` (`~5.5s`), nhạc dàn dây kịch tính tự bùng lên (`+5.8 → +10.0s`). -> **V3 cắt sạch đuôi nhạc `5.65 → 10.03s`**, crossfade sang không khí bếp sáng.
- **`S02-C07` (`102.7 → 110.7s`):** **Lỗi nặng (cụt đầu Minh + tiếng xe buýt phanh)** -> **DỰNG LẠI GOOGLE FLOW**.

### Cảnh 3 · Tờ hóa đơn (`02:18.8 → 03:37.6`, 9 clip)
- `S03-C01..C03` (`138.8 → 163.5s`), `S03-C05` (`173.5 → 181.6s`), `S03-C08..C09` (`199.6 → 217.6s`): Sạch đẹp, giữ nguyên (hạ nhẹ nền `S03-C02`, `S03-C08` tránh quá sáng).
- **`S03-C04` (`163.5 → 173.5s`):** Minh cười ấm áp theo kịch bản trước khi nhận ra số lượng `"2"` ở `S03-C05`. Bản V2 hiện dòng `"2 đồng hồ nam"` quá sớm từ `+1.2s` khiến cảm xúc hơi lệch nhịp. -> **V3 tinh chỉnh thời điểm hiện overlay hóa đơn sang `+5.4s → +9.6s`** dẫn mượt vào `S03-C05` (`"Hai chiếc?"`), giữ nền bếp `-33 LUFS` sạch không tiếng cười AI.
- **`S03-C06` (`181.6 → 191.6s`):** Tiếng xe/gió ngoài đường rít ầm (`+0 → +4s`) trong bếp vắng -> **V3 thay nền bếp sạch `-33 LUFS`**.
- **`S03-C07` (`191.6 → 199.6s`):** V2 tăng bed bếp `+14 dB` hơi ồn -> **V3 chuẩn hóa bed bếp `-33 LUFS`**.
- **Thẻ đen `217.6 → 220.0s` (`"Còn 6 ngày"`):** **XÓA**, thay bằng `fadeblack 0.50s` + `acrossfade`.

### Cảnh 4 · Bữa tối nhà bà Lan (`03:40.0 → 05:56.3`, 15 clip)
- `S04-C01..C02` (`220.0 → 238.1s`), `S04-C03` (`238.1 → 250.1s`, V2 giọng Nam chuẩn!), `S04-C04` (`250.1 → 258.1s`), `S04-C05` (`258.1 → 266.2s`, V2 giọng Nam chuẩn!), `S04-C06..C07` (`266.2 → 286.2s`), `S04-C10..C11` (`302.2 → 320.3s`), `S04-C15` (`346.3 → 356.3s`, V2 xóa tiếng rên sạch): Sạch đẹp (hạ `S04-C04` khỏi `+8.6 dB` về mức đêm tự nhiên).
- **`S04-C08` (`286.2 → 294.2s`):** **Lỗi nặng (trùng push-in `S04-C05` + gió cao tốc + kim loại chát)** -> **DỰNG LẠI GOOGLE FLOW**.
- **`S04-C09` (`294.2 → 302.2s`):** V2 tăng bed phòng ăn `+14 dB` -> **V3 hạ về `-33 LUFS` tự nhiên**.
- **`S04-C12` (`320.3 → 330.3s`):** **Lỗi viền ảnh 6px** (`crop=1268:720:6:0`) + khựng nhẹ lúc ngồi xuống `+0..+0.8s` -> **V3 crop `1256:706:12:7` + scale Lanczos `1280×720` + cắt đầu `0.80s`** (giữ trọn thoại `"Người đó chắc quý anh lắm."`).
- **`S04-C13` (`330.3 → 338.3s`):** Tiếng gió/xe ù ngoài trời trong phòng ăn đêm -> **V3 thay nền phòng ăn đêm `-33 LUFS`**.
- **`S04-C14` (`338.3 → 346.3s`):** **Lỗi tiếng nặng bỏ sót ở V2** — tiếng **động cơ phản lực/xe tải gầm ầm ầm** (`+14 dB`) ngay cận cảnh bé Ly lo lắng -> **V3 thay hoàn toàn bằng nền phòng ăn đêm `-33 LUFS`**.

### Cảnh 5 · Tin nhắn không ai mở (`05:56.3 → 07:10.5`, 8 clip)
- `S05-C02..C03` (`366.3 → 384.4s`), `S05-C05..C07` (`392.4 → 420.5s`): Hình, thoại giọng Nam, chuông tin nhắn & overlay V2 sắc nét.
- **`S05-C01` (`356.3 → 366.3s`):** Tiếng gió/cao tốc gầm (`+10.6 dB`) trong biệt thự đêm -> **V3 thay nền biệt thự đêm `-33 LUFS`**.
- **`S05-C04` (`384.4 → 392.4s`):** Ve kêu & sột soạt bị kích `+8.1 dB` -> **V3 thay nền biệt thự đêm `-33 LUFS`**.
- **`S05-C08` (`420.5 → 430.5s`):** Tiếng động cơ phản lực gầm (`+9.7 dB`) -> **V3 thay nền biệt thự đêm `-33 LUFS`**.
- **Thẻ đen `430.5 → 432.9s` (`"Còn 5 ngày"`):** **XÓA**, thay bằng `fadeblack 0.50s` + `acrossfade`.

### Cảnh 6 · Cuộc gọi (`07:12.9 → 08:14.6`, 7 clip)
- `S06-C01` (`432.9 → 442.9s`), `S06-C03..C05` (`452.9 → 479.0s`), `S06-C06` (`479.0 → 486.6s`, trim `7.60s` giọng Nam chuẩn): Sạch (hạ nhẹ nền thở/gió ở `C04`, `C05` cho tự nhiên).
- **`S06-C02` (`442.9 → 452.9s`):** **Tiếng hầm gió phản lực + chim chói** (`+14.0 dB`) trong xưởng kiến trúc -> **V3 thay nền xưởng sáng `-33 LUFS`**.
- **`S06-C07` (`486.6 → 494.6s`):** **Tiếng gió ù + tiếng rên `"Hmm"` không kịch bản** -> **V3 thay nền xưởng sáng `-33 LUFS`**.

### Cảnh 7 · Những con số (`08:14.6 → 10:01.2`, 12 clip)
- `S07-C01..C06` (`494.6 → 550.8s`), `S07-C08..C11` (`555.0 → 593.1s`): Toàn bộ thoại giọng Nam của Minh & Khang rõ từng chữ, trọn kịch bản!
- **`S07-C07` (`550.8 → 555.0s`):** **Tiếng còi xe tải chói tai + ồn cao tốc** (`+8.2 dB`) cắt ngang nhịp lắng cảm xúc -> **V3 thay nền sân thượng yên tĩnh `-31 LUFS`**.
- **`S07-C12` (`593.1 → 601.2s`):** **Tiếng gió/cao tốc gầm lớn** (`+7.5 dB`) cuối cảnh -> **V3 thay nền sân thượng yên tĩnh `-31 LUFS`**.
- **Thẻ đen `601.2 → 603.6s` (`"Còn 4 ngày"`):** **XÓA**, thay bằng `fadeblack 0.50s` + `acrossfade`.

### Cảnh 8 · Người gửi phong bì (`10:03.6 → 12:16.0`, 14 clip)
- `S08-C01`, `S08-C03`, `S08-C05..C13`: Diễn xuất & giọng Nam của bà Lan (bà ngoại) và Minh rất giàu cảm xúc, `S08-C08` V2 giọng Nam hoàn hảo!
- **`S08-C02` (`613.6 → 623.6s`):** **Tiếng rẹt nhựa/khóa kéo chói tai** ở đầu clip (`+0.0 → +2.3s`) trước khi bà Lan nói -> **V3 thay sạch đoạn đầu `0.0 → 2.3s` bằng tiếng vườn êm**, giữ nguyên 100% thoại.
- **`S08-C04` (`631.7 → 639.7s`):** **Gió bão/phản lực gầm** (`+7.5 dB`) giữa vườn yên -> **V3 thay nền vườn êm `-32 LUFS`**.
- **`S08-C14` (`726.0 → 736.0s`):** **Gió bão phản lực + tiếng quạ ré** cuối cảnh -> **V3 thay nền vườn êm `-32 LUFS`**.

### Cảnh 9 · Bí mật của Ly (`12:16.0 → 13:27.5`, 8 clip)
- `S09-C01..C02` (`736.0 → 756.0s`), `S09-C04..C05` (`764.0 → 781.4s`, trim `7.35s` cực chuẩn): Giọng Nam bé Ly & Minh rất tự nhiên, xúc động.
- **`S09-C03` (`756.0 → 764.0s`):** **Tiếng động cơ/cao tốc gầm** (`+13.6 dB`) ngay trong phòng ngủ bé Ly -> **V3 thay nền phòng ngủ đêm `-34 LUFS`**.
- **`S09-C06` (`781.4 → 789.5s`):** **Tiếng xe cộ/còi hú/gió gầm** (`+7.5 dB`) ngay cảnh hai cha con ôm nhau -> **V3 thay nền phòng ngủ đêm `-34 LUFS`**.
- **`S09-C07` (`789.5 → 797.5s`):** **Tiếng xe tải/cao tốc gầm** (`+9.8 dB`) trong phòng ngủ -> **V3 thay nền phòng ngủ đêm `-34 LUFS`**.
- **`S09-C08` (`797.5 → 807.5s`):** Nền gió rít `+4.5 dB` hơi ồn -> **V3 lọc `afftdn` + hạ về nền phòng ngủ đêm êm**.
- **Thẻ đen `807.5 → 809.9s` (`"Còn 3 ngày"`):** **XÓA**, thay bằng `fadeblack 0.50s` + `acrossfade`.

### Cảnh 10 · Sau lưng (`13:29.9 → 15:10.1`, 11 clip)
- `S10-C01..C03`, `S10-C05..C06`, `S10-C08..C09`: Giọng Nam Vy & Huy sắc nét, bước chân guốc vang phòng tranh tự nhiên (hạ nhẹ nền `S10-C01`).
- **`S10-C04` (`839.9 → 850.0s`):** **Nhạc synth/dây AI bùng lên** ở đầu (`+0.0 → +1.85s`) và đuôi (`+8.35 → +10.0s`) -> **V3 thay đầu/đuôi bằng nền phòng tranh yên**, giữ nguyên thoại giọng Nam ở giữa.
- **`S10-C07` (`866.1 → 874.1s`):** **Tiếng động cơ gầm + nhạc synth đen** (`+10.6 dB`) khi Huy cười nhếch mép -> **V3 thay nền phòng tranh yên `-33 LUFS`**.
- **`S10-C10` (`892.1 → 900.1s`):** **Tiếng cao tốc/động cơ gầm** (`+8.9 dB`) -> **V3 thay nền phòng tranh yên `-33 LUFS`**.
- **`S10-C11` (`900.1 → 910.1s`):** **Nhạc cello/piano AI dội lên** ở đầu (`+0.0 → +2.50s`) trước khi Huy nghe máy -> **V3 thay đầu `0.0 → 2.50s` bằng nền phòng tranh yên**, giữ nguyên thoại `"Thứ Hai là xong. Đặt vé đi."`.

### Cảnh 11 · Cơ hội cuối (`15:10.1 → 17:12.4`, 13 clip)
- `S11-C01..C02`, `S11-C07..C11`, `S11-C13`: Hình & thoại giọng Nam đẹp (hạ nhẹ gain `C08`, `C13` cho êm tự nhiên).
- **`S11-C03` (`930.2 → 942.2s`):** **LỖI NGHIÊM TRỌNG — Giọng Bắc + nhạc synth drone kinh dị** -> **DỰNG LẠI GOOGLE FLOW (100% giọng Nam, 0 nhạc)**.
- **`S11-C04` (`942.2 → 950.2s`):** **Gầm cao tốc/synth + tiếng đồng hồ gõ khổng lồ** (`+11.5 dB`) -> **V3 thay nền studio đêm `-34 LUFS`**.
- **`S11-C05` (`950.2 → 960.3s`):** **Hợp âm synth tối ở đầu** (`+0.0 → +2.0s`) trước khi Khang nói -> **V3 thay đầu `0.0 → 2.0s` bằng nền studio đêm**, giữ trọn thoại giọng Nam.
- **`S11-C06` (`960.3 → 968.3s`):** **Hầm gió phản lực** (`+11.4 dB`) -> **V3 thay nền studio đêm `-34 LUFS`**.
- **`S11-C12` (`1016.4 → 1024.4s`):** **Tiếng gió/động cơ gầm** (`+9.2 dB`) -> **V3 thay nền studio đêm `-34 LUFS`**.
- **Thẻ đen `1032.4 → 1034.8s` (`"Còn 1 ngày"`):** **XÓA**, thay bằng `fadeblack 0.50s` + `acrossfade`.

### Cảnh 12 · Đêm trước tiệc (`17:14.8 → 18:32.0`, 9 clip)
- `S12-C02`, `S12-C04..C06`: Thoại giọng Nam cực sắc, diễn xuất lạnh lùng rất đạt.
- **`S12-C01` (`1034.8 → 1044.8s`):** Tiếng gió/cao tốc gầm (`+4.2 dB`) -> **V3 thay nền biệt thự đêm `-33 LUFS`**.
- **`S12-C03` (`1054.9 → 1062.9s`):** Rè gió nặng xung quanh tiếng cười khẩy của Vy -> **V3 lọc `afftdn` + nén sạch đầu `0..2.8s` & đuôi `5.3..8.0s` về nền phòng đêm, giữ tiếng cười khẩy thật**.
- **`S12-C07` (`1087.0 → 1095.1s`) & `S12-C08` (`1095.1 → 1104.0s`):** Rè gió/xe lớn quanh tiếng bước chân & tiếng mở ngăn kéo -> **V3 lọc `highpass=120` + `afftdn` + giảm mức nền**, giữ tiếng guốc & tiếng ngăn kéo gỗ thật.
- **`S12-C09` (`1104.0 → 1112.0s`):** **Tiếng động cơ/xe cộ gầm lớn** (`+5.3 dB`) -> **V3 thay nền biệt thự đêm `-33 LUFS`**.
- **Thẻ đen `1112.0 → 1114.4s` (`"Đêm tiệc"`):** **XÓA**, thay bằng `fadeblack 0.50s` + `acrossfade`.

### Cảnh 13 · Khách đến (`18:34.4 → 19:36.0`, 7 clip)
- `S13-C01..C07`: Hình & giọng Nam đều đẹp (`S13-C06` trim `7.40s` rất gọn; tiếng piano nhẹ khách sạn ở `C05..C06` là nhạc nền tiệc tự nhiên). V3 chỉ hạ nhẹ gain `-2.5 dB` ở `C01`, `C04`, `C07` cho cân bằng âm lượng đại sảnh.

### Cảnh 14 · Món quà của Vy (`19:36.0 → 20:56.2`, 9 clip)
- `S14-C01..C02`, `S14-C05..C06`, `S14-C09`: Hình, thoại giọng Nam & tiếng vỗ tay/cài đồng hồ sạch đẹp.
- **`S14-C03` (`1194.1 → 1202.1s`):** **Hợp âm piano/synth AI lạc điệu bùng lên ở cuối (`+6.0 → +8.0s`)** -> **V3 hạ dần tiếng vỗ tay từ `5.6s` và xóa sạch đoạn nhạc cuối**.
- **`S14-C04` (`1202.1 → 1210.1s`):** **Gầm phản lực/gió bão** (`+13.4 dB`) ngay trên sân khấu -> **V3 thay nền đại sảnh lắng `-32 LUFS`**.
- **`S14-C07` (`1230.1 → 1238.1s`):** **Ù kim loại + gió cao tốc** (`+13.9 dB`) -> **V3 thay nền đại sảnh yên `-32 LUFS`**.
- **`S14-C08` (`1238.1 → 1246.1s`):** **Gió cao tốc ù lớn** (`+9.1 dB`) -> **V3 thay nền đại sảnh yên `-32 LUFS`**.

### Cảnh 15 · Món quà của Minh (`20:56.2 → 23:09.0`, 15 clip trong V2 -> tinh gọn mạch điện ảnh ở V3)
- **Lỗi liên tục kịch bản giữa `S14-C09` → `S01-C01..05_S15rep`:** Ở `S14-C09`, Minh & Vy đã đứng sát bục micro (`"Anh nói vài lời đi."`), nhưng V1/V2 dán nguyên 5 clip Cảnh 1 khiến Minh **lại đi từ cánh gà bước lên sân khấu lần thứ hai** (`S01-C01_S15rep`) và Huy **nâng ly cụng rượu lần thứ hai chỉ sau 18 giây** (`S01-C04_S15rep` trùng `S14-C08`). -> **V3 cắt bỏ 2 clip trùng lặp vô lý (`S01-C01_S15rep`, `S01-C04_S15rep`), giữ nhịp cắt phản ứng gọn (`S01-C02` 4.2s Vy vỗ tay đắc ý + `S01-C03` 3.6s bà Lan im lặng) nối thẳng sang `S01-C05` 10s bài phát biểu cao trào của Minh!**
- **`S15-C01` (`1298.3 → 1308.3s`):** **Gầm động cơ/gió bão** (`+10.0 dB`) lúc Minh trao phong bì đỏ -> **V3 thay nền sảnh lắng `-33 LUFS`**.
- `S15-C02..C03`, `S15-C06..C07`, `S15-C09..C10`: Đỉnh cao cảm xúc, giọng Nam & tiếng đặt đồng hồ lên bục cực chuẩn (hạ nhẹ `S15-C06` & `S15-C10` về bed `-33 LUFS`).
- **`S15-C04` (`1324.4 → 1336.4s`):** **Tiếng vỗ tay vui vẻ + nhạc piano rộn ràng nhảy vào ở đầu (`+0.0 → +2.05s`)** ngay trước câu tuyên bố ly hôn chấn động -> **V3 thay sạch `0.0 → 2.05s` bằng sự im phăng phắc của khán phòng**, giữ nguyên 100% giọng Nam Minh (`"Cảm ơn mọi người đã tới. Đây là lần cuối tôi đứng ở đây với tư cách chồng của Vy."`).
- **`S15-C05` (`1336.4 → 1344.4s`):** V2 kích bed đại sảnh `+14 dB` nghe hơi rít gió -> **V3 đưa về sảnh im phăng phắc `-33 LUFS`**.
- **`S15-C08` (`1362.5 → 1369.0s`):** Nốt synth lạ ở đầu (`+0.0 → +0.90s`) -> **V3 xóa đầu `0.0 → 0.90s`**, vào thẳng tiếng bước chân & lời bà Lan.

### Cảnh 16 · Phong bì đỏ (`23:09.0 → 24:41.2`, 9 clip)
- `S16-C01..C04`, `S16-C06..C08`: Hình & thoại giọng Nam bùng nổ cảm xúc (hạ nhẹ hiss nền ở `C01`, `C04`).
- **`S16-C05` (`1427.1 → 1439.1s`):** **LỖI NGHIÊM TRỌNG — Giọng Bắc + tiếng ù động cơ điện** -> **DỰNG LẠI GOOGLE FLOW (100% giọng Nam, full-bleed `16:9`, 0 tiếng ù/nhạc)**.
- **`S16-C09` (`1471.2 → 1481.2s`):** V2 kích bed hành lang `+14 dB` hơi rít -> **V3 đưa về tiếng bước chân xa dần + hành lang đêm `-33 LUFS`**.
- **Thẻ đen `1481.2 → 1483.6s` (`"Một năm sau"`):** **XÓA**, thay bằng `fadeblack 0.65s` + `acrossfade` (bước nhảy thời gian 1 năm rõ rệt bằng chuyển cảnh điện ảnh).

### Cảnh 17 · Một năm sau (`24:43.6 → 25:53.8`, 7 clip)
- `S17-C01..C02`, `S17-C04`, `S17-C06` (V2 Flow bé Ly chạy ôm mẹ tuyệt đẹp!), `S17-C07` (`"Em xin lỗi."` + Minh gật đầu trong nắng sớm): Xuất sắc (hạ nhẹ tiếng chim hơi to `-3 dB` ở `C04`).
- **`S17-C03` (`1503.7 → 1511.7s`):** **Tiếng xe cộ cao tốc gầm lớn** (`+10.7 dB`) trong biệt thự sáng yên bình -> **V3 thay nền bếp nắng sớm `-32 LUFS`**.
- **`S17-C05` (`1521.7 → 1531.7s`):** **Nhạc synth/dây AI dội mạnh ở đầu (`+0.0 → +2.95s`) và đuôi (`+6.45 → +10.0s`)** kẹp quanh câu `"Ly, mẹ con tới."` -> **V3 thay sạch đầu & đuôi bằng nền nắng sáng biệt thự**, giữ nguyên giọng Nam ấm áp của Minh.
- **Thẻ đen kết `1553.8 → 1558.8s` (`"Người bị phản bội..."`):** **XÓA**, kết phim trực tiếp bằng **`fade-out 0.90s`** tự nhiên sau cái gật đầu thứ tha của Minh trên `S17-C07`.
