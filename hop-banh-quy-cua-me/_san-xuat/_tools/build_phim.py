#!/usr/bin/env python3
"""Hộp Bánh Quy Của Mẹ — sinh toàn bộ hồ sơ quay từ một nguồn duy nhất.

Chạy:  python3 hop-banh-quy-cua-me/_san-xuat/_tools/build_phim.py [01 02 ...]
Sinh:  NHAN_VAT_FLOW.md · kich-ban/README.md · kich-ban/canh-NN.md
       film/v1/cNN/NN-SS.txt (prompt dán thẳng vào Flow) · film/v1/SHOTS.md · film/v1/shots.json
       film/v1/KIEM_TRA.md (kết quả cổng kiểm tra tự động)

Khuôn lấy từ bat-com-cho-me/_san-xuat/_tools/build_phim.py, thêm:
  - khóa continuity của bà Hậu: tay phải yếu từ cảnh 02, chỉ "ư…" ở cảnh 02–13, nói chậm từ cảnh 14 (tốc độ thoại riêng);
  - cảnh báo khi một shot có từ 3 nhân vật tham chiếu (phim có 10 gương mặt);
  - cảnh báo từ dễ bị Flow chặn trong thoại (cọc, đền, sổ đỏ...).
Chuẩn: Gemini Omni 1.2 Flash · Ingredients (Thành phần) · 16:9 · 720p · mỗi shot 4/6/8/10 giây.
Sửa kịch bản ở đây rồi chạy lại; không sửa tay các file sinh ra.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = "film/v1"
TITLE = "Hộp Bánh Quy Của Mẹ"
PREFIX = "H1"
OMNI_DURS = (4, 6, 8, 10)
RATE = 3.6                          # âm tiết/giây khi nói
RATE_SLOW = 2.2                     # bà Hậu từ cảnh 14: nói chậm, ngắt quãng (chủ ý)
LEAD, GAP, TAIL = 0.5, 0.5, 0.9

# ───────────────────────── NHÂN VẬT: khóa mặt + giọng ─────────────────────────
PEOPLE = {
 "BaHau": dict(short="a small 72-year-old Vietnamese grandmother in a black velvet headband", vn="Bà Hậu", role="the mother, the owner of the house and the land",
   face="a small, dignified 72-year-old Vietnamese grandmother from the Red River countryside, slightly stooped, a soft deeply wrinkled face, "
        "kind deep-set dark eyes that miss nothing, thin silver-white hair wrapped in a black velvet headband (khăn vấn)",
   voice="woman of 72, soft low warm voice, slow and plain"),
 "Net": dict(short="a 30-year-old Vietnamese village woman with a small mole on her chin", vn="Nết", role="the youngest son's wife",
   face="a gentle 30-year-old Vietnamese village woman, slim, sun-browned skin, a round face, calm warm eyes, a small mole on her chin, "
        "black hair tied in a low ponytail, no makeup",
   voice="woman of 30, soft clear warm voice, gentle, never sharp"),
 "Nghia": dict(short="a thin 34-year-old Vietnamese mechanic with grease-blackened fingertips", vn="Nghĩa", role="the youngest son, a motorbike mechanic",
   face="a thin 34-year-old Vietnamese motorbike mechanic, dark tanned skin, short untidy black hair, a shy honest face, "
        "all ten fingertips permanently stained black with engine grease",
   voice="man of 34, quiet husky baritone, plain, short sentences"),
 "ChiKim": dict(short="a heavy-set 48-year-old Vietnamese woman with gold bangles", vn="Kim", role="the eldest daughter, a goldsmith-shop owner",
   face="a heavy-set 48-year-old Vietnamese businesswoman, square face, thin pencilled eyebrows, sharp calculating eyes, "
        "short permed dark hair, many thin gold bangles on both wrists",
   voice="woman of 48, firm brisk alto, precise, counts every word"),
 "AnhTai": dict(short="a pot-bellied 45-year-old Vietnamese businessman in a grey suit", vn="Tài", role="the eldest son",
   face="a 45-year-old Vietnamese businessman, broad and pot-bellied, a fleshy face, side-parted slicked black hair, a loud confident smile",
   voice="man of 45, loud deep voice, commanding, talks down"),
 "Diem": dict(short="a glamorous 42-year-old Vietnamese woman in red with long red nails", vn="Diễm", role="the eldest son's wife",
   face="a glamorous 42-year-old Vietnamese woman, slim, heavy elegant makeup, long straight chestnut-dyed hair, "
        "sunglasses pushed up on her head, long glossy red manicured nails",
   voice="woman of 42, bright sharp voice, fast, clipped sentences"),
 "AnhLoc": dict(short="a thin pale 40-year-old Vietnamese man in thin metal glasses", vn="Lộc", role="the second son, an accountant",
   face="a thin, pale 40-year-old Vietnamese accountant, a narrow face, thin metal-rimmed glasses, neat short hair, nervous eyes",
   voice="man of 40, soft thin tenor, hesitant, trails off"),
 "Ngoan": dict(short="a serene 38-year-old Vietnamese woman in pale blue-grey with a wooden bead bracelet", vn="Ngoan", role="the second son's wife",
   face="a soft-spoken 38-year-old Vietnamese woman, a plain makeup-free oval face, hair in a neat low bun, a serene half-smile, "
        "a brown wooden bead bracelet on her left wrist",
   voice="woman of 38, very soft sweet voice, slow, never raised"),
 "BaXoan": dict(short="a lively 60-year-old Vietnamese tea-stall woman", vn="Bà Xoan", role="the neighbour who runs the tea stall at the lane mouth",
   face="a lively 60-year-old Vietnamese village woman, a round sunburnt face with deep laugh lines, short grey-streaked hair, quick amused eyes",
   voice="woman of 60, raspy loud folksy voice, quick and teasing"),
 "Hung": dict(short="a wiry 35-year-old Vietnamese land broker with a buzz cut", vn="Hưng", role="a land broker who has brokered deals for Diem before",
   face="a wiry 35-year-old Vietnamese land broker, sun-tanned, buzz-cut hair, quick restless eyes, a thin gold chain on his neck",
   voice="man of 35, fast smooth salesman's voice"),
}
VOICE = {"BaHau": "Gacrux", "Net": "Sulafat", "Nghia": "Achird", "ChiKim": "Kore", "AnhTai": "Alnilam",
         "Diem": "Zephyr", "AnhLoc": "Schedar", "Ngoan": "Achernar", "BaXoan": "Pulcherrima", "Hung": "Puck"}

# ─────────────── BỘ ĐỒ: mỗi bộ = một nhân vật riêng trên Flow ───────────────
# mã: (người, tên trên Flow, bộ đồ, cảnh dùng, ghi chú)   ★ = bộ gốc tạo bằng prompt đầy đủ
LOOK = {
 "BH1": ("BaHau", "Bà Hậu · Áo cánh nâu, có khuyên", "a faded brown traditional blouse with cloth buttons, loose black satin trousers, "
         "small gold stud earrings in both ears, plastic sandals", "01, 04–14, 30", "★ Thường ngày. Có đôi khuyên vàng"),
 "BH2": ("BaHau", "Bà Hậu · Áo bệnh nhân", "a loose pale-blue-and-white striped hospital gown with no logo, small gold stud earrings in both ears, "
         "the black velvet headband slightly loosened", "02, 03", "Nằm viện"),
 "BH4": ("BaHau", "Bà Hậu · Áo cánh nâu, mất khuyên", "a faded brown traditional blouse with cloth buttons, loose black satin trousers, "
         "NO earrings, bare earlobes with small empty piercing holes, a thin grey cardigan over the blouse, plastic sandals",
         "15–22", "Từ đêm Diễm tháo khuyên. Chống gậy tre"),
 "BH3": ("BaHau", "Bà Hậu · Áo dài nhung đỏ mận", "a traditional plum-red velvet áo dài over black satin trousers, the black velvet headband "
         "freshly wrapped, NO earrings, bare earlobes", "23–29", "Ngày giỗ ông. Vẫn chưa có khuyên"),
 "NE1": ("Net", "Nết · Sơ mi hoa nhí", "a faded navy-blue cotton shirt with tiny white flowers, sleeves rolled to the elbow, plain black trousers, "
         "plastic sandals", "01–30", "★ Một bộ gần như suốt phim"),
 "NE2": ("Net", "Nết · Nón lá áo mưa", "a transparent plastic raincoat over the faded navy-blue tiny-flower shirt, a conical palm-leaf hat (nón lá) "
         "dripping with rain, plain black trousers, plastic sandals", "17", "Đêm mưa, bón cháo qua song cửa"),
 "NG1": ("Nghia", "Nghĩa · Áo bảo hộ xanh", "a faded blue denim work jacket with a small mended patch on the left shoulder over a grey T-shirt, dark work trousers "
         "with grease stains, worn canvas shoes", "01–22", "★ Thợ sửa xe"),
 "NG2": ("Nghia", "Nghĩa · Sơ mi trắng cũ", "an old white long-sleeved shirt, slightly yellowed and carefully ironed, dark trousers, plain black "
         "shoes; fingertips still stained black", "23–30", "Ngày giỗ bố"),
 "KI1": ("ChiKim", "Kim · Bộ lụa tím", "a loose purple silk blouse and matching wide trousers, a black leather handbag, a small black notebook "
         "always in one hand", "02–22", "★ Thường ngày, luôn cầm cuốn sổ bìa đen"),
 "KI2": ("ChiKim", "Kim · Áo dài nhung xanh", "a dark emerald-green velvet áo dài, gold bangles, a small black notebook in one hand", "23–29", "Ngày giỗ"),
 "TA1": ("AnhTai", "Tài · Vest xám", "a grey business suit with an open-collared white shirt and no tie, a gold wristwatch, polished black shoes, "
         "a car key fob spinning on one finger (no brand logo)", "01–29", "★ Một bộ"),
 "DI1": ("Diem", "Diễm · Váy đỏ đô", "a fitted wine-red dress, a cream designer-style handbag with no logo, red high heels, a packet of tissues in hand",
         "03–22", "★ Thường ngày. Luôn màu đỏ"),
 "DI2": ("Diem", "Diễm · Áo dài đỏ", "a bright red silk áo dài with a gold pattern, red high heels, long red manicured nails", "23–29", "Ngày giỗ"),
 "LO1": ("AnhLoc", "Lộc · Sơ mi kẻ", "a pale-blue checked shirt buttoned all the way to the collar, grey trousers, brown leather shoes", "02–29", "★ Một bộ"),
 "NO1": ("Ngoan", "Ngoan · Bộ lam nhạt", "a loose plain pale blue-grey long blouse and matching trousers, flat cloth shoes, "
         "the brown wooden bead bracelet on her left wrist", "02–29", "★ Một bộ. Không son phấn"),
 "XO1": ("BaXoan", "Bà Xoan · Áo bà ba hoa", "a faded floral cotton blouse in the bà ba style, black trousers, a bamboo hand fan tucked in her waistband",
         "05–30", "★ Một bộ"),
 "HG1": ("Hung", "Hưng · Sơ mi hoa", "a loud short-sleeved floral shirt, beige trousers, a black leather clutch bag under one arm, a measuring tape on his belt",
         "06, 18, 23–26", "★ Một bộ"),
}

# ─────────── ĐẠO CỤ: ảnh tham chiếu riêng để không đổi hình giữa các shot ───────────
PROPS = {
 "P_HOP1": ("Đạo cụ · Hộp kim chỉ", "a round old blue metal biscuit tin with chipped paint and no text or logo, lid open, filled with spools of "
            "coloured thread, needles, buttons and a thimble"),
 "P_HOP2": ("Đạo cụ · Hộp buộc dây đỏ", "a second round old blue metal biscuit tin, dusty with rice bran, no text or logo, tied shut with a faded red cloth string"),
 "P_SO": ("Đạo cụ · Sổ bìa đen của Kim", "a small thick black leatherette notebook with a ribbon marker and a ballpoint pen clipped to it, no readable writing"),
 "P_KHUYEN": ("Đạo cụ · Đôi khuyên vàng", "a pair of small old yellow-gold stud earrings shaped like tiny flowers"),
 "P_MUC": ("Đạo cụ · Hộp mực đỏ", "a small round red ink pad for fingerprints in a scratched metal case"),
 "P_GIAY": ("Đạo cụ · Tờ giấy dấu tay", "a single typed A4 sheet with blurred unreadable lines of text and one red thumbprint near the bottom"),
 "P_VONG": ("Đạo cụ · Bốn vòng bạc", "four tiny old silver baby bracelets, each tied with a short thread of a different colour: yellow, green, white, red"),
 "P_GAY": ("Đạo cụ · Gậy tre", "a plain old bamboo walking stick, smooth and darkened where the hand grips it"),
 "P_CHUM": ("Đạo cụ · Chum gạo", "a big glazed brown earthenware rice jar with a wooden lid, rice inside"),
 "P_COC": ("Đạo cụ · Cọc mốc đỏ", "a short wooden survey stake with its top painted bright red"),
 "P_PB": ("Đạo cụ · Phong bì", "a plain white paper envelope with nothing written on it"),
 "P_SODO": ("Đạo cụ · Sơ đồ đất của ông", "an old yellowed sheet of squared school paper with a hand-drawn plot of land divided into four equal boxes, no readable words"),
 "P_XEMAY": ("Đạo cụ · Xe máy cũ của Nghĩa", "an old dark-blue step-through motorbike with no badges or logos, a scratched seat, a toolbox strapped behind"),
 "P_XEDAP": ("Đạo cụ · Xe đạp chở hòm đồ nghề", "an old black men's bicycle with a dented red metal toolbox tied on the rear rack, no badges"),
 "P_XELAN": ("Đạo cụ · Xe lăn", "a plain old steel hospital wheelchair with a worn black seat, no logo"),
 "P_BANDO": ("Đạo cụ · Bản đồ quy hoạch", "a folded paper planning map showing only a blue river band, coloured land patches and a dashed bridge line, no readable text"),
}

# ───────────────────────────── BỐI CẢNH + ÂM THANH ─────────────────────────────
HOUSE = ("an old three-bay tile-roofed village house in the Red River Delta, ochre-washed walls, a red-brick courtyard, "
         "a tall pomelo tree, a vegetable garden behind")
PLACES = {
 "HIEN": (f"The front steps and veranda of {HOUSE}: wooden lattice doors, a low brick step, a bamboo stool; early morning, soft hazy autumn sun "
          "and a thin mist from the river beyond the garden.", "sparrows, a rooster far off, the river wind"),
 "HIEN_DEM": ("The same veranda at night: one bare bulb hanging from the eave lighting a motorbike propped on its stand, tools on a cloth, "
              "the courtyard dark beyond.", "crickets, a spanner clinking, a gecko"),
 "SAN": (f"The red-brick courtyard of {HOUSE}: a clothesline, a hand-pump well, potted plants, the pomelo tree at the corner, the iron gate "
         "open to the lane; flat mid-morning light.", "hens clucking, a neighbour's radio far off"),
 "SAN_TOI": ("The same red-brick courtyard at dusk: one bulb on the veranda, the sky deep blue, laundry still on the line.", "crickets, cutlery from the house"),
 "GIAN": ("The main room of the old village house, locked layout: a dark lacquered ancestral altar in the centre bay (incense bowl, candles, a "
          "fruit tray, NO portrait photo), a raised wooden platform bed (phản) in front of it, the mother's wooden bed with a white mosquito "
          "net in the LEFT bay, a doorway down to the kitchen in the RIGHT bay, tall wooden lattice doors open to the courtyard; soft daylight.",
          "a wall clock ticking, hens outside"),
 "GIAN_TOI": ("The same main room in the evening: a hanging bulb over the platform bed, the altar candles unlit, the lattice doors half closed.",
              "crickets, a gecko"),
 "BUONG": ("The mother's corner of the main room (left bay): a wooden bed with a white mosquito net, a small bedside table with a glass of water, "
           "a wooden-barred window on the wall; daylight through the window bars.", "a wall clock ticking, birds outside"),
 "BUONG_DEM": ("The mother's corner at night: the wooden bed and mosquito net, one small warm lamp on the bedside table, the barred window black.",
               "a clock ticking, crickets, an electric fan whirring"),
 "BEP": ("The low kitchen of the village house, down two steps: a clay wood stove and a gas ring, soot-dark pots, a big brown earthenware rice jar "
         "in the corner, a straw mat on the floor, a small window; warm firelight and daylight.", "fire crackling, a pot simmering"),
 "CONG": ("The iron gate of the house opening onto a narrow concrete village lane; just outside, a tiny roadside motorbike repair stand under a "
          "tarpaulin: tyres, a pump, a stool; daylight.", "a passing motorbike, chickens, a bicycle bell"),
 "TIEM_XE": ("The tiny motorbike repair stand at the lane mouth under a blue tarpaulin: a tub of water for finding punctures, inner tubes, "
             "a hand pump, a low stool; bright morning light.", "water sloshing, a hand pump wheezing, traffic far off"),
 "QUAN": ("A small tea stall at the mouth of the lane under a big tree: a low wooden table, plastic stools, a thermos, glasses of green tea, "
          "a jar of peanut candy; across the lane the vegetable garden and pomelo tree of the old house; morning light.",
          "the kettle, birds, a motorbike passing"),
 "VUON": ("The garden behind the old house: rows of mustard greens and herbs, the tall pomelo tree heavy with fruit, a small tin-roofed shed "
          "at the far end; soft morning light.", "wind in leaves, a dove cooing"),
 "OTO": ("Inside an ordinary dark-grey car parked on a city street: the driver's seat, a plain steering wheel with no badge, tinted side windows with blurred traffic outside; flat daylight.",
         "muffled city traffic, the air-conditioning"),
 "HIEU_VANG": ("Behind the glass counter of a small goldsmith's shop in a district town: rows of gold chains under bright white light, a red "
               "lacquered shelf, a small safe; harsh warm-white light.", "the hum of a display fridge, street noise outside"),
 "CHUNGCU": ("A tidy city apartment living room high up: a beige sofa, a shelf of potted plants, a window with tower blocks outside; "
             "cool daylight.", "faint traffic far below, an air-conditioner"),
 "SPA": ("A small beauty spa reception: white and gold décor, a manicure table with nail-polish bottles, soft pink light, a mirror wall.",
         "soft spa chatter, a hair dryer far off"),
 "BV_PHONG": ("A crowded district hospital ward: three metal beds with thin mattresses, an IV stand, a small window, a fluorescent tube; "
              "cold flat white light. Other patients distant and blurred.", "a cough far off, a trolley rattling, the tube buzzing"),
 "BV_HANHLANG": ("The corridor of a district hospital: pale green walls, a row of plastic chairs, families waiting at the far end, a "
                 "fluorescent tube; cold light.", "footsteps, a distant announcement without words"),
 "CHO": ("A small village morning market at dawn under a big banyan tree: low wooden stalls, bamboo baskets of vegetables on the ground, "
         "a few early shoppers far off and blurred; cold blue dawn turning gold.", "roosters, low chatter far off, a bicycle bell"),
 "BV_SAN": ("The courtyard and parking area of a district hospital: rows of parked motorbikes, a tree, the hospital gate; hard midday light.",
            "motorbike engines, people talking far off"),
}
LOC = {"HIEN": "Bối cảnh · Hiên nhà bà Hậu", "HIEN_DEM": "Bối cảnh · Hiên nhà bà Hậu",
       "SAN": "Bối cảnh · Sân gạch nhà bà Hậu", "SAN_TOI": "Bối cảnh · Sân gạch nhà bà Hậu",
       "GIAN": "Bối cảnh · Gian giữa nhà bà Hậu", "GIAN_TOI": "Bối cảnh · Gian giữa nhà bà Hậu",
       "BUONG": "Bối cảnh · Giường bà Hậu", "BUONG_DEM": "Bối cảnh · Giường bà Hậu",
       "BEP": "Bối cảnh · Bếp dưới", "CONG": "Bối cảnh · Cổng và ngõ", "TIEM_XE": "Bối cảnh · Chỗ sửa xe đầu ngõ",
       "QUAN": "Bối cảnh · Quán nước bà Xoan", "VUON": "Bối cảnh · Vườn sau và cây bưởi",
       "BV_PHONG": "Bối cảnh · Phòng bệnh viện huyện", "BV_HANHLANG": "Bối cảnh · Hành lang bệnh viện huyện"}

GRADE = {1: "Grade: warm muted autumn tones at home; cold flat white in the hospital.",
         2: "Grade: over-bright saturated colours around the wealthy relatives; the mother's corner stays dim.",
         3: "Grade: cold grey rain tones, phone-light at night, deep shadows.",
         4: "Grade: rich plum-red velvet and incense haze, ending in warm firelight."}

CINE = ("Feature-film cinematography for a premium Vietnamese rural family drama: shot on ARRI Alexa 35 with Cooke S4/i lenses, 24 fps, "
        "16:9 full frame without letterbox bars; motivated natural light, layered depth with foreground elements, rich true-to-life Vietnamese "
        "skin tones, fine 35mm grain, shallow depth of field. Restrained, truthful acting with micro-expressions, like an award-winning Asian "
        "festival film; never CGI, never a video game, never an advertisement.")

AVOID = ("On-screen text, TV channel logos or broadcaster bugs in any corner, character names written on screen, subtitles, captions, logos, "
         "watermarks, brand badges on cars, motorbikes, phones or bags, readable writing on paper, notebooks, maps, phone screens or signs; any cut "
         "or second camera angle; the same person appearing twice, twins or look-alike doubles; extra people in focus; distorted hands or fused "
         "fingers; bodies merging; face, hair, earrings or costume changes; plastic or waxy skin; flashing or cutting to an attached reference "
         "portrait or a plain grey studio backdrop; repeated, echoed or stuttered words; an off-screen narrator; background music; a "
         "recognisable song; Southern or Central Vietnamese accents.")

REF_TAIL = ("; plain light-grey studio background, soft even daylight, natural skin texture with pores and fine wrinkles, realistic proportions, 8K. "
            "Not resembling any real person.")

WEAK = ("Continuity: since her stroke BaHau's RIGHT hand stays weak, curled and resting still; she reaches, grips and points ONLY with her LEFT hand.")
MUTE = ("BaHau cannot form words yet: she can only make a faint broken sound like 'ư', her lips trembling.")

# ─────────────────────────────────── CẢNH ───────────────────────────────────
# shot: (mã, tên, giây tối thiểu, bối cảnh, [bộ đồ/đạo cụ], máy quay, hành động, [(người nói, câu)], âm thanh thêm)
T = lambda c, s: (c, s)
NURSE = "X|an unnamed middle-aged female nurse in a white coat, standing beside the bed, her face clearly visible|woman of 45, calm brisk voice"
DOCTOR = "X|an unnamed male doctor of about 50 in a white coat with a stethoscope, standing in the corridor, his face clearly visible|man of 50, tired matter-of-fact voice"

SCENES = {
"01": dict(act=1, ten="Hộp bánh quy", khi="Sáng sớm cuối tháng Chín", noi="Hiên nhà · chỗ sửa xe đầu ngõ · sân", shots=[
 ("01-01", "Nhà ba gian trong sương", 6, "HIEN", [], "Wide establishing shot from the garden path, very slow push-in",
  "Morning mist drifts past the old tile-roofed house and the tall pomelo tree heavy with fruit; a thin wisp of cooking steam rises from the kitchen roof", [], "a rooster crows"),
 ("01-02", "Hộp kim chỉ", 4, "HIEN", ["BH1", "P_HOP1"], "Macro insert on her lap, locked off",
  "BaHau's old hands open the round blue biscuit tin: inside only spools of thread, needles and buttons", [], "the tin lid scraping"),
 ("01-03", "Vá áo cho con", 4, "HIEN", ["BH1"], "50mm medium shot, she sits on the low brick step, locked off",
  "BaHau threads a needle against the light and starts mending the torn shoulder of a faded blue denim work jacket on her knees, smiling to herself", [], ""),
 ("01-04", "Toàn kim chỉ", 6, "HIEN", ["NE1", "BH1", "P_HOP1"], "35mm two-shot on the step, locked off",
  "Net sets a steaming bowl of rice porridge beside BaHau and peeks into the open tin, teasing", [T("NE1", "Hộp bánh mà toàn kim chỉ, mẹ nhỉ.")], ""),
 ("01-05", "Hộp quý cất chỗ khác", 6, "HIEN", ["BH1"], "65mm close-up, locked off",
  "BaHau chuckles and taps the lid of the tin with her thimble finger", [T("BH1", "Nhà nào chả thế."), T("BH1", "Hộp quý của mẹ, mẹ cất chỗ khác.")], ""),
 ("01-06", "Nết cười", 4, "HIEN", ["NE1"], "85mm close-up, locked off",
  "Net laughs softly and blows on the porridge for her mother-in-law", [], ""),
 ("01-07", "Vá săm đầu ngõ", 4, "TIEM_XE", ["NG1"], "35mm medium-wide, locked off",
  "Nghia crouches by a tub of water and pushes an inner tube under, watching for bubbles; a customer's legs wait blurred at the frame edge", [], "bubbles rising"),
 ("01-08", "Mười ngón tay đen dầu", 4, "TIEM_XE", ["NG1"], "Macro insert on his hands, locked off",
  "Nghia's grease-blackened fingertips press a rubber patch onto the inner tube and smooth it with his thumb", [], ""),
 ("01-09", "Giỗ bố con về nhé", 4, "HIEN", ["BH1"], "50mm medium shot, she holds an old phone to her ear, locked off",
  "BaHau leans forward slightly with a small hopeful smile and speaks into the phone, the mended jacket on her lap", [T("BH1", "Cuối năm giỗ bố, con về nhé.")], ""),
 ("01-10", "Con bận lắm", 4, "OTO", ["TA1"], "65mm close-up from the passenger seat, locked off",
  "Tai sits in the driver's seat of a parked car with the phone to his ear and glances at his wristwatch", [T("TA1", "Con bận lắm. Mẹ cứ làm cơm, con gửi về sau.")], ""),
 ("01-11", "Quả bưởi phần chúng nó", 4, "SAN", ["BH1"], "50mm medium-wide, she stands under the pomelo tree, locked off",
  "BaHau lowers the phone, picks up a long bamboo fruit-picking pole leaning on the tree, looks up at the heavy fruit and calls toward the kitchen", [T("BH1", "Để mẹ hái quả bưởi phần chúng nó.")], ""),
 ("01-12", "Quả bưởi lăn", 4, "SAN", [], "Macro at brick level, locked off",
  "A green pomelo drops, bounces and rolls slowly across the red bricks, then stops against a flower pot; nobody follows it", [], "a heavy thud, then silence"),
 ("01-13", "Mẹ ơi", 4, "BEP", ["NE1"], "50mm medium shot in the kitchen doorway, locked off",
  "Net looks up at the sound, drops a basket of greens and runs out", [T("NE1", "Mẹ ơi!")], "the basket hitting the floor"),
 ("01-14", "Dưới gốc bưởi", 6, "SAN", ["NE1", "BH1"], "50mm high-angle two-shot under the pomelo tree, locked off",
  "BaHau lies on her side on the red bricks under the pomelo tree, eyes open and dazed, the bamboo pole beside her; Net kneels, cradles her head in her lap and shouts toward the gate",
  [T("NE1", "Anh Nghĩa ơi! Mẹ ngã rồi!")], ""),
 ("01-15", "Nghĩa chạy về", 4, "CONG", ["NG1"], "35mm wide from inside the courtyard, locked off",
  "Nghia drops an inner tube in the lane and sprints in through the iron gate, his face white", [], "running footsteps, the gate clanging"),
]),
"02": dict(act=1, ten="Ba cuộc gọi", khi="Trưa → chiều cùng ngày", noi="Bệnh viện huyện · hiệu vàng · ô tô · chung cư", weak=True, mute=True, shots=[
 ("02-01", "Hành lang viện", 4, "BV_HANHLANG", [], "Wide symmetrical shot down the corridor, locked off",
  "Families with plastic bags and thermoses wait on the plastic chairs; a trolley passes at the far end; nobody in focus", [], ""),
 ("02-02", "Môi mấp máy", 4, "BV_PHONG", ["BH2"], "85mm close-up on the pillow, locked off",
  "BaHau lies still with an IV line taped to her weak RIGHT arm; her eyes are open and her lips tremble silently, but no sound comes out", [], "the IV drip"),
 ("02-03", "Bà chưa nói được", 8, "BV_PHONG", ["NG1"], "50mm two-shot at the bedside, locked off",
  "The nurse speaks to Nghia over a clipboard; he nods, gripping the bed rail", [T(NURSE, "Tai biến nhẹ. Bà chưa nói được."), T(NURSE, "Nhà mình làm thủ tục cho bà nhé.")], ""),
 ("02-04", "Gọi chị cả", 4, "BV_HANHLANG", ["NG1"], "65mm medium close-up against the green wall, locked off",
  "Nghia presses a cheap phone to his ear, rubbing his forehead with a grease-stained hand", [T("NG1", "Chị ơi, chị về với mẹ được không?")], ""),
 ("02-05", "Con gái đi lấy chồng", 6, "HIEU_VANG", ["KI1"], "50mm medium shot behind the gold counter, locked off",
  "Kim, polishing a gold chain, answers with the phone wedged on her shoulder, without stopping work",
  [T("KI1", "Chị là con gái đi lấy chồng."), T("KI1", "Việc này của trưởng nam.")], ""),
 ("02-06", "Gọi anh cả", 4, "BV_HANHLANG", ["NG1"], "85mm close-up, locked off",
  "Nghia dials again and waits, eyes shut", [T("NG1", "Anh ơi, anh về thăm mẹ được không?")], ""),
 ("02-07", "Kẹt vốn", 4, "OTO", ["TA1"], "50mm medium shot through the windscreen, locked off",
  "Tai, in the parked car, sighs and spins the key fob on his finger", [T("TA1", "Anh đang bận việc. Chú cứ lo trước đi.")], ""),
 ("02-08", "Cầu an", 6, "CHUNGCU", ["NO1"], "50mm medium shot on the sofa, locked off",
  "Ngoan answers a man's phone in a calm sweet voice, slowly turning the beads of her wooden bracelet",
  [T("NO1", "Anh Lộc đang bận ạ."), T("NO1", "Em sẽ cầu an cho mẹ.")], ""),
 ("02-09", "Ngồi xuống ghế nhựa", 4, "BV_HANHLANG", ["NG1"], "35mm wide, locked off",
  "Nghia lowers the phone and sinks onto a plastic chair, staring at the floor", [], ""),
 ("02-10", "Bán xe", 6, "BV_SAN", ["NG1", "P_XEMAY"], "50mm medium-wide in the parking area, locked off",
  "Nghia hands the key of his old dark-blue motorbike to an unnamed middle-aged buyer seen only from behind, and takes a white envelope", [], "a motorbike starting and leaving"),
 ("02-11", "Cần câu cơm", 6, "BV_SAN", ["NE1", "NG1"], "50mm two-shot, locked off",
  "Net looks at the empty parking space, then at him; Nghia folds the envelope into his pocket",
  [T("NE1", "Xe là cần câu cơm của mình."), T("NG1", "Mẹ thì chỉ có một.")], ""),
 ("02-12", "Một cái là có", 6, "BV_PHONG", ["NE1", "BH2"], "50mm two-shot at the bedside, locked off",
  "Net wipes BaHau's left hand with a warm cloth and holds it, leaning close",
  [T("NE1", "Mẹ nghe thấy con thì nắm tay con một cái."), T("NE1", "Không thì hai cái.")], ""),
 ("02-13", "Một cái", 4, "BV_PHONG", ["NE1", "BH2"], "Macro insert on the two hands on the sheet, locked off",
  "BaHau's wrinkled LEFT hand slowly squeezes Net's fingers once, and holds", [], ""),
]),
"03": dict(act=1, ten="Thăm mười phút", khi="Chủ nhật", noi="Phòng bệnh viện huyện", weak=True, mute=True, shots=[
 ("03-01", "Năm đôi giày", 4, "BV_HANHLANG", [], "Low tracking shot at floor level",
  "Five pairs of expensive shoes stride down the corridor together: red high heels, polished black men's shoes, black low pumps, brown leather shoes, flat cloth shoes", [], "heels clicking"),
 ("03-02", "Khăn giấy che mũi", 4, "BV_PHONG", ["DI1"], "50mm medium shot near the door, locked off",
  "Diem stops a metre from the bed and presses a tissue to her nose, her nose wrinkling as her eyes sweep the crowded ward", [], ""),
 ("03-03", "Chụp một kiểu", 6, "BV_PHONG", ["DI1", "BH2"], "35mm two-shot from the foot of the bed, locked off",
  "Diem leans in beside the bed just long enough to hold up her phone for a selfie, smiling brightly, then straightens at once",
  [T("DI1", "Mẹ nhìn vào đây mẹ.")], "a phone camera click"),
 ("03-04", "Hai triệu", 4, "BV_PHONG", ["KI1", "P_PB"], "50mm medium shot at the bedside table, locked off",
  "Kim places a thin white envelope on the bedside table and announces it loudly to the room", [T("KI1", "Con biếu mẹ ít quà.")], ""),
 ("03-05", "Ghi sổ", 4, "BV_PHONG", ["KI1", "P_SO"], "Macro insert on the black notebook, locked off",
  "Kim opens the small black notebook and writes a short unreadable line with the clipped pen, then snaps it shut", [], "a pen scratching"),
 ("03-06", "Lọ dầu gió", 4, "BV_PHONG", ["NO1", "LO1"], "50mm two-shot, Ngoan in front, Loc a step behind her, locked off",
  "Ngoan sets a tiny bottle of medicated oil on the table with a serene smile; Loc stands behind her with his hands clasped",
  [T("NO1", "Con cầu an cho mẹ rồi ạ.")], ""),
 ("03-07", "Chìa tay", 4, "BV_PHONG", ["NG1", "TA1"], "50mm two-shot, locked off",
  "Nghia stands up from the stool and holds out his hand to his elder brother", [T("NG1", "Anh về ạ.")], ""),
 ("03-08", "Bàn tay không ai bắt", 4, "BV_PHONG", ["NG1"], "Macro insert on the outstretched hand, locked off",
  "Nghia's grease-stained hand hangs in the air for a beat, untouched, then slowly withdraws and wipes itself on his trousers", [], ""),
 ("03-09", "Mười phút thôi", 4, "BV_PHONG", ["TA1"], "65mm close-up, locked off",
  "Tai glances at his gold watch, spinning the key fob", [T("TA1", "Mười phút thôi, anh còn họp.")], ""),
 ("03-10", "Chăm kiểu gì", 4, "BV_PHONG", ["DI1", "NE1"], "50mm over-the-shoulder from behind Net, Diem sharp, locked off",
  "Diem turns on Net, tissue still at her nose", [T("DI1", "Chăm kiểu gì mà để mẹ ngã?")], ""),
 ("03-11", "Nết cúi đầu", 4, "BV_PHONG", ["NE1"], "85mm close-up, locked off",
  "Net lowers her eyes and keeps folding the damp cloth in her hands, silent, lips pressed together", [], ""),
 ("03-12", "Ba nhà về", 4, "BV_HANHLANG", [], "Wide from the ward door, locked off",
  "Far down the corridor, several well-dressed figures seen only from behind walk away fast; the door swings shut", [], "the door closing"),
 ("03-13", "Nước mắt xuống gối", 4, "BV_PHONG", ["BH2"], "85mm close-up on the pillow, very slow push-in",
  "A single tear runs from the corner of BaHau's eye into the pillow; her face does not move", [], ""),
 ("03-14", "Mẹ đừng khóc", 6, "BV_PHONG", ["NE1", "BH2"], "50mm two-shot at the bedside, locked off",
  "Net sits on the bed edge and gently wipes the tear from BaHau's cheek with her thumb, her lips pressed into a small smile while her own eyes glisten",
  [T("NE1", "Mẹ đừng khóc. Các anh chị bận thôi mẹ.")], ""),
]),
"04": dict(act=1, ten="Chú út có hiếu mà", khi="Ngày ra viện", noi="Hành lang bệnh viện huyện", weak=True, mute=True, shots=[
 ("04-01", "Cần người chăm", 4, "BV_HANHLANG", ["NG1"], "50mm two-shot, locked off",
  "The doctor speaks to the family group; Nghia stands closest, listening hard", [T(DOCTOR, "Bà cần người chăm cả ngày.")], ""),
 ("04-02", "Tầng mười tám", 4, "BV_HANHLANG", ["DI1"], "65mm close-up, locked off",
  "Diem shakes her head quickly, tissue in hand", [T("DI1", "Nhà em tầng mười tám, bà đi lại sao được.")], ""),
 ("04-03", "Bố mẹ chồng", 4, "BV_HANHLANG", ["KI1"], "65mm close-up, locked off",
  "Kim folds her arms over her handbag", [T("KI1", "Chị còn bố mẹ chồng.")], ""),
 ("04-04", "Sợ mẹ không tĩnh", 4, "BV_HANHLANG", ["NO1", "LO1"], "50mm two-shot, Ngoan in front, Loc behind her shoulder, locked off",
  "Ngoan speaks softly with lowered eyes; behind her Loc opens his mouth, then glances at her and closes it",
  [T("NO1", "Nhà em chật, sợ mẹ không tĩnh ạ.")], ""),
 ("04-05", "Chú có hiếu mà", 6, "BV_HANHLANG", ["TA1", "NG1"], "50mm two-shot, locked off",
  "Tai claps Nghia on the shoulder like a boss praising a worker", [T("TA1", "Chú út đang ở sẵn với mẹ."), T("TA1", "Chú có hiếu mà.")], ""),
 ("04-06", "Mỗi nhà góp một phần", 4, "BV_HANHLANG", ["KI1", "P_SO"], "65mm medium close-up, locked off",
  "Kim opens the black notebook and writes a short list as she speaks", [T("KI1", "Mỗi nhà góp một phần. Chị ghi vào sổ.")], ""),
 ("04-07", "Nghe hết", 4, "BV_HANHLANG", ["BH1", "P_XELAN"], "85mm close-up, slow push-in",
  "BaHau sits in the wheelchair right beside them, dressed for home; her eyes move from face to face. She hears everything", [], ""),
 ("04-08", "Cài quai dép", 4, "BV_HANHLANG", ["NG1", "BH1", "P_XELAN"], "50mm low two-shot, locked off",
  "Nghia kneels and fastens the strap of his mother's sandal, then looks up at her", [T("NG1", "Con đưa mẹ về.")], ""),
 ("04-09", "Đẩy mẹ về", 6, "BV_HANHLANG", ["NG1", "BH1", "P_XELAN"], "Wide shot from behind, locked off",
  "Nghia pushes the wheelchair down the corridor toward the bright doorway, his mother seen from behind; the relatives stay far behind as blurred shapes", [], "wheels squeaking"),
 ("04-10", "Xong việc", 6, "BV_HANHLANG", ["KI1", "TA1"], "50mm two-shot, the empty corridor behind them, locked off",
  "Kim snaps her black notebook shut; Tai checks his watch, exhales and lets his shoulders drop, spinning his key fob",
  [T("KI1", "Thế là xong việc nhé."), T("TA1", "Ừ. Chú út lo là chuẩn.")], ""),
 ("04-11", "Đỡ mẹ lên xe", 6, "BV_SAN", ["NG1", "BH1", "P_XELAN"], "35mm medium-wide at the hospital gate, locked off",
  "Nghia gently helps his mother from the wheelchair into the back seat of an old hired car with no badges, then lifts her feet in one by one", [], "a car door, motorbikes passing"),
]),
"05": dict(act=1, ten="Tập nói", khi="Những đêm đầu ở nhà", noi="Giường bà Hậu · hiên · sân", weak=True, mute=True, shots=[
 ("05-01", "Bón cháo", 6, "BUONG_DEM", ["NE1", "BH1"], "50mm two-shot at the bed, locked off",
  "Net, sitting on the bed edge, feeds BaHau a spoonful of smooth porridge, then wipes the corner of her mouth with a cloth", [], "a spoon on a bowl"),
 ("05-02", "Bóp tay phải", 4, "BUONG_DEM", ["NE1", "BH1"], "Macro insert on the hands, locked off",
  "Net gently massages BaHau's limp, curled right hand finger by finger", [], ""),
 ("05-03", "Nói theo con", 4, "BUONG_DEM", ["NE1", "BH1"], "65mm over-the-shoulder from behind BaHau, Net sharp, locked off",
  "Net nods with a small smile and shapes the word slowly with her lips", [T("NE1", "Mẹ nói theo con nhé: Nết.")], ""),
 ("05-04", "Ư", 4, "BUONG_DEM", ["BH1"], "85mm close-up, locked off",
  "BaHau strains to speak, her lips trembling; only a faint broken sound comes; then her brow knots and her eyes drop to the blanket, filling with water", [T("BH1", "Ư…")], ""),
 ("05-05", "Sửa xe đến khuya", 4, "HIEN_DEM", ["NG1"], "35mm wide, locked off",
  "Nghia repairs a customer's motorbike alone under the single bulb on the veranda, late at night", [], "a spanner clinking"),
 ("05-06", "Xe đạp chở hòm đồ nghề", 4, "CONG", ["NG1", "P_XEDAP"], "Wide shot from the courtyard, locked off",
  "At dawn Nghia pedals out of the gate on the old black bicycle, the red toolbox tied on the rack", [], "a bicycle chain"),
 ("05-07", "Đã ai về thăm chưa", 6, "SAN", ["XO1", "NE1"], "50mm two-shot in the courtyard, locked off",
  "BaXoan hands Net a paper tray of ten fresh eggs over the low wall and leans in close", [T("XO1", "Ba nhà kia đã ai về thăm chưa?")], ""),
 ("05-08", "Anh chị bận", 4, "SAN", ["NE1"], "65mm close-up, locked off",
  "Net smiles too quickly and looks away", [T("NE1", "Chắc anh chị bận ạ.")], ""),
 ("05-09", "Tài, Lộc, Kim", 4, "SAN", ["XO1"], "65mm close-up, she looks out toward the empty lane, locked off",
  "BaXoan fans herself and clicks her tongue", [T("XO1", "Bà ấy đẻ được Tài, được Lộc, được cả Kim.")], ""),
 ("05-10", "Còn mỗi Nghĩa", 4, "SAN", ["XO1"], "85mm close-up, locked off",
  "BaXoan stops fanning; her grin drops and her mouth flattens into a thin line", [T("XO1", "Lúc ốm thì còn mỗi Nghĩa.")], ""),
 ("05-11", "Bà nhìn ra cửa", 4, "BUONG", ["BH1"], "50mm medium shot from the foot of the bed, locked off",
  "Inside, BaHau lies propped on pillows, her eyes turned toward the open lattice door and the voices in the courtyard", [], ""),
 ("05-12", "Chợ sớm", 4, "CHO", ["NE1"], "35mm wide, locked off",
  "Before dawn Net carries two baskets of fresh greens on a shoulder pole into the market and kneels to lay them out on a cloth", [], ""),
 ("05-13", "Vuốt tóc con dâu", 6, "BUONG_DEM", ["NE1", "BH1"], "65mm two-shot at the bedside, very slow push-in",
  "Late at night Net has fallen asleep sitting on a stool, her head resting on the edge of the bed; BaHau slowly lifts her LEFT hand and strokes Net's hair", [], "a clock ticking"),
]),
"06": dict(act=1, ten="Tin cây cầu", khi="Sáng hôm sau", noi="Quán nước bà Xoan · spa của Diễm", weak=False, shots=[
 ("06-01", "Xe tay ga dừng", 4, "QUAN", ["HG1"], "35mm wide from across the lane, locked off",
  "Hung pulls up on a scooter at the tea stall, clutch bag under his arm, and drops onto a plastic stool", [], "a scooter engine cutting out"),
 ("06-02", "Bản đồ", 4, "QUAN", ["HG1", "P_BANDO"], "Top-down macro on the low table, locked off",
  "Hung unfolds the planning map among the tea glasses and runs a finger along the dashed bridge line across the river", [], "paper rustling"),
 ("06-03", "Cầu qua đầu làng", 4, "QUAN", ["HG1", "XO1"], "50mm two-shot at the table, locked off",
  "Hung taps the map; BaXoan pours him tea without looking up", [T("HG1", "Cầu bắc qua sông ngay đầu làng.")], ""),
 ("06-04", "Hai chục triệu một mét", 4, "QUAN", ["HG1"], "65mm close-up, locked off",
  "Hung grins and holds up two fingers", [T("HG1", "Hai chục triệu một mét.")], ""),
 ("06-05", "Mảnh vườn", 4, "VUON", [], "Wide shot across the lane, slow pan",
  "The old house's long vegetable garden and the pomelo tree glow in the morning sun, seen from the tea stall", [], ""),
 ("06-06", "Đo đất bằng bước chân", 4, "VUON", ["HG1"], "35mm wide from the lane, locked off",
  "Hung crosses the lane, peers over the low garden wall and paces out the length of the frontage with long counted steps", [], "footsteps on gravel"),
 ("06-07", "Chục tỷ", 4, "QUAN", ["HG1"], "85mm close-up, locked off",
  "Hung stares at the garden, doing sums in his head, lips moving", [T("HG1", "Năm trăm mét. Chục tỷ.")], ""),
 ("06-08", "Bà cụ đang ốm", 4, "QUAN", ["XO1"], "65mm close-up, locked off",
  "BaXoan sets the kettle down hard", [T("XO1", "Đất ấy của bà cụ đang ốm.")], ""),
 ("06-09", "Gọi chị Diễm", 4, "QUAN", ["HG1"], "50mm medium shot, locked off",
  "Hung is already dialling, turning away from her", [T("HG1", "Chị Diễm ạ? Em Hưng đây. Có tin này.")], ""),
 ("06-10", "Tin gì", 4, "SPA", ["DI1"], "50mm medium shot at the manicure table, locked off",
  "Diem, painting her own nails red, answers on speaker without lifting her eyes from her nails", [T("DI1", "Tin gì?")], ""),
 ("06-11", "Đứng bật dậy", 4, "SPA", ["DI1"], "65mm medium close-up, locked off",
  "Diem listens; her eyes widen; she stands up so fast the open bottle of red nail polish tips over on the table", [], "a small bottle falling"),
 ("06-12", "Về thăm mẹ", 4, "SPA", ["DI1"], "50mm medium shot by the mirror wall, locked off",
  "Diem dials at once and speaks sweetly, wiping spilled polish off her fingers", [T("DI1", "Anh ơi, cuối tuần mình về thăm mẹ.")], ""),
 ("06-13", "Tự nhiên lại về", 4, "OTO", ["TA1"], "65mm close-up from the passenger seat, locked off",
  "Tai, in the parked car, frowns at the phone in surprise", [T("TA1", "Tự nhiên lại về?")], ""),
 ("06-14", "Kẻo mất phần", 4, "SPA", ["DI1"], "85mm close-up, slow push-in",
  "Diem looks at her reflection in the mirror and a thin smile spreads across her red lips", [T("DI1", "Về sớm kẻo mất phần.")], ""),
]),
}

# ─────────────────────────────── TIỆN ÍCH ───────────────────────────────
def syl(text):
    return len(re.findall(r"[^\s.,!?…:;]+", text))

def speaker(c):
    if c.startswith("X|"):
        _, desc, voice = c.split("|")
        return "an unnamed person (" + desc.split(",")[0].replace("an unnamed ", "") + ")", voice, None
    per = LOOK[c][0]
    return "@" + per, PEOPLE[per]["voice"], per

def rate_for(c, scene):
    return RATE_SLOW if (not c.startswith("X|") and LOOK[c][0] == "BaHau" and int(scene) >= 14) else RATE

def timing(shot):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    sc = code[:2]
    t, out = LEAD, []
    for c, s in lines:
        d = max(0.8, syl(s) / rate_for(c, sc))
        out.append((c, s, round(t, 1), round(t + d, 1)))
        t += d + GAP
    need = (t - GAP + TAIL) if lines else mind
    dur = next((x for x in OMNI_DURS if x >= max(need, mind)), None)
    cut = round(min(dur, need), 1) if lines else mind
    return out, dur, cut

def has_hau(looks):
    return any(c in LOOK and LOOK[c][0] == "BaHau" for c in looks)

LOOK_SHORT = ("Photoreal feature-film look, Vietnamese rural family drama: ARRI Alexa 35, 24 fps, fine 35mm grain, shallow depth of field, "
              "natural motivated light, restrained truthful acting.")
NEGATIVE = ("Negative: subtitles, captions, on-screen text, logos, watermarks, channel bugs, cuts, duplicate people, extra people in focus, deformed hands, "
            "face, earring or costume change, grey studio backdrop, narrator, background music, stuttered words, Southern accent.")

KEEP = ("earring", "bracelet", "notebook", "key fob", "headband", "hat", "raincoat", "glasses", "tissues", "clutch", "fan", "hospital gown", "áo dài")
def outfit_short(outfit):
    items = [x.strip() for x in outfit.replace(";", ",").split(",")]
    keep = [items[0]] + [x for x in items[1:] if any(k in x for k in KEEP)]
    return ", ".join(dict.fromkeys(keep))

def place_short(place):
    d = PLACES[place][0]
    if len(d) <= 240:
        return d
    head = d.split(":")[0].strip().rstrip(".")
    tail = d.rsplit(";", 1)[1].strip().rstrip(".") if ";" in d else ""
    return head + (". " + tail[0].upper() + tail[1:] if tail else "") + "."

def beats(action, dur):
    parts = [x.strip().rstrip(".") for x in re.split(r";\s+", action) if x.strip()]
    if len(parts) == 1:
        return f"0–{dur}s: {parts[0][0].upper() + parts[0][1:]}."
    step = dur / len(parts); out = []
    for i, x in enumerate(parts):
        a = round(i * step * 2) / 2; b = dur if i == len(parts) - 1 else round((i + 1) * step * 2) / 2
        fa = f"{a:g}"; fb = f"{b:g}"
        out.append(f"{fa}–{fb}s: {x[0].upper() + x[1:]}.")
    return " ".join(out)

def prompt(shot, S):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    act = S["act"]
    timed, dur, _ = timing(shot)
    loc = LOC.get(place)
    out = [f"A single continuous {dur}-second shot, 16:9, one camera angle, no cuts. {LOOK_SHORT} {GRADE[act]}", "",
           "Setting: " + place_short(place) + (f" Match the attached location image ({loc}) for layout and walls." if loc else "")]
    chars = [c for c in looks if c in LOOK]
    props = [c for c in looks if c in PROPS]
    xs = [c for c, _ in lines if c.startswith("X|")]
    if chars:
        out.append("Characters (attached; keep face, outfit and voice exactly; each appears once):")
        for c in chars:
            per, flow, outfit, _, _ = LOOK[c]
            out.append(f"- @{per} = {PEOPLE[per]['vn']}, {PEOPLE[per]['role'].split(', ')[0]}, wearing {outfit_short(outfit)}.")
        for x in dict.fromkeys(xs):
            out.append(f"- Also in frame (not attached): {x.split('|')[1]}.")
        if has_hau(looks) and S.get("weak"):
            out.append(WEAK)
        hau_lines = [c for c, _ in lines if not c.startswith("X|") and LOOK[c][0] == "BaHau"]
        if has_hau(looks) and S.get("mute") and (hau_lines or "lips" in action):
            out.append(MUTE)
    elif xs:
        out.append("In frame: " + " ".join(x.split('|')[1] + "." for x in dict.fromkeys(xs)))
    else:
        out.append("No named characters; any people are distant, blurred, seen from behind or below the waist.")
    if props:
        out.append("Props (attached images, same shape and colour): " + "; ".join(f"{PROPS[p][0].split(' · ')[1]}" for p in props) + ".")
    out += ["", "Action: " + beats(action, dur), "", f"Camera: {cam}."]
    if timed:
        out += ["", "Dialogue (Vietnamese, Northern accent, exact lip-sync, each line once, only the on-screen speaker's lips move):"]
        for c, t, a, b in timed:
            who, voice, per = speaker(c)
            nm = PEOPLE[per]["vn"] if per else who
            note = ""
            if per == "BaHau" and int(code[:2]) >= 14:
                note = " — weak, slow, halting stroke-recovery speech, intended"
            v = ", ".join(voice.split(", ")[:3])
            out.append(f"- {a:.1f}–{b:.1f}s: {nm} says ({v}{note}): {t} (no subtitles)")
        out.append(f"Silence after the last line until {dur}s.")
    else:
        out += ["", ("Dialogue: none; BaHau's lips may tremble silently without sound; all other mouths closed." if has_hau(looks) and "lips" in action
                     else "Dialogue: none; every mouth stays closed.")]
    snd = PLACES[place][1]
    out += ["", f"Audio: {snd}. " + (f"SFX: {extra}. " if extra else "") + "Music: none.", "", NEGATIVE, ""]
    return "\n".join(out)

def ref_prompt(code):
    per, flow, outfit, _, note = LOOK[code]
    return f"Full-body photorealistic character reference of {PEOPLE[per]['face']}, wearing {outfit}{REF_TAIL}"

def edit_prompt(code):
    per, flow, outfit, _, note = LOOK[code]
    return f"Same person, same face and hair, exactly. Now wearing {outfit}. Full body, plain light-grey studio background."

def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)

# ───────────────────────── CỔNG KIỂM TRA (Quality Gate) ─────────────────────────
RISKY = r"viện phí|gửi tiền|\bứng\b|kẹt vốn|nằm viện|\bcọc\b|đền gấp|sổ đỏ|giấy tờ nhà|\bvay\b|\blãi\b|cầm đồ|đánh bạc"
EAR_ON = {"BH1", "BH2"}          # có khuyên
def gate():
    errs, warns = [], []
    prev_cam = None
    used_looks = set()
    for sc, S in SCENES.items():
        n = int(sc)
        for s in S["shots"]:
            code, name, mind, place, looks, cam, action, lines, extra = s
            timed, dur, cut = timing(s)
            if not code.startswith(sc + "-"): errs.append(f"{code}: mã shot không thuộc cảnh {sc}")
            if place not in PLACES: errs.append(f"{code}: bối cảnh {place} chưa khai báo")
            for c in looks:
                if c not in LOOK and c not in PROPS: errs.append(f"{code}: {c} không có trong LOOK/PROPS")
                if c in LOOK: used_looks.add(c)
            if dur is None: errs.append(f"{code}: thoại quá dài, vượt 10 giây")
            # continuity bà Hậu
            for c in looks:
                if c in LOOK and LOOK[c][0] == "BaHau":
                    if c in EAR_ON and 15 <= n <= 29: errs.append(f"{code}: bà Hậu còn khuyên ở cảnh {sc} (mất khuyên 15–29)")
                    if c not in EAR_ON and not (15 <= n <= 29): errs.append(f"{code}: bà Hậu mất khuyên ở cảnh {sc} (chỉ mất ở 15–29)")
            if has_hau(looks) and n >= 2 and not S.get("weak"): errs.append(f"{code}: cảnh {sc} có bà Hậu nhưng chưa bật khóa tay phải yếu (weak=True)")
            if has_hau(looks) and 2 <= n <= 13 and not S.get("mute"): errs.append(f"{code}: cảnh {sc} có bà Hậu nhưng chưa bật khóa chưa nói được (mute=True)")
            if "P_XEMAY" in looks and n > 2: errs.append(f"{code}: xe máy của Nghĩa đã bán ở cảnh 02")
            for c, t in lines:
                if '"' in t or "“" in t: errs.append(f"{code}: thoại có ngoặc kép")
                if not c.startswith("X|") and c not in looks: errs.append(f"{code}: người nói {c} không có trong khung")
                if not c.startswith("X|") and LOOK[c][0] == "BaHau" and 2 <= n <= 13 and not re.fullmatch(r"[Ưư…\s.]+", t):
                    errs.append(f"{code}: bà Hậu nói thành lời ở cảnh {sc} (02–13 chỉ được 'ư…')")
                if syl(t) > 12: warns.append(f"{code}: câu {syl(t)} âm tiết (> 12) — kiểm tra khẩu hình")
                if re.search(RISKY, t.lower()): warns.append(f"{code}: thoại có từ Flow hay chặn ({t}) — bị chặn thì nói giảm")
            if re.search(r"smok|cigarette|banknote|cash|counts out|(stack|pile|bundle)s? of (folded |small |paper )*(notes|money)|alcohol|beer|wine", (cam + " " + action).lower()):
                warns.append(f"{code}: tiền mặt/khói/rượu trong khung — Flow hay chặn")
            if not lines and re.search(r"\b(says|speaks|shouts|calls out|answers)\b", action) and "silently" not in action:
                errs.append(f"{code}: hành động có nói nhưng không có thoại — mâu thuẫn với [DIALOGUE] None")
            if len({c for c, _ in lines}) > 2: errs.append(f"{code}: hơn 2 người nói trong một shot")
            if len(looks) + (1 if LOC.get(place) else 0) > 7: errs.append(f"{code}: quá 7 ảnh tham chiếu (giới hạn Omni)")
            n_named = len([c for c in looks if c in LOOK])
            if n_named >= 3: errs.append(f"{code}: {n_named} nhân vật có tên trong một shot (fk-scriptwriter: tối đa 2)")
            if re.search(r"\\b(sad|angry|happy|hopefully|distaste|relieved|unimpressed|bored|frustration|shame|encouragingly|nervously|lovingly)\\b", action):
                warns.append(f"{code}: tính từ cảm xúc trừu tượng trong hành động — đổi sang biểu hiện cơ thể (fk-scriptwriter mục I)")
            words = len(prompt(s, S).split())
            if words > 280: warns.append(f"{code}: prompt {words} từ (khuyến nghị 100–200)")
            for bad in ('"', "logo", "METACREW"):
                if bad in action: errs.append(f"{code}: hành động chứa '{bad}'")
            if prev_cam == (cam, tuple(looks)): warns.append(f"{code}: trùng cả cách đặt máy lẫn người với shot trước — đổi cỡ cảnh")
            prev_cam = (cam, tuple(looks))
        tot = sum(timing(s)[2] for s in S["shots"])
        if tot < 50: warns.append(f"Cảnh {sc}: dựng {round(tot)} giây (< 50) — phim 30 phút cần trung bình ~60 giây/cảnh")
    pending = [c for c in LOOK if c not in used_looks]
    return errs, warns, pending

# ─────────────────────────────── XUẤT FILE ───────────────────────────────
ACTS = {1: "Phần 1 · Đùn", 2: "Phần 2 · Giành", 3: "Phần 3 · Đuổi", 4: "Phần 4 · Chia"}

def flow_name(c):
    return LOOK[c][1] if c in LOOK else PROPS[c][0]

def refs(s):
    r = [flow_name(c) for c in s[4]]
    if LOC.get(s[3]): r.append(LOC[s[3]])
    return r

def who(c):
    return PEOPLE[LOOK[c][0]]["vn"] if not c.startswith("X|") else c.split("|")[1].split(",")[0].replace("an unnamed ", "")

def main():
    only = sys.argv[1:] or list(SCENES)
    errs, warns, pending = gate()
    data, md = [], [f"# {TITLE} — Danh sách shot (bản 1)", "",
                    "*Sinh bởi `_tools/build_phim.py`.* Flow: **Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash**, 16:9, 720p, x2. "
                    f"Đính kèm đúng các nhân vật/bối cảnh/đạo cụ ghi ở mỗi shot. Tên trên Flow: `{PREFIX}-<shot> · <tên>`.", "",
                    f"Đã viết {len(SCENES)}/30 cảnh. Các cảnh còn lại viết theo đợt, xem `../../CAU_CHUYEN.md`.", ""]
    tot_gen = tot_cut = 0
    for sc, S in SCENES.items():
        md += [f"## Cảnh {sc} · {S['ten']}", f"*{S['khi']} · {S['noi']}*", "",
               "| Shot | Tạo (s) | Dùng (s) | Đính trên Flow | Thoại |", "|---|---|---|---|---|"]
        scene_md = [f"# Cảnh {sc} · {S['ten']}", "", f"**{ACTS[S['act']]}** · {S['khi']} · {S['noi']}", ""]
        flows = []
        for s in S["shots"]:
            for f in refs(s):
                if f not in flows: flows.append(f)
        scene_md += ["## Ảnh tham chiếu cần đính (tên trên Flow)", ""] + [f"- {f}" for f in flows] + ["",
                     "## Bảng shot", "", "| Shot | Tên | Tạo | Dùng | Máy | Đính | Thoại |", "|---|---|---|---|---|---|---|"]
        for s in S["shots"]:
            timed, dur, cut = timing(s)
            tot_gen += dur or 0; tot_cut += cut
            if sc in only:
                write(f"{FILM}/c{sc}/{s[0]}.txt", prompt(s, S))
            att = ", ".join(refs(s)) or "— (Text-to-Video)"
            dl = " / ".join(f"{who(c)}: {t}" for c, t in s[7])
            md.append(f"| {s[0]} · {s[1]} | {dur} | {cut} | {att} | {dl} |")
            scene_md.append(f"| {s[0]} | {s[1]} | {dur}s | {cut}s | {s[5]} | {att} | {dl} |")
            data.append(dict(shot=s[0], scene=sc, name=s[1], duration_s=dur, cut_s=cut, place=s[3],
                             refs=refs(s), lines=[dict(speaker=who(c), text=t, start=a, end=b) for c, t, a, b in timed],
                             prompt_file=f"{FILM}/c{sc}/{s[0]}.txt", model="omni_flash 1.2", aspect="16:9", resolution="720p"))
        md.append("")
        write(f"kich-ban/canh-{sc}.md", "\n".join(scene_md) + "\n")
    n = sum(len(S["shots"]) for S in SCENES.values())
    md.append(f"**Tổng {n} shot · tạo {tot_gen} giây ({tot_gen/60:.1f} phút tín dụng Flow, x2 = {2*tot_gen/60:.1f}) · "
              f"dùng khi dựng ≈ {tot_cut/60:.1f} phút.**")
    write(f"{FILM}/SHOTS.md", "\n".join(md) + "\n")
    write(f"{FILM}/shots.json", json.dumps(data, ensure_ascii=False, indent=1))

    rd = [f"# {TITLE} — Kịch bản từng cảnh", "", "*Sinh bởi `_tools/build_phim.py` từ `CAU_CHUYEN.md`.*", "",
          f"**Đã viết {len(SCENES)}/30 cảnh · {n} shot · dựng ≈ {tot_cut/60:.1f} phút.**", "",
          "| Cảnh | Tên | Phần | Thời điểm (thẻ chữ) | Shot | Dùng (s) |", "|---|---|---|---|---|---|"]
    for sc, S in SCENES.items():
        rd.append(f"| [{sc}](canh-{sc}.md) | {S['ten']} | {ACTS[S['act']]} | {S['khi']} | {len(S['shots'])} | "
                  f"{round(sum(timing(s)[2] for s in S['shots']))} |")
    write("kich-ban/README.md", "\n".join(rd) + "\n")

    nv = [f"# {TITLE} — Nhân vật, bộ đồ và đạo cụ trên Flow", "",
          "*Sinh bởi `_tools/build_phim.py`.* Mỗi bộ đồ là **một nhân vật riêng trên Flow**, đặt đúng tên ở cột *Tên trên Flow*. "
          "Thứ tự tạo: (1) bộ gốc ★ của từng người bằng **Prompt đầy đủ** (Nano Banana Pro, ảnh dọc 9:16); (2) bộ còn lại: đính ảnh bộ gốc "
          "và dùng **Prompt sửa** để giữ nguyên khuôn mặt; (3) đạo cụ: ảnh ngang 16:9; (4) bối cảnh: ảnh ngang 16:9, không người.", "",
          "## Khóa mặt và giọng", "",
          "Mọi bộ đồ của cùng một người dùng **cùng một giọng Flow**. Mười giọng đã chọn khác nhau về giới, tuổi và cao độ; "
          "nghe thử cả mười cạnh nhau trước khi quay, nếu hai giọng gần nhau thì đổi một.", "",
          "| Tag | Nhân vật | Khuôn mặt | Giọng mô tả | Giọng Flow |", "|---|---|---|---|---|"]
    for k, p in PEOPLE.items():
        nv.append(f"| `@{k}` | {p['vn']} | {p['face']} | {p['voice']} | {VOICE[k]} |")
    nv += ["", "## Dấu nhận dạng cố định (để 10 gương mặt không lẫn nhau)", "",
           "| Nhân vật | Màu chủ đạo | Dấu nhận dạng |", "|---|---|---|",
           "| Bà Hậu | nâu → đỏ mận | khăn vấn nhung đen, đôi khuyên vàng (mất ở 15–29), gậy tre từ 15, tay phải yếu từ 02 |",
           "| Nết | xanh than hoa nhí | nốt ruồi ở cằm, tóc buộc thấp, không son |",
           "| Nghĩa | xanh bạc | mười đầu ngón tay đen dầu, vai áo vá |",
           "| Kim | tím → xanh ngọc | vòng vàng hai cổ tay, sổ bìa đen |",
           "| Tài | xám | bụng phệ, chìa khóa ô tô xoay trên ngón tay |",
           "| Diễm | đỏ | móng đỏ dài, kính râm cài tóc, khăn giấy |",
           "| Lộc | xanh nhạt kẻ ô | kính gọng kim loại mảnh, cúc cài kín cổ |",
           "| Ngoan | lam xám | chuỗi hạt gỗ cổ tay trái, búi tóc thấp, mặt mộc |",
           "| Bà Xoan | hoa sặc sỡ | quạt nan giắt cạp quần |",
           "| Hưng | sơ mi hoa | đầu đinh, ví da kẹp nách, thước dây ở thắt lưng |", "",
           f"## {len(LOOK)} bộ đồ", "", "| Mã | Tên trên Flow | Cảnh dùng | Ghi chú | Prompt sửa (từ ảnh gốc) | Prompt đầy đủ |", "|---|---|---|---|---|---|"]
    for c, (per, flow, outfit, scenes, note) in LOOK.items():
        star = "★" in note
        nv.append(f"| {c}{' ★' if star else ''} | {flow} | {scenes} | {note.replace('★ ', '')} | "
                  f"{'— (tạo bằng prompt đầy đủ)' if star else edit_prompt(c)} | {ref_prompt(c)} |")
    nv += ["", "## Đạo cụ (ảnh tham chiếu riêng)", "", "| Mã | Tên trên Flow | Prompt |", "|---|---|---|"]
    for c, (flow, desc) in PROPS.items():
        nv.append(f"| {c} | {flow} | Photorealistic product-style reference photo of {desc}, on a plain light-grey background, soft even light, 16:9, 8K. No text, no logos. |")
    nv += ["", "## Bối cảnh (ảnh tham chiếu riêng, 16:9, không người)", "",
           "Tạo ảnh *Gian giữa nhà bà Hậu* kỹ nhất: bàn thờ ở giữa, giường mẹ bên **trái**, cửa xuống bếp bên **phải**. "
           "Mọi cảnh trong nhà, nhất là Phần 4, khóa theo trục này.", "",
           "| Tên trên Flow | Dùng cho bối cảnh trong script | Prompt |", "|---|---|---|"]
    inv = {}
    for k, v in LOC.items(): inv.setdefault(v, []).append(k)
    for v, ks in inv.items():
        desc = re.sub(r"(Other patients[^.;]*[.;]|,? ?families waiting[^,;.]*)", "", PLACES[ks[0]][0]).replace("A crowded ", "A ")  # ảnh bối cảnh: không người
        nv.append(f"| {v} | {', '.join(ks)} | Photorealistic location reference, completely empty, no people: {desc} 16:9, 8K. No text, no logos. |")
    nv += ["", "## Cảnh nào dùng bộ nào (các cảnh đã viết)", "", "| Cảnh | Bộ đồ và đạo cụ |", "|---|---|"]
    for sc, S in SCENES.items():
        u = []
        for s in S["shots"]:
            for c in s[4]:
                if c not in u: u.append(c)
        nv.append(f"| {sc} | {', '.join(u)} |")
    write("NHAN_VAT_FLOW.md", "\n".join(nv) + "\n")

    kt = ["# Cổng kiểm tra tự động", "", f"Lỗi: **{len(errs)}** · Cảnh báo: **{len(warns)}**", ""]
    kt += [f"- ❌ {e}" for e in errs] + [f"- ⚠️ {w}" for w in warns]
    if pending:
        kt += ["", f"Bộ đồ chưa có shot (sẽ dùng ở các đợt sau): {', '.join(pending)}"]
    write(f"{FILM}/KIEM_TRA.md", "\n".join(kt) + "\n")
    print(n, "shot · tạo", tot_gen, "s · dựng", round(tot_cut), "s ·", len(errs), "lỗi,", len(warns), "cảnh báo")
    for e in errs: print("LỖI", e)
    for w in warns: print("CB", w)
    if pending: print("Chưa dùng:", ", ".join(pending))

if __name__ == "__main__":
    main()
