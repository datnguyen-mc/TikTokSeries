---
name: flow-lam-phim
description: >-
  Standard operating procedure for directing, prompting, generating, reviewing,
  and assembling photorealistic Vietnamese live-action drama films on Google Flow
  (Omni 1.2 Flash, 15s multi-shot sequences). Use whenever creating or revising
  Google Flow film scripts, setting age-matched character voices on Flow,
  chaining frames across consecutive scenes (especially hospital/interior scenes),
  checking realism of actions/props/blocking, or editing cuts with effects and
  transitions only (no title cards).
---

# Quy Trình & Chuẩn Prompt Làm Phim Google Flow (`Omni 1.2 Flash · 15s`)

Skill này chuẩn hóa toàn bộ vòng đời làm phim truyện người thật trên **Google Flow** (tham khảo cấu trúc đa góc máy của `cai-ket-cho-tieu-tam` kết hợp khóa giọng trên Flow, nối khung hình liên cảnh, luật tình tiết đời thực và dựng phim không chèn chữ).

Đọc thêm bảng đối chiếu lỗi giả & mẫu giọng theo tuổi tại [references/realism-rules.md](./references/realism-rules.md) và quy chuẩn khóa trục không gian, bộ ảnh bối cảnh đa góc & trạng thái đạo cụ chống lỗi AI tại [references/continuity-and-set-lock.md](./references/continuity-and-set-lock.md) trước khi viết prompt.

**Từ vựng điện ảnh:** khi viết prompt clip, dùng skill [`cinematic-video-prompt`](../cinematic-video-prompt/SKILL.md) để chọn cỡ cảnh, góc máy, chuyển động máy, ánh sáng, màu và soát lỗi model (mục 8), theo bản áp dụng cho kênh tại [references/07-ap-dung-hidden-cinema.md](../cinematic-video-prompt/references/07-ap-dung-hidden-cinema.md). Khi hai skill nói khác nhau, luật của skill này thắng.

---

## 1. Thiết lập Google Flow & Khóa giọng 3 lớp theo độ tuổi

1. **Thông số tạo video bắt buộc:**
   - Model: **`Omni 1.2 Flash`**, chế độ **`Video → Thành phần (Ingredients)`**, tỉ lệ **`16:9`**, độ phân giải **`720p`**, độ dài **`15 giây`**, **`x2`** (tạo 2 bản để chọn bản thật nhất).
   - Tối đa **2–3 nhân vật có tên** trong một clip (đính đúng thẻ trong tab `Nhân vật`, không đính dư).
2. **Khóa giọng theo độ tuổi trên Google Flow (bắt buộc đủ cả 3 lớp):**
   - **Lớp 1 — Preset trên Flow:** Chọn preset khớp giới tính & âm vực (`Gacrux` bà cụ/phụ nữ đứng tuổi, `Sulafat`/`Vindemiatrix` phụ nữ 25–35t, `Kore` phụ nữ 45–55t sắc gọn, `Zephyr` phụ nữ 35–45t sáng sắc, `Achernar` phụ nữ 35–42t dịu nhẹ, `Pulcherrima` phụ nữ quê 55–65t dân dã, `Achird` nam 30–38t trầm hiền, `Alnilam` nam 42–55t to trầm áp đặt, `Schedar` nam 38–45t rụt rè, `Puck` nam 30–38t nhanh lanh).
   - **Lớp 2 — Ô «Tuỳ chỉnh đặc điểm giọng nói» trên Flow (`Nhân vật → Chọn giọng nói`):** Không bao giờ để trống. Điền rõ **tuổi cụ thể + chất giọng + nhịp điệu + vùng miền** (ví dụ bà cụ 72t: `Old Vietnamese grandmother of 72, thin slightly raspy weathered elderly voice with a gentle tremble, slow plain unhurried cadence, warm Northern Hà Nội rural accent.`).
     - *Lưu ý kỹ thuật:* nếu bấm *Xem trước / Lưu giọng nói mới* từ phiên tự động gặp reCAPTCHA (`PUBLIC_ERROR_UNUSUAL_ACTIVITY`), dừng ngay và báo người dùng bấm lưu trực tiếp trên tab Flow, tuyệt đối không tìm cách vượt reCAPTCHA.
   - **Lớp 3 — Khóa nguyên văn trong `[AUDIO]` mọi clip:** Ghi lặp lại nguyên văn mô tả tuổi + chất giọng của từng nhân vật kèm nhịp từng lượt (`fast` / `normal` / `slow`) và sắc thái, khóa chuẩn vùng miền (`standard Hà Nội Northern Vietnamese` hoặc `Southern Sài Gòn Vietnamese` tuỳ phim).

---

## 2. Quy tắc nối tham chiếu khung hình giữa các cảnh liên tiếp

Dùng tính năng gốc **`Lưu khung hình` (Save frame)** ngay trong trình chỉnh sửa video của Google Flow (không cần upload file từ máy):

1. Sau khi tạo xong Clip `N` và kiểm tra trực tiếp chọn ra bản đạt nhất, mở bản đó trong `/edit/...`, tua tới khung sạch nhất và bấm **`Lưu khung hình`**.
2. Đính **`Khung hình đã lưu từ …`** đó vào mục `Thành phần` của Clip `N+1` cùng các thẻ nhân vật cần xuất hiện.
3. **Luật chọn khung nối để không tạo lỗi logic (bắt buộc):**
   - **Không chọn khung có nhân vật cũ sắp biến mất đứng đơ trong hình** nếu Clip `N+1` đổi sang nhóm nhân vật mới (ví dụ Nghĩa đi ra, Kim & Tài vào → hoặc lấy khung chỉ có người bệnh trên giường, hoặc ghi rõ ở giây `0–1s` nhân vật cũ lùi ra ngoài/nhường chỗ rồi mới có người mới vào; tuyệt đối không để nhân vật cũ đứng làm tượng ở Shot 1 rồi tự biến mất ở Shot 2).
   - **Không nối khung mà tư thế tay/đạo cụ đang bị đơ gượng** (ví dụ tay người bệnh đang ngửa lòng bàn tay giữa chừng) → chọn khung có tư thế nghỉ tự nhiên nhất.
   - **Kiểm tra kiến trúc thực trong khung nối trước khi viết bước di chuyển:** nhìn kỹ trong khung đã lưu **cửa ra vào nằm ở mép nào** và **cửa sổ nằm ở đâu** để viết hướng đi vào/ra đúng cửa thật (cấm viết nhân vật quay lưng đi về phía tường hoặc cửa sổ có song sắt).
4. **Luật Móc Nối Đầu–Cuối Giữa Các Clip Liên Tiếp (`14–15s` Clip `N` → `0–1s` Clip `N+1`):**
   - Trong `[SHOT LIST]` của mọi clip phải ghi rõ **2 mốc khóa liền mạch**:
     - `Incoming handoff`: khung giây `0–1s` tiếp nối chính xác vị trí, tư thế, hướng nhìn, đạo cụ và ánh sáng từ giây `14–15s` của clip trước (hoặc khung `Lưu khung hình`).
     - `Outgoing handoff`: giây `14–15s` chốt ở một tư thế/khung sạch rõ ràng để bàn giao trực tiếp cho giây `0–1s` của clip sau (nếu nhân vật sắp rời khỏi cảnh sang clip sau thì cho họ **bước ra mép cửa rõ ràng ở giây `13–15s`**, tuyệt đối không để tự biến mất giữa 2 clip).

---

## 3. Luật tình tiết PHẢI THẬT (Realism Gate — Bắt buộc kiểm trước khi gửi Flow)

Chi tiết đầy đủ xem tại [references/realism-rules.md](./references/realism-rules.md). 6 quy tắc sống còn:

1. **Vật lý & đạo cụ đời thực:**
   - Mọi vật rơi, đặt, cầm, rót phải tuân theo trọng lực và logic không gian thật (không nảy như bóng cao su, không tự dịch chuyển đồ vật từ sân vào cửa bếp ở shot sau).
   - Muốn nhân vật đặt đồ vật lên bàn/tủ (phong bì, thuốc, bát cháo, ấm trà) thì **bề mặt bàn/tủ đó phải được mô tả rõ vị trí trong khung từ giây 0**; tuyệt đối không để nhân vật đặt đồ lên chăn/ngực người bệnh.
   - Đồ vật trơn (hộp bánh quy sắt cũ, phong bì, áo viện) ghi rõ `completely plain painted surface, zero cookie illustrations, zero drawings, zero text`.
2. **Logic cơ thể & bệnh lý (đặc biệt cảnh nằm giường bệnh):**
   - Tư thế người bệnh nằm thật: hai tay thả lỏng tự nhiên trên chăn/sát hông (tay liệt phải thả mềm có dây truyền dán gọn lên mu bàn tay/cẳng tay phải, dây nối lên chai dịch bên cạnh; không giơ ngửa bàn tay cứng đờ).
   - Đạo cụ bệnh viện huyện Việt Nam đời thật: giường sắt sơn cũ, ga trắng hơi nhăn, tủ đầu giường gỗ/inox đặt phích nước nóng, cốc sứ, túi nilon đồ ăn dưới gầm giường, ánh sáng tuýp huỳnh quang hơi lạnh tự nhiên.
3. **Diễn xuất người Việt tiết chế — CẤM diễn lố:**
   - Cấm nhăn trán quá đà, trợn mắt, bĩu môi kịch hóa, vung tay khoa trương (`no theatrical grimacing, no exaggerated facial contortions, no melodramatic hand waving`).
   - Thể hiện cảm xúc bằng chi tiết thật: khựng lại nửa nhịp, tránh ánh mắt, nuốt khan, hạ giọng, ngón tay bấu nhẹ thành giường, thở ra khe khẽ.
4. **Cắt thoại SẠCH trước mốc cắt hình tối thiểu 0,5 giây:**
   - Mỗi lượt thoại của Shot `k` (kết thúc ở giây `T`) **bắt buộc kết thúc chậm nhất ở `T - 0.5s`** (tính theo tốc độ thực tế Omni: `normal` ≈ 3,6 âm tiết/s, `slow` ≈ 3,0 âm tiết/s, `fast` ≈ 4,2 âm tiết/s).
   - **Tuyệt đối không để giọng người A tràn qua mốc cắt sang cận mặt người B** (đặc biệt khi người B đang mấp máy môi im lặng, sẽ tạo lỗi giả như người B nhép theo giọng người A).
5. **Khớp chặt không gian, hướng di chuyển & CẤM "bốc hơi / dịch chuyển tức thời" (Soi bằng mắt khán giả):**
   - Mọi hành động đi vào/rời phòng phải đi về hướng **cửa ra vào thực tế** (mô tả rõ vị trí cửa ở bên trái/phải khung hoặc đi khuất khỏi khung về phía hành lang), không đi thẳng vào cửa sổ hay tường.
   - **Cấm quay lại cùng một khung rộng mà nhân vật vừa ngồi bỗng biến mất:** Nếu Shot trước quay nhân vật A ngồi ở một điểm (vd: gốc cây bưởi), Shot sau quay đạo cụ rơi (quả bưởi) **bắt buộc dùng cận macro sát đất** (không lộ lại khoảng trống nơi A vừa ngồi, hoặc để thấy gấu quần/dép của A trong khung).
   - **Cấm gộp 2 góc ngoài trời na ná nhau cho 2 nhân vật ở 2 nơi khác nhau trong cùng 1 clip 15s:** Muốn cắt sang nhân vật B phản ứng (vd: Nết nghe tiếng gọi), phải chọn bối cảnh có kiến trúc & ánh sáng **khác hẳn** (hiên nhà cột gỗ / trong bếp củi tối) để AI không ghép nhầm nhân vật B vào đúng vị trí nhân vật A.
   - **Khán giả nhận ra ngay nhân vật ở lần đầu xuất hiện:** Lần đầu mỗi nhân vật chính lên hình phải có chi tiết gắn quan hệ rõ ràng (gọi tên, bối cảnh liền kề cổng nhà, hoặc câu thoại xác định vai vế) — không cắt ngang sang nhân vật lạ im lặng khiến khán giả không biết là ai.
   - **Mọi bối cảnh xuất hiện trong phim đều phải có ảnh tham chiếu gốc trên Flow (không để AI tự bịa phòng):** kể cả tiệm spa, hiệu vàng, phòng khách chung cư, nội thất ô tô, sân gửi xe, lán vườn, phòng công chứng — ảnh nền phải hoàn toàn **không chữ, không biển hiệu, không logo** để triệt tiêu 100% lỗi chữ AI ngược trên tường.
6. **An toàn chính sách Google Flow nhưng vẫn chân thật:**
   - Không tả trực diện cảnh người già ngã gục/nằm bất động/tay lạnh, bạo lực tiếp xúc, hay con số tiền nong nhạy cảm cạnh người ốm; thay bằng chi tiết đời thực gián tiếp hợp lý (tựa tay vào cột hiên choáng váng, người thân đỡ ngồi xuống bậc thềm gọi xe, nói giảm *"ít quà"*, *"mỗi nhà góp một phần"*).

---

## 4. Cấu trúc Prompt 15 giây đa góc máy đi từng Step

Mỗi clip 15 giây dùng đúng 8 khối cố định:

1. **Header 1 dòng:** `A 15-second live-action film sequence of N shots, 16:9 widescreen, 24 fps, with hard cuts only at X, Y, Z; ...` (3–4 shot, mỗi shot ≥ 3 giây, cắt đúng giây tròn).
2. **`[STYLE]`**: `Photorealistic documentary-grounded Vietnamese live-action family drama... ARRI Alexa 35, natural skin pores, unpolished lived-in realism, restrained truthful acting` (không bóng bẩy quảng cáo).
3. **`[LIGHTING]`**: Ánh sáng tự nhiên có nguồn sáng thật (nắng sớm hanh, đèn tuýp viện, bóng vàng sợi đốt), không đánh đèn studio giả.
4. **`[LOCATION]`**: Mô tả không gian đời thực chi tiết, khóa rõ vị trí đồ đạc lớn (**giường bên nào, tủ đầu giường bên nào, cửa ra vào bên nào, cửa sổ phía sau**).
5. **`[CHARACTERS]`**: Tối đa 2–3 nhân vật chính; giữ nhất quán ngoại hình, tuổi, khóa continuity (khăn vấn, khuyên vàng, dây truyền tay phải, ngón tay đen dầu).
6. **`[SHOT LIST — N shots, hard cuts only at the marked seconds]`**: Xen kẽ cỡ cảnh (không 2 cỡ giống nhau liền kề), khóa trục 180°, nêu rõ continuity với khung tham chiếu trước; **mỗi dòng Shot (`Shot 1..N`) bắt buộc ghi tường minh cả BỐI CẢNH cụ thể lẫn NHÂN VẬT + TRANG PHỤC đúng theo bối cảnh đó** (đổi trang phục theo đúng bối cảnh: áo cánh nâu ở nhà ↔ áo bệnh nhân khi nằm viện ↔ áo cánh nâu khi xuất viện về nhà) để Flow không bao giờ lẫn nền hoặc đổi nhầm áo giữa các shot.
7. **`[TIMELINE — second by second]`**: **Đúng 15 dòng từ giây 1 đến giây 15 (`- 0–1s (Second 1, Shot 1):` … `- 14–15s (Second 15, Shot N):`)**, mỗi giây quy định rành mạch 1 chuyển động vật lý nối tiếp giây trước, rõ vị trí tay/mắt/đạo cụ, hướng di chuyển theo cửa thật và trạng thái thoại/im lặng; tại mỗi giây cắt shot (`CUT to Shot k`) nhắc rõ bối cảnh + trang phục nhân vật trong khung đó.
8. **`[AUDIO]` & `[AVOID]`**:
   - Tổng 24–52 âm tiết (24–30 âm tiết với clip có đoạn lặng cảm xúc 3–5 giây; 34–52 âm tiết với clip đối thoại nhanh) chia 2–3 lượt rõ nhịp (`fast` / `normal` / `slow`), mỗi lượt kết thúc trước mốc cắt ≥ 0,5 s, giữ 1,5–3 s cuối im lặng phản ứng.
   - Ghi nguyên văn mô tả giọng theo độ tuổi cho từng lượt thoại; cấm nhạc nền, cấm phụ đề, cấm chữ tag `@...` hiện trên màn hình, cấm giọng sai vùng miền, cấm diễn lố.

**Kiểm tra tự động trước khi đưa lên Flow:**
Chạy validator tại [scripts/check_v2_prompt.py](./scripts/check_v2_prompt.py):
```bash
python3 .agents/skills/flow-lam-phim/scripts/check_v2_prompt.py <đường_dẫn_file_prompt.txt>
```

---

## 5. Dựng phim (KHÔNG chèn title/chữ — chỉ hiệu ứng & chuyển cảnh)

- **Không chèn bất kỳ chữ nào lên phim:** không tiêu đề mở đầu, không thẻ thời gian, không tên nhân vật, không phụ đề cứng, không thẻ kết (chỉ chèn khi người dùng yêu cầu riêng cho bản phát hành cuối).
- **Hiệu ứng hình & chuyển cảnh:**
  - Chuẩn hóa `1280×720`, `24 fps`, `yuv420p`; tự động đo và cắt sạch viền đen/bo góc nếu có.
  - Chỉnh màu nhẹ, chân thật và đồng nhất theo bối cảnh (quê ấm thu tự nhiên; bệnh viện lạnh lâm sàng).
  - Chuyển cảnh:
    - Đổi bối cảnh hoặc nhảy mốc thời gian → **`fadeblack` (dip-to-black) 0,4–0,5 s** kèm `acrossfade` âm thanh mượt.
    - Cùng không gian liền khoảnh khắc → **`fade` (cross-dissolve) 0,35–0,4 s** hoặc cắt thẳng + nối đuôi âm nền 0,25–0,3 s (L/J-cut).
    - Mở đầu fade-in 0,45 s, cuối bản fade-out 0,85 s.
- **Chuẩn hóa âm thanh:** cân đều mức thoại từng clip trước khi nối, sau đó chạy EBU R128 hai lượt đạt **`-16.0 LUFS`**, True Peak **`≤ -1.5 dBFS`**, `48 kHz stereo`, độ lệch hình–tiếng **`0.000 s`**.

---

## 6. Cổng soát chất lượng thực tế trước khi gửi duyệt

Bắt buộc **xem trực tiếp khung hình + nghe trực tiếp âm thanh** mọi clip tạo ra (kết hợp skill `review-phim`), loại ngay bản nào mắc dù chỉ 1 lỗi trong danh sách sau:

- [ ] **Lỗi giọng & tuổi:** giọng quá trẻ/già so với tuổi nhân vật, sai vùng miền, lặp từ, cụt âm cuối, hoặc **lời của người A tràn sang lúc mặt người B đang mấp máy môi**.
- [ ] **Lỗi kiến trúc & hướng đi:** nhân vật đi thẳng vào cửa sổ/tường thay vì cửa ra vào; nhân vật cũ đứng đơ như tượng rồi biến mất đột ngột ở góc sau.
- [ ] **Lỗi vật lý & đạo cụ:** đồ vật rơi nảy bất thường, tự dịch chuyển giữa các cảnh, đặt phong bì lên người/chăn thay vì tủ đầu giường, hộp bánh có hình hoạt hình/chữ lỗi, sai bên dây truyền dịch.
- [ ] **Lỗi diễn xuất:** nhăn mặt kịch hóa, trợn mắt, vung tay quá lố, tay người bệnh ngửa đơ bất tự nhiên suốt cảnh.
- [ ] **Lỗi kỹ thuật:** chữ tag `@...` hoặc phụ đề in đè lên hình, logo/watermark, viền đen/bo góc không sửa được, cắt cảnh ngầm ngoài mốc quy định, tiếng ù nhiễu/nhạc nền AI tự sinh.
