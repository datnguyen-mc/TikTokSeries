# Hộp Bánh Quy Của Mẹ · Review QC Phần 1 (Cảnh 01–06)

*10/12/2026 · Review theo skill `review-phim` (Senior Film Director & Final Quality Control Supervisor).*

**File phim được review:** `hop-banh-quy-cua-me/phim/phan-1/Hop_Banh_Quy_Cua_Me_Phan1.mp4`
**Hồ sơ đối chiếu:** `CAU_CHUYEN.md`, `NHAN_VAT_FLOW.md`, `film/v1/shots.json`, `film/v1/DUYET.md`, 11 ảnh tham chiếu nhân vật trong `refs/`, và `film/v1/_norm/edl.json`.

---

## 0. Bằng chứng đã thu thập trước khi đánh giá

- **`ffprobe` file xuất:** H.264 `1280×720` (16:9), `24 fps`, `yuv420p`, `332.000 s` (`05:32.00`), `98.69 MB`, `+faststart`; âm thanh AAC stereo `48000 Hz`, `247 kbps`, `332.000 s` (độ lệch hình–tiếng **`0.0000 s`**).
- **Khung hình đã xem:** 5 khung/bản × 160 clip gốc (`review/sheets/c01_p1.jpg` → `c06_p4.jpg`), bảng phóng 4 góc + đáy khung của cả 160 clip (`review/corners/c01_corners.jpg` → `c06_corners.jpg`), 11 ảnh tham chiếu nhân vật (`review/refs_sheet.jpg`), và 14 khung kiểm tra trực tiếp trên bản dựng xuất (`review/final_qc/final_qc_spotcheck.jpg`).
- **Âm thanh và thoại đã nghe trực tiếp:** nghe toàn bộ 86 bản thoại (43 shot thoại × 2 bản) và 14 bản không thoại có mức âm cao qua các cuộn `review/reels/*.mp4`, đối chiếu từng từ với `shots.json`, kiểm giọng Bắc, chất giọng từng nhân vật và khớp khẩu hình.
- **Đo kỹ thuật tự động trên bản xuất (`ffmpeg`):**
  - EBU R128: **`-16.1 LUFS`**, LRA `9.9 LU`, True Peak **`-1.8 dBFS`** (đạt chuẩn YouTube `-16 LUFS / -1.5 dBTP`, không clipping).
  - `blackdetect`: chỉ có 5 đoạn chuyển cảnh đen chủ ý (0,5 s giữa các cảnh) + đoạn mờ kết và thẻ kết (`05:28.71–05:32.00`); **0 khung đen lỗi**.
  - `freezedetect`: chỉ có đoạn Diễm ngồi lặng nghe điện thoại ở `06-11` (`05:14.92`, 0,83 s) và thẻ kết tĩnh; **0 khung đứng lỗi**.

---

## 1. Scene-by-Scene Review – Review theo từng cảnh

| Cảnh | Timestamp (bản dựng) | Thời lượng | Shot | Diễn biến & Đánh giá | Mức |
|---|---|---|---|---|---|
| 01 · Hộp bánh quy | `00:00.00–01:02.29` | 62,3 s | 15 | Mở bằng hiên nhà ba gian trong sương, tiêu đề phim rõ đẹp; gài hộp kim chỉ, tay đen dầu, cuộc gọi Tài từ chối, bà hái bưởi rồi ngã, Nết gọi chồng, Nghĩa chạy về. Mạch kể sắc, cảm xúc nâng tự nhiên. 1 lỗi nhỏ đạo cụ ở `01-05` (hộp sắt nhỏ hơn hộp xanh ở `01-02`/`01-04`). | **MINOR** |
| 02 · Ba cuộc gọi | `01:02.79–02:03.54` | 60,8 s | 13 | Hành lang viện → bà nằm bất động (dây truyền đúng tay phải) → y tá báo tai biến → 3 cuộc gọi đùn đẩy của Kim, Tài, Ngoan → Nghĩa bán xe máy → câu đắt "Mẹ thì chỉ có một" → siết tay một cái. Nhịp dựng rất tốt, âm lượng đồng đều. 1 lỗi nhỏ âm nền piano nhẹ ở `02-11`. | **MINOR** |
| 03 · Thăm mười phút | `02:04.04–02:56.58` | 52,5 s | 14 | 5 đôi giày bước vào → Diễm bịt mũi, chụp selfie rồi tắt cười ngay → Kim đặt phong bì ghi sổ → Ngoan đặt dầu gió → Tài không bắt tay đen dầu → Diễm trách Nết → 3 nhà bỏ về → nước mắt bà lăn xuống gối, Nết dỗ. Gây ức chế đúng ý đồ, giữ tốt hướng nhìn và gối trắng. 1 lỗi nhỏ nền ù nhẹ ở `03-09`. | **MINOR** |
| 04 · Chú út có hiếu mà | `02:57.08–03:44.21` | 47,1 s | 11 | Bác sĩ dặn cần người chăm → Diễm, Kim, Ngoan đồng loạt thoái thác (Lộc mở miệng rồi ngậm lại đúng motif) → Tài đùn cho út → Kim ghi sổ câu sửa mới "Mỗi nhà góp một phần. Chị ghi vào sổ." → bà ngồi xe lăn nghe hết → Nghĩa cài dép đưa mẹ về → Kim–Tài chốt "xong việc". Toàn bộ 11 shot sạch hình, sạch thoại, giữ đủ khăn vấn bà Hậu. | **PASS** |
| 05 · Tập nói | `03:44.71–04:37.58` | 52,9 s | 13 | Nết bón cháo, bóp tay, tập nói ("Ư…") → Nghĩa sửa xe khuya, đạp xe đạp sáng sớm → bà Xoan biếu trứng hỏi câu sửa mới "Ba nhà kia đã ai về thăm chưa?" → câu đắt "đẻ được Tài, được Lộc, được cả Kim. Lúc ốm thì còn mỗi Nghĩa." → Nết đi chợ sớm → bà vuốt tóc con dâu. Giữ đủ khăn vấn, đã crop sạch viền đen ở `05-10` và `05-13`. **1 lỗi MAJOR continuity ở `05-13`**: bà đưa tay phải vuốt tóc Nết thay vì tay trái (trái luật tay phải yếu). | **MAJOR** |
| 06 · Tin cây cầu | `04:38.08–05:28.79` | 50,7 s | 14 | Hưng tới quán bà Xoan trải bản đồ quy hoạch → báo tin cầu và giá 20 triệu/mét → bước đo đất → "Chục tỷ" → bà Xoan dằn ấm trà → Hưng gọi Diễm → Diễm sững người làm đổ sơn móng tay → gọi Tài về thăm mẹ → câu treo kết Phần 1 "Về sớm kẻo mất phần." trong gương. Bối cảnh gốc đa quán nước rất nhất quán; chữ nền "REUY SPA" ở `06-12` đã blur mượt. | **PASS** |

---

## 2. Character Consistency – Tính nhất quán nhân vật

So sánh xuyên suốt với 11 ảnh tham chiếu trong `refs/`:

| Nhân vật | Cảnh xuất hiện | Ngoại hình & Trang phục | Giọng thoại (nghe trực tiếp) | Kết luận |
|---|---|---|---|---|
| Bà Hậu (`BH1`/`BH2`) | 01–05 | Khớp mặt, tuổi, khăn vấn nhung đen, khuyên vàng, áo cánh nâu & áo bệnh nhân ở 100% shot chọn (đã loại 7 bản mất khăn vấn). **Lỗi continuity ở `05-13`:** dùng tay phải (tay yếu) vuốt tóc Nết. | Giọng `Gacrux` ấm trầm miền Bắc (`01-05`, `01-09`, `01-11`); tiếng `"Ư…"` nghẹn ở `05-04` rất thật. | **MAJOR** (do `05-13` dùng sai tay) |
| Nết (`NE1`) | 01–03, 05 | Mặt, tóc buộc thấp, áo sơ mi hoa nhí xanh than, quần đen giữ rất ổn định từ đầu tới cuối. | Giọng `Sulafat` dịu nhẹ miền Bắc, cảm xúc từ trìu mến (`01-04`), hoảng hốt (`01-13`, `01-14`) đến nén tủi (`05-08`) đều khớp. | **PASS** |
| Nghĩa (`NG1`) | 01–05 | Áo khoác jean bạc có miếng vá vai, mặt gầy da ngăm, mười đầu ngón tay đen dầu rõ ở `01-08` và `03-08`. Xe máy chỉ xuất hiện tới `02-10`, từ `05-06` chuyển sang xe đạp chở hòm đỏ đúng khóa continuity. | Giọng `Achird` trầm khàn, ngắn gọn, đồng nhất qua cả 4 cảnh có thoại. | **PASS** |
| Tài (`TA1`) | 01–04, 06 | Vest xám, áo trắng không cà vạt, đồng hồ vàng, chìa khóa ô tô xoay trên tay nhất quán suốt 5 cảnh. | Giọng `Alnilam` to trầm, trịch thượng, nhất quán 100%. | **PASS** |
| Kim (`KI1`) | 02–04 | Bộ lụa tím, tóc xoăn ngắn, vòng vàng kín hai cổ tay, sổ bìa đen, túi đen giữ chuẩn. | Giọng `Kore` sắc gọn, tính toán, khớp cả 2 bản cũ và câu sửa mới `04-06`. | **PASS** |
| Diễm (`DI1`) | 03–04, 06 | Váy đỏ đô, móng đỏ, kính râm cài tóc, túi kem, khăn giấy giữ chuẩn (đã loại bản nhân bản ở `06-12`). | Giọng `Zephyr` sáng sắc, câu cộc, rất nhất quán. | **PASS** |
| Lộc (`LO1`) | 03–04 | Sơ mi xanh kẻ cài kín cổ, kính gọng mảnh, nét mặt rụt rè, diễn đúng nhịp "mở miệng rồi ngậm" ở `04-04`. | Không có thoại ở Phần 1 (đúng kịch bản). | **PASS** |
| Ngoan (`NO1`) | 02–04 | Bộ lam xám trơn, búi tóc thấp, chuỗi hạt gỗ tay trái, không hình ảnh chùa/tượng/tôn giáo. | Giọng `Achernar` nhỏ nhẹ ngọt lạnh, giữ chuẩn cả 3 cảnh. | **PASS** |
| Bà Xoan (`XO1`) | 05–06 | Áo bà ba hoa, quạt nan cầm tay, nét mặt dân dã giữ khớp giữa cảnh 05 và 06. | Giọng `Pulcherrima` khàn nhanh rất đời, khớp câu sửa mới `05-07`. | **PASS** |
| Hưng (`HG1`) | 06 | Sơ mi hoa, đầu đinh, dây chuyền vàng, ví da kẹp nách giữ đồng nhất cả 7 shot cảnh 06. | Giọng `Puck` lanh lợi, nhanh mượt kiểu cò đất. | **PASS** |

---

## 3. Frame Composition, Camera & Image Quality

- **Bố cục & góc máy:** 80/80 shot chọn là một cú máy liền không cắt ngầm (đã loại 2 bản nhảy góc máy ở `01-15` và `02-10`), đúng cỡ cảnh và giữ ổn định trục 180° (đặc biệt cụm đối thoại sân `05-07` → `05-10` và cụm giường bệnh `02-12`/`02-13`, `03-13`/`03-14`).
- **Tỷ lệ khung & viền đen:** 100% đạt full 16:9 không viền đen, không bo góc (đã loại các bản bo góc và tự crop sạch `05-10`, `05-13`).
- **Chữ / logo / watermark:** 0 logo kênh, 0 watermark, 0 phụ đề AI lỗi (đã loại `05-04 86fd120c`, `02-11 f73cdb3f`, `06-10 d796c24c`). Vùng chữ nền mờ `"REUY SPA"` ở `06-12` đã được blur hòa vào tường hồng.
- **Thẻ chữ dựng phim:** tiêu đề `"HỘP BÁNH QUY CỦA MẸ · PHẦN 1 · ĐÙN"`, 6 thẻ mốc thời gian, 10 thẻ giới thiệu nhân vật và thẻ kết đều sắc nét, đủ dấu tiếng Việt, dễ đọc trên cả nền sáng lẫn nền tối.

---

## 4. Dialogue & Audio Review

- **Độ chính xác thoại:** 43/43 shot thoại đã nghe trực tiếp — **100% đúng lời kịch bản**, bao gồm cả 2 câu đã sửa vì chính sách Flow (`04-06`: *"Mỗi nhà góp một phần. Chị ghi vào sổ."* và `05-07`: *"Ba nhà kia đã ai về thăm chưa?"*). Không shot nào bị lặp từ, sai dấu, mất tiếng hay bị chặt âm cuối (các mốc cắt đã được nới phù hợp ở `01-11`, `01-14`, `02-03`, `04-06`, `05-07`, `06-07`, `06-09`).
- **Chất lượng & cân bằng âm:**
  - Mức âm toàn phim đạt **`-16.1 LUFS`**, True Peak **`-1.8 dBFS`**, LRA `9.9 LU` — chuyển shot mượt, không giật âm lượng giữa shot thoại và shot không thoại.
  - Có 2 điểm nhỏ còn lại từ âm gốc của Flow: `02-11` (`01:48.54–01:53.75`) có tiếng đàn piano nền rất nhẹ do AI tự sinh; `03-09` (`02:34.29–02:37.38`) có tiếng ù nhẹ kiểu quạt/xe nền ở đầu câu. Cả hai đều ở mức nhẹ, không làm khó nghe thoại.

---

## 5. Story, Continuity & Pacing

- **Gài – trả Phần 1 lên đủ:** hộp bánh quy kim chỉ (`01-02`→`01-05`), tay đen dầu (`01-08`→`03-07`/`03-08`), bán xe máy đổi xe đạp (`02-10`→`05-06`), siết tay 1 cái (`02-12`/`02-13`), Diễm che mũi & tầng 18 (`03-02`, `04-02`), Kim ghi sổ (`03-05`, `04-06`), Lộc mở miệng rồi ngậm (`04-04`), "Chú út có hiếu mà" (`04-05`), câu chốt "Tài, Lộc, Kim / còn mỗi Nghĩa" (`05-09`/`05-10`), cú móc kết Phần 1 "Về sớm kẻo mất phần." (`06-14`).
- **Độ dài thực tế Phần 1:** **`05:32`** (tăng ~18 giây so với ước tính ban đầu 5:14 nhờ giữ trọn nhịp thoại và phản ứng; 5/6 cảnh đạt ≥ 50 s, chỉ cảnh 04 là 47,1 s). Để toàn phim 30 cảnh chạm mốc ~30 phút, Phần 2–4 (cảnh 07–30) cần trung bình ~62–65 s/cảnh.

---

## 6. Final Technical QC

| Hạng mục | Kết quả |
|---|---|
| Khung đen ngoài ý muốn | 0 |
| Khung đứng hình ngoài ý muốn | 0 |
| Glitch / nhảy góc máy / nhân bản | 0 (đã loại toàn bộ ở bước chọn bản) |
| Audio clipping | 0 (True Peak `-1.8 dBFS`) |
| Lệch tiếng và hình | `0.0000 s` |
| Phụ đề / logo / watermark lỗi | 0 |
| Tỷ lệ khung hình & viền đen | 100% 1280×720 sạch viền |
| Mở đầu & kết Phần 1 | Có fade-in, tiêu đề phim, chuyển cảnh mờ đen 0,5 s giữa các cảnh, fade-out và thẻ kết Phần 1 |

---

## 7. Bảng lỗi còn lại trên bản dựng `Hop_Banh_Quy_Cua_Me_Phan1.mp4`

| Timestamp | Scene | Category | Description | Severity | Recommended Fix |
|---|---|---|---|---|---|
| `04:31.58–04:37.58` | Scene 05 (`05-13`) | Continuity | Bà Hậu dùng tay phải vuốt tóc Nết (trong khi từ cảnh 02 bà bị yếu tay phải, chỉ dùng tay trái). Cả 2 bản trên Flow đều mắc lỗi này vì Nết ngủ ở phía bên phải bà. | **MAJOR** | Tạo lại `05-13` trên Flow với bố cục đảo bên (Nết gục đầu ở phía bên TRÁI của bà) và ghi rõ `BaHau raises ONLY her LEFT hand to stroke Net's hair while her right arm rests motionless on her lap`, sau đó thay file vào `clips/` và chạy lại `ghep_phim.py`. |
| `00:17.50–00:23.04` | Scene 01 (`01-05`) | Prop Continuity | Hộp thiếc bà Hậu gõ nắp nhỏ và xám hơn so với hộp bánh quy sắt xanh tròn ở `01-02` và `01-04`. | **MINOR** | Chấp nhận được ở bản dựng Phần 1; nếu muốn khớp tuyệt đối đạo cụ thì tạo lại `01-05` có đính thêm `Đạo cụ · Hộp kim chỉ`. |
| `01:48.54–01:53.75` | Scene 02 (`02-11`) | Audio | Có tiếng đàn piano nền rất nhẹ do AI tự sinh dưới thoại (bản còn lại không có nhạc nhưng dính biển chữ AI lỗi `"OPT TÀI / HOSPITAL"` trên mái viện). | **MINOR** | Chấp nhận được vì rơi đúng cao trào *"Mẹ thì chỉ có một."* và mượt qua fade đuôi 0,3 s; khi lồng nhạc nền tổng thể cho phim có thể hòa chung một lớp piano nhẹ ở đoạn này. |
| `02:34.29–02:37.38` | Scene 03 (`03-09`) | Audio | Tiếng ù nền nhẹ (kiểu quạt/xe xa) ở 1 giây đầu của shot Tài nói *"Mười phút thôi, anh còn họp."* | **MINOR** | Chấp nhận được; có thể lọc high-pass/notch nhẹ nếu làm hậu kỳ âm thanh cuối cùng. |
| `02:23.62–02:26.88` | Scene 03 (`03-06`) | Dialogue | Từ *"an"* trong *"Con cầu an cho mẹ rồi ạ."* hơi sáng âm nhẹ (hơi ngả *"en"*), vẫn hiểu rõ nghĩa. | **MINOR** | Chấp nhận được. |
| `00:00.00–05:32.00` | Phần 1 | Pacing / Scope | Đây là bản hoàn chỉnh Phần 1 (6/30 cảnh, 5:32); chưa có đoạn tua trước 8 s (cần cảnh 16, 21, 25) và nhạc nền tổng thể (Flow Music). | **MINOR** | Khi quay xong Phần 2–4, chỉ cần thêm clip vào `clips/` và chạy lại `_tools/ghep_phim.py` (đã viết sẵn khung `COLD_OPEN`). |

---

## 8. Final Verdict – Kết luận cuối cùng

1. **Tổng số cảnh đã kiểm tra:** 6/6 cảnh Phần 1 (80/80 shot, đối chiếu từ 160 clip gốc).
2. **Tổng số lỗi còn lại trên bản dựng xuất:** 6 (đã loại bỏ hoàn toàn hơn 20 lỗi CRITICAL/MAJOR ở vòng chọn bản và dựng).
3. **Số lỗi CRITICAL:** 0.
4. **Số lỗi MAJOR:** 1 (`05-13` bà Hậu dùng tay phải vuốt tóc Nết).
5. **Số lỗi MINOR:** 5 (`01-05` cỡ hộp, `02-11` piano nhẹ, `03-09` ù nhẹ, `03-06` phát âm nhẹ, phạm vi Phần 1).
6. **Danh sách cảnh nên sửa trước khi phát hành bản full 30 phút:** Cảnh 05 (tạo lại duy nhất 1 shot `05-13`).
7. **Danh sách cảnh giữ nguyên được ngay:** Cảnh 01, 02, 03, 04, 06 (79/80 shot đạt chuẩn phát hành).
8. **Tính nhất quán nhân vật:** **92/100** (10 gương mặt, trang phục, khăn vấn, đạo cụ và 10 giọng Bắc giữ cực kỳ ổn định; trừ duy nhất lỗi tay phải ở `05-13`).
9. **Chất lượng hình ảnh:** **93/100** (màu sắc đồng nhất, sạch logo/phụ đề/viền đen, 0 cắt ngầm).
10. **Chất lượng thoại và âm thanh:** **91/100** (100% đúng lời thoại kịch bản, giọng Bắc tự nhiên, đồng bộ 0.000 s, chuẩn `-16.1 LUFS / -1.8 dBFS`).
11. **Chất lượng dựng phim:** **94/100** (nhịp kịch chặt, giữ đủ phản ứng đắt, nối âm nền mượt, chữ tiêu đề & thẻ thời gian đẹp).
12. **Điểm tổng thể Phần 1:** **92/100**.

**FINAL RELEASE DECISION: APPROVED WITH MINOR FIXES** *(dùng phát hành riêng tập Phần 1 hoặc duyệt nội bộ đạt rất cao; trước khi ghép bản FULL 30 phút nên tạo lại duy nhất shot `05-13` để khóa chặt continuity tay trái của bà Hậu).*
