# -*- coding: utf-8 -*-
"""Bố Nuôi Bồ, Bồ Nuôi Con Trai — dữ liệu chung cho cách quay theo chuỗi (clip gốc + kéo dài)."""
import re

NAME = {"Diem": "Diễm", "Ngan": "Bà Ngân", "Thinh": "Ông Thịnh", "Bao": "Bảo", "BaNoi": "Bà nội", "Ha": "Hà", "Tu": "Tú", "Loc": "Ông Lộc", "CoGai": "Cô gái lạ"}
ROLE = {"Diem": "the mistress", "Ngan": "the wife", "Thinh": "the husband", "Bao": "their son", "BaNoi": "Thịnh's mother, the grandmother",
        "Ha": "their daughter", "Tu": "the man from the bar", "Loc": "the pawnbroker", "CoGai": "an unseen young woman"}
FACE = {
 "Diem": "a strikingly beautiful 27-year-old Vietnamese woman, tall and slender, luminous fair skin, long glossy black hair in soft waves, sharp intelligent almond eyes, wine-red lips, the poise of a film star: elegant, never vulgar",
 "Ngan": "a slim 52-year-old Vietnamese woman, hair in a neat low bun with a few grey strands, calm steady eyes that miss nothing, a composed face with fine lines",
 "Thinh": "a heavy-set 55-year-old Vietnamese businessman with a soft belly, dyed jet-black combed-back hair, a fleshy confident face that sweats easily",
 "Bao": "a good-looking 24-year-old Vietnamese man with lazy charm, tousled black hair, an easy lopsided grin, a slim build",
 "BaNoi": "a tiny 78-year-old Vietnamese grandmother with a bent back, white hair, a deeply wrinkled face and bright sharp eyes",
 "Ha": "a tall 29-year-old Vietnamese woman, hair tied back in a tight ponytail, a sharp no-nonsense face, quick eyes",
 "Tu": "a skinny 25-year-old Vietnamese man with dyed light-brown hair and a cheeky tactless grin",
 "Loc": "a thin 60-year-old Vietnamese pawnbroker, glasses low on his nose, sparse grey hair",
}
VOICE = {
 "Diem": "woman of 27, low velvety voice, cool and controlled",
 "Ngan": "woman of 52, quiet even alto, unhurried",
 "Thinh": "man of 55, thick baritone that stammers when cornered",
 "Bao": "man of 24, light easy tenor",
 "BaNoi": "woman of 78, thin bright elderly voice, slow and warm",
 "Ha": "woman of 29, crisp quick blunt voice",
 "Tu": "man of 25, nasal quick cheerful voice",
 "Loc": "man of 60, dry slow voice",
 "CoGai": "young woman, bright angry voice"
}
# âm tiết mỗi giây, lấy chậm hơn thực tế một chút để câu thoại không bị cụt ở cuối clip
RATE = {"Diem": 3.6, "Ngan": 3.2, "Thinh": 3.6, "Bao": 3.8, "BaNoi": 2.9, "Ha": 3.9, "Tu": 4.0, "Loc": 3.1, "CoGai": 3.8}

# bộ đồ = một ảnh tham chiếu trên Flow: mã: (người, tên trên Flow, mô tả)
LOOKS = {
 "D1": ("Diem", "Diễm · Váy đỏ rượu", "a wine-red knee-length fitted dress with elbow-length sleeves, small gold stud earrings, nude heels"),
 "D2": ("Diem", "Diễm · Váy đen quán tầng thượng", "an elegant black sleeveless evening dress, small gold earrings"),
 "D3": ("Diem", "Diễm · Áo len mỏng đi ăn đêm", "a soft beige knit top and jeans, hair loose, light makeup"),
 "D4": ("Diem", "Diễm · Váy lụa ở nhà", "an ivory silk house dress under a thin cardigan, hair loosely pinned up"),
 "N1": ("Ngan", "Bà Ngân · Áo lụa nâu ngày giỗ", "a brown silk blouse with long sleeves, black trousers"),
 "N2": ("Ngan", "Bà Ngân · Đồ bộ ở nhà", "a plain grey-blue cotton house blouse with matching trousers"),
 "T1": ("Thinh", "Ông Thịnh · Sơ mi trắng ngày giỗ", "a crisp white long-sleeved shirt, dark dress trousers, a leather belt"),
 "T2": ("Thinh", "Ông Thịnh · Áo polo đi tiếp khách", "a navy polo shirt with a breast pocket, light trousers, a gold watch"),
 "T3": ("Thinh", "Ông Thịnh · Pyjama", "striped silk pyjamas"),
 "T4": ("Thinh", "Ông Thịnh · Áo lao động", "a faded blue worker's jacket grey with cement dust, old trousers, cloth gloves; thinner now, his hair no longer dyed and going grey"),
 "B1": ("Bao", "Bảo · Áo phông trắng", "a creased white T-shirt and blue jeans"),
 "B2": ("Bao", "Bảo · Sơ mi hoa đi chơi", "a loud open-collar patterned shirt, a thin silver chain, ripped jeans"),
 "B3": ("Bao", "Bảo · Áo bảo hộ bụi xi măng", "a dusty grey work T-shirt and work trousers, forearms and hair powdered with cement dust; leaner and tanned"),
 "BN1": ("BaNoi", "Bà nội · Áo dài nhung tím", "a dark purple velvet áo dài over black silk trousers, a black velvet headband wrapped around her hair, a bamboo cane"),
 "BN2": ("BaNoi", "Bà nội · Áo cánh nâu", "a brown traditional blouse, black trousers, a knitted vest, a bamboo cane"),
 "H1": ("Ha", "Hà · Sơ mi xanh", "a light-blue office shirt with rolled sleeves, dark trousers"),
 "H2": ("Ha", "Hà · Áo phông làm kho", "a grey T-shirt, work trousers, a pen behind her ear"),
 "TU1": ("Tu", "Tú · Áo khoác bóng chày", "a black-and-white baseball jacket over a T-shirt, skinny jeans"),
 "L1": ("Loc", "Ông Lộc · Áo may ô", "a white sleeveless undershirt, a paper fan in his hand"),
}
NOW = {"Diem": "D1", "Ngan": "N1", "Thinh": "T1", "Bao": "B1", "BaNoi": "BN1", "Ha": "H1", "Tu": "TU1", "Loc": "L1"}
FB = {"Diem": "D3", "Ngan": "N2", "Thinh": "T2", "Bao": "B2", "BaNoi": "BN2", "Ha": "H2", "Tu": "TU1", "Loc": "L1"}
PROP_REF = "Đạo cụ · Chiếc vòng vàng có vết móp"
PROP_DESC = "a plain smooth yellow-gold wedding bangle of an old Vietnamese style, no stones and no engraving, with one small dent on its side"

# bối cảnh: mã: (tên ngắn, mô tả, tên ảnh trên Flow, tiếng động, quy ước trái phải)
PLACE = {
 "GATE": ("the side gate and yard", "the side yard of a three-storey Northern Vietnamese shop-house selling building materials: a blue-grey iron side gate between two brick pillars (sheet iron to chest height, open vertical bars above, so both sides see each other), a concrete yard, cement bags stacked under a tin lean-to at the back, an old three-wheeled cargo cycle under a dusty tarpaulin in the far corner, a tiled porch with three steps up to the front door; no signs, no writing anywhere",
          "Bối cảnh · Cổng và sân kho", "sparrows, a distant motorbike, a neighbour's radio far away",
          "The gate is on frame-left, the porch and front door on frame-right. A visitor outside the gate is always on frame-left; the family inside is always on frame-right."),
 "BACK": ("the back yard", "the small back yard of the same shop-house: a pile of building sand under a second-floor balcony, an outdoor washing corner with a tap and basins, a clothesline, a narrow iron back gate onto an alley",
          "Bối cảnh · Sân sau", "a dripping tap, sparrows, a motorbike in the alley", "The back gate is on frame-left; the house wall and balcony on frame-right."),
 "STORE": ("the cement storeroom", "the cement storeroom behind the shop: tall stacks of grey cement bags forming a narrow aisle, a high barred window throwing a shaft of dusty light, a hand trolley",
           "Bối cảnh · Kho xi măng", "muffled voices from the yard, dust settling, a far-off truck", "Thịnh is always on frame-left of the aisle, Bảo on frame-right."),
 "LIVING": ("the living room with the ancestral altar", "the first-floor living room of a well-off Northern Vietnamese family: a tall dark-wood ancestral altar against the back wall with a brass incense burner, candles, fruit and a framed portrait kept soft and unreadable; a carved dark-wood daybed on the left; a long dining table with seven chairs on the right, its head toward the altar; the kitchen doorway at the left end of the back wall, the door to the yard on the far right; cream walls, a tiled floor",
            "Bối cảnh · Phòng khách có bàn thờ", "a wall clock ticking, a ceiling fan, sparrows outside", "The altar is centred on the back wall, the daybed on frame-left, the dining table on frame-right, the door to the yard on the far right."),
 "TABLE": ("the feast table", "the long dining table in the same living room, laid for a memorial feast: a boiled chicken, sticky rice, pork roll, spring rolls, bowls of soup, seven bowls and seven pairs of chopsticks; the altar glowing behind the head of the table",
           "Bối cảnh · Bàn ăn ngày giỗ", "the ceiling fan, a clock ticking, chopsticks and bowls when touched",
           "Seating never changes: Bà nội at the head of the table with her back to the altar; along her left-hand side, in order from her: Diễm, Bảo, Tú; along her right-hand side, in order from her: Thịnh, Ngân, Hà."),
 "TABLE_AM": ("the breakfast table", "the same long dining table on an ordinary morning five weeks earlier: bowls of rice porridge, a teapot and cups, a hard-cover ledger beside one bowl; the altar behind the head of the table",
              "Bối cảnh · Phòng khách có bàn thờ", "spoons on bowls, a kettle, sparrows",
              "Bà nội sits at the head of the table; Thịnh on her right-hand side; Ngân and then Hà on her left-hand side."),
 "KITCHEN": ("the family kitchen", "a clean tiled family kitchen: a tall old wooden dish cupboard, a gas stove with steaming pots, a wooden prep table loaded with trays of feast food, a framed family photograph on the wall with faces kept soft, a doorway to the living room",
             "Bối cảnh · Bếp", "pots simmering, a knife on a board, voices from the next room", "The dish cupboard and its hidden corner are on frame-left, the prep table in the centre, the doorway on frame-right."),
 "ROOM": ("Bảo's bedroom", "a young man's messy second-floor bedroom: an unmade single bed, clothes thrown over a chair, a wardrobe, sneakers on the floor, a window with half-drawn curtains",
          "Bối cảnh · Phòng Bảo", "muffled family voices from downstairs, a fan", "The door and wardrobe are on frame-right, the bed and window on frame-left."),
 "SAFE": ("the safe room", "a small office room behind the shop counter: a waist-high grey steel safe with an electronic keypad, a wooden desk with a lamp and a hard-cover ledger, a small ancestral shelf with a red lamp high on the wall, a dark doorway to the bedroom",
          "Bối cảnh · Phòng két", "the soft beeps of a keypad, a clock ticking, the house asleep", "The safe is on frame-left, the desk in the centre, the doorway on frame-right."),
 "ROOF": ("the rooftop lounge", "an upscale rooftop lounge in a provincial Vietnamese city at dusk: low sofas, small marble tables with candles, string lights, potted palms, the city lights spreading out below",
          "Bối cảnh · Quán tầng thượng", "soft lounge chatter, glasses, wind, no melody", "Thịnh sits on frame-left, Diễm on frame-right."),
 "APT": ("Diễm's apartment", "a small stylish serviced apartment at night: a dressing table with a round mirror, a bed with a pale bedspread, a floor lamp, rain streaking the window",
         "Bối cảnh · Căn hộ của Diễm", "rain on the window, a phone vibrating, distant traffic", "The dressing table is on frame-left, the bed in the centre, the entrance door on frame-right."),
 "STREET": ("the night street-food stall", "a pavement street-food stall at night: low blue plastic tables and stools, a steaming noodle cart, a bare bulb on a wire, motorbikes passing in soft focus",
            "Bối cảnh · Quán ăn đêm vỉa hè", "sizzling, bowls clinking, motorbikes passing", "Bảo sits on frame-left, Diễm on frame-right."),
 "BAR": ("the bar", "a loud small-town bar at night: a long table crowded with glasses and fruit plates, coloured LED light, young men seen only as soft silhouettes",
         "Bối cảnh · Quán bar", "a muffled beat with no melody, cheering, glasses", "Bảo stands on frame-left, Tú sits on frame-right."),
 "PAWN": ("the pawnshop", "a cramped old pawnshop: a glass display counter full of rings and watches, a steel cabinet, a desk lamp, a wall clock without numbers, an iron grille door open to the street; no signs and no writing",
          "Bối cảnh · Tiệm cầm đồ", "an old fan, the street outside, a clock ticking", "Ông Lộc is always behind the counter on frame-right; customers stand in front of it on frame-left."),
}

LOOK = ("A frame from a premium contemporary Vietnamese family drama made for cinema: ARRI Alexa 35, 24 fps, 16:9 full frame, no letterbox. "
        "Real film actors with natural skin and micro-expressions; restrained performances with flashes of dry comedy; motivated natural light, a warm-neutral palette, "
        "fine film grain, shallow depth of field. A prosperous provincial Northern Vietnamese shop-house family, lived-in and real: never CGI, never glossy TV-soap.")
MEMORY = "This is a memory: the image is slightly warmer and softer with a faint haze, but faces stay sharp and real."
AVOID = ("On-screen text, subtitles, captions, labels, logos; readable writing on paper, screens, signs or banknotes; any extra cut or camera angle; rooms or furniture that change; "
         "people changing seat, side of frame, face, hair or clothes; the same person twice; extra people in focus; extra or distorted hands; props that appear, vanish or change colour; "
         "plastic skin; a reference portrait or studio backdrop; any line that is not listed; a narrator; music; Southern or Central Vietnamese accents.")
AVOID_EXT = ("On-screen text, subtitles, captions, labels, logos; readable writing; any cut that is not listed; people changing side, seat, face, hair or clothes; the same person twice; "
             "extra people in focus; extra or distorted hands; props that appear, vanish or change; any line that is not listed; a narrator; music; Southern or Central Vietnamese accents.")
RISKY = re.compile(r"\b(slap\w*|punch\w*|kick\w*|strangl\w*|chok(e|es|ing)\b(?! on| back)|seiz\w*|lunge\w*|attack\w*|fight\w*|weapon|gun|blood\w*|gore|violent|kiss\w*|undress\w*|naked|nude|shirtless|"
                   r"crash\w*|smash\w*|shoot\w*|fist\b|shov\w*|drag\w*|tied|threaten\w*|beat(s|ing|en)?\b|debt\w*|loan\w*|drunk\w*|gambl\w*)\b", re.I)

# cách nói: chú thích trong kịch bản -> chỉ dẫn tiếng Anh
DELIVERY = [("thì thào", "in an urgent whisper"), ("thì thầm", "whispering"), ("khẽ", "very quietly, almost under the breath"), ("nói to", "too loud, stiff"),
            ("ngắt lời", "cutting in calmly"), ("vọng", "calling from another room"), ("với mẹ", "turning to her mother"), ("vào máy", "into the phone, falsely casual"),
            ("qua máy, hoảng", "panicked"), ("qua máy", "curt"), ("một mình", "to herself, flat"), ("thở ra", "relieved, then caught off guard"),
            ("đỡ lời", "jumping in to back him up"), ("khấn", "praying aloud, slow and devout"), ("lẩm bẩm", "muttering"), ("nhanh nhảu", "chirpy, mouth half full"),
            ("chậm rãi", "slow and terrible"), ("quay sang con", "rounding on his son"), ("rụt rè", "timid"), ("ngoài cổng", "shouting from outside the gate"),
            ("lẽo đẽo", "trailing behind, cheerful"), ("thò đầu", "leaning in, bright")]
OFF_NOTES = ("vọng", "ngoài cổng")
PHONE_NOTES = ("qua máy",)


def syllables(text):
    return len([w for w in re.split(r"\s+", re.sub(r"[^\w'À-ỹ\s]", " ", text)) if w.strip("'")])


def speech_secs(who, text):
    return syllables(text) / RATE.get(who, 4.0)
