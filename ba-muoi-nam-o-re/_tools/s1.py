# -*- coding: utf-8 -*-
"""Chia clip phần 1–7. k(máy quay, người trong khung, nhịp kịch bản, hành động)."""
from chains import part, scene, chain, k, LT

PHOTO = dict(Dieu='L', Vuong='L', Doan='C', Bach='R', Thuc='R', Khiem='R', ThoAnh='C')
MEAL = dict(Doan='C', Vuong='L', Dieu='L', Tuong='R', Chau='R', Bach='R', Khiem='R', Thuc='R')
C96 = dict(Khiem='K28', Thuc='T25', Chinh='CC58')

# ───────── PHẦN 1 · Đứng ra ngoài ─────────
part(1)
scene('HALL', LT['am7'], side=PHOTO,
      pos='the family stands in one row in front of the altar for a birthday photo, already in place: from frame-left Diệu, Vượng, cụ Đoan in the centre, Bách, Thục, and Khiêm at the far right end; the photographer stands in front of them with his camera; the big panel beside the altar is covered with a red cloth')
chain()
k('W; from just behind the photographer\'s camera on its tripod, the camera body soft in the foreground, the family lined up in front of the altar', 'Dieu Vuong Doan Bach Thuc Khiem', '0,1',
  "The lens racks into focus on the family. At the far right end of the row @Khiem stands half a step apart from the others.", refs=['SET', 'Doan', 'Khiem', 'Thuc'], off=['ThoAnh'], dl={1: 'cheerful, from behind the camera'})
k('MS Dieu; at the left end of the row', 'Dieu', '2', "@Dieu turns her head toward the right end of the row and flicks her fingers, as if shooing a fly.")
k('MCU Thuc', 'Thuc', '3', "@Thuc, stung, answers her sister-in-law across the row, keeping her voice low.")
k('MW Dieu+Vuong+Doan; the left half of the row', 'Dieu Vuong Doan', '4,5',
  "@Dieu shrugs, smiling. @Doan, in the centre in her red velvet áo dài, does not even turn her head; she says it to the camera.")
chain()
k('MS Khiem; at the right end of the row', 'Khiem', '6',
  "@Khiem smiles mildly, steps out of the row toward frame-right and picks up the photographer's round reflector, holding it up to light the family.", dur=6)
k('MW Doan+Bach+Thuc; the row without Khiêm', 'Doan Bach Thuc', '7,8,9',
  "@Bach, beside his grandmother, glances once toward his father (off-screen, frame-right), then looks straight into the lens. On the count everyone smiles except @Thuc.", off=['ThoAnh'], dl={8: 'calling out cheerfully from behind the camera'})
k('2S Vuong+Doan', 'Vuong Doan', '10,11', "@Vuong leans toward his mother, proud, nodding at the covered panel beside the altar. @Doan pats his arm.")
k('INS; on Khiêm\'s hand holding the reflector', 'Khiem', '12', "@Khiem's rough hand grips the rim of the reflector; fine wood dust is still caught under his nails. Hand only.", dur=5)
chain()
k('2S Bach+Khiem; by the side door of the hall', 'Bach Khiem', '13',
  "The photo is over. @Bach takes his father by the elbow and steers him to the side door, glancing back at the guests' empty chairs.",
  say=[('Bach', 'Bố ơi, trưa nay nhà Châu đến. Con xin bố một việc.', 'hurried, lowering his voice')])

# ───────── PHẦN 2 · Xin bố một việc ─────────
part(2)
scene('BACK', LT['yard_am'], side=dict(Khiem='L', Bach='R', Thuc='R'),
      pos='@Khiem stands at the chopping block by the woodpile on frame-left; @Bach stands facing him on frame-right')
chain()
k('INS; on the chopping block', 'Khiem', '0', "A log of jackfruit wood is set down on the chopping block; two rough hands dust off the sawdust. Hands only.", dur=5)
k('2S Khiem+Bach', 'Khiem Bach', '1,2', "@Bach talks fast, not quite meeting his father's eyes. @Khiem nods, patient.")
k('2S Khiem+Bach', 'Khiem Bach', '3,4', "@Bach asks the hard part with a forced smile. @Khiem says nothing for a moment.")
k('MCU Bach', 'Bach', '5', "@Bach lowers his voice, ashamed of what he is saying.")
chain()
k('MCU Khiem', 'Khiem', '6', "@Khiem answers gently, almost smiling, as if it were nothing.")
k('2S Khiem+Bach', 'Khiem Bach', '7,8', "@Bach apologises, eyes down. @Khiem pats his son's shoulder once.")
k('MW Khiem+Thuc; the corner of the house', 'Khiem Thuc', '9,10',
  "Their son has just gone into the house. @Thuc stands at the corner of the wall on frame-right; she has heard everything. She speaks to her husband, hurt.")
k('2S Khiem+Thuc', 'Khiem Thuc', '11', "@Khiem stacks a log on the woodpile and answers without looking up.")
chain()
k('2S Khiem+Thuc; by the woodpile', 'Khiem Thuc', '12', "@Thuc steps closer to her husband and says it, her voice shaking.")
k('MCU Khiem; Thục soft in the foreground', 'Khiem Thuc', '13',
  "@Khiem looks toward the house, where the main hall is, and answers quietly. @Thuc freezes and asks.",
  say=[('Khiem', 'Anh hứa với bố em rồi.', 'quiet, final'), ('Thuc', 'Bố em bắt anh hứa gì?', 'stunned')])

# ───────── PHẦN 3 · Năm 1996 ─────────
part(3)
scene('SHOP96', LT['y1996'], tl='iso', cast=C96, side=dict(Khiem='L', Thuc='R'),
      pos='@Khiem sits at the small workbench on frame-left; the bamboo doorway is on frame-right', title='Năm 1996')
chain()
k('INS; on the chisel and the wood', 'Khiem', '0', "A chisel glides across pale wood; layer by layer the feathers of a bird's wing appear. Hands only.", dur=5)
k('MW Khiem+Thuc; the small workshop', 'Khiem Thuc', '1,2', "@Thuc runs in through the bamboo doorway, out of breath. @Khiem looks up from the bench.")
k('2S Khiem+Thuc', 'Khiem Thuc', '3', "@Khiem answers with a wry, hurt smile.")
k('2S Khiem+Thuc', 'Khiem Thuc', '4', "@Thuc shakes her head, urgent.")
chain()
k('2S Khiem+Thuc; at the workbench', 'Khiem Thuc', '5,6', "@Khiem looks away, proud. @Thuc steps closer and defends her father.")
k('MCU Thuc', 'Thuc', '7', "@Thuc, honest and worried, repeats what her father said.")
k('MS Khiem; at the bench', 'Khiem', '8,9', "@Khiem lays the chisel down and looks at the unfinished bird, then up at her.")
k('MCU Thuc', 'Thuc', '10', "@Thuc smiles through her worry and says it simply.")
chain()
k('MS Khiem; at the bench', 'Khiem', '11,12', "@Khiem unties his cloth apron and brushes the wood dust off his hands, then answers.")
scene('ROOM96', LT['n1996'], tl='iso', cast=dict(C96, Khiem='K28S'), side=dict(Chinh='L', Khiem='R'),
      pos='@Chinh lies propped against pillows on the bed on frame-left; @Khiem stands by the bed on frame-right')
chain()
k('2S Chinh+Khiem; across the bed', 'Chinh Khiem', '13', "The thin old man studies the young carver for a long moment, then speaks.",
  say=[('Chinh', 'Ta cho anh lấy cái Thục. Với một điều kiện.', 'weak but firm')], pz=[1.5])

# ───────── PHẦN 4 · Điều kiện ─────────
part(4)
scene('ROOM96', LT['n1996'], tl='iso', cast=dict(C96, Khiem='K28S'), side=dict(Chinh='L', Khiem='R', Thuc='R'),
      pos='@Chinh lies propped against pillows on the bed on frame-left; @Khiem sits on a stool beside the bed on frame-right')
chain()
k('INS; by the oil lamp', 'Chinh Khiem', '0', "The oil lamp flickers. The old man's thin hand closes around the young man's wrist. Hands only.", dur=5)
k('MCU Chinh/p; propped against pillows', 'Chinh', '1', "@Chinh speaks slowly, each sentence costing him breath.")
k('2S Chinh+Khiem', 'Chinh Khiem', '2,3', "@Khiem nods. @Chinh goes on, his eyes on the young man's face.")
k('2S Chinh+Khiem', 'Chinh Khiem', '4,5', "@Khiem asks the only question that matters to him. @Chinh answers without looking away.")
chain()
k('MCU Khiem', 'Khiem', '6,7', "@Khiem is silent for a long time. Then he makes his one request, quietly.", pz=[2.5])
k('MCU Chinh', 'Chinh', '8', "@Chinh frowns, puzzled.")
k('MCU Khiem', 'Khiem', '9', "@Khiem explains with a small smile.")
k('MW Chinh+Thuc+Khiem; the bed and the door', 'Chinh Thuc Khiem', '10,11', "@Chinh nods, turns his head to the door and calls; @Thuc has come in and stands by the bed. @Chinh tells her.")
chain()
k('2S Chinh+Thuc', 'Chinh Thuc', '12,13', "@Thuc asks, confused. @Chinh answers, looking at the young man (off-screen, frame-right).")
k('MCU Khiem', 'Khiem', '14', "@Khiem lifts his head and gives his word.")
scene('HALL', LT['am10'], side=dict(Khiem='L'), pos='@Khiem stands alone beside the tall covered panel to the left of the altar')
chain()
k('MS Khiem; beside the tall panel covered with a red cloth', 'Khiem', '15',
  "Present day. @Khiem, fifty-eight, rests a fingertip on one corner of the red cloth covering the big panel. A car engine is heard outside; he turns his head toward the door.",
  say=[('Dieu', 'Khách đến rồi! Ông rể ra mở cổng!', 'calling from the yard, bossy')], off=['Dieu'], pz=[3.0])

# ───────── PHẦN 5 · Khách quý ─────────
part(5)
scene('GATE', LT['am10'], side=dict(Tuong='L', Chau='L', Khiem='R', Bach='R', Vuong='R'),
      pos='@Khiem holds the open gate from inside the yard on frame-right; the lane with a black car is on frame-left')
chain()
k('MW Khiem; inside the gate, the lane beyond', 'Khiem', '0', "The gate stands open; a black car is parked in the lane. @Khiem holds the gate bolt and waits.", dur=5)
k('MW Tuong+Chau+Bach; at the open gate', 'Tuong Chau Bach', '1,2', "@Tuong and @Chau walk in through the gate. @Bach hurries to greet them, all smiles, and introduces his uncle (off-screen, frame-right).")
k('2S Vuong+Tuong; in the front yard', 'Vuong Tuong', '3', "@Vuong strides up in his grey suit and shakes @Tuong's hand warmly.")
k('2S Tuong+Khiem; by the gate', 'Tuong Khiem', '4', "@Tuong passes the man at the gate and nods politely. @Khiem bows his head in return.", dur=5)
scene('HALL', LT['am10'], side=dict(Tuong='C', Vuong='L', Dieu='L', Khiem='R'),
      pos='@Tuong stands in front of the altar on frame-centre; @Vuong and @Dieu stand on frame-left; the kitchen doorway is on frame-right')
chain()
k('MS Tuong; in front of the altar', 'Tuong', '5,6', "@Tuong puts on his gold-rimmed glasses and leans close to the old carved panel hanging over the altar, then asks.")
k('2S Tuong+Vuong', 'Tuong Vuong', '7,8', "@Vuong answers proudly. @Tuong, still bent over the carving, whispers two words.")
k('2S Tuong+Vuong', 'Tuong Vuong', '9,10', "@Vuong leans in, not understanding. @Tuong straightens up, excited, and explains.")
k('3S Dieu+Vuong+Tuong', 'Dieu Vuong Tuong', '11,12', "@Dieu points at her husband with pride. @Tuong bows slightly to @Vuong, delighted.")
chain()
k('MS Khiem; in the kitchen doorway with a tea tray', 'Khiem', '13', "@Khiem stands in the kitchen doorway holding a tray of tea cups; his hands stop for a moment.", dur=5)
k('2S Tuong+Vuong', 'Tuong Vuong', '14', "@Tuong smiles at @Vuong and makes his friendly request.",
  say=[('Tuong', 'Lát ăn xong, xin nghệ nhân chỉ cho tôi con cò trong bức Bách Hạc.', 'friendly, eager')])
k('2S Tuong+Vuong', 'Tuong Vuong', '14', "@Tuong adds one more sentence. @Vuong laughs too loudly; sweat beads on his forehead.",
  say=[('Tuong', 'Người khắc thì nhắm mắt cũng biết nó nằm đâu.', 'light, smiling')], pz=[])

# ───────── PHẦN 6 · Mâm dưới ─────────
part(6)
scene('MEAL', LT['noon'], side=MEAL,
      pos='lunch: @Doan sits at the head of the upper tray in the middle of the hall with @Vuong, @Dieu, @Tuong, @Chau and @Bach around it; the small lower tray is on a mat on the floor by the kitchen doorway on frame-right, where @Khiem sits')
chain()
k('INS; on the small lower tray by the kitchen doorway', 'Khiem', '0', "A rice bowl is set down with a clack on the small lower tray on the floor beside the kitchen doorway.", dur=5)
k('W; from the front door, the whole hall', 'Doan Vuong Dieu Tuong Chau Bach Khiem', '1',
  "The full upper tray in the middle of the hall with the family and guests around it; far to the right by the kitchen doorway, @Khiem eats alone at the lower tray.", refs=['Doan', 'Tuong', 'Khiem'], dur=5)
k('2S Dieu+Thuc; at the upper tray', 'Dieu Thuc', '2,3,4',
  "@Thuc stands by the upper tray with her rice bowl. @Dieu points to an empty place; @Thuc answers and walks off toward frame-right with her bowl.", pz=[1.0])
chain()
k('MS Doan; at the head of the upper tray, the altar behind her', 'Doan', '5', "@Doan says it into her bowl, not looking at her daughter.")
k('2S Tuong+Bach', 'Tuong Bach', '6,7,8', "@Tuong looks toward the lower tray (off-screen, frame-right) and asks. The table goes quiet. @Bach looks down at his bowl; @Tuong turns to him and asks again.")
k('MCU Bach/p', 'Bach', '9', "@Bach hesitates, then lies, his eyes on the table.", dl={9: 'hesitant, a lie'})
k('2S Khiem+Thuc; at the lower tray on the floor', 'Khiem Thuc', '10', "@Khiem and @Thuc sit side by side on the mat. @Thuc's chopsticks stop halfway; @Khiem keeps eating, steady, without looking up.", dur=5)
chain()
k('MCU Tuong', 'Tuong', '11,12', "@Tuong says only two words. His eyes go to the man at the lower tray (off-screen, frame-right).")
k('INS; on Khiêm\'s hand holding chopsticks', 'Khiem', '12', "@Khiem's hand holds chopsticks; a thick callus sits on the side of his thumb. Hand only.", dur=5)
k('MCU Chau', 'Chau', '13', "@Chau glances at the young man beside her, then toward the lower tray, saddened, and whispers his name.")
k('2S Khiem+Thuc; at the lower tray', 'Khiem Thuc', '14', "@Thuc puts her bowl down and starts to rise. @Khiem lays his hand gently on her wrist and stops her.",
  say=[('Khiem', 'Hôm nay mừng thọ mẹ.', 'gentle, almost a whisper')])

# ───────── PHẦN 7 · Bát cơm đầu tiên ─────────
part(7)
C97 = dict(Khiem='K28C', Thuc='T25C', Doan='D50', Vuong='V30')
scene('WED96', LT['w1996'], tl='iso', cast=C97, side=dict(Doan='L', Vuong='L', Khiem='R', Thuc='R'),
      pos='at the wedding feast: @Doan and @Vuong stand at the main tables on frame-left; the young couple stand by the small lower tray on a mat by the kitchen doorway on frame-right', title='Năm 1996')
chain()
k('INS; on a small tray on a straw mat by the kitchen doorway', 'Doan', '0', "A middle-aged woman's hand sets a rice bowl down with a clack on a small tray on a straw mat. Hand only.", dur=5)
k('MW Doan+Khiem+Thuc; the wedding yard', 'Doan Khiem Thuc', '1,2', "@Doan points the young groom down to the lower tray on the mat.")
k('2S Doan+Thuc', 'Doan Thuc', '3,4', "@Thuc, in her red wedding áo dài, protests. @Doan cuts her off.")
k('MS Vuong', 'Vuong', '5', "@Vuong grins and waves the groom toward the kitchen side.")
chain()
k('2S Khiem+Doan', 'Khiem Doan', '6,7', "@Khiem bows his head and answers sweetly. @Doan sniffs.")
k('2S Khiem+Thuc; seated side by side on the mat at the lower tray', 'Khiem Thuc', '8,9', "The couple already sit side by side on the straw mat. @Thuc says it softly to her new husband.")
k('2S Khiem+Thuc', 'Khiem Thuc', '10,11', "@Khiem looks at her, moved, and asks. @Thuc answers without a pause.")
k('MS Doan', 'Doan', '12', "@Doan looks down at them and remarks to the guests, half proud, half annoyed.")
scene('MEAL', LT['noon'], side=MEAL, pos='back at the birthday lunch: @Khiem and @Thuc sit at the lower tray by the kitchen doorway on frame-right; the upper tray is in the middle of the hall')
chain()
k('2S Khiem+Thuc; at the lower tray', 'Khiem Thuc', '13', "Present day. @Thuc, fifty-five, still sits beside her husband in the very same corner.", dur=5)
k('MS Vuong; at the upper tray', 'Vuong', '13', "@Vuong stands up from the upper tray, glances toward the lower tray (frame-right), and jerks his head toward the back of the house.", dur=5)
