# Bộ Luật Tình Tiết Đời Thực & Khóa Giọng Theo Tuổi (Google Flow)

Tài liệu tham chiếu đi kèm `flow-lam-phim/SKILL.md`, tổng hợp trực tiếp từ các vòng thử nghiệm thực tế trên `Omni 1.2 Flash` (`hop-banh-quy-cua-me`, `cai-ket-cho-tieu-tam`, `bat-com-cho-me`).

---

## 1. Bảng lỗi "giả" đã gặp thật & Cách viết prompt để lên hình THẬT 100%

| # | Lỗi "giả" gặp trên Flow | Nguyên nhân trong prompt / khung nối | Cách viết chuẩn để nhìn THẬT như phim điện ảnh |
|---|---|---|---|
| 1 | **Nhân vật đi thẳng về phía cửa sổ có chấn song như thể đó là cửa ra vào** (gặp ở `clip-03`) | Khung tham chiếu có cửa sổ lớn phía sau; prompt viết mơ hồ *"walk toward the ward door"* mà không chỉ rõ cửa nằm ở phía nào. | Khóa rõ bố cục phòng trong `[LOCATION]` và `[TIMELINE]`: *"the ward's wooden doorway is off-screen to the RIGHT foreground; behind the beds is a barred window — exiting characters turn and walk OFF-SCREEN RIGHT toward the corridor doorway, NEVER walking toward the back window."* |
| 2 | **Đặt phong bì / đồ vật trực tiếp lên chăn hoặc bụng người bệnh** (gặp ở `clip-03`) | Trong khung tham chiếu chưa có tủ đầu giường rõ ràng nên Omni đặt luôn lên chăn. | Luôn mô tả rõ vị trí tủ đầu giường trong `[LOCATION]` và Shot 1: *"a worn wooden bedside cabinet stands clearly visible right between the head of the bed and @ChiKim, holding a red-cased thermos and a ceramic mug; @ChiKim sets the plain white envelope flat onto the wooden cabinet top (NEVER onto the bedsheet or patient)."* |
| 3 | **Giọng người A tràn qua mốc cắt sang cận mặt người B đang mấp máy môi** (gặp ở `clip-02` giây 5–6s) | Lượt thoại Shot 1 dài 21 âm tiết, nói quá 5,0 s tràn sang Shot 2 cận mặt bà cụ đang mấp máy môi im lặng. | Tính đúng số âm tiết để thoại **dứt trước mốc cắt ≥ 0,5 s**: Shot 1 dài 5 s → Turn 1 chỉ **12–14 âm tiết** (`0.4–4.2s`), dành `4.2–5.0s` người nói ngậm miệng hẳn rồi mới cắt sang Shot 2 ở `5.0s`. |
| 4 | **Nhân vật từ clip trước đứng đơ như tượng rồi đột ngột biến mất/biến thành người khác** (gặp ở `clip-03` khi nối khung có Nghĩa) | Khung `Lưu khung hình` của Clip 2 có Nghĩa đứng bên phải, sang Clip 3 lại không nhắc Nghĩa trong `[CHARACTERS]`. | **Cách 1 (tốt nhất):** Lưu khung hình ở giây chỉ có bối cảnh + người bệnh (hoặc người tiếp tục xuất hiện). **Cách 2:** Nếu khung lưu buộc phải có người cũ, ghi rõ ở `0–1s` người đó đang lùi bước ra khỏi khung bên phải để nhường chỗ cho người mới bước vào — tuyệt đối không bỏ mặc họ đứng đơ. |
| 5 | **Bàn tay người bệnh ngửa cứng đờ như tượng suốt 2–3 clip liên tiếp** (gặp ở `clip-02` → `clip-03`) | Prompt ghi *"LEFT hand rests open on the sheet"* khiến Omni vẽ bàn tay ngửa cứng và khung nối khóa luôn tư thế đó. | Tả tư thế nằm thật tự nhiên: *"her limp right arm with the taped IV cannula rests flat and heavy along her side on the white blanket; her left arm rests relaxed under or lightly folded across the edge of the cotton sheet, fingers naturally curved, never held stiffly palm-up."* |
| 6 | **Vật thể rơi nảy như bóng cao su / dịch chuyển tức thời sang cảnh sau** (gặp ở `clip-01`: quả bưởi rơi ngay sát hộp bánh rồi xuất hiện trong cửa bếp) | Gộp cú rơi bưởi (hình ảnh ẩn dụ) vào sát góc hộp bánh và để bưởi lăn tiếp vào cảnh bếp không đúng địa lý. | Tách rạch ròi địa lý thực tế: sân gạch có khoảng đất/bậc thềm rộng dưới tán cây bưởi (không có hộp bánh cạnh đó); quả bưởi rơi nặng xuống nền gạch 1 tiếng *"bịch"* trầm rồi lăn chậm vài vòng và dừng hẳn ngoài sân (`heavy dull thud, low realistic bounce of only a few centimetres, rolling slowly to a stop on the bricks`); trong bếp chỉ nghe tiếng động ngoài sân + tiếng sào tre đổ, KHÔNG cho quả bưởi xuất hiện trong bếp. |
| 7 | **Hộp bánh quy sắt bị vẽ hình bánh quy màu cam kiểu hoạt hình** (gặp ở `clip-01`) | Nhắc chữ *"biscuit tin"* khiến Omni tự vẽ hình bánh quy in trên vỏ hộp. | Đính ảnh đạo cụ `Đạo cụ · Hộp kim chỉ` và mô tả bằng chất liệu thật thay vì nhãn hiệu: *"an old round faded blue-painted tin box with chipped rusted edges, completely plain solid blue metal lid and sides with NO cookie illustrations, NO pictures, NO patterns, NO text."* |
| 8 | **Diễn xuất nhăn mặt quá lố, trợn mắt, vung tay kiểu sân khấu** (gặp nhẹ ở `clip-03` Tài nhăn mặt ở `00:05`) | Dùng từ mạnh (*frowning hard, waving dismissively, glaring fiercely*) khiến Omni diễn cường điệu. | Luôn khóa phong cách phim tài liệu / điện ảnh tiết chế: *"restrained everyday Vietnamese realism, subtle micro-expressions: a brief tired glance at the watch, flat matter-of-fact tone, minimal hand gestures, zero theatrical grimacing or exaggerated brow furrowing."* |
| 9 | **In đè chữ tag `@BaHau 72 years old` lên góc khung hình** (gặp ở `clip-03 v1`) | Khi có nhiều ảnh tham chiếu + ghi `@Tag = Name, 72`, đôi khi Omni vẽ tag thành chữ chú thích. | Luôn thêm vào `[AVOID]`: `character tag overlays, @-mentions, age labels, subtitles, captions, on-screen text of any kind`. |

---

## 2. Chi tiết môi trường đời thực Việt Nam (để khung hình có "mùi đời thật")

Đừng để bối cảnh trống trơn như phim trường sạch bóng. Mỗi địa điểm cài 2–3 chi tiết đời thường tự nhiên (không lộn xộn):

- **Bệnh viện huyện (Miền Bắc):** tường xanh nhạt hơi bong vữa sát chân tường, giường sắt sơn xám/trắng cũ, ga trắng nhàu nhẹ do người nằm, cột truyền dịch inox có túi dịch trong suốt chảy từng giọt chậm, tủ đầu giường gỗ/inox cũ có phích nước Rạng Đông vỏ đỏ (không chữ đọc được) + cốc sứ + cuộn giấy vệ sinh, đôi dép nhựa xếp gọn dưới gầm giường, ánh sáng tuýp huỳnh quang trộn ánh sáng ngày xám qua cửa sổ song sắt.
- **Nhà ba gian quê ven sông Hồng:** bậc thềm gạch đỏ rêu nhẹ ở khe gạch, cột gỗ lim lên màu nâu sẫm, phích nước, ghế đẩu tre mộc, ấm nhôm bám muội ở bếp củi, rổ tre đan đựng rau muống/rau cải, tiếng gà gáy xa và chim sẻ buổi sáng sớm.
- **Tiệm vàng / Spa / Ô tô (người giàu thành phố):** ánh sáng sáng lạnh hơn nhà quê nhưng vẫn giữ độ thật tự nhiên (phản chiếu nhẹ trên kính tủ vàng, nội thất xe hơi tối màu có ánh sáng đường phố lướt qua kính, không biển hiệu chữ đọc được trong khung).

---

## 3. Bảng chuẩn giọng theo độ tuổi trên Google Flow (Tiếng Việt giọng Bắc Hà Nội)

Khi thiết lập nhân vật mới trên Google Flow (`Nhân vật → Chọn giọng nói → Tuỳ chỉnh đặc điểm giọng nói`) và trong `[AUDIO]` của prompt:

| Nhóm tuổi & Vai | Preset gợi ý trên Flow | Mẫu mô tả «Tuỳ chỉnh đặc điểm giọng nói» (chuẩn tiếng Anh cho Flow) | Tốc độ nền (`rate`) |
|---|---|---|---|
| **Trẻ em (7–11 tuổi)** | `Leda` (bé gái) / `Fenrir` (bé trai) | `Vietnamese child of [AGE], high clear innocent child voice, bright earnest natural phrasing, Northern Hà Nội accent.` | `3.6–3.8` âm tiết/s |
| **Thanh niên / Nữ trẻ (20–32 tuổi, hiền/chân thật)** | `Sulafat` / `Vindemiatrix` | `Young Vietnamese woman of [AGE], soft clear warm mezzo voice, gentle steady heartfelt tone, never sharp, Northern Hà Nội accent.` | `3.6–3.8` âm tiết/s |
| **Nữ trẻ sắc sảo / phản diện trẻ (22–32 tuổi)** | `Autonoe` / `Zephyr` | `Young Vietnamese woman of [AGE], bright high-mid voice with a sharp coy edge, fast clipped cadence, Northern Hà Nội accent.` | `3.8–4.0` âm tiết/s |
| **Nam trẻ lao động / hiền (28–36 tuổi)** | `Achird` / `Algieba` | `Vietnamese man of [AGE], quiet low husky baritone, humble plain restrained delivery, short sentences, Northern Hà Nội accent.` | `3.6` âm tiết/s |
| **Nam trẻ lanh lợi / cò / mưu mẹo (28–38 tuổi)** | `Puck` | `Vietnamese man of [AGE], fast smooth slick tenor, eager calculating everyday tone, Northern Hà Nội accent.` | `4.0` âm tiết/s |
| **Phụ nữ trung niên dịu / giả tạo (36–45 tuổi)** | `Achernar` | `Vietnamese woman of [AGE], very soft sweet calm voice, slow overly polite smooth tone, never raised, Northern Hà Nội accent.` | `3.4–3.6` âm tiết/s |
| **Phụ nữ trung niên sắc / tính toán (42–52 tuổi)** | `Kore` / `Zephyr` | `Middle-aged Vietnamese woman of [AGE], firm brisk sharp alto, mature calculating precise articulation, Northern Hà Nội accent.` | `3.8` âm tiết/s |
| **Nam trung niên quyền uy / gia trưởng (42–55 tuổi)** | `Alnilam` / `Orus` | `Middle-aged Vietnamese man of [AGE], loud heavy deep baritone, self-important commanding patronizing tone, Northern Hà Nội accent.` | `3.8` âm tiết/s |
| **Nam trung niên nhu nhược / ít nói (38–48 tuổi)** | `Schedar` | `Vietnamese man of [AGE], soft thin hesitant tenor, timid quiet nervous tone that trails off, Northern Hà Nội accent.` | `3.4` âm tiết/s |
| **Bà hàng xóm / Phụ nữ quê đứng tuổi (55–65 tuổi)** | `Pulcherrima` / `Gacrux` | `Older Vietnamese village woman of [AGE], raspy loud folksy mature voice, quick teasing rural Northern Hà Nội accent.` | `3.8` âm tiết/s |
| **Người già / Ông bà cụ (68–80 tuổi)** | `Gacrux` (bà cụ) / `Algenib` hoặc `Charon` (ông cụ) | `Old Vietnamese grandmother/grandfather of [AGE], thin slightly raspy weathered elderly voice with a gentle tremble, slow plain unhurried cadence, warm Northern Hà Nội rural accent.` | `3.0–3.4` âm tiết/s |

### Quy tắc toán học chốt thời lượng thoại (tránh tràn tiếng sang shot sau)
- Tính tổng âm tiết tiếng Việt của từng lượt thoại:
  - Nhịp **chậm (`slow`)**: `thời_gian ≈ số_âm_tiết / 3.0` giây
  - Nhịp **vừa (`normal`)**: `thời_gian ≈ số_âm_tiết / 3.6` giây
  - Nhịp **nhanh (`fast`)**: `thời_gian ≈ số_âm_tiết / 4.2` giây
- **Bắt buộc:** `start + thời_gian ≤ mốc_cắt_shot - 0.5s`.
  - Ví dụ Shot 1 cắt ở `5.0s`, bắt đầu nói ở `0.4s` → tối đa còn `4.1s` → chỉ viết tối đa **12–14 âm tiết** (vừa) hoặc **10–12 âm tiết** (chậm). Tuyệt đối không nhồi 20–22 âm tiết vào shot 5 giây!
