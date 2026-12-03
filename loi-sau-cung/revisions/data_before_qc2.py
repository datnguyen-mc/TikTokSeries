# -*- coding: utf-8 -*-
"""Dữ liệu phim Lời Sau Cùng — BẢN 2 (~30 phút, 28 cảnh). Nguồn duy nhất: sửa ở đây và canh_a/b/c.py
rồi chạy build.py để sinh KICH_BAN_CHI_TIET.md, NHAN_VAT_FLOW.md, SHOTS.md, kich-ban/, film/cXX/*.txt, film/shots.json.
make_spec.py sinh spec tạo nhân vật trên Flow (Chân dung + Cơ thể)."""
import os

TITLE = "Lời Sau Cùng"

BARE = "no rings on any finger, no wristwatch, no glasses, no earrings or other jewellery"
TIN_FACE = ("a Vietnamese man with a long angular face, high cheekbones, thick straight black eyebrows, bright quick single-lidded dark eyes, "
            "a straight nose and thin lips that he presses together when he thinks, thick black hair")
THU_FACE = ("a slender Vietnamese woman with an oval face, a high straight nose, straight dark eyebrows and serious attentive dark eyes; "
            "she rarely smiles, but her smile lights up her whole face")
ME_FACE = ("a small, straight-backed Vietnamese woman with a round gentle face, single-lidded eyes with deep laugh lines at the corners, "
           "a calm closed mouth and thin work-worn hands with large knuckles")
TUAN_FACE = "a chubby round-faced Vietnamese man with full cheeks, small eyes that disappear when he laughs and thick unruly black hair"

# ---------------------------------------------------------------- người: khuôn mặt + giọng (mỗi chặng tuổi một tag)
PEOPLE = {
    "Tin19": dict(name="Tín", role="the protagonist as a young man, an IT student who started a small online-payment start-up",
        face=TIN_FACE + "; about 20 years old, slim, tanned skin, short black hair parted on the side, a boyish open grin",
        voice="young man of 20, quick eager Northern Vietnamese voice"),
    "Tin35": dict(name="Tín", role="the protagonist at 35, the founder of a fast-growing payment company",
        face=TIN_FACE + "; 35 years old, a fuller face and smoother lighter skin than in his youth, neatly combed short black hair, the confident easy smile of a successful businessman",
        voice="man of 35, warm confident Northern Vietnamese voice with a showman's pauses"),
    "Tin42": dict(name="Tín", role="the protagonist at 42, the famous chairman of Tín Group",
        face=TIN_FACE + "; 42 years old, a fleshier face with a slightly heavy jaw, glossy black hair swept back with gel, a slow self-assured half-smile, faint shadows under the eyes",
        voice="man of 42, smooth slow assured Northern Vietnamese voice"),
    "Tin46": dict(name="Tín", role="the protagonist at 46, a fallen chairman standing trial",
        face=TIN_FACE + "; 46 years old, gaunt with prominent cheekbones and hollow cheeks, hair cropped very short and flecked with grey, several days of grey-black stubble, deep calm tired eyes",
        voice="man of 46, low quiet slightly hoarse Northern Vietnamese voice, short plain words"),
    "Thu22": dict(name="Thu", role="an accounting student who becomes the start-up's bookkeeper and later Tín's wife",
        face=THU_FACE + "; 22 years old, long straight black hair tied in a low ponytail, no makeup",
        voice="young woman of 22, low precise calm Northern Vietnamese voice, few words"),
    "Thu36": dict(name="Thu", role="Tín's wife, the chief accountant of his company",
        face=THU_FACE + "; 36 years old, shoulder-length black hair, light natural makeup",
        voice="woman of 36, low precise calm Northern Vietnamese voice, never raised"),
    "Thu44": dict(name="Thu", role="Tín's wife at 44",
        face=THU_FACE + "; 44 years old, black hair in a low bun with a few grey strands, a thinner face, faint shadows under the eyes, no makeup",
        voice="woman of 44, low steady Northern Vietnamese voice, never raised"),
    "Me46": dict(name="Bà Lành", role="Tín's mother, a widow who sells sticky rice under a tree at the mouth of the alley",
        face=ME_FACE + "; 46 to 50 years old, sun-browned skin, black hair pulled back in a low bun",
        voice="woman of 47, slow soft old-Hanoi voice, few words, never raised"),
    "Me63": dict(name="Bà Lành", role="Tín's mother at 63, still selling sticky rice",
        face=ME_FACE + "; 63 years old, salt-and-pepper hair pulled back in a low bun, more wrinkles",
        voice="woman of 63, slow soft old-Hanoi voice, few words, never raised"),
    "Me72": dict(name="Bà Lành", role="Tín's mother at 72",
        face=ME_FACE + "; 72 years old, snow-white hair pulled back in a low bun, slightly stooped, deep wrinkles, soft tired eyes",
        voice="woman of 72, thin soft old-Hanoi voice"),
    "Tuan22": dict(name="Tuấn", role="Tín's best friend and co-founder, a programmer",
        face=TUAN_FACE + "; about 22 years old",
        voice="young man of 22, cheerful loud fast Northern Vietnamese voice, always joking"),
    "Tuan35": dict(name="Tuấn", role="Tín's co-founder and head of engineering",
        face=TUAN_FACE + "; 35 years old, a neatly trimmed short full beard along the jaw",
        voice="man of 35, Northern Vietnamese voice, serious and quiet now"),
    "An20": dict(name="An", role="Tín and Thu's daughter, a university student",
        face="a tall slender Vietnamese woman of about 20 with long black hair in a low ponytail, thick straight dark eyebrows and bright single-lidded eyes like her father's, a clear serious face, no makeup",
        voice="young woman of 20, soft clear direct Northern Vietnamese voice"),
    "Kha": dict(name="Kha", role="a charismatic self-styled investment 'master' who runs an investment academy",
        face="a handsome 52-year-old Vietnamese man with glossy salt-and-pepper hair slicked straight back, a smooth rosy complexion, a gentle teacherly smile and calm hooded eyes",
        voice="man of 52, deep warm slow Northern Vietnamese voice, like a preacher"),
    "Lam": dict(name="Lâm", role="a young crypto entrepreneur",
        face="a tall thin 28-year-old Vietnamese man with ash-brown dyed hair in an undercut, restless feverishly bright eyes and a quick grin",
        voice="man of 28, very fast excited Northern Vietnamese voice"),
    "CoHanh": dict(name="Cô Hạnh", role="a retired literature teacher from a small town",
        face="a small 66-year-old Vietnamese woman with short softly permed white hair, a straight back like a teacher in front of a class, gentle but firm eyes and pressed lips",
        voice="woman of 66, clear precise schoolteacher's Northern Vietnamese voice, every word distinct"),
    "Khoa": dict(name="Khoa", role="Cô Hạnh's grandson",
        face="a thin Vietnamese young man of about 20 with short black hair, a gentle face and a shy smile like his grandmother's",
        voice="young man of 20, soft polite Northern Vietnamese voice"),
    "LuatSu": dict(name="Luật sư Quang", role="Tín's defence lawyer",
        face="a calm 58-year-old Vietnamese man with grey temples, a lined thoughtful face and steady eyes",
        voice="man of 58, calm measured Northern Vietnamese voice"),
    "BaHai": dict(name="Bà Hai", role="an old neighbour in the alley",
        face="a small 70-year-old Vietnamese woman with short permed white hair and a kind wrinkled face",
        voice="woman of 70, warm husky old-Hanoi voice"),
    "Mai": dict(name="Mai", role="a young woman pitching her sticky-rice delivery business on a TV show",
        face="a 23-year-old Vietnamese woman with a round earnest face and her hair tied back neatly, no makeup",
        voice="young woman of 23, nervous shaky Northern Vietnamese voice"),
    "OngTu": dict(name="Ông Tư", role="a motorbike-taxi driver from the alley",
        face="a thin 60-year-old Vietnamese man with a weathered brown face and grey stubble",
        voice="man of 60, gruff friendly Northern Vietnamese voice"),
    # người có mặt trong khung nhưng không gắn ảnh
    "BaoVe": dict(name="Bảo vệ", role="a building security guard", face="a young man", text_only=True,
        outfit_text="a plain black uniform with no badge, no logo and no writing; seen mostly from the side",
        voice="man of 30, polite firm Northern Vietnamese voice"),
    "CanBo": dict(name="Cán bộ điều tra", role="the lead plain-clothes investigator", face="a man in his forties whose face stays in shadow", text_only=True,
        outfit_text="a plain dark jacket over a white shirt, no badge, no insignia; seen from behind or at the shoulder",
        voice="man of 40, calm formal Northern Vietnamese voice"),
    "NhaSX": dict(name="Nhà sản xuất", role="the TV show producer", face="a man seen only from behind", text_only=True,
        outfit_text="a black T-shirt and a headset; seen only from behind",
        voice="man of 30, hurried Northern Vietnamese voice"),
    # giọng ngoài khung (không bao giờ thấy mặt)
    "ChuToa": dict(name="Chủ tọa", role="the presiding judge", face="", voice="man of 55, dry formal Northern Vietnamese voice", offscreen=True),
    "KSV": dict(name="Kiểm sát viên", role="the prosecutor", face="", voice="woman of 45, firm formal Northern Vietnamese voice", offscreen=True),
    "ChuNha": dict(name="Chủ nhà", role="the angry landlord behind the closed door", face="", voice="man of 50, loud angry Northern Vietnamese voice", offscreen=True),
    "NhaDauTu": dict(name="Nhà đầu tư", role="an investor on a video call heard through the laptop speaker", face="", voice="man of 45, cold polite Northern Vietnamese voice, slightly tinny through a laptop speaker", offscreen=True),
    "MC": dict(name="MC", role="the TV host", face="", voice="man of 35, bright TV-host Northern Vietnamese voice", offscreen=True),
    "NDT1": dict(name="Nhà đầu tư 1", role="another investor on the TV panel, out of frame", face="", voice="man of 50, sceptical Northern Vietnamese voice", offscreen=True),
    "NDT2": dict(name="Nhà đầu tư 2", role="another investor on the TV panel, out of frame", face="", voice="woman of 40, cool Northern Vietnamese voice", offscreen=True),
    "Fan": dict(name="Người qua đường", role="a young man shouting from across the street, out of frame", face="", voice="young man of 25, cheerful shouting Northern Vietnamese voice", offscreen=True),
    "TV": dict(name="Tivi", role="the voice of Tín on the old TV set, from a show recorded years ago", face="", voice="man of 35, warm confident voice slightly muffled through an old TV speaker", offscreen=True),
}

# ---------------------------------------------------------------- bộ đồ = nhân vật trên Flow
# code: (người, tên trên Flow, bộ đồ, cảnh dùng, ghi chú, True = bộ gốc / mã bộ để gắn ảnh khi tạo)
OUTFITS = {
    "T1a": ("Tin19", "Tín 19 · Áo len xám", "a plain ash-grey knitted turtleneck sweater, dark cotton trousers, a moss-green canvas satchel with no logo worn across the body, " + BARE, "02, 03", "Năm 0: rạng sáng bên gánh xôi; tối trên gác", True),
    "T1b": ("Tin19", "Tín 22 · Sơ mi ca rô", "a blue-and-white checked cotton shirt with the sleeves rolled up to the elbows, beige khaki trousers, " + BARE, "04, 05, 06, 08", "Năm 3: phòng trọ, khởi nghiệp", "T1a"),
    "T1c": ("Tin19", "Tín 23 · Vest cưới", "a borrowed light-grey suit a little too big for him, a white shirt, no tie, " + BARE, "07", "Năm 4: cỗ cưới", "T1a"),
    "T2a": ("Tin35", "Tín 35 · Sơ mi xanh nhạt", "a light-blue dress shirt with the sleeves rolled to the forearms, dark grey trousers, " + BARE, "08, 11, 12", "Năm 13–18: văn phòng, bữa cơm", "T1a"),
    "T2b": ("Tin35", "Tín 35 · Vest xanh đen", "a navy-blue suit, a white shirt open at the collar, no tie, " + BARE, "09, 10", "Năm 17: lên truyền hình, nổi tiếng", "T2a"),
    "T3a": ("Tin42", "Tín 42 · Vest may đo", "a tailored dark navy suit, a crisp white shirt, no tie, polished black shoes, " + BARE, "13, 15, 16, 18, 21", "Năm 20–24: đỉnh cao", "T2a"),
    "T3b": ("Tin42", "Tín 42 · Sơ mi trắng mở cổ", "a white dress shirt with the collar open and the sleeves rolled up, dark navy suit trousers, no jacket, hair slightly dishevelled, " + BARE, "19, 20, 23", "Đêm mất ngủ; sáng bị bắt", "T3a"),
    "T4a": ("Tin46", "Tín 46 · Sơ mi trắng ra tòa", "an old white long-sleeved cotton shirt buttoned all the way up to the collar, plain black trousers, black shoes, " + BARE, "01, 14, 22, 27, 28", "Phiên tòa, xe dẫn giải", "T3a"),
    "T4b": ("Tin46", "Tín 46 · Áo trại", "a plain loose grey-blue detention uniform shirt and trousers with no number, no badge and no writing, " + BARE, "25, 28", "Trại tạm giam, buồng giam", "T4a"),
    "H1a": ("Thu22", "Thu 22 · Sơ mi trắng cardigan", "a plain white blouse under a soft grey knitted cardigan, black trousers, a grey cloth shoulder bag, " + BARE, "05, 06, 08", "Năm 3–4", True),
    "H1b": ("Thu22", "Thu 23 · Áo dài đỏ", "a plain red silk áo dài with no pattern and white trousers, hair in a neat low bun, " + BARE, "07", "Cỗ cưới", "H1a"),
    "H2a": ("Thu36", "Thu 36 · Sơ mi kem", "a cream silk blouse, beige tailored trousers, " + BARE, "08, 10, 12, 13, 15", "Năm 13–21: kế toán trưởng", "H1a"),
    "H3a": ("Thu44", "Thu 44 · Len cổ lọ xám", "a dark-grey knitted turtleneck sweater, black trousers, " + BARE, "01, 14, 18, 23, 27", "Năm 23–27", "H2a"),
    "M1a": ("Me46", "Mẹ 46 · Áo bông nâu", "a brown quilted cotton-padded winter jacket, a dark-red knitted scarf, loose black trousers, black cloth shoes, " + BARE, "02, 03, 06", "Năm 0–3", True),
    "M1b": ("Me46", "Mẹ 50 · Áo dài nhung nâu", "a plain dark-brown velvet áo dài with black trousers, hair in a neat low bun, " + BARE, "07", "Cỗ cưới", "M1a"),
    "M2a": ("Me63", "Mẹ 63 · Áo cánh nâu", "a light-brown traditional cotton blouse with fabric buttons, loose black trousers, " + BARE, "12", "Năm 18", "M1a"),
    "M3a": ("Me72", "Mẹ 72 · Áo bông nâu cũ", "an old faded brown quilted cotton-padded jacket, a grey knitted scarf, loose black trousers, black cloth shoes, " + BARE, "01, 14, 22, 24, 26, 27, 28", "Năm 25–27", "M2a"),
    "U1a": ("Tuan22", "Tuấn 22 · Áo phông xanh lá", "a faded plain green T-shirt with no print, knee-length shorts, rubber flip-flops, " + BARE, "04, 05, 06, 08", "Năm 3–4", True),
    "U1b": ("Tuan22", "Tuấn 23 · Sơ mi trắng chật", "a slightly too-tight white dress shirt, black trousers, " + BARE, "07", "Cỗ cưới", "U1a"),
    "U2a": ("Tuan35", "Tuấn 35 · Polo xanh rêu", "a plain moss-green polo shirt, dark trousers, a dark-blue lanyard with a plain white card with nothing printed on it, " + BARE, "11", "Năm 17", "U1a"),
    "A1b": ("An20", "An 20 · Hoodie xám", "a plain grey hoodie with no print, dark jeans, white sneakers with no logo, " + BARE, "01, 19, 23, 25, 27", "Năm 23–27", True),
    "K1a": ("Kha", "Kha · Vest nhung đỏ rượu", "a wine-red velvet suit, a black shirt, a string of dark wooden prayer beads around his RIGHT wrist, no rings, no wristwatch, no glasses", "13, 15, 20", "Chuỗi hạt luôn ở cổ tay phải", True),
    "L1": ("Lam", "Lâm · Hoodie đen", "a plain black hoodie with no print, black jeans, white sneakers with no logo, " + BARE, "16", "", True),
    "C1b": ("CoHanh", "Cô Hạnh · Áo len be", "a beige knitted cardigan over a pale-violet blouse with tiny flowers, black trousers, " + BARE, "01, 14, 17, 21, 26, 27", "", True),
    "N1a": ("Khoa", "Khoa 18 · Áo phông trắng", "a plain white T-shirt with no print, grey shorts, " + BARE, "17", "Năm 22", True),
    "N1b": ("Khoa", "Khoa 21 · Áo giao hàng cam", "a plain orange delivery-rider jacket with no logo and no writing, jeans, " + BARE, "21, 26", "Năm 24–26", "N1a"),
    "S1": ("LuatSu", "Luật sư Quang · Vest đen", "a black suit, a white shirt, a dark tie, carrying a brown leather briefcase, " + BARE, "22, 25", "", True),
    "B1a": ("BaHai", "Bà Hai · Áo len đỏ đô", "a burgundy knitted cardigan, black trousers, leaning on a wooden walking stick, " + BARE, "24", "", True),
    "I1": ("Mai", "Mai · Tạp dề nâu", "a white shirt under a plain brown apron with no writing, black trousers, " + BARE, "09", "", True),
    "O1": ("OngTu", "Ông Tư · Mũ len", "a brown knitted beanie, an old khaki jacket, dark trousers, " + BARE, "02", "", True),
}

# bộ đồ lớn tuổi hơn: tạo từ ảnh bộ gốc, giữ nguyên xương mặt
_KEEP = "keep exactly the same bone structure, face shape, eyebrows, eyes, nose and mouth, "
AGE_EDIT = {
    "T2a": "The same person as the attached character, 13 years later: " + _KEEP + "but now 35 years old, a fuller face and smoother lighter skin, neatly combed short black hair, the confident easy smile of a successful businessman.",
    "T3a": "The same person as the attached character, 7 years later: " + _KEEP + "but now 42 years old, a fleshier face with a slightly heavy jaw, glossy black hair swept back with gel, a slow self-assured half-smile, faint shadows under the eyes.",
    "T4a": "The same person as the attached character, 4 years later after a long time in detention: " + _KEEP + "but now 46 years old, much thinner and gaunt with prominent cheekbones and hollow cheeks, hair cropped very short and flecked with grey, several days of grey-black stubble, deep calm tired eyes.",
    "H2a": "The same person as the attached character, 14 years later: " + _KEEP + "but now 36 years old, shoulder-length black hair, light natural makeup, a composed professional look.",
    "H3a": "The same person as the attached character, 8 years later: " + _KEEP + "but now 44 years old, black hair in a low bun with a few grey strands, a thinner face, faint shadows under the eyes, no makeup.",
    "M2a": "The same person as the attached character, 16 years later: " + _KEEP + "but now 63 years old, salt-and-pepper hair pulled back in a low bun, more wrinkles.",
    "M3a": "The same person as the attached character, 9 years later: " + _KEEP + "but now 72 years old, snow-white hair pulled back in a low bun, slightly stooped, deep wrinkles, soft tired eyes.",
    "U2a": "The same person as the attached character, 13 years later: " + _KEEP + "but now 35 years old, still chubby, with a neatly trimmed short full beard along the jaw.",
    "N1b": "The same person as the attached character, 3 years later: " + _KEEP + "but now about 21 years old, sun-tanned skin, a little thinner, tired eyes.",
}

# ---------------------------------------------------------------- bối cảnh
_MEM = " Warm memory palette: soft tungsten light, gentle contrast, a little more film grain."
_NOW = " Present day: neutral, still, clean light."
_TOA = ("A Vietnamese courtroom: a high ceiling, tall windows, two banks of long dark-wood benches on either side of a central aisle, a waist-high dark-wood defendant's stand "
        "(a small three-sided wooden rail enclosure) in the middle of the room facing forward, a low wooden witness stand to its right; the judges' bench far ahead is always out of frame or "
        "completely out of focus; the walls are plain pale cream and completely bare. No emblem, no flag, no portrait, no banner, no sign and no readable text anywhere; the few people on the benches are "
        "civilians in plain everyday clothes; there are no police officers, guards or soldiers and no uniforms anywhere in the room.")
_KINH = ("A large glass-walled chairman's office on a high floor of a modern tower: a dark wooden desk, a tall black leather chair, a desk phone, a black wooden shelf behind the desk "
         "holding a square glass display case, floor-to-ceiling windows on the RIGHT side of the room with the city skyline, a sliding glass door on the LEFT. No logos, no readable screens or writing.")
_TRO = ("A tiny nine-square-metre rented attic room above a photocopy shop, twenty-four years ago: a low sloping ceiling, two folding tables side by side, on the LEFT table an old beige CRT monitor and "
        "a cream mechanical keyboard so worn that every keycap is smooth and completely blank, with no letters or symbols at all (its large L-shaped Enter key the most polished), on the RIGHT table a second "
        "old beige computer; a standing fan, a carton of instant noodles, a straw mat on the floor, a small aluminium pot and a ladle; the door in the back wall. Monitors are only a soft glow seen from the side or behind.")
_GAC = ("A low wooden loft under a tin roof in a tiny one-room tube house in an old Hanoi alley: the steep wooden stairs come up through an opening in the floor on the RIGHT; an old wooden desk "
        "stands under a small window on the LEFT wall with a clamp desk lamp; an old radio-repair toolbox on a shelf.")
_KEYB = "a cream mechanical keyboard so worn that every keycap is smooth and completely blank, with no letters or symbols at all, its large L-shaped Enter key the most polished"
_HANH = ("A single-storey old house with a tiled roof in a small town in the Red River Delta: a red-brick yard, a betel-vine trellis, potted plants, a low porch step; inside, a wooden cabinet, "
         "an old box TV, a small family altar with a framed photo seen only as a soft blur, a small wooden table with a teapot; rice fields behind the house. No readable text.")
PLACES = {
    "PTOA": _TOA + " Morning: slanting white light from the tall windows with dust floating in the beams." + _NOW,
    "PTOA2": _TOA + " Late afternoon of the last day of the trial: warm low golden sunlight slanting through the tall windows, long shadows across the benches.",
    "PNGO": ("The mouth of a narrow alley in Hanoi's old quarter at dawn in winter, twenty-seven years ago: an old sấu tree with a thick dark trunk, a yellow streetlight still on, a thin mist, "
             "old narrow tube houses with closed metal shutters; the house fronts and upper floors are bare walls and small balconies with absolutely no signboards, banners or advertisements. Under the tree, a street sticky-rice stall: a low blue plastic stool, a round bamboo basket covered with a white cloth, "
             "a dented aluminium pot steaming on a small honeycomb-coal stove, a stack of fresh green banana leaves and thin bamboo ties, and on the basket lid a thick notebook with a worn blue cloth "
             "cover and a ballpoint pen clipped to it." + _MEM + " No readable text anywhere; the notebook's handwriting is always tiny and out of focus."),
    "PNGO25": ("The same alley mouth in Hanoi's old quarter at dawn in winter, twenty-five years later: the same old sấu tree, a few tangled electric cables, a modern white streetlight, the same street "
               "sticky-rice stall: a low blue plastic stool and a second stool beside it, a round bamboo basket covered with a white cloth, a dented aluminium pot steaming on a small honeycomb-coal stove, "
               "banana leaves, and on the basket lid the same thick notebook with a worn blue cloth cover. Old tube houses with closed shutters; bare house fronts with absolutely no signboards, banners or advertisements. Cool grey present-day light. No readable text anywhere."),
    "PNGOC": ("A narrow alley in Hanoi's old quarter on a grey morning after rain, twenty-four years ago: wet concrete, puddles, old tube houses with closed shutters, the narrow wooden double door of "
              "a tiny one-room tube house standing open, a black wooden-handled umbrella hanging inside by the door." + _MEM + " No shop signs, no readable text."),
    "PCUOI": ("The same narrow alley at noon on a sunny autumn day, twenty-three years ago, decorated for a small neighbourhood wedding: a tarpaulin spread on the ground with low round trays of food, "
              "a big plate of bright red gấc sticky rice, strings of red paper flowers and plain round red paper lanterns overhead, neighbours blurred in the background." + _MEM +
              " No double-happiness characters, no banners, no readable writing anywhere."),
    "PNHA": ("The ground floor of a tiny one-room tube house in an old Hanoi alley at Sunday noon: a worn tiled floor, a straw mat with a round tray of home-cooked food and bowls, a small family altar "
             "on the back wall with incense smoke and a framed photo seen only as a soft blur, a steep narrow wooden staircase up to a low loft, a black wooden-handled umbrella hanging by the door. "
             "Soft midday light from the open door. No readable text."),
    "PGAC": _GAC + " Night in the rain, twenty-seven years ago: on the desk an old beige CRT monitor and " + _KEYB + "; rain drumming on the tin roof." + _MEM +
            " The monitor is only a soft bluish glow seen from the side or behind; no readable text anywhere.",
    "PGAC3": _GAC + " Daytime, twenty-three years ago: two old beige computers crowded side by side on the desk, a straw mat, cables on the floor, daylight through the small window." + _MEM +
             " Monitors only glow, seen from the side or behind; no readable text.",
    "PGAC26": _GAC + " Night, in the present: on the desk only the clamp lamp and " + _KEYB + "; no computer any more; a young woman's folded blanket and pillow neatly stacked in the corner. "
              "Quiet cool night, one warm lamp. No readable text.",
    "PTROD": _TRO + " A hot summer day: hazy light, everyone sweating." + _MEM + " No readable text.",
    "PTRON": _TRO + " Night: one clamp lamp." + _MEM + " No readable text.",
    "PTROR": _TRO + " Night in heavy rain: rain lashing the small window, one clamp lamp." + _MEM + " No readable text.",
    "PDUONG": ("A Hanoi street on a grey morning after rain, twenty-four years ago: wet asphalt, puddles, old trees, a few old motorbikes and bicycles, no cars, shops with closed shutters." + _MEM +
               " No readable signs or number plates."),
    "PVPN": ("A small rented office floor about eighteen years ago: a row of plain desks with old beige computers, about ten young employees in casual clothes, all blurred in the background, "
             "a blank whiteboard, fluorescent light." + _MEM + " No logos, no readable screens or writing."),
    "PKINHD": _KINH + " Daytime: bright soft daylight.",
    "PKINHN": _KINH + " Night: the city lights glitter beyond the glass, one desk lamp on.",
    "PKINHR": _KINH + " 2 a.m. in heavy rain: rain streaming down the glass, the city lights blurred, only the desk lamp and a screen glow.",
    "PTRUONG": ("A television studio for an investment pitch show: blue-violet stage lighting, light haze, five black leather chairs in a curved row on a glossy dark floor, a pitch podium in front of them, "
                "a big LED wall showing only abstract flowing colours; the studio audience is a dark blurred mass. No show logo, no text on the LED wall, no microphones with logos."),
    "PHAUTRUONG": "A dim backstage corridor behind the TV studio: black walls, cables taped to the floor, a large dressing mirror framed by small warm bulbs. No posters, no readable writing.",
    "PPHO": "A pedestrian street by a lake in Hanoi on a sunny weekend: old trees, people strolling, everyone in the background blurred. No readable signs.",
    "PCANHO": ("A luxurious high-rise apartment living room at night: a long grey sofa, warm lamps, a big window with city lights, a tall refrigerator in the open kitchen with a child's colour-pencil "
               "drawing stuck on its door (a man in a dark suit inside a rectangle like a TV screen, smiling; no letters). No readable text."),
    "PTIEC": ("A grand hotel ballroom at night for a business award gala: a stage with warm golden light and a plain dark backdrop, round tables with white tablecloths, guests in evening clothes blurred; "
              "no banners, no logos, no readable text on the backdrop."),
    "PBANCONG": "The glass-walled balcony of a hotel ballroom at night, overlooking the city lights; the warm party glows behind the glass wall. No readable signs.",
    "PKHA": ("A luxurious private office in dark wood: a heavy desk, ceramic vases, abstract oil paintings, warm amber lamps, thick curtains. No books with readable spines, no certificates, no readable text."),
    "PSAN": ("A big product-launch event stage: green LED light washing over haze, a dark crowd holding up glowing phones whose screens are never visible, a wing area at the side of the stage behind "
             "black curtains. No logos, no numbers or charts, no readable text on any screen."),
    "PHANHD": _HANH + " Late afternoon turning to sunset: warm golden light over the rice fields.",
    "PHANHR": _HANH + " A grey afternoon of fine rain: wet bricks, dripping betel leaves.",
    "PKETOAN": ("A chief accountant's office at night: a desk lamp, two thick stacks of printed reports side by side on the desk, a black fountain pen, a desk phone, a glass door to a dark corridor. "
                "No readable pages, numbers or screens."),
    "PBEP": "A huge modern villa kitchen at 2 a.m.: a long marble island, light only from a half-open fridge and a phone screen, a staircase leading up at the back. No readable text.",
    "PSANH": ("The grand lobby of a corporate tower by day: a polished stone floor, a white stone reception desk, a glass elevator rising inside a tall atrium filled with daylight. "
              "No company name, no logo, no signs, no readable text anywhere."),
    "PTHEM": "The wide stone steps in front of a corporate tower in heavy rain at noon: wet stone, puddles, motorbikes passing in the rain. No signs, no readable text, no number plates.",
    "PBIETTHU": ("A large villa at six in the morning in pale blue dawn light: a dark home study with a leather armchair, a wide front hall with a heavy wooden front door, "
                 "a polished wooden staircase rising at the back of the hall. No readable text."),
    "PTRAI": ("A bare meeting room in a detention centre by day: pale green walls, a steel table bolted to the floor, two steel chairs, a high window with bars letting in a slanting shaft of daylight. "
              "No signs, no readable text, no insignia."),
    "PXE": ("The inside of a prisoner transport van at dusk: a narrow metal bench, a small side window covered with steel mesh; through the mesh the streets of the city glide past in orange evening light. "
            "No readable signs, no insignia."),
    "PBUONG": "A bare detention cell at night: a grey concrete wall, a thin mat on the floor, a small high barred window letting a square of moonlight fall on the wall. No readable text.",
}
PLACE_VI = {
    "PTOA": "NỘI · Phòng xử án, sáng", "PTOA2": "NỘI · Phòng xử án, chiều ngày cuối",
    "PNGO": "NGOẠI · Đầu ngõ, gánh xôi, rạng sáng (Năm 0)", "PNGO25": "NGOẠI · Đầu ngõ, gánh xôi, rạng sáng (Năm 25)",
    "PNGOC": "NGOẠI · Trong ngõ, cửa nhà mẹ, sáng sau mưa (Năm 3)", "PCUOI": "NGOẠI · Con ngõ, cỗ cưới (Năm 4)",
    "PNHA": "NỘI · Nhà mẹ, tầng dưới, trưa Chủ nhật (Năm 18)", "PGAC": "NỘI · Gác xép nhà mẹ, đêm mưa (Năm 0)",
    "PGAC3": "NỘI · Gác xép nhà mẹ, ngày (Năm 4)", "PGAC26": "NỘI · Gác xép nhà mẹ, đêm (Năm 26–27)",
    "PTROD": "NỘI · Phòng trọ 9m², trưa hè", "PTRON": "NỘI · Phòng trọ 9m², đêm", "PTROR": "NỘI · Phòng trọ 9m², đêm mưa",
    "PDUONG": "NGOẠI · Phố, sáng sau mưa (Năm 3)", "PVPN": "NỘI · Văn phòng thuê nhỏ",
    "PKINHD": "NỘI · Văn phòng kính của Tín, ngày", "PKINHN": "NỘI · Văn phòng kính của Tín, đêm", "PKINHR": "NỘI · Văn phòng kính của Tín, 2 giờ sáng, mưa",
    "PTRUONG": "NỘI · Trường quay Bàn Tròn Gọi Vốn", "PHAUTRUONG": "NỘI · Hành lang hậu trường",
    "PPHO": "NGOẠI · Phố đi bộ ven hồ", "PCANHO": "NỘI · Căn hộ của Tín, tối",
    "PTIEC": "NỘI · Sảnh tiệc vinh danh", "PBANCONG": "NGOẠI · Ban công sảnh tiệc", "PKHA": "NỘI · Văn phòng của Kha",
    "PSAN": "NỘI · Sân khấu ra mắt đồng TÍN", "PHANHD": "NGOẠI/NỘI · Nhà cô Hạnh, chiều", "PHANHR": "NGOẠI/NỘI · Nhà cô Hạnh, mưa phùn",
    "PKETOAN": "NỘI · Phòng kế toán trưởng, đêm", "PBEP": "NỘI · Bếp biệt thự, 2 giờ sáng",
    "PSANH": "NỘI · Sảnh tòa nhà Tín Group", "PTHEM": "NGOẠI · Bậc thềm tòa nhà, mưa",
    "PBIETTHU": "NỘI · Biệt thự, 6 giờ sáng", "PTRAI": "NỘI · Phòng làm việc trong trại tạm giam",
    "PXE": "NỘI · Thùng xe dẫn giải, hoàng hôn", "PBUONG": "NỘI · Buồng giam, đêm",
}
PLACE_FLASH = {}
PLACE_SOUND = {
    "PTOA": "a large quiet courtroom: a soft echo, a cough far away, benches creaking, paper rustling. No music.",
    "PTOA2": "a large silent courtroom in the late afternoon: a soft echo, the faint creak of benches. No music.",
    "PNGO": "a waking alley at dawn: a pot lid rattling softly on the steam, a distant motorbike, a rooster far away, quiet voices down the street. No music.",
    "PNGO25": "a waking alley at dawn: a pot lid rattling softly on the steam, distant traffic, a few footsteps. No music.",
    "PNGOC": "a wet alley after rain: dripping eaves, a bicycle bell, distant voices. No music.",
    "PCUOI": "a cheerful neighbourhood wedding lunch: chatter and laughter, chopsticks on bowls, glasses clinking. No music.",
    "PNHA": "a quiet Sunday noon in a small house: chopsticks on bowls, a fan turning, a phone buzzing. No music.",
    "PGAC": "heavy rain drumming on a tin roof, the soft clatter of keys, the faint hum of an old CRT monitor. No music.",
    "PGAC3": "a busy little loft by day: keyboards clattering, an alley outside. No music.",
    "PGAC26": "a quiet night under a tin roof: a pen scratching on paper, a distant motorbike. No music.",
    "PTROD": "a hot cramped room: a standing fan whirring, the rumble of a photocopier downstairs. No music.",
    "PTRON": "a quiet room at night: a fan, the faint hum of the monitors, a moth at the lamp. No music.",
    "PTROR": "heavy rain lashing a small window, thunder far away, the hum of an old monitor. No music.",
    "PDUONG": "a wet street in the morning: tyres on wet asphalt, a bicycle bell, dripping trees. No music.",
    "PVPN": "a busy small office: keyboards clattering, phones ringing softly. No music.",
    "PKINHD": "a quiet glass office by day: air conditioning, a phone line's faint hum. No music.",
    "PKINHN": "a quiet glass office at night: air conditioning, the far hum of the city. No music.",
    "PKINHR": "heavy rain on the glass, the low hum of the city at night, the air conditioning. No music.",
    "PTRUONG": "a TV studio: a warm audience murmur, a floor manager's distant cue, applause swelling. No music.",
    "PHAUTRUONG": "a backstage corridor: muffled applause through the wall, a headset crackle. No music.",
    "PPHO": "a weekend lake promenade: footsteps, chatter, birds, distant traffic. No music.",
    "PCANHO": "a quiet apartment at night: the hum of the fridge, a lift chime in the corridor. No music.",
    "PTIEC": "a gala ballroom: applause, glasses clinking, murmuring guests. No music.",
    "PBANCONG": "a night breeze over the city, the party muffled behind the glass. No music.",
    "PKHA": "a hushed private office: a clock ticking, thick carpet. No music.",
    "PSAN": "a roaring launch-event crowd, a booming hall echo. No music.",
    "PHANHD": "a small-town afternoon: birds, a rooster, a distant motorbike, water trickling from a watering can. No music.",
    "PHANHR": "fine rain on tiled roofs and leaves, a dog barking far away. No music.",
    "PKETOAN": "a silent office at night: a desk lamp's faint buzz, pages turning. No music.",
    "PBEP": "a silent villa at night: a fridge hum, a phone buzzing on marble. No music.",
    "PSANH": "a large echoing lobby: footsteps on stone, the soft chime of the elevator. No music.",
    "PTHEM": "heavy rain on stone steps, motorbikes splashing past. No music.",
    "PBIETTHU": "a silent house at dawn: a doorbell, birds outside. No music.",
    "PTRAI": "a bare room: a steel chair scraping, a door far away, distant footsteps. No music.",
    "PXE": "the rumble of a van engine, city traffic outside. No music.",
    "PBUONG": "a silent cell at night: a distant door, crickets far away. No music.",
}

LOOK = ("Feature-film cinematography for a premium Vietnamese drama spanning twenty-seven years of one man's life: shot on ARRI Alexa 35 with Cooke anamorphic/i lenses, 24 fps, "
        "16:9 full frame without letterbox bars; deliberate blocking with foreground elements and layered depth; motivated practical light; rich true-to-life Vietnamese skin tones, "
        "gentle film halation and fine 35mm grain, shallow depth of field. Restrained, truthful acting with micro-expressions, like an award-winning Asian festival film; never CGI, "
        "never a soap opera, never an advertisement. Classic film coverage: over-the-shoulder reverses, profiles and three-quarter angles, locked-off frames or a slow dolly, small natural "
        "movements; never a flat frontal news-interview framing. This is a private cinema master, not a television broadcast: a clean picture with nothing overlaid on it, all four corners "
        "of the frame completely empty of any logo, channel bug, watermark, clock or text.")

AVOID = ("Flat frontal TV-interview framing with the camera staring straight at a face; on-screen text, burned-in subtitles or captions, a lower-third title showing a character's name or age, "
         "@-handles written on screen, a TV channel logo or broadcaster bug in any corner of the frame, logos, watermarks, brand names, readable writing on paper, documents, notebooks, signs, "
         "labels, phones, laptops or screens; letters or symbols on keyboard keys; a national emblem, a flag, a star emblem, police or military insignia, badges, epaulettes or uniforms with rank; "
         "rings on any finger, wristwatches, glasses; any cut or second camera angle; the same person appearing twice, twins, clones or look-alike doubles (a person seen in a mirror counts as their only appearance); "
         "children or teenagers anywhere in the frame; extra people in focus; kissing or undressing; slapping, hitting, pushing, grabbing, handcuffs or any violence; distorted hands or fused fingers; "
         "face, hair or costume changes; plastic or waxy skin; flashing or cutting to an attached reference portrait or a plain grey studio backdrop; repeated, echoed or stuttered words; "
         "an off-screen narrator or voice-over (only an off-screen voice listed in [DIALOGUE] may be heard); background music or singing with words; gliding or sliding movement, floating feet; "
         "letterbox bars; morphing faces or hands; Southern or Central Vietnamese accents.")

PLACE_AVOID = {
    "PTOA": "a round red-and-gold national emblem or a star on any wall; a flag; judges' faces; police or military uniforms, green uniforms, shoulder boards or red collar tabs; a red banner",
    "PTOA2": "a round red-and-gold national emblem or a star on any wall; a flag; judges' faces; police or military uniforms, green uniforms, shoulder boards or red collar tabs; a red banner",
    "PNGO": "shop signs or readable writing; an open notebook with readable handwriting; modern cars or smartphones",
    "PNGO25": "shop signs or readable writing; an open notebook with readable handwriting",
    "PGAC": "letters, numbers or symbols printed on any key; a flat-screen monitor; readable text on the screen",
    "PGAC26": "letters, numbers or symbols printed on any key; a computer monitor",
    "PTROD": "letters, numbers or symbols printed on any key; a flat-screen monitor; readable text on any screen",
    "PTRON": "letters, numbers or symbols printed on any key; a flat-screen monitor; readable text on any screen",
    "PTROR": "letters, numbers or symbols printed on any key; a flat-screen monitor; readable text on any screen",
    "PCUOI": "the double-happiness character; banners or readable writing; children",
    "PTRUONG": "a show logo; text, numbers or graphics on the LED wall; logos on microphones",
    "PSAN": "charts, numbers, a price ticker or text on screens; logos; readable phone screens",
    "PSANH": "a company name or logo on the wall or the desk; signs",
    "PTRAI": "uniforms with insignia; signs; numbers on clothing",
    "PXE": "police insignia; readable signs outside",
    "PKETOAN": "readable numbers or tables on the papers",
}
SHOT_AVOID = {}

# ---------------------------------------------------------------- cảnh và shot
# shot: (tên, giây tối thiểu, [mã bộ đồ / người không gắn ảnh], camera EN, hành động EN,
#        [(người, câu, "sắc thái EN|sắc thái VI"[, giây lặng trước câu])], bối cảnh khác cảnh hoặc "", mô tả tiếng Việt)
S = []
def scene(num, title, act, when, place, sound, shots, goal="", mood="", music="", trans=""):
    S.append(dict(num=num, title=title, act=act, when=when, place=place, sound=sound, shots=shots,
                  goal=goal, mood=mood, music=music, trans=trans))

A0, A1, A2, A3, A4 = "Mở đầu", "Hồi 1 · Chàng trai gói xôi", "Hồi 2 · Đỉnh cao", "Hồi 3 · Cám dỗ", "Hồi 4 · Lời sau cùng"
AT = "Phiên tòa"
KEYB = _KEYB

_HERE = os.path.dirname(os.path.abspath(__file__))
for _f in ("canh_a.py", "canh_b.py", "canh_c.py"):
    _p = os.path.join(_HERE, _f)
    if os.path.exists(_p):
        exec(compile(open(_p, encoding="utf-8").read(), _p, "exec"))
