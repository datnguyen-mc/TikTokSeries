# Ba Lần Tha Thứ — Quy tắc sản xuất

Phim này dùng lại khuôn của *Bát Cơm Chờ Mẹ*. Mười lăm bài học cũ và cách xử lý khi Flow từ chối một shot nằm ở `bat-com-cho-me/_san-xuat/QUY_TAC_SAN_XUAT.md`, không chép lại ở đây. File này chỉ ghi phần thiết lập và những quy tắc riêng của phim.

## Cấu trúc thư mục

| File | Nội dung | Sửa ở đâu |
|---|---|---|
| `CAU_CHUYEN.md` | Logline, nhân vật, gài – trả, trục thời gian, dàn ý 30 cảnh | Sửa tay |
| `_tools/build_phim.py` | **Nguồn duy nhất** cho nhân vật, bộ đồ, đạo cụ, bối cảnh, shot, thoại | Sửa ở đây rồi chạy lại |
| `NHAN_VAT_FLOW.md` | Khóa mặt và giọng, 26 bộ đồ, 11 đạo cụ, 12 bối cảnh, prompt tạo ảnh | Do script sinh ra |
| `kich-ban/README.md`, `kich-ban/canh-NN.md` | Bảng shot từng cảnh | Do script sinh ra |
| `film/v1/cNN/NN-SS.txt` | Prompt của từng shot | Do script sinh ra |
| `film/v1/SHOTS.md`, `film/v1/shots.json` | Tổng hợp shot, dùng khi dựng | Do script sinh ra |
| `film/v1/KIEM_TRA.md` | Kết quả cổng kiểm tra tự động (hiện 0 lỗi, 0 cảnh báo) | Do script sinh ra |
| `film/v1/CON_LAI.md` | Bảng theo dõi tạo tay | Script sinh **một lần**, sau đó điền tay |

## Thiết lập Flow & Nguyên tắc Quy trình V2 (bắt buộc)

- **100% cảnh quay & prompt chạy qua Google Flow:** mọi khung hình của phim đều được sinh trực tiếp từ Google Flow (**Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash**, 16:9, 720p, x1). Máy local (`_tools/ghep_phim.py`) **CHỈ ghép các clip Flow, chuẩn hóa âm lượng và chạy hiệu ứng chuyển cảnh** (`xfade` dissolve / dip-to-black / J-cut & L-cut audio bridge) — **tuyệt đối không tự vẽ hay thay thế cảnh quay bằng hình dựng local**.
- **Khóa 100% giọng Bắc Hà Nội chuẩn (`giọng Bắc Hà Nội`):**
  - Mỗi nhân vật tạo một **hồ sơ giọng tùy chỉnh riêng trên Google Flow** (xem bảng `VOICE_FLOW_PROFILES` trong `NHAN_VAT_FLOW.md`, ví dụ `Thảo (giọng Bắc Hà Nội)`, `Phong (giọng Bắc Hà Nội)`, `Trà (giọng Bắc Hà Nội)`, `Cô Xuyến (giọng Bắc Hà Nội)`...) có mô tả rõ ràng chuẩn phát âm Hà Nội, tuyệt đối không pha giọng miền Nam hay miền Trung, và gắn thống nhất cho mọi bộ đồ của nhân vật đó.
  - Mọi dòng thoại trong `[DIALOGUE]` (kể cả khách qua đường không tên) đều khóa kèm chỉ dẫn `strict standard Northern Hanoi Vietnamese accent (giọng Bắc Hà Nội chuẩn)`.
- **Quy định chi tiết Step 5–15 giây & Tham chiếu Clip Trước (`film/v2/`, `_tools/build_phim_v2.py`):**
  - Mỗi cảnh được chia thành các **step liền mạch dao động từ 5 đến 15 giây** (3 tín dụng/giây cho 5–10s, +6 tín dụng/giây cho 11–15s ở 720p `x1`), đệm vào `LEAD = 0.8s`, nghỉ giữa câu `GAP = 0.55s`, đệm ra `TAIL = 1.2s`, tốc độ đọc `3.5 âm tiết/giây` tròn chữ giọng Bắc.
  - **Tham chiếu trực tiếp clip Video trước (`prev_clip_ref`):** trong Google Flow chế độ `Thành phần (Ingredients)`, đính kèm trực tiếp clip Video đã render trước đó (`BL2-XX-SYY`) qua nút `+` / `Thêm vào câu lệnh` cùng lúc với Nhân vật (giữ mặt + giọng Bắc Hà Nội), Đạo cụ và Bối cảnh (tổng luôn ≤ 7 thành phần). Không dùng chế độ `Khung hình (Frames)` vì `Khung hình` mất khe gắn Nhân vật/Giọng.
  - **`[PREV CLIP REFERENCE]` & `[PREV STEP]` (Bước trước):** khóa ánh sáng, bố cục, đạo cụ, trang phục, sắc giọng kế thừa từ clip trước, cấm phát lại cảnh cũ và cấm lọt tên riêng nhân vật vắng mặt.
  - **`[TIMED BEATS]` (Nhịp diễn theo từng mốc giây 5–15s):** chia rõ pha đệm vào lặng tiếng → pha lõi diễn xuất + thoại giọng Bắc Hà Nội → pha đệm ra lặng tiếng 1.0–1.5s cố định tư thế và đạo cụ (tránh nhảy/nhân đôi đạo cụ).
  - **`[NEXT STEP]` (Bước sau & Bàn giao chuyển cảnh):** khóa trạng thái tay/đạo cụ/hướng nhìn cuối step để bàn giao cho step tiếp theo, gắn kèm trường `transition_out` trong `film/v2/steps.json` cho `ghep_phim.py` chạy tự động theo **Ma trận chuyển cảnh**:
    - `cut` (`video_s = 0.0`, `l_cut_bridge` `0.25s`): cùng bối cảnh và mạch thời gian, cắt liên tục kèm cầu âm nền tránh khựng tiếng.
    - `cut` + `l_cut` (`video_s = 0.0`, `audio_s = 0.35s`): cắt phản ứng nghe lỏm/đối lập qua rèm/vách (ví dụ `01-S04 → 01-S05` giữ dư âm *"Nghề gia truyền mà em"* cắt vào bếp thấy Thảo khựng tay).
    - `dissolve` (`video_s = 0.35–0.40s`, `crossfade` `0.35–0.40s`): chuyển nhịp ngắn hoặc di chuyển giữa hai không gian liền kề cùng khoảnh khắc (`01-S01 → 01-S02` từ bếp lên phòng ngủ; `01-S05 → 01-S06` từ bếp ra cửa quán đón Trà).
    - `dip_to_black` (`video_s = 0.60–0.80s`, `fade` `0.50–0.60s`): bước nhảy thời gian dài hoặc chuyển cảnh lớn (Tua trước → 6 tháng trước `01-S01`; `01-S02` 3h sáng → `01-S03` 7h sáng; hết Cảnh 01 → Cảnh 02).
- Đính **đúng** các thành phần ghi ở cột *Thành phần* trong `film/v2/STEPS.md` (tối đa 7 thành phần tính cả clip Video trước).
- Đặt tên kết quả V2 trên Flow là `BL2-<step> · <tên>` (ví dụ `BL2-01-S01 · Nồi nước dùng, hớt bọt & rót nước ấm`). Tải về lưu `film/v2/clips/BL2-<step>.mp4`.
- Khối lượng toàn phim V2: **194 step (5–15s)** từ 30 cảnh (gom trọn 100% 418 shot gốc & 100% lời thoại), **1.562 giây (~26 phút · ~4.803 tín dụng Flow ở x1)**. Làm theo từng đợt, soát đạt 100% mới chạy tiếp.

## Nguyên tắc số 1: lỗi thì làm lại

Shot nào lỗi thì **làm lại cho đạt**, không bỏ shot, không để "rủi ro" treo lại. Ở khâu kịch bản: sửa prompt ngay. Ở khâu clip: sửa đúng câu prompt gây lỗi rồi tạo lại trên Flow, đến khi đạt mới chuyển shot khác. Không cắt shot khỏi phim để né lỗi.

## Quy tắc riêng của phim này

| # | Quy tắc | Vì sao | Nằm ở đâu |
|---|---|---|---|
| 1 | **Quán khóa một trục:** quầy bên trái gần cửa, cửa bếp có rèm bên phải phía trong. Hai người đối đáp luôn ghi rõ ai bên trái, ai bên phải. | Skill review bắt lỗi trục 180° và đảo vị trí nhân vật | `QUAN` trong script, cột Máy |
| 2 | **Bốn cảnh quỳ cùng một khuôn:** trung rộng 35mm, nghiêng tuyệt đối, người quỳ bên trái, người đứng bên phải (07-04, 15-10, 23-04, 29-12; Trà quỳ ở 13-05 cũng dùng khuôn này). | Người xem tự so bốn lần, không cần thoại nhắc | Hằng `KNEEL` |
| 3 | **Trà chỉ có một giọng.** Lúc rơi mặt nạ (08-12, 14-05, 16-13, 20-13, 28-07 đến 28-09) chỉ đổi tốc độ và ngữ điệu, ghi trong [ACTION] là *the same voice gone flat*. | Nếu đổi giọng Flow, vòng review sẽ đánh lỗi sai giọng nhân vật | `PEOPLE["Tra"]`, [ACTION] |
| 4 | **Màn hình điện thoại không bao giờ phải đọc.** Tin nhắn "gửi nhầm" là tin nhắn thoại: Trà nói trên hình (08-05, 12-02), Thảo nghe ở shot lặng (08-07, 12-03). | Omni không vẽ được chữ ổn định; quy tắc người nói phải ở trong khung | Cảnh 08, 12 |
| 5 | **Bình luận livestream và phản ứng trên mạng chèn khi dựng**, không tạo trong clip (cảnh 14, 20, 28). | Không có chữ trong clip gốc | Mục *Dựng* |
| 6 | **Vai phụ có thoại ở nhiều shot phải có ảnh tham chiếu:** bác khách quen (13, 20, 24, 28, 30) và nhà đầu tư (17). Người chỉ có một shot thì tả trong prompt. | Không có ảnh thì mỗi shot một khuôn mặt | `BK1`, `DT1` |
| 7 | **Cốm quay cỡ trung**, không cận 85mm. Script cảnh báo nếu vi phạm. | Flow hay chặn cận cảnh trẻ em | Cổng kiểm tra |
| 8 | **Ngoại tình chỉ tả bằng cử chỉ kín:** buộc tạp dề hộ, tay trên cán muôi, tựa vai, hai ly trà, vết son cổ áo. Không rượu bia, không khói thuốc, không ai đánh ai. | Tránh bị Flow từ chối, và hợp với giọng phim | Cảnh 04, 11, 12 |
| 9 | **Tiền luôn là phong bì trắng** (dày ở 10, rỗng ở 14, mỏng ở 16). Phong bì ở 27 đựng đơn ly hôn. | Bài học 12 của phim trước | `P_PHONGBI` |
| 10 | **Thảo không bao giờ mặc tạp dề khi không đứng bếp.** Bộ sơ mi trắng (27, 30) là lần duy nhất chị ở quán mà không có tạp dề. | Tạp dề là thứ bị lấy đi và được bỏ lại | `LOOK` |
| 11 | **Trà mặc trắng suốt ba phần đầu, đỏ đúng một ngày (27–28), mặt mộc ở 29.** Không đổi thứ tự. | Gài – trả số 15 | `LOOK` |
| 12 | **Bàn thờ nhà bà Lành không có di ảnh**, chỉ bát hương, bình cúc, một cái chén. | Bài học 5 của phim trước | `NHAME` |
| 13 | **Không nhắc tên nhân vật vắng mặt trong [ACTION].** Người ngoài khung thì tả là *the girl in white off-screen*, *her husband, out of frame*. Script báo lỗi nếu vi phạm. | Omni thấy tên là vẽ thêm một người không có ảnh tham chiếu, sai mặt | Cổng kiểm tra |
| 14 | **Người nói không được quay lưng về máy.** Shot qua vai thì chỉ người đối diện máy được nói. Script báo lỗi nếu vi phạm. | Không thấy khẩu hình thì vòng review đánh lỗi lip-sync | Cổng kiểm tra |
| 15 | **Cận tay cũng phải đính nhân vật** (07-01, 18-07, 21-02, 21-13, 25-09, 30-01), để vết bỏng, đồng hồ, tay áo đúng người. | Hai bàn tay khác nhau giữa các shot là lỗi continuity | Cổng kiểm tra |

## Các shot khó đã làm lại sẵn từ kịch bản

- **15-10:** chỉ còn hai người trong khung (Phong quỳ, bà Lành trên giường). Phản ứng của Thảo nằm ở 15-13.
- **26-12:** hai mẹ con đứng cách một bước, bà vuốt tóc con, thân người không chạm nhau.
- **28-07 đến 28-09:** Trà nói bằng một chiếc điện thoại nhỏ khác, không chạm vào chân máy; chân máy và đèn tròn ghi rõ là đứng yên sau lưng cô.
- **Cốc nước:** ảnh đạo cụ không còn hơi nước, để dùng được cho cả cốc ấm (01, 08, 30) lẫn cốc nguội (16-09). Hơi nước, nếu có, ghi trong hành động của từng shot.
- **Giọng:** Sulafat (Thảo), Aoede (Trà), Orus (nhà đầu tư) là ba giọng mới với kênh. Nghe thử khi tạo nhân vật trên Flow; giọng nào không hợp thì đổi trong `VOICE` và chạy lại script.
- Thời lượng dựng theo máy tính là 31,3 phút hình, cộng tua trước, tiêu đề và thẻ chữ khoảng 32,5 phút.

## Soát sau mỗi đợt render

Dùng skill **review-phim** cho từng đợt (mỗi phần một đợt), cộng các bước quen thuộc:

1. Tải clip về, giữ mã shot trong tên, gom vào `film/v1/clips/`.
2. Mỗi shot xem 4–8 khung, phóng bốn góc tìm logo và chữ. So mặt, bộ đồ, đạo cụ với ảnh tham chiếu.
3. Chép thoại bằng máy (whisper), so với cột Thoại trong `SHOTS.md`. Sai câu, lặp câu, mất câu thì làm lại.
4. Riêng phim này soát thêm: nốt ruồi lệ của Trà luôn ở **dưới mắt phải**; vết bỏng của Thảo ở **cổ tay trái**; đồng hồ của Phong ở **tay trái**; cốc nước luôn đứng trên **đĩa trắng** ở bàn đầu giường **bên trái**.
5. Ghi kết quả vào `film/v1/REVIEW.md`. Shot lỗi thì làm lại ngay; trước khi làm lại phải sửa đúng câu prompt gây lỗi. Không bỏ shot.

## Dựng

- **Tua trước 8 giây** (không tốn tín dụng tạo thêm): 13-06 "Chị đánh em đi ạ" → 2 giây của 13-07 (Thảo đứng cầm muôi) → 2 giây của 08-11 (mặt thật của Trà). Màn đen, thẻ chữ *Sáu tháng trước*.
- **Tiêu đề** "BA LẦN THA THỨ" đặt sau 01-04 (cốc nước đặt đầu giường), rồi cắt sang 01-05 (quán kín bàn).
- **Thẻ phần** đầu các cảnh 01, 09, 17, 24: LẦN THỨ NHẤT, LẦN THỨ HAI, LẦN THỨ BA, LẦN THỨ TƯ. Thẻ thời gian lấy từ cột *Thời điểm* trong `kich-ban/README.md`. Cảnh 30 có thẻ *Ba tháng sau* trước 30-07.
- **Tin nhắn thoại:** kéo tiếng của 08-05 sang nằm dưới hình 08-07, tiếng của 12-02 sang dưới 12-03, lọc cho giống loa điện thoại.
- **Cảnh 28:** tiếng Trà ở 28-07 đến 28-09 phát thêm một lớp trễ khoảng 0,3 giây, lọc loa điện thoại, đặt dưới 28-10, 28-11, 28-12 để người xem hiểu mọi người đang nghe qua livestream. Bình luận trôi trên màn hình chèn bằng đồ họa.
- **Cảnh 14:** chèn vài bình luận mắng Thảo trên nền 14-01 và 14-03. Đến cảnh 28 dùng lại đúng kiểu đồ họa ấy cho bình luận quay sang mắng Trà.
- **Nhạc:** piano thật nhẹ, chỉ lót dưới thẻ chữ, các shot lặng dài (04-11, 19-12, 25-10, 29-15, 30-16) và đoạn kết. Nhạc hạ khi có thoại. Âm lượng theo chuẩn kênh đang dùng (bản đầy đủ của *Chồng Tôi Có Hai Nhà* là −14 LUFS).
- **Kết:** giữ khung 30-17, lặng 2 giây, hiện thẻ *Ba lần tha thứ để giữ. Lần thứ tư, tha thứ để đi.*
- Khi đăng YouTube bật **"Nội dung bị thay đổi hoặc tổng hợp: Có"**.

## Shorts (chuỗi 8 phần, mỗi phần mở bằng câu móc, kết bằng câu treo)

| Phần | Câu móc | Shot |
|---|---|---|
| 1 | "Chị là phụ bếp ạ?" | 02-02 → 02-08 |
| 2 | "Em gửi nhầm, chị xóa giúp em nhé" | 08-04 → 08-12 |
| 3 | "Chị đánh em đi ạ" | 13-02 → 13-14 |
| 4 | "Sống với em như uống nước lọc" | 19-01 → 19-13 |
| 5 | "Em dị ứng mùi bệnh viện ạ" | 21-05 → 21-14 |
| 6 | "Con cũng nói thế hả mẹ?" | 25-02 → 25-14 |
| 7 | "Quên tắt live" | 28-05 → 28-16 |
| 8 | "Tha thứ không có nghĩa là ở lại" | 29-09 → 29-18 |

Ghim bình luận: *"Nếu là Thảo, bạn tha đến lần thứ mấy?"*

## Ảnh thu nhỏ và tiêu đề (bản nháp)

- **Ảnh thu nhỏ:** khung chia đôi từ 13-06 (Trà quỳ khóc) và 13-07 (Thảo đứng cầm muôi), chữ to "CHỊ ĐÁNH EM ĐI Ạ". Phương án hai: 29-15 (Thảo đỡ chồng dậy trong mưa), chữ "LẦN THỨ TƯ".
- **Tiêu đề:** *BA LẦN THA THỨ | Chồng chê vợ nhạt như nước lọc, bỏ nhà theo "em gái" thảo mai, và cái kết | Phim ngắn gia đình*
