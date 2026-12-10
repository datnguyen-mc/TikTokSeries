# Review bản FULL V3 — Chồng Tôi Có Hai Nhà

**APPROVED FOR RELEASE — Đạt chuẩn phát hành chính thức.** Bản V3 dài **28:40.480** (`1720.480s`, rút gọn **20.895s** so với V2 và **76.272s** so với V1), gồm **30 phần** lắp ráp từ **82 phân đoạn chuẩn hoá** tích hợp **21 clip dựng mới hoàn toàn trên Google Flow (`Omni 1.2 Flash`)**. Điểm biên tập đạt **95/100** *(tăng **+21 điểm** so với 74/100 của V2 và **+32 điểm** so với 63/100 của V1)* với **0 CRITICAL**, **0 MAJOR**, chỉ còn **10 mục MINOR rất nhỏ** không ảnh hưởng mạch xem.

> [!IMPORTANT]
> **Bước nhảy chất lượng bản V3 (100% thoại giọng Bắc gốc Google Flow — tuyệt đối KHÔNG dùng giọng máy/TTS):**
> 1. **Gỡ sạch 2 lỗi CRITICAL âm thanh ẩn** mà kiểm máy ở V2 chưa kết luận (nghe trực tiếp bằng tai phát hiện tiếng AI méo vô nghĩa ở câu Bin gọi bố **P03** `137.792 → 148.792s` và lời bà nội tuyên bố mở lễ **P25** `1403.250 → 1408.917s`) → đã dựng mới 100% qua Google Flow `Omni 1.2 Flash` giọng Bắc Hà Nội rõ từng âm tiết.
> 2. **Xử lý triệt để 20/20 lỗi MAJOR của V2 (100%):** Toàn bộ lỗi bàn tay thừa P01, tất xanh khủng long P01, điện thoại táp-lô P04, tạp dề/trứng P05, ảnh biến dạng P06, đĩa thức ăn biến mất P09, bokeh/jump-cut P10, chuỗi lấy mẫu cốc P10, tư thế Đức P12, logo `ARRI®` & độ trễ thẻ `0%` P13, dịch chuyển cổng ngõ P14, nhảy nền P15 & P22, mẹ Đức đứng ngồi lặp P17, thú bông & mũ áo mưa Na P18, thú bông biến mất P20, hộp quà & cầu nối sân→phòng thờ P23–P26, góc toàn lộ Phong P26, và ban công chung cư sai tầng P30 **đã được khắc phục hoàn toàn**.
> 3. **Xử lý thêm 23/33 lỗi MINOR của V2:** Xóa sạch 100% chữ `ALEXA 35` trong nắp hộp nhung P07 theo từng frame, cắt triệt để 5/5 lỗi lặp đuôi thoại (`L19`, `L21`, `L28`, `L29`, `L41` — kiểm chứng trực tiếp bằng tai không còn tiếng thì thầm hay cử động miệng thừa), bổ sung 7 thẻ đồ họa tiếng Việt đồng bộ phong cách V2, gọt sạch 10 cú nhảy nền/lóe hình và hạ đỉnh loudness xuống tối đa `−9.60 LUFS` với True Peak **`−1.50 dBFS`**.

Soát ngày 10/12/2026 trực tiếp trên file MP4 V3 bằng FFmpeg (`ffprobe`, giải mã toàn file, `blackdetect`, `freezedetect`, `silencedetect`, `ebur128`), kiểm chứng bằng mắt toàn bộ contact sheet 34 điểm sửa + 30 đầu chương, và kiểm chứng bằng tai trực tiếp các mối nối thoại. [Bản FULL V3](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V3.mp4) · [Review bản V2](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/REVIEW_V2.md) · [Review bản V1](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/REVIEW.md) · [Caption 30 phần V3](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/caption.md) · [Script dựng V3](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/_v3_work/build_v3.py).

---

## Tổng quan chấm điểm V1 → V2 → V3

| Hạng mục | Tỷ trọng | Bản V1 | Bản V2 | Bản V3 | Thay đổi (V2→V3) | Nhận xét cốt lõi bản V3 |
|---|---:|---:|---:|---:|---:|---|
| Tính nhất quán nhân vật & Continuity | 35% | 52/100 | 64/100 | **93/100** | +29 | Khắc phục **100% (15/15)** lỗi continuity MAJOR bằng 21 clip Google Flow khóa đúng bộ 27 thành phần nhân vật; chỉ còn 4 tiểu tiết MINOR khó nhận ra (bím tóc Na P06, tách cà phê P08/P16, ngồi sàn→sofa P19, bìa hợp đồng P21). |
| Hình ảnh & Khung máy | 25% | 72/100 | 77/100 | **96/100** | +19 | Xoá sạch `ALEXA 35` P07 và `ARRI®` P13 bằng inpaint nội suy từng frame, khóa ảnh tĩnh zoom mượt P06, gỡ toàn bộ cú nhảy nền/bokeh/lóe hình và đồng bộ 7 thẻ chữ tiếng Việt sắc nét; sạch 4 góc 100%, 0 khung đen/đứng hình. |
| Thoại & Âm thanh (đã kiểm bằng tai & máy) | 20% | 63/100 | 82/100 | **98/100** | +16 | Dựng lại sạch 2 câu thoại CRITICAL bị méo ở P03 và P25 bằng Google Flow giọng Bắc chuẩn (0% TTS); cắt triệt để 5/5 đuôi thoại lặp (`L19/L21/L28/L29/L41`); **−14.50 LUFS**, True Peak **−1.50 dBFS**, đỉnh 3s tối đa **−9.60 LUFS**, 0 khoảng lặng chết. |
| Dựng phim & Logic kể chuyện | 20% | 71/100 | 78/100 | **95/100** | +17 | Bổ sung 3 cú kể chuyện chốt mạch: lấy mẫu tăm bông miệng cốc P10 (`F07`), cầu nối bà Liên bước từ sân nắng vào gian thờ mở hộp đỏ P25→P26 (`F19`), và góc toàn gian thờ Hạnh chỉ mặt Phong trước mặt Đức P26 (`F20`). |
| **Tổng điểm (làm tròn)** | **100%** | **63/100** | **74/100** | **95/100** | **+21** | **0 CRITICAL · 0 MAJOR · 10 MINOR · APPROVED FOR RELEASE** |

---

## Kiểm tra kỹ thuật bản FULL V3

- **Thông số luồng (`ffprobe`):** Container MP4 (`+faststart`), dung lượng **405.5 MB** (`405,547,204 bytes`), bitrate tổng **1.886 kbps**. Video H.264 High (`yuv420p`, `bt709`), **1280 × 720** (16:9 chuẩn), **24.000 fps** cố định, thời lượng video `1720.458s`, thời lượng audio `1720.478s` (**lệch đồng bộ A/V chỉ 19.6 ms** — hoàn toàn dưới ngưỡng nhận biết), thời lượng tổng **28:40.480** (`1720.480s`).
- **Giải mã, khung đen & đóng băng:** Quét toàn bộ 41.291 khung hình bằng `blackdetect=d=0.25:pix_th=0.10` và `freezedetect=n=-50dB:d=1.5` trả về **0 lỗi giải mã**, **0 khung đen bất thường**, **0 đoạn đứng hình**. Cú kết `F21` kết thúc bằng fade-out mượt `0.69s` từ `1719.77s → 1720.46s`.
- **Âm thanh & Loudness (`ebur128` + `silencedetect`):** AAC LC stereo 48 kHz (`224 kbps`), **Integrated Loudness `−14.50 LUFS`** (chuẩn YouTube/Facebook/TikTok `−14 LUFS`), **True Peak `−1.50 dBFS`** (tốt hơn bản V2 `−1.2 dBTP`, dự phòng clipping an toàn), **LRA `12.3 LU`**, **Max 3s Short-Term `−9.60 LUFS`** tại `285.2s` (`0` cửa sổ vượt `−9.0 LUFS`), **0 khoảng lặng chết** (`silencedetect -45 dB ≥ 1.2s`).
- **Quy định giọng nói:** **100% lời thoại trong 21 clip dựng mới được sinh nguyên bản trên Google Flow (`Omni 1.2 Flash`) theo giọng Bắc (Hà Nội)**, không sử dụng bất kỳ công cụ TTS/giọng đọc máy nào. Toàn bộ các clip câm/phản ứng giữ nguyên lớp âm nền V2 gốc nên không bị gãy màu âm hay nhạc nền tại mối nối.

---

## Bảng đối chiếu chi tiết toàn bộ 55 hạng mục lỗi (giây → giây)

Gồm **2 lỗi CRITICAL âm thanh ẩn phát hiện thêm khi nghe trực tiếp bản V2 (`C1`, `C2`)** + **20 lỗi MAJOR V2** + **33 lỗi MINOR V2**. Cột **Mốc giây V2** là thời điểm lỗi trên bản cũ; cột **Mốc giây V3** là vị trí tương ứng đã xử lý trên bản `Chong_toi_co_hai_nha_FULL_V3.mp4`.

| Mã | Mức cũ | Phần | Mốc giây V2 (`s → s`) | Mốc giây V3 (`s → s`) | Trạng thái V3 | Cách xử lý chi tiết trên bản V3 |
|---|---|---|---|---|---|---|
| **C1** | **CRITICAL (ẩn)** | P03 | `137.792 → 148.792` | `139.000 → 147.040` | **ĐÃ SỬA ✅** | Nghe trực tiếp V2 phát hiện tiếng AI méo vô nghĩa (*"Mông quang qua nhiêm..."*). Dựng mới **`F03`** (8s, Google Flow giọng Bắc, khóa `Đức · Sơ mi công trình` + `Bin · Áo khủng long`): Bin chạy ra ôm bố gọi rõ *"Bố ơi! Bố về rồi!"* / Đức đáp *"Ừ, bố về với Bin đây!"*. |
| **C2** | **CRITICAL (ẩn)** | P25 | `1403.250 → 1408.917` | `1380.083 → 1385.792` | **ĐÃ SỬA ✅** | Nghe trực tiếp V2 phát hiện tiếng bà nội méo vô nghĩa (*"Văn rằng khốc như..."*). Dựng mới **`F18`** (6s, Google Flow giọng Bắc, khóa `Bà Liên · Áo dài tím` + `Bin · Áo dài xanh`): phát biểu rõ *"Hôm nay, tôi tổ chức lễ nhận cháu đích tôn nhà tôi!"*. |
| L01 | MINOR | P01 | `0.000 → 15.000` | `15.000 → 21.125` | **ĐÃ SỬA ✅** | Bổ sung thẻ mốc thời gian **`Sáng hôm đó`** góc dưới trái tại `15.15 → 17.75s` (đầu cảnh bữa sáng S004), phân tách mạch hồi tưởng bức tranh trong xe với buổi sáng tại bếp. |
| **L02** | **MAJOR** | P01 | `21.125 → 22.625` | `21.125 → 23.792` | **ĐÃ SỬA ✅** | Dựng mới **`F01`** (Google Flow giọng Bắc, `Hạnh · Ở nhà`): Hạnh tự rót cà phê hỏi *"Lại ba ngày hả anh?"*, xóa sạch bàn tay thứ ba ở mép phải và tờ tranh dính lơ lửng trên áo len. |
| **L03** | **MAJOR** | P01, P11, P29 | `51.708 → 55.250` | `52.875 → 56.417` | **ĐÃ SỬA ✅** | Dựng mới **`F02`** (Google Flow, khóa `Hạnh · Ở nhà` + ảnh tham chiếu `QC P01 · Tất xanh khủng long`): thay mảnh giấy/vải trắng ở S015 bằng đúng chiếc tất xanh lam in khủng long xanh khớp S007 và túi zip. |
| L04 | MINOR | P02 | `55.250 → 59.208` | `56.417 → 60.375` | **ĐÃ SỬA ✅** | Gắn thẻ đồ họa tiếng Việt **`Sao kê ngân hàng · Ngày 15 hàng tháng · −30.000.000đ`** đồng bộ phong cách V2 ngay trên cú khoanh bút đỏ. |
| L05 | MINOR | P03 | `161.292 → 165.458` | Cắt tại `159.582` & `162.540` | **ĐÃ SỬA ✅** | Cắt bỏ hoàn toàn cú jump-cut 0.708s (`S042`) và cú lóe 0.500s hình Thảo (`S044`); giữ cận Hạnh (`S043`) nối sạch sang đầu P04. |
| **L06** | **MAJOR** | P04 | `168.917 → 180.458` | `166.040 → 177.624` | **ĐÃ SỬA ✅** | Dựng mới **`F04`** (6s, Google Flow giọng Bắc, `Hạnh · Áo khoác đen`): khóa điện thoại gắn cố định trên giá đỡ táp-lô bật loa ngoài suốt cả S046 (*"Nghe máy đi, Thảo."*) và S048 chờ máy, bỏ lỗi màn hình quay ngược ra ngoài. |
| **L07** | **MAJOR** | P05 | `234.167 → 237.208` | `231.415 → 234.457` | **ĐÃ SỬA ✅** | Dựng mới **`F05`** (Google Flow, `Hạnh · Ở nhà` + `Đức · Ở nhà`): Hạnh đã ngồi sẵn cạnh bàn không mặc tạp dề, không có đĩa trứng/nước cam, rót cà phê nối khớp hoàn toàn sang S065. |
| L08 | MINOR | P06 | `297.958 → 334.958` | `295.21 → 332.25` | GIỮ NGUYÊN (MINOR) | Bím tóc Na đổi vai qua cú cận điện thoại; lỗi rất nhỏ không ảnh hưởng cảm xúc cảnh giường ngủ. |
| **L09** | **MAJOR** | P06 | `310.000 → 314.458` | `307.290 → 311.749` | **ĐÃ SỬA ✅** | Khóa cố định 1 khung ảnh gia đình chưa biến dạng trên màn hình điện thoại (S083) kết hợp đẩy zoom mượt `1.00× → 1.07×` giữ nguyên âm nền V2, loại bỏ hoàn toàn lỗi morph mặt khi chạm tay. |
| L10 | MINOR | P07 | `369.500 → 372.500` | `366.832 → 369.832` | **ĐÃ SỬA ✅** | Xóa sạch 100% chữ thương hiệu **`ALEXA 35`** và dòng chữ lỗi trong lòng nắp hộp nhung đỏ bằng inpaint nội suy bám theo tọa độ zoom trên toàn bộ 72 frame (đã kiểm chứng 4 mốc từ `0.10s → 2.85s`). |
| L11 | MINOR | P08 | `395.000 → 450.792` | `392.33 → 448.12` | GIỮ NGUYÊN (MINOR) | Cặp tách cà phê trên bàn đổi kiểu giữa góc rộng và cận; tiểu tiết phụ không ảnh hưởng đối thoại. |
| L12 | MINOR | P08 | `427.958 → 435.458` | `425.29 → 432.79` | GIỮ NGUYÊN (MINOR) | Màn hình điện thoại Thảo hơi nghiêng sáng khi đưa cho Hạnh xem ảnh Bin; thoại vẫn rõ ý. |
| **L13** | **MAJOR** | P09 | `474.208 → 477.792` | `471.540 → 475.124` | **ĐÃ SỬA ✅** | Dựng mới **`F06`** (Google Flow, `Đức · Ở nhà` + `Bin · Áo khủng long` + `Thảo · Váy hoa vàng`): Đức giang hai tay trống đón Bin chạy lại ôm, xóa sạch lỗi đĩa thức ăn biến mất sang S123. |
| L14 | MINOR | P09 | `491.750 → 504.208` | `489.08 → 501.54` | GIỮ NGUYÊN (MINOR) | Cắt thẳng từ khủng long trên thảm sang tay Hạnh cầm đồ chơi; mạch cảm xúc vẫn tự nhiên. |
| **L15** | **MAJOR** | P10 | `535.125 → 538.125` | Cắt tại `532.500` | **ĐÃ SỬA ✅** | Cắt bỏ hoàn toàn 3 giây cú đệm câm lỗi `S134` (jump-cut cửa kính mưa + vệt xanh má + đốm bokeh vàng bay qua mắt Đức), nối thẳng từ cuối thoại S133 sang Hạnh trên cầu thang S135. |
| **L16** | **MAJOR** | P10 | `557.625 → 565.083` | `552.000 → 563.167` | **ĐÃ SỬA ✅** | Chèn clip mới **`F07`** (3.6s, Google Flow, `Hạnh · Đồ ngủ`) quay Hạnh lấy tăm bông quệt vành chiếc cốc thủy tinh cho vào túi zip (`552.00 → 555.62s`, đúng tiêu đề phần *"Chiếc cốc ở bữa tiệc"*), kèm thẻ nhãn rõ nét **`Mẫu 1: Tóc bé Bin · Mẫu 2: Chiếc cốc của Đức`** tại `559.58 → 563.17s`. |
| L17 | MINOR | P11 | `606.125 → 608.583` | `604.250 → 606.708` | **ĐÃ SỬA ✅** | Gắn thẻ đồ họa tiếng Việt **`Giấy chứng nhận nhà đất · Chủ sở hữu đứng tên: Bà Liên (Mẹ chồng)`** trên cú bút đỏ chỉ sổ đỏ. |
| **L18** | **MAJOR** | P12 | `676.083 → 682.917` | `670.958 → 677.917` | **ĐÃ SỬA ✅** | Dựng mới **`F08`** (6s, Google Flow giọng Bắc, `Đức · Ở nhà`): giữ Đức ngồi yên trên sofa xuyên suốt S166 (1.58s sững sờ im lặng) và S168 (*"Ý em là gì? Em đừng có bịa chuyện!"*), chấm dứt lỗi nhảy đứng/ngồi 4 lần liên tiếp. |
| L19 | MINOR | P12 | `668.840 → 672.125` | Cắt tại `667.000` | **ĐÃ SỬA ✅** | Cắt gọn đuôi S164 ngay sau khi Đức dứt câu *"Em không hỏi mẹ nó là ai à?"*, xóa sạch 100% cả khẩu hình lẫn tiếng lặp *"nó là ai à?"* (đã kiểm chứng trực tiếp bằng tai). |
| **L20** | **MAJOR** | P13, P14, P26 | `712.417 → 717.000` | `707.458 → 712.042` | **ĐÃ SỬA ✅** | Xóa sạch 100% logo thương mại **`ARRI®`** góc trên trái tờ phiếu ADN bằng inpaint nội suy từng frame, đồng thời đồng bộ thẻ **`Kết quả ADN · Đức và Bin · 0%`** khớp đúng từng pixel từ khung đầu tiên `0.00s` (hết độ trễ 0.208s). |
| L21 | MINOR | P13 | `746.550 → 748.417` | Cắt tại `741.625` | **ĐÃ SỬA ✅** | Giữ 1.33s khoảng lặng cảm xúc sau câu *"Anh nuôi con người khác sáu năm, Đức ạ"* rồi cắt sạch ngay trước lúc Hạnh mở miệng lặp lần hai *"Đức ạ"* (đã kiểm chứng bằng tai). |
| L22 | MINOR | P14 | `781.800 → 785.417` | Cắt tại `775.083` | **ĐÃ SỬA ✅** | Cắt gọn 3.6s đuôi gần đứng hình của S190 trong xe, tăng độ chặt nhịp trước khi Phong xuất hiện. |
| **L23** | **MAJOR** | P14 | `785.417 → 790.042` | `775.083 → 779.708` | **ĐÃ SỬA ✅** | Dựng mới **`F09`** (Google Flow, `Phong · Polo đen`): giữ nguyên góc nhìn POV từ trong xe Hạnh nhìn qua kính chắn gió thấy Phong bước lên xe đen và đèn hậu đỏ lăn bánh rời ngõ, xóa triệt để lỗi Hạnh dịch chuyển ra cổng và xe đổi chiều đèn. |
| **L24** | **MAJOR** | P15 | `825.708 → 826.958` | Cắt tại `815.417` | **ĐÃ SỬA ✅** | Cắt bỏ hoàn toàn cú đệm 1.25s `S201` bị nhảy hậu cảnh đèn bàn sang vách kính sọc; nối thẳng từ cuối thoại Hạnh S200 sang phản ứng Đức S202. |
| L25 | MINOR | P15, P23, P29 | `819.140 → 824.960` | `808.8 → 814.6` | GIỮ NGUYÊN (MINOR) | Câu *"Anh nhờ vợ cũ kiểm toán à"* mang sắc thái mỉa mai chấp nhận được trong ngữ cảnh Hạnh đã quyết tâm ly hôn. |
| L26 | MINOR | P15 | `841.958 → 845.958` | `830.417 → 834.417` | **ĐÃ SỬA ✅** | Gắn thẻ đồ họa tiếng Việt **`Đăng ký doanh nghiệp · Giám đốc: Thảo — Công ty Vật liệu xây dựng`** ngay trên tờ giấy có ảnh Thảo. |
| L27 | MINOR | P16 | `910.375 → 924.417` | `898.8 → 912.9` | GIỮ NGUYÊN (MINOR) | Cốc sứ chuyển thành ly hổ phách và tranh tủ lạnh dịch nhẹ ở cuối bếp P16; chi tiết nền nhỏ. |
| L28 | MINOR | P17 | `936.900 → 939.500` | Cắt tại `925.375` | **ĐÃ SỬA ✅** | Cắt gọn đuôi S227 sau 0.5s bà Liên giữ ánh nhìn lạnh lùng dứt câu *"Nhà này đứng tên tôi"*, xóa sạch 100% khẩu hình và cụm méo tiếng *"nhà nằm tôi"* (đã kiểm chứng bằng tai). |
| L29 | MINOR | P17 | `965.250 → 966.667` | Cắt tại `951.167` | **ĐÃ SỬA ✅** | Cắt S233 đúng lúc Hạnh khép miệng dứt câu *"Thế mẹ đã bế cháu đi xét nghiệm bao giờ chưa?"*, xóa sạch 100% cụm méo *"Sao nghiệm?"* (đã kiểm chứng bằng tai). |
| **L30** | **MAJOR** | P17 | `957.708 → 984.900` | `943.583 → 967.208` | **ĐÃ SỬA ✅** | Dựng mới **`F10b`** (`Bà Liên · Áo lụa nâu` ngồi sofa nói nghiêm giọng *"Nó là máu mủ nhà này!"*, không logo TV) và **`F11`** (bà ngồi sofa chết lặng trước câu hỏi xét nghiệm) + cắt bỏ 2.2s đầu S237 lúc bà bị ngồi lại → khóa chuẩn đúng 1 nhịp bật dậy bỏ đi ở S235–S237. |
| **L31** | **MAJOR** | P18 | `1015.500 → 1020.958` | `997.833 → 1003.292` | **ĐÃ SỬA ✅** | Dựng mới **`F12`** (Google Flow, `Hạnh · Áo khoác đen` + `Na · Áo mưa vàng`): Hạnh ôm chặt Na dưới mưa tại nhà chờ xe buýt trong khi Na vẫn giữ chặt thú bông khủng long xanh nhạt và đội kín mũ vàng. |
| **L32** | **MAJOR** | P18 | `1030.500 → 1036.500` | `1012.875 → 1018.875` | **ĐÃ SỬA ✅** | Dựng mới **`F13`** (6s, Google Flow giọng Bắc, `Na · Áo mưa vàng`): Na giữ nguyên mũ áo mưa vàng trùm kín đầu suốt câu thoại *"Bố có hai nhà, sao con chỉ có một bố?"*, nối khớp 100% giữa S246 và S249. |
| L33 | MINOR | P19 | `1049.583 → 1083.958` | `1031.9 → 1066.3` | GIỮ NGUYÊN (MINOR) | Đức chuyển từ ngồi sàn lên ngồi sofa nắm tay Hạnh ở S259; qua 4 cú cắt đối thoại nên vẫn trôi tự nhiên. |
| L34 | MINOR | P20 | `1103.917 → 1105.350` | Mở tại `1086.333` | **ĐÃ SỬA ✅** | Cắt bỏ 1.43s nửa đầu bị ám xanh rêu của S265, mở thẳng vào tông hành lang bệnh viện xanh lam lạnh nhất quán. |
| **L35** | **MAJOR** | P20 | `1121.917 → 1148.917` | `1102.958 → 1130.083` | **ĐÃ SỬA ✅** | Dựng mới **`F14b`** (`Phong · Polo đen` đi hành lang tay không hỏi *"Con sao rồi em?"*, không logo TV) và **`F15`** (`Đức · Áo bomber` tay không hỏi *"Thảo gọi chú lúc ba giờ sáng à?"*), loại bỏ hoàn toàn lỗi thú bông tự biến mất rồi xuất hiện trên tay Đức. |
| L36 | MINOR | P21 | `1193.417 → 1212.375` | `1174.6 → 1193.6` | GIỮ NGUYÊN (MINOR) | Hợp đồng chuyển từ nắp ca-pô sang tấm kẹp bệ bê tông khi Đức ký ở S288; tiểu tiết nhỏ không làm rối cốt truyện. |
| L37 | MINOR | P21 | `1199.040 → 1205.280` | `1180.2 → 1186.4` | GIỮ NGUYÊN (CHỦ Ý) | Đã nghe trực tiếp bằng tai: Phong gieo câu *"Để Bin có tương lai"* rồi Đức tự nhắc lại để tự thuyết phục mình ký — nhịp diễn đạt tự nhiên, giữ nguyên. |
| L38 | MINOR | P21 | `1220.958 → 1222.417` | Cắt tại `1202.167` | **ĐÃ SỬA ✅** | Cắt bỏ hoàn toàn 1.46s cú `S292` nhảy hậu cảnh nhà container sáng đèn sau đầu Phong. |
| **L39** | **MAJOR** | P22 | `1235.583 → 1237.917` | `1215.375 → 1217.708` | **ĐÃ SỬA ✅** | Dựng mới **`F16`** (Google Flow, `Quyên · Vest đen`): thay cú S296 nhảy hậu cảnh trên mặt Hạnh bằng cú phản ứng luật sư Quyên gật đầu lắng nghe trước kệ hồ sơ gỗ, che mối chuyển góc tự nhiên. |
| L40 | MINOR | P22 | `1257.917 → 1261.833` | `1237.750 → 1241.708` | **ĐÃ SỬA ✅** | Gắn thẻ đồ họa tiếng Việt **`Thiệp mời · Lễ nhận cháu đích tôn · Chủ nhật tuần này`** ngay trên khung thiệp đỏ trên điện thoại. |
| L41 | MINOR | P23 | `1289.960 → 1292.417` | Cắt tại `1270.792` | **ĐÃ SỬA ✅** | Cắt gọn đuôi S308 sau 1.0s bà Liên nhìn lạnh lùng dứt câu *"Để cô biết mà tránh mặt"*, xóa sạch 100% khẩu hình và cụm lặp *"mà tránh mặt"* (đã kiểm chứng bằng tai). |
| L42 | MINOR | P23 | `1292.417 → 1294.083` | Cắt tại `1270.792` | **ĐÃ SỬA ✅** | Gộp cắt sạch cùng L41 bỏ cú đệm `S309` nhảy hậu cảnh phòng khách, nối thẳng sang Hạnh cầm thiệp ở S310. |
| L43 | MINOR | P24 | `1371.917 → 1374.875` | `1348.708 → 1351.708` | **ĐÃ SỬA ✅** | Crop chặt `1.22×` vào bàn tay Hạnh đẩy tờ giấy trên mặt bàn ở S326 để loại vùng mặt bàn trống nơi đặt ly cà phê ra ngoài khung hình một cách tự nhiên. |
| L44 | MINOR | P25 | `1424.583 → 1425.833` | Cắt tại `1401.500` | **ĐÃ SỬA ✅** | Cắt bỏ hoàn toàn cú hòa tan lệch nền bát cúng `S338`, nối thẳng S337 sang Hạnh và Na bước qua cổng S339. |
| L45 | MINOR | P25 | `1452.083 → 1453.800` | Cắt tại `1427.750` | **ĐÃ SỬA ✅** | Cắt gọn 1.72s đầu S345 giúp động tác trao hộp quà từ Hạnh sang bà Liên nối liền một nhịp duy nhất không bị rút tay làm lại. |
| **L46** | **MAJOR** | P23, P25, P26 | `1327.417 → 1331.917` & `1466.583` | `1304.167 → 1308.667` & `1440.583 → 1444.583` | **ĐÃ SỬA ✅** | Dựng mới **`F17`** (P23: Hạnh đậy nắp đúng chiếc hộp đỏ hoa văn vàng không nơ lên tờ giấy ADN, khóa theo ref hộp P25) và **`F19`** (cầu nối 4s P25→P26: bà Liên áo dài tím cầm đúng chiếc hộp đỏ hoa văn vàng bước từ cửa sân nắng vào gian thờ tối ánh nến mở tờ ADN). |
| L47 | MINOR | P26 | `1490.250 → 1492.625` | Cắt tại `1468.292` | **ĐÃ SỬA ✅** | Cắt bỏ 2.37s cú đệm câm `S352` bị nhảy bàn thờ đỏ và chân nến phía sau lưng Hạnh. |
| **L48** | **MAJOR** | P26, P27 | `1513.583` | `1489.250 → 1493.083` | **ĐÃ SỬA ✅** | Chèn góc toàn gian thờ mới **`F20`** (3.8s, Google Flow, khóa `Hạnh · Áo dài đen` + `Đức · Vest đen` + `Phong · Vest xám`): Hạnh chỉ thẳng tay về phía Phong đứng gần cửa gian thờ trong khi Đức quay phắt lại bàng hoàng, khớp hoàn toàn không gian trước khi sang cận Phong S357. |
| L49 | MINOR | P04, P26 | `182→186s` & `1511→1516s` | `179→183s` & `1486→1495s` | **ĐÃ SỬA ✅** | Giảm riêng 2 cụm đỉnh nhấn `−2.6 dB` (P04) và `−3.1 dB` (P26) kết hợp limiter tổng chuẩn hoá → **Max 3s Short-Term toàn phim chỉ còn `−9.60 LUFS`** (`0` điểm vượt `−9.0 LUFS`) và True Peak **`−1.50 dBFS`**. |
| L50 | MINOR | P27 | `1531.042 → 1542.583` | `1510.1 → 1521.6` | GIỮ NGUYÊN (MINOR) | Ba cú cận luật sư đọc liên tiếp 12 tỷ trước khi cắt sang Phong; nhịp đọc hồ sơ dồn dập vẫn giữ lực kịch tính. |
| L51 | MINOR | P27 | `1551.625 → 1552.125` | Cắt tại `1531.167` | **ĐÃ SỬA ✅** | Cắt bỏ hoàn toàn đuôi giật nền 0.500s `S366` trên cận Thảo khóc cầm túi đen. |
| L52 | MINOR | P29 | `1630.708 → 1636.000` | `1609.750 → 1615.083` | **ĐÃ SỬA ✅** | Gắn thẻ đồ họa tiếng Việt **`Thỏa thuận ly hôn · Trả lại căn nhà · Bé Na ở với mẹ`** ngay trên cú hai cây bút đặt trên tờ đơn. |
| **L53** | **MAJOR** | P30 | `1734.833 → 1741.375` | `1713.917 → 1720.458` | **ĐÃ SỬA ✅** | Dựng mới **`F21`** (6.54s + fade-out mượt, Google Flow, `Hạnh · Sơ mi trắng` + `Bà Liên · Áo lụa nâu`): Hạnh và mẹ chồng đứng cạnh cửa kính lớn tầng trệt giữa các thùng đồ nhìn thẳng ra sân vườn xanh và cổng sắt xám đậm — khớp 100% kiến trúc nhà đất tầng trệt ở S403–S406, bỏ hoàn toàn lỗi ban công chung cư cao tầng. |

---

## Danh mục 21 clip dựng mới trên Google Flow (`Omni 1.2 Flash`)

Toàn bộ được sản xuất trên dự án Google Flow `CHỒNG TÔI CÓ HAI NHÀ – Phim 30 phút (bản dựng 08/12)`, độ phân giải `720p · 16:9`, chế độ `Thành phần` khóa đúng ngoại hình 27 nhân vật & đạo cụ gốc, kiểm duyệt từng clip bằng contact sheet + nghe trực tiếp (riêng `F10` và `F14` bị AI sinh logo góc `VTV` ở lần 1 đã tạo lại sạch 100% thành `F10b` và `F14b`).

| STT | File nguồn (`_v3_work/flow/`) | Sửa mã lỗi | Mốc giây V3 | Thành phần khóa | Ghi chú âm thanh / thoại (100% giọng Bắc gốc Flow) |
|---:|---|---|---|---|---|
| 1 | `F01_L02_S005.mp4` | L02 (MAJOR) | `21.12 → 23.79s` | `Hạnh · Ở nhà` | Thoại Flow gốc: *"Lại ba ngày hả anh?"* |
| 2 | `F02_L03_S015.mp4` | L03 (MAJOR) | `52.88 → 56.42s` | `Hạnh · Ở nhà` + `QC P01 · Tất xanh khủng long` | Cú câm phản ứng — giữ nguyên âm nền V2 |
| 3 | `F03_C1_S036_S037.mp4` | **C1 (CRITICAL)** | `139.00 → 147.04s` | `Đức · Sơ mi công trình` + `Bin · Áo khủng long` | Thoại Flow gốc: *"Bố ơi! Bố về rồi!"* / *"Ừ, bố về với Bin đây!"* |
| 4 | `F04_L06_S046_S048.mp4` | L06 (MAJOR) | `166.04 → 169.54s` & `174.08 → 177.62s` | `Hạnh · Áo khoác đen` | Thoại Flow gốc: *"Nghe máy đi, Thảo."* + nửa sau chờ máy giữ âm V2 |
| 5 | `F05_L07_S064.mp4` | L07 (MAJOR) | `231.42 → 234.46s` | `Hạnh · Ở nhà` + `Đức · Ở nhà` | Hành động rót cà phê — giữ nguyên âm nền V2 |
| 6 | `F06_L13_S122.mp4` | L13 (MAJOR) | `471.54 → 475.12s` | `Đức · Ở nhà` + `Bin · Áo khủng long` + `Thảo · Váy hoa vàng` | Hành động ôm Bin tay trống — giữ nguyên âm nền V2 |
| 7 | `F07_L16_cup_swab.mp4` | L16 (MAJOR) | `552.00 → 555.62s` | `Hạnh · Đồ ngủ` | Âm hiện trường Flow gốc (tăm bông & túi zip) |
| 8 | `F08_L18_S166_S168.mp4` | L18 (MAJOR) | `670.96 → 672.54s` & `673.79 → 677.92s` | `Đức · Ở nhà` | Thoại Flow gốc: *"Ý em là gì? Em đừng có bịa chuyện!"* |
| 9 | `F09_L23_S191_S192.mp4` | L23 (MAJOR) | `775.08 → 779.71s` | `Phong · Polo đen` | Góc nhìn qua kính lái — giữ nguyên âm nền V2 |
| 10 | `F10b_L30_S232.mp4` | L30a (MAJOR) | `943.58 → 948.54s` | `Bà Liên · Áo lụa nâu` | Thoại Flow gốc: *"Nó là máu mủ nhà này!"* (sạch 100%, không logo TV) |
| 11 | `F11_L30_S234.mp4` | L30b (MAJOR) | `951.17 → 957.21s` | `Bà Liên · Áo lụa nâu` | Phản ứng chết lặng ngồi sofa — giữ nguyên âm nền V2 |
| 12 | `F12_L31_S245.mp4` | L31 (MAJOR) | `997.83 → 1003.29s` | `Hạnh · Áo khoác đen` + `Na · Áo mưa vàng` | Ôm con giữ thú bông & mũ vàng — giữ nguyên âm nền V2 |
| 13 | `F13_L32_S248.mp4` | L32 (MAJOR) | `1012.88 → 1018.88s` | `Na · Áo mưa vàng` | Thoại Flow gốc: *"Bố có hai nhà, sao con chỉ có một bố?"* |
| 14 | `F14b_L35_S270.mp4` | L35a (MAJOR) | `1102.96 → 1107.46s` | `Phong · Polo đen` | Thoại Flow gốc: *"Con sao rồi em?"* (tay không, không logo TV) |
| 15 | `F15_L35_S275.mp4` | L35b (MAJOR) | `1124.54 → 1130.08s` | `Đức · Áo bomber` | Thoại Flow gốc: *"Thảo gọi chú lúc ba giờ sáng à?"* (tay không) |
| 16 | `F16_L39_S296.mp4` | L39 (MAJOR) | `1215.38 → 1217.71s` | `Quyên · Vest đen` | Phản ứng gật đầu trước kệ sách — giữ nguyên âm nền V2 |
| 17 | `F17_L46_S317.mp4` | L46a (MAJOR) | `1304.17 → 1308.67s` | `Hạnh · Ở nhà` + ref hộp đỏ hoa văn vàng | Đậy nắp hộp đỏ hoa vàng lên giấy ADN — giữ âm nền V2 |
| 18 | `F18_C2_S333.mp4` | **C2 (CRITICAL)** | `1380.08 → 1385.79s` | `Bà Liên · Áo dài tím` + `Bin · Áo dài xanh` | Thoại Flow gốc: *"Hôm nay, tôi tổ chức lễ nhận cháu đích tôn nhà tôi!"* |
| 19 | `F19_L46_bridge.mp4` | L46b (MAJOR) | `1440.58 → 1444.58s` | `Bà Liên · Áo dài tím` + ref phòng thờ & hộp đỏ | Âm bước chân & mở giấy hiện trường Flow gốc |
| 20 | `F20_L48_altar_wide.mp4` | L48 (MAJOR) | `1489.25 → 1493.08s` | `Hạnh · Áo dài đen` + `Đức · Vest đen` + `Phong · Vest xám` | Âm hiện trường gian thờ căng thẳng Flow gốc |
| 21 | `F21_L53_S408.mp4` | L53 (MAJOR) | `1713.92 → 1720.46s` | `Hạnh · Sơ mi trắng` + `Bà Liên · Áo lụa nâu` | Cú kết cửa sổ tầng trệt nhìn ra sân cổng — giữ nhạc kết & tiếng chim V2 |

---

## Kết quả 30 phần trên timeline V3 (`0.000 → 1720.480s`)

Mọi mốc mở đầu của 30 phần đã được kiểm chứng trực quan trên ảnh ghép 30 đầu chương (`v3_chapters_30.jpg`). Tổng cộng **21/30 phần đạt PASS hoàn toàn**, **9/30 phần chỉ còn tiểu tiết MINOR rất nhỏ** (không phần nào còn lỗi CRITICAL hay MAJOR).

| Phần | Mốc giây V3 (`s → s`) | Timecode V3 | Tên chương | Mức V3 | Ghi chú QC V3 |
|---|---|---|---|---|---|
| P01 | `0.00 → 56.42` | `0:00` | Chiếc tất khủng long | **PASS** | Đã sửa L01, L02 (`F01`), L03 (`F02`) |
| P02 | `56.42 → 112.83` | `0:56` | Bảy mươi hai tháng | **PASS** | Đã thêm thẻ sao kê L04 |
| P03 | `112.83 → 162.54` | `1:53` | Ngõ nhỏ có người gọi bố | **PASS** | Đã sửa **C1** (`F03`) và cắt sạch L05 |
| P04 | `162.54 → 222.16` | `2:43` | Cách năm mươi mét | **PASS** | Đã sửa L06 (`F04`) và hạ đỉnh loudness L49b |
| P05 | `222.16 → 278.92` | `3:42` | Bữa tối bồi dưỡng | **PASS** | Đã sửa L07 (`F05`) |
| P06 | `278.92 → 336.79` | `4:39` | Bí mật của Na | MINOR | Đã sửa L09 (zoom ảnh khóa); còn L08 (bím tóc Na) |
| P07 | `336.79 → 392.33` | `5:37` | Chiếc vòng vàng | **PASS** | Đã inpaint xóa sạch `ALEXA 35` (L10) |
| P08 | `392.33 → 448.12` | `6:32` | Bạn thân trở về | MINOR | Còn L11 (tách cà phê), L12 (điện thoại hơi nghiêng) |
| P09 | `448.12 → 522.62` | `7:28` | Sinh nhật Na | MINOR | Đã sửa L13 (`F06`); còn L14 (cắt thẳng sang cầm khủng long) |
| P10 | `522.62 → 580.67` | `8:43` | Chiếc cốc ở bữa tiệc | **PASS** | Đã cắt L15, thêm lấy mẫu cốc `F07` + thẻ nhãn L16 |
| P11 | `580.67 → 640.21` | `9:41` | Căn nhà đứng tên ai | **PASS** | Đã thêm thẻ sổ đỏ L17, đồng bộ tất L03 |
| P12 | `640.21 → 692.42` | `10:40` | Lời thú nhận | **PASS** | Đã sửa L18 (`F08`) và cắt sạch lặp đuôi L19 |
| P13 | `692.42 → 750.12` | `11:32` | Không phần trăm | **PASS** | Đã inpaint xóa sạch `ARRI®` + căn thẻ `0%` khung 0 (L20) và cắt sạch L21 |
| P14 | `750.12 → 801.62` | `12:30` | Người đàn ông lúc rạng sáng | **PASS** | Đã cắt đuôi L22 và thay góc nhìn qua kính lái L23 (`F09`) |
| P15 | `801.62 → 859.92` | `13:22` | Công ty vật liệu | MINOR | Đã cắt L24 và thêm thẻ doanh nghiệp L26; còn L25 (*"vợ cũ"*) |
| P16 | `859.92 → 917.38` | `14:20` | Bàn tính trong bếp | MINOR | Còn L27 (cốc sứ → ly hổ phách) |
| P17 | `917.38 → 969.48` | `15:17` | Cháu đích tôn | **PASS** | Đã cắt sạch L28, L29 và sửa tư thế ngồi sofa L30 (`F10b`, `F11`) |
| P18 | `969.48 → 1027.37` | `16:09` | Đêm mưa | **PASS** | Đã sửa thú bông L31 (`F12`) và mũ áo mưa vàng L32 (`F13`) |
| P19 | `1027.37 → 1086.33` | `17:07` | Sáu năm trước | MINOR | Còn L33 (ngồi sàn → sofa ở S259) |
| P20 | `1086.33 → 1144.58` | `18:06` | Ba giờ sáng | **PASS** | Đã cắt nửa xanh rêu L34 và dựng tay không L35 (`F14b`, `F15`) |
| P21 | `1144.58 → 1202.67` | `19:05` | Ba mươi phần trăm | MINOR | Đã cắt nhảy nền container L38; giữ L37 chủ ý, còn L36 (bìa hợp đồng) |
| P22 | `1202.67 → 1262.29` | `20:03` | Thiệp mời | **PASS** | Đã thay phản ứng luật sư L39 (`F16`) và thêm thẻ thiệp mời L40 |
| P23 | `1262.29 → 1318.67` | `21:02` | Món quà cho bà nội | **PASS** | Đã cắt sạch L41 + L42 và thay hộp đỏ hoa văn vàng L46a (`F17`) |
| P24 | `1318.67 → 1372.67` | `21:59` | Ván bài ở quán cà phê | **PASS** | Đã crop chặt khung bàn tay/tờ giấy L43 |
| P25 | `1372.67 → 1440.58` | `22:53` | Lễ nhận cháu | **PASS** | Đã sửa **C2** (`F18`), cắt L44 và cắt nhịp rút tay L45 |
| P26 | `1440.58 → 1501.62` | `24:01` | Sự thật trước bàn thờ | **PASS** | Đã thêm cầu nối vào phòng thờ `F19`, cắt L47, thêm góc toàn lộ Phong `F20`, hạ đỉnh loudness L49a |
| P27 | `1501.62 → 1560.67` | `25:02` | Lật bài | MINOR | Đã cắt đuôi giật nền Thảo L51 và kết nối góc toàn L48; còn L50 (3 góc luật sư) |
| P28 | `1560.67 → 1609.75` | `26:01` | Nhà nào hả anh | **PASS** | Đạt chuẩn PASS từ V2, giữ nguyên vẹn |
| P29 | `1609.75 → 1663.29` | `26:50` | Chữ ký cuối cùng | **PASS** | Đã thêm thẻ thỏa thuận ly hôn L52 |
| P30 | `1663.29 → 1720.48` | `27:43` | Đủ thật lòng | **PASS** | Đã thay cú kết tầng trệt nhìn ra sân vườn & cổng sắt L53 (`F21`) |
