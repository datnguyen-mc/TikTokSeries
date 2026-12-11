# Trả Chồng Về Nơi Sản Xuất — Quy tắc sản xuất

Phim áp dụng đầy đủ bộ quy tắc từ các skill sản xuất phim (`fk-scriptwriter`, `fk-character-bible`, `fk-camera-guide`, `fk-cinematic-transitions`, `fk-sound-design`, `fk-gen-refs`, `fk-review-video` / `review-phim`, `OMNI_FLASH`) và 15 bài học đã tổng hợp tại [Bát Cơm Chờ Mẹ](../../bat-com-cho-me/_san-xuat/QUY_TAC_SAN_XUAT.md), [Ba Lần Tha Thứ](../../ba-lan-tha-thu/_san-xuat/QUY_TAC_SAN_XUAT.md), [Cái Lò Trong Bếp](../../cai-lo-trong-bep/_san-xuat/QUY_TAC_SAN_XUAT.md).

## 1. Thiết lập Google Flow (đồng bộ dự án `013e6792-2b91-4401-a522-cc38a48365c6`)

- **Tạo ảnh bối cảnh & bộ đồ mới:** `Hình ảnh` → `Nano Banana 3` · 16:9 (bối cảnh/đạo cụ) hoặc tạo `Nhân vật` từ ảnh gốc ★ (giữ nguyên mặt + khóa đúng giọng Flow) · `0 tín dụng`.
- **Tạo video:** `Video` → `Thành phần (Ingredients)` → `Gemini Omni 1.2 Flash` · 16:9 · 720p · **x1** (tạo x2 cho shot 3 nhân vật nếu cần chọn mặt đẹp nhất).
- **Độ dài:** chỉnh đúng số giây (4–10s) ghi trong `CON_LAI.md` và đầu prompt (`One continuous Ns shot, no cuts.`).
- **Đính thành phần bắt buộc cho MỌI khung hình:**
  1. **1 ảnh bối cảnh khóa cứng** (`Location as the attached image.`) — tuyệt đối không bỏ trống bối cảnh.
  2. **Đúng nhân vật theo bộ đồ của bối cảnh đó** (`Characters, as the attached references: ...`) — không dùng sai bộ đồ giữa bếp/phòng ngủ/nhà mẹ chồng/ngày ra quân.
  3. **Đúng đạo cụ xuất hiện trong khung** (`Props as attached: ...`).
  - Tổng số thành phần đính kèm luôn `<= 7` (cổng kiểm tra tự chặn lỗi).
- **Không nối khung cuối giữa các clip** (phim 16:9 đổi góc máy liên tục).
- **Nhịp gửi an toàn:** tạo từng cảnh/đợt nhỏ theo thao tác bình thường, tuyệt đối không bắn hàng loạt script 50+ lượt một buổi để tránh Flow chặn bất thường.

## 2. Khóa riêng của phim (tự kiểm trong `_tools/build_phim.py`)

| # | Quy tắc khóa | Ý nghĩa |
|---|---|---|
| 1 | **100% shot khóa bối cảnh** | Mọi `place` đều gắn 1 ảnh 16:9 cố định (13 ảnh đã có + 9 ảnh tạo thêm bằng Nano Banana 3). |
| 2 | **Đổi trang phục chặt theo bối cảnh** | 25 bộ đồ cho 8 nhân vật: Cảnh 10 phòng ngủ/nhà tắm bắt buộc mặc đồ ngủ (`AN4`/`VI3`); Cảnh 11 thăm mẹ chồng mặc sơ mi không đeo còi (`AN5`); Cảnh 15 phòng trọ Hân mặc đồ ngủ (`HA2`); Cảnh 18–21 Ánh tháo còi dùng `Ánh · Không còi` (`AN3`); Cảnh 20–21 Hân mặc áo khoác tối màu (`HA3`); Cảnh 24–29 toàn bộ đội đổi sang trang phục ngày ra quân (`AN6`, `VI4`, `HA4`, `TR2`, `CL2`, `BO2`, `BS2`); Cảnh 30 Ánh tay trống không nhẫn không vòng (`AN7`), Vinh đeo tạp dề rửa bát (`VI5`). |
| 3 | **Khóa trục 180° từng bối cảnh** | Sân thượng (cầu thang TRÁI, bàn PHẢI) · Bếp nhà Ánh (bếp TRÁI, bàn PHẢI) · Cổng sắt xanh (trong nhà TRÁI, ngõ PHẢI) · Ngõ chợ (cửa nhà cô Loan TRÁI, xe trắng PHẢI) · Phòng riêng (Vinh TRÁI, cửa PHẢI) · Nhà bà Sinh (hiên nhà TRÁI, cổng PHẢI). |
| 4 | **Ba lần che tay nóc cửa xe đồng khung** | Các shot `02-02`, `09-03`, `19-03` dùng đúng một cỡ cảnh `50mm medium two-shot from the pavement side, the open passenger door in the centre of frame` để khán giả tự đối chiếu. |
| 5 | **Luật ba không — an toàn Flow** | Tuyệt đối không chạm thân thể bạo lực, không khói thuốc, không tiền mặt trần (dùng phong bì vẽ hoa `P_PHONGBI`), không rượu bia (ly cảnh 02 là nước cam), không chữ đọc được trên màn hình/bìa kẹp/xe/biển hiệu. |
| 6 | **Người nói luôn ở trong khung & không ngoặc kép** | Tối đa 2 người nói/shot, giọng Bắc chuẩn theo giọng Flow đã khóa, mỗi câu nói đúng một lần, không dùng dấu ngoặc kép quanh thoại để tránh Omni in phụ đề lên hình. Riêng giọng Trâm trong điện thoại cảnh `10-07` chèn khi dựng từ giọng `laomedeia` đã chốt. |
| 7 | **Tách khung cao trào đông người** | Cảnh 16 và Cảnh 24 không nhồi 4 gương mặt rõ nét vào cùng 1 khung; tách 3 phụ nữ một hàng (`24-07`) rồi cắt sang Vinh đánh rơi chìa khóa (`24-08`). |

## 3. Soát sau mỗi đợt (theo skill `review-phim`)

1. Tải clip từng cảnh về `film/v1/clips/`, giữ mã shot (`TC1-05-07_...mp4`).
2. Kiểm tra 4–8 khung/shot: soi 4 góc tìm logo/chữ cháy hình, đối chiếu khuôn mặt + bộ đồ + đạo cụ (còi đỏ, vòng bạc mặt đá xanh, dây buộc tóc hồng, chùm chìa khóa vô lăng, phong bì hoa sáp màu).
3. Chạy nhận dạng tiếng nói (whisper) đối chiếu từng chữ với `film/v1/shots.json`. Sai chữ, lặp chữ, cụt câu hoặc lệch giọng Bắc thì sửa đúng chỗ gây lỗi trong prompt rồi tạo lại tối đa 2 lần.
4. Ghi biên bản vào `film/v1/REVIEW.md` theo cột: `Timestamp | Scene | Category | Description | Severity | Recommended Fix`.

## 4. Dựng & Shorts

- **Tua trước 8 giây (không tốn tín dụng):** `28-01` ("A lô, a lô. Hội Chị Em xin thông báo…") → `03-08` & `03-10` (nụ cười đứng lại, "Anh ấy đẹp trai chị nhỉ?") → `26-06` (ba chiếc vòng trên khay gỗ) → màn đen, thẻ chữ *Bảy ngày trước*.
- **Thẻ thời gian chèn khi dựng:** `NGÀY 1` (03) · `NGÀY 2` (06) · `Còn năm ngày` (cuối 06) · `NGÀY 3` (08) · `NGÀY 4` (11) · `NGÀY 5` (16) · `NGÀY 6` (20) · `NGÀY 7` (24) · `MỘT THÁNG SAU` (30) · thẻ kết *Ví mới bị giật. Chồng thì tự đi.*
- **Hiệu ứng loa phường cô Loan:** thu thoại sạch trong clip; khi dựng lọc dải 300–3400 Hz + thêm chút vang nhẹ của loa cầm tay để giọng `pulcherrima` nhất quán cả phim.
- **Tin nhắn thoại cảnh `10-07`:** cắt tiếng Trâm (giọng `laomedeia`) lọc loa điện thoại đặt dưới hình Vinh áp điện thoại nghe bên vòi nước.
- **Chuẩn âm lượng:** bản full YouTube `−16 LUFS` (hoặc `−14 LUFS` đồng bộ kênh), đỉnh `−1,5 dBTP`; không có nhạc trong clip gốc, chỉ lót nhạc nhẹ khi dựng ở các nhịp lắng và chuyển hồi.
- Khi đăng YouTube bật **"Nội dung bị thay đổi hoặc tổng hợp: Có"**.
