# -*- coding: utf-8 -*-
"""Chia clip phần 22–27."""
from chains import part, scene, chain, k, LT

KP = 'INS/s; on the keypad and handle of the steel safe'
TSIDE = dict(BaNoi='C', Thinh='L', Ngan='L', Ha='L', Diem='R', Bao='R', Tu='R')
TPOS = ('all seven are seated at the feast table and nobody changes seat: @BaNoi at the head with her back to the altar; '
        'along the frame-left side from the head down: @Thinh, @Ngan, @Ha; along the frame-right side from the head down: @Diem, @Bao, @Tu')
X = '; from across the table'
DM = 'MCU Diem/p' + X
TH = 'MCU Thinh/p' + X
BO = 'MCU Bao/p' + X
BNH = 'MS BaNoi/s; at the head of the table, the altar glowing behind her'
BNA = 'MS BaNoi/s; standing in front of the altar'
LSIDE = dict(Thinh='L', BaNoi='C', Ngan='R', Bao='R', Diem='R', Tu='R', Ha='R')

# ───────── PHẦN 22 · Một vòng ─────────
part(22)
scene('TABLE', LT['noon'], side=TSIDE, pos=TPOS)
chain()
k(BNH, 'BaNoi', '0-1',
  "@BaNoi's eyes travel slowly from one bowed head to the next around the table. Then she asks.", pz=[3.0])
k(BO, 'Bao', '2-3',
  "Nobody answers. Then @Bao's head comes up and it bursts out of him, half to his mother, half to the whole table, one hand flung toward the woman beside him.")
k(DM, 'Diem', '4',
  "@Diem answers him without turning her head, cold and exact.")
k(TH, 'Thinh', '5',
  "@Thinh cannot stop himself; he says it across the table at her, outraged.")
chain()
k(DM, 'Diem', '6',
  "@Diem looks at him across the table (off-screen, frame-left) and gives it straight back, almost gently.")
k(TH, 'Thinh', '7',
  "@Thinh swings round toward his son, pointing his chopsticks across the table.")
k(BO, 'Bao', '8',
  "@Bao throws it back at him, voice cracking.")
k('MCU Ha/p' + X, 'Ha', '9-10',
  "@Ha brings her palm down flat on the tablecloth and starts to say it, then bites it off with a glance toward her grandmother at the head of the table.")
chain()
k('2S BaNoi+Thinh/s; the head of the table and the first seat on the frame-left side', 'BaNoi Thinh', '11-12',
  "@BaNoi turns her whole body toward her son and asks, each word slow and terrible. @Thinh opens his mouth; no sound comes out.", pz=[2.5])
k('3S Diem+Bao+Tu/s; the frame-right side of the table seen from across it', 'Diem Tu Bao', '13-14',
  "@Tu leans toward the others and whispers it, honestly puzzled. @Diem lifts her head, looks toward the head of the table, and says it plainly. Between them @Bao shuts his eyes.")
k(BNH, 'BaNoi', '15',
  "@BaNoi brings her pair of chopsticks down flat on the table with a sharp clack; the bowls jump. Then, into the silence, two words.",
  say=[('BaNoi', 'Im hết.', 'low, absolute')], pz=[2.0])

# ───────── PHẦN 23 · Người không lấy của ai ─────────
part(23)
KNEEL = 'MW Thinh+BaNoi/s; side-on in front of the altar'
NGT = 'MCU Ngan/s; seated at the table, the hard-cover ledger in front of her'
scene('LIVING', LT['noon'], side=LSIDE,
      pos='@BaNoi is on her feet at the head of the table in front of the altar, leaning on her cane; the others are still seated at the table')
chain()
k('MS BaNoi/s; low angle from table height, the glowing altar towering behind her', 'BaNoi', '0-1',
  "@BaNoi is already on her feet at the head of the table, both hands on her bamboo cane: tiny and bent, yet every face at the table is turned up to her. She speaks to her son without raising her voice.")
k('2S BaNoi+Thinh/s; at the head of the table', 'BaNoi Thinh', '2-3',
  "@Thinh, still seated, looks up at her, pleading. She cuts him off with one word and points her cane at the floor in front of the altar.", dl={3: 'one word, iron'})
k(KNEEL, 'Thinh BaNoi', '4,5[0:1]',
  "@Thinh is on his knees on the tiled floor in front of the altar (already kneeling as the shot begins), head bowed, hands on his thighs. @BaNoi stands over him on her cane and begins, quietly.",
  pos='@Thinh kneels on the tiled floor in front of the altar on frame-left; @BaNoi stands over him, leaning on her cane; @Ngan and the others are still seated at the table on frame-right')
k('MCU BaNoi/p; in front of the altar', 'BaNoi', '5[1:]',
  "@BaNoi looks down at him (off-screen, below frame-left) and goes on, slow, each sentence landing.")
chain()
k(KNEEL, 'Thinh BaNoi', '6-7',
  "@Thinh, on his knees, says it to the floor. @BaNoi asks back, sharp.")
k(BNA, 'BaNoi', '8-9',
  "@BaNoi lifts her cane and points it sideways toward her daughter-in-law at the table (off-screen, frame-right). Then she turns, slowly, toward her grandson at the table, and speaks.", pz=[2.0])
k('MCU Bao/p; seated at the table', 'Bao', '10',
  "@Bao, seated, cannot lift his eyes from the tablecloth.")
k(BNA, 'BaNoi', '11',
  "@BaNoi looks round the table and says it for everyone to hear.")
chain()
k(NGT, 'Ngan', '12',
  "Every head has turned toward her, but only she is in frame: @Ngan sits very straight, hands folded on the open ledger, eyes lowered.", dur=5)
k(BNA, 'BaNoi', '13',
  "@BaNoi's voice softens for the first time; she speaks to her daughter-in-law as to an equal.")
k(NGT, 'Ngan', '14',
  "@Ngan closes the hard-cover ledger with both hands; the cover falls shut with a soft clap. Her left hand, the gold bangle on its wrist, comes to rest on it.", dur=5, prop=True, snd='a hard book cover clapping shut')

# ───────── PHẦN 24 · Đổi mã ─────────
part(24)
NS = 'MS Ngan/s; standing beside the table'
NT = '2S Ngan+Tu/s; at the corner of the table nearest the yard door'
scene('LIVING', 'about 1 p.m.: bright daylight from the yard door, incense haze, the altar candles burning low', side=LSIDE,
      pos='@Ngan stands beside her chair at the table; @Thinh is still on his knees in front of the altar on frame-left; @BaNoi sits again at the head of the table; @Ha, @Bao, @Diem and @Tu are seated at the table')
chain()
k(NS, 'Ngan', '0-1',
  "@Ngan is on her feet beside her chair. She unties her apron behind her back, lifts it off over her head, folds it once and lays it over the back of the chair. Then she speaks to the whole room.",
  pz=[3.5], st=dict(Ngan='no apron; her left sleeve pushed up, a plain gold bangle with one small dent on her left wrist'))
k('MCU Thinh/p; on his knees in front of the altar', 'Thinh', '2',
  "@Thinh looks up over his shoulder toward her (frame-right), hope flooding his face.", dur=5)
k(NS, 'Ngan', '3',
  "@Ngan goes on, counting three things off on her fingers, level and final.")
k('MW Thinh+Ngan/s; from the altar side', 'Thinh Ngan', '4-5',
  "@Thinh, still on his knees on frame-left, turns round to her, dismayed, and asks. @Ngan, standing on frame-right, tips her head toward the yard door and answers.")
chain()
k('MCU Ha/s; seated at the table', 'Ha', '6',
  "A laugh escapes through @Ha's nose; she claps a hand over her mouth and looks up at the ceiling.", dur=5)
k(NS, 'Ngan', '7',
  "@Ngan lays down the new rule of the house, unhurried, looking from her husband to her son.")
k('MW Ngan+Bao/s; across the table', 'Ngan Bao', '8-9',
  "@Bao, seated, raises a timid hand like a schoolboy and says it. @Ngan, standing across the table from him, answers, and the ghost of a smile passes over her face.", side=dict(Ngan='L', Bao='R'))
chain()
k(NT, 'Ngan Tu', '10-12',
  "@Tu half raises a finger to bring up his own business. @Ngan nods at the gold watch hanging on his wrist and asks; he looks at it and shrinks.", side=dict(Ngan='L', Tu='R'))
k(NT, 'Ngan Tu', '13',
  "@Ngan says it, firm and without unkindness. @Tu nods quickly, both hands round the watch.", side=dict(Ngan='L', Tu='R'))
k('MCU Diem/p; seated at the table', 'Diem', '14',
  "@Diem, seated, feels the whole room turn toward her. She lifts her eyes to @Ngan (off-screen, frame-left) and waits.", dur=5)
k(NS, 'Ngan', '15',
  "@Ngan turns to the young woman last of all (off-screen, frame-right) and says it quietly.",
  say=[('Ngan', 'Còn cháu. Ra cổng với cô.', 'quiet, not unkind')], pz=[1.5])

# ───────── PHẦN 25 · Ngoài cổng ─────────
part(25)
GT2 = '2S Diem+Ngan/s; seen from inside the yard, the open gateway between them'
DG = 'MCU Diem/p; at the open gate'
NGG = 'MCU Ngan/p; at the open gate'
scene('GATE', LT['pm2'], side=dict(Diem='L', Ngan='R', Bao='R'),
      pos='the gate stands open; @Diem stands just outside it on frame-left, her bag on her shoulder; @Ngan stands just inside it on frame-right; they are exactly where they stood this morning')
chain()
k(GT2, 'Diem Ngan', '0-1',
  "The two women stand facing each other across the open gateway in the hard afternoon light. @Diem speaks first, eyes down.", pz=[2.5], sb=dict(Diem='no sunglasses; a small cream leather bag on her right shoulder'))
k(GT2, 'Diem Ngan', '2-3',
  "@Ngan answers with a question, without heat. @Diem defends the one thing she can.")
k(GT2, 'Diem Ngan', '4-5',
  "@Ngan answers that too, quietly. @Diem does not deny it; her eyes go to the ground and stay there.", pz=[2.0])
k(NGG, 'Ngan', '6',
  "@Ngan sets it out for her step by step, then asks the question, really wanting to know.")
chain()
k(DG, 'Diem', '7',
  "@Diem searches for the words, and they come out raw.", dl={7: 'raw, barely above a whisper'})
k(NGG, 'Ngan', '8',
  "@Ngan nods slowly and says it without self-pity.")
k('CU Diem/p; at the open gate', 'Diem', '9-10',
  "@Diem's face crumples and she cries openly, shoulders shaking, not hiding it and not caring how she looks. Through it she manages three words.",
  pz=[3.0], dl={10: 'through tears'}, st=dict(Diem='no sunglasses; eyes red and wet from crying, make-up slightly smudged; a small cream leather bag on her right shoulder'))
k(NGG, 'Ngan', '11',
  "@Ngan shakes her head once and says it firmly and kindly, tipping her head back toward the house on the second sentence.")
chain()
k('MS Diem/s; beside the brick gate pillar', 'Diem', '12-13',
  "@Diem wipes her cheek with the back of her hand, takes a phone in a gold case out of her bag and sets it down on top of the brick gate pillar beside her. She says it without looking at it.", pz=[3.0])
k('MS Bao/s; in the yard, the porch behind him', 'Bao', '14-15',
  "@Bao comes running across the yard from the porch and stops a few steps short of the gate (frame-left), out of breath, and calls to her.", pz=[2.0])
k(DG, 'Diem', '16',
  "@Diem, half turned to go, looks back at him over her shoulder with a small wrecked smile and answers.")
k('MS Ngan/s; at the gate, the brick pillar beside her', 'Ngan', '17',
  "@Diem has gone and is not in frame. On top of the gate pillar the gold-cased phone starts to buzz and creep, face-down. @Ngan looks at it without touching it; then she swings the iron gate shut.",
  dur=8, snd='a phone buzzing on brick, then an iron gate closing')

# ───────── PHẦN 26 · Cái xe ba gác ─────────
part(26)
TR = '2S Thinh+Ngan/s; beside the old cargo tricycle in the far corner of the yard'
PS = '2S Bao+Ngan/s; on the porch steps, the lit doorway behind them'
scene('GATE', LT['dusk'], side=dict(Thinh='L', Ngan='R'),
      pos='@Thinh and @Ngan stand in the far back corner of the yard beside the old cargo tricycle: @Thinh on frame-left, @Ngan on frame-right')
chain()
k(TR, 'Thinh Ngan', '0-1',
  "@Ngan pulls a dusty tarpaulin off the old three-wheeled cargo cycle; dust rises in the lamplight. @Thinh stares at the machine, then asks, moved.", pz=[3.0])
k(TR, 'Thinh Ngan', '2',
  "@Ngan folds the tarpaulin over her arm and answers, looking at the tricycle, not at him.")
k(TR, 'Thinh Ngan', '3-4',
  "@Thinh takes half a step toward her and begins to plead. She stops him with a look and sets him right, calm and exact.")
scene('GATE', LT['dusk'], side=dict(Bao='L', Ngan='R'),
      pos='@Ngan sits on the top porch step on frame-right and @Bao sits beside her on frame-left, both already seated')
chain()
k(PS, 'Bao Ngan', '5-7',
  "@Bao, sitting beside his mother on the porch step, looks at the gold bangle on her wrist and asks. @Ngan turns the bangle a little and tells him, simply.", pz=[1.0])
k('INS/s; on her left wrist resting on her knee', 'Ngan Bao', '8',
  "@Bao's fingertip touches the small dent in the gold bangle on his mother's wrist and stays there. Hands only; no faces.", dur=5, prop=True)
k(PS, 'Bao Ngan', '8-10',
  "@Bao lowers his head until his forehead rests on his mother's knee, and speaks into her lap. Her hand with the bangle hovers, then settles on his hair; she answers.", pz=[2.0], dl={9: 'muffled, ashamed'})
scene('GATE', LT['dusk'], side=dict(BaNoi='L', Ha='R'),
      pos='@BaNoi sits in a rattan armchair on the porch, already seated, fanning herself; @Ha stands beside her with a ledger under her arm')
chain()
k('2S BaNoi+Ha/s; on the porch', 'BaNoi Ha', '11-13',
  "@BaNoi fans herself slowly with a palm-leaf fan and calls for her granddaughter, though she is standing right there, then gives her order. @Ha opens the ledger to show her and answers with dry satisfaction.", pz=[1.0])
scene('SAFE', 'night: the desk lamp lit, warm', side={}, pos='@Ngan is alone, crouching at the open safe on frame-left')
chain()
k('MS Ngan/s; side-on at the open safe', 'Ngan', '14',
  "@Ngan, already crouching at the open safe, places the small red velvet box back on its shelf and pushes the heavy door shut.", dur=5)
k(KP, 'Ngan', '14',
  "A woman's hand, a plain gold bangle with one small dent on its wrist, presses four keys on the softly glowing keypad of the safe; the lock whirs; the hand comes to rest flat on the closed steel door. Hand and wrist only; no face.",
  dur=5, prop=True, snd='four soft keypad beeps, a lock whirring')

# ───────── PHẦN 27 · Anh Bảo đâu (ba tháng sau) ─────────
part(27)
BM = '2S Bao+Ngan/s; in the yard near the porch'
scene('GATE', LT['dawn'], tl='iso', mem=False, cast=dict(Thinh='T4', Bao='B3'),
      st0=dict(Ngan='a plain gold bangle with one small dent on her left wrist'),
      side=dict(Bao='L', Thinh='L', Ngan='R', Ha='R', BaNoi='R'),
      pos='the old cargo tricycle stands loaded in the middle of the yard; @Bao and @Thinh work at it; @Ha counts bags by the cement stacks; @Ngan stands near the porch on frame-right; @BaNoi sits on the porch with a cup of tea; the gate is on frame-left',
      title='Ba tháng sau')
chain()
k('INS/s; on the flat bed of the cargo tricycle', 'Bao', '0',
  "A grey cement bag lands with a thump on the flat bed of the tricycle. Two young hands, calloused and grey with cement dust, let go of it and rest on the bag for a second. Hands only; no face.", dur=5, snd='a heavy bag thumping onto wood')
chain()
k('W/s; across the yard in the blue half-light', 'Thinh Ha', '1',
  "@Thinh, in a dusty worker's jacket, braces the handlebar of the loaded tricycle. Behind him, under the lean-to, @Ha ticks off bags on a clipboard. Far back on the porch a small old woman sits with a cup of tea, soft and out of focus.", dur=6)
k(BM, 'Bao Ngan', '2-4',
  "@Bao wipes his palm on his trousers and holds out a crumpled envelope to his mother with both hands. She takes it and answers, businesslike.", pz=[2.0])
k(BM, 'Bao Ngan', '5',
  "@Ngan opens the envelope and counts the notes with her thumb, unhurried. Then she looks up at her son and smiles at him, a real smile, the first one. He grins back, embarrassed, and rubs his neck.", dur=7)
k('2S Thinh+Ngan/s; beside the loaded tricycle', 'Thinh Ngan', '6-8',
  "@Thinh, hands on the handlebar, asks it timidly, like a boy asking a favour. @Ngan answers without a pause. He nods, leans his weight into the handlebar and starts the tricycle rolling.", pz=[1.5])
chain()
k('W/s; across the yard toward the gate on frame-left', 'Bao Thinh', '9-10',
  "Three hard knocks ring on the iron gate. Everything in the yard stops: @Thinh at the tricycle, @Bao with a cement bag against his chest. A young woman's voice calls from outside the gate.",
  pz=[2.0], snd='three hard metallic knocks on sheet iron', side=dict(Bao='R', Thinh='R'))
k('MCU Thinh/s; at the tricycle', 'Thinh', '11',
  "@Thinh looks toward his son (off-screen), a grin starting at the corner of his mouth. He meets his wife's eyes (off-screen, frame-right) and the grin dies; he becomes very interested in the cement bags.", dur=5)
k(BM, 'Bao Ngan', '11-13',
  "@Bao, pale under the dust, turns to his mother. She does not move to help him; she says it quietly.", pz=[1.5])
k('MS Bao/t; walking toward the gate on frame-left', 'Bao', '14-15',
  "@Bao claps the cement dust off his hands, takes one deep breath and walks toward the gate by himself. From the porch behind him the old woman's cheerful voice calls out.", pz=[3.0], off=['BaNoi'], dl={15: 'calling cheerfully from the porch'})
chain()
k('INS/s; on the iron bolt of the gate', 'Bao', '16',
  "@Bao's dusty hand comes to rest on the iron bolt of the gate and closes around it. He does not slide it yet. Hand only; no face.", dur=5)
