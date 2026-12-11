# Bảng Điều Phối Toàn Phim · *Hộp Bánh Quy Của Mẹ* (Trọn Bộ 4 Phần · 112 Clip × 15 Giây · Chuẩn `v2.5 Set-Lock`)

- **Tổng quy mô:** **30 Cảnh · 112 clip × 15 giây = 28 phút 00 giây thô** (~`27 phút 12 giây` thành phẩm sau chuyển cảnh `fadeblack`/`fade`, **0 title / 0 chữ chèn**; hỗ trợ thêm tùy chọn `--cold-open` ghép Tua trước 8s không tốn credit Flow).
- **Trạng thái kiểm định kép (`v2.5 Set-Lock`):**
  - `check_v2_prompt.py`: **112/112 `PASS` (`0` lỗi, `0` cảnh báo)** — đủ 8 block + **4 dòng khóa cứng chuẩn [`continuity-and-set-lock.md`](../../../../.agents/skills/flow-lam-phim/references/continuity-and-set-lock.md)** (`[CAMERA & AXIS LOCK]`, `[SET & BACKGROUND LOCK]`, `[CAST PRESENCE & WARDROBE LOCK]`, `[PROP & MOTION HANDOFF]` kèm `PROP_START (0.0s)` → `PROP_END (15.0s)`), quy định tường minh từng giây `Second 1 (0–1s)` → `Second 15 (14–15s)`, `≤ 3` thẻ `@Tag`/clip, dứt thoại sạch trước mọi mốc cắt `≥ 0,5 s`, khóa giọng Bắc Hà Nội theo đúng độ tuổi.
  - Kiểm định liên tục & Set-Lock toàn phim ([`audit_set_lock.py`](../../_tools/audit_set_lock.py)): **`112/112 PASS (0 errors, 0 warns)`** — `0` lỗi continuity khuyên vàng/chuỗi hạt/xe đạp/trang phục, `8/8` Multi-Angle Set Plates (`Plate B/C`) khớp 100% file thật trong `UPLOAD_TO_FLOW/1_Boi_Canh_0_Chu/`.

---

## 1. Bốn Tài Liệu Nền Khóa Cứng Chống Lỗi AI Trên Google Flow

Trước khi bấm sinh video hàng loạt trên dự án Google Flow (`https://flow.google.com/project/2eddfe30-8d70-4d0f-88e1-2675d3957a4a`), dùng bộ 4 tài liệu sau để khóa **17 thẻ Nhân vật · 27 Bối cảnh 0 chữ (19 Plate A + 8 Multi-Angle Set Plates `Plate B/C`) · 16 Đạo cụ · 11 Giọng 3 lớp**:

1. **Cẩm nang khóa cứng chống lỗi AI toàn phim:** [`QUY_DINH_FLOW_CHONG_LOI_AI.md`](./QUY_DINH_FLOW_CHONG_LOI_AI.md) — quy định chi tiết 17 thẻ nhân vật, sơ đồ mặt bằng Trái/Giữa/Phải/Cửa cho 19 bối cảnh + 8 Multi-Angle Set Plates, và 5 luật soi bằng mắt khán giả.
2. **Danh sách 32 tài nguyên đã tạo sẵn trong `UPLOAD_TO_FLOW/` (`17 Bối cảnh 0 chữ` + `6 Bộ đồ` + `9 Đạo cụ`):** [`ASSETS_PHAN_2_4.md`](./ASSETS_PHAN_2_4.md).
3. **Bảng khóa giọng 3 lớp theo độ tuổi (Bắc Hà Nội):** [`VOICES_BY_AGE.md`](./VOICES_BY_AGE.md) — 11 Preset + câu mô tả `Tuỳ chỉnh đặc điểm giọng nói` dán vào từng thẻ nhân vật trên Flow.
4. **Quy chuẩn đạo diễn & bộ tự kiểm định kép:** [`SKILL.md`](../../../../.agents/skills/flow-lam-phim/SKILL.md), [`continuity-and-set-lock.md`](../../../../.agents/skills/flow-lam-phim/references/continuity-and-set-lock.md), [`check_v2_prompt.py`](../../../../.agents/skills/flow-lam-phim/scripts/check_v2_prompt.py) & [`audit_set_lock.py`](../../_tools/audit_set_lock.py).

---

## 2. Cấu Trúc 4 Phần & Đường Dẫn Kịch Bản Chi Tiết (112 Clip)

| Phần | Tên hồi | Cảnh | Số clip | Thời lượng thô | Điểm khóa trang phục & bệnh lý bắt buộc | Bảng điều phối & Prompt |
|---|---|---|---|---|---|---|
| **Phần 1** | **ĐÙN** | Cảnh 01–06 | **24 clip** (`P1-01`–`P1-24`) | `6 phút 00 giây` | Bà Hậu áo cánh nâu có khuyên (`01–04`, `16–24`), áo bệnh nhân dây truyền tay PHẢI (`05–13`); từ `P1-04` tay phải liệt, chỉ nói `"Ư…"`; từ `P1-08` Nghĩa bán xe máy đi xe đạp buộc hòm đồ nghề đỏ. | [`INDEX_PHAN_1.md`](./phan-1/INDEX_PHAN_1.md) · [`phan-1/`](./phan-1/) |
| **Phần 2** | **GIÀNH** | Cảnh 07–14 | **28 clip** (`P2-01`–`P2-28`) | `7 phút 00 giây` | Bà Hậu vẫn áo cánh nâu **còn đôi khuyên vàng**; khóa trục `Gian giữa` (bàn thờ giữa không di ảnh, giường mẹ TRÁI, cửa bếp PHẢI); Diễm không che khăn giấy; `P2-26` tiếng thì thầm đầu tiên *"N… Nết."* | [`INDEX_PHAN_2.md`](./phan-2/INDEX_PHAN_2.md) · [`phan-2/`](./phan-2/) |
| **Phần 3** | **ĐUỔI** | Cảnh 15–22 | **28 clip** (`P3-01`–`P3-28`) | `7 phút 00 giây` | `P3-01` Diễm tháo khuyên → từ `P3-02` đến `P3-28` Bà Hậu mặc áo cánh nâu + áo len xám, **dái tai trần KHÔNG khuyên**; `P3-09`/`P3-11` Nết đội nón lá áo mưa nilon; `P3-25` mở mắt thấy vệt mực đỏ kẽ móng; `P3-28` cầm gậy tre tay TRÁI tự tập đi. | [`INDEX_PHAN_3.md`](./phan-3/INDEX_PHAN_3.md) · [`phan-3/`](./phan-3/) |
| **Phần 4** | **CHIA** | Cảnh 23–30 | **32 clip** (`P4-01`–`P4-32`) | `8 phút 00 giây` | Ngày giỗ (`P4-01`–`P4-28`): Bà Hậu áo dài nhung đỏ mận **dái tai trần**, Nghĩa sơ mi trắng cũ **10 ngón tay vẫn đen dầu**, Kim áo dài nhung xanh, Diễm áo dài đỏ, mâm cỗ 0 rượu; `P4-11` gõ gậy **"Tôi… nói… được."**; Cảnh 30 (`P4-29`–`P4-32`) Bà Hậu mặc lại **áo cánh nâu + đeo lại đôi khuyên vàng**, kết tròn vòng cổng để hé & hộp kim chỉ. | [`INDEX_PHAN_4.md`](./phan-4/INDEX_PHAN_4.md) · [`phan-4/`](./phan-4/) |

---

## 3. Tổng Hợp 98 Lỗi Logic, Vật Lý, Xưng Hô & Bẫy AI Đã Rà Soát Pháp Y Và Xử Lý Triệt Để

Toàn bộ **112 clip × 15 giây** và **24 tài nguyên tạo mới** đã trải qua vòng **Kiểm toán Pháp y Logic toàn diện** (đọc đối chiếu từng dòng, từng ô giây `[TIMELINE]` ↔ `[AUDIO]`, từng trục không gian – y khoa – pháp lý):

1. **Phần 1 (`25` nhóm lỗi đã vá · `24/24 PASS 0/0`):**
   - Sửa lỗi logic quy ước nắm tay `P1-09` (*"Có nắm một cái, không hai cái. Mẹ nghe con nói không?"* thay vì câu vô lý *"Không nghe thấy thì nắm hai cái"*).
   - Sửa lỗi Hưng "ngoại cảm" gọi Diễm ở `P1-23` (bà Xoan gọi đích danh *"Đất bà Hậu đang ốm, mẹ chồng cô Diễm trên phố"*; Hưng xưng *"Em Hưng môi giới đây"*) & xóa lỗi gọi nối máy trong 0,3 giây ở `P1-23`→`P1-24`.
   - Sửa lỗi mâu thuẫn sự thật `P1-12` (*"để mẹ ra thế này"* thay vì *"để mẹ ngã"* vì bà không ngã), lỗi xưng hô Tài 45t nói *"Ừ"* với chị ruột Kim 48t ở `P1-17`, lỗi hướng *"Ra ngay"* → *"Vào ngay"* ở `P1-04`.
   - Sửa lỗi áo bò xanh dịch chuyển từ `P1-01` sang `P1-02`, thêm động cơ tiền thuốc ở `P1-05` + xe máy kèm hòm đồ nghề đỏ từ `P1-02`/`P1-04` + túi giấy nâu/đăng ký xe ở `P1-08`, khóa tên nhân vật ngay lần đầu (`Nết` `P1-01`, `Diễm` `P1-12`, `anh Lộc` `P1-15`), xóa sạch 8 bẫy copy-paste `@Tag` ngoài khung hình và sửa đủ 5 chuỗi `Lưu khung hình` trong `INDEX_PHAN_1.md`.
2. **Phần 2 (`24` nhóm lỗi đã vá · `28/28 PASS 0/0`):**
   - Tách rạch ròi lịch trình thành **Cuối tuần 1 (`P2-01..21`) → Sáng chợ trong tuần (`P2-22`) → Tối cuối tuần sau (`P2-23..28`)** và tách lối rời đi của Diễm–Ngoan ở `P2-15` (Ngoan không đi chung vào buồng Tài–Diễm!).
   - Sửa lỗi toán học cách nhau 10 giây `P2-23` (*"cưới nhau ở đất mẹ sáu năm"* khớp 100% *"cưới sáu năm"* `P2-24`), sửa mâu thuẫn ai mua đồ ăn mâm cỗ (`P2-10` ↔ `P2-12`), sửa lỗi giải phẫu 3D & đảo thứ tự câu hỏi siết tay 2 cái ở `P2-04`.
   - Dời cảnh Ngoan nói xấu *"cháo loãng"* (`P2-21`) ra khỏi quán bà Xoan xuống góc ngõ vắng; sửa `P2-06` (*"Thôi thím đừng tranh"*), bỏ kính râm/giày trên phản buổi tối (`P2-09..15`, `P2-23..25`), sửa vật lý 3 tay mở hộp thiếc + *"cúc áo cho anh Tài"* (`P2-13..14`), đổi phơi đồ ướt ban đêm sang thu đồ khô (`P2-24`), đồng bộ âm đập thành giường `7.2–7.5s` (`P2-25`), khóa 2 cửa sổ buồng mẹ (cửa sổ sau ra vườn vs cửa sổ trước ra hiên `P2-28`).
3. **Phần 3 (`22` nhóm lỗi đã vá · `28/28 PASS 0/0`):**
   - Xóa kính râm nửa đêm của Diễm ở `P3-01` & `P3-17`, sửa vật lý tháo chiếc khuyên thứ 2 đánh thức bà Hậu ở `P3-01`.
   - Khóa kiến trúc cửa sổ sau nhìn ra vườn + lán tôn (`P3-09` Ngoan đứng dưới mái hiên bếp sau; `P3-15` xóa cửa kính rèm voan thay bằng cánh cửa chớp gỗ mộc); sửa vật lý `P3-11` (mái ngói đua + cánh chớp chống giữ khô bậu cửa & bát cháo, đổi *"cháo mới xay"* thành *"cháo ninh nhừ"*).
   - Vá lỗ hổng tri thức Kim nghe lỏm (`P3-26..27` khớp `P4-09`), đổi `P3-18` *"Mẹ… nghe… hết."* sang tiếng thì thầm cực khẽ (tránh đọc khẩu hình mù), sửa Tài/Nghĩa bốc hơi (`P3-07`, `P3-19..21`) & cố định sơ đồ 5 chỗ ngồi `P3-16..17`, giữ kín bí mật tập đi bằng gậy tre khi sân đã hoàn toàn vắng bóng ở `P3-28`, gài sẵn gậy tre từ `P3-10`/`P3-22`.
4. **Phần 4 & Ảnh Bối Cảnh (`25` nhóm lỗi + `BC11` đã vá · `32/32 PASS 0/0`):**
   - Sửa ảnh [Bối cảnh · Gian giữa nhà bà Hậu.jpg](../../refs/UPLOAD_TO_FLOW/1_Boi_Canh_0_Chu/B%E1%BB%91i%20c%E1%BA%A3nh%20%C2%B7%20Gian%20gi%E1%BB%AFa%20nh%C3%A0%20b%C3%A0%20H%E1%BA%ADu.jpg): xóa sạch 2 bậc gạch đi lên sai kiến trúc trước cửa bếp phải, để nền gạch phẳng tụt tự nhiên vào bếp dưới.
   - Sửa lỗi xưng hô Tài 45t quát chị ruột Kim 48t (`P4-11`: *"Tôi là trưởng nam, để tôi quyết!"*), lỗi toán tuổi giữ vòng đầy tháng (`P4-23`: *"gần năm chục năm"* vì Kim đã 48 tuổi!), lỗi Kim "mất trí nhớ" (`P4-18`), lỗi Kim biết lăn tay nửa đêm (`P4-09` đọc đúng điều nghe ở `P3-26`), lỗi bà Hậu nhắm mắt mà nói *"nhìn thấy rõ hết"* (`P4-13`: *"tôi biết… rõ hết"*), lỗi Hưng tự mâu thuẫn pháp lý (`P4-16`), lỗi *"biếu mẹ một phần"* → *"biếu mẹ một phong bì"* (`P4-21`).
   - Khóa đủ xuất xứ & hành trình mọi đạo cụ (`P4-04` Tài đặt tờ cam kết lên bàn, `P4-05` Diễm lấy hộp mực từ ví, `P4-08` Ngoan đặt tờ dấu tay lên bàn, `P4-17` Nết cất đôi khuyên vàng, `P4-21` Nết đặt sổ đen xuống bàn, `P4-30` bà lấy vòng chỉ đỏ từ túi áo); sửa ống kính `35mm deep-focus` ở `P4-11` Shot 3, sửa thao tác 1 tay trái (`P4-17/18/26`), sửa bước xuống 2 bậc bếp có Nghĩa đỡ (`P4-29`), đồng bộ tiết trời hanh khô nắng ấm cuối năm (`~22°C`, bỏ phẩy quạt mùa đông `P4-31`, thêm vai mờ Nghĩa tại phòng công chứng), và cho **Nghĩa mặc lại `Nghĩa · Áo bảo hộ xanh`** ở cảnh khóa cổng kết phim `P4-32` (đóng trọn vòng tròn thị giác với `P1-01`).
5. **Đồng bộ tuyệt đối 112/112 ô giây `[TIMELINE]` ↔ `[AUDIO]`:** 0 dòng lệch ô giây, 0 lỗi rò rỉ nhãn kỹ thuật (`scene N`, `Gài #`, `Phần`, `Cảnh`).

---

## 4. Quy Trình Sản Xuất Trên Flow & Lệnh Dựng Full 1 Lần (Không Title)

### Bước 1 — Khóa tài nguyên trên Chrome cá nhân (dự án Flow)
- Tải lên toàn bộ **32 tệp** đã tạo sẵn trong `_san-xuat/refs/UPLOAD_TO_FLOW/` (**17 Bối cảnh sạch 0 chữ** gồm 9 Plate A + **8 Multi-Angle Set Plates `Plate B/C`**, **6 Bộ đồ nhân vật**, **9 Đạo cụ**) theo [`ASSETS_PHAN_2_4.md`](./ASSETS_PHAN_2_4.md).
- Điền đủ 3 lớp giọng theo [`VOICES_BY_AGE.md`](./VOICES_BY_AGE.md) vào ô `Tuỳ chỉnh đặc điểm giọng nói` của từng thẻ nhân vật.

### Bước 2 — Chạy clip theo chuỗi `Lưu khung hình`
- **Gợi ý chạy tiếp:** Đã có sẵn `P1-01` → `P1-04` trong `phan-1/clips/`; chạy tiếp `P1-05` → `P1-24`, sau đó cuốn chiếu Phần 2 (`P2-01`→`P2-28`) → Phần 3 (`P3-01`→`P3-28`) → Phần 4 (`P4-01`→`P4-32`). Luôn đính đúng `Plate B / Plate C` ghi ở dòng `[SET & BACKGROUND LOCK]` của từng clip!
- Luôn giữ `P1-01` → `P4-32` đặt tên khi tải về trong thư mục `clips/` của từng phần (`film/v2/phan-1/clips/`, `phan-2/clips/`, `phan-3/clips/`, `phan-4/clips/`), ví dụ `P1-01_...mp4`.

### Bước 3 — Kiểm định kép 112 prompt (nếu có chỉnh sửa)
```bash
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/audit_set_lock.py
```

### Bước 4 — Dựng từng phần hoặc dựng trọn bộ 27–28 phút 1 lần (chỉ hiệu ứng + chỉnh màu + chuyển cảnh + `-16.0 LUFS`, KHÔNG chèn title)
```bash
# Dựng riêng từng phần:
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-1
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-2
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-3
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py phan-4

# Dựng gộp FULL PHIM 4 Phần (112 clip ~ 27 phút, không title, không double-fade):
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py full

# Hoặc dựng FULL PHIM kèm đoạn Tua trước 8 giây (Cold Open không chữ, không tốn thêm credit):
python3 /Users/iseul-a/Documents/METACREW/TikTokSeries/hop-banh-quy-cua-me/_san-xuat/_tools/ghep_v2_full.py full --cold-open
```
