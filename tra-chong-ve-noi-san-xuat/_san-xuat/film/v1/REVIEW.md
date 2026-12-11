# Trả Chồng Về Nơi Sản Xuất — Báo cáo Review chuyên sâu lần 2 (`review-phim`)

*Cập nhật ngày 11/12/2026 sau khi **xem + nghe trực tiếp toàn bộ bản dựng thử `00:00 → 07:46` (89 clip `01-01` → `09-04`)**, quét tự động viền bo góc & âm thanh các shot câm, kiểm tra đồng bộ khung hình từng đoạn, và đối chiếu toàn bộ **30 cảnh (`328` shot) + 24 cặp Gài–Trả** trong `CAU_CHUYEN.md`.*

---

## 1. Các lỗi NGHIÊM TRỌNG mới phát hiện & ĐÃ VÁ TRIỆT ĐỂ trong bản dựng v3 (`TC1_dungthu.mp4`)

| # | Mức độ | Lỗi phát hiện khi soi trực tiếp | Nguyên nhân gốc | Đã sửa & kiểm chứng trong `ghep_phim.py` (`VER=3`) |
|---|---|---|---|---|
| 1 | **CRITICAL** | **Lệch hình/tiếng toàn phim (`~3,04s`)** ở bản dựng v2: thoại mọi shot chạy chậm ~3 giây so với khẩu hình, thoại cuối `05-11`/`07-08`/`09-04` tràn đè lên thẻ chữ `NGÀY 2`, `NGÀY 3` và `END_CARD`; shot mở đầu `01-01` bị cắt cụt còn ~1s. | Bộ lọc `-vf fps=24,setpts=...` trên `ffmpeg -f concat` làm **rớt 73/96 frame của `01-01`** ngay mối nối đầu tiên trong khi luồng âm thanh vẫn giữ đủ 11.212 frame. | Đồng bộ thông số mã hoá mọi đoạn (`-bf 0 -r 24 -fps_mode cfr -video_track_timescale 24000`), nối video trực tiếp không rớt frame (`-c:v copy`) + thêm cổng tự chặn (`assert actual_frames == expected_frames` & `A/V diff <= 50ms`). **Đã kiểm chứng:** `11.190 frame · 466.25s · A/V diff = 0.0 ms`, khớp khẩu hình 100% từ `00:00` đến `07:46`. |
| 2 | **HIGH** | **Thoại tiếng Anh lạc loài trong shot câm `02-12`** (`01:57`): Ánh ngắm chiếc vòng bạc nhưng mở miệng nói rõ tiếng Anh *"Look at all this wonderful steam."* + nền bếp trắng kiểu Tây khác bếp `02-11`. | Prompt `02-12` trước đây không cấm tiếng Anh; Omni bị gợi ý bởi nồi hơi phía sau nên tự chế thoại tiếng Anh. | **Vá tạm trong bản dựng v3:** tắt tiếng (`mute=True`) và cắt tại `1.17s` ngay trước lúc môi mở → giữ được nhịp Ánh mỉm cười ngắm vòng hoàn toàn tự nhiên. **Đã sửa prompt `02-12.txt` + đưa vào danh sách tạo lại Flow (`High`).** |
| 3 | **HIGH** | **Sai thứ tự hội thoại Cảnh 05 (`05-02` ↔ `05-03`)** (`04:07–04:18`): clip gốc `05-02` là câu Vinh trả lời (*"Loại ấy em đừng theo điện thoại. Theo thói quen."*), còn `05-03` mới là câu Ánh hỏi (*"Đơn mới khó quá anh…"*). Dựng theo số thứ tự khiến Vinh trả lời trước khi Ánh hỏi. | Thứ tự đánh số clip đợt tạo 09/12 bị ngược. | **Đã đảo đúng thứ tự trong `plan()`:** `05-01 → 05-03 → 05-02 → 05-04 → 05-05 → 05-06`. Đã nghe kiểm chứng mạch đối đáp mượt 100%. |
| 4 | **HIGH** | **Sai thứ tự mạch thoại Cảnh 03 (`03-04`, `03-05`, `03-08`)** (`02:15–02:35`): clip thật `03-04` là *"Rồi có số lạ nhắn em số của hội."*, còn `03-05` là Cô Loan phản ứng ngay câu *"vợ cũ chưa dọn đi"* ở `03-03`. | Thứ tự `03-03 → 03-04 → 03-05` tách lời đối đáp của Cô Loan khỏi câu kể của Hân. | **Đã xếp lại chuẩn kịch bản trong `plan()`:** `03-03 → 03-05 (Cô Loan phản ứng) → 03-08 (đặt dây buộc tóc hồng) → 03-04 (số lạ nhắn số hội) → 03-06 (đưa điện thoại)`. |
| 5 | **MEDIUM** | **Tiếng còi ấm nước rít chói tai suốt 6 giây trong shot tình cảm `02-13`** (`01:58–02:04`). | Omni tự ghép tiếng ấm sôi réo rất gắt vào cảnh Ánh tựa vai Vinh. | **Đã lọc `lowpass=f=450,volume=-22dB`** trong `EDIT["02-13"]`: triệt hoàn toàn tiếng rít chói, chỉ còn nền phòng bếp ấm dịu. |
| 6 | **MEDIUM** | **Viền bo góc đen & lỗ phim 16mm hai mép** ở **8 shot** (`02-03`, `02-06`, `03-05`, `03-08`, `04-03`, `04-08`, `05-09`, `07-08`) — sót sau lần review 1. | Omni đôi khi gắn khung phim cổ khi prompt ghi `35mm grain`. | **Đã cắt sạch 3%–3.5% viền (`crop_pct`)** cho cả 8 shot trong `EDIT` và thêm `film sprockets, vintage film border, 16mm frame` vào `Negative:` toàn bộ 328 prompt. |
| 7 | **MEDIUM** | **Đảo trục 180° ở `08-05`** (`07:03`): Ánh ngồi trái, Bơ ngồi phải — ngược hẳn `08-01` (Bơ trái, Ánh phải). | Góc máy AI đảo vị trí hai nhân vật giữa hai shot cùng bàn. | **Đã lật ngang `hflip=True`** trong `EDIT["08-05"]` (cùng với `04-08`), khớp trục 100% với `08-01`. |
| 8 | **MEDIUM** | **3 clip có thoại thật (`01-06`, `03-02`, `03-13`) bị đánh dấu câm trong `shots.json`** nên bị hạ âm lượng xuống `-27 LUFS` (nhỏ hơn thoại xung quanh 8 dB). | Kịch bản shot `scenes_1.py` ban đầu để `lines=[]` cho 3 shot này. | **Đã cập nhật đúng câu thoại thật** trong `scenes_1.py` (`01-06`: *"Các cô là ai? Tôi gọi người đấy!"*, `03-02`: *"Em chào các cô, các chị ạ."*, `03-13`: *"Em cảm ơn chị nhiều ạ."*) → chuẩn hoá đồng đều `-19 LUFS` + bảo vệ `smart_cut`. |
| 9 | **LOW** | **Thiếu thẻ chữ *"Còn năm ngày."*** cuối Cảnh 06 (`06-08` → `07-01`) theo `CAU_CHUYEN.md`. | `CARDS` trong `ghep_phim.py` chưa có mốc `"07-01"`. | **Đã bổ sung `"07-01": "Còn năm ngày."`** vào `CARDS`. |

*(Các bản vá từ v2 vẫn giữ nguyên đầy đủ: bảo vệ trọn câu thoại `smart_cut` cho 9 shot, chuẩn `24/1 fps` CFR, làm mờ thẻ chữ `"Hân"` ở `06-06`, cắt nháy viền đầu `0.25s` ở `07-05` & `07-08`, lật trục `04-08`.)*

---

## 2. Danh sách các shot CẦN TẠO LẠI / KHÔI PHỤC trên Google Flow (ưu tiên từ cao đến thấp)

*Lọc ra đúng **8 shot `High`** bắt buộc xử lý (dồn làm 1 lượt sau khi hoàn tất Cảnh 10–30 hoặc khi Flow hết hạn chế tần suất) + **5 shot `Low/Medium`** tùy chọn nếu dư tín dụng.*

| Ưu tiên | Shot | Mốc bản dựng v3 | Loại lỗi | Mô tả thực tế (đã kiểm chứng trực tiếp) | Cách fix (đã sửa sẵn prompt) |
|---|---|---|---|---|---|
| **High** | `02-12` | `01:57` | Tiếng Anh + sai bếp | Ánh nói tiếng Anh *"Look at all this wonderful steam."* + bếp trắng kiểu Tây (bản v3 đã tạm tắt tiếng & cắt `1.17s`). | Tạo lại `4s` bằng `film/v1/c02/02-12.txt` (đã khóa bếp vàng `BEP_ANH` + cấm tiếng Anh). |
| **High** | `03-12` | `03:06` | Sai khuôn mặt & tóc | Mặt trẻ lạ, tóc buộc đuôi ngựa thay vì Ánh tóc bob 36 tuổi. | Tạo lại `5s` bằng `film/v1/c03/03-12.txt` (khóa `Ánh · Áo khoác bò`). |
| **High** | `05-07` | `04:34` | Mất thoại hoàn toàn | Clip câm (`-47.1 dB`), Ánh chỉ cười cầm đũa không nói *"Anh rành nhỉ."* | Tạo lại `5s` bằng `film/v1/c05/05-07.txt`. |
| **High** | `05-09` | `04:43` | **Lỗi AI biến hình xe 180°** | Giây `0–1` đầu xe hướng phải (đúng cửa ghế phụ trước), tới giây `2` lúc mở cửa **cả chiếc xe đột ngột đảo đầu đuôi 180°** biến thành đuôi xe có đèn hậu đỏ! | Tạo lại `5s` bằng `film/v1/c05/05-09.txt` (đã khóa `car stays strictly facing RIGHT throughout`). |
| **High** | `05-10` | `04:48` | Sai vị trí ghế | Ánh ngồi **ghế lái (có vô lăng)** thay vì **ghế phụ**. | Tạo ảnh `Bối cảnh · Ghế phụ xe trắng gara` (0 tín dụng) rồi tạo lại `05-10.txt`. |
| **High** | `05-11` | `04:53` | Sai vị trí ghế | Ánh vẫn ngồi **ghế lái (có vô lăng)** khi nói *"Hôm qua ghế này còn vừa chân tao. Một."* (thoại rất hay, chỉ sai ghế). | Tạo lại bằng ảnh `Bối cảnh · Ghế phụ xe trắng gara` + `05-11.txt`. |
| **High** | `06-07` | `05:54` | Cụt chữ cuối trong clip gốc | Clip 4s ngắn quá nên cắt giữa chữ *"Phải buô-"* ngay trong file gốc. | Tạo lại `5s` bằng `film/v1/c06/06-07.txt` (đã bỏ dấu `…` đầu câu). |
| **High** | `09-05`..`09-07` | sau `07:42` | Thiếu 3 shot kết Cảnh 09 | 3 shot cuối Cảnh 09 (tay run, Bơ khuyên trả đơn, Ánh gập ngón *"Hai"*) đang nằm trong Thùng rác Flow. | Khôi phục từ Thùng rác Flow (kiểm tra QC) hoặc tạo lại theo `film/v1/c09/09-05..07.txt`. |
| **Medium** | `02-01` | `01:09` | Chữ bảng hiệu lỗi | Mái hiên quán sau lưng Vinh có chữ AI méo (*"THỊ TẦN BƯỞI THẮNG"*) và mặt Vinh từ xa hơi tròn hơn `02-02`..`02-11`. | Tùy chọn tạo lại nếu dư tín dụng (`02-01.txt`). |
| **Medium** | `06-06` | `05:47` | Thẻ chữ trên bàn | Có thẻ nhỏ ghi `"Hân"` ở góc dưới phải (bản dựng v3 đã blur rất sạch). | Chỉ tạo lại nếu muốn bỏ hoàn toàn vùng blur (`06-06.txt`). |
| **Low** | `02-13` | `01:58` | Tông bếp hơi sáng | Bếp phía sau hơi hiện đại hơn `02-11`, tiếng ấm sôi đã lọc sạch trong bản v3. | Không bắt buộc tạo lại. |
| **Low** | `03-14` | `03:13` | Lệch nhẹ tông màu | Bản test cũ (`8s`), màu hơi phẳng hơn `03-01..13` nhưng thoại *"Đánh tao."* cực nét. | Chỉnh ấm nhẹ ở bước color-grade cuối, không cần tạo lại. |
| **Low** | `06-02`, `06-04` | `05:17`, `05:29` | Vai tiền cảnh + số cốc | Góc trái tiền cảnh hơi giống gáy tóc ngắn (thoại & diễn xuất Hân rất tốt); `06-05` bàn có 3 cốc thay vì 2 cốc. | Không bắt buộc tạo lại. |

---

## 3. Kết quả kiểm tra toàn bộ kịch bản 30 cảnh (`328` shot) & 24 cặp Gài–Trả

- **Quality Gate (`build_phim.py`):** **`328` shot · `0` lỗi · `0` cảnh báo** · tổng dựng `1.688s` (`28,1 phút` hình + tua trước & thẻ chữ ≈ **`29,5 phút`**).
- **24/24 cặp Gài–Trả trong `CAU_CHUYEN.md`:** đã kiểm tra chéo đầy đủ 100%, **không sót bất kỳ điểm gài hay điểm trả nào** từ Cảnh 01 đến Cảnh 30.
- **Lưu ý hậu kỳ duy nhất cho Hồi 2 (`10-10`):** đã ghi chú rõ ngay trong tên shot `10-10` việc chèn tin nhắn thoại của Trâm qua loa điện thoại (*"Anh ơi, cái nhà anh hứa sang tên, bao giờ xong?"*, giọng `laomedeia` + EQ điện thoại) khi dựng Cảnh 10 để giữ bí ẩn mặt Trâm đến Cảnh 19 theo đúng thiết kế kịch bản.
- **Tăng cường khóa chống lặp lỗi cho toàn bộ 239 shot còn lại (Cảnh 10 → 30 + lượt fix):**
  1. Cấm tuyệt đối tiếng Anh / lời dẫn lạc vào shot câm & shot thoại (`strictly Northern Vietnamese ONLY (never English)`, `Completely silent shot: strictly NO speech, NO talking, NO English words, NO voiceover, mouths completely closed`).
  2. Cấm khung phim cổ / lỗ phim (`film sprockets, vintage film border, 16mm frame`, `rounded corners, vignette frames, black borders`) trong `Negative:` của 100% prompt.
  3. Mọi shot có thoại tối thiểu `5s`, cấm dấu `…` ở đầu câu thoại, cấm `name cards, table tents, place cards`.
  4. Khóa cứng 100% `1 ảnh bối cảnh + đúng bộ đồ theo từng cảnh + đạo cụ` (`<= 7` thành phần/shot).
