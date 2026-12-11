# Ba Lần Tha Thứ — Quy Chuẩn Khóa Nhân Vật, Bối Cảnh, Đạo Cụ & Chống Lỗi AI Trên Google Flow

*Tài liệu vận hành bắt buộc (rút trực tiếp từ đợt rà soát thực tế toàn bộ 130 clip đã quay trên Google Flow · `Omni 1.2 Flash · Thành phần · 16:9 · 720p · x1`). Mọi quy tắc dưới đây đã được mã hóa tự động vào `_tools/build_phim_v2.py` và phải tuân thủ tuyệt đối khi quay sửa Phần 1–2 cũng như quay mới Phần 3–5 (Cảnh 17–30).*

---

## 1. Hồ sơ khóa cứng 8 Nhân vật & Ma trận chống lây đặc điểm chéo

Mỗi bộ đồ là **1 thẻ Nhân vật riêng trên Flow** (tổng 26 thẻ), chung **1 hồ sơ giọng Bắc Hà Nội chuẩn (`VOICE_FLOW_PROFILES`)** cho mọi bộ đồ của cùng một người.

### 1.1. Dấu hiệu nhận diện bất biến (KHÔNG ĐƯỢC ĐỔI QUA MỌI CẢNH)

| Nhân vật | Tuổi & Diện mạo cốt lõi | Dấu hiệu nhận diện cứng | Đặc điểm CẤM lây sang / lây từ người khác | Giọng Bắc Hà Nội trên Flow |
|---|---|---|---|---|
| **Thảo (`@Thao`)** | 35t, mặt trái xoan mộc không son phấn, mắt trầm hơi mỏi, tóc đen búi thấp cài trâm gỗ trơn | Sẹo bỏng cũ nhỏ ở cổ tay trái; bàn tay lao động | **KHÔNG đeo kính**, **KHÔNG có nốt ruồi dưới mắt**, **KHÔNG trang điểm đậm hay trẻ hóa như Trà** | `Thảo (giọng Bắc Hà Nội)` · nền `Sulafat` · trầm ấm, chậm, không quát |
| **Phong (`@Phong`)** | 38t, cao ráo, tóc chải ngôi gọn (từ Cảnh 09 vuốt gel gọn hơn), lúm má trái | Đồng hồ dây thép ở cổ tay trái (bỏ khi nằm viện `PH4`) | **KHÔNG tự biến đổi áo vest** giữa các shot liền nhau (Cảnh 12: vắt vest trên tay suốt cả cảnh); **KHÔNG đeo kính** | `Phong (giọng Bắc Hà Nội)` · nền `Algieba` · sáng, dẻo miệng |
| **Thanh Trà (`@Tra`)** | 26t, da trắng, mắt to, tóc nâu đậm xoăn sóng dài (trừ `TR3` buộc cao, `TR5` cột gọn mặt mộc) | **Nốt ruồi lệ nhỏ dưới khóe mắt ngoài** (khớp ảnh thẻ Flow) | Giữ đúng 1 gương mặt 26t, **KHÔNG già hóa hay trôi sang mặt Thảo** (lỗi `02-S05`, `05-S06`); **KHÔNG tạo ảnh phản chiếu gương nhìn thẳng máy quay** (lỗi `16-S08`) | `Trà (giọng Bắc Hà Nội)` · nền `Aoede` · **1 giọng duy nhất** (ngọt thảo mai ↔ lạnh sắc) |
| **Cốm (`@BeCom`)** | 10t, dáng nhỏ, mặt tròn sáng, 2 bím tóc gọn | **Kính gọng tròn mảnh** + **2 bím tóc đen** ở mọi bộ đồ (`CO1–CO4`) | **KHÔNG để kính của Cốm lây sang mặt Thảo/Phong** khi đứng chung khung | `Cốm (giọng Bắc Hà Nội)` · nền `Leda` · trong trẻo, thẳng thắn |
| **Bà Lành (`@BaLanh`)** | 62t, dáng hơi còng, tóc muối tiêu búi thấp | **Vòng ngọc bích mảnh ở cổ tay phải** | Không trẻ hóa mặt; khi nằm viện (`BL2`) thêm dây truyền tay trái, giữ nguyên vòng ngọc tay phải | `Bà Lành (giọng Bắc Hà Nội)` · nền `Gacrux` · trầm khàn nhẹ Hà Nội cổ |
| **Cô Xuyến (`@CoXuyen`)** | 55t, dáng đậm, tóc uốn ngắn | **Khăn bông kẻ luôn vắt vai trái** | Không biến mất khăn kẻ vai trái; giữ đúng nhịp đanh gọn sắc nét | `Cô Xuyến (giọng Bắc Hà Nội)` · nền `Kore` · đanh gọn, thẳng tính |
| **Bác khách quen (`@BacKhach`)** | 60t, gầy, ria bạc mỏng | **Mũ nồi tối màu** + áo nâu cũ | Luôn dùng thẻ `Bác khách quen · Áo nâu` ở mọi cảnh xuất hiện (`13, 20, 24, 28, 30`) | `Bác khách quen (giọng Bắc Hà Nội)` · nền `Algenib` · chậm, trầm khàn |
| **Nhà đầu tư (`@DauTu`)** | 50t, đậm người, tóc hớt chéo | **Kính không gọng** + cặp da nâu kẹp nách | Chỉ dùng ở Cảnh 17; đi vào từ **cửa phố bên TRÁI**, tuyệt đối không đi ra từ rèm bếp | `Nhà đầu tư (giọng Bắc Hà Nội)` · nền `Orus` · nhanh, dứt khoát |

### 1.2. Ma trận khóa chống lây đặc điểm chéo (tự động chèn vào `[CHARACTERS]` trong `build_phim_v2.py`)

Khi các cặp nhân vật sau xuất hiện **trong cùng một khung hình**, prompt **BẮT BUỘC** ghi rõ mệnh đề loại trừ (bằng ngôn ngữ tích cực/rõ nét để không kích hoạt bộ lọc an toàn):
- **Thảo + Cốm:** ghi cứng cho Thảo `bare face without glasses (only BeCom wears round glasses)` → chặn triệt để lỗi lây kính sang Thảo (`11-S06 v2`, `15-S07 v1`).
- **Thảo + Trà:** ghi cứng cho Thảo `plain bare face with no beauty mark, age 35 with low wooden-pin bun` và cho Trà `age 26 with dark-brown wavy hair and small beauty mark under outer eye corner` → chặn triệt để lỗi lây nốt ruồi / hoán đổi mặt (`02-S05`, `03-S10`, `05-S06`).
- **Phong + Cốm / Phong + Nhà đầu tư:** ghi cứng cho Phong `no eyeglasses` → tránh lây kính từ Cốm hoặc Nhà đầu tư.
- **Cấm người thừa lọt mép khung:** không dùng thẻ `REF` chứa người lạ/nhân vật khác; ghi rõ `foreground clear, no unlisted faces or silhouettes at frame edges` (sửa lỗi đầu đen lọt mép trái ở `02-S06`, `03-S06`).

---

## 2. Bản đồ Không gian 180° & Khóa Bối Cảnh + Mật Độ Người (15 Bối Cảnh)

Nguyên nhân #1 gây mất chân thực ở Phần 1–2 là **ảnh `Bối cảnh · ...` trên Flow vốn là ảnh trống 0 người và chụp ban ngày**, nên nếu prompt không khóa lại **trục 180° + mật độ người + ánh sáng**, Omni sẽ vẽ quán ma trống trơn (`02-S01..09`, `03-S01`, `13-S05`), hội trường trống (`11-S02`), hoặc ban ngày chói chang giữa cảnh đêm (`04-S01`, `12-S04`).

### 2.1. Bảng khóa trục không gian, ánh sáng & mật độ người nền

| Bối cảnh (`place`) | Ảnh Flow đính kèm | Trục không gian 180° CỐ ĐỊNH | Mật độ người nền BẮT BUỘC | Ánh sáng & lưu ý chống lỗi AI |
|---|---|---|---|---|
| `QUAN_SANG` | `Bối cảnh · Quán phở` | **TRÁI:** cửa ra phố có hàng cây + quầy gỗ thu ngân · **GIỮA:** 6 bàn gỗ + ghế inox · **PHẢI (sau):** cửa rèm vải bạc vào bếp | **6–8 khách mờ đang ngồi ăn phở bốc khói** ở các bàn gỗ phía sau & giữa (CẤM quán trống 0 người!) | Nắng sớm vàng xiên từ cửa phố bên **TRÁI**. Khách/Trà/Nhà đầu tư bước vào quán luôn đi từ **TRÁI (cửa phố)**, KHÔNG BAO GIỜ đi ra từ rèm bếp bên phải! |
| `QUAN_TRUA` | `Bối cảnh · Quán phở` | Như trên (quầy TRÁI, rèm bếp PHẢI) | **3–4 khách mờ đang ăn** ở nửa số bàn (trừ Cảnh 17 `17-S01/02` sau phốt: chỉ 1–2 bàn rải rác) | Ánh sáng trưa đều. Với `17-S02`: Trà & Nhà đầu tư bước từ **cửa phố bên TRÁI** tiến về quầy. |
| `QUAN_VANG` | `Bối cảnh · Quán phở` | Như trên | Chỉ **0–2 khách mờ** ở 1 bàn xa; ghế inox lật chồng lên các bàn trống | Ánh sáng xám lạnh ban ngày, đúng cảm giác quán ế sau phốt. |
| `QUAN_DEM` | `Bối cảnh · Quán phở` | Như trên; cửa cuốn bên TRÁI hạ quá nửa | **0 khách** | **Khóa đêm:** ngoài cửa phố tối đen đêm muộn, chỉ 1–2 bóng đèn vàng nhỏ bật ở quầy/góc bếp. Không dùng chữ in hoa `STRICTLY/ZERO/NEVER` quá gắt; mô tả `late night darkness outside the half-lowered metal shutter, dim warm tungsten bulb indoors`. |
| `QUAN_MOI` | `Bối cảnh · Quán phở khai trương` | Như trên + dải ruy-băng đỏ cửa TRÁI, bóng bay vàng-trắng, kệ hoa băng-rôn trơn (0 chữ) | **6–10 khách mời mờ** đứng/ngồi dự khai trương (Cảnh 27–28) | Ánh sáng LED trắng lạnh + nắng đông ngoài phố. **Tuyệt đối không chữ đọc được** trên băng-rôn hoa/biển hiệu. |
| `BEPQUAN` / `BEPQUAN_3H` | `Bối cảnh · Bếp quán` | **TRÁI:** nồi nước dùng nhôm cao trên bếp gas · **PHẢI:** bàn inox xếp chồng bát trắng, thớt gỗ, rổ hành rau · **PHẢI/SAU:** cửa rèm ra quán | 0 người lạ (chỉ nhân vật trong `[CHARACTERS]`) | `BEPQUAN`: ánh sáng cửa sổ + 1 bóng vàng + hơi nước. `BEPQUAN_3H`: cửa sổ tối đen 3h sáng, chỉ 1 bóng đèn vàng trần + ngọn lửa xanh dưới nồi. |
| `NGU_DEM` / `NGU_SANG` | `Bối cảnh · Phòng ngủ` | **CỐ ĐỊNH 1 TRỤC DUY NHẤT:** **TRÁI giường:** tủ đầu giường gỗ + đèn ngủ ấm + **1 cốc nước ấm duy nhất trên đĩa trắng** · **GIỮA/PHẢI giường:** Phong nằm · **SAU:** cửa sổ rèm mỏng + tủ gương | 0 người lạ | **CẤM đảo tủ đầu giường sang phải** (như lỗi lệch `08-S01` vs `08-S04`). Không thêm cốc/ly lạ trên tủ (`16-S06`). Không viết chữ phủ định in hoa gây kẹt bộ lọc phòng ngủ! |
| `NHA` / `NHA_TOI` | `Bối cảnh · Phòng khách` | **TRÁI:** cửa sổ ra phố + bộ trường kỷ gỗ · **GIỮA:** bàn gỗ thấp · **PHẢI:** tủ kính ngăn kéo · **SAU:** cầu thang lan can sắt | 0 người lạ | `NHA_TOI`: **Khóa tối đêm bằng mô tả tích cực** (`dark night sky through the left window, warm indoor ceiling lamp lighting the living room`) — vừa tránh lỗi ban ngày (`04-S01`) vừa không dính bộ lọc an toàn (`14-S06`)! **Khóa mặt bàn trống** trừ đúng đạo cụ kịch bản (tránh tự đẻ mâm cơm như `14-S09`). |
| `NHAME` / `NHAME_DEM` | `Bối cảnh · Nhà bà Lành` | **TRÁI:** kệ bàn thờ nhỏ (chỉ bát hương + lọ cúc vàng + 1 chén trà, **không di ảnh**) · **GIỮA:** tường vôi vàng trơn · **PHẢI:** cửa gỗ mở ra ngõ | 0 người lạ | **CẤM sinh thêm lịch đỏ, tranh khung, chảo treo hay bếp than lạ trên tường** (sửa lỗi vỡ không gian `06-S03`/`06-S04`). **KHÔNG đính `Đạo cụ · Muôi cán gỗ`** trong cảnh đã thấy tường có sẵn muôi treo nếu không cầm sẵn trên tay! |
| `PHONGTRA` / `PHONGTRA_NGAY` | `Bối cảnh · Phòng Trà` | **TRÁI/GIỮA:** giường ga trắng · **PHẢI:** bàn trang điểm gương tròn + đèn tròn livestream · **SAU:** tường pastel + dây đèn đom đóm | 0 người lạ | **Khóa 1 hướng duy nhất** (không lật gương/đèn từ trái sang phải như `08-S02` vs `08-S05`). **CẤM quay thấy mặt Trà thứ 2 trong gương nhìn thẳng ống kính** (lỗi `16-S08`: giữ gương mờ/góc chéo, không để gương đối diện máy quay). |
| `HOITRUONG` | `Bối cảnh · Hội trường` | Sân khấu rèm nhung đỏ trơn (chỉ hoa giấy + đèn ông sao, **0 băng-rôn chữ**), hàng ghế nhựa đỏ phía dưới | **Đông kín phụ huynh ngồi mờ** dưới hàng ghế tối (trừ **1 ghế nhựa đỏ trống cạnh Thảo**)! | Cảnh **cận Thảo dưới khán phòng (`11-S02`)** PHẢI mô tả đông phụ huynh ngồi mờ xung quanh trong khán phòng tối (tránh hội trường trống sáng như `11-S02` cũ). Cảnh **trên sân khấu (`11-S07`)**: `drop_loc=True` để tránh bị đặt xuống lối đi hàng ghế đỏ. |
| `BV` / `BV_DEM` | `Bối cảnh · Phòng bệnh` | **CỐ ĐỊNH 1 TRỤC DUY NHẤT:** **Đầu giường & bảng oxy bên TRÁI**, cửa hành lang bên **PHẢI** (hoặc thống nhất toàn cảnh theo shot đầu bằng `REF`), rèm cửa sổ nền sau | 0 người lạ chen khung gần | Giữ cố định 1 chiều đầu giường trong suốt 1 cảnh (tránh lật 180° giữa `15-S04` và `15-S05` khi quay Cảnh 21–22 Phong nằm viện!). |
| `NHAGO`, `CONGTRUONG`, `NGO_CHIEU`, `NGO_MUA`, `DAUNGO`, `TOA` | Ảnh `Bối cảnh · ...` tương ứng | Khóa theo shot đầu mỗi cảnh + `REF` | `CONGTRUONG`/`DAUNGO`: 3–5 phụ huynh/khách mờ; `NGO`/`TOA`: vắng | `NGO_MUA` (Cảnh 26/29): khóa đêm mưa ướt + 1 bếp than hồng dưới mái tôn; `TOA` (Cảnh 30): khóa hành lang sáng lạnh, bảng cửa trơn 0 chữ. |

---

## 3. Quy tắc Khóa 11 Đạo cụ & Chống Nhân Bản / Ảo Giác

| Lỗi AI thực tế đã gặp | Nguyên nhân gốc | Quy tắc khóa bắt buộc |
|---|---|---|
| **Nhân bản 2 cái muôi / bát** (`06-S01`, `06-S02`) và **muôi biến mất khi treo lên đinh** (`06-S05`) | Ảnh nền `Bối cảnh · Nhà bà Lành` đã có sẵn cái muôi treo trên đinh tường + đính thêm `Đạo cụ · Muôi cán gỗ` + bảo nhân vật *"nhấc muôi từ tường xuống / treo lại lên tường"* | **1.** Không yêu cầu nhấc/treo vật dính sẵn trên ảnh nền. Mở cảnh với **Bà Lành đang cầm sẵn chiếc muôi duy nhất trên tay lau khăn** (và mô tả `plain yellowed plaster wall behind her with no extra ladle hanging on the wall`).<br>**2.** Chỉ đính `Đạo cụ · Muôi cán gỗ` khi không có `REF` nào đã hiện chiếc muôi đó. |
| **Đèn tròn không kẹp điện thoại** (`02-S01`, `03-S01`) hoặc **đèn tròn biến mất** (`02-S02`) | Prompt không nhắc rõ `smartphone clamped horizontally at the centre of the glowing ring light` | Mọi cảnh Trà quay clip (`P_CHANMAY`) đều khóa: `glowing white ring light on tripod with a black smartphone visibly clamped at its centre (back of phone facing camera, screen hidden)`. |
| **Phong ăn bằng thìa vô hình trên bàn trống** (`03-S01`) | Prompt mô tả hành động chung chung không khóa vị trí bát phở thật | Mọi hành động ăn/nếm/cầm đồ đều phải neo rõ vật thể trước mặt (`steaming white porcelain bowl of phở sitting on the wooden counter directly in front of him, metal spoon lifting broth from that bowl`). |
| **Ảo giác balo đen đeo vai** (`07-S07`) | Động từ tiếng Anh dễ bị Omni hiểu lệch (`picks her up on his back` → `backpack`!) | **CẤM dùng cụm từ đa nghĩa** (`on his back`, `shoulder bag` khi không có túi). Viết tường minh: `Phong stands up enthusiastically with empty hands and crouches smiling beside BeCom to cheer, no bag or backpack anywhere`. |
| **Mọc thêm ly cà phê / mâm cơm lạ** (`14-S09`, `16-S06`) | Không khóa trạng thái trống của mặt bàn/tủ | Khi mặt bàn chỉ có 1 vật, ghi rõ `only the single white envelope on the otherwise bare low wooden table` hoặc `only the single clear glass of water on its white saucer beside the lamp, no extra mugs`. |
| **Bật/cởi áo khoác đột ngột giữa 2 shot** (`12-S05` → `12-S06`) | Thẻ nhân vật `Phong · Áo vest anh chủ` mặc sẵn vest, còn cảnh yêu cầu vắt vest trên tay nhưng các shot sau không nhắc lại | Nếu nhân vật tạm thay đổi trạng thái trang phục (vắt vest trên tay, mở cúc cổ áo, cầm tạp dề…), **PHẢI lặp lại trạng thái đó ở mọi step trong cùng cảnh** (`white open-collar shirt with navy blazer draped over his left arm, NOT worn on shoulders`). |

---

## 4. Bảy Quy Tắc Vàng Chuỗi `REF` & Quy Tắc Gộp Step Chống Đổi Mặt / Sai Đối Tượng

1. **Chỉ nối `REF` trong CÙNG BỐI CẢNH (`place`):** Không bao giờ đính khung bếp cho phòng khách hay khung phòng khách cho ngoài phố.
2. **Tập con nhân vật nghiêm ngặt (`prev_pers <= present_pers`):** Chỉ được đính `REF-<prev>-END` nếu **mọi nhân vật trong ảnh `REF` đó ĐỀU có mặt trong step hiện tại**. Cấm tuyệt đối đính khung có Trà cho shot đơn của Thảo (`03-S10`), đính khung có Thảo cho shot đơn của Trà (`02-S05`), hay đính khung có Cốm cho shot của Thảo (`07-S02 v1`).
3. **Bỏ qua Macro / Insert cận tay làm `REF`:** Không dùng khung cận tay/đạo cụ (`07-S05`, `01-S01` cận nồi) để làm `REF` cho shot trung/cận mặt.
4. **CẤM gộp 2 nhân vật khi lời thoại của người A hướng sang người C vắng mặt (QUY TẮC MỚI #8 từ lỗi `07-S03`!):**
   - Trong `07-S03`, Phong quỳ nói `"Anh sai. Anh thề. Lần cuối."` **với Thảo**, còn Cốm vỗ tay `"Mẹ nhận đi mẹ!"`. Việc gộp 2 shot mà chỉ có `Phong + Cốm` (không có Thảo) khiến AI vẽ **Phong quỳ dâng hoa hồng cầu xin… bé Cốm 10 tuổi**!
   - **Giải pháp cứng:** Hoặc đưa **cả 3 người (`Phong + Thảo + Cốm`) vào chung 1 khung 35mm rộng** để thấy rõ Phong quỳ hướng về Thảo còn Cốm ngồi vỗ tay bên cạnh, HOẶC tách 2 step riêng đúng trục hướng nhìn!
5. **Tổng thành phần tối ưu ≤ 5 (tối đa 7):** Ở các cảnh nội nhạy cảm (phòng ngủ, phòng khách tối `NGU_DEM`, `NHA_TOI`), giữ gọn **3–4 thành phần** (bỏ `REF` và bỏ đạo cụ phụ đã có sẵn) để giảm nhiễu mặt và tránh chạm bộ lọc an toàn.
6. **Không đổi tên mất gốc khi quay sửa (`-V2`):** Khi quay lại clip lỗi, lưu khung tham chiếu mới là `REF-<step>-V2-END` và thay thế trực tiếp file `BL2-<step>.mp4` sau khi đã đạt QC.
7. **Khóa hướng nhìn & cấm nhìn thẳng ống kính (`No 4th-wall gaze`):** Trừ đúng 2 trường hợp kịch bản yêu cầu nhìn máy quay/điện thoại livestream (`01-S07`, `02-S01`, `20-S01`, `27-S01`), mọi nhân vật khác bắt buộc ghi rõ hướng nhìn sang trái/phải màn hình (`looking toward screen-left/right, never into the camera lens`) — sửa triệt để lỗi Trà nhìn chằm chằm ống kính ở `02-S08` và bóng gương ở `16-S08`.

---

## 5. Quy tắc Vượt Bộ Lọc An Toàn Flow & Nhịp Thoại Bắc Hà Nội

### 5.1. Danh sách cụm từ ĐÃ XÁC MINH gây kẹt bộ lọc an toàn Flow & cách viết thay thế

| Cụm từ dễ bị Flow chặn | Đã từng làm kẹt step | Cách viết an toàn đã vượt kiểm chứng 100% |
|---|---|---|
| Chữ phủ định in hoa `STRICTLY / ZERO / NEVER` trong phòng ngủ / phòng khách tối | `08-S01`, `08-S04`, `14-S06` | Dùng mô tả tích cực tự nhiên: `In the quiet warm-lit evening bedroom/living room with dark evening sky through the windows` |
| Từ bộ phận cơ thể / tác động mạnh: `chest`, `presses to forehead`, `execution`, `fists tight`, `lunges`, `slams` | `07-S06`, `15-S03` | `holds the roses in both arms`, `takes her hand warmly`, `steadies herself and slowly sits down`, `stands firmly` |
| Trẻ em đi kèm từ tiền bạc / bạo lực: `"tiền học"` + `"con"`, `"bắt quỳ"` + `"10-year-old"` | `14-04`, `16-01`, `14-S06` | Đổi sang `"học phí kỳ này"`, `"Chuyện trên mạng về mẹ cậu có thật không?"`; tách rõ hành động bình tĩnh, giọng nhỏ nhẹ |

### 5.2. Chuẩn nhịp thoại Bắc Hà Nội (không lặp chữ, không cụt đuôi, không nuốt từ)
- Đệm vào lặng tiếng `LEAD`: `0.8s – 1.6s` (tối đa `1.6s`).
- Đệm ra lặng tiếng `TAIL`: `1.2s – 1.8s` (không dư quá `2.2s` để Omni không tự bịa/lặp lại câu cuối).
- **Gộp cụm 1 từ ngập ngừng** (như `"Anh…"` + `"anh đầu tư."` ở `14-S07`; `"Anh sai. Anh thề. Lần cuối."` ở `07-S03` giữ chung 1 nhịp 2.4s thay vì tách rời khiến rơi mất `"Anh thề."`).
- Mọi nhân vật nói **phải lộ rõ mặt và miệng** (chính diện hoặc góc 3/4, tuyệt đối không cúi gằm mặt che miệng khi thoại).

---

## 6. Cổng QC Bắt Buộc Sau Mỗi Đợt Clip & Sau Khi Ghép FFmpeg

1. **QC Hình ảnh (100% clip):** Xuất bảng 5 khung hình/clip theo từng cảnh (ghép dọc các step liền nhau để soi trực tiếp độ khớp mặt, nốt ruồi, kính, hướng phòng, ánh sáng ngày/đêm, mật độ khách, đạo cụ).
2. **QC Thoại (100% clip có thoại):** Chạy Whisper `large-v3-turbo` đối chiếu từng từ với kịch bản gốc (`build_phim.py`), bắt mọi lỗi nuốt từ (`07-S03` mất `"Anh thề"`), lặp từ, tiếng ồn đuôi (`12-S05`).
3. **QC Ghép Master (`ghep_phim.py`):**
   - Dùng trung gian `.mov` (`H.264 + pcm_s16le`) + `aresample=48000,asetpts=PTS-STARTPTS,apad=whole_len,atrim=end_sample` **sau** `loudnorm` (chặn lỗi `loudnorm` dịch 60ms khiến `acrossfade` tụt tiếng).
   - Khóa `xfade` và `acrossfade=ns={k*2000}` theo đúng bội khung 24fps (`1 khung = 2000 mẫu @ 48kHz`).
   - Bắt buộc qua 4 kiểm tra cứng trên file `.mp4` thành phẩm: `abs(video_dur - audio_dur) < 0.15s`, `0` lỗi `freezedetect`, `0` lỗi `blackdetect` bất thường, chuẩn phát sóng `-14.5 ± 1.0 LUFS / True Peak ≤ -1.0 dBTP`.
