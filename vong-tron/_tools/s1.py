# -*- coding: utf-8 -*-
"""Chia clip phần 1–7. Mỗi k(...) là một clip 5–10 giây: (máy quay, người trong khung, nhịp kịch bản, hành động)."""
from chains import part, scene, chain, k, LT

GD = 'MCU Diem/p; shot from inside the yard through the gate bars, which stay soft in the foreground'
G2 = '2S Diem+Ha/s; seen from inside the yard at a slight angle to the gate, the gate bars standing between the two women'
TN = '2S Thinh+Ngan/s; from the yard, the porch and the open front door behind them'
GSIDE = dict(Diem='L', Ha='R', Thinh='R', Ngan='R', BaNoi='R', Bao='R')

# ───────── PHẦN 1 · Anh Bảo đâu ─────────
part(1)
scene('GATE', LT['am8'], side=GSIDE,
      pos='@Diem stands outside the closed gate on frame-left; @Ha is inside the yard on frame-right, a few steps from the gate, holding a brass tray of five fruits; they see each other through the bars')
chain()
k('INS/s; from outside the gate, very close to the sheet iron', 'Diem', '0',
  "A woman's hand with wine-red nails comes in from frame-left and knocks hard three times, flat-palmed, on the blue-grey sheet iron of the closed gate; the gate shudders at each knock; the hand stays pressed on the metal. Only her hand, wrist and the edge of a wine-red sleeve are in frame; no face.",
  dur=5, snd='three hard metallic knocks on sheet iron')
chain()
k(G2, 'Diem Ha', '1-3',
  "@Diem stands very straight outside the gate in dark sunglasses, one hand resting on a gate bar. @Ha, crossing the yard with the fruit tray, stops and turns toward her. @Diem calls out sharply; @Ha answers, irritated, hugging the tray to her hip.")
k(G2, 'Diem Ha', '4-5',
  "@Diem lifts her chin and answers coldly without moving from the gate. @Ha gives one short disbelieving laugh and shakes her head.")
k(GD, 'Diem', '6',
  "@Diem leans closer to the bars, lowers her voice and speaks slowly, each word precise; a bitter half-smile at the end.")
k('MCU Ha/p; from the gate side, the porch soft behind her', 'Ha', '7',
  "@Ha stiffens, shifts the tray onto her hip and points one finger toward the gate (frame-left), keeping her voice down with effort.")
chain()
k(GD, 'Diem', '8-9',
  "@Diem holds up a cheap cat-shaped keychain between two fingers so that it dangles and swings in front of the bars; she looks past it toward @Ha (off-screen, frame-right), bitter.")
k(G2, 'Diem Ha', '10-12',
  "The cat keychain still hangs from @Diem's fingers. @Ha frowns and takes one step closer to the gate; @Diem answers flatly; @Ha repeats the two words, startled.")
k('MS Bao/s; low angle from the yard up to a second-floor window of the house, a half-drawn curtain behind the glass', 'Bao', '13',
  "At the second-floor window @Bao parts the curtain two fingers wide and looks down toward the gate; the colour leaves his face; he lets the curtain fall shut and the fabric keeps swaying.", dur=5)
k('MW Ha+Thinh/s; from near the gate, looking across the yard to the porch', 'Ha Thinh', '14',
  "@Ha, in the foreground, turns her back to the gate and calls toward the house. On the porch behind her the front door opens and @Thinh steps out, fastening a shirt cuff, not yet looking at the gate.",
  say=[('Ha', 'Mẹ ơi! Bố ơi! Ra mà xem!', 'calling loudly toward the house')], pz=[0.3], dur=6)

# ───────── PHẦN 2 · Cô tìm ai ─────────
part(2)
scene('GATE', LT['am8'], side=GSIDE,
      pos='@Diem stands outside the closed gate on frame-left; @Thinh is on the porch steps on frame-right; @Ha stands in the yard between them')
chain()
k('MS Thinh/s; from the yard, slightly low, the porch steps and the front door behind him', 'Thinh', '0',
  "@Thinh comes down one porch step fastening his left shirt cuff, glances toward the gate (frame-left) and stops dead in mid-step; his hands freeze on the cuff; the colour drains from his face.", dur=5)
k('CU Diem/p; through the gate bars', 'Diem', '1-2',
  "@Diem slowly takes off her sunglasses; her eyes widen as she recognises the man on the porch (off-screen, frame-right). Barely moving her lips, she breathes one word.",
  st=dict(Diem='no sunglasses: they are folded in her hand; a small cream leather bag on her right shoulder'))
k(TN, 'Thinh Ngan', '3-4',
  "@Ngan comes out of the front door behind @Thinh, wiping her hands on her apron, and stops at his shoulder, looking toward the gate. @Thinh, in front, does not turn to her; he speaks far too loudly and stiffly toward the gate.")
k(GD, 'Diem', '5-6',
  "@Diem's eyes travel from the man to the house front, to the stacked cement bags, and back to him: she understands half of it. She closes the sunglasses in her hand and answers evenly.", pz=[2.5])
chain(pos='@Diem is outside the gate on frame-left, out of frame; @Ha has come to the foot of the porch steps and stands beside @Thinh; @Ngan stands on the porch one step behind them')
k('2S Thinh+Ha/s; at the foot of the porch steps', 'Thinh Ha', '7-8',
  "@Thinh lets out a breath of relief, then stiffens as the name sinks in. @Ha, beside him, jerks her thumb toward the gate and explains, exasperated.", side=dict(Thinh='L'))
k('2S Thinh+Ha/s; at the foot of the porch steps', 'Thinh Ha', '9-10',
  "@Thinh waves a hand toward the gate without looking at it, sweating. @Ha stares at him, baffled, and points up at the second floor.", side=dict(Thinh='L'))
k('2S Ha+Ngan/s; on the porch, the open front door behind them', 'Ha Ngan', '11-13',
  "@Ha turns to her mother and reports it like one more outrage. @Ngan says nothing at first: her calm eyes travel toward the gate (frame-left), slowly, from the visitor's shoes up to her face, then slide to her husband (off-screen). Only then does she ask, mild as tea, toward the gate.", pz=[2.0], side=dict(Ha='L'))
chain(pos='@Diem stands outside the closed gate on frame-left; @Thinh is at the porch steps on frame-right with @Ngan at his shoulder; @Ha beside them')
k(GD, 'Diem', '14-15',
  "@Diem's eyes flick to the man's white face (off-screen, frame-right); she swallows what she was about to say, lowers her gaze, then looks up with a small closed smile and answers.")
k(TN, 'Thinh Ngan', '16-18',
  "@Thinh breaks into a fit of coughing, bent forward, the back of his hand at his mouth. @Ngan lays a hand flat on his back and studies the side of his face while she asks; he waves it off, sweating.", pz=[2.0])
k(TN, 'Thinh Ngan', '19',
  "Both freeze and turn their heads toward the open front door behind them as an old woman's voice calls from inside the house.",
  say=[('BaNoi', 'Ai đấy? Khách đến ăn giỗ thì mời vào chứ!', 'calling cheerfully from inside the house')], off=['BaNoi'], pz=[0.3])

# ───────── PHẦN 3 · Mời cháu vào ─────────
part(3)
BNP = 'MS BaNoi/s; from the yard, the dark open doorway behind her'
scene('GATE', LT['am8'], side=GSIDE,
      pos='@BaNoi stands on the porch in front of the open door, leaning on her cane; @Thinh, @Ngan and @Ha stand around her on the porch; @Diem is still outside the gate on frame-left')
chain()
k(BNP, 'BaNoi', '0-1',
  "@BaNoi shuffles out of the front door onto the porch on her bamboo cane, peers toward the gate (frame-left), and her whole face lights up; she calls across the yard, delighted.")
k('2S Ha+Ngan/s; on the porch', 'Ha Ngan', '2-3',
  "@Ha starts to explain to her grandmother (off-screen); @Ngan lays a hand on her daughter's arm and cuts in, calm and pleasant.", side=dict(Ha='L'), pz=[])
k(BNP, 'BaNoi', '4',
  "@BaNoi taps her cane in delight, wags a finger at an absent grandson, then beckons toward the gate with her whole arm.")
k('2S Thinh+BaNoi/s; on the porch', 'Thinh BaNoi', '5-6',
  "@Thinh bends to his mother, urgent, keeping his voice low; @BaNoi swats the objection away with her free hand and answers firmly.", side=dict(Thinh='L'))
chain(pos='@Ngan now stands just inside the gate on frame-right; @Diem outside it on frame-left; the others stay on the porch')
k('2S Diem+Ngan/s; seen from inside the yard, the gate between them', 'Diem Ngan', '7-9',
  "@Diem takes one step back and half turns to leave. @Ngan slides the bolt and swings the gate wide open between them, then speaks, courteous and unhurried. @Diem answers without coming closer.", pz=[2.0])
k('MCU Ngan/p; at the open gate', 'Ngan', '10-11',
  "@Ngan answers with a faint smile; on the second sentence she turns her head and looks back over her shoulder toward the porch (frame-right), where her husband is.", pz=[0.3])
k('2S Ha+Ngan/s; at the open gate', 'Ha Ngan', '12-13',
  "@Ha has come up beside her mother and whispers urgently at her ear. @Ngan answers very quietly without taking her eyes off the visitor (off-screen, frame-left).", side=dict(Ha='R', Ngan='L'))
k('W/s; from the porch looking across the yard to the gate', 'Diem Thinh Ngan', '14',
  "@Diem walks in through the open gate, past @Ngan, her heels clicking on the concrete, toward the porch. In the foreground on frame-right @Thinh stands rooted with his back half to the camera, a bead of sweat running down his neck into his collar. Behind @Diem, @Ngan pushes the iron gate shut with a clang.",
  dur=7, side=dict(Ngan='L'), snd='heels on concrete, an iron gate clanging shut', st=dict(Diem='no sunglasses; a small cream leather bag on her right shoulder'))

# ───────── PHẦN 4 · Cái két (hồi tưởng) ─────────
part(4)
KP = 'INS/s; on the keypad and handle of the steel safe'
scene('SAFE', 'deep night: the room is dark, lit only by the small red lamp of the ancestral shelf and the faint glow of the safe keypad', tl='iso', cast=dict(Thinh='T3'),
      side={}, pos='@Thinh is alone at the safe on frame-left; the doorway to the bedroom on frame-right is dark', title='Năm tuần trước')
chain()
k(KP, 'Thinh', '0',
  "In near darkness a man's thick fingers press four keys on the softly glowing keypad of the safe; the lock clicks; the hand pulls the heavy door open a hand's width. Hand only; no face.",
  dur=5, snd='four soft keypad beeps, the heavy click of a lock')
k('MS Thinh/s; side-on, the open safe glowing faintly on his face', 'Thinh', '1',
  "@Thinh, in pyjamas, already crouching at the open safe, lifts out a small red velvet box, opens it, takes out a plain gold bangle, shuts the empty box and slides it back exactly where it was. His eyes flick up toward the red lamp of the ancestral shelf high on the wall and quickly away.", dur=8, prop=True)
k('MCU Thinh/s; his face lit from below by the keypad glow, the dark doorway soft behind him', 'Thinh', '2-5',
  "A woman's voice comes from the dark bedroom doorway behind him. @Thinh goes rigid, the bangle hidden in his closed hand against his chest, and answers over his shoulder in a forced, casual voice. After her reply he stays perfectly still in the dark, his hand tight around the bangle.", off=['Ngan'])
scene('TABLE_AM', 'early morning: soft daylight from the door on the right, steam rising from the bowls', tl='iso',
      side=dict(BaNoi='C', Thinh='L', Ngan='R', Ha='R'),
      pos='breakfast, everyone already seated: @BaNoi at the head of the table; @Thinh at her right hand on the frame-left side; @Ngan and then @Ha along the frame-right side')
chain()
k('2S BaNoi+Ngan/s; from across the table', 'BaNoi Ngan', '6-8',
  "@BaNoi blows on a spoonful of rice porridge, then speaks, pointing the spoon at her daughter-in-law. @Ngan, pouring tea, answers with a small dutiful smile.", pz=[0.3])
k('2S BaNoi+Thinh/s; from across the table', 'BaNoi Thinh', '9-11',
  "@Thinh, in mid-sip, splutters on his tea and coughs into his hand. @BaNoi looks at him over her spoon and asks; he dabs his mouth with a napkin, not meeting anyone's eyes.")
k('MCU Ngan/p; at the breakfast table', 'Ngan', '12',
  "@Ngan watches her husband (off-screen, frame-left) for a long moment and says nothing. Then she opens the hard-cover ledger lying beside her bowl and writes one single line with a ballpoint pen; the page is never readable.", dur=6)
k('MW Thinh+Ha/s; along the breakfast table', 'Thinh Ha', '13-15',
  "@Ha looks up from her bowl and asks, too innocently. @Thinh, already on his feet with his car keys in his hand, answers brusquely while straightening his polo shirt. @Ha shrugs and goes back to her porridge with a dry little reply.")
scene('GATE', 'a bright ordinary morning five weeks earlier', tl='iso', side={},
      pos='@Thinh is alone in the yard beside a dark sedan car parked near the gate')
chain()
k('MCU Thinh/s; beside the car, the yard soft behind him', 'Thinh', '16',
  "@Thinh stops beside the car and glances back at the house. He takes a folded handkerchief from his trouser pocket and opens one corner: gold glints inside. He folds it shut, slips it into his breast pocket and pats the pocket flat.", dur=6, prop=True)

# ───────── PHẦN 5 · Vòng gia bảo (hồi tưởng) ─────────
part(5)
RS = '2S Thinh+Diem/s; from across the little marble table'
scene('ROOF', 'dusk: a deep blue sky, candles and string lights, the city lights coming on below', tl='iso', cast=dict(Diem='D2'),
      side=dict(Thinh='L', Diem='R'),
      pos='@Thinh and @Diem sit side by side on a low sofa behind a small marble table, both already seated: @Thinh on frame-left, @Diem on frame-right')
chain()
k('INS/s; on two hands above the marble table, a candle flame soft beside them', 'Diem', '0',
  "A man's thick hand slides a plain gold bangle over a slender, very fair hand and onto the wrist; the bangle settles and gleams in the candlelight. Hands and wrists only; no faces.",
  dur=5, prop=True, st=dict(Diem='a plain gold bangle on her left wrist'))
chain()
k(RS, 'Thinh Diem', '1-2',
  "@Thinh keeps her hand with the bangle in both of his, pleased with himself. @Diem tilts her head and smiles up at him, soft and practised.")
k(RS, 'Thinh Diem', '3-5',
  "@Diem turns the bangle on her wrist with one finger and asks lightly. @Thinh snorts. She murmurs her answer with her eyes on the gold.")
k('MCU Thinh/p; on the sofa', 'Thinh', '6',
  "@Thinh leans toward her (off-screen, frame-right), wounded and flattered at once.")
k('MCU Diem/p; on the sofa', 'Diem', '7',
  "@Diem rests her chin on her hand and leans toward him (off-screen, frame-left), her voice like honey, her eyes amused.")
chain()
k('MCU Thinh/s; turned three-quarters away, @Diem soft in the background on frame-right', 'Thinh Diem', '8-9',
  "A phone vibrates on the marble table. @Thinh picks it up quickly, turns his shoulder away from @Diem and speaks into it with one hand cupped round his mouth, falsely casual.")
k(RS, 'Thinh Diem', '10',
  "@Diem smiles politely out at the city lights, pretending not to hear. @Thinh pockets the phone, squeezes her hand once, gets up and walks out of frame on the left.", dur=6)
k('MCU Diem/p; alone on the sofa', 'Diem', '11-12',
  "@Diem is alone. The smile drops from her face at once. She slips the bangle off her wrist, lays it on her open palm and weighs it with two tiny bounces, eyes narrowed and cold like a goldsmith's. Then, flat and satisfied, she says two words.", pz=[4.0], prop=True)
k('MCU Diem/p; alone on the sofa', 'Diem', '13',
  "A second phone, in a plain clear case, buzzes inside the bag beside her. She takes it out with the screen turned away from the camera, glances at it, and smiles: a real, unguarded, girlish smile that reaches her eyes.", dur=6)

# ───────── PHẦN 6 · Bảo nào ─────────
part(6)
KC = '2S Thinh+Diem/s; tight in the corner behind the tall dish cupboard'
scene('KITCHEN', LT['in_am'], side=dict(Thinh='L', Diem='R', Ha='R'),
      pos='@Thinh and @Diem stand close together in the narrow corner behind the tall dish cupboard on the frame-left side of the kitchen: @Thinh on the left, @Diem on the right; the doorway to the living room is on frame-right')
chain()
k(KC, 'Thinh Diem', '0-2',
  "@Thinh steers @Diem by the elbow into the corner behind the tall dish cupboard, glancing back over his shoulder toward the doorway. He hisses at her in a whisper; she pulls her elbow free and answers under her breath, cool.")
k(KC, 'Thinh Diem', '3-5',
  "@Thinh pleads and orders in the same whisper, patting the air with both palms. @Diem looks him in the eye and answers; he blinks, thrown, and asks.")
k('MCU Diem/p; in the corner behind the cupboard', 'Diem', '6-7',
  "@Diem lifts one finger and points past his shoulder at a framed family photograph on the wall behind him; the photograph stays soft and out of focus and is never seen clearly. She asks, very quietly.")
k('CU Thinh/p; in the corner behind the cupboard', 'Thinh', '8',
  "@Thinh turns his head toward the photograph, turns back; his mouth works; the answer comes out barely audible.", dl={8: 'barely audible, defeated'})
chain()
k('MCU Diem/p; in the corner behind the cupboard', 'Diem', '9-10',
  "@Diem lets out one short incredulous laugh and smothers it with the back of her hand; then her eyes fill and redden. She says it almost admiringly.", pz=[2.5])
k(KC, 'Thinh Diem', '11-12',
  "@Thinh grips the edge of the cupboard, desperate to know. @Diem wipes under one eye with a fingertip and answers without looking at him.")
k('MW Ha+Thinh+Diem/s; from the middle of the kitchen', 'Ha Thinh Diem', '13-15',
  "@Ha walks in through the doorway on frame-right carrying a basket of green vegetables and stops. In the corner on frame-left @Thinh and @Diem step apart; he takes a plate from the cupboard for no reason. @Ha asks, looking from one to the other; @Thinh answers too quickly.", side=dict(Diem='L'))
k('2S Diem+Ha/s; across the prep table', 'Diem Ha', '16',
  "@Thinh has left the kitchen and is not in frame. @Ha sets the basket down on the prep table without taking her eyes off @Diem; a long silent look; then she asks, flat.",
  say=[('Ha', 'Cô quen bố tôi à?', 'flat, suspicious')], pz=[3.0], side=dict(Diem='L'))

# ───────── PHẦN 7 · Ba luật (hồi tưởng) ─────────
part(7)
ST2 = '2S Bao+Diem/s; side-on across the low plastic table'
scene('STREET', 'night: one bare bulb over the stall, warm steam, passing headlights in soft focus', tl='iso', side=dict(Bao='L', Diem='R'),
      pos='@Bao and @Diem sit facing each other across a low blue plastic table, both already seated on low stools: @Bao on frame-left, @Diem on frame-right; two bowls of noodles between them', title='Ba tháng trước')
chain()
k(ST2, 'Bao Diem', '0-1',
  "@Bao dangles a cheap cat-shaped keychain in front of @Diem's face and swings it like a pendulum, grinning. Her eyes follow it, amused despite herself.")
k('MCU Diem/p; at the low table', 'Diem', '2',
  "@Diem takes the keychain from him, then counts her three rules off on three fingers, cool and matter-of-fact.")
k('MCU Bao/p; at the low table', 'Bao', '3',
  "@Bao copies her, counting his own three rules on his fingers with a shameless grin.")
k(ST2, 'Bao Diem', '4-5',
  "@Diem throws her head back and laughs out loud, a real, surprised laugh, one hand over her mouth; @Bao watches, delighted. Still smiling, she asks.", pz=[2.0])
chain()
k('MCU Bao/p; at the low table', 'Bao', '6',
  "@Bao shrugs, stirring his noodles, and says it lightly; on the last sentence real contempt comes into his voice.")
k('CU Diem/p; at the low table', 'Diem', '7',
  "@Diem's smile stops for one moment, exactly where it is; her eyes drop to her bowl. Then she lifts them again and the smile comes back, a little thinner.", dur=5)
k(ST2, 'Bao Diem', '8-9',
  "@Bao points his chopsticks at her and asks. @Diem hesitates for half a second before she answers, eyes on her bowl.")
k(ST2, 'Bao Diem', '10-11',
  "A hand (the stall owner, seen only to the forearm) lays a small paper bill on the table. @Bao pats one pocket after another and gives a sheepish grin. Without a word @Diem takes a banknote from her purse and lays it on the bill. @Bao leans in and says it softly, rueful.", pz=[4.0])
chain()
k('MCU Diem/s; the low table in the foreground', 'Diem Bao', '12',
  "@Diem takes a plain white envelope from her bag, holds it for one second as if arguing with herself, then slides it across the plastic table. @Bao's hand comes in from frame-left and covers it.", dur=6)
k('MCU Bao/s; alone at the table, the stool opposite him empty', 'Bao', '13',
  "@Bao is alone; the stool opposite is empty and the white envelope sticks out of his shirt pocket. He has a phone at his ear and a wide grin.",
  say=[('Bao', 'Tú à, tối nay anh bao.', 'cheerful, showing off, into the phone')], pz=[1.0])
