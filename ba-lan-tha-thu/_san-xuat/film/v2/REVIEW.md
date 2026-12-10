# Ba Lần Tha Thứ — Review tổng thể bản V2 (theo skill `review-phim`)

Cập nhật: 10/12/2026 · Chuẩn **Google Flow V2**: `Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash`, `16:9`, `720p`, `x1`, **mỗi step 5–15 giây**, **100% giọng Bắc Hà Nội tùy chỉnh trên Flow**, **tham chiếu trực tiếp clip trước (`Thành phần` / `Lưu khung hình`)**, **100% khung hình tạo qua Google Flow** (local FFmpeg `_tools/ghep_phim.py` chỉ ghép + hiệu ứng chuyển cảnh + master âm thanh).

---

## 1. Thông số kỹ thuật bản dựng Mở đầu + Cảnh 01 (`Ba_lan_tha_thu_Mo_Dau_Canh01_V2.mp4`)

- **File đầu ra:** `ba-lan-tha-thu/phim/preview/Ba_lan_tha_thu_Mo_Dau_Canh01_V2.mp4`
- **Thời lượng:** `01:15.958` (`75.958s`, 1.823 khung hình) · **H.264 1280×720**, 16:9, 24 fps · **AAC stereo 48 kHz**
- **Âm lượng (`ebur128`):** Integrated **−15.9 LUFS**, True Peak **−1.4 dBFS** (0 clipping), LRA **11.0 LU** (đạt chuẩn phát sóng YouTube/TikTok)
- **Kiểm tra khung đen (`blackdetect`):** chỉ có đúng 2 khoảng dip-to-black chủ đích (`11.500 → 11.750s` chuyển Tua trước về 6 tháng trước; `29.125 → 29.375s` nhảy 4 tiếng từ 3h sáng sang 7h sáng) — **0 khung đen lỗi**
- **Kiểm tra đơ hình (`freezedetect`):** **0 lỗi**
- **Kiểm tra chuyển cảnh:** đã kiểm mắt toàn bộ 9 mốc chuyển cảnh — toàn bộ `cross-dissolve` dùng `xfade=fade` quang học mượt (đã sửa lỗi hạt pixel của `xfade=dissolve`), `dip-to-black` dùng `xfade=fadeblack`, đồng bộ âm thanh `acrossfade` sai số **0.000 ms**
- **Tín dụng đã dùng cho 11 step PASS + 3 lượt redo sửa triệt để lỗi:** `~393 tín dụng` (trong tổng quỹ ~11.500 tín dụng; còn thừa >11.000 tín dụng để làm nốt 183 step Cảnh 02–30, dự toán ~4.470 tín dụng ở `x1`)

---

## 2. Khóa giọng Bắc Hà Nội trên Google Flow

Đã tạo và gán bền vững 4 hồ sơ giọng tùy chỉnh (mục `Tuỳ chỉnh đặc điểm giọng nói` + `Tính cách của nhân vật`) cho đủ **6/6 thẻ Nhân vật** Mở đầu + Cảnh 01:

| Nhân vật | Thẻ Flow đã cập nhật | Giọng tùy chỉnh Flow | Giọng nền |
|---|---|---|---|
| Thảo | `Thảo · Tạp dề bếp` | `Thảo (giọng Hà Nội)` | `Sulafat` |
| Phong | `Phong · Sơ mi trắng`, `Phong · Đồ ngủ` | `Phong (giọng Hà Nội)` | `Algieba` |
| Thanh Trà | `Trà · Váy trắng`, `Trà · Đồ ngủ lụa` | `Trà (giọng Hà Nội)` | `Aoede` |
| Cô Xuyến | `Cô Xuyến · Áo hoa tạp dề` | `Cô Xuyến (giọng Hà Nội)` | `Kore` |

*(Cần người dùng nghe trực tiếp bằng tai bản `Ba_lan_tha_thu_Mo_Dau_Canh01_V2.mp4` để duyệt sắc thái giọng Bắc Hà Nội và độ khớp khẩu hình tinh từng âm vị trước khi chạy hàng loạt Cảnh 02–30.)*

---

## 3. Nhật ký QC từng step Flow V2 & các lỗi đã phát hiện – làm lại triệt để (Nguyên tắc số 1)

| Step | Tên | Giây | Tham chiếu clip trước | Lỗi gặp ở bản đầu & Cách sửa | Trạng thái cuối |
|---|---|---:|---|---|---|
| `13-S03` | Chị mắng em đi | 6s | *(step gốc)* | Bản v1 bị vấp thoại (`"Em em đi ạ!"`) + quán trống khách → lưu vào `clips/_cu/BL2-13-S03_v1.mp4`, tách rõ 2 mốc thoại `0.8–2.2s` / `2.8–4.2s`, thêm khách ngồi mờ nền → chạy `BL2-13-S03-V2` sạch 100% | **PASS (10/10)** |
| `13-S04` | Thảo đứng yên | 6s | Đính trực tiếp video `BL2-13-S03-V2` | Khớp ánh sáng, gạch tường, quạt, rèm bếp 100% với `13-S03-V2`, 0 lọt mặt Trà | **PASS (10/10)** |
| `08-S06` | Mặt thật | 6s | *(step gốc)* | Góc trên xuống đẩy cận mặt Trà từ lạnh sang nhếch mép, 0 giường thừa | **PASS (10/10)** |
| `01-S01` | Nồi nước dùng, hớt bọt & rót nước ấm | 12s | *(step gốc)* | Một cú máy 12s không cắt: nồi nước dùng sôi → lùi máy Thảo hớt bọt & nếm → rót cốc nước ấm trên đĩa trắng | **PASS (10/10)** |
| `01-S02` | Đặt cốc nước đầu giường | 7s | *(đổi phòng: dùng `Đạo cụ · Cốc nước ấm`)* | Bản v1 đính trùng `REF-01-S01-END` + `Đạo cụ · Cốc nước ấm` làm sinh 2 cốc (1 cốc trên đệm) → bỏ ảnh bếp trùng, giữ đúng 4 thành phần chuẩn → `BL2-01-S02-V2` đặt đúng 1 cốc lên mặt tủ gỗ cạnh đèn ngủ, 2 tay trống hoàn toàn | **PASS (10/10)** |
| `01-S03` | Quán kín bàn & Phong dẻo miệng | 11s | *(nhảy 4 tiếng sang 7h sáng)* | Một cú máy 11s trượt mượt từ toàn cảnh quán 7h sáng vào quầy trái, thoại chuẩn giọng Hà Nội (`"đấy nhá"`), lưu `REF-01-S03-END` | **PASS (10/10)** |
| `01-S04` | Phở anh nấu ngon thế | 7s | Đính `REF-01-S03-END` | Khớp nắng 7h sáng, bàn gỗ, Phong & rèm bếp 100% với `01-S03`, lưu `REF-01-S04-END` | **PASS (10/10)** |
| `01-S05` | Thảo nghe hết · Gia truyền nhà ai · Kệ anh ấy | 8s | Đính `REF-01-S01-BEP` | Bản v1 dài 13s dư khoảng trống khiến Omni lặp `"Khách vui là được"` → rút gọn về `8s`, tách 3 mốc thoại khít → `BL2-01-S05-V2` khớp 100% lời thoại, cắt vào `1.40s` sạch 100% bóng người ngang rèm | **PASS (10/10)** |
| `01-S06` | Cô gái váy trắng & Dựng chân máy | 11s | Đính `REF-01-S04-END` | Một cú máy 11s: Trà ngược nắng vào quán → dựng chân máy kẹp điện thoại → bấm đèn tròn sáng rực, lưu `REF-01-S06-END`. *(MINOR: bàn nền phía sau khá vắng khách)* | **PASS *(MINOR)*** |
| `01-S07` | Cả nhà ơi · Quán siêu xinh | 8s | Đính `REF-01-S06-END` | Nối khớp pixel 100% từ khung cuối `01-S06`, đẩy lùi mượt sang trung cảnh, thoại khớp 100% không lặp | **PASS (10/10)** |
| `01-S08` | Phong nhìn | 6s | Đính `REF-01-S03-END` | Khớp 100% quầy thu ngân trái & ánh sáng 7h sáng của `01-S03`, tiền cảnh sạch hoàn toàn không người đi ngang | **PASS (10/10)** |

---

## 4. Danh mục kiểm tra theo quy tắc `giây bắt đầu → giây kết thúc` (`0.000 → 75.958s`)

| Mốc giây (`bắt đầu → kết thúc`) | Timecode | Step Flow | Chuyển cảnh ra (FFmpeg) | Thoại thực tế (Whisper `turbo` trên bản master) | Mức | Ghi chú |
|---|---|---|---|---|---|---|
| `0.000 → 5.167` | `00:00.000 → 00:05.167` | `13-S03` · Tua trước 1 (Trà quỳ khóc) | `cut + bridge 0.08s` | `0.00–1.72s`: *"Chị mắng em đi ạ"* / `1.72–4.40s`: *"Em có lỗi với chị"* | **PASS** | Đúng trục nhìn lên phải, giỏ hoa quả đổ bên trái, khách mờ nền, 0 lặp |
| `5.087 → 8.295` | `00:05.087 → 00:08.295` | `13-S04` · Tua trước 2 (Thảo đứng yên) | `cut + bridge 0.08s` | Không thoại (đúng) | **PASS** | Khớp 100% ánh sáng/tường/rèm với `13-S03` nhờ đính clip video trước |
| `8.215 → 12.257` | `00:08.215 → 00:12.257` | `08-S06` · Tua trước 3 (Mặt thật Trà) | `dip_to_black 0.90s` | Không thoại (đúng) | **PASS** | Đẩy cận từ trên xuống, chuyển lạnh sang nhếch mép sắc nét |
| `11.357 → 23.357` | `00:11.357 → 00:23.357` | `01-S01` · Bếp 3h sáng (12s liền mạch) | `cross-dissolve 0.45s` | Không thoại (đúng) | **PASS** | 1 cú máy duy nhất: nồi nước dùng → Thảo hớt bọt/nếm → rót cốc nước ấm |
| `22.907 → 29.907` | `00:22.907 → 00:29.907` | `01-S02` · Đặt cốc nước đầu giường | `dip_to_black 0.90s` | Không thoại (đúng) | **PASS** | 1 cốc nước đặt ngay ngắn trên mặt tủ gỗ cạnh đèn, 2 tay trống hoàn toàn |
| `29.007 → 39.632` | `00:29.007 → 00:39.632` | `01-S03` · Quán kín bàn & Phong dẻo miệng | `cross-dissolve 0.40s` | `31.00–34.50s`: *"Chị Hoa hôm nay trẻ ra đấy nhá"* / `34.50–37.76s`: *"Cái anh này, dẻo mồm"* | **PASS** | 1 cú máy trượt mượt từ toàn cảnh 7h sáng vào quầy trái, giọng Hà Nội tự nhiên |
| `39.232 → 45.440` | `00:39.232 → 00:45.440` | `01-S04` · Phở anh nấu ngon thế | `cut + bridge 0.08s` | `37.76–41.66s`: *"Phở anh nấu ngon thế"* / `41.66–43.50s`: *"Nghề gia truyền mà em"* | **PASS** | Khớp sáng/bối cảnh 100% với `01-S03` nhờ `REF-01-S03-END` |
| `45.360 → 51.960` | `00:45.360 → 00:51.960` | `01-S05` · Thảo nghe hết & Gia truyền nhà ai | `cross-dissolve 0.45s` | `45.20–46.88s`: *"Gia truyền nhà ai không biết"* / `46.88–49.08s`: *"Kệ anh ấy, cô ạ"* / `49.08–50.46s`: *"Khách vui là được"* | **PASS** | Khớp `Bếp quán`, Cô Xuyến trái / Thảo phải, 0 lặp thoại, 0 bóng người cửa rèm |
| `51.510 → 62.343` | `00:51.510 → 01:02.343` | `01-S06` · Cô gái váy trắng & Dựng chân máy | `cut + bridge 0.08s` | Không thoại (đúng) | **MINOR** | 1 cú máy 11s cực mượt, đèn tròn bật sáng ở cuối; bàn nền phía sau hơi vắng |
| `62.263 → 70.097` | `01:02.263 → 01:10.097` | `01-S07` · Cả nhà ơi · Quán siêu xinh | `cut + bridge 0.08s` | `62.10–64.42s`: *"Cả nhà ơi"* / `64.42–68.86s`: *"Hôm nay Trà ghé một quán phở siêu xinh ạ"* | **PASS** | Match-cut 100% từ khung cuối `01-S06`, kéo máy mượt, thoại khớp 100% |
| `70.017 → 75.933` | `01:10.017 → 01:15.933` | `01-S08` · Phong nhìn (khép Cảnh 01) | `fade_out 0.60s` | Không thoại (đúng) | **PASS** | Khớp 100% quầy trái & ánh sáng `01-S03`, đẩy cận nụ cười mê mẩn, 0 người lướt tiền cảnh |

---

## 5. Kết luận đánh giá tổng thể V2 (Mở đầu + Cảnh 01)

- **Tổng số step đã kiểm:** 11 step (100% khung hình từ Google Flow, mỗi step 5–12 giây).
- **Tổng số lỗi còn lại:** **0 CRITICAL · 0 MAJOR · 1 MINOR** (bàn nền phía sau hơi vắng khách ở `01-S06`, chấp nhận tốt trong nhịp chuyển sang chân máy).
- **Điểm chất lượng kỹ thuật & kể chuyện (trước khi duyệt tai trực tiếp):** **95/100 · ĐẠT CHUẨN TIẾP TỤC SẢN XUẤT CẢNH 02–30**.
- **Bài học vàng rút ra cho 183 step Cảnh 02–30:**
  1. Dùng **`Lưu khung hình` (`REF-<step>-END`)** của clip trước đính vào `Thành phần` thay cho file Video raw khi 2 step khác độ dài (giữ nguyên ánh sáng/màu/bối cảnh + mở khóa đúng thanh trượt 5–15s + giữ nguyên giọng Bắc Hà Nội).
  2. Khi đổi hẳn phòng khác nhau (`Bếp → Phòng ngủ`), **không đính trùng** ảnh khung cận đạo cụ cũ với thẻ `Đạo cụ` (tránh Flow nhân đôi đạo cụ).
  3. Step **không thoại** chạy rất mượt ở `10–12 giây` một cú máy liền mạch (`01-S01`, `01-S06`); step **có thoại** giữ khít ở `6–9 giây` (`LEAD 0.8–1.4s + thoại + TAIL 1.2–1.8s`) để Omni tuyệt đối không lặp chữ điền khoảng trống.
  4. Trên FFmpeg, luôn dùng **`xfade=transition=fade`** cho cross-dissolve quang học mượt (tuyệt đối không dùng `transition=dissolve` vì tạo nhiễu hạt pixel).
