# -*- coding: utf-8 -*-
"""Ba Mươi Năm Ở Rể — dữ liệu chung: nhân vật, bộ đồ theo tuổi, bối cảnh, ánh sáng, luật."""
import re

TITLE = "Ba Mươi Năm Ở Rể"
NAME = {"Khiem": "Ông Khiêm", "Thuc": "Bà Thục", "Doan": "Cụ Đoan", "Vuong": "Ông Vượng", "Dieu": "Bà Diệu", "Bach": "Bách",
        "BachNho": "Bé Bách", "Chau": "Châu", "Tuong": "Ông Tường", "Chinh": "Cụ Chính", "ThoAnh": "Thợ ảnh"}
ROLE = {"Khiem": "the son-in-law who has lived in his wife's family home for thirty years", "Thuc": "his wife", "Doan": "his mother-in-law, the head of the house",
        "Vuong": "his brother-in-law, the eldest son", "Dieu": "Vượng's wife", "Bach": "Khiêm and Thục's son", "BachNho": "Khiêm and Thục's son as a boy",
        "Chau": "Bách's girlfriend", "Tuong": "Châu's father, a wood-art collector", "Chinh": "Khiêm's father-in-law, an old master carver", "ThoAnh": "the hired photographer"}
FACE = {
 "Khiem": "a thin, slightly stooped 58-year-old Vietnamese village carpenter with short salt-and-pepper hair, a lean weathered face with deep kind lines, quiet patient eyes, a small mole under his left eye, rough hands with a thick callus on the right thumb",
 "Thuc": "a gentle 55-year-old Vietnamese woman with a soft oval face, hair in a low bun with grey strands, warm sad eyes, a small dimple on her right cheek",
 "Doan": "a small, very old 80-year-old Vietnamese woman with white hair in a bun, a deeply wrinkled face, thin pressed lips and sharp proud eyes",
 "Vuong": "a heavy-set 60-year-old Vietnamese businessman with gelled-back dyed black hair, a round fleshy face and a self-important manner that hides nervousness",
 "Dieu": "a plump 57-year-old Vietnamese woman with permed shoulder-length hair, heavy make-up and a sharp, sarcastic face",
 "Bach": "a tall 27-year-old Vietnamese man with neat short black hair, a clean-cut face, his mother's small dimple on the right cheek",
 "BachNho": "an 8-year-old Vietnamese boy with a bowl haircut, a round face and big earnest eyes",
 "Chau": "a gentle 25-year-old Vietnamese woman with long straight black hair and a calm, kind face",
 "Tuong": "a slim 62-year-old Vietnamese gentleman with gold-rimmed glasses, neat grey hair and a thoughtful scholarly face",
 "Chinh": "a gaunt 58-year-old Vietnamese man with thin grey hair, hollow cheeks and proud tired eyes",
 "ThoAnh": "a cheerful 40-year-old Vietnamese photographer with a round face and short hair",
}
VOICE = {
 "Khiem": "man of 58, low soft gentle Northern voice, slow, few words",
 "Thuc": "woman of 55, warm soft Northern voice, steady",
 "Doan": "woman of 80, thin sharp elderly Northern voice, slow and cutting",
 "Vuong": "man of 60, loud booming Northern voice that cracks when he is nervous",
 "Dieu": "woman of 57, shrill quick Northern voice, sarcastic",
 "Bach": "man of 27, clear tense Northern voice",
 "BachNho": "boy of 8, high clear child's Northern voice",
 "Chau": "woman of 25, soft clear Northern voice",
 "Tuong": "man of 62, calm cultured Northern voice, measured",
 "Chinh": "man of 58, weak hoarse Northern voice, slow but firm",
 "ThoAnh": "man of 40, cheerful quick Northern voice",
}
RATE = {"Khiem": 3.2, "Thuc": 3.4, "Doan": 2.9, "Vuong": 3.6, "Dieu": 3.9, "Bach": 3.7, "BachNho": 3.5, "Chau": 3.5, "Tuong": 3.3, "Chinh": 2.8, "ThoAnh": 3.9}

F28 = "a lean 28-year-old Vietnamese man with short thick black hair, a gentle earnest face, quiet patient eyes, a small mole under his left eye, strong rough hands"
F40 = "a lean 40-year-old Vietnamese man with short black hair greying at the temples, a gentle tired face, a small mole under his left eye, rough hands"
T25F = "a pretty 25-year-old Vietnamese woman with a soft oval face, long black hair, bright warm eyes, a small dimple on her right cheek"
D50F = "a stern 50-year-old Vietnamese woman with black hair in a tight bun, thin pressed lips and sharp proud eyes"
D62F = "a stern 62-year-old Vietnamese woman with greying hair in a tight bun, thin pressed lips, sharp proud eyes and the first deep lines on her face"
V30F = "a stocky 30-year-old Vietnamese man with black hair combed back, a round face and a cocky smile"
V41F = "a stocky 41-year-old Vietnamese man with gelled black hair, a round face and a nervous self-important look"
# bộ đồ = một ảnh tham chiếu trên Flow: mã: (người, tên trên Flow, đồ mặc, mặt riêng theo tuổi, giọng riêng theo tuổi)
LOOKS = {
 "K58": ("Khiem", "Ông Khiêm · Sơ mi ngà", "a worn ivory long-sleeved shirt with a frayed collar, sleeves rolled to the forearm, old grey trousers"),
 "K58N": ("Khiem", "Ông Khiêm · Sơ mi ngà, tạp dề", "the same worn ivory long-sleeved shirt with sleeves rolled up, now under a brown canvas carpenter's apron dusted with sawdust, old grey trousers"),
 "K58S": ("Khiem", "Ông Khiêm · Áo thợ mộc", "a faded grey T-shirt under a brown canvas carpenter's apron dusted with sawdust, old trousers"),
 "K28": ("Khiem", "Khiêm 1996 · Áo may ô thợ khắc", "a faded white sleeveless undershirt under a cloth apron, brown work trousers", F28, "man of 28, warm soft Northern voice, a little shy"),
 "K28S": ("Khiem", "Khiêm 1996 · Sơ mi xanh sờn", "a clean but faded pale blue short-sleeved shirt tucked into brown trousers, his best shirt", F28, "man of 28, warm soft Northern voice, a little shy"),
 "K28C": ("Khiem", "Khiêm 1996 · Sơ mi cưới", "a plain white long-sleeved wedding shirt tucked into black trousers", F28, "man of 28, warm soft Northern voice, a little shy"),
 "K40": ("Khiem", "Khiêm tuổi 40 · Áo thợ", "a grey sleeveless undershirt under a dark canvas apron", F40, "man of 40, soft tired Northern voice"),
 "T55": ("Thuc", "Bà Thục · Áo dài lam", "a muted blue áo dài over white trousers"),
 "T55N": ("Thuc", "Bà Thục · Áo bộ ở nhà", "a soft lavender cotton home blouse and matching trousers, hair in a low bun"),
 "T25": ("Thuc", "Thục 1996 · Áo sơ mi hoa", "a small-floral 1990s blouse and dark trousers, hair in a long braid", T25F, "woman of 25, bright warm Northern voice"),
 "T25C": ("Thuc", "Thục 1996 · Áo dài cưới đỏ", "a red wedding áo dài with a simple red khăn vấn headpiece", T25F, "woman of 25, bright warm Northern voice"),
 "D80": ("Doan", "Cụ Đoan · Áo dài nhung đỏ mừng thọ", "a deep red velvet áo dài over black trousers, a black velvet khăn vấn turban"),
 "D80S": ("Doan", "Cụ Đoan · Áo cánh nâu", "a plain brown traditional blouse and black trousers, a bamboo walking stick"),
 "D50": ("Doan", "Cụ Đoan 1996 · Áo dài mận ngày cưới con", "a dark plum áo dài over black trousers, dressed up for her daughter's wedding", D50F, "woman of 50, sharp cold Northern voice"),
 "D62": ("Doan", "Cụ Đoan tuổi 62 · Áo cánh tím than", "a dark navy-purple traditional blouse and black trousers", D62F, "woman of 62, sharp cold Northern voice"),
 "V60": ("Vuong", "Ông Vượng · Comple xám", "a grey business suit with a shiny tie"),
 "V60S": ("Vuong", "Ông Vượng · Sơ mi xắn tay", "a white shirt with rolled sleeves under a new stiff carpenter's apron"),
 "V30": ("Vuong", "Vượng 1996 · Sơ mi cà vạt", "a white short-sleeved shirt with a dark tie, tucked into dark trousers, dressed up for his sister's wedding", V30F, "man of 30, loud cocky Northern voice"),
 "V41": ("Vuong", "Vượng tuổi 41 · Sơ mi trắng", "a white long-sleeved shirt and dark trousers, a gold watch", V41F, "man of 41, loud Northern voice, nervous"),
 "DI57": ("Dieu", "Bà Diệu · Áo dài hoa", "a loud bright floral áo dài, a jade bangle and gold earrings"),
 "B27": ("Bach", "Bách · Sơ mi trắng", "a crisp white shirt and dark slacks"),
 "B27S": ("Bach", "Bách · Áo phông tạp dề", "a grey T-shirt under a new carpenter's apron"),
 "B8": ("BachNho", "Bé Bách 2007 · Áo phông vàng", "a yellow T-shirt and blue shorts"),
 "C25": ("Chau", "Châu · Áo dài hồng phấn", "a pale pink áo dài"),
 "TG62": ("Tuong", "Ông Tường · Vest nâu", "a brown tweed jacket over a cream shirt"),
 "CC58": ("Chinh", "Cụ Chính 1996 · Áo cánh trắng", "a plain white traditional shirt, a thin blanket over his legs"),
 "TA40": ("ThoAnh", "Thợ ảnh · Áo gile", "a khaki multi-pocket photographer's vest, a camera on a strap"),
}
NOW = {"Khiem": "K58", "Thuc": "T55", "Doan": "D80", "Vuong": "V60", "Dieu": "DI57", "Bach": "B27", "Chau": "C25", "Tuong": "TG62", "ThoAnh": "TA40"}
FB = {}
# mô tả ngắn cho cảnh đông người (từ 5 người trở lên) để lệnh không quá dài
SHORT = {
 "Khiem": "thin, slightly stooped man of 58, salt-and-pepper hair, a small mole under his left eye",
 "Thuc": "gentle woman of 55, grey-streaked low bun, a small dimple on her right cheek",
 "Doan": "tiny woman of 80, white hair in a bun, sharp proud eyes",
 "Vuong": "heavy-set man of 60, gelled-back dyed black hair, round fleshy face",
 "Dieu": "plump woman of 57, permed shoulder-length hair, heavy make-up",
 "Bach": "tall young man of 27, neat short black hair, a small dimple on his right cheek",
 "Chau": "young woman of 25, long straight black hair, calm kind face",
 "Tuong": "slim man of 62, gold-rimmed glasses, neat grey hair",
 "ThoAnh": "cheerful man of 40, short hair",
}
INIT = {"Vuong": "a big gold watch on his left wrist"}
PROPS = {
 "panel": ("Đạo cụ · Bức Bách Hạc", "the big carved panel: one hundred flying cranes among carved clouds in dark wood; hidden under the wing of the last crane is one tiny carved stork, smaller than a grain of rice, turning its head back toward a nest on a branch; no writing anywhere"),
 "stork": ("Đạo cụ · Bức gỗ con cò nhỏ", "a palm-sized carved wooden piece showing one small stork turning its head back toward a nest; no writing"),
}

# bối cảnh: mã: (tên ngắn, mô tả, tên ảnh trên Flow, tiếng động, quy ước trái phải)
PLACE = {
 "HALL": ("the main hall", "the main hall of an old wood-carving family's house in a Vietnamese wood-carving village: a tall dark carved ancestral altar against the back wall with candles, an incense burner and a framed portrait of an old man kept soft and unreadable; a tall wooden stand to the left of the altar for a big carved panel; a polished wooden daybed (sập) on the left; a carved tea cabinet on the right; the kitchen doorway at the right end of the back wall; the front door to the yard; a tiled floor; red birthday decorations without any writing",
         "Bối cảnh · Gian thờ nhà cụ Đoan", "a wall clock ticking, sparrows outside, a radio far away in the village",
         "The altar is centred on the back wall with the big panel stand to its left; the daybed on frame-left; the tea cabinet and the kitchen doorway on frame-right."),
 "MEAL": ("the main hall at lunch", "the same main hall laid for the birthday lunch: the upper tray of dishes on a low round table in the middle of the hall; the lower tray on a straw mat on the floor right beside the kitchen doorway; the altar glowing behind",
          "Bối cảnh · Gian thờ nhà cụ Đoan", "bowls and chopsticks, a wall clock, voices in the yard",
          "The upper tray is in the centre: cụ Đoan sits at its head with her back to the altar, the guests around it. The lower tray is on frame-right on the floor by the kitchen doorway."),
 "EAT": ("the main hall at an ordinary meal", "the same main hall at an ordinary family meal: the upper tray of simple dishes on a low round table in the middle of the hall; the small lower tray on a straw mat on the floor right beside the kitchen doorway; the altar behind",
         "Bối cảnh · Gian thờ nhà cụ Đoan", "bowls and chopsticks, a wall clock, rain dripping from the eaves",
         "The upper tray is in the centre with the altar behind it. The lower tray is on frame-right on the floor by the kitchen doorway."),
 "BACK": ("the back yard", "the back yard of the house: a woodpile of rough timber logs and planks under a tin roof, a chopping block, a longan tree, the back door of the house, the side door of the carpentry workshop",
          "Bối cảnh · Sân sau và đống gỗ", "chickens, sparrows, a saw far away in the village", "The house back door is on frame-right, the woodpile on frame-left, the workshop door at the back."),
 "GATE": ("the front gate", "the front gate of the house: a low green iron gate between two plastered pillars, a narrow village lane outside, a red birthday awning over the front yard, potted ornamental plants",
          "Bối cảnh · Cổng nhà", "a car engine idling, sparrows, a radio", "The lane is on frame-left outside the gate; the yard and the house on frame-right."),
 "SHOP": ("the carpentry workshop", "the family's carpentry workshop behind the house: a long scarred workbench with chisels and mallets laid out in rows, half-carved wooden panels and planks leaning on the walls, sawdust on the floor and floating in the air, one hanging bulb, a small window on the left wall, a wooden door",
          "Bối cảnh · Xưởng mộc sau nhà", "chisels tapping, a mallet, sawdust settling, a rooster far away", "The workbench runs along the back wall; the door on frame-right; the small window on frame-left."),
 "POND": ("the pond", "a small pond behind the house: still green water, a longan tree with a thick low trunk at the edge, banana plants, a brick path",
          "Bối cảnh · Bờ ao sau nhà", "water lapping, insects, a distant motorbike", "The pond is on frame-left, the tree trunk on frame-right."),
 "SHOP96": ("Khiêm's old workshop", "a poor young carver's tiny workshop in a neighbouring village in 1996: a low tiled roof, an earthen floor, one small workbench, a half-carved bird panel, an oil lamp, a doorway of bamboo",
            "Bối cảnh · Xưởng nhỏ của Khiêm 1996", "a chisel tapping, chickens, wind in bamboo", "The workbench is on frame-left, the doorway on frame-right."),
 "ROOM96": ("cụ Chính's bedroom", "a dim bedroom in 1996: a dark wooden bed with a mosquito net tied up, pillows, an oil lamp on a small table, a wooden door",
            "Bối cảnh · Buồng cụ Chính 1996", "an oil lamp hissing, crickets outside", "The bed is on frame-left, the door on frame-right."),
 "WED96": ("the wedding yard", "the front yard of the same house in 1996 at a simple village wedding: a blue-and-white striped awning, low tables with feast trays, red paper decorations without writing, the kitchen doorway on one side",
           "Bối cảnh · Sân cưới 1996", "village chatter, bowls, a cassette player far away without a clear melody", "The main tables are in the centre; the small lower tray is on a mat on frame-right by the kitchen doorway."),
}
LT = dict(
 am7="7 a.m.: soft morning daylight through the front door, incense haze, warm candlelight on the altar",
 am10="mid-morning: bright soft daylight through the doors, incense haze",
 noon="around noon: bright daylight bouncing in from the yard, warm",
 pm1="early afternoon: warm daylight through the doors, slow dust in the light",
 pm3="mid-afternoon: warm low sun slanting across the tiled floor",
 pm5="late afternoon: golden light through the front door",
 yard_am="early morning: cool soft daylight, a little mist in the trees",
 yard_pm="afternoon: dappled sun through the longan leaves",
 ws_day="daytime: daylight through the small window and the open door, sawdust glowing in the beam",
 ws_night="night: one hanging bulb over the workbench, the rest of the room in shadow",
 ws_morn="early morning: pale gold sun through the small window, sawdust glowing",
 y1996="late afternoon in 1996: warm dusty light through the doorway",
 n1996="night in 1996: one oil lamp, deep shadows",
 w1996="a bright day in 1996, warm and slightly faded",
 d2007="daytime in 2007: soft daylight, slightly faded colours",
 n2009="a rainy night in 2009: one small lamp on the altar, rain sound outside",
)
LOOK = ("A frame from a premium contemporary Vietnamese family drama made for cinema: ARRI Alexa 35, 24 fps, 16:9 full frame, no letterbox. "
        "Real film actors with natural skin and micro-expressions; restrained, heartfelt performances; motivated natural light, warm wood tones, "
        "fine film grain, shallow depth of field. A traditional wood-carving family in a Vietnamese craft village, lived-in and real: never CGI, never glossy TV-soap.")
MEMORY = "This is a memory from years ago: the image is slightly warmer and softer with a faint haze and the colours of that era, but faces stay sharp and real."
AVOID = ("On-screen text, subtitles, captions, labels, logos; readable writing on paper, letters, certificates, screens or signs; any extra cut or camera angle; rooms or furniture that change; "
         "people changing seat, side of frame, face, hair or clothes; the same person twice; extra people in focus; extra or distorted hands; props that appear, vanish or change; "
         "plastic skin; burned-in captions; never flash or cut to an attached reference portrait or a plain grey studio backdrop at the start or end; any line that is not listed; a narrator; music; real place names or famous landmarks; Southern or Central Vietnamese accents.")
AVOID_EXT = ("On-screen text, subtitles, burned-in captions, labels, logos; readable writing; never flash or cut to an attached reference portrait or a plain grey studio backdrop; any cut that is not listed; people changing side, seat, face, hair or clothes; the same person twice; "
             "extra people in focus; extra or distorted hands; props that appear, vanish or change; any line that is not listed; a narrator; music; real place names or famous landmarks; Southern or Central Vietnamese accents.")
RISKY = re.compile(r"\b(slap\w*|punch\w*|kick\w*|strangl\w*|seiz\w*|lunge\w*|attack\w*|fight\w*|weapon|gun|blood\w*|gore|violent|kiss\w*|undress\w*|naked|nude|shirtless|"
                   r"crash\w*|smash\w*|shoot\w*|fist\b|shov\w*|drag\w*|tied|threaten\w*|beat(s|ing|en)?\b|debt\w*|loan\w*|drunk\w*|gambl\w*|corpse|dead body|dying)\b", re.I)
DELIVERY = [("khẽ", "very quietly"), ("một mình", "to herself, barely audible"), ("đọc thư", "reading a letter aloud, voice trembling"), ("vọng", "calling from another room")]
OFF_NOTES = ("vọng",)
PHONE_NOTES = ()
QUOTE_OK = ()
ACCENT = "natural Northern Vietnamese accent"
# Tên trên Google Flow: mỗi bộ đồ là một Nhân vật (Characters) trên Flow; bối cảnh và đạo cụ là ảnh đã đặt tên trong dự án
FLOW_CHAR = {"K58": "Khiem", "K58N": "KhiemTapDe", "K58S": "KhiemTho", "K28": "Khiem28", "K28S": "Khiem28AoXanh", "K28C": "Khiem28Cuoi", "K40": "Khiem40",
             "T55": "Thuc", "T55N": "ThucNha", "T25": "Thuc25", "T25C": "Thuc25Cuoi", "D80": "Doan", "D80S": "DoanNau", "D50": "Doan50", "D62": "Doan62",
             "V60": "Vuong", "V60S": "VuongTapDe", "V30": "Vuong30", "V41": "Vuong41", "DI57": "Dieu", "B27": "Bach", "B27S": "BachTapDe", "B8": "BeBach",
             "C25": "Chau", "TG62": "Tuong", "CC58": "Chinh", "TA40": "ThoAnh"}
FLOW_SET = {"HALL": "CanhGianTho", "MEAL": "CanhGianTho", "EAT": "CanhGianTho", "BACK": "CanhSanSau", "GATE": "CanhCongNha", "SHOP": "CanhXuongMoc",
            "POND": "CanhBoAo", "SHOP96": "CanhXuongNhoKhiem1996", "ROOM96": "CanhBuongCuChinh1996", "WED96": "CanhSanCuoi1996"}
SOLO_LOOK = ("Premium Vietnamese family drama for cinema: real actors with natural skin and micro-expressions, restrained heartfelt performances, motivated natural light, "
             "warm wood tones, fine film grain, shallow depth of field, 24 fps, 16:9 full frame, no letterbox; never CGI, never glossy TV-soap.")
SOLO_MEMORY = "This is a memory from years ago: slightly warmer, softer image with a faint haze and the colours of that era; faces stay sharp and real."
SOLO_AVOID = ("on-screen text, subtitles, captions, readable writing, name tags or @labels, logos; any cut or second camera angle; rooms or furniture that change; people changing side, face, hair or clothes; "
              "extra people in focus; the same person twice; distorted hands; props that appear or vanish; a flash of a reference image or grey studio backdrop; "
              "any line that is not listed; a narrator; music; real place names or landmarks; Southern or Central Vietnamese accents.")
SOLO_AVOID_P = SOLO_AVOID.replace('Southern or Central', 'film crew equipment such as light stands, booms or crew members (only the photographer\'s own camera may appear); Southern or Central')
SOLO_AVOID = SOLO_AVOID.replace('Southern or Central', 'any filming equipment in the scene: no film camera, tripod, light stand, boom microphone or crew; Southern or Central')
FLOW_PROP = {"panel": "DaoCuBachHac", "stork": "DaoCuConCo"}
# Không dùng địa danh cụ thể: audit.py chặn mọi tên dưới đây trong kịch bản và lệnh Flow
PLACE_NAMES = re.compile(r"(?<!\w)(Hà Nội|Ha Noi|Hanoi|Sài Gòn|Saigon|Hồ Chí Minh|Ho Chi Minh|Huế|Hue\b|Đà Nẵng|Da Nang|Hải Phòng|Hai Phong|Bắc Ninh|Bac Ninh|Nam Định|Nam Dinh|"
                         r"Hà Tây|Thái Bình|Ninh Bình|Hưng Yên|Hội An|Hoi An|Cần Thơ|Can Tho|Đồng Kỵ|Dong Ky|Phù Khê|Chàng Sơn|Kim Bồng|Sơn Đồng|La Xuyên|Bát Tràng|Vạn Phúc|"
                         r"Hoàn Kiếm|Hồ Gươm|Tây Hồ|Mekong|Red River|sông Hồng)(?!\w)", re.I)


def syllables(text):
    return len([w for w in re.split(r"\s+", re.sub(r"[^\w'À-ỹ\s]", " ", text)) if w.strip("'")])


def speech_secs(who, text):
    return syllables(text) / RATE.get(who, 3.5)
