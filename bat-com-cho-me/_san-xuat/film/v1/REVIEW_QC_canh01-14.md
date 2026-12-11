# Bát Cơm Chờ Mẹ · Báo cáo Review QC & Bản Dựng (Cảnh 01–14)

*10/12/2026 · Soát kỹ thuật tự động toàn bộ 209 file MP4 gốc (`1280×720 · 24fps`) + soi khung hình trực tiếp trên 11 bảng đối chiếu (`review/qc_full/sheet_01.jpg` → `sheet_11.jpg`) cho toàn bộ 82 shot mới/tạo lại (`01-11` redo, `03-09`, `04-04` → `14-01`).*

---

## 1. Phạm vi & Tổng quan kỹ thuật (112 / 169 shot)

| Hạng mục | Kết quả |
|---|---|
| Số shot đã tải về & kiểm duyệt | **112 / 169 shot** (`209` file bản quay gốc `720p` trong `film/v1/clips/`) |
| Phạm vi câu chuyện đã có hình | Trọn **Hồi 1** (Cảnh `01`–`05`), trọn **Hồi 2** (Cảnh `06`–`12`), **7/10 shot Cảnh `13`** (`13-01`, `13-04`, `13-06`, `13-07`, `13-08`, `13-09`, `13-10`) và mở đầu **Cảnh `14`** (`14-01`) |
| Còn thiếu để thành bản FULL 169 shot | **57 shot**: `13-02`, `13-03`, `13-05` và `14-02` → `18-12` (đã khóa đủ 22/22 Bối cảnh & 22/22 Nhân vật trên Flow, xem `CON_LAI.md`) |
| Lỗi cắt cảnh ngầm (`CUT`) | **0 / 209 clip** |
| Khung đen (`BLACK`) / Nháy nền xám studio | **0 / 209 clip** *(cảnh báo `GREY_FLASH` ở `10-05`, `10-08` đã soi trực tiếp và xác nhận là bầu trời mưa xám tự nhiên)* |
| Shot thoại bị câm (`SILENT_DLG`) | **0 / 209 clip** |
| Chuẩn dựng & âm thanh (`ghep_phim.py`) | Tự động cắt viền đen (`bars`), giữ đủ đuôi thoại (`smart_cut` + `EDIT`), cân mức từng shot (`-19 LUFS` thoại / `-27 LUFS` không thoại), xuất master hai lượt **`-16 LUFS / -1.5 dBTP`**, thẻ chữ tiếng Việt bằng `Times New Roman` |

---

## 2. Các lỗi quan trọng phát hiện & loại bỏ khi soi khung hình

| Shot | Bản bị loại | Lỗi phát hiện khi soi khung hình | Bản đã chọn (`picks.json`) |
|---|---|---|---|
| `01-11` | `8c130939` (bản cũ) | Lồng bàn đan màu be đổi màu giữa shot | **`3b195ff7`** (bản tạo lại 6s sạch, bỏ lệnh cắt tạm 2s trong `ghep_phim.py`) |
| `03-09` | `3d3ccf27` | Anh Thật mặc áo trơn xám (lệch bộ sơ mi kẻ `AT2` của Cảnh 03) | **`bfeabefe`** (đúng sơ mi kẻ `AT2`, đúng góc qua vai đưa phong bì lương) |
| `04-06` | `25d71649` | Có đầu người lạ đi ngang qua khung hình đầu | **`8551b568`** (đẩy máy mượt vào khung ảnh cưới hơi nghiêng trên tường ẩm, không người lạ) |
| `06-09` | `9c835864` | **CRITICAL — Chữ debug dính góc dưới trái khung 1** (`"Anh Thật \| (38 years) 24fps..."`) | **`2e286322`** (sạch 100% không chữ, ánh tím hành lang karaoke đúng kịch bản; viền 24/28 px tự crop khi dựng) |
| `06-10` | `27ee8aa0` | Anh Thật đi ngược về phía máy quay (sai kịch bản "quay đi dọc hành lang") | **`9c68a856`** (quay lưng bước chậm dọc hành lang tím rời đi, không viền đen) |
| `08-07` | `098e3a28` | Viền đen dày `40/40 px` | **`8cd6e32d`** (sạch không viền đen, bà Sáu mở tráp nhấc gói vải lép rõ ràng) |
| `08-08` | `7a3840c8` | Thiếu đạo cụ gói vải xanh trên tay bà Sáu khi hét ngoài sân | **`75ea5169`** (cầm rõ gói vải lép lao ra sân hét *"Đứa nào lấy sổ đỏ nhà tao?"*) |
| `09-01` | `75b11eff` | Sổ đỏ đã mở trần ra sẵn ngay từ đầu | **`beb1ff2a`** (đẩy gói vải xanh bọc sổ đỏ qua quầy kính, nối khớp với `09-02` Long lật sổ) |
| `09-03` | `406cdbb2` | Thoại kéo dài tới `7.7s` (rất chậm/dư) | **`4a2f2c24`** (gọn gàng `0.8–3.45s`, đúng nhịp) |
| `09-05` | `52312723` | Long đi vòng sau quầy, thoại trễ tới `5.0s` | **`fdccaf32`** (đặt phong bì dày lên quầy vỗ nhẹ, `1.0–3.65s`) |
| `10-06` | `459cd466` | **MAJOR — Sai cổng trường** (cổng bê tông vàng lạ + có chữ biển hiệu trường trên đầu cổng) | **`ca580cd8`** (khớp 100% cổng trường ngói rêu `Bối cảnh · Cổng trường tiểu học`, không chữ) |
| `11-05` | `8ac6e710` | Anh Thật dừng xe ngoài cửa nhưng không bước vào tiệm | **`e8aefbce`** (dựng xe máy cũ và bước thẳng vào cửa kính tiệm cầm đồ, nối khớp `11-06`) |
| `11-06` | `f0a54706` | Bên trong quầy trống, không thấy hai bóng người | **`f031e808`** (cửa kính đóng lại, hiện rõ hai bóng người đối diện nhau qua lớp kính) |
| `13-09` | `a087b275` | Đẹp nhưng thiếu tia chớp đồng bộ với `13-10` | **`71ac10a5`** (tia chớp xé nền trời đêm mưa đúng lúc Na đạp xe chở em, cực hợp làm thumbnail!) |

---

## 3. Chỉnh sửa thời lượng cắt đã khóa vào `_tools/ghep_phim.py`

Để đảm bảo **không một câu thoại nào bị cắt cụt** (ngoài cơ chế `smart_cut` tự nới tối đa `+1.0s`), đã cập nhật `EDIT` trong `_tools/ghep_phim.py`:
- Bỏ lệnh cắt tạm `01-11` (dùng nguyên bản tạo lại 6s `3b195ff7`).
- Giữ nguyên chỉnh QC cũ: `01-06` (`3.3s`), `02-06` (`3.0s` + làm mờ biển neon), `03-06` (cân màu sân sáng dịu khớp `03-02/03-08`), `04-01` (`3.6s`).
- Bổ sung 5 điểm nới mới theo đo tiếng nói thực tế: `07-04` (`3.95s`), `07-09` (`5.4s` giữ trọn câu *"Đừng hỏi"* + nhịp Huệ bước qua cổng), `10-03` (`5.8s` giữ trọn câu cô giáo), `13-06` (`5.2s` giữ trọn câu anh Thật), `13-07` (`4.5s` giữ trọn câu bà Sáu).
- Ghi nhận 7 shot cũ trên Flow có thời lượng thực tế ngắn hơn 1s so với kế hoạch (`03-09`, `04-05`, `06-03`, `06-04`, `06-05`, `07-07`: `5.03s`; `05-07`: `3.03s`) — đã kiểm tra toàn bộ `vspan` đều nằm gọn trong độ dài thực tế, không bị cụt thoại.

---

## 4. Đánh giá từng cảnh (Cảnh 01 → 14-01)

| Cảnh | Số shot có | Nhất quán nhân vật & bối cảnh | Ghi chú QC |
|---|---|---|---|
| **01 · Phần mẹ** | 11 / 11 | Đạt (bản `01-11` mới sạch, không còn lồng bàn đổi màu) | Hoàn chỉnh |
| **02 · Nhẫn cưới** | 8 / 8 | Đạt (nhẫn, tiệm cầm đồ, trang phục Huệ/Long đồng nhất) | Hoàn chỉnh (đã cắt `02-06` còn `3.0s` + làm mờ biển neon) |
| **03 · Bố về** | 10 / 10 | Đạt (`03-09` mới chọn `bfeabefe` khớp áo sơ mi kẻ `AT2`) | Hoàn chỉnh (`03-06` đã chỉnh màu khớp sân sương) |
| **04 · Bên kia rào tre** | 10 / 10 | Đạt (bà Sáu, Thật `AT2`, Huệ đồ bộ `HU2`, ảnh cưới) | Hoàn chỉnh |
| **05 · Con heo đất** | 9 / 9 | Đạt (heo đất xanh vỡ thành mảnh xanh, Na `NA2`, sổ xanh) | Hoàn chỉnh |
| **06 · Mười ba năm** | 10 / 10 | Đạt (Thật đổi `AT2` → `AT4` khi ăn tối kỷ niệm; lồng bàn xanh giữa mâm; đã loại `06-09` lỗi chữ & `06-10` đi ngược) | Hoàn chỉnh |
| **07 · Đầu ngõ** | 10 / 10 | Đạt (đối thoại đêm trước cổng sắt nhà Thật đồng nhất trục 180°) | Hoàn chỉnh (viền đen nhẹ ở `07-04`..`07-06` đã tự động crop) |
| **08 · Cái tráp của bà** | 9 / 9 | Đạt (nhà bà Sáu, tráp gỗ dưới bàn thờ, gói vải xanh + sổ đỏ) | Hoàn chỉnh |
| **09 · Hạn đến rằm** | 7 / 7 | Đạt (tiệm cầm đồ, sổ đỏ bọc vải xanh, phong bì dày) | Hoàn chỉnh |
| **10 · Cổng trường mưa** | 9 / 9 | Đạt (`Bối cảnh · Đường làng mưa chiều` & `Góc giường của Na` mới khớp 100%, đã loại `10-06` sai cổng) | Hoàn chỉnh |
| **11 · Ca đêm** | 6 / 6 | Đạt (`Bối cảnh · Ngoài tiệm cầm đồ` mới khớp 100% cửa kính + đèn neon hồng từ bên trong!) | Hoàn chỉnh |
| **12 · Bát cơm nguội** | 5 / 5 | Đạt (montage bếp – chiếu bài – công trường – rào tre – bát cơm nguội lồng bàn xanh) | Hoàn chỉnh |
| **13 · Đêm mưa** | 7 / 10 | Cực đẹp (`13-07`, `13-08`, `13-09`, `13-10` chất lượng điện ảnh) | Còn thiếu 3 shot đầu trong nhà: `13-02`, `13-03`, `13-05` |
| **14 · Trạm y tế** | 1 / 11 | `14-01` đạt (Bin quấn chăn + y tá + trạm y tế) | Còn thiếu `14-02` → `14-11` |
| **15–18** | 0 / 44 | Đủ 22/22 Bối cảnh + 22/22 Nhân vật + prompt sạch 0 lỗi sẵn sàng trên Flow | Chờ tạo nốt 44 shot cuối để xuất `Bat_Com_Cho_Me_FULL.mp4` |

---

## 5. Lưu ý cần soát thêm trước bản phát hành cuối
- Chưa có công cụ Whisper/ASR cài sẵn trên máy này để chép lại từng chữ tiếng Việt tự động; đã soát khớp bằng biểu đồ năng lượng dải giọng nói (`300–3400 Hz`) + soi hình mở miệng. Khi xem bản dựng `BCM_dungthu.mp4`, nên nghe lại một lượt các shot thoại quan trọng (đặc biệt `01-03`, `03-09`, `05-06`, `07-06`, `10-03`, `12-02`, `13-06`).
- Khi tạo xong 57 shot cuối và chép vào `film/v1/clips/`, chỉ cần duyệt thêm 57 shot đó vào `picks.json` rồi chạy lại `ghep_phim.py norm` → `ghep_phim.py concat`: script sẽ tự động bật đoạn **Tua trước 8 giây (`COLD_OPEN`: `13-03` → `13-04` → `13-09`)** và xuất thẳng file thành phẩm `bat-com-cho-me/phim/full/Bat_Com_Cho_Me_FULL.mp4`.
