#!/usr/bin/env python3
"""Cái Lò Trong Bếp — sinh toàn bộ hồ sơ quay từ một nguồn duy nhất.

Chạy (đứng ở thư mục TikTokSeries):
    python3 cai-lo-trong-bep/_san-xuat/_tools/build_phim.py [01 02 ...]
Sinh:  NHAN_VAT_FLOW.md · kich-ban/README.md · kich-ban/canh-NN.md
       film/v1/cNN/NN-SS.txt (prompt dán thẳng vào Flow) · film/v1/SHOTS.md · film/v1/shots.json
       film/v1/KIEM_TRA.md (kết quả cổng kiểm tra tự động)

Chuẩn: Gemini Omni 1.2 Flash · Video → Thành phần (Ingredients) · 16:9 · 720p · x1 · mỗi shot 4–15 giây (3 tín dụng/giây).
Thoại lấy NGUYÊN VĂN từ kịch bản gốc (KICH_BAN_GOC.md), giọng Nam. Sửa ở đây rồi chạy lại; không sửa tay các file sinh ra.
"""
import json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = "film/v1"
MIN_DUR, MAX_DUR = 4, 15            # Omni 1.2 Flash trên Flow: thanh trượt 3–15 giây; script dùng 4–15
RATE = 3.6                          # âm tiết/giây khi nói (an toàn, < 4,5)
LEAD, GAP, TAIL = 0.5, 0.5, 0.9     # im lặng trước câu đầu, giữa hai câu, sau câu cuối
MAX_LEAD, MAX_TAIL = 2.0, 2.6       # câu đầu bắt đầu muộn nhất giây 2,0; lặng sau câu cuối tối đa 2,6 giây (chuẩn: ≤ 3)
CREDIT_PER_S = 3                    # 720p, x1

# ───────────────────────── NHÂN VẬT: khóa mặt + giọng ─────────────────────────
PEOPLE = {
 "Lien": dict(short="a slim 29-year-old Vietnamese woman with her hair in a low bun", vn="Liên", role="a home baker, the daughter-in-law of the house",
   face="a slim, small-framed 29-year-old Vietnamese woman from Saigon, soft oval face, light tan skin, calm tired dark eyes with faint shadows "
        "under them, straight eyebrows, a small beauty mark on her left cheekbone, black hair pulled into a low bun with a few loose strands at "
        "the temples, short clean nails, a light dusting of flour on her forearms",
   voice="woman of 29, soft clear mid-pitched voice, polite and measured; when hurt she speaks lower and slower, never shouting"),
 "Minh": dict(short="a 33-year-old Vietnamese man with short slightly messy hair", vn="Minh", role="her husband, the son of the house",
   face="an easy-going 33-year-old Vietnamese man from Saigon, medium build with slightly rounded shoulders, a gentle rounded face, short "
        "slightly messy black hair, clean-shaven, soft apologetic eyes, a faint old scar across his left eyebrow",
   voice="man of 33, warm medium-low voice, soft and conciliatory, tends to trail off"),
 "BaThu": dict(short="a thin 58-year-old Vietnamese woman with greying hair in a tight low bun", vn="Bà Thu", role="Minh's widowed mother, the owner of the house",
   face="a small, thin, upright 58-year-old Vietnamese woman from Saigon, narrow face with high cheekbones, sharp observant eyes, thin lips, "
        "fine lines around the mouth, black hair streaked with grey pulled into a tight low bun, small gold stud earrings, a pale-green jade "
        "bangle on her left wrist",
   voice="woman of 58, dry firm slightly low voice, brisk and exact, never loud"),
 "Huong": dict(short="a sturdy 35-year-old Vietnamese woman with her hair in a high bun held by a claw clip", vn="Hương", role="the neighbour who sells breakfast from her kitchen",
   face="a sturdy, capable 35-year-old Vietnamese woman from Saigon, round friendly face, sun-tanned skin, lively eyes, a dimple in her right "
        "cheek, black hair twisted into a high bun held by a brown plastic claw clip, strong forearms",
   voice="woman of 35, bright slightly husky voice, quick, practical and kind"),
 "AnhTan": dict(short="a stocky 40-year-old Vietnamese man with a short crew cut", vn="Anh Tấn", role="the man buying the used oven for his new eatery",
   face="a stocky, sun-browned 40-year-old Vietnamese man from Saigon, square honest face, short crew cut, clean-shaven, calm careful eyes, "
        "a ballpoint pen clipped in his shirt pocket",
   voice="man of 40, even polite baritone, matter-of-fact and careful"),
}

# ─────────────── BỘ ĐỒ: mỗi bộ = một nhân vật riêng trên Flow ───────────────
# mã: (người, tên trên Flow, bộ đồ, cảnh dùng, ghi chú)   ★ = bộ gốc tạo bằng prompt đầy đủ
LOOK = {
 "LI1": ("Lien", "Liên · Áo kem tạp dề nâu", "a cream cotton shirt with the sleeves rolled to the elbows, a plain brown canvas bib apron tied at the "
         "waist, dark-grey ankle trousers, plastic house sandals", "01–07, 09, 11", "★ Đồ làm bánh: cả ngày đầu và ba tuần sau"),
 "LI2": ("Lien", "Liên · Áo xanh rêu", "a plain sage-green short-sleeved blouse, dark-grey ankle trousers, flat sandals, no apron, hair in the same low bun",
         "10", "Chiều hôm sau, qua lấy lò"),
 "MI1": ("Minh", "Minh · Sơ mi xanh nhạt", "a pale-blue short-sleeved button-up shirt worn untucked, dark-grey trousers, brown sandals",
         "02–06, 08, 09", "★ Ngày đầu"),
 "MI2": ("Minh", "Minh · Thun xám", "a heather-grey polo shirt, dark-blue trousers, brown sandals", "10", "Chiều hôm sau"),
 "BT1": ("BaThu", "Bà Thu · Áo hoa tím sẫm", "a dark-purple short-sleeved blouse with a small pale floral print and cloth buttons, loose black trousers, "
         "rubber house sandals", "01–06, 08", "★ Ngày đầu"),
 "BT2": ("BaThu", "Bà Thu · Áo xanh cổ vịt", "a dark-teal short-sleeved blouse with tiny white dots, loose black trousers, rubber house sandals",
         "10", "Chiều hôm sau"),
 "BT3": ("BaThu", "Bà Thu · Áo tím nhạt đi chợ", "a soft lilac short-sleeved blouse with a faint white pattern, loose black trousers, flat brown sandals",
         "11", "Ba tuần sau, đi chợ ghé qua"),
 "HU1": ("Huong", "Hương · Áo vàng mù tạt", "a mustard-yellow short-sleeved T-shirt, a navy-and-white checked half apron tied at the waist, black cropped "
         "trousers, rubber clogs, a plain black wristwatch", "06, 07, 09, 10", "★ Một bộ (đồ bán hàng)"),
 "TA1": ("AnhTan", "Anh Tấn · Thun xanh rêu đậm", "a dark-green polo shirt, khaki work trousers, worn sneakers, a yellow steel tape measure clipped to "
         "his belt", "01, 04", "★ Một bộ"),
}

# ─────────── ĐẠO CỤ: ảnh tham chiếu riêng để không đổi hình giữa các shot ───────────
PROPS = {
 "P_LO": ("Đạo cụ · Lò nướng bạc", "a large silver stainless-steel countertop convection oven of about 60 litres with a glass door and a black handle, "
          "three round control knobs in a column on its right side (temperature at the top, function in the middle, a mechanical timer at the "
          "bottom), a small red indicator light, and one small strip of blue masking tape stuck beside the top knob; no brand name, no logo, no "
          "readable text"),
 "P_KHAY": ("Đạo cụ · Khay bánh chuối", "a rectangular aluminium baking tray holding twenty small golden-brown banana cakes in round fluted paper "
            "cups, each topped with a thin slice of caramelised banana"),
 "P_HOP": ("Đạo cụ · Hộp bánh", "small square kraft-paper cake boxes with tuck-in lids, plain and unprinted: some lying flat and unfolded in a stack, "
           "some folded, three of them tied with bright yellow string"),
}
RAW = "aluminium trays of small fluted paper cups filled with pale raw banana batter"

# ───────────────────────────── BỐI CẢNH + ÂM THANH ─────────────────────────────
KITCHEN = ("the ground-floor kitchen of a narrow two-storey tube house in a Saigon alley, seen from the front-door side looking toward the back: "
           "along the left wall a tiled counter with a two-burner gas stove, a sink and, at its far end beside a wall socket, a large silver "
           "countertop oven; against the right-hand wall, under a small window with iron bars, a long wooden baking table; in the middle of the room a small "
           "square dining table with red plastic stools; further back on the right a glass-fronted cupboard and a low rice cabinet; at the back right a narrow tiled staircase with an iron handrail; in the back-left corner the wall is stained dark "
           "with damp under a water-marked ceiling panel")
DOORVIEW = ("the same ground-floor room of the alley house seen from the kitchen looking toward the front: the wooden front door stands open and, "
            "outside it, a dark metal screen door with fine mesh; beyond it a small tiled porch with potted plants and the concrete alley; "
            "a shoe rack, a narrow wall ledge and a low wooden side table beside the door")
PORCH = ("the small tiled front porch of the same narrow alley house seen from the alley: one step up from the concrete lane, a dark metal screen "
         "door with fine mesh set in a pale-green wall, two potted plants, a pair of an older woman's rubber sandals by the step; neighbouring "
         "tube houses with steel roller doors stand close on both sides")
HKITCHEN = ("the roomy ground-floor kitchen of a neighbour who sells breakfast from home, in the same Saigon alley: a long stainless-steel counter "
            "along the wall with a large black oven with a dark glass door standing beside a louvered window, big aluminium stockpots and stacked "
            "plastic baskets, a stainless-steel work table in the middle with a cupboard compartment under it, two metal stools; a side door open "
            "to a small back yard with a water tap")
PLACES = {
 "HEM": ("A narrow residential alley (hẻm) in Saigon very early in the morning just after a night of rain: wet concrete, tangled overhead wires, "
         "dripping awnings, narrow tube houses with steel roller doors and potted plants, a few parked motorbikes with no badges; soft grey "
         "early light.", "water dripping from awnings, sparrows, one distant motorbike"),
 "BEP": (f"Early morning in {KITCHEN}. Soft grey daylight from the open front door mixed with a pale fluorescent tube.",
         "a fluorescent tube humming, a slow water drip in the back corner, a distant motorbike in the alley"),
 "CUA": (f"Early morning: {DOORVIEW}, wet after rain, in soft grey daylight.", "alley ambience through the open door, dripping eaves, sparrows"),
 "HIEN": (f"Morning after rain: {PORCH}; an old motorbike with no badges is parked by the porch; soft overcast daylight, wet concrete.",
          "alley ambience, dripping eaves, sparrows, a distant street vendor's bell"),
 "BEP_TRUA": (f"Late morning in {KITCHEN}. The oven is switched off and dark; three white foam food boxes and a single house key lie on the "
              "dining table; a bar of sunlight now falls in through the open front door.", "a fluorescent tube humming, sparrows outside, a slow water drip"),
 "CUA_TRUA": (f"Late morning: {DOORVIEW}, now dry, with a bar of bright sunlight falling in across the floor.", "alley ambience, sparrows, a distant radio with no melody"),
 "HIEN_TRUA": (f"Late morning: {PORCH}; the concrete is drying in bright hazy sunlight.", "alley ambience, sparrows, a broom sweeping far off"),
 "PHONG": ("A small upstairs bedroom in the same alley house: a double bed with a thin flowered blanket, an open wooden shelf with piles of folded "
           "clothes, a standing fan, a window with a faded curtain; late-morning daylight.", "a standing fan turning, muffled alley sounds"),
 "THU_AM": ("A plain quiet room with bare pale walls and soft even light; nothing else in the room.", "quiet room tone only, no fan, no traffic, no other sound"),
 "BEP_HUONG": (f"Mid-morning in {HKITCHEN}. Clean bright daylight from the window.", "a ceiling fan, sparrows outside the window, a tap dripping in the yard"),
 "BEP_CHIEU": (f"The next afternoon in {KITCHEN}. The counter around the silver oven has been cleared, a white chalk mark is drawn on the "
               "damp-stained wall below the water-marked ceiling panel, and the basin is gone. Flat warm afternoon light from the open front door; "
               "the fluorescent tube is off.", "a quiet house, a wall fan, children playing far down the alley"),
 "CUA_CHIEU": (f"The next afternoon: {DOORVIEW}, dry and dusty in flat warm afternoon light; the door sill is a raised tiled ridge.",
               "alley ambience, children playing far off, a bicycle bell"),
 "BEP_THUE": ("Three weeks later, the same roomy neighbour's kitchen, now half rented as a small bakery corner: on the stainless-steel counter "
              "beside the louvered window a large silver countertop oven stands next to the black oven with the dark glass door; under the "
              "stainless-steel work table a cupboard compartment is closed with a small brass padlock; neat stacks of kraft-paper cake boxes, a "
              "kitchen scale, mixing bowls, one wooden chair. Golden late-afternoon sunlight through the window.",
              "a ceiling fan, an oven fan humming softly, sparrows, late-afternoon alley sounds"),
 "CUA_THUE": ("Three weeks later, the side doorway of that same rented kitchen seen from inside: the door stands open onto the alley in golden "
              "late-afternoon light; a raised tiled door sill.", "late-afternoon alley sounds, a distant vendor's bell"),
}

# Ảnh bối cảnh trên Flow (đính kèm để nhà, bếp, hiên giống nhau giữa các shot)
LOC = {"HEM": "Bối cảnh · Hẻm", "BEP": "Bối cảnh · Bếp nhà bà Thu", "BEP_TRUA": "Bối cảnh · Bếp nhà bà Thu", "BEP_CHIEU": "Bối cảnh · Bếp nhà bà Thu",
       "CUA": "Bối cảnh · Cửa nhà bà Thu", "CUA_TRUA": "Bối cảnh · Cửa nhà bà Thu", "CUA_CHIEU": "Bối cảnh · Cửa nhà bà Thu",
       "HIEN": "Bối cảnh · Hiên nhà bà Thu", "HIEN_TRUA": "Bối cảnh · Hiên nhà bà Thu",
       "BEP_HUONG": "Bối cảnh · Bếp nhà Hương", "BEP_THUE": "Bối cảnh · Bếp thuê của Liên", "CUA_THUE": "Bối cảnh · Bếp thuê của Liên"}
# Prompt tạo ảnh bối cảnh (16:9, không người)
LOC_PROMPT = {
 "Bối cảnh · Hẻm": PLACES["HEM"][0],
 "Bối cảnh · Bếp nhà bà Thu": PLACES["BEP"][0] + " Two trays of raw cake batter and a stack of flat kraft boxes on the baking table.",
 "Bối cảnh · Cửa nhà bà Thu": PLACES["CUA"][0],
 "Bối cảnh · Hiên nhà bà Thu": PLACES["HIEN"][0],
 "Bối cảnh · Bếp nhà Hương": PLACES["BEP_HUONG"][0],
 "Bối cảnh · Bếp thuê của Liên": PLACES["BEP_THUE"][0],
}
VOICE = {"Lien": "(chọn trên Flow)", "Minh": "(chọn trên Flow)", "BaThu": "(chọn trên Flow)", "Huong": "(chọn trên Flow)", "AnhTan": "(chọn trên Flow)"}

GRADE = {1: "Grade: cool damp early-morning tones after a night of rain, muted greens and greys, the oven's small red light the only warm accent.",
         2: "Grade: clean, slightly warmer mid-morning tones, stainless steel and natural skin.",
         3: "Grade: flat warm afternoon tones, soft contrast, dust in the air.",
         4: "Grade: golden late-afternoon tones, warm and gentle.",
         5: "Grade: late-morning tones in the same house, the damp greys now cut by one warm bar of sunlight from the door."}

CINE = ("Photorealistic Vietnamese family drama with an everyday, lived-in look: feature-film cinematography shot on ARRI Alexa 35 with Cooke S4/i "
        "lenses, 24 fps, 16:9 full frame without letterbox bars; motivated natural light, layered depth with foreground elements, true-to-life "
        "Vietnamese skin tones, fine 35mm grain, shallow depth of field. Restrained natural performance with subtle facial movement, like an "
        "award-winning Asian festival film; never CGI, never a video game, never an advertisement.")

AVOID = ("On-screen text, TV channel logos or broadcaster bugs in any corner, character names written on screen, subtitles, captions, logos, "
         "watermarks, brand badges on ovens, motorbikes or phones, readable writing on paper, boxes, phone screens or signs; any cut or second "
         "camera angle; the same person appearing twice, twins or look-alike doubles; extra people in focus; distorted hands or fused fingers; "
         "face, hair or costume changes; plastic or waxy skin; flashing or cutting to an attached reference portrait or a plain grey studio "
         "backdrop; repeated, echoed or stuttered words; an off-screen narrator; background music; a recognisable song; Northern or Central "
         "Vietnamese accents.")

REF_TAIL = ("; plain light-grey studio background, soft even daylight, natural skin texture with pores and fine lines, realistic proportions, 8K. "
            "Not resembling any real person.")

# ─────────────────────────────────── CẢNH ───────────────────────────────────
# S(mã, tên, giây tối thiểu, bối cảnh, [bộ đồ/đạo cụ], máy quay, hành động, [thoại], âm thanh thêm, **tuỳ chọn)
#   thoại = T(mã bộ đồ có mặt trong khung, câu nguyên văn kịch bản, cách nói)  hoặc  T("X|mô tả người|giọng", câu)
#   tuỳ chọn: lead=giây im lặng trước câu đầu · audio_only=True (clip chỉ lấy tiếng) · vo="mã clip tiếng" (tiếng điện thoại lồng khi dựng)
#             overlay="chữ chèn khi dựng"
def T(c, s, how=""):
    return (c, s, how)

def S(code, name, mind, place, looks, cam, action, lines=(), extra="", **kw):
    return dict(code=code, name=name, mind=mind, place=place, looks=list(looks), cam=cam, action=action,
                lines=list(lines), extra=extra, **kw)

NGOC = "X|an unnamed Vietnamese woman of about 32 in a pale-pink blouse standing in a bright room and holding a phone to her ear, her face clearly visible|woman of 32, bright warm hurried voice"

SCENES = {
"01": dict(act=1, ten="Người lạ gõ cửa", khi="6 giờ 40 sáng", noi="Bếp và cửa nhà bà Thu", moc="00:00–02:05", shots=[
 S("01-01", "Hẻm sau mưa", 5, "HEM", [], "35mm wide down the alley, locked off",
   "Nothing moves except water dripping from the awnings; one ground-floor doorway halfway down the alley glows with warm light behind a dark metal screen door",
   overlay="6 giờ 40 sáng"),
 S("01-02", "Núm hẹn giờ", 6, "BEP", ["LI1", "P_LO"], "Macro close-up on the bottom timer knob of the silver oven, locked off, shallow focus",
   "Lien's flour-dusted hand turns the timer knob past the twenty-five-minute mark, then eases it gently back; only Lien's hand and cream sleeve are in frame, her face stays out of frame",
   extra="a mechanical timer ticking"),
 S("01-03", "Băng keo xanh", 4, "BEP", ["LI1", "P_LO"], "Macro close-up on the top knob of the silver oven and the small strip of blue tape beside it, locked off",
   "Lien's flour-dusted fingertip nudges the top knob until its pointer lines up with the strip of blue tape; the small red indicator light glows; only Lien's hand and cream sleeve are in frame, her face stays out of frame"),
 S("01-04", "Bánh trong lò", 4, "BEP", ["P_LO", "P_KHAY"], "65mm close-up through the glass door of the silver oven, locked off",
   "Inside the oven, in a warm orange glow, one small tray of banana cakes slowly rises and turns golden", extra="the soft hum of the oven"),
 S("01-05", "Hai khay bột", 5, "BEP", ["LI1"], "35mm medium-wide across the baking table by the window, locked off",
   f"Lien stands at the baking table levelling the batter in two {RAW} with the back of a spoon; a stack of flat kraft boxes waits beside them; behind her, in the damp back corner, an aluminium basin stands on the floor; she glances back at the oven"),
 S("01-06", "Thau hứng nước", 4, "BEP", [], "Low-angle close-up on the damp back-left corner of the kitchen floor, locked off",
   "A drop of water falls from the water-marked ceiling panel into a half-full aluminium basin, sending out a ring; then another drop", extra="a clear plink of water on metal"),
 S("01-07", "Sáu mươi cái", 8, "BEP", ["LI1"], "50mm medium close-up, locked off",
   "Lien holds her phone pinched between her shoulder and ear and ticks lines in a small green-covered notebook with a pen while she speaks to a customer on the phone",
   [T("LI1", "Dạ, sáu mươi cái. Chị dặn mười một rưỡi em có mặt."), T("LI1", "Mấy hộp buộc dây vàng em để riêng để chị khỏi tìm.")]),
 S("01-08", "Dây vàng", 4, "BEP", ["LI1", "P_HOP"], "Macro insert on the baking table, shallow focus",
   "Lien's flour-dusted hand slides three small kraft boxes tied with bright yellow string away from the stack of flat boxes and sets them apart; only Lien's hand and cream sleeve are in frame, her face stays out of frame"),
 S("01-09", "Tiếng gõ cửa", 4, "BEP", ["LI1"], "65mm close-up, locked off",
   "Lien lowers the phone from her ear, lifts her head and turns toward the front door, puzzled", extra="three knocks on a metal screen door"),
 S("01-10", "Người lạ", 8, "CUA", ["TA1", "LI1"], "50mm over-the-shoulder from behind Lien, AnhTan sharp, locked off",
   "Lien, seen from behind, has pushed the metal screen door half open; AnhTan stands on the porch facing her and the camera, a yellow tape measure in his hand, polite and a little hurried",
   [T("TA1", "Chị cho em hỏi lò nướng cô Thu bán."), T("TA1", "Em qua đo cửa trước, chín giờ xe vô lấy.")]),
 S("01-11", "Lò nướng nào", 4, "CUA", ["LI1"], "85mm close-up at the half-open screen door, locked off",
   "Lien frowns slightly, not understanding", [T("LI1", "Lò nướng nào anh?")]),
 S("01-12", "Tấm ảnh", 4, "CUA", ["TA1", "P_LO"], "Macro insert on a smartphone held out in AnhTan's hand, shallow focus",
   "On the phone's screen is a photograph of the silver oven standing on a kitchen counter, the small strip of blue tape clearly visible beside its top knob; the screen shows only the photo, no text or icons; only AnhTan's hand and dark-green sleeve are in frame, his face stays out of frame"),
 S("01-13", "Chừa lại hai cái khay", 6, "CUA", ["TA1", "LI1"], "50mm two-shot in profile in the doorway, AnhTan on the right, Lien on the left, locked off",
   "AnhTan taps the phone screen with one finger and looks up at her; Lien stares at the phone",
   [T("TA1", "Cái này. Cô dặn chừa lại hai cái khay cho chị.")]),
 S("01-14", "Đèn đỏ", 5, "BEP", ["LI1", "P_LO"], "65mm medium close-up on Lien with the silver oven soft in the background, slow rack focus to the oven",
   "Lien turns her head from the door to look back across the room at her oven; its small red light is still glowing"),
 S("01-15", "Bà Thu xuống", 5, "BEP", ["BT1"], "35mm medium shot from the foot of the tiled staircase, low angle, locked off",
   "BaThu comes down the last steps of the staircase holding a small paper pharmacy bag, sees the visitor at the door and stops on the bottom step",
   [T("BT1", "Ủa, cô hẹn chín giờ mà.")]),
 S("01-16", "Ghé đo", 6, "CUA", ["TA1"], "50mm medium shot, locked off",
   "AnhTan steps in past the metal screen door with an apologetic nod and pulls a length of yellow tape out of the tape measure",
   [T("TA1", "Dạ, lát em có chuyến khác. Em ghé đo rồi qua đón xe.")]),
 S("01-17", "Đo cửa", 4, "CUA", ["TA1"], "Close-up at the door frame, locked off",
   "AnhTan's sun-browned hands stretch a yellow steel tape measure across the full width of the open doorway and hold it against the frame; the markings on the tape are too soft to read; only AnhTan's hands and dark-green sleeves are in frame, his face stays out of frame",
   extra="a steel tape measure rattling"),
 S("01-18", "Mẹ bán cái lò", 5, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien turns to her mother-in-law, her voice quiet and level", [T("LI1", "Mẹ bán cái lò của con hả?")]),
 S("01-19", "Nhấc cái thau", 7, "BEP", ["BT1", "LI1", "TA1"], "35mm wide, Lien standing in the foreground on the left, AnhTan crouching in the background in the damp back-left corner, locked off",
   "BaThu walks past Lien without answering or looking at her, goes to the damp corner where AnhTan is crouching with his tape measure stretched along the floor, and lifts the aluminium basin out of his way with both hands; Lien stands still and watches"),
 S("01-20", "Để người ta đo", 6, "BEP", ["BT1"], "65mm medium close-up, locked off",
   "BaThu holds the basin of water against her hip and speaks without turning her head, her eyes on the floor",
   [T("BT1", "Để người ta đo xong đã. Nước tới chân rồi kìa.")]),
 S("01-21", "Liên nhìn xuống", 4, "BEP", ["LI1"], "85mm close-up, locked off", "Lien slowly lowers her eyes to the floor"),
 S("01-22", "Giọt nước", 5, "BEP", [], "Macro close-up on the floor tiles in the damp corner, locked off",
   "A wet ring on the tiles marks where the basin stood; one drop of water falls from above and lands exactly in the middle of the ring, splashing; the picture holds",
   extra="one sharp drop of water on tile"),
]),
"02": dict(act=1, ten="Bốn triệu hai", khi="Sáng cùng ngày", noi="Bếp nhà bà Thu", moc="02:05–04:35", shots=[
 S("02-01", "Kéo cửa lưới", 5, "CUA", ["LI1"], "35mm medium shot from inside the room, locked off",
   "Through the doorway a man in a dark-green polo walks away down the alley, small and out of focus, seen only from behind; Lien pulls the metal screen door shut and stands a moment with her hand on it",
   extra="a metal screen door clacking shut"),
 S("02-02", "Cái ly đong", 6, "BEP", ["BT1"], "50mm medium shot, locked off",
   "BaThu opens the glass-fronted cupboard, takes a blister strip of pills out of the paper pharmacy bag, then reaches over to the baking table and takes the clear glass measuring cup that stands among the baking things"),
 S("02-03", "Bán bao nhiêu", 4, "BEP", ["LI1"], "65mm medium close-up, locked off",
   "Lien stands with her back to the closed screen door", [T("LI1", "Con hỏi mẹ bán bao nhiêu.")]),
 S("02-04", "Bốn triệu hai", 6, "BEP", ["BT1"], "65mm medium close-up, locked off",
   "BaThu pours drinking water from a plastic jug into the glass measuring cup, watching the water level instead of her daughter-in-law",
   [T("BT1", "Bốn triệu hai. Người ta cọc một triệu.")]),
 S("02-05", "Trả cọc lại", 7, "BEP", ["LI1", "BT1"], "35mm two-shot across the dining table, Lien on the left, BaThu on the right, locked off",
   "Lien steps up to the table and rests her fingertips on it; BaThu keeps her eyes on the glass",
   [T("LI1", "Mẹ trả cọc lại giùm con."), T("LI1", "Con còn hai mẻ. Tuần sau con có đơn tiếp.")]),
 S("02-06", "Dời đơn đi", 8, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu finally looks up and tilts her chin toward the stained ceiling in the corner",
   [T("BT1", "Con dời đơn đi. Cái mái dột tới dây điện rồi."), T("BT1", "Mẹ hẹn thợ thứ hai, tiền đâu mà ứng?")]),
 S("02-07", "Trần nhà", 4, "BEP", [], "Low-angle close-up on the water-marked ceiling panel in the corner, locked off",
   "A brown water stain spreads across the ceiling panel right beside a grey plastic electrical conduit; a drop of water swells at the edge of the stain and hangs there"),
 S("02-08", "Hai triệu tiền nhà", 8, "BEP", ["LI1"], "65mm medium close-up, locked off",
   "Lien answers carefully, counting it out for herself",
   [T("LI1", "Tháng trước con đưa hai triệu tiền nhà."), T("LI1", "Hôm qua con mới hỏi mẹ có cần góp thêm tiền mái không.")]),
 S("02-09", "Để nguyên trong tủ", 9, "BEP", ["BT1", "LI1"], "50mm over-the-shoulder from behind Lien, BaThu sharp, locked off",
   "BaThu sets the jug down a little too hard and faces her",
   [T("BT1", "Thì tháng trước nhà này cũng có ăn, có xài điện nước."), T("BT1", "Hai triệu để nguyên trong tủ cho con coi chắc?")]),
 S("02-10", "Tắt bếp", 6, "BEP", ["LI1"], "50mm medium shot from behind and slightly to the side of Lien at the gas stove, locked off",
   "A kettle is boiling hard on the gas stove; Lien turns the knob off, stands a moment with her back to the room as the steam thins, then turns around",
   extra="a boiling kettle hissing, then going quiet"),
 S("02-11", "Mỗi tháng tám trăm", 7, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien speaks lower than before, steady",
   [T("LI1", "Cái lò đó con mua trước đám cưới."), T("LI1", "Mỗi tháng con trả tám trăm.")]),
 S("02-12", "Đợi đúng ngày lương", 7, "BEP", ["LI1", "BT1"], "50mm two-shot in profile, Lien on the left, BaThu on the right, the silver oven between them in the background, locked off",
   "Lien holds her mother-in-law's eyes; BaThu listens without moving",
   [T("LI1", "Hồi còn nợ ba kỳ, mẹ còn hỏi sao con cứ đợi đúng ngày lương mới dám đi chợ.")]),
 S("02-13", "Mẹ nhớ", 7, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu nods once, dry",
   [T("BT1", "Mẹ nhớ."), T("BT1", "Mẹ cũng nhớ hồi con mang nó vô đây, con nói làm thử ít bánh.")]),
 S("02-14", "Chặt con gà", 7, "BEP", ["BT1", "LI1"], "35mm wide two-shot, Lien on the left, BaThu on the right, the dining table between them crowded with trays, boxes and baking tools that have spilled over from the baking table, locked off",
   "BaThu sweeps one hand over the crowded table that separates them",
   [T("BT1", "Giờ mẹ muốn chặt con gà cũng phải hỏi có đụng vô cái gì của con không.")]),
 S("02-15", "Dọn bàn được mà", 4, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien, almost under her breath", [T("LI1", "Mẹ nói con dọn bàn được mà.")]),
 S("02-16", "Cái ổ cắm nóng", 6, "BEP", ["BT1"], "65mm medium close-up, locked off",
   "BaThu points with her chin at the wall socket behind the oven",
   [T("BT1", "Mẹ nói bao nhiêu lần cái ổ cắm nóng. Con có nghe đâu.")]),
 S("02-17", "Phích cắm ấm", 5, "BEP", ["LI1", "P_LO"], "Macro insert on the wall socket beside the silver oven, shallow focus",
   "Lien's hand reaches in and lays two fingers on the oven's plug in the wall socket, feels it for a second, then pulls back quickly; only Lien's hand and cream sleeve are in frame, her face stays out of frame"),
 S("02-18", "Mẹ nói với ai", 8, "BEP", ["LI1"], "65mm medium close-up beside the oven, locked off",
   "Lien rubs her fingertips together, then looks up",
   [T("LI1", "Mẹ lo cái ổ thì hôm nay con ngưng dùng ổ đó."), T("LI1", "Còn cái lò, mẹ nói với ai trước khi bán?")]),
 S("02-19", "Uống hết nước", 5, "BEP", ["BT1"], "50mm medium shot at the sink, locked off",
   "BaThu swallows her two morning tablets, drinks the whole measuring cup of water without hurry, and sets the empty glass down in the sink"),
 S("02-20", "Chồng con rồi", 4, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu, plainly, as if it settles everything", [T("BT1", "Mẹ nói với chồng con rồi.")]),
 S("02-21", "Liên đứng im", 4, "BEP", ["LI1"], "85mm close-up, very slow push-in",
   "Lien does not move; her eyes shift toward the front door as an engine approaches outside", extra="a small motorbike pulling up outside and stopping"),
 S("02-22", "Dựng lại đôi dép", 7, "HIEN", ["MI1"], "50mm medium shot from inside through the fine mesh of the closed metal screen door, the mesh a soft dark veil in the foreground, locked off",
   "On the porch Minh takes off his helmet and hangs it on the motorbike mirror, a plastic bag with three white foam food boxes swinging from his wrist; almost without thinking he bends and sets his mother's rubber sandals neatly side by side by the step"),
]),
"03": dict(act=1, ten="Ba hộp xôi", khi="Sáng cùng ngày", noi="Bếp nhà bà Thu", moc="04:35–06:55", shots=[
 S("03-01", "Ba hộp xôi", 6, "BEP", ["MI1", "BT1"], "35mm medium-wide, Minh standing on the left of the dining table, BaThu seated on the right, locked off",
   "Minh comes in and sets three white foam food boxes held shut with rubber bands on the dining table; BaThu sits on a red stool; he slides the box with a small handwritten sticker on its lid next to her hand"),
 S("03-02", "Ăn miếng rồi uống thuốc", 7, "BEP", ["MI1"], "65mm medium close-up, locked off",
   "Minh keeps busy with the boxes and the plastic bag, speaking brightly to his mother first, then toward his wife without quite looking at her",
   [T("MI1", "Mẹ ăn miếng rồi uống thuốc."), T("MI1", "Em cũng ăn đi, anh lấy thêm chả cho em.")]),
 S("03-03", "Anh biết chưa", 4, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien stands by the oven and does not look at the food", [T("LI1", "Anh biết mẹ bán lò chưa?")]),
 S("03-04", "Đèn đỏ vẫn sáng", 5, "BEP", ["MI1", "P_LO"], "65mm medium close-up on Minh, the silver oven soft in the foreground edge of the frame, locked off",
   "Minh's hands stop on the plastic bag; his eyes go to the oven, whose small red light is still on"),
 S("03-05", "Tính đăng thử", 6, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh shrugs a little, eyes moving between the two women", [T("MI1", "Mẹ có nói tính đăng thử. Anh tưởng còn hỏi em.")]),
 S("03-06", "Con bảo cứ nhận cọc", 6, "BEP", ["BT1", "MI1"], "50mm two-shot, BaThu seated on the right, Minh standing on the left, locked off",
   "BaThu looks up at her son, flat and exact",
   [T("BT1", "Mẹ hỏi con trước mặt người ta. Con bảo mẹ cứ nhận cọc.")]),
 S("03-07", "Con tưởng", 5, "BEP", ["MI1"], "65mm medium close-up, locked off",
   "Minh, quickly, to his mother", [T("MI1", "Thì con tưởng mẹ nói chuyện với Liên rồi.")]),
 S("03-08", "Mẹ nhắn rõ", 6, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu does not raise her voice", [T("BT1", "Mẹ nhắn rõ vợ con mà biết thì nó lại không chịu.")]),
 S("03-09", "Liên nghe", 4, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien's jaw tightens; her eyes move slowly from her mother-in-law to her husband"),
 S("03-10", "Dây thun đứt", 5, "BEP", ["MI1"], "Macro insert on the dining table, shallow focus",
   "Minh's fingers pull at the rubber band around a white foam food box; the band snaps and flicks against the edge of the table; only Minh's hands and pale-blue sleeves are in frame, his face stays out of frame",
   extra="a rubber band snapping"),
 S("03-11", "Nói từ từ", 5, "BEP", ["MI1"], "65mm medium close-up, locked off",
   "Minh glances toward the front door and lowers his voice", [T("MI1", "Giờ mình nói từ từ. Đứng ngoài cửa nghe hết.")]),
 S("03-12", "Vậy vô đây", 7, "BEP", ["LI1", "MI1"], "35mm two-shot, Lien on the left by the dining table, Minh on the right nearer the door, locked off",
   "Lien pulls a red stool out from the dining table and leaves it between them; Minh stays standing where he is",
   [T("LI1", "Vậy vô đây. Anh đứng đây nói với em.")]),
 S("03-13", "Tối qua", 5, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien, evenly", [T("LI1", "Tối qua em nói gì với anh trước khi ngủ?")]),
 S("03-14", "Sáng em làm bánh", 5, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh hesitates, searching", [T("MI1", "Em nói… sáng em làm bánh.")]),
 S("03-15", "Trông mẻ thứ hai", 8, "BEP", ["LI1"], "65mm medium close-up, locked off",
   "Lien does not take her eyes off him",
   [T("LI1", "Em hỏi anh trông mẻ thứ hai để em gấp hộp."), T("LI1", "Anh còn nói cứ ngủ đi, sáng anh phụ.")]),
 S("03-16", "Lúc đó anh biết chưa", 5, "BEP", ["LI1", "MI1"], "50mm over-the-shoulder from behind Minh, Lien sharp, locked off",
   "Lien takes half a step toward him", [T("LI1", "Lúc đó anh biết mấy giờ họ tới lấy chưa?")]),
 S("03-17", "Cái muỗng cong", 6, "BEP", ["MI1", "BT1"], "50mm two-shot, Minh standing on the left, BaThu seated on the right at the dining table, locked off",
   "Minh looks to his mother; BaThu opens her foam box and, without looking up, flattens a bent white plastic spoon with her thumb"),
 S("03-18", "Anh tính sáng nói", 6, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh, weakly, to his wife", [T("MI1", "Anh tính sáng nói. Nói tối qua em thức cả đêm.")]),
 S("03-19", "Chuông lò", 4, "BEP", ["P_LO"], "Macro close-up on the bottom timer knob of the silver oven, locked off",
   "The timer knob clicks round to zero and a bell rings once; the small red indicator light goes out", extra="one bright mechanical oven bell: ding"),
 S("03-20", "Bê khay nóng", 8, "BEP", ["LI1", "MI1", "P_LO", "P_KHAY"], "35mm medium-wide, Lien on the left at the silver oven, Minh on the right, locked off",
   "Lien, wearing her dark-blue quilted oven mitts, opens the silver oven and lifts out the hot tray of banana cakes; Minh reaches out both hands to take it from her; she turns the tray away from him and sets it down on the clear end of the baking table"),
 S("03-21", "Giờ em thức rồi", 7, "BEP", ["LI1"], "65mm medium close-up, steam rising from the tray at the bottom of the frame, locked off",
   "Lien, still in the oven mitts, looks straight at her husband",
   [T("LI1", "Giờ em thức rồi."), T("LI1", "Anh qua nói với người mua cái lò vẫn đang dùng đi.")]),
 S("03-22", "Dừng một nhịp", 8, "CUA", ["MI1", "BT1"], "35mm wide from the kitchen toward the front door, BaThu seated in the foreground at the dining table, locked off",
   "Minh walks to the front door and reaches for the metal screen door; in the foreground BaThu taps the lid of his food box twice with her plastic spoon; he stops with his hand on the door for one beat, then turns and comes back to the dining table"),
 S("03-23", "Liên nhìn", 4, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien watches him sit down; she pulls off one oven mitt, slowly"),
]),
"04": dict(act=1, ten="Vợ em đồng ý rồi", khi="Sáng cùng ngày", noi="Hiên nhà bà Thu", moc="06:55–09:20", shots=[
 S("04-01", "Tấn quay lại", 5, "HIEN", ["TA1"], "35mm wide along the alley toward the porch, locked off",
   "AnhTan walks back up the alley toward the house with his phone in his hand; far behind him at the mouth of the alley a small cargo truck waits, out of focus"),
 S("04-02", "Găng lò trên bậu cửa", 5, "CUA", ["LI1"], "50mm medium shot from inside, locked off",
   "Lien lays her two dark-blue quilted oven mitts on the narrow wall ledge beside the door, pushes the metal screen door open and steps out onto the porch alone"),
 S("04-03", "Xin hủy", 8, "HIEN", ["LI1", "TA1"], "50mm two-shot on the porch, AnhTan on the left standing in the alley, Lien on the right one step up beside the screen door, locked off",
   "Lien holds her hands together in front of her apron and speaks politely and firmly; AnhTan listens",
   [T("LI1", "Anh cho em xin hủy. Lò em đang dùng."), T("LI1", "Tiền cọc em hỏi nhà em trả lại anh ngay.")]),
 S("04-04", "Gọi anh Minh ra", 4, "HIEN", ["TA1"], "65mm medium close-up, locked off",
   "AnhTan, uncomfortable but calm", [T("TA1", "Chị gọi anh Minh ra giúp em.")]),
 S("04-05", "Em từng tới nhà", 8, "HIEN", ["TA1"], "85mm close-up, slow push-in",
   "AnhTan explains himself carefully, looking at the ground, then at her",
   [T("TA1", "Hôm qua em hỏi kỹ vì em từng tới nhà mua đồ rồi hai vợ chồng cãi nhau ngay trước mặt.")]),
 S("04-06", "Em tìm cái khác", 6, "HIEN", ["TA1", "LI1"], "50mm over-the-shoulder from behind Lien, AnhTan sharp, locked off",
   "AnhTan opens one hand, as if to show he has nothing to hide", [T("TA1", "Em có nói nếu chị chưa biết thì thôi, em tìm cái khác.")]),
 S("04-07", "Sau cửa lưới", 4, "HIEN", ["MI1"], "50mm medium shot from the porch, locked off",
   "Minh has come to stand just inside the closed metal screen door; the fine dark mesh softly veils his figure; he does not come out"),
 S("04-08", "Cứ qua coi mà", 5, "HIEN", ["MI1"], "85mm close-up from the porch through the fine mesh of the screen door, his mouth clearly visible, locked off",
   "Minh speaks to the buyer from behind the screen door with an uneasy half-smile", [T("MI1", "Bữa qua em nói cứ qua coi mà anh.")]),
 S("04-09", "Bấm phát", 5, "HIEN", ["TA1"], "65mm close-up on AnhTan's hands and phone, his face soft above them, locked off",
   "AnhTan scrolls through a chat on his phone with his thumb, taps a voice message and holds the phone out flat between himself and the woman facing him, its speaker turned up; the screen faces away from the camera; his mouth stays closed",
   vo="04-A1"),
 S("04-10", "Liên nghe", 9, "HIEN", ["LI1"], "Medium close-up at eye level, static camera; Lien stands on the porch with the dark metal screen door just behind her",
   "Lien listens to a phone held out by someone outside the frame. She starts with her eyes slightly lowered. Halfway through the shot her breathing catches and she looks up toward her husband, off camera to the right. She holds his gaze. Restrained natural performance, subtle facial movement, mouth closed",
   vo="04-A1"),
 S("04-11", "Bàn tay trên cửa lưới", 4, "HIEN", ["MI1"], "Macro close-up on the inside of the dark metal screen door, shallow focus",
   "Minh's hand in a pale-blue short sleeve rests flat against the fine metal mesh from the inside; the fingers slowly curl and tighten on the mesh; only Minh's hand and forearm are in frame, his face stays out of frame",
   vo="04-A1"),
 S("04-A1", "TIẾNG · Minh ghi âm", 9, "THU_AM", ["MI1"], "65mm medium close-up, locked off",
   "Minh stands still and records a voice message, holding his phone flat just below his chin and speaking toward it in a low easy voice",
   [T("MI1", "Dạ, anh cứ chuyển cọc cho mẹ em."), T("MI1", "Vợ em đồng ý rồi."), T("MI1", "Sáng anh tới em nói cô ấy dọn khay ra trước.")],
   audio_only=True),
 S("04-12", "Tắt loa", 4, "HIEN", ["TA1"], "65mm medium close-up, locked off",
   "AnhTan taps the phone to stop the message, lowers it and looks down, embarrassed", extra="next door a steel roller door is hauled open with a long rattle"),
 S("04-13", "Đồng ý hồi nào", 6, "HIEN", ["LI1"], "85mm close-up, locked off",
   "Lien waits, perfectly still, her eyes fixed on her husband off camera, until the rattling noise next door has died away completely; only then does she speak, quietly",
   [T("LI1", "Vợ anh đồng ý hồi nào?")], extra="the rattle of a steel roller door fading to silence", lead=2.0),
 S("04-14", "Em sẽ đồng ý", 6, "HIEN", ["MI1"], "85mm close-up from the porch through the fine mesh of the screen door, his mouth clearly visible, locked off",
   "Minh, behind the screen door, cannot hold her eyes for long", [T("MI1", "Anh nghĩ nếu nói rõ tiền sửa mái, em sẽ đồng ý.")]),
 S("04-15", "Lúc nào để nghe", 6, "HIEN", ["LI1"], "85mm close-up, locked off",
   "Lien, without raising her voice", [T("LI1", "Rồi anh có dành cho em lúc nào để nghe cái chuyện đó không?")]),
 S("04-16", "Thả tay", 7, "HIEN", ["MI1"], "65mm medium close-up from the porch, locked off",
   "Minh lays his palm on the inside of the screen door and begins to push it open a few centimetres, then lets it swing back and drops his hand"),
 S("04-17", "Cho cô tới chín giờ", 6, "HIEN", ["BT1", "MI1"], "50mm medium shot from the porch, locked off",
   "BaThu appears at her son's side, pushes the screen door half open herself and speaks to the buyer over the step; Minh stays a little behind her",
   [T("BT1", "Tấn, con cho cô tới chín giờ. Cô nói chuyện trong nhà.")]),
 S("04-18", "Xe em đã gọi rồi", 7, "HIEN", ["TA1"], "65mm medium close-up, locked off",
   "AnhTan nods respectfully to the older woman and glances back toward the mouth of the alley",
   [T("TA1", "Dạ. Xe em đã gọi rồi."), T("TA1", "Tới chín giờ anh chị nhắn em một tiếng.")]),
 S("04-19", "Hai trăm tiền xe", 8, "HIEN", ["TA1", "LI1"], "50mm two-shot on the porch, AnhTan on the left, Lien on the right, locked off",
   "AnhTan types on his phone as he speaks, then shows he has sent something; Lien nods once",
   [T("TA1", "Nếu hủy em xin lại cọc với hai trăm tiền xe."), T("TA1", "Em gửi chị cái tin báo giá của tài xế.")]),
 S("04-20", "Em nhắn anh", 4, "HIEN", ["LI1"], "85mm close-up, locked off", "Lien, simply", [T("LI1", "Dạ. Em nhắn anh.")]),
 S("04-21", "Tấn đi", 5, "HIEN", ["TA1"], "35mm wide along the alley, locked off",
   "AnhTan walks away down the alley toward the small cargo truck waiting at its mouth, seen from behind, growing small"),
 S("04-22", "Để cửa mở", 6, "CUA", ["LI1", "BT1"], "50mm two-shot at the doorway from inside, Lien on the left just inside the door, BaThu on the right with her hand on the wooden front door, locked off",
   "BaThu starts to swing the wooden front door shut; Lien stops her with a few quiet words",
   [T("LI1", "Mẹ để cửa mở giùm con. Trong bếp nóng.")]),
 S("04-23", "Chiếc lò đã tắt", 6, "BEP", ["BT1", "P_LO"], "50mm medium shot, BaThu in the foreground by the door, the silver oven sharp across the room, locked off",
   "BaThu looks back across the room at the silver oven: its red light is off and it stands silent; after a moment she takes her hand off the door and leaves it open"),
]),
"05": dict(act=1, ten="Nói kẹt xe đi", khi="Sáng cùng ngày", noi="Bếp nhà bà Thu", moc="09:20–11:45", shots=[
 S("05-01", "Chia lại bột", 6, "BEP", ["LI1"], "50mm medium shot at the baking table, locked off",
   f"Lien sets one of the {RAW} on a small kitchen scale and, with a spoon, moves batter from an over-full cup into a low one, evening them out, her face closed"),
 S("05-02", "Hộp gấp kiểu nào", 6, "BEP", ["MI1", "LI1"], "35mm two-shot across the baking table, Lien on the left at the scale, Minh on the right, locked off",
   "Minh comes around the table and picks up the stack of flat kraft boxes, turning the top one over in his hands",
   [T("MI1", "Hộp gấp kiểu nào? Anh phụ.")]),
 S("05-03", "Chuyển lại tiền cọc", 5, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien does not look up from the scale", [T("LI1", "Anh chuyển lại tiền cọc cho người ta trước đi.")]),
 S("05-04", "Tới thứ sáu", 7, "BEP", ["MI1"], "65mm medium close-up, locked off",
   "Minh, apologetic, the boxes still in his hands",
   [T("MI1", "Mẹ chuyển tiền đó cho thợ rồi."), T("MI1", "Tài khoản anh tới thứ sáu mới có lương.")]),
 S("05-05", "Khoản sửa xe", 5, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien looks up at last", [T("LI1", "Anh có khoản để dành sửa xe.")]),
 S("05-06", "Minh không nói", 5, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh opens his mouth slightly, closes it again and looks down at the boxes in his hands; he says nothing"),
 S("05-07", "Sao anh biết", 6, "BEP", ["LI1", "MI1"], "50mm two-shot, Lien on the left, Minh on the right, locked off",
   "Lien puts the unfolded box she was holding down on the baking table and turns fully toward him",
   [T("LI1", "Sao anh biết mẹ đã chuyển cho thợ?")]),
 S("05-08", "Mẹ bấm mã hay sai", 6, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh, as if it were a small practical thing", [T("MI1", "Anh chuyển giùm tối qua. Mẹ bấm mã hay sai.")]),
 S("05-09", "Liên nhìn anh", 5, "BEP", ["LI1"], "85mm close-up, very slow push-in",
   "Lien looks at her husband for a long moment without a word", extra="a phone starts to vibrate on a wooden table"),
 S("05-10", "Điện thoại reo", 5, "BEP", ["LI1"], "50mm medium shot, locked off",
   f"A phone buzzes on the baking table beside a dusting of flour; Lien wipes her hand on her apron and picks it up, her eyes going to the two {RAW} still waiting",
   extra="a phone vibrating"),
 S("05-11", "Nói kẹt xe đi", 5, "BEP", ["MI1", "LI1"], "50mm two-shot, Lien on the left, Minh on the right, locked off",
   "Minh leans in close to her ear and whispers; Lien steps away from him toward the light of the door, the phone already rising to her ear",
   [T("MI1", "Nói kẹt xe đi.", "whispering close to her ear")]),
 S("05-12", "Bếp nhà em trục trặc", 8, "BEP", ["LI1"], "65mm medium close-up, phone at her ear, daylight from the door on her face, locked off",
   "Lien speaks to her customer on the phone, plainly and without excuses",
   [T("LI1", "Chị Ngọc, bếp nhà em có trục trặc."), T("LI1", "Mẻ đầu ra rồi, em đang kiếm chỗ nướng hai mẻ sau.")]),
 S("05-13", "Mười giờ em gọi lại", 9, "BEP", ["LI1"], "85mm close-up, phone at her ear, locked off",
   "Lien keeps her voice level, one hand flat on the baking table",
   [T("LI1", "Mười giờ em gọi lại cho chị."), T("LI1", "Nếu chậm hơn mười hai giờ, em báo ngay để chị còn kịp mua chỗ khác.")]),
 S("05-14", "Nghe chị Ngọc", 9, "BEP", ["LI1"], "65mm profile close-up from her phone side, the trays of raw batter soft in the background, locked off",
   "Lien listens to the voice on the phone with her mouth closed, her eyes on the trays of raw batter; she nods twice, small nods", vo="05-A1"),
 S("05-A1", "TIẾNG · Chị Ngọc qua điện thoại", 9, "THU_AM", [], "65mm medium close-up, locked off",
   "A woman stands still and talks on the phone, warm but in a hurry",
   [T(NGOC, "Mười hai giờ chị còn xoay được."), T(NGOC, "Em gọi đúng mười giờ giùm chị."), T(NGOC, "Chị đang bận thay đồ cho con bé.")],
   audio_only=True),
 S("05-15", "Dạ em nhớ", 4, "BEP", ["LI1"], "85mm close-up, phone at her ear, locked off", "Lien, quietly", [T("LI1", "Dạ. Em nhớ.")]),
 S("05-16", "Cúp máy", 5, "BEP", ["LI1", "P_LO"], "50mm medium shot, the dark silver oven behind her, locked off",
   "Lien lowers the phone, breathes out, and looks at the silent oven, then at the open front door"),
 S("05-17", "Tin nhắn cũ", 6, "BEP", ["LI1"], "Macro insert on a smartphone in Lien's flour-dusted hand, shallow focus",
   "Lien's thumb scrolls up an old chat; a photo in the chat shows a black oven with a dark glass door beside a louvered window; the thumb hovers, then taps the call button; the chat bubbles are soft blurs with no readable words; only Lien's hand and cream sleeve are in frame, her face stays out of frame",
   overlay="Tin nhắn cũ — Liên: «Để em»"),
 S("05-18", "Gọi chị Hương", 8, "BEP", ["LI1"], "65mm medium close-up, phone at her ear, locked off",
   "Lien speaks into the phone, businesslike, already reaching for a tray lid with her free hand",
   [T("LI1", "Chị Hương, bếp chị sáng nay mấy giờ trống?"), T("LI1", "Em hỏi thuê hai mẻ. Chị tính tiền giúp em luôn.")]),
 S("05-19", "Gập nhầm mép", 7, "BEP", ["MI1", "P_HOP"], "50mm medium shot, Minh alone at the far end of the baking table, locked off",
   "Minh picks up one flat kraft box and folds it, bending it along the wrong edge; he notices, stops, and opens it flat again"),
 S("05-20", "Đường gấp trắng", 4, "BEP", ["MI1", "P_HOP"], "Macro insert on the kraft box lid in Minh's fingers, shallow focus",
   "A pale white crease now scars the brown lid of the kraft box straight across the middle; Minh's thumb tries to smooth it and cannot; only Minh's hands and pale-blue sleeves are in frame, his face stays out of frame"),
]),
"06": dict(act=1, ten="Em hỏi anh ba lần", khi="Sáng cùng ngày", noi="Bếp nhà bà Thu", moc="11:45–14:45", shots=[
 S("06-01", "Hương sang", 6, "CUA", ["HU1"], "50mm medium shot from inside toward the open door, locked off",
   "Huong appears in the open doorway carrying two flat aluminium tray lids, looks into the kitchen, raises her eyebrows and points at the trays with a questioning tilt of her head; her mouth stays closed"),
 S("06-02", "Chuyện trong nhà", 6, "BEP", ["BT1", "LI1"], "35mm two-shot, Lien on the left behind the baking table, BaThu on the right standing at its corner between the trays and the door, locked off",
   "BaThu plants one hand on the corner of the table, blocking the way, and speaks to her daughter-in-law without looking at the visitor",
   [T("BT1", "Liên, chuyện trong nhà, con để nhà mình nói xong đã.")]),
 S("06-03", "Mở lò sẵn", 6, "CUA", ["HU1"], "65mm medium close-up in the doorway, locked off",
   "Huong answers the older woman with easy respect, then turns her eyes to the younger woman inside and softens",
   [T("HU1", "Con qua mở lò sẵn bên kia."), T("HU1", "Em bê từ từ cũng được.")]),
 S("06-04", "Đặt nắp xuống", 5, "BEP", ["HU1", "LI1"], "35mm medium-wide, Lien on the left behind the baking table, Huong on the right nearer the front door, locked off",
   "Huong sets the two aluminium lids down on the baking table, touches Lien's elbow briefly, and walks out through the front door"),
 S("06-05", "Giữ mép nắp", 6, "BEP", ["LI1", "BT1"], "50mm close two-shot over the baking table, Lien on the left, BaThu on the right, hands and faces, locked off",
   f"Lien lowers a lid over the first of the {RAW}; BaThu's hand with the jade bangle comes down and holds the edge of the lid so it cannot close"),
 S("06-06", "Hủy cả hai bên", 6, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu, her hand out of frame still on the lid",
   [T("BT1", "Mẹ đã hẹn thợ rồi."), T("BT1", "Con tính để mẹ gọi hủy cả hai bên hả?")]),
 S("06-07", "Thợ cứ tới coi mái", 9, "BEP", ["LI1"], "65mm medium close-up, locked off",
   "Lien lays it out one point at a time, calm, as if reading from her notebook",
   [T("LI1", "Thợ cứ tới coi mái."), T("LI1", "Con muốn xem báo giá rồi vợ chồng con góp."), T("LI1", "Anh Minh trả tiền cho người mua.")]),
 S("06-08", "Chia nửa cái nhà", 9, "BEP", ["BT1", "LI1"], "50mm over-the-shoulder from behind Lien, BaThu sharp, locked off",
   "BaThu gives a short dry laugh through her nose and looks her up and down",
   [T("BT1", "Tiền nó với tiền con, chia ra nghe hay quá."), T("BT1", "Lúc dọn vô ở, mẹ có chia nửa cái nhà ra cho hai đứa trả không?")]),
 S("06-09", "Buông tay", 4, "BEP", ["LI1", "BT1"], "Macro insert on the tray lid on the baking table, shallow focus",
   "Two hands rest on one aluminium tray lid: Lien's hand on the left at a cream sleeve and BaThu's hand on the right at a dark-purple floral sleeve with a jade bangle; Lien's hand lets go and withdraws; BaThu's hand stays; only the hands and sleeves are in frame, both faces stay out of frame"),
 S("06-10", "Con nghe thiệt", 6, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien, low and slow", [T("LI1", "Hồi dọn vô, mẹ nói con cứ coi đây là nhà. Con nghe thiệt.")]),
 S("06-11", "Cái bàn sát cửa sổ", 9, "BEP", ["LI1", "BT1"], "50mm two-shot in profile, Lien on the left, BaThu on the right, locked off",
   "Lien points with her open hand at the baking table under the window; BaThu's eyes follow, then drop",
   [T("LI1", "Ba mất, con còn đem cái bàn làm bánh ra sát cửa sổ để mẹ có chỗ ngồi ăn dưới bếp."), T("LI1", "Mẹ nhớ không?")]),
 S("06-12", "Mẹ nhớ bữa đó", 7, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu's face stays hard, but her voice is rougher",
   [T("BT1", "Mẹ nhớ bữa đó."), T("BT1", "Mẹ cũng nhớ sau đám tang, cái gì trong nhà hư là mẹ gọi thợ.")]),
 S("06-13", "Công chuyện có tự hết đâu", 7, "BEP", ["BT1"], "65mm medium close-up, the stained ceiling corner soft behind her, locked off",
   "BaThu glances up at the damp ceiling, then back",
   [T("BT1", "Tiền thiếu mẹ đi mượn."), T("BT1", "Ba nó mất rồi, công chuyện có tự hết đâu.")]),
 S("06-14", "Chuyện của mẹ", 6, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien, not accusing, really asking", [T("LI1", "Vậy lúc con hỏi có cần góp thêm, sao mẹ nói chuyện của mẹ?")]),
 S("06-15", "Khóa chốt", 5, "BEP", ["LI1", "BT1"], "Macro insert on the tray lid on the baking table, shallow focus",
   "BaThu's hand with the jade bangle, on the right, lifts off the aluminium lid; Lien's hands, on the left at cream sleeves, press the lid down and snap the two side clasps shut, one after the other; only the hands and sleeves are in frame, both faces stay out of frame",
   extra="two metal clasps clicking shut"),
 S("06-16", "Ngửa tay xin", 9, "BEP", ["BT1"], "85mm close-up, locked off",
   "BaThu, dry, her voice starting to shake before she steadies it",
   [T("BT1", "Cái gì cũng ngửa tay xin tụi con,"), T("BT1", "tới lúc muốn làm cái gì trong nhà mình cũng phải chờ tụi con gật đầu hả?")]),
 S("06-17", "Đồ con kiếm tiền", 7, "BEP", ["LI1"], "65mm medium close-up, the silver oven behind her shoulder, locked off",
   "Lien stands straight beside her oven",
   [T("LI1", "Cái lò là đồ con kiếm tiền."), T("LI1", "Mẹ gọi cho người lạ trước khi gọi cho con.")]),
 S("06-18", "Ai phải đứng trước cửa xin", 6, "BEP", ["LI1", "BT1"], "50mm two-shot, Lien on the left, BaThu on the right, locked off",
   "Lien tilts her head toward the front door; BaThu looks away first",
   [T("LI1", "Mẹ thử nghĩ coi, sáng nay ai là người phải đứng trước cửa xin?")]),
 S("06-19", "Hai túi nguyên liệu", 6, "BEP", ["MI1", "LI1", "BT1"], "35mm wide, Lien on the left, BaThu on the right, locked off",
   "Minh lifts two cloth bags of baking ingredients from the floor and sets them down on the end of the baking table exactly between the two women, then stands there between them"),
 S("06-20", "Lát vợ chồng con tính", 7, "BEP", ["MI1"], "65mm medium close-up, locked off",
   "Minh speaks to his mother, soothing, his hands still on the bags",
   [T("MI1", "Mẹ để vợ con đem bánh đi đã."), T("MI1", "Cái lò, lát vợ chồng con tính.")]),
 S("06-21", "Anh nói với mẹ đi", 5, "BEP", ["LI1"], "85mm close-up, locked off",
   "Lien, to her husband, very clearly", [T("LI1", "Anh nói với mẹ anh sẽ trả tiền cọc đi.")]),
 S("06-22", "Bà đợi", 6, "BEP", ["MI1", "BT1"], "50mm two-shot, Minh on the left, BaThu on the right, locked off",
   "Minh turns to his mother; BaThu looks back at him and waits, her arms loose at her sides, giving him nothing"),
 S("06-23", "Để lát anh coi", 5, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh, without turning back to his wife; then his eyes drop", [T("MI1", "Để lát anh coi.")]),
 S("06-24", "Liên đứng im", 6, "BEP", ["LI1"], "85mm close-up, very slow push-in",
   "Lien stands completely still for a long moment; something in her face settles and goes quiet"),
 S("06-25", "Chìa khóa", 6, "BEP", ["LI1"], "65mm close-up following her hands from the apron to the dining table",
   "Lien unhooks a single house key from a small clip on her apron strap and lays it on the dining table beside the one food box that is still closed"),
 S("06-26", "Tối nay em ngủ bên chị Hương", 8, "BEP", ["LI1"], "65mm medium close-up, locked off",
   "Lien speaks as if arranging a delivery",
   [T("LI1", "Tối nay em ngủ bên chị Hương."), T("LI1", "Mai em về lấy đồ làm bánh. Anh nhắn em giờ nào tiện.")]),
 S("06-27", "Vì cái lò hả", 5, "BEP", ["MI1"], "85mm close-up, locked off",
   "Minh, stunned", [T("MI1", "Em đi vì cái lò hả?")]),
 S("06-28", "Ba lần từ sáng", 7, "BEP", ["LI1", "MI1"], "50mm over-the-shoulder from behind Minh, Lien sharp, locked off",
   "Lien looks at him with more tiredness than anger",
   [T("LI1", "Em hỏi anh ba lần từ sáng."), T("LI1", "Lần nào anh cũng đợi coi mẹ nói gì trước.")]),
 S("06-29", "Nhấc hai khay", 6, "BEP", ["LI1", "MI1"], "35mm medium-wide, Lien on the left at the baking table, Minh on the right nearer the door, locked off",
   "Lien pulls one dark-blue quilted oven mitt back onto her wrist, stacks the two lidded aluminium trays and lifts them in both arms; Minh moves ahead of her toward the front door"),
 S("06-30", "Cửa lưới tự đóng", 9, "HIEN", ["LI1", "MI1"], "35mm medium shot from the porch facing the doorway, locked off",
   "Minh holds the metal screen door open from inside and leans back to make room; Lien steps out past him with the two trays, not touching him, and walks out of frame toward the alley; he lets go and the screen door swings shut by itself, leaving him standing behind the dark mesh",
   extra="a metal screen door swinging shut with a soft clack"),
 S("06-31", "Bà Thu và hộp xôi", 5, "BEP", ["BT1"], "50mm medium shot, locked off",
   "BaThu stands alone by the dining table; in front of her lie the house key and three white foam food boxes, one of them still closed; she does not touch them"),
]),
"07": dict(act=2, ten="Trái trứng bảy lạng", khi="Sáng cùng ngày", noi="Bếp nhà Hương", moc="14:45–16:55", shots=[
 S("07-01", "Lò cửa kính tối", 5, "BEP_HUONG", ["HU1"], "50mm medium shot at the black oven, locked off",
   "Huong opens the black oven with the dark glass door and slides its wire rack up one notch, then closes the door", extra="a wire oven rack sliding on metal"),
 S("07-02", "Chép mức nhiệt", 5, "BEP_HUONG", ["LI1"], "65mm medium close-up, locked off",
   "Lien bends to read the oven's dial and copies the setting into her small green-covered notebook with a pen, glancing from the dial to the page and back"),
 S("07-03", "Lửa dưới mạnh", 7, "BEP_HUONG", ["HU1", "LI1"], "50mm two-shot at the black oven, Huong on the left, Lien on the right, locked off",
   "Huong pats the side of the black oven like an old animal and talks while Lien writes",
   [T("HU1", "Cái này lửa dưới mạnh. Em coi đáy trước."), T("HU1", "Mẻ đầu đem qua rồi hả?")]),
 S("07-04", "Còn để bên kia", 5, "BEP_HUONG", ["LI1"], "85mm close-up, locked off",
   "Lien is already turning toward the door", [T("LI1", "Dạ, còn để bên kia. Em đi qua lấy luôn.")]),
 S("07-05", "Tay em đang run", 6, "BEP_HUONG", ["HU1", "LI1"], "50mm two-shot, Huong on the left, Lien on the right, locked off",
   "Huong catches Lien lightly by the forearm and nods down at her hand, which is trembling",
   [T("HU1", "Chờ lò lên nhiệt rồi đi. Tay em đang run kìa.")]),
 S("07-06", "Chống tay lên bàn", 5, "BEP_HUONG", ["LI1"], "50mm medium shot across the stainless-steel table, locked off",
   "Lien braces both hands on the stainless-steel table and lets her head hang, breathing out slowly"),
 S("07-07", "Ly nước", 8, "BEP_HUONG", ["LI1", "HU1"], "35mm two-shot across the steel table, Huong on the left, Lien on the right, locked off",
   "Huong slides a glass of water across the steel table; Lien drinks nearly all of it, sets it down, then peels the sweat-damp dark-blue oven mitt off her wrist"),
 S("07-08", "Đỡ tốn", 7, "BEP_HUONG", ["LI1"], "65mm medium close-up, locked off",
   "Lien turns the empty mitt over in her hands as she talks",
   [T("LI1", "Hồi chị nhắn cho thuê bếp, em hỏi ảnh."), T("LI1", "Ảnh nói làm ở nhà cho đỡ tốn.")]),
 S("07-09", "Đỡ tốn thiệt", 6, "BEP_HUONG", ["LI1"], "85mm close-up, slow push-in",
   "Lien, with a crooked half-smile that does not reach her eyes",
   [T("LI1", "Em tính tiền bánh cả tháng, có khi đúng là đỡ tốn thiệt.")]),
 S("07-10", "Tính theo buổi", 7, "BEP_HUONG", ["HU1"], "65mm medium close-up, locked off",
   "Huong wipes the counter with a cloth, practical, not making a fuss",
   [T("HU1", "Em bán đều thì mình tính theo buổi."), T("HU1", "Tiền lò, điện với chỗ để đồ.")]),
 S("07-11", "Báo nhau", 6, "BEP_HUONG", ["HU1", "LI1"], "50mm two-shot, Huong on the left, Lien on the right, locked off",
   "Huong folds the cloth and looks at her", [T("HU1", "Bữa nào chị có giỗ hay em có đơn lớn thì báo nhau.")]),
 S("07-12", "Thuê thử hai tuần", 7, "BEP_HUONG", ["LI1"], "85mm close-up, locked off",
   "Lien asks it straight, then adds the real reason more quietly",
   [T("LI1", "Chị cho em thuê thử hai tuần được không?"), T("LI1", "Em cần một chỗ để nguyên đồ qua đêm.")]),
 S("07-13", "Ngăn dưới bàn", 5, "BEP_HUONG", ["HU1"], "35mm low medium shot at table height, locked off",
   "Huong crouches and opens the cupboard compartment under the stainless-steel table: inside are a few stacked plastic baskets"),
 S("07-14", "Bảy lạng", 9, "BEP_HUONG", ["HU1"], "65mm medium close-up, Huong crouching by the open compartment and looking up, locked off",
   "Huong pulls the baskets out as she speaks, completely deadpan",
   [T("HU1", "Ngăn này chị dẹp được. Em đem theo cái cân."), T("HU1", "Cân nhà chị có bữa trái trứng cũng ra bảy lạng.")]),
 S("07-15", "Bật cười", 7, "BEP_HUONG", ["LI1"], "85mm close-up, locked off",
   "Lien lets out one short surprised laugh; then her face crumples and she covers it with one hand, her shoulders shaking once", extra="one short laugh"),
 S("07-16", "Vài giây", 5, "BEP_HUONG", ["HU1", "LI1"], "50mm medium shot, Huong sharp in the foreground at the black oven with her back to Lien, Lien soft in the background, locked off",
   "Huong turns her back, opens the oven door and busies herself holding her palm in the heat; behind her Lien wipes her eyes with the back of her wrist"),
 S("07-17", "Nhắn Minh", 8, "BEP_HUONG", ["LI1"], "65mm medium close-up, the phone held low with its screen away from the camera, locked off",
   "Lien types a message with her thumb, adds a few more words, stops, deletes them, and sends what is left; she puts the phone in her apron pocket"),
 S("07-18", "Đẩy khay vào", 7, "BEP_HUONG", ["LI1", "HU1"], "35mm medium-wide at the black oven, Huong on the left, Lien on the right, locked off",
   f"Huong holds the oven door open; together they slide the first of the {RAW} onto the rack, and Huong closes the door"),
 S("07-19", "Cài báo thức", 5, "BEP_HUONG", ["LI1"], "65mm close-up, the black oven glowing dull orange behind its dark glass in the background",
   "Lien sets a timer on her phone and props it against a jar on the counter where she can see it; she stands watching the oven door"),
]),
"08": dict(act=5, ten="Con ăn gì chưa", khi="Sáng cùng ngày", noi="Nhà bà Thu", moc="16:55–19:40", shots=[
 S("08-01", "Phong bì dưới chồng áo", 7, "PHONG", ["MI1"], "35mm medium shot, locked off",
   "Minh searches the open wooden shelf for his motorbike key, lifts a pile of folded shirts and finds a worn paper envelope underneath"),
 S("08-02", "Một triệu hai", 6, "PHONG", ["MI1"], "65mm close-up on his face and hands, locked off",
   "Minh lifts the flap of the worn envelope, looks inside and runs his thumb along its contents without taking anything out, then folds the envelope in two and pushes it into his trouser pocket"),
 S("08-03", "Tránh nắng", 7, "CUA_TRUA", ["BT1", "P_KHAY"], "35mm medium shot, locked off",
   "BaThu carries the tray of banana cakes with both hands to the low side table beside the door and sets it down just outside the bar of sunlight, then drapes a thin clean cloth over it"),
 S("08-04", "Kê cao lên", 7, "CUA_TRUA", ["BT1", "MI1"], "50mm two-shot beside the door, Minh on the left, BaThu on the right, locked off",
   "BaThu props the cloth up on two upturned cups so that it tents above the cakes; Minh has come down and stands watching her hands",
   [T("BT1", "Con đem qua cho nó đi."), T("BT1", "Cái khăn phủ phải kê cao lên, đụng mặt bánh lại dính.")]),
 S("08-05", "Gọi Tấn", 8, "BEP_TRUA", ["MI1", "BT1"], "35mm two-shot, Minh standing on the left in the foreground with his phone at his ear, BaThu on the right behind him by the dining table, locked off",
   "Minh makes the call right in front of his mother; she watches him",
   [T("MI1", "Anh Tấn, em hủy mua bán."), T("MI1", "Hôm qua em nói vợ em đồng ý, thật ra cô ấy chưa biết.")]),
 S("08-06", "Năm phút", 6, "BEP_TRUA", ["MI1"], "85mm close-up, phone at his ear, locked off",
   "Minh pats the envelope in his pocket as he speaks",
   [T("MI1", "Em ra đầu hẻm trả anh một triệu hai."), T("MI1", "Anh cho em năm phút.")]),
 S("08-07", "Kéo ghế ngồi", 5, "BEP_TRUA", ["BT1"], "50mm medium shot, locked off",
   "BaThu pulls a red stool out from the dining table and sits down heavily, one hand on her knee"),
 S("08-08", "Hẹn rồi lật", 6, "BEP_TRUA", ["BT1"], "85mm close-up, locked off",
   "BaThu, bitter and tired", [T("BT1", "Mẹ mang tiếng hẹn rồi lật."), T("BT1", "Con nói chuyện nghe nhẹ quá.")]),
 S("08-09", "Ảnh hỏi con hai lần", 7, "BEP_TRUA", ["MI1"], "65mm medium close-up, locked off",
   "Minh puts the phone away and, for once, does not look for a way around it",
   [T("MI1", "Con là người nói với ảnh Liên đồng ý."), T("MI1", "Ảnh có hỏi con hai lần.")]),
 S("08-10", "Mai cái mái ai lo", 5, "BEP_TRUA", ["BT1"], "85mm close-up, locked off", "BaThu, sharp", [T("BT1", "Vậy mai cái mái ai lo?")]),
 S("08-11", "Số thợ", 7, "BEP_TRUA", ["MI1"], "65mm medium close-up, locked off",
   "Minh answers slowly, working it out as he goes",
   [T("MI1", "Chiều mẹ đưa con số thợ."), T("MI1", "Con hỏi sửa chỗ dột trước tốn bao nhiêu.")]),
 S("08-12", "Bấy nhiêu", 6, "BEP_TRUA", ["MI1", "BT1"], "50mm two-shot, Minh standing on the left, BaThu seated on the right, locked off",
   "Minh, plainly, to his mother", [T("MI1", "Con với mẹ có bao nhiêu thì nói rõ với họ bấy nhiêu.")]),
 S("08-13", "Mẹ tưởng con lo được", 7, "BEP_TRUA", ["BT1"], "85mm close-up, locked off",
   "BaThu looks up at him, and the hardness gives way to hurt",
   [T("BT1", "Mẹ bảo con bán cái lò. Con nói để con lo."), T("BT1", "Mẹ tưởng con lo được.")]),
 S("08-14", "Cho mẹ yên", 8, "BEP_TRUA", ["MI1"], "85mm close-up, slow push-in",
   "Minh says the truest thing he has said all day, ashamed",
   [T("MI1", "Con nói vậy cho mẹ yên."), T("MI1", "Xong vô phòng con cũng nói để anh lo cho vợ con yên.")]),
 S("08-15", "Hộp xôi nguội", 5, "BEP_TRUA", [], "65mm insert on the dining table, locked off",
   "Three white foam food boxes on the dining table: one is open and half eaten, one is open but untouched with a plastic spoon lying across it, and the third is still closed with its rubber band on; a single house key lies beside the closed one"),
 S("08-16", "Để nó đi luôn hả", 5, "BEP_TRUA", ["BT1"], "85mm close-up, her eyes lowered to the table, locked off",
   "BaThu, without looking at him", [T("BT1", "Nó bảo đi, con để nó đi luôn hả?")]),
 S("08-17", "Cô ấy hỏi con trước", 5, "BEP_TRUA", ["MI1"], "85mm close-up, locked off",
   "Minh, quietly", [T("MI1", "Cô ấy hỏi con trước khi đi rồi mẹ.")]),
 S("08-18", "Cầm khay bánh", 4, "CUA_TRUA", ["MI1", "P_KHAY"], "50mm medium shot beside the door, locked off",
   "Minh picks up the cloth-covered tray of cakes with both hands, careful to keep it level"),
 S("08-19", "Con ăn gì chưa", 4, "BEP_TRUA", ["BT1"], "85mm close-up, locked off",
   "BaThu, in a different voice, small and ordinary", [T("BT1", "Con ăn gì chưa?")]),
 S("08-20", "Anh nhìn mẹ", 4, "CUA_TRUA", ["MI1"], "85mm close-up, locked off",
   "Minh, holding the tray, looks at his mother for a beat; something in his face eases"),
 S("08-21", "Về ăn với mẹ", 6, "CUA_TRUA", ["MI1", "BT1"], "35mm two-shot from the kitchen toward the front door, BaThu seated at the dining table in the foreground on the right, Minh on the left at the door with the tray, facing her, locked off",
   "Minh answers her from the doorway", [T("MI1", "Chưa. Con đem bánh qua rồi về ăn với mẹ.")]),
 S("08-22", "Đổi tay xách khay", 6, "HIEN_TRUA", ["MI1", "P_KHAY"], "35mm medium shot on the porch, locked off",
   "Minh steps out onto the porch, shifts his grip so the cloth-covered tray stays perfectly level, and walks off down the alley"),
 S("08-23", "Tin nhắn hôm qua", 8, "BEP_TRUA", ["BT1"], "65mm medium close-up, the phone held low with its screen away from the camera, locked off",
   "Alone at the dining table, BaThu picks up her phone, opens a chat and reads the last message slowly to the end, her lips closed, her eyes moving along the line twice",
   overlay="Liên (hôm qua): Mẹ ơi, mai con dùng bếp tới trưa nha mẹ."),
 S("08-24", "Đặt điện thoại xuống", 5, "BEP_TRUA", ["BT1"], "50mm medium shot, locked off",
   "BaThu lays the phone down on the dining table beside the house key and leaves her hand resting on it, looking at nothing"),
]),
"09": dict(act=2, ten="Anh nói dối", khi="Gần trưa cùng ngày", noi="Bếp nhà Hương", moc="19:40–22:05", shots=[
 S("09-01", "Gấp lại sáu hộp", 6, "BEP_HUONG", ["LI1", "HU1", "P_HOP"], "35mm medium-wide, Lien at the steel table in the foreground, Huong sorting herbs at the counter behind, locked off",
   "Lien undoes small kraft boxes whose bottoms have popped open and refolds them one by one, pressing each base flat with her palm"),
 S("09-02", "Minh tới", 6, "BEP_HUONG", ["MI1", "P_KHAY"], "35mm medium shot toward the side door, locked off",
   "Minh comes in through the side door carrying the cloth-covered tray level in both hands and sets it down carefully on the steel table"),
 S("09-03", "Tin nhắn của Tấn", 5, "BEP_HUONG", ["MI1", "LI1"], "50mm two-shot across the corner of the steel table, Lien on the left, Minh on the right, locked off",
   "Minh holds his phone out to her with the screen turned toward her and away from the camera; Lien reads it, her eyes moving, her hands still on a box"),
 S("09-04", "Anh đã trả", 5, "BEP_HUONG", ["MI1"], "65mm medium close-up, locked off",
   "Minh, hopeful", [T("MI1", "Anh đã trả. Cái lò còn ở nhà.")]),
 S("09-05", "Dạ", 4, "BEP_HUONG", ["LI1"], "85mm close-up, her eyes on the box in her hands, locked off",
   "Lien answers with one polite flat syllable and goes on folding", [T("LI1", "Dạ.")]),
 S("09-06", "Kéo ghế ra", 6, "BEP_HUONG", ["MI1"], "50mm medium shot, locked off",
   "Minh hears how she said it; he pulls a metal stool out from the table but stays standing, one hand on its seat"),
 S("09-07", "Anh nói dối", 7, "BEP_HUONG", ["MI1"], "85mm close-up, locked off",
   "Minh makes himself say it",
   [T("MI1", "Lúc em hỏi anh có biết không, anh nói dối."), T("MI1", "Tối qua anh biết giờ xe tới rồi.")]),
 S("09-08", "Tới sát cửa", 8, "BEP_HUONG", ["MI1", "LI1"], "50mm two-shot across the steel table, Minh standing on the right, Lien on the left, locked off",
   "Minh goes on, and Lien's hands stop moving on the box",
   [T("MI1", "Anh tính để lúc người ta tới sát cửa, em có bực cũng cho họ lấy.")]),
 S("09-09", "Hương ra sân", 6, "BEP_HUONG", ["HU1", "LI1"], "35mm medium-wide, locked off",
   "Lien sets the half-folded box down on the table; behind her Huong glances at her wristwatch, picks up a plastic basket of herbs and carries it out through the side door into the yard"),
 S("09-10", "Em để lò chạy nhiều", 6, "BEP_HUONG", ["LI1"], "65mm medium close-up, locked off",
   "Lien, looking at the table", [T("LI1", "Suýt nữa em còn nghĩ tại em để lò chạy nhiều, tại em bày đồ ra bàn.")]),
 S("09-11", "Sơ suất chỗ nào", 6, "BEP_HUONG", ["LI1"], "85mm close-up, slow push-in",
   "Lien lifts her eyes to him", [T("LI1", "Từ sáng tới giờ em ngồi tính coi mình sơ suất chỗ nào.")]),
 S("09-12", "Anh biết", 4, "BEP_HUONG", ["MI1"], "85mm close-up, locked off", "Minh, barely audible", [T("MI1", "Anh biết.")]),
 S("09-13", "Giờ em nói anh mới biết", 5, "BEP_HUONG", ["LI1", "MI1"], "50mm over-the-shoulder from behind Minh, Lien sharp, locked off",
   "Lien, gently, correcting him", [T("LI1", "Giờ em nói anh mới biết.")]),
 S("09-14", "Gật đầu", 5, "BEP_HUONG", ["MI1"], "85mm close-up, locked off",
   "Minh nods slowly, eyes down, taking it", extra="a phone alarm starts to chime"),
 S("09-15", "Mười giờ", 4, "BEP_HUONG", ["LI1"], "50mm medium shot, locked off",
   "A phone alarm chimes on the steel table; Lien silences it with one touch, picks the phone up and dials", extra="a phone alarm chiming, then stopping"),
 S("09-16", "Em có lò rồi", 6, "BEP_HUONG", ["LI1"], "65mm medium close-up, phone at her ear, locked off",
   "Lien's back straightens as she speaks to her customer",
   [T("LI1", "Chị Ngọc, em có lò rồi."), T("LI1", "Em giao mười một giờ năm mươi.")]),
 S("09-17", "Sáu mươi cái đủ", 7, "BEP_HUONG", ["LI1"], "85mm close-up, phone at her ear, locked off",
   "Lien, businesslike, with the smallest smile at the end",
   [T("LI1", "Em nhờ chị cho em gửi người nhận ở cổng trước."), T("LI1", "Dạ, sáu mươi cái đủ chị.")]),
 S("09-18", "Anh gấp được không", 6, "BEP_HUONG", ["MI1"], "65mm medium close-up, locked off",
   "Minh looks at the tall stack of flat boxes, then at her", [T("MI1", "Anh gấp được không? Em chỉ anh một cái.")]),
 S("09-19", "Gài hai tai giấy", 7, "BEP_HUONG", ["LI1", "P_HOP"], "65mm close-up on her hands with her face soft above them, locked off",
   "Lien takes a fresh flat kraft box, folds up the sides and tucks the two paper tabs inside, slowly enough to follow; the lid closes cleanly"),
 S("09-20", "Nắp khép đúng", 8, "BEP_HUONG", ["MI1", "LI1", "P_HOP"], "50mm two-shot, both seated on metal stools side by side at the steel table, Lien on the left, Minh on the right, locked off",
   "Minh folds a box more slowly than she does, his tongue between his teeth; this time the lid closes true, and he sets the box on top of her stack; she glances at it and goes on folding"),
 S("09-21", "Em cần gì nhắn anh", 6, "BEP_HUONG", ["MI1"], "65mm medium close-up, locked off",
   "Minh, folding, not looking up", [T("MI1", "Tối anh đem đồ qua cho em. Em cần gì nhắn anh.")]),
 S("09-22", "Quyển sổ màu nâu", 10, "BEP_HUONG", ["LI1"], "65mm medium close-up, locked off",
   "Lien lists the things without stopping her hands",
   [T("LI1", "Sạc điện thoại. Áo ngủ."), T("LI1", "Quyển sổ màu nâu trong ngăn bàn."), T("LI1", "Để trước cửa cho em, lúc nào xong việc em lấy.")]),
 S("09-23", "Ừ", 4, "BEP_HUONG", ["MI1"], "85mm close-up, locked off", "Minh nods as he says it", [T("MI1", "Ừ.")]),
 S("09-24", "Chuông lò", 6, "BEP_HUONG", ["MI1", "LI1"], "35mm medium-wide, Lien on the left, Minh on the right, the black oven behind them, locked off",
   "An oven bell rings; Minh jumps to his feet by reflex; Lien rises more calmly and puts the stack of folded boxes into his arms instead",
   extra="an oven bell ringing once"),
 S("09-25", "Anh giữ chỗ này", 5, "BEP_HUONG", ["LI1", "MI1"], "50mm two-shot, Lien on the left, Minh on the right, locked off",
   "Lien keeps her hands on the stack a second longer until he has it; he sits back down holding the boxes", [T("LI1", "Anh giữ chỗ này cho em.")]),
 S("09-26", "Hơi nóng", 8, "BEP_HUONG", ["LI1"], "50mm medium shot at the black oven, locked off",
   "Lien, in her dark-blue quilted oven mitts, opens the black oven; hot air fogs its dark glass door; she tips one small banana cake to look at its base, nods to herself, and turns the oven off",
   extra="an oven door opening, a knob clicking off"),
 S("09-27", "Minh ôm chồng hộp", 5, "BEP_HUONG", ["MI1", "P_HOP"], "65mm medium close-up, locked off",
   "Minh sits on the metal stool with the stack of folded kraft boxes on his knees, holding it steady with both hands and watching her work"),
]),
"10": dict(act=3, ten="Đi chậm thôi", khi="Chiều hôm sau", noi="Nhà bà Thu", moc="22:05–24:50", shots=[
 S("10-01", "Vệt phấn", 5, "BEP_CHIEU", [], "65mm close-up on the damp-stained wall in the back-left corner, locked off",
   "A rough white chalk rectangle is drawn on the stained wall just under the water-marked ceiling panel; dust drifts in the flat afternoon light"),
 S("10-02", "Chiếc lò đã nguội", 5, "BEP_CHIEU", ["P_LO"], "50mm medium shot of the silver oven on the cleared counter, locked off",
   "The silver oven stands cold and dark with its door shut; its power cord lies coiled neatly on top; the small strip of blue tape is still beside the top knob"),
 S("10-03", "Xe đẩy nhỏ", 6, "CUA_CHIEU", ["LI2", "HU1"], "35mm medium shot from inside toward the open door, Lien on the left, Huong on the right with the trolley, locked off",
   "Lien and Huong arrive at the open front door with a small flat hand trolley; Lien stops for a second on the threshold before stepping in"),
 S("10-04", "Khiêng từ dưới đáy", 6, "BEP_CHIEU", ["BT2", "P_LO"], "65mm medium close-up, BaThu standing beside the silver oven, locked off",
   "BaThu lays her hand flat under the edge of the oven to show where to lift, then wiggles its black door handle, which is loose",
   [T("BT2", "Hai người khiêng từ dưới đáy."), T("BT2", "Cái tay nắm lỏng một con ốc.")]),
 S("10-05", "Túi nhỏ", 6, "BEP_CHIEU", ["BT2", "LI2"], "50mm two-shot, Lien on the left, BaThu on the right, locked off",
   "BaThu takes a tiny clear plastic bag from her blouse pocket and holds it out; Lien takes it and looks at what is inside"),
 S("10-06", "Cái chân cao su", 4, "BEP_CHIEU", ["LI2"], "Macro insert on Lien's open palm, shallow focus",
   "In the tiny clear plastic bag on Lien's palm lie two small metal screws and one small round black rubber foot; only Lien's hand and sleeve are in frame, her face stays out of frame"),
 S("10-07", "Con tìm mấy tháng", 5, "BEP_CHIEU", ["LI2"], "85mm close-up, locked off",
   "Lien, surprised, almost smiling", [T("LI2", "Con tìm cái chân này mấy tháng.")]),
 S("10-08", "Dưới tủ gạo", 5, "BEP_CHIEU", ["BT2"], "85mm close-up, locked off",
   "BaThu nods toward the low rice cabinet, offhand", [T("BT2", "Nó văng dưới tủ gạo. Bữa mẹ quét thấy.")]),
 S("10-09", "Miếng bìa", 6, "BEP_CHIEU", ["MI2", "P_LO"], "50mm medium shot at the counter, locked off",
   "Minh tilts the silver oven up a little at one side and slides a flattened sheet of cardboard under it"),
 S("10-10", "Hương ra ngoài chờ", 4, "CUA_CHIEU", ["HU1"], "35mm medium shot from inside toward the door, locked off",
   "Huong wheels the small flat hand trolley up against the porch step, then walks out into the alley and waits there with her back to the house"),
 S("10-11", "Lịch nướng", 6, "BEP_CHIEU", ["LI2"], "50mm medium shot at the wall above the counter, locked off",
   "Lien peels a taped sheet of paper covered in small handwriting off the wall above the counter, folds it in four and slips it into her trouser pocket, then lifts the coiled power cord off the top of the oven; the writing is too small and soft to read"),
 S("10-12", "Mẹ mới đi hỏi thằng Minh", 10, "BEP_CHIEU", ["BT2"], "65mm medium close-up, locked off",
   "BaThu speaks to her daughter-in-law's back, each sentence costing her something",
   [T("BT2", "Hôm qua mẹ có thể gọi con xuống nói."), T("BT2", "Mẹ biết gọi con thì con sẽ giữ lò."), T("BT2", "Mẹ mới đi hỏi thằng Minh.")]),
 S("10-13", "Liên nhìn bà", 5, "BEP_CHIEU", ["LI2"], "85mm close-up, locked off",
   "Lien, the coiled power cord in her hands, turns and looks at her; outside, the rattle of trolley wheels stops", extra="small trolley wheels rattling on the porch tiles, then falling silent"),
 S("10-14", "Mẹ xin lỗi con", 5, "BEP_CHIEU", ["BT2"], "85mm close-up, locked off",
   "BaThu says it straight, looking at her", [T("BT2", "Mẹ xin lỗi con.")]),
 S("10-15", "Dời mấy cái tô", 9, "BEP_CHIEU", ["BT2", "LI2"], "50mm two-shot, BaThu on the right, Lien on the left, locked off",
   "BaThu goes on, confessing the small ugly detail too; Lien listens",
   [T("BT2", "Mẹ còn chụp cái hình lúc con đi chợ,"), T("BT2", "dời mấy cái tô ra cho người ta khỏi thấy con đang làm bánh.")]),
 S("10-16", "Kéo ghế ngồi", 7, "BEP_CHIEU", ["LI2"], "35mm medium shot, locked off",
   "Lien sets the coiled power cord she was holding down on the dining table, pulls out a red stool and sits down"),
 S("10-17", "Đi liền", 6, "BEP_CHIEU", ["LI2"], "65mm medium close-up, seated, locked off",
   "Lien, looking at her own hands", [T("LI2", "Hồi sáng con tính qua lấy lò rồi đi liền.")]),
 S("10-18", "Cho xong chuyện", 8, "BEP_CHIEU", ["LI2", "BT2"], "50mm two-shot, Lien seated on the left, BaThu standing on the right, locked off",
   "Lien admits it without bitterness",
   [T("LI2", "Con sợ mẹ nói tới tiền nhà, rồi con lại bỏ cái lò ở đây cho xong chuyện.")]),
 S("10-19", "Nhìn vệt phấn", 4, "BEP_CHIEU", ["BT2"], "85mm close-up, locked off",
   "BaThu's eyes move away from her to the chalk mark on the wall"),
 S("10-20", "Thợ coi rồi", 7, "BEP_CHIEU", ["BT2"], "65mm medium close-up, locked off",
   "BaThu reports it like accounts",
   [T("BT2", "Thợ coi rồi."), T("BT2", "Thay một đoạn máng với dời ổ cắm trước, đỡ hơn thay cả mái.")]),
 S("10-21", "Tờ báo giá", 6, "BEP_CHIEU", ["BT2", "LI2"], "50mm over-the-shoulder from behind Lien, BaThu sharp, locked off",
   "BaThu, a little awkward", [T("BT2", "Chiều Minh gửi con cái tờ báo giá. Con coi lúc rảnh.")]),
 S("10-22", "Lò con mang đi hôm nay", 9, "BEP_CHIEU", ["LI2"], "65mm medium close-up, Lien rising from the stool, locked off",
   "Lien stands up as she answers, clear about both things",
   [T("LI2", "Dạ. Chuyện góp bao nhiêu con sẽ nói với anh Minh."), T("LI2", "Còn lò con mang qua chị Hương hôm nay.")]),
 S("10-23", "Chèn khe cửa kính", 8, "BEP_CHIEU", ["BT2", "P_LO"], "50mm medium shot at the silver oven, locked off",
   "BaThu looks at the oven for a moment, then picks up two quilted cloth pot holders and wedges them into the gap of its glass door so it cannot rattle"),
 S("10-24", "Đi chậm thôi", 5, "BEP_CHIEU", ["BT2"], "85mm close-up, locked off",
   "BaThu, her hand still on the oven", [T("BT2", "Đường ngoài hẻm xóc. Đi chậm thôi.")]),
 S("10-25", "Khiêng từ dưới đáy", 8, "BEP_CHIEU", ["MI2", "LI2", "P_LO"], "35mm medium-wide at the counter, Lien on the left, Minh on the right, locked off",
   "Minh has wheeled the small flat hand trolley in from the porch and parked it beside the counter; he and Lien take hold of the silver oven from under its base, one at each side, lift it together and lower it, still on its sheet of cardboard, onto the trolley; nobody touches the loose door handle"),
 S("10-26", "Bánh xe mắc lại", 7, "CUA_CHIEU", ["MI2", "P_LO"], "35mm low-angle shot at the raised door sill, locked off",
   "Minh pushes the small flat trolley carrying the silver oven toward the open door; one front wheel catches on the raised tiled sill and the trolley stops", extra="a small wheel knocking against tile"),
 S("10-27", "Cùng nhấc", 8, "CUA_CHIEU", ["BT2", "LI2", "P_LO"], "35mm low medium shot at the door sill, Lien on the left, BaThu on the right, locked off",
   "BaThu bends down beside Lien and the two women lift the front of the trolley together; the wheel clears the sill; they both let go at almost the same moment"),
 S("10-28", "Buông tay", 5, "CUA_CHIEU", ["BT2", "LI2"], "50mm two-shot in the doorway, Lien on the left, BaThu on the right, locked off",
   "The two women straighten up without quite looking at each other; Lien follows the trolley out onto the porch; BaThu stays standing in the doorway"),
]),
"11": dict(act=4, ten="Nửa trái cam", khi="Ba tuần sau", noi="Bếp thuê của Liên", moc="24:50–27:30", shots=[
 S("11-01", "Hai chiếc lò", 6, "BEP_THUE", ["P_LO"], "35mm medium shot along the stainless-steel counter, slow dolly to the right",
   "The silver oven stands beside the black oven with the dark glass door; its red light is on and something is baking inside; golden sunlight lies across both"),
 S("11-02", "Băng keo còn nguyên", 4, "BEP_THUE", ["P_LO"], "Macro close-up on the top knob of the silver oven, locked off",
   "The small strip of blue tape is still exactly in place beside the top knob, a little worn at one corner"),
 S("11-03", "Ngăn có khóa", 4, "BEP_THUE", [], "Low close-up under the stainless-steel work table, locked off",
   "The cupboard compartment under the table is closed with a small brass padlock; on the tabletop above stand a kitchen scale and a stack of clean trays"),
 S("11-04", "Cân bột", 10, "BEP_THUE", ["LI1"], "50mm medium close-up at the work table, locked off",
   "Lien pours flour into a bowl on the kitchen scale, watching the display; her phone is propped against a jar and playing a voice message; her pouring slows as she listens, her mouth closed",
   vo="11-A1"),
 S("11-05", "Liên nghe", 6, "BEP_THUE", ["LI1"], "85mm close-up, golden light on her face, locked off",
   "Lien has stopped pouring and listens with her eyes lowered; a small private smile starts and she presses her lips together to hold it back", vo="11-A1"),
 S("11-A1", "TIẾNG · Minh nhắn thoại", 11, "THU_AM", ["MI2"], "65mm medium close-up, locked off",
   "Minh stands still and records a voice message, holding his phone flat just below his chin, careful and a little shy",
   [T("MI2", "Anh đặt bàn nhỏ ở quán đầu hẻm, sáu giờ Chủ nhật."), T("MI2", "Em có muốn qua ăn với anh không?"), T("MI2", "Nếu hôm đó có đơn thì để bữa khác.")],
   audio_only=True),
 S("11-06", "Nhắn lại", 9, "BEP_THUE", ["LI1"], "65mm medium close-up, locked off",
   "Lien picks up the phone, holds it just below her chin and records a voice message in reply, practical first, then warmer on the last words",
   [T("LI1", "Sáu rưỡi được. Sáu giờ em còn giao bánh."), T("LI1", "Anh với em ăn trước, rồi mình đi bộ một vòng nha.")]),
 S("11-07", "Tiếp tục cân", 5, "BEP_THUE", ["LI1"], "50mm medium shot, locked off",
   "Lien props the phone back against the jar and goes on weighing flour; then she looks up toward the door", extra="three soft knocks on a wooden door frame"),
 S("11-08", "Túi cam", 6, "CUA_THUE", ["BT3"], "35mm medium shot from inside toward the open side door, locked off",
   "BaThu stands outside the open door holding a plastic bag of oranges, looking into the kitchen; her feet stay outside the raised door sill"),
 S("11-09", "Mẹ vô được không", 7, "CUA_THUE", ["BT3"], "65mm medium close-up in the doorway, golden backlight, locked off",
   "BaThu lifts the bag of oranges a little as she speaks, then waits for the answer without stepping in",
   [T("BT3", "Mẹ qua chợ, thấy cam ngọt."), T("BT3", "Mẹ vô được không?")]),
 S("11-10", "Cái ghế chất hộp", 7, "BEP_THUE", ["LI1", "P_HOP"], "35mm medium shot, locked off",
   "Lien looks at the only wooden chair, which is piled with folded kraft boxes; she gathers the whole stack in her arms and moves it onto the work table"),
 S("11-11", "Mẹ ngồi đây", 7, "BEP_THUE", ["LI1"], "65mm medium close-up beside the cleared chair, locked off",
   "Lien turns the chair toward the door with one hand and glances at the oven timer",
   [T("LI1", "Dạ, mẹ vô đi. Mẹ ngồi đây."), T("LI1", "Mẻ này còn bốn phút.")]),
 S("11-12", "Trái có cuống khô", 7, "BEP_THUE", ["BT3"], "50mm medium shot at the work table, locked off",
   "BaThu sits down on the wooden chair, sets the bag of oranges on the table, opens it and picks out one orange with a dry brown stem"),
 S("11-13", "Hai cái trong tủ", 6, "BEP_THUE", ["BT3"], "65mm medium close-up, locked off",
   "BaThu turns the orange in her fingers as she talks, not looking up", [T("BT3", "Cái bánh bữa đó con để lại hai cái trong tủ.")]),
 S("11-14", "Thằng Minh ăn mất", 7, "BEP_THUE", ["BT3", "LI1"], "50mm two-shot across the work table, BaThu seated on the right, Lien standing on the left at the scale, locked off",
   "BaThu tells it as a complaint, dry as ever; Lien listens with her hands in the flour",
   [T("BT3", "Mẹ ăn một cái tối,"), T("BT3", "sáng ra tính ăn cái còn lại thì thằng Minh ăn mất.")]),
 S("11-15", "Để riêng cho mẹ", 6, "BEP_THUE", ["LI1"], "85mm close-up, locked off",
   "Lien, simply", [T("LI1", "Mẹ nói con. Con để riêng cho mẹ một cái.")]),
 S("11-16", "Có dư hả", 5, "BEP_THUE", ["BT3"], "85mm close-up, locked off",
   "BaThu looks up, careful not to sound as if she is asking", [T("BT3", "Bữa nay có dư hả?")]),
 S("11-17", "Lật sổ", 6, "BEP_THUE", ["LI1"], "65mm medium close-up, locked off",
   "Lien wipes her fingers on her apron, opens her small green-covered notebook, turns a page and works something out in her head, her lips closed"),
 S("11-18", "Một cái cho mẹ", 7, "BEP_THUE", ["LI1", "BT3"], "50mm two-shot across the work table, Lien standing on the left, BaThu seated on the right, locked off",
   "Lien closes the notebook",
   [T("LI1", "Có hai cái. Một cái con để chị Hương."), T("LI1", "Một cái cho mẹ.")]),
 S("11-19", "Cười nhẹ", 5, "BEP_THUE", ["BT3"], "85mm close-up, locked off",
   "BaThu smiles, small and quick, and digs her thumbnail into the top of the orange"),
 S("11-20", "Vỏ mỏng", 8, "BEP_THUE", ["BT3"], "65mm close-up on her hands with her face soft above them, locked off",
   "BaThu peels the orange slowly because the skin is thin; a few drops of juice spray onto the steel tabletop; she pulls a paper tissue from her pocket and wipes them up"),
 S("11-21", "Cái đĩa", 7, "BEP_THUE", ["BT3", "LI1"], "35mm two-shot, Lien standing on the left, BaThu seated on the right, locked off",
   "BaThu looks around the kitchen and shapes a small plate in the air with her free hand, her mouth closed; Lien, her hands floury, points with her chin and one finger at the left-hand cupboard; BaThu gets up to fetch it"),
 S("11-22", "Chuông lò", 4, "BEP_THUE", ["P_LO"], "Macro close-up on the bottom timer knob of the silver oven, locked off",
   "The timer knob clicks round to zero and the bell rings once; the small red indicator light goes out", extra="one bright mechanical oven bell: ding", sound_from="03-19"),
 S("11-23", "Mở lò", 6, "BEP_THUE", ["LI1", "P_LO", "P_KHAY"], "50mm medium shot at the silver oven, locked off",
   "Lien pulls on her dark-blue quilted oven mitts, opens the silver oven and lifts out a warm tray of small banana cakes"),
 S("11-24", "Nửa trái cam", 15, "BEP_THUE", ["LI1", "BT3", "P_KHAY", "P_LO"], "Static medium-wide shot of the work table in natural late-afternoon light, Lien standing on the left, BaThu seated on the right; both women stay in frame for the whole shot",
   "Lien, wearing her dark-blue quilted oven mitts, sets the warm tray of small banana cakes down on the work table. BaThu, seated at the same table, pulls a plain white plate with a peeled orange on it closer to herself to make room for the tray. Then she splits the orange in two and gently pushes one half across the table toward Lien. The gesture is casual and quiet. The composition holds after the gesture"),
]),
}

# ─────────────────────────────── HƯỚNG NHÌN (trục 180°) ───────────────────────────────
# Vị trí cố định trong từng cảnh: nhà bà Thu = Liên trái · Minh giữa · bà Thu phải; hiên = Tấn trái · Liên phải · cửa lưới (Minh) ngoài cùng phải;
# bếp Hương cảnh 07 = Hương trái · Liên phải; cảnh 09 = Liên trái · Minh phải. Cận một người có thoại tự nhận hướng nhìn mặc định của cảnh.
NHIN = {
 "01": {"Lien": "right", "BaThu": "left"}, "02": {"Lien": "right", "BaThu": "left"}, "03": {"Lien": "right", "BaThu": "left"},
 "04": {"Lien": "left", "AnhTan": "right", "Minh": "left"}, "05": {"Lien": "right", "Minh": "left"},
 "06": {"Lien": "right", "BaThu": "left"}, "07": {"Huong": "right", "Lien": "left"}, "08": {"Minh": "right", "BaThu": "left"},
 "09": {"Lien": "right", "Minh": "left"}, "10": {"Lien": "right", "BaThu": "left"}, "11": {"Lien": "right", "BaThu": "left"},
}
# Ngoại lệ theo shot: "left"/"right" = ép hướng (kể cả shot không thoại); câu tiếng Anh = hướng nhìn riêng (đang nghe điện thoại, nhìn đồ vật, cúi mặt).
# Chuẩn 10/12/2026 (cổng kiểm tra của Ba Lần Tha Thứ): cận một người có thoại thì bắt buộc có Eyeline.
PHONE_L = "Lien looks past the camera into the middle distance while she talks on the phone"
EYE = {
 "01-07": "Lien keeps her eyes down on the notebook as she talks on the phone",
 "01-11": "Lien looks at the visitor standing just outside the door, off camera",
 "01-15": "BaThu looks across the room toward the front door, off camera",
 "01-16": "AnhTan looks into the room at the people just off camera",
 "01-20": "BaThu keeps her eyes down on the floor",
 "02-04": "BaThu keeps her eyes on the measuring cup she is filling",
 "03-02": "Minh keeps his eyes on the boxes in his hands, glancing at the people just off camera",
 "03-05": "Minh's eyes move between the two people standing just off camera on either side",
 "03-07": "right", "03-11": "Minh glances off camera toward the front door, then at the person beside the camera",
 "03-14": "left", "03-18": "left",
 "04-13": "right", "04-15": "right",
 "05-03": "Lien keeps her eyes down on the kitchen scale", "05-09": "right",
 "05-12": PHONE_L, "05-13": PHONE_L, "05-15": PHONE_L, "05-18": PHONE_L,
 "06-03": "Huong looks into the room at the people just off camera",
 "06-20": "right", "06-23": "right", "06-24": "right", "06-27": "left",
 "07-04": "Lien looks off camera toward the side door",
 "07-10": "Huong keeps her eyes on the counter she is wiping, glancing up at the person just off camera",
 "07-14": "Huong looks up at the person standing just off camera",
 "08-06": "Minh looks past the camera into the middle distance while he talks on the phone",
 "08-16": "BaThu keeps her eyes lowered to the table", "08-19": "left",
 "09-05": "Lien keeps her eyes on the box in her hands", "09-10": "Lien keeps her eyes down on the table",
 "09-16": PHONE_L, "09-17": PHONE_L,
 "09-21": "Minh keeps his eyes down on the box he is folding", "09-22": "Lien keeps her eyes on the work in her hands",
 "10-04": "BaThu keeps her eyes on the oven", "10-08": "BaThu looks off camera toward the low rice cabinet",
 "10-13": "right", "10-17": "Lien keeps her eyes down on her own hands", "10-24": "left",
 "11-06": "Lien looks down toward the phone in her hand",
 "11-09": "BaThu looks into the room at the person just off camera",
 "11-11": "Lien looks off camera toward the door, then at the oven",
 "11-13": "BaThu keeps her eyes on the orange in her fingers",
}
NAMES = ("Lien", "Minh", "BaThu", "Huong", "AnhTan")

def eyeline(s):
    named = [c for c in s["looks"] if c in LOOK]
    if len(named) != 1 or s.get("audio_only"):
        return ""
    per = LOOK[named[0]][0]
    code = s["code"]
    if code in EYE:
        d = EYE[code]
    elif s["place"].startswith("CUA"):
        d = ""
    elif s["lines"] and not re.search(r"macro|insert|from behind|profile", s["cam"].lower()):
        d = NHIN.get(code[:2], {}).get(per, "")
    else:
        d = ""
    if d in ("left", "right"):
        return f" Eyeline: {per} looks toward screen-{d}, at the person just off camera, never into the lens."
    return f" Eyeline: {d}, never into the lens." if d else ""

# ─────────────────────────────── DỰNG: thẻ chữ và tiêu đề ───────────────────────────────
TITLE_AFTER = "01-22"                      # tựa phim CÁI LÒ TRONG BẾP hiện sau shot này
CARD_BEFORE = {"10": "Chiều hôm sau", "11": "Ba tuần sau"}
ACTS = {1: "Nhà bà Thu · ngày đầu", 2: "Bếp nhà Hương · ngày đầu", 3: "Chiều hôm sau", 4: "Ba tuần sau", 5: "Nhà bà Thu · ngày đầu"}

# ─────────────────────────────── TIỆN ÍCH ───────────────────────────────
def syl(text):
    return len(re.findall(r"[^\s.,!?…:;]+", text))

def speaker(c):
    if c.startswith("X|"):
        _, desc, voice = c.split("|")
        return "the woman in frame", voice, None
    per = LOOK[c][0]
    return "@" + per, PEOPLE[per]["voice"], per

def timing(s):
    def lay(t):
        out = []
        for c, text, how in s["lines"]:
            d = max(0.8, syl(text) / RATE)
            out.append((c, text, how, round(t, 1), round(t + d, 1)))
            t += d + GAP
        return out, t
    lead = s.get("lead", LEAD)
    out, t = lay(lead)
    need = (t - GAP + TAIL) if s["lines"] else s["mind"]
    want = max(need, s["mind"])
    dur = max(MIN_DUR, math.ceil(want - 1e-9))
    if dur > MAX_DUR:
        dur = None
    # Chuẩn TIKTOK_PROMPT_SPEC: câu đầu bắt đầu trước giây thứ 2, sau câu cuối chỉ còn một nhịp lặng ngắn
    # (lặng dài làm Omni lặp lại câu thoại để lấp chỗ trống). Dồn khoảng lặng thừa lên đầu shot.
    if s["lines"] and dur and "lead" not in s:
        tail = dur - (t - GAP)
        shift = min(MAX_LEAD - lead, tail - MAX_TAIL)
        if shift > 0.05:
            out, t = lay(round(lead + shift, 1))
    cut = round(min(dur or MAX_DUR, want), 1)
    return out, dur, cut

def prompt(s, act):
    timed, dur, _ = timing(s)
    pl, snd = PLACES[s["place"]]
    loc = LOC.get(s["place"])
    pl_line = f"[PLACE] {pl}" + (f" Match the attached location image ({loc}): same layout, walls and furniture; time of day and light exactly as described here." if loc else "")
    out = [f"A single continuous {dur}-second shot, 16:9, one camera angle, no cuts.", "",
           f"[LOOK] {CINE} {GRADE[act]}", "", pl_line, ""]
    chars = [c for c in s["looks"] if c in LOOK]
    props = [c for c in s["looks"] if c in PROPS]
    xs = [c for c, _, _ in s["lines"] if c.startswith("X|")]
    if chars:
        out.append("[CHARACTERS] Use the attached Flow character for each person: same face, same hair, same outfit and same voice, exactly.")
        for c in chars:
            per, flow, outfit, _, _ = LOOK[c]
            p = PEOPLE[per]
            out.append(f"- @{per} = {p['vn']}, {p['role']} ({p['short']}); wears {outfit}. Attached character: {flow}.")
        out.append("Each named person appears exactly once. Nobody looks into the camera. Any other people stay distant, blurred and clearly different from them.")
    elif xs:
        out.append("[CHARACTERS] " + " ".join(f"In frame: {x.split('|')[1]}." for x in dict.fromkeys(xs)) + " Nobody looks into the camera.")
    else:
        out.append("[CHARACTERS] No named characters. If a person is in frame, only hands or a distant figure seen from behind are visible; no face is shown.")
    if props:
        out += ["", "[PROPS] Use the attached object image exactly, same shape and colour: " +
                "; ".join(f"{PROPS[p][1]} (attached image: {PROPS[p][0]})" for p in props) + "."]
    out += ["", f"[CAMERA] {s['cam']}.{eyeline(s)}", "", f"[ACTION] {s['action']}.", ""]
    if timed:
        out.append("[DIALOGUE] In Vietnamese with exact lip-sync, natural Southern Vietnamese (Saigon) accent; each line spoken exactly once, "
                   "on camera, by a person visible in frame; only the speaker moves the lips:")
        for c, text, how, a, b in timed:
            who, voice, _ = speaker(c)
            out.append(f"- {a:.1f}s–{b:.1f}s, {who} ({voice}{'; ' + how if how else ''}): {text}")
        out.append(f"After the last word nobody speaks until {dur:.1f}s. Never read these directions aloud.")
    else:
        out.append("[DIALOGUE] None. Every mouth stays closed; no voices at all.")
    out += ["", f"[SOUND] {snd}" + (f"; {s['extra']}" if s["extra"] else "") + ". No music.", "", f"[AVOID] {AVOID}", ""]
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

def who_vn(c):
    return PEOPLE[LOOK[c][0]]["vn"] if not c.startswith("X|") else "Chị Ngọc (điện thoại)"

# ───────────────────────── CỔNG KIỂM TRA (Quality Gate) ─────────────────────────
def gate():
    errs, warns = [], []
    prev = None
    used = set()
    codes = set()
    for sc, sdata in SCENES.items():
        for s in sdata["shots"]:
            code = s["code"]
            if code in codes: errs.append(f"{code}: trùng mã shot")
            codes.add(code)
            if not code.startswith(sc + "-"): errs.append(f"{code}: mã không thuộc cảnh {sc}")
            timed, dur, cut = timing(s)
            if s["place"] not in PLACES: errs.append(f"{code}: bối cảnh {s['place']} chưa khai báo")
            if re.search(r"smok|cigarette|banknote|cash|counts out|(stack|pile|bundle)s? of (folded |small |paper )*(notes|money)", (s["cam"] + " " + s["action"]).lower()):
                warns.append(f"{code}: tiền mặt/khói thuốc trong khung — Flow hay chặn; tả bằng phong bì")
            for c in s["looks"]:
                if c not in LOOK and c not in PROPS: errs.append(f"{code}: {c} không có trong LOOK/PROPS")
                if c in LOOK: used.add(c)
            people = [LOOK[c][0] for c in s["looks"] if c in LOOK]
            if len(people) != len(set(people)): errs.append(f"{code}: một người có hai bộ đồ trong cùng shot")
            if dur is None: errs.append(f"{code}: thoại quá dài, vượt {MAX_DUR} giây tối đa của Omni")
            for c, text, how in s["lines"]:
                if '"' in text or "“" in text or "”" in text: errs.append(f"{code}: thoại có ngoặc kép")
                if not c.startswith("X|") and c not in s["looks"]: errs.append(f"{code}: người nói {c} không có trong khung (vi phạm 'đang nói phải thấy người')")
                if syl(text) > 17: warns.append(f"{code}: câu {syl(text)} âm tiết, dài — nghe kỹ khi soát")
            if len({c for c, _, _ in s["lines"]}) > 2: errs.append(f"{code}: hơn 2 người nói trong một shot")
            if len(s["looks"]) + (1 if LOC.get(s["place"]) else 0) > 7: errs.append(f"{code}: quá 7 ảnh tham chiếu (giới hạn Omni)")
            if len(people) > 3: warns.append(f"{code}: {len(people)} nhân vật tham chiếu trong một shot — Omni có thể lẫn mặt")
            for bad in ('"', "logo", "METACREW"):
                if bad in s["action"] or bad in s["cam"]: errs.append(f"{code}: hành động/máy chứa '{bad}'")
            if s.get("vo") and not any(x["code"] == s["vo"] for x in sdata["shots"]): errs.append(f"{code}: vo {s['vo']} không có trong cảnh")
            txt = s["cam"] + " " + s["action"]
            inframe = {LOOK[c][0] for c in s["looks"] if c in LOOK}
            for nm in NAMES:
                said = re.search(rf"\b{nm}\b", txt) is not None
                if said and nm not in inframe: errs.append(f"{code}: hành động nhắc {nm} nhưng không đính nhân vật này")
                if nm in inframe and not said: warns.append(f"{code}: đính {nm} nhưng hành động không tả người này làm gì")
            # ── Chuẩn 10/12/2026: cổng kiểm tra của Ba Lần Tha Thứ (quy tắc 13–15) + flowkit/docs/TIKTOK_PROMPT_SPEC.md ──
            named = [c for c in s["looks"] if c in LOOK]
            m = re.search(r"from behind (\w+)", s["cam"])
            if m:
                for c, _, _ in s["lines"]:
                    if c in LOOK and LOOK[c][0] == m.group(1):
                        errs.append(f"{code}: {m.group(1)} nói khi quay lưng về máy — không thấy khẩu hình (quy tắc 14)")
            for c, _, _ in s["lines"]:
                if c in LOOK and re.search(rf"\b{LOOK[c][0]}\b,? (is |stands |sits )?(seen from behind|with (her|his) back to the camera|turns (her|his) back|three-quarters away)", txt):
                    errs.append(f"{code}: {LOOK[c][0]} có thoại nhưng quay lưng về máy (quy tắc 14)")
            if not named and not s.get("audio_only") and re.search(r"\b(hand|hands|finger|fingers|fingertip|thumb|palm|wrist|sleeve|sleeves|woman|man|she|he|her|his)\b", txt, re.I):
                errs.append(f"{code}: có tay/người trong khung nhưng không đính nhân vật — tay áo, vòng tay dễ sai người (quy tắc 15)")
            if len(named) > 1 and re.match(r"(She|He|Her|His)\b", s["action"]):
                warns.append(f"{code}: hai người trong khung mà hành động mở đầu bằng đại từ — gọi đúng tên tag")
            if s["lines"] and not s.get("audio_only") and re.search(r"macro|insert|on (the|his|her|their) hands", s["cam"], re.I):
                errs.append(f"{code}: có thoại nhưng máy chỉ quay tay/vật — không thấy khẩu hình")
            if len(named) >= 2 and not re.search(r"\b(left|right|behind|over [a-z]+'s shoulder|foreground|background|opposite)\b", txt, re.I):
                errs.append(f"{code}: có {len(named)} nhân vật nhưng thiếu chỉ định trái/phải hoặc trước/sau trong [CAMERA]")
            if len(named) == 1 and s["lines"] and not s.get("audio_only") and not eyeline(s):
                errs.append(f"{code}: cận một người có thoại nhưng thiếu Eyeline")
            if timed:
                if timed[0][3] > MAX_LEAD + 0.05: errs.append(f"{code}: câu đầu bắt đầu ở giây {timed[0][3]} (chuẩn: trước giây 2)")
                if dur and dur - timed[-1][4] > 3.0: errs.append(f"{code}: lặng {dur - timed[-1][4]:.1f} giây sau câu cuối (chuẩn ≤ 3) — Omni dễ lặp câu để lấp chỗ trống")
                for _, text, _, a, b in timed:
                    if syl(text) / max(0.1, b - a) > 4.2: errs.append(f"{code}: thoại {syl(text) / (b - a):.1f} âm tiết/giây, vượt 4,2")
                for (_, _, _, _, e1), (_, _, _, a2, _) in zip(timed, timed[1:]):
                    if a2 - e1 > 2.5: errs.append(f"{code}: khoảng lặng {a2 - e1:.1f} giây giữa hai câu (chuẩn ≤ 2,5)")
            if re.search(r"\b\d{1,2}:\d{2}\b|\b(AM|PM)\b|#[0-9a-fA-F]{6}\b", (PLACES.get(s["place"], ("", ""))[0] + " " + txt).replace("16:9", "")):
                errs.append(f"{code}: có số đồng hồ, AM/PM hoặc mã màu trong prompt — ghi bằng chữ")
            if re.search(r"\b(slaps?|shoves?|punch(es)?|hits|drags|pins|grabs|fights?|kicks?)\b", txt, re.I):
                warns.append(f"{code}: từ chỉ va chạm mạnh — Flow có thể chặn; tả bằng cử chỉ nhẹ")
            if len(inframe) == 2 and "two-shot" in s["cam"] and "over-the-shoulder" not in s["cam"] and " left" not in s["cam"]:
                warns.append(f"{code}: hai người trong khung nhưng chưa ghi ai bên trái, ai bên phải")
            key = (s["cam"], tuple(s["looks"]))
            if prev == key and not s.get("audio_only"): warns.append(f"{code}: trùng cả cách đặt máy lẫn người với shot trước — đổi cỡ cảnh")
            prev = key
    for c in LOOK:
        if c not in used: warns.append(f"Bộ đồ {c} không được shot nào dùng")
    return errs, warns

# ─────────────────────────────── XUẤT FILE ───────────────────────────────
def flow_name(c):
    return LOOK[c][1] if c in LOOK else PROPS[c][0]

def refs(s):
    r = [flow_name(c) for c in s["looks"]]
    if LOC.get(s["place"]): r.append(LOC[s["place"]])
    return r

def mmss(x):
    x = int(round(x)); return f"{x//60:02d}:{x%60:02d}"

def main():
    only = sys.argv[1:] or list(SCENES)
    errs, warns = gate()
    data = []
    md = ["# Cái Lò Trong Bếp — Danh sách shot (bản 1)", "",
          "*Sinh bởi `_tools/build_phim.py`.* Flow: **Video → Thành phần (Ingredients) → Omni 1.2 Flash**, 16:9, 720p, x1. "
          "Đính kèm đúng các nhân vật/bối cảnh/đạo cụ ghi ở mỗi shot. Tên clip: `CL <shot>`. "
          "Shot có mã `-A` chỉ lấy tiếng (giọng trong điện thoại), không dùng hình.", ""]
    tot_gen = tot_cut = n_pic = n_aud = 0
    per_scene = {}
    for sc, sdata in SCENES.items():
        md += [f"## Cảnh {sc} · {sdata['ten']}", f"*{sdata['khi']} · {sdata['noi']} · mốc kịch bản {sdata['moc']}*", "",
               "| Shot | Tạo (s) | Dùng (s) | Đính trên Flow | Thoại / ghi chú dựng |", "|---|---|---|---|---|"]
        scene_md = [f"# Cảnh {sc} · {sdata['ten']}", "", f"**{ACTS[sdata['act']]}** · {sdata['khi']} · {sdata['noi']} · mốc kịch bản {sdata['moc']}", ""]
        flows = []
        for s in sdata["shots"]:
            for f in refs(s):
                if f not in flows: flows.append(f)
        scene_md += ["## Ảnh tham chiếu cần đính (tên trên Flow)", ""] + [f"- {f}" for f in flows] + ["",
                     "## Bảng shot", "", "| Shot | Tên | Tạo | Dùng | Máy | Đính | Thoại / ghi chú dựng |", "|---|---|---|---|---|---|---|"]
        sc_cut = 0
        for s in sdata["shots"]:
            timed, dur, cut = timing(s)
            aud = bool(s.get("audio_only"))
            tot_gen += dur or 0
            if aud: n_aud += 1
            else:
                n_pic += 1; tot_cut += cut; sc_cut += cut
            if sc in only:
                write(f"{FILM}/c{sc}/{s['code']}.txt", prompt(s, sdata["act"]))
            att = ", ".join(refs(s)) or "— (không đính ảnh)"
            dl = " / ".join(f"{who_vn(c)}: {t}" for c, t, _ in s["lines"])
            notes = []
            if aud: notes.append("**chỉ lấy tiếng**, lồng qua loa điện thoại")
            if s.get("vo"): notes.append(f"lồng tiếng từ {s['vo']}")
            if s.get("overlay"): notes.append(f"chèn chữ: {s['overlay']}")
            if s.get("sound_from"): notes.append(f"dùng lại đúng tiếng chuông của {s['sound_from']}")
            if s["code"] == TITLE_AFTER: notes.append("sau shot này: tựa phim CÁI LÒ TRONG BẾP")
            cell = dl + ((" — " if dl else "") + "; ".join(notes) if notes else "")
            md.append(f"| {s['code']} · {s['name']} | {dur} | {'—' if aud else cut} | {att} | {cell} |")
            scene_md.append(f"| {s['code']} | {s['name']} | {dur}s | {'—' if aud else str(cut) + 's'} | {s['cam']} | {att} | {cell} |")
            data.append(dict(shot=s["code"], scene=sc, name=s["name"], duration_s=dur, cut_s=None if aud else cut, place=s["place"],
                             refs=refs(s), lines=[dict(speaker=who_vn(c), look=c if not c.startswith("X|") else "X", text=t, start=a, end=b) for c, t, _, a, b in timed],
                             audio_only=aud, vo=s.get("vo"), overlay=s.get("overlay"), sound_from=s.get("sound_from"),
                             title_after=(s["code"] == TITLE_AFTER), card_before=CARD_BEFORE.get(sc) if s is sdata["shots"][0] else None,
                             prompt_file=f"{FILM}/c{sc}/{s['code']}.txt", model="omni_flash 1.2", aspect="16:9", resolution="720p"))
        per_scene[sc] = sc_cut
        md.append("")
        write(f"kich-ban/canh-{sc}.md", "\n".join(scene_md) + "\n")
    extra = 6 + 3 * len(CARD_BEFORE) + 4     # tựa phim + thẻ chữ + đen cuối
    md.append(f"**Tổng {n_pic} shot hình + {n_aud} clip tiếng · tạo {tot_gen} giây ≈ {tot_gen * CREDIT_PER_S} tín dụng (x1) · "
              f"dùng khi dựng ≈ {mmss(tot_cut)}, cộng tựa phim và thẻ chữ ≈ {mmss(tot_cut + extra)} (mục tiêu 27:30).**")
    write(f"{FILM}/SHOTS.md", "\n".join(md) + "\n")
    write(f"{FILM}/shots.json", json.dumps(data, ensure_ascii=False, indent=1))

    rd = ["# Cái Lò Trong Bếp — Kịch bản từng cảnh", "", "*Sinh bởi `_tools/build_phim.py` từ `KICH_BAN_GOC.md`. Thoại giữ nguyên văn.*", "",
          f"**{len(SCENES)} cảnh · {n_pic} shot hình + {n_aud} clip tiếng · dựng ≈ {mmss(tot_cut + extra)}.**", "",
          "| Cảnh | Tên | Phần | Thời điểm | Mốc kịch bản | Shot | Dùng (s) |", "|---|---|---|---|---|---|---|"]
    for sc, sdata in SCENES.items():
        rd.append(f"| [{sc}](canh-{sc}.md) | {sdata['ten']} | {ACTS[sdata['act']]} | {sdata['khi']} | {sdata['moc']} | "
                  f"{len([s for s in sdata['shots'] if not s.get('audio_only')])} | {round(per_scene[sc])} |")
    write("kich-ban/README.md", "\n".join(rd) + "\n")

    nv = ["# Cái Lò Trong Bếp — Nhân vật, bộ đồ, đạo cụ và bối cảnh trên Flow", "",
          "*Sinh bởi `_tools/build_phim.py`.* Mỗi bộ đồ là **một nhân vật riêng trên Flow**, đặt đúng tên ở cột *Tên trên Flow*. "
          "Thứ tự tạo: (1) bộ gốc ★ của từng người bằng **Prompt đầy đủ** (ảnh dọc 9:16); (2) bộ còn lại: đính ảnh bộ gốc "
          "và dùng **Prompt sửa** để giữ nguyên khuôn mặt; (3) đạo cụ và bối cảnh: ảnh ngang 16:9.", "",
          "## Khóa mặt và giọng", "", "Mọi bộ đồ của cùng một người dùng **cùng một giọng Flow** để giọng không đổi giữa các cảnh. Cả phim nói giọng Nam (Sài Gòn).", "",
          "| Tag | Nhân vật | Khuôn mặt | Giọng mô tả | Giọng Flow |", "|---|---|---|---|---|"]
    for k, p in PEOPLE.items():
        nv.append(f"| `@{k}` | {p['vn']} | {p['face']} | {p['voice']} | {VOICE[k]} |")
    nv += ["", f"## {len(LOOK)} bộ đồ", "", "| Mã | Tên trên Flow | Cảnh dùng | Ghi chú | Prompt sửa (từ ảnh gốc) | Prompt đầy đủ |", "|---|---|---|---|---|---|"]
    for c, (per, flow, outfit, scenes, note) in LOOK.items():
        star = "★" in note
        nv.append(f"| {c}{' ★' if star else ''} | {flow} | {scenes} | {note.replace('★ ', '')} | "
                  f"{'— (tạo bằng prompt đầy đủ)' if star else edit_prompt(c)} | {ref_prompt(c)} |")
    nv += ["", "## Đạo cụ (ảnh tham chiếu riêng)", "", "| Mã | Tên trên Flow | Prompt |", "|---|---|---|"]
    for c, (flow, desc) in PROPS.items():
        nv.append(f"| {c} | {flow} | Photorealistic product-style reference photo of {desc}, on a plain light-grey background, soft even light, 16:9, 8K. No text, no logos. |")
    nv += ["", "## Bối cảnh (ảnh tham chiếu riêng, 16:9, không người)", "", "| Tên trên Flow | Dùng cho | Prompt |", "|---|---|---|"]
    inv = {}
    for k, v in LOC.items(): inv.setdefault(v, []).append(k)
    for v, ks in inv.items():
        nv.append(f"| {v} | {', '.join(ks)} | Photorealistic empty location reference, no people, 16:9, 35mm lens, natural light: {LOC_PROMPT[v]} No text, no logos, no readable signs. |")
    nv += ["", "## Cảnh nào dùng bộ nào", "", "| Cảnh | Bộ đồ và đạo cụ |", "|---|---|"]
    for sc, sdata in SCENES.items():
        u = []
        for s in sdata["shots"]:
            for c in s["looks"]:
                if c not in u: u.append(c)
        nv.append(f"| {sc} | {', '.join(u)} |")
    write("NHAN_VAT_FLOW.md", "\n".join(nv) + "\n")

    kt = ["# Cổng kiểm tra tự động", "", f"Lỗi: **{len(errs)}** · Cảnh báo: **{len(warns)}**", ""]
    kt += [f"- ❌ {e}" for e in errs] + [f"- ⚠️ {w}" for w in warns]
    kt += ["", "## Thời lượng theo cảnh (so với mốc kịch bản)", "", "| Cảnh | Dùng (s) | Mốc kịch bản |", "|---|---|---|"]
    for sc, sdata in SCENES.items():
        kt.append(f"| {sc} | {round(per_scene[sc])} | {sdata['moc']} |")
    write(f"{FILM}/KIEM_TRA.md", "\n".join(kt) + "\n")
    print(n_pic, "shot hình +", n_aud, "clip tiếng · tạo", tot_gen, "s =", tot_gen * CREDIT_PER_S, "tín dụng · dựng", mmss(tot_cut + extra), "·", len(errs), "lỗi,", len(warns), "cảnh báo")
    for sc in SCENES: print("  cảnh", sc, round(per_scene[sc]), "s", SCENES[sc]["moc"])
    for e in errs: print("LỖI", e)
    for w in warns: print("CB", w)

if __name__ == "__main__":
    main()
