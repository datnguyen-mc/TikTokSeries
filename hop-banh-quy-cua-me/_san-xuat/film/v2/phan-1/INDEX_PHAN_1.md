# Kịch Bản Sản Xuất Phần 1 (ĐÙN) · 24 Clip × 15 Giây (Google Flow `Omni 1.2 Flash`)

- **Phim:** *Hộp Bánh Quy Của Mẹ* — Phần 1 (Cảnh 01 → Cảnh 06)
- **Thời lượng thô:** `24 clip × 15 giây = 6 phút 00 giây` (khi dựng chuyển cảnh `fadeblack`/`fade` 0,35–0,45 s còn ~`5 phút 50 giây`, **không chèn title/chữ**).
- **Chuẩn áp dụng:** Skill [`flow-lam-phim`](../../../../.agents/skills/flow-lam-phim/SKILL.md) — **100% quy định rõ từng giây `Second 1 (0–1s)` → `Second 15 (14–15s)`**, khóa tường minh **bối cảnh + nhân vật + trang phục theo từng bối cảnh ở từng Shot**, khóa móc nối đầu–cuối liên cảnh **`Incoming handoff` / `Outgoing handoff` (`14–15s` clip trước → `0–1s` clip sau)**, nối khung hình gốc bằng **`Lưu khung hình`**, giọng khóa theo độ tuổi Bắc Hà Nội, dứt thoại sạch trước mọi mốc cắt ≥ 0,5 s.
- **Kiểm định tự động (`check_v2_prompt.py`):** **24/24 `PASS` (`errors=0`, `warns=0`)** · Demo 45s đối chiếu thực tế (`P1-01` → `P1-03`): [Hop_Banh_Quy_Cua_Me_v2_Demo45s.mp4](../../../phim/test-1phut/Hop_Banh_Quy_Cua_Me_v2_Demo45s.mp4).

---

## 1. Gói Test 1 Phút (4 Clip = 60 Giây) Để View Duyệt Trước Khi Chạy Full

Anh có thể chạy thử trước **4 clip (1 phút)** trên Google Flow (`Omni 1.2 Flash`, `16:9`, `720p`, `15 giây`, `x2`), xem trực tiếp rồi chốt sản xuất toàn bộ:

- **Gói A (Khuyên dùng — 1 phút mở đầu phim thật, trọn Cảnh 01):** `P1-01` → `P1-02` → `P1-03` → `P1-04`
  - Nội dung: Hộp bánh quy kim chỉ (`Bà Hậu 72t` & `Nết 30t`) → Nghĩa mười ngón tay đen dầu & Tài kêu bận (`Nghĩa 34t` & `Tài 45t`) → Hái bưởi choáng váng & quả bưởi rơi thật → Tiếng gọi đầu ngõ & Nghĩa chạy về.
  - Chỉ cần kiểm tra trước 4 thẻ nhân vật có sẵn trên Flow: `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Nghĩa · Áo bảo hộ xanh`, `Tài · Vest xám`.
- **Gói B (Test trực tiếp chuỗi nối khung giường bệnh viện 1 phút):** `P1-05` → `P1-09` → `P1-11` → `P1-13`
  - Test trọn chuỗi `Lưu khung hình` 4 clip liên tiếp trên cùng 1 giường bệnh viện (y tá báo tai biến → Nết quy ước nắm tay 1 cái → Kim đặt phong bì lên tủ gỗ/ghi sổ & Ngoan đặt lọ dầu gió → Kim rời phòng về cửa hành lang phải & nước mắt lăn trên gối).

> **Khóa giọng theo độ tuổi trên Google Flow:** Xem đủ 11 thẻ tại [`VOICES_BY_AGE.md`](../VOICES_BY_AGE.md) (điền ô `Tuỳ chỉnh đặc điểm giọng nói` trên Flow để khóa đủ 3 lớp).

---

## 2. Sơ Đồ Nối Khung Hình (`Lưu khung hình`) Của Phần 1

Chỉ dùng khung **sạch** (không có nhân vật sắp biến mất đứng đơ, tư thế tay tự nhiên) bằng nút **`Lưu khung hình`** trong trình sửa `/edit/...` của Google Flow:

1. **Chuỗi Phòng Bệnh Viện (khóa chặt giường đầu trái sau, tủ đầu giường gỗ phích đỏ, cửa hành lang mép phải):**
   - `P1-05` (mở khóa phòng bệnh; cả y tá lẫn Nghĩa đều bước hẳn ra khỏi mép phải ở `13.9–14.5s` → **lưu khung trống sạch 100% ở `14.5–15.0s`** chỉ còn bà Hậu trên giường + tủ gỗ phích đỏ + ghế đẩu trống) → đính vào **`P1-09`** (quy ước nắm tay 1 cái) **VÀ `P1-11`** (Kim đặt phong bì lên tủ gỗ, Ngoan đặt dầu gió).
   - `P1-09` (lưu khung sạch có Nết ngồi bên giường) → đính vào **`P1-10`** (Diễm bước vào che mũi/chụp ảnh, Nết lùi ra hé cửa sổ).
   - `P1-11` (Ngoan bước hẳn khỏi mép phải ở `12.5s` → **lưu khung sạch `12.5–13.0s`** có đủ giường + tủ gỗ đã đặt phong bì trắng & lọ dầu gió xanh) → đính vào **`P1-13`** (Kim rời mép phải & giọt nước mắt trên gối).
   - `P1-12` (góc chân giường/mép phải với Nghĩa, Tài, Diễm) dùng trực tiếp ảnh bối cảnh gốc **`Bối cảnh · Phòng bệnh viện huyện`** (không đính khung lưu đầu giường từ `P1-11`).
2. **Chuỗi Hành Lang Viện · Ba Cuộc Gọi (2 clip):**
   - `P1-06` (lưu khung hành lang tường xanh cuối Shot 3/4) → đính vào `P1-07`.
3. **Chuỗi Hành Lang Viện · Ngày Ra Viện (4 clip):**
   - **`P1-14`, `P1-15`, `P1-16`** đều dùng trực tiếp ảnh bối cảnh gốc **`Bối cảnh · Hành lang bệnh viện huyện`** (chống lỗi dính/bốc hơi nhân vật cũ giữa các nhóm bác sĩ/Diễm/Kim → Ngoan/Lộc/Tài → bà Hậu ngồi xe lăn).
   - `P1-16` (xe lăn rẽ khuất hẳn góc thoát ở `14.3s` → **lưu khung hành lang trống 100% ở `14.5–15.0s`**) → đính vào **`P1-17`** (Kim & Tài chốt xong việc bước ra bãi xe).
4. **Chuỗi Buồng Ngủ Nhà Bà Hậu (2 clip):**
   - `P1-18` (mở khóa buồng ngủ đèn vàng ấm, lưu khung sạch) → đính vào `P1-21`.
5. **Chuỗi Quán Nước Bà Xoan (2 clip):**
   - `P1-22` (mở khóa quán nước & bản đồ trải trên bàn gỗ, lưu khung sạch) → đính vào `P1-23`.

---

## 3. Bảng Điều Phối 24 Clip Phần 1 (`0:00 → 6:00`)

| Clip | Thời gian | Cảnh & Tên đoạn | File Prompt | Thẻ `Thành phần` đính trên Flow (Nhân vật · Bối cảnh · Đạo cụ) | Nối khung (`Lưu khung hình`) | Gài – Trả & Continuity | QC tự động |
|---|---|---|---|---|---|---|---|
| **P1-01** ★ | `0:00–0:15` | **01 · Hộp kim chỉ bậc thềm** | [`P1-01.txt`](./P1-01.txt) | `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Hiên nhà bà Hậu`, `Đạo cụ · Hộp kim chỉ` | Khởi tạo mới | Gài #1 hộp kim chỉ & *"Nhà nào chả thế, Nết ạ. Hộp quý mẹ cất chỗ khác rồi."* (khóa tên Nết trong 12s đầu); vá áo sơ mi lao động xám dự phòng (tránh dịch chuyển áo bò xanh sang P1-02); sáng cuối thu se lạnh | `PASS (0/0)` |
| **P1-02** ★ | `0:15–0:30` | **01 · Tay đen dầu & Gọi Tài** | [`P1-02.txt`](./P1-02.txt) | `Nghĩa · Áo bảo hộ xanh`, `Bà Hậu · Áo cánh nâu, có khuyên`, `Tài · Vest xám`, `Bối cảnh · Chỗ sửa xe đầu ngõ`, `Bối cảnh · Hiên nhà bà Hậu`, `Bối cảnh · Nội thất ô tô của Tài` | Khởi tạo mới | Gài #3 mười ngón tay đen dầu; dựng xe máy xanh sẫm + hòm đồ nghề đỏ gọn một bên lán đầu ngõ; bà Hậu gọi *"Nghĩa ơi, mẹ gọi anh Tài về nhé"*; Gài #24 *"cuối năm giỗ bố, con về ăn cơm nhé — con bận lắm"* | `PASS (0/0)` |
| **P1-03** ★ | `0:30–0:45` | **01 · Quả bưởi phần chúng nó** | [`P1-03.txt`](./P1-03.txt) | `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Vườn sau và cây bưởi`, `Bối cảnh · Hiên nhà bà Hậu` | Khớp nắng sớm P1-01 | Gài #18 góc vườn sân cạnh cây bưởi (khớp P1-04); sào tre móc cuống bưởi tuột đập gạch khi choáng khiến quả bưởi rơi thật; Shot 3 **cận macro 100mm sát đất** bưởi lăn chạm gấu quần đen bà Hậu; Shot 4 Nết ở **bậc thềm hiên tường vôi vàng** nghe tiếng sào đập + bưởi rơi, nhìn phải thấy rõ bà Hậu gục bồn gạch | `PASS (0/0)` |
| **P1-04** ★ | `0:45–1:00` | **01 · Tiếng gọi đầu ngõ** | [`P1-04.txt`](./P1-04.txt) | `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Nghĩa · Áo bảo hộ xanh`, `Bối cảnh · Sân gạch nhà bà Hậu`, `Bối cảnh · Chỗ sửa xe đầu ngõ` | Khớp sân gạch P1-03 | Kết 1 phút đầu kịch tính: Nết gọi *"Anh Nghĩa ơi! Vào ngay đi anh!"*, bà Hậu mắt mở môi run im lặng, Nghĩa bỏ săm tại lán sửa xe đầu ngõ (có xe máy xanh + hòm đỏ) chạy vào cổng | `PASS (0/0)` |
| **P1-05** | `1:00–1:15` | **02 · Tai biến nhẹ, chưa nói được** | [`P1-05.txt`](./P1-05.txt) | `Bà Hậu · Áo bệnh nhân`, `Nghĩa · Áo bảo hộ xanh`, `Bối cảnh · Phòng bệnh viện huyện` | **Lưu khung trống sạch `14.5–15.0s`** | Khóa hướng đầu giường áp tường trái sau (tay phải yếu + dây truyền phía ngoài trái, tay trái khỏe phía lối đi gần ghế); y tá báo *"Bà qua cơn rồi… lo tiền thuốc sớm nhé"*; cả y tá & Nghĩa rời hẳn mép phải chừa khung sạch 100% | `PASS (0/0)` |
| **P1-06** | `1:15–1:30` | **02 · Gọi chị cả sau quầy vàng** | [`P1-06.txt`](./P1-06.txt) | `Nghĩa · Áo bảo hộ xanh`, `Kim · Bộ lụa tím`, `Bối cảnh · Hành lang bệnh viện huyện`, `Bối cảnh · Hiệu vàng của Kim`, `Đạo cụ · Sổ bìa đen của Kim` | **Lưu khung hành lang (Shot 3/4)** | Kim đùn trách nhiệm sau quầy vàng không chữ, mắt liếc xuống sổ bìa đen: *"Chị là con gái đi lấy chồng rồi. Việc này của trưởng nam."* | `PASS (0/0)` |
| **P1-07** | `1:30–1:45` | **02 · Gọi anh cả & chị dâu thứ** | [`P1-07.txt`](./P1-07.txt) | `Nghĩa · Áo bảo hộ xanh`, `Tài · Vest xám`, `Ngoan · Bộ lam nhạt`, `Bối cảnh · Nội thất ô tô của Tài`, `Bối cảnh · Phòng khách nhà Ngoan`, **Khung đã lưu từ P1-06** | Đính khung P1-06 | Tài bận việc; điện thoại trên bàn trà nhà Ngoan sáng rung mới nhấc máy (rõ cuộc gọi mới): *"Alo, chú Nghĩa à? Anh Lộc bận, chị cầu an cho mẹ."* (căn hộ sạch, không tượng/bàn thờ) | `PASS (0/0)` |
| **P1-08** | `1:45–2:00` | **02 · Bán xe máy — Mẹ chỉ có một** | [`P1-08.txt`](./P1-08.txt) | `Nghĩa · Áo bảo hộ xanh`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Sân gửi xe bệnh viện`, `Đạo cụ · Xe máy cũ của Nghĩa` | Khởi tạo mới | **Continuity cứng:** Nghĩa giao chìa khóa + đăng ký xe, nhận **bọc giấy nâu kraft** (tách hẳn phong bì trắng của Kim ở P1-11); *"Tôi gửi đủ tiền thuốc cho bà"* — *"Xe mua lại được. Mẹ thì chỉ có một."* | `PASS (0/0)` |
| **P1-09** | `2:00–2:15` | **02 · Quy ước siết tay một cái** | [`P1-09.txt`](./P1-09.txt) | `Bà Hậu · Áo bệnh nhân`, `Nết · Sơ mi hoa nhí`, **Khung trống `14.5–15s` từ P1-05** | Đính P1-05 (`14.5–15s`) · **Lưu khung cho P1-10** | **Gài #2 (logic Có/Không chặt chẽ):** *"Có nắm một cái, không hai cái. Mẹ nghe con nói không?"* — cận 2 bàn tay (tay trái bà Hậu bóp 1 cái, im lặng 5s) | `PASS (0/0)` |
| **P1-10** | `2:15–2:30` | **03 · Khăn giấy che mũi & Chụp ảnh** | [`P1-10.txt`](./P1-10.txt) | `Diễm · Váy đỏ đô`, `Bà Hậu · Áo bệnh nhân`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Hành lang bệnh viện huyện`, **Khung đã lưu từ P1-09** | Đính khung P1-09 | **Gài #7:** Shot 1 chỉ quay đôi giày cao gót đỏ của Diễm; Shot 2 Nết gật đầu lùi ra sau hé cửa sổ; chụp selfie xong tắt nụ cười ngay lập tức; cấm hạ kính râm che mắt | `PASS (0/0)` |
| **P1-11** | `2:30–2:45` | **03 · Phong bì tủ gỗ, Sổ đen & Dầu gió** | [`P1-11.txt`](./P1-11.txt) | `Bà Hậu · Áo bệnh nhân`, `Kim · Bộ lụa tím`, `Ngoan · Bộ lam nhạt`, `Đạo cụ · Phong bì`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung trống `14.5–15s` từ P1-05** | Đính P1-05 (`14.5–15s`) · **Lưu khung sạch `12.5–13.0s`** | **Gài #4:** Kim đặt phong bì trắng lên **tủ đầu giường gỗ**, liếc nhẹ sang người nhà khi ghi sổ đen; Ngoan đặt dầu gió rồi rời hẳn mép phải ở `12.5s` chừa khung sạch giường + tủ cho P1-13 | `PASS (0/0)` |
| **P1-12** | `2:45–3:00` | **03 · Bàn tay đen dầu không ai bắt** | [`P1-12.txt`](./P1-12.txt) | `Nghĩa · Áo bảo hộ xanh`, `Tài · Vest xám`, `Diễm · Váy đỏ đô`, `Bối cảnh · Phòng bệnh viện huyện` | Dùng bối cảnh phòng bệnh gốc | **Gài #3:** Nghĩa vừa từ hành lang vào cầm túi thuốc giấy trắng; Tài không bắt bàn tay đen dầu: *"Mười phút thôi, anh với Diễm còn bận. Chú ở nhà lo đi."* (khóa tên & hôn nhân Diễm–Tài); Diễm mỉa *"Chăm kiểu gì mà để mẹ ra thế này?"* | `PASS (0/0)` |
| **P1-13** | `3:00–3:15` | **03 · Mười phút rồi về & Nước mắt gối** | [`P1-13.txt`](./P1-13.txt) | `Nết · Sơ mi hoa nhí`, `Kim · Bộ lụa tím`, `Bà Hậu · Áo bệnh nhân`, **Khung sạch `12.5–13.0s` từ P1-11** | Đính khung P1-11 (`12.5–13.0s`) | Shot 1 rõ tiếng bước Nghĩa ra tiễn Tài & Diễm; Kim rời phòng ra **mép phải phía cửa hành lang**; nước mắt bà Hậu chảy im lặng xuống gối trắng | `PASS (0/0)` |
| **P1-14** | `3:15–3:30` | **04 · Tầng mười tám & Bố mẹ chồng** | [`P1-14.txt`](./P1-14.txt) | `Nghĩa · Áo bảo hộ xanh`, `Diễm · Váy đỏ đô`, `Kim · Bộ lụa tím`, `Bối cảnh · Hành lang bệnh viện huyện`, `Đạo cụ · Sổ bìa đen của Kim` | Dùng bối cảnh hành lang gốc | Bác sĩ dặn chăm cả ngày; **Gài #6** Diễm *"tầng mười tám, bà đi lại sao được"* (cấm hạ kính râm); Kim ôm sổ bìa đen *"còn bố mẹ chồng"* | `PASS (0/0)` |
| **P1-15** | `3:30–3:45` | **04 · Nhà em chật & Chú có hiếu mà** | [`P1-15.txt`](./P1-15.txt) | `Ngoan · Bộ lam nhạt`, `Lộc · Sơ mi kẻ`, `Tài · Vest xám`, `Bối cảnh · Hành lang bệnh viện huyện` | Dùng bối cảnh hành lang gốc | Ngoan khóa tên chồng ngay lần đầu Lộc lên hình: *"Nhà em với anh Lộc chật lắm, sợ mẹ không yên ạ."*; **Gài #5** Tài *"Chú có hiếu mà"*; **Gài #12** Lộc hé miệng rồi ngậm lại dưới ánh mắt vợ | `PASS (0/0)` |
| **P1-16** | `3:45–4:00` | **04 · Mỗi nhà góp một phần — Mẹ nghe hết** | [`P1-16.txt`](./P1-16.txt) | `Kim · Bộ lụa tím`, `Bà Hậu · Áo cánh nâu, có khuyên`, `Nghĩa · Áo bảo hộ xanh`, `Đạo cụ · Sổ bìa đen của Kim`, `Đạo cụ · Xe lăn`, `Bối cảnh · Hành lang bệnh viện huyện` | Dùng bối cảnh gốc · **Lưu khung trống `14.5–15.0s`** | **Gài #8** Kim đeo túi da đen ghi sổ; bà Hậu áo cánh nâu ngồi xe lăn (treo túi vải đựng phích đỏ sau tay đẩy); Nghĩa quỳ cài quai hậu dép & đặt chân lên gác chân: *"Nết gọi xe rồi, con đưa mẹ về"*; xe lăn rẽ khuất hẳn ở `14.3s` | `PASS (0/0)` |
| **P1-17** | `4:00–4:15` | **04 · Thế là xong việc nhé** | [`P1-17.txt`](./P1-17.txt) | `Kim · Bộ lụa tím`, `Tài · Vest xám`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung trống `14.5–15.0s` từ P1-16** | Đính khung P1-16 (`14.5–15.0s`) | Kim cất sổ đen, Tài xoay chìa khóa ô tô chuẩn vai vế với chị cả: *"Đúng rồi chị, chú út ở nhà lo là chuẩn nhất."*; bước ra theo vợ/chồng đã đi trước ra bãi xe | `PASS (0/0)` |
| **P1-18** | `4:15–4:30` | **05 · Bón cháo, bóp tay phải & Tiếng "Ư…"** | [`P1-18.txt`](./P1-18.txt) | `Nết · Sơ mi hoa nhí`, `Bà Hậu · Áo cánh nâu, có khuyên`, `Bối cảnh · Giường bà Hậu` | **Lưu khung buồng mẹ đèn vàng ấm** | Khóa hướng giường đầu trái sau; thổi cháo im `0–0.6s` rồi mới nói (`0.7–3.8s`) + bón + lau miệng; bóp tay **PHẢI** yếu; tập nói *"Nết"* → bà bật ra 1 âm *"Ư…"* | `PASS (0/0)` |
| **P1-19** | `4:30–4:45` | **05 · Sửa xe rạng sáng & Xe đạp hòm đồ nghề** | [`P1-19.txt`](./P1-19.txt) | `Nghĩa · Áo bảo hộ xanh`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Hiên nhà bà Hậu`, `Bối cảnh · Cổng và ngõ`, `Đạo cụ · Xe đạp chở hòm đồ nghề` | Khởi tạo mới | **Continuity cứng:** ánh rạng sáng xanh dịu + bóng vàng hiên nhà (vặn ốc trục bánh bằng cờ-lê thép); Nết buộc bình nước chè: *"Anh đạp xe xa, trưa về sớm nhé"* | `PASS (0/0)` |
| **P1-20** | `4:45–5:00` | **05 · Tài, Lộc, Kim — Còn mỗi Nghĩa** | [`P1-20.txt`](./P1-20.txt) | `Bà Xoan · Áo bà ba hoa`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Sân gạch nhà bà Hậu` | Khởi tạo mới | **Gài #25 (câu viral đinh của phim):** *"Bà ấy đẻ được Tài, được Lộc, được cả Kim. Lúc ốm thì còn mỗi Nghĩa."* | `PASS (0/0)` |
| **P1-21** | `5:00–5:15` | **05 · Con mồ côi sớm & Vuốt tóc con dâu** | [`P1-21.txt`](./P1-21.txt) | `Nết · Sơ mi hoa nhí`, `Bà Hậu · Áo cánh nâu, có khuyên`, **Khung đã lưu từ P1-18** | Đính khung P1-18 | Tiết lộ bí mật Nết mồ côi sớm; Nết nhắm mắt thiếp dần mệt mỏi trên cánh tay mép giường, **tay TRÁI** bà Hậu lặng lẽ vuốt tóc con dâu | `PASS (0/0)` |
| **P1-22** | `5:15–5:30` | **06 · Cầu qua đầu làng, hai chục triệu/mét** | [`P1-22.txt`](./P1-22.txt) | `Hưng · Sơ mi hoa`, `Bà Xoan · Áo bà ba hoa`, `Bối cảnh · Quán nước bà Xoan`, `Đạo cụ · Bản đồ quy hoạch` | **Lưu khung quán nước + bản đồ** | **Gài #23:** tin quy hoạch cây cầu đầu làng, đất sắp lên hai chục triệu một mét; Shot 4 chốt sạch cận 65mm bà Xoan đẩy cốc chè sang trái đầy hoài nghi | `PASS (0/0)` |
| **P1-23** | `5:30–5:45` | **06 · Năm trăm mét, chục tỷ & Gọi Diễm** | [`P1-23.txt`](./P1-23.txt) | `Hưng · Sơ mi hoa`, `Bà Xoan · Áo bà ba hoa`, `Bối cảnh · Vườn sau và cây bưởi`, **Khung đã lưu từ P1-22** | Đính khung P1-22 | Hưng rảo dọc tường gạch ước lượng 500 m² = chục tỷ; bà Xoan chốt quan hệ *"Đất bà Hậu đang ốm, mẹ chồng cô Diễm trên phố"*; Shot 3 Hưng đã nối máy sẵn gọi Diễm *"Em Hưng môi giới đây. Có tin lớn."* | `PASS (0/0)` |
| **P1-24** | `5:45–6:00` | **06 · Lọ sơn đổ & Về sớm kẻo mất phần** | [`P1-24.txt`](./P1-24.txt) | `Diễm · Váy đỏ đô`, `Tài · Vest xám`, `Bối cảnh · Tiệm spa của Diễm`, `Bối cảnh · Nội thất ô tô của Tài` | Khởi tạo mới | Câu treo kết Phần 1 (tường spa trơn 0 chữ, cấm hạ kính râm): vào giữa cuộc gọi *"Đất nhà mẹ chồng em chục tỷ thật á?"* → cúp máy, đứng phắt làm đổ lọ sơn móng (Shot 1); cắt nối thời gian đã gọi Tài trước gương (Shot 2) → *"Về sớm đi anh, kẻo mất phần."* | `PASS (0/0)` |

---

## 4. Lệnh kiểm tra lại nhanh bất cứ khi nào sửa thoại

```bash
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/.agents/skills/flow-lam-phim/scripts/check_v2_prompt.py \
  /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/film/v2/phan-1/P1-*.txt
```

## 5. Chuyển cảnh khi dựng (KHÔNG chèn title/chữ)
- Đổi cảnh/thời điểm (`P1-01→02`, `02→03`, `04→05`, `05→06`, `07→08`, `08→09`, `09→10`, `13→14`, `17→18`, `18→19`, `19→20`, `20→21`, `21→22`, `23→24`): **`fadeblack` 0,45 s** + `acrossfade` 0,25 s.
- Nối liền cùng không gian & khoảnh khắc (`P1-03→04`, `06→07`, `10→11`, `11→12`, `12→13`, `14→15`, `15→16`, `16→17`, `22→23`): **`fade` (cross-dissolve) 0,35 s** + `acrossfade` 0,25 s.
- Chuẩn âm thanh cuối: EBU R128 2-pass **`-16.0 LUFS`**, True Peak `≤ -1.5 dBFS`, `1280×720`, `24 fps`.
