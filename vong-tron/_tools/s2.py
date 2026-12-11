# -*- coding: utf-8 -*-
"""Chia clip phần 8–14."""
from chains import part, scene, chain, k, LT

RM = '2S Bao+Diem/s; across the small bedroom'
ROOM_LIGHT = 'mid-morning light through half-drawn curtains, dim and close'
CTR = 'INS/s; on the glass counter top, rings and watches soft underneath'
KN = '2S Ngan+Diem/s; across the prep table loaded with trays of feast food'
KSIDE = dict(Ngan='L', Diem='R', Ha='R')
KPOS = '@Ngan stands at the prep table on frame-left; @Diem sits on a stool on the other side of it on frame-right, already seated, a mango and a small knife in her hands'

# ───────── PHẦN 8 · Cầm tạm (hồi tưởng) ─────────
part(8)
AD = 'MCU Diem/s; at the dressing table, the round mirror soft behind her'
AB = '2S Diem+Bao/s; just inside the entrance door'
scene('APT', 'a rainy night: one warm floor lamp, rain streaking the dark window', tl='iso', cast=dict(Diem='D4'),
      st0=dict(Diem='a plain gold bangle on her left wrist', Bao='his hair and shoulders wet with rain'), side=dict(Diem='L', Bao='R'),
      pos='@Diem is alone, already seated at the dressing table on frame-left', title='Hai tuần trước')
chain()
k(AD, 'Diem', '0-1',
  "A phone in a plain clear case buzzes and creeps across the dressing table. @Diem, already seated at the mirror, picks it up and holds it to her ear; a young man's panicked voice crackles from it; her face tightens as she listens.")
k(AD, 'Diem', '2-4',
  "She lowers that phone and opens her purse: empty; she snaps it shut. She picks up a second phone in a gold case, taps it once with the screen turned away from the camera, lifts it to her ear and puts on a sweet voice. A man's curt voice answers from the phone; the sweetness drains from her face.", pz=[2.5])
k('CU Diem/p; her left wrist raised near her face', 'Diem', '5',
  "She puts the phone down. Her eyes go to the plain gold bangle on her left wrist; she turns it slowly round with two fingers for a long moment, rain running down the window behind her.", dur=6, prop=True)
chain(pos='the entrance door on frame-right has just opened: @Bao stands just inside it, wet from the rain; @Diem stands facing him on frame-left')
k(AB, 'Diem Bao', '5,6',
  "@Bao has just come in from the rain and stands inside the door, hair and shoulders wet, out of breath. @Diem, standing in front of him, slips the bangle off her wrist and holds it out to him.")
k(AB, 'Diem Bao', '7-8',
  "@Bao takes the bangle, turns it to the lamp and whistles softly; he asks, curious. @Diem answers after the smallest pause, looking at the bangle, not at him.")
k('INS/s; on their two hands', 'Diem Bao', '9',
  "@Diem lays the plain gold bangle in @Bao's open palm, closes his fingers over it with her own hand, and keeps her hand on his one second longer than she needs to. Hands only; no faces.",
  dur=5, prop=True, st=dict(Diem='both her wrists bare'))
k(AB, 'Diem Bao', '10-11',
  "@Diem looks up into his face, serious for once. @Bao lays his free hand on his heart and swears it with his easy grin.")
scene('APT', 'another night, no rain: the same warm floor lamp', tl='iso', cast=dict(Diem='D4'), st0=dict(Diem='both her wrists bare'), side={},
      pos='@Diem is alone, already seated on the edge of the bed', title='Mười ngày trước')
chain()
k('MS Diem/s; seated on the edge of the bed', 'Diem', '12',
  "A phone in a gold case rings and rings, face-down on the pale bedspread beside her; she ignores it. She thumbs a call on the plain-cased phone, holds it to her ear and waits; nobody answers. She lowers it, redials, listens again; her face slowly empties.",
  dur=9, snd='a phone buzzing insistently, then a ringing tone that nobody answers, then a dead line')
k('INS/s; straight down on the bedspread', 'Diem', '13',
  "Two phones lie side by side on the pale bedspread, both face-down: the gold-cased one buzzing and shivering without pause, the plain one perfectly still. A woman's hand rests motionless beside them. Hand only; no face.",
  dur=5, snd='one phone buzzing without pause')

# ───────── PHẦN 9 · Lối cổng sau ─────────
part(9)
BT = '2S Tu+Bao/s; in the open back gateway'
scene('BACK', LT['am9'], side=dict(Tu='L', Bao='R', Ha='R'), pos='the back yard is empty; the narrow iron back gate on frame-left is shut')
chain()
k('W/s; low, the sand pile in the foreground, the second-floor balcony above', '', '0',
  "A backpack drops from the second-floor balcony and lands with a thump on the pile of building sand; a puff of sand rises and settles. Nobody is in frame.", dur=5, snd='a soft heavy thump in sand')
chain()
k('MS Bao/t; from the house side, following him to the back gate', 'Bao Tu', '1',
  "@Bao, already down in the yard, brushes sand off his hands, swings the backpack onto one shoulder and tiptoes to the narrow iron back gate on frame-left. He eases the bolt and pulls the gate open, and stops: @Tu is standing right outside, arms folded, grinning.",
  dur=8, sb=dict(Bao='a backpack on one shoulder'))
k(BT, 'Tu Bao', '2-3',
  "@Tu does not move from the gateway; he speaks pleasantly, like a patient shopkeeper. @Bao flaps both hands at him to keep his voice down and whispers back, glancing at the house.",
  pos='@Bao stands inside the open back gate on frame-right; @Tu stands just outside it on frame-left, arms folded')
k(BT, 'Tu Bao', '4-5',
  "@Tu brightens at the idea and cranes his neck to look past him at the house. @Bao presses his palms together in front of his chest, begging in a whisper.")
chain()
k('MS Ha/s; at the corner of the house, a broom in her hand', 'Ha', '6-7',
  "@Ha stands at the corner of the house on frame-right, a broom in one hand, the other hand on her hip, and calls across the yard toward the back gate (frame-left).", pz=[0.8])
k('2S Bao+Ha/s; in the yard, the open back gate soft behind them', 'Bao Ha', '8-9',
  "@Bao has turned round to his sister with a sick smile and stammers. @Ha counts three facts off on her fingers, enjoying it.", side=dict(Bao='L'))
k('MW Tu+Bao+Ha/s; from the house side, the back gate on frame-left', 'Bao Ha Tu', '10-11',
  "@Bao spins toward the gate to slip away; @Tu simply leans in the gateway, filling it, and shakes his head with a grin. @Ha hooks two fingers into the back of @Bao's collar and marches him toward the house on frame-right. @Tu strolls after them, cheerful, and calls his line.",
  pz=[3.5], st=dict(Bao=''))
scene('LIVING', LT['in_am'], side=dict(BaNoi='L', Diem='L', Bao='R', Ha='R'),
      pos='@BaNoi and @Diem sit side by side on the carved daybed on frame-left, already seated; the door to the yard is on the far frame-right')
chain()
k('2S BaNoi+Diem/s; on the carved daybed', 'BaNoi Diem', '12',
  "@BaNoi holds @Diem's hand in both of hers and pats it, beaming at her. @Diem, smiling politely, looks up toward the door on frame-right, and her smile sharpens.", dur=5)
k('MS Bao/s; in the doorway from the yard, bright daylight behind him', 'Bao', '12',
  "@Bao stumbles in through the door as a woman's hand between his shoulder blades pushes him forward (only the arm is seen). He stops dead, staring toward the daybed on frame-left.", dur=5)
k('MCU Diem/p; on the daybed, @BaNoi soft beside her', 'Diem BaNoi', '12',
  "@Diem tilts her head and smiles at him (off-screen, frame-right): very sweet, very dangerous. Beside her @BaNoi beams.",
  say=[('Diem', 'Anh. Em tìm anh mãi.', 'honey-sweet, with a blade under it')], pz=[1.0])

# ───────── PHẦN 10 · Của bố anh ─────────
part(10)
scene('ROOM', ROOM_LIGHT, side=dict(Bao='L', Diem='R'),
      pos='@Diem stands with her back to the closed bedroom door on frame-right; @Bao stands near the unmade bed on frame-left')
chain()
k(RM, 'Bao Diem', '0-2',
  "The bedroom door on frame-right has just banged shut behind @Diem. She leans back against it and holds her open palm out toward @Bao, who backs away toward the bed with his hands half raised.")
k(RM, 'Bao Diem', '3-4',
  "@Diem snaps her fingers once and opens her palm again. @Bao spreads his hands, trying his charming grin.")
k(RM, 'Bao Diem', '5-6',
  "@Diem lowers her hand and asks slowly, almost gently. @Bao, still grinning, asks back with one careless word.")
k('MCU Diem/p; her back to the bedroom door', 'Diem', '7-8',
  "@Diem points one finger straight down at the floor, toward the room below, and says it without raising her voice.")
chain()
k('MCU Bao/p; by the unmade bed', 'Bao', '9-10',
  "@Bao laughs, as at a good joke. The laugh thins and dies as he reads her face; his lips barely form the two words.", pz=[3.0])
k('MCU Diem/p; her back to the bedroom door', 'Diem', '11',
  "@Diem gives one small tired nod; there is no triumph in it.")
k(RM, 'Bao Diem', '12-13',
  "@Bao says it slowly, pointing at her, as if testing how the words sound. @Diem answers at once, pointing back at him, every bit as hard.")
k(RM, 'Bao Diem', '14',
  "Silence. Neither moves. From downstairs an old woman's happy laughter drifts up through the floor; both look down at the floorboards.", dur=5, snd="an old woman's warm laughter rising faintly from downstairs")
chain()
k(RM, 'Bao Diem', '15-16',
  "@Bao rubs his face with both hands and asks, dreading the answer. @Diem folds her arms and gives it.")
k('MCU Bao/s; seated on the edge of the bed, looking up', 'Bao', '17',
  "@Bao is sitting on the edge of the bed (already seated as the shot begins), elbows on his knees, looking up at her (off-screen, frame-right). He says it slowly, working it out as he speaks.",
  say=[('Bao', 'Nhà anh làm gì có vòng gia bảo. Cả nhà chỉ có một cái vòng. Vòng cưới của mẹ anh.', 'slow, hollow, realising it as he speaks')], pz=[0.3],
  pos='@Bao now sits on the edge of the bed on frame-left; @Diem stands over him on frame-right')
k('CU Diem/p; her back to the bedroom door', 'Diem', '17',
  "The colour drains from @Diem's face. Her right hand closes round her own bare left wrist, exactly where the bangle used to be.", dur=5)

# ───────── PHẦN 11 · Trông quen quen (hồi tưởng) ─────────
part(11)
PW = '2S Bao+Loc/s; side-on across the glass counter'
scene('PAWN', LT['pawn'], tl='iso', side=dict(Bao='L', Loc='R'),
      pos='@Bao stands in front of the glass counter on frame-left; @Loc sits behind it on frame-right', title='Hai tuần trước')
chain()
k(CTR, 'Bao', '0',
  "A young man's hand sets a plain gold bangle down on the glass counter with a sharp click and lets go of it. Hand only; no face.", dur=5, prop=True, snd='metal clicking on glass')
chain()
k(PW, 'Bao Loc', '1-2',
  "@Loc picks the bangle up, pushes his glasses up his nose and turns it under the desk lamp; he asks without looking up. @Bao drums his fingers on the glass and answers toward the street.")
k('MCU Loc/p; the bangle held up to the desk lamp', 'Loc', '3',
  "@Loc runs his thumbnail over one small dent in the bangle and holds it closer to the lamp, speaking half to himself.", prop=True)
k('MCU Bao/p; at the counter', 'Bao', '4-5',
  "@Bao takes the bangle back (the old man's hand passes it into frame) and turns it over; a small frown, as at something almost remembered. He shakes it off and says it lightly.", pz=[2.5], prop=True)
k(PW, 'Bao Loc', '6-7',
  "@Loc looks at him over his glasses and asks, not unkindly. @Bao laughs it off with a wave of his hand.")
chain()
k(PW, 'Bao Loc', '8-9',
  "@Loc holds out his open palm for the bangle and asks. @Bao drops it into his hand and answers, already looking away.")
k('MS Loc/s; behind the counter, the glass cabinet beside him', 'Loc Bao', '10',
  "@Loc writes a few words on a small slip of paper (never readable), tears it off and slides it across the glass. He lays the bangle on a velvet tray inside the glass cabinet, among rows of other families' wedding rings, and locks the little door. @Bao's hand takes the slip and pushes it into his jeans pocket.", dur=9, prop=True)
scene('BAR', 'night: coloured LED light, haze', tl='iso', side=dict(Bao='L', Tu='R'),
      pos='@Bao stands at the head of a crowded table on frame-left; @Tu sits at it on frame-right; everyone else is a soft silhouette')
chain()
k('2S Bao+Tu/s; across the crowded table', 'Bao Tu', '11-12',
  "@Bao drops a thick white envelope on the table in front of @Tu with a flourish; the silhouettes round the table raise their glasses and cheer. @Tu snatches up the envelope and whoops.", pz=[2.0])
k('MCU Bao/s; at the same table on another night, in the same shirt', 'Bao', '13',
  "@Bao's phone lights up, face-up beside his glass; the screen is never readable. He glances at it and his grin fades for a second. He turns the phone face-down; then picks it up again, taps twice with his thumb, pockets it, and turns back to the table laughing.", dur=8)
scene('ROOM', ROOM_LIGHT, side=dict(Bao='L', Diem='R'),
      pos='@Bao sits on the edge of the bed on frame-left, already seated; @Diem stands over him on frame-right, arms folded')
chain()
k(RM, 'Bao Diem', '14',
  "Back in the bedroom. @Bao, seated on the edge of the bed, speaks to the floor. @Diem, standing over him with her arms folded, answers at once.",
  say=[('Bao', 'Anh tưởng… vài hôm rồi tính.', 'ashamed, mumbling'), ('Diem', 'Vài hôm của anh là hôm nay đấy.', 'cold, final')], pz=[0.5])

# ───────── PHẦN 12 · Hai bố con ─────────
part(12)
SR = '2S Thinh+Bao/s; down the narrow aisle between the cement stacks'
scene('STORE', 'a shaft of dusty daylight from the high barred window; the rest in cool shadow', side=dict(Thinh='L', Bao='R'),
      pos='@Thinh and @Bao stand face to face in the narrow aisle between two tall stacks of cement bags: @Thinh on frame-left, @Bao on frame-right')
chain()
k(SR, 'Thinh Bao', '0-2',
  "@Thinh steers @Bao by the upper arm into the aisle between the cement stacks and lets go; dust hangs in the shaft of light. Both keep their voices down, furious: @Thinh demands; @Bao throws the same question straight back.")
k(SR, 'Thinh Bao', '3-4',
  "@Thinh points a finger at his own chest, then at his son. @Bao folds his arms and answers with insolent calm.")
k('MCU Thinh/p; between the cement stacks', 'Thinh', '5-6',
  "@Thinh's open hand rises, trembling with temper, hangs in the air for a moment, and drops to his side. He speaks instead, bitter, pointing toward the house.")
k('MCU Bao/p; between the cement stacks', 'Bao', '7',
  "@Bao does not flinch; he asks it quietly, looking his father straight in the eye.")
chain()
k(SR, 'Thinh Bao', '8',
  "Silence between them. Both look away. From the yard outside an old woman's voice calls; both start and glance toward the storeroom door.",
  say=[('BaNoi', 'Mười hai giờ thắp hương đấy nhé!', 'calling from the yard outside, cheerful')], off=['BaNoi'])
k(SR, 'Thinh Bao', '9-11',
  "@Thinh asks through his teeth. @Bao answers to the floor. @Thinh clutches his own head with both hands.")
k('MCU Bao/p; between the cement stacks', 'Bao', '12',
  "@Bao shrugs, stung, and says it straight at him.")
k(SR, 'Thinh Bao', '13-14',
  "@Thinh cuts him off with a chop of his hand through the air and demands. @Bao turns out both empty trouser pockets.")
chain()
k('MCU Thinh/s; between the cement stacks', 'Thinh', '15',
  "@Thinh looks down at his own left wrist: the heavy gold watch. A long breath through his nose. He unclasps it, slides it off and closes his hand around it.",
  dur=6, st=dict(Thinh='his left wrist is bare: the gold watch is gone'))
scene('BACK', LT['am9'], side=dict(Tu='L', Thinh='R', Bao='R'),
      pos='@Tu sits sideways on the saddle of his own scooter just outside the open back gate on frame-left; @Thinh and @Bao come through the gate from frame-right, wheeling a scooter between them')
chain()
k('MS Tu/s; outside the back gate, the gateway soft behind him', 'Tu Thinh Bao', '16',
  "@Thinh and @Bao wheel a scooter out through the narrow back gate, trying to be quiet, and stop short. Right in front of them @Tu sits sideways on the saddle of his own scooter, swinging one leg, delighted to see them.",
  say=[('Tu', 'Hai bố con đi đâu, cho em theo với.', 'sing-song, delighted')], pz=[2.5], refs=['Tu', 'Thinh', 'Bao'])

# ───────── PHẦN 13 · Có người lấy rồi ─────────
part(13)
PT = '2S Thinh+Loc/s; side-on across the glass counter'
scene('PAWN', LT['pawn'], side=dict(Thinh='L', Bao='L', Tu='L', Loc='R'),
      pos='@Thinh stands at the glass counter on frame-left with @Bao one step behind his shoulder; @Loc sits behind the counter on frame-right')
chain()
k(CTR, 'Thinh', '0',
  "A man's thick hand lays a heavy gold watch down on the glass counter, on the very spot where the bangle once lay, and lets go of it. Hand only; no face.", dur=5, snd='metal clicking on glass')
chain()
k(PT, 'Thinh Loc', '1-2',
  "@Thinh leans on the counter and speaks low and fast, jerking his head toward his son behind him (out of frame). @Loc does not touch the watch; he holds out an open palm and asks.")
k('MCU Bao/p; in front of the counter', 'Bao', '3-4',
  "@Bao pats his pockets one after another, front, back, shirt, faster and faster; then stops and admits it with a weak smile.", pz=[2.5])
k('MCU Loc/p; behind the counter', 'Loc', '5',
  "@Loc takes off his glasses, wipes them slowly on his undershirt and says it, mild and final.")
k(PT, 'Thinh Loc', '6-7',
  "@Thinh grips the edge of the counter and asks one word. @Loc puts his glasses back on and tells it slowly, tapping the glass where the bangle once lay.")
chain()
k('2S Thinh+Bao/s; in front of the counter', 'Thinh Bao', '8-10',
  "@Thinh and @Bao turn and look at each other. @Bao works it out aloud, the colour leaving his face. @Thinh asks, very quietly.", side=dict(Bao='R'))
k('2S Thinh+Bao/s; in front of the counter', 'Thinh Bao', '11',
  "@Bao does not answer. He looks at the floor and his ears go red. @Thinh closes his eyes.", dur=5, side=dict(Bao='R'))
k('MS Tu/s; leaning in at the iron grille door, @Thinh soft in the foreground at the counter', 'Tu Thinh', '12-13',
  "@Tu leans in through the open grille door from the street, one hand on the frame, bright as a salesman. In the foreground @Thinh, without turning his head, slides the gold watch along the glass toward him with two fingers; @Tu's eyes go round.",
  pz=[2.5], side=dict(Thinh='R'), st=dict(Tu='an oversized gold watch hanging loose on his thin left wrist'))
k('CU Thinh/p; daylight from the street on half his face', 'Thinh', '14',
  "@Thinh stares at nothing and asks it almost to himself.",
  say=[('Thinh', 'Mẹ mày biết đến đâu rồi?', 'low, dreading the answer')], pz=[1.0])
scene('KITCHEN', LT['in_am'], side=KSIDE, pos=KPOS)
chain()
k(KN, 'Ngan Diem', '14',
  "@Ngan arranges slices of pork roll on a plate and smiles warmly across the table at @Diem, who is peeling a mango and smiles back, uneasy. @Ngan's long sleeves are buttoned at both wrists.", dur=5, sb=dict(Diem='no sunglasses; her cream leather bag lies on the stool beside her'))

# ───────── PHẦN 14 · Hai người đàn bà ─────────
part(14)
NGK = 'MCU Ngan/p; at the prep table'
scene('KITCHEN', LT['in_am'], side=KSIDE, pos=KPOS)
chain()
k(KN, 'Ngan Diem', '0-2',
  "@Diem peels a mango with a small knife. @Ngan, laying out pork roll without looking up, asks pleasantly. The knife stops halfway along a strip of peel; @Diem answers carefully.", pz=[1.0])
k(KN, 'Ngan Diem', '3-5',
  "@Ngan goes on arranging the plate, friendly, unhurried. @Diem answers to the mango. @Ngan nods as if that were only to be expected.")
k(NGK, 'Ngan', '6-7',
  "@Ngan keeps laying slices of pork roll in a neat fan, her face perfectly serene, and says it to the plate; on the last sentence she lifts her eyes to the young woman (off-screen, frame-right).", pz=[1.0])
k('MCU Diem/p; seated at the prep table', 'Diem', '8-9',
  "@Diem's hands tremble; a slice of mango slips from her fingers onto the table. She looks up, white, and whispers.", pz=[2.0], dl={9: 'a frightened whisper'})
chain()
k(NGK, 'Ngan', '10',
  "@Ngan wipes her fingers on her apron and answers simply, without any anger.")
k(KN, 'Ngan Diem', '11-13',
  "@Diem is on her feet (already standing as the shot begins), her bag clutched to her chest, half turned toward the doorway. @Ngan does not raise her voice and does not move; she speaks, and with one hand she indicates the stool.",
  pz=[1.0], pos='@Ngan stands at the prep table on frame-left; @Diem is on her feet on frame-right, her bag held against her chest', sb=dict(Diem='no sunglasses; her cream leather bag clutched to her chest'))
k(KN, 'Ngan Diem', '14-15',
  "@Diem stays where she is, rooted, and asks in a small voice. @Ngan looks at her steadily and answers.")
chain()
k('MS Ha/s; in the kitchen doorway', 'Ha', '16-17',
  "@Ha stands in the kitchen doorway on frame-right; she has clearly been there for some time. Her knuckles are white on a broom handle and her eyes are blazing.", pz=[2.0], dl={17: 'a strangled, outraged cry, kept low'})
k(NGK, 'Ngan', '18',
  "@Ngan does not turn her head; she raises one finger and says it quietly, the way one closes a door.")
k(KN, 'Ngan Diem', '19',
  "The sound of a scooter pulling up outside. @Ngan glances toward the yard, tugs her left cuff firmly down over her wrist, then lifts a loaded round tray from the prep table and holds it out to @Diem, who takes it with both hands.",
  say=[('Ngan', 'Hai bố con nó về rồi đấy. Cháu bưng giúp cô mâm này lên.', 'brisk, pleasant, as if nothing had been said')], pz=[2.0], snd='a scooter engine arriving outside and cutting out', st=dict(Diem='no sunglasses; no bag'))
