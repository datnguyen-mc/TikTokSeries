# Quy Định Chi Tiết Nhân Vật, Bối Cảnh & Đạo Cụ Trên Google Flow Để Hạn Chế Tối Đa Lỗi AI

*Áp dụng cho trọn bộ 4 Phần (30 cảnh · 112 clip × 15 giây) của phim **Hộp Bánh Quy Của Mẹ**.*

Tài liệu này khóa **100% thành phần trực tiếp trên Google Flow** (không bỏ trống bất kỳ bối cảnh hay chi tiết nhân vật nào để AI tự bịa), nhằm triệt tiêu 6 nhóm lỗi AI nặng nhất đã bắt được khi rà soát bằng mắt khán giả:
1. Nhân vật **"bốc hơi" hoặc "dịch chuyển tức thời"** giữa 2 shot cùng ngoài trời (như lỗi `P1-03` cũ: bà Hậu biến mất khỏi bồn gạch cây bưởi rồi Nết hiện ra đúng chỗ đó).
2. **Đổi nhầm trang phục / rơi mất khăn vấn / rơi khuyên tai / dùng sai tay liệt** (tay phải yếu, chỉ dùng tay trái).
3. **Nhảy phòng bệnh viện / nhảy nội thất** (từ viện huyện tường xanh nhảy sang ICU tường trắng hiện đại).
4. **Chữ AI ngược trên tường** (`Casa Doan`, `A.H. NIEGEN`, `REUY SPA` do thiếu ảnh bối cảnh spa sạch không chữ).
5. **Khán giả không nhận ra quan hệ nhân vật** khi nhân vật xuất hiện lần đầu không có bối cảnh nối hoặc câu gọi tên.
6. **Sai lệch độ tuổi giọng nói hoặc tràn tiếng qua mốc cắt hình.**

---

## PHẦN A · QUY ĐỊNH 17 THẺ NHÂN VẬT TRÊN GOOGLE FLOW (Kèm ô «Tính cách», «Giọng 3 lớp» & «Luật Cấm AI Sai»)

> **Quy tắc bắt buộc khi tạo trên Flow:**
> - Mỗi bộ đồ của cùng một nhân vật là **1 thẻ `Nhân vật` riêng**, tạo bằng cách **đính thẻ gốc ★** để khóa nguyên khuôn mặt 100%, giữ **cùng 1 Preset + cùng 1 mô tả «Tuỳ chỉnh đặc điểm giọng nói»**.
> - Điền đầy đủ cột **«Mô tả khóa cứng dán vào thẻ Nhân vật trên Flow»** để Flow nhớ ngoại hình & giới hạn diễn xuất xuyên suốt mọi clip.

### 1. Bà Hậu (72 tuổi · Mẹ · Nhân vật trung tâm) — 4 thẻ theo đúng 4 chặng bối cảnh
- **Giọng 3 lớp (dùng chung cả 4 thẻ):** Preset **`Gacrux`** · Tuỳ chỉnh: `Old Vietnamese grandmother of 72, thin slightly raspy weathered elderly voice with a gentle tremble, slow plain unhurried cadence, warm Northern Hà Nội rural accent.`
- **Khóa cơ thể & bệnh lý (CẤM AI VI PHẠM):**
  - Cảnh 01 (`P1-01..03`): bình thường, 2 tay khỏe.
  - Từ `P1-04` (cuối Cảnh 01) đến hết phim: **TAY PHẢI YẾU/LIỆT** (dây truyền chỉ dán tay PHẢI; mọi hành động nắm tay, vuốt tóc, gõ gậy, mở hộp, ấn vân tay đều dùng **TAY TRÁI**).
  - Khăn vấn nhung đen **LUÔN ĐỘI TRÊN ĐẦU** ở 100% cảnh (không bao giờ để đầu trần!).
  - Tiếng nói theo 3 giai đoạn: `P1-04 → P2-25` câm hoàn toàn hoặc chỉ bật ra âm `"Ư…"` → `P2-26 → P4-02` thì thầm nhỏ chỉ với Nết → `P4-11 → P4-32` nói chậm rõ từng cụm ngắn.

| Mã | Tên thẻ trên Flow | Trạng thái | Bối cảnh & Cảnh dùng | Trang phục & Dấu nhận dạng khóa cứng |
|---|---|---|---|---|
| `BH1` ★ | `Bà Hậu · Áo cánh nâu, có khuyên` | Đã có trên Flow | Cảnh 01 (nhà quê), Cảnh 04 (ra viện), Cảnh 05–14 (ở nhà), Cảnh 30 (kết phim) | Áo cánh nâu bạc cài cúc vải, quần lụa đen rộng, khăn vấn nhung đen gọn, **CÓ ĐÔI KHUYÊN VÀNG NHỎ HAI TAI**, dép nhựa. |
| `BH2` | `Bà Hậu · Áo bệnh nhân` | Đã có trên Flow | Cảnh 02–03 (`P1-05..13`, nằm giường bệnh viện) | Áo bệnh nhân kẻ sọc xanh nhạt–trắng rộng không logo, khăn vấn nhung đen hơi lỏng nhẹ, **CÓ ĐÔI KHUYÊN VÀNG**, dây truyền dịch **CHỈ DÁN TAY PHẢI**. |
| `BH4` | `Bà Hậu · Áo cánh nâu, mất khuyên` | **Cần tạo bổ sung** (đính `BH1`) | Cảnh 15–22 (`P3-02..28`, sau đêm Diễm tháo khuyên) | Áo cánh nâu + **áo len mỏng màu xám** khoác ngoài, quần đen, khăn vấn nhung đen, **KHÔNG CÓ KHUYÊN TAI (dái tai trống trơn)**, tay trái chống **gậy tre**. |
| `BH3` | `Bà Hậu · Áo dài nhung đỏ mận` | **Cần tạo bổ sung** (đính `BH1`) | Cảnh 23–29 (`P4-02..28`, ngày giỗ bố) | Áo dài nhung màu đỏ mận cổ điển, quần lụa đen, khăn vấn nhung đen vấn gọn mới, **KHÔNG CÓ KHUYÊN TAI (dái tai trống trơn)**, tay trái chống **gậy tre**. |

---

### 2. Nết (30 tuổi · Con dâu út) — 2 thẻ
- **Giọng 3 lớp:** Preset **`Sulafat`** · Tuỳ chỉnh: `Young Vietnamese woman of 30, soft clear warm mezzo voice, gentle steady heartfelt tone, never sharp, Northern Hà Nội accent.`
- **Khóa nhận dạng:** Da rám nắng, mặt tròn hiền, **nốt ruồi nhỏ ở cằm**, tóc đen buộc đuôi ngựa thấp, **mặt mộc không son phấn**, không bao giờ cãi vã to tiếng hay nhăn mặt kịch hóa.

| Mã | Tên thẻ trên Flow | Trạng thái | Bối cảnh dùng | Trang phục khóa cứng |
|---|---|---|---|---|
| `NE1` ★ | `Nết · Sơ mi hoa nhí` | Đã có trên Flow | Mọi cảnh thường ngày (Phần 1–4) | Áo sơ mi cotton xanh than hoa nhí trắng đã bạc màu, xắn tay tới khuỷu, quần đen trơn, dép nhựa. |
| `NE2` | `Nết · Nón lá áo mưa` | **Cần tạo bổ sung** (đính `NE1`) | Cảnh 17 (`P3-09`, `P3-11` chiều & đêm mưa) | Khoác áo mưa nilon trong suốt ngoài áo hoa nhí xanh than, đội **nón lá** ướt nước mưa, quần đen. |

---

### 3. Nghĩa (34 tuổi · Con trai út, thợ sửa xe) — 2 thẻ
- **Giọng 3 lớp:** Preset **`Achird`** · Tuỳ chỉnh: `Vietnamese man of 34, quiet low husky baritone, humble plain restrained delivery, short sentences, Northern Hà Nội accent.`
- **Khóa nhận dạng:** Gầy, da ngăm nắng, tóc đen hơi rối, **MƯỜI ĐẦU NGÓN TAY LUÔN ĐEN BÓNG VẾT DẦU MÁY** (kể cả ngày giỗ!), ít nói, điềm đạm. Xe máy chỉ có tới `P1-08`, từ `P1-19` về sau chỉ đi **xe đạp đen buộc hòm đồ nghề đỏ**.

| Mã | Tên thẻ trên Flow | Trạng thái | Bối cảnh dùng | Trang phục khóa cứng |
|---|---|---|---|---|
| `NG1` ★ | `Nghĩa · Áo bảo hộ xanh` | Đã có trên Flow | Cảnh 01–22 (Phần 1–3) & kết phim `P4-32` | Áo khoác bảo hộ vải bò xanh bạc **có miếng vá nhỏ ở vai trái**, áo phông xám bên trong, quần lao động tối dính dầu, giày vải cũ. |
| `NG2` | `Nghĩa · Sơ mi trắng cũ` | Đã tạo & gom sẵn | Cảnh 23–30a (`P4-01..P4-30` ngày giỗ & cơm tối giỗ) | Áo sơ mi trắng dài tay cũ hơi ngả vàng được là phẳng gọn gàng, quần tây tối, giày đen trơn; **10 đầu ngón tay vẫn đen dầu**. |

---

### 4. Kim (48 tuổi · Chị cả, chủ hiệu vàng) — 2 thẻ
- **Giọng 3 lớp:** Preset **`Kore`** · Tuỳ chỉnh: `Middle-aged Vietnamese woman of 48, firm brisk sharp alto, mature calculating tone, crisp precise articulation, Northern Hà Nội accent.`
- **Khóa nhận dạng:** Đẫy đà, mặt vuông, lông mày kẻ mảnh, mắt sắc tính toán, tóc uốn xoăn ngắn, **đeo nhiều vòng vàng mảnh cả hai cổ tay**, luôn mang **cuốn sổ bìa đen** + bút bi.

| Mã | Tên thẻ trên Flow | Trạng thái | Bối cảnh dùng | Trang phục khóa cứng |
|---|---|---|---|---|
| `KI1` ★ | `Kim · Bộ lụa tím` | Đã có trên Flow | Cảnh 02–22 (Phần 1–3) | Áo lụa tím rộng + quần ống rộng đồng màu, túi xách da đen, vòng vàng kín cổ tay, sổ bìa đen. |
| `KI2` | `Kim · Áo dài nhung xanh` | **Cần tạo bổ sung** (đính `KI1`) | Cảnh 23–29 (Phần 4 ngày giỗ) | Áo dài nhung màu xanh ngọc lục bảo đậm, vòng vàng hai cổ tay, cầm cuốn sổ bìa đen. |

---

### 5. Diễm (42 tuổi · Con dâu trưởng, chủ spa) — 2 thẻ
- **Giọng 3 lớp:** Preset **`Zephyr`** · Tuỳ chỉnh: `Vietnamese woman of 42, bright sharp high-mid voice, fast clipped condescending delivery, impatient modern Northern Hà Nội accent.`
- **Khóa nhận dạng:** Dáng mảnh, trang điểm sắc nét, tóc duỗi màu hạt dẻ, **kính râm cài trên đầu**, **móng tay sơn đỏ bóng dài**, luôn mặc **tông đỏ**; diễn khinh khỉnh lạnh gọn, **CẤM trợn mắt/nhăn mặt lố kiểu hoạt hình**.

| Mã | Tên thẻ trên Flow | Trạng thái | Bối cảnh dùng | Trang phục khóa cứng |
|---|---|---|---|---|
| `DI1` ★ | `Diễm · Váy đỏ đô` | Đã có trên Flow | Cảnh 03–22 (Phần 1–3) | Váy ôm màu đỏ đô ngang gối, túi xách màu kem không logo, giày cao gót đỏ, khăn giấy trắng. |
| `DI2` | `Diễm · Áo dài đỏ` | **Cần tạo bổ sung** (đính `DI1`) | Cảnh 23–29 (Phần 4 ngày giỗ) | Áo dài lụa đỏ tươi hoa văn ánh vàng tinh tế, giày cao gót đỏ, móng đỏ dài, kính râm cài tóc. |

---

### 6. Năm nhân vật giữ 1 bộ đồ nhận dạng xuyên suốt (đã có đủ 5 thẻ trên Flow)

| Mã | Tên thẻ trên Flow | Tuổi | Preset & Giọng khóa cứng | Ngoại hình & Quy tắc chống lỗi AI |
|---|---|---|---|---|
| `TA1` ★ | `Tài · Vest xám` | 45 | `Alnilam` · `Middle-aged Vietnamese man of 45, loud heavy deep baritone, self-important commanding patronizing tone, Northern Hà Nội accent.` | Bụng phệ, mặt dày, tóc chải ngôi bóng; vest xám, sơ mi trắng mở cổ không cà vạt, đồng hồ vàng, chìa khóa ô tô xoay nhẹ trên ngón tay. **Cấm nhăn mặt/trợn mắt lố.** |
| `LO1` ★ | `Lộc · Sơ mi kẻ` | 40 | `Schedar` · `Vietnamese man of 40, soft thin hesitant tenor, timid quiet nervous tone that trails off, Northern Hà Nội accent.` | Gầy, da tái, kính gọng kim loại mảnh, sơ mi xanh nhạt kẻ ô cài kín cúc cổ, quần xám; **luôn liếc nhìn vợ trước khi mở miệng rồi ngậm lại**. |
| `NO1` ★ | `Ngoan · Bộ lam nhạt` | 38 | `Achernar` · `Vietnamese woman of 38, very soft sweet calm voice, slow overly polite smooth tone, never raised, Northern Hà Nội accent.` | Mặt mộc trái xoan, tóc búi thấp gọn, nụ cười nửa miệng điềm tĩnh, **chuỗi hạt gỗ nâu ở cổ tay trái**, bộ lam xám trơn. **KHÔNG BAO GIỜ lên giọng/nổi cáu; KHÔNG có tượng/chùa/đồ thờ.** |
| `XO1` ★ | `Bà Xoan · Áo bà ba hoa` | 60 | `Pulcherrima` · `Older Vietnamese village woman of 60, raspy loud folksy mature voice, quick sharp teasing rural Northern Hà Nội accent.` | Mặt tròn rám nắng, tóc hoa râm cắt ngắn, áo bà ba hoa, quần đen, **quạt nan giắt cạp quần / cầm tay**. |
| `HG1` ★ | `Hưng · Sơ mi hoa` | 35 | `Puck` · `Vietnamese man of 35, fast smooth slick salesman tenor, eager calculating tone, Northern Hà Nội accent.` | Người chắc gầy, tóc đầu đinh, dây chuyền vàng mảnh, sơ mi hoa ngắn tay, quần be, **ví da đen kẹp nách**, thước dây cài thắt lưng. |

---

## PHẦN B · BẢN ĐỒ KHÓA CỨNG 19 BỐI CẢNH TRÊN GOOGLE FLOW (KHÔNG ĐỂ AI TỰ BỊA PHÒNG!)

> **Nguyên tắc vàng:** Mỗi bối cảnh khóa cố định **Trái / Giữa / Phải / Cửa ra vào / Cửa sổ / Nguồn sáng** và bắt buộc **0 chữ, 0 biển hiệu, 0 logo** trong ảnh tham chiếu để triệt tiêu 100% lỗi chữ AI ngược (`Casa Doan`, `REUY SPA`, `A.H. NIEGEN`) và lỗi nhảy phòng (`03-03`).

### Bối cảnh ĐÃ CÓ trên Flow (10 ảnh — giữ chuẩn sơ đồ mặt bằng sau)

| # | Tên trên Flow | Sơ đồ mặt bằng khóa cứng (Trái / Giữa / Phải / Cửa) | Ánh sáng & Lưu ý chống lỗi AI |
|---|---|---|---|
| 1 | `Bối cảnh · Hiên nhà bà Hậu` | Trái: tường gạch vôi vàng & cửa bức bàn gỗ tối; Giữa: bậc thềm gạch đỏ thấp + ghế đẩu tre; Phải: sân gạch đỏ nhìn ra cổng. | Nắng hanh sương sớm thu (hoặc bóng đèn vàng đêm ở Cảnh 05). **Tách biệt hẳn gốc cây bưởi để Nết đứng ở hiên không bao giờ bị trùng khung với gốc bưởi!** |
| 2 | `Bối cảnh · Sân gạch nhà bà Hậu` | Sân gạch đỏ rộng, dây phơi quần áo bên trái, giếng bơm tay & chậu cây sát tường, gốc cây bưởi ở góc sân, cổng sắt mở ra ngõ ở hậu cảnh. | Không bao giờ quay lại toàn cảnh gốc cây trống trơn ngay sau cảnh bà Hậu ngồi ở đó! |
| 3 | `Bối cảnh · Vườn sau và cây bưởi` | Cây bưởi cao trĩu quả xanh, bồn gạch tròn quanh gốc, các luống cải xanh thẳng tắp phía sau, lán mái tôn nhỏ cuối vườn. | Ánh sáng nắng sớm qua tán lá (Cảnh 01, 06, 30) hoặc mây xám ẩm mưa (Cảnh 17–20). |
| 4 | `Bối cảnh · Bếp dưới` | Bếp củi đất & bếp ga nhỏ bên trái, nồi nhôm bám muội, chum gạo sành nâu lớn ở góc, chiếu cói trải sàn gạch, cửa gỗ mở lên sân/gian giữa bên phải. | Tối ấm ánh lửa bếp trộn sáng từ cửa; sàn gạch sạch (không bao giờ để quả bưởi tự dịch chuyển vào bếp!). |
| 5 | `Bối cảnh · Giường bà Hậu` | Giường gỗ cũ bên TRÁI có màn tuyn trắng vén gọn, cửa sổ chấn song gỗ ở tường sau, bàn gỗ nhỏ đầu giường đặt cốc nước/bát cháo, ghế đẩu thấp bên PHẢI giường. | Đèn ngủ vàng ấm ban đêm hoặc sáng nhẹ qua song cửa; khi quay vuốt tóc (`P2-26`, `P3-11`, `P1-21`) Nết luôn ngồi **bên PHẢI khung hình (phía tay TRÁI của bà Hậu)**! |
| 6 | `Bối cảnh · Cổng và ngõ` | Cổng sắt nhà bà Hậu mở ra con ngõ bê tông làng hẹp; ngay sát mép ngoài cổng là bạt xanh tiệm sửa xe nhỏ của Nghĩa. | Khóa ngay mối liên hệ địa lý giữa cổng nhà mẹ và chỗ sửa xe của Nghĩa! |
| 7 | `Bối cảnh · Chỗ sửa xe đầu ngõ` | Góc sửa xe dưới tấm bạt xanh bạc màu ngay lề ngõ ngoài cổng: thau nước thử săm, lốp cũ treo, bơm tay, ghế gỗ thấp; **KHÔNG có cây bưởi hay sân nhà bên trong khung!** | Giúp AI tách bạch 100% Nghĩa ngoài đường vs Nết & Bà Hậu trong sân (sửa triệt để lỗi `P1-04` cũ). |
| 8 | `Bối cảnh · Quán nước bà Xoan` | Gốc cây đa/bàng lớn đầu ngõ, bàn gỗ thấp, ghế nhựa thấp, phích nước vỏ đỏ, chén trà xanh, hũ kẹo lạc; bên kia ngõ nhìn rõ tường gạch & vườn bưởi nhà bà Hậu. | Nắng sáng lọt kẽ lá; **chỉ dùng phích nước vỏ đỏ** (không biến thành ấm đen). |
| 9 | `Bối cảnh · Phòng bệnh viện huyện` | Tường xanh nhạt hơi bong vữa; **GIƯỜNG SẮT TRÁI** có gối trắng, ga trắng hơi nhăn, cọc truyền dịch bên trái (nối tay PHẢI bà Hậu); **TỦ ĐẦU GIƯỜNG GỖ** có phích đỏ ngay cạnh đầu giường; **CỬA SỔ SONG SẮT** ở tường sau; **CỬA RA HÀNH LANG NẰM NGOÀI KHUNG MÉP PHẢI PHÍA TRƯỚC**. | Mọi nhân vật ra/vào **LUÔN đi từ/về mép PHẢI phía trước** (tuyệt đối không đi về cửa sổ song sắt sau lưng!). Phong bì/dầu gió **LUÔN đặt lên mặt tủ gỗ** (cấm đặt lên chăn!). |
| 10 | `Bối cảnh · Hành lang bệnh viện huyện` | Hành lang tường xanh nhạt thẳng tắp, dãy ghế nhựa xanh bên trái, sàn gạch xám, đèn tuýp trắng lạnh, cửa kính lối ra sáng ở cuối hành lang. | Dùng `Lưu khung hình` nối xuyên suốt các clip cùng buổi (Cảnh 02 & Cảnh 04). |

### Bối cảnh CẦN TẠO BỔ SUNG trên Flow (9 ảnh ngang `16:9`, 0 người, 0 chữ — triệt tiêu toàn bộ cảnh AI tự bịa!)

| # | Tên đặt trên Flow | Dùng ở đâu | Prompt tạo ảnh (`Nano Banana Pro · 16:9`) |
|---|---|---|---|
| 11 ★ | `Bối cảnh · Gian giữa nhà bà Hậu` | Phần 2, 3, 4 (Cảnh 08–30) | `Photorealistic location reference, completely empty, no people: The main room of an old three-bay tile-roofed village house in the Red River Delta, locked layout: a dark lacquered ancestral altar in the centre bay (brass incense bowl, candles, fruit tray, ZERO portrait photo), a raised dark-wood platform bed (phản) in front of it, the mother's wooden bed with tucked white mosquito net in the LEFT bay, a doorway leading two steps down to the kitchen in the RIGHT bay, tall dark wooden lattice doors open to the sunlit courtyard; natural daylight. 16:9, 8K. No text, no logos.` |
| 12 ★ | `Bối cảnh · Tiệm spa của Diễm` | Cảnh 06 (`P1-24`) | `Photorealistic location reference, completely empty, no people: Interior of an upscale minimalist Hanoi beauty spa salon: clean plain matte cream-stone walls with ZERO wall signs, ZERO lettering, ZERO posters and ZERO logos; a sleek frameless glass manicure table holding one small red nail polish bottle and white cotton pads, soft beige velvet chairs, and a tall frameless wall mirror beside the table; cool soft recessed ceiling light. 16:9, 8K. Strictly no text or signage anywhere.` |
| 13 | `Bối cảnh · Hiệu vàng của Kim` | Cảnh 02 (`P1-06`) | `Photorealistic location reference, completely empty, no people: Behind the polished glass jewelry display counter of a modest Vietnamese district-town gold shop: warm velvet trays with blurred gold necklaces under glass, plain wood-panelled back wall with ZERO signs, ZERO price tags and ZERO text; crisp bright display lighting. 16:9, 8K. No text, no logos.` |
| 14 | `Bối cảnh · Phòng khách nhà Ngoan` | Cảnh 02 (`P1-07`) | `Photorealistic location reference, completely empty, no people: A clean minimalist modern Hanoi apartment living room: neutral beige fabric sofa, plain smooth cream wall with ZERO statues, ZERO religious altars, ZERO paintings with text, low wooden tea table with a plain ceramic teapot and cups, bright overcast city daylight through tall glass balcony window. 16:9, 8K. No text, no logos.` |
| 15 | `Bối cảnh · Nội thất ô tô của Tài` | Cảnh 01, 02, 06 (`P1-02`, `P1-07`, `P1-24`) | `Photorealistic location reference, completely empty, no people: Interior view from the front passenger angle of a modern dark-leather sedan driving along a Hanoi street: clean black leather seats and unbranded dashboard with ZERO car brand logos, softly blurred Hanoi city street and trees outside the side windows; cool overcast daylight. 16:9, 8K. No text, no logos.` |
| 16 | `Bối cảnh · Sân gửi xe bệnh viện` | Cảnh 02 (`P1-08`) | `Photorealistic location reference, completely empty, no people: Modest concrete outdoor motorbike parking yard of a Vietnamese district hospital: simple corrugated-iron shade roof, faded ochre plaster hospital fence wall with ZERO signs or text, a few blurred parked commuter bikes far in the background; flat late-afternoon overcast daylight. 16:9, 8K. No text, no logos.` |
| 17 | `Bối cảnh · Lán vườn` | Cảnh 17, 20 (`P3-09`, `P3-19..21`) | `Photorealistic location reference, completely empty, no people: Small rustic tin-roofed garden shed at the far edge of a northern Vietnamese village vegetable garden: rough brick base, corrugated metal roof, wooden doorframe, stacked clay pots and rain-dampened earth path leading back toward the main tile-roofed house in the distance; cold overcast November rain light. 16:9, 8K. No text, no logos.` |
| 18 | `Bối cảnh · Phòng công chứng` | Cảnh 30 (`P4-31`) | `Photorealistic location reference, completely empty, no people: Clean modest Vietnamese public notary office desk: plain light-wood desk with blank white paper folder and small round red ink pad, plain pale cream office wall behind with ZERO wall signs, ZERO readable posters and ZERO logos; bright clean morning window daylight. 16:9, 8K. No text, no logos.` |
| 19 | `Bối cảnh · Chợ sớm làng quê` | Cảnh 12 (`P2-22`) | `Photorealistic location reference, completely empty, no people: A modest rural northern Vietnamese morning open-air market lane in cool misty dawn light: damp narrow concrete village lane, low weathered plain blue and grey canvas market canopies with ZERO text, ZERO banners and ZERO shop signs, empty low woven bamboo trays resting neatly along the curb; soft pearly overcast morning mist. 16:9, 8K. Strictly no text or signage anywhere.` |

### Bộ 8 Ảnh Bối Cảnh Đa Góc (`Multi-Angle Set Plates · Plate B / Plate C` — Đã tạo sẵn trong `UPLOAD_TO_FLOW/1_Boi_Canh_0_Chu/`)

Theo chuẩn [`continuity-and-set-lock.md`](../../../../.agents/skills/flow-lam-phim/references/continuity-and-set-lock.md), cấm dùng 1 ảnh rộng duy nhất cho mọi góc đảo chiều 180° và cảnh đông người. 8 Plate bổ sung đã tạo và khóa thẳng vào dòng `[SET & BACKGROUND LOCK]` của toàn bộ 112 prompt:

| Mã file (`refs/locations/`) | Tên tải lên Flow (`UPLOAD_TO_FLOW/1_Boi_Canh_0_Chu/`) | Trục khóa cứng & Vật cấm lọt vào hậu cảnh |
|---|---|---|
| `BC11B` | `Bối cảnh · Gian giữa ngày giỗ (Plate C)` | Bàn cỗ ngang đặt chính diện trước bàn thờ khói hương (0 di ảnh), ghế bành đầu bàn TRÁI cho Bà Hậu, 0 rượu; khóa 24 clip `P4-04..27`. |
| `BC11C` | `Bối cảnh · Gian giữa nhìn ngược ra sân (Plate B)` | Góc ngược 180° từ trong nhà nhìn qua cửa bức bàn ra sân gạch & khách mờ (**0% bàn thờ/giường sau lưng Bà Xoan & Hưng**). |
| `BC11D` | `Bối cảnh · Gian giữa buổi tối phản gỗ (Plate C)` | Đèn vàng sợi đốt ban đêm, cửa bức bàn đóng, bộ ấm 5 chén trên phản gỗ + tủ gỗ đặt hộp thiếc xanh trơn (`P2-09..15`, `P3-16..17`, `P4-32`). |
| `BC11E` | `Bối cảnh · Gian giữa góc buồng trái (Plate B)` | Góc nhìn sang gian trái thấy cột lim, giường 4 cột màn trắng, tủ hộp thiếc xanh (**0% bàn thờ/cửa bếp sau lưng Bà Hậu đầu bàn trái**). |
| `BC09B` | `Bối cảnh · Phòng bệnh viện nhìn cửa phải (Plate B)` | Góc từ chân giường & tủ gỗ phích đỏ nhìn sang **cửa hành lang bên PHẢI** (**0% cửa sổ song sắt** sau lối ra vào `P1-05, 10..13`). |
| `BC02B` | `Bối cảnh · Sân gạch nhìn ra cổng sắt (Plate B)` | Góc ngược 180° từ hiên nhìn qua sân gạch & cây bưởi ra cổng sắt/ngõ (**0% hiên nhà sau lưng** ở `P1-04, 19, 20`, `P2-01, 23`, `P3-02..07, 28`, `P4-28, 32`). |
| `BC05B` | `Bối cảnh · Buồng mẹ đêm cửa sổ vườn (Plate B)` | Khóa cứng trục giường đêm (đầu giường sau-trái, chân trước-phải -> tay trái lành sát ghế, tay phải liệt sát tường), cửa sổ sau nhìn vườn tối & gậy tre góc tường (`P1-18, 21`, `P2-15, 25..28`, `P3-01, 10..11, 18, 22..25`). |
| `BC01B` | `Bối cảnh · Hiên nhà góc cửa sổ buồng (Plate B)` | Hành lang hiên chạng vạng thấy cột lim, cửa bức bàn đóng & **cửa sổ chớp gỗ phía trước buồng mẹ** tách hẳn cửa sổ sau (`P2-28`, `P3-08, 28`). |

#### Sơ đồ 2D khóa trục chỗ ngồi 2 cụm cảnh đông người trọng điểm
```text
1. MÂM CỖ NGÀY GIỖ TRƯA (P4-04 → P4-27 · Plate C + Plate B):
             [BÀN THỜ GIỮA — 0 DI ẢNH, KHÓI HƯƠNG, QUẢ BƯỞI]
  [GIAN TRÁI: Giường mẹ]                                  [GIAN PHẢI: Cửa bếp (Nết/Nghĩa)]
  ┌─────────────────────────────────────────────────────────────────────────────────────┐
  │ [Đầu bàn TRÁI: Bà Hậu (BH3)] — [Trái-Giữa: Tài + Diễm] — [Phải-Giữa: Kim] — [PHẢI: Lộc + Ngoan] │
  └─────────────────────────────────────────────────────────────────────────────────────┘
        [CỬA BỨC BÀN MỞ → SÂN HỌ HÀNG MỜ (Plate B)]     [BÀN PHỤ PHẢI-TRƯỚC: Bà Xoan + Hưng]

2. HỌP KÍN TỐI TRÊN PHẢN GỖ (P3-16 → P3-17 · Plate C Đêm đèn vàng):
  [Vách buồng mẹ TRÁI] ← [Cực trái: Lộc + Ngoan] — [Trái-Giữa: Kim] — [Phải-Giữa: Tài] — [Cực phải: Diễm]
  (Mọi shot đều khóa Tight MCU / bờ vai mờ người ngồi cạnh — CẤM medium-wide lộ chỗ trống!)
```

---

## PHẦN C · 5 LUẬT SOI BẰNG MẮT KHÁN GIẢ TRƯỚC KHI CHỐT BẤT KỲ CLIP NÀO

1. **Soi logic hiện diện nhân vật (Cấm bốc hơi):** Sau khi xem lại clip, kiểm tra từng điểm cắt Shot 1→2→3→4 xem có nhân vật nào đang ở đó bỗng biến mất vô lý trên cùng một khung cảnh hay không (ví dụ gốc cây bưởi trống trơn sau khi bà Hậu vừa ngồi xuống).
2. **Soi mối liên hệ bối cảnh cho người xem mới:** Khán giả chưa từng đọc kịch bản xem từ giây `0:00` đến cuối có hiểu ngay ai là con út, ai là dâu trưởng, ai là con gái cả, ai là hàng xóm không? Nếu nhân vật lần đầu xuất hiện chưa rõ vai vế → bắt buộc cài câu gọi tên hoặc nối cổng nhà/bối cảnh.
3. **Soi nhất quán trang phục theo bối cảnh:** Nhà quê (áo cánh nâu + khuyên vàng) → Nằm viện (áo bệnh nhân kẻ xanh + khuyên vàng + dây truyền tay PHẢI) → Ra viện & ở nhà Phần 2 (áo cánh nâu + khuyên vàng) → Phần 3 sau đêm mất khuyên (áo cánh nâu + áo len xám + **tai trần không khuyên** + gậy tre) → Phần 4 ngày giỗ (áo dài nhung đỏ mận + tai trần + gậy tre; Nghĩa sơ mi trắng cũ; Kim áo dài xanh; Diễm áo dài đỏ) → Cảnh 30 (áo cánh nâu + **đeo lại khuyên vàng**).
4. **Soi chữ AI & âm thanh giả:** 0 chữ ngược trên tường spa/hiệu vàng/biển viện, 0 tiếng máy sấy/ruồi vo ve/nhạc piano AI tự sinh, 0 tràn tiếng qua mốc cắt hình.
5. **Soi `Lưu khung hình` nối mạch giữa 2 clip liền kề:** Mỗi clip kết ở giây `14–15s` bằng tư thế/khung sạch và clip sau mở ở giây `0–1s` tiếp nối đúng khung đó.
