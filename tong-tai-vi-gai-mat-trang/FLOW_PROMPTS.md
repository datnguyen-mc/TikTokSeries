# Tổng Tài Vì Gái Mất Trắng — Bộ 59 Prompt Google Flow Omni (25 Cảnh, 59 Clips × 15s)

- **Không có người dẫn chuyện:** 100% lời thoại do nhân vật nói trên hình — cả 59 clip là thoại khớp khẩu hình. Giọng gốc của mỗi nhân vật (tuổi, chất giọng, giọng Sài Gòn) giữ nguyên văn ở mọi clip để Omni không đổi người nói.
- **Nhịp giọng theo cảnh:** mỗi lượt thoại có nhịp riêng nối sau giọng gốc — **nhanh** (cãi vã, hoảng hốt, rượt đuổi, khoe khoang; tốc độ ×1.2), **vừa** (trò chuyện thường), **chậm** (xúc động, thú nhận, câu chốt lặng người; tốc độ ×0.9). Khung thoại tính theo nhịp nên câu chậm ít chữ hơn. Cả phim: 46 lượt nhanh, 67 lượt vừa, 59 lượt chậm.
- **Thoại nhân vật (Lip-Sync):** clip thoại chỉ mô tả giọng của người nói, không có người dẫn chuyện; mặt và môi người nói luôn thấy rõ.
- **Mật độ:** 59 clips × 15s, tất cả là clip thoại (1 clip có hai lượt thoại); lời nói nằm trong khung riêng bắt đầu từ 0.4s (xem cột *Khung thoại*).
- **Cách tạo trên Flow (runner tự chọn):** 5 clip nối khung cuối (Frames — cùng bối cảnh, không có nhân vật mới), 54 clip ảnh nhân vật (Ingredients), 0 clip chỉ text. Tắt nối khung: `FLOWKIT_CHAIN_LAST_FRAME=0`.
- **Hậu kỳ runner:** không có clip VO nên runner không tăng tốc giọng clip nào; tốc độ nói nằm trong prompt (nhịp từng lượt) để khớp khẩu hình.
- **Màu phim & ánh sáng:** Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.
- **Nguồn dữ liệu:** `PHAN_CANH_OMNI.json` → `python3 flowkit/scripts/build_omni_horror_prompts.py tong-tai-vi-gai-mat-trang` sinh lại toàn bộ clip, README, kịch bản.

---

## Cảnh 01 - Clip 1 (`canh-01/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a grey cardigan over a cream blouse and beige trousers, damp from the rain, clutching an old white rice cooker.
- Wardrobe: in this shot @Diep wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the little boy, locked off.
- Shot 2, 5–10s: 40mm over-the-shoulder shot from behind the little boy onto the mother, locked off.
- Shot 3, 10–15s: 50mm medium shot of the little boy, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Bong hugs a brown teddy bear under a black umbrella and points at the sealed carved door, speaking at an even pace, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Bong keeps speaking at an even pace, eyes fixed on @Diep.
- 2–3s (Shot 1): @Bong keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Bong keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Bong says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep holds an old rice cooker against her chest and draws the boy closer with one arm, speaking slowly and softly, while @Bong listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking slowly and softly, eyes fixed on @Bong.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Bong.
- 10–11s (CUT to Shot 3): @Bong tugs at his mother's sleeve and points at the garden swing, speaking quickly, while @Diep listens with mouth closed.
- 11–12s (Shot 3): @Bong keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Bong keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @Bong says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep looks at the sealed door in the rain, mouth closed, rain dripping from the umbrella. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.4s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking at a natural, even conversational pace, puzzled, small voice): "Mẹ ơi, sao cửa nhà mình có giấy dán vậy? Ai dán vô vậy mẹ?"
- Turn 2, 4.9–9.4s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, quiet, holding back tears): "Nhà mình không còn là nhà mình nữa rồi con. Con đứng sát vô mẹ nè."
- Turn 3, 9.9–13.5s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking quickly in short lively phrases, every word still clear, anxious rush): "Vậy gấu bông của con với cái xích đu ngoài sân có được đem theo không?"
- Pacing: @Bong speaks at an even everyday pace, then @Diep answers slowly and calmly, then @Bong answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: steady rain on stone paving and palm leaves, distant thunder, water dripping from the gate, a car passing on the wet street. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 01 - Clip 2 (`canh-01/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a white school shirt and navy skirt under a clear raincoat, pulling two suitcases.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a grey cardigan over a cream blouse and beige trousers, damp from the rain, clutching an old white rice cooker.
- Wardrobe: in this shot @Linh and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 40mm over-the-shoulder shot from behind the mother onto the teenage girl, gentle handheld drift.
- Shot 2, 4–9s: 50mm medium shot of the mother, gentle handheld drift.
- Shot 3, 9–13s: 85mm close-up of the teenage girl, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the teenage girl and the mother, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh lets go of the two suitcases and turns to her mother, speaking quickly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking quickly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Linh keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep looks down at her phone screen, then puts it away, speaking slowly and softly, while @Linh listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Linh.
- 9–10s (CUT to Shot 3): @Linh stamps one foot in a puddle beside the suitcases, speaking quickly, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @Linh keeps speaking quickly, eyes fixed on @Diep.
- 11–12s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Diep.
- 12–13s (Shot 3): @Linh wipes rain and tears from her cheek with the back of her hand, mouth closed.
- 13–14s (CUT to Shot 4): Nobody speaks; @Linh and @Diep hold still, mouths closed, as the moment settles.
- 14–15s (Shot 4): Nobody speaks; @Linh and @Diep hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.0s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, furious, voice cracking): "Ba đâu rồi mẹ? Ba có biết hôm nay mẹ con mình bị đuổi ra đường không?"
- Turn 2, 4.5–8.7s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, flat and tired): "Ba biết. Ba nhắn là hôm nay ba bận, ba không tới được đâu con."
- Turn 3, 9.2–12.2s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, near tears): "Bận gì mà bận! Nhà mất rồi mà ba còn bận được hả mẹ?"
- Pacing: @Linh speaks quickly, then @Diep answers slowly and calmly, then @Linh answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.2s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: steady rain on stone paving and palm leaves, distant thunder, water dripping from the gate, a car passing on the wet street. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 01 - Clip 3 (`canh-01/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a grey cardigan over a cream blouse and beige trousers, damp from the rain, clutching an old white rice cooker.
- Wardrobe: in this shot @Diep wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 50mm medium shot of the little boy, slow dolly to the side.
- Shot 2, 5–10s: 85mm close-up of the mother, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the mother onto the little boy, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Bong looks up at his mother from under the umbrella, speaking at an even pace, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Bong keeps speaking at an even pace, eyes fixed on @Diep.
- 2–3s (Shot 1): @Bong keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Bong keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Bong says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep kneels down to his height with the rice cooker in her arms, speaking slowly and softly, while @Bong listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking slowly and softly, eyes fixed on @Bong.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Bong.
- 10–11s (CUT to Shot 3): @Bong pats the lid of the rice cooker with his small hand, speaking quickly, while @Diep listens with mouth closed.
- 11–12s (Shot 3): @Bong keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Bong keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @Bong says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep hugs the boy and the rice cooker together, eyes closed, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.4s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking at a natural, even conversational pace, small and worried): "Vậy tối nay mình ngủ ở đâu mẹ? Ở đâu có giường cho con không?"
- Turn 2, 4.9–9.4s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, warm, steadying): "Chỗ nào có cái nồi cơm của mẹ, chỗ đó là nhà mình, con đừng sợ."
- Turn 3, 9.9–13.5s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking quickly in short lively phrases, every word still clear, earnest): "Vậy mẹ ôm cái nồi cho chặt nha mẹ, đừng để nó rớt xuống đất nha."
- Pacing: @Bong speaks at an even everyday pace, then @Diep answers slowly and calmly, then @Bong answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: steady rain on stone paving and palm leaves, distant thunder, water dripping from the gate, a car passing on the wet street. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 01 - Clip 4 (`canh-01/clip-4.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a white school shirt and navy skirt under a clear raincoat, pulling two suitcases.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a grey cardigan over a cream blouse and beige trousers, damp from the rain, clutching an old white rice cooker.
- Wardrobe: in this shot @Linh and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the teenage girl, locked off.
- Shot 2, 5–9s: 40mm over-the-shoulder shot from behind the teenage girl onto the mother, slow pull-back.
- Shot 3, 9–15s: 50mm medium shot of the teenage girl, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh stands beside the suitcases, rain on her hair, staring at the villa, speaking slowly and softly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking slowly and softly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Linh keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Diep.
- 4–5s (Shot 1): @Diep gazes up at the dark windows of the villa, speaking slowly and softly, while @Linh listens with mouth closed.
- 5–6s (CUT to Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Linh.
- 9–10s (CUT to Shot 3): @Linh looks at the swing moving slightly in the wind, speaking at an even pace, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @Linh keeps speaking at an even pace, eyes fixed on @Diep.
- 11–12s (Shot 3): @Linh keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Linh keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): Rain runs down the paper seals on the carved door while @Diep and @Linh stand silent, mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.1s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking slowly and softly, unhurried, with a short natural pause between phrases, breaking): "Mẹ ơi, sao nhà mình lại ra nông nỗi vầy, hả mẹ ơi?"
- Turn 2, 4.6–8.8s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, far away): "Con còn nhớ sáu tháng trước không con? Hồi đó nhà này còn đủ người."
- Turn 3, 9.3–13.8s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking at a natural, even conversational pace, remembering): "Con nhớ chứ. Hồi đó tối nào ba cũng về ăn cơm, còn chở con đi học nữa."
- Pacing: @Linh speaks slowly and calmly, then @Diep answers slowly and calmly, then @Linh answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: steady rain on stone paving and palm leaves, distant thunder, water dripping from the gate, a car passing on the wet street. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 02 - Clip 1 (`canh-02/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 12s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the man in his forties onto the young woman, slow push-in.
- Shot 2, 5–9s: 50mm medium shot of the man in his forties, slow push-in.
- Shot 3, 9–12s: 85mm close-up of the young woman, locked off.
- Shot 4, 12–15s: 35mm medium two-shot of the young woman and the man in his forties, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet perches on the edge of the big desk, talks brightly into a phone on a small tripod and holds up a lipstick, speaking quickly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking quickly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Tuyet keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 4–5s (Shot 1): @Khang leans back in the leather chair and glances toward the glass wall, speaking at an even pace, while @Tuyet listens with mouth closed.
- 5–6s (CUT to Shot 2): @Khang keeps speaking at an even pace, leaning slightly forward.
- 6–7s (Shot 2): @Khang keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 8–9s (Shot 2): @Tuyet turns the phone so its camera sees him and winks, speaking quickly, while @Khang listens with mouth closed.
- 9–10s (CUT to Shot 3): @Tuyet keeps speaking quickly, brows drawn together as the words come.
- 10–11s (Shot 3): @Tuyet keeps speaking quickly, eyes fixed on @Khang.
- 11–12s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 12–13s (CUT to Shot 4): @Khang laughs without a sound and shakes his head, mouth closed.
- 13–14s (Shot 4): Nobody speaks; @Tuyet and @Khang hold still, mouths closed, as the moment settles.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.2s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, bubbly selling voice): "Cả nhà ơi, em đang ngồi trong văn phòng tổng tài nè, son này chốt đơn liền đi!"
- Turn 2, 4.7–8.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, amused, half scolding): "Em livestream ngay phòng anh luôn hả? Nhân viên ngoài kia nhìn vô kìa."
- Turn 3, 8.7–11.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, teasing): "Kệ người ta đi anh! Có tổng tài ngồi sau lưng, đơn mới lên được."
- Pacing: @Tuyet speaks quickly, then @Khang answers at an even everyday pace, then @Tuyet answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 11.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: air conditioning hum, muffled office chatter beyond the glass, phone notification chimes, a soft click of a keyboard. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 02 - Clip 2 (`canh-02/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 8s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: continuing straight from the previous frame, 50mm medium shot of the man in his forties, locked off.
- Shot 2, 4–8s: 85mm close-up of the young woman, locked off.
- Shot 3, 8–13s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the man in his forties and the young woman, locked off.
- Continuity: continues the same moment, place and lighting as the previous shot; Shot 1 keeps the previous framing axis, no jump.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang taps his phone and raises his wrist so the gold watch catches the light, speaking quickly, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking quickly, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @Khang keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 4–5s (CUT to Shot 2): @Tuyet spins the phone toward him and claps her hands, speaking quickly, while @Khang listens with mouth closed.
- 5–6s (Shot 2): @Tuyet keeps speaking quickly, leaning slightly forward.
- 6–7s (Shot 2): @Tuyet keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 8–9s (CUT to Shot 3): @Khang leans back and taps the face of his gold watch, speaking at an even pace, while @Tuyet listens with mouth closed.
- 9–10s (Shot 3): @Khang keeps speaking at an even pace, brows drawn together as the words come.
- 10–11s (Shot 3): @Khang keeps speaking at an even pace, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @Khang keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 13–14s (CUT to Shot 4): @Tuyet blows a kiss toward the phone camera, mouth then closed, while @Khang grins.
- 14–15s (Shot 4): Nobody speaks; @Khang and @Tuyet hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.6s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, showing off): "Được, anh chốt hết cả kho của em luôn, năm trăm triệu, chuyển khoản liền!"
- Turn 2, 4.1–7.7s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, squealing): "Trời ơi, tổng tài chơi lớn dữ vậy! Cả nhà thấy chưa, ảnh chốt hết rồi nè!"
- Turn 3, 8.2–12.5s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, smug): "Đồng hồ này hai tỷ, năm trăm triệu đối với anh chỉ là tiền cà phê thôi."
- Pacing: @Khang speaks quickly, then @Tuyet answers quickly, then @Khang answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: air conditioning hum, muffled office chatter beyond the glass, phone notification chimes, a soft click of a keyboard. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 02 - Clip 3 (`canh-02/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the grey-haired accountant, locked off.
- Shot 2, 5–9s: 40mm over-the-shoulder shot from behind the grey-haired accountant onto the man in his forties, gentle handheld drift.
- Shot 3, 9–15s: 50mm medium shot of the grey-haired accountant, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @ChuTu stands in the doorway holding his worn brown ledger open, speaking at an even pace, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @ChuTu keeps speaking at an even pace, eyes fixed on @Khang.
- 2–3s (Shot 1): @ChuTu keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @ChuTu keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang waves a hand toward the door without looking up, speaking quickly, while @ChuTu listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 9–10s (CUT to Shot 3): @ChuTu closes the ledger and holds it against his chest, speaking slowly and softly, while @Khang listens with mouth closed.
- 10–11s (Shot 3): @ChuTu keeps speaking slowly and softly, eyes fixed on @Khang.
- 11–12s (Shot 3): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 13–14s (Shot 3): @ChuTu nods once and steps back through the doorway, mouth closed; @Khang turns his chair to the window.
- 14–15s (Shot 3): Nobody speaks; @ChuTu and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.7s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking at a natural, even conversational pace, polite but firm): "Anh Khang, tháng này anh rút quỹ quảng cáo năm trăm triệu cho cô này rồi đó."
- Turn 2, 5.2–8.4s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, irritated): "Chú Tư, chuyện truyền thông bây giờ chú không hiểu đâu, chú ra ngoài đi."
- Turn 3, 8.9–13.1s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, quiet warning): "Tôi không hiểu truyền thông, nhưng tôi hiểu sổ sách. Sổ đang âm đó anh."
- Pacing: @ChuTu speaks at an even everyday pace, then @Khang answers quickly, then @ChuTu answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.1s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: air conditioning hum, muffled office chatter beyond the glass, phone notification chimes, a soft click of a keyboard. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 03 - Clip 1 (`canh-03/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 40mm over-the-shoulder shot from behind the mother onto the man in his forties, slow dolly to the side.
- Shot 2, 4–10s: 50mm medium shot of the mother, slow dolly to the side.
- Shot 3, 10–15s: 85mm close-up of the man in his forties, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang walks in loosening his collar, phone in hand, speaking quickly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking quickly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Khang keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep sits very still at the table beside the burnt-down candles, speaking slowly and softly, while @Khang listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking slowly and softly, eyes fixed on @Khang.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Khang.
- 10–11s (CUT to Shot 3): @Khang fishes a small wrapped package out of his jacket, speaking at an even pace, while @Diep listens with mouth closed.
- 11–12s (Shot 3): @Khang keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Khang keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep looks at the package, mouth closed, as @Khang drops into a chair. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.0s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, careless): "Họp với đối tác tới giờ này, mệt muốn chết. Em dọn cơm làm gì nhiều vậy?"
- Turn 2, 4.5–9.8s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, soft but cutting): "Chín giờ rồi anh. Nhà to mấy mà không ai về ăn cơm thì cũng chỉ là cái hộp."
- Turn 3, 10.3–13.6s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, brushing it off): "Em lại nói chuyện văn chương. Thôi, anh có quà cho em đây."
- Pacing: @Khang speaks quickly, then @Diep answers slowly and calmly, then @Khang answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.6s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a ticking wall clock, the soft clink of chopsticks, crickets outside by the pool, the hum of the fridge. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 03 - Clip 2 (`canh-03/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: continuing straight from the previous frame, 50mm medium shot of the man in his forties, slow pull-back.
- Shot 2, 5–10s: 85mm close-up of the mother, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the mother onto the man in his forties, slow pull-back.
- Continuity: continues the same moment, place and lighting as the previous shot; Shot 1 keeps the previous framing axis, no jump.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang slides the package across the marble table, speaking at an even pace, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking at an even pace, eyes fixed on @Diep.
- 2–3s (Shot 1): @Khang keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Diep.
- 4–5s (Shot 1): @Diep unfolds a thin cheap silk scarf and looks at it for a long moment, speaking slowly and softly, while @Khang listens with mouth closed.
- 5–6s (CUT to Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Khang.
- 9–10s (Shot 2): @Khang stands up and leaves his phone face up on the table, speaking quickly, while @Diep listens with mouth closed.
- 10–11s (CUT to Shot 3): @Khang keeps speaking quickly, eyes fixed on @Diep.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Diep.
- 13–14s (Shot 3): @Diep folds the scarf neatly on the table, mouth closed, alone with the candles.
- 14–15s (Shot 3): Nobody speaks; @Khang and @Diep hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, offhand): "Quà kỷ niệm của em nè. Khăn lụa đó, anh lựa kỹ lắm đó nha."
- Turn 2, 4.7–9.2s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, quietly hurt): "Khăn này ngoài chợ bán đầy, mười lăm năm rồi, anh lựa ở đâu vậy anh?"
- Turn 3, 9.7–13.1s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, defensive): "Quà là tấm lòng, em đừng soi giá cả. Thôi anh lên tắm, mệt quá rồi."
- Pacing: @Khang speaks at an even everyday pace, then @Diep answers slowly and calmly, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.1s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a ticking wall clock, the soft clink of chopsticks, crickets outside by the pool, the hum of the fridge. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 03 - Clip 3 (`canh-03/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 8s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; white short-sleeve school shirt, navy pleated skirt, white sneakers.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the teenage girl, locked off.
- Shot 2, 5–8s: 40mm over-the-shoulder shot from behind the teenage girl onto the man in his forties, slow push-in.
- Shot 3, 8–15s: 50mm medium shot of the teenage girl, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh holds up her father's glowing phone at the foot of the stairs, speaking quickly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking quickly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Linh keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Linh keeps speaking quickly, leaning slightly forward.
- 4–5s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang strides back and takes the phone out of her hand, speaking quickly, while @Linh listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Linh.
- 8–9s (CUT to Shot 3): @Linh folds her arms and stares at him, speaking slowly and softly, while @Khang listens with mouth closed.
- 9–10s (Shot 3): @Linh keeps speaking slowly and softly, brows drawn together as the words come.
- 10–11s (Shot 3): @Linh keeps speaking slowly and softly, eyes fixed on @Khang.
- 11–12s (Shot 3): @Linh keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Linh keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang pockets the phone and looks away, mouth closed, while @Linh keeps staring. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.4s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, accusing): "Ba ơi, điện thoại ba mới sáng hình cái túi hàng hiệu, gửi cho em bé nào vậy ba?"
- Turn 2, 4.9–7.9s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, caught out): "Đưa đây cho ba! Quà của đối tác, con nít đừng có tò mò!"
- Turn 3, 8.4–13.7s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking slowly and softly, unhurried, with a short natural pause between phrases, cold): "Đối tác mà ba lưu tên là em bé hả ba? Mẹ ngồi đợi ba từ sáu giờ đó."
- Pacing: @Linh speaks quickly, then @Khang answers quickly, then @Linh answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a ticking wall clock, the soft clink of chopsticks, crickets outside by the pool, the hum of the fridge. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 04 - Clip 1 (`canh-04/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the man in his forties onto the young woman, locked off.
- Shot 2, 5–10s: 50mm medium shot of the man in his forties, locked off.
- Shot 3, 10–15s: 85mm close-up of the young woman, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet turns from the window and plays with the button of his jacket, speaking at an even pace, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes fixed on @Khang.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang laughs and taps her chin, speaking at an even pace, while @Tuyet listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang keeps speaking at an even pace, eyes fixed on @Tuyet.
- 9–10s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 10–11s (CUT to Shot 3): @Tuyet holds out her little finger for a pinky promise, speaking slowly and softly, while @Khang listens with mouth closed.
- 11–12s (Shot 3): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang hooks his little finger around hers, both mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.4s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, soft, wheedling): "Nhưng em muốn căn này đứng tên em, cho em yên tâm. Em sợ lắm anh."
- Turn 2, 4.9–9.4s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, indulgent): "Đứng tên em thì có sao đâu. Của anh thì cũng là của em mà, em lo gì."
- Turn 3, 9.9–13.8s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, sweet, deliberate): "Anh hứa nha. Sau này có chuyện gì, anh cũng không đòi lại đó."
- Pacing: @Tuyet speaks at an even everyday pace, then @Khang answers at an even everyday pace, then @Tuyet answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: distant traffic far below, a soft air-conditioning hum, the clink of wine glasses, faint fireworks far across the river. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 04 - Clip 2 (`canh-04/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 50mm medium shot of the man in his forties, gentle handheld drift.
- Shot 2, 5–9s: 85mm close-up of the young woman, locked off.
- Shot 3, 9–13s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, gentle handheld drift.
- Shot 4, 13–15s: 35mm medium two-shot of the man in his forties and the young woman, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang swirls the wine in his glass and grins at her, speaking at an even pace, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking at an even pace, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @Khang keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 4–5s (Shot 1): @Tuyet smiles over the rim of her glass without blinking, speaking at an even pace, while @Khang listens with mouth closed.
- 5–6s (CUT to Shot 2): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 6–7s (Shot 2): @Tuyet keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 8–9s (Shot 2): @Khang throws his head back laughing and spreads his arms toward the view, speaking quickly, while @Tuyet listens with mouth closed.
- 9–10s (CUT to Shot 3): @Khang keeps speaking quickly, brows drawn together as the words come.
- 10–11s (Shot 3): @Khang keeps speaking quickly, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 13–14s (CUT to Shot 4): @Tuyet keeps smiling while her eyes stay flat, mouth closed, watching him laugh.
- 14–15s (Shot 4): Nobody speaks; @Khang and @Tuyet hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, fishing for praise): "Mà nói thiệt đi, em thương anh vì cái gì? Vì anh đẹp trai hả?"
- Turn 2, 4.7–8.2s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, half joking, eyes cool): "Anh còn tiền thì còn duyên. Anh hết tiền rồi thì hết duyên đó."
- Turn 3, 8.7–12.3s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, laughing loudly): "Ha, em giỡn hoài! Anh mà hết tiền á? Cả đời này không có ngày đó đâu!"
- Pacing: @Khang speaks at an even everyday pace, then @Tuyet answers at an even everyday pace, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.3s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: distant traffic far below, a soft air-conditioning hum, the clink of wine glasses, faint fireworks far across the river. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 05 - Clip 1 (`canh-05/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; purple floral silk blouse, black trousers, a jade bangle, black loafers.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 85mm close-up of the old woman, locked off.
- Shot 2, 4–9s: 40mm over-the-shoulder shot from behind the old woman onto the mother, slow dolly to the side.
- Shot 3, 9–15s: 50mm medium shot of the old woman, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @BaHao points at her daughter-in-law's plain ponytail, speaking quickly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @BaHao keeps speaking quickly, eyes fixed on @Diep.
- 2–3s (Shot 1): @BaHao keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep touches her own hair and lowers her eyes, speaking slowly and softly, while @BaHao listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @BaHao.
- 9–10s (CUT to Shot 3): @BaHao sips her tea with her little finger raised, speaking at an even pace, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @BaHao keeps speaking at an even pace, eyes fixed on @Diep.
- 11–12s (Shot 3): @BaHao keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @BaHao keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): The doorbell rings; @Diep and @BaHao both turn toward the door, mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.0s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking quickly in short lively phrases, every word still clear, scornful): "Tại cô giữ chồng không nổi! Suốt ngày ở nhà nấu cơm, đầu tóc vậy đó!"
- Turn 2, 4.5–9.0s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, hurt, quiet): "Con ở nhà là vì hồi đó má biểu con nghỉ việc nuôi cháu mà má."
- Turn 3, 9.5–13.8s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking at a natural, even conversational pace, lecturing): "Biểu nghỉ thì nghỉ, chứ ai biểu cô để chồng chán? Đàn bà phải biết giữ."
- Pacing: @BaHao speaks quickly, then @Diep answers slowly and calmly, then @BaHao answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an afternoon breeze through the glass doors, a pool filter humming, a teaspoon against china, a doorbell chime. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 05 - Clip 2 (`canh-05/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; purple floral silk blouse, black trousers, a jade bangle, black loafers.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the old woman onto the young woman, slow pull-back.
- Shot 2, 5–10s: 50mm medium shot of the old woman, slow pull-back.
- Shot 3, 10–13s: 85mm close-up of the young woman, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the young woman and the old woman, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet bows slightly in the doorway holding a red-wrapped ginseng box with both hands, speaking at an even pace, while @BaHao listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes fixed on @BaHao.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @BaHao.
- 5–6s (CUT to Shot 2): @BaHao takes the ginseng box and pats the chair beside her, speaking at an even pace, while @Tuyet listens with mouth closed.
- 6–7s (Shot 2): @BaHao keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @BaHao keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @BaHao says the last words, then closes the mouth and looks at @Tuyet.
- 9–10s (Shot 2): @Tuyet sits down and clasps the old woman's hands, speaking quickly, while @BaHao listens with mouth closed.
- 10–11s (CUT to Shot 3): @Tuyet keeps speaking quickly, eyes fixed on @BaHao.
- 11–12s (Shot 3): @Tuyet keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @BaHao.
- 13–14s (CUT to Shot 4): @BaHao beams and touches her pearl earring, mouth closed, while @Tuyet smiles sweetly.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @BaHao hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, sugary, polite): "Dạ con chào bác. Con làm bên công ty anh Khang, con biếu bác hộp sâm Hàn nè."
- Turn 2, 5.4–9.1s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking at a natural, even conversational pace, charmed): "Trời đất, con nhỏ này lễ phép quá ta. Ngồi đi con, ngồi đi."
- Turn 3, 9.6–12.6s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, flattering): "Dạ bác còn trẻ quá, con tưởng bác là chị của anh Khang chứ!"
- Pacing: @Tuyet speaks at an even everyday pace, then @BaHao answers at an even everyday pace, then @Tuyet answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.6s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an afternoon breeze through the glass doors, a pool filter humming, a teaspoon against china, a doorbell chime. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 06 - Clip 1 (`canh-06/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 50mm medium shot of the man in his forties, slow push-in.
- Shot 2, 4–9s: 85mm close-up of the mother, locked off.
- Shot 3, 9–13s: 40mm over-the-shoulder shot from behind the mother onto the man in his forties, slow push-in.
- Shot 4, 13–15s: 35mm medium two-shot of the man in his forties and the mother, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang spreads his hands over the marble table, speaking quickly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking quickly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Khang keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep runs her palm along the wooden back of her chair, speaking slowly and softly, while @Khang listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Khang.
- 9–10s (CUT to Shot 3): @Khang leans back and folds his arms, speaking at an even pace, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @Khang keeps speaking at an even pace, eyes fixed on @Diep.
- 11–12s (Shot 3): @Khang keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Diep.
- 13–14s (CUT to Shot 4): @Diep grips the back of the chair, knuckles white, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @Khang and @Diep hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, businesslike): "Nhà này để anh lo. Em dọn ra ngoài, tháng nào anh cũng gửi tiền cho."
- Turn 2, 4.3–8.5s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, aching): "Nhà này em với anh đóng từng cái ghế từ cái xưởng gỗ mà anh."
- Turn 3, 9.0–12.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, cold): "Chuyện cũ rồi. Bây giờ công ty là của anh, nhà cũng là của anh."
- Pacing: @Khang speaks quickly, then @Diep answers slowly and calmly, then @Khang answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: rain starting on the glass doors, the chandelier humming, a chair scraping on marble. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 06 - Clip 2 (`canh-06/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 8s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The dining room of a luxurious riverside villa in Thảo Điền: a long marble dining table, a crystal chandelier, a glass wine cabinet, tall glass doors opening onto a pool and the river beyond, warm golden light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; white short-sleeve school shirt, navy pleated skirt, white sneakers.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 85mm close-up of the teenage girl, locked off.
- Shot 2, 4–8s: 40mm over-the-shoulder shot from behind the teenage girl onto the man in his forties, locked off.
- Shot 3, 8–13s: 50mm medium shot of the teenage girl, locked off.
- Shot 4, 13–15s: 24mm wide shot of the long marble dining room, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh stands halfway down the staircase gripping the rail, speaking quickly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking quickly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Linh keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Khang.
- 4–5s (CUT to Shot 2): @Khang half rises from his chair and points up the stairs, speaking quickly, while @Linh listens with mouth closed.
- 5–6s (Shot 2): @Khang keeps speaking quickly, leaning slightly forward.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Linh.
- 8–9s (CUT to Shot 3): @Linh looks past him toward her mother's untouched bowl, speaking slowly and softly, while @Khang listens with mouth closed.
- 9–10s (Shot 3): @Linh keeps speaking slowly and softly, brows drawn together as the words come.
- 10–11s (Shot 3): @Linh keeps speaking slowly and softly, eyes fixed on @Khang.
- 11–12s (Shot 3): @Linh keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Khang.
- 13–14s (CUT to Shot 4): @Khang sits back down, jaw tight, mouth closed; @Linh does not move from the stairs.
- 14–15s (Shot 4): Nobody speaks; @Linh and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, shouting): "Ba bỏ mẹ vì con nhỏ livestream đó phải không? Con thấy hết rồi ba ơi!"
- Turn 2, 4.3–7.7s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, barking): "Người lớn nói chuyện, con nít lên phòng! Ai cho con xen vô chuyện của ba?"
- Turn 3, 8.2–12.7s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking slowly and softly, unhurried, with a short natural pause between phrases, trembling): "Ba la con được, nhưng ba nhìn mẹ đi. Mẹ chưa ăn miếng cơm nào hết."
- Pacing: @Linh speaks quickly, then @Khang answers quickly, then @Linh answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: rain starting on the glass doors, the chandelier humming, a chair scraping on marble. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 07 - Clip 1 (`canh-07/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the man in his forties onto the grey-haired accountant, gentle handheld drift.
- Shot 2, 5–9s: 50mm medium shot of the man in his forties, gentle handheld drift.
- Shot 3, 9–15s: 85mm close-up of the grey-haired accountant, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @ChuTu slides a mortgage contract across the desk, speaking slowly and softly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @ChuTu keeps speaking slowly and softly, eyes fixed on @Khang.
- 2–3s (Shot 1): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @ChuTu keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang flicks the contract aside without reading it, speaking quickly, while @ChuTu listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 9–10s (CUT to Shot 3): @ChuTu taps a column of figures in the ledger, speaking at an even pace, while @Khang listens with mouth closed.
- 10–11s (Shot 3): @ChuTu keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @ChuTu keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 13–14s (Shot 3): @Khang stands and turns to the window, mouth closed; @ChuTu waits.
- 14–15s (Shot 3): Nobody speaks; @ChuTu and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, grave): "Biệt thự đã thế chấp cho khoản vay tháng trước. Chị Diệp không hay biết gì."
- Turn 2, 5.4–8.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, dismissive): "Vay để mở rộng thôi, chú lo cái gì! Có tiền về là chuộc lại liền."
- Turn 3, 9.3–13.1s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking at a natural, even conversational pace, blunt): "Tiền về đâu anh? Tiền đang chảy qua tài khoản cô livestream đó hết rồi."
- Pacing: @ChuTu speaks slowly and calmly, then @Khang answers quickly, then @ChuTu answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.1s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a printer whirring outside, the air conditioner, papers rustling, a phone vibrating on wood. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 07 - Clip 2 (`canh-07/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: continuing straight from the previous frame, 50mm medium shot of the grey-haired accountant, slow dolly to the side.
- Shot 2, 6–10s: 85mm close-up of the man in his forties, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the man in his forties onto the grey-haired accountant, slow dolly to the side.
- Continuity: continues the same moment, place and lighting as the previous shot; Shot 1 keeps the previous framing axis, no jump.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @ChuTu takes off his glasses and holds them in his hand, speaking slowly and softly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @ChuTu keeps speaking slowly and softly, eyes fixed on @Khang.
- 2–3s (Shot 1): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @ChuTu keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 5–6s (Shot 1): @Khang points at the door without turning around, speaking quickly, while @ChuTu listens with mouth closed.
- 6–7s (CUT to Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 9–10s (Shot 2): @ChuTu closes the ledger and tucks it under his arm, speaking at an even pace, while @Khang listens with mouth closed.
- 10–11s (CUT to Shot 3): @ChuTu keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @ChuTu keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @ChuTu keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @ChuTu walks out through the glass door, mouth closed; @Khang does not turn. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–5.2s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, heartfelt): "Tôi theo anh từ hồi cái xưởng gỗ còn lợp tôn. Anh dừng lại đi anh Khang."
- Turn 2, 5.7–9.1s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, cutting him off): "Chú nghỉ đi! Từ mai khỏi lên công ty nữa, lương tháng này tôi trả đủ."
- Turn 3, 9.6–13.6s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking at a natural, even conversational pace, sad and calm): "Lương thì anh giữ lại mà trả nợ. Tôi đi, nhưng anh nhớ lời tôi nói."
- Pacing: @ChuTu speaks slowly and calmly, then @Khang answers quickly, then @ChuTu answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.6s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a printer whirring outside, the air conditioner, papers rustling, a phone vibrating on wood. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 08 - Clip 1 (`canh-08/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 12s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The bright atrium of a luxury Sài Gòn shopping mall: a glossy marble floor, blurred designer shop windows with no readable signs, a small café counter, shoppers far away and out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; white short-sleeve school shirt, navy pleated skirt, white sneakers.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 85mm close-up of the teenage girl, locked off.
- Shot 2, 4–9s: 40mm over-the-shoulder shot from behind the teenage girl onto the young woman, slow pull-back.
- Shot 3, 9–12s: 50mm medium shot of the teenage girl, slow pull-back.
- Shot 4, 12–15s: 24mm wide shot of the mall atrium, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh steps in front of the young woman with her school backpack on, speaking quickly, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking quickly, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @Linh keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Tuyet.
- 4–5s (CUT to Shot 2): @Tuyet lowers her sunglasses and looks the girl up and down, shopping bags in hand, speaking at an even pace, while @Linh listens with mouth closed.
- 5–6s (Shot 2): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 6–7s (Shot 2): @Tuyet keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @Linh.
- 8–9s (Shot 2): @Linh clenches the straps of her backpack, speaking quickly, while @Tuyet listens with mouth closed.
- 9–10s (CUT to Shot 3): @Linh keeps speaking quickly, brows drawn together as the words come.
- 10–11s (Shot 3): @Linh keeps speaking quickly, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Tuyet.
- 12–13s (CUT to Shot 4): @Tuyet raises one eyebrow, mouth closed, while @Linh breathes hard.
- 13–14s (Shot 4): Nobody speaks; @Linh and @Tuyet hold still, mouths closed, as the moment settles.
- 14–15s (Shot 4): Nobody speaks; @Linh and @Tuyet hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.4s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, shaking with anger): "Chị đứng lại! Chị là người đang phá nhà tôi đó, chị biết không?"
- Turn 2, 3.9–8.2s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, amused): "Ủa, em là con gái anh Khang hả? Nhìn kỹ thì giống ba em, dễ thương ghê."
- Turn 3, 8.7–11.9s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, fierce): "Đừng có gọi ba tôi bằng cái giọng đó! Chị trả ba lại cho tôi!"
- Pacing: @Linh speaks quickly, then @Tuyet answers at an even everyday pace, then @Linh answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 11.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: echoing footsteps on marble, soft mall music, distant chatter, a fountain trickling. Ambience continues to 15.0s.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 08 - Clip 2 (`canh-08/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The bright atrium of a luxury Sài Gòn shopping mall: a glossy marble floor, blurred designer shop windows with no readable signs, a small café counter, shoppers far away and out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; white short-sleeve school shirt, navy pleated skirt, white sneakers.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the teenage girl onto the young woman, slow push-in.
- Shot 2, 5–9s: 50mm medium shot of the teenage girl, slow push-in.
- Shot 3, 9–13s: 85mm close-up of the young woman, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the young woman and the teenage girl, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet leans down to the girl's eye level, speaking slowly and softly, while @Linh listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking slowly and softly, eyes fixed on @Linh.
- 2–3s (Shot 1): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Linh.
- 5–6s (CUT to Shot 2): @Linh steps back with her fists at her sides, speaking quickly, while @Tuyet listens with mouth closed.
- 6–7s (Shot 2): @Linh keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Linh keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @Linh says the last words, then closes the mouth and looks at @Tuyet.
- 9–10s (CUT to Shot 3): @Tuyet turns away swinging her shopping bags, speaking at an even pace, while @Linh listens with mouth closed.
- 10–11s (Shot 3): @Tuyet keeps speaking at an even pace, eyes fixed on @Linh.
- 11–12s (Shot 3): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Linh.
- 13–14s (CUT to Shot 4): @Linh stands frozen in the middle of the shining atrium, mouth closed, as the young woman walks off.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @Linh hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, condescending): "Em còn nhỏ, em chưa hiểu đâu. Ba em giờ là của chị rồi, bé à."
- Turn 2, 5.4–8.6s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, defiant): "Không bao giờ! Ba tôi sẽ tỉnh lại, rồi chị sẽ trắng tay cho coi!"
- Turn 3, 9.1–12.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, breezy): "Vậy em cứ chờ đi. Chị đi mua túi đây, ba em quẹt thẻ rồi."
- Pacing: @Tuyet speaks slowly and calmly, then @Linh answers quickly, then @Tuyet answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: echoing footsteps on marble, soft mall music, distant chatter, a fountain trickling. Ambience continues to 15.0s.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 09 - Clip 1 (`canh-09/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 50mm medium shot of the man in his forties, locked off.
- Shot 2, 4–9s: 85mm close-up of the young woman, locked off.
- Shot 3, 9–13s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the man in his forties and the young woman, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang sets the glass down and scratches the back of his neck, speaking quickly, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking quickly, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @Khang keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 4–5s (CUT to Shot 2): @Tuyet turns her face away and pouts, speaking slowly and softly, while @Khang listens with mouth closed.
- 5–6s (Shot 2): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Tuyet keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Tuyet keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 9–10s (CUT to Shot 3): @Khang lifts both hands in surrender, speaking at an even pace, while @Tuyet listens with mouth closed.
- 10–11s (Shot 3): @Khang keeps speaking at an even pace, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @Khang keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 13–14s (CUT to Shot 4): @Tuyet throws her arms in the air with a soundless squeal, then her mouth closes in a satisfied smile.
- 14–15s (Shot 4): Nobody speaks; @Khang and @Tuyet hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, hesitant): "Công ty đang kẹt tiền hàng, tháng này anh phải trả lương cả ngàn công nhân."
- Turn 2, 4.3–8.8s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, wounded act): "Tổng tài mà kẹt hai mươi tỷ hả anh? Hay là anh không thương em nữa?"
- Turn 3, 9.3–12.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, giving in): "Được rồi, được rồi. Anh rút từ quỹ xuất khẩu, mai em có tiền."
- Pacing: @Khang speaks quickly, then @Tuyet answers slowly and calmly, then @Khang answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: city traffic far below, a soft lounge playlist from a speaker, paper rustling, a suitcase rolling on marble. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 09 - Clip 2 (`canh-09/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; purple floral silk blouse, black trousers, a jade bangle, black loafers.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 85mm close-up of the old woman, locked off.
- Shot 2, 6–10s: 40mm over-the-shoulder shot from behind the old woman onto the young woman, gentle handheld drift.
- Shot 3, 10–15s: 50mm medium shot of the old woman, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @BaHao wheels a floral suitcase through the front door, speaking at an even pace, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @BaHao keeps speaking at an even pace, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @BaHao keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @BaHao keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @BaHao keeps speaking at an even pace, head tilting a little.
- 5–6s (Shot 1): @BaHao says the last words, then closes the mouth and looks at @Tuyet.
- 6–7s (CUT to Shot 2): @Tuyet takes the suitcase handle and gestures down the hallway, speaking at an even pace, while @BaHao listens with mouth closed.
- 7–8s (Shot 2): @Tuyet keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet keeps speaking at an even pace, eyes fixed on @BaHao.
- 9–10s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @BaHao.
- 10–11s (CUT to Shot 3): @BaHao claps her hands together, speaking quickly, while @Tuyet listens with mouth closed.
- 11–12s (Shot 3): @BaHao keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @BaHao keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @BaHao says the last words, then closes the mouth and looks at @Tuyet.
- 14–15s (Shot 3): @BaHao settles onto the velvet sofa with a happy sigh, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–5.4s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking at a natural, even conversational pace, complaining): "Má qua đây ở với tụi con cho vui. Ở biệt thự với con Diệp, má ngột ngạt quá."
- Turn 2, 5.9–9.7s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, too sweet): "Dạ bác cứ ở. Phòng bên kia con dọn sẵn rồi, có máy massage luôn."
- Turn 3, 10.2–13.3s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking quickly in short lively phrases, every word still clear, delighted): "Đó, thấy chưa! Con nhỏ này biết điều hơn con dâu nhà tui nhiều!"
- Pacing: @BaHao speaks at an even everyday pace, then @Tuyet answers at an even everyday pace, then @BaHao answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.3s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: city traffic far below, a soft lounge playlist from a speaker, paper rustling, a suitcase rolling on marble. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 10 - Clip 1 (`canh-10/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 12s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The rear deck of a white yacht off Phú Quốc island at sunset: cream sun loungers, two champagne glasses on a low table, a turquoise sea and a golden sky.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the man in his forties onto the young woman, slow dolly to the side.
- Shot 2, 5–9s: 50mm medium shot of the man in his forties, slow dolly to the side.
- Shot 3, 9–12s: 85mm close-up of the young woman, locked off.
- Shot 4, 12–15s: 35mm medium two-shot of the young woman and the man in his forties, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet lounges on a sun lounger with a glass of champagne, speaking at an even pace, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes fixed on @Khang.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang checks the time on his gold watch, speaking quickly, while @Tuyet listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 8–9s (Shot 2): @Tuyet sits up and crosses her arms, speaking quickly, while @Khang listens with mouth closed.
- 9–10s (CUT to Shot 3): @Tuyet keeps speaking quickly, brows drawn together as the words come.
- 10–11s (Shot 3): @Tuyet keeps speaking quickly, eyes fixed on @Khang.
- 11–12s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 12–13s (CUT to Shot 4): @Khang looks at his ringing phone, then at her, mouth closed.
- 13–14s (Shot 4): Nobody speaks; @Tuyet and @Khang hold still, mouths closed, as the moment settles.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.4s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, silky): "Hôm nay anh tắt máy đi. Ở đây chỉ có biển với em thôi nha anh."
- Turn 2, 4.9–8.1s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, uneasy): "Chiều nay anh có hẹn ký hợp đồng với bên Nhật, ba năm đó em!"
- Turn 3, 8.6–11.8s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, sulking): "Lại công việc! Anh hứa với em chuyến này không có công việc rồi mà!"
- Pacing: @Tuyet speaks at an even everyday pace, then @Khang answers quickly, then @Tuyet answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 11.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: waves lapping the hull, a soft sea breeze, gulls far off, glasses clinking. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 10 - Clip 2 (`canh-10/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The rear deck of a white yacht off Phú Quốc island at sunset: cream sun loungers, two champagne glasses on a low table, a turquoise sea and a golden sky.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: continuing straight from the previous frame, 50mm medium shot of the man in his forties, slow pull-back.
- Shot 2, 5–10s: 85mm close-up of the young woman, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, slow pull-back.
- Continuity: continues the same moment, place and lighting as the previous shot; Shot 1 keeps the previous framing axis, no jump.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang holds down the power button until the phone screen goes dark, speaking at an even pace, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking at an even pace, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @Khang keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 4–5s (Shot 1): @Tuyet takes the dark phone from him and drops it into her bag, speaking slowly and softly, while @Khang listens with mouth closed.
- 5–6s (CUT to Shot 2): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Tuyet keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Tuyet keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 9–10s (Shot 2): @Khang raises his champagne glass to the sunset, speaking quickly, while @Tuyet listens with mouth closed.
- 10–11s (CUT to Shot 3): @Khang keeps speaking quickly, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 14–15s (Shot 3): @Khang and @Tuyet clink glasses against the orange sky, mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, caving): "Thôi được rồi, anh tắt máy luôn. Ký hợp đồng thì dời qua tuần sau."
- Turn 2, 4.7–9.2s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, purring): "Vậy mới là tổng tài của em chứ. Tiền thì lúc nào cũng có mà anh."
- Turn 3, 9.7–13.3s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, reckless): "Đúng rồi! Người Nhật chờ anh được, chứ em thì anh không để chờ một giây nào!"
- Pacing: @Khang speaks at an even everyday pace, then @Tuyet answers slowly and calmly, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.3s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: waves lapping the hull, a soft sea breeze, gulls far off, glasses clinking. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 10 - Clip 3 (`canh-10/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 7s, 11s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company meeting room in the afternoon: a long dark wooden table with untouched glasses of tea, empty leather chairs, a sample sofa in the corner, a large window over the city, flat afternoon light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
- Extra: two Japanese businessmen in dark suits close their folders and walk out of the room, out of focus
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–7s: 85mm close-up of the grey-haired accountant, locked off.
- Shot 2, 7–11s: 50mm medium shot of the grey-haired accountant, slow push-in.
- Shot 3, 11–15s: 85mm close-up of the grey-haired accountant, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @ChuTu watches the guests close their folders and stand, speaking slowly and softly.
- 1–2s (Shot 1): @ChuTu keeps speaking slowly and softly, eyes moving around the room.
- 2–3s (Shot 1): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @ChuTu keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @ChuTu keeps speaking slowly and softly, head tilting a little.
- 5–6s (Shot 1): @ChuTu keeps speaking slowly and softly, brows drawn together as the words come.
- 6–7s (Shot 1): @ChuTu keeps speaking slowly and softly, eyes moving around the room.
- 7–8s (CUT to Shot 2): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 8–9s (Shot 2): @ChuTu keeps speaking slowly and softly, leaning slightly forward.
- 9–10s (Shot 2): @ChuTu keeps speaking slowly and softly, head tilting a little.
- 10–11s (Shot 2): @ChuTu keeps speaking slowly and softly, brows drawn together as the words come.
- 11–12s (CUT to Shot 3): @ChuTu keeps speaking slowly and softly, eyes moving around the room.
- 12–13s (Shot 3): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 13–14s (Shot 3): @ChuTu says the last words, then closes the mouth.
- 14–15s (Shot 3): @ChuTu sits down alone at the long table among the cold cups of tea, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue 0.4–13.5s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, crushed), in Vietnamese with exact lip-sync, said exactly once: "Dạ, tôi hiểu, tôi hiểu. Quý vị không làm việc với người không tới. Hợp đồng ba năm, công nhân cả ngàn người trông vào, vậy là đi hết rồi. Anh Khang ơi, anh đang ở đâu, anh có biết anh vừa làm mất cái gì không?" (no subtitles)
- @ChuTu starts talking within the first second; whenever @ChuTu speaks, the face and lips are clearly visible in that shot; after the last word @ChuTu closes the mouth and says nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: waves lapping the hull, a soft sea breeze, gulls far off, glasses clinking. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, rushed or hurried delivery, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 11 - Clip 1 (`canh-11/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 40mm over-the-shoulder shot from behind the grey-haired accountant onto the man in his forties, locked off.
- Shot 2, 4–9s: 50mm medium shot of the grey-haired accountant, locked off.
- Shot 3, 9–13s: 85mm close-up of the man in his forties, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the man in his forties and the grey-haired accountant, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang scrolls through his phone with a pale face, speaking quickly, while @ChuTu listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking quickly, eyes fixed on @ChuTu.
- 2–3s (Shot 1): @Khang keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 4–5s (CUT to Shot 2): @ChuTu sets a ring of warehouse keys on the desk, speaking slowly and softly, while @Khang listens with mouth closed.
- 5–6s (Shot 2): @ChuTu keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @ChuTu keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @ChuTu keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 9–10s (CUT to Shot 3): @Khang jumps up from his chair, speaking quickly, while @ChuTu listens with mouth closed.
- 10–11s (Shot 3): @Khang keeps speaking quickly, eyes fixed on @ChuTu.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 13–14s (CUT to Shot 4): @ChuTu shakes his head slowly, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @Khang and @ChuTu hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, alarmed): "Chú Tư! Sao điện thoại tôi có cả trăm cuộc gọi nhỡ? Chuyện gì vậy chú?"
- Turn 2, 4.3–8.8s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, flat): "Bên Nhật hủy hợp đồng rồi. Hàng làm xong rồi, giờ không ai nhận hết anh."
- Turn 3, 9.3–12.5s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, panicking): "Gọi lại cho họ! Tôi bay ra liền, tôi xin lỗi trực tiếp cũng được!"
- Pacing: @Khang speaks quickly, then @ChuTu answers slowly and calmly, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a phone buzzing again and again, a distant siren, the air conditioner, a chair creaking. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 11 - Clip 2 (`canh-11/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A furniture company CEO's office high in a Sài Gòn tower: a large walnut desk, a black leather executive chair, a sleek showroom sofa prototype, shelves of wood samples, floor-to-ceiling windows over the city, cool blue-white daylight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 50mm medium shot of the man in his forties, gentle handheld drift.
- Shot 2, 5–10s: 85mm close-up of the grey-haired accountant, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the grey-haired accountant onto the man in his forties, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang answers his phone and presses it hard to his ear, speaking at an even pace, while @ChuTu listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking at an even pace, eyes fixed on @ChuTu.
- 2–3s (Shot 1): @Khang keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 5–6s (CUT to Shot 2): @ChuTu watches him from beside the door, speaking slowly and softly, while @Khang listens with mouth closed.
- 6–7s (Shot 2): @ChuTu keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @ChuTu keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @ChuTu keeps speaking slowly and softly, eyes fixed on @Khang.
- 9–10s (Shot 2): @ChuTu says the last words, then closes the mouth and looks at @Khang.
- 10–11s (CUT to Shot 3): @Khang lowers the phone and spreads his empty hands, speaking quickly, while @ChuTu listens with mouth closed.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @Khang says the last words, then closes the mouth and looks at @ChuTu.
- 14–15s (Shot 3): @ChuTu says nothing, mouth closed, holding the ledger to his chest. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, forcing calm): "Alô, ngân hàng hả? Gọi nợ trước hạn? Sao lại vậy, hợp đồng vay còn hai năm mà."
- Turn 2, 5.4–9.6s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, quiet): "Ngân hàng biết hợp đồng Nhật bị hủy rồi anh. Họ sợ, họ đòi trước."
- Turn 3, 10.1–13.7s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, desperate): "Bốn mươi tỷ trong ba mươi ngày? Lấy đâu ra bây giờ, chú nói tôi nghe đi!"
- Pacing: @Khang speaks at an even everyday pace, then @ChuTu answers slowly and calmly, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a phone buzzing again and again, a distant siren, the air conditioner, a chair creaking. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 12 - Clip 1 (`canh-12/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 8s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 85mm close-up of the young woman, locked off.
- Shot 2, 4–8s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, slow dolly to the side.
- Shot 3, 8–15s: 50mm medium shot of the young woman, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet sets the nail file down and stands, speaking at an even pace, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes fixed on @Khang.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 4–5s (CUT to Shot 2): @Khang throws his hands up, speaking quickly, while @Tuyet listens with mouth closed.
- 5–6s (Shot 2): @Khang keeps speaking quickly, leaning slightly forward.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 8–9s (CUT to Shot 3): @Tuyet picks up the car keys and drops them into her handbag, speaking slowly and softly, while @Khang listens with mouth closed.
- 9–10s (Shot 3): @Tuyet keeps speaking slowly and softly, brows drawn together as the words come.
- 10–11s (Shot 3): @Tuyet keeps speaking slowly and softly, eyes fixed on @Khang.
- 11–12s (Shot 3): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang stares at the handbag, mouth closed, rain streaking the glass behind him. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, patient, as to a child): "Xe đứng tên em, chi nhánh cũng đứng tên em. Anh nhớ không anh?"
- Turn 2, 4.4–7.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, raising his voice): "Đứng tên em nhưng là tiền của anh! Công ty anh sắp sập rồi đó em!"
- Turn 3, 8.3–13.3s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, icy): "Tiền đứng tên em là tiền của em. Chính anh nói, của anh cũng là của em mà."
- Pacing: @Tuyet speaks at an even everyday pace, then @Khang answers quickly, then @Tuyet answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.3s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: rain against the tall windows, a soft lounge playlist cut off, heels on marble. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 12 - Clip 2 (`canh-12/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, slow pull-back.
- Shot 2, 5–9s: 50mm medium shot of the young woman, slow pull-back.
- Shot 3, 9–13s: 85mm close-up of the man in his forties, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the man in his forties and the young woman, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang catches her by the wrist, gently, and turns her to face him, speaking slowly and softly, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking slowly and softly, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 5–6s (CUT to Shot 2): @Tuyet slides her wrist free and checks her reflection in the window, speaking at an even pace, while @Khang listens with mouth closed.
- 6–7s (Shot 2): @Tuyet keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Tuyet keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 9–10s (CUT to Shot 3): @Khang presses both hands over his face, speaking quickly, while @Tuyet listens with mouth closed.
- 10–11s (Shot 3): @Khang keeps speaking quickly, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 13–14s (CUT to Shot 4): @Tuyet walks past him toward the bedroom, mouth closed; @Khang stays bent over the island.
- 14–15s (Shot 4): Nobody speaks; @Khang and @Tuyet hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.3s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, hoarse): "Tuyết, nhìn thẳng anh nè. Em thương anh thiệt, hay thương tiền của anh?"
- Turn 2, 4.8–8.6s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, bored): "Anh hỏi câu đó làm gì? Hồi đầu em nói rồi, anh nhớ lại đi."
- Turn 3, 9.1–12.7s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, laughing bitterly): "Em nói còn tiền thì còn duyên. Anh tưởng em giỡn, trời ơi anh tưởng em giỡn!"
- Pacing: @Khang speaks slowly and calmly, then @Tuyet answers at an even everyday pace, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: rain against the tall windows, a soft lounge playlist cut off, heels on marble. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 13 - Clip 1 (`canh-13/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A quiet courthouse corridor in Sài Gòn: long wooden benches against a cream wall, the closed heavy wooden doors of a hearing room, cold white ceiling light, a tiled floor.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 50mm medium shot of the mother, slow push-in.
- Shot 2, 6–10s: 85mm close-up of the man in his forties, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the man in his forties onto the mother, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep holds up the court decision with both hands, speaking slowly and softly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking slowly and softly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Diep keeps speaking slowly and softly, head tilting a little.
- 5–6s (Shot 1): @Diep says the last words, then closes the mouth and looks at @Khang.
- 6–7s (CUT to Shot 2): @Khang leans forward with his elbows on his knees, speaking at an even pace, while @Diep listens with mouth closed.
- 7–8s (Shot 2): @Khang keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Diep.
- 9–10s (Shot 2): @Diep slides the paper back into the folder, speaking at an even pace, while @Khang listens with mouth closed.
- 10–11s (CUT to Shot 3): @Diep keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @Diep keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang lowers his head, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–5.4s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, steady): "Biệt thự thế chấp, công ty mang nợ. Em chỉ xin tòa cho em nuôi hai đứa nhỏ."
- Turn 2, 5.9–9.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, earnest): "Anh sẽ gửi tiền nuôi con mỗi tháng, anh hứa với em mà."
- Turn 3, 9.7–13.5s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, matter-of-fact): "Anh còn tiền đâu mà gửi. Anh lo trả nợ cho xong đi đã anh."
- Pacing: @Diep speaks slowly and calmly, then @Khang answers at an even everyday pace, then @Diep answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: echoing footsteps, a door opening and closing far away, a ceiling fan ticking, low murmurs. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 13 - Clip 2 (`canh-13/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A quiet courthouse corridor in Sài Gòn: long wooden benches against a cream wall, the closed heavy wooden doors of a hearing room, cold white ceiling light, a tiled floor.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; tailored navy suit, white open-collar shirt, a big gold wristwatch, polished brown shoes.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; soft cream silk blouse, beige linen trousers, small gold stud earrings, simple flat sandals.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: continuing straight from the previous frame, 85mm close-up of the man in his forties, locked off.
- Shot 2, 5–9s: 40mm over-the-shoulder shot from behind the man in his forties onto the mother, locked off.
- Shot 3, 9–15s: 50mm medium shot of the mother, locked off.
- Continuity: continues the same moment, place and lighting as the previous shot; Shot 1 keeps the previous framing axis, no jump.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang looks up at her as she stands, speaking slowly and softly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking slowly and softly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep stands and puts her old handbag on her shoulder, speaking at an even pace, while @Khang listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Khang.
- 9–10s (CUT to Shot 3): @Diep turns and starts walking down the corridor, speaking slowly and softly, while @Khang listens with mouth closed.
- 10–11s (Shot 3): @Diep keeps speaking slowly and softly, eyes fixed on @Khang.
- 11–12s (Shot 3): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang sits alone on the long bench, mouth closed, as her footsteps fade. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.3s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, small voice): "Diệp ơi, anh, sau này anh còn được gặp hai đứa nhỏ không em?"
- Turn 2, 4.8–8.8s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, fair): "Con là con anh. Chủ nhật nào muốn thì anh tới, đừng dắt người ta theo."
- Turn 3, 9.3–13.8s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, quiet goodbye): "Mười lăm năm rồi, em đi trước đây. Anh ở lại mà tính tiếp đi anh."
- Pacing: @Khang speaks slowly and calmly, then @Diep answers at an even everyday pace, then @Diep continues slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: echoing footsteps, a door opening and closing far away, a ceiling fan ticking, low murmurs. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 14 - Clip 1 (`canh-14/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; a rain-soaked navy suit with a crumpled white shirt, hair flattened by rain, gold wristwatch.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the little boy onto the man in his forties, gentle handheld drift.
- Shot 2, 5–10s: 50mm medium shot of the little boy, gentle handheld drift.
- Shot 3, 10–15s: 85mm close-up of the man in his forties, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang takes two steps out from under the palms, soaked, and crouches, speaking slowly and softly, while @Bong listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking slowly and softly, eyes fixed on @Bong.
- 2–3s (Shot 1): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Bong.
- 5–6s (CUT to Shot 2): @Bong holds out the small umbrella toward his father, speaking at an even pace, while @Khang listens with mouth closed.
- 6–7s (Shot 2): @Bong keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Bong keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Bong keeps speaking at an even pace, eyes fixed on @Khang.
- 9–10s (Shot 2): @Bong says the last words, then closes the mouth and looks at @Khang.
- 10–11s (CUT to Shot 3): @Khang pushes the umbrella gently back toward the boy, speaking at an even pace, while @Bong listens with mouth closed.
- 11–12s (Shot 3): @Khang keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Khang keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Bong.
- 14–15s (Shot 3): @Khang stays crouched in the rain, mouth closed, unable to answer more. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.3s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, choked): "Bống, Bống ơi, ba xin lỗi con. Ba, ba không biết nói gì hết."
- Turn 2, 4.8–9.6s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking at a natural, even conversational pace, hopeful): "Ba ơi, vậy tối nay ba có về ăn cơm với mẹ con với chị Linh không ba?"
- Turn 3, 10.1–13.6s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, breaking): "Ba, tối nay ba không về được. Con đi với mẹ, ngoan nghe con."
- Pacing: @Khang speaks slowly and calmly, then @Bong answers at an even everyday pace, then @Khang answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.6s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: steady rain on stone paving and palm leaves, distant thunder, water dripping from the gate. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 14 - Clip 2 (`canh-14/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The front gate and courtyard of a white modern villa in Thảo Điền, Sài Gòn, on a grey rainy afternoon: a tall carved wooden front door with paper seal strips across it, wet stone paving, a row of areca palms, a child's swing in the garden, puddles reflecting the villa, three suitcases standing in the rain.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a grey cardigan over a cream blouse and beige trousers, damp from the rain, clutching an old white rice cooker.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a white school shirt and navy skirt under a clear raincoat, pulling two suitcases.
- Wardrobe: in this shot @Diep and @Linh wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 50mm medium shot of the mother, slow dolly to the side.
- Shot 2, 4–9s: 85mm close-up of the teenage girl, locked off.
- Shot 3, 9–15s: 40mm over-the-shoulder shot from behind the teenage girl onto the mother, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep lifts the rice cooker higher against her chest, speaking at an even pace, while @Linh listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking at an even pace, eyes fixed on @Linh.
- 2–3s (Shot 1): @Diep keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Diep says the last words, then closes the mouth and looks at @Linh.
- 4–5s (CUT to Shot 2): @Linh looks back once at the sealed door, speaking slowly and softly, while @Diep listens with mouth closed.
- 5–6s (Shot 2): @Linh keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Linh keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Linh keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Linh says the last words, then closes the mouth and looks at @Diep.
- 9–10s (CUT to Shot 3): @Diep starts walking toward the gate, speaking slowly and softly, while @Linh listens with mouth closed.
- 10–11s (Shot 3): @Diep keeps speaking slowly and softly, eyes fixed on @Linh.
- 11–12s (Shot 3): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Linh.
- 14–15s (Shot 3): @Diep and @Linh walk out through the gate into the rain with the suitcases, mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.9s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, decisive): "Đi thôi các con. Nồi cơm mẹ ôm rồi, vali chị Linh kéo rồi."
- Turn 2, 4.4–8.3s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking slowly and softly, unhurried, with a short natural pause between phrases, lost): "Mẹ ơi, mình đi đâu bây giờ hả mẹ? Mình đâu còn nhà nữa."
- Turn 3, 8.8–13.8s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, warm resolve): "Mẹ thuê được một phòng nhỏ trong hẻm. Có nồi cơm, có ba mẹ con, là có nhà."
- Pacing: @Diep speaks at an even everyday pace, then @Linh answers slowly and calmly, then @Diep answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: steady rain on stone paving and palm leaves, distant thunder, water dripping from the gate. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 15 - Clip 1 (`canh-15/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A cramped twelve-square-metre rented room in a Sài Gòn alley at night: a thin mattress on the tiled floor, a mini gas stove, an old rice cooker, a standing fan, a metal door, a single fluorescent tube light, clothes hanging on a wall hook.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a faded grey T-shirt and dark cotton trousers, hair tied back loosely.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- Wardrobe: in this shot @Diep wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the mother, locked off.
- Shot 2, 5–9s: 40mm over-the-shoulder shot from behind the mother onto the little boy, slow pull-back.
- Shot 3, 9–15s: 50mm medium shot of the mother, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep kneels on the tiled floor and plugs in the old rice cooker, speaking at an even pace, while @Bong listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking at an even pace, eyes fixed on @Bong.
- 2–3s (Shot 1): @Diep keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Diep keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Diep says the last words, then closes the mouth and looks at @Bong.
- 5–6s (CUT to Shot 2): @Bong turns in a circle in the tiny room, speaking quickly, while @Diep listens with mouth closed.
- 6–7s (Shot 2): @Bong keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Bong keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @Bong says the last words, then closes the mouth and looks at @Diep.
- 9–10s (CUT to Shot 3): @Diep pats the thin mattress beside her, speaking slowly and softly, while @Bong listens with mouth closed.
- 10–11s (Shot 3): @Diep keeps speaking slowly and softly, eyes fixed on @Bong.
- 11–12s (Shot 3): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Bong.
- 13–14s (Shot 3): @Bong flops onto the mattress and giggles silently, and @Diep smiles, mouth closed.
- 14–15s (Shot 3): Nobody speaks; @Diep and @Bong hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.4s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, brave and bright): "Cắm nồi cơm vô là mình có nhà rồi nè. Chút nữa là có cơm ăn."
- Turn 2, 4.9–8.5s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking quickly in short lively phrases, every word still clear, curious): "Phòng nhỏ xíu à mẹ! Vậy tối nay con nằm ở đâu, nằm dưới đất hả?"
- Turn 3, 9.0–13.2s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, tender): "Con nằm giữa mẹ với chị Linh. Chật một chút mà ấm, con thấy không?"
- Pacing: @Diep speaks at an even everyday pace, then @Bong answers quickly, then @Diep answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.2s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a rice cooker clicking and hissing, a standing fan whirring, neighbours' TV through the wall, motorbikes in the alley. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 15 - Clip 2 (`canh-15/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A cramped twelve-square-metre rented room in a Sài Gòn alley at night: a thin mattress on the tiled floor, a mini gas stove, an old rice cooker, a standing fan, a metal door, a single fluorescent tube light, clothes hanging on a wall hook.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a faded grey T-shirt and dark cotton trousers, hair tied back loosely.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a plain white T-shirt and faded jeans, hair in a high ponytail.
- Wardrobe: in this shot @Diep and @Linh wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 40mm over-the-shoulder shot from behind the teenage girl onto the mother, slow push-in.
- Shot 2, 6–10s: 50mm medium shot of the teenage girl, slow push-in.
- Shot 3, 10–15s: 85mm close-up of the mother, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep holds up her two open hands, speaking slowly and softly, while @Linh listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking slowly and softly, eyes fixed on @Linh.
- 2–3s (Shot 1): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Diep keeps speaking slowly and softly, head tilting a little.
- 5–6s (Shot 1): @Diep says the last words, then closes the mouth and looks at @Linh.
- 6–7s (CUT to Shot 2): @Linh lifts her head from her mother's shoulder, speaking at an even pace, while @Diep listens with mouth closed.
- 7–8s (Shot 2): @Linh keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Linh keeps speaking at an even pace, eyes fixed on @Diep.
- 9–10s (Shot 2): @Linh says the last words, then closes the mouth and looks at @Diep.
- 10–11s (CUT to Shot 3): @Diep nods toward the steaming rice cooker, speaking at an even pace, while @Linh listens with mouth closed.
- 11–12s (Shot 3): @Diep keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Linh.
- 14–15s (Shot 3): @Linh looks at the rice cooker, then at her mother, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–6.0s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, resolute): "Mẹ với ba con đóng ghế từ hai bàn tay trắng. Giờ mẹ làm lại, từ cái nồi cơm này."
- Turn 2, 6.5–9.5s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking at a natural, even conversational pace, doubtful): "Mẹ tính làm gì? Mẹ nghỉ việc mười mấy năm rồi mà."
- Turn 3, 10.0–13.5s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, a small smile): "Mẹ nấu cơm ngon nhất xóm. Mai mẹ ra đầu hẻm bán cơm tấm."
- Pacing: @Diep speaks slowly and calmly, then @Linh answers at an even everyday pace, then @Diep answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a rice cooker clicking and hissing, a standing fan whirring, neighbours' TV through the wall, motorbikes in the alley. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 15 - Clip 3 (`canh-15/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 7s, 11s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small pawnshop at night: a glass counter with old watches and gold chains, a metal grille, a single bright lamp, dim walls.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; a crumpled navy suit and an untucked white shirt, gold wristwatch.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
- Extra: a pawnshop clerk behind the glass counter, seen from behind, out of focus
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–7s: 50mm medium shot of the man in his forties, locked off.
- Shot 2, 7–11s: 85mm close-up of the man in his forties, locked off.
- Shot 3, 11–15s: 50mm medium shot of the man in his forties, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang unbuckles his gold watch and lays it on the glass counter, speaking slowly and softly.
- 1–2s (Shot 1): @Khang keeps speaking slowly and softly, eyes moving around the room.
- 2–3s (Shot 1): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Khang keeps speaking slowly and softly, head tilting a little.
- 5–6s (Shot 1): @Khang keeps speaking slowly and softly, brows drawn together as the words come.
- 6–7s (Shot 1): @Khang keeps speaking slowly and softly, eyes moving around the room.
- 7–8s (CUT to Shot 2): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 8–9s (Shot 2): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 9–10s (Shot 2): @Khang keeps speaking slowly and softly, head tilting a little.
- 10–11s (Shot 2): @Khang keeps speaking slowly and softly, brows drawn together as the words come.
- 11–12s (CUT to Shot 3): @Khang keeps speaking slowly and softly, eyes moving around the room.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth.
- 13–14s (Shot 3): @Khang stares at his bare wrist, mouth closed.
- 14–15s (Shot 3): Nobody speaks; @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue 0.4–13.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, hollow), in Vietnamese with exact lip-sync, said exactly once: "Em ơi em, anh cầm cái đồng hồ này. Hai tỷ anh mua, giờ bao nhiêu cũng được. Anh cần trả lương cho công nhân. Tụi nó làm cho anh mấy năm nay rồi, anh không thể để tụi nó trắng tay giống như anh được." (no subtitles)
- @Khang starts talking within the first second; whenever @Khang speaks, the face and lips are clearly visible in that shot; after the last word @Khang closes the mouth and says nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.2s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a rice cooker clicking and hissing, a standing fan whirring, neighbours' TV through the wall, motorbikes in the alley. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, rushed or hurried delivery, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 16 - Clip 1 (`canh-16/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The private marble hallway outside a penthouse door at night: a heavy dark door with a digital keypad lock, cold strip lights, a polished floor, an elevator lobby at the far end.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; a crumpled navy suit, no watch, damp from the rain.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the young woman, locked off.
- Shot 2, 5–9s: 40mm over-the-shoulder shot from behind the young woman onto the man in his forties, gentle handheld drift.
- Shot 3, 9–13s: 50mm medium shot of the young woman, gentle handheld drift.
- Shot 4, 13–15s: 24mm wide shot of the marble hallway, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet tilts her head and studies him, speaking slowly and softly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking slowly and softly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang jabs a finger toward the door, speaking quickly, while @Tuyet listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 9–10s (CUT to Shot 3): @Tuyet shrugs one shoulder, speaking at an even pace, while @Khang listens with mouth closed.
- 10–11s (Shot 3): @Tuyet keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 13–14s (CUT to Shot 4): @Khang stares at her, chest heaving, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.6s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, almost kind): "Em nói với anh từ đầu rồi mà. Anh hết tiền rồi thì hết duyên."
- Turn 2, 5.1–8.5s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, shouting): "Anh mất công ty, mất nhà, mất vợ con, tất cả là vì em đó Tuyết!"
- Turn 3, 9.0–12.8s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, unbothered): "Đâu phải vì em. Là anh tự chọn, em đâu có ép anh cái gì."
- Pacing: @Tuyet speaks slowly and calmly, then @Khang answers quickly, then @Tuyet answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an electronic lock beeping a refusal, rain beyond the hallway window, an elevator chime. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 16 - Clip 2 (`canh-16/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The private marble hallway outside a penthouse door at night: a heavy dark door with a digital keypad lock, cold strip lights, a polished floor, an elevator lobby at the far end.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; purple floral silk blouse, black trousers, a jade bangle, black loafers.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the old woman onto the young woman, slow dolly to the side.
- Shot 2, 5–9s: 50mm medium shot of the old woman, slow dolly to the side.
- Shot 3, 9–13s: 85mm close-up of the young woman, locked off.
- Shot 4, 13–15s: 35mm medium two-shot of the young woman and the old woman, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet wheels the floral suitcase out and sets the red ginseng box on top of it, speaking at an even pace, while @BaHao listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes fixed on @BaHao.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @BaHao.
- 4–5s (Shot 1): @BaHao stands in the hallway clutching her handbag, speaking quickly, while @Tuyet listens with mouth closed.
- 5–6s (CUT to Shot 2): @BaHao keeps speaking quickly, leaning slightly forward.
- 6–7s (Shot 2): @BaHao keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @BaHao keeps speaking quickly, brows drawn together as the words come.
- 8–9s (Shot 2): @BaHao says the last words, then closes the mouth and looks at @Tuyet.
- 9–10s (CUT to Shot 3): @Tuyet steps back inside, speaking slowly and softly, while @BaHao listens with mouth closed.
- 10–11s (Shot 3): @Tuyet keeps speaking slowly and softly, eyes fixed on @BaHao.
- 11–12s (Shot 3): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @BaHao.
- 13–14s (CUT to Shot 4): @BaHao stares at the closed door and the ginseng box, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @BaHao hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.2s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, brisk): "Bác cũng về đi. Vali của bác đây, hộp sâm bác cũng cầm theo luôn."
- Turn 2, 4.7–8.5s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking quickly in short lively phrases, every word still clear, outraged): "Con nói vậy mà nghe được hả? Má ở đây chăm nhà cho con cả tháng nay!"
- Turn 3, 9.0–12.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, final): "Con đâu có nhờ bác. Nhà này của con, con muốn ở một mình."
- Pacing: @Tuyet speaks at an even everyday pace, then @BaHao answers quickly, then @Tuyet answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an electronic lock beeping a refusal, rain beyond the hallway window, an elevator chime. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 16 - Clip 3 (`canh-16/clip-3.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The private marble hallway outside a penthouse door at night: a heavy dark door with a digital keypad lock, cold strip lights, a polished floor, an elevator lobby at the far end.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; a crumpled navy suit, no watch, damp from the rain.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
- Extra: a heavy-set older man in a grey suit waits by the elevator at the far end of the hallway, out of focus
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 50mm medium shot of the young woman, slow pull-back.
- Shot 2, 4–9s: 85mm close-up of the man in his forties, locked off.
- Shot 3, 9–13s: 40mm over-the-shoulder shot from behind the man in his forties onto the young woman, slow pull-back.
- Shot 4, 13–15s: 35mm medium two-shot of the young woman and the man in his forties, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet comes out in a fur coat and waves toward the elevator, speaking quickly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Tuyet keeps speaking quickly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Tuyet keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 4–5s (CUT to Shot 2): @Khang watches her walk past him, speaking slowly and softly, while @Tuyet listens with mouth closed.
- 5–6s (Shot 2): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Khang keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Tuyet.
- 9–10s (CUT to Shot 3): @Tuyet glances back over her shoulder, speaking at an even pace, while @Khang listens with mouth closed.
- 10–11s (Shot 3): @Tuyet keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet says the last words, then closes the mouth and looks at @Khang.
- 13–14s (CUT to Shot 4): @Khang stands frozen beside his box of clothes, mouth closed, as the elevator doors close.
- 14–15s (Shot 4): Nobody speaks; @Tuyet and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, bright, flirtatious): "Anh Lực ơi, đợi em với! Em xong rồi nè, mình đi ăn tối thôi anh!"
- Turn 2, 4.3–8.5s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, dazed): "Ông đó là ai? Em mới đá anh chưa được một tiếng đồng hồ mà."
- Turn 3, 9.0–12.8s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, breezy): "Anh Lực có ba công ty, chưa có công ty nào sập. Chào anh nha."
- Pacing: @Tuyet speaks quickly, then @Khang answers slowly and calmly, then @Tuyet answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an electronic lock beeping a refusal, rain beyond the hallway window, an elevator chime. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 17 - Clip 1 (`canh-17/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The narrow open-air corridor of a row of rented rooms on a rainy night: identical metal doors side by side, washing lines, potted plants, rain splashing from the roof edge, a dim yellow bulb.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; a rain-soaked purple floral blouse and black trousers, wet grey hair.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a faded grey T-shirt and dark cotton trousers, hair tied back loosely.
- Wardrobe: in this shot @BaHao and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the old woman, locked off.
- Shot 2, 5–10s: 40mm over-the-shoulder shot from behind the old woman onto the mother, slow push-in.
- Shot 3, 10–15s: 50mm medium shot of the old woman, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @BaHao knocks on the metal door, soaked, her floral suitcase beside her, speaking slowly and softly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @BaHao keeps speaking slowly and softly, eyes fixed on @Diep.
- 2–3s (Shot 1): @BaHao keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @BaHao keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep opens the door in her T-shirt and stares, speaking at an even pace, while @BaHao listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking at an even pace, eyes fixed on @BaHao.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @BaHao.
- 10–11s (CUT to Shot 3): @BaHao lowers her head, speaking at an even pace, while @Diep listens with mouth closed.
- 11–12s (Shot 3): @BaHao keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @BaHao keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep takes the suitcase handle, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.5s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking slowly and softly, unhurried, with a short natural pause between phrases, small and wet): "Diệp ơi, Diệp ơi, má đây con. Mở cửa cho má vô với con."
- Turn 2, 5.0–9.3s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, alarmed): "Má! Trời ơi, sao má ướt hết vầy nè? Má đi đâu mà giờ này mới tới?"
- Turn 3, 9.8–13.8s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking at a natural, even conversational pace, exhausted): "Má đi bộ từ bên kia sông qua đây. Má hết chỗ đi rồi con."
- Pacing: @BaHao speaks slowly and calmly, then @Diep answers at an even everyday pace, then @BaHao answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: heavy rain drumming on a tin roof, water gurgling in a gutter, a metal door creaking, a TV murmuring next door. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 17 - Clip 2 (`canh-17/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A cramped twelve-square-metre rented room in a Sài Gòn alley at night: a thin mattress on the tiled floor, a mini gas stove, an old rice cooker, a standing fan, a metal door, a single fluorescent tube light, clothes hanging on a wall hook.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; a dry oversized grey T-shirt with a towel around her shoulders, wet grey hair.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a faded grey T-shirt and dark cotton trousers, hair tied back loosely.
- Wardrobe: in this shot @BaHao and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 40mm over-the-shoulder shot from behind the mother onto the old woman, locked off.
- Shot 2, 6–9s: 50mm medium shot of the mother, locked off.
- Shot 3, 9–15s: 85mm close-up of the old woman, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @BaHao holds a bowl of rice porridge in both hands, speaking slowly and softly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @BaHao keeps speaking slowly and softly, eyes fixed on @Diep.
- 2–3s (Shot 1): @BaHao keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @BaHao keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 5–6s (Shot 1): @Diep blows on a spoonful and holds it out, speaking at an even pace, while @BaHao listens with mouth closed.
- 6–7s (CUT to Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @BaHao.
- 9–10s (CUT to Shot 3): @BaHao takes the spoon with shaking fingers, speaking at an even pace, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @BaHao keeps speaking at an even pace, eyes fixed on @Diep.
- 11–12s (Shot 3): @BaHao keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @BaHao keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @BaHao eats slowly while @Diep watches, both mouths closed, the fan whirring. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–5.1s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking slowly and softly, unhurried, with a short natural pause between phrases, broken): "Má nói con giữ chồng không nổi. Má mới là người giữ con trai không nổi."
- Turn 2, 5.6–8.6s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, soft): "Thôi má, chuyện qua rồi. Má ăn cháo đi, nguội bây giờ."
- Turn 3, 9.1–13.9s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking at a natural, even conversational pace, humbled): "Con nhỏ đó nó lấy hết. Giờ chỉ còn con dâu má là còn mở cửa cho má."
- Pacing: @BaHao speaks slowly and calmly, then @Diep answers at an even everyday pace, then @BaHao answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: heavy rain drumming on a tin roof, water gurgling in a gutter, a metal door creaking, a TV murmuring next door. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 18 - Clip 1 (`canh-18/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small cơm tấm rice stall at the mouth of a Sài Gòn alley in the morning: a charcoal grill with pork chops smoking, a big pot of broken rice, trays of pickles, low plastic stools and a folding table, motorbikes passing, warm morning sun.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a plain grey T-shirt, dark trousers and a dark-green cloth apron, hair tied back under a cotton scarf.
- @BaHao = Bà Hảo, 66, Khang's proud mother; plump, short permed grey hair, round face with sharp eyes, pearl earrings; a plain brown cotton blouse, black trousers, rubber sandals, grey hair pinned back.
- Wardrobe: in this shot @Diep and @BaHao wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 50mm medium shot of the mother, gentle handheld drift.
- Shot 2, 5–10s: 85mm close-up of the old woman, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the old woman onto the mother, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep counts the small stack of money in her apron pocket, speaking slowly and softly, while @BaHao listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking slowly and softly, eyes fixed on @BaHao.
- 2–3s (Shot 1): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Diep says the last words, then closes the mouth and looks at @BaHao.
- 5–6s (CUT to Shot 2): @BaHao stands up and dries her hands on a towel, speaking at an even pace, while @Diep listens with mouth closed.
- 6–7s (Shot 2): @BaHao keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @BaHao keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @BaHao keeps speaking at an even pace, eyes fixed on @Diep.
- 9–10s (Shot 2): @BaHao says the last words, then closes the mouth and looks at @Diep.
- 10–11s (CUT to Shot 3): @Diep lays a pork chop on a plate of rice for her, speaking at an even pace, while @BaHao listens with mouth closed.
- 11–12s (Shot 3): @Diep keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @BaHao.
- 14–15s (Shot 3): @BaHao takes a first bite and nods slowly, mouth closed, eyes wet. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, moved): "Được tám dĩa rồi má. Tám dĩa thôi, mà con mừng muốn khóc luôn đó má."
- Turn 2, 5.4–9.7s, spoken on camera by @BaHao (old woman of 66, sharp nasal mezzo, quick Southern Sài Gòn chatter, sour and theatrical, speaking at a natural, even conversational pace, regretful): "Hồi đó con nấu ngon vậy mà má không khen câu nào. Má xin lỗi con."
- Turn 3, 10.2–14.0s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, smiling): "Thôi má. Má khen bây giờ cũng được mà, con nghe là con vui rồi."
- Pacing: @Diep speaks slowly and calmly, then @BaHao answers at an even everyday pace, then @Diep answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 14.0s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: pork chops sizzling over charcoal, motorbikes passing, a rooster far off, plates clinking in a basin. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 18 - Clip 2 (`canh-18/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 11s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small cơm tấm rice stall at the mouth of a Sài Gòn alley in the morning: a charcoal grill with pork chops smoking, a big pot of broken rice, trays of pickles, low plastic stools and a folding table, motorbikes passing, warm morning sun.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a plain grey T-shirt, dark trousers and a dark-green cloth apron, hair tied back under a cotton scarf.
- Wardrobe: in this shot @Diep wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the grey-haired accountant, locked off.
- Shot 2, 5–11s: 40mm over-the-shoulder shot from behind the grey-haired accountant onto the mother, slow dolly to the side.
- Shot 3, 11–15s: 50mm medium shot of the grey-haired accountant, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @ChuTu sits down on a low plastic stool with his brown ledger, speaking at an even pace, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @ChuTu keeps speaking at an even pace, eyes fixed on @Diep.
- 2–3s (Shot 1): @ChuTu keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @ChuTu keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @ChuTu says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep stops turning the meat and stares at him, speaking slowly and softly, while @ChuTu listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking slowly and softly, eyes fixed on @ChuTu.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @ChuTu.
- 10–11s (Shot 2): @ChuTu opens the ledger to a clean page, speaking slowly and softly, while @Diep listens with mouth closed.
- 11–12s (CUT to Shot 3): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @ChuTu keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @ChuTu says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep laughs softly through the smoke, mouth then closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking at a natural, even conversational pace, warm): "Chị Diệp, cho tôi một dĩa sườn bì chả. Tôi làm sổ sách cho chị, không lấy tiền."
- Turn 2, 5.4–10.2s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, surprised, touched): "Ủa, sao chú biết con ở đây? Gánh cơm nhỏ xíu, có sổ sách gì đâu chú."
- Turn 3, 10.7–13.8s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, a quiet smile): "Cái xưởng gỗ hồi đó cũng nhỏ xíu vậy đó chị."
- Pacing: @ChuTu speaks at an even everyday pace, then @Diep answers slowly and calmly, then @ChuTu answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: pork chops sizzling over charcoal, motorbikes passing, a rooster far off, plates clinking in a basin. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 19 - Clip 1 (`canh-19/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small cơm tấm rice stall at the mouth of a Sài Gòn alley in the morning: a charcoal grill with pork chops smoking, a big pot of broken rice, trays of pickles, low plastic stools and a folding table, motorbikes passing, warm morning sun.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a plain grey T-shirt, dark trousers and a dark-green cloth apron, hair tied back under a cotton scarf.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a plain white T-shirt and faded jeans, hair in a high ponytail.
- Wardrobe: in this shot @Diep and @Linh wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 40mm over-the-shoulder shot from behind the teenage girl onto the mother, slow pull-back.
- Shot 2, 6–10s: 50mm medium shot of the teenage girl, slow pull-back.
- Shot 3, 10–15s: 85mm close-up of the mother, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep rests the tongs on the grill and speaks into the phone, speaking slowly and softly, while @Linh listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking slowly and softly, eyes fixed on @Linh.
- 2–3s (Shot 1): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Diep says the last words, then closes the mouth and looks at @Linh.
- 5–6s (Shot 1): @Linh turns the screen so her mother can see the comments, speaking slowly and softly, while @Diep listens with mouth closed.
- 6–7s (CUT to Shot 2): @Linh keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Linh keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Linh says the last words, then closes the mouth and looks at @Diep.
- 9–10s (Shot 2): @Diep smiles at the phone and lifts a plate of rice, speaking at an even pace, while @Linh listens with mouth closed.
- 10–11s (CUT to Shot 3): @Diep keeps speaking at an even pace, eyes fixed on @Linh.
- 11–12s (Shot 3): @Diep keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Linh.
- 14–15s (Shot 3): @Linh lowers the phone and hugs her mother from the side, mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–5.2s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, simple truth): "Vì nhà mất rồi, nhưng mà cái nồi cơm vẫn còn, thì mình phải nấu tiếp thôi."
- Turn 2, 5.7–9.1s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking slowly and softly, unhurried, with a short natural pause between phrases, hushed): "Mẹ ơi, có người khóc kìa. Họ nói họ cũng giống mẹ."
- Turn 3, 9.6–13.9s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, warm): "Vậy con nói giùm mẹ, ai giống mẹ thì cứ tới đây, mẹ mời một dĩa cơm."
- Pacing: @Diep speaks slowly and calmly, then @Linh answers slowly and calmly, then @Diep answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: charcoal crackling, a phone chiming with comments, customers chatting, motorbikes stopping. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 19 - Clip 2 (`canh-19/clip-2.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small cơm tấm rice stall at the mouth of a Sài Gòn alley in the morning: a charcoal grill with pork chops smoking, a big pot of broken rice, trays of pickles, low plastic stools and a folding table, motorbikes passing, warm morning sun.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @ChuTu = Chú Tư, 58, loyal chief accountant; thin, short grey hair, gentle lined face, wire-rimmed glasses; pale blue short-sleeve shirt tucked into grey trousers, an old leather watch, a worn brown ledger under his arm.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a plain grey T-shirt, dark trousers and a dark-green cloth apron, hair tied back under a cotton scarf.
- Wardrobe: in this shot @Diep wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
- Extra: a long line of customers stretches down the alley behind them, out of focus
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 50mm medium shot of the grey-haired accountant, slow push-in.
- Shot 2, 4–9s: 85mm close-up of the mother, locked off.
- Shot 3, 9–13s: 40mm over-the-shoulder shot from behind the mother onto the grey-haired accountant, slow push-in.
- Shot 4, 13–15s: 35mm medium two-shot of the grey-haired accountant and the mother, slow push-in.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @ChuTu hurries up waving the empty meat tray, speaking quickly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @ChuTu keeps speaking quickly, eyes fixed on @Diep.
- 2–3s (Shot 1): @ChuTu keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @ChuTu says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep turns to look at the long line down the alley, speaking at an even pace, while @ChuTu listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking at an even pace, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @ChuTu.
- 9–10s (CUT to Shot 3): @ChuTu stops and points at her face, speaking slowly and softly, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @ChuTu keeps speaking slowly and softly, eyes fixed on @Diep.
- 11–12s (Shot 3): @ChuTu keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @ChuTu says the last words, then closes the mouth and looks at @Diep.
- 13–14s (CUT to Shot 4): @Diep laughs out loud without a sound, then bites her lip, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @ChuTu and @Diep hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.0s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking quickly in short lively phrases, every word still clear, delighted): "Chị Diệp ơi, hết sườn rồi! Mới mười giờ sáng mà khách xếp hàng tới cuối hẻm!"
- Turn 2, 4.5–8.3s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, flustered): "Thiệt hả chú? Vậy chú chạy ra chợ mua thêm chục ký sườn giùm con."
- Turn 3, 8.8–12.7s, spoken on camera by @ChuTu (man of 58, calm dry tenor, unhurried Southern speech, plain and honest, speaking slowly and softly, unhurried, with a short natural pause between phrases, tender): "Chị cười rồi kìa. Nửa năm nay, lần đầu tôi thấy chị cười đó."
- Pacing: @ChuTu speaks quickly, then @Diep answers at an even everyday pace, then @ChuTu answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: charcoal crackling, a phone chiming with comments, customers chatting, motorbikes stopping. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 20 - Clip 1 (`canh-20/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 8s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @BaPhuong = Bà Phượng, 52, a tycoon's formidable wife; tall, sleek black bob, sharp cheekbones, dark red lipstick; black tailored dress, a pearl necklace, cream structured handbag with no logo.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the woman in black, locked off.
- Shot 2, 5–8s: 40mm over-the-shoulder shot from behind the woman in black onto the young woman, locked off.
- Shot 3, 8–13s: 50mm medium shot of the woman in black, locked off.
- Shot 4, 13–15s: 24mm wide shot of the penthouse living room, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @BaPhuong walks in without waiting, sunglasses in hand, speaking at an even pace, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @BaPhuong keeps speaking at an even pace, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @BaPhuong keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @BaPhuong says the last words, then closes the mouth and looks at @Tuyet.
- 4–5s (Shot 1): @Tuyet steps back in a silk robe, clutching it closed, speaking quickly, while @BaPhuong listens with mouth closed.
- 5–6s (CUT to Shot 2): @Tuyet keeps speaking quickly, leaning slightly forward.
- 6–7s (Shot 2): @Tuyet keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @BaPhuong.
- 8–9s (CUT to Shot 3): @BaPhuong sets her cream handbag on the marble island, speaking slowly and softly, while @Tuyet listens with mouth closed.
- 9–10s (Shot 3): @BaPhuong keeps speaking slowly and softly, brows drawn together as the words come.
- 10–11s (Shot 3): @BaPhuong keeps speaking slowly and softly, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @BaPhuong keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @BaPhuong says the last words, then closes the mouth and looks at @Tuyet.
- 13–14s (CUT to Shot 4): @Tuyet glances at the door behind her, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @BaPhuong and @Tuyet hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.2s, spoken on camera by @BaPhuong (woman of 52, low cool contralto, crisp Southern Sài Gòn accent, unhurried and icy, speaking at a natural, even conversational pace, polite steel): "Cô là Tuyết phải không? Tôi là vợ của ông Lực. Tôi vô được chứ?"
- Turn 2, 4.7–7.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, rattled): "Chị tự tiện vô nhà người ta vậy hả? Ai cho chị lên tới đây?"
- Turn 3, 8.4–12.9s, spoken on camera by @BaPhuong (woman of 52, low cool contralto, crisp Southern Sài Gòn accent, unhurried and icy, speaking slowly and softly, unhurried, with a short natural pause between phrases, unhurried): "Bảo vệ cho tôi lên. Tòa nhà này, chồng tôi là cổ đông lớn mà cô."
- Pacing: @BaPhuong speaks at an even everyday pace, then @Tuyet answers quickly, then @BaPhuong answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.9s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a doorbell, heels clicking on marble, the hum of the city, a drawer sliding. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 20 - Clip 2 (`canh-20/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A glamorous penthouse overlooking the Sài Gòn river at night: a velvet sofa, a glass display cabinet of handbags, a marble kitchen island, floor-to-ceiling windows full of city lights, cool blue light with warm lamp accents.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @BaPhuong = Bà Phượng, 52, a tycoon's formidable wife; tall, sleek black bob, sharp cheekbones, dark red lipstick; black tailored dress, a pearl necklace, cream structured handbag with no logo.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; fitted red satin slip dress, thin diamond necklace, nude stiletto heels, small quilted black handbag with no logo.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the young woman onto the woman in black, gentle handheld drift.
- Shot 2, 5–9s: 50mm medium shot of the young woman, gentle handheld drift.
- Shot 3, 9–15s: 85mm close-up of the woman in black, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @BaPhuong sets the handbag down and looks her in the eye, speaking slowly and softly, while @Tuyet listens with mouth closed.
- 1–2s (Shot 1): @BaPhuong keeps speaking slowly and softly, eyes fixed on @Tuyet.
- 2–3s (Shot 1): @BaPhuong keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @BaPhuong keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @BaPhuong says the last words, then closes the mouth and looks at @Tuyet.
- 5–6s (CUT to Shot 2): @Tuyet backs up against the kitchen island, speaking at an even pace, while @BaPhuong listens with mouth closed.
- 6–7s (Shot 2): @Tuyet keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Tuyet keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet says the last words, then closes the mouth and looks at @BaPhuong.
- 9–10s (CUT to Shot 3): @BaPhuong slides a folder of papers across the marble, speaking at an even pace, while @Tuyet listens with mouth closed.
- 10–11s (Shot 3): @BaPhuong keeps speaking at an even pace, eyes fixed on @Tuyet.
- 11–12s (Shot 3): @BaPhuong keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @BaPhuong keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @BaPhuong says the last words, then closes the mouth and looks at @Tuyet.
- 14–15s (Shot 3): @Tuyet opens the folder with trembling fingers, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @BaPhuong (woman of 52, low cool contralto, crisp Southern Sài Gòn accent, unhurried and icy, speaking slowly and softly, unhurried, with a short natural pause between phrases, knowing): "Đứng tên cô, nhưng tiền là của người khác. Chuyện đó cô phải rõ nhất chứ."
- Turn 2, 5.4–8.9s, spoken on camera by @Tuyet (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, faltering): "Chị, chị nói vậy là sao? Căn này là anh Khang mua cho em."
- Turn 3, 9.4–14.2s, spoken on camera by @BaPhuong (woman of 52, low cool contralto, crisp Southern Sài Gòn accent, unhurried and icy, speaking at a natural, even conversational pace, closing the trap): "Tôi biết. Ông Khang đang kiện đòi lại đó. Thẩm mỹ viện của cô cũng đang bị tố cáo."
- Pacing: @BaPhuong speaks slowly and calmly, then @Tuyet answers at an even everyday pace, then @BaPhuong answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 14.2s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a doorbell, heels clicking on marble, the hum of the city, a drawer sliding. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 20 - Clip 3 (`canh-20/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 12s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
The private marble hallway outside a penthouse door at night: a heavy dark door with a digital keypad lock, cold strip lights, a polished floor, an elevator lobby at the far end.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; a plain black dress, no jewellery, hair loose, carrying a small suitcase.
- Wardrobe: in this shot @Tuyet wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 50mm medium shot of the young woman, slow dolly to the side.
- Shot 2, 6–12s: 85mm close-up of the young woman, locked off.
- Shot 3, 12–15s: 50mm medium shot of the young woman, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet presses her phone to her ear in the marble hallway, one suitcase beside her, speaking at an even pace.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes moving around the room.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth.
- 5–6s (Shot 1): @Tuyet lowers the phone slightly and stares at nothing, speaking slowly and softly.
- 6–7s (CUT to Shot 2): @Tuyet keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Tuyet keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet keeps speaking slowly and softly, eyes moving around the room.
- 9–10s (Shot 2): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 10–11s (Shot 2): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 11–12s (Shot 2): @Tuyet says the last words, then closes the mouth.
- 12–13s (CUT to Shot 3): @Tuyet shakes the phone and calls into it, speaking quickly.
- 13–14s (Shot 3): @Tuyet says the last words, then closes the mouth.
- 14–15s (Shot 3): @Tuyet stands alone in the hallway with one suitcase as the penthouse door clicks shut behind her, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, spoken on camera by @Tuyet alone in three parts in this order with a short breath between them, each said exactly once (no subtitles):
- Part 1, 0.4–5.2s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, desperate): "Anh Lực, anh Lực ơi! Vợ anh tới lấy hết đồ của em rồi, anh nói gì đi chứ!"
- Part 2, 5.7–11.6s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, hollow disbelief): "Anh nói sao? Anh hết tiền rồi thì hết duyên hả anh? Anh lấy câu của em nói với em hả?"
- Part 3, 12.1–13.6s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, panicked): "Alô? Alô! Anh cúp máy rồi hả?"
- Pacing: @Tuyet speaks at an even everyday pace, then @Tuyet continues slowly and calmly, then @Tuyet continues quickly; the change of speed is clearly audible.
- Throughout, @Tuyet's face and lips stay clearly visible while speaking, with a short breath between the parts; after the last word @Tuyet closes the mouth and says nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.6s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a doorbell, heels clicking on marble, the hum of the city, a drawer sliding. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 21 - Clip 1 (`canh-21/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A busy Sài Gòn street at noon: rows of motorbikes, street trees, shop fronts with no readable signs, bright hard sunlight.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 85mm close-up of the man in his forties, locked off.
- Shot 2, 6–10s: 50mm medium shot of the man in his forties, slow pull-back.
- Shot 3, 10–15s: 85mm close-up of the man in his forties, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang sits on his motorbike at a red light, reading his phone in its holder, speaking at an even pace.
- 1–2s (Shot 1): @Khang keeps speaking at an even pace, eyes moving around the room.
- 2–3s (Shot 1): @Khang keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Khang keeps speaking at an even pace, head tilting a little.
- 5–6s (Shot 1): @Khang says the last words, then closes the mouth.
- 6–7s (CUT to Shot 2): @Khang looks up from the phone into the traffic, speaking slowly and softly.
- 7–8s (Shot 2): @Khang keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang keeps speaking slowly and softly, eyes moving around the room.
- 9–10s (Shot 2): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 10–11s (CUT to Shot 3): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 11–12s (Shot 3): @Khang keeps speaking slowly and softly, head tilting a little.
- 12–13s (Shot 3): @Khang says the last words, then closes the mouth.
- 13–14s (Shot 3): @Khang pulls on his helmet as the light turns, mouth closed.
- 14–15s (Shot 3): Nobody speaks; @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, spoken on camera by @Khang alone in two parts in this order with a short breath between them, each said exactly once (no subtitles):
- Part 1, 0.4–5.7s (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, reading the order): "Ồ, đơn mới nè, quán cơm tấm cô Diệp, hai mươi phần, giao trong ba mươi phút cho kịp giờ trưa."
- Part 2, 6.2–13.2s (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, unsettled): "Cô Diệp, chắc là trùng tên thôi. Sài Gòn này đâu thiếu gì người tên Diệp. Mà nếu là cổ thật thì sao đây trời?"
- Pacing: @Khang speaks at an even everyday pace, then @Khang continues slowly and calmly; the change of speed is clearly audible.
- Throughout, @Khang's face and lips stay clearly visible while speaking, with a short breath between the parts; after the last word @Khang closes the mouth and says nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.2s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: lunchtime chatter, a charcoal grill hissing, motorbike engines idling, a delivery app ping. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 21 - Clip 2 (`canh-21/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A neat new cơm tấm restaurant in Sài Gòn: wooden tables, an open kitchen with a charcoal grill, potted plants, warm light through a wide shop front, customers out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 40mm over-the-shoulder shot from behind the man in his forties onto the little boy, slow push-in.
- Shot 2, 4–9s: 50mm medium shot of the man in his forties, slow push-in.
- Shot 3, 9–15s: 85mm close-up of the little boy, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Bong runs out of the busy restaurant toward the motorbike, speaking quickly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Bong keeps speaking quickly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Bong keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Bong says the last words, then closes the mouth and looks at @Khang.
- 4–5s (CUT to Shot 2): @Khang takes off his helmet and stares at the restaurant, speaking slowly and softly, while @Bong listens with mouth closed.
- 5–6s (Shot 2): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Khang keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Bong.
- 8–9s (Shot 2): @Bong tugs his father's sleeve toward the door, speaking at an even pace, while @Khang listens with mouth closed.
- 9–10s (CUT to Shot 3): @Bong keeps speaking at an even pace, brows drawn together as the words come.
- 10–11s (Shot 3): @Bong keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @Bong keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Bong says the last words, then closes the mouth and looks at @Khang.
- 13–14s (Shot 3): @Khang crouches and holds the boy's shoulders, mouth closed.
- 14–15s (Shot 3): Nobody speaks; @Bong and @Khang hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.0s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking quickly in short lively phrases, every word still clear, overjoyed): "Ba ơi! Ba ơi! Ba đi giao đồ ăn hả ba? Ba mặc áo đẹp ghê!"
- Turn 2, 4.5–8.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, stunned): "Bống, quán này là quán của mẹ con hả? Quán đẹp quá con."
- Turn 3, 8.7–13.2s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking at a natural, even conversational pace, proud): "Dạ! Mẹ con bán cơm ngon nhất Sài Gòn luôn đó ba, ai cũng nói vậy hết!"
- Pacing: @Bong speaks quickly, then @Khang answers slowly and calmly, then @Bong answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.2s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: lunchtime chatter, a charcoal grill hissing, motorbike engines idling, a delivery app ping. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 21 - Clip 3 (`canh-21/clip-3.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A neat new cơm tấm restaurant in Sài Gòn: wooden tables, an open kitchen with a charcoal grill, potted plants, warm light through a wide shop front, customers out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a plain white T-shirt and faded jeans, hair in a high ponytail.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- Wardrobe: in this shot @Linh and @Khang wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 50mm medium shot of the teenage girl, locked off.
- Shot 2, 5–10s: 85mm close-up of the man in his forties, locked off.
- Shot 3, 10–15s: 40mm over-the-shoulder shot from behind the man in his forties onto the teenage girl, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh sets a tall stack of boxed meals on the counter, speaking at an even pace, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking at an even pace, eyes fixed on @Khang.
- 2–3s (Shot 1): @Linh keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Linh keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang takes the boxes with both hands, speaking slowly and softly, while @Linh listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang keeps speaking slowly and softly, eyes fixed on @Linh.
- 9–10s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Linh.
- 10–11s (CUT to Shot 3): @Linh looks at him for a long moment, speaking slowly and softly, while @Khang listens with mouth closed.
- 11–12s (Shot 3): @Linh keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Linh keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang nods slowly, holding the boxes, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking at a natural, even conversational pace, even): "Hai mươi phần đây, ba kiểm lại đi. Đơn này của công ty cũ của ba đặt đó."
- Turn 2, 5.4–9.3s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, careful): "Linh, con cao hơn rồi đó. Con còn giận ba nhiều lắm không con?"
- Turn 3, 9.8–13.7s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking slowly and softly, unhurried, with a short natural pause between phrases, honest): "Con không giận nữa. Con chỉ không biết phải thương ba kiểu nào thôi."
- Pacing: @Linh speaks at an even everyday pace, then @Khang answers slowly and calmly, then @Linh answers slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: lunchtime chatter, a charcoal grill hissing, motorbike engines idling, a delivery app ping. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 22 - Clip 1 (`canh-22/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A neat new cơm tấm restaurant in Sài Gòn: wooden tables, an open kitchen with a charcoal grill, potted plants, warm light through a wide shop front, customers out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a plain grey T-shirt, dark trousers and a dark-green cloth apron, hair tied back under a cotton scarf.
- Wardrobe: in this shot @Khang and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 85mm close-up of the man in his forties, locked off.
- Shot 2, 5–10s: 40mm over-the-shoulder shot from behind the man in his forties onto the mother, gentle handheld drift.
- Shot 3, 10–15s: 50mm medium shot of the man in his forties, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang stands in the doorway holding his helmet, speaking slowly and softly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking slowly and softly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Khang keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep keeps wiping the wooden table, speaking at an even pace, while @Khang listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking at an even pace, eyes fixed on @Khang.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Khang.
- 10–11s (CUT to Shot 3): @Khang steps inside toward her, speaking quickly, while @Diep listens with mouth closed.
- 11–12s (Shot 3): @Khang keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Khang keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep folds the cloth and sets it down, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, raw): "Diệp, anh sai rồi. Anh mất hết mới hiểu ra. Anh xin về, được không em?"
- Turn 2, 5.4–9.4s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, steady): "Anh về đâu? Biệt thự đâu còn. Phòng trọ của em không có chỗ cho anh."
- Turn 3, 9.9–13.7s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking quickly in short lively phrases, every word still clear, begging): "Anh làm lại từ đầu! Anh hứa với em, anh sẽ làm lại hết, nhà, xe, công ty!"
- Pacing: @Khang speaks slowly and calmly, then @Diep answers at an even everyday pace, then @Khang answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.7s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an empty restaurant, a broom on tiles, the last coals ticking, a motorbike passing slowly. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 22 - Clip 2 (`canh-22/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A neat new cơm tấm restaurant in Sài Gòn: wooden tables, an open kitchen with a charcoal grill, potted plants, warm light through a wide shop front, customers out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a plain grey T-shirt, dark trousers and a dark-green cloth apron, hair tied back under a cotton scarf.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- Wardrobe: in this shot @Diep and @Khang wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the man in his forties onto the mother, slow dolly to the side.
- Shot 2, 5–10s: 50mm medium shot of the man in his forties, slow dolly to the side.
- Shot 3, 10–15s: 85mm close-up of the mother, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Diep sits down across from him, speaking slowly and softly, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Diep keeps speaking slowly and softly, eyes fixed on @Khang.
- 2–3s (Shot 1): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Diep says the last words, then closes the mouth and looks at @Khang.
- 5–6s (CUT to Shot 2): @Khang stares at his empty hands on the table, speaking at an even pace, while @Diep listens with mouth closed.
- 6–7s (Shot 2): @Khang keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Diep.
- 9–10s (Shot 2): @Diep lays her hands flat on the table, speaking at an even pace, while @Khang listens with mouth closed.
- 10–11s (CUT to Shot 3): @Diep keeps speaking at an even pace, eyes fixed on @Khang.
- 11–12s (Shot 3): @Diep keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Khang covers his eyes with one hand, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, the heart of it): "Nhà mình mất không phải vì hết tiền. Mất từ hôm anh không về ăn cơm."
- Turn 2, 5.4–9.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, ashamed): "Anh nhớ rồi. Hôm kỷ niệm, em đợi anh tới chín giờ, cơm nguội hết."
- Turn 3, 9.7–13.5s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, no anger left): "Cơm nguội thì hâm lại được. Nhưng người ngồi đợi thì nguội luôn rồi anh."
- Pacing: @Diep speaks slowly and calmly, then @Khang answers at an even everyday pace, then @Diep answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an empty restaurant, a broom on tiles, the last coals ticking, a motorbike passing slowly. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 23 - Clip 1 (`canh-23/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 8s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A cheap rented room at midnight: bare walls, a narrow bed, a cardboard box of lipsticks, a ring light on a stand, a phone on a small tripod, one suitcase, a dim desk lamp.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; an old faded white T-shirt, grey sweatpants, no makeup, hair in a messy bun.
- Wardrobe: in this shot @Tuyet wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 50mm medium shot of the young woman, slow pull-back.
- Shot 2, 5–8s: 85mm close-up of the young woman, locked off.
- Shot 3, 8–15s: 50mm medium shot of the young woman, slow pull-back.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet reads from the phone screen with a frown, speaking at an even pace.
- 1–2s (Shot 1): @Tuyet keeps speaking at an even pace, eyes moving around the room.
- 2–3s (Shot 1): @Tuyet keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet says the last words, then closes the mouth.
- 5–6s (CUT to Shot 2): @Tuyet lifts the phone off the tripod, speaking quickly.
- 6–7s (Shot 2): @Tuyet keeps speaking quickly, head tilting a little.
- 7–8s (Shot 2): @Tuyet says the last words, then closes the mouth.
- 8–9s (CUT to Shot 3): @Tuyet stares at the screen in her hands, speaking slowly and softly.
- 9–10s (Shot 3): @Tuyet keeps speaking slowly and softly, brows drawn together as the words come.
- 10–11s (Shot 3): @Tuyet keeps speaking slowly and softly, eyes moving around the room.
- 11–12s (Shot 3): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Tuyet says the last words, then closes the mouth.
- 14–15s (Shot 3): @Tuyet sets the phone face down on the bed, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, spoken on camera by @Tuyet alone in three parts in this order with a short breath between them, each said exactly once (no subtitles):
- Part 1, 0.4–4.7s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, reading aloud): "Có bình luận nè: chị ơi, sao chị không live ở văn phòng tổng tài nữa vậy?"
- Part 2, 5.2–8.0s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking quickly in short lively phrases, every word still clear, rattled): "Ai vậy? Ai nói vậy? Bạn là ai mà biết chuyện văn phòng?"
- Part 3, 8.5–13.5s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, stunned): "Bạn nói bạn là con gái anh Khang. Ba bạn bây giờ đi giao cơm cho mẹ bạn."
- Pacing: @Tuyet speaks at an even everyday pace, then @Tuyet continues quickly, then @Tuyet continues slowly and calmly; the change of speed is clearly audible.
- Throughout, @Tuyet's face and lips stay clearly visible while speaking, with a short breath between the parts; after the last word @Tuyet closes the mouth and says nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.5s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a buzzing ring light, a dog barking far off, a motorbike in the alley, the hum of a cheap fan. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 23 - Clip 2 (`canh-23/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 11s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A cheap rented room at midnight: bare walls, a narrow bed, a cardboard box of lipsticks, a ring light on a stand, a phone on a small tripod, one suitcase, a dim desk lamp.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Tuyet = Tuyết, 27, glamorous livestream seller; slender, long glossy honey-brown wavy hair, big doe eyes with lash extensions, glossy red lips; an old faded white T-shirt, grey sweatpants, no makeup, hair in a messy bun.
- Wardrobe: in this shot @Tuyet wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 85mm close-up of the young woman, locked off.
- Shot 2, 6–11s: 50mm medium shot of the young woman, slow push-in.
- Shot 3, 11–15s: 85mm close-up of the young woman, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Tuyet looks at a small faded photo of an old village woman tucked in the suitcase lid, speaking slowly and softly.
- 1–2s (Shot 1): @Tuyet keeps speaking slowly and softly, eyes moving around the room.
- 2–3s (Shot 1): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 4–5s (Shot 1): @Tuyet keeps speaking slowly and softly, head tilting a little.
- 5–6s (Shot 1): @Tuyet says the last words, then closes the mouth.
- 6–7s (CUT to Shot 2): @Tuyet touches the photo with one finger, speaking at an even pace.
- 7–8s (Shot 2): @Tuyet keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Tuyet keeps speaking at an even pace, eyes moving around the room.
- 9–10s (Shot 2): @Tuyet says the last words, then closes the mouth.
- 10–11s (Shot 2): @Tuyet reaches up and switches off the ring light, speaking slowly and softly.
- 11–12s (CUT to Shot 3): @Tuyet keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Tuyet keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Tuyet says the last words, then closes the mouth.
- 14–15s (Shot 3): @Tuyet sits in the dark room lit only by the alley lamp through the window, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, spoken on camera by @Tuyet alone in three parts in this order with a short breath between them, each said exactly once (no subtitles):
- Part 1, 0.4–5.7s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, remembering): "Mẹ mình ở quê từng nói, cái gì giật được của người ta thì cũng có người giật lại."
- Part 2, 6.2–10.2s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking at a natural, even conversational pace, quietly): "Hồi đó mình cười mẹ quê mùa. Bây giờ mình mới biết là mẹ nói đúng."
- Part 3, 10.7–14.1s (young woman of 27, sweet high soprano with a sing-song Sài Gòn lilt that can turn cold and flat, speaking slowly and softly, unhurried, with a short natural pause between phrases, the last honest thing): "Tại mình đặt hết vô một người, mà người đó giống mình."
- Pacing: @Tuyet speaks slowly and calmly, then @Tuyet continues at an even everyday pace, then @Tuyet continues slowly and calmly; the change of speed is clearly audible.
- Throughout, @Tuyet's face and lips stay clearly visible while speaking, with a short breath between the parts; after the last word @Tuyet closes the mouth and says nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 14.1s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: a buzzing ring light, a dog barking far off, a motorbike in the alley, the hum of a cheap fan. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 24 - Clip 1 (`canh-24/clip-1.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small rented house in a Sài Gòn alley in the evening: a family meal laid out on a mat on the tiled floor, a small ancestor altar, a window with a pot of flowers, a birthday cake with lit candles, warm yellow lamp light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a simple light-blue blouse and dark trousers, hair down.
- Wardrobe: in this shot @Khang and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 40mm over-the-shoulder shot from behind the mother onto the man in his forties, locked off.
- Shot 2, 4–9s: 50mm medium shot of the mother, locked off.
- Shot 3, 9–15s: 85mm close-up of the man in his forties, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Khang takes the cheap silk scarf from his jacket pocket, speaking slowly and softly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Khang keeps speaking slowly and softly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Khang keeps speaking slowly and softly, one hand moving with the words.
- 3–4s (Shot 1): @Khang says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep looks at the folded scarf without taking it, speaking at an even pace, while @Khang listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking at an even pace, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Khang.
- 9–10s (CUT to Shot 3): @Khang lays the scarf on the mat beside her, speaking at an even pace, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @Khang keeps speaking at an even pace, eyes fixed on @Diep.
- 11–12s (Shot 3): @Khang keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Khang keeps speaking at an even pace, leaning slightly forward.
- 13–14s (Shot 3): @Khang says the last words, then closes the mouth and looks at @Diep.
- 14–15s (Shot 3): @Diep picks up the scarf and folds it once more, mouth closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, careful): "Diệp, anh trả lại em cái khăn này. Em nhớ nó không?"
- Turn 2, 4.3–8.3s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, surprised): "Sao anh còn giữ nó? Em tưởng em bỏ lại ở biệt thự hôm đó rồi."
- Turn 3, 8.8–13.6s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking at a natural, even conversational pace, plain): "Anh lượm lại hôm niêm phong. Món rẻ nhất, mà người nhận lại là người quý nhất đó em."
- Pacing: @Khang speaks slowly and calmly, then @Diep answers at an even everyday pace, then @Khang answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.6s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: children laughing, a birthday song hummed by neighbours, chopsticks on bowls, a fan turning. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 24 - Clip 2 (`canh-24/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 6s, 11s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small rented house in a Sài Gòn alley in the evening: a family meal laid out on a mat on the tiled floor, a small ancestor altar, a window with a pot of flowers, a birthday cake with lit candles, warm yellow lamp light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- @Khang = Khang, 42, proud CEO of a furniture company; tall and broad-shouldered, slicked-back black hair greying at the temples, clean-shaven, confident heavy-lidded eyes; an orange delivery-rider jacket with no logo over a grey T-shirt, dark jeans, worn sneakers, bare wrist, a motorbike helmet.
- Wardrobe: in this shot @Khang wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–6s: 50mm medium shot of the little boy, gentle handheld drift.
- Shot 2, 6–11s: 85mm close-up of the man in his forties, locked off.
- Shot 3, 11–15s: 40mm over-the-shoulder shot from behind the man in his forties onto the little boy, gentle handheld drift.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Bong climbs into his father's lap in front of the cake, speaking at an even pace, while @Khang listens with mouth closed.
- 1–2s (Shot 1): @Bong keeps speaking at an even pace, eyes fixed on @Khang.
- 2–3s (Shot 1): @Bong keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Bong keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Bong says the last words, then closes the mouth and looks at @Khang.
- 5–6s (Shot 1): @Khang puts his phone into his jacket and zips the pocket, speaking slowly and softly, while @Bong listens with mouth closed.
- 6–7s (CUT to Shot 2): @Khang keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Khang keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Khang keeps speaking slowly and softly, eyes fixed on @Bong.
- 9–10s (Shot 2): @Khang says the last words, then closes the mouth and looks at @Bong.
- 10–11s (Shot 2): @Bong leans over the cake with puffed cheeks, speaking quickly, while @Khang listens with mouth closed.
- 11–12s (CUT to Shot 3): @Bong keeps speaking quickly, one hand moving with the words.
- 12–13s (Shot 3): @Bong keeps speaking quickly, leaning slightly forward.
- 13–14s (Shot 3): @Bong says the last words, then closes the mouth and looks at @Khang.
- 14–15s (Shot 3): @Bong blows out the candles, and @Khang hugs him, both mouths closed. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–5.2s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking at a natural, even conversational pace, hopeful): "Ba ơi, bữa nay ba ở lại ăn cơm với con hả ba? Ăn hết bữa luôn nha?"
- Turn 2, 5.7–10.2s, spoken on camera by @Khang (man of 42, deep resonant baritone, Southern Sài Gòn accent, loud and self-assured, speaking slowly and softly, unhurried, with a short natural pause between phrases, promise): "Ừ, ba ăn cơm với con. Ăn hết bữa luôn, ba cất điện thoại rồi nè."
- Turn 3, 10.7–14.0s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking quickly in short lively phrases, every word still clear, excited): "Vậy con thổi nến nha! Con ước, con ước nhà mình ăn cơm chung hoài!"
- Pacing: @Bong speaks at an even everyday pace, then @Khang answers slowly and calmly, then @Bong answers quickly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 14.0s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: children laughing, a birthday song hummed by neighbours, chopsticks on bowls, a fan turning. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 25 - Clip 1 (`canh-25/clip-1.md`)

```markdown
A 15-second live-action film sequence of 4 shots, 16:9 widescreen, 24 fps, with hard cuts only at 4s, 9s, 13s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A neat new cơm tấm restaurant in Sài Gòn: wooden tables, an open kitchen with a charcoal grill, potted plants, warm light through a wide shop front, customers out of focus.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Linh = Linh, 14, the couple's daughter; tall and thin for her age, long straight black hair in a high ponytail, serious dark eyes; a plain white T-shirt and faded jeans, hair in a high ponytail.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a crisp white shirt, black trousers, hair in a neat low bun.
- Wardrobe: in this shot @Linh and @Diep wear the outfits written above, not the outfit in the reference image; faces and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 4 shots, hard cuts only at the marked seconds]
- Shot 1, 0–4s: 85mm close-up of the teenage girl, locked off.
- Shot 2, 4–9s: 40mm over-the-shoulder shot from behind the teenage girl onto the mother, slow dolly to the side.
- Shot 3, 9–13s: 50mm medium shot of the teenage girl, slow dolly to the side.
- Shot 4, 13–15s: 24mm wide shot of the busy little restaurant, slow dolly to the side.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Linh holds up her phone toward her mother, speaking quickly, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Linh keeps speaking quickly, eyes fixed on @Diep.
- 2–3s (Shot 1): @Linh keeps speaking quickly, one hand moving with the words.
- 3–4s (Shot 1): @Linh says the last words, then closes the mouth and looks at @Diep.
- 4–5s (CUT to Shot 2): @Diep tastes the sauce from a small spoon, speaking slowly and softly, while @Linh listens with mouth closed.
- 5–6s (Shot 2): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 6–7s (Shot 2): @Diep keeps speaking slowly and softly, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking slowly and softly, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Linh.
- 9–10s (CUT to Shot 3): @Linh reads the question from the screen, speaking at an even pace, while @Diep listens with mouth closed.
- 10–11s (Shot 3): @Linh keeps speaking at an even pace, eyes fixed on @Diep.
- 11–12s (Shot 3): @Linh keeps speaking at an even pace, one hand moving with the words.
- 12–13s (Shot 3): @Linh says the last words, then closes the mouth and looks at @Diep.
- 13–14s (CUT to Shot 4): @Diep looks into the phone, thinks, and gives a small honest smile, mouth closed.
- 14–15s (Shot 4): Nobody speaks; @Linh and @Diep hold still, mouths closed, as the moment settles. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–3.8s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking quickly in short lively phrases, every word still clear, thrilled): "Mẹ ơi, livestream bữa nay mười nghìn người coi luôn đó! Mẹ nói gì đi mẹ!"
- Turn 2, 4.3–8.5s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, grounded): "Đông mấy cũng vậy con. Cơm phải ngon trước, rồi mới tới người ta coi."
- Turn 3, 9.0–12.8s, spoken on camera by @Linh (girl of 14, clear bright teenage voice, Southern accent, quick and sharp, speaking at a natural, even conversational pace, careful): "Có người hỏi mẹ còn buồn ba không. Mẹ trả lời thiệt lòng nha mẹ."
- Pacing: @Linh speaks quickly, then @Diep answers slowly and calmly, then @Linh answers at an even everyday pace; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 12.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an opening-day crowd, firecracker-free cheers, the grill roaring, then a quiet house with chopsticks and laughter. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```

---

## Cảnh 25 - Clip 2 (`canh-25/clip-2.md`)

```markdown
A 15-second live-action film sequence of 3 shots, 16:9 widescreen, 24 fps, with hard cuts only at 5s, 10s; one place and one moment, sound and action continuous across the cuts.

[STYLE]
Photorealistic live-action Vietnamese family drama set in Sài Gòn today; glossy golden luxury in the villa, cold blue glass in the office and penthouse, grey rain on the day of the seizure, flat fluorescent light in the rented room, warm morning sun at the rice stall; natural skin texture, subtle 35mm film grain, shallow depth of field.

[LIGHTING]
Naturalistic lighting: warm golden chandelier light in the villa, cool blue-white glass light in the CEO office and the penthouse, overcast grey rain at the villa gate, harsh single fluorescent tube in the rented room, warm low morning sun and charcoal smoke at the rice stall, soft yellow lamp light in the small house at the end.

[LOCATION]
A small rented house in a Sài Gòn alley in the evening: a family meal laid out on a mat on the tiled floor, a small ancestor altar, a window with a pot of flowers, a birthday cake with lit candles, warm yellow lamp light.

[CHARACTERS]
Keep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their backgrounds, furniture or signboards, and never flash or display the studio reference portrait card; the characters are already in place in the very first frame.
- @Bong = Bống, 6, the couple's little son; small, chubby cheeks, short black bowl haircut, big round eyes; plain yellow T-shirt, blue shorts, small sandals.
- @Diep = Diệp, 38, gentle home-maker wife and former co-founder of a furniture company; slim, warm oval face, shoulder-length black hair tied in a low ponytail, kind tired dark eyes, almost no makeup; a soft light-blue blouse with an old cheap silk scarf around her shoulders, hair in a low bun.
- Wardrobe: in this shot @Diep wears the outfit written above, not the outfit in the reference image; face and hair stay identical.
Nobody else appears in the shot.

[SHOT LIST — 3 shots, hard cuts only at the marked seconds]
- Shot 1, 0–5s: 40mm over-the-shoulder shot from behind the mother onto the little boy, slow pull-back.
- Shot 2, 5–10s: 50mm medium shot of the mother, slow pull-back.
- Shot 3, 10–15s: 85mm close-up of the mother, locked off.
- Continuity: new camera setup; the characters are already in place in the first frame and the first speaker starts talking within the first second.
- Every cut keeps the same lighting, wardrobe, props and screen direction; whoever is speaking has the face clearly on screen in that shot.
- Eyelines: the camera stays on one side of the line between the characters (180-degree rule) so their eyes meet across the cuts.

[TIMELINE — second by second]
Emotion shows through physical cues (breathing, eyes, jaw, hands, posture); one clear action per second; clothing stays fully worn.
- 0–1s (Shot 1): @Bong looks around the small lamp-lit room with a bowl in his hands, speaking at an even pace, while @Diep listens with mouth closed.
- 1–2s (Shot 1): @Bong keeps speaking at an even pace, eyes fixed on @Diep.
- 2–3s (Shot 1): @Bong keeps speaking at an even pace, one hand moving with the words.
- 3–4s (Shot 1): @Bong keeps speaking at an even pace, leaning slightly forward.
- 4–5s (Shot 1): @Bong says the last words, then closes the mouth and looks at @Diep.
- 5–6s (CUT to Shot 2): @Diep puts a piece of fish into his bowl, speaking at an even pace, while @Bong listens with mouth closed.
- 6–7s (Shot 2): @Diep keeps speaking at an even pace, head tilting a little.
- 7–8s (Shot 2): @Diep keeps speaking at an even pace, brows drawn together as the words come.
- 8–9s (Shot 2): @Diep keeps speaking at an even pace, eyes fixed on @Bong.
- 9–10s (Shot 2): @Diep says the last words, then closes the mouth and looks at @Bong.
- 10–11s (CUT to Shot 3): @Diep looks around the mat at everyone eating, speaking slowly and softly, while @Bong listens with mouth closed.
- 11–12s (Shot 3): @Diep keeps speaking slowly and softly, one hand moving with the words.
- 12–13s (Shot 3): @Diep keeps speaking slowly and softly, leaning slightly forward.
- 13–14s (Shot 3): @Diep says the last words, then closes the mouth and looks at @Bong.
- 14–15s (Shot 3): @Diep and @Bong eat together in the warm lamp light, mouths closed, the old cheap silk scarf around her shoulders. The sequence settles on this as its final frame.

[AUDIO]
- Dialogue in Vietnamese with exact lip-sync, three spoken turns in this order, each said exactly once (no subtitles):
- Turn 1, 0.4–4.9s, spoken on camera by @Bong (boy of 6, high small child's voice, Southern accent, earnest, speaking at a natural, even conversational pace, curious): "Mẹ ơi, sao nhà mình bây giờ nhỏ vậy mẹ? Hồi xưa nhà mình to lắm mà."
- Turn 2, 5.4–9.4s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking at a natural, even conversational pace, remembering): "Hồi xưa nhà to, mà tối nào cũng thiếu một người ăn cơm, con nhớ không?"
- Turn 3, 9.9–13.8s, spoken on camera by @Diep (woman of 38, soft warm alto, gentle Southern Sài Gòn accent, steady and quiet, speaking slowly and softly, unhurried, with a short natural pause between phrases, the last word): "Bây giờ nhà nhỏ, mà đủ người ăn cơm. Vậy là nhà rồi con."
- Pacing: @Bong speaks at an even everyday pace, then @Diep answers at an even everyday pace, then @Diep continues slowly and calmly; the change of speed is clearly audible.
- Throughout, each speaker's face and lips stay clearly visible while speaking; only the person whose turn it is moves the lips while the other listens with the mouth closed; after the last word both close their mouths and say nothing more — no repeated words, no echo. No narrator and no other voices.
- Voices: every character speaks natural Southern Sài Gòn Vietnamese (never Northern or Central accents), says each word once and clearly, and sounds clearly different from the other speaker in pitch, age and texture.
- All speech is over by 13.8s. From then until 15.0s nobody says a single word: the last beat plays as a silent reaction over ambience and sound effects, and no line or part of a line is ever said again to fill the time.
- Speak only the Vietnamese words inside the double quotes, once, with natural Southern Sài Gòn Vietnamese tones; never read these directions, names or tags aloud.
- SFX: an opening-day crowd, firecracker-free cheers, the grill roaring, then a quiet house with chopsticks and laughter. Ambience continues to 15.0s. No music.

[AVOID]
On-screen text of any kind (subtitles, captions, titles, credits, watermarks, logos, TV graphics, digital clock readouts), readable writing on signs, labels, name tags, paper or phone screens, blurry faces, distorted hands, background music, letterbox bars, cuts at any moment other than the planned shot changes, jump cuts, a change of location, extra people, extra or fused fingers, face or costume changes, slurred speech, repeated, stuttered or echoed words, the line spoken twice, mumbled or swallowed words, an off-screen narrator or voice-over, Northern Hà Nội or Central Vietnamese accents.
```
