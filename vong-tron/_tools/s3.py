# -*- coding: utf-8 -*-
"""Chia clip phần 15–21."""
from chains import part, scene, chain, k, LT

GD = 'MCU Diem/p; shot from inside the yard through the gate bars, which stay soft in the foreground'
PN = '2S Ngan+Loc/s; side-on across the glass counter'
TSIDE = dict(BaNoi='C', Thinh='L', Ngan='L', Ha='L', Diem='R', Bao='R', Tu='R')
TPOS = ('all seven are seated at the feast table and nobody changes seat: @BaNoi at the head with her back to the altar; '
        'along the frame-left side from the head down: @Thinh, @Ngan, @Ha; along the frame-right side from the head down: @Diem, @Bao, @Tu')
TD = '2S BaNoi+Diem/s; the head of the table and the first seat on the frame-right side'
X = '; from across the table'
NG = 'MCU Ngan/p' + X
DM = 'MCU Diem/p' + X
BNH = 'MS BaNoi/s; at the head of the table, the altar glowing behind her'

# ───────── PHẦN 15 · Nó tự biết đường về ─────────
part(15)
BN2 = '2S Ngan+BaNoi/s; in front of the altar'
TB = '2S Thinh+Bao/s; just inside the door from the yard, bright daylight behind them'
scene('LIVING', 'late morning: daylight from the yard door on the right, incense haze, the altar candles lit',
      side=dict(Diem='L', Ngan='L', BaNoi='C', Ha='R', Thinh='R', Bao='R'),
      pos='@BaNoi stands in front of the altar in the centre, leaning on her cane; @Ngan stands beside her on the frame-left side; @Diem stands further left by the kitchen doorway holding a loaded round tray; @Thinh and @Bao stand just inside the yard door on the far frame-right')
chain()
k(BN2, 'Ngan BaNoi', '0-1',
  "@BaNoi raps her cane twice on the tiled floor and announces it. Then she turns to her daughter-in-law beside her and asks, holding out her hand.",
  say=[('BaNoi', 'Đến giờ rồi.', 'brisk, commanding', 1)], pz=[1.0], side=dict(BaNoi='R'))
k(TB, 'Thinh Bao', '2-3',
  "@Thinh and @Bao have just stepped in from the bright yard and stop dead, side by side. @Thinh wets his lips and invents it as he goes, both hands kneading the air.", side=dict(Thinh='L'))
k('MS BaNoi/s; in front of the altar', 'BaNoi', '4',
  "@BaNoi frowns toward the door (frame-right) and plants her cane.")
k(TB, 'Thinh Bao', '5-6',
  "@Thinh forces a wide smile. @Bao, beside him, nods far too eagerly and backs him up.", side=dict(Thinh='L'))
chain()
k('MCU Ngan/p; in front of the altar', 'Ngan', '7-8',
  "@Ngan watches the two men by the door (off-screen, frame-right) prop up each other's lie; the corner of her mouth lifts. She says it very quietly.", pz=[2.0])
k('INS/s; on her left forearm, the altar candles soft behind', 'Ngan', '9',
  "@Ngan's right hand unbuttons her left cuff and pushes the brown silk sleeve up her forearm: a plain gold bangle with one small dent gleams on her left wrist in the candlelight. Forearms and hands only; no face.",
  dur=6, prop=True, st=dict(Ngan='a plain cotton apron; her left sleeve pushed up, a plain gold bangle with one small dent on her left wrist'))
k(TB, 'Thinh Bao', '10',
  "@Thinh's mouth falls open. @Bao drops his head and stares at his shoes.", dur=5, side=dict(Thinh='L'))
k('MS Diem/s; by the kitchen doorway, the carved daybed beside her', 'Diem', '10',
  "The loaded tray tilts in @Diem's hands; she hurriedly sets it down on the carved daybed beside her before it can fall, her eyes fixed on something off-screen to frame-right.", dur=5)
chain()
k(BN2, 'Ngan BaNoi', '11-12',
  "@BaNoi takes @Ngan's left wrist and holds the bangle close to her eyes, delighted; she throws her praise toward the door. @Ngan lets her look, serene, and answers.", side=dict(BaNoi='R'))
k('MCU Ngan/p; in front of the altar', 'Ngan', '13',
  "@Ngan turns her head and looks straight at her husband (off-screen, frame-right), still faintly smiling.",
  say=[('Ngan', 'Còn đường nó đi thì lát nữa cả nhà ngồi xuống, em kể.', 'quiet, even, a promise')], pz=[1.0])

# ───────── PHẦN 16 · Túi quần (hồi tưởng) ─────────
part(16)
WS = 'MS Ngan/s; at the outdoor washing corner, the tap and basins beside her'
scene('BACK', 'a bright ordinary morning the day before', tl='iso', side={},
      pos='@Ngan sits on a low stool at the outdoor washing corner, already seated, a basin of laundry in front of her', title='Hôm qua')
chain()
k(WS, 'Ngan', '0',
  "@Ngan's wet hands turn the pocket of a pair of jeans inside out over the basin; a slip of paper folded in four drops out onto the wet concrete.", dur=6)
k(WS, 'Ngan', '1-2',
  "She picks the slip up, shakes the water off and unfolds it; the writing is never readable. She breathes out slowly, not angry, only tired, and glances up toward the second-floor window before she speaks.", pz=[3.0])
scene('ROOM', 'daylight glowing through closed curtains', tl='iso', side={}, pos='@Bao lies asleep on the unmade bed')
chain()
k('MS Bao/s; from the foot of the bed', 'Bao', '1',
  "@Bao is fast asleep face-down on the unmade bed, fully dressed, one sneaker still on, one arm hanging to the floor. Only his back rises and falls.", dur=5)
scene('SAFE', 'daytime: grey daylight from the shop, the desk lamp off', tl='iso', side={}, pos='@Ngan is alone, crouching at the open safe on frame-left')
chain()
k('MS Ngan/s; side-on at the open safe', 'Ngan', '3',
  "@Ngan, already crouching at the open safe, takes out a white envelope. Her fingers pass a small red velvet box that sits shut on the shelf, rest on its lid for one second, and move on; she does not open it. She pushes the heavy door closed.", dur=8)
scene('GATE', 'a bright ordinary morning the day before', tl='iso', side=dict(Ngan='L', Ha='R'),
      pos='@Ngan, an open-face helmet already on her head, wheels a scooter across the yard toward the gate on frame-left; @Ha stands by the cement stacks on frame-right with a clipboard')
chain()
k('MW Ngan+Ha/s; across the yard', 'Ngan Ha', '4-6',
  "@Ngan wheels the scooter toward the gate. @Ha, counting cement bags with a clipboard, looks up and asks. @Ngan stops and answers without fuss.", pz=[2.0])
k('MW Ngan+Ha/s; across the yard', 'Ngan Ha', '7-8',
  "@Ha rolls her eyes and scolds, pointing her pen at the house. @Ngan answers simply and wheels the scooter on.")
scene('PAWN', LT['pawn'], tl='iso', side=dict(Ngan='L', Loc='R'),
      pos='@Ngan stands in front of the glass counter on frame-left, her helmet hanging from her forearm; @Loc sits behind it on frame-right')
chain()
k(PN, 'Ngan Loc', '9-10',
  "@Ngan lays the folded slip and the white envelope side by side on the glass counter and speaks, polite and businesslike.", pz=[2.0])
k(PN, 'Ngan Loc', '11-12',
  "@Loc unfolds the slip, looks at it, then at her over his glasses, and asks. @Ngan answers evenly, a mother tidying up after her son.")
k('MCU Ngan/s; the edge of the glass counter in the foreground', 'Ngan', '13',
  "The old man's hand comes in from frame-right and sets a plain gold bangle on the glass in front of her. @Ngan looks down at it and goes completely still; even her breathing seems to stop.", dur=6, prop=True)

# ───────── PHẦN 17 · Vết móp (hồi tưởng) ─────────
part(17)
scene('PAWN', LT['pawn'], tl='iso', side=dict(Ngan='L', Loc='R'),
      pos='@Ngan stands in front of the glass counter on frame-left, her helmet hanging from her forearm; @Loc sits behind it on frame-right')
chain()
k('INS/s; on the glass counter top', 'Ngan', '0',
  "@Ngan's fingertip moves slowly back and forth over one small dent in the side of a plain gold bangle lying on the glass. Hand only; no face.", dur=5, prop=True)
chain()
k(PN, 'Ngan Loc', '1-2',
  "@Ngan picks the bangle up and asks without looking away from it. @Loc nods, then studies her face and asks in return.")
k('MCU Ngan/p; at the counter', 'Ngan', '3',
  "@Ngan holds the bangle in both hands, her thumb on the dent, and tells it with a faint far-away smile that hurts to look at.", prop=True)
k(PN, 'Ngan Loc', '4-5',
  "@Loc says nothing more. He opens the envelope, counts out half of the notes and pushes them back across the glass toward her. @Ngan pushes them all back to his side with the flat of her hand and speaks.", pz=[3.5])
scene('SAFE', 'daytime: grey daylight from the shop, the desk lamp off', tl='iso', side=dict(Ngan='L', Thinh='R'),
      pos='@Ngan sits on the chair beside the open safe on frame-left, already seated; the doorway is on frame-right')
chain()
k('MS Ngan/s; seated beside the open safe', 'Ngan', '6',
  "@Ngan, already seated, holds the small red velvet box on her knees and lifts the lid: it is empty. She looks into it without blinking.", dur=6)
k('MW Ngan+Thinh/s; from behind the desk, the doorway on frame-right', 'Ngan Thinh', '6-9',
  "@Thinh walks past the open doorway on frame-right, looking at his phone (screen turned away). @Ngan closes the box and asks without turning her head. He pauses, answers lightly and walks on out of sight. She answers the empty doorway.", pz=[1.0])
scene('SAFE', 'late night: the desk lamp is the only light', tl='iso', side={}, pos='@Ngan sits alone at the desk, already seated')
chain()
k('MS Ngan/s; at the desk in the pool of lamplight', 'Ngan', '10-11',
  "The ledger lies open in front of @Ngan (the page never readable) with the plain gold bangle resting on it. She looks at the bangle and speaks softly to herself, working it out like a sum.", prop=True)
k('MCU Ngan/s; in profile at the safe, her face lit by the keypad glow', 'Ngan', '12',
  "@Ngan, already crouching at the safe, presses the keys of the keypad one by one, slowly and deliberately; each key gives a soft beep in the silent house; the lock whirs. Then she slips the gold bangle onto her own left wrist and covers it with her other hand.",
  dur=8, snd='slow soft keypad beeps, a lock whirring')
scene('GATE', LT['am8'], tl='iso', cast=dict(Diem='D1', Thinh='T1', Ngan='N1'),
      st0=dict(Diem='no sunglasses: they are folded in her hand; a small cream leather bag on her right shoulder', Thinh='a heavy gold watch on his left wrist',
               Ngan='a plain cotton apron; both long sleeves buttoned down over her wrists, no jewellery visible'),
      side=dict(Diem='L', Thinh='R', Ngan='R'),
      pos='this morning again, as @Ngan saw it: @Diem outside the gate on frame-left; @Thinh on the porch steps on frame-right with @Ngan one step behind his shoulder')
chain()
k(GD, 'Diem', '13',
  "@Diem, at the gate, the sunglasses folded in her hand, looks toward the porch (frame-right) and says it evenly.",
  say=[('Diem', 'Tôi tìm anh Bảo.', 'even, cool')], pz=[1.0])
k('2S Thinh+Ngan/s; from the yard, the porch and the open front door behind them', 'Thinh Ngan', '13',
  "@Thinh, in front, stares toward the gate, his face drained white, sweat at his temple. Just behind his shoulder @Ngan looks from the gate to the side of his face, and understands; her eyes close for one second.", dur=6)

# ───────── PHẦN 18 · Thắp hương ─────────
part(18)
ALB = 'MCU BaNoi/s; from beside the altar, through thin incense smoke, the shoulders of the others soft at the frame edges'
BACKROW = '3S Ha+Bao+Diem/s; the back row seen from beside the altar, past the soft shoulders of the front row'
scene('LIVING', LT['noon'], side=dict(Thinh='L', BaNoi='C', Ngan='R', Ha='L', Bao='C', Diem='R'),
      layout='In this scene the camera stands beside the altar and looks back at the family, who all face the altar. Front row from frame-left to frame-right: Thịnh, Bà nội, Ngân. Back row from frame-left to frame-right: Hà, Bảo, Diễm. The door to the yard is far in the background.',
      pos='the whole family stands facing the altar: @BaNoi in the centre of the front row with @Thinh on her frame-left and @Ngan on her frame-right; behind them, in a row, @Ha, @Bao and @Diem; @Tu hovers in the yard doorway far behind')
chain()
k('INS/s; in front of the brass incense burner', 'BaNoi', '0',
  "A match flares. An old wrinkled hand holds the flame to the tips of a bundle of incense sticks until they glow red, then shakes the match out; smoke curls up past the brass burner. Hands only; no face.", dur=5, snd='a match striking')
chain()
k(ALB, 'BaNoi', '1,2[0:2]',
  "@BaNoi holds the smoking incense in both hands at her forehead, eyes half closed, and prays aloud to her late husband, slow and warm.", pz=[1.0])
k(ALB, 'BaNoi', '2[2:]',
  "She goes on praying, naming each of them with pride; on the last sentence a happy little smile crosses her face.")
k(BACKROW, 'Ha Bao Diem', '3',
  "@Bao squeezes his eyes shut. @Diem bows her head so low that her hair hides her face. @Ha, hands pressed together, glances sideways at both of them.", dur=5)
k(ALB, 'BaNoi', '4',
  "@BaNoi lifts the incense a little higher and asks her blessing, serene and certain.")
chain()
k('MCU Thinh/s; from beside the altar', 'Thinh', '5',
  "@Thinh holds three smoking incense sticks upright between his pressed palms, head bowed. A length of hot ash drops onto the back of his hand; he flinches hard and swallows a cry.", dur=5)
k('2S BaNoi+Diem/s; in front of the altar', 'BaNoi Diem', '6-7',
  "@BaNoi has turned away from the altar to @Diem behind her. She takes @Diem's left wrist in one hand and pats it fondly with the other while she speaks, beaming up at her.", side=dict(BaNoi='L', Diem='R'))
k(BACKROW, 'Ha Bao Diem', '8-9',
  "@Diem draws her hand back as if scalded and covers her bare left wrist with her other hand, forcing a smile. @Bao stares at the floor. @Ha, looking straight ahead at the altar, mutters it out of the corner of her mouth.", pz=[2.0])
chain()
k('MCU Ngan/p; in front of the altar', 'Ngan', '10',
  "@Ngan turns from the altar to the room and opens one hand toward the feast table, the perfect hostess.",
  say=[('Ngan', 'Mời cả nhà ngồi vào mâm.', 'warm, the perfect hostess')], pz=[1.0])
k('2S Ngan+Tu/s; at the corner of the feast table nearest the yard door', 'Ngan Tu', '10',
  "@Ngan sets down one more bowl and a pair of chopsticks at the corner place of the feast table. @Tu, hovering by the door, points at himself, surprised and pleased. She nods and says it, pleasant as ever.",
  say=[('Ngan', 'Cả cháu nữa. Cháu cũng có phần trong chuyện này.', 'pleasant, with a second meaning')], pz=[2.0], side=dict(Ngan='L', Tu='R'))

# ───────── PHẦN 19 · Mâm cơm ─────────
part(19)
scene('TABLE', LT['noon'], side=TSIDE, pos=TPOS)
chain()
k('W/s; high angle looking straight down the length of the table from above the head of it', '', '0',
  "Seven bowls of rice, seven pairs of chopsticks lying untouched. Seven pairs of hands rest motionless at the edge of the table; nobody reaches first. Only hands, sleeves, bowls and food are seen; no faces.", dur=5)
chain()
k('MS Tu/s; at the corner of the table nearest the camera on the frame-right side', 'Tu', '1',
  "@Tu shakes the oversized gold watch down his thin wrist and admires it, pleased with himself, then picks up his chopsticks.", dur=5)
k('2S Thinh+Ngan/s' + X, 'Thinh Ngan', '1',
  "@Ngan looks across the table toward the watch (off-screen, frame-right), then down at her husband's bare left wrist on the tablecloth beside her. @Thinh slides his hand under the table. She says nothing and picks up her chopsticks.", dur=5)
k(TD, 'BaNoi Diem', '2-3',
  "@BaNoi waves her chopsticks at everyone to start, then turns kindly to the young woman at her left hand. @Diem answers with a careful smile.")
k('2S Bao+Tu/s' + X, 'Bao Tu', '4-5',
  "@Tu, with his mouth half full, answers for her, waving his chopsticks cheerfully toward the head of the table. Beside him @Bao goes rigid and nudges @Tu's foot hard under the table; both their bodies jolt.", pz=[1.2])
chain()
k('MCU Ha/p' + X, 'Ha', '5-6',
  "@Ha lays her chopsticks down across her bowl, very precisely, and asks toward the far corner of the table (frame-right).")
k('2S Bao+Tu/s' + X, 'Bao Tu', '7',
  "@Tu counts it off on his chopsticks, unaware of any danger. @Bao stares into his bowl.")
k('3S BaNoi+Diem+Bao/s; the head of the table and the frame-right side', 'BaNoi Bao Diem', '8-9',
  "@BaNoi clicks her tongue and scolds her grandson across @Diem, more amused than cross. @Bao squirms and mumbles his answer. Between them @Diem keeps her eyes on her bowl.")
k('MCU Ha/p' + X, 'Ha', '10',
  "@Ha leans forward on her elbows and puts the question straight across the table to the visitor (off-screen, frame-right).")
chain()
k(DM, 'Diem', '11',
  "@Diem looks down into her rice bowl. Then, as if pulled by a string, her eyes lift across the table toward frame-left and stay there a moment too long.", dur=5)
k('MCU Thinh/p' + X, 'Thinh', '11',
  "@Thinh lifts a slice of pork roll with his chopsticks; his hand shakes; the slice slips and drops back onto the serving plate. He does not look up.", dur=5)
k(TD, 'BaNoi Diem', '12-13',
  "@BaNoi follows the young woman's look and asks, puzzled. Nobody answers. @Diem drops her eyes; the whole table has gone silent.", pz=[2.0])
k('MW Ngan+Diem/s; across the middle of the table', 'Ngan Diem', '13',
  "@Ngan ladles soup from the tureen into a small bowl, half rises, reaches across the table and sets it down in front of @Diem. Then she says it, gentle and exact.",
  say=[('Ngan', 'Cháu ăn đi đã. Canh này cô nấu từ năm giờ sáng.', 'gentle and exact')], pz=[3.0])

# ───────── PHẦN 20 · Bố cháu ─────────
part(20)
scene('TABLE', LT['noon'], side=TSIDE, pos=TPOS)
chain()
k(TD, 'BaNoi Diem', '0-3',
  "@Diem lifts a spoonful of soup toward her lips; it stops in mid-air when @BaNoi asks. She answers politely; @BaNoi asks again, simply curious.", pz=[0.3])
k(DM, 'Diem', '4-5',
  "@Diem lowers the spoon back into the bowl. For the first time today she speaks with no charm and no calculation, her eyes on the tablecloth.", dl={5: 'plain, unguarded, eyes down'})
k(NG, 'Ngan', '6',
  "@Ngan's chopsticks stop above the dish. She looks at the young woman across the table (off-screen, frame-right) for a long moment; something shifts behind her calm.", dur=5)
k(DM, 'Diem', '7',
  "@Diem goes on, quieter, seeing it again as she tells it.", dl={7: 'quiet, far away'})
chain()
k(TD, 'BaNoi Diem', '8-9',
  "@BaNoi lays her hand on the young woman's arm, full of pity, and asks. @Diem answers in two short sentences.", dl={9: 'very simply'})
k(NG, 'Ngan', '10',
  "@Ngan meets the young woman's eyes across the table and holds them; she does not look away.", dur=5)
k(DM, 'Diem', '10-11',
  "@Diem looks straight across the table at @Ngan (off-screen, frame-left) and says it to her alone.", pz=[1.0], dl={11: 'low, raw, to one person only'})
k('MCU Ha/p' + X, 'Ha', '12',
  "@Ha cannot hold it in; she says it across the table, low and cutting.")
chain()
k(DM, 'Diem', '13',
  "@Diem takes it. She lowers her eyes and does not answer back.", dur=5)
k('2S BaNoi+Thinh/s; the head of the table and the first seat on the frame-left side', 'BaNoi Thinh', '14',
  "@BaNoi shakes her head at the wickedness of such men, then turns to her son at her right hand for agreement. @Thinh, caught with his mouth full, nods far too fast.")
k('2S Thinh+Ngan/s' + X, 'Thinh Ngan', '15',
  "@Thinh is half out of his chair as the shot begins, napkin in his hand, and mumbles his excuse toward the head of the table. @Ngan, seated beside him, does not look up from her bowl; she lays one hand flat on the tablecloth and says it. He sinks back onto his chair.",
  say=[('Thinh', 'Con… ra ngoài một lát.', 'mumbling, desperate to escape'), ('Ngan', 'Anh ngồi xuống. Em chưa khóa sổ.', 'quiet, without looking up')], pz=[1.0])

# ───────── PHẦN 21 · Khóa sổ ─────────
part(21)
scene('TABLE', LT['noon'], side=TSIDE, pos=TPOS)
chain()
k('INS/s; on the cleared middle of the tablecloth', 'Ngan', '0',
  "@Ngan's hands set down, one after another, in the cleared middle of the table: a worn hard-cover ledger, a small red velvet box, and a slip of paper folded in four. Hands only; no face.", dur=6)
chain()
k(NG, 'Ngan', '1',
  "@Ngan turns toward the head of the table and asks permission, respectful and immovable.")
k(BNH, 'BaNoi', '2',
  "@BaNoi lowers her chopsticks and frowns, puzzled.")
k(NG, 'Ngan', '3',
  "@Ngan inclines her head toward the altar behind the old woman and answers.")
k(NG, 'Ngan', '4-5',
  "@Ngan picks up the red velvet box and opens it toward the table: empty. She lets them all look, then speaks.", pz=[2.0])
chain()
k('MCU Thinh/p' + X, 'Thinh', '6',
  "@Thinh stares down into his rice bowl, his jaw working, sweat at his temple.", dur=5)
k(NG, 'Ngan', '7',
  "@Ngan goes on in the same even voice, like someone reading out an account, naming nobody.")
k(DM, 'Diem', '8',
  "@Diem closes her eyes.", dur=5)
k(NG, 'Ngan', '9',
  "@Ngan finishes the sentence and lets it lie on the table.")
chain()
k('MW Ngan+Bao/s; across the middle of the table', 'Ngan Bao', '10-11',
  "@Ngan puts one finger on the slip of folded paper and pushes it slowly across the tablecloth until it rests in front of @Bao. Then she says it, almost tenderly.", pz=[2.5])
k('MCU Bao/p' + X, 'Bao', '12',
  "@Bao bends lower and lower over the slip of paper until his forehead almost touches the edge of the table.", dur=5)
k(BNH, 'BaNoi', '13',
  "@BaNoi looks from face to face around the table, lost, and raps her knuckles on the tablecloth.")
k(NG, 'Ngan', '14',
  "@Ngan turns the gold bangle slowly round her left wrist with her right hand, looking toward the head of the table, and explains it to the old woman, patient and unsparing.",
  say=[('Ngan', 'Vòng này, mẹ ạ. Tháng này nó đi một vòng qua tay cả ba người ngồi đây.', 'patient, unsparing, never raising her voice')], pz=[0.3], prop=True)
k(NG, 'Ngan', '14',
  "@Ngan stops turning the bangle and lays her hand flat over it. She finishes, very quietly, looking at nobody.",
  say=[('Ngan', 'Lần nào đổi tay cũng là mồ hôi của con.', 'very quiet, final')], pz=[0.3], prop=True)
