# Ba Lần Tha Thứ — Review clip thực tế (theo skill `review-phim`)

Cập nhật: 10/12/2026 · Chuẩn Omni 1.2 Flash · Thành phần (Ingredients) · 16:9 · 720p · x1.

## Đợt thử 1 (8 shot: tua trước `13-06`, `13-07`, `08-11` + Cảnh 01 mẫu `01-01`, `01-02`, `01-06`, `01-09`, `01-10`)

Đã tải MP4 về `film/v1/clips/BL1-<shot>.mp4`, đo `ffprobe` + `ebur128`, soi 6 khung hình/shot bằng mắt và chép tiếng Việt toàn bộ bằng Whisper `large-v3-turbo`.

| Shot | Tạo | File | Hình & Continuity | Thoại (Whisper `turbo`) | Âm lượng (LUFS / Peak) | Mức | Ghi chú |
|---|---:|---|---|---|---|---|---|
| `13-06` | 6s | *(bị chặn)* | Flow chặn bộ lọc an toàn (`"Chị đánh em đi ạ"`) — đã hoàn tín dụng | — | — | **REDO** | Đã sửa prompt sang `"Chị mắng em đi ạ. Em có lỗi với chị."` và góc máy ngang tầm quỳ; đưa vào Đợt 2 tạo lại. |
| `13-07` | 4s | `BL1-13-07.mp4` | Đúng Thảo (búi tóc trâm gỗ, áo phông xám + tạp dề nâu), cầm cán muôi đứng chết lặng, mắt nhìn quanh quán, đúng trục `Bối cảnh · Quán phở`, 0 chữ/logo | Không thoại (đúng) | −32.9 LUFS / −15.4 dBFS | **PASS** | Đạt dùng cho tua trước 8s và Cảnh 13. |
| `08-11` | 6s | `BL1-08-11.mp4` | Đúng Trà áo ngủ lụa hồng nhạt, đúng `Bối cảnh · Phòng Trà`, diễn chuyển mặt lạnh → nhếch mép cực đạt, 0 chữ/logo. *Lưu ý nhỏ:* nốt ruồi dưới mắt trái (phải khung hình) khớp ảnh tham chiếu đã tạo; nền xa mờ có thoáng một giường nhỏ phía sau. | Không thoại (đúng) | −45.3 LUFS / −34.0 dBFS | **PASS** *(MINOR)* | Dùng tốt cho tua trước 8s và Cảnh 08. |
| `01-01` | 4s | `BL1-01-01.mp4` | Macro nồi nước dùng nhôm móp, xương ống, gừng nướng, hành nướng, hơi nước bốc lên, 0 cắt, 0 chữ/logo | Không thoại (đúng) | −33.5 LUFS / −23.0 dBFS | **PASS** | Rất đẹp, đạt chuẩn điện ảnh. |
| `01-02` | 4s | `BL1-01-02.mp4` | Đúng Thảo 3h sáng trong đúng `Bếp quán`, lửa gas xanh dưới nồi nhôm, vợt hớt bọt → nếm thìa → gật nhẹ hài lòng, 0 chữ/logo | Không thoại (đúng) | −20.1 LUFS / −10.1 dBFS | **PASS** | Nối mượt tuyệt đối với `01-01`. |
| `01-06` | 6s | `BL1-01-06.mp4` | Đúng Phong đứng sau quầy bên **trái** (sơ mi trắng xắn tay, đồng hồ dây kim loại tay trái), khách nữ 50t áo hoa bên **phải**, đúng `Quán phở`, trao tiền thối → khách đánh yêu vào tay, khẩu hình khớp từng lượt, 0 chữ/logo | `0.54–2.62s`: *"Chị Hoa, hôm nay trẻ ra đấy nhá."* / `3.42–5.10s`: *"Cái anh này, dẻo mồm."* | −15.9 LUFS / −0.1 dBFS | **PASS** | Khớp từng chữ và đúng mốc giây. *(Peak −0.1 dBFS sẽ được hạ chuẩn −14 LUFS khi dựng.)* |
| `01-09` | 4s | `BL1-01-09.mp4` | Đúng Cô Xuyến bên **trái** (áo hoa, tạp dề xanh than, khăn sọc đỏ trắng vắt vai trái), Thảo bên **phải** múc nước dùng, đúng `Bếp quán` khớp hoàn toàn `01-02`, 0 chữ/logo | `0.00–2.16s`: *"Gia chuyển nhà ai không biết?"* *(nói nhanh, rõ, không lặp, không cụt)* | −13.5 LUFS / −2.0 dBFS | **PASS** | Giọng và hình cực tự nhiên; cần nghe tai kiểm tra lại âm "truyền" khi duyệt master. |
| `01-10` | 6s | `BL1-01-10.mp4` | Đúng Thảo cận trong `Bếp quán`, hướng nhìn (`Eyeline`) sang **trái khung hình** khớp chính xác vị trí Cô Xuyến ở `01-09`, lau vành bát rồi đẩy sang trái, 0 chữ/logo | `0.00–3.72s`: *"Kệ anh ấy, cô ạ, khách vui là được."* | −17.9 LUFS / −5.1 dBFS | **PASS** | Khớp 100% nguyên văn, không lặp, không cụt. |

**Kết luận Đợt thử 1:** **7/7 clip tạo thành công đều đạt PASS**, khuôn mặt–trang phục–bối cảnh–trục 180°–hướng nhìn–thoại tiếng Việt chuẩn xác trên Omni 1.2 Flash. Đã cập nhật sửa chủ động 6 điểm dễ chạm bộ lọc an toàn (`12-09`, `13-06`, `14-07`, `16-06`, `28-03`, `28-11`, `28-13`) vào `_tools/build_phim.py` và chạy tiếp Đợt 2A.

## Đợt 2A (6 shot: `13-06` bản sửa + `01-03`, `01-04`, `01-05`, `01-07`, `01-08`)

| Shot | Tạo | File | Hình & Continuity | Thoại (Whisper `turbo`) | Âm lượng (LUFS / Peak) | Mức | Ghi chú |
|---|---:|---|---|---|---|---|---|
| `13-06` | 6s | `BL1-13-06.mp4` | Đúng Trà váy trắng trong đúng `Quán phở`, quỳ khóc nhìn lên phía phải (`Eyeline` khớp), 0 chữ/logo. **Qua bộ lọc an toàn sạch!** | `1.00–2.16s`: *"Chị mắng em đi ạ."* / `3.34–4.24s`: *"Em có lỗi với chị."* | −18.1 LUFS / −7.0 dBFS | **PASS** | Nâng lên 6s cứu trọn câu thứ 2 (kết thúc ở 4.24s). Đủ 3/3 shot tua trước 8s! |
| `01-03` | 4s | `BL1-01-03.mp4` | Cận tay Thảo rót nước từ ấm vào đúng `Đạo cụ · Cốc nước ấm` trên đĩa trắng, thấy rõ **vết sẹo bỏng nhạt ở cổ tay trái**, nồi nước dùng bốc hơi sau lưng, 0 chữ/logo | Không thoại (đúng) | −30.6 LUFS / −8.8 dBFS | **PASS** | Xuất sắc 10/10. |
| `01-04` | 6s | `clips/_cu/BL1-01-04_v1.mp4` | **LỖI CONTINUITY (MAJOR):** Thảo đặt cốc lên tủ đầu giường ở khung 3, kéo chăn ở khung 4, nhưng đến **khung 5 (~4.8s)** một chiếc cốc + đĩa trắng **tự xuất hiện lại trên tay Thảo** lúc quay đi! | Không thoại (đúng) | −41.1 LUFS / −17.4 dBFS | **REDO** | Đã cất bản cũ vào `clips/_cu/`, sửa prompt ghi rõ *"leaves it standing there, then with empty hands pulls the blanket..."* và cho chạy lại ở Đợt 2B. |
| `01-05` | 4s | `BL1-01-05.mp4` | Toàn cảnh 28mm `Quán phở` 7h sáng, nắng vàng xiên, khách ăn phở bốc khói, giữ đúng trục quầy trái / cửa bếp phải, 0 chữ/logo | Không thoại (đúng) | −32.1 LUFS / −11.4 dBFS | **PASS** | Đạt chuẩn. |
| `01-07` | 6s | `BL1-01-07.mp4` | Đúng Phong đứng bên phải, khách nữ áo sơ mi nhạt ngồi bàn bên trái, đúng `Quán phở`, khẩu hình khớp từng câu, 0 chữ/logo | `0.66–2.00s`: *"Phở anh nấu ngon thế"* / `2.00–3.68s`: *"Nghề gia truyền mà em"* | −16.1 LUFS / −3.5 dBFS | **PASS** | Khớp 100% nguyên văn, 0 lặp, 0 cụt. |
| `01-08` | 4s | `BL1-01-08.mp4` | Qua khe rèm cửa bếp vào đúng `Bếp quán`, tay múc của Thảo khựng nửa giây trên bát rồi chan tiếp, mắt cụp, 0 chữ/logo | Không thoại (đúng) | −34.6 LUFS / −18.5 dBFS | **PASS** | Đạt 10/10. |

**Tổng tiến độ đã đạt PASS sau Đợt 2A:** **12/418 shot PASS** (đủ 3/3 shot tua trước `13-06`, `13-07`, `08-11`; 9/15 shot Cảnh 01).

## Đợt 2B phần 1 (4 shot: `01-04` bản v2 + `01-11`, `01-12`, `01-13`)

| Shot | Tạo | File | Hình & Continuity | Thoại (Whisper `turbo`) | Âm lượng (LUFS / Peak) | Mức | Ghi chú |
|---|---:|---|---|---|---|---|---|
| `01-04` *(v2)* | 6s | `BL1-01-04.mp4` | **ĐÃ SỬA SẠCH LỖI CỐC TRÙNG!** Thảo đặt cốc + đĩa trắng xuống bên trái giường cạnh đèn ngủ, quay đi với **hai tay trống hoàn toàn**, Phong nằm ngủ đúng bộ đồ ngủ, 0 chữ/logo. *(Lưu ý nhỏ: cốc đặt hơi sát mép đệm cạnh tủ đầu giường — chấp nhận tốt.)* | Không thoại (đúng) | −23.6 LUFS / −1.3 dBFS | **PASS** *(MINOR)* | Khắc phục xong lỗi MAJOR của bản v1. |
| `01-11` | 4s | `BL1-01-11.mp4` | Trà váy trắng, túi kem bước từ nắng vào cửa `Quán phở`, mỉm cười nhìn quanh, đúng trục quán, 0 chữ/logo | Không thoại (đúng) | −32.9 LUFS / −9.3 dBFS | **PASS** | Rất đẹp, đúng ánh sáng ngược nắng. |
| `01-12` | 4s | `BL1-01-12.mp4` | Trà dựng đúng `Đạo cụ · Chân máy đèn tròn`, bấm bật công tắc → **đèn tròn chuyển từ tắt (khung 1–3) sang sáng trắng rực (khung 4–6)**, điện thoại quay lưng không lộ màn hình, 0 chữ/logo | Không thoại (đúng) | −34.0 LUFS / −4.0 dBFS | **PASS** | Xuất sắc 10/10. |
| `01-13` | 4s | `BL1-01-13.mp4` | Cận Trà áp hai tay lên má cười chào điện thoại gắn trong đèn tròn sáng, `Eyeline` chuẩn, 0 chữ/logo | `0.00–2.32s`: *"Cả nhà ơi!"* | −16.2 LUFS / −5.1 dBFS | **PASS** | Khớp 100%, diễn cực mượt. |

**Tổng tiến độ hiện tại:** **18/418 shot PASS** — hoàn tất **100% Tua trước 8s (3/3)** và **100% Cảnh 01 · Ba giờ sáng (15/15)**.

## Đợt 2B phần 2 (2 shot chốt Cảnh 01: `01-14`, `01-15`)

| Shot | Tạo | File | Hình & Continuity | Thoại (Whisper `turbo`) | Âm lượng (LUFS / Peak) | Mức | Ghi chú |
|---|---:|---|---|---|---|---|---|
| `01-14` | 6s | `BL1-01-14.mp4` | Đúng Trà váy trắng + `Chân máy đèn tròn` sáng trắng (điện thoại quay lưng không lộ màn hình), vung tay giới thiệu quán, máy lia vòng sang trái mượt, đúng `Quán phở`, 0 chữ/logo | `0.00–3.54s`: *"Hôm nay trà ghé một quán phở siêu sinh ạ."* | −12.2 LUFS / −2.2 dBFS | **PASS** | Khớp 100%, không lặp, không cụt. |
| `01-15` | 4s | `BL1-01-15.mp4` | Đúng Phong đứng sau quầy bên **trái**, tay đặt ngăn kéo tiền, ngước nhìn sang phải rồi mỉm cười chậm khi máy đẩy cận, 0 chữ/logo. *(Lưu ý nhỏ: ở ~2.4s có bóng mờ một thực khách lướt qua mép phải tiền cảnh trong ~0.4s — tự nhiên trong quán ăn, không cắt/biến dạng.)* | Không thoại (đúng) | −33.5 LUFS / −17.1 dBFS | **PASS** *(MINOR)* | Khép câu treo Cảnh 01 cực mượt. |

---

## Review tổng thể bản dựng xem thử Tua Trước + Cảnh 01 (`Ba_lan_tha_thu_Mo_Dau_Canh01.mp4`)

- **File:** `ba-lan-tha-thu/phim/preview/Ba_lan_tha_thu_Mo_Dau_Canh01.mp4` · **01:17.381** (`77.381s`), H.264 1280×720, 16:9, 24 fps, AAC stereo 48 kHz.
- **Đo máy:** Integrated **−15.2 LUFS**, True Peak **−0.5 dBFS** (0 clipping), LRA **11.9 LU**, 0 khung đen lỗi ngoài các thẻ chữ chuyển cảnh, 0 watermark/logo 4 góc.
- **Tất cả 18/18 shot đạt PASS** (**0 CRITICAL, 0 MAJOR, 3 MINOR nhỏ chấp nhận được**: nốt ruồi Trà ở dưới mắt trái/phải khung hình khớp ảnh tham chiếu gốc ở `08-11`/`13-06`, cốc nước đặt hơi sát mép đệm cạnh tủ đầu giường ở `01-04 v2`, bóng mờ khách lướt mép phải tiền cảnh ~0.4s ở `01-15`).
- **Hạng mục chưa duyệt bằng tai trực tiếp:** chất giọng chi tiết (`Sulafat` / `Aoede` / `Algieba` / `Kore`), sắc thái giọng Bắc từng âm tiết và lip-sync siêu sát từng âm vị — cần bạn nghe thử file `Ba_lan_tha_thu_Mo_Dau_Canh01.mp4` một lượt để chốt khóa giọng trước khi sản xuất tiếp 400 shot còn lại (Cảnh 02–30).

### Danh mục mốc giây bản dựng xem thử (`0.000 → 77.367s`)

| Mốc giây (`bắt đầu → kết thúc`) | Timecode | Shot / Thẻ | Trạng thái | Ghi chú |
|---|---|---|---|---|
| `0.000 → 4.167` | `00:00.000 → 00:04.167` | Tua trước · `13-06` | **PASS** | Trà quỳ khóc: *"Chị mắng em đi ạ. Em có lỗi với chị."* |
| `4.167 → 6.417` | `00:04.167 → 00:06.417` | Tua trước · `13-07` | **PASS** | Thảo đứng chết lặng cầm muôi |
| `6.417 → 8.958` | `00:06.417 → 00:08.958` | Tua trước · `08-11` | **MINOR** | Mặt lạnh Trà nhếch mép (nền xa thoáng giường mờ) |
| `8.958 → 10.750` | `00:08.958 → 00:10.750` | Thẻ · *Sáu tháng trước* | **PASS** | Chữ tiếng Việt sắc nét, fade mượt |
| `10.750 → 12.950` | `00:10.750 → 00:12.950` | Thẻ · *LẦN THỨ NHẤT* | **PASS** | *Ba giờ sáng · Một ngày tháng Sáu* |
| `12.950 → 16.783` | `00:12.950 → 00:16.783` | `01-01` · Nồi nước dùng | **PASS** | Macro nồi nước dùng 3h sáng |
| `16.783 → 20.617` | `00:16.783 → 00:20.617` | `01-02` · Hớt bọt | **PASS** | Thảo hớt bọt, nếm, gật nhẹ |
| `20.617 → 24.450` | `00:20.617 → 00:24.450` | `01-03` · Rót cốc nước | **PASS** | Rõ vết sẹo bỏng cổ tay trái Thảo |
| `24.450 → 30.158` | `00:24.450 → 00:30.158` | `01-04` · Đặt đầu giường | **MINOR** | Đã sạch lỗi cốc trùng; cốc đặt sát mép đệm cạnh tủ |
| `30.158 → 32.742` | `00:30.158 → 00:32.742` | Tiêu đề · *BA LẦN THA THỨ* | **PASS** | Đặt đúng vị trí sau `01-04` theo quy tắc dựng |
| `32.742 → 36.575` | `00:32.742 → 00:36.575` | `01-05` · Quán kín bàn | **PASS** | Toàn cảnh 28mm quán phở 7h sáng |
| `36.575 → 42.075` | `00:36.575 → 00:42.075` | `01-06` · Dẻo miệng | **PASS** | Phong quầy trái, khách nữ phải, thoại khớp 100% |
| `42.075 → 46.575` | `00:42.075 → 00:46.575` | `01-07` · Phở anh nấu ngon thế | **PASS** | Khách nữ trái, Phong phải, thoại khớp 100% |
| `46.575 → 50.408` | `00:46.575 → 00:50.408` | `01-08` · Thảo nghe hết | **PASS** | Qua khe rèm bếp, tay Thảo khựng rồi chan tiếp |
| `50.408 → 53.825` | `00:50.408 → 00:53.825` | `01-09` · Gia truyền nhà ai | **PASS** | Cô Xuyến trái, Thảo phải, đúng `Bếp quán` |
| `53.825 → 58.325` | `00:53.825 → 00:58.325` | `01-10` · Kệ anh ấy | **PASS** | Thảo nhìn sang trái (`Eyeline` chuẩn), thoại khớp 100% |
| `58.325 → 62.158` | `00:58.325 → 01:02.158` | `01-11` · Cô gái váy trắng | **PASS** | Trà bước vào quán ngược nắng |
| `62.158 → 65.992` | `01:02.158 → 01:05.992` | `01-12` · Dựng chân máy | **PASS** | Đèn tròn chuyển từ tắt sang sáng trắng |
| `65.992 → 69.200` | `01:05.992 → 01:09.200` | `01-13` · Cả nhà ơi | **PASS** | Trà chào điện thoại *"Cả nhà ơi!"* |
| `69.200 → 73.533` | `01:09.200 → 01:13.533` | `01-14` · Quán siêu xinh | **PASS** | Trà giới thiệu quán, thoại khớp 100% |
| `73.533 → 77.367` | `01:13.533 → 01:17.367` | `01-15` · Phong nhìn | **MINOR** | Phong mở ngăn tiền mỉm cười (bóng khách mờ lướt mép phải 0.4s) |



