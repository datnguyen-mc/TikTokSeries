# -*- coding: utf-8 -*-
# BẢN THỬ: 5 shot thử nhân vật (Tín 19/46, mẹ 46/72), phòng xử, gánh xôi, bàn phím mòn chữ. Nạp bằng exec từ data.py.
TH = "Thử"
scene("T1", "Phiên tòa (thử, cảnh 01)", TH, "Năm 27 · ngày đầu xét xử", "PTOA", PLACE_SOUND["PTOA"], [
  ("Chủ tịch… Tín Group", 7, ["T4a"],
   "50mm medium close-up of @Tin46 from a slight three-quarter angle on his LEFT side, standing inside the waist-high dark-wood defendant's stand, both hands resting on the wooden rail in front of him; the gallery benches blurred far behind him; locked-off with a very slow push-in",
   "@Tin46 stands very still in the defendant's stand, his fingertips lightly tapping the wooden rail as if typing on a keyboard. At the off-screen judge's question the tapping stops; he hesitates, his eyes slide for an instant toward the gallery behind him, then he answers in a low voice, looking down at the rail. His hands stay on the rail the whole time.",
   [("ChuToa", "Nghề nghiệp trước khi bị tạm giam?", "dry, formal|khô, nghiêm"),
    ("Tin46", "Chủ tịch… Tín Group.", "hesitant, low, ashamed|ngập ngừng, thấp giọng, ngượng", 1.0)], "",
   "Tín ở vành móng ngựa, ngón tay gõ lên thanh gỗ như gõ phím; nghe hỏi nghề nghiệp thì ngập ngừng, liếc về hàng ghế dự khán, đáp khẽ."),
  ("Gói xôi", 5, ["M3a"],
   "85mm close-up of @Me72 seated on a long dark-wood bench in the second row of the gallery, three-quarter view from her right, an indigo cloth tote bag held on her lap with both hands; the people beside her are soft, out of focus and turned away",
   "@Me72 sits very straight, her old hands tightening on the cloth bag on her lap. She does not look at anyone; after a beat her lips barely move as she whispers to herself, then she presses them together and lowers her eyes.",
   [("Me72", "Gói xôi.", "a barely audible whisper to herself|thì thầm như nói với chính mình", 1.5)], "",
   "Mẹ ngồi hàng ghế thứ hai, hai tay giữ túi vải chàm, thì thầm: 'Gói xôi.'"),
])
scene("T2", "Chữ tín (thử, cảnh 02)", TH, "Năm 0 · rạng sáng mùa đông", "PNGO", PLACE_SOUND["PNGO"], [
  ("Mất chữ tín là mất hết", 8, ["M1a", "T1a"],
   "35mm medium two-shot from across the alley, slightly low: @Me46 sits on the low blue plastic stool by the steaming pot on the LEFT of frame, @Tin19 stands on the RIGHT beside the basket; the dark trunk of the old sấu tree soft at the frame edge, the yellow streetlight and mist behind them",
   "@Me46 scoops sticky rice onto a banana leaf and hands it to @Tin19 without looking up; @Tin19 folds the leaf and ties it with a thin bamboo strip, quick and practised. She speaks calmly while she works; steam drifts between them. On her last words @Tin19 glances at her.",
   [("Me46", "Người ta cho mình ghi sổ, là người ta tin mình.", "calm, not looking up from her work|bình thản, tay vẫn làm"),
    ("Me46", "Mất tiền còn kiếm lại được. Mất chữ tín là mất hết.", "quiet and firm|khẽ mà chắc")], "",
   "Mẹ xới xôi, Tín gói lá; mẹ nói, không ngẩng lên: 'Người ta cho mình ghi sổ… Mất chữ tín là mất hết.'"),
  ("Mẹ đặt tên con là Tín", 7, ["M1a", "T1a"],
   "50mm medium two-shot in profile under the sấu tree: @Me46 seated on the low stool on the LEFT of frame looks up at @Tin19 standing on the RIGHT of frame; both faces in three-quarter profile, steam rising from the pot between them",
   "@Me46 stops working, lifts her eyes and looks straight at her son as she speaks, gently. @Tin19 scratches the back of his head, embarrassed, and answers with a quick grin.",
   [("Me46", "Mẹ đặt tên con là Tín, là để con nhớ câu ấy.", "looking straight at him, gentle|nhìn thẳng con, dịu dàng"),
    ("Tin19", "Con nhớ rồi.", "embarrassed, grinning|cười ngượng")], "",
   "Mẹ ngẩng lên nhìn thẳng con: 'Mẹ đặt tên con là Tín…'; Tín gãi đầu cười: 'Con nhớ rồi.'"),
])
scene("T3", "Phím Enter (thử, cảnh 06)", TH, "Năm 3 · đêm mưa", "PTRO", PLACE_SOUND["PTRO"], [
  ("Phím Enter", 6, [],
   "100mm macro extreme close-up at a low angle across the worn cream keyboard: the large L-shaped Enter key fills the centre of the frame, the neighbouring blank keycaps soft around it; the bluish glow of the CRT monitor washes over the keys from the top of frame",
   "A young man's right index finger, the cuff of a blue-and-white checked shirt at the edge of frame, hovers just above the worn blank Enter key, trembling slightly. Rain shadows ripple over the keys. After a long beat the finger presses the key down firmly and holds it.",
   [], "",
   "Đặc tả bàn phím mòn hết chữ: ngón trỏ lơ lửng trên phím Enter, bóng mưa gợn trên phím, rồi ấn xuống."),
])
