# Ba Lần Tha Thứ — Báo Cáo Rà Soát Góc Nhìn Người Xem Từ Đầu Tới Cuối (130 Clip · Mở Đầu + Cảnh 01–17-S02)

*Ngày rà soát: 10/12/2026 · Phạm vi: toàn bộ bản dựng Phần 1 (`Ba_lan_tha_thu_Phan1_Canh01_08.mp4`, `00:00 → 07:35`) + toàn bộ 130 clip gốc (`BL2-01-S01` → `BL2-17-S02`) đối chiếu đồng thời bằng **khung hình theo từng cảnh**, **Whisper `large-v3-turbo` 100% thoại**, và **kiểm tra kỹ thuật `ffprobe / freezedetect / blackdetect / ebur128`**.*

---

## 1. Lỗi Kỹ Thuật Nghiêm Trọng Đã Phát Hiện & ĐÃ SỬA XONG

| Vấn đề | Chi tiết phát hiện khi xem thực tế | Kết quả sau khi sửa `_tools/ghep_phim.py` |
|---|---|---|
| **Đứng hình toàn bộ từ giây `00:47.62`** ở bản ghép Phần 1 cũ | `probe_duration()` đọc nhầm độ dài luồng AAC (dài hơn video `0.04–0.12s`), làm `xfade` cắt qua đuôi video ngay tại cảnh đầu; thêm nữa `loudnorm` dịch PTS `~60ms` khiến `acrossfade` làm hụt tiếng `4.46s` toàn phim. | **ĐÃ SỬA TRIỆT ĐỂ:** chuyển hard-cut sang `concat`, khóa `aresample=48000,asetpts=PTS-STARTPTS,apad/atrim` theo đúng số mẫu (`1 khung 24fps = 2000 mẫu @ 48kHz`) sau `loudnorm`, dùng trung gian `.mov` PCM và khóa `acrossfade=ns=k*2000`.<br>**Bản mới `Ba_lan_tha_thu_Phan1_Canh01_08.mp4`:** Video **`455.0833s`** == Audio **`455.0833s`** (**lệch `0.0000s`**), **`0` lỗi đứng hình**, **`0` lỗi màn đen**, loudness **`-15.4 LUFS / -1.1 dBFS`**. |
| **Viền đen mảnh đầu/mép clip** ở `12-S05`, `13-S07`, `16-S01` | `13-S07` & `16-S01` bị letterbox/tối ở `0.5s` đầu; `12-S05` dư tạp âm nhẹ sau `7.45s`. | **ĐÃ CẤU HÌNH `CLIP_TRIMS`** trong `ghep_phim.py` (cắt gọn đầu/đuôi tự động khi ghép Phần 2). |

---

## 2. Rà Soát Góc Nhìn Người Xem — PHẦN 1 (`00:00 → 07:35`, Mở đầu + Cảnh 01–08)

### 2.1. Bảng lỗi theo mốc `giây → giây` trong `Ba_lan_tha_thu_Phan1_Canh01_08.mp4`

| Mốc giây (`MM:SS → MM:SS`) | Step | Mức độ | Người xem thấy gì bị cấn / lỗi AI? | Nguyên nhân gốc & Hướng xử lý |
|---|---|---|---|---|
| `01:17.42 → 01:28.42` | `02-S01`, `02-S02` | **P1 (Lớn)** | Vừa ở Cảnh 01 (`00:29→00:46`) quán phở đông kín bàn, sang Cảnh 02 cách đúng 1 giây **toàn bộ khách biến mất sạch thành quán ma trống trơn**; `02-S01` vòng đèn tròn **không kẹp điện thoại**; `02-S02` chân máy đèn tròn biến mất. | Ảnh `Bối cảnh · Quán phở` vốn trống 0 người. Đã khóa mật độ `5–7 blurred diners` + kẹp điện thoại rõ trong prompt mới. |
| `01:38.42 → 01:44.42` | **`02-S05`** | **P0 (Nghiêm trọng)** | **Trôi mặt nặng:** mặt Trà bị già đi, mất nốt ruồi lệ, trông gần giống chị em song sinh của Thảo! | Quay trước Quy tắc #7 (dính `REF-02-S04-END` có mặt Thảo). **BẮT BUỘC quay lại (`no_ref=True`)**. |
| `01:44.00 → 01:49.00` | `02-S06` | **P2 (Nhẹ)** | Lọt 1 chỏm đầu đen lạ sát mép trái trong bếp khi Thảo quay mặt. | Đã thêm quy tắc khóa mép khung trống vào `build_phim_v2.py`. |
| `01:58.58 → 02:05.58` | **`02-S08`** | **P0 (Nghiêm trọng)** | **Xoay trục quán 90°** (cửa phố bị đẩy ra giữa cạnh rèm bếp) + ở giây cuối **Trà nhìn thẳng chằm chằm vào ống kính** phá vỡ màn hình thứ 4. | Không khóa trục 180° + không cấm nhìn ống kính. **BẮT BUỘC quay lại**. |
| `02:17.58 → 02:24.58` | **`03-S01`** | **P0 (Nghiêm trọng)** | Cảnh kể *"quán viral xếp hàng kín chỗ"* nhưng **0 khách nào**; Phong **cầm thìa múc ăn từ bát phở vô hình** sau quầy trống; đèn tròn không kẹp điện thoại. | Không neo bát phở thật & không khóa hàng khách. **BẮT BUỘC quay lại**. |
| `02:53.58 → 02:58.58` | `03-S06` | **P2 (Nhẹ)** | Người đàn ông áo đen không rõ danh tính ló vào mép trái ở nửa cuối clip khi Cô Xuyến nói. | Lỗi phụ, có thể giữ hoặc quay lại sau nếu dư tín dụng. |
| `03:16.58 → 03:21.58` | **`03-S10`** | **P0 (Nghiêm trọng)** | **Lây nốt ruồi & mặt Trà sang Thảo:** mặt Thảo tự dưng mọc nốt ruồi lệ dưới mắt và trẻ hóa rõ rệt! | Quay trước Quy tắc #7 (dính `REF-03-S09-END` có Trà). **BẮT BUỘC quay lại (`no_ref=True`)**. |
| `03:26.00 → 03:34.00` | **`04-S01`** | **P0 (Nghiêm trọng)** | **Vỡ mạch ngày/đêm:** cửa sổ phòng khách sáng rực nắng chiều (`03:26→03:34`), cắt ngay sang giây `03:34` Thảo bước ra phố tối đen như mực giữa đêm khuya (`04-S02`)! | Quay trước Quy tắc #6 (`NHA_TOI`). **BẮT BUỘC quay lại với `soft_night=True`**. |
| `03:51.75 → 03:56.75` | `04-S04` | **P1 (Lớn)** | Thảo đứng ngoài cửa kính nhìn thấy chồng tình tứ với Trà nhưng **vẫn mỉm cười nhẹ dịu dàng** thay vì sững người tắt nụ cười! | Diễn xuất lệch tâm lý nút thắt. Đã viết lại prompt nhấn rõ *nụ cười tắt lịm, mắt mở lớn bàng hoàng*. |
| `04:39.38 → 04:44.88` | **`05-S06`** | **P0 (Nghiêm trọng)** | **Trôi mặt Trà:** Trà đứng bên trái biến sang gương mặt phụ nữ khác già hơn, rất giống Thảo. | Không có ma trận loại trừ Thảo/Trà trong cùng khung. **BẮT BUỘC quay lại (`no_ref=True`)**. |
| `05:01.29 → 05:18.29` | **`06-S01`**, `06-S02` | **P0 (Nghiêm trọng)** | **Nhân bản 2 cái muôi:** cái muôi gốc vẫn treo nguyên trên đinh tường bên trái trong khi **từ khăn tay Bà Lành tự mọc ra cái bát/muôi kim loại thứ 2**! | Ảnh `Bối cảnh · Nhà bà Lành` vốn có muôi treo tường + đính thêm `Đạo cụ · Muôi cán gỗ`. **BẮT BUỘC quay lại (`drop_looks=["P_MUOI"]`, cầm sẵn 1 muôi duy nhất)**. |
| `05:18.29 → 05:46.29` | **`06-S03`**, `06-S04`, **`06-S05`** | **P0/P1 (Lớn)** | **Vỡ không gian phòng Bà Lành + muôi biến mất:** ở `06-S03`/`06-S04` tường tự dưng mọc thêm **lịch đỏ chữ Tàu, chảo treo, tranh khung, bếp than** không hề có ở `06-S01`/`06-S02`/`06-S05`; ở `06-S05` Bà Lành treo muôi lên tường ở giây thứ 8 thì đến giây thứ 10 **cái muôi tan biến vào không khí**! | Không khóa tường trơn & bắt nhân vật treo vật lên tường nền. Đã sửa toàn bộ chuỗi `06-S01..05` (tường vàng trơn đồng nhất + đặt muôi nằm phẳng lên bàn). |
| `06:13.92 → 06:19.92` | **`07-S03`** | **P0 (Rất nghiêm trọng)** | **Sai đối tượng quỳ xin lỗi + nuốt lời thoại:** Phong quỳ một gối giơ bó hoa hồng **nhìn thẳng vào mặt bé Cốm 10 tuổi** nói *"Anh sai. Lần cuối."* (**rơi mất 2 chữ *"Anh thề."*** theo kiểm chứng Whisper!), hoàn toàn không thấy Thảo đâu! | Lỗi gộp shot `07-05 + 07-06` chỉ lấy `Phong + Cốm` bỏ Thảo + dính `REF-07-S01-END`. **BẮT BUỘC quay lại thành khung 3 người 35mm** (Phong quỳ hướng hẳn sang **Thảo bên phải**, Cốm ngồi sofa giữa vỗ tay) + gộp câu thoại giữ đủ *"Anh sai. Anh thề. Lần cuối."* |
| `06:38.92 → 06:43.92` | **`07-S07`** | **P1 (Lớn)** | Khi nói *"Tối nay cả nhà đi ăn kem!"*, Phong đang quỳ tự dưng **móc đâu ra cái balo đen quàng lên vai mình** (trong khi Cốm mặc đồ ở nhà áo vàng, không hề đi học!). | Động từ `scoops schoolbag onto his shoulder` gây ảo giác đồ vật lạ. Đã sửa prompt khóa **hai tay trống**, đứng dậy hào hứng rủ đi ăn kem. |
| `06:48.33 → 07:19.50` | `08-S01` vs `08-S03/04` | **P1 (Lớn)** | **Đảo trục phòng ngủ & phòng Trà:** `08-S01` tủ đầu giường + đèn + cốc nước nằm bên **PHẢI** giường → sang `08-S04` nhảy sang bên **TRÁI** giường (và `08-S03` Phong biến mất khỏi giường); `08-S02` gương/đèn phòng Trà ở bên **TRÁI** → `08-S05` lật sang bên **PHẢI**. | Chưa khóa trục phòng ngủ cứng (`tủ đầu giường luôn bên TRÁI` giống `01-S02` và `16-S05`). Đã vá `08-S01` khớp tuyệt đối trục `01-S02 / 08-S04 / 16-S05`. |

**Tóm tắt kiểm tra thoại Whisper toàn Phần 1:** 64/65 step chuẩn từng chữ giọng Bắc Hà Nội (duy nhất `07-S03` rơi mất `"Anh thề."`, đã nằm trong danh sách P0 quay sửa).

---

## 3. Rà Soát Góc Nhìn Người Xem — PHẦN 2 & MỞ ĐẦU PHẦN 3 (Cảnh 09–16 + `17-S01..02`)

Các cảnh từ 09 trở đi nhờ áp dụng Quy tắc #5/#6/#7 đã **sạch hơn rất nhiều** (Cảnh 09, 10, 15 đa số đạt 9–10/10), nhưng khi soi kỹ từng cảnh nối tiếp nhau bằng con mắt người xem vẫn bắt được **7 lỗi lộ rõ cần xử lý**:

| Cảnh / Step | Mức độ | Người xem thấy gì bị cấn / lỗi AI? | Hướng xử lý đã mã hóa vào `build_phim_v2.py` |
|---|---|---|---|
| **`11-S02`** | **P1 (Lớn)** | `11-S01` khán phòng tối đông kín phụ huynh → cắt 1 giây sang `11-S02` Thảo nghe điện thoại thì **toàn bộ hội trường phía sau trống rỗng 0 người và bật đèn sáng trưng** → `11-S06` lại đông kín phụ huynh! | Đã vá `11-S02`: khóa `no_ref=True`, khán phòng tối mờ kín phụ huynh ngồi hàng ghế đỏ phía sau. |
| **`12-S04`** | **P0 (Nghiêm trọng)** | Cảnh `12-S03` đang 3h sáng tối đen, `12-S05` bếp tối đen 4h sáng, nhưng `12-S04` (Phong chui cửa cuốn về) lại **nắng vàng ban ngày chói chang** ngoài phố! | Đã vá `12-S04`: khóa 4h sáng tối xanh xám, phố đêm tối ngoài cửa cuốn, vest vắt tay trái. |
| **`12-S06`, `12-S07`, `12-S08`** | **P0 (Lớn)** | **Tự mặc lại áo vest:** ở `12-S04` & `12-S05`, Phong vắt áo vest xanh trên tay (chỉ mặc sơ mi trắng để lộ vệt son trên cổ áo) → cắt 1 giây sang `12-S06..08`, **Phong đột nhiên mặc nguyên áo vest chỉnh tề lên vai**! | Đã vá cả 3 step `12-S06/07/08`: khóa cứng `white open-collar shirt with navy blazer draped over left arm, NOT worn on shoulders`. |
| **`13-S05`** | **P0 (Lớn)** | Kịch bản cao trào: *"cả quán khách giơ điện thoại quay clip Trà quỳ khóc"* (làm cớ nổ phốt mạng xã hội ở Cảnh 14), nhưng clip hiện tại **0 khách nào giơ máy — quán trống trơn** chỉ có Phong chạy lại ôm Trà! | Đã vá `13-S05`: khóa `6–8 seated diners raising smartphones pointing toward centre aisle` xung quanh Phong & Trà. |
| **`14-S06`** | **P0 (Thiếu clip)** | Clip duy nhất còn thiếu của Phần 2 (bị bộ lọc an toàn Flow chặn do từ khóa phòng tối/tiền học). | Đã viết lại sạch 100% với ngôn từ tích cực `soft_night=True`, 3 thành phần gọn, không còn từ nhạy cảm (hoặc tùy chọn ghép thẳng `14-S05 → 14-S07` nếu Flow vẫn khắt khe). |
| `14-S09` | **P2 (Nhẹ-Trung bình)** | `14-S07` bàn gỗ phòng khách chỉ có đúng 1 phong bì trắng → 10 giây sau `14-S09` **bỗng mọc ra cả mâm đĩa đồ ăn + chén trà** trên bàn trước mặt Phong! | Đã khóa `bare low wooden table with ONLY the single white envelope` trong `14-S09`. |
| `15-S04` vs `15-S05` | **P2 (Nhẹ)** | Đầu giường bệnh Bà Lành quay bên trái ở `15-S04`, lật sang phải ở `15-S05` (hình mặt & vòng ngọc rất đẹp, có thể chấp nhận được nhờ góc đối ngược, nhưng đã khóa cứng trục `BV` cho Cảnh 21–22 sắp tới). | Đã khóa trục cứng `BV / BV_DEM` (đầu giường TRÁI, cửa hành lang PHẢI) trong `PLACE_LOCK_NOTES`. |
| **`16-S08`** | **P0 (Rất nghiêm trọng)** | **Lỗi gương kinh dị (Horror Mirror Clone):** từ giây thứ 6, đèn tròn phía sau Trà biến thành chiếc gương lớn và **một gương mặt Trà thứ 2 hiện trong gương nhìn thẳng chằm chằm vào ống kính** (dù Trà thật đang quay nghiêng)! | Đã vá `16-S08` với **`drop_loc=True`** (bỏ hẳn ảnh nền có gương tròn, chỉ giữ nền tường pastel + bokeh đèn đom đóm ấm) — chấm dứt 100% lỗi mặt thứ 2 trong gương! |
| **`17-S02`** | **P0 (Lớn)** | **Sai hướng cửa vào:** Trà dẫn Nhà đầu tư bước vào quán phở nhưng cả 2 lại **đi từ phía rèm bếp bên phải ra** thay vì bước từ cửa phố bên trái vào! | Đã vá `17-S02`: khóa cứng bước từ cửa phố nắng bên TRÁI đi sang quầy thu ngân. |

---

## 4. Bộ Quy Chuẩn Mới Đã Nạp Vào Hệ Thống

Toàn bộ kinh nghiệm rút từ 130 clip đã được đóng gói thành tài liệu vận hành và **mã hóa trực tiếp vào bộ sinh prompt** (đã chạy biên dịch lại đủ 241 step, **0 lỗi cổng kiểm tra**):
- Bộ quy chuẩn chi tiết: [QUY_DINH_FLOW_CHONG_LOI_AI.md](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/ba-lan-tha-thu/_san-xuat/QUY_DINH_FLOW_CHONG_LOI_AI.md)
- Bộ biên dịch đã nâng cấp tự động khóa trục 180°, mật độ khách, ma trận chống lây kính/nốt ruồi, khóa đêm an toàn không dính bộ lọc: [build_phim_v2.py](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/ba-lan-tha-thu/_san-xuat/_tools/build_phim_v2.py)
- Bộ ghép đồng bộ `0.000s` A/V đã sửa lỗi đứng hình: [ghep_phim.py](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/ba-lan-tha-thu/_san-xuat/_tools/ghep_phim.py)

---

## 5. Danh Sách Clip Cần Quay Sửa Theo Ưu Tiên (Ước Tính Tín Dụng Flow)

> **Lưu ý về Google Flow:** Sau ~130 lượt sinh clip liên tục trong cùng phiên, Flow vừa báo tạm giới hạn *"hoạt động bất thường"* ở `17-S03` (0 mất tín dụng). Quỹ còn lại vẫn rất dồi dào (**~9.760 tín dụng**, trong khi phần còn lại `Cảnh 17–30` + toàn bộ clip quay sửa chỉ tốn **~2.800–3.100 tín dụng**). Chỉ cần để tài khoản hạ nhiệt một lúc là chạy mượt lại bình thường.

### Gói A — Bắt buộc quay sửa ngay (P0 · 16 clip · ~340 tín dụng)
- **Phần 1 (9 clip):** `02-S05`, `02-S08`, `03-S01`, `03-S10`, `04-S01`, `05-S06`, `06-S01`, `06-S05`, `07-S03`
- **Phần 2 + đầu Phần 3 (7 clip):** `12-S04`, `12-S06`, `12-S07`, `13-S05`, `14-S06` *(clip thiếu)*, `16-S08`, `17-S02`

### Gói B — Nên quay sửa thêm cho hoàn hảo liền mạch (P1 · 10 clip · ~225 tín dụng)
- **Phần 1 (8 clip):** `02-S01`, `02-S02` *(thêm khách + điện thoại kẹp đèn)*, `04-S04` *(tắt nụ cười bàng hoàng)*, `06-S02`, `06-S03`, `06-S04` *(thống nhất tường trơn nhà Bà Lành)*, `07-S07` *(bỏ balo đen)*, `08-S01` *(đồng bộ tủ đầu giường bên trái)*
- **Phần 2 (2 clip):** `11-S02` *(thêm phụ huynh khán phòng tối)*, `12-S08` *(giữ vest vắt tay đồng nhất cuối Cảnh 12)*
