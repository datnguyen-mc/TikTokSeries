# Review bản FULL V2 — Chồng Tôi Có Hai Nhà

**REVISION REQUIRED — Cần chỉnh sửa thêm trước khi phát hành chính thức.** Bản V2 dài **29:01.375** (`1741.375s`, rút ngắn **55.377s** so với bản V1), gồm **30 phần** và **408 cú máy đã kiểm chứng bằng khung hình**. Ghi nhận **53 mục QC** gồm **0 CRITICAL**, **20 MAJOR** và **33 MINOR**. Điểm biên tập **74/100** *(tăng +11 điểm so với 63/100 của bản V1)*.

> [!IMPORTANT]
> **Điểm sáng lớn của bản V2:** Toàn bộ **4/4 lỗi CRITICAL** (V1 L05, L06, L35, L51), toàn bộ **7/7 lỗi thoại lặp/nhầm người nói mức MAJOR** (V1 L02, L09, L18, L23, L32, L37, L50), cùng lỗi khăn đóng Bin (L57) và chữ tin nhắn Thảo (L08) **đã được khắc phục triệt để**. Phần **P28** đạt chuẩn **PASS** hoàn toàn. Tuy nhiên bản dựng vẫn chưa đạt `APPROVED WITH MINOR FIXES` vì còn **20 lỗi MAJOR** về continuity đạo cụ/vị trí và lỗi hình AI (18 lỗi còn lại/sửa dở từ V1 + 2 lỗi mới phát hiện là bàn tay thừa ở P01 và bokeh/jump-cut trên mặt Đức ở P10).

Soát ngày 10/12/2026 trực tiếp từ file MP4 V2 bằng FFmpeg, phân tích khung hình từng shot và Whisper `large-v3-turbo`. [Bản FULL V2](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V2.mp4) · [Review bản V1](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/REVIEW.md) · [Caption 30 phần](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/chong-toi-co-hai-nha/phim/full/caption.md).

[Đối chiếu với bản V1](#đối-chiếu-với-60-lỗi-bản-v1-reviewmd) · [Sửa trước](#sửa-trước) · [Bảng 53 lỗi theo mốc giây](#bảng-lỗi-theo-mốc-giây) · [Kết quả 30 phần](#kết-quả-từng-phần) · [Danh mục 408 cú máy](#danh-mục-toàn-bộ-cú-máy).

## Tổng quan chấm điểm V2 so với V1

| Hạng mục | Tỷ trọng | Bản V1 | Bản V2 | Thay đổi | Nhận xét cốt lõi |
|---|---:|---:|---:|---:|---|
| Tính nhất quán nhân vật & Continuity | 35% | 52/100 | **64/100** | +12 | Gỡ sạch L06, L35, L51, L57 và cắt cú tất trắng P29; vẫn còn 15 lỗi continuity MAJOR (điện thoại, tạp dề, đĩa ăn, tư thế đứng/ngồi, thú bông, mũ mưa, dịch chuyển P14, ban công P30). |
| Hình ảnh & Khung máy | 25% | 72/100 | **77/100** | +5 | Bỏ sạch mặt ma P03 (L05), thêm 3 thẻ chữ đồ họa sắc nét (P04, P13, P26), sạch watermark 4 góc; còn lỗi bàn tay thừa P01, bokeh/jump-cut P10, logo `ARRI®` P13 và các cú nhảy hậu cảnh. |
| Thoại & Âm thanh (đã kiểm máy) | 20% | 63/100 | **82/100** | +19 | Sửa sạch 7/7 lỗi thoại lặp/nhầm người nói mức MAJOR; peak −1.2 dBTP, −14.7 LUFS, đồng bộ tiếng–hình tốt; chỉ còn 6 lỗi lặp đuôi/nhịp nhỏ và 1 đỉnh loudness −8.60 LUFS. |
| Dựng phim & Logic kể chuyện | 20% | 71/100 | **78/100** | +7 | Nhịp dựng gọn hơn 55.4s, không bị cụt chữ tại các mối cắt sửa V2; còn thiếu cú lấy mẫu cốc P10, cắt cứng sân→phòng thờ P25–P26 và thiếu góc toàn lộ Phong P26–P27. |
| **Tổng điểm (làm tròn)** | **100%** | **63/100** | **74/100** | **+11** | **0 CRITICAL · 20 MAJOR · 33 MINOR · REVISION REQUIRED** |

## Đối chiếu với 60 lỗi bản V1 (`REVIEW.md`)

Tổng hợp trạng thái 60 lỗi của bản V1 sau vòng dựng V2: **15 lỗi đã sửa xong hoàn toàn** (4/4 CRITICAL, 9/27 MAJOR, 2/29 MINOR), **3 lỗi MAJOR sửa một phần** (L03, L24, L52), **42 lỗi giữ nguyên** (15 MAJOR, 27 MINOR), cộng **8 lỗi mới phát hiện / phát sinh ở V2** (2 MAJOR, 6 MINOR) → tổng **53 lỗi V2**.

| Mã V1 | Mức V1 | Phần | Trạng thái ở V2 | Mã V2 | Chi tiết đối chiếu trên bản V2 |
|---|---|---|---|---|---|
| L05 | CRITICAL | P03 | **ĐÃ SỬA ✅** | — | Thay mặt Hạnh chồng trong suốt lên ngõ bằng cú S035 (136.167→137.792s) Hạnh ngồi trong ô tô sau cửa kính mưa sạch sẽ. |
| L06 | CRITICAL | P03 | **ĐÃ SỬA ✅** | — | Thay cú Hạnh đứng giữa ngõ che miệng bằng cú S040 (155.417→158.458s) Hạnh giữ nguyên vị trí ghế lái sau vô-lăng. |
| L35 | CRITICAL | P17 | **ĐÃ SỬA ✅** | — | Cắt bỏ trọn cú 1.2s lỗi không gian (mẹ Đức ngồi sau lưng Hạnh + vai mờ); S228 cắt sạch sang S229 tại 942.708s. |
| L51 | CRITICAL | P25 | **ĐÃ SỬA ✅** | L45 *(nhịp nhỏ)* | Thay hẳn cú tay áo đỏ thêu vàng–vest bằng S344 (1450.333→1452.083s) đúng Hạnh áo đen đưa hộp cho mẹ Đức áo tím; chỉ còn giật nhẹ nhịp đưa tay ở cắt 1452.083s (L45 MINOR). |
| L02 | MAJOR | P01 | **ĐÃ SỬA ✅** | L02 *(hình)* | Cắt gọn S005 còn 1.500s giữ đúng câu Hạnh hỏi; câu “Ừ, chủ đầu tư giục lắm” chuyển gọn sang Đức ở S006 (22.625→26.958s). Tuy nhiên soi khung gốc phát hiện bàn tay thừa + tranh lơ lửng ở S005 (L02 V2). |
| L08 | MAJOR | P04 | **ĐÃ SỬA ✅** | — | Thêm hộp tin nhắn đồ họa rõ nét tại S049 (180.458→184.458s): “Thảo / Tớ đang công tác trong Nam. / Mai gọi lại nhá.” |
| L09 | MAJOR | P05 | **ĐÃ SỬA ✅** | — | Cắt gọn S062 còn 1.791s; câu “Chồng đi công trình về phải bồi dưỡng chứ” chỉ còn đúng một lượt trên S063 (229.708→234.167s). |
| L18 | MAJOR | P10 | **ĐÃ SỬA ✅** | L15 *(hình)* | Câu “Anh đã bảo rồi, chờ anh thu xếp” chỉ còn một lượt trên S133 (532.583→535.125s). Tuy nhiên điểm cắt sang cú câm S134 (535.125→538.125s) lộ jump-cut hậu cảnh và đốm bokeh vàng trên mắt (L15 V2). |
| L23 | MAJOR | P12 | **ĐÃ SỬA ✅** | — | S167 (677.667→678.875s) cắt gọn còn 1.208s Hạnh im lặng khép miệng; “Ý em là gì? Em đừng có bịa chuyện!” chỉ còn một lượt trên Đức ở S168 (678.875→682.917s). |
| L32 | MAJOR | P16 | **ĐÃ SỬA ✅** | — | Rút gọn S217; “Ly hôn xong, cưới em, 30% cổ phần sang tên em” phát liền một lượt sạch trên Phong ở S218 (893.375→899.417s). |
| L37 | MAJOR | P18 | **ĐÃ SỬA ✅** | — | S240 (994.208→996.458s) chỉ còn Đức hỏi; “Con nghe hết rồi. Chuyện nhà anh.” chỉ còn một lượt trên Hạnh ở S241 (996.458→1000.500s). |
| L50 | MAJOR | P24 | **ĐÃ SỬA ✅** | — | Bỏ góc lặp 4 giây; “Bin có biết bố nó là ai không?” chỉ còn một lượt ở S327 (1374.875→1378.875s) rồi cắt thẳng sang Thảo sững sờ ở S328. |
| L57 | MAJOR | P28 | **ĐÃ SỬA ✅** | — | Cắt bỏ cú sàn lặp và cú Hạnh lau mặt Bin đội lại khăn đóng (~10.4s); S381 Bin đầu trần cắt sạch sang phản ứng Hạnh S382 (1610.208s), thoại nối trọn vẹn. P28 đạt **PASS**. |
| L03 | MAJOR | P01, P11, P29 | **SỬA 1 PHẦN ⚠️** | L03 | Đã cắt cú 6s tất vải trắng đặt bàn ở P29 (`1671.708→1675.708s` nối thẳng sang Đức), nhưng trong P01 chiếc tất vẫn biến đổi 3 dạng (`26.958→55.250s`) và lệch tông xanh giữa P11–P29. |
| L24 | MAJOR | P13, P14, P26 | **SỬA 1 PHẦN ⚠️** | L20 | Đã gắn thẻ đồ họa “Kết quả ADN / Đức và Bin / 0%” dễ đọc tại P13 (`712.625→717.000s`) và P26 (`1466.583→1471.542s`), nhưng 3 tờ phiếu gốc vẫn khác bố cục hoàn toàn và tờ P13 lộ rõ logo “ARRI®” cùng bảng số vô nghĩa. |
| L52 | MAJOR | P23, P25, P26 | **SỬA 1 PHẦN ⚠️** | L46 | Đã bỏ cú tháo nơ gói phẳng màu kem đầu P26, nhưng hộp gói P23 (đỏ trơn có nơ) vẫn khác hộp P25 (đỏ hoa vàng không nơ) và cắt cứng `1466.583s` nhảy tức thì từ sân sáng vào phòng thờ tối. |
| L07, L10, L12, L16, L19, L21, L27, L29, L36, L38, L39, L42, L45, L54, L59 | 15 MAJOR | P04–P30 | **VẪN CÒN ❌** | L06, L07, L09, L13, L16, L18, L23, L24, L30, L31, L32, L35, L39, L48, L53 | 15 lỗi continuity hình ảnh và nhảy hậu cảnh lớn của V1 chưa được chỉnh trong V2 (xem mốc giây mới chính xác tại Bảng 53 lỗi bên dưới). |
| L28, L60 | 2 MINOR | P14, P30 | **ĐÃ SỬA ✅** | — | L28: góc ngõ trống P14 rút từ 5.5s còn **2.542s** (`800.417→802.958s`). L60: cú giữ mặt Hạnh sau câu chốt P30 rút từ ~5.0s còn **2.42s** (`1732.41→1734.833s`). |
| 27 lỗi MINOR còn lại của V1 | 27 MINOR | P01–P29 | **VẪN CÒN ❌** | L01, L04, L08, L10–L12, L14, L17, L19, L21–L22, L25–L28, L33–L34, L36–L37, L40–L43, L47, L49–L50, L52 | Các lỗi MINOR về chữ chứng từ/thiệp/hồ sơ, tách cà phê, bím tóc Na, đuôi thoại lặp (L22/L25/L34/L44/L47), nhảy màu hành lang P20 và đỉnh loudness −8.60 LUFS vẫn giữ nguyên. |
| Phát hiện mới ở V2 | 2 MAJOR, 6 MINOR | P01, P03, P10, P17, P21, P25, P27 | **MỚI / CHƯA GHI Ở V1 🆕** | L02, L05, L15, L29, L38, L44, L45, L51 | 2 MAJOR: bàn tay thứ ba + giấy lơ lửng S005 (L02) và jump-cut/bokeh trên mắt Đức S134 (L15). 6 MINOR: cú lóe 0.5s Thảo P03 (L05), đuôi thoại “Sao nghiệm?” P17 (L29), nhảy nền container P21 (L38), hòa tan lệch bát cúng P25 (L44), giật nhịp trao hộp P25 (L45), cú giật nền 0.5s Thảo P27 (L51). |

## Sửa trước

**Không còn lỗi CRITICAL nào trên bản V2 (`0 CRITICAL`).** Bốn lỗi chặn phát hành của V1 (L05, L06, L35, L51) đều đã được xử lý triệt để.

Để đẩy bản V2 lên mức **APPROVED / APPROVED WITH MINOR FIXES**, ưu tiên xử lý trước **8 lỗi MAJOR dễ lộ mắt nhất** theo bảng dưới đây (đều có mốc giây chính xác trên timeline V2):

| Giây bắt đầu → kết thúc | Timecode | Phần | Lỗi MAJOR ưu tiên sửa trước |
|---|---|---|---|
| `21.125 → 22.625` | `00:21.125 → 00:22.625` | P01 | **L02** · Bàn tay lạ ở mép phải cầm sẵn bình cà phê + tờ tranh tự dính lơ lửng trên áo Hạnh. |
| `532.583 → 538.125` | `08:52.583 → 08:58.125` | P10 | **L15** · Jump-cut hậu cảnh cửa kính mưa trên cận Đức ôm trán + vệt ám xanh má và đốm bokeh vàng bay qua mắt. |
| `712.417 → 717.000` | `11:52.417 → 11:57.000` | P13, P14, P26 | **L20** · Tờ phiếu ADN P13 lộ logo hãng máy quay `ARRI®` + bảng số vô nghĩa, và lệch hoàn toàn 3 mẫu phiếu P13/P14/P26. |
| `785.417 → 794.375` | `13:05.417 → 13:14.375` | P14 | **L23** · Hạnh dịch chuyển tức thì ra đứng ngoài cổng ngõ; Phong biến mất và xe quay đầu đổi đèn pha sang đèn hậu qua 1 đường cắt. |
| `822.458 → 826.958` | `13:42.458 → 13:46.958` | P15 | **L24** · Hậu cảnh văn phòng sau lưng Hạnh nhảy đột ngột từ đèn bàn sang vách kính sọc ngang ngay tại 825.708s. |
| `1233.000 → 1237.917` | `20:33.000 → 20:37.917` | P22 | **L39** · Hậu cảnh phòng luật sư sau lưng Hạnh nhảy đột ngột từ nền sáng mờ sang kệ sách hồ sơ tại 1235.583s. |
| `1450.333 → 1471.542` | `24:10.333 → 24:31.542` | P23, P25, P26 | **L46** · Hộp quà P23 (đỏ trơn có nơ) khác hộp P25 (đỏ hoa vàng), và cắt cứng 1466.583s nhảy tức thì từ sân nắng vào phòng thờ tối. |
| `1714.208 → 1741.375` | `28:34.208 → 29:01.375` | P30 | **L53** · Cửa sổ nhà mới P30 nhìn ngang tầng trệt ra cổng sân (S403, S406) nhưng cú kết S408 cùng căn phòng lại nhìn ra ban công chung cư cao tầng. |

Sau 8 điểm trên, xử lý tiếp nhóm continuity đạo cụ/tư thế còn lại: **L03** (tất 3 dạng ở P01), **L06** (điện thoại P04 quay màn hình ra ngoài), **L07** (tạp dề/đồ ăn P05), **L09** (ảnh điện thoại biến dạng P06), **L13** (đĩa thức ăn biến mất P09), **L16** (nhãn túi mẫu/cốc P10), **L18 & L30** (Đức & mẹ Đức đứng ngồi lặp P12, P17), **L31, L32, L35** (thú bông & mũ áo mưa P18, P20), và **L48** (góc toàn lộ Phong P26–P27).

## Kiểm tra hình và cú máy

- **Thông số kỹ thuật (`ffprobe`):** Container MP4 (`mov,mp4,m4a,3gp,3g2,mj2`), dung lượng **451.28 MB** (~430 MiB). Luồng hình H.264 High (`avc1`), **1280 × 720** (tỷ lệ 16:9, `yuv420p`, `bt709` primaries), tốc độ **24.000 fps** cố định, tổng **41.793 frame**, thời lượng chính xác **1741.375 giây (`29:01.375`)**, bitrate video **1.841 kbps**. Quét giải mã toàn file (`ffmpeg -v error -f null -`) ghi nhận **0 lỗi giải mã / 0 frame hỏng / 0 rớt khung**.
- **Khung đen (`blackdetect`) & khung đứng (`freezedetect`):** Chỉ có hai cụm khung đen hợp lệ ở đầu và cuối bản xuất là **`0.000 → 0.083s`** (vào hình) và **`1741.250 → 1741.333s`** (kết fade-out từ `1740.750s`). Không có khung đen giữa phim. Quét gần đứng hình ở ngưỡng tiêu chuẩn (`-50 dB`, ≥1.5s) trả về **0 đoạn đóng băng**; ở ngưỡng nhạy hơn (`0.005`, ≥1.5s) chỉ đánh dấu 4 đoạn chuyển động rất chậm là `590.958 → 592.583s` (luật sư P11), `650.542 → 652.625s` (Đức P12), `781.958 → 785.417s` (cận trong xe P14 — ghi tại L22) và `800.417 → 801.917s` (góc ngõ P14 đã được rút ngắn sạch).
- **Rà soát cú máy & kiểm chứng trực quan:** Quét sai khác pixel và độ tuyến tính hòa tan toàn bộ 41.793 frame xác định **29 ranh giới chuyển phần** (28 đoạn hòa tan 0.5 giây và 1 cú cắt cứng tại `1466.583s` giữa P25 và P26) cùng **408 cú máy thật** (`S001–S408`). Toàn bộ 408 cú máy đã được xuất contact sheet 3 khung/shot theo từng phần (`P01–P30`) và kiểm tra trực tiếp bằng mắt, kết hợp phóng to khung độ phân giải cao tại toàn bộ các điểm cắt sửa V2, thẻ chữ mới và lỗi nghi vấn.
- **Watermark, phụ đề & đồ họa chữ mới:** Ảnh trung bình 62 khung tại cả 4 góc 1280×720 (`200×100 px`) hoàn toàn sạch, **không có logo, watermark AI hay phụ đề chồng sai**. Bản V2 không có track phụ đề rời; đã bổ sung **3 thẻ đồ họa chữ tiếng Việt** sắc nét (hộp tin nhắn Thảo ở P04 `180.458 → 184.458s`, thẻ kết quả ADN `0%` ở P13 `712.625 → 717.000s` và P26 `1466.583 → 1471.542s`). Lưu ý riêng tờ giấy ADN gốc ở P13 vẫn lộ logo thương hiệu `ARRI®` do AI tự sinh (ghi tại **L20**) và nắp hộp vòng P07 vẫn còn chữ `ALEXA` (**L10**).

## Kiểm tra âm thanh và lời thoại

- **Thông số & Loudness (`ebur128` + `silencedetect`):** AAC LC stereo 48 kHz, bitrate **226 kbps**, thời lượng **1741.373s** (khớp đầu tại `0.000s`, lệch cuối luồng hình chỉ **2.0 ms** — không có hiện tượng trôi đồng bộ). Đo toàn bản theo EBU R128 đạt **−14.7 LUFS tích hợp** (rất sát mục tiêu −14 LUFS của `caption.md`), **True Peak −1.2 dBTP** (cải thiện 0.2 dB so với −1.0 dBTP của V1; đỉnh khung cao nhất −1.20 dBTP tại `28.400s`, **0 clipping**), dải động **LRA 12.2 LU**. Phép dò khoảng lặng (`-45 dBFS`, ≥0.55s) trả về **0 khoảng lặng chết**.
- **Các đỉnh âm lượng ngắn hạn (3s Short-Term):** Hai điểm tăng mạnh nhất là **−8.60 LUFS tại `1513.700s`** (cú công bố bố thật ở P26 — ghi tại **L49**) và **−9.00 LUFS tại `184.300s`** (P04); đỉnh tức thời 400ms (Momentary) cao nhất là −6.30 LUFS tại `991.400s` (cảnh đêm mưa P18). Không có đoạn mất tiếng bất thường.
- **Kiểm tra thoại bằng máy (Whisper `large-v3-turbo`):** Đã chép tiếng Việt toàn bộ 29 phút (336 phân đoạn) và chạy lượt kiểm chứng cắt riêng từng cú máy trên 45 cửa sổ đối thoại trọng yếu để đối chiếu khẩu hình và điểm cắt. Kết quả xác nhận **toàn bộ 7/7 lỗi thoại lặp/nhầm người nói mức MAJOR của V1 (L02, L09, L18, L23, L32, L37, L50) đã được sửa sạch**, đồng thời các mối cắt bỏ hình ở P28 (`1606–1616s`) và P29 (`1671–1680s`) **không làm cụt câu thoại**. Các lỗi thoại còn lại đều ở mức **MINOR** gồm 5 lỗi lặp đuôi/nhịp cũ (L19, L21, L28, L37, L41) và 1 lỗi lặp đuôi mới phát hiện ở P17 (`965.787 → 966.247s`, “Sao nghiệm?”, **L29**).
- **Hạng mục chưa kiểm bằng tai & giới hạn:** Hai câu thoại có ASR nhận dạng kém ổn định tương tự bản V1 là tiếng Bin gọi bố ở P03 (quanh `137.8 → 145.7s`) và lời bà nội phát biểu mở lễ ở P25 (quanh `1398.0 → 1406.5s`); độ rõ phát âm hai câu này **chưa kết luận**. Toàn bộ **chất giọng (timbre), độ đồng nhất giọng vùng miền giữa các cảnh, tỷ lệ nhạc nền lấn từng từ và lip-sync sát từng âm vị trên toàn phim chưa duyệt bằng tai trực tiếp** (cần một lượt nghe kiểm bằng tai nghe trước khi xuất master phát hành).

## Bảng lỗi theo mốc giây

**CRITICAL (0):** Không có. **MAJOR (20):** Đứt gãy continuity nhân vật/đạo cụ/không gian hoặc lỗi hình AI lộ rõ cần sửa trước bản phát hành chính thức. **MINOR (33):** Lỗi nhỏ có thể xử lý trong vòng dựng tinh. Lỗi đạo cụ xuyên nhiều phần được gom một mã và ghi rõ các phần đối chiếu.

| Lỗi | Giây bắt đầu → kết thúc | Timecode trong bản V2 | Cảnh | Hạng mục | Quan sát | Mức | Cách sửa |
|---|---|---|---|---|---|---|---|
| L01 | `0.000 → 15.000` | `00:00.000 → 00:15.000` | P01 | Dựng / mốc thời gian | Đoạn nhặt và xem tranh trong ô tô nối thẳng sang bữa sáng tại 15.000s, câu “Nhà mình làm gì có con trai?” mở nút thắt ngay trước lúc đổi không gian khiến người xem dễ hiểu nhầm cảnh tranh xảy ra trước bữa sáng. | **MINOR** | Giữ đoạn mở nhưng thêm dấu hiệu mốc thời gian ở điểm cắt 15.000s (tiếng bếp vào trước hình hoặc thẻ thời gian ngắn). |
| L02 | `21.125 → 22.625` | `00:21.125 → 00:22.625` | P01 | Hình AI / bàn tay thừa & vật lơ lửng | Trong cú Hạnh hỏi “Lại 3 ngày hả anh?” (đã cắt gọn để sửa lỗi lặp thoại V1 L02), mép phải khung hình lộ sẵn một bàn tay thứ ba không rõ của ai cầm quai bình cà phê suốt 1.5s; đến 22.15–22.40s cả hai tay Hạnh đều rời tờ tranh gấp nhưng tờ giấy vẫn dính lơ lửng trên bụng áo len. | **MAJOR** | Tạo lại hoặc crop/inpaint bỏ bàn tay thừa ở mép phải và giữ tờ tranh đặt trên bàn (hoặc thay bằng take Hạnh cầm cốc/ấm rót cà phê sạch sẽ). |
| L03 | `26.958 → 55.250` | `00:26.958 → 00:55.250` | P01, P11, P29 | Đạo cụ / chiếc tất | V2 đã bỏ cú 6 giây chiếc tất vải trắng trên bàn ở P29 (giờ cắt thẳng từ túi zip ở 1671.708–1675.708s sang Đức). Tuy nhiên ngay trong P01 chiếc tất vẫn đổi qua 3 dạng khác nhau: xanh lam sáng có khủng long xanh lục ở 29.500s (S007), tất sẫm màu hơn ở 38.300s (S010), và vật Hạnh giữ ở 54.000s (S015) trông như mảnh giấy/vải trắng gấp có nét xanh; túi zip ở P11 (587.000s, xanh bạc hà) và P29 (1675.000s, xanh da trời nhạt) vẫn lệch sắc. | **MAJOR** | Khóa đúng một mẫu tất xanh khủng long cho toàn phim, đặc biệt thay cận tay Hạnh ở S015 (51.708–55.250s) và đồng bộ màu tất trong túi zip giữa P11 và P29. |
| L04 | `55.250 → 70.250` | `00:55.250 → 01:10.250` | P02 | Chữ trên chứng từ | Cận sao kê khoanh bút đỏ (55.250–59.208s) và toàn cảnh giấy trải bàn (65.208–70.250s) vẫn không đọc rõ dòng giao dịch “30 triệu, ngày 15” ở 720p; chưa có thẻ đồ họa hỗ trợ như P04/P13/P26. | **MINOR** | Thêm thẻ chú thích ngắn đồng bộ phong cách V2 (“Ngày 15 hàng tháng — 30.000.000đ”) hoặc thay insert sao kê hư cấu chữ lớn dễ đọc. |
| L05 | `158.458 → 165.458` | `02:38.458 → 02:45.458` | P03 | Dựng / jump-cut & cú lóe 0.5 giây | Sau khi sửa sạch hai lỗi CRITICAL (V1 L05, L06), phần cuối P03 còn hai vết cắt gắt trên hình Thảo đứng trước cổng: cú jump-cut 0.708s tại 161.292s (S042) nhảy tư thế Thảo từ xoay vào cổng sang nhìn ra, và sau cận Hạnh kết lúc 164.958s lại lóe thêm đúng 0.500 giây hình Thảo (S044, 164.958–165.458s) ngay trước hòa tan sang P04. | **MINOR** | Bỏ cú jump-cut 0.708s (S042) và bỏ hẳn cú lóe 0.500s (S044); giữ cận Hạnh ở S043 hòa tan trực tiếp sang điện thoại đầu P04. |
| L06 | `165.458 → 184.458` | `02:45.458 → 03:04.458` | P04 | Continuity / điện thoại | Một cuộc gọi vẫn nhảy liên tục giữa gắn giá táp-lô (165.458–168.917s), áp tai (168.917–172.417s và 176.917–180.458s — màn hình sáng quay ngược ra ngoài tại 178.500s), rồi lập tức quay lại gắn sẵn trên giá táp-lô ở 180.458s. | **MAJOR** | Khóa một cách gọi (để nguyên trên giá bật loa ngoài) hoặc thêm động tác tháo/gắn máy; sửa chiều màn hình đang quay ra ngoài ở S048 (176.917–180.458s). |
| L07 | `234.167 → 247.208` | `03:54.167 → 04:07.208` | P05 | Continuity / tạp dề và bàn ăn | Tại 236.917s (S064) Hạnh vẫn đứng mặc tạp dề tối màu rót cà phê bên bàn đầy trứng ốp và nước cam. Ngay sau cắt 237.208s (S065), cô đã ngồi, tạp dề cùng toàn bộ đĩa trứng và ly nước cam biến mất giữa cùng mạch thoại. | **MAJOR** | Chèn cú chuyển thời gian (cởi tạp dề / dọn bớt đĩa) hoặc giữ tạp dề và bố trí món ăn nhất quán qua đường cắt 237.208s. |
| L08 | `297.958 → 334.958` | `04:57.958 → 05:34.958` | P06 | Continuity / tóc Na | Bím tóc của Na nằm bên vai trái (phải khung hình) ở 297.958–310.000s (S080, S082), sau cận điện thoại đột ngột đổi sang vai phải (trái khung hình) từ 314.458s (S084, S087) mà không có thao tác chuyển tóc. | **MINOR** | Khóa một bên vai cho bím tóc xuyên cảnh giường ngủ hoặc lật/tạo lại góc S084, S087 cho khớp S080. |
| L09 | `310.000 → 314.458` | `05:10.000 → 05:14.458` | P06 | Continuity / ảnh bằng chứng | Ảnh trên màn hình điện thoại ở S083 vẫn biến dạng sang bức ảnh khác ngay khi ngón tay chạm màn hình (từ Bin lệch trái Đức với phụ nữ nhìn nghiêng sang Bin ngồi giữa trước bánh cùng thêm người phía sau); đồng thời khác ảnh có bà nội trên máy tính bảng ở S078 (292.625–295.000s). | **MAJOR** | Dùng ảnh tĩnh đã khóa mặt nhân vật ghép vào màn hình điện thoại; nếu phóng to thì chỉ scale cùng một ảnh, nếu xem ảnh thứ hai phải dựng rõ thao tác vuốt chuyển ảnh. |
| L10 | `369.500 → 372.500` | `06:09.500 → 06:12.500` | P07 | Chữ / hộp vòng | Lòng nắp hộp nhung đỏ vẫn hiện rõ dòng chữ thương hiệu màu vàng “ALEXA” tại 372.210s (S095), hút mắt ngang với chiếc vòng vàng vốn là manh mối chính. | **MINOR** | Xóa/che chữ “ALEXA” trong lòng nắp hộp nhung bằng nhung trơn trong hậu kỳ. |
| L11 | `395.000 → 450.792` | `06:35.000 → 07:30.792` | P08 | Continuity / tách cà phê | Cặp tách cà phê trên bàn đổi liên tiếp ba kiểu trong cùng một cuộc gặp: hai tách men be/hoa lam (395.000–399.000s), tách trắng trơn (410.000–425.000s), rồi hai tách xanh rêu đậm (427.958–450.792s). | **MINOR** | Đồng bộ một kiểu tách và đĩa cố định cho hai nhân vật ở các cú cận bàn và trung cảnh. |
| L12 | `427.958 → 435.458` | `07:07.958 → 07:15.458` | P08 | Khung hình / ảnh của Bin | Khi Thảo xoay điện thoại cho Hạnh xem ảnh con (427.958–431.375s, S110), màn hình vẫn nghiêng và lóa trắng gần hết nên khán giả không thấy mặt Bin trước câu “Thằng bé giống bố nó lắm nhỉ”. | **MINOR** | Chèn 1 giây góc POV nhìn rõ ảnh bé Bin trên màn hình điện thoại (không lộ mặt bố) ngay trước cận phản ứng Hạnh ở S111. |
| L13 | `474.208 → 480.792` | `07:54.208 → 08:00.792` | P09 | Continuity / đĩa thức ăn | Cuối góc rộng 477.500s (S122) Đức vẫn cầm đĩa thức ăn ngang bụng khi Bin chạy tới; ngay sau điểm cắt 477.792s (S123) hai tay Đức buông trống đón Bin ôm còn chiếc đĩa biến mất hoàn toàn. | **MAJOR** | Cắt sớm trước khi lộ đĩa hoặc chèn 0.8s cú Đức đặt vội đĩa thức ăn xuống bàn/tủ trước khi ôm Bin. |
| L14 | `491.750 → 504.208` | `08:11.750 → 08:24.208` | P09 | Continuity / khủng long đồ chơi | Cận S126 kết thúc ở cảnh con khủng long nhựa nằm trên thảm (495.500s); ngay sang S127 (495.792s) Hạnh đã đứng bên bàn và nâng sẵn món đồ chơi trên tay mà thiếu động tác nhặt hoặc nhận. | **MINOR** | Chèn 0.6–1.0s cận tay Hạnh nhặt con khủng long từ mặt thảm lên trước khi cắt sang S127. |
| L15 | `532.583 → 538.125` | `08:52.583 → 08:58.125` | P10 | Hình AI / jump-cut hậu cảnh & đốm bokeh trên mặt | V2 đã sửa xong câu lặp V1 L18 (“Anh đã bảo rồi”) gọn trong S133 (532.583–535.125s), nhưng ngay điểm cắt 535.125s sang S134 (535.125–538.125s, không có thoại) khuôn mặt Đức ôm trán giữ gần nguyên tư thế còn hậu cảnh nhảy đột ngột sang cửa kính mưa, má phải lộ vệt ám xanh và chùm chấm bokeh vàng bất thường bay ngang mắt phải (537.500–538.125s). | **MAJOR** | Bỏ hẳn cú đệm S134 bị lỗi (535.125–538.125s) và cắt thẳng từ cuối câu thoại ở S133 sang góc rộng Hạnh nghe lén trên cầu thang (S135). |
| L16 | `553.125 → 568.125` | `09:13.125 → 09:28.125` | P10 | Kể chuyện / chuỗi lấy mẫu | Chuỗi thu thập mẫu chỉ có lược gói giấy (S138) và hai túi zip không đọc được nhãn (S140, một túi chứa vật dạng bàn chải/tăm bông, một túi chứa tóc); vẫn thiếu cảnh lấy mẫu chiếc cốc như tiêu đề “Chiếc cốc ở bữa tiệc” và thiếu nhãn phân biệt mẫu Đức với mẫu Bin. | **MAJOR** | Thêm nhãn đọc được (hoặc thẻ chữ V2) cho hai túi mẫu và bổ sung cú ngắn lấy mẫu từ chiếc cốc hoặc đổi tên phần cho khớp hình. |
| L17 | `606.125 → 608.583` | `10:06.125 → 10:08.583` | P11 | Chữ / hồ sơ căn nhà | Cận bút đỏ chỉ lên giấy tờ căn nhà có dấu đỏ (606.125–608.583s, S151) vẫn có khối chữ dày khó đọc tên chủ sở hữu ở độ phân giải 720p. | **MINOR** | Thêm thẻ chú thích ngắn kiểu V2 (“Chủ sở hữu: Mẹ chồng”) hoặc thay insert giấy tờ nhà đọc rõ tên chủ đứng sổ. |
| L18 | `646.708 → 687.375` | `10:46.708 → 11:27.375` | P12 | Continuity / tư thế Đức | Trong cùng mạch đối thoại liên tục, Đức nhảy tư thế 4 lần không có cú chuyển: đứng (646.708–652.625s, S160), ngồi sofa (667.125–672.125s, S164), bật đứng lại (676.083–677.667s S166 và 678.875–682.917s S168), rồi lập tức ngồi lại trước bàn đẩy giấy (682.917–687.375s, S169). | **MAJOR** | Thống nhất hai nhịp đứng rồi ngồi có cú Đức ngồi xuống rõ ràng, hoặc tạo lại S166/S168 ở tư thế ngồi trên sofa. |
| L19 | `667.125 → 669.600` | `11:07.125 → 11:09.600` | P12 | Thoại / lặp đuôi | Whisper xác nhận câu hỏi của Đức ở S164 vẫn bị lặp đuôi: “Em không hỏi mẹ nó là ai à?” (667.125–668.805s) nối ngay bằng “Nó là ai à?” (668.925–669.485s). | **MINOR** | Cắt bỏ phần đuôi lặp 668.85–669.55s và lấp bằng tiếng phòng (room tone) trước câu đáp “Em biết rồi” của Hạnh. |
| L20 | `712.417 → 717.000` | `11:52.417 → 11:57.000` | P13, P14, P26 | Đạo cụ & chữ / phiếu ADN (lộ logo ARRI®) | V2 đã bổ sung thẻ đồ họa “Kết quả ADN / Đức và Bin / Xác suất quan hệ cha-con | 0%” rất dễ đọc ở P13 (hiện từ 712.625s, trễ 0.208s sau cắt) và P26 (1466.583–1471.542s). Tuy nhiên ba tờ giấy ADN gốc vẫn là ba mẫu hoàn toàn khác nhau: P13 (S176) lộ rõ logo hãng máy quay “ARRI®” ở góc trên trái cùng bảng chữ vô nghĩa khoanh đỏ “11.55”; P14 (S193, 790.042–794.375s) là tờ “DNA TEST REPORT” in số “0%” lớn ở giữa; P26 (S347) lại là tờ có biểu trưng tròn đỉnh giữa. | **MAJOR** | Khóa một mẫu phiếu ADN hư cấu thống nhất (tuyệt đối xóa logo thương mại “ARRI®” và bảng chữ sai ở P13); căn thẻ đồ họa hiện ngay từ khung đầu 712.417s của S176. |
| L21 | `740.240 → 747.140` | `12:20.240 → 12:27.140` | P13 | Thoại / lặp tên gọi | Sau “Anh nuôi con người khác 6 năm”, tiếng gọi “Đức ạ” vẫn bị lặp hai lần liền (744.820–745.260s và 745.260–747.140s) kéo qua cú Hạnh gấp giấy. | **MINOR** | Giữ một lần gọi “Đức ạ” và một khoảng lặng cảm xúc (cần nghe kiểm tra lại xem lần hai có phải nhấn chủ ý hay lặp take). |
| L22 | `775.375 → 785.417` | `12:55.375 → 13:05.417` | P14 | Dựng / cận trong xe | Hai cú gần trùng trục qua kính lái Hạnh cầm cốc cà phê đứng liền 10.042s (S189–S190) với cú giật khung nhẹ tại 780.417s; bộ dò gần đứng hình ghi nhận đoạn 781.958–785.417s chuyển động rất ít. | **MINOR** | Gộp về một take sạch hoặc chèn cận mắt/tay cầm cốc cà phê tại điểm cắt 780.417s để tránh jump-cut. |
| L23 | `785.417 → 794.375` | `13:05.417 → 13:14.375` | P14 | Continuity / xe và vị trí Hạnh | Hạnh vừa ngồi sau kính lái ở 785.120s đã lập tức đứng ngoài cổng ngõ ở 785.417s (S191); tại 787.120s Phong đi bộ về phía xe đang chĩa đèn pha thì qua điểm cắt 787.417s (S192) Phong biến mất còn chiếc xe lập tức xoay đèn hậu chạy xa trong khi Hạnh vẫn đứng nguyên; đến 790.042s (S193) hình lại ở trong xe Hạnh. | **MAJOR** | Giữ toàn bộ góc nhìn quan sát từ trong xe Hạnh (thay S191–S192 bằng POV qua kính chắn gió) hoặc thêm cú Hạnh mở cửa bước xuống và cú Phong lên xe quay đầu. |
| L24 | `822.458 → 826.958` | `13:42.458 → 13:46.958` | P15 | Hình / hậu cảnh nhảy | Trên cận chính diện Hạnh, tại điểm cắt 825.708s (S200 → S201) hậu cảnh đổi tức thì từ phòng có đèn bàn, đèn tròn treo và vai Đức sang vách kính sọc ngang trống đèn trong khi cỡ mặt Hạnh hầu như giữ nguyên. | **MAJOR** | Bỏ cú đệm S201 (825.708–826.958s) và cắt thẳng từ cuối câu thoại Hạnh ở S200 sang phản ứng Đức ở S202. |
| L25 | `819.140 → 824.960` | `13:39.140 → 13:44.960` | P15, P23, P29 | Kể chuyện / tình trạng hôn nhân | Hạnh nói “Anh nhờ vợ cũ kiểm toán à” ở P15 trong khi đến P23 (1307.140–1315.740s) mẹ Đức vẫn giục “Cô ký đơn trước hôm ấy đi” và lễ ký ly hôn diễn ra ở P29 (1655.208–1660.708s). | **MINOR** | Thêm từ làm rõ sắc thái mỉa mai (“vợ sắp cũ”) hoặc đổi câu thoại cho khớp tiến độ pháp lý trước khi ký đơn ở P29. |
| L26 | `841.958 → 845.958` | `14:01.958 → 14:05.958` | P15 | Chữ / hồ sơ công ty | Cận tờ “ĐĂNG KÝ DOANH NGHIỆP” có ảnh Thảo (845.670s, S206) vẫn có dòng tên công ty và chức danh nhỏ, nghiêng khó đọc nhanh ở 720p. | **MINOR** | Thêm thẻ chú thích V2 (“Giám đốc: Thảo — Công ty vật liệu”) đồng bộ với P04/P13/P26. |
| L27 | `910.375 → 924.417` | `15:10.375 → 15:24.417` | P16 | Continuity / đồ trên bàn bếp | Cận S222 (910.375–914.417s) đặt cốc sứ có quai trên bàn; sang góc Phong khoác áo ở S223–S224 (914.417–924.417s) hai đồ uống đổi thành hai ly thủy tinh màu hổ phách và cụm tranh dán tủ lạnh cũng thay bố cục. | **MINOR** | Giữ cùng một cặp cốc sứ và bố cục tranh tủ lạnh xuyên cảnh bếp P16. |
| L28 | `933.375 → 937.800` | `15:33.375 → 15:37.800` | P17 | Thoại / lặp đuôi biến dạng | Sau “Cô ký đi. Nhà này đứng tên tôi” (933.375–936.395s), trên cùng cú S227 vẫn còn cụm lặp đuôi méo tiếng “Nhà nằm tôi” (936.395–937.735s). | **MINOR** | Cắt bỏ đoạn đuôi méo 936.45–937.75s và nối thẳng sang phản ứng Hạnh ở S228. |
| L29 | `962.667 → 966.640` | `16:02.667 → 16:06.640` | P17 | Thoại / lặp đuôi biến dạng | Ngay sau câu hỏi đắt giá của Hạnh “Thế mẹ đã bế cháu đi xét nghiệm bao giờ chưa?” (962.667–964.867s), cả hai lượt chép Whisper và khẩu hình Hạnh tại 966.000s đều xác nhận cô mở miệng phát thêm hai tiếng lặp biến dạng “Sao nghiệm?” (965.787–966.247s) trước khi cắt sang mẹ Đức. | **MINOR** | Cắt S233 sớm hơn khoảng 2 giây (tại ~965.3s khi Hạnh vừa khép miệng dứt câu hỏi) hoặc tắt tiếng đoạn 965.7–966.4s và cắt sang phản ứng sững sờ của mẹ Đức. |
| L30 | `957.708 → 987.167` | `15:57.708 → 16:27.167` | P17 | Continuity / mẹ Đức đứng ngồi | Mẹ Đức đang ở tư thế đứng ở S232 và S234 (957.708–972.708s), ngay sau cắt 972.708s (S235) lại đang ngồi trên sofa rồi bật dậy trong cú rộng; sang S237 (983.333s) bà lại ngồi trên sofa thêm lần nữa rồi mới xách túi đứng lên bỏ đi. | **MAJOR** | Khóa đúng một lần mẹ Đức bật dậy: giữ S232/S234 ở tầm ngồi sofa, chỉ đứng bật dậy tại S235 rồi cắt phần đầu S237 lúc bà đã đứng sẵn quay bước ra cửa. |
| L31 | `1010.083 → 1020.958` | `16:50.083 → 17:00.958` | P18 | Continuity / thú bông của Na | Na ôm chặt con thú bông xanh nhạt trước ngực tại nhà chờ xe buýt (1010.083–1015.500s, S244); ngay sang S245 (1015.500s) lúc Hạnh chạy đến ôm con, thú bông biến mất hoàn toàn. | **MAJOR** | Giữ thú bông trong tay Na ở góc hai mẹ con hoặc dựng động tác Hạnh đỡ lấy thú bông khi ôm. |
| L32 | `1020.958 → 1041.125` | `17:00.958 → 17:21.125` | P18 | Continuity / mũ áo mưa | Mũ áo mưa vàng của Na đang đội ở S246 (1020.958–1026.458s), hạ xuống ở S248 (1030.500–1036.500s), rồi tự trùm kín đầu trở lại ở S249 (1036.500–1041.125s) giữa cùng câu thoại tủi thân mà không có động tác kéo mũ. | **MAJOR** | Tạo lại S248 với mũ đội kín (hoặc giữ mũ hạ suốt S248–S249) để không nhảy trạng thái mũ giữa cao trào cảm xúc. |
| L33 | `1049.583 → 1083.958` | `17:29.583 → 18:03.958` | P19 | Continuity / vị trí ngồi | Đức ngồi bệt dưới sàn từ đầu cảnh (S251–S254), nhưng đến góc đôi xin tha thứ ở S259 (1079.500–1083.958s) anh đã ngồi ngang hàng trên sofa nắm tay Hạnh mà thiếu cú đứng lên đổi chỗ. | **MINOR** | Giữ Đức ở vị trí ngồi sàn thấp hơn Hạnh hoặc chèn 1s cú anh chống tay đứng lên ngồi cạnh sofa trước S259. |
| L34 | `1103.917 → 1106.875` | `18:23.917 → 18:26.875` | P20 | Màu / nhảy cân bằng trắng & nhấp nháy | Cận cửa kính hành lang bệnh viện và bóng đèn tuýp đổi đột ngột từ tông xanh rêu (1105.050s) sang xanh lam lạnh tại 1105.333s, kèm hai nhịp chớp exposure ở 1106.000s và 1106.292s trên cùng khuôn hình tĩnh. | **MINOR** | Cân lại cân bằng trắng đồng nhất cho S265 hoặc giữ riêng nửa xanh lam sạch (1.5s) kèm hiệu ứng âm thanh đèn nếu chủ ý chớp. |
| L35 | `1121.917 → 1148.917` | `18:41.917 → 19:08.917` | P20 | Continuity / thú bông của Phong | Phong ôm con thú bông màu nhạt đi dọc hành lang ở S270 (1121.917–1126.333s), qua điểm cắt S271 (1126.333s) hai tay anh trống trơn để áp lên má Thảo, rồi đến S275 (1143.375–1148.917s) Đức lại đang giữ chính thú bông đó trên tay mà thiếu hoàn toàn cú trao nhận. | **MAJOR** | Chèn một cú ngắn Phong chuyển thú bông sang tay Thảo/Đức, hoặc tạo lại S270–S275 không cầm thú bông để mạch nghi ngờ tập trung vào cử chỉ chạm má. |
| L36 | `1193.417 → 1212.375` | `19:53.417 → 20:12.375` | P21 | Continuity / nơi đặt hợp đồng | Hợp đồng được Phong mở trong bìa đen đặt trên nắp ca-pô ô tô (1193.417–1197.375s, S285), nhưng lúc Đức ký ở S288 (1208.417–1212.375s) giấy lại nằm trên tấm kẹp nâu đặt trên bệ bê tông. | **MINOR** | Khớp bề mặt ký (để Đức ký ngay trên bìa đen nắp ca-pô) hoặc thêm cú chuyển kẹp giấy sang bệ bê tông trước lúc ký. |
| L37 | `1199.040 → 1205.280` | `19:59.040 → 20:05.280` | P21 | Thoại / nhịp lặp | Cụm “Để Bin có tương lai” vẫn xuất hiện hai lượt nguyên vẹn sát nhau: Phong nói ở S286 (1199.040–1200.935s) rồi Đức nói lại ở S287 (1203.417–1205.277s). | **MINOR** | Nếu muốn giữ Đức tự thuyết phục mình, thêm khoảng ngập ngừng hoặc sửa gọn thành “Tương lai của Bin…”; nếu là lặp take thì chỉ giữ lượt của Phong. |
| L38 | `1219.375 → 1222.917` | `20:19.375 → 20:22.917` | P21 | Hình / hậu cảnh nhảy | Trên cận Phong nhếch mép cười sau cuộc gọi, cỡ mặt gần như giữ nguyên nhưng tại điểm cắt 1220.958s (S291 → S292) hậu cảnh nhảy đột ngột từ đường chân trời hoàng hôn và giàn giáo mờ sang một nhà container sáng đèn và trụ bê tông ngay sau đầu anh. | **MINOR** | Giữ một góc duy nhất (kéo nhẹ S291 hoặc bỏ nửa sau S292 và hòa tan sớm hơn sang P22). |
| L39 | `1233.000 → 1237.917` | `20:33.000 → 20:37.917` | P22 | Hình / hậu cảnh nhảy | Trong cận Hạnh nói về bản sao hợp đồng, tại 1235.583s (S295 → S296) hậu cảnh đổi tức thì từ phòng sáng mờ sang kệ gỗ xếp đầy hồ sơ trong khi vị trí mặt Hạnh và vai luật sư tiền cảnh gần như không đổi. | **MAJOR** | Giữ cùng một hậu cảnh kệ sách xuyên câu thoại của Hạnh, hoặc chèn cú phản ứng luật sư che điểm chuyển góc. |
| L40 | `1257.917 → 1261.833` | `20:57.917 → 21:01.833` | P22 | Chữ / thiệp mời | Thiệp mời đỏ trên điện thoại ở S302 (1257.917–1261.833s) vẫn có thiết kế giống thiệp chúc Tết với dòng chữ nhỏ không đọc được tên lễ và ngày tổ chức. | **MINOR** | Thêm thẻ chú thích V2 (“Thiệp mời: Lễ nhận cháu đích tôn — Chủ nhật”) hoặc thay đồ họa thiệp đọc rõ chữ. |
| L41 | `1288.220 → 1291.720` | `21:28.220 → 21:31.720` | P23 | Thoại / lặp đuôi | Mẹ Đức nói “Để cô biết mà tránh mặt” (1288.220–1289.960s) rồi lặp nguyên cụm “Mà tránh mặt” (1289.960–1291.720s) ngay trong cùng cú S308. | **MINOR** | Cắt bỏ phần lặp đuôi 1290.0–1291.7s hoặc chèn phản ứng Hạnh ở giữa nếu cố ý nhấn để sỉ nhục. |
| L42 | `1292.417 → 1297.417` | `21:32.417 → 21:37.417` | P23 | Hình / nền phòng khách nhảy | Hạnh cầm thiệp đỏ ở cùng độ cao nhưng tại 1294.083s (S309 → S310) hậu cảnh nhảy từ tường và đèn cây sang cửa ra vào và khung tranh. | **MINOR** | Chèn 1 giây cận mặt thiệp đỏ giữa hai take hoặc giữ trọn câu trên cùng một góc S310. |
| L43 | `1371.917 → 1374.875` | `22:51.917 → 22:54.875` | P24 | Continuity / đồ uống | Ly cà phê sữa đá lớn đặt nổi bật giữa bàn ở S320 và S322 (1341.917–1356.917s), nhưng cận bàn tay Hạnh đẩy giấy ở S326 (1371.917–1374.875s) lộ mặt bàn trống trơn, ly đồ uống biến mất. | **MINOR** | Cắt khung S326 hẹp hơn vào bàn tay và tờ giấy để vùng đặt ly nằm ngoài khung một cách hợp lý, hoặc giữ ly ở mép bàn. |
| L44 | `1421.167 → 1425.833` | `23:41.167 → 23:45.833` | P25 | Dựng & hình / hòa tan lệch nền bát cúng | Cận bát nước cúng trên bàn gỗ (S337) hòa tan tại 1424.583–1425.083s sang một góc khác của cùng bát cúng (S338), nhưng bàn tiệc, cột nhà và khách ngồi phía sau đổi hoàn toàn qua lớp hòa tan mà không thêm thông tin kể chuyện. | **MINOR** | Giữ duy nhất cú S337 (1421.167–1424.583s) rồi cắt thẳng sang toàn cảnh Hạnh và Na bước qua cổng (S339). |
| L45 | `1450.333 → 1460.542` | `24:10.333 → 24:20.542` | P25 | Continuity / giật nhịp trao hộp quà | V2 đã thay sạch lỗi CRITICAL tay áo đỏ thêu vàng (V1 L51) bằng đúng Hạnh áo đen đưa hộp quà cho mẹ Đức áo tím ở S344 (1450.333–1452.083s). Tuy nhiên khi cắt sang góc trung S345 (1452.083–1460.542s), tay Hạnh đang đưa hộp về phía trước bị rút lại sát eo để làm lại động tác trao hộp một lần nữa. | **MINOR** | Cắt điểm vào của S345 trễ khoảng 1.5–2.0s đúng nhịp hộp vừa chạm tay mẹ Đức (hoặc giữ thẳng S345 từ đầu động tác đưa hộp). |
| L46 | `1450.333 → 1471.542` | `24:10.333 → 24:31.542` | P23, P25, P26 | Continuity / hộp quà & nhảy không gian mở quà | V2 đã bỏ được cú tháo nơ gói phẳng màu kem ở đầu P26, nhưng vẫn còn hai đứt gãy lớn: (1) hộp Hạnh gói ở P23 (S317) là hộp đỏ trơn buộc dây nơ trong khi hộp trao và mở ở P25 (S344–S346) là hộp đỏ hoa văn vàng không nơ; (2) cú cắt cứng tại 1466.583s (S346 → S347) chuyển tức thì từ mẹ Đức đang nhấc nắp hộp ngoài sân nắng sáng sang mẹ Đức đứng trong phòng thờ tối nến đã cầm sẵn tờ ADN mở ra. | **MAJOR** | Đồng bộ một mẫu hộp đỏ từ lúc gói đến lúc mở và chèn cú chuyển cảnh ngắn (bước vào gian thờ hoặc đặt hộp lên bàn thờ mở nắp) trước khi cắt sang S347. |
| L47 | `1486.583 → 1492.625` | `24:46.583 → 24:52.625` | P26 | Khung hình / hậu cảnh bàn thờ nhảy | Hạnh gần như đứng yên giữa câu thoại “Lần này mẹ tự bế cháu đi”, nhưng qua điểm cắt 1490.125s (S351 → S352) bàn thờ đỏ, chân nến và cột gỗ phía sau dịch chuyển tức thì. | **MINOR** | Bỏ cú đệm S352 hoặc chèn cận phản ứng mẹ Đức ở giữa để che điểm nối góc. |
| L48 | `1507.625 → 1526.708` | `25:07.625 → 25:26.708` | P26, P27 | Dựng / vị trí khi lộ bố Bin | Hạnh công bố “Bố thật của thằng bé đang đứng ngay đây” trước bàn thờ tối (S356), cắt sang cận Phong nâng ly trong gian thờ (S357), rồi hòa tan ra sân nắng sáng (S359, 1522.125s) để Phong chối cãi; vẫn thiếu góc toàn xác nhận vị trí Phong cùng Hạnh–Đức trong gian thờ và lý do cả đoàn chuyển ra sân. | **MAJOR** | Thêm một góc toàn có cả Hạnh, Đức và Phong trong cùng không gian ở cú chỉ mặt, sau đó dựng cú bước ra sân trước khi luật sư xuất hiện. |
| L49 | `1511.000 → 1516.000` | `25:11.000 → 25:16.000` | P26 | Âm lượng / cú nhấn loudness | Cửa sổ đo 3 giây (short-term loudness) vẫn vọt lên −8.60 LUFS tại 1513.700s — mức cao nhất toàn bản V2, tăng gắt đúng điểm công bố cắt sang cận Phong (đỉnh thứ hai là −9.00 LUFS tại 184.300s ở P04). | **MINOR** | Hạ riêng nhạc/hiệu ứng nhấn khoảng 2–3 dB quanh 1511–1516s (và 182–186s) để giữ độ đồng đều với mặt bằng −14.7 LUFS. |
| L50 | `1531.042 → 1542.583` | `25:31.042 → 25:42.583` | P27 | Dựng / ba góc luật sư liên tiếp | Ba cú liên tiếp giữ luật sư đọc hồ sơ (S361–S363) với hậu cảnh khách và cổng dịch qua các điểm cắt 1534.875s và 1537.125s, đẩy phản ứng Phong xuống tận sau khi đọc xong con số 12 tỷ. | **MINOR** | Cắt sang phản ứng biến sắc của Phong ngay sau thông tin “công ty vật liệu ma” rồi mới quay lại luật sư chốt số tiền 12 tỷ. |
| L51 | `1546.708 → 1552.125` | `25:46.708 → 25:52.125` | P27 | Hình / cú nhảy nền 0.5 giây trên cận Thảo | Trên cận Thảo khóc cầm túi đen (S365), tại điểm cắt 1551.625s (S366) hậu cảnh nhảy đột ngột (cây mai vàng sau vai phải biến mất thành đèn lồng đỏ và cột tối) tạo thành đuôi giật dài đúng 0.500s trước khi cắt sang Đức. | **MINOR** | Cắt bỏ hẳn 0.500s đuôi S366 (1551.625–1552.125s) và chuyển thẳng từ S365 sang cận Đức ở S367. |
| L52 | `1630.708 → 1660.708` | `27:10.708 → 27:40.708` | P29 | Chữ / giấy ký cuối | Cận hai cây bút (S386) và cận ký tên (S391) vẫn chỉ thấy khối chữ dày khó đọc tiêu đề thỏa thuận hay điều khoản trả nhà và nuôi Na. | **MINOR** | Thay hoặc thêm thẻ tóm tắt điều khoản ngắn (“Thỏa thuận ly hôn — Trả lại căn nhà — Na ở với mẹ”) ở S386 hoặc S391. |
| L53 | `1714.208 → 1741.375` | `28:34.208 → 29:01.375` | P30 | Không gian / cửa sổ nhà mới | Cửa sổ ở S403 (1714.208–1718.208s) và S406 (1726.292–1729.208s) nhìn ngang tầng trệt thẳng ra cổng sân nơi Na chạy ra ôm Đức; nhưng cú kết S408 (1734.833–1741.375s) trong cùng căn phòng thùng đồ lại nhìn qua cửa kính ban công chung cư cao tầng ra bầu trời thành phố xa tít. | **MAJOR** | Khóa cùng một loại hình nhà (nhà đất tầng trệt hoặc chung cư): thay hậu cảnh ngoài ban công S408 thành sân vườn/cổng nhà khớp S403–S406, hoặc tạo lại S403/S406 theo góc nhìn xuống sân từ tầng cao. |

## Kết quả từng phần

Mức đánh giá của từng phần tính theo lỗi nặng nhất chạm vào phần đó (bao gồm mã lỗi đạo cụ/cốt truyện đối chiếu qua nhiều phần).

| Phần | Giây bắt đầu → kết thúc | Cú máy | Nhịp chính | Mức | Lỗi |
|---|---|---:|---|---|---|
| P01 | `0.000 → 55.250` | 15 | Chiếc tất khủng long | **MAJOR** | L01, L02, L03 |
| P02 | `55.250 → 111.667` | 13 | Bảy mươi hai tháng | **MINOR** | L04 |
| P03 | `111.667 → 165.458` | 16 | Ngõ nhỏ có người gọi bố | **MINOR** | L05 |
| P04 | `165.458 → 224.958` | 16 | Cách năm mươi mét | **MAJOR** | L06 |
| P05 | `224.958 → 281.667` | 14 | Bữa tối bồi dưỡng | **MAJOR** | L07 |
| P06 | `281.667 → 339.500` | 14 | Bí mật của Na | **MAJOR** | L08, L09 |
| P07 | `339.500 → 395.000` | 14 | Chiếc vòng vàng | **MINOR** | L10 |
| P08 | `395.000 → 450.792` | 13 | Bạn thân trở về | **MINOR** | L11, L12 |
| P09 | `450.792 → 525.292` | 15 | Sinh nhật Na | **MAJOR** | L13, L14 |
| P10 | `525.292 → 582.583` | 15 | Chiếc cốc ở bữa tiệc | **MAJOR** | L15, L16 |
| P11 | `582.583 → 642.083` | 13 | Căn nhà đứng tên ai | **MAJOR** | L03, L17 |
| P12 | `642.083 → 697.417` | 13 | Lời thú nhận | **MAJOR** | L18, L19 |
| P13 | `697.417 → 756.917` | 13 | Không phần trăm | **MAJOR** | L20, L21 |
| P14 | `756.917 → 811.958` | 13 | Người đàn ông lúc rạng sáng | **MAJOR** | L20, L22, L23 |
| P15 | `811.958 → 871.458` | 15 | Công ty vật liệu | **MAJOR** | L24, L25, L26 |
| P16 | `871.458 → 928.917` | 13 | Bàn tính trong bếp | **MINOR** | L27 |
| P17 | `928.917 → 987.167` | 12 | Cháu đích tôn | **MAJOR** | L28, L29, L30 |
| P18 | `987.167 → 1045.000` | 13 | Đêm mưa | **MAJOR** | L31, L32 |
| P19 | `1045.000 → 1103.917` | 14 | Sáu năm trước | **MINOR** | L33 |
| P20 | `1103.917 → 1163.417` | 14 | Ba giờ sáng | **MAJOR** | L34, L35 |
| P21 | `1163.417 → 1222.917` | 14 | Ba mươi phần trăm | **MINOR** | L36, L37, L38 |
| P22 | `1222.917 → 1282.417` | 14 | Thiệp mời | **MAJOR** | L39, L40 |
| P23 | `1282.417 → 1341.917` | 13 | Món quà cho bà nội | **MAJOR** | L25, L41, L42, L46 |
| P24 | `1341.917 → 1395.833` | 12 | Ván bài ở quán cà phê | **MINOR** | L43 |
| P25 | `1395.833 → 1466.583` | 15 | Lễ nhận cháu | **MAJOR** | L44, L45, L46 |
| P26 | `1466.583 → 1522.125` | 12 | Sự thật trước bàn thờ | **MAJOR** | L20, L46, L47, L48, L49 |
| P27 | `1522.125 → 1581.625` | 16 | Lật bài | **MAJOR** | L48, L50, L51 |
| P28 | `1581.625 → 1630.708` | 11 | Nhà nào hả anh | **PASS** | — |
| P29 | `1630.708 → 1684.208` | 11 | Chữ ký cuối cùng | **MAJOR** | L03, L25, L52 |
| P30 | `1684.208 → 1741.375` | 12 | Đủ thật lòng | **MAJOR** | L53 |

## Kết luận duyệt

- **Quyết định phát hành:** **REVISION REQUIRED — Cần chỉnh sửa trước khi phát hành chính thức** (tổng **53 lỗi**: **0 CRITICAL**, **20 MAJOR**, **33 MINOR**, điểm **74/100**).
- **Phần đạt chuẩn PASS (giữ nguyên):** P28 (1 phần — P28 đã gỡ sạch lỗi khăn đóng Bin và thoại nối trọn vẹn).
- **Phần chỉ còn lỗi MINOR (có thể giữ bố cục và tinh chỉnh nhẹ):** P02, P03, P07, P08, P16, P19, P21, P24 (8 phần — trong đó P03, P16, P24 đã được nâng hạng rõ rệt so với bản V1).
- **Phần còn lỗi MAJOR cần sửa:** P01, P04, P05, P06, P09, P10, P11, P12, P13, P14, P15, P17, P18, P20, P22, P23, P25, P26, P27, P29, P30 (21 phần — lưu ý P11, P23 và P29 ở mức MAJOR chủ yếu do đối chiếu đạo cụ chiếc tất L03 và hộp quà L46; nội tại riêng P11 và P29 chỉ còn lỗi chữ MINOR).
- **Tính nhất quán nhân vật & continuity (64/100):** Hạnh, Đức, Na, Thảo, Phong, mẹ Đức và luật sư giữ nhận diện tốt xuyên phim. V2 đã loại bỏ các cú lỗi nghiêm trọng nhất (đứng giữa ngõ, ngồi sau lưng, nhầm người trao quà, khăn đóng tự đội lại). Trọng tâm vòng V3 là khóa các điểm dịch chuyển đồ vật/vị trí còn lại (L06, L07, L09, L13, L18, L23, L30, L31, L32, L35, L46, L53).
- **Chất lượng hình ảnh & khung máy (77/100):** Sạch watermark, đúng tỷ lệ 16:9, giải mã ổn định, 3 thẻ chữ V2 rất hiệu quả. Cần xử lý dứt điểm lỗi bàn tay thừa + tờ tranh lơ lửng (L02), cú bokeh/jump-cut trên mặt Đức (L15), xóa logo `ARRI®` trên tờ ADN P13 (L20) và cắt các cú đệm nhảy hậu cảnh (L24, L38, L39, L42, L47, L51).
- **Chất lượng thoại & âm thanh (82/100):** Bước nhảy vọt lớn nhất của bản V2 — toàn bộ 7/7 lỗi thoại lặp MAJOR đã biến mất, loudness đạt −14.7 LUFS và true peak −1.2 dBTP an toàn. Chỉ cần cắt gọn 5–6 đuôi thoại lặp nhỏ (L19, L21, L28, L29, L37, L41), nén nhẹ đỉnh −8.60 LUFS (L49) và duyệt nhanh bằng tai toàn bản (đặc biệt câu Bin gọi bố P03 và lời mở lễ P25).
- **Chất lượng dựng phim & kể chuyện (78/100):** Mạch phim chặt hơn gần 1 phút so với V1, cao trào lật bài P25–P28 mạch lạc và giàu cảm xúc hơn hẳn. Cần gia cố thêm cú lấy mẫu cốc P10 (L16), cú chuyển sân→phòng thờ P25–P26 (L46), góc toàn chỉ mặt Phong P26–P27 (L48), và gọt 2 vết cắt nhỏ phát sinh ở V2 (L05, L45).

## Danh mục toàn bộ cú máy

Danh mục đầy đủ **408 cú máy** (`S001–S408`) được tách từ điểm cắt thật và ranh giới hòa tan của `Chong_toi_co_hai_nha_FULL_V2.mp4` (24 fps). Dấu **—** ở cột QC nghĩa là chưa ghi nhận lỗi riêng ở cú máy đó.

### Phần 01 · Chiếc tất khủng long

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S001 | `0.000 → 4.000` | `00:00.000 → 00:04.000` | Hạnh ngồi ghế lái với tay nhặt tờ giấy vẽ gấp dưới sàn ghế phụ ô tô | L01 |
| S002 | `4.000 → 9.542` | `00:04.000 → 00:09.542` | Cận hai tay mở bức tranh nét trẻ con vẽ gia đình bốn người và trái tim đỏ trong ô tô | L01 |
| S003 | `9.542 → 15.000` | `00:09.542 → 00:15.000` | Cận chính diện Hạnh nhìn bức tranh trong xe, nói câu mở phim “Nhà mình làm gì có con trai?” | L01 |
| S004 | `15.000 → 21.125` | `00:15.000 → 00:21.125` | Toàn bếp sáng: Na ngồi ăn sáng, Đức mặc sơ mi xanh nhạt cầm cốc báo đi công trình ba ngày | — |
| S005 | `21.125 → 22.625` | `00:21.125 → 00:22.625` | Hạnh cầm tờ tranh đứng cạnh bếp hỏi “Lại 3 ngày hả anh?”; mép phải lộ bàn tay lạ cầm bình cà phê, tờ tranh dính lơ lửng trên áo | L02 |
| S006 | `22.625 → 26.958` | `00:22.625 → 00:26.958` | Đức trả lời “Ừ, chủ đầu tư giục lắm”, nhặt chìa khóa và áo khoác vest xanh đen trên bàn | — |
| S007 | `26.958 → 30.042` | `00:26.958 → 00:30.042` | Cận chiếc tất xanh lam sáng in khủng long xanh lục ló khỏi túi áo khoác Đức | L03 |
| S008 | `30.042 → 33.917` | `00:30.042 → 00:33.917` | Góc đôi Na và Hạnh ngồi bên bàn ăn sáng, Na ngước nhìn hỏi về chiếc tất khủng long | — |
| S009 | `33.917 → 36.917` | `00:33.917 → 00:36.917` | Cận Đức cầm chìa khóa quay sang Na với vẻ lúng túng | — |
| S010 | `36.917 → 39.792` | `00:36.917 → 00:39.792` | Đức rút chiếc tất sẫm màu hơn khỏi áo, giải thích của con anh lái máy xúc | L03 |
| S011 | `39.792 → 40.750` | `00:39.792 → 00:40.750` | Đức cười gượng nhìn sang Hạnh (dịch nhẹ khung máy và hậu cảnh bếp tại 39.792s) | — |
| S012 | `40.750 → 44.750` | `00:40.750 → 00:44.750` | Cận chính diện Hạnh cười nhạt đáp “Thế à? Anh tốt bụng thật” | — |
| S013 | `44.750 → 48.208` | `00:44.750 → 00:48.208` | Toàn bếp: Đức xoa đầu Na, vẫy tay rồi mở cửa bước ra ngoài | — |
| S014 | `48.208 → 51.708` | `00:48.208 → 00:51.708` | Góc ngang Na và Hạnh ngồi đối diện qua bàn ăn, Na hỏi “Mẹ ơi, bố lại nói dối à?” | — |
| S015 | `51.708 → 55.250` | `00:51.708 → 00:55.250` | Cận Hạnh cúi nhìn vật gấp màu trắng nhạt có nét xanh lục trong tay với ánh mắt trầm xuống | L03 |

### Phần 02 · Bảy mươi hai tháng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S016 | `55.250 → 59.208` | `00:55.250 → 00:59.208` | Hòa tan sang cận tay Hạnh cầm bút đỏ khoanh tròn dòng chuyển khoản trên sao kê | L04 |
| S017 | `59.208 → 65.208` | `00:59.208 → 01:05.208` | Trung cảnh Hạnh ngồi làm việc ban đêm dưới đèn bàn chụp xanh, đếm và ghi chú | — |
| S018 | `65.208 → 70.250` | `01:05.208 → 01:10.250` | Góc rộng mặt bàn trải đầy tờ sao kê khoanh đỏ dưới ánh đèn bàn | L04 |
| S019 | `70.250 → 74.250` | `01:10.250 → 01:14.250` | Trung cảnh Hạnh cầm điện thoại áp lên tai gọi anh Toàn kiểm tra công trình | — |
| S020 | `74.250 → 75.333` | `01:14.250 → 01:15.333` | Cận chính diện Hạnh áp điện thoại bên tai trái, sắc mặt lắng nghe | — |
| S021 | `75.333 → 80.333` | `01:15.333 → 01:20.333` | Cận nghiêng gần mặt Hạnh nghe máy, ánh mắt chùng xuống khi biết sự thật | — |
| S022 | `80.333 → 83.333` | `01:20.333 → 01:23.333` | Cận tay Hạnh đặt điện thoại úp xuống chồng sao kê trên bàn gỗ | — |
| S023 | `83.333 → 89.333` | `01:23.333 → 01:29.333` | Trung cảnh Hạnh lật và đánh dấu tiếp chứng từ, nhìn màn hình máy tính (“6 năm, 72 tháng”) | — |
| S024 | `89.333 → 97.167` | `01:29.333 → 01:37.167` | Góc rộng phòng làm việc: Na mặc đồ ngủ bước vào dụi mắt, Hạnh quay lại nhìn con | — |
| S025 | `97.167 → 101.083` | `01:37.167 → 01:41.083` | Cận Na đứng bên bàn hỏi “Mẹ đang kiểm toán bố à?” | — |
| S026 | `101.083 → 104.125` | `01:41.083 → 01:44.125` | Cận Hạnh mỉm cười dịu dàng đáp con rồi đưa tay vuốt má Na | — |
| S027 | `104.125 → 109.333` | `01:44.125 → 01:49.333` | Cận bức tranh gia đình đặt trên bàn làm việc phía sau chồng sao kê khoanh đỏ | — |
| S028 | `109.333 → 111.667` | `01:49.333 → 01:51.667` | Góc gần tờ sao kê khoanh đỏ cùng bàn tay Hạnh đặt cạnh bức tranh | — |

### Phần 03 · Ngõ nhỏ có người gọi bố

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S029 | `111.667 → 114.625` | `01:51.667 → 01:54.625` | Hòa tan sang góc nhìn qua kính lái mưa đêm bám theo đèn hậu xe phía trước | — |
| S030 | `114.625 → 118.167` | `01:54.625 → 01:58.167` | Góc trước trong xe: Hạnh mặc áo măng-tô đen lái xe bám theo giữa đêm mưa | — |
| S031 | `118.167 → 122.125` | `01:58.167 → 02:02.125` | Góc nghiêng Hạnh trong ghế lái nhìn sang phải theo dõi hướng xe Đức | — |
| S032 | `122.125 → 126.667` | `02:02.125 → 02:06.667` | Góc qua vai Hạnh nhìn xe Đức rẽ vào con ngõ nhỏ qua kính chắn gió gạt mưa | — |
| S033 | `126.667 → 132.125` | `02:06.667 → 02:12.125` | Toàn con ngõ đêm mưa: Đức bước xuống ô tô ôm hộp quà đi về phía cổng giàn hoa giấy | — |
| S034 | `132.125 → 136.167` | `02:12.125 → 02:16.167` | Cận tay Đức tháo nhẫn cưới ở ngón áp út cất vào túi ngực áo sơ mi | — |
| S035 | `136.167 → 137.792` | `02:16.167 → 02:17.792` | Hạnh ngồi trong xe nhìn xuyên qua cửa kính ướt mưa (đã thay sạch lớp mặt chồng V1 L05) | — |
| S036 | `137.792 → 143.375` | `02:17.792 → 02:23.375` | Con ngõ: cánh cổng sắt xanh mở ra, bé Bin áo xanh khủng long dang tay chạy ùa về phía Đức | — |
| S037 | `143.375 → 148.792` | `02:23.375 → 02:28.792` | Đức cúi xuống bế bổng Bin lên ôm chặt trước cổng nhà | — |
| S038 | `148.792 → 150.958` | `02:28.792 → 02:30.958` | Cận chính diện Hạnh ngồi sau vô-lăng sững người, tay khẽ giơ lên | — |
| S039 | `150.958 → 155.417` | `02:30.958 → 02:35.417` | Toàn ngõ: Thảo mặc áo thun trắng, chân váy hoa sẫm bước ra khỏi cổng gọi Đức vào ăn cơm | — |
| S040 | `155.417 → 158.458` | `02:35.417 → 02:38.458` | Hạnh vẫn ngồi trong ghế lái nhìn qua kính chắn gió, máy đẩy dần vào nét mặt bàng hoàng (đã thay lỗi V1 L06) | — |
| S041 | `158.458 → 161.292` | `02:38.458 → 02:41.292` | Toàn ngõ: Thảo đứng cạnh cổng dưới giàn hoa giấy xoay người hướng vào trong | L05 |
| S042 | `161.292 → 162.000` | `02:41.292 → 02:42.000` | Cú jump-cut 0.708s trên Thảo cạnh cổng bất ngờ xoay đầu nhìn lại phía ngoài ngõ | L05 |
| S043 | `162.000 → 164.958` | `02:42.000 → 02:44.958` | Cận Hạnh trong xe sau cần gạt mưa, thốt lên “Thảo… bạn thân của tôi” | — |
| S044 | `164.958 → 165.458` | `02:44.958 → 02:45.458` | Cú lóe 0.500s hình Thảo đứng chính diện trước cổng ngay trước khi hòa tan sang P04 | L05 |

### Phần 04 · Cách năm mươi mét

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S045 | `165.458 → 168.917` | `02:45.458 → 02:48.917` | Hòa tan sang điện thoại gắn trên giá đỡ táp-lô ô tô đang đổ chuông gọi đi | L06 |
| S046 | `168.917 → 172.417` | `02:48.917 → 02:52.417` | Hạnh trong xe áp điện thoại lên tai trái giục “Nghe máy đi, Thảo” | L06 |
| S047 | `172.417 → 176.917` | `02:52.417 → 02:56.917` | Thảo đứng trong ngõ cúi mặt bấm nhắn tin điện thoại dưới ánh đèn cổng | — |
| S048 | `176.917 → 180.458` | `02:56.917 → 03:00.458` | Hạnh áp điện thoại với mặt màn hình sáng quay ngược ra ngoài, rồi hạ máy xuống | L06 |
| S049 | `180.458 → 184.458` | `03:00.458 → 03:04.458` | Điện thoại quay lại gắn trên giá táp-lô kèm thẻ tin nhắn V2 “Thảo: Tớ đang công tác trong Nam. Mai gọi lại nhá.” | L06 |
| S050 | `184.458 → 189.375` | `03:04.458 → 03:09.375` | Góc nghiêng Hạnh trong ghế lái nhìn điện thoại rồi bật cười chua chát | — |
| S051 | `189.375 → 192.333` | `03:09.375 → 03:12.333` | Cận sát mặt Hạnh nói “Trong Nam… cách tớ có năm mươi mét” | — |
| S052 | `192.333 → 195.458` | `03:12.333 → 03:15.458` | Góc nghiêng Hạnh trong xe hạ ánh mắt bình tĩnh trở lại | — |
| S053 | `195.458 → 199.417` | `03:15.458 → 03:19.417` | Trung cảnh Hạnh mặc áo khoác đen đứng bên lan can bờ sông đêm ánh đèn thành phố | — |
| S054 | `199.417 → 203.458` | `03:19.417 → 03:23.458` | Góc ngang Hạnh bước dọc lan can sông, tay xoay nhẫn cưới | — |
| S055 | `203.458 → 206.375` | `03:23.458 → 03:26.375` | Cận ngón tay Hạnh nâng chiếc nhẫn cưới trước nền đèn đêm mờ | — |
| S056 | `206.375 → 210.458` | `03:26.375 → 03:30.458` | Cận chính diện Hạnh khẽ đặt tay gần cằm, ánh mắt lạnh tĩnh | — |
| S057 | `210.458 → 215.417` | `03:30.458 → 03:35.417` | Trung cảnh Hạnh cất nhẫn vào túi áo khoác, chỉnh cổ áo giữa gió sông | — |
| S058 | `215.417 → 220.458` | `03:35.417 → 03:40.458` | Cận sát mặt Hạnh nhìn thẳng đầy quyết tâm (“Họ diễn được 6 năm, thì tôi diễn cùng cho hết vở”) | — |
| S059 | `220.458 → 223.625` | `03:40.458 → 03:43.625` | Góc lưng Hạnh đứng lặng nhìn ra sông và cầu sáng đèn | — |
| S060 | `223.625 → 224.958` | `03:43.625 → 03:44.958` | Toàn cảnh đối xứng Hạnh bước đi dọc lối đi bờ sông hướng về phía cầu | — |

### Phần 05 · Bữa tối bồi dưỡng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S061 | `224.958 → 227.917` | `03:44.958 → 03:47.917` | Hòa tan sang cận bàn ăn đầy trứng ốp, bánh mì, nước cam và tách cà phê | — |
| S062 | `227.917 → 229.708` | `03:47.917 → 03:49.708` | Toàn bếp: Đức xách túi bước vào hỏi dịp gì, Hạnh mặc tạp dề tối đứng bên bàn | — |
| S063 | `229.708 → 234.167` | `03:49.708 → 03:54.167` | Qua vai Đức nhìn Hạnh mặc tạp dề mỉm cười đáp “Chồng đi công trình về phải bồi dưỡng chứ” | — |
| S064 | `234.167 → 237.208` | `03:54.167 → 03:57.208` | Toàn bếp: Đức đã ngồi bên trái, Hạnh mặc tạp dề đứng rót cà phê bên bàn đầy đĩa trứng và nước cam | L07 |
| S065 | `237.208 → 242.208` | `03:57.208 → 04:02.208` | Hạnh đã ngồi chống cằm hỏi về công trình, tạp dề và đồ ăn trên bàn biến mất hoàn toàn | L07 |
| S066 | `242.208 → 247.208` | `04:02.208 → 04:07.208` | Qua vai Hạnh nhìn Đức ngồi trả lời lúng túng “Năm tầng… nhà dân thôi” | — |
| S067 | `247.208 → 252.208` | `04:07.208 → 04:12.208` | Cận Hạnh tựa cằm bình thản châm chọc “Nhà dân mà làm sáu năm chưa xong nhỉ” | — |
| S068 | `252.208 → 255.167` | `04:12.208 → 04:15.167` | Cận Đức đưa cốc inox lên uống rồi sặc ho dữ dội | — |
| S069 | `255.167 → 258.667` | `04:15.167 → 04:18.667` | Toàn bàn ăn: Na mặc đồng phục ngồi bên trái ăn sáng, Đức ngồi phải ho sặc | — |
| S070 | `258.667 → 262.833` | `04:18.667 → 04:22.833` | Hạnh đưa khăn giấy qua bàn cho Đức (“Anh uống từ từ thôi, vội gì”) | — |
| S071 | `262.833 → 267.208` | `04:22.833 → 04:27.208` | Đức ngồi bàn tỏ vẻ bất an hỏi “Hôm nay em lạ thế” | — |
| S072 | `267.208 → 271.708` | `04:27.208 → 04:31.708` | Cận Hạnh mỉm cười nhẹ đáp “Em vẫn thế, chỉ có người ta lạ thôi” | — |
| S073 | `271.708 → 277.833` | `04:31.708 → 04:37.833` | Góc bồn rửa bếp: Na đứng nói nhỏ với Hạnh “Mẹ ơi, con biết bố có nhà khác” | — |
| S074 | `277.833 → 281.667` | `04:37.833 → 04:41.667` | Cận Hạnh sững mặt nhìn xuống trong lúc chiếc đĩa trắng đi ngang mép dưới khung hình | — |

### Phần 06 · Bí mật của Na

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S075 | `281.667 → 284.667` | `04:41.667 → 04:44.667` | Hòa tan sang cận tay Na kéo ngăn kéo bàn trắng lấy chiếc máy tính bảng | — |
| S076 | `284.667 → 288.625` | `04:44.667 → 04:48.625` | Góc đôi Na (bím tóc vai trái) ôm máy tính bảng và Hạnh ngồi trên giường phòng ngủ đèn dây | — |
| S077 | `288.625 → 292.625` | `04:48.625 → 04:52.625` | Qua vai Na nhìn Hạnh nhẹ nhàng bảo “Na, nhìn mẹ” | — |
| S078 | `292.625 → 295.000` | `04:52.625 → 04:55.000` | Cận hai tay cầm máy tính bảng hiển thị ảnh bà nội chụp cùng bé Bin bên bánh sinh nhật | L09 |
| S079 | `295.000 → 297.958` | `04:55.000 → 04:57.958` | Cận Hạnh bàng hoàng nhìn bức ảnh trên giường | — |
| S080 | `297.958 → 302.958` | `04:57.958 → 05:02.958` | Cận Na (bím tóc bên phải khung hình) kể bà nội gửi nhầm vào máy con | L08 |
| S081 | `302.958 → 305.917` | `05:02.958 → 05:05.917` | Cận Hạnh kìm xúc động hỏi “Con biết từ bao giờ?” | — |
| S082 | `305.917 → 310.000` | `05:05.917 → 05:10.000` | Cận Na (bím tóc vẫn bên phải khung hình) kể từ sinh nhật em Bin năm ngoái | L08 |
| S083 | `310.000 → 314.458` | `05:10.000 → 05:14.458` | Cận điện thoại tay chạm màn hình khiến ảnh sinh nhật Đức–Bin biến đổi sang ảnh khác có thêm người | L09 |
| S084 | `314.458 → 320.458` | `05:14.458 → 05:20.458` | Cận Na khóc sợ bố mẹ bỏ nhau, bím tóc bất ngờ chuyển sang vai đối diện (trái khung hình) | L08 |
| S085 | `320.458 → 325.000` | `05:20.458 → 05:25.000` | Toàn giường ngủ: Hạnh kéo Na vào lòng ôm chặt vỗ về | — |
| S086 | `325.000 → 330.000` | `05:25.000 → 05:30.000` | Qua vai Na nhìn Hạnh dịu dàng hỏi “Một năm nay con giữ một mình à?” | — |
| S087 | `330.000 → 334.958` | `05:30.000 → 05:34.958` | Cận Na (bím tóc trái khung hình) kể bà bảo nhà mình cần cháu trai | L08 |
| S088 | `334.958 → 339.500` | `05:34.958 → 05:39.500` | Cận Hạnh mỉm cười kiên định hẹn “Chủ nhật này mẹ con mình về ăn cơm với bà” | — |

### Phần 07 · Chiếc vòng vàng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S089 | `339.500 → 344.500` | `05:39.500 → 05:44.500` | Hòa tan sang phòng ăn nhà gỗ cổ truyền: mẹ Đức áo bà ba nâu ngồi ăn cơm cùng Hạnh | — |
| S090 | `344.500 → 350.500` | `05:44.500 → 05:50.500` | Trung cảnh mẹ Đức ngồi bàn ăn nói bóng gió chuyện nối dõi | — |
| S091 | `350.500 → 354.500` | `05:50.500 → 05:54.500` | Qua vai mẹ Đức nhìn Hạnh bình thản gắp cơm ăn | — |
| S092 | `354.500 → 360.583` | `05:54.500 → 06:00.583` | Trung cảnh rộng mẹ Đức cầm đũa gằn giọng hỏi Hạnh “8 năm rồi cô định thế nào?” | — |
| S093 | `360.583 → 365.000` | `06:00.583 → 06:05.000` | Góc đôi Hạnh và Đức ngồi cạnh nhau, Hạnh quay sang nhắc “Anh Đức, mẹ hỏi anh đấy” | — |
| S094 | `365.000 → 369.500` | `06:05.000 → 06:09.500` | Cận Đức cười gượng giảng hòa rồi tắt nụ cười đầy áp lực | — |
| S095 | `369.500 → 372.500` | `06:09.500 → 06:12.500` | Cận hộp nhung đỏ mở nắp đặt trên bàn gỗ đựng chiếc vòng vàng, lòng nắp lộ chữ vàng “ALEXA” | L10 |
| S096 | `372.500 → 374.458` | `06:12.500 → 06:14.458` | Cận Hạnh liếc ánh mắt về phía chiếc hộp vòng vàng | — |
| S097 | `374.458 → 376.917` | `06:14.458 → 06:16.917` | Góc qua mặt Hạnh tiền cảnh mờ lấy nét vào chiếc hộp vòng vàng mở nắp phía sau | — |
| S098 | `376.917 → 381.500` | `06:16.917 → 06:21.500` | Qua vai mẹ Đức nhìn Hạnh mỉm cười nhẹ hỏi “Mẹ mua vòng vàng cho cháu nào thế ạ?” | — |
| S099 | `381.500 → 384.500` | `06:21.500 → 06:24.500` | Trung cảnh mẹ Đức giật mình khựng tay đũa | — |
| S100 | `384.500 → 388.583` | `06:24.500 → 06:28.583` | Qua vai mẹ Đức nhìn Hạnh tiếp lời “Nhà mình làm gì có cháu trai đâu, mẹ nhỉ?” | — |
| S101 | `388.583 → 392.458` | `06:28.583 → 06:32.458` | Cận mẹ Đức biến sắc gắt “Vòng của đứa cháu họ, ăn đi!” | — |
| S102 | `392.458 → 395.000` | `06:32.458 → 06:35.000` | Góc đôi mẹ Đức liếc cảnh cáo sang Đức đang ngồi căng thẳng bên mâm cơm | — |

### Phần 08 · Bạn thân trở về

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S103 | `395.000 → 399.000` | `06:35.000 → 06:39.000` | Hòa tan sang cận tay nhân viên đặt hai tách cà phê men be và hoa lam lên bàn đá quán cà phê | L11 |
| S104 | `399.000 → 405.000` | `06:39.000 → 06:45.000` | Toàn quán cà phê sáng: Thảo áo len xanh nhạt bước vào dang tay ôm Hạnh áo vest xanh đen | — |
| S105 | `405.000 → 410.000` | `06:45.000 → 06:50.000` | Cận hai người ôm nhau: Thảo cười tươi còn Hạnh mở mắt nhìn thẳng lạnh băng | — |
| S106 | `410.000 → 414.958` | `06:50.000 → 06:54.958` | Qua vai Hạnh nhìn Thảo ngồi cười nói mới chuyển ra Bắc, tách trước mặt thành trắng trơn | L11 |
| S107 | `414.958 → 419.917` | `06:54.958 → 06:59.917` | Qua vai Thảo nhìn Hạnh khuấy tách trắng trơn hỏi về chồng Thảo | L11 |
| S108 | `419.917 → 425.000` | `06:59.917 → 07:05.000` | Qua vai Hạnh nhìn Thảo vui vẻ kể chồng làm bên nước ngoài ít khi về | — |
| S109 | `425.000 → 427.958` | `07:05.000 → 07:07.958` | Trung cảnh Hạnh điềm tĩnh đề nghị “Cho tớ xem ảnh con cậu đi” | — |
| S110 | `427.958 → 431.375` | `07:07.958 → 07:11.375` | Cận bàn cà phê: trên bàn thành hai tách xanh đậm, Thảo xoay điện thoại lóa trắng không thấy rõ ảnh Bin | L11, L12 |
| S111 | `431.375 → 435.458` | `07:11.375 → 07:15.458` | Cận Hạnh nhìn xuống rồi mỉm cười nói “Thằng bé giống bố nó lắm nhỉ” | L12 |
| S112 | `435.458 → 440.000` | `07:15.458 → 07:20.000` | Cận Thảo cười đắc ý đáp “Ai cũng bảo thế” | — |
| S113 | `440.000 → 445.000` | `07:20.000 → 07:25.000` | Trung cảnh Hạnh nâng tách xám xanh mời Thảo đưa bé đến sinh nhật Na thứ bảy | L11 |
| S114 | `445.000 → 447.958` | `07:25.000 → 07:27.958` | Cận Thảo đưa tách xanh rêu lên uống, ánh mắt hơi chột dạ | L11 |
| S115 | `447.958 → 450.792` | `07:27.958 → 07:30.792` | Trung cảnh Thảo đặt tách xuống cười đáp “Để tớ xem lịch đã” | — |

### Phần 09 · Sinh nhật Na

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S116 | `450.792 → 455.792` | `07:30.792 → 07:35.792` | Hòa tan sang cận bánh sinh nhật cắm đầy nến cháy sáng trong phòng khách | — |
| S117 | `455.792 → 460.792` | `07:35.792 → 07:40.792` | Toàn phòng khách: Hạnh áo hồng đất chỉnh vương miện và váy trắng cho Na | — |
| S118 | `460.792 → 463.958` | `07:40.792 → 07:43.958` | Cánh cửa chính hé mở lộ chân váy hoa vàng bước vào thềm nhà | — |
| S119 | `463.958 → 465.792` | `07:43.958 → 07:45.792` | Góc rộng hơn trước cửa chính lộ thêm ghế sofa và bóng bay hồng cạnh chân váy hoa vàng | — |
| S120 | `465.792 → 471.292` | `07:45.792 → 07:51.292` | Trung cảnh Thảo mặc váy hoa vàng cùng bé Bin áo khủng long xanh ôm hộp quà bước vào chúc mừng | — |
| S121 | `471.292 → 474.208` | `07:51.292 → 07:54.208` | Đức đứng trong bếp tay cầm đĩa thức ăn quay phắt lại sững sờ | — |
| S122 | `474.208 → 477.792` | `07:54.208 → 07:57.792` | Toàn phòng khách: Bin chạy ùa sang gọi “Bố ơi!” trong khi Đức vẫn cầm đĩa thức ăn ngang bụng | L13 |
| S123 | `477.792 → 480.792` | `07:57.792 → 08:00.792` | Bin chạy đến ôm chầm Đức, hai tay Đức buông trống còn chiếc đĩa thức ăn biến mất | L13 |
| S124 | `480.792 → 486.250` | `08:00.792 → 08:06.250` | Qua vai Hạnh nhìn Thảo cười chữa cháy “Thấy chú nào cũng gọi là bố” | — |
| S125 | `486.250 → 491.750` | `08:06.250 → 08:11.750` | Cận Hạnh mỉm cười lạnh đáp “Thế à? Trẻ con lạ thật” | — |
| S126 | `491.750 → 495.792` | `08:11.750 → 08:15.792` | Cận tay đặt con khủng long đồ chơi màu xanh lục xuống mặt thảm phòng khách | L14 |
| S127 | `495.792 → 504.208` | `08:15.792 → 08:24.208` | Hạnh đứng bên bàn đã cầm sẵn con khủng long xanh trên tay khen đẹp rồi gợi chuyện Đức mua y hệt | L14 |
| S128 | `504.208 → 510.792` | `08:24.208 → 08:30.792` | Cận Hạnh nhìn xoáy dứt câu “Y hệt” | — |
| S129 | `510.792 → 516.250` | `08:30.792 → 08:36.250` | Toàn phòng khách: Thảo và Đức đứng đối mặt căng thẳng hai bên chiếc bánh sinh nhật nến cháy | — |
| S130 | `516.250 → 525.292` | `08:36.250 → 08:45.292` | Cận Na đội vương miện lặng lẽ thổi tắt nến sinh nhật với ánh mắt buồn | — |

### Phần 10 · Chiếc cốc ở bữa tiệc

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S131 | `525.292 → 529.458` | `08:45.292 → 08:49.458` | Hòa tan sang cận tay Đức bấm nhấc điện thoại trên mặt bếp tối đêm | — |
| S132 | `529.458 → 532.583` | `08:49.458 → 08:52.583` | Trung cảnh Đức đứng gọi điện trong bếp tối quát “Sao em dẫn con đến tận đây? Em điên à?” | — |
| S133 | `532.583 → 535.125` | `08:52.583 → 08:55.125` | Cận sát mặt Đức gọi điện vò trán nói “Anh đã bảo rồi, chờ anh thu xếp” (đã xóa câu lặp V1 L18) | L15 |
| S134 | `535.125 → 538.125` | `08:55.125 → 08:58.125` | Cú jump-cut giữ nguyên tư thế ôm trán nhưng đổi hậu cảnh cửa sổ mưa, má ám xanh và xuất hiện chấm bokeh vàng ngang mắt | L15 |
| S135 | `538.125 → 543.583` | `08:58.125 → 09:03.583` | Toàn cầu thang tối: Hạnh mặc đồ ngủ lụa xám ngồi khuất nghe lén khi Đức đứng nói chuyện phía dưới | — |
| S136 | `543.583 → 549.083` | `09:03.583 → 09:09.083` | Cận Đức hạ giọng hẹn “Thôi được, tháng sau anh nói với cô ấy” | — |
| S137 | `549.083 → 553.125` | `09:09.083 → 09:13.125` | Cận Hạnh ngồi lặng trong bóng tối nghe trọn cuộc gọi | — |
| S138 | `553.125 → 557.625` | `09:13.125 → 09:17.625` | Cận hai tay Hạnh đặt chiếc lược đen vào tờ khăn giấy trắng gói lại | L16 |
| S139 | `557.625 → 561.542` | `09:17.625 → 09:21.542` | Trung cảnh Hạnh đứng trong bếp cầm gói giấy nhỏ tự nhủ “Chiều nay cô chải tóc cho con, Bin ạ” | — |
| S140 | `561.542 → 565.083` | `09:21.542 → 09:25.083` | Cận hai túi zip đựng mẫu đặt trên bàn tối (một túi có bàn chải/tăm bông, một túi có sợi tóc, không có nhãn đọc được) | L16 |
| S141 | `565.083 → 568.125` | `09:25.083 → 09:28.125` | Trung cảnh Hạnh xếp hai túi mẫu vào phong bì giấy màu vàng nâu | L16 |
| S142 | `568.125 → 573.083` | `09:28.125 → 09:33.083` | Cận Hạnh nhìn thẳng lạnh tĩnh “Trước khi lật bàn, phải biết mình cầm quân gì” | — |
| S143 | `573.083 → 576.125` | `09:33.083 → 09:36.125` | Toàn bếp tối: Đức cúp máy đặt điện thoại xuống và ôm mặt, Hạnh đứng lặng phía sau cạnh cầu thang | — |
| S144 | `576.125 → 580.125` | `09:36.125 → 09:40.125` | Qua vai Hạnh thấy Đức bật công tắc đèn hành lang rồi quay sang giật mình gọi “Hạnh, em dậy à?” | — |
| S145 | `580.125 → 582.583` | `09:40.125 → 09:42.583` | Cận tay Hạnh bỏ phong bì nâu vào chiếc túi xách đen rồi bấm khóa lại | — |

### Phần 11 · Căn nhà đứng tên ai

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S146 | `582.583 → 587.583` | `09:42.583 → 09:47.583` | Hòa tan sang bàn làm việc văn phòng luật sư: mở cặp hồ sơ có bức tranh Na và túi zip đựng chiếc tất xanh bạc hà | L03 |
| S147 | `587.583 → 592.583` | `09:47.583 → 09:52.583` | Trung cảnh nữ luật sư tóc ngắn điểm bạc lật xem hồ sơ nhận xét Hạnh gom bằng chứng như đi kiểm toán | — |
| S148 | `592.583 → 597.625` | `09:52.583 → 09:57.625` | Trung cảnh Hạnh ngồi đối diện đáp chỉ cần biết mình đang đứng ở đâu | — |
| S149 | `597.625 → 602.208` | `09:57.625 → 10:02.208` | Qua vai Hạnh nhìn luật sư khuyên “Đừng làm ầm, người làm ầm trước là người thua” | — |
| S150 | `602.208 → 606.125` | `10:02.208 → 10:06.125` | Góc đôi ngang Hạnh và luật sư trao đổi về nhà, tài sản và quyền nuôi con | — |
| S151 | `606.125 → 608.583` | `10:06.125 → 10:08.583` | Cận đầu bút đỏ chỉ lên tờ giấy tờ nhà có dấu đỏ nhưng khối chữ quá nhỏ không đọc rõ tên chủ sở hữu | L17 |
| S152 | `608.583 → 612.625` | `10:08.583 → 10:12.625` | Trung cảnh luật sư hỏi “Em đã xem sổ đỏ căn nhà chưa?” | — |
| S153 | `612.625 → 616.583` | `10:12.625 → 10:16.583` | Trung cảnh Hạnh khựng lại lắng nghe | — |
| S154 | `616.583 → 622.542` | `10:16.583 → 10:22.542` | Cận luật sư thông báo căn nhà Hạnh đang ở đứng tên mẹ chồng | — |
| S155 | `622.542 → 627.625` | `10:22.542 → 10:27.625` | Cận Hạnh thoáng sốc, mắt rưng rưng khi nghe tin | — |
| S156 | `627.625 → 632.625` | `10:27.625 → 10:32.625` | Qua vai luật sư nhìn Hạnh khẳng định tiền đặt cọc là tiền bố mình bán đất | — |
| S157 | `632.625 → 637.458` | `10:32.625 → 10:37.458` | Qua vai Hạnh nhìn luật sư hỏi “Có giấy tờ không?” | — |
| S158 | `637.458 → 642.083` | `10:37.458 → 10:42.083` | Cận Hạnh trả lời sắc lạnh “Biên nhận, chuyển khoản… Kiểm toán viên không bao giờ vứt giấy tờ, chị ạ” | — |

### Phần 12 · Lời thú nhận

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S159 | `642.083 → 646.708` | `10:42.083 → 10:46.708` | Hòa tan sang cận khung ảnh cưới đặt cạnh tờ giấy đặt trên bàn phòng khách | — |
| S160 | `646.708 → 652.625` | `10:46.708 → 10:52.625` | Trung cảnh Đức đứng trong phòng khách nói “Anh xin lỗi, anh không muốn giấu em nữa” | L18 |
| S161 | `652.625 → 657.125` | `10:52.625 → 10:57.125` | Trung cảnh Hạnh ngồi đối diện bình tĩnh đáp “Anh nói đi, em nghe” | — |
| S162 | `657.125 → 663.042` | `10:57.125 → 11:03.042` | Cận Đức cúi đầu thú nhận “Anh có một đứa con trai, nó 5 tuổi rồi” | — |
| S163 | `663.042 → 667.125` | `11:03.042 → 11:07.125` | Qua vai Đức nhìn Hạnh giữ sắc mặt điềm tĩnh | — |
| S164 | `667.125 → 672.125` | `11:07.125 → 11:12.125` | Toàn phòng khách: Đức đột ngột ở tư thế ngồi trên sofa hỏi “Em không hỏi mẹ nó là ai à?” kèm đuôi lặp “Nó là ai à?” | L18, L19 |
| S165 | `672.125 → 676.083` | `11:12.125 → 11:16.083` | Qua vai Đức nhìn Hạnh đáp “Em biết rồi, bạn thân của em mà” | — |
| S166 | `676.083 → 677.667` | `11:16.083 → 11:17.667` | Đức bất ngờ quay lại tư thế đứng sững sờ nhìn Hạnh | L18 |
| S167 | `677.667 → 678.875` | `11:17.667 → 11:18.875` | Hạnh ngồi cúi mắt im lặng khép miệng trong 1.208s (đã sửa lỗi thoại lặp V1 L23) | — |
| S168 | `678.875 → 682.917` | `11:18.875 → 11:22.917` | Đức vẫn ở tư thế đứng gằn giọng quát “Ý em là gì? Em đừng có bịa chuyện!” | L18 |
| S169 | `682.917 → 687.375` | `11:22.917 → 11:27.375` | Cận bàn gỗ: Đức đã lập tức ngồi lại trước bàn, tay Hạnh đẩy giấy sang rồi hai bên giữ tờ giấy | L18 |
| S170 | `687.375 → 693.542` | `11:27.375 → 11:33.542` | Qua vai Đức nhìn Hạnh đặt điều kiện “Đợi Na thi học kỳ xong đã, một tháng” | — |
| S171 | `693.542 → 697.417` | `11:33.542 → 11:37.417` | Toàn phòng khách: Đức ngồi cúi đầu chống tay trên đùi đối diện Hạnh qua bàn trà | — |

### Phần 13 · Không phần trăm

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S172 | `697.417 → 700.417` | `11:37.417 → 11:40.417` | Hòa tan sang cận đồng hồ treo tường bệnh viện kim giây chạy | — |
| S173 | `700.417 → 704.833` | `11:40.417 → 11:44.833` | Toàn hành lang phòng khám: Hạnh mặc vest xanh đen ngồi ghế chờ cầm phong bì trắng | — |
| S174 | `704.833 → 709.375` | `11:44.833 → 11:49.375` | Cận Hạnh cúi nhìn phong bì nói “Bảy ngày… đợi bảy ngày rồi đấy” | — |
| S175 | `709.375 → 712.417` | `11:49.375 → 11:52.417` | Cận hai tay Hạnh xé mép phong bì giấy trắng rút tờ kết quả ra | — |
| S176 | `712.417 → 717.000` | `11:52.417 → 11:57.000` | Cận tờ giấy kết quả có logo “ARRI®” cùng bảng số khoanh đỏ “11.55”; từ 712.625s hiện thẻ đồ họa V2 “Kết quả ADN / Đức và Bin / 0%” | L20 |
| S177 | `717.000 → 721.375` | `11:57.000 → 12:01.375` | Cận Hạnh sững sờ đọc kết quả xác suất quan hệ cha con 0% | — |
| S178 | `721.375 → 727.417` | `12:01.375 → 12:07.417` | Cận sát mặt Hạnh thẫn thờ nhẩm “Không phải con anh ấy” | — |
| S179 | `727.417 → 732.375` | `12:07.417 → 12:12.375` | Trung cảnh Hạnh cầm tờ giấy mắt bắt đầu đỏ hoe | — |
| S180 | `732.375 → 737.250` | `12:12.375 → 12:17.250` | Góc rộng hơn Hạnh ép tờ kết quả lên ngực bật khóc cười cay đắng | — |
| S181 | `737.250 → 742.417` | `12:17.250 → 12:22.417` | Cận sát Hạnh rơi nước mắt nói “6 năm chuyển khoản đều đặn… Anh nuôi con người khác 6 năm, Đức ạ” kèm lặp “Đức ạ” | L21 |
| S182 | `742.417 → 748.417` | `12:22.417 → 12:28.417` | Trung cảnh Hạnh bình tĩnh gấp tờ kết quả ADN lại và lau nước mắt | L21 |
| S183 | `748.417 → 753.000` | `12:28.417 → 12:33.000` | Toàn hành lang: Hạnh đứng dậy bước ra phía cửa kính phòng khám | — |
| S184 | `753.000 → 756.917` | `12:33.000 → 12:36.917` | Cận Hạnh đứng nhìn qua cửa kính đặt câu hỏi “Vậy bố nó là ai?” | — |

### Phần 14 · Người đàn ông lúc rạng sáng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S185 | `756.917 → 761.917` | `12:36.917 → 12:41.917` | Hòa tan sang con ngõ sáng sớm có sương: Phong mặc áo polo đen bước ra từ cổng sắt xanh | — |
| S186 | `761.917 → 766.875` | `12:41.917 → 12:46.875` | Thảo mặc áo thun trắng váy hoa bước ra cổng chỉnh cổ áo cho Phong, nhắc “Tối Bin lại hỏi đấy” | — |
| S187 | `766.875 → 770.417` | `12:46.875 → 12:50.417` | Cận Phong nhếch mép cười đáp “Cứ bảo bố Phong bận” | — |
| S188 | `770.417 → 775.375` | `12:50.417 → 12:55.375` | Toàn ngõ: Phong cúi xuống hôn lên trán Thảo bên cạnh chiếc sedan đen đỗ gần đó | — |
| S189 | `775.375 → 780.417` | `12:55.375 → 13:00.417` | Cận qua kính lái ô tô: Hạnh ngồi cầm cốc cà phê giấy trên vô-lăng nhận ra “Anh Phong…” | L22 |
| S190 | `780.417 → 785.417` | `13:00.417 → 13:05.417` | Cú cận thứ hai gần trùng góc qua kính lái Hạnh cầm cốc cà phê nói “Đối tác của chồng tôi” (giật nhẹ tại 780.417s) | L22 |
| S191 | `785.417 → 787.417` | `13:05.417 → 13:07.417` | Hạnh bất ngờ đứng ngoài cổng ngõ bên phải khi Phong đi bộ về phía xe đang chĩa đèn pha | L23 |
| S192 | `787.417 → 790.042` | `13:07.417 → 13:10.042` | Ngay sau cắt, Phong biến mất còn chiếc xe xoay đèn hậu chạy xa cuối ngõ trong khi Hạnh vẫn đứng nguyên tại cổng | L23 |
| S193 | `790.042 → 794.375` | `13:10.042 → 13:14.375` | Quay lại bên trong xe Hạnh: tay cô đặt tờ “DNA TEST REPORT 0%” (mẫu khác P13) xuống ghế phụ cạnh cốc cà phê | L20, L23 |
| S194 | `794.375 → 800.417` | `13:14.375 → 13:20.417` | Cận Hạnh trong xe nói khẽ “Không phần trăm… Giờ thì tôi hiểu rồi” | — |
| S195 | `800.417 → 802.958` | `13:20.417 → 13:22.958` | Góc con ngõ vắng và chiếc xe đỗ bên lề kéo 2.542s (đã rút gọn lỗi kéo dài V1 L28) | — |
| S196 | `802.958 → 808.417` | `13:22.958 → 13:28.417` | Hạnh đứng cạnh cửa xe mở tay cầm cốc cà phê nhìn dọc con ngõ | — |
| S197 | `808.417 → 811.958` | `13:28.417 → 13:31.958` | Cận cánh cổng sắt xanh từ từ khép kín chốt khóa | — |

### Phần 15 · Công ty vật liệu

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S198 | `811.958 → 816.458` | `13:31.958 → 13:36.458` | Hòa tan sang phòng họp công ty: Hạnh ngồi mở laptop, Đức đứng chống bàn nói nhà đầu tư đòi kiểm toán | — |
| S199 | `816.458 → 822.458` | `13:36.458 → 13:42.458` | Cận Đức gãi gáy ngại ngùng giải thích tình hình công ty | — |
| S200 | `822.458 → 825.708` | `13:42.458 → 13:45.708` | Cận chính diện Hạnh hỏi “Anh nhờ vợ cũ kiểm toán à?”, hậu cảnh có đèn bàn và đèn tròn treo | L24, L25 |
| S201 | `825.708 → 826.958` | `13:45.708 → 13:46.958` | Hậu cảnh phía sau Hạnh nhảy tức thì sang vách kính sọc ngang mất đèn bàn trong khi cỡ mặt gần giữ nguyên | L24 |
| S202 | `826.958 → 830.958` | `13:46.958 → 13:50.958` | Cận Đức ngồi xuống nói “Anh chỉ tin mỗi em làm sổ sách” | — |
| S203 | `830.958 → 834.375` | `13:50.958 → 13:54.375` | Cận tay Hạnh dùng bút dạ quang vàng tô các dòng mục trên sổ kế toán | — |
| S204 | `834.375 → 837.917` | `13:54.375 → 13:57.917` | Trung cảnh Hạnh nhận xét “Bên anh Phong lo nhập vật liệu… chắc có lý do” | — |
| S205 | `837.917 → 841.958` | `13:57.917 → 14:01.958` | Qua vai Hạnh nhìn Đức ngồi nghe có phần chột dạ | — |
| S206 | `841.958 → 845.958` | `14:01.958 → 14:05.958` | Cận tay lật hồ sơ “ĐĂNG KÝ DOANH NGHIỆP” có ảnh Thảo nhưng chữ vai trò và tên công ty quá nhỏ khó đọc | L26 |
| S207 | `845.958 → 850.958` | `14:05.958 → 14:10.958` | Cận Hạnh mỉm cười lạnh lùng công bố “Giám đốc công ty vật liệu… là Thảo” | — |
| S208 | `850.958 → 856.958` | `14:10.958 → 14:16.958` | Cận sát mặt Hạnh nhìn thẳng phản ứng của Đức | — |
| S209 | `856.958 → 861.917` | `14:16.958 → 14:21.917` | Cận Đức biến sắc lắp bắp “Em vừa nói gì cơ?” | — |
| S210 | `861.917 → 866.958` | `14:21.917 → 14:26.958` | Toàn phòng họp: Đức đứng bên trái, Phong mặc vest xám mở cửa kính bước vào bên phải | — |
| S211 | `866.958 → 869.917` | `14:26.958 → 14:29.917` | Cận Phong cười xã giao chào “Chị Hạnh cũng ở đây à?” | — |
| S212 | `869.917 → 871.458` | `14:29.917 → 14:31.458` | Cận sát ánh mắt dè chừng của Phong sau khi chào | — |

### Phần 16 · Bàn tính trong bếp

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S213 | `871.458 → 875.458` | `14:31.458 → 14:35.458` | Hòa tan sang cận hai cốc sứ bốc khói và ấm trà đặt trên bàn bếp nhỏ | — |
| S214 | `875.458 → 881.458` | `14:35.458 → 14:41.458` | Qua vai Thảo nhìn Phong ngồi bàn bếp kể “Hôm nay vợ nó ngồi lật sổ sách công ty” | — |
| S215 | `881.458 → 886.458` | `14:41.458 → 14:46.458` | Cận Thảo lo lắng hỏi “Nó biết gì rồi? Anh nói đi!” | — |
| S216 | `886.458 → 890.917` | `14:46.458 → 14:50.917` | Cận Phong nhún vai khinh khỉnh “Biết thì sao? Đức tin anh hơn tin nó” | — |
| S217 | `890.917 → 893.375` | `14:50.917 → 14:53.375` | Góc đôi bàn bếp: Thảo hỏi “Bao giờ anh ấy mới ký?” (đã cắt ngắn để bỏ lỗi lặp thoại V1 L32) | — |
| S218 | `893.375 → 899.417` | `14:53.375 → 14:59.417` | Cận Phong nói gọn một lượt “Ly hôn xong, cưới em, 30% cổ phần sang tên em” | — |
| S219 | `899.417 → 903.375` | `14:59.417 → 15:03.375` | Cận Thảo khẽ chùng mắt nói “Anh Đức thương Bin thật đấy anh ạ” | — |
| S220 | `903.375 → 907.500` | `15:03.375 → 15:07.500` | Cận Phong cười khẩy cầm chìa khóa đáp “Thì thương, 6 năm nay ai nuôi con anh?” | — |
| S221 | `907.500 → 910.375` | `15:07.500 → 15:10.375` | Cận Thảo cúi mặt trầm ngâm bên bàn bếp | — |
| S222 | `910.375 → 914.417` | `15:10.375 → 15:14.417` | Cận cốc sứ có thìa đặt trên bàn trước nền tủ lạnh dán bức tranh vẽ gia đình | L27 |
| S223 | `914.417 → 919.375` | `15:14.417 → 15:19.375` | Phong đứng dậy khoác áo đen bàn chuyện bán công ty rút tiền đi nước ngoài; trên bàn đổi thành hai ly thủy tinh hổ phách | L27 |
| S224 | `919.375 → 924.417` | `15:19.375 → 15:24.417` | Toàn bếp: Phong bước ra cửa nhắc “Ký xong thì mình đi, cả ba người”, tranh tủ lạnh và ly trên bàn lệch so với đầu cảnh | L27 |
| S225 | `924.417 → 928.917` | `15:24.417 → 15:28.917` | Cận Thảo ngồi lại một mình nhìn theo với ánh mắt suy tư | — |

### Phần 17 · Cháu đích tôn

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S226 | `928.917 → 933.375` | `15:28.917 → 15:33.375` | Hòa tan sang cận tay mẹ Đức đeo vòng ngọc đập mạnh chén trà xuống bàn gỗ làm văng nước | — |
| S227 | `933.375 → 939.500` | `15:33.375 → 15:39.500` | Mẹ Đức ngồi trên sofa quát “Cô ký đi, nhà này đứng tên tôi” kèm đuôi lặp biến dạng “Nhà nằm tôi” | L28 |
| S228 | `939.500 → 942.708` | `15:39.500 → 15:42.708` | Qua vai mẹ Đức nhìn Hạnh điềm đạm đáp “Con biết rồi thưa mẹ” (đã xóa sạch cú lỗi CRITICAL V1 L35 ngay sau đây) | — |
| S229 | `942.708 → 948.708` | `15:42.708 → 15:48.708` | Mẹ Đức ngồi sofa chì chiết “Tám năm không đẻ được thằng cu nào, cô còn đòi gì?” | — |
| S230 | `948.708 → 952.708` | `15:48.708 → 15:52.708` | Cận Hạnh giữ ánh mắt bình thản lắng nghe | — |
| S231 | `952.708 → 957.708` | `15:52.708 → 15:57.708` | Trung cảnh Hạnh hỏi chậm rãi “Mẹ thương cháu đích tôn lắm phải không ạ?” | — |
| S232 | `957.708 → 962.667` | `15:57.708 → 16:02.667` | Mẹ Đức đang ở tư thế đứng khẳng định “Nó là máu mủ nhà này!” | L30 |
| S233 | `962.667 → 968.708` | `16:02.667 → 16:08.708` | Qua vai mẹ Đức nhìn Hạnh hỏi “Thế mẹ đã bế cháu đi xét nghiệm bao giờ chưa?”, sau đó mấp máy thêm đuôi lỗi “Sao nghiệm?” | L29 |
| S234 | `968.708 → 972.708` | `16:08.708 → 16:12.708` | Mẹ Đức vẫn ở tư thế đứng trợn mắt sửng sốt | L30 |
| S235 | `972.708 → 978.208` | `16:12.708 → 16:18.208` | Toàn phòng khách: mẹ Đức lại đang ngồi sofa rồi mới bật đứng dậy quát “Cô dám bảo cháu tôi là con hoang à?” | L30 |
| S236 | `978.208 → 983.333` | `16:18.208 → 16:23.333` | Cận Hạnh điềm tĩnh đáp “Con chưa nói, mẹ vừa nói đấy ạ” | — |
| S237 | `983.333 → 987.167` | `16:23.333 → 16:27.167` | Toàn phòng khách: mẹ Đức lại ngồi trên sofa xách túi đứng dậy bỏ ra cửa; phía sau Na mặc đồ ngủ hé nhìn từ cầu thang | L30 |

### Phần 18 · Đêm mưa

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S238 | `987.167 → 990.208` | `16:27.167 → 16:30.208` | Hòa tan sang cận đôi ủng mưa vàng trẻ con chạy giẫm nước trên mặt đường đêm mưa | — |
| S239 | `990.208 → 994.208` | `16:30.208 → 16:34.208` | Trung cảnh Hạnh mặc áo khoác đen chạy dưới mưa đêm gọi “Na ơi!” | — |
| S240 | `994.208 → 996.458` | `16:34.208 → 16:36.458` | Đức cầm đèn pin điện thoại gặp Hạnh hỏi “Con đi đâu được giờ này?” (đã sửa lỗi thoại chồng V1 L37) | — |
| S241 | `996.458 → 1000.500` | `16:36.458 → 16:40.500` | Góc đôi dưới mưa: Hạnh nhìn thẳng Đức đáp “Con nghe hết rồi, chuyện nhà anh” | — |
| S242 | `1000.500 → 1004.458` | `16:40.500 → 16:44.458` | Cận Đức lặng người bàng hoàng dưới làn mưa | — |
| S243 | `1004.458 → 1010.083` | `16:44.458 → 16:50.083` | Toàn phố đêm mưa: Đức và Hạnh chạy cùng nhau hướng về nhà chờ xe buýt | — |
| S244 | `1010.083 → 1015.500` | `16:50.083 → 16:55.500` | Na mặc áo mưa vàng đội mũ ngồi co ro tại nhà chờ, ôm chặt thú bông xanh nhạt trước ngực | L31 |
| S245 | `1015.500 → 1020.958` | `16:55.500 → 17:00.958` | Hạnh chạy tới giữ vai và ôm Na vào lòng (“Mẹ đây”), thú bông trên tay Na biến mất hoàn toàn | L31 |
| S246 | `1020.958 → 1026.458` | `17:00.958 → 17:06.458` | Cận Na áo mưa vàng đội mũ nói “Con muốn đi tìm em Bin” | L32 |
| S247 | `1026.458 → 1030.500` | `17:06.458 → 17:10.500` | Cận Đức đứng dưới mưa ánh mắt đầy tội lỗi | — |
| S248 | `1030.500 → 1036.500` | `17:10.500 → 17:16.500` | Trung cảnh Na nói “Bố có hai nhà, sao con chỉ có một bố…”, mũ áo mưa đã hạ xuống vai | L32 |
| S249 | `1036.500 → 1041.125` | `17:16.500 → 17:21.125` | Cận sát Na khóc mếu tiếp câu “…mà cũng không giữ được”, mũ áo mưa lại tự trùm kín đầu | L32 |
| S250 | `1041.125 → 1045.000` | `17:21.125 → 17:25.000` | Trung cảnh Đức cúi gằm mặt đứng lặng giữa đêm mưa | — |

### Phần 19 · Sáu năm trước

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S251 | `1045.000 → 1049.583` | `17:25.000 → 17:29.583` | Hòa tan sang phòng khách tối: Đức ngồi bệt dưới sàn tựa sofa, Hạnh mặc đồ ngủ xám đi cầu thang xuống | — |
| S252 | `1049.583 → 1053.958` | `17:29.583 → 17:33.958` | Góc đôi: Hạnh ngồi xuống sofa phía trên trong khi Đức vẫn ngồi dưới sàn bên trái | L33 |
| S253 | `1053.958 → 1057.500` | `17:33.958 → 17:37.500` | Cận Đức kể lại “6 năm trước, liên hoan công trình, anh say…” | — |
| S254 | `1057.500 → 1060.000` | `17:37.500 → 17:40.000` | Góc đôi giữ Đức ngồi sàn và Hạnh ngồi sofa nghe “Ba tháng sau Thảo bảo có thai” | L33 |
| S255 | `1060.000 → 1065.500` | `17:40.000 → 17:45.500` | Cận Đức phân trần “Anh không dám bỏ nên anh chọn giấu em” | — |
| S256 | `1065.500 → 1069.458` | `17:45.500 → 17:49.458` | Cận Hạnh ngồi lặng nghe với ánh mắt lạnh nhạt | — |
| S257 | `1069.458 → 1075.000` | `17:49.458 → 17:55.000` | Cận Đức thú nhận “Anh tưởng nuôi nó là trách nhiệm của đàn ông” | — |
| S258 | `1075.000 → 1079.500` | `17:55.000 → 17:59.500` | Cận Hạnh cười chua xót hỏi lại “Trách nhiệm với ai hả anh?” | — |
| S259 | `1079.500 → 1083.958` | `17:59.500 → 18:03.958` | Góc đôi: Đức đã ngồi ngang trên sofa nắm tay Hạnh cầu xin “Em tha thứ cho anh được không?” | L33 |
| S260 | `1083.958 → 1090.000` | `18:03.958 → 18:10.000` | Cận Hạnh hỏi thẳng “Anh muốn em tha thứ hay muốn em ký?” | — |
| S261 | `1090.000 → 1092.375` | `18:10.000 → 18:12.375` | Cận bàn trà: điện thoại rung sáng, tay Đức vội với tới cầm lên | — |
| S262 | `1092.375 → 1096.792` | `18:12.375 → 18:16.792` | Trung cảnh Đức nghe máy hốt hoảng hỏi “Sốt bao nhiêu độ? Anh qua ngay!” | — |
| S263 | `1096.792 → 1099.917` | `18:16.792 → 18:19.917` | Cận sát Đức hạ điện thoại xuống, vẻ mặt giằng xé trước khi chạy đi | — |
| S264 | `1099.917 → 1103.917` | `18:19.917 → 18:23.917` | Cận Hạnh nhìn theo nói khẽ “Đi đi… lần cuối” | — |

### Phần 20 · Ba giờ sáng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S265 | `1103.917 → 1106.875` | `18:23.917 → 18:26.875` | Hòa tan sang cửa kính hành lang bệnh viện và đèn tuýp đổi màu xanh rêu sang xanh lam tại 1105.333s kèm chớp sáng | L34 |
| S266 | `1106.875 → 1110.917` | `18:26.875 → 18:30.917` | Toàn hành lang bệnh viện: Đức chạy vội đến chỗ Thảo đang ngồi trên hàng ghế chờ màu xanh | — |
| S267 | `1110.917 → 1114.875` | `18:30.917 → 18:34.875` | Góc đôi: Thảo đứng dậy báo “Bin sốt cao quá, bác sĩ đang truyền nước” | — |
| S268 | `1114.875 → 1118.917` | `18:34.875 → 18:38.917` | Cận Đức lo lắng hỏi “Con có sao không? Anh vào được không?” | — |
| S269 | `1118.917 → 1121.917` | `18:38.917 → 18:41.917` | Cận đôi giày da đen nam giới bước gấp dọc sàn hành lang bệnh viện | — |
| S270 | `1121.917 → 1126.333` | `18:41.917 → 18:46.333` | Phong mặc áo polo đen đi dọc hành lang hai tay ôm con thú bông màu nhạt gọi “Con sao rồi em?” | L35 |
| S271 | `1126.333 → 1131.083` | `18:46.333 → 18:51.083` | Phong bước đến chạm nhẹ lên má Thảo an ủi, hai tay trống trơn không còn thú bông | L35 |
| S272 | `1131.083 → 1133.917` | `18:51.083 → 18:53.917` | Cận Đức đứng sững nhìn cảnh Phong chạm má Thảo | — |
| S273 | `1133.917 → 1137.917` | `18:53.917 → 18:57.917` | Trung cảnh Phong quay sang chào Đức, hai tay buông trống cầm chìa khóa | — |
| S274 | `1137.917 → 1143.375` | `18:57.917 → 19:03.375` | Trung cảnh Phong cười tự nhiên giải thích “Em qua thăm cháu, Thảo gọi em” | — |
| S275 | `1143.375 → 1148.917` | `19:03.375 → 19:08.917` | Cận Đức chất vấn “Thảo gọi chú lúc 3 giờ sáng à?”, trên tay Đức bất ngờ đang ôm con thú bông xanh nhạt | L35 |
| S276 | `1148.917 → 1152.875` | `19:08.917 → 19:12.875` | Cận Thảo bối rối nhìn lảng tránh | — |
| S277 | `1152.875 → 1158.417` | `19:12.875 → 19:18.417` | Cận Đức nheo mắt nghi ngờ hỏi “Sao chú biết thằng bé nằm phòng nào?” | — |
| S278 | `1158.417 → 1163.417` | `19:18.417 → 19:23.417` | Góc đôi Phong và Đức đứng đối mặt căng thẳng giữa hành lang bệnh viện | — |

### Phần 21 · Ba mươi phần trăm

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S279 | `1163.417 → 1167.958` | `19:23.417 → 19:27.958` | Hòa tan sang công trường lúc chạng vạng: Đức đứng nhìn ra đường chân trời thành phố | — |
| S280 | `1167.958 → 1172.375` | `19:27.958 → 19:32.375` | Phong mặc vest xám kẹp bìa hồ sơ đen bước tới đứng cạnh Đức | — |
| S281 | `1172.375 → 1178.417` | `19:32.375 → 19:38.417` | Góc đôi trên công trường: Đức nói “Đêm qua anh nghĩ nhiều quá”, Phong đáp “Em là bố đỡ đầu của Bin mà” | — |
| S282 | `1178.417 → 1183.417` | `19:38.417 → 19:43.417` | Cận Đức gặng hỏi “Bố đỡ đầu mà Thảo gọi trước cả anh?” | — |
| S283 | `1183.417 → 1189.375` | `19:43.417 → 19:49.375` | Cận Phong châm ngòi “Vì chị Hạnh đang gây chuyện, chị ấy muốn lấy hết của anh” | — |
| S284 | `1189.375 → 1193.417` | `19:49.375 → 19:53.417` | Cận Đức dao động suy nghĩ giữa công trường chạng vạng | — |
| S285 | `1193.417 → 1197.375` | `19:53.417 → 19:57.375` | Cận tay Phong mở bìa hồ sơ đen đặt trên nắp ca-pô ô tô và chỉ bút vào bản hợp đồng | L36 |
| S286 | `1197.375 → 1203.417` | `19:57.375 → 20:03.417` | Qua vai Đức nhìn Phong thuyết phục “30% sang tên Thảo, để Bin có tương lai” | L37 |
| S287 | `1203.417 → 1208.417` | `20:03.417 → 20:08.417` | Cận Đức lẩm bẩm nhắc lại “Để Bin có tương lai” rồi gật đầu | L37 |
| S288 | `1208.417 → 1212.375` | `20:08.417 → 20:12.375` | Cận tay Đức cầm bút ký lên tờ giấy kẹp trên bìa nâu đặt tại bệ bê tông (khác bìa đen trên nắp xe) | L36 |
| S289 | `1212.375 → 1215.333` | `20:12.375 → 20:15.333` | Toàn công trường: Phong vỗ vai Đức rồi Đức quay lưng bước đi | — |
| S290 | `1215.333 → 1219.375` | `20:15.333 → 20:19.375` | Trung cảnh Phong móc điện thoại gọi báo “Ký rồi, tuần sau mình đi” | — |
| S291 | `1219.375 → 1220.958` | `20:19.375 → 20:20.958` | Cận sát Phong hạ điện thoại xuống cười đắc ý trước nền hoàng hôn giàn giáo | L38 |
| S292 | `1220.958 → 1222.917` | `20:20.958 → 20:22.917` | Trên cận Phong giữ nguyên cỡ mặt, hậu cảnh nhảy tức thì tại 1220.958s sang nhà container sáng đèn và trụ bê tông | L38 |

### Phần 22 · Thiệp mời

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S293 | `1222.917 → 1227.917` | `20:22.917 → 20:27.917` | Hòa tan sang cận tay luật sư trải hai bản sao hợp đồng trên bàn gỗ văn phòng | — |
| S294 | `1227.917 → 1233.000` | `20:27.917 → 20:33.000` | Trung cảnh luật sư cầm giấy ngạc nhiên “Hôm qua ký, hôm nay em đã có bản sao” | — |
| S295 | `1233.000 → 1235.583` | `20:33.000 → 20:35.583` | Cận Hạnh giải thích “Kế toán công ty là học trò cũ của em” trước hậu cảnh sáng mờ | L39 |
| S296 | `1235.583 → 1237.917` | `20:35.583 → 20:37.917` | Tại 1235.583s hậu cảnh sau lưng Hạnh nhảy đột ngột sang kệ gỗ xếp đầy hồ sơ văn phòng | L39 |
| S297 | `1237.917 → 1243.917` | `20:37.917 → 20:43.917` | Trung cảnh luật sư tổng kết “Rút ruột công ty qua công ty ma, lừa ký chuyển nhượng” | — |
| S298 | `1243.917 → 1248.375` | `20:43.917 → 20:48.375` | Góc đôi Hạnh và luật sư bên bàn làm việc bàn về tiền bố đặt cọc căn nhà | — |
| S299 | `1248.375 → 1251.917` | `20:48.375 → 20:51.917` | Cận luật sư khẳng định “Đủ để đòi lại nhà, đủ để hủy hợp đồng” | — |
| S300 | `1251.917 → 1252.917` | `20:51.917 → 20:52.917` | Góc đôi phản ứng ngắn 1.000s giữa Hạnh và luật sư | — |
| S301 | `1252.917 → 1257.917` | `20:52.917 → 20:57.917` | Trung cảnh Hạnh nhìn xuống điện thoại sáng màn hình báo “Mẹ chồng em gửi thiệp mời” | — |
| S302 | `1257.917 → 1261.833` | `20:57.917 → 21:01.833` | Cận điện thoại hiện thiệp mời đỏ họa tiết vàng giống thiệp Tết, chữ nhỏ khó đọc | L40 |
| S303 | `1261.833 → 1267.917` | `21:01.833 → 21:07.917` | Trung cảnh Hạnh mỉm cười đọc “Lễ nhận cháu đích tôn, Chủ nhật tuần này” | — |
| S304 | `1267.917 → 1272.917` | `21:07.917 → 21:12.917` | Cận luật sư hỏi “Em định làm gì?” | — |
| S305 | `1272.917 → 1277.750` | `21:12.917 → 21:17.750` | Trung cảnh Hạnh gom giấy tờ tuyên bố “Họ muốn làm lễ, tôi sẽ đến dự” | — |
| S306 | `1277.750 → 1282.417` | `21:17.750 → 21:22.417` | Toàn văn phòng: Hạnh đứng dậy cài cúc vest dặn luật sư chuẩn bị giấy tờ và mời bên điều tra kinh tế | — |

### Phần 23 · Món quà cho bà nội

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S307 | `1282.417 → 1286.417` | `21:22.417 → 21:26.417` | Hòa tan sang cận tay mẹ Đức đeo vòng ngọc ném thiệp mời đỏ hoa văn vàng xuống bàn trà | — |
| S308 | `1286.417 → 1292.417` | `21:26.417 → 21:32.417` | Mẹ Đức đứng nhắc “Chủ nhật này làm lễ nhận cháu, để cô biết mà tránh mặt” kèm đuôi lặp “mà tránh mặt” | L41 |
| S309 | `1292.417 → 1294.083` | `21:32.417 → 21:34.083` | Hạnh cầm thiệp lên xem trước nền tường và đèn cây sáng phía sau | L42 |
| S310 | `1294.083 → 1297.417` | `21:34.083 → 21:37.417` | Tại 1294.083s hậu cảnh phòng khách sau lưng Hạnh nhảy sang cửa và tranh treo khi cô khen “Lễ to quá mẹ nhỉ” | L42 |
| S311 | `1297.417 → 1303.375` | `21:37.417 → 21:43.375` | Mẹ Đức đắc ý nói “Con Thảo nó đẻ cho nhà này thằng cháu đích tôn” | — |
| S312 | `1303.375 → 1308.333` | `21:43.375 → 21:48.333` | Qua vai mẹ Đức nhìn Hạnh mỉm cười ẩn ý “Vâng, mẹ nói đúng, nó đẻ cho nhà mình” | — |
| S313 | `1308.333 → 1312.417` | `21:48.333 → 21:52.417` | Cận mẹ Đức nheo mắt hơi chột dạ trước thái độ điềm tĩnh của Hạnh | — |
| S314 | `1312.417 → 1317.375` | `21:52.417 → 21:57.375` | Mẹ Đức gắt “Cô ký đơn trước hôm ấy đi đỡ mất mặt” rồi quay lưng bỏ đi | L25 |
| S315 | `1317.375 → 1322.417` | `21:57.375 → 22:02.417` | Toàn phòng khách: Na bước ra hỏi mẹ có đi không, Hạnh quỳ xuống ngang tầm con | — |
| S316 | `1322.417 → 1327.417` | `22:02.417 → 22:07.417` | Cận Hạnh vuốt má Na dịu dàng nói “Có chứ, mẹ con mình cùng đi” | — |
| S317 | `1327.417 → 1331.917` | `22:07.417 → 22:11.917` | Cận tay Hạnh đặt phong bì trắng vào hộp quà đỏ trơn nắp rời rồi thắt nơ ruy-băng đỏ | L46 |
| S318 | `1331.917 → 1336.417` | `22:11.917 → 22:16.417` | Cận Na tò mò hỏi “Quà gì thế hả mẹ?” | — |
| S319 | `1336.417 → 1341.917` | `22:16.417 → 22:21.917` | Cận Hạnh thắt xong nơ đáp “Quà cho bà nội… món quà bà nợ mẹ con mình” | — |

### Phần 24 · Ván bài ở quán cà phê

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S320 | `1341.917 → 1345.917` | `22:21.917 → 22:25.917` | Hòa tan sang cận tay khuấy ly cà phê sữa đá lớn trên bàn đá quán cà phê | L43 |
| S321 | `1345.917 → 1351.917` | `22:25.917 → 22:31.917` | Trung cảnh Thảo mặc váy hoa vàng cười đắc thắng “Cậu thua rồi Hạnh ạ, Chủ nhật này tớ thành con dâu” | — |
| S322 | `1351.917 → 1356.917` | `22:31.917 → 22:36.917` | Toàn quán: Hạnh mặc vest bước vào ngồi đối diện Thảo, ly cà phê sữa đá đặt giữa bàn | L43 |
| S323 | `1356.917 → 1362.375` | `22:36.917 → 22:42.375` | Qua vai Hạnh nhìn Thảo châm chọc “Tám năm cậu không cho anh ấy được đứa con trai” | — |
| S324 | `1362.375 → 1366.417` | `22:42.375 → 22:46.417` | Qua vai Thảo nhìn Hạnh hỏi nhẹ “Cậu hẹn tớ ra chỉ để nói thế?” | — |
| S325 | `1366.417 → 1371.917` | `22:46.417 → 22:51.917` | Qua vai Hạnh nhìn Thảo thúc ép “Ký đi, ra đi tử tế, tớ không làm khó” | — |
| S326 | `1371.917 → 1374.875` | `22:51.917 → 22:54.875` | Cận tay Hạnh đặt tờ giấy trắng trên mặt bàn đá trống trơn, ly cà phê sữa đá biến mất | L43 |
| S327 | `1374.875 → 1378.875` | `22:54.875 → 22:58.875` | Cận Hạnh hỏi trọn một lượt “Tớ chỉ hỏi cậu một câu thôi: Bin có biết bố nó là ai không?” (đã xóa câu lặp V1 L50) | — |
| S328 | `1378.875 → 1381.333` | `22:58.875 → 23:01.333` | Cận Thảo tái mặt đứng hình hoàn toàn im lặng trước câu hỏi | — |
| S329 | `1381.333 → 1386.792` | `23:01.333 → 23:06.792` | Qua vai Hạnh nhìn Thảo lắp bắp “Cậu biết gì?” khi Hạnh đứng dậy | — |
| S330 | `1386.792 → 1392.333` | `23:06.792 → 23:12.333` | Trung cảnh Hạnh đứng nhìn xuống Thảo đáp gọn “Đủ” rồi quay lưng đi | — |
| S331 | `1392.333 → 1395.833` | `23:12.333 → 23:15.833` | Toàn quán: Thảo ngồi chết lặng một mình trong lúc Hạnh bước ra ngoài cửa kính | — |

### Phần 25 · Lễ nhận cháu

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S332 | `1395.833 → 1403.250` | `23:15.833 → 23:23.250` | Hòa tan sang sân lễ nhận cháu đèn lồng đỏ và mai vàng: mẹ Đức áo nhung tím dắt bé Bin mặc áo dài khăn đóng xanh bước vào | — |
| S333 | `1403.250 → 1408.917` | `23:23.250 → 23:28.917` | Mẹ Đức đứng cạnh Bin phát biểu mở lễ trước họ hàng (lời nhận dạng ASR kém ổn định) | — |
| S334 | `1408.917 → 1410.833` | `23:28.917 → 23:30.833` | Cú đẩy khung nhẹ giữ mẹ Đức và bé Bin đứng giữa sân tiệc | — |
| S335 | `1410.833 → 1416.833` | `23:30.833 → 23:36.833` | Góc đôi Thảo mặc áo dài đỏ thêu vàng và Đức mặc vest đen đứng cạnh nhau | — |
| S336 | `1416.833 → 1421.167` | `23:36.833 → 23:41.167` | Trung cảnh Phong mặc vest xám nâng ly rượu chúc mừng đầy tự mãn | — |
| S337 | `1421.167 → 1424.583` | `23:41.167 → 23:44.583` | Cận bát nước cúng trên bàn gỗ rải cánh hoa mai vàng trước sân tiệc | L44 |
| S338 | `1424.583 → 1425.833` | `23:44.583 → 23:45.833` | Hòa tan tại 1424.583s sang góc khác của cùng bát cúng nhưng kiến trúc sân và bàn khách phía sau thay đổi hoàn toàn | L44 |
| S339 | `1425.833 → 1430.833` | `23:45.833 → 23:50.833` | Toàn cổng gỗ: Hạnh mặc áo dài đen đeo chuỗi ngọc trai dắt tay Na mặc áo dài hồng nhạt bước vào sân lễ | — |
| S340 | `1430.833 → 1435.792` | `23:50.833 → 23:55.792` | Cận mẹ Đức cau mày hỏi gắt “Cô đến đây làm gì?” | — |
| S341 | `1435.792 → 1440.833` | `23:55.792 → 24:00.833` | Cận Hạnh cúi đầu lễ phép đáp “Nhà có hỷ, con dâu phải về chứ mẹ” | — |
| S342 | `1440.833 → 1444.833` | `24:00.833 → 24:04.833` | Cận Thảo sắc mặt lo sợ nhìn Hạnh | — |
| S343 | `1444.833 → 1450.333` | `24:04.833 → 24:10.333` | Cận Đức đứng căng thẳng gọi khẽ “Hạnh…” | — |
| S344 | `1450.333 → 1452.083` | `24:10.333 → 24:12.083` | Cận đôi Hạnh áo đen đưa hộp quà đỏ hoa văn vàng về phía mẹ Đức áo tím nói “Quà của con dâu cũ ạ” (đã sửa lỗi CRITICAL V1 L51) | L45, L46 |
| S345 | `1452.083 → 1460.542` | `24:12.083 → 24:20.542` | Góc trung Hạnh và mẹ Đức ngoài sân: tay Hạnh hạ xuống eo lặp lại động tác trao hộp quà rồi giục “Mẹ mở ngay đi” | L45, L46 |
| S346 | `1460.542 → 1466.583` | `24:20.542 → 24:26.583` | Trung cảnh mẹ Đức đứng giữa sân tiệc đông khách bắt đầu nhấc mở nắp hộp quà đỏ hoa văn vàng | L46 |

### Phần 26 · Sự thật trước bàn thờ

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S347 | `1466.583 → 1471.542` | `24:26.583 → 24:31.542` | Cắt cứng tại 1466.583s sang trong nhà thờ tối nến: mẹ Đức đã cầm sẵn tờ ADN có dấu tròn cùng thẻ đồ họa V2 “Kết quả ADN / Đức và Bin / 0%” | L20, L46 |
| S348 | `1471.542 → 1477.625` | `24:31.542 → 24:37.625` | Cận sát mặt mẹ Đức rơi nước mắt thốt lên “Xác suất quan hệ cha con… 0%” | — |
| S349 | `1477.625 → 1482.292` | `24:37.625 → 24:42.292` | Cận Đức đứng trước bàn thờ chết lặng tái mặt | — |
| S350 | `1482.292 → 1486.583` | `24:42.292 → 24:46.583` | Trung cảnh Thảo mặc áo dài đỏ hốt hoảng kêu “Giả! Cô ta làm giả! Mẹ đừng tin!” | — |
| S351 | `1486.583 → 1490.125` | `24:46.583 → 24:50.125` | Cận Hạnh trước bàn thờ điềm tĩnh đáp “Mẹ cứ đi xét nghiệm lại, lần này mẹ tự bế cháu đi” | L47 |
| S352 | `1490.125 → 1492.625` | `24:50.125 → 24:52.625` | Tại 1490.125s hậu cảnh bàn thờ đỏ và chân nến sau lưng Hạnh dịch vị trí tức thì trong lúc mặt cô gần đứng yên | L47 |
| S353 | `1492.625 → 1498.083` | `24:52.625 → 24:58.083` | Góc đôi Đức quay sang chất vấn Thảo “Thảo, nhìn anh, nói thật đi!” | — |
| S354 | `1498.083 → 1502.125` | `24:58.083 → 25:02.125` | Cận Thảo hoảng loạn đảo mắt lảng tránh | — |
| S355 | `1502.125 → 1507.625` | `25:02.125 → 25:07.625` | Cận Đức đau đớn hỏi “Nếu không phải con anh… thì con ai?” | — |
| S356 | `1507.625 → 1513.583` | `25:07.625 → 25:13.583` | Trung cảnh Hạnh trước bàn thờ công bố “Bố thật của thằng bé đang đứng ngay đây” (đỉnh loudness −8.60 LUFS tại 1513.700s) | L48, L49 |
| S357 | `1513.583 → 1518.625` | `25:13.583 → 25:18.625` | Cận Phong đang nâng ly uống rượu trong gian thờ bỗng khựng sặc biến sắc | L48, L49 |
| S358 | `1518.625 → 1522.125` | `25:18.625 → 25:22.125` | Trung cảnh mẹ Đức choáng váng bám tay vào ghế gỗ trước bàn thờ | — |

### Phần 27 · Lật bài

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S359 | `1522.125 → 1526.708` | `25:22.125 → 25:26.708` | Hòa tan sang ngoài sân tiệc nắng sáng: Phong bước tới chối cãi “Chị Hạnh đùa hơi quá rồi đấy” | L48 |
| S360 | `1526.708 → 1531.042` | `25:26.708 → 25:31.042` | Toàn sân: nữ luật sư và trợ lý nam bước vào qua cổng gỗ cầm cặp hồ sơ đen | — |
| S361 | `1531.042 → 1534.875` | `25:31.042 → 25:34.875` | Trung cảnh luật sư đọc hồ sơ mở lời “Anh Phong, công ty vật liệu ma đứng tên chị Thảo…” | L50 |
| S362 | `1534.875 → 1537.125` | `25:34.875 → 25:37.125` | Cú máy thứ hai của luật sư đổi nhẹ góc và hậu cảnh cổng sân khi tiếp tục công bố | L50 |
| S363 | `1537.125 → 1542.583` | `25:37.125 → 25:42.583` | Cú máy thứ ba giữ cận luật sư chốt con số “12 tỷ rút ruột trong 6 năm” | L50 |
| S364 | `1542.583 → 1546.708` | `25:42.583 → 25:46.708` | Cận Phong tắt hẳn nụ cười, mặt biến sắc tái nhợt | — |
| S365 | `1546.708 → 1551.625` | `25:46.708 → 25:51.625` | Trung cảnh Thảo khóc nức nở cầm túi vải đen phân bua “Anh Đức em xin anh, em bị anh ta ép” | L51 |
| S366 | `1551.625 → 1552.125` | `25:51.625 → 25:52.125` | Cú giật 0.500s tại 1551.625s giữ nguyên Thảo nhưng hậu cảnh cây mai vàng nhảy thành đèn lồng đỏ và cột tối | L51 |
| S367 | `1552.125 → 1558.083` | `25:52.125 → 25:58.083` | Cận Đức đỏ mắt đau đớn gầm nhẹ “6 năm… tôi nuôi con anh 6 năm” | — |
| S368 | `1558.083 → 1562.750` | `25:58.083 → 26:02.750` | Góc đôi Đức và Phong đứng đối đầu giữa sân tiệc đầy khách chứng kiến | — |
| S369 | `1562.750 → 1565.875` | `26:02.750 → 26:05.875` | Qua vai Đức nhìn Hạnh tuyên bố “Hợp đồng chuyển nhượng hôm qua cũng vô hiệu rồi” | — |
| S370 | `1565.875 → 1567.125` | `26:05.875 → 26:07.125` | Góc rộng hơn Hạnh đứng thẳng lưng bình thản nhìn kết cục | — |
| S371 | `1567.125 → 1571.125` | `26:07.125 → 26:11.125` | Toàn sân: hai cán bộ mặc áo tối màu áp giải Phong bước qua cổng gỗ rời khỏi buổi lễ | — |
| S372 | `1571.125 → 1574.083` | `26:11.125 → 26:14.083` | Cận Đức nhắm mắt lại trong nỗi cay đắng và nhục nhã | — |
| S373 | `1574.083 → 1578.125` | `26:14.083 → 26:18.125` | Toàn sân: Thảo mặc áo dài đỏ khuỵu gối gục xuống bậc thềm đá trước mặt họ hàng | — |
| S374 | `1578.125 → 1581.625` | `26:18.125 → 26:21.625` | Cận Thảo nhìn trân trân thất thần khép lại phần lật bài | — |

### Phần 28 · Nhà nào hả anh

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S375 | `1581.625 → 1586.167` | `26:21.625 → 26:26.167` | Hòa tan sang gian thờ tối vắng người: Hạnh đứng bên trái, mẹ Đức ngồi rũ trên trường kỷ ôm tờ ADN | — |
| S376 | `1586.167 → 1590.625` | `26:26.167 → 26:30.625` | Qua vai Hạnh nhìn mẹ Đức nghẹn giọng hỏi “Cô đến để cười tôi à?” | — |
| S377 | `1590.625 → 1593.458` | `26:30.625 → 26:33.458` | Toàn gian thờ: Hạnh đứng lặng đáp “Con không cần mẹ xin lỗi” | — |
| S378 | `1593.458 → 1596.625` | `26:33.458 → 26:36.625` | Qua vai mẹ Đức nhìn Hạnh nói dịu dàng “Con chỉ cần Na có bà” | — |
| S379 | `1596.625 → 1602.083` | `26:36.625 → 26:42.083` | Cận mẹ Đức bưng miệng bật khóc nức nở đầy ân hận | — |
| S380 | `1602.083 → 1606.125` | `26:42.083 → 26:46.125` | Cận chiếc khăn đóng xanh của bé Bin rơi nằm lăn trên nền gỗ tối giữa làn khói hương | — |
| S381 | `1606.125 → 1610.208` | `26:46.125 → 26:50.208` | Bé Bin đầu trần ngồi khóc mếu gọi “Mẹ đâu rồi? Bố đâu rồi?” | — |
| S382 | `1610.208 → 1616.208` | `26:50.208 → 26:56.208` | Cận Hạnh nhìn Bin bằng ánh mắt bao dung nói “Không bao giờ là lỗi của con” (đã cắt bỏ sạch cú lỗi khăn đóng V1 L57) | — |
| S383 | `1616.208 → 1620.708` | `26:56.208 → 27:00.708` | Đức quỳ gối trước bàn thờ rơi nước mắt van xin “Hạnh, cho anh về nhà” | — |
| S384 | `1620.708 → 1626.708` | `27:00.708 → 27:06.708` | Cận Hạnh nhìn xuống đáp lạnh tĩnh “Nhà nào hả anh? Anh có hai cái cơ mà” | — |
| S385 | `1626.708 → 1630.708` | `27:06.708 → 27:10.708` | Toàn gian thờ: Hạnh quay lưng bước thẳng ra phía cửa sáng bỏ lại Đức quỳ một mình | — |

### Phần 29 · Chữ ký cuối cùng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S386 | `1630.708 → 1634.708` | `27:10.708 → 27:14.708` | Hòa tan sang cận hai cây bút máy đặt trên tờ thỏa thuận chữ dày trong văn phòng luật sư | L52 |
| S387 | `1634.708 → 1640.708` | `27:14.708 → 27:20.708` | Trung cảnh luật sư đọc điều khoản “Căn nhà trả lại chị Hạnh, Na ở với mẹ” | — |
| S388 | `1640.708 → 1645.708` | `27:20.708 → 27:25.708` | Trung cảnh Đức gật đầu chấp nhận “Anh ký, anh không đòi gì” | — |
| S389 | `1645.708 → 1651.125` | `27:25.708 → 27:31.125` | Trung cảnh Hạnh mặc áo sơ mi trắng điềm tĩnh bảo “Cuối tuần anh vẫn được đón Na” | — |
| S390 | `1651.125 → 1655.208` | `27:31.125 → 27:35.208` | Cận Đức thoáng nở nụ cười biết ơn xen lẫn chua xót | — |
| S391 | `1655.208 → 1660.708` | `27:35.208 → 27:40.708` | Cận hai bàn tay Đức rồi Hạnh lần lượt ký lên tờ văn bản chữ dày khó đọc tiêu đề | L25, L52 |
| S392 | `1660.708 → 1666.167` | `27:40.708 → 27:46.167` | Trung cảnh Đức đặt bút xuống trầm ngâm “8 năm, anh chưa từng thật sự hiểu em” | — |
| S393 | `1666.167 → 1671.708` | `27:46.167 → 27:51.708` | Qua vai Đức nhìn Hạnh đáp “Anh bận hiểu một người khác mà” rồi cúi mở túi xách | — |
| S394 | `1671.708 → 1675.708` | `27:51.708 → 27:55.708` | Cận tay Hạnh rút túi zip đựng chiếc tất khủng long xanh da trời nhạt đưa trả Đức “Trả anh” (đã bỏ cú tất trắng V1 L03) | L03 |
| S395 | `1675.708 → 1680.208` | `27:55.708 → 28:00.208` | Cận Đức nhìn xuống rơi nước mắt nghe Hạnh nói “Em giữ nó đủ lâu rồi” | — |
| S396 | `1680.208 → 1684.208` | `28:00.208 → 28:04.208` | Toàn văn phòng: Hạnh đứng dậy bước ra khỏi cửa, bỏ lại Đức ngồi gục đầu bên bàn | — |

### Phần 30 · Đủ thật lòng

| Shot | Giây bắt đầu → kết thúc | Timecode | Hình và hành động | QC |
|---|---|---|---|---|
| S397 | `1684.208 → 1689.208` | `28:04.208 → 28:09.208` | Hòa tan sang căn hộ mới sáng nắng có nhiều thùng các-tông: Hạnh áo sơ mi trắng rót trà bên bàn ăn | — |
| S398 | `1689.208 → 1694.167` | `28:09.208 → 28:14.167` | Na mặc đồng phục chạy vào reo vui “Mẹ ơi, bà nội đến rồi!” | — |
| S399 | `1694.167 → 1699.208` | `28:14.167 → 28:19.208` | Toàn phòng khách: mẹ Đức xách giỏ hoa quả bước vào, Hạnh và Na ra đón | — |
| S400 | `1699.208 → 1704.208` | `28:19.208 → 28:24.208` | Trung cảnh mẹ Đức rụt rè đưa giỏ quà hỏi “Mẹ mang ít quả, mẹ vào được không?” | — |
| S401 | `1704.208 → 1709.042` | `28:24.208 → 28:29.042` | Cận Hạnh mỉm cười ấm áp mời “Mẹ vào đi ạ, Na mong bà mãi” | — |
| S402 | `1709.042 → 1714.208` | `28:29.042 → 28:34.208` | Mẹ Đức ngồi bên cửa sổ sáng dịu dàng tết bím tóc cho Na | — |
| S403 | `1714.208 → 1718.208` | `28:34.208 → 28:38.208` | Góc nhìn qua cửa sổ tầng trệt thẳng ra cổng sân thấy Đức đứng ôm hộp quà chờ ngoài cổng | L53 |
| S404 | `1718.208 → 1722.167` | `28:38.208 → 28:42.167` | Na nhìn qua cửa sổ xin phép “Con xuống chào bố nhé mẹ” | — |
| S405 | `1722.167 → 1726.292` | `28:42.167 → 28:46.292` | Cận Hạnh gật đầu mỉm cười “Ừ, bố vẫn là bố của con” | — |
| S406 | `1726.292 → 1729.208` | `28:46.292 → 28:49.208` | Góc qua cửa sổ tầng trệt nhìn Na chạy ào ra cổng ôm chầm lấy Đức | L53 |
| S407 | `1729.208 → 1734.833` | `28:49.208 → 28:54.833` | Cận Hạnh mỉm cười bình yên nói câu chốt “Nhà không cần đủ người, chỉ cần đủ thật lòng” (đã rút gọn nhịp dừng cuối V1 L60) | — |
| S408 | `1734.833 → 1741.375` | `28:54.833 → 29:01.375` | Toàn phòng khách thùng đồ: Hạnh và mẹ Đức đứng cạnh cửa kính ban công cao tầng nhìn ra trời thành phố rồi mờ dần về đen | L53 |
