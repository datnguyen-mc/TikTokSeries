# Kịch Bản Sản Xuất Phần 4 (CHIA) · 32 Clip × 15 Giây (Google Flow `Omni 1.2 Flash`)

- **Phim:** *Hộp Bánh Quy Của Mẹ* — Phần 4 · **CHIA · Ngày thứ 93** (Cảnh 23 → Cảnh 30 · Kết phim trọn vòng)
- **Thời lượng thô:** `32 clip × 15 giây = 8 phút 00 giây` (khi dựng chuyển cảnh `fadeblack`/`fade` 0,35–0,45 s còn ~`7 phút 46 giây`, **không chèn title/chữ**).
- **Chuẩn áp dụng:** Skill [`flow-lam-phim`](../../../../.agents/skills/flow-lam-phim/SKILL.md) — **100% quy định rõ từng giây `Second 1 (0–1s)` → `Second 15 (14–15s)`**, tối đa **≤ 3 thẻ `@Tag` nhân vật/clip**, khóa tường minh **bối cảnh + nhân vật + trang phục theo từng mốc Cảnh**, khóa móc nối đầu–cuối liên cảnh **`Incoming handoff` / `Outgoing handoff` (`14–15s` clip trước → `0–1s` clip sau)**, giọng khóa nguyên văn theo độ tuổi Bắc Hà Nội ([`VOICES_BY_AGE.md`](../VOICES_BY_AGE.md)), dứt thoại sạch trước mọi mốc cắt ≥ 0,5 s, an toàn chính sách Google Flow 100%.
- **Kiểm định tự động (`check_v2_prompt.py`):** **32/32 `PASS` (`errors=0`, `warns=0`)**.

---

## 1. Khóa Chuyển Trang Phục, Đạo Cụ & Giọng Nói Của Phần 4

### Ma trận đổi trang phục bắt buộc
- **Cảnh 23–29 (`P4-01` → `P4-28` · Ngày giỗ bố):**
  - `@BaHau` → **`Bà Hậu · Áo dài nhung đỏ mận`** (khăn vấn nhung đen mới vấn gọn, **KHÔNG khuyên tai — dái tai trần**, tay phải yếu đặt nghỉ, làm mọi việc bằng tay trái, gậy tre `Đạo cụ · Gậy tre`).
  - `@Nghia` → **`Nghĩa · Sơ mi trắng cũ`** (sơ mi trắng dài tay hơi ngả vàng được là phẳng, quần sẫm, **mười đầu ngón tay vẫn đen dầu**).
  - `@ChiKim` → **`Kim · Áo dài nhung xanh`** (áo dài nhung xanh ngọc đậm, vòng vàng kín hai cổ tay, sổ bìa đen `Đạo cụ · Sổ bìa đen của Kim`).
  - `@Diem` → **`Diễm · Áo dài đỏ`** (áo dài lụa đỏ tươi hoa văn vàng, giày cao gót đỏ, kính râm cài tóc, móng đỏ dài).
  - `@Net` → **`Nết · Sơ mi hoa nhí`** · `@AnhTai` → **`Tài · Vest xám`** · `@AnhLoc` → **`Lộc · Sơ mi kẻ`** · `@BaXoan` → **`Bà Xoan · Áo bà ba hoa`** · `@Hung` → **`Hưng · Sơ mi hoa`**.
  - `@Ngoan` → **`Ngoan · Bộ lam nhạt`** (từ `P4-06`..`P4-13` đeo chuỗi hạt gỗ cổ tay trái; cuối `P4-13` chuỗi hạt tuột đứt lăn trên nền gạch → **`P4-28` cổ tay trái TRẦN không còn chuỗi hạt**).
- **Cảnh 30 (`P4-29` → `P4-32` · Sau giỗ — Chuyển đồ thường ngày & Đeo lại đôi khuyên vàng!):**
  - `@BaHau` → đổi lại **`Bà Hậu · Áo cánh nâu, có khuyên`** (áo cánh nâu cúc vải, quần lụa đen, khăn vấn nhung đen, **ĐEO LẠI ĐÔI KHUYÊN VÀNG HÌNH HOA NHỎ Ở CẢ HAI TAI!**).
  - `@Nghia` giữ **`Nghĩa · Sơ mi trắng cũ`** vào tối ngày giỗ (`P4-29`–`P4-30`), rồi **đổi về lại `Nghĩa · Áo bảo hộ xanh`** (áo khoác bảo hộ bò xanh bạc vai trái có miếng vá mẹ khâu, mười đầu ngón tay đen dầu) ở cảnh kết **`P4-32`** để khép trọn vòng với `P1-01`; `@Net` giữ **`Nết · Sơ mi hoa nhí`**; `@BaXoan` giữ **`Bà Xoan · Áo bà ba hoa`**.

### Khóa đạo cụ & chính sách tuyệt đối
- **Bàn thờ gian giữa (`P4-01`, `P4-04`..`P4-27`):** chỉ có bát hương, chân nến đồng, mâm ngũ quả đặt **quả bưởi xanh cây nhà** — **KHÔNG di ảnh**, **KHÔNG tượng tôn giáo**; phản gỗ nằm sau sát bàn thờ, bàn cỗ dài đặt phía trước gần cửa bức bàn theo đúng `BC11`.
- **Mâm cỗ ngày giỗ (`P4-04`..`P4-27`):** mâm cỗ quê Bắc giản dị (gà luộc, xôi, canh măng, giò, rau luộc) — **KHÔNG chai rượu/bia/chén rượu**.
- **Hai hộp bánh quy sắt (`P4-17`..`P4-23`, `P4-32`):** vỏ thiếc sơn xanh trơn tróc sơn, **KHÔNG hình vẽ bánh quy, KHÔNG chữ, KHÔNG logo**; hộp thứ hai bám bụi cám buộc dây vải đỏ (`Đạo cụ · Hộp buộc dây đỏ`); hộp kim chỉ kết phim đặt mở tự nhiên trên bàn gỗ thấp cạnh tấm vải vá (`Đạo cụ · Hộp kim chỉ`).
- **Giọng Bà Hậu (`Gacrux` · 72t):** thì thầm rõ từng tiếng ở `P4-02`, nói chậm ngắt cụm rõ ràng ở `P4-11`..`P4-28`, ấm áp thanh thản ở `P4-29`..`P4-32`. Giọng Ngoan (`Achernar` · 38t) **tuyệt đối không bao giờ lên giọng**.

---

## 2. Sơ Đồ Nối Khung Hình (`Lưu khung hình`) Của Phần 4

Dùng tính năng **`Lưu khung hình`** gốc của Google Flow để khóa không gian giữa các clip liền khoảnh khắc (ưu tiên chọn khung sạch không có nhân vật sắp rời cảnh đứng đơ):

1. **Chuỗi Gian Giữa Ngày Giỗ (24 clip liên tiếp cùng buổi trưa `P4-04` → `P4-27`):**
   - `P4-04` (khóa bố cục gian giữa theo `BC11`: bàn thờ hương khói ở giữa không di ảnh, phản gỗ sát sau bàn thờ, bàn cỗ dài đặt phía trước không rượu, ghế đầu bàn trái Bà Hậu, giường trái, cửa bếp phải, họ hàng mờ ngoài sân; Tài rút tờ cam kết Nghĩa ký đặt lên bàn) → **Lưu khung gian giữa gốc**.
   - `P4-05` (khóa vị trí ngồi thống nhất: Bà Hậu đầu bàn TRÁI, Tài & Diễm trung-trái, Kim trung-phải, Lộc & Ngoan phải, Bà Xoan & Hưng bàn phụ sát cửa phải; gậy tre + hộp mực đỏ & tờ đồng thuận Diễm lấy từ túi đặt cạnh tay trái Bà Hậu) → nối liền sang `P4-06` → `P4-07` (tờ giấy dấu tay đỏ) → `P4-08` (Ngoan đặt tờ giấy phẳng lên bàn) → `P4-09` → `P4-10` → **`P4-11` (Cao trào 83%: gõ gậy "CẠCH!" & "Tôi… nói… được.")** → lưu khung cận Bà Hậu sạch nối thẳng vào `P4-12`.
   - `P4-12` (Diễm nhấc túi từ ghế lấy đôi khuyên vàng đặt lên bàn) → `P4-13` (chuỗi hạt gỗ đứt lăn trên nền gạch) → `P4-14` (Tài sụp ngồi xuống ghế) → `P4-15` → `P4-16` (lưu khung cả bàn quay sang trái).
   - `P4-17` (Nết mang hộp buộc dây đỏ đặt lên bàn & cất gọn đôi khuyên vàng vào túi) → lưu khung có hộp xanh trơn buộc dây đỏ nối sang `P4-18` (mở sơ đồ 4 ô + 3 tờ giấy ký) → `P4-19` → `P4-20` (Kim đang đứng đẩy sổ đen sang bàn).
   - `P4-21` (Nết đọc sổ đen *"một phong bì"*, đặt mở trước mặt Bà Hậu rồi lùi gọn) → `P4-22` (Bà đóng sổ đen) → `P4-23` (bốn vòng bạc buộc chỉ 4 màu giữ gần 50 năm xếp trên bàn) → **`P4-24` (Đỉnh nước mắt: Kim sụp ngồi xuống ghế bật khóc)** → `P4-25` (đẩy vòng xanh cho Tài, vòng trắng cho Lộc) → `P4-26` (Nghĩa bước lên, bà nắm bàn tay đen dầu & úp mặt tờ cam kết đẩy về phía Tài) → `P4-27` ("Không đứa nào.").
2. **Chuỗi Rời Khỏi Nhà (`P4-28`):** Chuyển cảnh ra bậc thềm & sân gạch buổi chiều (Lộc cầm vòng chỉ trắng, Ngoan cổ tay trần, Bà Hậu áo dài nhung đỏ mận lần cuối).
3. **Chuỗi Bếp Dưới Đêm Ấm (`P4-29` → `P4-30`):**
   - `P4-29` (khóa bếp lửa ấm, Nghĩa đỡ khuỷu tay trái mẹ bước chậm hai bậc gạch, cắt sạch sang mẹ đã ngồi yên trên chiếu gắp miếng dưa cà, **Bà Hậu mặc lại áo cánh nâu & đeo lại đôi khuyên vàng**) → lưu khung chiếu bếp sạch nối trực tiếp sang `P4-30` (rút vòng chỉ đỏ từ túi áo trao Nết).
4. **Hồi Kết Sáng & Tối (`P4-31` & `P4-32`):**
   - `P4-31`: Phòng công chứng sáng rực (có Nghĩa đứng cạnh vai trái mẹ) → Vườn cải nắng sáng (nhổ cọc đỏ, tin cầu xây làng bên).
   - `P4-32`: Cổng sắt hoàng hôn để hé (**Nghĩa mặc lại áo bảo hộ xanh vai trái có miếng vá**) → Đẩy máy chậm vào hộp bánh quy trơn xanh đựng kim chỉ mở sẵn trên bàn gỗ thấp cạnh tấm vải vá trong ánh đèn vàng ấm.

---

## 3. Bảng Điều Phối Đủ 32 Clip Phần 4 (`0:00 → 8:00`)

| Clip | Thời gian | Cảnh & Tên đoạn | File Prompt | Thẻ `Thành phần` đính trên Flow (≤ 3 Nhân vật · Bối cảnh · Đạo cụ) | Nối khung (`Lưu khung hình`) | Gài – Trả & Continuity | QC tự động |
|---|---|---|---|---|---|---|---|
| **P4-01** | `0:00–0:15` | **23 · Bếp 3 giờ sáng & Bàn thờ quả bưởi** | [`P4-01.txt`](./P4-01.txt) | `Nết · Sơ mi hoa nhí`, `Nghĩa · Sơ mi trắng cũ`, `Bối cảnh · Bếp dưới`, `Bối cảnh · Gian giữa nhà bà Hậu`, `Đạo cụ · Chum gạo` | Khởi tạo mới (0 thoại) | Khóa Nghĩa sơ mi trắng cũ tay đen dầu; **Trả #18** bày quả bưởi cây nhà lên bàn thờ (không di ảnh); lộ chum gạo góc bếp | `PASS (0/0)` |
| **P4-02** | `0:15–0:30` | **23 · Áo nhung đỏ mận & Chum gạo** | [`P4-02.txt`](./P4-02.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Giường bà Hậu`, `Đạo cụ · Gậy tre` | Khởi tạo mới | Khóa Bà Hậu áo dài nhung đỏ mận, **dái tai trần chưa khuyên**; **Trả #1** tiết lộ hộp buộc dây đỏ dưới đáy chum gạo | `PASS (0/0)` |
| **P4-03** | `0:30–0:45` | **23 · Ba ô tô về ngõ & Hôm nay xong việc lớn** | [`P4-03.txt`](./P4-03.txt) | `Diễm · Áo dài đỏ`, `Hưng · Sơ mi hoa`, `Tài · Vest xám`, `Bối cảnh · Cổng và ngõ` | Khởi tạo mới | Khóa Diễm áo dài đỏ, Hưng kẹp ví da đến sẵn; **Trả #24** ba ô tô về giỗ nhưng vì đất | `PASS (0/0)` |
| **P4-04** | `0:45–1:00` | **24 · Xuống bếp ăn & Đất chia ba, mẹ ở với út** | [`P4-04.txt`](./P4-04.txt) | `Diễm · Áo dài đỏ`, `Nết · Sơ mi hoa nhí`, `Tài · Vest xám`, `Bối cảnh · Gian giữa nhà bà Hậu` | **Lưu khung gian giữa ngày giỗ gốc** | Khóa trục gian giữa ngày giỗ (`BC11`: phản gỗ sau, bàn cỗ dài trước, không rượu, không di ảnh); **Gài/Trả #9** đuổi xuống bếp; **#5 & #21** Tài rút tờ cam kết Nghĩa ký từ túi vest đặt phẳng lên bàn | `PASS (0/0)` |
| **P4-05** | `1:00–1:15` | **24 · Đất chia ba, thế mẹ chia mấy?** | [`P4-05.txt`](./P4-05.txt) | `Bà Xoan · Áo bà ba hoa`, `Diễm · Áo dài đỏ`, `Bà Hậu · Áo dài nhung đỏ mận`, `Đạo cụ · Hộp mực đỏ`, `Đạo cụ · Gậy tre`, **Khung P4-04** | Đính P4-04 · **Lưu khung đầu bàn Bà Hậu** | Câu đinh viral Bà Xoan; Diễm kéo tay Bà Hậu sát hộp mực đỏ, mắt bà mở bình thản | `PASS (0/0)` |
| **P4-06** | `1:15–1:30` | **24 · Khoan đã chị ơi, mẹ điểm chỉ rồi ạ** | [`P4-06.txt`](./P4-06.txt) | `Diễm · Áo dài đỏ`, `Bà Hậu · Áo dài nhung đỏ mận`, `Ngoan · Bộ lam nhạt`, `Đạo cụ · Hộp mực đỏ`, **Khung P4-05** | Đính P4-05 | Ngoan đứng dậy nhẹ nhàng không lên giọng cắt ngang tay Diễm, thò tay vào túi áo lam | `PASS (0/0)` |
| **P4-07** | `1:30–1:45` | **24 · Rút tờ giấy dấu tay đỏ** | [`P4-07.txt`](./P4-07.txt) | `Ngoan · Bộ lam nhạt`, `Diễm · Áo dài đỏ`, `Tài · Vest xám`, `Đạo cụ · Tờ giấy dấu tay`, **Khung P4-05** | Đính P4-05 · **Lưu khung giằng co gian giữa** | Ngoan đưa tờ giấy có một dấu tay đỏ rõ nét; Diễm và Tài chết lặng, cả gian giữa nín thở | `PASS (0/0)` |
| **P4-08** | `1:45–2:00` | **25 · Cắn nhau — Lăn tay & Tiền giữ chỗ** | [`P4-08.txt`](./P4-08.txt) | `Diễm · Áo dài đỏ`, `Ngoan · Bộ lam nhạt`, `Tài · Vest xám`, **Khung P4-07** | Đính P4-07 | Diễm gắt Ngoan; Ngoan nhỏ nhẹ lật chuyện tiền giữ chỗ cậu Hưng; Tài quay phắt sang vợ | `PASS (0/0)` |
| **P4-09** | `2:00–2:15` | **25 · Cậu Hưng hỏi ai bán & Sổ đen của Kim** | [`P4-09.txt`](./P4-09.txt) | `Hưng · Sơ mi hoa`, `Kim · Áo dài nhung xanh`, `Diễm · Áo dài đỏ`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung P4-07** | Đính P4-07 | Khóa Kim áo dài nhung xanh; **Trả #4** đọc ngày 14 Diễm nhận tiền giữ chỗ, **sáng 21 Ngoan khoe chú Lộc có giấy đứng tên riêng** (khớp `P3-26`) | `PASS (0/0)` |
| **P4-10** | `2:15–2:30` | **25 · Hai mợ đều gian & Nghĩa đứng cửa bếp** | [`P4-10.txt`](./P4-10.txt) | `Kim · Áo dài nhung xanh`, `Lộc · Sơ mi kẻ`, `Nghĩa · Sơ mi trắng cũ`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung P4-07** | Đính P4-07 | Kim đòi đứng tên; **Trả #12** Lộc cúi mặt xấu hổ; Nghĩa bưng khay bát lặng lẽ nơi cửa bếp phải | `PASS (0/0)` |
| **P4-11** ★ | `2:30–2:45` | **25 · CAO TRÀO 83%: "CẠCH!" — "Tôi… nói… được."** | [`P4-11.txt`](./P4-11.txt) | `Kim · Áo dài nhung xanh`, `Tài · Vest xám`, `Bà Hậu · Áo dài nhung đỏ mận`, `Đạo cụ · Gậy tre`, **Khung P4-05** | Đính P4-05 · **Lưu khung cận Bà Hậu** | **Trả #11 (đinh phim):** Kim & Tài cãi to → gậy tre gõ xuống nền gạch 1 tiếng **"CẠCH!"** → **"Tôi… nói… được."** + 3 giây im phăng phắc | `PASS (0/0)` |
| **P4-12** | `2:45–3:00` | **26 · Mẹ chưa chết & Đôi khuyên đặt lên bàn** | [`P4-12.txt`](./P4-12.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Diễm · Áo dài đỏ`, `Đạo cụ · Đôi khuyên vàng`, **Khung P4-11** | Đính P4-11 · **Lưu khung bàn có đôi khuyên** | **Trả #15:** *"Mẹ… chưa… chết."* → gọi thẳng Diễm tháo khuyên bỏ túi áo Nết → Diễm run rẩy đặt đôi khuyên vàng xuống bàn | `PASS (0/0)` |
| **P4-13** | `3:00–3:15` | **26 · Tôi thức & Chuỗi hạt gỗ tuột lăn** | [`P4-13.txt`](./P4-13.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Ngoan · Bộ lam nhạt`, **Khung P4-12** | Đính P4-12 | **Trả #22:** Bà giơ ngón cái *"Tôi thức."* → Ngoan không gào nhưng vỡ lớp mặt nạ, chuỗi hạt gỗ tuột đứt lăn nhẹ trên nền gạch | `PASS (0/0)` |
| **P4-14** | `3:15–3:30` | **26 · Đừng đổ cho vợ, anh tôi đẻ ra** | [`P4-14.txt`](./P4-14.txt) | `Tài · Vest xám`, `Bà Hậu · Áo dài nhung đỏ mận`, **Khung P4-12** | Đính P4-12 | Câu nặng nhất cho con trai ruột: *"Đừng đổ… cho vợ. Nó là dâu. Còn anh… tôi đẻ ra."* | `PASS (0/0)` |
| **P4-15** | `3:30–3:45` | **26 · Thế anh chọn gì?** | [`P4-15.txt`](./P4-15.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Tài · Vest xám`, **Khung P4-12** | Đính P4-12 | **Trả #16:** Quật ngược câu *"chọn vợ hay chọn mẹ"* → Tài câm nín cúi đầu hoàn toàn | `PASS (0/0)` |
| **P4-16** | `3:45–4:00` | **26 · Giấy lộn, trả gấp đôi & Còn sống sờ sờ** | [`P4-16.txt`](./P4-16.txt) | `Hưng · Sơ mi hoa`, `Tài · Vest xám`, `Bà Xoan · Áo bà ba hoa`, `Đạo cụ · Tờ giấy dấu tay`, **Khung P4-12** | Đính P4-12 | **Trả #20** Hưng đòi trả gấp đôi & chốt pháp lý giấy lộn; Bà Xoan phản đòn *"Bà cụ còn sống sờ sờ, thừa kế của ai?"* | `PASS (0/0)` |
| **P4-17** | `4:00–4:15` | **27 · Hộp buộc dây đỏ — Của ông ấy** | [`P4-17.txt`](./P4-17.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Nết · Sơ mi hoa nhí`, `Diễm · Áo dài đỏ`, `Đạo cụ · Hộp buộc dây đỏ`, **Khung P4-12** | Đính P4-12 · **Lưu khung hộp dây đỏ trên bàn** | **Trả #1:** *"Chia. Ừ. Nết ơi… mang hộp ra."* → Nết bưng hộp xanh bám bụi cám buộc dây đỏ; tay trái bà cởi dây đỏ | `PASS (0/0)` |
| **P4-18** | `4:15–4:30` | **27 · Bố chia rồi — Bốn đứa bốn phần** | [`P4-18.txt`](./P4-18.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Kim · Áo dài nhung xanh`, `Tài · Vest xám`, `Đạo cụ · Sơ đồ đất của ông`, **Khung P4-17** | Đính P4-17 · **Lưu khung sơ đồ 4 ô trải bàn** | Mở nắp hộp lộ tờ ô li vẽ 4 ô bằng nhau + 3 tờ giấy nhận phần ký tên cũ | `PASS (0/0)` |
| **P4-19** | `4:30–4:45` | **27 · Quán nước 2015 & Ô thứ tư của út** | [`P4-19.txt`](./P4-19.txt) | `Bà Xoan · Áo bà ba hoa`, `Bà Hậu · Áo dài nhung đỏ mận`, `Đạo cụ · Sơ đồ đất của ông`, **Khung P4-18** | Đính P4-18 | **Trả #13** Bà Xoan xác nhận mua ô Tài năm 2015; Bà chỉ ô Kim (hiệu vàng), ô Lộc (chung cư), đặt tay trái lên ô út | `PASS (0/0)` |
| **P4-20** | `4:45–5:00` | **27 · Hồi đó đất rẻ & Đưa sổ mẹ xem** | [`P4-20.txt`](./P4-20.txt) | `Kim · Áo dài nhung xanh`, `Bà Hậu · Áo dài nhung đỏ mận`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung P4-18** | Đính P4-18 · **Lưu khung sổ đen trên bàn** | Câu gây tranh luận viral của Kim (*"hồi đó đất rẻ như bèo"*); Bà nhìn lặng 3 giây rồi xin xem cuốn sổ đen | `PASS (0/0)` |
| **P4-21** | `5:00–5:15` | **28 · Nết đọc sổ bìa đen trước cả họ** | [`P4-21.txt`](./P4-21.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Nết · Sơ mi hoa nhí`, `Kim · Áo dài nhung xanh`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung P4-20** | Đính P4-20 | **Trả #4 & #8:** Nết đọc run run (*"biếu mẹ một phong bì… tiền chợ chia tư… ghi nợ cậu út"*), đặt sổ mở trước mặt mẹ rồi lùi gọn khỏi khung | `PASS (0/0)` |
| **P4-22** | `5:15–5:30` | **28 · Không ai bảo mẹ chờ đất lên** | [`P4-22.txt`](./P4-22.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Kim · Áo dài nhung xanh`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung P4-20** | Đính P4-20 | Bà nhẹ nhàng gấp sổ đen lại: *"Lúc các anh chị cần… mẹ bán ngay. Không ai bảo mẹ… chờ đất lên."* | `PASS (0/0)` |
| **P4-23** | `5:30–5:45` | **28 · Bốn chiếc vòng bạc đầy tháng** | [`P4-23.txt`](./P4-23.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Kim · Áo dài nhung xanh`, `Đạo cụ · Bốn vòng bạc`, **Khung P4-20** | Đính P4-20 · **Lưu khung 4 vòng bạc trên bàn** | Lấy dưới đáy hộp 4 vòng bạc trẻ con buộc chỉ vàng–xanh–trắng–đỏ giữ **gần năm chục năm**; cầm chiếc chỉ vàng đưa Kim | `PASS (0/0)` |
| **P4-24** ★ | `5:45–6:00` | **28 · ĐỈNH NƯỚC MẮT: Chín tháng mười ngày không ghi sổ** | [`P4-24.txt`](./P4-24.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Kim · Áo dài nhung xanh`, `Đạo cụ · Bốn vòng bạc`, **Khung P4-23** | Đính P4-23 | **Trả #4 (đỉnh cảm xúc):** Đặt vòng chỉ vàng vào lòng bàn tay đeo đầy vòng vàng của Kim → *"Chín tháng mười ngày… mẹ mang chị. Mẹ không ghi sổ."* → Kim sụp ngồi xuống ghế bật khóc nức nở thật | `PASS (0/0)` |
| **P4-25** | `6:00–6:15` | **29 · Trả vòng chỉ xanh & chỉ trắng — Không ai nợ ai** | [`P4-25.txt`](./P4-25.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Tài · Vest xám`, `Lộc · Sơ mi kẻ`, `Đạo cụ · Bốn vòng bạc`, **Khung P4-23** | Đính P4-23 | Đẩy vòng chỉ xanh về Tài, vòng chỉ trắng về Lộc: *"Của ai… người ấy cầm về. Từ nay… không ai nợ ai."* | `PASS (0/0)` |
| **P4-26** | `6:15–6:30` | **29 · Nắm bàn tay đen dầu & Đất đi theo mẹ** | [`P4-26.txt`](./P4-26.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Nghĩa · Sơ mi trắng cũ`, `Tài · Vest xám`, **Khung P4-23** | Đính P4-23 | **Trả #3, #5, #21:** Nghĩa bước lại cạnh mẹ, bà nắm chặt bàn tay đen dầu trước cả họ; *"Mẹ… là phần thằng út. Có điều… đất đi theo mẹ."* & tay trái úp mặt tờ cam kết đẩy về phía Tài | `PASS (0/0)` |
| **P4-27** | `6:30–6:45` | **29 · Ra công chứng ba năm trước — Không đứa nào** | [`P4-27.txt`](./P4-27.txt) | `Bà Hậu · Áo dài nhung đỏ mận`, `Kim · Áo dài nhung xanh`, `Tài · Vest xám`, **Khung P4-23** | Đính P4-23 | Giải thích logic 3 năm trước đã hỏi phòng công chứng nhưng chưa ký, chờ đứa nào về không hỏi đất → *"Không đứa nào."* | `PASS (0/0)` |
| **P4-28** | `6:45–7:00` | **29 · Bậc thềm buổi chiều & Bao giờ không hỏi đất thì về** | [`P4-28.txt`](./P4-28.txt) | `Lộc · Sơ mi kẻ`, `Ngoan · Bộ lam nhạt`, `Bà Hậu · Áo dài nhung đỏ mận`, `Bối cảnh · Hiên nhà bà Hậu`, `Bối cảnh · Sân gạch nhà bà Hậu`, `Đạo cụ · Gậy tre` | Khởi tạo ngoại cảnh chiều | **Trả #12 & #24:** Lộc cầm vòng chỉ trắng ngập ngừng *"Mẹ ơi… con…"*; cổ tay Ngoan TRẦN không còn chuỗi hạt; cảnh cuối áo dài nhung đỏ mận | `PASS (0/0)` |
| **P4-29** ★ | `7:00–7:15` | **30 · Mâm dưới bếp lửa & Đĩa dưa cà** | [`P4-29.txt`](./P4-29.txt) | `Nghĩa · Sơ mi trắng cũ`, **`Bà Hậu · Áo cánh nâu, có khuyên`**, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Bếp dưới`, `Đạo cụ · Gậy tre` | **Lưu khung chiếu bếp tối ấm** | **ĐỔI ĐỒ & ĐEO LẠI KHUYÊN VÀNG (#15)!** **Trả #9, #10, #17:** Bà tự chống gậy xuống bếp ngồi chiếu *"Mẹ ngồi mâm này"*, gắp miếng dưa cà đầu tiên | `PASS (0/0)` |
| **P4-30** | `7:15–7:30` | **30 · Vòng chỉ đỏ cho cháu & Trả phần con** | [`P4-30.txt`](./P4-30.txt) | **`Bà Hậu · Áo cánh nâu, có khuyên`**, `Nết · Sơ mi hoa nhí`, `Nghĩa · Sơ mi trắng cũ`, `Đạo cụ · Bốn vòng bạc`, **Khung P4-29** | Đính P4-29 | **Trả #14 & #21b:** Trao vòng chỉ đỏ cho Nết *"Sau này… đeo cho cháu"* → Nết khẽ đặt tay lên bụng; *"Mẹ không cho. Mẹ trả phần con."* | `PASS (0/0)` |
| **P4-31** | `7:30–7:45` | **30 · Công chứng mắt mở, Nhổ cọc đỏ & Cầu xây làng bên** | [`P4-31.txt`](./P4-31.txt) | **`Bà Hậu · Áo cánh nâu, có khuyên`**, `Nết · Sơ mi hoa nhí`, `Bà Xoan · Áo bà ba hoa`, `Bối cảnh · Phòng công chứng`, `Bối cảnh · Vườn sau và cây bưởi`, `Đạo cụ · Hộp mực đỏ`, `Đạo cụ · Cọc mốc đỏ` | Khởi tạo sáng hôm sau | **Trả #19, #22, #23:** Bà tự lăn tay công chứng mắt mở cười; Nết nhổ cọc đỏ gieo cải; cầu xây làng bên đất lại rẻ → *"Rẻ thì con trồng rau."* | `PASS (0/0)` |
| **P4-32** ★ | `7:45–8:00` | **30 · Đừng khóa cổng & Hộp kim chỉ (Kết trọn vòng)** | [`P4-32.txt`](./P4-32.txt) | **`Nghĩa · Áo bảo hộ xanh`**, **`Bà Hậu · Áo cánh nâu, có khuyên`**, `Bối cảnh · Cổng và ngõ`, `Bối cảnh · Hiên nhà bà Hậu`, `Bối cảnh · Gian giữa nhà bà Hậu`, `Đạo cụ · Hộp kim chỉ` | Khởi tạo tối kết phim | **Trả #1, #12, #24 (Trọn vòng):** Nghĩa mặc lại áo bảo hộ xanh vai trái có miếng vá, để hé cổng sắt đón đường về; đẩy máy chậm vào hộp bánh quy xanh trơn đựng kim chỉ mở sẵn trên bàn gỗ thấp cạnh tấm vải vá | `PASS (0/0)` |

---

## 4. Bảng Chốt Sổ Toàn Bộ Gài – Trả Tại Phần 4

| Mối Gài (Phần 1–3) | Trả Đủ Tại Phần 4 | Clip |
|---|---|---|
| **#1** Hộp bánh quy kim chỉ & *"Hộp quý cất chỗ khác"* (01, 10) | Hộp buộc dây đỏ dưới đáy chum gạo → cuối phim hộp kim chỉ mở sẵn trên bàn gỗ thấp cạnh tấm vải vá | `P4-02`, `P4-17`, `P4-32` |
| **#3** Bàn tay đen dầu Tài không bắt (03, 20) | Bà nắm chặt bàn tay đen dầu của Nghĩa trước cả họ | `P4-26` |
| **#4 & #8** Sổ bìa đen ghi nợ & biếu mẹ (03, 04, 09, 13, 22) | Đọc tội hai em dâu → Nết đọc sổ → *"Chín tháng mười ngày… mẹ mang chị. Mẹ không ghi sổ."* | `P4-09`, `P4-21`, `P4-24` |
| **#5** *"Chú út có hiếu — Đất chia ba, mẹ phần út"* (04, 19) | *"Mẹ… là phần thằng út. Có điều… đất đi theo mẹ."* | `P4-04`, `P4-05`, `P4-26` |
| **#9 & #10** Mâm trên mâm dưới & Hũ dưa cà bị bê ra hè (09) | Bà tự chống gậy xuống chiếu bếp *"Mẹ ngồi mâm này"*, gắp miếng dưa cà đầu tiên | `P4-04`, `P4-29` |
| **#11** *"Mẹ bảo ừ"* (11) | Một tiếng gậy **"CẠCH!"** & **"Tôi… nói… được."** | `P4-11` |
| **#12** Lộc mở miệng rồi ngậm lại (11, 19, 22) | Đứng lại bậc thềm *"Mẹ ơi… con…"* vẫn bỏ dở → Cánh cổng để hé | `P4-10`, `P4-28`, `P4-32` |
| **#13** *"Đất nhà anh rộng đến chỗ anh ngồi"* (12) | Bà Xoan xác nhận mua ô anh Tài năm 2015 làm quán nước | `P4-19` |
| **#14** *"Cưới sáu năm chưa có nổi mụn con"* (13) | Vòng bạc chỉ đỏ *"Sau này… đeo cho cháu"* + Nết mỉm cười khẽ đặt tay lên bụng | `P4-30` |
| **#15** Đôi khuyên vàng Diễm tháo vu cho Nết (15, 16) | *"Đôi khuyên… chị tháo khỏi tai tôi"* → Diễm đặt xuống bàn → Bà đeo lại ở Cảnh 30 | `P4-12`, `P4-29`–`P4-32` |
| **#16** *"Mày chọn vợ hay chọn mẹ?"* (16) | *"Thế anh… chọn gì?"* khiến Tài câm nín | `P4-15` |
| **#17** Bát cháo qua song cửa (17) | Ba mẹ con ngồi quây quần ăn chung mâm dưới bếp lửa ấm | `P4-29`, `P4-30` |
| **#18** Cây bưởi bố trồng năm Nghĩa sinh (01, 18) | Quả bưởi xanh bày trang trọng trên bàn thờ ngày giỗ bố | `P4-01` |
| **#19** Cọc mốc đỏ đóng giữa luống cải (18) | Nết nhổ cọc mốc đỏ, gieo lại hạt cải mới | `P4-31` |
| **#20** Tiền giữ chỗ đền gấp đôi (18) | Hưng chốt giấy lộn, đòi Diễm trả gấp đôi | `P4-08`, `P4-16` |
| **#21 & #21b** Tờ cam kết Nghĩa ký & *"Mình có mẹ"* (20) | Tài đặt tờ cam kết lên bàn → Bà úp mặt đẩy trả về phía Tài → *"Mẹ không cho. Mẹ trả phần con."* | `P4-04`, `P4-26`, `P4-30` |
| **#22** Lăn tay lúc mẹ ngủ nửa đêm (21) | *"Tôi thức."* → Sáng hôm sau bà tự lăn tay tại phòng công chứng, mắt mở mỉm cười | `P4-13`, `P4-31` |
| **#23** Tin bắc cầu đất lên chục tỷ (06) | Cầu xây tận làng bên, đất lại rẻ → *"Rẻ thì con trồng rau."* | `P4-31` |
| **#24** *"Giỗ bố con bận lắm"* (01) | Cả ba về giỗ chỉ vì đất → *"Bao giờ các con về… mà không hỏi đất… thì về."* | `P4-03`, `P4-28`, `P4-32` |

---

## 5. Lệnh Kiểm Tra Tự Động & Chuyển Cảnh Khi Dựng (KHÔNG Chèn Title/Chữ)

```bash
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/.agents/skills/flow-lam-phim/scripts/check_v2_prompt.py \
  /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/film/v2/phan-4/P4-*.txt
```

- **Chuyển cảnh đổi không gian / nhảy mốc thời gian (`fadeblack` 0,45 s + `acrossfade` 0,25 s):**
  `P4-01→02`, `02→03`, `03→04`, `27→28`, `28→29`, `30→31`, `31→32`.
- **Chuyển cảnh liền mạch cùng không gian (`fade` 0,35 s hoặc cắt sạch L/J-cut 0,25 s):**
  `P4-04→05→…→27` (toàn bộ trường đoạn mâm cỗ ngày giỗ), `P4-29→30` (bữa cơm mâm dưới).
- **Cuối phim (`P4-32`):** Fade-out mượt `0,85–1,0 s` sau hình hộp bánh quy xanh trơn đựng kim chỉ mở sẵn trên bàn gỗ thấp cạnh tấm vải vá; chuẩn hóa âm thanh EBU R128 2-pass **`-16.0 LUFS`**, True Peak `≤ -1.5 dBFS`, `1280×720`, `24 fps`.
