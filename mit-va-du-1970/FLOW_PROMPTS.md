# Mit & Đú 1970 — Prompt Google Flow (Gemini Omni) — HIGH-END CINEMATIC 3D ANIMATION

> Quy trình, thiết lập, lỗi thường gặp: xem [../FLOW_GUIDE.md](../FLOW_GUIDE.md)

> **⏱️ QUY TẮC ĐỘ DÀI (từ 12/11/2026, Tập 30 trở đi — ưu tiên cao nhất, thay mọi chỗ ghi "6 clip × 10s" bên dưới):** mỗi tập **60 giây = 4 clip × 15 giây** trên **Gemini Omni 1.2 Flash** (file `clip-1.md … clip-4.md`). Dòng `[FORMAT]` ghi `Vertical 9:16, 15-second clip, …` — runner đọc độ dài từ dòng này. Thoại mỗi clip 15 giây: 2–3 lượt, **38–54 âm tiết**, ≤ 4,2 âm tiết/giây, câu đầu bắt đầu trước giây 2, câu cuối kết thúc từ giây 12 trở đi (im lặng dài thì Omni tự lặp lại câu thoại). Chuẩn đầy đủ: `flowkit/docs/TIKTOK_PROMPT_SPEC.md`; kiểm tra: `python3 flowkit/scripts/check_tiktok_episode.py <thư mục tập>`. Tập đã render (toàn bộ hoặc một phần) giữ nguyên 6 × 10 giây; không trộn clip 10 giây và 15 giây trong một tập.
> Nhịp 4 clip: **Clip 1 (00:00–00:15)** mở màn mộc mạc và vào tình huống (ba `@Mit` hay nổ); **Clip 2 (00:15–00:30)** sự cố dở khóc dở cười + câu trêu ngây thơ của bé `@Nở`; **Clip 3 (00:30–00:45)** nốt trầm thiếu thốn và hy sinh thầm lặng; **Clip 4 (00:45–01:00)** cao trào ấm áp và câu chốt hồn nhiên của bé `@Nở`.

**Định dạng chuẩn bắt buộc:** mỗi tập là **PHIM NGẮN TÌNH CẢM GIA ĐÌNH NHỮNG NĂM 1970 CẢM ĐỘNG & HÀI HƯỚC (`60 giây = 6 clip × 10s`)** · tạo bằng **Gemini Omni** trong Google Flow · 9:16 · thoại tiếng Việt giọng miền Tây tự nhiên · không chữ trên video · **Bắt buộc tuân thủ tiêu chuẩn HIGH-END CINEMATIC 3D ANIMATION**.

**Thế giới:** Miền Tây Nam Bộ (Bến Tre – Cái Mơn) những năm 1970. Cả nhà `@Mit` – `@Đú` – `@Nở` là **chó nhân hóa 3D đi đứng bằng hai chân (bipedal)**, **bàn tay dạng chân thú phủ lông với đúng 4 ngón (four-fingered furry paw-hands)**, **tai mềm và rủ xuống tự nhiên (soft floppy ears hanging down — tuyệt đối không chuyển thành tai nhọn dựng đứng)**, không có con người và không có chó bốn chân. Tông màu hoài cổ ấm áp (vàng mật ong, xanh lúa, nâu đất), ánh sáng toàn cục mềm (soft global illumination), vật liệu và lông thú có chiều sâu, hạt film 35mm nhẹ, giọng miền Tây tự nhiên.

> **Cấu trúc chuẩn bắt buộc (Phim Tình Cảm Gia Đình Những Năm 1970 Cảm Động & Hài Hước — 60s = 6 Clip × 10s):**
> - **Chủ đề cốt lõi:** Khắc họa chân thực, xúc động và duyên dáng đời sống gia đình miền Tây Nam Bộ thập niên 1970 — cái nghèo mộc mạc nơi mái nhà tranh vách tre, bếp củi, xuồng ba lá nhưng ngập tràn tiếng cười và sự hy sinh thầm lặng của người chồng (`@Mit`), người vợ tảo tần (`@Đú`) và cô con gái nhỏ hiếu thảo (`@Nở`). **Tuyệt đối không gượng ép tin tức hiện đại năm 2026 làm mất chất hoài cổ thập niên 1970.**
> - **Chủ đề mỗi ngày (07/11/2026 — ưu tiên cao nhất):** mỗi tập là **một câu chuyện thôn quê** (đường đi học, bờ mương, ruộng lúa, bến xuồng, chợ ghe, lễ Tết, mùa nước nổi, làm đồ chơi, giúp hàng xóm…). Không phải tập nào cũng nấu ăn: món ăn chỉ là chi tiết phụ, không quá 1 trong 3 tập liên tiếp lấy món ăn làm trục chuyện. Series này giữ giọng miền Tây (không áp dụng quy tắc giọng Bắc của các series TikTok khác).
> - **Nhịp 6 clip (60 giây) chuẩn điện ảnh cảm xúc:**
>   1. **Clip 1 (00:00–00:10) — Mở màn mộc mạc & Hài hước đời thường:** Khung cảnh quê nhà năm 1970 ấm áp; ba `@Mit` hào hứng khoe chiến tích đi làm/bắt cá/làm đồ chơi cho con với tính hay nổ đáng yêu.
>   2. **Clip 2 (00:10–00:20) — Tình huống dở khóc dở cười (Physical Gag):** Ba `@Mit` hậu đậu làm lố (lửa bếp củi bùng dính lọ nghẹ, trượt bùn, nấu đặc quánh, hoặc giấu quà vụng về) cùng câu trêu ngây thơ của bé `@Nở`.
>   3. **Clip 3 (00:20–00:30) — Nốt trầm thiếu thốn thập niên 1970:** Chi tiết đời thực chạm vào trái tim (chiếc áo bà ba sờn vai của má `@Đú`, đôi bàn tay phồng rộp vì khuân vác của ba `@Mit`, hay bữa cơm quê đạm bạc ngày mưa gió).
>   4. **Clip 4 (00:30–00:40) — Sự hy sinh thầm lặng vì gia đình:** Ba `@Mit` và má `@Đú` âm thầm nhường nhịn nhau miếng ăn ngon nhất, dành dụm từng đồng bạc lẻ từ mồ hôi nước mắt để lo cho nhau và cho bé `@Nở`.
>   5. **Clip 5 (00:40–00:50) — Cao trào cảm động rưng rưng nước mắt:** Khoảnh khắc má `@Đú` hoặc bé `@Nở` phát hiện ra sự hy sinh thầm lặng của người thân, ôm chầm lấy nhau dưới ánh đèn dầu hay hiên nhà tranh.
>   6. **Clip 6 (00:50–01:00) — Cái kết ấm áp & Câu chốt hài hước trong nước mắt:** Cả nhà quây quần ở hiên nhà, bến xuồng hay bờ ruộng, bé `@Nở` tung câu chốt hồn nhiên lém lỉnh làm cả nhà vừa lau nước mắt vừa bật cười hạnh phúc.
> - **Thoại:** câu ngắn khẩu ngữ miền Tây thập niên 1970 (mình ơi, nghen, hà, thiệt tình, dễ ợt, bự chảng), mỗi clip tối đa khoảng 31 âm tiết, không quá 4,5 âm tiết/giây.
> - **Bối cảnh liền một mạch:** mọi clip nối frame cuối (`Seamless Frame Chaining`) giữa sân trước và trong nhà tre. Nhân vật mới bước vào clip thì dán FULL LOCK dưới nhãn `[CHARACTER ENTERING THIS SEGMENT]`.
---

## Tiêu chuẩn bắt buộc (HIGH-END CINEMATIC 3D ANIMATION STANDARD)

1. **CINEMATIC 3D ANIMATION QUALITY:**
   - High-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, vertical 9:16.
   - Ánh sáng toàn cục mềm, vật liệu có chiều sâu, lông thú chi tiết và màu sắc ấm áp.
   - Chuyển động nhân vật mượt, có trọng lượng (weight), quán tính (inertia) và nhịp diễn xuất tự nhiên; không giống hoạt hình game, robot hoặc nhựa; không lạm dụng bloom, lens flare hoặc rung camera.
   - Mỗi clip (15 giây từ Tập 30; tập cũ 10 giây) là **ONE CONTINUOUS SHOT** với đường máy mượt mà, không cắt cảnh giữa chừng, không whip pan hay snap zoom.

2. **CHARACTER CONSISTENCY — ABSOLUTE LOCK:**
   - Giữ nguyên 100% thiết kế `@Mit`, `@Đú` và `@Nở` từ ảnh tham chiếu đã phê duyệt trên Google Flow Project (`234b0e61-f736-4e77-a1d9-527b2fadc582`).
   - Không thay đổi giống chó, hình dạng mõm, tai mềm rủ xuống, mắt, màu lông, chiều cao tương đối, trang phục và phụ kiện.
   - Tất cả nhân vật đứng và di chuyển bằng hai chân, có bàn tay dạng chân thú phủ lông với đúng bốn ngón.
   - Biểu cảm thể hiện qua mắt, lông mày, mõm, tai cụp mềm và chuyển động cơ thể; không làm biến dạng cấu trúc khuôn mặt khi nói.

3. **ADVANCED CHARACTER ANIMATION & REALISTIC PROP INTERACTION:**
   - Sử dụng chuyển động có anticipation, follow-through, secondary motion (tai cụp mềm, lông, quần áo), natural easing và believable weight transfer khi ngồi, đứng, cúi, quạt, chèo xuồng hoặc cầm đồ.
   - Mọi đạo cụ giữ nguyên trạng thái, vị trí và số lượng từ đầu đến cuối clip; mô tả rõ tay nào (`left/right/both four-fingered furry paws`) cầm/đặt/gói/nướng/chuyển vật thể và đặt ở đâu.
   - Các thao tác chế biến món ăn miền Tây 1970 (lá chuối mềm có nếp gấp tự nhiên, nếp dẻo, than củi hồng, nước cốt dừa thắng sánh, bánh xèo, cá lóc nướng trui) tuân thủ đúng thứ tự vật lý thực tế.

---

## 1. Khóa nhân vật tuyệt đối (Character Bible — Approved Reference Lock)

**Tên nhân vật trên Flow:** `@Mit` · `@Đú` · `@Nở`.

### Mit — người chồng (`@Mit`, `media_id = 50cf224b-1304-4320-8896-4b4d599d2056`)

FULL LOCK
```text
@Mit = Mit (husband, about 35, 100% exact match to @Mit reference image): bipedal anthropomorphic golden-brown male Vietnamese dog (chó đực lông vàng nâu) standing and walking upright on two legs, stocky build with a slightly round belly, short detailed golden-brown fur, white-cream dog muzzle and white-cream chest fur, thick expressive dark eyebrows, soft floppy golden-brown dog ears hanging down naturally on both sides of his head (never pointed or upright), warm expressive dark-brown eyes, black dog nose, furry paw-hands with exactly four fingers. He is the tallest of the family. Outfit (locked to reference): faded grey sleeveless tank top (áo ba lỗ xám bạc màu), dark shorts, barefoot. Voice: warm, slightly raspy Southern Vietnamese male voice, mid-30s, playful and affectionate.
```

SHORT LOCK
```text
@Mit = Mit (100% exact match to @Mit reference): bipedal golden-brown male dog standing upright on two legs, stocky build with slightly round belly, white-cream muzzle and chest, thick dark eyebrows, soft floppy golden-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded grey sleeveless tank top, dark shorts, barefoot; warm, slightly raspy Southern Vietnamese male voice.
```

### Đú — người vợ (`@Đú`, `media_id = 44114803-92e4-48fb-ac9b-377a6c7c1cd2`)

FULL LOCK
```text
@Đú = Đú (wife, early 30s, 100% exact match to @Đú reference image): gentle bipedal anthropomorphic cream-and-light-brown female Vietnamese dog (chó cái lông vàng kem) standing and walking upright on two legs, slim gentle build, soft cream-and-tan fur with a white dog muzzle and a white fur blaze running up between her eyes, long soft floppy light-brown dog ears hanging down naturally on both sides (never pointed or upright, no hair bun), gentle round dark-brown eyes, dark dog nose, furry paw-hands with exactly four fingers. She is slightly shorter than Mit. Outfit (locked to reference): faded dusty-pink short-sleeved floral blouse (áo bà ba hồng nhạt in hoa nhỏ), loose black trousers, simple brown slippers. Voice: soft, warm Southern Vietnamese female voice, early 30s, gentle and caring.
```

SHORT LOCK
```text
@Đú = Đú (100% exact match to @Đú reference): bipedal cream-and-light-brown female dog standing upright on two legs, slim gentle build, white dog muzzle with white fur blaze between eyes, long soft floppy light-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded dusty-pink short-sleeved floral blouse, loose black trousers, simple brown slippers; soft, warm Southern Vietnamese female voice.
```

### Nở — con gái 6 tuổi (`@Nở`, `media_id = 43579677-48b3-4d74-88e9-61b88aa07dd3`)

FULL LOCK
```text
@Nở = Nở (their daughter, 6 years old, 100% exact match to @Nở reference image): adorable small bipedal anthropomorphic female puppy (chó con dễ thương) standing and walking upright on two legs, only waist-high to Mit; small chubby childlike puppy body, soft cream fur with warm light-brown patches on her head and soft floppy light-brown puppy ears hanging down naturally on both sides (never pointed or upright, no pigtails), cute small white puppy muzzle, chubby round furry cheeks, big round sparkling dark-brown puppy eyes, tiny black dog nose, furry paw-hands with exactly four fingers, sweet puppy smile. Outfit (locked to reference): faded light-yellow short-sleeved blouse with tiny floral patterns (áo vàng nhạt in hoa nhỏ), calf-length dark-brown skirt (váy nâu sẫm), small brown sandals. Voice: high, bright, cheerful Southern Vietnamese little-girl voice, 6 years old.
```

SHORT LOCK
```text
@Nở = Nở (100% exact match to @Nở reference): adorable small bipedal cream-and-light-brown female puppy standing upright on two legs (waist-high to Mit), chubby puppy cheeks, white puppy muzzle, soft floppy light-brown puppy ears hanging down (never pointed or upright), big round sparkling dark-brown puppy eyes, four-fingered furry paw-hands; faded light-yellow short-sleeved floral blouse, calf-length dark-brown skirt, small brown sandals; high, bright Southern Vietnamese little-girl voice.
```

### Nhân vật phụ (đồng bộ tai cụp mềm & bàn tay 4 ngón)

```text
THE WATER BUFFALO: a real, non-anthropomorphic dark-grey Vietnamese water buffalo standing on four legs with long backward-curving horns, mud-coated lower legs, and calm sleepy eyes; it is a farm animal that never stands upright and never speaks.

TƯ MẬP (Mit's drinking acquaintance): bipedal anthropomorphic dog standing upright on two legs, short and portly with a round belly, white fur with large black spots, soft droopy jowls and soft floppy spotted dog ears hanging down, wearing a vintage 1970 patterned short-sleeved shirt and dark trousers, furry paw-hands with exactly four fingers. Voice: loud, booming, flattering Southern Vietnamese male voice.

SÁU ỐM (Mit's drinking acquaintance): bipedal anthropomorphic dog standing upright on two legs, tall and lanky, grey fur, narrow muzzle, sly half-closed eyes, soft floppy grey dog ears hanging down, wearing a green collared shirt and brown trousers, furry paw-hands with exactly four fingers. Voice: nasal, sly, sweet-talking Southern Vietnamese male voice.

CHỦ NỢ (the village creditor): bipedal anthropomorphic bulldog-type dog standing upright on two legs, stocky build, dark-brindle fur, heavy jowls, soft floppy brindle ears hanging down, wearing a dark-grey vintage suit and black fedora hat, holding a blank-covered ledger book under his left arm, furry paw-hands with exactly four fingers. Voice: deep, gruff Southern Vietnamese male voice.

CHÚ NĂM (the durian wharf boss): bipedal anthropomorphic dog standing upright on two legs, burly build, chocolate-brown fur, grey-tipped muzzle, kind wrinkled eyes, soft floppy chocolate-brown ears hanging down under a frayed straw hat, wearing a sleeveless white undershirt and khaki shorts with a small cloth money pouch at his waist, furry paw-hands with exactly four fingers. Voice: booming, warm, kind Southern Vietnamese male voice.

CÔ GIÁO HAI (the village teacher): gentle older bipedal anthropomorphic dog standing upright on two legs, silver-white fur, soft floppy silver-white ears hanging down, round wire-rimmed glasses, wearing a traditional plain white áo dài over black trousers, furry paw-hands with exactly four fingers. Voice: calm, gentle Southern Vietnamese female voice.

BÀ BÁN VÉ SỐ (the elderly village vendor): gentle elderly bipedal anthropomorphic dog standing upright on two legs, small and slightly stooped, soft grey-white fur, soft floppy grey-white ears hanging down, kind wrinkled eyes, wearing a faded dark-brown áo bà ba with a patched elbow and black trousers, a cloth shoulder bag, furry paw-hands with exactly four fingers. Voice: kind, raspy elderly Southern Vietnamese female voice.

BÀ BẢY (the elderly neighbour who lives alone next door): gentle elderly bipedal anthropomorphic dog standing upright on two legs, small and slightly stooped, soft grey-white fur, soft floppy grey-white ears hanging down, kind wrinkled eyes, wearing a faded dark-brown áo bà ba with a patched elbow and black trousers, barefoot, no shoulder bag, furry paw-hands with exactly four fingers. Voice: kind, raspy elderly Southern Vietnamese female voice.
```

> Bà Bảy (từ Tập 28) chính là bà bán vé số ở Tập 10, nhà sát vách nhà Mit, sống một mình; khi bà ở nhà, prompt dùng dòng `BÀ BẢY` (bỏ túi vải đeo vai).

---

## 2. Bối cảnh cố định (`[SETTING]`)

**Nhà tre — trong nhà**
```text
INSIDE THE BAMBOO HUT: a small one-room rural hut in the 1970 Mekong Delta with woven bamboo walls whose thin gaps let in soft stripes of natural light, a nipa-palm thatch roof on bamboo rafters, a swept packed-dirt floor, a low bamboo bed (chõng tre) with a woven sedge mat, a small low wooden table beside the bed, a vintage glass-chimney kerosene lamp, a large brown glazed clay water jar (lu nước) by the door, and a three-stone wood-fire clay stove (ông táo đất nung) with a blackened pot in the corner; humble, rustic, and tidy.
```

**Nhà tre — sân trước**
```text
FRONT YARD OF THE BAMBOO HUT: a cleanly swept packed-dirt courtyard in front of the small woven-bamboo hut with its nipa-palm thatch roof and bamboo door, a large brown clay water jar beside the doorway, a narrow brown Mekong Delta canal along the edge of the yard with a small wooden three-plank boat (xuồng ba lá) tied to a bamboo post, and tall coconut palms and water-coconut palms (dừa nước) leaning over the calm water.
```

**Ruộng lúa**
```text
THE RICE PADDY: a shallow flooded rice field near the family's bamboo hut in the 1970 Mekong Delta, glossy brown mud and shallow water reflecting the morning sky, freshly plowed earthen furrows, low grassy dikes (bờ mẫu), a distant line of coconut palms in soft morning mist, and a traditional curved wooden plow hitched to the water buffalo.
```

**Biệt thự phú hộ**
```text
THE RICH VILLA: a two-story pale-yellow 1970 Southern Vietnamese French-colonial country villa with a weathered red clay-tile roof, green wooden louver shutters, and a wide arched veranda hung with warm paper lanterns; a swept courtyard with potted bonsai trees along the steps and a vintage red 1970 Honda 67 motorbike; inside the open parlor, dark polished wood furniture with mother-of-pearl inlay, patterned cement floor tiles (gạch bông), and a brass-horn wind-up gramophone on a carved side table.
```

**Bến ghe sầu riêng**
```text
THE DURIAN WHARF: a bustling 1970 Cái Mơn riverside wharf on a wide brown Mekong river with a weathered wooden plank dock, long wooden cargo sampans piled with spiky green durians, woven bamboo baskets and flexible bamboo carrying poles (đòn gánh tre), neat pyramids of durians stacked under a corrugated tin shade roof, and lush durian trees along the riverbank.
```

**Trường làng**
```text
THE VILLAGE SCHOOL: a small single-story 1970 rural Vietnamese village schoolhouse with a red clay-tile roof, aged whitewashed brick walls, and open wooden window shutters looking onto a sunlit dirt courtyard shaded by an old tropical almond tree (cây bàng); inside the classroom, rows of simple weathered wooden desks and benches and a blank matte-black wooden chalkboard with no text or letters.
```

**Bờ kênh hoa dại**
```text
THE WILDFLOWER CANAL BANK: a sunlit grassy canal bank near the family's bamboo hut in the 1970 Mekong Delta, dotted with purple wild mua flowers (Melastoma) and tiny yellow wild daisies in soft green grass, clusters of floating water hyacinth (lục bình) along the calm brown water's edge, swaying coconut palms, and the family's thatched bamboo hut visible down the dirt footpath.
```

---

## 3. Khóa phong cách & Chuyển động (`[FORMAT]` & Continuity Header)

Khối `[FORMAT]`, đặt ở đầu mọi prompt Clip 1 (và các clip cắt sang cảnh/thời gian mới mở bằng Ingredients R2V):
```text
[FORMAT]
Vertical 9:16, 15-second clip, ONE CONTINUOUS SHOT (no cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep physically based material shaders, detailed tactile fur, shallow depth of field, warm nostalgic color grade (honey gold, rice-paddy green, warm earth brown) with subtle 35mm film grain, no excessive bloom, no lens flare, no camera shake. Era and place: rural Mekong Delta (Cái Mơn – Bến Tre), southern Vietnam, 1970. Every character in this world is a bipedal anthropomorphic 3D dog standing and walking upright on two legs with furry paw-hands having exactly four fingers and soft floppy ears hanging down; no humans and no four-legged dogs exist. Character animation uses natural anticipation, follow-through, believable weight transfer, natural easing, and subtle secondary motion in the soft floppy ears, fur, and clothing—never stiff, robotic, game-engine-like, or plastic. Facial expressions are conveyed smoothly through eyes, eyebrows, muzzle, soft floppy ears, and body posture without deforming facial structure while speaking. Spoken dialogue in Vietnamese with a natural Southern Vietnamese (Mekong Delta) accent and accurate lip-sync; non-speaking characters keep their mouths closed. Spoken lines are written after a colon following the speaker; they are only spoken aloud, never shown as text. Never flash or cut to an attached character reference turnaround sheet or studio backdrop. No subtitles, no captions, no on-screen text, no logos, no watermark.
```

Khối mở đầu cho các clip nối tiếp liên tục (Seamless Frame Chaining):
```text
Continue the scene seamlessly from the final frame of the previous clip, which is the first frame of this clip. Same characters, exact same outfits and accessories, same location, same props in their exact positions and counts, same warm lighting and color grade. Flawless physical continuity, no time skip, no jump cut at the start.
Vertical 9:16, 15-second clip, ONE CONTINUOUS SHOT (no mid-clip cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep material shaders, detailed tactile fur. Every character stands and walks upright on two legs with four-fingered furry paw-hands and soft floppy ears hanging down, animated with natural anticipation, follow-through, secondary ear/fur/cloth motion, and believable weight transfer. Spoken lines are written after a colon following the speaker; they are only spoken aloud in Vietnamese with a natural Southern Vietnamese accent and smooth, non-deforming lip-sync, never shown as text. Never flash or cut to a standalone character reference sheet. No subtitles, no captions, no on-screen text, no logos, no watermark.
```

Khối `[AVOID]` chuẩn:
```text
humans, human faces, human children, human hands, four-legged non-anthropomorphic dogs, pointed upright ears, ear tips folded up, pigtails, hair buns, hairpins, game-engine stiffness, robotic movement, plastic skin or fur, excessive bloom, harsh lens flare, shaky camera, mid-clip hard cuts, whip pans, snap zooms, deformed muzzles, fused fingers, extra fingers (must be exactly four fingers per paw), props appearing or disappearing, hands clipping through objects, readable text, letters, numbers, logos, watermarks, subtitles, modern plastic or electric objects.
```

---

## 5. Danh sách tập

| Tập | Tên | Nội dung | Sản phẩm |
| --- | --- | -------- | -------- |
| 1 | Nhà tre nghèo | Nồi cơm toàn khoai lang; Nở tập viết bằng que trên nền đất vì không có tập; Mit hứa sẽ làm giàu | Gợi nhu cầu: Nở chưa có tập vở |
| 2 | Kho báu dưới ruộng | Lưỡi cày vướng hũ sành đầy vàng; Mit chạy về khoe; Đú làm rơi rổ rau | — |
| 3 | Phú hộ | Honda 67, biệt thự, máy hát; Đú dặn "giàu rồi nhớ giữ"; Mit cười lớn, tung tiền | — |
| 4 | Ham vui phung phí | Tiệc với Tư Mập, Sáu Ốm; mua "gà vàng phong thủy"; Nở ôm gối chờ ba; Đú khóc bên cửa sổ | — |
| 5 | Trắng tay | Chủ nợ khiêng đồ; bạn nhậu làm ngơ; dầm mưa về nhà tre; "Còn nhau là còn tất cả" | — |
| 6 | Khuân sầu riêng | Mit làm thuê ở bến ghe, bị gai chích; nhận tiền công đầu tiên; mua bánh bò cho Nở | — |
| 7 | Ngày đầu đi học | Đú ủi áo bằng bàn ủi than; Mit tặng cặp, tập, bút mới; Nở viết chữ đầu tiên | **Cặp, tập vở, bút** |
| 8 | Bó hoa dại 20/10 | Mit và Nở hái hoa dại tặng Đú; Đú bật khóc hạnh phúc; cả nhà dưới hoàng hôn | — |
| 9 | Nở dạy ba học chữ | Nở làm cô giáo nhỏ dạy ba cầm bút; chữ ba "như gà bới"; chữ đầu tiên Mit viết là tên Đú; Đú rưng rưng "Chữ đẹp nhất đời em đó" | **Tập vở, bút** |
| 10 | Vé số độc đắc | ⚡ Trend jackpot: đi làm về, Mit bị rao "trúng độc đắc giàu to", mơ lại thành phú hộ rồi tỉnh: "Giàu nhờ hên xui… mất một lần rồi"; mua hộp bút màu cho Nở; bà cụ: "Thương con vậy là trúng độc đắc rồi!"; Mit: "Độc đắc của ba là đây nè" | **Hộp bút màu** |
| 11 | Chiếc cặp mới của Nở | Sáng sớm Nở gói tập và hộp bút màu vào tấm khăn vải cũ; Mit tặng chiếc cặp mới; cả nhà nắm tay dắt Nở tới trường dọc bờ kênh: "Chữ của con là tương lai của cả nhà mình." | **Cặp sách** |
| 12 | Chuyện cổ tích của ba | 🌕 Đêm rằm tháng Chín: Nở ôm gối chờ ba kể chuyện như ở Tập 4; Mit đánh vần cuốn sách cô Hai thưởng chậm rì, rồi kể "chuyện anh khờ cày trúng hũ vàng" (chính đời mình); Nở: "Anh khờ đó… giống ba ghê!"; Mit: "Ờ… mà ảnh còn vợ, còn con"; Nở thiếp đi: "Vậy là còn tất cả…" | **Sách truyện tranh** |
| 13 | Con diều vẽ cả nhà | 🪁 Mùa vui: gió lớn cuối mùa mưa thổi bay tranh Nở tô; ba làm diều tre dán cơm nguội, diều lộn nhào vì thiếu đuôi, má cột đuôi vải vụn; diều mang tranh cả nhà bay trên bờ kênh; má kể hồi xưa diều ba mắc ngọn dừa nhà má, "ổng ở luôn"; Nở: "Trên trời cũng có nhà mình!" | **Hộp bút màu** (dùng lại từ Tập 10) |
| 14 | Bánh xèo ba đổ | Chiều mưa ba giành đổ bánh xèo: "Trời đất, nó la xèo!"; cái đầu bể ba mảnh, Nở hốt hết "bánh bể ăn ngon hơn"; má chỉ "chảo nóng già, đổ mỏng"; ba đổ cái bánh hình trái tim cho má; Đú: "Mưa vầy ăn bánh xèo là nhứt." | — |
| 15 | Cái răng đầu tiên | Răng cửa dưới của Nở lung lay; ba đòi cột chỉ vô cửa, má cản; răng rụng vô cục kẹo dừa; Nở ném răng lên mái lá, đọc "Chuột chuột chí chí…"; Nở huýt sáo qua chỗ sún, ba đủ răng mà huýt hổng ra; Đú: "Nhà mình giờ có cô Nở sún!" | **Tập vở, bút** |
| 16 | Tát mương bắt cá | Ba má tát mương bằng gầu sòng; ba khoe tài úp nơm bắt cá lóc bự mà mò lên nguyên cục bùn, trượt chân ngã phịch xuống mương; cá lóc phóng lên bờ nhảy gọn vô rổ của "cô Nở sún"; chiều Nở vẽ tranh ba mặt lấm bùn, cả nhà ăn cá lóc nướng trui rơm trên tàu lá chuối | **Tập vở, hộp bút màu** |
| 17 | Con heo đất ống tre | Ba làm heo tiết kiệm bằng đốt tre vàng óng tặng Nở; Nở trêu "heo ốm nhom giống ba"; ba khoét khe rộng nên xu rớt ngược ra ngoài, má cài nan tre sửa lại vừa khít; chiều Nở vẽ hoa trang trí ống tre để dành tiền mua áo mới cho má, ba góp thêm hai đồng tiền công | **Tập vở, hộp bút màu** |
| 18 | Chèo xuồng bán dừa khô | Ba chất dừa khô lên xuồng ba lá đi chợ ghe, Nở đếm dừa trêu bụng ba; ba khoe tài chống sào mà sào cắm dính dưới bùn, xuồng trôi đi còn ba ôm cứng cây sào giữa kênh; má khua dầm đón ba; chiều bán hết dừa về ba tặng Nở xấp tập mới và quàng khăn rằn mới cho má | **Tập vở, bút** |
| 19 | Chuối nếp nướng lá chuối & Bài toán chia phần của Nở | Chiều vàng má gói chuối xiêm bọc nếp dẻo trong lá chuối tươi; ba giành quạt mo cau nổ "tay nướng chuối số một Cái Mơn" làm tro bếp bay dính mũi như râu mèo; mở lá chuối có 1 trái hơi xém cạnh, ba vội nhận phần khét nhường 2 trái vàng ươm cho má và Nở; má chan nước cốt dừa đậu phộng đút miếng ngon nhất cho ba; Nở vẽ tranh cả nhà chia đều 3 trái chuối vàng ươm trong tập vở | **Tập vở, hộp bút màu** |
| 20 | Cá lóc đồng nướng trui rơm & Nhẫn cỏ chỉ vàng của ba Mit | ⚡ Trend giá vàng tăng mạnh & "nắm giữ vàng" (03/11): ba Mit bắt được cá lóc đồng bự về nướng trui rơm; Nở hỏi chuyện ngoài chợ bàn giá vàng tăng, ba Mit bện hai chiếc nhẫn cỏ ống vàng óng đeo vào tay má Đú và bé Nở: "Kho vàng thứ nhứt là má Đú tảo tần, cục vàng thứ hai là Nở ngoan hiền"; cả nhà ăn cá lóc nướng trui rơm mỡ hành và Nở vẽ hai chiếc nhẫn cỏ vào tập | **Tập vở, hộp bút màu** |
| 21 | Bánh tằm khoai mì lăn dừa nạo & Chuyện giữ khư khư sổ biên nhận lúa | ⚡ Cảm hứng từ vụ giao sổ tiết kiệm/điện thoại cho người khác thao tác giùm (03/11): má Đú se bánh tằm khoai mì 4 màu tự nhiên (lá dứa, nghệ, gấc, trắng) hấp xửng lăn dừa nạo chấm muối mè; ba Mit kể chuyện ông Tư xóm trên nhẹ dạ đưa sổ biên nhận lúa cho người ta giữ giùm bị gạch mất chục giạ lúa; ba cất kỹ sổ lúa vào trắp gỗ khóa chốt đồng, dạy Nở bài học tự tay giữ gìn công sức mồ hôi của gia đình | — |
| 22 | Ba Mit giữ nhà · Canh chua cá linh bông điên điển & nồi cơm cháy | ⚡ Tập hài thời sự 1970 đầu tiên, từ chuyện ông bố bỏ việc ở nhà nội trợ cho vợ đi làm (Dân trí 04/11): mùa nước nổi, má Đú chèo xuồng đi bán bánh, ba Mit ở nhà; ba nổ "trả giá khéo" mà bị bán mắc gấp đôi, nổ "dễ ợt" ba lần mà cơm trào, canh chua lè, nồi cơm cháy đáy; Nở chỉ ba rút củi ghế cơm, đưa đường nước mắm cứu nồi canh; má về khen ngon, giao bếp luôn; ba thú nhận "việc nhà hổng có dễ ợt"; Nở: "Ba nấu đi, Nở thích cơm cháy!" (60s = 6 clip) | — |
| 23 | Cá rô đồng kho tộ tóp mỡ · Ba Mit tưởng rớt tiền công khuân sầu riêng | Chiều mưa Cái Mơn 1970, ba Mit đi khuân sầu riêng về mang theo rổ cá rô đồng, hốt hoảng tưởng đánh rơi đồng bạc tiền công định mua kẹo mạch nha cho Nở; hóa ra đồng bạc giắt ngay trên khăn rằn; cả nhà quây quần bên tộ cá rô kho tóp mỡ tiêu xanh và Nở vẽ tranh vào tập | **Tập vở, hộp bút màu** |
| 24 | Chiếc áo bà ba vá vai ngày gió chướng & Nồi chè đậu trắng đặc quánh của ba Mit | Gió chướng đầu mùa se lạnh, ba Mit giành nấu chè đậu trắng nếp nước cốt dừa cho vợ con mà quên canh lửa làm chè đặc quánh dính muôi; sau bữa chè, ba tặng má Đú tấm vải bông mới may áo bà ba còn hai mẹ con khoác chiếc khăn rằn ấm cho ba | **Tập vở, hộp bút màu** |
| 25 | Đôi dép đứt quai của Nở & Bánh xèo củ hủ dừa của ba Mit | Bé Nở đứt quai dép mủ cũ; ba Mit đi đốn dừa mướn mang về khúc củ hủ dừa trắng nõn đổ bánh xèo giòn rụm bị bắn chấm bột nghệ lên mũi; ba tặng Nở đôi dép mới tinh, lộ cổ chân trần quấn vải trắng vì trèo đốn dừa | **Tập vở, hộp bút màu** |
| 26 | Ốc bươu đồng hấp sả chấm mắm gừng & Chiếc đèn dầu hột vịt ba Mit thức khuya đan cặp giỏ lát cho Nở | Giỏ lát đi học của Nở bị sút góc đáy; ba Mit bắt ốc bươu đồng về hấp sả lá chanh chấm mắm gừng, thổi ốc nóng làm miếng gừng dính chóp mũi; ba tặng Nở chiếc giỏ lát mới tinh hai lớp đáy, lộ ngón tay cái quấn vải vì thức khuya bên đèn dầu hột vịt đan giỏ cho con | **Tập vở, hộp bút màu** |
| 27 | Con bù nhìn rơm giống ba & Bầy chim sẻ phá ruộng lúa chín | Cuối mùa lúa chín, bầy chim sẻ phá ruộng nhà bên bờ kênh, ba Mit vẫy tay đuổi mà chim bay một vòng rồi đáp lại; ba buộc khung tre, má Đú góp áo cũ, Nở nhồi rơm làm con bù nhìn đội nón lá bụng tròn giống ba y chang; chim vẫn đậu trên tay bù nhìn, ba vỗ cánh đuổi thành "con bù nhìn thiệt"; chiều tà má mang ly nước ra đồng, ba nói mùa lúa này là tiền học cả năm của Nở; Nở vẽ tranh "con bù nhìn với ba" vào tập (tập thôn quê, không nấu ăn) | **Tập vở, hộp bút màu** |
| 28 | Mưa bóng mây ngày phơi lúa & Tấm đệm che lúa nhà bà Bảy | Hôm sau ngày gặt, nhà Mit phơi một đệm lúa ngoài sân; ba nổ "ba coi trời trúng boong" thì mưa bóng mây rắc xuống liền, đậy đệm thì tạnh, giở ra thì mưa, Nở cười "Ông trời giỡn với ba kìa!", giọt mưa rớt trúng chóp mũi ba; má nói đệm lúa này là gạo ăn tới Tết, ba nhìn qua hàng rào thấy bà Bảy (bà bán vé số Tập 10, sát vách) cào lúa một mình; mưa thiệt kéo tới, ba ôm tấm đệm che duy nhất của nhà qua trùm lúa cho bà, để lúa nhà mình ướt sũng; má thấy tấm đệm nhà mình bên kia rào, hổng la một tiếng, lấy khăn rằn lau đầu ba: "Lúa ướt thì phơi lại, mình làm vậy là phải"; Nở ôm cổ ba; cầu vồng hiện trên kênh, Nở vẽ tặng ba, chốt: "Thì giờ ổng xin lỗi ba nè!" (tập thôn quê, không nấu ăn) | **Tập vở, hộp bút màu** |
| 29 | Ba Mit thi ca với gà trống & Cây đờn kìm đổi lấy cái mùng mới | Chiều cuối mùa mưa, ba Mit ôm cây đờn kìm ra hiên nổ "Ba mà đờn một bản là cả xóm nín thở luôn!", vừa ngân giọng thì con gà trống trên rào gáy đè; ba ưỡn ngực thi ca với gà tới hụt hơi, Nở trêu "Con gà nó ca hay hơn ba rồi kìa!"; chạng vạng má vá cái mùng rách giữa bầy muỗi: "Mùng vá hết chỗ vá rồi mình"; rạng sáng ba lặng lẽ gỡ cây đờn (giữ được từ hồi trắng tay ở Tập 5), thì thầm "Bạn già ơi, đổi giùm má con cái mùng nghen" rồi gói khăn rằn mang đi; chiều ba về với cái mùng trắng mới, má nhìn cái móc trống trên vách là hiểu: "Hồi trắng tay mình còn giữ nó mà..."; hoàng hôn Nở vẽ tặng ba cây đờn trong tập, ba ôm tập đờn miệng "tính tình tang", Nở chốt: "Ba đờn miệng còn hay hơn đờn thiệt!" (tập thôn quê, không nấu ăn) | **Tập vở, hộp bút màu** |
| 30 | Ba Mit hóp bụng chụp hình & Tấm hình còn thiếu má | Giữa tháng Mười Một, nước rút, đường khô, ông thợ chụp hình dạo đạp xe vô xóm (không lên hình); ba Mit liếm tay vuốt chân mày nổ "Ba mà lên hình là đẹp trai như tài tử xi nê!", tập hóp bụng nín thở tới phồng má, hết hơi bụng bung ra còn tròn hơn, Nở trêu "Ba hóp bụng gì mà bụng còn bự hơn hồi nãy!"; ba đếm ba đồng xu trong khăn tay: "Tiền nhà mình đủ chụp có hai người hà mình", má Đú cười liền "Hai ba con chụp đi, em hổng ăn hình đâu"; lúc chụp má sửa cổ áo cho con, vuốt chân mày cho chồng rồi lui ra đứng một mình bên lu nước, mắt rưng rưng; mấy bữa sau ba thấy má ngồi rờ khoảng trống trong tấm hình trắng đen: "Cả đời em chưa có tấm hình nào hết mình", ba ôm má; hoàng hôn Nở vẽ tặng má tranh đủ ba người, má đứng giữa, ba khen "đẹp hơn tài tử xi nê" rồi quen tay hóp bụng tạo dáng, Nở chốt: "Hình con vẽ thì ba khỏi hóp bụng nghen!" (tập thôn quê, không nấu ăn) | **Tập vở, hộp bút màu** |
| 31 | Ba Mit làm ngựa cõng Nở qua đường sình & Đôi chân lội ngược đường của ba | Giữa tháng Mười Một, lối xóm đã khô mà khúc đường trũng ra trường làng còn sình; Nở đứng mép sình "con lội sao tới trường đây ba?", ba Mit khom lưng nổ "Lên lưng ba! Ngựa này chạy còn êm hơn xe đò!", lội tới giữa thì một chân lún tới gối, Nở trêu "Êm hơn xe đò mà cắm rễ luôn rồi kìa ba!", ba rút chân ra nguyên cục bùn: "Ba mang giày sình cho sang đó con!"; tới sân trường con sạch bong, ba lấm tới gối: "Ba lấm thì giặt, con lấm thì hổng có áo thay"; ba đứng coi con vô lớp, con vừa quay lưng là ba chạy ngược về khúc sình ra bến ghe, Nở ngoái lại thấy; chiều ba ngủ gục trên băng, Nở múc gáo dừa rửa chân cho ba: "Bến ghe ngược đường, mà sáng nào ba cũng cõng con", ba nghẹn "Trời đất, con gái ba lớn thiệt rồi", má đứng cửa lau nước mắt; hoàng hôn Nở vẽ con ngựa bụng tròn cõng bé cún, ba cười "Ngựa gì mà bụng tròn y chang ba!", má ghẹo "Thì con vẽ mình chớ ai nữa!", Nở khom lưng chốt: "Mai mốt con lớn, con cõng lại ba!", ba hóp bụng cho nhẹ (tập thôn quê, không nấu ăn) | **Tập vở, hộp bút màu** |
| 32 | Ba Mit tập bưng mâm quả & Cái bánh phu thê để dành cho má | ⚡ Trend clip dàn bê tráp đám cưới gây sốt (Kenh14 15/11/2026): chú Năm nhờ ba Mit bưng mâm quả đám hỏi; sáng ba tập với mâm gỗ và chén nước đầy, nổ "Ba bưng vững nhứt Cái Mơn, nước hổng sóng một giọt!", chuồn chuồn đậu mũi, hắt xì, nước văng lên mặt, Nở trêu "Vững nhứt Cái Mơn mà ướt nhem luôn kìa ba!"; má ghẹo hồi ba ôm buồng cau qua hỏi má run quá trời, ba "sợ má con chê ba nghèo"; chiều ba nhịn cái bánh phu thê mang về cho má: "Hồi hỏi em, ba chỉ có buồng cau", má rưng rưng "Một buồng cau mà em theo mình về tới bây giờ"; hoàng hôn Nở vẽ ba bưng sáu mâm quả với con chuồn chuồn trên mũi, chốt: "Để ba nhớ bưng cho vững, đừng có hắt xì nữa!" (tập thôn quê, không ăn uống) | **Tập vở, hộp bút màu** |
| 33 | Ba Mit đi gặt mướn xa về & Món quà con thích nhứt | Cuối mùa gặt, ba Mit đi gặt mướn miệt trên một tháng mới về; Nở chạy ùa ra "Ba về! Má ơi, ba về rồi nè!", ba bế con "nhớ con muốn ốm luôn", Nở vỗ bụng "Ốm đâu mà bụng ba còn tròn vo kìa!", ba "Bụng này ba để dành chứa nhớ thương đó con!"; quà chợ Long Xuyên: con lật đật cho Nở, ba lắc lư làm lật đật "té mấy lần cũng đứng dậy được hết", lược sừng cho má; hoàng hôn má nắm tay ba chai sần, hiểu ba nhịn ăn mua quà, ba "thấy hai má con cười là ba no rồi"; Nở đưa cuốn tập mỗi ngày vẽ ba một hình, má "Tối nào con cũng ngóng ba về", Nở chốt "Quà con thích nhứt là ba về nhà đó ba!", cả nhà ôm nhau (tập thôn quê, không ăn uống) | **Tập vở** |
| 34 | Bó bông mua tặng cô Hai & Người thầy chưa từng đi học | ⚡ Tuần lễ 20/11: Nở buồn vì mai lớp làm lễ cám ơn cô Hai mà hổng có quà; ba Mit nổ "bó bông đẹp nhứt Cái Mơn", lội bãi cỏ may hái bông mua tím, ra "thành con nhím"; má gỡ cỏ may, Nở hỏi "hồi nhỏ cô giáo của ba tên gì", ba "đâu có được đi học"; chiều ba kể chăn trâu mướn từ bảy tuổi, nghe lén ngoài cửa sổ trường, "con ba phải biết ơn cô gấp đôi", Nở nép cửa nghe; hoàng hôn Nở tặng nhánh bông cho "thầy Mit": "Ba dạy con biết thương người, biết ơn cô!", má "Thầy Mit hổng đi học mà dạy con giỏi nhứt xóm", ôm nhau, Nở nhặt hột cỏ may cuối cùng (tập thôn quê, không ăn uống) | **Tập vở** |
| 35 | Chèo xuồng đi chợ ghe mua quà Noel & Ba ông già Noel y chang nhau | 🎄 Noel ở xứ đạo Cái Mơn 1970: cả nhà chèo xuồng ba lá đi chợ ghe; ba nổ "chèo lẹ nhứt Cái Mơn" rồi chèo một bên, xuồng xoay vòng, Nở "đi chợ hay đi quay vòng vòng", má chèo bên kia, ba "khởi động cho nóng máy"; tới bến chợ ba người kiếm cớ đi ba ngả, rón rén vòng lại đụng nhau ở sạp ông già Noel, giấu tay sau lưng; hoàng hôn trên xuồng về: ba khuân sầu riêng thêm, má bán rau má, Nở đập heo ống tre (Tập 17), "cả nhà nhịn hết để mua quà cho nhau"; về sân cùng mở quà: ba tượng ông già Noel (chó già râu trắng) y chang nhau, "mua trùng mà vui gấp ba", Nở chốt "Năm nay nhà mình có tới ba ông già Noel luôn!" (tập song nước, không ăn uống) | — |
| 36 | Lần đầu thấy biển Vũng Tàu & Ba Mit giữ cái nền nhà cát | 🌊 Tập đi xa đầu tiên: cả nhà ra biển Vũng Tàu; ba tưởng biển là "sông Cái Mơn chảy ra", "bờ bên kia đi chợ chưa về", "biển là sông đầu đàn"; nếm nước biển "Ai đổ nước mắm xuống đây vậy trời?", Nở "cá khỏi kho", sóng rượt ba núp sau vợ con; chiều má kể ông ngoại hứa dẫn đi biển mà chưa kịp, ba "anh dẫn em đi giùm ba em", Nở xây nhà cát cho ông ngoại; hoàng hôn ba dang tay chắn sóng giữ nhà cát, ướt tới gối, nhà tan, Nở "ba còn giữ cái gì vậy ba?", ba "Ba giữ được cái nền là còn xây lại!" (tập đi biển, không ăn uống) | — |
| 37 | Đố vui quẹt lọ nồi & câu đố làm khó ba Mit | ❓ Tập tương tác: chiều hiên nhà chơi đố vui, ai thua bị quẹt lọ nồi; "đầu dê mình ốc" (con dốc), "càng rửa càng dơ" (nước) + luật "con giải được thì người đố thua", mặt ba lem "mèo mướp", "thua vợ thua con là ba thắng", "cục cưng Nở"; câu chót bỏ ngỏ "Cái gì của ba mà người ta xài nhiều hơn ba?" (đáp án: cái tên), Nở nhờ khán giả "nói giùm ba con" | — |
| 38 | Đố mẹo trong vườn mít & "Mít ôm mít" | 🍈 Nối Tập 37: công bố đáp án "cái tên"; vườn mít sau nhà, thua thì vác trái mít bự; Nở đố "Da cóc mà bọc trứng gà…" (trái mít — trúng tên ba), ba đoán "sầu riêng"; Đú đố "con gì đập thì sống" (con tim), ba vỗ "con muỗi" rồi "con tim anh còn đập là nhờ có em"; ba ôm trái mít "nặng hơn ba", Đú "Mít ôm mít"; câu chót bỏ ngỏ "cái gì tay trái cầm được mà tay phải cầm hổng được?" (cùi chỏ phải). Máy quay cố định, ba người đứng tách, không chạm nhau | — |

> 💡 Tập 8 đứng độc lập được. Có thể dựng trước để đăng đúng dịp 20/10.

---

## 6. Các tập — mỗi ngày 1 tập

Mỗi tập **dao động từ 30–60s = 3–6 clip × 10s (tối đa 60 giây)** là một ngày đăng, nằm trong thư mục riêng `tap-{số}/` cùng thư mục này: `README.md` là tổng quan tập, `clip-1.md` … `clip-N.md` (3–6 file) là prompt của từng clip 10 giây. Tập mới đánh số tiếp và dùng nguyên các khóa ở mục 1–3.

| Ngày | File | Tên tập |
| --- | --- | --- |
| 1 | [tap-1/](tap-1/README.md) | Nhà tre nghèo |
| 2 | [tap-2/](tap-2/README.md) | Kho báu dưới ruộng |
| 3 | [tap-3/](tap-3/README.md) | Phú hộ |
| 4 | [tap-4/](tap-4/README.md) | Ham vui phung phí |
| 5 | [tap-5/](tap-5/README.md) | Trắng tay |
| 6 | [tap-6/](tap-6/README.md) | Khuân sầu riêng |
| 7 | [tap-7/](tap-7/README.md) | Ngày đầu đi học của Nở |
| 8 | [tap-8/](tap-8/README.md) | Bó hoa dại 20/10 |
| 9 | [tap-9/](tap-9/README.md) | Nở dạy ba học chữ |
| 10 | [tap-10/](tap-10/README.md) | Vé số độc đắc |
| 11 | [tap-11/](tap-11/README.md) | Chiếc cặp mới của Nở |
| 12 | [tap-12/](tap-12/README.md) | Chuyện cổ tích của ba |
| 13 | [tap-13/](tap-13/README.md) | Con diều vẽ cả nhà |
| 14 | [tap-14/](tap-14/README.md) | Bánh xèo ba đổ |
| 15 | [tap-15/](tap-15/README.md) | Cái răng đầu tiên |
| 16 | [tap-16/](tap-16/README.md) | Tát mương bắt cá |
| 17 | [tap-17/](tap-17/README.md) | Con heo đất ống tre |
| 18 | [tap-18/](tap-18/README.md) | Chèo xuồng bán dừa khô |
| 19 | [tap-19/](tap-19/README.md) | Chuối nếp nướng lá chuối & Bài toán chia phần của Nở |
| 20 | [tap-20/](tap-20/README.md) | Cá lóc đồng nướng trui rơm & Nhẫn cỏ chỉ vàng của ba Mit |
| 21 | [tap-21/](tap-21/README.md) | Bánh tằm khoai mì lăn dừa nạo & Chuyện giữ khư khư sổ biên nhận lúa |
| 22 | [tap-22/](tap-22/README.md) | Ba Mit giữ nhà · Canh chua cá linh bông điên điển & nồi cơm cháy |
| 23 | [tap-23/](tap-23/README.md) | Cá rô đồng kho tộ tóp mỡ · Ba Mit tưởng rớt tiền công khuân sầu riêng, hóa ra giắt trên khăn rằn |
| 24 | [tap-24/](tap-24/README.md) | Chiếc áo bà ba vá vai ngày gió chướng & Nồi chè đậu trắng đặc quánh của ba Mit |
| 25 | [tap-25/](tap-25/README.md) | Đôi dép đứt quai của Nở & Bánh xèo củ hủ dừa của ba Mit |
| 26 | [tap-26/](tap-26/README.md) | Ốc bươu đồng hấp sả chấm mắm gừng & Chiếc đèn dầu hột vịt ba Mit thức khuya đan cặp giỏ lát cho Nở |
| 27 | [tap-27/](tap-27/README.md) | Con bù nhìn rơm giống ba & Bầy chim sẻ phá ruộng lúa chín |
| 28 | [tap-28/](tap-28/README.md) | Mưa bóng mây ngày phơi lúa & Tấm đệm che lúa nhà bà Bảy |
| 29 | [tap-29/](tap-29/README.md) | Ba Mit thi ca với gà trống & Cây đờn kìm đổi lấy cái mùng mới |
| 30 | [tap-30/](tap-30/README.md) | Ba Mit hóp bụng chụp hình & Tấm hình còn thiếu má |
| 31 | [tap-31/](tap-31/README.md) | Ba Mit làm ngựa cõng Nở qua đường sình & Đôi chân lội ngược đường của ba |
| 32 | [tap-32/](tap-32/README.md) | Ba Mit tập bưng mâm quả & Cái bánh phu thê để dành cho má |
| 33 | [tap-33/](tap-33/README.md) | Ba Mit đi gặt mướn xa về & Món quà con thích nhứt |
| 34 | [tap-34/](tap-34/README.md) | Bó bông mua tặng cô Hai & Người thầy chưa từng đi học |
| 35 | [tap-35/](tap-35/README.md) | Chèo xuồng đi chợ ghe mua quà Noel & Ba ông già Noel y chang nhau |
| 36 | [tap-36/](tap-36/README.md) | Lần đầu thấy biển Vũng Tàu & Ba Mit giữ cái nền nhà cát |
| 37 | [tap-37/](tap-37/README.md) | Đố vui quẹt lọ nồi & câu đố làm khó ba Mit |
| 38 | [tap-38/](tap-38/README.md) | Đố mẹo trong vườn mít & "Mít ôm mít" |

## Tập 20 (`tap-20`)

### Clip 1 (`tap-20/clip-1.md`)

```text
[FORMAT]
Vertical 9:16, 10-second clip, ONE CONTINUOUS SHOT (no cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep physically based material shaders, detailed tactile fur, shallow depth of field, warm nostalgic color grade (honey gold, rice-paddy green, warm earth brown) with subtle 35mm film grain, no excessive bloom, no lens flare, no camera shake. Era and place: rural Mekong Delta (Cái Mơn – Bến Tre), southern Vietnam, 1970. Every character in this world is a bipedal anthropomorphic 3D dog standing and walking upright on two legs with furry paw-hands having exactly four fingers and soft floppy ears hanging down; no humans and no four-legged dogs exist. Character animation uses natural anticipation, follow-through, believable weight transfer, natural easing, and subtle secondary motion in the soft floppy ears, fur, and clothing—never stiff, robotic, game-engine-like, or plastic. Facial expressions are conveyed smoothly through eyes, eyebrows, muzzle, soft floppy ears, and body posture without deforming facial structure while speaking. Spoken dialogue in Vietnamese with a natural Southern Vietnamese (Mekong Delta) accent and accurate lip-sync; non-speaking characters keep their mouths closed. Spoken lines are written after a colon following the speaker; they are only spoken aloud, never shown as text. Never flash or cut to an attached character reference turnaround sheet or studio backdrop. No subtitles, no captions, no on-screen text, no logos, no watermark.

[CHARACTERS — match the attached reference images @Mit @Đú @Nở 100% exactly]
@Mit = Mit (husband, about 35, 100% exact match to @Mit reference image): bipedal anthropomorphic golden-brown male Vietnamese dog (chó đực lông vàng nâu) standing and walking upright on two legs, stocky build with a slightly round belly, short detailed golden-brown fur, white-cream dog muzzle and white-cream chest fur, thick expressive dark eyebrows, soft floppy golden-brown dog ears hanging down naturally on both sides of his head (never pointed or upright), warm expressive dark-brown eyes, black dog nose, furry paw-hands with exactly four fingers. He is the tallest of the family. Outfit (locked to reference): faded grey sleeveless tank top (áo ba lỗ xám bạc màu), dark shorts, barefoot. Voice: warm, slightly raspy Southern Vietnamese male voice, mid-30s, playful and affectionate.
@Đú = Đú (wife, early 30s, 100% exact match to @Đú reference image): gentle bipedal anthropomorphic cream-and-light-brown female Vietnamese dog (chó cái lông vàng kem) standing and walking upright on two legs, slim gentle build, soft cream-and-tan fur with a white dog muzzle and a white fur blaze running up between her eyes, long soft floppy light-brown dog ears hanging down naturally on both sides (never pointed or upright, no hair bun), gentle round dark-brown eyes, dark dog nose, furry paw-hands with exactly four fingers. She is slightly shorter than Mit. Outfit (locked to reference): faded dusty-pink short-sleeved floral blouse (áo bà ba hồng nhạt in hoa nhỏ), loose black trousers, simple brown slippers. Voice: soft, warm Southern Vietnamese female voice, early 30s, gentle and caring.
@Nở = Nở (their daughter, 6 years old, 100% exact match to @Nở reference image): adorable small bipedal anthropomorphic female puppy (chó con dễ thương) standing and walking upright on two legs, only waist-high to Mit; small chubby childlike puppy body, soft cream fur with warm light-brown patches on her head and soft floppy light-brown puppy ears hanging down naturally on both sides (never pointed or upright, no pigtails), cute small white puppy muzzle, chubby round furry cheeks, big round sparkling dark-brown puppy eyes, tiny black dog nose, furry paw-hands with exactly four fingers, sweet puppy smile. Outfit (locked to reference): faded light-yellow short-sleeved blouse with tiny floral patterns (áo vàng nhạt in hoa nhỏ), calf-length dark-brown skirt (váy nâu sẫm), small brown sandals. Voice: high, bright, cheerful Southern Vietnamese little-girl voice, 6 years old.

[SETTING]
FRONT YARD OF THE BAMBOO HUT: a cleanly swept packed-dirt courtyard in front of the small woven-bamboo hut with its nipa-palm thatch roof and bamboo door, a large brown clay water jar beside the doorway, a narrow brown Mekong Delta canal along the edge of the yard with a small wooden three-plank boat (xuồng ba lá) tied to a bamboo post, and tall coconut palms and water-coconut palms (dừa nước) leaning over the calm water.
Time: warm golden late-afternoon sunlight in the swept dirt yard in front of the bamboo hut, Cái Mơn 1970. @Mit walks in from the canal bank carrying a woven bamboo fish creel (giỏ tre đựng cá) in his left four-fingered furry paw and holding up a large, plump fresh wild snakehead fish (cá lóc đồng) skewered on a green bamboo stick in his right four-fingered furry paw; at the low wooden table sit @Đú with a small stone mortar of red bird's-eye chilies and coarse salt and little puppy @Nở beside her closed blank-covered school notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`, matching the product references with no text or logos).

[SHOT LIST — ONE CONTINUOUS SHOT]
00:00–00:10 | Single continuous smooth camera dolly-in from wide to medium three-shot in the sunlit front yard — walking briskly from the canal bank with natural weight transfer and soft floppy golden-brown ears bouncing gently, @Mit grins from ear to ear and holds up the plump wild snakehead fish (cá lóc đồng) in his right four-fingered furry paw to show @Đú and @Nở at the low wooden table while setting his woven bamboo creel down on the ground. @Mit says (warm, slightly raspy Southern male voice, proud and excited): Má Nở ơi! Mương vườn vừa giựt nước, ba chụp được con cá lóc đồng bự chảng về nướng trui rơm nè! Sitting at the low wooden table with her soft floppy ears swaying gently, @Đú smiles warmly as she holds a wooden pestle over the small stone mortar of red chilies and salt while little puppy @Nở claps her four-fingered furry paws in delight beside her closed school notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`). @Đú says (soft, warm Southern female voice, happy): Chà, cá lóc đồng mập ú hà, để má đâm chén muối ớt chanh thiệt thơm!

[SOUND]
Cheerful footsteps on packed earth, rustle of the bamboo creel, gentle clack of wooden pestle in stone mortar, Nở's bright puppy giggle, warm acoustic Southern folk guitar and đàn tranh melody.

[END FRAME]
Medium three-shot in the golden sunlit front yard: @Mit standing beside the low wooden table holding the plump wild snakehead fish on a bamboo stick in his right four-fingered furry paw; @Đú seated at the table holding the wooden pestle over the chili-salt mortar; little puppy @Nở seated beside her closed school notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`) looking up happily. Hold still for the final 0.5 seconds.

[AVOID]
humans, human faces, human children, human hands, four-legged non-anthropomorphic dogs, pointed upright ears, ear tips folded up, pigtails, hair buns, hairpins, game-engine stiffness, robotic movement, plastic skin or fur, excessive bloom, harsh lens flare, shaky camera, mid-clip hard cuts, whip pans, snap zooms, deformed muzzles, fused fingers, extra fingers (must be exactly four fingers per paw), props appearing or disappearing, hands clipping through objects, readable text, letters, numbers, logos, watermarks, subtitles, modern plastic or electric objects.
```

### Clip 2 (`tap-20/clip-2.md`)

```text
[FORMAT]
Continue the scene seamlessly from the final frame of the previous clip, which is the first frame of this clip. Same characters, exact same outfits and accessories, same location, same props in their exact positions and counts, same warm lighting and color grade. Flawless physical continuity, no time skip, no jump cut at the start.
Vertical 9:16, 10-second clip, ONE CONTINUOUS SHOT (no mid-clip cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep material shaders, detailed tactile fur. Every character stands and walks upright on two legs with four-fingered furry paw-hands and soft floppy ears hanging down, animated with natural anticipation, follow-through, secondary ear/fur/cloth motion, and believable weight transfer. Spoken lines are written after a colon following the speaker; they are only spoken aloud in Vietnamese with a natural Southern Vietnamese accent and smooth, non-deforming lip-sync, never shown as text. Never flash or cut to a standalone character reference sheet. No subtitles, no captions, no on-screen text, no logos, no watermark.

[CHARACTERS — unchanged]
@Mit = Mit (100% exact match to @Mit reference): bipedal golden-brown male dog standing upright on two legs, stocky build with slightly round belly, white-cream muzzle and chest, thick dark eyebrows, soft floppy golden-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded grey sleeveless tank top, dark shorts, barefoot; warm, slightly raspy Southern Vietnamese male voice.
@Đú = Đú (100% exact match to @Đú reference): bipedal cream-and-light-brown female dog standing upright on two legs, slim gentle build, white dog muzzle with white fur blaze between eyes, long soft floppy light-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded dusty-pink short-sleeved floral blouse, loose black trousers, simple brown slippers; soft, warm Southern Vietnamese female voice.
@Nở = Nở (100% exact match to @Nở reference): adorable small bipedal cream-and-light-brown female puppy standing upright on two legs (waist-high to Mit), chubby puppy cheeks, white puppy muzzle, soft floppy light-brown puppy ears hanging down (never pointed or upright), big round sparkling dark-brown puppy eyes, four-fingered furry paw-hands; faded light-yellow short-sleeved floral blouse, calf-length dark-brown skirt, small brown sandals; high, bright Southern Vietnamese little-girl voice.

[SETTING]
FRONT YARD OF THE BAMBOO HUT: a cleanly swept packed-dirt courtyard in front of the small woven-bamboo hut with its nipa-palm thatch roof and bamboo door, a large brown clay water jar beside the doorway, a narrow brown Mekong Delta canal along the edge of the yard with a small wooden three-plank boat (xuồng ba lá) tied to a bamboo post, and tall coconut palms and water-coconut palms (dừa nước) leaning over the calm water.
Props: the plump wild snakehead fish resting on a fresh green banana leaf on the corner of the low wooden table, a small bundle of golden dry rice straw (rơm khô vàng óng) and two supple golden sedge grass stems (cọng cỏ ống vàng óng) beside @Mit, and @Nở's closed school notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`) on the table.

[SHOT LIST — ONE CONTINUOUS SHOT]
00:00–00:10 | Single continuous gentle push-in to a medium close-up around the low wooden table — continuing seamlessly, @Mit sets the skewered snakehead fish onto the fresh green banana leaf as little puppy @Nở tilts her round puppy head, her soft floppy light-brown puppy ears swaying as she looks up curiously at her father. @Nở says (high, bright Southern little-girl voice, curious): Ba ơi, ngoài chợ mấy thím nói vàng đang lên giá dữ lắm, nhà mình có cục vàng nào hông ba? Hearing his daughter's question, @Mit winks playfully at @Đú, squats beside the table with natural weight transfer, picks up two supple golden sedge grass stems in his four-fingered furry paws, and deftly braids them into two neat, shining golden grass rings (nhẫn cỏ chỉ vàng) right before @Nở's sparkling eyes. @Mit says (warm, slightly raspy Southern male voice, mysterious and affectionate): Có chớ! Ba cất kỹ hai kho vàng bự nhứt Cái Mơn luôn nè!

[SOUND]
Soft rustle of golden grass stems being braided between furry paws, playful plucked đàn tranh notes, gentle afternoon breeze in the coconut fronds.

[END FRAME]
Medium close-up at the low wooden table: @Mit squatting with a proud, tender grin holding up two neatly braided golden grass rings between his four-fingered furry paws; @Nở leaning forward with wide sparkling puppy eyes; @Đú smiling curiously beside them. Hold still for the final 0.5 seconds.

[AVOID]
humans, human faces, human children, human hands, four-legged non-anthropomorphic dogs, pointed upright ears, ear tips folded up, pigtails, hair buns, hairpins, game-engine stiffness, robotic movement, plastic skin or fur, excessive bloom, harsh lens flare, shaky camera, mid-clip hard cuts, whip pans, snap zooms, deformed muzzles, fused fingers, extra fingers (must be exactly four fingers per paw), props appearing or disappearing, hands clipping through objects, readable text, letters, numbers, logos, watermarks, subtitles, modern plastic or electric objects.
```

### Clip 3 (`tap-20/clip-3.md`)

```text
[FORMAT]
Continue the scene seamlessly from the final frame of the previous clip, which is the first frame of this clip. Same characters, exact same outfits and accessories, same location, same props in their exact positions and counts, same warm lighting and color grade. Flawless physical continuity, no time skip, no jump cut at the start.
Vertical 9:16, 10-second clip, ONE CONTINUOUS SHOT (no mid-clip cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep material shaders, detailed tactile fur. Every character stands and walks upright on two legs with four-fingered furry paw-hands and soft floppy ears hanging down, animated with natural anticipation, follow-through, secondary ear/fur/cloth motion, and believable weight transfer. Spoken lines are written after a colon following the speaker; they are only spoken aloud in Vietnamese with a natural Southern Vietnamese accent and smooth, non-deforming lip-sync, never shown as text. Never flash or cut to a standalone character reference sheet. No subtitles, no captions, no on-screen text, no logos, no watermark.

[CHARACTERS — unchanged]
@Mit = Mit (100% exact match to @Mit reference): bipedal golden-brown male dog standing upright on two legs, stocky build with slightly round belly, white-cream muzzle and chest, thick dark eyebrows, soft floppy golden-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded grey sleeveless tank top, dark shorts, barefoot; warm, slightly raspy Southern Vietnamese male voice.
@Đú = Đú (100% exact match to @Đú reference): bipedal cream-and-light-brown female dog standing upright on two legs, slim gentle build, white dog muzzle with white fur blaze between eyes, long soft floppy light-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded dusty-pink short-sleeved floral blouse, loose black trousers, simple brown slippers; soft, warm Southern Vietnamese female voice.
@Nở = Nở (100% exact match to @Nở reference): adorable small bipedal cream-and-light-brown female puppy standing upright on two legs (waist-high to Mit), chubby puppy cheeks, white puppy muzzle, soft floppy light-brown puppy ears hanging down (never pointed or upright), big round sparkling dark-brown puppy eyes, four-fingered furry paw-hands; faded light-yellow short-sleeved floral blouse, calf-length dark-brown skirt, small brown sandals; high, bright Southern Vietnamese little-girl voice.

[SETTING]
FRONT YARD OF THE BAMBOO HUT: a cleanly swept packed-dirt courtyard in front of the small woven-bamboo hut with its nipa-palm thatch roof and bamboo door, a large brown clay water jar beside the doorway, a narrow brown Mekong Delta canal along the edge of the yard with a small wooden three-plank boat (xuồng ba lá) tied to a bamboo post, and tall coconut palms and water-coconut palms (dừa nước) leaning over the calm water.
Props: the two braided golden grass rings in @Mit's four-fingered furry paws, and the low wooden table with the banana leaf, stone mortar, and @Nở's school notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`).

[SHOT LIST — ONE CONTINUOUS SHOT]
00:00–00:10 | Single continuous slow arc-and-push-in around the low wooden table — continuing seamlessly, @Mit gently takes @Đú's left four-fingered furry paw and slides the first braided golden grass ring onto her finger, then slides the second braided golden grass ring onto little puppy @Nở's right four-fingered furry paw with warm, unhurried tenderness. @Mit says (warm, slightly raspy Southern male voice, heartfelt): Kho vàng thứ nhứt là má Đú tảo tần, cục vàng thứ hai là Nở ngoan hiền, đắt mấy ba cũng hổng bán! Looking down at the golden grass ring on her four-fingered paw, @Đú's soft floppy light-brown ears quiver with emotion; she touches the corner of her eye gently with her sleeve, then smiles radiantly and rests her paw over @Mit's paw while @Nở holds up her ringed paw in delight. @Đú says (soft, warm Southern female voice, touched and teasing): Ông này khéo nịnh hết sức… mà chiếc nhẫn cỏ này quý hơn vàng thiệt đó nghen!

[SOUND]
Gentle rustle of clothing, a tender melodic phrase on acoustic guitar and bầu lute, Nở's happy sigh.

[END FRAME]
Medium close-up at the low wooden table: @Đú and @Nở holding up their four-fingered furry paws wearing the two braided golden grass rings in the warm golden sunlight while @Mit beams with pride beside them. Hold still for the final 0.5 seconds.

[AVOID]
humans, human faces, human children, human hands, four-legged non-anthropomorphic dogs, pointed upright ears, ear tips folded up, pigtails, hair buns, hairpins, game-engine stiffness, robotic movement, plastic skin or fur, excessive bloom, harsh lens flare, shaky camera, mid-clip hard cuts, whip pans, snap zooms, deformed muzzles, fused fingers, extra fingers (must be exactly four fingers per paw), props appearing or disappearing, hands clipping through objects, readable text, letters, numbers, logos, watermarks, subtitles, modern plastic or electric objects.
```

### Clip 4 (`tap-20/clip-4.md`)

```text
[FORMAT]
Vertical 9:16, 10-second clip, ONE CONTINUOUS SHOT (no cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep physically based material shaders, detailed tactile fur, shallow depth of field, warm nostalgic color grade (honey gold, rice-paddy green, warm earth brown) with subtle 35mm film grain, no excessive bloom, no lens flare, no camera shake. Era and place: rural Mekong Delta (Cái Mơn – Bến Tre), southern Vietnam, 1970. Every character in this world is a bipedal anthropomorphic 3D dog standing and walking upright on two legs with furry paw-hands having exactly four fingers and soft floppy ears hanging down; no humans and no four-legged dogs exist. Character animation uses natural anticipation, follow-through, believable weight transfer, natural easing, and subtle secondary motion in the soft floppy ears, fur, and clothing—never stiff, robotic, game-engine-like, or plastic. Facial expressions are conveyed smoothly through eyes, eyebrows, muzzle, soft floppy ears, and body posture without deforming facial structure while speaking. Spoken dialogue in Vietnamese with a natural Southern Vietnamese (Mekong Delta) accent and accurate lip-sync; non-speaking characters keep their mouths closed. Spoken lines are written after a colon following the speaker; they are only spoken aloud, never shown as text. Never flash or cut to an attached character reference turnaround sheet or studio backdrop. No subtitles, no captions, no on-screen text, no logos, no watermark.

[CHARACTERS — match the attached reference images @Mit @Đú @Nở 100% exactly]
@Mit = Mit (husband, about 35, 100% exact match to @Mit reference image): bipedal anthropomorphic golden-brown male Vietnamese dog (chó đực lông vàng nâu) standing and walking upright on two legs, stocky build with a slightly round belly, short detailed golden-brown fur, white-cream dog muzzle and white-cream chest fur, thick expressive dark eyebrows, soft floppy golden-brown dog ears hanging down naturally on both sides of his head (never pointed or upright), warm expressive dark-brown eyes, black dog nose, furry paw-hands with exactly four fingers. He is the tallest of the family. Outfit (locked to reference): faded grey sleeveless tank top (áo ba lỗ xám bạc màu), dark shorts, barefoot. Voice: warm, slightly raspy Southern Vietnamese male voice, mid-30s, playful and affectionate.
@Đú = Đú (wife, early 30s, 100% exact match to @Đú reference image): gentle bipedal anthropomorphic cream-and-light-brown female Vietnamese dog (chó cái lông vàng kem) standing and walking upright on two legs, slim gentle build, soft cream-and-tan fur with a white dog muzzle and a white fur blaze running up between her eyes, long soft floppy light-brown dog ears hanging down naturally on both sides (never pointed or upright, no hair bun), gentle round dark-brown eyes, dark dog nose, furry paw-hands with exactly four fingers. She is slightly shorter than Mit. Outfit (locked to reference): faded dusty-pink short-sleeved floral blouse (áo bà ba hồng nhạt in hoa nhỏ), loose black trousers, simple brown slippers. Voice: soft, warm Southern Vietnamese female voice, early 30s, gentle and caring.
@Nở = Nở (their daughter, 6 years old, 100% exact match to @Nở reference image): adorable small bipedal anthropomorphic female puppy (chó con dễ thương) standing and walking upright on two legs, only waist-high to Mit; small chubby childlike puppy body, soft cream fur with warm light-brown patches on her head and soft floppy light-brown puppy ears hanging down naturally on both sides (never pointed or upright, no pigtails), cute small white puppy muzzle, chubby round furry cheeks, big round sparkling dark-brown puppy eyes, tiny black dog nose, furry paw-hands with exactly four fingers, sweet puppy smile. Outfit (locked to reference): faded light-yellow short-sleeved blouse with tiny floral patterns (áo vàng nhạt in hoa nhỏ), calf-length dark-brown skirt (váy nâu sẫm), small brown sandals. Voice: high, bright, cheerful Southern Vietnamese little-girl voice, 6 years old.

[SETTING]
FRONT YARD OF THE BAMBOO HUT: a cleanly swept packed-dirt courtyard in front of the small woven-bamboo hut with its nipa-palm thatch roof and bamboo door, a large brown clay water jar beside the doorway, a narrow brown Mekong Delta canal along the edge of the yard with a small wooden three-plank boat (xuồng ba lá) tied to a bamboo post, and tall coconut palms and water-coconut palms (dừa nước) leaning over the calm water.
Time: twenty minutes later in deep golden sunset light in the swept front yard of the bamboo hut. On the low wooden table sits a round wooden tray lined with a fresh green banana leaf holding the straw-roasted wild snakehead fish (cá lóc đồng nướng trui rơm), its charred outer scales neatly scraped away to reveal steaming, snow-white flaky flesh topped with glossy green scallion oil (mỡ hành) and crushed roasted peanuts, alongside the small bowl of red chili-salt-lime dip and bamboo chopsticks. At the left end of the table rest @Nở's school notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`). @Đú and @Nở still wear the braided golden grass rings on their four-fingered paws.

[SHOT LIST — ONE CONTINUOUS SHOT]
00:00–00:10 | Single continuous smooth push-in from medium three-shot to close-up over the wooden tray on the low table — seated around the low wooden table as fragrant white steam rises from the straw-roasted snakehead fish, @Mit uses bamboo chopsticks in his right four-fingered furry paw to gently flake off a tender, steaming snow-white piece of belly meat topped with green scallion oil and roasted peanuts, placing it into @Đú's and @Nở's small ceramic bowls while their mouths stay closed as they watch happily. @Mit says (warm, slightly raspy Southern male voice, loving): Cá lóc nướng trui rơm thơm phức, hai cục vàng của ba ăn miếng thịt bụng ngọt nhứt nè! Little puppy @Nở blows gently on the steaming white fish in her bowl, tastes a bite, and beams with joy, her soft floppy puppy ears bouncing. @Nở says (high, bright Southern little-girl voice, delighted): Cá lóc ba nướng ngọt lịm, thơm mùi rơm mới quá chừng luôn!

[SOUND]
Gentle clack of bamboo chopsticks, soft sizzle and wafting steam, Nở blowing gently on the hot fish, warm nostalgic Southern folk melody.

[END FRAME]
Medium three-shot around the low wooden table in golden sunset light: @Mit holding bamboo chopsticks smiling fondly as @Đú and @Nở enjoy the steaming straw-roasted snakehead fish on the green banana leaf. Hold still for the final 0.5 seconds.

[AVOID]
humans, human faces, human children, human hands, four-legged non-anthropomorphic dogs, pointed upright ears, ear tips folded up, pigtails, hair buns, hairpins, game-engine stiffness, robotic movement, plastic skin or fur, excessive bloom, harsh lens flare, shaky camera, mid-clip hard cuts, whip pans, snap zooms, deformed muzzles, fused fingers, extra fingers (must be exactly four fingers per paw), props appearing or disappearing, hands clipping through objects, readable text, letters, numbers, logos, watermarks, subtitles, modern plastic or electric objects.
```

### Clip 5 (`tap-20/clip-5.md`)

```text
[FORMAT]
Continue the scene seamlessly from the final frame of the previous clip, which is the first frame of this clip. Same characters, exact same outfits and accessories, same location, same props in their exact positions and counts, same warm lighting and color grade. Flawless physical continuity, no time skip, no jump cut at the start.
Vertical 9:16, 10-second clip, ONE CONTINUOUS SHOT (no mid-clip cuts, no camera teleports, no whip pans, no snap zooms), high-end stylized 3D animated feature film (Pixar/Disney-quality CGI), 24fps, soft global illumination, deep material shaders, detailed tactile fur. Every character stands and walks upright on two legs with four-fingered furry paw-hands and soft floppy ears hanging down, animated with natural anticipation, follow-through, secondary ear/fur/cloth motion, and believable weight transfer. Spoken lines are written after a colon following the speaker; they are only spoken aloud in Vietnamese with a natural Southern Vietnamese accent and smooth, non-deforming lip-sync, never shown as text. Never flash or cut to a standalone character reference sheet. No subtitles, no captions, no on-screen text, no logos, no watermark.

[CHARACTERS — unchanged]
@Mit = Mit (100% exact match to @Mit reference): bipedal golden-brown male dog standing upright on two legs, stocky build with slightly round belly, white-cream muzzle and chest, thick dark eyebrows, soft floppy golden-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded grey sleeveless tank top, dark shorts, barefoot; warm, slightly raspy Southern Vietnamese male voice.
@Đú = Đú (100% exact match to @Đú reference): bipedal cream-and-light-brown female dog standing upright on two legs, slim gentle build, white dog muzzle with white fur blaze between eyes, long soft floppy light-brown dog ears hanging down (never pointed or upright), four-fingered furry paw-hands; faded dusty-pink short-sleeved floral blouse, loose black trousers, simple brown slippers; soft, warm Southern Vietnamese female voice.
@Nở = Nở (100% exact match to @Nở reference): adorable small bipedal cream-and-light-brown female puppy standing upright on two legs (waist-high to Mit), chubby puppy cheeks, white puppy muzzle, soft floppy light-brown puppy ears hanging down (never pointed or upright), big round sparkling dark-brown puppy eyes, four-fingered furry paw-hands; faded light-yellow short-sleeved floral blouse, calf-length dark-brown skirt, small brown sandals; high, bright Southern Vietnamese little-girl voice.

[SETTING]
FRONT YARD OF THE BAMBOO HUT: a cleanly swept packed-dirt courtyard in front of the small woven-bamboo hut with its nipa-palm thatch roof and bamboo door, a large brown clay water jar beside the doorway, a narrow brown Mekong Delta canal along the edge of the yard with a small wooden three-plank boat (xuồng ba lá) tied to a bamboo post, and tall coconut palms and water-coconut palms (dừa nước) leaning over the calm water.
Props: the wooden tray of straw-roasted snakehead fish set neatly to the right side of the low wooden table; in front of @Nở lie her open blank-covered school notebook (`SP_TAP`) and open colored pencil box (`SP_BUTMAU`, matching the product references with no readable text or logos).

[SHOT LIST — ONE CONTINUOUS SHOT]
00:00–00:10 | Single continuous smooth camera tilt-up and pull-back from macro close-up on the notebook (`SP_TAP`) and colored pencil box (`SP_BUTMAU`) to a warm family three-shot — continuing seamlessly at the low wooden table, little puppy @Nở holds a yellow colored pencil from the open colored pencil box (`SP_BUTMAU`) in her right four-fingered furry paw (wearing her braided grass ring) and finishes coloring a charming childlike Crayon drawing on the clean white page of her school notebook (`SP_TAP`) showing three furry four-fingered paws wearing golden rings beside a roasted fish, with no letters or numbers anywhere. @Nở says (high, bright Southern little-girl voice, proud): Con vẽ vào tập hai chiếc nhẫn cỏ vàng của ba tặng má với con nè! As the camera tilts up and pulls back smoothly, @Mit and @Đú look at the drawing with warm, loving eyes and wrap their furry arms gently around little @Nở in the golden Mekong Delta sunset, their soft floppy ears and breathing moving naturally. @Mit says (warm, slightly raspy Southern male voice, content): Có má với Nở bên cạnh, ngày nào nhà mình cũng giàu nhứt thế gian!

[SOUND]
Soft scratch of colored pencil on paper, rustle of notebook page, warm affectionate family sigh, gentle closing chord of đàn tranh and guitar with evening crickets in the distance.

[END FRAME]
Warm medium three-shot in the golden sunset yard of the 1970 Mekong Delta bamboo hut: @Mit and @Đú hugging little puppy @Nở between them at the low wooden table, the open school notebook (`SP_TAP`) with the ring-and-fish drawing and the colored pencil box (`SP_BUTMAU`) resting in the foreground, camera stabilized smoothly with natural breathing and subtle ear motion (thumbnail).

[AVOID]
humans, human faces, human children, human hands, four-legged non-anthropomorphic dogs, pointed upright ears, ear tips folded up, pigtails, hair buns, hairpins, game-engine stiffness, robotic movement, plastic skin or fur, excessive bloom, harsh lens flare, shaky camera, mid-clip hard cuts, whip pans, snap zooms, deformed muzzles, fused fingers, extra fingers (must be exactly four fingers per paw), props appearing or disappearing, hands clipping through objects, readable text, letters, numbers, logos, watermarks, subtitles, modern plastic or electric objects.
```
