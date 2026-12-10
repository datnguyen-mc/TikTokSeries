# Duyệt clip · Hộp Bánh Quy Của Mẹ (Phần 1 · Cảnh 01–06)

- **Dự án Flow:** [Hộp Bánh Quy Của Mẹ](https://flow.google.com/project/2eddfe30-8d70-4d0f-88e1-2675d3957a4a)
- **Clip gốc:** `film/v1/clips/HBQ_<shot>_<id8>.mp4` (đủ 80 shot × 2 bản = 160 clip, 1280×720, 24 fps).
- **Ảnh tham chiếu nhân vật:** `refs/` (11 ảnh Phần 1: `BH1`, `BH2`, `NE1`, `NG1`, `KI1`, `TA1`, `DI1`, `LO1`, `NO1`, `XO1`, `HG1`).
- **Hồ sơ soát:** `film/v1/review/metrics.json`, `review/sheets/cNN_pK.jpg` (5 khung/bản), `review/corners/cNN_corners.jpg` (phóng 4 góc + đáy), `review/reels/*.mp4` (nghe trực tiếp toàn bộ 86 bản thoại và 14 bản không thoại có mức âm cao).
- **Bản chọn máy đọc:** `film/v1/picks.json` (dùng bởi `_tools/ghep_phim.py`).

## Tóm tắt kết quả soát kỹ thuật (160 clip)

| Hạng mục | Cách soát | Kết quả |
|---|---|---|
| Độ phân giải & khung hình | `ffprobe` | 160/160 đạt 1280×720, đúng độ dài đặt (`04-06` tạo 6 s thay vì 4 s, dư an toàn cho thoại) |
| Khung đen (`blackdetect`) | `ffmpeg` | 0 clip lỗi |
| Nhảy góc máy ngầm (`scene > 0.38`) | `ffmpeg` + xem khung | Phát hiện 2 bản bị nhảy góc máy giữa shot: `01-15 c79f8410` (2,5 s) và `02-10 d6576366` (4,0 s) → **đều đã loại** |
| Phụ đề / chữ / logo / bo góc | Phóng 4 góc + đáy khung | Loại `05-04 86fd120c` (in đè phụ đề "Ừ..."), `02-11 f73cdb3f` (biển chữ AI lỗi trên mái viện), `05-01 185bb640`, `05-05 2455b979`, `06-14 d4c01043` (bo góc khung hình đen), `06-12 ec524d00` (nhân bản Diễm); làm mờ nhẹ chữ nền mờ "REUY SPA" ở `06-12 850ff46b` |
| Viền đen (letterbox) | Đo độ sáng dải trên/dưới | Loại các bản có viền đen khi bản kia sạch (`02-06`, `03-02`, `04-02`, `05-01`, `05-04`). Riêng `05-10` (cả 2 bản) và `05-13 5f90d229` (giữ khăn vấn) được `_tools/ghep_phim.py` tự động crop sạch về 16:9 |
| Khăn vấn bà Hậu (`BH1`) | So với `refs/BH1_BaHau_ao_canh_nau.jpg` | Phát hiện Flow bỏ mất khăn vấn ở 6 bản (`04-07 f1111226`, `04-08 9da108e7`, `04-11 3d7addac`, `05-01 185bb640`, `05-04 86fd120c`, `05-11 b2ef00e2`, `05-13 58adfdc9`) → **đã chọn bản còn đủ khăn vấn ở cả 7 shot** |
| Nghe thoại trực tiếp | Nghe toàn bộ 86 bản thoại | Phát hiện và loại: `06-13 9e6c316f` (mất tiếng hoàn toàn), `04-10 98ad4741` / `05-03 9a55acea` / `06-09 9a9ac07b` (cụt âm cuối), `02-12 1109d85c` / `03-06 c143e8cd` / `03-07 b0033265` / `03-10 e5b985ac` (tiếng ù nhiễu nền) |
| Giọng Bắc & nhất quán giọng | Nghe toàn bộ 10 nhân vật | 10/10 nhân vật giữ đúng giọng Bắc, đúng sắc thái và đúng thoại kịch bản (gồm 2 câu sửa `04-06` và `05-07`) |

---

## Cảnh 01 · Hộp bánh quy (15/15 shot)

| Shot | Chọn | Bản loại | Ghi chú & Chỉnh cắt |
|---|---|---|---|
| 01-01 | `b7d322fc` | `f7e0b51b` | Sương sớm, tiếng gà gáy tự nhiên, không nhạc không thoại |
| 01-02 | `6a6f3533` | `d79b2110` | Mở hộp bánh quy sắt màu xanh rõ kim chỉ, đặt nắp gọn |
| 01-03 | `12fae3cc` | `68faa11b` | Bà Hậu xâu kim vá vai áo bảo hộ xanh trên hiên, tư thế tự nhiên |
| 01-04 | `11e4584e` | `7b434001` | Đúng hiên gỗ và hộp xanh trơn (bản loại đổi hiên cột trắng + hộp in hình bánh). `cut=3.5` gọn sau tiếng cười nhẹ |
| 01-05 | `aa93e49b` | `c0866dbe` | Giữ đúng cỡ trung của `01-03`, tiếng gõ nắp hộp rõ giữa hai câu, thoại rõ (lưu ý nhỏ: hộp hơi nhỏ so với hộp xanh) |
| 01-06 | `128a572f` | `d15b638e` | Khói cháo bốc rõ, Nết thổi cháo dịu dàng (bản loại tiếng cười hơi gắt) |
| 01-07 | `2a4c4291` | `d49be670` | Bong bóng nước rõ khi Nghĩa thử săm |
| 01-08 | `69ece222` | `db70a569` | Cận sát mười đầu ngón tay đen dầu miết miếng vá (đúng motif phim) |
| 01-09 | `c5685bd2` | `8641d37e` | Ánh mắt trông ngóng ấm áp, thoại "Cuối năm giỗ bố, con về nhé." gọn trước 3 s |
| 01-10 | `22a5830a` | `95127c26` | Tài liếc đồng hồ vàng đúng kịch bản, giọng `Alnilam` chắc gọn |
| 01-11 | `e8834d9c` | `b18762aa` | Hạ điện thoại rồi cầm sào hái bưởi nối mượt từ `01-09`/`01-10`. `cut=3.85` giữ trọn âm "nó" |
| 01-12 | `f41493c7` | `0c05cda8` | Quả bưởi rơi nảy và lăn dừng gọn sát chậu sành |
| 01-13 | `d79a4e44` | `bf5f2cac` | Nết thả rổ rau chạy thẳng qua cửa bếp ra sân đúng trục không gian. `cut=3.2` giữ trọn cú chạy |
| 01-14 | `ee9c4d79` | `bf70638f` | Khung gọn sát cây bưởi, thấy rõ quả bưởi và sào tre. `cut=4.4` giữ trọn "Anh Nghĩa ơi! Mẹ ngã rồi!" |
| 01-15 | `f576aa57` | `c79f8410` | Một cú máy liền mạch; loại `c79f8410` vì nhảy góc máy ngầm ở 2,5 s |

## Cảnh 02 · Ba cuộc gọi (13/13 shot)

| Shot | Chọn | Bản loại | Ghi chú & Chỉnh cắt |
|---|---|---|---|
| 02-01 | `abbd7c59` | `6204a427` | Có nhân viên y tế đi ngang cuối hành lang, không chữ/logo |
| 02-02 | `7d69e9cd` | `2780a2ff` | Bà nằm bất động đúng trạng thái tai biến, dây truyền rõ ở tay phải yếu |
| 02-03 | `12092b8e` | `f82262c3` | Thoại y tá rất rõ, không có tiếng chuông ù lạ như bản loại. `cut=6.4` |
| 02-04 | `0f474c60` | `9f4bb9bc` | Giọng Nghĩa trầm, kìm nén rất xúc động: "Chị ơi, chị về với mẹ được không?" |
| 02-05 | `bbd8f3b9` | `326a443c` | Sạch nền (bản loại có bóng mặt Kim bị méo trong gương bên trái), cuốn sổ đen trên tủ kính, thoại sắc lạnh |
| 02-06 | `4f2cfd2b` | `e12285eb` | Sạch khung hình (bản loại có viền đen 20/20 px), cận mặt Nghĩa rất đạt |
| 02-07 | `3c68df44` | `2518f3a2` | Tài xoay chìa khóa ô tô thờ ơ, thoại rõ |
| 02-08 | `fa366096` | `3cde5709` | Đúng một chuỗi hạt gỗ tay trái (bản loại xuất hiện 2 chuỗi hạt), giọng ngọt giả tạo rất chuẩn |
| 02-09 | `61017e06` | `33b01d32` | Khung gần hơn, rõ dáng Nghĩa gục xuống ghế nhựa xanh |
| 02-10 | `50e8fe85` | `d6576366` | Một cú máy liền, tiếng đề xe chân thực; loại `d6576366` vì nhảy góc máy ở 4,0 s |
| 02-11 | `4c27519e` | `f73cdb3f` | Sạch chữ (bản loại có biển chữ AI lỗi "OPT TÀI / HOSPITAL" trên mái). Lưu ý MINOR: có tiếng đàn nền rất nhẹ ~4 s |
| 02-12 | `a168de36` | `1109d85c` | Nền âm sạch, không có dây truyền sai bên ở tay trái (bản loại có tiếng ù lớn + dây truyền tay trái) |
| 02-13 | `619472cf` | `918a3c54` | Khớp hướng nhìn `02-12` (Nết bên trái, bà bên phải), một tay bà khẽ nắm lấy tay Nết |

## Cảnh 03 · Thăm mười phút (14/14 shot)

| Shot | Chọn | Bản loại | Ghi chú & Chỉnh cắt |
|---|---|---|---|
| 03-01 | `0c90aba1` | `9773c4b6` | Năm đôi giày bước tiến tới máy quay (đi vào thăm, đối lập với `03-12` đi ra) |
| 03-02 | `e58f6c93` | `bc0d3102` | Sạch khung hình (bản loại có viền đen 12/12 px), Diễm nhăn mũi bịt khăn giấy rất rõ |
| 03-03 | `2b8e20c3` | `946f2d73` | Bà nằm yên (bản loại bà giơ tay phải yếu lên vẫy), Diễm chụp xong tắt nụ cười ngay. `cut=4.8` |
| 03-04 | `ba10e4cb` | `e671dbdc` | Rõ hành động đặt phong bì trắng lên bàn, thoại dứt khoát |
| 03-05 | `d8a6a9a6` | `bfd18b3e` | Cận rõ vòng vàng hai cổ tay và bút ghi sổ đen |
| 03-06 | `24ff89c9` | `c143e8cd` | Âm sạch, thấy rõ lọ dầu gió đặt xuống bàn và Lộc đứng sau (bản loại có tiếng ù nền) |
| 03-07 | `2bb7d6e8` | `b0033265` | Âm sạch (bản loại ù nền), Nghĩa đứng dậy chìa tay, Tài cầm chìa khóa nhìn lạnh. `cut=3.4` |
| 03-08 | `f4524abd` | `1907773c` | Cận rõ lòng bàn tay dính dầu đen lơ lửng rồi từ từ rút về |
| 03-09 | `9565f158` | `69efb3d3` | Thần thái trịch thượng hơn, ít ù nền hơn bản kia |
| 03-10 | `ce1cad4f` | `e5b985ac` | Âm rất sạch, Diễm quát gắt rõ lời (bản loại có tiếng ù/rít lớn) |
| 03-11 | `c240b68b` | `11f40001` | Nết cúi đầu gấp khăn lặng lẽ, âm nền tĩnh |
| 03-12 | `1cbd9519` | `59a4c78c` | Năm bóng người bước xa dần cuối hành lang, khớp hành lang `02-01`/`03-01` |
| 03-13 | `76def6e1` | `c43c4e17` | Giữ đúng gối trắng bệnh viện và thấy rõ giọt nước mắt lăn trên má (bản loại đổi sang gối xám đen) |
| 03-14 | `002a65b6` | `4e5f7409` | Khớp hướng đầu bà từ `03-13`, âm sạch không bị tiếng rít ở 3,8 s như bản kia. `cut=3.9` |

## Cảnh 04 · Chú út có hiếu mà (11/11 shot)

| Shot | Chọn | Bản loại | Ghi chú & Chỉnh cắt |
|---|---|---|---|
| 04-01 | `41211e43` | `5dc89480` | Bác sĩ ~50 tuổi đeo kính, ống nghe đúng mô tả, thoại rõ |
| 04-02 | `ab0d4dd7` | `edcf12dc` | Sạch khung hình, nét mặt tự nhiên (bản loại có viền đen 12/12 + tiếng chuông lạ + miệng hơi gượng) |
| 04-03 | `77ef64ed` | `10e2402e` | Cỡ cận vừa khớp `04-02`/`04-04`, vòng vàng và sổ đen rõ |
| 04-04 | `c55f3442` | `437d85a1` | Lộc há miệng định nói rồi liếc vợ ngậm lại đúng motif kịch bản, thoại Ngoan ngọt lạnh |
| 04-05 | `14bc97f7` | `6baad36f` | Tường sạch (bản loại có biển xanh góc trái), Tài vỗ vai Nghĩa trịch thượng rất đạt |
| 04-06 | `2323e7e0` | `6da068cf` | Đúng thoại mới "Mỗi nhà góp một phần. Chị ghi vào sổ.", ít tạp âm loa viện hơn. `cut=4.6` |
| 04-07 | `c4c6a807` | `f1111226` | Giữ đúng khăn vấn nhung đen và khuyên vàng (bản loại mất khăn vấn) |
| 04-08 | `74739b9c` | `9da108e7` | Giữ đúng khăn vấn nhung đen (bản loại mất khăn vấn), Nghĩa cài dép ngước nhìn rất ấm. `cut=2.9` |
| 04-09 | `5c00803d` | `597cc310` | Thấy rõ cả hai mẹ con đẩy xe lăn về phía cửa sáng (bản loại Nghĩa đứng che khuất mẹ) |
| 04-10 | `1b812de8` | `98ad4741` | Đủ cả hai câu (bản loại Tài bị cắt cụt trước chữ "chuẩn"), tiếng gập sổ "bộp" rất đắt |
| 04-11 | `ada2cbcb` | `3d7addac` | Giữ đúng khăn vấn nhung đen và đỡ bà ngồi gọn hẳn vào ghế sau xe (bản loại mất khăn vấn) |

## Cảnh 05 · Tập nói (13/13 shot)

| Shot | Chọn | Bản loại | Ghi chú & Chỉnh cắt |
|---|---|---|---|
| 05-01 | `db57f704` | `185bb640` | Khung 16:9 đầy đủ, giữ đúng khăn vấn (bản loại bo góc đen + viền 12/12 + mất khăn vấn) |
| 05-02 | `a482650d` | `9e6cddb5` | Cận 85 mm ấm áp, rõ động tác Nết xoa bóp từng ngón tay yếu |
| 05-03 | `75e1499b` | `9a55acea` | Đủ trọn chữ "Nết." (bản loại bị cắt cụt chữ "Nết" ở cuối clip) |
| 05-04 | `a5871bfd` | `86fd120c` | Sạch chữ, đủ khăn vấn, không viền đen (bản loại in phụ đề "Ừ..." + viền 16/16 + mất khăn vấn). `cut=2.9` |
| 05-05 | `a23a6a24` | `2455b979` | Khung 16:9 đầy đủ, tiếng dế và cờ-lê đêm khuya chân thực (bản loại bo góc đen) |
| 05-06 | `83a0f7ef` | `b8cd08e6` | Rõ mặt Nghĩa đạp xe đạp chở hòm đồ nghề đỏ đi ra khỏi cổng sắt lúc sáng sớm |
| 05-07 | `0f28a225` | `23463b3a` | Đúng thoại mới "Ba nhà kia đã ai về thăm chưa?", đúng trục 180° với `05-08`/`05-09`. `cut=3.8` |
| 05-08 | `f387b5bc` | `26a9ba2c` | Khớp sân gạch + cổng ngõ với `05-09`/`05-10`, Nết cười gượng rồi quay mặt đi rất thật. `cut=3.3` |
| 05-09 | `14808d3f` | `341847b8` | Một chiếc quạt nan đúng đạo cụ (bản loại lỗi AI đẻ ra 2 chiếc quạt) |
| 05-10 | `63e70c54` | `1afbfae5` | Chuyển nét mặt từ cười mỉa sang lạnh băng cực đắt; viền đen nhẹ 20/16 được tự crop sạch. `cut=3.5` |
| 05-11 | `65096ebd` | `b2ef00e2` | Giữ đúng khăn vấn nhung đen (bản loại mất khăn vấn) |
| 05-12 | `0b13c686` | `399c48f5` | Đủ hành động gánh rau vào chợ sớm, hạ quang gánh, bày rau; âm chợ chân thực |
| 05-13 | `5f90d229` | `58adfdc9` | Giữ đúng khăn vấn (bản loại mất khăn vấn); tự crop viền 20/20. **Lưu ý MAJOR continuity:** cả hai bản bà Hậu đều đưa tay phải vuốt tóc Nết thay vì tay trái (cần tạo lại khi làm vòng sửa) |

## Cảnh 06 · Tin cây cầu (14/14 shot)

| Shot | Chọn | Bản loại | Ghi chú & Chỉnh cắt |
|---|---|---|---|
| 06-01 | `68964813` | `c5db9dae` | Hưng dừng xe, xuống xe ngồi ghế nhựa đúng hành động (bản kia vẫn ngồi trên xe) |
| 06-02 | `1872e632` | `9bd3e73f` | Bản đồ trải thẳng hướng người xem, rõ sông xanh + nét đứt cây cầu + phích đỏ + lọ kẹo lạc |
| 06-03 | `635cb2e4` | `c848fd3a` | Khớp cây đa cổ thụ của `06-01`/`06-04`/`06-07`/`06-08`/`06-09`, bà Xoan rót trà điềm tĩnh |
| 06-04 | `9caeccbc` | `bb486e49` | Giơ hai ngón tay cười ranh mãnh, âm nền sạch không có tiếng rồ xe |
| 06-05 | `6ba5699e` | `84df1f9e` | Mảnh vườn rau xanh, cây bưởi và lán tôn sáng sớm sạch khung (bản kia có cột gỗ chắn mép trái) |
| 06-06 | `21be46e7` | `129f60b0` | Hưng đi dọc ngõ ngoài tường gạch đếm bước chân đúng kịch bản |
| 06-07 | `96b5c00c` | `a154f8da` | Khớp ánh sáng gốc đa, không clipping. `cut=3.6` giữ trọn "Năm trăm mét. Chục tỷ." |
| 06-08 | `650782dd` | `806ba273` | Đặt mạnh ấm trà "cộp" đúng nhịp rồi nói sắc lạnh (bản kia cười gượng trước khi nói) |
| 06-09 | `83535638` | `9a9ac07b` | Đủ trọn "Chị Diễm ạ? Em Hưng đây. Có tin này." (bản loại bị cụt "Có ti—"). `cut=3.95` |
| 06-10 | `0aad3062` | `d796c24c` | Sạch góc phải (bản loại có chữ neon hồng góc trên phải), kính râm cài đầu đúng `DI1` |
| 06-11 | `586d6ce5` | `b6da8d4d` | Trợn mắt bật dậy làm đổ lọ sơn đỏ rất khớp, nền tường sạch hơn bản kia |
| 06-12 | `850ff46b` | `ec524d00` | Loại `ec524d00` vì lỗi AI nhân bản 2 người giống Diễm; làm mờ nhẹ vùng chữ "REUY SPA" `[260,0,195,200]` trên tường mờ |
| 06-13 | `ea240e68` | `9e6c316f` | Thoại "Tự nhiên lại về?" sắc nét; loại `9e6c316f` vì mất tiếng hoàn toàn (`LUFS -41.2`) |
| 06-14 | `4cecf42a` | `d4c01043` | Khung 16:9 sạch, góc qua vai nhìn gương rất điện ảnh (loại bản kia vì bo góc đen + lỗi phản chiếu gương). `cut=3.8` |
