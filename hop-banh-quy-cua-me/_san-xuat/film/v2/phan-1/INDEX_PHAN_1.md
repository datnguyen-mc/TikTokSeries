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

1. **Chuỗi Phòng Bệnh Viện (5 clip nối cùng 1 giường trái & tủ đầu giường gỗ phích đỏ):**
   - `P1-05` (mở khóa phòng bệnh, lưu khung sạch cuối hoặc đầu có giường + tủ gỗ + dây truyền tay phải) → đính vào `P1-09` (quy ước nắm tay 1 cái) → lưu khung sạch giường bệnh từ `P1-09` → đính vào `P1-10` (Diễm che mũi/chụp ảnh) & `P1-11` (Kim đặt phong bì lên tủ gỗ, Ngoan đặt dầu gió) → lưu khung sạch từ `P1-11` (lúc tủ gỗ đã có phong bì + lọ dầu gió) → đính vào `P1-12` (bàn tay đen dầu) & `P1-13` (Kim rời mép phải & giọt nước mắt trên gối).
2. **Chuỗi Hành Lang Viện · Ba Cuộc Gọi (2 clip):**
   - `P1-06` (lưu khung hành lang tường xanh cuối Shot 3/4) → đính vào `P1-07`.
3. **Chuỗi Hành Lang Viện · Ngày Ra Viện (4 clip):**
   - `P1-14` (mở khóa hành lang ngày ra viện, lưu khung sạch) → đính vào `P1-15` → `P1-16` (lưu khung cuối sau khi xe lăn đi khuất) → đính vào `P1-17`.
4. **Chuỗi Buồng Ngủ Nhà Bà Hậu (2 clip):**
   - `P1-18` (mở khóa buồng ngủ đèn vàng ấm, lưu khung sạch) → đính vào `P1-21`.
5. **Chuỗi Quán Nước Bà Xoan (2 clip):**
   - `P1-22` (mở khóa quán nước & bản đồ trải trên bàn gỗ, lưu khung sạch) → đính vào `P1-23`.

---

## 3. Bảng Điều Phối 24 Clip Phần 1 (`0:00 → 6:00`)

| Clip | Thời gian | Cảnh & Tên đoạn | File Prompt | Thẻ `Thành phần` đính trên Flow (Nhân vật · Bối cảnh · Đạo cụ) | Nối khung (`Lưu khung hình`) | Gài – Trả & Continuity | QC tự động |
|---|---|---|---|---|---|---|---|
| **P1-01** ★ | `0:00–0:15` | **01 · Hộp kim chỉ bậc thềm** | [`P1-01.txt`](./P1-01.txt) | `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Hiên nhà bà Hậu`, `Đạo cụ · Hộp kim chỉ` | Khởi tạo mới | Gài #1 hộp kim chỉ & *"hộp quý cất chỗ khác"*; vá vai áo bảo hộ | `PASS (0/0)` |
| **P1-02** ★ | `0:15–0:30` | **01 · Tay đen dầu & Gọi Tài** | [`P1-02.txt`](./P1-02.txt) | `Nghĩa · Áo bảo hộ xanh`, `Bà Hậu · Áo cánh nâu, có khuyên`, `Tài · Vest xám`, `Bối cảnh · Chỗ sửa xe đầu ngõ`, `Bối cảnh · Hiên nhà bà Hậu` | Khởi tạo mới | Gài #3 mười ngón tay đen dầu; Gài #24 *"cuối năm giỗ bố, con về nhé — con bận lắm"* | `PASS (0/0)` |
| **P1-03** ★ | `0:30–0:45` | **01 · Quả bưởi phần chúng nó** | [`P1-03.txt`](./P1-03.txt) | `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Vườn sau và cây bưởi`, `Bối cảnh · Sân gạch nhà bà Hậu` | Khớp nắng sớm P1-01 | Gài #18 cây bưởi; choáng váng tựa bậc gạch; bưởi rơi ngoài sân, Nết nghe từ góc sân gọi chạy tới | `PASS (0/0)` |
| **P1-04** ★ | `0:45–1:00` | **01 · Tiếng gọi đầu ngõ** | [`P1-04.txt`](./P1-04.txt) | `Bà Hậu · Áo cánh nâu, có khuyên`, `Nết · Sơ mi hoa nhí`, `Nghĩa · Áo bảo hộ xanh`, `Bối cảnh · Sân gạch nhà bà Hậu`, `Bối cảnh · Chỗ sửa xe đầu ngõ` | Khớp sân gạch P1-03 | Kết 1 phút đầu kịch tính: bà Hậu mắt mở môi run im lặng, Nghĩa bỏ săm ở chỗ sửa xe đầu ngõ chạy vào cổng | `PASS (0/0)` |
| **P1-05** | `1:00–1:15` | **02 · Tai biến nhẹ, chưa nói được** | [`P1-05.txt`](./P1-05.txt) | `Bà Hậu · Áo bệnh nhân`, `Nghĩa · Áo bảo hộ xanh`, `Bối cảnh · Phòng bệnh viện huyện` | **Lưu khung phòng bệnh gốc** | Khóa trục giường trái, dây truyền tay phải, tủ gỗ phích đỏ, cửa hành lang mép phải; Shot 2 im lặng 100% | `PASS (0/0)` |
| **P1-06** | `1:15–1:30` | **02 · Gọi chị cả sau quầy vàng** | [`P1-06.txt`](./P1-06.txt) | `Nghĩa · Áo bảo hộ xanh`, `Kim · Bộ lụa tím`, `Bối cảnh · Hành lang bệnh viện huyện` | **Lưu khung hành lang (Shot 3/4)** | Kim đùn trách nhiệm: *"Chị là con gái đi lấy chồng rồi. Việc này của trưởng nam."* | `PASS (0/0)` |
| **P1-07** | `1:30–1:45` | **02 · Gọi anh cả & chị dâu thứ** | [`P1-07.txt`](./P1-07.txt) | `Nghĩa · Áo bảo hộ xanh`, `Tài · Vest xám`, `Ngoan · Bộ lam nhạt`, **Khung đã lưu từ P1-06** | Đính khung P1-06 | Tài bận họp; Ngoan nhẹ nhàng *"cầu an cho mẹ"* (căn hộ sạch, không hình ảnh tôn giáo) | `PASS (0/0)` |
| **P1-08** | `1:45–2:00` | **02 · Bán xe máy — Mẹ chỉ có một** | [`P1-08.txt`](./P1-08.txt) | `Nghĩa · Áo bảo hộ xanh`, `Nết · Sơ mi hoa nhí`, `Đạo cụ · Xe máy cũ của Nghĩa` | Khởi tạo mới | **Continuity cứng:** bán xe máy cũ; *"Xe mua lại được. Mẹ thì chỉ có một."* | `PASS (0/0)` |
| **P1-09** | `2:00–2:15` | **02 · Quy ước siết tay một cái** | [`P1-09.txt`](./P1-09.txt) | `Bà Hậu · Áo bệnh nhân`, `Nết · Sơ mi hoa nhí`, **Khung đã lưu từ P1-05** | Đính P1-05 · **Lưu khung giường sạch** | **Gài #2:** nắm tay 1 cái là có, 2 cái là không — cận 2 bàn tay (tay trái bà Hậu bóp 1 cái, im lặng 5s) | `PASS (0/0)` |
| **P1-10** | `2:15–2:30` | **03 · Khăn giấy che mũi & Chụp ảnh** | [`P1-10.txt`](./P1-10.txt) | `Diễm · Váy đỏ đô`, `Bà Hậu · Áo bệnh nhân`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Hành lang bệnh viện huyện`, **Khung đã lưu từ P1-09** | Đính khung P1-09 | **Gài #7:** khăn giấy che mũi, chụp selfie xong tắt nụ cười ngay lập tức | `PASS (0/0)` |
| **P1-11** | `2:30–2:45` | **03 · Phong bì tủ gỗ, Sổ đen & Dầu gió** | [`P1-11.txt`](./P1-11.txt) | `Bà Hậu · Áo bệnh nhân`, `Kim · Bộ lụa tím`, `Ngoan · Bộ lam nhạt`, `Đạo cụ · Phong bì`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung đã lưu từ P1-09** | Đính P1-09 · **Lưu khung tủ có phong bì + dầu gió** | **Gài #4:** đặt phong bì lên **tủ đầu giường gỗ** (không đặt lên chăn), ghi sổ bìa đen; Ngoan đặt dầu gió | `PASS (0/0)` |
| **P1-12** | `2:45–3:00` | **03 · Bàn tay đen dầu không ai bắt** | [`P1-12.txt`](./P1-12.txt) | `Nghĩa · Áo bảo hộ xanh`, `Tài · Vest xám`, `Diễm · Váy đỏ đô`, **Khung đã lưu từ P1-11** | Đính khung P1-11 | **Gài #3:** Tài từ chối bắt bàn tay đen dầu của Nghĩa; Tài *"Mười phút thôi"*; Diễm mỉa Nết | `PASS (0/0)` |
| **P1-13** | `3:00–3:15` | **03 · Mười phút rồi về & Nước mắt gối** | [`P1-13.txt`](./P1-13.txt) | `Nết · Sơ mi hoa nhí`, `Kim · Bộ lụa tím`, `Bà Hậu · Áo bệnh nhân`, **Khung đã lưu từ P1-11** | Đính khung P1-11 | Kim rời phòng ra **mép phải phía cửa hành lang**; nước mắt bà Hậu chảy im lặng xuống gối trắng | `PASS (0/0)` |
| **P1-14** | `3:15–3:30` | **04 · Tầng mười tám & Bố mẹ chồng** | [`P1-14.txt`](./P1-14.txt) | `Nghĩa · Áo bảo hộ xanh`, `Diễm · Váy đỏ đô`, `Kim · Bộ lụa tím`, `Bối cảnh · Hành lang bệnh viện huyện` | **Lưu khung hành lang ngày ra viện** | Bác sĩ dặn chăm cả ngày; **Gài #6** Diễm *"tầng mười tám, bà đi lại sao được"*; Kim *"còn bố mẹ chồng"* | `PASS (0/0)` |
| **P1-15** | `3:30–3:45` | **04 · Nhà em chật & Chú có hiếu mà** | [`P1-15.txt`](./P1-15.txt) | `Ngoan · Bộ lam nhạt`, `Lộc · Sơ mi kẻ`, `Tài · Vest xám`, **Khung đã lưu từ P1-14** | Đính khung P1-14 | Ngoan *"nhà em chật"*; **Gài #5** Tài *"Chú có hiếu mà"*; **Gài #12** Lộc hé miệng rồi ngậm lại dưới ánh mắt vợ | `PASS (0/0)` |
| **P1-16** | `3:45–4:00` | **04 · Mỗi nhà góp một phần — Mẹ nghe hết** | [`P1-16.txt`](./P1-16.txt) | `Kim · Bộ lụa tím`, `Bà Hậu · Áo cánh nâu, có khuyên`, `Nghĩa · Áo bảo hộ xanh`, `Đạo cụ · Sổ bìa đen của Kim`, `Đạo cụ · Xe lăn`, **Khung đã lưu từ P1-14** | Đính P1-14 · **Lưu khung hành lang trống cuối Shot 4** | **Gài #8** Kim ghi sổ (an toàn chính sách); bà Hậu mặc lại áo cánh nâu ngồi xe lăn nghe hết; Nghĩa quỳ cài quai dép | `PASS (0/0)` |
| **P1-17** | `4:00–4:15` | **04 · Thế là xong việc nhé** | [`P1-17.txt`](./P1-17.txt) | `Kim · Bộ lụa tím`, `Tài · Vest xám`, `Đạo cụ · Sổ bìa đen của Kim`, **Khung đã lưu từ P1-16** | Đính khung P1-16 | Kim cất sổ đen, Tài xoay chìa khóa ô tô: *"Thế là xong việc nhé — Chú út lo cho mẹ là chuẩn nhất"* | `PASS (0/0)` |
| **P1-18** | `4:15–4:30` | **05 · Bón cháo, bóp tay phải & Tiếng "Ư…"** | [`P1-18.txt`](./P1-18.txt) | `Nết · Sơ mi hoa nhí`, `Bà Hậu · Áo cánh nâu, có khuyên`, `Bối cảnh · Giường bà Hậu` | **Lưu khung buồng mẹ đèn vàng ấm** | Bón cháo nhuyễn, bóp bàn tay **PHẢI** yếu, tập nói *"Nết"* → bà bật ra 1 âm *"Ư…"* | `PASS (0/0)` |
| **P1-19** | `4:30–4:45` | **05 · Sửa xe khuya & Xe đạp hòm đồ nghề** | [`P1-19.txt`](./P1-19.txt) | `Nghĩa · Áo bảo hộ xanh`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Hiên nhà bà Hậu`, `Bối cảnh · Cổng và ngõ`, `Đạo cụ · Xe đạp chở hòm đồ nghề` | Khởi tạo mới | **Continuity cứng:** Nghĩa sửa xe dưới bóng đèn khuya, sáng đi làm bằng **xe đạp đen buộc hòm đồ nghề đỏ** | `PASS (0/0)` |
| **P1-20** | `4:45–5:00` | **05 · Tài, Lộc, Kim — Còn mỗi Nghĩa** | [`P1-20.txt`](./P1-20.txt) | `Bà Xoan · Áo bà ba hoa`, `Nết · Sơ mi hoa nhí`, `Bối cảnh · Sân gạch nhà bà Hậu` | Khởi tạo mới | **Gài #25 (câu viral đinh của phim):** *"Bà ấy đẻ được Tài, được Lộc, được cả Kim. Lúc ốm thì còn mỗi Nghĩa."* | `PASS (0/0)` |
| **P1-21** | `5:00–5:15` | **05 · Con mồ côi sớm & Vuốt tóc con dâu** | [`P1-21.txt`](./P1-21.txt) | `Nết · Sơ mi hoa nhí`, `Bà Hậu · Áo cánh nâu, có khuyên`, **Khung đã lưu từ P1-18** | Đính khung P1-18 | Tiết lộ bí mật Nết mồ côi sớm; Nết ngủ gục mép giường, **tay TRÁI** bà Hậu lặng lẽ vuốt tóc con dâu | `PASS (0/0)` |
| **P1-22** | `5:15–5:30` | **06 · Cầu qua đầu làng, hai chục triệu/mét** | [`P1-22.txt`](./P1-22.txt) | `Hưng · Sơ mi hoa`, `Bà Xoan · Áo bà ba hoa`, `Bối cảnh · Quán nước bà Xoan`, `Đạo cụ · Bản đồ quy hoạch` | **Lưu khung quán nước + bản đồ** | **Gài #23:** tin quy hoạch cây cầu đầu làng, đất sắp lên hai chục triệu một mét | `PASS (0/0)` |
| **P1-23** | `5:30–5:45` | **06 · Năm trăm mét, chục tỷ & Gọi Diễm** | [`P1-23.txt`](./P1-23.txt) | `Hưng · Sơ mi hoa`, `Bà Xoan · Áo bà ba hoa`, `Bối cảnh · Vườn sau và cây bưởi`, **Khung đã lưu từ P1-22** | Đính khung P1-22 | Hưng đếm bước ước lượng 500 m² = chục tỷ, nghe đất bà cụ đang ốm liền gọi ngay cho Diễm | `PASS (0/0)` |
| **P1-24** | `5:45–6:00` | **06 · Lọ sơn đổ & Về sớm kẻo mất phần** | [`P1-24.txt`](./P1-24.txt) | `Diễm · Váy đỏ đô`, `Tài · Vest xám` | Khởi tạo mới | Câu treo kết Phần 1: lọ sơn móng đổ nghiêng trên bàn kính spa; Diễm nhìn vào gương: *"Về sớm đi anh, kẻo mất phần."* | `PASS (0/0)` |

---

## 4. Lệnh kiểm tra lại nhanh bất cứ khi nào sửa thoại

```bash
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/.agents/skills/flow-lam-phim/scripts/check_v2_prompt.py \
  /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/film/v2/phan-1/P1-*.txt
```

## 5. Chuyển cảnh khi dựng (KHÔNG chèn title/chữ)
- Đổi cảnh/thời điểm (`P1-04→05`, `05→06`, `07→08`, `08→09`, `09→10`, `13→14`, `17→18`, `18→19`, `19→20`, `20→21`, `21→22`, `23→24`): **`fadeblack` 0,45 s** + `acrossfade` 0,25 s.
- Nối liền cùng không gian & khoảnh khắc (`P1-01→02`, `02→03`, `03→04`, `06→07`, `10→11`, `11→12`, `12→13`, `14→15`, `15→16`, `16→17`, `22→23`): **`fade` (cross-dissolve) 0,35 s** + `acrossfade` 0,25 s.
- Chuẩn âm thanh cuối: EBU R128 2-pass **`-16.0 LUFS`**, True Peak `≤ -1.5 dBFS`, `1280×720`, `24 fps`.
