# KIỂM TOÁN ĐẠO CỤ & ĐỒ VẬT TỪNG KHUNG HÌNH — `MON_QUA_KY_NIEM_full_V8.mp4`

> **Phạm vi kiểm tra:** Toàn bộ **17 cảnh / 165 clip / 24:15.21** của bản master [`MON_QUA_KY_NIEM_full_V8.mp4`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full_V8.mp4), trích xuất **6 khung hình/clip (~990 khung hình)** trực tiếp từ video đã xuất bản thành 17 bảng kiểm chứng tại [`_v8_qc/prop_audit/`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/).
>
> **Tiêu chuẩn soi:** Không nương tay — kiểm tra từng **đạo cụ cốt truyện** (đồng hồ, hộp nhung, hóa đơn, phong bì trắng, phong bì đỏ, bìa hồ sơ đen, điện thoại, mô hình nhà, hộp quà, hộp cơm) **LẪN** **đồ vật nền/nội thất** (đĩa, ly nước cam, chảo, ấm/tách trà, nến bàn tiệc, đèn mây treo trần, ghế quầy bar, ngăn kéo, tô trái cây, đèn mặt trăng, đầu giường, tủ sách, tranh treo tường, bục phát biểu, micro, kính đeo mắt).

---

## 1. TỔNG QUAN KẾT QUẢ KIỂM TOÁN (KHÔNG TÔ HỒNG)

Dù bản **V8** đã rất sạch về mặt kỹ thuật (`drift = 0.0000s`, `-16.16 LUFS`, `0` lỗi decode/màn đen/đứng hình, 100% giọng Nam) và đã khóa tốt nhiều mạch chính (như điện thoại Vy ở `S05-C04..07`, đồng hồ tay trái Minh ở `S14-C06/07 → S15-C06`, hộp quà ngoài hiên ở `S17-C05..07`, mạch xé phong bì đỏ ở `S16`), **khi soi khắt khe từng món đồ vật trong khung hình ở từng frame**, bản V8 vẫn còn **nhiều lỗi đồ vật "lúc có lúc không / lúc to lúc nhỏ / nhảy số lượng" rất rõ**:

| Mức độ | Số lượng lỗi | Định nghĩa |
|---|---:|---|
| **Mức 0 — NẶNG** | **12 cụm lỗi** | Đồ vật hoặc đạo cụ quan trọng **biến mất hoàn toàn / tự mọc ra vô lý / "ping-pong" qua lại giữa các cú cắt liền kề**, hoặc đổi hẳn nội thất/kết cấu ngay trong cùng 1 cảnh. |
| **Mức 1 — RÕ** | **14 lỗi** | Đồ vật đổi kích thước, đổi tay/cổ tay đeo, đổi dây đeo, đổi tranh nền/kệ sau lưng, hoặc nhảy vị trí giữa 2 clip sát nhau mà người xem chú ý sẽ nhận ra ngay. |
| **Mức 2 — TIỂU TIẾT** | **9 lỗi** | Chi tiết nhỏ (góc xoay phong bì, màu/ánh sáng phụ, bím tóc bé Ly, hướng cánh cửa ép tường...) không phá mạch nhưng có chênh khi soi từng frame. |

### Nguyên nhân gốc rễ (vì sao đồ vật cứ lúc có lúc không?)
Hầu hết các lỗi Mức 0 đều đến từ **1 quy luật duy nhất**: trộn lẫn **clip giữ lại từ V1/V3** với **clip dựng mới bằng Google Flow ở V4/V5/V6/V8** trong cùng một cảnh mà không chốt cứng **danh sách đồ vật cố định (Prop Lock Inventory)** trên bàn/trần/nền của từng góc máy:
- **Biệt thự (S02, S03, S05, S12, S17):** Clip cũ dùng **đảo bếp có 3–4 ghế bar + 3 đèn mây**, còn clip Flow mới dùng **đảo đá phẳng không ghế bar + 4 (hoặc 6!) đèn mây + ngăn kéo/tô trái cây khác nhau**.
- **Phòng ngủ bé Ly (S09):** `C01–C05` (V5) dùng đầu giường song gỗ trắng + chăn kem; `C06–C08` (V1) mất đầu giường, đổi tủ sách 3 tầng/rèm/màn voan.
- **Xưởng kiến trúc (S06, S11):** Trộn 2 bộ nền khác nhau (tường kem + 2 đèn tuýp trần vs kệ gỗ tối + mô hình nhỏ) và 3 kiểu mô hình nhà trắng khác nhau.

---

## 2. BẢNG TÓM TẮT 12 LỖI MỨC 0 (NẶNG NHẤT) THEO MỐC GIÂY

| # | Cảnh & Clip | Mốc giây V8 | Đồ vật bị lỗi | Mô tả chính xác từng frame |
|---:|---|---|---|---|
| **1** | **S02** (`C01→C10`) | `00:48.59 → 01:34.47` | Hộp cơm trắng, chảo đen, **3 ly nước cam**, ghế bar, số đèn mây | `C01–C02` có hộp cơm trắng + chảo đen + 4 đèn → `C03` hộp cơm & chảo **biến mất**, đèn còn 3, mọc 1 ghế bar lẻ → `C04` **3 ly nước cam + tô nhỏ tự mọc ra**, đèn nhảy về 4 → `C05/C07` **3 ly nước cam lại biến mất sạch** → `C08` mọc lại 1 ly cam + cốc trắng → `C09` lại biến mất, ghế bar lẻ quay lại → `C10` đổi thành **2 đĩa + 2 ly nước lọc**, đèn còn 2. |
| **2** | **S03** (`C01→C08`) | `01:44.07 → 02:44.07` | 4 ghế bar, số đèn mây, **túi boutique / hóa đơn**, ngăn kéo, **điện thoại đen** | `C01` đảo trống trơn + **4 ghế bar + 3 đèn** → `C02` **4 ghế bar biến mất**, đèn thành 4, giấy nằm thẳng trên bàn (không có túi mua sắm) → `C06→C07` giấy trên mặt đảo liền khối biến mất còn **ngăn kéo trắng đã mở sẵn** → `C08` **4 ghế bar mọc lại**, đèn về 3, và **điện thoại đen tự mọc trên mặt đảo trống**. |
| **3** | **S04** (`C06, C11, C13, C15`) | `03:41.57 → 05:10.77` | **Nến bàn ăn, đĩa đồ ăn, khăn ăn trắng** | Nến nhảy liên tục: nến thấp (`C01–05, C08, C10, C15`) ↔ **2 nến trắng cao to + đĩa đồ ăn đầy** (`C06`) ↔ **chùm 4–5 nến cao** (`C11`) ↔ **`C13` (`04:44.77–04:52.77`) toàn bộ đĩa thức ăn, chai rượu & khách biến mất sạch thành bàn trống trơn** chỉ có 2 nến cao + 2 ly rượu + **khăn ăn trắng tự mọc trên đùi Minh**. |
| **4** | **S05** (`C01→C02→C06→C07`) | `05:10.38 → 06:14.38` | **Điện thoại Vy**, 4 ghế bar, số đèn mây | `C01` mặt đảo sáng rõ nhưng **hoàn toàn không có điện thoại** + có **4 ghế bar + 3 đèn** → `C02` **4 ghế bar biến mất**, đèn thành 4, **điện thoại phát sáng xanh tự xuất hiện giữa đảo** → `C06` **ghế bar gỗ lại mọc sau lưng Vy** → `C07` **lại biến mất sạch**. |
| **5** | **S06** (`C01→C04→C07`) | `06:33.88 → 07:17.83` | **Mô hình ngôi nhà trắng**, giấy vẽ + bút chì | `C02` mô hình nhà mái dốc to đặt bên trái bàn → **`C03` (`06:42.04–06:52.04`) cả mô hình ngôi nhà BIẾN MẤT HOÀN TOÀN**, thay bằng tờ giấy vẽ trắng + bút chì + 3 cuộn bản vẽ → `C04` giấy & bút chì biến mất, mô hình nhà to lại hiện về → `C07` biến thành **mẫu biệt thự mái bằng dài khác hẳn** nằm bên phải bàn. |
| **6** | **S08** (`C11→C12→C14`) | `10:47.14 → 11:15.14` | **Ấm trà sứ trắng & 2 tách trà** | `C02, C05, C08, C11` luôn có ấm trà trắng + 2 tách trà trên bàn sắt → **`C12` (`10:47.14–10:57.14`) cả ấm trà lẫn 2 tách trà BIẾN MẤT SẠCH** khỏi bàn khi hai người nắm tay → `C14` (`11:05.14`) **ấm trà + 2 tách trà lại tự mọc lại y nguyên**. |
| **7** | **S09** (`C04→C08`) | `11:52.74 → 12:28.74` | **Đèn mặt trăng**, đầu giường song trắng, chăn kem, tủ sách 3 tầng, màn voan | `C01–C04` đầu giường song gỗ trắng + chăn kem + đèn mặt trăng cỡ vừa + cửa gỗ tối trái → `C05` **đèn phình gần gấp đôi**, đầu giường xoay 90° sang phải → `C06` **đầu giường song trắng & chăn kem BIẾN MẤT**, mọc **tủ sách trắng 3 tầng đầy đồ chơi** thay chỗ cửa gỗ, gối sao → `C07` tủ sách biến mất, đèn lại phình to chân chữ X → `C08` mọc **màn voan trùm giường + tranh dán tường**, đèn thu nhỏ. |
| **8** | **S11** (`C02→C13`) | `14:57.34 → 15:52.63` | **Cặp kính của Khang**, bìa hồ sơ đen, vị trí phong bì đỏ | **Kính cận:** Toàn bộ `C01–C08, C10–C13` Khang không đeo kính, duy nhất **`C09` (`15:24.63–15:32.63`) Khang bỗng đeo kính cận gọng chữ nhật** (giống hệt luật sư Tuấn S07!) rồi `C10` kính biến mất! **Bìa hồ sơ đen:** Có ở `C02, C05` → biến mất `C06, C07` → hiện lại `C08` → biến mất sạch `C10–C13`. **Phong bì đỏ:** Cuối `C08` nằm phẳng trên bàn → đầu `C10` nhảy lên tay Minh → đầu `C11` lại nằm phẳng trên bàn. |
| **9** | **S12** (`C06→C09`) | `16:50.17 → 17:25.05` | **Tô trái cây cam/vàng**, 4 ghế bar, bàn ăn, ngăn kéo trắng | `C01–C06` mặt đảo trống trơn + 4 ghế bar + bàn ăn → `C07` ghế bar & bàn ăn biến mất, đảo thành khối đá liền không ngăn kéo (3 đèn nhỏ) → **`C08–C09` (`17:08.17–17:25.05`) đột ngột mọc ra 1 tô trái cây màu cam/vàng trên mặt đảo** + hệ ngăn kéo trắng + 4 đèn mây to treo thấp. |
| **10** | **S14** (`C05→C06`) | `19:00.20 → 19:20.20` | **Hộp nhung đen đựng đồng hồ**, phông rèm sân khấu | Cuối `C05` (`19:10.20`) Vy đang cầm **hộp nhung đen vuông mở nắp** còn đồng hồ bên trong (không có bục nào bên cạnh) → đầu `C06` (`19:10.20`) **hộp nhung đen biến mất vào không khí**, Vy cầm trần đồng hồ đeo lên tay Minh (phông sau lưng cũng nhảy từ rèm xanh đen sang tường vàng + đèn chùm sáng, sang `C07` lại về rèm xanh đen). |
| **11** | **S15** (`C06→C10`) | `20:49.68 → 21:37.68` | **Chiếc đồng hồ Minh tháo đặt lên bục phát biểu** & hướng micro | `C06` (`20:54–20:59`) Minh tháo đồng hồ cổ tay trái đặt ngay ngắn trên mặt bục gỗ (micro cong từ trái) → **`C10` (`21:27.68–21:37.68`) mặt bục gỗ ngay cạnh Vy trống trơn không còn chiếc đồng hồ**, cổ micro đổi chiều cong từ phải sang. |
| **12** | **S17** (`C01→C03`) | `23:07.17 → 23:33.17` | **Chảo đen, bánh pancake trên 3 đĩa, ly nước cam**, ghế bar, số đèn mây | `C01` có chảo đen + bánh pancake vàng trên đĩa + **1 ly nước cam cao** + **3 ghế bar** + **3 đèn mây** → `C02` (`23:17.17`) **chảo, toàn bộ bánh trên 3 đĩa (thành 3 đĩa trắng không!), ly nước cam & 3 ghế bar BIẾN MẤT SẠCH**, còn **đèn mây nhân đôi từ 3 → 6 cái** → `C03` đèn lại nhảy **6 → 4 cái**, mọc thêm viền bếp/bồn đen góc trái. |

---

## 3. KIỂM TOÁN CHI TIẾT TỪNG CẢNH (`S01` → `S17`)

### CẢNH 01 — Cold Open Tiệc Kỷ Niệm & Flash-forward (`00:00.00 → 00:37.00` · 4 clip)
Bảng ảnh: [`PROP_S01.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S01.jpg)
- **`S01-NEW1` (`00:00.00 → 00:09.50`) — [Mức 1] Ly champagne tự mọc trên tay Minh giữa clip:** Khung 1–4 hai tay Minh hoàn toàn trống (vỗ tay ở Khung 4 ~`00:05.5`), sang Khung 5 (~`00:07.3`) **1 ly champagne đột ngột xuất hiện sẵn trong tay phải Minh** để cụng ly với Vy và uống ở Khung 6. Ly của Vy ổn định suốt 6 khung.
- **`S01-NEW2` (`00:09.50 → 00:17.50`) — [ĐẠT / Mức 2]:** Huy cầm ly champagne tay phải (Khung 1) → hạ khỏi mép dưới khung hình để tay phải kéo cổ tay áo **TRÁI** lộ **đồng hồ dây kim loại bạc** rõ nét (Khung 2–3) → nâng lại ly champagne tay phải (Khung 4–6). Bàn hoa trắng & vị trí Bà Lan/Ly ổn định. *(Lưu ý: clip này chốt chuẩn **đồng hồ dây bạc ở cổ tay TRÁI** của Huy — về sau bị phá ở `S10-C10`, `S13-C04`, `S14-C08`!)*
- **`S01-NEW3` (`00:17.50 → 00:27.00`) — [ĐẠT]:** Minh rút **phong bì đỏ trơn** từ túi ngực trong áo vest ở Khung 2, kích cỡ/màu sắc giữ nguyên tới Khung 6.
- **`S01-NEW4` (`00:27.00 → 00:37.00`) — [ĐẠT]:** Vy cầm đúng **phong bì đỏ trơn chưa mở** chạy theo hành lang gỗ Khung 1–5, fade đen sạch ở Khung 6.

### CẢNH 02 — Bữa Sáng Bếp Nhà Minh (`00:36.30 → 01:34.47` · 10 clip)
Bảng ảnh: [`PROP_S02.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S02.jpg)
- **`S02-C01` (`00:36.30 → 00:41.30`) & `S02-C02` (`00:41.30 → 00:48.59`) — [ĐẠT]:** Rất khớp nhau: chảo đen mép trái, 3 đĩa pancake trắng, **hộp cơm trắng hình chữ nhật** Minh đẩy tới trước mặt bé Ly, ca sữa nhỏ bên trái, 4 đèn mây nhóm bên phải.
- **`S02-C03` (`00:48.59 → 00:53.17`) — [Mức 0]:** **Hộp cơm trắng biến mất**, **chảo đen & vùng bếp trái biến mất**, đèn mây nhảy `4 → 3`, **1 chiếc ghế bar gỗ lẻ loi** tự mọc ở góc trước-phải đảo bếp.
- **`S02-C04` (`00:53.17 → 01:00.38`) — [Mức 0]:** **3 ly nước cam cao + tô/ca trắng nhỏ tự mọc trên đảo** bên cạnh 3 đĩa pancake (hộp cơm vẫn mất tích!), đèn mây nhảy lại `3 → 4`.
- **`S02-C05` (`01:00.38 → 01:05.47`) & `S02-C07` (`01:10.47 → 01:14.97`) — [Mức 0]:** **Cả 3 ly nước cam & tô nhỏ lại biến mất sạch**, mặt đá trắng chỉ còn đĩa pancake trơn trước mặt bé Ly.
- **`S02-C06` (`01:05.47 → 01:10.47`) — [ĐẠT]:** Vy cầm điện thoại đen nhất quán.
- **`S02-C08` (`01:14.97 → 01:23.97`) — [Mức 0]:** Đồ uống trên đảo **lại hiện ra khác kiểu** (1 ly nước cam lệch trái + 1 cốc trắng nhỏ + nĩa tay bé Ly, hộp cơm vẫn biến mất, 3 đèn mây).
- **`S02-C09` (`01:23.97 → 01:28.88`) — [Mức 0]:** Giống `C03` — ly nước cam lại biến mất, **chiếc ghế bar gỗ lẻ loi** lại mọc góc trước-phải đảo.
- **`S02-C10` (`01:28.88 → 01:34.47`) — [Mức 0/1]:** Đổi sang bàn nhỏ góc ngang với **chỉ 2 đĩa pancake + 2 ly nước lọc trong suốt** (không phải nước cam, mất đĩa thứ 3, mất hộp cơm, 2 đèn trần, tường nền khác).
- *Điểm sáng:* **Điện thoại đen của Vy** giữ rất chuẩn xuyên suốt `C03, C04, C06, C08, C09`.

### CẢNH 03 — Minh Phát Hiện Hóa Đơn 2 Chiếc Đồng Hồ (`01:34.07 → 02:54.07` · 9 clip)
Bảng ảnh: [`PROP_S03.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S03.jpg)
- **`S03-C01` (`01:34.07 → 01:44.07`):** Mặt đảo **trống trơn 100%** (không giấy, không túi, không điện thoại), có **4 ghế bar gỗ + 3 đèn mây**.
- **`S03-C02` (`01:44.07 → 01:52.07`) — [Mức 0]:** **4 ghế bar biến mất**, đèn nhảy `3 → 4`, trên đảo tự xuất hiện **tờ giấy/phong bì trắng phẳng** (không có túi mua sắm boutique nào như mô tả hành động!), Khung 6 Minh nhấc tờ giấy chữ nhật mở phẳng.
- **`S03-C03` (`01:52.07 → 02:00.07`) — [Mức 1]:** Khung 1 Minh lại cầm tờ giấy **gấp nhỏ** (dù cuối `C02` đã mở phẳng) rồi mở ra lại; tờ giấy phụ trên mặt bàn ở `C02` biến mất.
- **`S03-C04` (`02:00.07 → 02:10.07`) — [Mức 1]:** Tờ hóa đơn biến thành **tấm bìa/giấy khổ rất to, cứng, màu xám nhạt ngang gần hết vai**; góc đứng cũng lệch thành đứng trước đảo thay vì sau đảo.
- **`S03-C05` (`02:10.07 → 02:18.07`) — [Mức 1]:** Tờ giấy lại thu nhỏ, nền đảo bếp phía sau đổi góc quay về bộ **3 đèn mây** kiểu `C01`.
- **`S03-C06` (`02:18.07 → 02:28.07`) — [Mức 1]:** Quay về góc `C02/C03` (0 ghế bar, 4 đèn); góc trái đảo tự mọc thêm **bồn/đĩa tối màu + giấy phụ**; Minh cầm tờ giấy A4 dọc, gấp lại đặt phẳng **lên trên mặt bàn** (không bỏ vào phong bì trắng).
- **`S03-C07` (`02:28.07 → 02:36.07`) — [Mức 0]:** Tờ giấy đặt trên mặt bàn ở cuối `C06` biến mất sạch; mặt trước đảo (vốn liền khối ở `C06`) tự biến thành **ngăn kéo trắng đã kéo mở sẵn**, Minh chỉ đẩy đóng vào.
- **`S03-C08` (`02:36.07 → 02:44.07`) — [Mức 0]:** **4 ghế bar gỗ tự mọc lại**, đèn nhảy về `3`, ngăn kéo biến mất, và **1 chiếc điện thoại đen tự mọc trên mặt đảo trống** (không có ở `C01–C07`) để Minh cầm lên.
- **`S03-C09` (`02:44.07 → 02:54.07`) — [Mức 1]:** Cuối `C08` Minh đang cầm điện thoại đen trên tay trái → đầu `C09` **hai tay Minh trống trơn** bước về phía cửa kính.

### CẢNH 04 — Bữa Tối Nhà Bà Lan (`02:53.57 → 05:10.77` · 15 clip)
Bảng ảnh: [`PROP_S04.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S04.jpg)
- **`S04-C01 → C05` (`02:53.57 → 03:41.57`) — [ĐẠT]:** Bàn gỗ dài, nến thấp ánh vàng, đĩa, ly rượu vang, chai rượu vang đứng giữa bàn rất đồng bộ.
- **`S04-C06` (`03:41.57 → 03:53.57`) — [Mức 0/1]:** Đột ngột xuất hiện **2 cây nến trụ trắng rất cao ngay tầm mắt** giữa Minh & Vy + **đĩa đồ ăn lớn đầy ắp** trước mặt Vy (không có ở `C05` sát trước đó).
- **`S04-C07` (`03:53.57 → 04:01.57`) — [ĐẠT]:** Bé Ly cầm nĩa bạc tay phải trên đĩa trắng, bình phong gỗ tối sau lưng.
- **`S04-C08` (`04:01.57 → 04:09.57`) — [ĐẠT đồng hồ / Mức 1 nến]:** Huy đưa **tay TRÁI** lộ **đồng hồ kim loại** rõ ràng rồi dùng tay phải nâng ly rượu vang — khớp `S01-NEW2`! Tuy nhiên 2 cây nến trắng cao to ở `C06` lại biến mất về nến thấp.
- **`S04-C10` (`04:17.57 → 04:27.57`) — [ĐẠT]:** Minh đứng rót rượu từ chai tối màu rồi cầm ly; nến vẫn là nến thấp.
- **`S04-C11` (`04:27.57 → 04:35.57`) — [Mức 0/1]:** Đột ngột xuất hiện **chùm 4–5 cây nến trắng cao rực sáng** trước mặt Vy & bé Ly; Minh từ đang đứng (`C10`) nhảy sang ngồi sẵn và chai rượu vừa rót biến mất.
- **`S04-C12` (`04:35.57 → 04:44.77`) — [ĐẠT]:** Cận Minh mỉm cười, bình phong gỗ tối sau lưng khớp `C01–C03`.
- **`S04-C13` (`04:44.77 → 04:52.77`) — [Mức 0 NẶNG]:** **Toàn bộ đĩa đồ ăn, thức ăn, chai rượu & người ngồi cùng bàn BIẾN MẤT SẠCH**, Minh ngồi trơ trọi bên 1 mặt bàn gỗ trống không chỉ có **2 cây nến trắng cao + 2 ly rượu vơi**, đồng thời **chiếc khăn ăn vải trắng** tự xuất hiện trên đùi Minh (chưa từng có ở bất kỳ clip nào trước hay sau!); tường sau lưng cũng đổi từ bình phong sang cửa lá sách.
- **`S04-C14` (`04:52.77 → 05:00.77`) — [Mức 2]:** Cận bé Ly: sau vai chuyển từ bình phong tối (`C07`) sang khăn trải bàn trắng & 2–3 cây nến trắng.
- **`S04-C15` (`05:00.77 → 05:10.77`) — [Mức 1]:** Quay lại bàn đầy đĩa thức ăn, ly rượu & nến thấp (khăn ăn trắng & nến cao ở `C13` biến mất); Huy & Vy cụng ly mượt.

### CẢNH 05 — Đêm Biệt Thự & Tin Nhắn Của Huy (`05:10.38 → 06:24.38` · 8 clip)
Bảng ảnh: [`PROP_S05.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S05.jpg)
- **`S05-C01` (`05:10.38 → 05:20.38`) — [Mức 0]:** Mặt đảo bếp sáng rõ nhưng **trống trơn không có điện thoại**, phía trước có **4 ghế bar gỗ + 3 đèn mây**.
- **`S05-C02` (`05:20.38 → 05:28.38`) — [Mức 0]:** **4 ghế bar gỗ biến mất**, đèn nhảy `3 → 4`, **điện thoại đen phát sáng màn hình xanh tự xuất hiện** giữa mặt đảo.
- **`S05-C03` (`05:28.38 → 05:38.38`) — [ĐẠT]:** Góc màn hình xanh điện thoại khớp `C02`, nền sau đồng nhất.
- **`S05-C04` (`05:38.38 → 05:46.38`) & `S05-C05` (`05:46.38 → 05:56.38`) — [ĐẠT XUẤT SẮC]:** Điện thoại nằm đúng 1 vị trí cố định trên mặt đá suốt `C04` (màn hình tự tắt tối — hợp lý), đầu `C05` nằm đúng vị trí đó và Vy tự tay nhấc lên cầm bằng 2 tay!
- **`S05-C06` (`05:56.38 → 06:06.38`) — [Mức 0 đồ nội thất / ĐẠT điện thoại]:** Vy cầm điện thoại đen chuẩn, nhưng **hàng ghế bar gỗ phía sau lưng Vy lại đột ngột mọc lên**.
- **`S05-C07` (`06:06.38 → 06:14.38`) — [Mức 0 đồ nội thất / ĐẠT điện thoại]:** **Hàng ghế bar lại biến mất sạch** về đảo đá phẳng 4 đèn; Vy cầm điện thoại nhắn tin bước ra cửa phải rất mượt.
- **`S05-C08` (`06:14.38 → 06:24.38`) — [ĐẠT]:** Cận Minh nhìn kính đêm, nền 3 đèn mây mờ sau.

### CẢNH 06 — Xưởng Kiến Trúc, Minh Gọi Luật Sư (`06:23.88 → 07:17.83` · 7 clip)
Bảng ảnh: [`PROP_S06.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S06.jpg)
- **`S06-C01` (`06:23.88 → 06:33.88`):** Mô hình nhà trắng mái dốc cỡ vừa đặt bên trái bàn, trần dầm gỗ, kệ gỗ tối bên phải, sọt rác mây dưới chân bàn, nắng ấm.
- **`S06-C02` (`06:33.88 → 06:42.04`) — [Mức 0/1]:** Mô hình nhà phóng to hơn & đổi dáng; toàn bộ phòng sau lưng đổi thành **tường trát kem phẳng + 2 bóng đèn tuýp trần + tranh treo phẳng** (mất kệ gỗ tối & dầm gỗ).
- **`S06-C03` (`06:42.04 → 06:52.04`) — [Mức 0 NẶNG]:** **CẢ MÔ HÌNH NGÔI NHÀ TRẮNG BIẾN MẤT HOÀN TOÀN KHỎI BÀN!** Ngay vị trí đó đổi thành **tờ giấy vẽ trắng lớn + bút chì gỗ + 3 cuộn bản vẽ dựng dọc mép trái**, nền sau lại nhảy về kệ gỗ tối bày nhiều mô hình nhỏ!
- **`S06-C04` (`06:52.04 → 06:56.71`) & `S06-C05` (`06:56.71 → 07:04.08`) — [Mức 0 reset / ĐẠT hành động điện thoại]:** Tờ giấy vẽ, bút chì & 3 cuộn bản vẽ **biến mất sạch**, mô hình nhà to + tường kem + 2 đèn tuýp lại mọc về. Ở `C05` Minh đứng dậy nhấc **điện thoại đen** trên bàn (không thấy rõ ở `C04`), xem bằng tay trái rồi áp **tay PHẢI lên tai PHẢI**.
- **`S06-C06` (`07:04.08 → 07:11.67`) — [ĐẠT điện thoại / Mức 1 nền]:** Khớp **tay PHẢI — tai PHẢI**, nhưng nền kệ sau lưng lại nhảy về **kệ gỗ tối chứa mô hình nhỏ**.
- **`S06-C07` (`07:11.67 → 07:17.83`) — [Mức 0 mô hình / Mức 1 tay cầm]:** Mô hình trên bàn biến thành **kiểu nhà thứ 3 (biệt thự mái bằng dài trên đế vuông lớn đặt bên PHẢI Minh)**! Điện thoại đầu clip nhảy sang **tay trái** rồi chuyển về **tay phải** (Khung 2–5).

### CẢNH 07 — Quán Cà Phê Sân Thượng Gặp Luật Sư Tuấn (`07:17.43 → 09:03.64` · 12 clip)
Bảng ảnh: [`PROP_S07.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S07.jpg)
- **`S07-C01` (`07:17.43 → 07:25.43`) — [Mức 1]:** Trên bàn tròn có sẵn **2 tách cà phê trắng**. Tuấn bước tới ở Khung 2–3 với **hai tay trống trơn**, vừa ngồi xuống (Khung 4 ~`07:22`) **bìa hồ sơ đen dày tự mọc trên đùi/tay Tuấn**.
- **`S07-C02 → C05` (`07:25.43 → 08:03.43`) — [ĐẠT]:** 2 tách cà phê trắng + bìa hồ sơ đen đóng/mở rất hợp lý qua các góc máy.
- **`S07-C06` (`08:03.43 → 08:13.43`) — [Mức 1]:** Bìa hồ sơ đen chuyển sang **nằm mở phẳng trên mặt bàn** giữa 2 tách cà phê (Minh chạm tay vào trang giấy ở Khung 6).
- **`S07-C07 → C09` (`08:13.43 → 08:37.64`) — [ĐẠT]:** Cận cảnh không lộ bàn, dù trắng & chậu cây sân thượng rất đều.
- **`S07-C10` (`08:37.64 → 08:45.64`) — [Mức 1]:** Khung 1–2 bìa hồ sơ đen (vốn nằm phẳng trên bàn ở `C06`) **tự nhảy lên cao ngang ngực Tuấn**, sau đó Tuấn gập lại đặt ngay ngắn giữa **2 tách cà phê trắng** (Khung 4–6).
- **`S07-C11` (`08:45.64 → 08:55.64`) & `S07-C12` (`08:55.64 → 09:03.64`) — [ĐẠT XUẤT SẮC]:** Bìa hồ sơ đen đóng gọn giữa bàn + **đúng 2 tách cà phê trắng** trái/phải giữ nguyên vẹn qua cả 3 clip cuối `C10–C12`.

### CẢNH 08 — Sân Vườn Nhà Bà Lan (`09:03.14 → 11:15.14` · 14 clip)
Bảng ảnh: [`PROP_S08.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S08.jpg)
- **`S08-C01 → C04` (`09:03.14 → 09:39.14`) — [ĐẠT]:** Bàn sắt trắng, **ấm trà sứ trắng + 2 tách trà trắng**, chưa có phong bì trắng trên bàn.
- **`S08-C05` (`09:39.14 → 09:49.14`) — [ĐẠT / Mức 2]:** Bà Lan rút **phong bì trắng** đặt xuống mặt bàn sắt ở Khung 4 (~`09:45`); ở Khung 5–6 phong bì vẫn nằm trên bàn nhưng hơi chìm màu do trắng trùng trắng.
- **`S08-C06 → C11` (`09:49.14 → 10:47.14`) — [ĐẠT XUẤT SẮC]:** Cả `C08` và `C11` đều giữ chuẩn **ấm trà trắng + 2 tách trà + phong bì trắng đặt ngay giữa mặt bàn**.
- **`S08-C12` (`10:47.14 → 10:57.14`) — [Mức 0 NẶNG]:** Khi Minh và Bà Lan nắm tay, **CẢ ẤM TRÀ TRẮNG LẪN 2 TÁCH TRÀ BIẾN MẤT HOÀN TOÀN KHỎI BÀN** (chỉ còn mảng phẳng trắng dưới tay hai người).
- **`S08-C13` (`10:57.14 → 11:05.14`) — [ĐẠT]:** Cận Minh (bàn ngoài khung).
- **`S08-C14` (`11:05.14 → 11:15.14`) — [Mức 0 reset]:** **Ấm trà sứ trắng + 2 tách trà + phong bì trắng lại tự mọc trở lại y nguyên** như `C08/C11`.

### CẢNH 09 — Phòng Ngủ Bé Ly (`11:14.74 → 12:28.74` · 8 clip)
Bảng ảnh: [`PROP_S09.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S09.jpg)
- **`S09-C01 → C04` (`11:14.74 → 11:52.74`) — [ĐẠT / Mức 2 tóc]:** Rất đồng bộ về đồ vật: **đầu giường song gỗ trắng**, chăn kem dày, **đèn mặt trăng cỡ vừa** trên tab gỗ bên phải, cửa gỗ nâu tối góc trái. *(Mức 2: `C04` bé Ly đổi từ 1 bím sang 2 bím tóc).*
- **`S09-C05` (`11:52.74 → 12:02.74`) — [Mức 0]:** **Đèn mặt trăng phình to gần gấp đôi** ở góc phải, **đầu giường song gỗ trắng xoay 90° sang tường bên phải**, cửa gỗ tối chạy ngay sau lưng Minh.
- **`S09-C06` (`12:02.74 → 12:10.74`) — [Mức 0 NẶNG]:** **Đầu giường song gỗ trắng & chăn kem dày BIẾN MẤT HOÀN TOÀN!** Đổi sang ga trắng mỏng + gối in ngôi sao, **cửa gỗ nâu bên trái biến thành tủ sách trắng 3 tầng chất đầy sách/đồ chơi**, đèn mặt trăng lại thu nhỏ trên bàn tròn.
- **`S09-C07` (`12:10.74 → 12:18.74`) — [Mức 0]:** **Tủ sách trắng 3 tầng lại biến mất** (quay về cửa gỗ nâu bên trái), rèm kéo kín tường sau (vẫn không có đầu giường), **đèn mặt trăng lại phình to** trên giá gỗ chân chữ X.
- **`S09-C08` (`12:18.74 → 12:28.74`) — [Mức 0/1]:** Phía sau giường tự mọc thêm **màn voan trắng rủ trên giường + hình dán tường**, đèn mặt trăng lại thu nhỏ về tab phải.

### CẢNH 10 — Phòng Tranh Nghệ Thuật (`12:28.24 → 14:08.24` · 11 clip)
Bảng ảnh: [`PROP_S10.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S10.jpg)
- **`S10-C01 → C05, C08` (`12:28.24 → 13:16.24` & `13:32.24 → 13:42.24`) — [ĐẠT XUẤT SẮC]:** Bộ **4 bức tranh trừu tượng lớn** (trái → phải: Xanh biển/vàng → Đỏ cam/đen → Xám đen trắng → Vàng/đen) + **1 ghế băng da đen** bên phải + **Vy 100% tay không (không túi xách ảo)** khớp tuyệt đối!
- **`S10-C06` (`13:16.24 → 13:24.24`) & `S10-C07` (`13:24.24 → 13:32.24`) — [Mức 1 RÕ]:** Cùng hướng nhìn như `C02` và `C05` nhưng toàn bộ 4 bức tranh lớn sặc sỡ phía sau **đổi sạch thành dãy 5–6 bức tranh nhỏ tối màu nâu/xám** với dãy đèn rọi hoàn toàn khác!
- **`S10-C09` (`13:42.24 → 13:50.24`) & `S10-C11` (`13:58.24 → 14:08.24`) — [Mức 1]:** Bức tường liền bị tách ra thành **1 lối cửa hành lang tối ở giữa bức tranh #1 và #2**, đồng thời **tự mọc thêm 1 ghế băng da đen thứ 2** ở bên trái!
- **`S10-C10` (`13:50.24 → 13:58.24`) — [Mức 1 đồng hồ]:** Huy nhìn xuống **đồng hồ ở cổ tay TRÁI**, nhưng chiếc đồng hồ ở đây có **DÂY DA MÀU NÂU** (khác với dây kim loại bạc ở `S01-NEW2`, `S04-C08`, `S13-C04`!).
- **`S10-C11` (`13:58.24 → 14:08.24`) — [ĐẠT điện thoại]:** Huy rút điện thoại đen nghe bằng **tay PHẢI — tai PHẢI**, hạ xuống nhìn rồi cất gọn.

### CẢNH 11 — Đêm Xưởng Kiến Trúc, Minh Ký Đơn & Phong Bì Đỏ (`14:07.84 → 16:08.63` · 13 clip)
Bảng ảnh: [`PROP_S11.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S11.jpg)
- **`S11-C01` (`14:07.84 → 14:17.84`) → `S11-C02` (`14:17.84 → 14:27.84`) — [Mức 1]:** Mô hình nhà trắng & đèn bàn đồng rất đều, nhưng ở `C01` Khang bước vào hai tay trống trơn → `C02` Khung 1 **bìa hồ sơ đen tự mọc dưới nách phải Khang** rồi đặt lên mặt bàn.
- **`S11-C03, C04, C05` (`14:27.84 → 14:57.34`) — [ĐẠT]:** Bìa hồ sơ đen nằm đúng bên phải mặt bàn ở `C05` (khớp `C02`), mô hình nhà & đèn bàn ổn định.
- **`S11-C06` (`14:57.34 → 15:05.34`) & `S11-C07` (`15:05.34 → 15:14.63`) — [Mức 0]:** **Bìa hồ sơ đen trên bàn biến mất sạch** (chỉ còn mô hình nhà + tờ giấy trắng rời để Minh ký bằng bút ở `C07`).
- **`S11-C08` (`15:14.63 → 15:24.63`) — [Mức 0]:** **Bìa hồ sơ đen tự mọc trở lại ngay cạnh mô hình trên bàn**! Đồng thời ở Khung 2–3 **phong bì đỏ trơn tự xuất hiện trên tay Minh** (không nằm sẵn trên bàn ở Khung 1) để Minh cho giấy vào rồi đặt **phẳng xuống bàn** (Khung 5–6).
- **`S11-C09` (`15:24.63 → 15:32.63`) — [Mức 0 NẶNG]:** **Khang đột ngột ĐEO KÍNH CẬN GỌNG CHỮ NHẬT** (suốt 12 clip còn lại Khang đều **KHÔNG** đeo kính — trông như biến thành luật sư Tuấn!), và sau vai tự mọc **2 chiếc đèn bàn chao trắng hiện đại** khác hẳn đèn đồng của xưởng!
- **`S11-C10` (`15:32.63 → 15:42.63`) — [Mức 0]:** **Kính Khang biến mất**, **bìa hồ sơ đen trên bàn lại biến mất sạch**, và **phong bì đỏ** (vốn nằm phẳng trên bàn ở cuối `C08`) **tự nhảy lên 2 tay Minh cầm**.
- **`S11-C11` (`15:42.63 → 15:52.63`) — [Mức 0/1]:** Đầu clip **phong bì đỏ lại tự nhảy về nằm phẳng trên bàn**, Khung 3 Minh nhấc lên rồi lại đặt xuống (vẫn mất bìa hồ sơ đen).
- **`S11-C12` (`15:52.63 → 16:00.63`) — [Mức 1]:** **Mô hình ngôi nhà trắng phình rộng gấp đôi thành biệt thự nhiều mái** sát mép phải bàn (ngay sát vai Khang).
- **`S11-C13` (`16:00.63 → 16:08.63`) — [Mức 1]:** Mô hình nhà lại thu nhỏ về giữa bàn đặt sát ngay sau phong bì đỏ (bìa hồ sơ đen vẫn mất tích tới hết cảnh).

### CẢNH 12 — Đêm Trước Tiệc, Cất Phong Bì Đỏ Vào Ngăn Kéo (`16:08.13 → 17:25.05` · 9 clip)
Bảng ảnh: [`PROP_S12.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S12.jpg)
- **`S12-C01 → C06` (`16:08.13 → 17:00.17`) — [ĐẠT]:** Điện thoại đen trên tay Vy nhất quán từ lúc ngồi sofa tới lúc đứng dậy đi qua Minh; mặt đảo bếp trống trơn, có 4 ghế bar + bàn ăn gỗ sau lưng.
- **`S12-C07` (`17:00.17 → 17:08.17`) — [Mức 0]:** **Toàn bộ 4 ghế bar & bàn ăn/ghế gỗ biến mất sạch**; đảo thành khối đá trắng liền mạch không có ngăn kéo dưới **3 đèn mây nhỏ**.
- **`S12-C08` (`17:08.17 → 17:17.05`) — [Mức 0 NẶNG]:**
  - Mặt trên đảo đột ngột **tự mọc ra 1 tô trái cây cam/vàng** (không hề có ở `C01–C07`!).
  - Mặt trước đảo liền mạch tự biến thành **hệ ngăn kéo trắng**, đèn trần nhảy từ `3 → 4` đèn mây to treo thấp.
  - Bên trong ngăn kéo khi kéo ra **trống trơn trắng tinh** (không còn phong bì trắng đựng hóa đơn mà Minh đã cất chính ngăn kéo này ở `S03-C07`!), Minh đặt phong bì đỏ vào bên trái/giữa.
- **`S12-C09` (`17:17.05 → 17:25.05`) — [Mức 1]:** Tô trái cây cam/vàng giữ nguyên rất rõ; tuy nhiên bên trong ngăn kéo bỗng xuất hiện **tờ giấy trắng lót dưới + vệt thẳng giống bút chì** trên mặt phong bì đỏ, và từ Khung 1 → Khung 2 phong bì đỏ **nhảy lệch sang sát mép phải ngăn kéo** trước khi đóng sập.

### CẢNH 13 — Sảnh Tiệc Kỷ Niệm 200 Khách (`17:24.55 → 18:26.55` · 7 clip)
Bảng ảnh: [`PROP_S13.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S13.jpg)
- **`S13-C01, C02, C03, C05, C06, C07` — [ĐẠT XUẤT SẮC]:** Cảnh đồng bộ đồ vật tốt nhất nửa sau phim! Bàn tiệc khăn trắng, lẵng hoa trắng, đèn chùm pha lê, máy ảnh DSLR của phóng viên (`C02`) và đôi tay trống của các nhân vật khớp hoàn toàn.
- **`S13-C04` (`17:52.55 → 18:00.55`) — [Mức 1 đồng hồ]:** Huy cầm ly champagne bằng **tay PHẢI**, và **chiếc đồng hồ dây bạc lộ rõ trên CỔ TAY PHẢI** (đảo tay so với cổ tay **TRÁI** ở `S01-NEW2`, `S04-C08`, `S10-C10`!).

### CẢNH 14 — Sân Khấu Tặng Đồng Hồ (`18:26.20 → 19:46.20` · 9 clip)
Bảng ảnh: [`PROP_S14.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S14.jpg)
- **`S14-C01 → C04` (`18:26.20 → 19:00.20`) — [ĐẠT]:** Bục phát biểu gỗ + micro cổ ngỗng đen nhất quán; `C03` bàn hoa trắng Bà Lan & bé Ly khớp `S13`.
- **`S14-C05` (`19:00.20 → 19:10.20`) — [Mức 1]:** Bục phát biểu gỗ giữa 2 người biến mất khỏi khung hình; Vy cầm sẵn **hộp nhung đen vuông mở nắp** đựng đồng hồ.
- **`S14-C06` (`19:10.20 → 19:20.20`) — [Mức 0 NẶNG]:** **CHIẾC HỘP NHUNG ĐEN BIẾN MẤT HOÀN TOÀN KHÔNG DẤU VẾT** giữa cuối `C05` và đầu `C06` (không hề có bục hay ai cầm hộ, Vy đột ngột chỉ còn cầm đồng hồ trần đeo lên **cổ tay TRÁI** Minh — *may là đúng cổ tay trái!*). Đồng thời phông nền sau lưng nhảy từ **rèm xanh đen đặc** sang **tường vàng & đèn chùm sáng rực**.
- **`S14-C07` (`19:20.20 → 19:28.20`) — [ĐẠT XUẤT SẮC]:** Bục gỗ + micro + rèm xanh đen quay lại; Minh nhìn xuống **đồng hồ dây bạc trên đúng cổ tay TRÁI** — khớp `C06`.
- **`S14-C08` (`19:28.20 → 19:36.20`) — [Mức 1 đồng hồ]:** Huy nâng ly champagne bằng **tay PHẢI**, **đồng hồ lại nằm trên CỔ TAY PHẢI** (lệch với `S01-NEW2`/`S04-C08`/`S10-C10`).
- **`S14-C09` (`19:36.20 → 19:46.20`) — [ĐẠT]:** Bục gỗ & micro giữa sân khấu đồng bộ.

### CẢNH 15 — Cao Trào Sân Khấu: Phong Bì Đỏ & Tháo Đồng Hồ (`19:45.85 → 21:37.68` · 13 clip)
Bảng ảnh: [`PROP_S15.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S15.jpg)
- **`S01-C02/C03/C05_S15rep` (`19:45.85 → 20:03.68`) — [ĐẠT]:** Bục gỗ, micro, bàn hoa trắng Bà Lan/Ly khớp tốt.
- **`S15-C01` (`20:03.68 → 20:13.68`) — [ĐẠT XUẤT SẮC]:** Minh rút **phong bì đỏ trơn** từ túi ngực trong áo vest trao tận tay Vy ngay cạnh bục gỗ.
- **`S15-C02, C03` (`20:13.68 → 20:29.68`) — [ĐẠT / Mức 2]:** Vy cầm phong bì đỏ trước ngực (xoay từ ngang ở `C01` sang dọc ở `C03` — tiểu tiết tự nhiên).
- **`S15-C04, C05` (`20:29.68 → 20:49.68`) — [ĐẠT]:** Minh sau bục gỗ; Huy cầm đúng ly champagne bằng 2 tay đứng sững.
- **`S15-C06` (`20:49.68 → 20:59.68`) — [ĐẠT hành động]:** Minh tháo đồng hồ đúng từ **CỔ TAY TRÁI** rồi đặt phẳng lên mặt bục phát biểu gỗ (micro cong từ bên **trái**).
- **`S15-C07, C09` (`20:59.68 → 21:07.68` & `21:17.68 → 21:27.68`) — [ĐẠT]:** Bàn tiệc hoa trắng & lối đi khán phòng khớp hoàn toàn.
- **`S15-C08` (`21:07.68 → 21:17.68`) — [Mức 1]:** Vy cầm phong bì đỏ dọc rất khớp `C03`, nhưng **bục gỗ biến mất khỏi mép sân khấu** và góc phải tự mọc thêm **loa PA đen**.
- **`S15-C10` (`21:27.68 → 21:37.68`) — [Mức 0 NẶNG]:** Vy cầm phong bì đỏ đứng ngay cạnh bục phát biểu gỗ, nhưng **CHIẾC ĐỒNG HỒ MINH VỪA THÁO ĐẶT TRÊN BỤC Ở `C06` ĐÃ BIẾN MẤT SẠCH** (mặt bục trống trơn!) và cổ micro còn đổi hướng cong từ bên **phải** sang!

### CẢNH 16 — Hành Lang Khách Sạn, Vy Xé Phong Bì Đỏ (`21:37.28 → 23:07.87` · 9 clip)
Bảng ảnh: [`PROP_S16.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S16.jpg)
- **`S16-C01, C02, C03` (`21:37.28 → 22:05.28`) — [ĐẠT XUẤT SẮC]:** Hành lang gỗ, đèn tường đồng, thảm xanh navy đồng bộ; Vy cầm **phong bì đỏ nguyên vẹn chưa xé** xuyên suốt `C02–C03`.
- **`S16-C04` (`22:05.28 → 22:15.28`) — [ĐẠT XUẤT SẮC]:** Khung 2 Vy tự tay **xé mở phong bì đỏ** rút ra **tập giấy A4 trắng in chữ**; Khung 3–6 tay phải cầm vỏ phong bì đỏ rách, tay trái cầm xấp giấy A4 trắng mở rộng.
- **`S16-C05` (`22:15.28 → 22:25.87`) — [ĐẠT]:** Cận Minh, hành lang gỗ & đèn tường khớp.
- **`S16-C06` (`22:25.87 → 22:35.87`) & `S16-C07` (`22:35.87 → 22:45.87`) — [Mức 1]:** Xấp giấy A4 mở rộng ở cuối `C04` tự **thu nhỏ thành xấp giấy gấp gọn cắm nửa trong vỏ phong bì đỏ rách** (giữ nhất quán suốt `C06–C07`; ở `C07` Huy đi xa cầm điện thoại nghe tai phải hợp lý). *(Mức 2: cuối hành lang sáng hơn và mọc thêm khung tranh viền vàng).*
- **`S16-C08` (`22:45.87 → 22:57.87`) → `S16-C09` (`22:57.87 → 23:07.87`) — [Mức 1]:** Cuối `C08` Vy nắm xấp giấy nhàu + vỏ đỏ **buông thấp bên tay PHẢI** sát hông → đầu `C09` nhảy sang **tay TRÁI giơ ngang bụng** (giấy phẳng lại!) rồi Khung 4–5 buông rơi xuống sàn.

### CẢNH 17 — Hậu Kết: Bếp Sáng Bình Yên & Hộp Quà Ngoài Hiên (`23:07.17 → 24:15.17` · 7 clip)
Bảng ảnh: [`PROP_S17.jpg`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/_lam_viec/_v8_qc/prop_audit/PROP_S17.jpg)
- **`S17-C01` (`23:07.17 → 23:17.17`) — [Gốc chuẩn]:** Minh cầm **chảo đen** xúc bánh pancake vàng lên đĩa, trên bàn có **1 ly nước cam cao**, phía trước có **3 ghế bar gỗ**, trên trần có **3 đèn mây**.
- **`S17-C02` (`23:17.17 → 23:27.17`) — [Mức 0 NẶNG]:** Cắt sang `C02`: **chảo đen biến mất**, **bánh pancake trên cả 3 đĩa biến mất sạch thành 3 đĩa trắng không**, **ly nước cam biến mất**, **3 ghế bar gỗ biến mất**, và **đèn mây trên trần tăng gấp đôi từ 3 → 6 cái san sát nhau**!
- **`S17-C03` (`23:27.17 → 23:33.17`) — [Mức 0]:** Giữ đúng 3 đĩa trắng không như `C02`, nhưng **số đèn mây lại nhảy từ 6 → 4 cái**, và mép trái đảo tự mọc thêm cạnh bếp/bồn tối màu.
- **`S17-C04` (`23:33.17 → 23:43.17`) → `S17-C05` (`23:43.17 → 23:53.17`) — [Mức 1]:** **Hộp quà gói nơ trên tay Vy thu nhỏ gần một nửa** (từ hộp vuông cỡ vừa có nơ nổi rõ ở `C04` thành hộp vuông nhỏ phẳng ở `C05`), và **ghế sofa trong nhà** sau lưng Minh đổi từ **xám đen (`C04`)** sang **màu kem (`C05–C07`)**.
- **`S17-C06` (`23:53.17 → 24:03.17`) & `S17-C07` (`24:03.17 → 24:15.17`) — [ĐẠT XUẤT SẮC]:** Chuỗi đồ vật mượt nhất toàn phim! Vy đặt hộp quà nhỏ xuống sàn gỗ hiên (Khung 2 `C06`) → hộp quà nằm nguyên vị trí suốt lúc ôm bé Ly (`C06` Khung 3–6 → `C07` Khung 1–2) → bé Ly chạy vào trong, Vy tự nhặt đúng hộp quà từ chỗ đó lên tay (`C07` Khung 3–6). Cửa kính, chậu cây gốm, sofa kem khóa 100%.

---

## 4. ĐỀ XUẤT PHƯƠNG ÁN XỬ LÝ (PHÂN TÁCH RÕ 0 TÍN DỤNG VS GOOGLE FLOW)

> **Lưu ý quan trọng về Google Flow:** Sau đợt dựng V8, tài khoản Google Flow đang hiển thị cảnh báo **"Bạn sắp dùng hết tín dụng Google Flow"**. Do đó tôi tách riêng rõ ràng **những chỗ sửa được ngay bằng FFmpeg (0 tín dụng)** và **các gói dựng lại có chọn lọc trên Google Flow** để bạn quyết định tối ưu chi phí nhất.

### Gói A — Sửa phẫu thuật bằng FFmpeg (`0 tín dụng Flow`, không tốn lượt render AI)
Xử lý được ngay lập tức **4 lỗi rõ** mà không đụng tới Flow:
1. **`S01-NEW1` (`00:00 → 00:09.5`):** Trim nhẹ hoặc chuyển cut sớm hơn `~1.8s` ngay trước khoảnh khắc ly champagne tự mọc trên tay Minh (giữ trọn câu thoại nâng ly của Vy).
2. **`S04-C13` (`04:44.77 → 04:52.77`, bàn trống trơn + khăn ăn trắng):** Crop/zoom nhẹ cận trung vào khuôn mặt & vai Minh (ẩn hoàn toàn mặt bàn trống bên phải và khăn ăn trắng dưới đùi!).
3. **`S15-C10` (`21:27.68 → 21:37.68`, bục phát biểu mất đồng hồ):** Crop trung-cận nhẹ tập trung vào Vy ôm phong bì đỏ (đẩy mặt bục trống & cổ micro ngược ra khỏi rìa phải khung hình).
4. **`S11-C09` (Khang đeo kính):** Không thể crop bỏ kính, bắt buộc phải nằm trong Gói Flow (hoặc cắt phản ứng bằng góc `S11-C08`/`C10` nếu không có thoại riêng — *nhưng `C09` có thoại Khang nên cần dựng lại Flow*).

### Gói B — Dựng lại 8 clip "Chốt Đạo Cụ Mức 0 Đập Vào Mắt Nhất" trên Google Flow (tiết kiệm tín dụng nhất)
Chỉ tập trung xử lý **8 điểm gây sượng nhất khi xem liền mạch**:
1. **`S11-C09`** — Khang **BỎ KÍNH CẬN**, giữ nguyên đèn đồng xưởng kiến trúc (xóa lỗi biến hình thành nhân vật khác!).
2. **`S06-C03`** — Khóa **mô hình nhà trắng mái dốc** nằm nguyên trên bàn bên cạnh tờ giấy vẽ & bút chì (xóa lỗi mô hình biến mất hoàn toàn!).
3. **`S08-C12`** — Giữ nguyên **ấm trà sứ trắng + 2 tách trà + phong bì trắng** khi Minh & Bà Lan nắm tay trên bàn sắt.
4. **`S14-C06`** — Rèm xanh đen kín sau lưng + **Vy đặt hộp nhung đen xuống/cầm hộp nhung mở trên tay còn lại** khi đeo đồng hồ lên cổ tay trái Minh (xóa lỗi hộp nhung bốc hơi!).
5. **`S17-C02` & `S17-C03`** — Khóa **3 đĩa có bánh pancake vàng + 1 ly nước cam + 3 ghế bar + 3 đèn mây** khớp tuyệt đối với `S17-C01` (cứu cảnh kết đẹp không tì vết!).
6. **`S12-C08` & `S12-C09`** — Xóa **tô trái cây cam/vàng tự mọc**, khóa ngăn kéo chứa sẵn **phong bì trắng (từ S03)** rồi Minh đặt **phong bì đỏ** nằm kế bên nhất quán giữa `C08 → C09`!

### Gói C — Chỉnh triệt để 100% toàn bộ 12 cụm Mức 0 (Cần nạp thêm tín dụng Flow — khoảng ~18–22 clip)
Bao gồm toàn bộ **Gói A + Gói B** cộng thêm:
- Thống nhất toàn bộ **bếp S02 (`C03, C04, C05, C07, C08, C09, C10`)**: khóa cứng **3 đĩa pancake + 1 hộp cơm trắng + 0 ly nước cam + 4 đèn mây** xuyên suốt 10 clip.
- Thống nhất toàn bộ **bếp S03 (`C01, C02, C06, C07, C08`)** & **S05 (`C01, C06`)**: chốt 1 thiết kế đảo bếp duy nhất (chọn cố định *có* hoặc *không có* 4 ghế bar + cố định *3 hay 4* đèn mây cho cả biệt thự!), có điện thoại Vy nằm sẵn ở `S05-C01`.
- Thống nhất **phòng ngủ bé Ly S09 (`C05, C06, C07, C08`)**: khóa đầu giường song gỗ trắng + chăn kem + 1 cỡ đèn mặt trăng duy nhất + 1 cửa gỗ tối bên trái.
- Chốt **đồng hồ Huy đeo đúng cổ tay TRÁI dây kim loại bạc** ở `S10-C10`, `S13-C04`, `S14-C08`.

---

*Báo cáo lập từ kiểm tra trực quan 100% khung hình trích trực tiếp từ [`MON_QUA_KY_NIEM_full_V8.mp4`](file:///Users/iseul-a/Documents/METACREW/TikTokSeries/mon-qua-ky-niem/phim/full/MON_QUA_KY_NIEM_full_V8.mp4). Chưa chỉnh sửa bất kỳ file master V1–V8 nào cho tới khi bạn chọn phương án.*
