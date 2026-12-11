# FLOW CONTINUITY BIBLE — Quy Định Chi Tiết Nhân Vật, Bối Cảnh & Chống Lỗi AI Trên Google Flow

> **Phạm vi:** Bộ quy chuẩn gốc áp dụng cho **Món Quà Kỷ Niệm** (thay thế hoàn toàn `MASTER_RULES.txt` cũ bị lỗi ghi *"Western coastal city"*) và làm khuôn mẫu bắt buộc cho **mọi phim người thật dựng trên Google Flow (`Omni 1.2 Flash`)**.
>
> **Mục tiêu:** Triệt tiêu 5 căn bệnh kinh điển của phim AI: *(1) nhân vật bốc hơi khỏi bàn đông người, (2) loạn góc sân khấu ↔ khán phòng, (3) lật gương căn phòng 180°, (4) đạo cụ biến mất/nhân bản/sai tay, (5) nhân vật dịch chuyển tư thế tức thời giữa 2 clip*.

---

## PHẦN 1 · KHÓA NHÂN VẬT 4 LỚP (`CHARACTER & VOICE BIBLE`)

Mỗi nhân vật phải khóa cứng **4 lớp bất biến**: `(1) Nhận diện gương mặt & tuổi`, `(2) Mã trang phục từng cảnh`, `(3) Đạo cụ gắn người & tay thuận`, `(4) Giọng vùng miền + tốc độ thoại`.

| Mã | Nhân vật | Khóa ngoại hình cố định (không đổi suốt phim) | Bảng mã trang phục theo cảnh | Khóa giọng Google Flow (**100% Giọng Nam Sài Gòn, 0% TTS**) |
|---|---|---|---|---|
| **MI** | **Minh** (38–40t, kiến trúc sư) | Nam Việt Nam cao gầy, tóc đen cắt gọn rẽ ngôi lệch, cạo râu sạch, mắt nâu trầm điềm tĩnh. **Đồng hồ đeo ở CỔ TAY TRÁI (`LEFT WRIST ONLY`)** từ Cảnh 14 trở đi. | `MI1`: Áo len cổ tròn xanh navy + quần kaki be (Cảnh 2, 3, 8, 9, 12, 17)<br>`MI2`: Sơ mi trắng xắn tay + quần tây xám (Cảnh 6, 7, 11)<br>`MI3`: Vest xám than + sơ mi trắng mở cổ không cà vạt (Cảnh 4, 5)<br>`MI4`: Tuxedo đen + nơ đen + sơ mi trắng (Cảnh 1, 13, 14, 15, 16) | Nam Sài Gòn 38–40t, trầm ấm, điềm tĩnh, nhịp chậm chắc (`2.0–2.4 từ/giây`), không gằn giọng, tuyệt đối không giọng Bắc. |
| **VY** | **Trần Khánh Vy** (35–37t, chủ phòng tranh) | Nữ Việt Nam cao mảnh, tóc đen dài uốn lọn nhẹ, mắt nâu đậm, son đỏ (trừ `VY5` không son). Không đeo túi xách trừ khi ghi rõ trong Prop State. | `VY1`: Áo sơ mi lụa trắng ngà + quần ống rộng đồng bộ, tóc xõa (Cảnh 2, 12)<br>`VY2`: Đầm midi trắng cổ vuông, tóc xõa (Cảnh 4, 5)<br>`VY3`: Blazer hồng pastel + quần trắng, tóc xõa (Cảnh 10 — **KHÔNG túi xách**)<br>`VY4`: Đầm dạ hội lụa xanh ngọc lục bảo hai dây dài chạm đất, **tóc búi cao** (Cảnh 1, 13, 14, 15, 16)<br>`VY5`: Áo khoác dạ dài màu be ngoài đầm xám trơn, tóc xõa, không son (Cảnh 17) | Nữ Sài Gòn 35–37t, sáng sắc, tự tin hơi lạnh; Cảnh 16 vỡ cảm xúc cao giọng nhưng giữ rõ âm sắc miền Nam; Cảnh 17 khẽ nghẹn. |
| **HU** | **Lâm Gia Huy** (36–39t, tình nhân) | Nam Việt Nam dáng trung bình, tóc đen uốn sóng chạm tai, râu lún phún nhẹ, da hơi rám, cười mỉm tự mãn. **Đeo chiếc đồng hồ nam mặt đen dây kim loại ở CỔ TAY TRÁI (`LEFT WRIST ONLY`)** trong mọi cảnh. | `HU1`: **Blazer màu be/kem sáng** khoác ngoài áo thun đen cổ tròn + quần tối (Cảnh 4 — **CẤM đổi sang vest đen!**)<br>`HU2`: Sơ mi đen mở cổ + quần đen (Cảnh 10)<br>`HU3`: Tuxedo xanh navy đậm + nơ đen (Cảnh 1, 13, 14, 15, 16) | Nam Sài Gòn 36–39t, mượt mà, nhẩn nha, hơi bóng bẩy tự tin, không giọng Bắc. |
| **LY** | **Bé Ly** (8t, con gái) | Bé gái Việt Nam 8 tuổi, tóc đen dài **tết đúng 1 bím lệch sang một bên vai**, gương mặt trong sáng ngoan hiền. | `LY1`: Sơ mi trắng + cardigan xanh navy + chân váy xếp ly xám (Cảnh 2)<br>`LY2`: Đầm trắng nơ eo dự tiệc (Cảnh 4, 13, 14, 15, 16)<br>`LY3`: Bộ pyjama xanh nhạt dài tay (Cảnh 9, 17) | Bé gái Sài Gòn 8 tuổi, trong trẻo, ngây thơ, tự nhiên không điệu đà, chuẩn miền Nam. |
| **LA** | **Bà Lan** (62–65t, mẹ Vy) | Phụ nữ Việt Nam lớn tuổi dáng thẳng trang nghiêm, tóc bạc cắt bob ngang cằm, **chuỗi ngọc trai 1 vòng cố định trên cổ**. | `LA1`: Đầm lụa xanh navy tay dài (Cảnh 4)<br>`LA2`: Cardigan kem + áo trắng + quần xám (Cảnh 8, 17)<br>`LA3`: Áo dài nhung/lụa xám bạc + quần lụa trắng (Cảnh 1, 13, 14, 15, 16) | Phụ nữ Sài Gòn 62–65t, trầm tĩnh, chậm rãi, uy nghiêm mà ấm áp, chuẩn giọng Nam. |
| **KH** | **Khang** (40–42t, luật sư) | Nam Việt Nam 40–42t, tóc cắt ngắn gọn, cạo râu sạch, **kính gọng kim loại mỏng cố định**. | `KH1`: Vest xám sáng + sơ mi trắng không cà vạt (Cảnh 7, 11) | Nam Sài Gòn 40–42t, điềm đạm, rành mạch, sắc bén, chuẩn miền Nam (tuyệt đối không giọng Bắc). |

---

## PHẦN 2 · QUY ĐỊNH BỘ ẢNH BỐI CẢNH ĐA GÓC (`MULTI-ANGLE SET PLATES`) & BẢN ĐỒ 2D

> **LUẬT SỐ 1 CHỐNG LỖI GÓC MÁY:** **TUYỆT ĐỐI KHÔNG BAO GIỜ** chỉ tạo 1 ảnh bối cảnh rộng rồi dùng chung cho mọi góc ngược chiều. Với mỗi không gian có quay đảo góc (đặc biệt Đại sảnh tiệc, Phòng ăn 5 người, Biệt thự, Studio), **PHẢI TẠO ĐỦ 2–3 ẢNH GÓC THAM CHIẾU (`SET PLATES`)** trước khi bấm tạo video!

### 2.1. Đại Sảnh Tiệc 5 Sao (`LOC-4A` — Cảnh 1, 13, 14, 15) — BẮT BUỘC TÁCH 2 GÓC NGƯỢC CHIỀU
```
   [PHÔNG NHUNG XANH ĐẬM (NAVY CURTAIN) — TƯỜNG BẮC]
         [ Vy (TRÁI) ]    [ BỤC MICRO GỖ ]    [ Minh (PHẢI) ]   <-- SÂN KHẤU NÂNG CAO
   ==============================================================
                        ↓  CAM-B (nhìn xuống khán phòng)
                        ↑  CAM-A (nhìn lên sân khấu)
       (Bàn 1 - Hàng đầu: Bà Lan + Bé Ly)   (Bàn khách 2)
       (Bàn khách 3)                        (Huy đứng khu giữa)
   [TƯỜNG GỖ VÀNG + ĐÈN CHÙM PHA LÊ + 200 KHÁCH — TƯỜNG NAM]
```
- **Plate `LOC-4A-STAGE` (dùng cho mọi shot nhân vật đứng TRÊN sân khấu: `S01-C01/02/05`, `S14-C01/02/04/05/06/07/09`, `S15-C01/02/03/04/06/10`):**
  - Hậu cảnh sau lưng người nói **100% PHẢI LÀ PHÔNG NHUNG XANH ĐẬM + viền tường vàng & đèn chùm trên cao**.
  - **CẤM TUYỆT ĐỐI:** Không để bàn khách trắng hay 200 khách ngồi sau lưng người đang phát biểu tại bục micro! Không đẩy Minh/Vy xuống sàn tiệc rồi lộ bục gỗ trống sau lưng!
- **Plate `LOC-4A-AUDIENCE` (TẠO RIÊNG — dùng cho mọi shot khách dưới khán phòng: `S01-C03/04`, `S14-C03/08`, `S15-C05/07`):**
  - Không gian chụp từ sân khấu nhìn ra khán phòng: bàn tròn phủ khăn trắng + hoa lan trắng, dãy khách mặc lễ phục ngồi vỗ tay, tường ốp gỗ vàng & đèn chùm pha lê. **0% phông nhung xanh, 0% bục gỗ sân khấu trong ảnh tham chiếu này!**

### 2.2. Phòng Ăn Biệt Thự Pháp Cổ Nhà Bà Lan (`LOC-2A` — Cảnh 4 · BỮA TỐI 5 NGƯỜI)
```
            [CỬA CHỚP GỖ + RÈM XANH RÊU — TƯỜNG SAU]
  ============================================================
              [ GHẾ 1 (ĐẦU BÀN TRÁI): BÀ LAN (LA1) ]
    [ GHẾ 2 (MẶT TRÁI): BÉ LY (LY2) ]   [ GHẾ 4 (MẶT PHẢI): VY (VY2) ]
    [ GHẾ 3 (MẶT TRÁI): MINH (MI3) ]    [ GHẾ 5 (MẶT PHẢI): HUY (HU1 - VEST KEM) ]
  ============================================================
                    ↑  CAM-WIDE / CAM-OTS (LUÔN KHÓA TRỤC PHÍA NAM)
```
- **LUẬT CHỐNG "BÀN ĐÔI 2 NGƯỜI / BÀN TRỐNG 8 GHẾ":**
  1. Tạo thêm **Plate `LOC-2A-SEATED-5`** (1 khung rộng 5 người đã ngồi đúng 5 ghế cố định trên bàn dài có đầy đủ 5 bộ bát đĩa, nến, bình rượu).
  2. Mọi shot đối thoại cặp (`S04-C05` Minh–Huy, `C06` Minh–Vy, `C08` Minh nhìn đồng hồ Huy, `C10` Minh rót rượu) **BẮT BUỘC dùng góc trung cận / OTS (Over-The-Shoulder)** lấy mép vai/đầu của Vy hoặc bé Ly/bà Lan mờ tiền cảnh/hậu cảnh — **CẤM quay trung rộng thấy 2 đầu bàn trống trơn!**
  3. **`S04-C13` (Minh siết khăn ăn dưới bàn):** BẮT BUỘC quay **cận ngực-bụng-đùi (`tight medium close-up`)** thấy mặt Minh vẫn cười gượng phía trên mép bàn & tay phải siết chặt khăn trắng dưới gầm bàn bên **MÀN HÌNH TRÁI** — **CẤM lấy rộng lộ chiếc bàn trống 8 ghế!**

### 2.3. Biệt Thự Hiện Đại — Phòng Khách & Bếp (`LOC-1A-day/night` — Cảnh 2, 3, 5, 12, 17)
```
  [CỬA KÍNH SÂN VƯỜN (TRÁI)] ---- [TƯỜNG KÍNH NHÌN SÔNG SÀI GÒN (SAU)]
     [ SOFA KEM CHỮ L (TRÁI) ]         [ ĐẢO BẾP ĐÁ TRẮNG + ĐÚNG 3 GHẾ CAO (PHẢI) ]
                                       (Ngăn kéo nằm ở MẶT TRƯỚC đảo bếp quay về camera)
```
- **Khóa cứng bất biến:**
  - Sofa luôn ở **TRÁI**, Đảo bếp đá trắng luôn ở **PHẢI**, Sông Sài Gòn qua vách kính luôn ở **SAU LƯNG**.
  - **Cảnh 2 (Bữa sáng):** Khóa cứng vị trí cố định suốt cảnh: **Minh bên TRÁI, Bé Ly ngồi ghế giữa, Vy đứng/ngồi bên PHẢI**, trên đảo bếp **ĐÚNG 3 ĐĨA BÁNH PANCAKE** (chỉ rút bớt khi có người ăn; không bao giờ thành 5 đĩa hay 1 đĩa!). Các cận cảnh `C04/C07/C08` phải giữ vai người thứ 3 ở mép khung hoặc dùng cận đặc tả sát mặt (`MCU`) để không lộ khoảng ghế trống!
  - **Cảnh 3 (Hóa đơn):** Minh **ĐỨNG LIÊN TỤC tại đảo bếp từ `C02` đến `C08`** (đọc giấy -> nhíu mày *"Hai chiếc?"* -> gấp lại -> kéo ngăn kéo mặt trước đảo bếp cất vào -> cầm chìa khóa) — **CẤM cắt đột ngột sang ngồi sofa ở `C06`!**
  - **Cảnh 12 (Đêm trước tiệc):** Khóa cứng suốt cảnh: **Vy ngồi sofa bên TRÁI, Minh đứng cạnh đảo bếp bên PHẢI** (từ `C01` đến `C09` không bao giờ đổi bên!). Khi mở ngăn kéo ở `C08 → C09`, Minh đứng nguyên cùng 1 phía của đảo bếp!
  - **Cảnh 17 (Một năm sau):** `C01..C03` giữ **ĐÚNG 3 ĐĨA TRỐNG**; `C03` phải thấy mờ bóng bé Ly & bà Lan vừa rời bàn (hoặc cắt cận chỉ thấy 3 đĩa trống + mặt Minh mỉm cười nhìn xuống, không lộ bàn trống 7 đĩa!).

### 2.4. Phòng Làm Việc Kiến Trúc (`LOC-5-day/night` — Cảnh 6, 11)
```
  [CỬA SỔ KHUNG THÉP CAO (TƯỜNG TRÁI)]        [KỆ BẢN VẼ & MÔ HÌNH (TƯỜNG PHẢI)]
         [ MINH ngồi/đứng BÊN TRÁI ] --- [ BÀN VẼ + MÔ HÌNH NHÀ + ĐÈN BÀN ] --- [ KHANG đứng/ngồi BÊN PHẢI ]
```
- **Khóa cứng 180°:** Cửa sổ luôn ở **TƯỜNG TRÁI**, kệ gỗ luôn ở **TƯỜNG PHẢI** (cấm lật như `S06-C04`). Trong Cảnh 11, **Minh LUÔN BÊN TRÁI, Khang LUÔN BÊN PHẢI** từ `C01` tới `C13` — mọi shot đơn của Khang (`C06`, `C09`) hoặc Minh (`C07`, `C08`, `C12`) đều phải cắt góc cận/OTS giữ đúng hướng nhìn sang đối phương (Khang nhìn TRÁI, Minh nhìn PHẢI), không để ai tự nhảy sang phía bên kia bàn!

### 2.5. Phòng Ngủ Bé Ly (`LOC-1B` — Cảnh 9)
- **Khóa cứng 180°:** Đầu giường + **đèn mặt trăng tròn phát sáng** luôn nằm ở **BÊN PHẢI** khung hình; Minh ngồi cạnh giường ở **BÊN TRÁI**; cửa phòng ngủ bằng gỗ nằm ở **MÉP TRÁI** (`C07` Minh đứng dậy bước sang trái -> `C08` dừng ngay cửa gỗ bên trái, phía sau là bé Ly ngủ dưới đèn mặt trăng bên phải). **Áp dụng thống nhất ngay từ `C01..C03`!**

### 2.6. Hành Lang Khách Sạn (`LOC-4B` — Cảnh 16)
- **Khóa trục 180°:** Cửa đại sảnh nằm ở **PHÍA TRÁI** (hướng Vy xông ra); lối thoát hiểm cuối hành lang nằm ở **PHÍA PHẢI** (hướng Huy bỏ đi và hướng Minh – Ly – bà Lan bước rời đi). Trong mọi đối thoại `C03..C08`, **Vy luôn đứng BÊN TRÁI, Minh + Ly + bà Lan luôn ở BÊN PHẢI**!

---

## PHẦN 3 · SỔ TRẠNG THÁI ĐẠO CỤ (`PROP STATE MACHINE`)

Mọi clip có đạo cụ cốt truyện **BẮT BUỘC ghi tường minh 2 dòng `PROP_START` và `PROP_END`** trong prompt:

| Đạo cụ | Chuỗi trạng thái bắt buộc (`START → END`) — Cấm đứt gãy |
|---|---|
| **3 Đĩa Pancake (Cảnh 2 & 17)** | Cảnh 2: `C01` đặt 3 đĩa -> `C02..C09` nguyên 3 đĩa trên đảo -> `C10` 2 đĩa còn nguyên + 1 đĩa Ly đang ăn.<br>Cảnh 17: `C01` đặt 3 đĩa -> `C02..C03` đúng **3 đĩa trống sạch** (cấm sinh thêm đĩa thứ 4–7!). |
| **Đồng hồ nam đôi (Cảnh 1, 4, 10, 13, 14, 15)** | **CHỈ ĐEO Ở CỔ TAY TRÁI (`LEFT WRIST ONLY`)** cho cả Huy (`Cảnh 1, 4, 10, 13, 14`) và Minh (`S14-C06` Vy cài vào **CỔ TAY TRÁI** Minh -> `S14-C07` Minh nhìn cổ tay trái -> `S15-C06` Minh tháo khỏi cổ tay trái đặt lên bục!). |
| **Phong bì đỏ + Giấy tờ pháp lý (Cảnh 11, 12, 15, 16)** | `S11-C08`: Minh gấp giấy cho vào phong bì đỏ -> `S12-C08`: đặt cạnh phong bì trắng trong ngăn kéo -> `S15-C01..C03, C10`: phong bì đỏ nguyên vẹn trong tay Vy -> `S16-C02..C03`: Vy **LUÔN cầm chặt phong bì đỏ nguyên vẹn** trong tay trái -> `S16-C04`: Vy xé mở phong bì đỏ, rút **xấp giấy trắng A4 gấp 3** (tay trái vẫn giữ vỏ phong bì đỏ đã xé) -> `S16-C06..C08`: Vy **vẫn cầm xấp giấy trắng + vỏ phong bì đỏ rách** trong tay -> `S16-C09`: **xấp giấy trắng & vỏ phong bì đỏ đã xé** tuột khỏi tay Vy rơi xuống thảm xanh! (**CẤM tái sinh phong bì đỏ nguyên chưa xé ở `C09`!**) |
| **Hộp quà nhỏ (Cảnh 17)** | `S17-C04`: Vy ôm hộp quà nhỏ bằng 2 tay ngoài cửa kính -> `S17-C05`: Vy **VẪN cầm hộp quà nhỏ bằng 2 tay** trước bụng khi Minh mở cửa -> `S17-C06`: Vy hạ tay phải đặt hộp quà nhẹ lên mặt bàn/ghế cạnh cửa (hoặc giữ 1 tay) rồi cúi xuống ôm Ly -> `S17-C07`: Vy cầm lại hộp quà nhỏ đứng ngoài ngưỡng cửa nói *"Em xin lỗi."* |

---

## PHẦN 4 · 7 LUẬT THÉP VẬN HÀNH GOOGLE FLOW (`Omni 1.2 Flash`) CHỐNG LỖI AI

1. **Luật Neo Ảnh Tĩnh (`Still-Frame Anchoring`):**
   - Trong mỗi cảnh, sau khi duyệt đạt Clip `N`, mở trình sửa clip trên Flow, chọn 1 khung sạch nhất cuối clip bấm **`Lưu khung hình` (`Hình ảnh`)** làm đầu vào cho Clip `N+1` cùng góc máy.
   - **Tuyệt đối không gắn `Video` clip cũ vào ô `Thành phần`** (AI sẽ copy nguyên chuyển động camera trùng lặp & lỗi âm thanh của clip cũ!).
   - Nếu tab `Nhân vật` báo lỗi server gRPC `5` (`Media not found`), chỉ dùng tổ hợp **`Khung hình đã lưu` (`Hình ảnh`) + `Ảnh góc bối cảnh đúng chiều` (`Hình ảnh`)**.
2. **Luật Cấm "Gắn Nhầm Ảnh Bối Cảnh Ngược Chiều":**
   - Khi quay góc đảo ngược (vd: khách nhìn sân khấu), **TUYỆT ĐỐI KHÔNG ĐÍNH** ảnh bối cảnh hướng xuôi (có sân khấu/phông xanh). Phải đính đúng ảnh Plate ngược chiều (`LOC-4A-AUDIENCE`)!
3. **Luật "Cảnh Đông Người Phải Có Bờ Vai/Khung Kín":**
   - Nếu bối cảnh đang có 3–5 người cùng bàn mà shot chỉ quay 1–2 người, **BẮT BUỘC ghi rõ cỡ cảnh `Tight Medium Close-Up / OTS (Over-The-Shoulder)` + `blurred shoulder/edge of [nhân vật ngồi cạnh] at screen edge`** — **CẤM viết `medium wide shot` làm lộ chiếc bàn trống không!**
4. **Luật Khai Báo Cứng 4 Khối Không Gian Trong Mọi Prompt:**
   Mỗi prompt clip trên Flow bắt buộc mở đầu bằng 4 dòng khóa cứng (không bao giờ lược bỏ):
   ```text
   [CAMERA & AXIS LOCK]: 16:9 full-bleed, locked tripod, eye-level, [góc CAM-A / CAM-B], 180-degree rule: [Nhân vật A] strictly SCREEN-LEFT facing right, [Nhân vật B] strictly SCREEN-RIGHT facing left.
   [SET & BACKGROUND LOCK]: Exact match to [SET PLATE NAME]. Background behind subject MUST show ONLY [mô tả đúng hậu cảnh chiều camera này]. Strictly NO [vật cấm xuất hiện sau lưng, vd: stage curtain / empty podium / empty chairs].
   [CAST PRESENCE & WARDROBE LOCK]: [Danh sách nhân vật + mã trang phục chính xác, màu áo, cổ tay đeo đồng hồ, vị trí bờ vai người ngồi cạnh nếu là cảnh nhóm].
   [PROP & MOTION HANDOFF]: Start at 0.0s with [đạo cụ & tư thế khớp giây cuối clip trước]. Action: [1 hành động vật lý duy nhất]. End at [dur]s holding [tư thế sạch bàn giao clip sau].
   ```
5. **Luật Khóa Giọng Vùng Miền & Cấm Nhạc AI:**
   - Mọi clip có thoại phải ghi lặp rõ: `clear natural Southern Vietnamese Saigon accent (giọng Nam Sài Gòn tự nhiên, tuyệt đối không giọng Bắc, phát âm chuẩn miền Nam)`.
   - Luôn tạo **`x2`** cho clip có thoại hoặc đạo cụ khó để nghe & soi 6 khung chọn bản thật nhất.
   - Chốt đuôi audio: `Audio: ONLY natural dialogue and quiet indoor room air. Strictly NO background music, NO piano, NO cello, NO synth drone, NO outdoor traffic/bus roar.`
6. **Luật Thời Lượng & Nhịp Diễn (`Pacing Rule`):**
   - Clip im lặng cảm xúc chỉ nên dùng **`4–6 giây`** khi dựng (không để nhân vật đứng đơ nhìn trống rỗng đủ 8–10 giây như `S17-C03`!).
   - Mọi câu thoại phải kết thúc trước mốc cuối clip tối thiểu `0.6 giây`.
7. **Cổng Soi 7 Câu Hỏi Bằng Mắt Khán Giả (Trước Khi Duyệt Mọi Clip):**
   - [ ] Hậu cảnh sau lưng nhân vật có **đúng chiều vật lý của căn phòng** không (không lộ sân khấu trống sau lưng khách, không lật cửa sổ/giường 180°)?
   - [ ] Những nhân vật khác đang ở cùng bàn/phòng có **bị biến mất vô lý** không?
   - [ ] Vị trí **trái / phải** và tư thế **đứng / ngồi** có khớp giây cuối clip ngay trước không?
   - [ ] Màu trang phục, kiểu tóc, kính, vòng ngọc trai có **trùng 100% mã trang phục cảnh này** không?
   - [ ] Đạo cụ cốt truyện (đồng hồ **tay trái**, phong bì nguyên vs đã xé, số đĩa bánh, hộp quà) có **đúng trạng thái `START → END`** không?
   - [ ] Giọng nói có **100% đúng giọng Nam Sài Gòn, khớp âm sắc nhân vật clip liền kề, tròn vành rõ chữ, không nhạc AI/tiếng xe** không?
   - [ ] Khuôn hình có **full-bleed `1280:720:0:0`**, đủ headroom đầu nhân vật, diễn xuất tiết chế không cứng đơ như robot không?
