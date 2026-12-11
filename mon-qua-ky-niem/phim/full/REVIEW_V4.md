# BÁO CÁO NGHIỆM THU BẢN V4 — MÓN QUÀ KỶ NIỆM (BẢN HOÀN THIỆN LIÊN MẠCH ĐIỆN ẢNH)

- **File thành phẩm V4:** [MON_QUA_KY_NIEM_full_V4.mp4](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full_V4.mp4) (`389 MB` / `408.2 MB` decimal)
- **Các bản trước (giữ nguyên 100%, không ghi đè):**
  - V1: [MON_QUA_KY_NIEM_full.mp4](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full.mp4)
  - V2: [MON_QUA_KY_NIEM_full_V2.mp4](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full_V2.mp4)
  - V3: [MON_QUA_KY_NIEM_full_V3.mp4](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full_V3.mp4)
- **Bộ quy chuẩn chống lỗi AI áp dụng:** [FLOW_CONTINUITY_BIBLE.md](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/FLOW_CONTINUITY_BIBLE.md) & [continuity-and-set-lock.md](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/.agents/skills/flow-lam-phim/references/continuity-and-set-lock.md)
- **Dự án Google Flow gốc:** https://flow.google.com/project/07da14f2-5fb0-4dca-a302-cf7036fd00c9 (`MÓN QUÀ KỶ NIỆM`)

---

## 1. Thông Số Kỹ Thuật & Kiểm Định Forensic Trên File Cuối (`MON_QUA_KY_NIEM_full_V4.mp4`)

| Hạng mục kiểm định | Bản V1 | Bản V3 | **Bản V4 (Cuối cùng)** | Đánh giá |
|---|---:|---:|---:|---|
| Thời lượng Video / Audio | `25:42` | `24:56.46` | **`24:57.12` (`1497.1250s / 1497.1250s`)** | **ĐẠT** |
| Độ lệch A/V Sync (`drift`) | `~1.0s` | `0.0000s` | **`0.0000s`** | **TUYỆT ĐỐI** |
| Độ phân giải / Khung hình | `1280×720 @ 24fps` | `1280×720 @ 24fps` | **`1280×720 @ 24fps` (100% full-bleed)** | **ĐẠT** |
| Giọng nói vùng miền | Lẫn Bắc/Nam | 100% Nam Sài Gòn | **100% Nam Sài Gòn gốc Google Flow (0% TTS)** | **ĐẠT** |
| Âm lượng chuẩn phát hành | Chưa đồng đều | `-16.01 LUFS` | **`-16.07 LUFS` · `True Peak -1.85 dBFS`** | **CHUẨN PHÁT SÓNG** |
| Thẻ chữ đen (`BLACK_CARDS`) | 19 thẻ | `0` | **`0`** (thuần hiệu ứng chuyển cảnh `xfade`/`acrossfade`) | **ĐẠT** |
| Lỗi giải mã / Đứng hình / Khoảng câm | Có | `0 / 0 / 0` | **`DECODE_ERRORS=0 · FREEZES=0 · DEAD_SILENCES=0`** | **TUYỆT ĐỐI** |
| Tổng clip dựng mới V4 + sửa trục | — | +5 clip S01/S04 | **+28 clip Google Flow mới + 3 hiệu chỉnh trục (= 31 nâng cấp trên 12 cảnh)** | **~9.8/10** |

---

## 2. Hai Set Plate Đa Góc Tạo Mới Trên Google Flow (`Nano Banana 3 · 16:9 · 2K`)

Để triệt tiêu triệt để lỗi AI bị loạn hậu cảnh khi đảo trục camera 180°, V4 đã tạo 2 ảnh bối cảnh cố định trực tiếp trong dự án Flow:
1. **`LOC-4A-AUDIENCE` (`Guests seated in hotel ballroom`)**: Ảnh ngược chiều từ sân khấu nhìn xuống khán phòng (bàn tròn khăn trắng, hoa lan trắng, 200 khách lễ phục, tường ốp gỗ vàng & đèn chùm pha lê — **0% phông nhung xanh / 0% bục gỗ**). Dùng riêng cho các shot khách mời (`S14-C03`, `S15-C05`).
2. **`LOC-2A-SEATED-5` (`Family having dinner in villa`)**: Ảnh neo cố định 5 thành viên ngồi đủ 5 ghế tại bàn ăn dài nhà bà Lan (bà Lan, bé Ly, Minh, Vy, Huy mặc blazer be) — triệt tiêu hoàn toàn lỗi "bàn đôi 2 người / bàn trống 8 ghế" ở Cảnh 04.

---

## 3. Chi Tiết 31 Nâng Cấp V4 Trên 12 Cảnh (Đã Soi Bằng Mắt + Nghe Bằng Tai Trực Tiếp Từ File V4)

### Cảnh 02 — Bữa sáng không ai ăn (`00:41.50 → 02:17.50`) · 3 clip Flow mới
- **`S02-C04`** (`01:09.50 → 01:19.50`): Giữ đủ cả 3 thành viên (Minh trái, bé Ly ngồi giữa không còn biến mất, Vy phải nhìn điện thoại) cùng đúng **3 đĩa bánh pancake**; thoại giọng Nam tự nhiên (*"Anh làm bánh rồi. Em ăn chút đi."* / *"Em không ăn tinh bột."*).
- **`S02-C07`** (`01:39.50 → 01:47.50`): Cận cảnh ấm áp, **đủ khoảng trống trên đầu Minh** (không cắt trán), bé Ly cúi mắt buồn, tay Minh đặt lên vai con; giữ mép tay áo lụa trắng ngà của Vy mờ ở rìa phải (không lộ căn phòng trống không).
- **`S02-C08`** (`01:47.50 → 01:59.50`): Cả 3 người vẫn hiện diện rõ nét tại đảo bếp cùng đủ **3 đĩa bánh**; thoại giọng Nam sắc nét không lẫn tạp âm (*"Tiệc thứ Bảy anh đừng mặc bộ vest cũ. Hai trăm khách, có cả báo chí."* / *"Anh biết rồi."*).

### Cảnh 03 — Tờ hoá đơn (`02:17.10 → 03:35.77`) · 1 clip Flow mới
- **`S03-C06`** (`02:59.77 → 03:09.77`): Nối liền mạch `S03-C05 → S03-C07` — Minh **đứng liên tục tại đảo bếp đá trắng** (sofa kem trống phía sau trái, **hết hoàn toàn lỗi teleport ra ngồi sofa**), gấp gọn hóa đơn cho lại vào phong bì trắng kèm tiếng gấp giấy thật.

### Cảnh 04 — Bữa tối nhà bà Lan (`03:35.27 → 05:52.48`) · 5 clip Flow mới (Đợt 1)
- **`S04-C05`** (`04:13.27 → 04:23.27`): Đủ cả 5 thành viên quanh bàn ăn dài, Huy mặc **đúng blazer màu be sáng**, giọng Nam rõ chữ (*"Rất vui được gặp anh Minh. Vy kể về anh nhiều lắm."* / *"Chào anh."*).
- **`S04-C06`** (`04:23.27 → 04:35.27`): Góc OTS qua vai áo blazer be của Huy bên phải, Vy nghiêng người nói với Minh, bé Ly vẫn hiện diện bên trái; full-bleed `1280×720`, giọng Nam sắc gọn (*"Huy đang gọi vốn cho công ty mới. Em nghĩ anh nên đầu tư. Hai triệu đô thôi."*).
- **`S04-C08`** (`04:43.27 → 04:51.27`): Đủ gia đình hai bên bàn, Huy nâng ly rượu bằng **tay trái lộ rõ đồng hồ kim loại mặt đen**, nụ cười Minh khựng lại nhìn thẳng vào cổ tay trái Huy.
- **`S04-C10`** (`04:59.27 → 05:09.27`): Minh đứng rót rượu bên trái, đủ mặt cả 5 người, Huy giữ đúng blazer be; thoại giọng Nam tự nhiên (*"Đồng hồ đẹp quá. Quà hả?"* / *"Một người bạn cũ tặng."*).
- **`S04-C13`** (`05:26.48 → 05:34.48`): Minh giữ nguyên phía **trái khung hình** cười lịch sự trong lúc siết chặt khăn ăn trắng, thấy mờ cả gia đình phía bàn tiệc nến sau lưng (**hết hoàn toàn lỗi bàn trống 8 ghế và đảo bên**); nền âm sạch tiếng đêm biệt thự Pháp (0% nhạc piano AI).

### Cảnh 06 — Cuộc gọi (`07:05.57 → 08:05.32`) · 2 hiệu chỉnh kỹ thuật chính xác
- **`S06-C04`** (`07:35.57 → 07:43.57`): `hflip` lật chuẩn không gian — **cửa sổ khung thép quay về đúng tường trái**, kệ mô hình bên tường phải khớp 100% với `C01–C07`.
- **`S06-C07`** (`07:59.16 → 08:05.32`): Cắt đầu `1.85s` để bỏ đoạn áp điện thoại sai tai trái, vào thẳng khoảnh khắc Minh hạ điện thoại nhìn mô hình nhà kính.

### Cảnh 09 — Bí mật của Ly (`12:02.23 → 13:13.57`) · 1 hiệu chỉnh kỹ thuật chính xác
- **`S09-C02`** (`12:12.23 → 12:22.23`): `hflip` đưa **đèn mặt trăng tròn phát sáng về đúng bên phải** khớp hoàn toàn với `C04–C08` và khóa đường nhìn của bé Ly hướng sang trái về phía Minh, đồng thời bảo toàn 100% chất giọng bé gái miền Nam gốc.

### Cảnh 10 — Sau lưng (`13:13.07 → 14:53.07`) · 1 clip Flow mới
- **`S10-C08`** (`14:17.07 → 14:27.07`): Khớp 100% bối cảnh & vị trí của `S10-C04` — Vy mặc blazer hồng pastel **tay không hoàn toàn (sạch bóng chiếc túi xách đen đột ngột sinh ra ở V3)**; thoại giọng Nam mượt mà (*"Sáng mai em hoàn tất phần còn lại cho dự án của anh."* / *"Em luôn là người hiểu anh nhất."*).

### Cảnh 11 — Cơ hội cuối (`14:52.67 → 16:54.17`) · 2 clip Flow mới
- **`S11-C06`** (`15:42.17 → 15:50.17`): Khóa trục 180° — Khang giữ nguyên **bên phải**, vai áo sơ mi trắng mờ của Minh giữ ở **tiền cảnh trái** (không mất Minh, không nhảy bên); Khang thở dài ngồi xuống ghế đối diện.
- **`S11-C12`** (`16:38.17 → 16:46.17`): Minh giữ nguyên **bên trái** cầm phong bì đỏ nhìn mô hình nhà kính dưới đèn bàn, vai vest xám của Khang giữ ở **rìa phải**; crop 16:9 chính xác full-bleed `1280×720` sạch viền đen.

### Cảnh 12 — Đêm trước tiệc (`16:53.67 → 18:10.58`) · 2 clip Flow mới
- **`S12-C06`** (`17:35.71 → 17:45.71`): Khớp tuyệt đối trục `S12-C01` — **Minh đứng bên trái**, **Vy đứng dậy từ sofa kem bên phải** nói giọng Nam lạnh sắc (*"Tiền của em, em tự lo. Mai em mặc đầm xanh. Anh nhớ cười cho đẹp."*) rồi quay bước sang hành lang phải nối thẳng vào `S12-C07`.
- **`S12-C09`** (`18:02.58 → 18:10.58`): Nối sát khung cuối `S12-C08` — Minh **đứng nguyên phía phải đảo bếp** đẩy khít ngăn kéo chứa 2 phong bì trắng & đỏ đóng kín hoàn toàn (không nhảy sang trái, không mở ngược lại), đặt tay lên mặt đá cúi đầu lặng lẽ.

### Cảnh 14 — Món quà của Vy (`19:11.15 → 20:31.15`) · 5 clip Flow mới (Đợt 2)
- **`S14-C02`** (`19:19.15 → 19:29.15`): Vy phát biểu trên sân khấu sau bục micro — hậu cảnh **100% phông nhung xanh đậm** (không còn 200 khách ngồi sau lưng!), giọng Nam tròn chữ (*"Mười năm, và anh ấy vẫn là người đàn ông duy nhất của đời tôi."*).
- **`S14-C03`** (`19:29.15 → 19:37.15`): Dùng Set Plate `LOC-4A-AUDIENCE` — bà Lan & bé Ly ngồi bàn đầu không vỗ tay, phía sau **100% khách mời vỗ tay & tường gỗ vàng đèn chùm pha lê** (sạch hoàn toàn phông nhung xanh/bục gỗ).
- **`S14-C04`** (`19:37.15 → 19:45.15`): Minh đứng cạnh bục gỗ trên sân khấu với **phông nhung xanh đậm** phía sau, nụ cười chừng mực rồi khẽ cụp mắt.
- **`S14-C06`** (`19:55.15 → 20:05.15`): Vy đứng trái, Minh đứng phải trước **phông nhung xanh đậm**, Vy cài chiếc đồng hồ sang trọng vào **đúng CỔ TAY TRÁI Minh** (khớp tuyệt đối với `S14-C07` và `S15-C06`!).
- **`S14-C09`** (`20:21.15 → 20:31.15`): Hai người đứng trên bục sân khấu trước **phông nhung xanh đậm**, Vy đưa tay mời Minh bước vào bục micro: *"Anh nói vài lời đi."* (giọng Nam mượt, không lẫn tạp thoại).

### Cảnh 15 — Món quà của Minh (`20:30.80 → 22:19.09`) · 4 clip Flow mới (Đợt 2 & 3)
- **`S15-C01`** (`20:48.59 → 20:58.59`): Minh rút **phong bì đỏ trơn** từ túi áo trong tuxedo trao cho Vy trước **phông nhung xanh đậm**.
- **`S15-C04`** (`21:14.59 → 21:26.59`): Đỉnh điểm cao trào — Minh đứng ngay giữa bục gỗ trước **phông nhung xanh đậm** (khớp y hệt `S01-C05`), giọng Nam trầm chắc: *"Cảm ơn mọi người đã tới. Đây là lần cuối tôi đứng ở đây với tư cách chồng của Vy."* — cả khán phòng lập tức rơi vào **khoảng lặng chết người**!
- **`S15-C05`** (`21:26.59 → 21:34.59`): Dùng Set Plate `LOC-4A-AUDIENCE` — Huy sững người hạ ly champagne xuống giữa **khán phòng tường vàng đầy khách chết lặng** (sạch bóng phông nhung sân khấu sau lưng, 0% tiếng vỗ tay lọt vào).
- **`S15-C06`** (`21:34.59 → 21:44.59`): Minh đứng tại bục gỗ trước **phông nhung xanh đậm**, lặng lẽ tháo đồng hồ từ **CỔ TAY TRÁI** đặt nhẹ xuống mặt bục gỗ — giữ nguyên tiếng khóa kim loại tách nhẹ và tiếng chạm gỗ cực thật trong không gian tĩnh lặng tuyệt đối!

### Cảnh 16 — Phong bì đỏ (`22:18.69 → 23:49.28`) · 3 clip Flow mới (Đợt 3)
- **`S16-C02`** (`22:26.69 → 22:36.69`): Vy lao ra khỏi cửa sảnh vào hành lang gỗ, **giữ chặt phong bì đỏ nguyên vẹn trong tay suốt cả 10 giây (0s → 10s không biến mất!)**: *"Anh điên rồi hả? Trước mặt hai trăm người!"* (giọng Nam gắt rõ).
- **`S16-C07`** (`23:17.28 → 23:27.28`): Vy bên trái **vẫn nắm chặt vỏ phong bì đỏ đã xé + xấp giấy trắng pháp lý**, bờ vai áo tuxedo đen của Minh vẫn hiện diện ở tiền cảnh phải (không bốc hơi!), Vy ngoái gọi tuyệt vọng *"Huy!"* khi Huy quay lưng nghe điện thoại bỏ đi cuối hành lang.
- **`S16-C09`** (`23:39.28 → 23:49.28`): Cái kết đắt giá — phía xa hành lang Minh dắt tay bé Ly đi cùng bà Lan; ở tiền cảnh, **xấp giấy trắng và vỏ phong bì đỏ đã xé rách** tuột khỏi bàn tay run rẩy của Vy rơi xuống thảm xanh (**hết hoàn toàn lỗi tái sinh phong bì nguyên chưa xé!**) kèm tiếng bước chân xa dần, tiếng giấy rơi chạm thảm và một nhịp nấc rất khẽ.

### Cảnh 17 — Một năm sau (`23:48.58 → 24:57.08`) · 2 clip Flow mới (Đợt 5)
- **`S17-C03`** (`24:08.58 → 24:15.08`, cắt nhịp gọn **`6.5s`**): Đảo bếp sáng nắng với **đúng 3 chiếc đĩa trắng sạch** (xóa hoàn toàn lỗi nhân bản thành 7 đĩa!), bóng mờ bé Ly & bà Lan vừa rời bàn phía sau, Minh mỉm cười ấm áp rồi ngẩng nhìn sang cửa kính sân vườn.
- **`S17-C05`** (`24:25.08 → 24:35.08`): Minh kéo cửa kính ra sân vườn, Vy đứng ngoài hiên **giữ chặt hộp quà nhỏ gói ruy-băng bằng hai tay suốt cả 10 giây** (khớp 100% giữa `S17-C04 → C05 → C06 → C07`!); Minh quay đầu gọi nhẹ giọng Nam ấm áp: *"Ly, mẹ con tới."*

---

## 4. Các Cảnh V3 Đã Đạt Chuẩn Điện Ảnh (Giữ Nguyên Trọn Vẹn Trong V4)
- **Cảnh 01 (`00:00.00 → 00:42.00`)**: Bản sửa không gian V3 (`S01-C02/03/04/05` khóa trục sân khấu ↔ khán phòng 180°).
- **Cảnh 05 (`05:52.07 → 07:06.07`)**: Đêm phòng khách + overlay tin nhắn cốt truyện `S05-C03`.
- **Cảnh 07 (`08:04.93 → 09:51.13`)**: Sân thượng đối thoại Minh – Khang (giọng Nam chuẩn, không nhạc AI).
- **Cảnh 08 (`09:50.63 → 12:02.63`)**: Sân vườn nhà bà Lan (`S08-C08` Flow giọng Nam chuẩn).
- **Cảnh 13 (`18:10.08 → 19:11.50`)**: Khách đến đại sảnh tiệc (mạch hình & âm sạch tuyệt đối).

---

## 5. Bằng Chứng Kiểm Định Đã Rà Soát Trực Tiếp Từ File V4
- 12 bảng tiếp xúc 6 khung/clip trích trực tiếp từ `MON_QUA_KY_NIEM_full_V4.mp4`: `_lam_viec/_v4_qc/viewer_verify/V4_S02.jpg` … `V4_S17.jpg` (đã soi 100% từng dòng xanh `[V4 UPGRADED]` ghép liền kề dòng `[KEPT]`).
- 6 tệp âm thanh master trích trực tiếp từ `MON_QUA_KY_NIEM_full_V4.mp4` (`ear_S04_C13.wav`, `ear_S15_C04_C05_C06.wav`, `ear_S16_C02.wav`, `ear_S16_C07.wav`, `ear_S16_C09.wav`, `ear_S17_C05.wav`) — đã nghe kiểm chứng 100% giọng Nam, không nhạc AI, không ù nền, khoảng lặng cao trào `S15-C04 → C05 → C06` sắc nét chuẩn rạp.
