# Ba Lần Tha Thứ — Quy tắc sản xuất

Phim này dùng lại khuôn của *Bát Cơm Chờ Mẹ*. Mười lăm bài học cũ và cách xử lý khi Flow từ chối một shot nằm ở `bat-com-cho-me/_san-xuat/QUY_TAC_SAN_XUAT.md`, không chép lại ở đây. File này chỉ ghi phần thiết lập và những quy tắc riêng của phim.

## Cấu trúc thư mục

| File | Nội dung | Sửa ở đâu |
|---|---|---|
| `CAU_CHUYEN.md` | Logline, nhân vật, gài – trả, trục thời gian, dàn ý 30 cảnh | Sửa tay |
| `_tools/build_phim.py` | **Nguồn duy nhất** cho nhân vật, bộ đồ, đạo cụ, bối cảnh, shot, thoại | Sửa ở đây rồi chạy lại |
| `NHAN_VAT_FLOW.md` | Khóa mặt và giọng, 25 bộ đồ, 11 đạo cụ, 12 bối cảnh, prompt tạo ảnh | Do script sinh ra |
| `kich-ban/README.md`, `kich-ban/canh-NN.md` | Bảng shot từng cảnh | Do script sinh ra |
| `film/v1/cNN/NN-SS.txt` | Prompt của từng shot | Do script sinh ra |
| `film/v1/SHOTS.md`, `film/v1/shots.json` | Tổng hợp shot, dùng khi dựng | Do script sinh ra |
| `film/v1/KIEM_TRA.md` | Kết quả cổng kiểm tra tự động (hiện 0 lỗi, 0 cảnh báo) | Do script sinh ra |
| `film/v1/CON_LAI.md` | Bảng theo dõi tạo tay | Script sinh **một lần**, sau đó điền tay |

## Thiết lập Flow (bắt buộc)

- **Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash**, 16:9, 720p, x2.
- Độ dài lấy đúng số giây ở dòng đầu prompt (script chỉ dùng 4, 6, 8 giây cho phim này).
- Đính **đúng** các ảnh ghi ở cột *Thành phần*, không thêm ảnh khác. Tối đa 7 ảnh mỗi shot, script đã kiểm.
- Đặt tên kết quả `BL1-<shot> · <tên>`. Khi tải về giữ mã shot trong tên file.
- Không nối khung cuối giữa các clip. Mỗi shot là một lần tạo mới.
- **Tạo tay**, không gửi bằng script (bài học 15 của phim trước: Flow báo "hoạt động bất thường" sau khoảng 50 lượt gửi tự động).
- Khối lượng: 417 shot, 2.082 giây tạo cho một bản, x2 là khoảng 69 phút video. Làm theo bốn đợt đúng bốn phần, soát xong đợt trước mới làm đợt sau.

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

## Cảnh báo đã biết

- **15-10** có ba người trong một khung (Phong quỳ, Thảo đứng, bà Lành nằm). Tạo đủ 2 bản; nếu lẫn mặt thì bỏ bà Lành khỏi khung, chỉ để mép giường.
- **28-07 đến 28-09:** Trà nói điện thoại bằng máy thứ hai trong khi máy trên chân vẫn phát. Nếu Omni vẽ cô cầm luôn máy trên chân, sửa [ACTION] thành *she never touches the tripod*.
- **26-12:** Thảo tựa trán lên vai mẹ. Nếu hai thân người dính vào nhau, đổi thành bà đặt tay lên tóc con, hai người cách nhau một bước.
- **Giọng đề xuất chưa thử:** Sulafat (Thảo), Aoede (Trà), Orus (nhà đầu tư). Nghe thử trên Flow với câu "Lần này thôi nhé" và "Chị ơi, em xin lỗi chị ạ" trước khi khóa.
- Thời lượng dựng theo máy tính là 31,2 phút, chưa kể tua trước, tiêu đề và thẻ chữ. Nếu muốn về đúng 30 phút, bỏ bớt shot lặng 4 giây ở các cảnh 14, 24, 28 trước khi động vào thoại.

## Soát sau mỗi đợt render

Dùng skill **review-phim** cho từng đợt (mỗi phần một đợt), cộng các bước quen thuộc:

1. Tải clip về, giữ mã shot trong tên, gom vào `film/v1/clips/`.
2. Mỗi shot xem 4–8 khung, phóng bốn góc tìm logo và chữ. So mặt, bộ đồ, đạo cụ với ảnh tham chiếu.
3. Chép thoại bằng máy (whisper), so với cột Thoại trong `SHOTS.md`. Sai câu, lặp câu, mất câu thì làm lại.
4. Riêng phim này soát thêm: nốt ruồi lệ của Trà luôn ở **dưới mắt phải**; vết bỏng của Thảo ở **cổ tay trái**; đồng hồ của Phong ở **tay trái**; cốc nước luôn đứng trên **đĩa trắng** ở bàn đầu giường **bên trái**.
5. Ghi kết quả vào `film/v1/REVIEW.md`. Làm lại tối đa 2 lần mỗi shot; trước khi làm lại phải sửa đúng câu prompt gây lỗi.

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
