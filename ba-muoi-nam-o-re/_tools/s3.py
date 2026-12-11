# -*- coding: utf-8 -*-
"""Chia clip phần 15–21."""
from chains import part, scene, chain, k, LT

# ───────── PHẦN 15 · Ông Tường ─────────
part(15)
scene('POND', LT['yard_pm'], side=dict(Bach='L', Chau='L', Tuong='R'),
      pos='@Tuong sits on the low thick trunk of the longan tree at the pond edge on frame-right; @Bach stands in front of him on frame-left, head bowed; @Chau stands a little behind @Bach')
chain()
k('INS; the still pond', '', '0', "A small pebble drops into the still green water; rings spread slowly across the surface.", dur=5)
k('MW Bach+Chau+Tuong', 'Bach Chau Tuong', '1', "@Tuong sits on the low longan trunk at the water's edge. @Bach stands before him, head bowed; @Chau waits a step behind.", dur=5, refs=['Tuong', 'Bach', 'Chau'])
k('2S Bach+Tuong', 'Bach Tuong', '2,3', "@Bach apologises without raising his eyes. @Tuong answers calmly.")
k('MCU Bach', 'Bach', '4,5', "@Bach asks, then admits his fear.")
chain()
k('MCU Tuong', 'Tuong', '6', "@Tuong looks up at him, kind but direct.")
k('MS Tuong; on the longan trunk', 'Tuong', '7', "@Tuong looks out over the water as he remembers.")
k('2S Bach+Tuong', 'Bach Tuong', '8,9', "@Bach asks. @Tuong answers simply, his eyes on the pond.")
chain()
k('INS; two hands', 'Chau Bach', '10', "A young woman's hand slips quietly into a young man's hand and holds it. Hands only.", dur=5)
k('2S Chau+Bach', 'Chau Bach', '11,12', "@Chau, beside @Bach now, asks softly. @Bach answers, remembering.")
k('MCU Chau', 'Chau', '13', "@Chau smiles a little.")
chain()
k('MS Tuong', 'Tuong', '14', "@Tuong stays seated on the longan trunk and speaks to both of them, warm and plain.")
k('3S Bach+Chau+Tuong', 'Bach Chau Tuong', '15', "All three turn their heads toward the house as a voice calls from inside.",
  say=[('Dieu', 'Cả nhà vào ký giấy chia nhà! Ông rể đâu rồi?', 'calling loudly from inside the house, far away')], off=['Dieu'])

# ───────── PHẦN 16 · Biên bản ─────────
part(16)
SIGN = dict(Doan='L', Dieu='L', Vuong='L', Khiem='R', Thuc='R', Bach='R', Tuong='R', Chau='R')
scene('HALL', LT['pm3'], side=SIGN,
      pos='@Doan sits on the daybed on frame-left; a sheet of paper and a pen lie on the daybed; @Dieu and @Vuong stand beside it; @Khiem, @Thuc and @Bach stand facing them on frame-right; @Tuong and @Chau watch from the tea cabinet')
chain()
k('INS; on the polished daybed', 'Dieu', '0', "A sheet of paper is laid on the polished daybed, its writing soft and unreadable; a pen is set on top. A woman's hand with a jade bangle. Hand only.", dur=5)
k('2S Dieu+Khiem', 'Dieu Khiem', '1', "@Dieu taps the paper and says it to @Khiem, brisk.")
k('2S Khiem+Thuc', 'Khiem Thuc', '2,3', "@Thuc grips her husband's arm. @Khiem answers her gently.")
chain()
k('MCU Thuc', 'Thuc', '4', "@Thuc, tears in her eyes, presses him.")
k('MCU Khiem', 'Khiem', '5', "@Khiem looks down at his own hands as he answers.")
k('MS Bach', 'Bach', '6', "@Bach cries out.")
k('MCU Khiem', 'Khiem', '7', "@Khiem answers his son quietly.")
chain()
k('INS; Khiêm\'s hand signing on the daybed', 'Khiem', '8', "@Khiem's hand signs the paper on the daybed, slow and steady; the writing stays soft and unreadable. Hand only.", dur=5)
k('2S Vuong+Dieu', 'Vuong Dieu', '9', "@Vuong looks away. @Dieu lets out a long breath of relief.", dur=5)
k('MS Doan; on the daybed', 'Doan', '10', "@Doan watches her son-in-law's hand put the pen down. Her own hand trembles in her lap.", dur=5)
k('2S Doan+Khiem', 'Doan Khiem', '11,12', "@Doan calls him by name. @Khiem answers at once, respectful.")
chain()
k('2S Doan+Khiem', 'Doan Khiem', '13,14', "@Doan looks at him for a long moment and says it. @Khiem answers simply.")
k('CU Doan', 'Doan', '15', "@Doan closes her eyes. Far away, the sound of heavy rain begins to rise.", dur=5, snd='the faint sound of heavy rain fading in')

# ───────── PHẦN 17 · Năm 2009 ─────────
part(17)
C09 = dict(Doan='D62', Khiem='K40')
scene('HALL', LT['n2009'], tl='iso', cast=C09, side=dict(Doan='L'), pos='@Doan sits alone on the daybed on frame-left under the small altar lamp', title='Năm 2009',
      sound='heavy rain on the roof, a wall clock ticking, no birds')
chain()
k('INS; inside the altar drawer', 'Doan', '0', "An old hand wipes the bottom of the altar drawer and touches a letter folded in four. Hand only.", dur=5)
k('MS Doan; alone under the altar lamp', 'Doan', '1,2', "@Doan, in her sixties, sits alone under the small altar lamp and unfolds the letter; its writing stays soft and unreadable. Her lips move as she reads.")
k('MS Doan', 'Doan', '3,4', "@Doan lets the letter fall into her lap. A long moment. Then she whispers toward the portrait on the altar.", pz=[2.5])
scene('SHOP', 'a rainy night in 2009: the hanging bulb glowing over the workbench inside, darkness and falling rain outside the window, the small flame of the oil lamp in Đoan\'s hand', tl='iso', cast=C09, side=dict(Doan='R', Khiem='L'),
      sound='heavy rain on leaves and the tin roof, a chisel tapping softly inside',
      pos='@Doan stands outside the small window of the workshop in the rain, holding an oil lamp; inside, @Khiem bends over the workbench',
      layout='Seen from outside through the small rain-streaked window: the workbench and Khiêm inside on frame-left, the window frame and Đoan in the dark on frame-right.')
chain()
k('MW Khiem+Doan; through the rain-streaked window from outside, Đoan\'s shoulder and lamp soft in the foreground', 'Doan Khiem', '5',
  "In the rain, @Doan stands at the small workshop window with an oil lamp. Through the glass, @Khiem bends over the workbench in the middle of the night, sawdust floating in the light.", dur=6)
k('CU Doan; outside the window, rain on her shoulders', 'Doan', '6', "@Doan watches through the glass and whispers to herself.")
scene('HALL', LT['n2009'], tl='iso', cast=C09, side=dict(Doan='R'), pos='@Doan stands at the carved tea cabinet on frame-right', sound='heavy rain on the roof, a wall clock ticking, no birds')
chain()
k('MS Doan; at the tall tea cabinet', 'Doan', '7,8', "Back in the hall, @Doan lays the letter into a small wooden box and pushes the box up onto the top of the tea cabinet. She whispers.")
scene('EAT', 'the next morning in 2009: soft grey daylight after rain, slightly faded colours', tl='iso', cast=C09, side=dict(Doan='L', Khiem='R'),
      pos='@Khiem sits on the straw mat at the small lower tray by the kitchen doorway; @Doan stands over the tray')
chain()
k('INS; on the lower tray by the kitchen doorway', 'Doan', '9', "An old hand sets a rice bowl down on the small lower tray harder than usual, with a loud clack. Hand only.", dur=5)
k('2S Doan+Khiem; Khiêm seated on the mat, Đoan standing over him', 'Doan Khiem', '10,11', "@Doan says it coldly, looking down at him. @Khiem bows his head.")
scene('HALL', LT['pm3'], side=dict(Doan='L'), pos='present day: @Doan sits on the daybed on frame-left')
chain()
k('CU Doan; on the daybed', 'Doan', '12', "Present day. @Doan opens her eyes.", say=[('Doan', 'Thằng Khiêm. Lấy cho tao cái hộp gỗ trên nóc tủ.', 'tired, decided')])

# ───────── PHẦN 18 · Lá thư ─────────
part(18)
LET = dict(Doan='L', Thuc='L', Dieu='L', Vuong='L', Khiem='R', Tuong='R', Chau='R', Bach='R')
scene('HALL', LT['pm3'], side=LET,
      pos='@Doan sits on the daybed on frame-left with a dusty wooden box open beside her; @Thuc stands at the daybed holding the letter; @Khiem stands a step behind her on frame-right; @Dieu and @Vuong on frame-left; @Tuong, @Chau and @Bach watch from frame-right')
chain()
k('INS; the wooden box on the daybed', 'Doan', '0', "A dusty wooden box on the daybed; its lid opens to reveal a yellowed letter on thin handmade paper, folded, its writing never readable. Hand only.", dur=5)
k('MS Doan; on the daybed', 'Doan', '1', "@Doan says it without looking up.")
k('MS Thuc; holding the letter', 'Thuc', '2,3', "@Thuc takes the letter. Her hands shake. She unfolds it and reads aloud.")
chain()
k('MCU Thuc', 'Thuc', '4', "@Thuc keeps reading, her voice cracking.")
k('2S Thuc+Khiem; Khiêm a step behind her', 'Thuc Khiem', '5', "@Thuc reads on. Behind her, @Khiem lowers his eyes.", side={'Thuc': 'L', 'Khiem': 'R'})
k('MCU Thuc', 'Thuc', '6', "@Thuc reads the last line.")
k('MW Thuc+Doan+Dieu+Vuong', 'Thuc Doan Dieu Vuong', '7', "@Thuc lifts her head from the letter. The whole hall is silent.", dur=5)
chain()
k('MS Dieu', 'Dieu', '8', "@Dieu snaps, too loudly.")
k('MS Doan', 'Doan', '9', "@Doan answers, quiet and exact.")
k('MCU Thuc', 'Thuc', '10', "@Thuc turns to her mother, stunned.")
k('MS Doan', 'Doan', '11', "@Doan does not answer. She stares at the floor.", dur=5)
chain()
k('2S Thuc+Khiem', 'Thuc Khiem', '12', "@Thuc turns to her husband.",
  say=[('Thuc', 'Ba mươi năm anh giấu cả em?', 'hurt, barely holding together'), ('Khiem', 'Anh hứa với bố em.', 'quiet')], side={'Thuc': 'L', 'Khiem': 'R'})
k('MS Vuong; slumped on a wooden chair', 'Vuong', '12', "Behind them, @Vuong has sunk onto a wooden chair, slumped, staring at nothing.", dur=5)

# ───────── PHẦN 19 · Ở rể trong cái tên ─────────
part(19)
NAME = dict(Vuong='L', Dieu='L', Doan='L', Khiem='R', Thuc='R', Tuong='R', Bach='R', Chau='R')
scene('HALL', LT['pm3'], side=NAME,
      pos='@Vuong sits on a wooden chair beside the daybed on frame-left, @Dieu standing at his shoulder; @Khiem and @Thuc stand on frame-right; @Tuong by the tea cabinet holding a bundle of brown cloth')
chain()
k('INS; Vượng\'s wrist over the daybed', 'Vuong', '0', "A heavy hand unbuckles a big gold watch from its left wrist and lays it on the polished daybed. Hand only.", dur=5,
  st={'Vuong': 'his left wrist is bare; his gold watch lies on the daybed'})
k('MS Vuong; seated on a chair', 'Vuong', '1', "@Vuong, seated, says it out loud at last.")
k('2S Vuong+Dieu', 'Vuong Dieu', '2', "@Dieu grabs his shoulder and hisses at him.", dur=5)
k('MS Vuong', 'Vuong', '3', "@Vuong goes on, his voice cracking.")
chain()
k('MCU Vuong', 'Vuong', '4', "@Vuong says it, ashamed.")
k('MCU Vuong', 'Vuong', '5', "@Vuong shakes his head slowly.")
k('MS Dieu', 'Dieu', '6', "@Dieu, panicking, asks.")
k('2S Vuong+Dieu', 'Vuong Dieu', '7', "@Vuong answers his wife gently.")
chain()
k('2S Vuong+Khiem', 'Vuong Khiem', '8,9', "@Vuong turns toward @Khiem and asks him.")
k('MCU Khiem', 'Khiem', '10', "@Khiem answers without hesitation.")
k('MCU Vuong', 'Vuong', '11', "@Vuong asks, bewildered.")
k('MCU Khiem', 'Khiem', '12', "@Khiem says it kindly.")
chain()
k('2S Vuong+Dieu', 'Vuong Dieu', '13', "@Vuong covers his face with both hands. @Dieu stands frozen beside him.", dur=5)
k('INS; on the daybed', 'Tuong', '14', "A brown cloth bundle is laid on the daybed and unwrapped: a palm-sized carved wooden piece with one small stork. Hands only.", prop='stork', dur=5)
k('2S Tuong+Khiem', 'Tuong Khiem', '14', "@Tuong looks up at @Khiem.", prop='stork',
  say=[('Tuong', 'Anh Khiêm. Bây giờ thì anh chỉ cho tôi được chưa?', 'warm, steady')], side={'Tuong': 'L', 'Khiem': 'R'},
  pos='@Tuong now stands at the daybed on frame-left beside the unwrapped carving; @Khiem stands facing him on frame-right; the family watches behind them')

# ───────── PHẦN 20 · Một con cò giữa trăm con hạc ─────────
part(20)
PAN2 = dict(Khiem='L', Tuong='L', Vuong='R', Dieu='R', Bach='R', Thuc='R')
scene('HALL', LT['pm3'], side=PAN2,
      pos='everyone gathers in front of the big panel on its stand to the left of the altar; @Khiem stands right at the panel on frame-left with @Tuong beside him; @Vuong, @Dieu, @Bach and @Thuc behind them on frame-right')
chain()
k('MS Khiem; at the panel', 'Khiem', '0', "@Khiem closes his eyes and lays his palm flat on the carved panel.", prop='panel', dur=5)
k('INS; Khiêm\'s fingertips on the carving', 'Khiem', '1', "His fingertips glide over the carved wooden clouds and stop at one tiny spot beneath the wing of the last crane. Hand only.", prop='panel', dur=5)
k('2S Khiem+Tuong; at the panel', 'Khiem Tuong', '2,3', "@Khiem opens his eyes and says one word. @Tuong bends close to look.", prop='panel', pz=[2.0])
k('INS; the tiny carved stork beneath the crane\'s wing', '', '3', "A carved stork smaller than a grain of rice, hidden beneath the wing of the last crane, turns its head back toward a tiny nest on a branch.", prop='panel', dur=5)
chain()
k('MCU Tuong', 'Tuong', '4', "@Tuong straightens, his eyes wet.", prop='panel')
k('INS; two storks side by side', 'Tuong', '5', "@Tuong sets his small carved piece against the panel right beside the spot: the two storks are identical. Hands only.", prop='stork', dur=5)
k('2S Dieu+Vuong', 'Dieu Vuong', '6,7', "@Dieu gasps. @Vuong stares at the panel, stunned.")
chain()
k('MS Tuong', 'Tuong', '8', "@Tuong turns to the family and tells it.")
k('MCU Tuong', 'Tuong', '9', "@Tuong smiles faintly.")
k('MCU Khiem', 'Khiem', '10', "@Khiem answers quietly.")
chain()
k('2S Tuong+Khiem', 'Tuong Khiem', '11,12', "@Tuong holds out his hand. @Khiem wipes his palm on the hem of his shirt before shaking it.")
k('2S Bach+Khiem; Bách steps in front of his father', 'Bach Khiem', '13', "@Bach steps in front of his father, his voice catching.", say=[('Bach', 'Bố.', 'choked')], side={'Bach': 'R', 'Khiem': 'L'}, dur=5)

# ───────── PHẦN 21 · Người làm trong xưởng ─────────
part(21)
KN = dict(Khiem='L', Doan='L', Bach='R', Thuc='R', Chau='R', Tuong='R')
scene('HALL', LT['pm3'], side=KN,
      pos='@Bach kneels on the tiled floor in the middle of the hall facing his father; @Khiem stands before him on frame-left; @Doan on the daybed behind on frame-left; @Thuc and @Chau on frame-right; @Tuong by the tea cabinet')
chain()
k('MW Khiem+Bach; Bách already kneeling on the tiled floor before his father', 'Khiem Bach', '0,1', "@Bach kneels before his father in the middle of the hall and apologises.")
k('2S Khiem+Bach', 'Khiem Bach', '2,3', "@Khiem reaches a hand down to him. @Bach shakes his head.")
k('MCU Khiem', 'Khiem', '4', "@Khiem looks down at his son and smiles.")
chain()
k('2S Khiem+Bach; both standing now, holding each other', 'Khiem Bach', '5', "@Bach is on his feet now, crying; @Khiem holds his son in a tight embrace, a hand on the back of his head.", dur=6)
k('MCU Bach; over his father\'s shoulder', 'Bach', '6', "@Bach asks through his tears.")
k('MCU Khiem', 'Khiem', '7', "@Khiem answers softly.")
chain()
k('2S Chau+Thuc', 'Chau Thuc', '8', "@Chau wipes her tears. @Thuc turns her face away.", dur=5)
k('MS Thuc', 'Thuc', '9', "@Thuc steps up to her son and says it.")
k('MS Tuong', 'Tuong', '10', "@Tuong asks the young man, smiling.")
k('MCU Bach', 'Bach', '11', "@Bach answers without hesitation.")
chain()
k('MS Doan; already standing beside the daybed, one hand still on it', 'Doan', '12', "@Doan stands beside the daybed, one hand still pressed on it.",
  say=[('Doan', 'Khoan. Còn tôi chưa xin lỗi.', 'firm, trembling')])
