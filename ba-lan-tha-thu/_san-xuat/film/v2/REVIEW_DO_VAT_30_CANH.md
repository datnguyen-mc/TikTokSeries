# BÁO CÁO RÀ SOÁT ĐỒ VẬT, ĐẠO CỤ & BỐI CẢNH TỪNG FRAME (30/30 CẢNH · 241 STEP)

- **Phim kiểm tra:** `ba-lan-tha-thu/phim/full/Ba_lan_tha_thu_FULL_V2.mp4` (`26:39.3` · 244 đoạn gồm 3 step Mở đầu + 241 step chính thức).
- **Phương pháp soi:** Trích **5 khung hình nét (`320×180`) cho mỗi clip** (tổng **1.205 khung hình** trải đều đầu → cuối từng clip trên 30 bảng `sc01.jpg → sc30.jpg`), đối chiếu:
  1. **Nội bộ từng clip (frame 1 → frame 5):** Đồ vật tự mọc, tự biến mất, nhân đôi, hoặc biến hình ngay trong cùng 1 cú máy.
  2. **Giữa các clip liền kề trong cùng 1 cảnh:** Đạo cụ (đèn ring, tạp dề, muôi, cốc nước, phong bì, cặp lồng, giỏ hoa quả, búp bê, balô, điện thoại), bàn ghế/tường, lượng khách quán và trục trái–phải 180°.
  3. **Đối chiếu ngược kịch bản gốc (`c01..c30/*.txt`):** Loại trừ dương tính giả (xác nhận `10-S05` tập giấy học còn trong ngăn tủ và `30-S05` bà Lành mặc áo bông xanh đậm múc phở là **đúng kịch bản**).

---

## 1. TỔNG QUAN ĐIỂM SỐ TOÀN PHIM (30 CẢNH)

| Hạng mục | Số cảnh | Danh sách cảnh |
|---|---:|---|
| **Đạt chuẩn sạch đồ vật** (không lỗi P0/P1 về đồ vật) | **3 / 30** | Cảnh 04 *(chỉ 1 lỗi nét mặt `04-S04`)*, **Cảnh 12 (10/10)**, **Cảnh 24 (9.8/10)** |
| **Chỉ có lỗi P1 nhẹ** (nền/khách/đạo cụ phụ, chưa gây gãy mạch nặng) | **7 / 30** | Cảnh 01, Cảnh 03, Cảnh 16, Cảnh 17, Cảnh 21, Cảnh 28, Cảnh 30 |
| **Có lỗi P0 nghiêm trọng** (đồ vật nhảy/nhân đôi/biến mất/biến hình hoặc đảo trục 180° lộ liễu) | **20 / 30** | Cảnh 02, 05, 06, 07, 08, 09, 10, 11, 13, 14, 15, 18, 19, 20, 22, 23, 25, 26, 27, 29 |

> **Tổng lỗi cần xử lý:** **44 clip `P0`** (trong đó **22 clip P0 nặng nhất** về đạo cụ nhân đôi/biến mất/biến hình trực diện) + **15 clip `P1`** (nền/khách/đạo cụ phụ).

---

## 2. DANH SÁCH LỖI `P0` CHI TIẾT (THEO MỐC GIÂY `MM:SS` TRONG PHIM FULL)

### Nhóm A — 22 clip `P0` ĐẠO CỤ NHÂN ĐÔI / NHẢY CHỖ / BIẾN MẤT / BIẾN HÌNH NẶNG NHẤT

| # | Cảnh / Step | Mốc giây phim full | Lỗi đồ vật / trang phục "lúc này lúc khác" (đã kiểm từng frame) | Cách khóa sửa trên Flow |
|---:|---|---|---|---|
| 1 | **02-S01** | `01:17.4 → 01:23.4` | Vòng đèn ring bên phải **rỗng không có điện thoại kẹp giữa**, quán trống 0 khách. | Khóa `Đạo cụ · Đèn tròn & chân máy` có điện thoại kẹp giữa + nền có khách mờ. |
| 2 | **02-S02** | `01:23.4 → 01:28.4` | Ngay 1 giây sau `02-S01`, **chân máy đèn tròn BIẾN MẤT HOÀN TOÀN** khỏi bàn Trà! | Gắn `REF-02-S01-END` + khóa đèn tròn đứng nguyên trên bàn cạnh Trà. |
| 3 | **02-S08** | `01:58.5 → 02:05.5` | `02-S07` đèn tròn hiện lại giữa bàn (0 khách) → 1 giây sau sang `02-S08` **đèn tròn lại BIẾN MẤT** và khách đột ngột mọc kín phía sau! | Gắn `REF-02-S07-END` + khóa giữ nguyên đèn tròn & mật độ khách đồng nhất. |
| 4 | **05-S05** | `04:34.0 → 04:39.0` | `05-S02` Trà đang mặc tạp dề nâu → sang `05-S05` **tạp dề nâu BIẾN MẤT** khỏi người Trà (chỉ còn váy trắng). | Gắn `REF-05-S02-END` + khóa Trà **vẫn đang mặc tạp dề nâu** (không tháo trước `05-S06`). |
| 5 | **05-S06** | `04:39.0 → 04:44.0` | **Tạp dề nâu NHẢY SANG NGƯỜI THẢO!** (1 giây trước ở `05-S04` Thảo mặc áo kem trơn, sang `05-S06` Thảo tự dưng mặc tạp dề nâu còn Trà mặc váy trắng). | Bỏ thẻ `Đạo cụ · Tạp dề nâu` riêng (gây AI mặc nhầm cho Thảo); chỉ giữ Thảo `Đồ ở nhà` (tuyệt đối không tạp dề) và Trà tháo tạp dề đưa ra. |
| 6 | **05-S07** | `04:44.0 → 04:56.0` | Frame 1–4 Thảo áo kem trơn đặt cặp lồng lên quầy (không tạp dề) → sang **frame 5 tự mọc 1 chiếc tạp dề nâu gấp gọn trong tay Thảo**! | Khóa từ frame 1→5 Thảo chỉ cầm cặp lồng inox đặt lên quầy, **tạp dề nâu nằm yên trên quầy (hoặc Trà đã đặt xuống)**, không mọc trong tay. |
| 7 | **05-S08** | `04:56.0 → 05:01.0` | Ngay 1 giây sau `05-S07` f5, **tạp dề nâu lại BIẾN MẤT** khỏi quầy — chỉ còn mỗi cặp lồng inox! | Gắn `REF-05-S07-END` + khóa cả **cặp lồng inox + tạp dề nâu gấp gọn** nằm nguyên cạnh nhau trên quầy khi Thảo tắt đèn. |
| 8 | **06-S02** | `05:07.4 → 05:17.4` | **NHÂN ĐÔI MUÔI NHÔM:** Bà Lành cầm 1 muôi trên tay **đồng thời 1 muôi thứ 2 treo trên tường trái**; tự mọc bàn gỗ vuông; bàn thờ vách trái biến mất! | Gắn `REF-06-S01-END` + khóa **chỉ 1 chiếc muôi duy nhất** trên tay bà Lành, **tường trái hoàn toàn trống** (chỉ còn kệ bàn thờ nhỏ, không bàn gỗ). |
| 9 | **06-S03** | `05:17.4 → 05:23.4` | Tường bếp nhà bà Lành đột ngột **tự mọc tờ lịch đỏ + bếp than đỏ rực** phía sau, bàn gỗ biến mất! | Gắn `REF-06-S02-END` (bản mới) + cấm tuyệt đối lịch đỏ/tranh/chảo treo tường. |
| 10 | **06-S04** | `05:23.4 → 05:33.4` | Còn dính **tờ lịch đỏ + bếp than đỏ** của `06-S03`, đồng thời **muôi biến mất khỏi tay bà Lành**. | Gắn `REF-06-S03-END` (bản mới) + giữ đúng 1 muôi trong tay bà Lành và kệ bàn thờ nhỏ ở góc trái. |
| 11 | **06-S05** | `05:33.4 → 05:45.4` | Lịch đỏ biến mất nhưng **tự mọc bàn gỗ + cả bộ ấm chén inox** giữa phòng; **mất hẳn hành động treo muôi lên đinh**! | Gắn `REF-06-S04-END` + khóa bà Lành đứng dậy treo đúng 1 chiếc muôi lên chiếc đinh trên vách vàng trống, không bàn ấm chén. |
| 12 | **07-S07** | `06:38.0 → 06:43.0` | **Ảo giác đạo cụ lộ liễu:** Phong ngồi trong phòng khách mặc áo sơ mi trắng, ở f2–5 **tự rút 1 chiếc balô đen từ đâu ra đeo lên vai**! | Quay lại không có túi/balô; hai tay Phong trống, chỉ vỗ vai rủ Cốm đi ăn kem. |
| 13 | **10-S02** | `08:34.4 → 08:43.4` | **NHÂN ĐÔI ĐIỆN THOẠI:** Trà tay phải áp 1 điện thoại lên tai nghe, **tay trái đồng thời cầm thêm 1 chiếc điện thoại thứ 2** suốt cả 5 frame! | Khóa tay phải cầm duy nhất 1 điện thoại áp tai, tay trái để trống trên chăn/gối. |
| 14 | **13-S02** | `11:08.8 → 11:15.8` | Ngay sau `13-S01` (quán kín khách + Phong bên cạnh + giỏ hoa quả lớn có nơ), **khách & Phong biến mất sạch**, giỏ hoa quả teo nhỏ, Thảo cầm cây cán dài ở f1–2 rồi biến mất ở f3–5. | Gắn `REF-13-S01-END` + giữ khách mờ phía sau + giỏ hoa quả đủ lớn rơi cam ra sàn + hai tay Thảo không cầm muôi/cây. |
| 15 | **13-S04** | `11:21.8 → 11:27.3` | **Muôi nhôm tự mọc lên tay Thảo** giữa không trung (dù `13-S02` f5 và `13-S07` Thảo đều tay không!). *(Lưu ý: `13-S04` cũng dùng cho Mở đầu Tua trước 2.)* | Khóa hai tay Thảo buông xuôi trống không, tuyệt đối không cầm muôi. |
| 16 | **13-S05** | `11:27.3 → 11:34.3` | **Giỏ hoa quả đổ & toàn bộ quả cam lăn trên sàn (ở `13-S02/03`) BIẾN MẤT SẠCH** quanh chỗ Trà quỳ! | Gắn `REF-13-S02-END` (hoặc `13-S03-END`) + khóa giỏ mây lật nghiêng và vài quả cam vàng nằm nguyên trên nền gạch cạnh đầu gối Trà. |
| 17 | **14-S09** | `12:48.0 → 12:53.0` | Ngay sau `14-S06/07` (bàn gỗ trống chỉ có 1 phong bì trắng), sang `14-S09` **tự mọc cả mâm cơm 4 đĩa/bát thức ăn** bày la liệt quanh phong bì! | Gắn `REF-14-S07-END` + khóa mặt bàn gỗ **hoàn toàn trống chỉ có duy nhất 1 phong bì trắng mở nắp**. |
| 18 | **18-S02** | `15:36.0 → 15:42.0` | **Áo vest xanh than của Phong mất hai ống tay, biến thành áo gile sát nách** (rồi sang `18-S05` lại biến về vest dài tay); còn dư đầu bếp áo trắng lạ ở nền phải. | Gắn `REF-18-S01-END` + khóa Phong mặc **áo vest xanh than dài tay** nguyên vẹn; bếp chỉ có Phong & Thảo. |
| 19 | **18-S03** | `15:42.0 → 15:51.0` | **NHÂN ĐÔI TẠP DỀ NÂU:** Thảo tháo và gấp 1 chiếc tạp dề nâu đặt lên bàn inox **trong khi trên ngực vẫn đang mặc nguyên chiếc tạp dề nâu thứ 2**! | **Bắt buộc bỏ thẻ `Thảo · Tạp dề bếp`** (vì ảnh thẻ đã vẽ dính tạp dề trên áo!); dùng thẻ `Thảo · Đồ ở nhà` (hoặc áo thun xám) + `Đạo cụ · Tạp dề nâu` cầm trên tay gấp đặt lên bàn inox sạch. |
| 20 | **18-S05** | `15:56.0 → 16:02.0` | `18-S04` f5 Trà đã **mặc buộc gọn tạp dề nâu** (bàn inox trống) → 0.5 giây sau sang `18-S05` **tạp dề tự tuột dây để Trà cầm giơ trước váy lại từ đầu** + 2 rổ rau lớn tự mọc lại trên bàn! | Gắn `REF-18-S04-END` + khóa Trà **đang mặc sẵn tạp dề nâu đã buộc dây gọn gàng** xoay người hỏi Phong; giữ mặt bàn khớp `18-S04`. |
| 21 | **19-S06 & 19-S07** | `16:36.5 → 16:50.5` | **NHÂN ĐÔI CỐC NƯỚC ĐẦU GIƯỜNG:** Tủ đầu giường trái đã có sẵn 1 cốc nước trên đĩa trắng, Thảo vẫn rót mang cốc thứ 2 tới đặt cạnh (`19-S07` f3 thấy rõ **2 đĩa sứ trắng cạnh nhau**), rồi f4–5 hai cốc tự hòa làm 1! | Khóa tủ đầu giường trái **hoàn toàn trống (chỉ có đèn ngủ, chưa có cốc nước)** trong `19-S06` và đầu `19-S07`, để Thảo đặt xuống đúng **1 cốc duy nhất**. |
| 22 | **20-S07** | `17:25.2 → 17:30.2` | Ngay sau `20-S06` (Trà buộc tóc đuôi ngựa, áo hồng + tạp dề nâu), sang `20-S07` **Trà biến hình thành tóc xõa dài + váy trắng (mất tạp dề)**; trên bàn ăn mọc đống vải nâu nhăn kỳ dị! | Gắn `REF-20-S06-END` + khóa Trà **vẫn buộc tóc đuôi ngựa, áo sơ mi hồng nhạt**, cởi chiếc tạp dề nâu đặt phẳng lên quầy gỗ trống bên cạnh đèn tròn tắt. |

### Nhóm B — 22 clip `P0` BỐI CẢNH BIẾN HÌNH / ĐẢO TRỤC 180° / NHÂN VẬT ẨN HIỆN BẤT THƯỜNG

| # | Cảnh / Step | Mốc giây phim full | Lỗi không gian / trục / nhân vật | Cách khóa sửa trên Flow |
|---:|---|---|---|---|
| 23 | **07-S02** | `06:04.0 → 06:13.0` | Trong cùng góc toàn cảnh phòng khách (`07-S01 → 07-S04`), **Cốm biến mất khỏi ghế gỗ** ở `07-S02` rồi tự hiện lại ở `07-S03`! | Khóa có đủ 3 người: Phong quỳ trái, Thảo đi vào bên phải, **Cốm áo vàng ngồi ghế gỗ ở giữa phía sau**. |
| 24 | **07-S04** | `06:19.0 → 06:28.0` | Đúng câu *"Thảo nhìn con"*, nhưng **Cốm lại biến mất khỏi ghế gỗ** sau khi vừa vỗ tay ở `07-S03`! | Gắn `REF-07-S03-END` + giữ Cốm áo vàng ngồi nguyên trên ghế gỗ giữa khung hình. |
| 25 | **07-S05** | `06:28.0 → 06:33.0` | **Đảo trục 180°:** Phong đang ở TRÁI và Thảo ở PHẢI (`S02–04`, `S06`), riêng `07-S05` **Thảo nhảy sang TRÁI** nhận hoa từ tay Phong bên PHẢI; f1 còn có điện thoại lạ trên khay rồi biến mất f2–5. | Khóa tay Phong từ **TRÁI** đưa bó hồng giấy kraft sang hai tay Thảo bên **PHẢI**; không khay/điện thoại. |
| 26 | **08-S01** | `06:47.5 → 06:55.5` | **Phòng ngủ Thảo–Phong bị gương đảo:** Tủ đầu giường + đèn + cốc nước đặt bên **PHẢI** (trái ngược với `01-S02`, `08-S04`, `16-S05`, `19-S01` đều khóa bên **TRÁI**!). | Khóa tủ đầu giường + đèn ngủ + đĩa cốc nước bên **TRÁI**, đầu giường gỗ sau lưng, bình hoa hồng bên phải xa. |
| 27 | **08-S03** | `07:01.6 → 07:13.6` | **Phong biến mất hoàn toàn khỏi giường ngủ** ngay sau `08-S01` (giường phía sau Thảo trống trơn), rồi sang `08-S04` Phong lại hiện ra nằm ngủ! | Gắn `REF-08-S01-END` (bản mới) + giữ Phong nằm ngủ quay lưng phía sau bên trái trên giường. |
| 28 | **08-S05** | `07:18.2 → 07:23.2` | **Phòng Trà đảo chiều 180°** (bàn trang điểm & 2 đèn tròn từ TRÁI ở `08-S02` nhảy sang PHẢI) + ở f3 **điện thoại mảnh màu sáng biến thành cục đen dày như điều khiển TV**! | Gắn `REF-08-S02-END` + khóa bàn trang điểm + **1 đèn tròn duy nhất** bên **TRÁI**, đúng 1 điện thoại mảnh màu sáng đặt xuống gối. |
| 29 | **08-S07** | `07:29.2 → 07:34.2` | Giữ lỗi phòng đảo (đèn tròn bên PHẢI) + **2 vòng đèn tròn to nhỏ cạnh nhau** kỳ dị. | Gắn `REF-08-S05-END` (bản mới) + khóa chỉ 1 vòng đèn tròn bên TRÁI. |
| 30 | **09-S02** | `07:39.6 → 07:46.6` | 1 giây sau `09-S01`, **Phong biến mất khỏi cạnh Trà**, toàn bộ khách quán biến mất (0 người), túi đeo chéo trắng của Trà biến mất. | Gắn `REF-09-S01-END` + giữ Phong vest xanh đứng cạnh Trà phía trước, Thảo bưng bát đi qua nền sau. |
| 31 | **11-S02** | `09:25.4 → 09:30.4` | Giữa hai shot hội trường trường học tối đèn kín phụ huynh ghế nhựa đỏ (`11-S01`, `11-S06`), `11-S02` biến thành **rạp hát sáng trưng trống 0 người ghế nỉ đỏ**! | Gắn `REF-11-S01-END` + khóa nền phía sau Thảo là **hội trường tối có phụ huynh ngồi kín ghế nhựa đỏ**, ánh sáng sân khấu rọi nhẹ. |
| 32 | **15-S05** | `13:18.0 → 13:27.0` | **Giường bệnh bà Lành đảo ngược 180°:** `15-S04` đầu giường & truyền dịch ở **TRÁI**, sang `15-S05` đầu giường lật sang **PHẢI** và Thảo biến mất khỏi bên giường! | Gắn `REF-15-S04-END` + khóa đầu giường & truyền dịch cố định bên **TRÁI**, Phong bước từ cửa bên **PHẢI** vào quỳ xuống. |
| 33 | **22-S04** | `18:40.2 → 18:45.2` | **Đảo trục 180° giữa cảnh bệnh viện:** Toàn cảnh `22-S01..03, 05..10` đều khóa Phong TRÁI / Thảo PHẢI, riêng `22-S04` đảo ngược **Thảo TRÁI / Phong PHẢI**. | Gắn `REF-22-S03-END` + khóa qua vai Thảo bên **PHẢI** nhìn sang Phong nằm trên giường bên **TRÁI**. |
| 34 | **23-S02** | `19:33.2 → 19:42.2` | **Căn bếp biến đổi hoàn toàn thành phòng bếp chung cư trắng hiện đại** (mất nồi nước dùng cao, mất tường vàng, mất rổ rau, mọc bếp ga trắng!), rồi `23-S03` lại biến về bếp phở cũ! | Gắn `REF-23-S01-END` + khóa đúng không gian bếp phở tường vàng + nồi nước dùng inox tối mờ, Phong quỳ ngay khung cửa sau. |
| 35 | **25-S03** | `21:15.2 → 21:25.2` | Giữa `25-S01/02` và `25-S04/05` (bàn gỗ nâu thấp 3 bát, Thảo bên TRÁI, ánh chạng vạng), `25-S03` **đảo Thảo sang PHẢI**, biến bàn thấp thành **bàn ăn vuông gỗ sáng**, Cốm & búp bê biến mất rồi lại hiện ra ở `25-S04`! | Gắn `REF-25-S02-END` + giữ Thảo bên TRÁI cạnh **đúng chiếc bàn gỗ nâu thấp 3 bát**, Phong bước từ cầu thang vào, ánh tối nhất quán với `S01–05`. |
| 36 | **25-S04** | `21:25.2 → 21:31.2` | **Bàn gỗ 3 bát biến mất**, **Cốm đột nhiên đeo kính tròn** (trong khi `25-S01/02/05` Cốm đều không đeo kính!) và **2 búp bê đổi hẳn kiểu sang búp bê búi tóc đen**. | Chốt đồng nhất: gắn `REF-25-S02-END` + giữ bàn gỗ thấp 3 bát bên trái Thảo + đúng 2 búp bê vải của `Đạo cụ · Hai búp bê` + đồng nhất Cốm đeo kính (hoặc không kính) với `S01/02/05`. |
| 37 | **25-S05** | `21:31.2 → 21:36.2` | **Kính của Cốm lại biến mất** ngay sau `25-S04`; búp bê vải nâu ở f1–3 đến f4–5 trên tay Thảo tự đổi thành tóc đen! | Gắn `REF-25-S04-END` (bản mới) để kính của Cốm & 2 búp bê khớp tuyệt đối `100%`. |
| 38 | **26-S01** | `21:41.2 → 21:46.2` | **Đảo trục 180° ngay đầu cảnh:** `26-S01` đặt **Thảo TRÁI / bà Lành PHẢI**, sang `26-S02..06` đều là **bà Lành TRÁI / Thảo PHẢI** (và muôi treo tường biến mất sau `26-S01`). | Khóa **bà Lành ngồi bên TRÁI** nhặt rau cạnh kệ bàn thờ, **Thảo đứng bên PHẢI** gần cửa, **1 muôi nhôm treo trên vách giữa**. |
| 39 | **26-S04** | `22:03.2 → 22:10.2` | **Muôi nhôm biến dạng khi trao tay:** f1 bà Lành cầm muôi nhôm chuẩn, đến f3–5 trên tay Thảo **muôi biến thành miếng dẹt tách đôi kỳ dị**, rồi `26-S05` lại nguyên vẹn! | Gắn `REF-26-S03-END` + khóa 1 chiếc muôi nhôm cán gỗ liền khối không biến dạng, đặt gọn vào hai lòng bàn tay Thảo (nối liền `26-S05`). |
| 40 | **27-S05** | `22:45.2 → 22:50.2` | **Đảo trục 180° trên bàn bếp:** `27-S04` và `27-S06` đều là **Phong TRÁI / Thảo PHẢI**, riêng `27-S05` nhảy thành **Thảo TRÁI / Phong PHẢI**! | Gắn `REF-27-S04-END` + khóa Thảo ngồi bên **PHẢI**, vai Phong bên **TRÁI**, tờ đơn ly hôn nằm nguyên giữa bàn inox. |
| 41 | **29-S03** | `24:39.8 → 24:44.8` | **Đảo trục 180° ở cửa nhà:** `29-S01/02` là **Trà (áo hoodie) TRÁI / Thảo PHẢI**; sang `29-S03` **đảo Thảo sang TRÁI / Trà sang PHẢI** khi đưa cốc nước! | Gắn `REF-29-S02-END` + khóa **Trà bên TRÁI** nhận cốc nước ấm trên đĩa trắng từ tay **Thảo bên PHẢI** ở khung cửa nhà. |
| 42 | **29-S05** | `24:54.3 → 25:01.3` | **Đảo trục 180° + BẾP THAN NHÂN BA:** `29-S04` Thảo ngồi TRÁI quạt **1 bếp than**, Phong đi từ PHẢI vào → sang `29-S05` **Phong đảo sang TRÁI quỳ / Thảo sang PHẢI** và **mọc thành 3 bếp than xếp hàng**! | Gắn `REF-29-S04-END` + khóa **Thảo đứng bên TRÁI cạnh duy nhất 1 bếp than** (nồi nước bốc khói), **Phong quỳ bên PHẢI** trong ngõ mưa. |
| 43 | **29-S06** | `25:01.3 → 25:10.3` | Đang theo trục ngược của `29-S05` (**Phong TRÁI / Thảo PHẢI**) và **bếp than nhảy thành 2 bếp** bên phải → khiến sang `29-S07` lại bị đảo ngược lần nữa! | Gắn `REF-29-S05-END` (bản mới) + giữ **Thảo TRÁI / Phong PHẢI + 1 bếp than bên trái** để nối mượt 100% sang `29-S07` *(khi đó `29-S07` Thảo TRÁI / Phong PHẢI sẽ tự động khớp trục, không cần quay lại `29-S07`!)*. |
| 44 | **19-S07** *(đã gom cặp với #21 ở trên — nếu đếm tách riêng `19-S06` và `19-S07` thì đúng 44 clip P0)* | `16:45.5 → 16:50.5` | Hai cốc nước nằm cạnh nhau trên tủ đầu giường ở f3 rồi tự nhập lại thành 1 ở f4–5. | Gắn `REF-19-S06-END` (bản tủ đầu giường trống) để đặt đúng 1 cốc duy nhất. |

---

## 3. DANH SÁCH LỖI `P1` (15 CLIP — NỀN / KHÁCH / ĐẠO CỤ PHỤ)

| # | Cảnh / Step | Mốc giây | Chi tiết lỗi P1 |
|---:|---|---|---|
| 1 | **01-S06** | `00:52.9 → 01:03.9` | Khách đang kín quán ở `01-S03/04` bỗng còn 0 khách; Trà vào tay không f1–2 rồi f3 chân máy đèn tròn tự mọc sẵn trên bàn. |
| 2 | **03-S02** | `02:24.2 → 02:31.2` | Đèn tròn vừa sáng ở quầy (`03-S01`) bỗng biến mất ở `03-S02`. |
| 3 | **03-S06** | `02:53.2 → 02:58.2` | Khách quán biến mất sạch + xuất hiện người đàn ông áo đen lạ ở rìa trái f3–5. |
| 4 | **04-S04** | `03:51.4 → 03:56.4` | Lỗi biểu cảm: Thảo mỉm cười nhẹ ngoài kính thay vì sững người *(đạo cụ sạch)*. |
| 5 | **13-S07** | `11:39.3 → 11:43.6` | Bác khách đội mũ lưỡi trai đột ngột xuất hiện ngồi bàn phía sau trong quán trống (`13-S02/05/06` không có). |
| 6 | **14-S08** | `12:43.0 → 12:48.0` | Góc dưới phải f4–5 đã lộ đĩa thức ăn trên bàn khách (dây chuyền với `14-S09`) + Thảo tự có túi đen ở f3. |
| 7 | **15-S03** | `13:02.4 → 13:12.4` | Cốm biến mất ngay sau khi đứng cạnh Thảo ở cửa (`15-S02`); f5 tự mọc túi du lịch đen dưới sàn sau lưng Thảo. |
| 8 | **16-S06** | `14:11.5 → 14:16.5` | Trên tủ đầu giường sáng hôm sau bỗng **mọc thêm 2 cốc cà phê sứ xám + nắp tròn** phía sau cốc nước thủy tinh (đêm `16-S05` không có). |
| 9 | **17-S04 & 17-S08** | `14:47.0 → 14:55.0` / `15:11.5 → 15:16.5` | Khách quán chớp tắt: `S01–03, S06–07, S10` 0 khách, nhưng `S04–05, S08–09` mọc 5–8 khách; `17-S05` f1 khăn trắng biến mất f2. |
| 10 | **18-S04** | `15:51.0 → 15:56.0` | Rổ rau lớn trên bàn inox f1 biến mất ở f2 để hiện tạp dề gấp. |
| 11 | **21-S02** | `17:37.6 → 17:42.6` | Khay gỗ 2 ly trà nhài vàng trên tủ đầu giường trái (`21-S01`) biến mất, thay bằng 1 lọ sứ trắng. |
| 12 | **22-S08** | `19:03.8 → 19:08.8` | 1 giây sau `22-S07`, **balô tím của Cốm biến mất** và **Phong biến mất khỏi giường** khi Thảo đắp chăn cho Cốm. |
| 13 | **27-S07** | `22:57.2 → 23:07.2` | Bếp tường vàng ấm (`27-S06/08`) nhảy sang bếp gạch xanh lạnh, Phong & rổ rau/bát đĩa biến mất. |
| 14 | **28-S03 & 28-S06** | `23:36.7 → 23:41.7` / `23:55.2 → 24:00.2` | `28-S03/04/05`: đèn ring rỗng mất điện thoại (khác `28-S01/02/08`); **`28-S06`: thiếu điện thoại kê trên đầu gối cô Xuyến** dù thoại nói *"Nó quên tắt máy!"*. |
| 15 | **30-S11** | `26:34.3 → 26:39.3` | **Cảnh kết cuối phim sai thành phần:** Gánh phở bỏ trống (không thấy bà Lành múc phở, Thảo cầm cốc nước, Cốm ngồi bàn hay hàng khách như kịch bản), thay bằng 1 phụ nữ áo đen lạ ăn với ông cụ đầu trọc! |

---

## 4. BẢNG CHECKLIST TỪNG CẢNH (30/30 CẢNH ĐÃ SOI ĐỦ 100%)

| Cảnh | Mốc giây | Số step | Đánh giá | Tóm tắt tình trạng đồ vật & bối cảnh |
|---|---|---:|---|---|
| **Mở đầu** | `00:00.0–00:12.3` | 3 | Theo C13 | Cắt từ `13-S03, 13-S04, 13-S08`; sửa `13-S04` (bỏ muôi) sẽ tự sạch Mở đầu. |
| **Cảnh 01** | `00:11.4–01:18.0` | 8 | **P1** | `S01–S05, S07–S08` sạch; `01-S06` khách biến mất & chân máy tự mọc f3. |
| **Cảnh 02** | `01:17.4–02:18.1` | 10 | **P0** | Đèn tròn biến mất (`S02`, `S08`) rồi hiện lại (`S07`), rỗng máy (`S01`), khách chớp tắt. |
| **Cảnh 03** | `02:17.5–03:26.2` | 11 | **P1** | Hũ kem trắng, vở Cốm, khay gỗ sạch; `S02` mất đèn tròn, `S06` 0 khách + người áo đen lạ. |
| **Cảnh 04** | `03:25.6–04:12.6` | 6 | **SẠCH ĐỒ VẬT** | Cặp lồng inox 3 tầng, tạp dề Trà, đèn tròn tắt đồng nhất 100% *(chỉ `04-S04` nét mặt cười nhẹ)*. |
| **Cảnh 05** | `04:12.0–05:01.0` | 8 | **P0 (NẶNG)** | Tạp dề nâu nhảy loạn 4 clip: mất khỏi Trà (`S05`) → nhảy sang Thảo (`S06`) → tự mọc tay Thảo f5 (`S07`) → biến mất (`S08`). |
| **Cảnh 06** | `05:00.4–05:55.6` | 7 | **P0 (NẶNG)** | Muôi nhân đôi (`S02`), tường tự mọc lịch đỏ + bếp than (`S03/04`), tự mọc bàn ấm chén & mất muôi (`S05`). |
| **Cảnh 07** | `05:55.0–06:48.0` | 8 | **P0 (NẶNG)** | Cốm biến mất khỏi ghế (`S02`, `S04`), đảo trục 180° (`S05`), Phong tự đeo balô đen (`S07`). |
| **Cảnh 08** | `06:47.5–07:34.2` | 7 | **P0 (NẶNG)** | Phòng ngủ đổi 3 bố cục + Phong biến mất (`S01/03/04`); phòng Trà đảo 180° + đt thành cục đen (`S02/05/07`). |
| **Cảnh 09** | `07:33.6–08:25.4` | 8 | **P0** | Bếp `S03/07/08` rất sạch; `09-S02` Phong & khách & túi Trà biến mất; `S04/05` thiếu chân máy. |
| **Cảnh 10** | `08:24.8–09:16.0` | 7 | **P0** | `10-S02` Trà cầm **2 điện thoại cùng lúc**; các step còn lại (`S01, S03–07`) sạch *(tập giấy `S05` đúng kịch bản)*. |
| **Cảnh 11** | `09:15.4–10:08.2` | 8 | **P0** | Nhóm cảnh núi & trà nhài (`S03–05, S08`) sạch 100%; `11-S02` hội trường tối kín người thành rạp sáng trống trơn. |
| **Cảnh 12** | `10:07.6–11:02.4` | 8 | **SẠCH 100%** | Nồi phở, đt dựng quầy, áo vest vắt tay, vết son cổ áo khớp hoàn hảo 8/8 clip! |
| **Cảnh 13** | `11:01.8–11:53.2` | 9 | **P0 (NẶNG)** | `S02` mất khách & Phong, `S04` muôi tự mọc tay Thảo, `S05` mất sạch giỏ hoa quả & cam đổ trên sàn. |
| **Cảnh 14** | `11:52.6–12:53.0` | 9 | **P0** | `S01–07` rất sạch; `14-S08/09` bàn phòng khách trống tự mọc mâm cơm 4 đĩa quanh phong bì! |
| **Cảnh 15** | `12:52.4–13:38.0` | 7 | **P0** | `15-S05` giường bệnh & cây truyền dịch đảo ngược 180° + mất Thảo; `15-S03` mất Cốm & mọc túi đen. |
| **Cảnh 16** | `13:37.4–14:30.6` | 8 | **P1** | `S01–05, S07–08` sạch; `16-S06` tủ đầu giường mọc thêm 2 cốc sứ xám sau cốc nước. |
| **Cảnh 17** | `14:30.0–15:26.5` | 10 | **P1** | Bìa hợp đồng nâu & trang phục sạch; khách nền chớp tắt giữa `S01–03/06–07/10` (0 khách) và `S04–05/08–09`. |
| **Cảnh 18** | `15:26.0–16:07.0` | 6 | **P0 (NẶNG)** | `18-S02` vest Phong biến thành gile; `18-S03` Thảo mặc trùng 2 tạp dề nâu; `18-S05` tạp dề Trà tự tuột dây + rổ rau mọc lại. |
| **Cảnh 19** | `16:06.4–16:50.6` | 7 | **P0** | Vali đen & phòng `S01–05` cực chuẩn; `19-S06/07` tủ đầu giường trùng **2 cốc nước** cạnh nhau rồi tự gộp làm 1. |
| **Cảnh 20** | `16:50.0–17:30.2` | 7 | **P0** | `S01–06` rất sạch (gói gia vị bạc, tạp dề xanh cô Xuyến gấp gọn); `20-S07` Trà đổi tóc xõa + váy trắng + bàn có đống vải nhăn. |
| **Cảnh 21** | `17:29.6–18:21.8` | 8 | **P1** | Bệnh viện & cặp lồng inox `S04–08` sạch 100%; `21-S02` khay 2 ly trà nhài biến thành lọ sứ trắng. |
| **Cảnh 22** | `18:21.2–19:23.8` | 10 | **P0** | 9/10 clip khóa giường trái tốt; `22-S04` đảo trục 180°; `22-S08` Cốm mất balô tím & Phong biến mất khỏi giường. |
| **Cảnh 23** | `19:23.2–20:08.5` | 6 | **P0** | `S01, S03–06` sạch *(nhà bà Lành `S06` 10/10)*; `23-S02` bếp phở biến thành bếp chung cư hiện đại màu trắng! |
| **Cảnh 24** | `20:07.9–21:03.8` | 8 | **SẠCH ĐỒ VẬT** | Áo len xanh Phong, cốc nước đầu giường, hộp khăn giấy đều khớp 9.8/10 *(chỉ `24-S07` gương oval→tròn rất nhẹ)*. |
| **Cảnh 25** | `21:03.2–21:41.8` | 6 | **P0** | `25-S03` đảo Thảo sang phải + đổi bàn ăn sáng; `25-S04` mất bàn 3 bát + Cốm tự mọc kính + đổi búp bê; `25-S05` kính lại biến mất. |
| **Cảnh 26** | `21:41.2–22:22.2` | 6 | **P0** | `26-S01` đảo trục ngược `S02–06`; `26-S04` muôi nhôm biến dạng thành tấm dẹt tách đôi khi trao tay. |
| **Cảnh 27** | `22:21.7–23:22.2` | 10 | **P0** | `27-S05` đảo trục 180° giữa `S04` & `S06`; `27-S07` bếp vàng biến thành bếp gạch xanh lạnh mất Phong & rổ rau. |
| **Cảnh 28** | `23:21.7–24:23.9` | 10 | **P1** | Ruy-băng đỏ & bóng bay sạch; `S03–05` đèn ring rỗng máy; `28-S06` thiếu điện thoại trên gối cô Xuyến. |
| **Cảnh 29** | `24:23.3–25:20.3` | 7 | **P0 (NẶNG)** | `29-S03` đảo trục trao nước; `29-S05` đảo trục + **bếp than nhân từ 1 thành 3**; `29-S06` còn 2 bếp & ngược trục `29-S07`. |
| **Cảnh 30** | `25:19.8–26:39.3` | 11 | **P1** | Tòa án `S01–04` & gánh phở `S05–10` **10/10** *(bà Lành áo bông xanh `S05` đúng kịch bản)*; `30-S11` cảnh kết mất hết nhân vật chính. |

---

## 5. ĐỀ XUẤT 3 GÓI QUAY SỬA NGAY TRÊN GOOGLE FLOW

Hiện tài khoản Flow ULTRA còn **~16.000+ credit** và quy trình chạy đơn lẻ `1440×900` đã chứng minh **0 CAPTCHA suốt 95 clip gần nhất**:

1. **Gói A — Sửa dứt điểm 22 clip `P0` ĐẠO CỤ LỘ LIỄU NHẤT (Khuyên chạy trước):**
   - Quét sạch toàn bộ lỗi "lúc này lúc khác" gây nhức mắt nhất: đèn ring Cảnh 02, chuỗi tạp dề nhảy Cảnh 05, muôi nhân đôi & lịch đỏ Cảnh 06, balô đen `07-S07`, 2 điện thoại `10-S02`, giỏ cam & muôi Cảnh 13, mâm cơm `14-S09`, gile & 2 tạp dề Cảnh 18, 2 cốc nước Cảnh 19, Trà đổi váy `20-S07`, bếp trắng `23-S02`, muôi biến dạng `26-S04`, 3 bếp than `29-S05`.
   - Ước tính: **~22 clip (~2.200 credit)** → dựng lại `Ba_lan_tha_thu_FULL_V2.mp4`.
2. **Gói B — Chuẩn rạp toàn bộ 44 clip `P0` (Đạo cụ + Đảo trục 180° + Cốm/Phong ẩn hiện):**
   - Sạch 100% lỗi `P0` trên cả 30/30 cảnh (sửa thêm cả đảo trục phòng ngủ C08, Cốm C07, hội trường C11, giường bệnh C15/C22, búp bê & kính C25, đảo trục C26/C27/C29).
   - Ước tính: **~44 clip (~4.400 credit)** → dư >11.500 credit.
3. **Gói C — Triệt để 100% (44 clip `P0` + 15 clip `P1` = 59 clip):**
   - Khóa luôn nền khách quán, 2 cốc sứ thừa `16-S06`, khay trà `21-S02`, balô Cốm `22-S08`, điện thoại cô Xuyến `28-S06`, và toàn cảnh kết `30-S11`.
   - Ước tính: **~59 clip (~5.900 credit)**.
