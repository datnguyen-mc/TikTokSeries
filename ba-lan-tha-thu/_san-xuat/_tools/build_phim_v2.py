#!/usr/bin/env python3
"""Ba Lần Tha Thứ — Bộ biên dịch Prompt V2 theo từng STEP 5–15 giây + Tham chiếu clip trước + Giọng Bắc Hà Nội 100%.

Chạy:  python3 ba-lan-tha-thu/_san-xuat/_tools/build_phim_v2.py [01 02 ...]
Nguồn duy nhất: nhập dữ liệu gốc từ `_tools/build_phim.py` (không trùng lặp thoại/nhân vật).
Sinh:
  - film/v2/cNN/NN-SXX.txt  (prompt dán thẳng vào Google Flow · Thành phần)
  - film/v2/steps.json      (đặc tả máy đầy đủ: duration_s 5–15s, refs, prev_clip_ref, timed_beats, transition_out)
  - film/v2/STEPS.md        (bảng danh mục toàn bộ 30 cảnh theo step 5–15s)
  - film/v2/CON_LAI.md      (bảng theo dõi sản xuất tay trên Flow)
  - film/v2/KIEM_TRA.md     (cổng kiểm tra tự động V2)
  - REVIEW_PROMPT_V2.md     (báo cáo rà soát prompt V2 trước khi chạy Flow)

Chuẩn Flow V2 (đã xác minh trực tiếp trên UI Google Flow):
  - Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash · 16:9 · 720p · x1
  - Mỗi step dao động 5–15 giây (3 tín dụng/giây từ 5–10s; +6 tín dụng/giây từ 11–15s)
  - Tối đa 7 Thành phần (bao gồm cả clip Video trước đính trực tiếp bằng `+` / `Thêm vào câu lệnh`)
  - Giọng Bắc Hà Nội 100%: khóa đồng thời trong `Tuỳ chỉnh đặc điểm giọng nói` của Nhân vật trên Flow và trong [DIALOGUE]
  - Toàn bộ khung hình tạo trên Google Flow; local FFmpeg (`_tools/ghep_phim.py`) chỉ ghép & làm hiệu ứng chuyển cảnh.
"""
import importlib.util
import json
import math
import os
import re
import sys

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS_DIR)
FILM_V2 = "film/v2"
PREFIX = "BL2"

# Nhập nguồn dữ liệu gốc từ build_phim.py
spec = importlib.util.spec_from_file_location("build_phim_base", os.path.join(TOOLS_DIR, "build_phim.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

PEOPLE = base.PEOPLE
VOICE_FLOW_PROFILES = base.VOICE_FLOW_PROFILES
LOOK = base.LOOK
PROPS = base.PROPS
PLACES = base.PLACES
LOC = base.LOC
GRADE = base.GRADE
CINE = base.CINE
SCENES = base.SCENES
ACTS = base.ACTS
TEN = base.TEN
OFFSCREEN_ALIAS = base.OFFSCREEN_ALIAS
HANOI_VOICE = base.HANOI_VOICE

MIN_STEP_S = 5
MAX_STEP_S = 15
RATE = 3.5          # âm tiết/giây chuẩn giọng Bắc Hà Nội tròn chữ
LEAD = 0.8          # đệm vào lặng tiếng (cho dissolve / L-cut mượt)
GAP = 0.55          # nghỉ giữa các câu thoại trong cùng step
TAIL = 1.2          # đệm ra lặng tiếng (giữ tư thế cuối, không cụt đuôi thoại)

CINE_V2 = (
    "Hanoi family drama feature film: ARRI Alexa 35, Cooke S4/i, 24fps, full-frame 16:9 (no letterbox), "
    "motivated natural light, layered depth, realistic Vietnamese skin tones, subtle 35mm grain, restrained truthful acting; never CGI or ad."
)

AVOID_V2 = (
    "On-screen text, camera HUD or viewfinder overlays (no ARRI/ALEXA/fps/lens labels), logos, watermarks, subtitles, brand badges, legible signs/menus/papers/phone screens, chat bubbles; "
    "cuts or angle changes; replaying attached previous video clip or adding unlisted people from it; duplicate people, foreground passers-by, "
    "teleporting/duplicating props, distorted hands, face/hair/outfit drift, studio backdrop flashes; echoed words, narrator, music; "
    "Southern (giọng Nam) or Central (giọng Trung) Vietnamese accent."
)

# QUY TẮC VÀNG #6: các bối cảnh đêm dùng ảnh nền ban ngày phải khóa ánh sáng đêm bằng mô tả tích cực
# (tránh chữ in hoa STRICTLY/ZERO/NEVER trong nhà riêng để không chạm bộ lọc an toàn của Flow)
NIGHT_PLACES = {"QUAN_DEM", "BEPQUAN_3H", "PHO_DEM", "NHA_TOI", "NHAME_DEM", "NGO_MUA", "BV_DEM"}

# QUY TẮC KHÓA KHÔNG GIAN 180° & MẬT ĐỘ NGƯỜI NỀN (chống quán ma trống trơn, lật trục phòng, gương kinh dị, đẻ đồ trên tường)
PLACE_LOCK_NOTES = {
    "QUAN_SANG": "Axis & crowd: street doorway + counter LEFT, curtained kitchen RIGHT; 5–7 blurred diners eating steaming phở at rear tables.",
    "QUAN_TRUA": "Axis & crowd: street doorway + counter LEFT, curtained kitchen RIGHT; 3–4 blurred diners at rear tables.",
    "QUAN_VANG": "Axis: street doorway + counter LEFT, curtained kitchen RIGHT; almost empty shop, stools stacked on rear tables.",
    "QUAN_DEM": "Axis: half-lowered shutter + counter LEFT, kitchen RIGHT; zero diners; dark night outside, warm bulbs indoors.",
    "QUAN_MOI": "Axis & crowd: red-ribbon street doorway + counter LEFT, kitchen RIGHT; 6–8 blurred guests; blank ribbons, no readable text.",
    "BEPQUAN": "Axis: simmering stockpot LEFT, stainless prep table & stacked bowls RIGHT, curtained doorway back-right.",
    "BEPQUAN_3H": "Axis: stockpot LEFT, prep table RIGHT; pitch-dark 3:00 AM window, one warm bulb + blue gas flame.",
    "NGU_DEM": "Axis: wooden bedside table + warm lamp + ONLY ONE glass of water on white saucer strictly on LEFT of bed (no extra mugs); dark window.",
    "NGU_SANG": "Axis: wooden bedside table strictly LEFT of bed with ONLY ONE untouched glass of water on white saucer (no extra mugs).",
    "NHA": "Axis: sunlit window & wooden sofa LEFT, low table centre, glass cabinet RIGHT, iron-banister stairs behind.",
    "NHA_TOI": "Axis: wooden sofa LEFT, low table centre (bare except listed props), glass cabinet RIGHT, dark stairs behind; dark night outside, warm ceiling lamp.",
    "NHAME": "Axis: altar shelf LEFT (incense + yellow flowers only), plain bare yellow plaster wall centre (NO calendar, NO pictures, NO extra pans or wall ladle), alley door RIGHT.",
    "NHAME_DEM": "Axis: altar shelf LEFT, plain bare yellow plaster wall (NO calendars/pans), dark night alley door RIGHT, one weak warm bulb.",
    "PHONGTRA": "Axis: white bed LEFT-centre, vanity & single ring light RIGHT; keep mirror softly blurred/angled away (NO second face staring into camera).",
    "PHONGTRA_NGAY": "Axis: white bed LEFT-centre, vanity RIGHT, bright sheer curtains; keep mirror blurred/angled away (NO face reflection staring into lens).",
    "HOITRUONG": "Axis & crowd: warm stage with plain red velvet curtain (paper flowers/stars only, no banners); dark rows of red chairs FILLED with blurred parents except ONE empty chair beside Thao.",
    "BV": "Axis: hospital bed headboard fixed on LEFT, corridor doorway on RIGHT across every shot.",
    "BV_DEM": "Axis: hospital bed headboard fixed on LEFT, lit corridor doorway on RIGHT; dim blue-white night light.",
}

# Ghi đè tinh chỉnh cho từng step cần chỉ dẫn đạo diễn rõ hơn (giữ nguyên 100% thoại gốc)
STEP_PATCHES = {
    # ── BẢN VÁ QUAY SỬA PHẦN 1 (P0/P1 từ đợt rà soát người xem) ──
    "02-S01": dict(
        no_ref=True,
        action_replace="In the bustling sunlit 7:00 AM phở shop with 5–7 blurred diners eating steaming phở bowls at the rear wooden tables, Tra stands on the right behind her glowing white ring-light tripod (a black smartphone visibly clamped squarely in the centre of the ring light, back facing camera, NEVER an empty hollow ring) gesturing proudly toward Phong behind the left wooden cashier counter; Phong grins and straightens his shirt collar pleased",
    ),
    "02-S02": dict(
        force_ref="REF-02-S01-END",
        add_looks=["P_CHANMAY"],
        cam_replace="Single unbroken 5-second continuous shot (50mm medium shot in the bustling sunlit phở shop matching 02-S01's exact layout and rear blurred diners: Tra standing on the LEFT right beside her glowing white ring-light tripod with black smartphone visibly clamped inside — tripod stays visibly standing on the table throughout all 5 seconds, NEVER disappearing — while Thao walks in from the curtained kitchen doorway on the RIGHT carrying a steaming white bowl of phở on a tray)",
        action_replace="Keeping the exact glowing ring-light tripod with clamped smartphone visibly standing beside Tra on the left and blurred diners eating at rear wooden tables, Thao comes out through the kitchen curtain on the right carrying a steaming bowl of phở on a tray and sets the bowl neatly down in front of Tra; Tra blinks with polite surprise looking up at Thao",
    ),
    "02-S05": dict(
        no_ref=True,
        cam_replace="85mm clean close-up of Tra alone in the sunlit phở shop (blurred seated diners softly out of focus behind her, keeping exact 26-year-old face, dark-brown wavy hair and small dark beauty mark under outer eye corner), slow push-in. Eyeline: Tra looks left toward the standing cook off camera, never into the lens",
        action_replace="Tra (26, glossy dark-brown wavy hair, visible small dark beauty mark under outer eye corner) gasps with exaggerated sweetness and claps both manicured hands to her cheeks, eyes wide with theatrical apology",
    ),
    "02-S08": dict(
        force_ref="REF-02-S07-END",
        add_looks=["P_CHANMAY"],
        cam_replace="Single unbroken 7-second continuous shot (50mm two-shot keeping the EXACT phở shop table and layout of 02-S07: Tra's glowing white ring-light tripod with clamped black smartphone STILL visibly standing on the wooden table beside Tra on the LEFT, blurred diners eating at rear wooden tables, curtained kitchen doorway on RIGHT; Tra leans across from the LEFT clasping Thao's hands on the RIGHT — Tra looks strictly at Thao, NEVER into the camera lens), locked off, zero cuts",
        action_replace="In the sunlit phở shop with blurred diners at rear tables and the glowing ring-light tripod with clamped smartphone still visibly standing beside Tra on the left table, Tra reaches across warmly holding Thao's hands and smiles sweetly at Thao (never looking into the lens) asking to call her older sister; Thao gives a small awkward nod looking down at the steaming phở bowl on the table and tells her softly to eat before it gets cold",
    ),
    "03-S02": dict(
        force_ref="REF-03-S01-END",
        add_looks=["P_CHANMAY"],
        cam_replace="Single unbroken 7-second continuous shot (50mm two-shot matching 03-S01's exact packed morning phở shop: Phong behind/beside the left wooden counter with the glowing white ring-light tripod and clamped smartphone STILL visibly standing on the left counter edge, blurred diners packing every rear wooden table, Thao pausing on the right holding a wooden tray with bowls), locked off, zero cuts",
        action_replace="Keeping the packed morning diners and the glowing ring-light tripod visibly standing on the left counter from 03-S01, Phong catches Thao lightly by the elbow as she passes with her wooden tray and sweeps his free arm proudly across the packed room; Thao nods quietly with a small tired smile",
    ),
    "03-S06": dict(
        no_ref=True,
        cam_replace="Single unbroken 5-second continuous shot (50mm medium shot in the packed sunlit morning phở shop: CoXuyen centred walking past rear wooden tables filled with blurred seated morning diners eating steaming phở bowls — keep left and right foreground edges completely clear of any unlisted standing person or black-shirted silhouette), locked off. Eyeline: CoXuyen looks toward screen-left at the tables off camera, never into the lens",
        action_replace="Walking calmly past the crowded sunlit tables of blurred morning diners carrying a neat stack of empty white bowls (foreground edges completely clear of stray silhouettes), CoXuyen snorts dryly with sharp Hanoi timing without slowing down",
    ),
    "03-S01": dict(
        no_ref=True,
        cam_replace="Single unbroken 7-second continuous shot opening 28mm wide across the packed morning phở shop (street doorway on LEFT with customers queuing on the pavement, every wooden table filled with blurred diners eating steaming phở bowls) and gliding smoothly to Phong standing behind the left wooden counter beside Tra's glowing ring-light tripod (black smartphone visibly clamped inside the ring light); zero cuts",
        action_replace="Every wooden table is packed with morning diners eating steaming phở bowls while a queue waits at the left street doorway; behind the left wooden cashier counter, Phong stands smiling proudly over a REAL steaming white ceramic bowl of phở sitting on the counter in front of him, lifting a real spoonful of broth from that bowl while nodding toward the crowd (no invisible spoon or empty counter)",
    ),
    "03-S10": dict(
        no_ref=True,
        cam_replace="85mm clean close-up of Thao alone in the morning phở shop (plain bare 35-year-old face, NO beauty mark anywhere, low bun with wooden hairpin, blurred diners softly behind), locked off. Eyeline: Thao looks left toward the pair off camera",
        action_replace="Thao (35, bare face with NO beauty mark, low bun held by wooden hairpin, brown canvas apron) pauses wiping a table, looks quietly toward screen-left with a gentle tired half-smile and agrees softly",
    ),
    "04-S01": dict(
        no_ref=True,
        soft_night=True,
        cam_replace="Single unbroken 8-second continuous shot (50mm two-shot at the low wooden table in the evening living room under one warm ceiling lamp, dark night sky visible outside the left window: BeCom in yellow shirt and round glasses sitting on the left drawing, Thao in cream blouse — bare face, NO glasses — kneeling/sitting on the right snapping shut the stainless-steel lunch carrier), locked off, zero cuts",
        action_replace="Under the warm evening ceiling lamp with pitch-dark night visible outside the living-room window, Thao (bare face, NO eyeglasses) clicks the latches of the three-tier stainless-steel lunch carrier shut; BeCom (round glasses, two braids) looks up curiously from her drawing and asks quietly, and Thao answers gently",
    ),
    "04-S04": dict(
        no_ref=True,
        cam_replace="85mm close-up of Thao standing outside the dark night glass shop door looking in through the glass panel, warm light from inside catching her face, locked off. Eyeline: looking toward screen-right into the shop",
        action_replace="Holding the stainless-steel lunch carrier outside the dark shop window at night, Thao's faint expectant expression freezes completely — her smile vanishes instantly, her eyes widen in stunned silent hurt as she watches inside through the glass, lips parting slightly in disbelief without speaking",
    ),
    "05-S05": dict(
        force_ref="REF-05-S02-END",
        cam_replace="Single unbroken 5-second continuous shot (50mm two-shot in the dim closed night phở shop matching 05-S02: Phong standing on the LEFT in his white rolled-sleeve shirt, Tra standing on the RIGHT STILL WEARING the SINGLE brown canvas apron tied over her white puff-sleeve dress — apron stays visibly worn on Tra throughout all 5 seconds, NEVER disappearing — switched-off empty tripod visible behind), locked off, zero cuts",
        action_replace="Standing on the left, Phong draws a breath to answer and finds nothing to say; on the right Tra — still wearing the exact brown canvas apron over her white puff-sleeve dress from 05-S02 — lowers her wet eyes quietly to the tiled floor",
    ),
    "05-S06": dict(
        force_ref="REF-05-S05-END",
        drop_looks=["P_TAPDE"],
        cam_replace="Single unbroken 5-second continuous shot (50mm two-shot in the dim closed phở shop at night matching 05-S05: Tra on the LEFT wearing the brown canvas apron over her white puff-sleeve dress, Thao on the RIGHT wearing ONLY her plain cream long-sleeved blouse and dark trousers — ABSOLUTELY NO apron on Thao's body — holding her stainless-steel lunch carrier in one hand), locked off, zero cuts",
        action_replace="Under the dim night shop light, Tra (26, glossy dark-brown wavy hair, small beauty mark) on the left quickly unties and slips the single brown canvas apron off her white dress, lays that single brown apron down neatly on the wooden counter between them, and clasps her hands pleading tearfully toward Thao; Thao (35, bare face, plain cream blouse with ZERO apron on her torso) stands frozen on the right holding her stainless lunch carrier without moving or touching the apron",
    ),
    "05-S07": dict(
        force_ref="REF-05-S06-END",
        drop_looks=["P_TAPDE"],
        cam_replace="Single unbroken 12-second continuous shot (50mm two-shot in the dim closed night phở shop matching 05-S06: Phong on the LEFT, Thao on the RIGHT wearing ONLY her plain cream blouse with ZERO apron on her body; the single brown canvas apron left behind already rests flat on the wooden counter surface throughout the shot), locked off, zero cuts",
        action_replace="Phong on the left looks at his wife for one long torn second while Thao on the right (plain cream blouse, zero apron worn) looks back quietly holding her stainless-steel lunch carrier; then Phong turns abruptly and runs out through the night glass shop door after the girl as the door swings shut behind him; alone in the dim shop, Thao calmly sets her three-tier stainless-steel lunch carrier down onto the wooden counter right next to the folded brown apron already lying there, leaving BOTH the lunch carrier and the folded brown apron resting visibly side by side on the wooden counter while her hands rest empty at her sides",
    ),
    "05-S08": dict(
        force_ref="REF-05-S07-END",
        add_looks=["P_CAPLONG"],
        cam_replace="Single unbroken 5-second continuous shot (28mm wide inside the dim night phở shop matching 05-S07: BOTH the three-tier stainless-steel lunch carrier and the folded brown canvas apron remain sitting undisturbed side by side on the wooden counter in the foreground, empty switched-off tripod nearby; Thao in her plain cream blouse stands by the wall switch), locked off, zero cuts",
        action_replace="Leaving both the three-tier stainless-steel lunch carrier and the folded brown canvas apron resting visibly together on the wooden counter, Thao (plain cream blouse, hands empty) reaches up and switches off the last warm shop bulb; the room drops into quiet dim blue streetlamp light through the front glass as her silhouette stands completely still",
    ),
    "06-S01": dict(
        no_ref=True,
        drop_looks=["P_MUOI"],
        cam_replace="Single unbroken 7-second continuous shot (50mm medium shot in BaLanh's small old alley house in grey morning light: plain yellowed lime plaster wall behind with NO calendar, NO pictures, NO extra pans, and NO second ladle hanging on the wall; altar shelf with incense bowl and yellow flowers on left, open alley doorway on right; BaLanh standing left-centre already holding ONE single old wooden-handled soup ladle in her hands, Thao seated quietly on a low wooden stool on the right holding a teacup), locked off, zero cuts",
        action_replace="In the quiet grey-lit old room with plain bare yellow plaster walls (no extra ladle on the wall), BaLanh stands calmly already holding ONE single old wooden-handled soup ladle and wipes its dented aluminium bowl slowly with a soft cloth; on the right Thao sits motionless on a low wooden stool holding an untouched teacup, eyes red from a sleepless night",
    ),
    "06-S02": dict(
        force_ref="REF-06-S01-END",
        drop_looks=["P_MUOI"],
        cam_replace="Single unbroken 10-second continuous shot (50mm two-shot keeping the EXACT room layout and plain bare yellow plaster wall of 06-S01 — altar shelf with yellow flowers on left, small open alley doorway on right, NO square wooden table between them, NO calendar, NO pans, and ABSOLUTELY NO second ladle hanging on the wall: BaLanh on the LEFT wiping that SAME single wooden-handled soup ladle in her hands, Thao seated on the low stool on the RIGHT), locked off, zero cuts",
        action_replace="Keeping the exact bare yellow plaster wall, altar shelf on left, and single ladle from 06-S01 (ZERO ladle hanging on the wall, NO sudden table appearing), Thao sits on the low stool on the right staring down at her hands speaking quietly through held-back tears; BaLanh on the left keeps calmly wiping the SINGLE wooden-handled soup ladle with her soft cloth without stopping and answers softly without surprise",
    ),
    "06-S03": dict(
        force_ref="REF-06-S02-END",
        drop_looks=["P_MUOI"],
        cam_replace="Single unbroken 6-second continuous shot (50mm over-the-shoulder from behind Thao on the RIGHT onto BaLanh on the LEFT, keeping the EXACT same plain bare yellowed lime wall and left altar shelf of 06-S01 & 06-S02 — ABSOLUTELY NO red paper calendar, NO framed pictures, NO glowing coal stove, NO frying pan on the wall), locked off, zero cuts",
        action_replace="Against the exact plain bare yellow plaster wall from 06-S02 (zero red calendar or extra props), BaLanh holds her single soup ladle and wiping cloth steadily in both hands and recites her old proverb softly like a prayer learned long ago",
    ),
    "06-S04": dict(
        force_ref="REF-06-S03-END",
        drop_looks=["P_MUOI"],
        cam_replace="Single unbroken 10-second continuous shot (50mm two-shot keeping the EXACT plain bare yellowed lime wall, left wooden altar shelf with incense bowl & yellow chrysanthemums, and right alley doorway of 06-S01..03 — ZERO red calendar, ZERO extra glowing stove, ZERO table appearing: BaLanh seated/leaning on the LEFT holding the single ladle in her left hand while gently patting Thao's knee with her right hand, Thao seated on the low stool on the RIGHT), locked off, zero cuts",
        action_replace="Keeping the exact plain yellow plaster wall and left altar shelf (no red calendar, no wall ladle), BaLanh on the left holds the single wooden-handled ladle in one hand and gently pats Thao's knee with the back of her other hand; Thao shakes her head quietly, lifts her eyes toward the left wooden altar shelf with its burnt incense sticks and yellow chrysanthemums, and asks her quiet haunting question",
    ),
    "06-S05": dict(
        force_ref="REF-06-S04-END",
        drop_looks=["P_MUOI"],
        cam_replace="Single unbroken 12-second continuous shot (50mm two-shot keeping the EXACT bare yellowed lime wall, left altar shelf, right alley doorway and NO wooden table or stainless tea set anywhere of 06-S01..04: BaLanh on the LEFT rises silently and hangs her SINGLE wooden-handled soup ladle onto a single small iron nail on the bare yellow plaster wall while Thao sits on the low stool on the RIGHT), locked off, zero cuts",
        action_replace="BaLanh does not answer; in complete silence she stands up on the left, lifts the SINGLE old wooden-handled soup ladle from her hands and hangs it cleanly by its string loop onto ONE small nail on the bare yellow plaster wall (so ONLY ONE ladle exists in the entire room, ZERO wooden dining table or tea set appears anywhere), then stands quietly with her back half-turned; on the right Thao wipes one quiet tear with the back of her hand and stares in silence",
    ),
    "07-S02": dict(
        no_ref=True,
        add_looks=["CO2"],
        cam_replace="Single unbroken 9-second continuous shot (35mm medium-wide in the sunlit upstairs living room matching 07-S01 & 07-S03: Phong kneeling on one knee on the LEFT holding up the kraft-paper red rose bouquet, 10-year-old BeCom in yellow T-shirt, grey trousers, two braids and round glasses sitting visibly on the carved wooden sofa in the CENTRE background watching eagerly, Thao in cream blouse — bare face, NO glasses — stepping up from the stairs on the RIGHT and stopping motionless), locked off, zero cuts",
        action_replace="With 10-year-old BeCom visibly seated on the carved wooden sofa in the centre background watching eagerly, Thao comes up the stairs on the right into the living room and stops motionless two steps back with both arms at her sides; Phong drops onto one knee on the left like a man proposing and holds the red roses wrapped in kraft paper up toward Thao on the right without her taking them",
    ),
    "07-S04": dict(
        force_ref="REF-07-S03-END",
        add_looks=["CO2", "P_HOA"],
        cam_replace="Single unbroken 9-second continuous shot (35mm medium three-shot matching 07-S03's EXACT living room layout: Phong still kneeling on one knee on the LEFT holding the kraft-paper red roses toward Thao, 10-year-old BeCom in yellow T-shirt and round glasses STILL VISIBLY SEATED on the carved wooden sofa in the CENTRE background looking hopefully up at her mother, Thao standing on the RIGHT — bare face, NO glasses), locked off, zero cuts",
        action_replace="Keeping BeCom visibly seated right on the wooden sofa in the centre background looking up with hopeful eyes, Thao on the right looks down gently at her daughter's face so something inside her gives way, then looks straight left at kneeling Phong holding the red roses and asks her quiet question; Phong answers immediately, too fast",
    ),
    "07-S05": dict(
        force_ref="REF-07-S04-END",
        cam_replace="Single unbroken 5-second continuous shot (65mm close-up strictly preserving the 180-degree screen direction of 07-S02..04: a man's hands in white rolled shirt sleeves enter STRICTLY FROM THE LEFT offering the kraft-paper red rose bouquet rightward across to Thao's cream-sleeved hands entering STRICTLY FROM THE RIGHT, pale burn scar visible on Thao's left wrist; clean living-room background, ZERO phone or wooden tray anywhere), locked off, zero cuts",
        action_replace="Strictly maintaining screen direction (the man's white-sleeved hands on the LEFT, Thao's hands on the RIGHT — zero phone or tray in frame), the man's hands offer the red rose bouquet wrapped in kraft paper from left to right; Thao's hands (pale burn scar visible on her left wrist) reach gently from the right and slowly accept the bouquet",
    ),
    "07-S03": dict(
        no_ref=True,
        add_looks=["TH2"],
        cam_replace="Single unbroken 6-second continuous shot (35mm medium-wide three-shot matching 07-S02's exact living room layout: Phong kneeling on one knee on the LEFT holding the red roses UP toward Thao standing motionless on the RIGHT — Phong's eyes and body turned strictly toward Thao on the right, NEVER toward BeCom; 10-year-old BeCom in yellow shirt and round glasses sits on the carved wooden sofa in the CENTRE background clapping twice and looking up at her mother on the right), locked off, zero cuts",
        action_replace="Kneeling on one knee on the left, Phong looks earnestly UP at standing Thao on the right (plain bare face, NO glasses) holding the red roses toward Thao as he pleads clearly in one unbroken breath; sitting on the sofa in the background centre, BeCom (round glasses, two braids) claps her hands twice and calls out eagerly toward her mother on the right",
        merge_line_indices=[(0, 1), (0, 1)],
    ),
    "07-S06": dict(
        no_ref=True,
        action_replace="Thao holds the bouquet of red roses in both arms and looks down at Phong with a tired, forgiving half-smile; then Phong stands up beside her, takes her free hand warmly and grins with relief",
    ),
    "07-S07": dict(
        no_ref=True,
        cam_replace="50mm medium two-shot in the sunlit living room matching 07-S01..06: Phong standing on the left with BOTH HANDS EMPTY (no bag or backpack anywhere), crouching happily beside BeCom sitting on the wooden sofa on the right, locked off",
        action_replace="Beaming with easy relief and completely empty hands (no backpack or bag anywhere), Phong stands up briskly, claps his hands once playfully and crouches smiling beside BeCom on the wooden sofa announcing ice cream tonight; BeCom giggles brightly in her yellow shirt and round glasses",
    ),
    "08-S01": dict(
        dur=8,
        no_ref=True,
        drop_looks=["P_HOA"],
        cam_replace="35mm medium-wide in the quiet warm-lit evening bedroom matching 01-S02 & 08-S04's EXACT axis: wooden bedside table with warm lamp strictly on the LEFT of the bed, Phong propped comfortably against the pillows on the RIGHT side of the bed checking his phone, Thao standing calmly on the LEFT beside the wooden bedside table; locked off",
        action_replace="In the quiet warm-lit bedroom in the late evening, red roses stand in a glass vase on the far wardrobe shelf; Phong rests propped comfortably against the pillows on the right side of the bed checking his phone; Thao stands calmly beside the wooden bedside table on the LEFT side of the bed and sets ONE clear glass of warm water on its white saucer neatly beside the warm bedside lamp; Phong glances at his phone, answers casually without looking up, then sets his phone quietly aside, yawns and closes his eyes",
    ),
    "08-S02": dict(
        action_replace="In her studio apartment Tra sits propped comfortably against the white pillows on the left-centre of the bed (vanity table and ring light on the right, mirror angled softly out of focus), scrolling her phone with one manicured nail, choosing; the screen is turned away from the camera; then Tra holds the phone close to her lips and records a voice message in her sweetest, most flustered voice",
    ),
    "08-S03": dict(
        force_ref="REF-08-S01-END",
        add_looks=["PH3"],
        cam_replace="Single unbroken 12-second continuous shot (50mm medium shot in the exact warm-lit night bedroom of 08-S01 & 08-S04: wooden bedside table with glowing warm lamp and SINGLE untouched glass of water on white saucer strictly on the LEFT; Phong STILL VISIBLY ASLEEP under the blanket on the bed behind on the left-centre, NEVER disappearing; Thao seated upright on the right edge of the bed holding her slim smartphone), locked off, zero cuts",
        action_replace="With Phong still visibly asleep under the blanket behind her and the single glass of water resting untouched beside the left bedside lamp, Thao sits motionless on her edge of the bed as her smartphone lights up and buzzes in her hand; she lifts the phone slowly to her ear listening in frozen silence, then lowers it and stares quietly at the dark screen turned away from camera",
    ),
    "08-S04": dict(
        no_ref=True,
        action_replace="In the quiet warm-lit evening bedroom, Phong rests peacefully asleep under the blanket on the right side of the bed; Thao sits very still upright on the left edge of the bed looking quietly across the room; the single clear glass of warm water stands untouched on its white saucer on the wooden bedside table strictly on the left beside the warm lamp",
    ),
    "08-S05": dict(
        force_ref="REF-08-S02-END",
        place_lock_replace="Axis: white bed centre-right, vanity table with ONE single glowing ring light strictly on the LEFT behind pillows matching 08-S02 (NOT flipped to right); mirror blurred/angled away.",
        cam_replace="Single unbroken 5-second continuous shot (50mm medium shot in Tra's white bedroom strictly matching 08-S02's exact axis: vanity table and glowing ring light strictly on the LEFT, Tra in pink silk pyjamas seated on the white bed on the RIGHT holding her SAME slim light-coloured smartphone — phone stays slim and light-coloured throughout, NEVER morphing into a thick black block or remote), locked off, zero cuts",
        action_replace="Keeping the exact vanity and glowing ring light strictly on the left from 08-S02, Tra glances once at her slim light-coloured smartphone (screen angled away from camera), taps to lock it, sets that exact slim light-coloured phone neatly down on the white pillow beside her, and rolls lazily back onto the pillows",
    ),
    "08-S07": dict(
        force_ref="REF-08-S05-END",
        place_lock_replace="Axis: white bed centre-right, vanity table with ONE single glowing ring light strictly on the LEFT behind pillows matching 08-S02 & 08-S05 (zero duplicate mini ring lights); mirror blurred/angled away.",
        cam_replace="85mm close-up of Tra resting on the white pillows in pale-pink silk pyjamas, matching 08-S02 & 08-S05's exact LEFT-side vanity glow and fairy lights (ONE single soft ring light glow on the left behind her, NEVER two stacked ring lights and NEVER flipped right), locked off. Eyeline: Tra looks ahead off-axis in three-quarter front view, never into the camera lens",
        action_replace="Resting calmly on the white pillow in her silk sleepwear with the single warm ring light softly glowing behind on the left, Tra turns her head slightly upward with a small smug relaxation of her shoulders and speaks flatly, low and quick, all sweetness gone",
    ),
    "09-S02": dict(
        force_ref="REF-09-S01-END",
        add_looks=["PH2"],
        cam_replace="Single unbroken 7-second continuous shot (50mm over-the-shoulder from behind Thao on the right looking toward Tra and Phong standing together near the sunlit front counter on the left, matching 09-S01's exact layout, blurred seated diners at wooden tables, Phong STILL visibly standing in his navy blazer beside Tra, Tra holding her white smartphone with her small white crossbody bag on her shoulder), locked off, zero cuts",
        action_replace="Keeping Phong standing in his navy blazer beside Tra and blurred diners seated at the rear tables from 09-S01, Thao (grey kitchen shirt, brown apron) crosses behind them carrying a wooden tray with two steaming bowls of phở; Tra lowers her smartphone from photographing Phong and gives Thao a sweet, apologetic little wave asking her to step out of frame",
    ),
    "10-S02": dict(
        no_ref=True,
        cam_replace="65mm medium close-up of Tra at her sunlit vanity table holding ONLY ONE single smartphone up to her right ear with her right hand, while her LEFT hand rests COMPLETELY EMPTY (or holds a tiny flat nail file — ABSOLUTELY NO second smartphone in her left hand!), locked off. Eyeline: Tra speaks into the single phone at her ear, eyes angled toward screen-left, never into the lens",
        action_replace="At her bright daytime vanity table, Tra holds ONLY ONE single smartphone to her right ear with her right hand while her left hand stays empty of any phone (gently smoothing one fingernail); she speaks in a small brave trembling voice while her eyes remain cool and calculating",
    ),
    "10-S04": dict(
        cam_replace="Single unbroken 9-second continuous shot (50mm two-shot keeping the exact axis of 10-S03: Phong standing on the left beside the cabinet with one hand over his blazer pocket, Thao standing on the right beside her herb basket, locked off), subtly reframing as the beats unfold with zero cuts",
    ),
    "10-S06": dict(
        cam_replace="Single unbroken 7-second continuous shot (50mm medium two-shot in the living room: BeCom standing on the left holding up the folded pink paper invitation and hooking her little finger with Phong crouching/leaning on the right, both faces clearly visible, locked off), subtly reframing as the beats unfold with zero cuts",
    ),
    "10-S07": dict(
        cam_replace="85mm clean full-frame close-up of Thao alone beside the wooden cabinet, slow gentle push-in, nobody else in frame",
        action_replace="Standing alone beside the wooden glass cabinet, Thao looks softly toward screen-left with a quiet hopeful tenderness in her eyes, wanting very much to believe the promise; her hands rest calmly out of sight at her sides",
    ),
    "11-S01": dict(
        cam_replace="Single unbroken 10-second continuous shot (35mm wide-to-medium shot from the dark primary-school hall: opens looking up at BeCom in her pink dance dress standing in the row of little girls on the warm-lit stage scanning the audience, then smoothly pans down and right across the seated parents to Thao sitting in the row beside an empty red plastic chair with her handbag on it), zero cuts",
    ),
    "11-S02": dict(
        no_ref=True,
        cam_replace="85mm close-up of Thao (bare face, NO eyeglasses) seated in the dim half-dark primary-school auditorium with blurred seated parents filling the rows of red plastic chairs behind her (NEVER an empty bright auditorium) and one empty red chair beside her, holding her phone to her ear in anxious silence, locked off",
        action_replace="Seated in the darkened hall surrounded by blurred parents watching the warm-lit stage off-screen left, Thao holds her phone anxiously to her ear listening to the unanswered ring, lowers it quietly with a sinking face, and glances briefly at the empty red chair beside her",
    ),
    "11-S03": dict(
        cam_replace="Single unbroken 7-second continuous shot opening 28mm wide on the wooden lodge veranda above the foggy dusk valley with one warm lantern glowing and two silhouettes seated from behind on the bench, then gliding smoothly forward to frame the two steaming glass cups of pale golden tea on the small bamboo tray; zero cuts",
    ),
    "11-S06": dict(
        no_ref=True,
        cam_replace="Single unbroken 9-second continuous shot from the dark primary-school hall: opens 35mm wide looking up at the row of little girls in pink dresses dancing on the warm-lit stage (plain solid dark red velvet curtain backdrop decorated ONLY with paper flowers and bamboo star lanterns, zero banner or lettering anywhere) with BeCom dancing a beat behind the others, then smoothly pans down and right across the parents to Thao (bare face, NO eyeglasses) sitting beside the empty red plastic chair clapping high above her head with wet shining eyes and a brave smile; zero cuts",
        action_replace="Up on the warm-lit stage, BeCom dances in the row of little girls a beat behind the others while glancing down toward the dark hall; smoothly panning down into the seated audience, Thao (bare face without glasses) sits beside the empty red plastic chair clapping high above her head so her daughter can see her, smiling bravely with glistening eyes",
    ),
    "11-S07": dict(
        drop_loc=True,
        cam_replace="50mm medium shot directly up on the warmly lit wooden school stage in front of a dark red velvet curtain decorated with bamboo star lanterns and paper flowers (NO red plastic audience chairs anywhere in frame), slow gentle push-in on BeCom",
        action_replace="Standing shoulder-to-shoulder up on the elevated wooden stage in the middle of a row of five little girls in matching pink dance dresses directly in front of the dark red velvet curtain, the dance ends and all the girls bow together toward the front edge of the stage; BeCom bows last, straightens up looking quietly down off-camera toward the empty seat below, and does not smile",
    ),
    "12-S03": dict(
        cam_replace="Single unbroken 12-second continuous shot (50mm medium shot in the dim 3:00 AM kitchen: Thao standing at the steaming stockpot in three-quarter front view with her glowing phone propped sideways against a jar on the prep table in the foreground, locked off), capturing her face, tear, hand tapping the phone dark and tasting the broth again with zero cuts",
    ),
    "12-S04": dict(
        no_ref=True,
        cam_replace="Single unbroken 7-second continuous shot in DARK BLUE-GREY 4:00 AM PRE-DAWN (dark night street outside the half-raised metal shop shutter, NO bright daylight or sunlight, only one dim warm indoor bulb over the counter): opens 35mm medium-wide as Phong ducks inside wearing his creased open-collar white shirt with his navy blazer DRAPED OVER HIS LEFT ARM (NOT worn on shoulders), then pushes smoothly in to a 65mm close-up of his white shirt collar showing ONE faint pale smear of pink lipstick just below his jaw; zero cuts",
        action_replace="In dark 4:00 AM pre-dawn outside the half-raised shutter (dark empty night street behind, zero sunlight), Phong ducks quietly into the dim shop carrying his navy blazer draped over his left arm, white open-collar shirt creased; pushing closer to his collar, a single faint small smear of pink lipstick is visible on the white fabric just below his jaw",
    ),
    "12-S06": dict(
        cam_replace="85mm close-up of Phong standing in the dim 4:00 AM kitchen doorway wearing ONLY his creased white open-collar shirt with his navy blazer STILL DRAPED OVER HIS LEFT ARM (matching 12-S04 & 12-S05 exactly, blazer NOT worn on shoulders), locked off",
        action_replace="Wearing his creased white open-collar shirt with the navy blazer still draped over his arm (NOT on his shoulders), Phong taps his forehead with a sheepish theatrical grin apologising smoothly",
    ),
    "12-S07": dict(
        dur=6,
        cam_replace="50mm over-the-shoulder from behind Phong on the right (white shirt collar with blazer draped over his arm, NOT wearing blazer on shoulders) onto Thao standing sharp at the steaming stockpot on the left facing him, locked off",
    ),
    "12-S08": dict(
        cam_replace="50mm medium shot inside the dim 4:00 AM kitchen: Thao standing at the steaming stockpot in the right foreground calmly ladling broth; in the dark doorway behind on the left, Phong (still in white shirt carrying his navy blazer over his arm, NOT wearing blazer) freezes awkwardly then steps quietly back out into the dark shop, locked off",
    ),
    "13-S02": dict(
        dur=7,
        force_ref="REF-13-S01-END",
        cam_replace="Single unbroken 7-second continuous shot (35mm medium-wide in the PACKED sunlit morning phở shop strictly matching 13-S01's exact crowded tables of blurred diners: Tra in her white dress steps forward from the LEFT carrying the large colourful woven fruit basket with oranges, drops abruptly to her knees in the middle aisle so the woven fruit basket tips over spilling bright yellow oranges onto the tiled floor; Thao stands frozen on the RIGHT in grey shirt and brown apron with BOTH HANDS COMPLETELY EMPTY — NO ladle, NO mop, NO stick in her hands), locked off, zero cuts",
        action_replace="In the crowded morning phở shop with blurred diners seated at surrounding wooden tables, Thao steps out through the right kitchen curtain with BOTH HANDS COMPLETELY EMPTY (no ladle or tool) and stops short; Tra stops one step in front of her carrying the colourful woven fruit basket, speaks loudly enough for nearby tables to hear, and drops dramatically onto her knees so the fruit basket tips over spilling oranges across the tiled floor beside her",
    ),
    "13-S04": dict(
        no_ref=True,
        cam_replace="85mm close-up from a slight low angle of Thao alone standing frozen in the crowded sunlit morning phở shop (blurred seated diners visibly out of focus behind her; Thao wears her grey kitchen shirt and brown apron with BOTH HANDS EMPTY hanging motionless at her sides — ABSOLUTELY NO ladle or utensil anywhere in frame), locked off",
        action_replace="Surrounded by the hushed crowded dining room of blurred diners, Thao stands completely frozen with both arms hanging empty at her sides (zero ladle in her hands); she has not spoken a single word and her eyes dart helplessly around the staring room",
    ),
    "13-S05": dict(
        force_ref="REF-13-S02-END",
        cam_replace="Single unbroken 7-second continuous shot (35mm medium-wide across the PACKED bright morning phở shop matching 13-S02's exact aisle and floor: the overturned woven fruit basket and scattered bright yellow oranges STILL VISIBLY LIE on the tiled floor right beside kneeling Tra; 6–8 seated morning diners at surrounding wooden tables raise their smartphones pointing toward the centre aisle filming from behind while Phong pushes urgently in from the left, drops beside kneeling Tra and holds her protectively by the shoulders), locked off, zero cuts",
        action_replace="With the overturned woven fruit basket and scattered oranges still visibly lying on the tiled floor right around kneeling Tra, 6–8 morning diners seated at surrounding wooden tables raise their smartphones filming (backs of phones only, zero readable screens); Phong rushes urgently through the crowded tables, drops to one knee beside kneeling Tra and holds her protectively as she buries her face crying against his navy blazer",
    ),
    "13-S07": dict(
        force_ref="REF-13-S05-END",
        cam_replace="Single unbroken 5-second continuous shot (50mm two-shot in the PACKED morning phở shop with blurred diners STILL filling the background wooden tables — NEVER an empty shop with only one man: Thao standing helplessly on the LEFT with BOTH HANDS EMPTY and NO ladle, BacKhach in his brown jacket and dark cap seated at his foreground wooden table on the RIGHT lowering his chopsticks), locked off, zero cuts",
        action_replace="In the still-crowded morning phở shop with blurred diners behind them, Thao on the left (hands completely empty, no ladle) barely manages to choke out her denial; at his foreground table on the right, BacKhach lowers his chopsticks over his phở bowl, glances from off-screen left back to Thao, and frowns unconvinced",
    ),
    "14-S03": dict(
        action_replace="In her sunlit pastel studio apartment in the afternoon, Tra sits propped comfortably against the white pillows on her bed scrolling her phone with one finger while holding a small spoon of ice cream in her other hand; she reads out a number in the same voice gone flat and amused",
    ),
    "14-S04": dict(
        action_replace="Walking out of the bright sunny primary-school gate after class carrying her purple backpack, BeCom meets a curious classmate in a white school shirt beside the gate; BeCom pauses calmly to answer him firmly and politely, then adjusts her backpack straps and walks steadily home along the tree-lined pavement",
    ),
    "14-S06": dict(
        dur=6,
        no_ref=True,
        soft_night=True,
        drop_looks=["P_PHONGBI"],
        prev_5s_replace="Opening in the quiet evening living room under the warm ceiling lamp.",
        cam_replace="50mm calm medium two-shot in the warm-lit evening living room: Thao seated quietly on the wooden sofa on the left speaking gently, Phong seated on the right beside the low wooden table (bare table holding only one plain white envelope) listening quietly with lowered gaze, locked off",
        action_replace="Under the warm evening ceiling lamp in the quiet living room, Thao sits calmly on the left speaking softly in three-quarter front view; Phong sits on the wooden sofa on the right listening quietly beside the single plain white envelope resting on the otherwise bare wooden table",
    ),
    "14-S07": dict(
        no_ref=True,
        soft_night=True,
        action_replace="Under the warm ceiling lamp in the quiet evening living room, Thao stands calmly on the left speaking quietly in three-quarter front view with lips clearly visible; Phong sits on the wooden sofa on the right beside the single white envelope on the otherwise bare table, lifts his head slightly so his face and lips are clearly visible as he answers hesitantly, then lowers his gaze",
        merge_line_indices=[(1, 2)],
    ),
    "14-S08": dict(
        force_ref="REF-14-S07-END",
        soft_night=True,
        cam_replace="Single unbroken 5-second continuous shot (35mm medium-wide toward the dark iron-banister stairs in the evening living room strictly matching 14-S07: the low wooden coffee table in the room remains COMPLETELY BARE holding ONLY the single flat white envelope — ZERO dinner plates, bowls or food anywhere on the table; Thao on the left takes BeCom's hand on the right and leads her steadily toward the stairs), locked off, zero cuts",
        action_replace="Past the completely bare wooden coffee table holding only the single white envelope (no plates, bowls or dinner trays anywhere), Thao calmly takes BeCom's hand and leads her steadily toward the dark stairs without looking back; BeCom glances once over her shoulder in quiet silence",
    ),
    "14-S09": dict(
        force_ref="REF-14-S07-END",
        soft_night=True,
        cam_replace="Single unbroken 5-second continuous shot (35mm medium-wide in the warm-lit evening living room matching 14-S07's EXACT bare wooden coffee table: Phong sits alone slumped on the carved wooden sofa staring down at ONLY the single flat white envelope lying on the COMPLETELY BARE low wooden coffee table — ABSOLUTELY ZERO plates, bowls, dishes, teacups or dinner tray on the table), locked off, zero cuts",
        action_replace="Left alone in the warm-lit evening living room with dark night outside the window, Phong sits slumped on the carved wooden sofa staring down at the SINGLE flat white envelope lying on the completely bare low wooden table (zero plates, zero bowls, zero cups, zero food anywhere on the table); he leans forward onto his knees, exhales heavily and sits back in silence",
    ),
    "15-S03": dict(
        force_ref="REF-15-S02-END",
        add_looks=["CO2"],
        cam_replace="Single unbroken 10-second continuous shot (35mm medium three-shot inside BaLanh's dim night doorway matching 15-S02: BaLanh on the LEFT, Thao standing on the RIGHT with 10-year-old BeCom in yellow T-shirt and round glasses STILL VISIBLY STANDING right beside Thao's leg at the doorway — BeCom NEVER vanishes and NO stray black duffel bag appears on the floor), locked off, zero cuts",
        action_replace="Under the warm yellow doorway bulb with BeCom standing quietly right beside Thao's leg (no extra duffel bag on the floor), BaLanh looks anxiously at her daughter and granddaughter asking why they came at midnight; Thao answers softly with lowered eyes; overwhelmed, BaLanh clutches her forehead feeling faint and sinks slowly down while Thao immediately catches and supports her mother gently by both arms",
    ),
    "15-S04": dict(
        cam_replace="Single unbroken 6-second continuous shot (50mm medium two-shot at the bright morning hospital bedside: BaLanh propped up against pillows on the left holding Thao's hand in both of hers with the loose jade bangle visible, Thao seated beside the bed on the right, both faces clearly visible, locked off), zero cuts",
    ),
    "15-S05": dict(
        force_ref="REF-15-S04-END",
        add_looks=["TH2"],
        cam_replace="Single unbroken 9-second continuous shot (35mm medium-wide inside the bright hospital ward STRICTLY LOCKING 15-S04's exact bed orientation — hospital bed headboard and IV stand FIXED ON THE LEFT with BaLanh propped up facing RIGHT, Thao seated quietly near the bedside on the right-rear, ward doorway ON THE RIGHT; Phong walks in from the RIGHT doorway carrying a plastic bag with milk box and fruit, crosses left to the bedside and drops onto both knees facing LEFT toward BaLanh), locked off, zero cuts",
        action_replace="Strictly keeping BaLanh's hospital bed headboard and IV pole on the LEFT (matching 15-S04, NEVER flipped right) with Thao visible quietly nearby, unshaven Phong in his creased navy blazer enters from the RIGHT doorway holding a plastic bag of milk and fruit, hesitates a beat, then crosses to the bedside and drops onto both knees bowing his forehead near BaLanh's hand in tears",
    ),
    "15-S07": dict(
        action_replace="Standing beside the hospital bed, BeCom tugs gently at the hem of her mother's cream blouse looking up at her; Thao (bare face, NO eyeglasses) looks quietly around the room with aching tenderness and slowly closes her eyes",
    ),
    "16-S03": dict(no_ref=True),
    "16-S04": dict(
        action_replace="Inside the morning phở kitchen, CoXuyen briskly chops green spring onions on the wooden board while Thao quietly rinses white bowls beside her; CoXuyen gestures emphatically with a wooden spoon and shakes her head",
    ),
    "16-S05": dict(
        action_replace="In the quiet warm-lit evening bedroom, Thao stands beside the small wooden bedside table on the left and gently sets one clear glass of warm water on its white saucer beside the warm bedside lamp, her fingers lingering a moment on the rim; Phong rests quietly on the right side of the bed facing away from the lamp, eyes open gazing at his dark phone on the pillow",
    ),
    "16-S06": dict(
        force_ref="REF-16-S05-END",
        place_lock_replace="Axis: wooden bedside table strictly LEFT of empty unmade bed in grey morning daylight; ONLY ONE single clear glass of water on its small white saucer beside the switched-off bedside lamp (ABSOLUTELY NO extra grey coffee mugs, cups, lids or coasters anywhere on the table).",
        cam_replace="Single unbroken 5-second continuous shot (65mm close-up of the wooden bedside table on the left in grey morning daylight matching 16-S05: standing cleanly beside the switched-off bedside lamp is ONLY ONE SINGLE untouched clear glass of water on its small white saucer — ZERO extra coffee mugs, ZERO second cups or lids behind it — with the empty unmade bed softly visible on the right behind), locked off, zero cuts",
        action_replace="In cool grey morning dawn light, the SINGLE clear glass of water on its white saucer stands completely alone and untouched beside the switched-off bedside lamp exactly where it was placed (absolutely zero extra coffee mugs or objects on the tabletop); behind it the bed lies empty",
    ),
    "16-S08": dict(
        no_ref=True,
        drop_loc=True,
        merge_line_indices=[(0, 1)],
        cam_replace="Single unbroken 10-second continuous shot (85mm close-up of Tra in pale-pink silk pyjamas seated on the white bed pillows against the soft pastel wall with soft bokeh fairy lights behind — NO vanity mirror and NO second reflection anywhere in frame), slow push-in, zero cuts. Eyeline: looking gently left while speaking, then lowering phone with a cold private half-smile",
        action_replace="Against the soft pastel wall and warm out-of-focus fairy lights (completely clear of any mirror or reflection behind her), Tra holds her phone to her ear and answers in her sweetest trembling voice while her eyes stay completely dry and calm; then she slowly lowers the phone out of frame, and in one unbroken beat all trembling sweetness drains from her face, leaving a cold, amused private smirk",
    ),
    "17-S02": dict(
        no_ref=True,
        cam_replace="Single unbroken 5-second continuous shot (35mm medium-wide inside the quiet phở shop matching 17-S01's exact axis: open sunlit street doorway + wooden cashier counter on LEFT, curtained kitchen doorway closed at back-RIGHT): Tra in white dress and DauTu in shiny grey suit with rimless glasses and brown leather folder step IN THROUGH THE SUNLIT STREET DOORWAY ON THE LEFT (NEVER emerging from the back kitchen curtain) and walk directly right toward the cashier counter; locked off, zero cuts",
        action_replace="Stepping in from the sunlit tree-lined street through the open front doorway on the LEFT (with the curtained kitchen doorway untouched far behind on the right), Tra leads confidently in her white dress followed immediately by DauTu in his grey suit holding his brown leather folder under his arm as both walk straight toward the wooden counter",
    ),
    "17-S04": dict(
        force_ref="REF-17-S02-END",
        place_lock_replace="Spatial lock: sunlit street doorway + wooden counter LEFT, quiet post-scandal phở shop with ZERO background diners at the empty rear wooden tables (matching 17-S01, 17-S02, 17-S03, 17-S06, 17-S07), curtained kitchen doorway RIGHT.",
        cam_replace="Single unbroken 8-second continuous shot (50mm two-shot across the wooden counter in the QUIET EMPTY morning phở shop matching 17-S01..03 — empty wooden tables behind with ZERO background diners: Phong in his navy blazer on the LEFT, DauTu in shiny grey suit on the RIGHT opening his brown leather folder on the table), locked off, zero cuts",
        action_replace="In the quiet empty morning phở shop (zero diners at rear tables), DauTu opens his brown leather folder onto the wooden table and taps the pages smoothly; Phong in his navy blazer leans in with eyes lighting up eagerly, raising one hand unconsciously to smooth his hair",
    ),
    "17-S08": dict(
        force_ref="REF-17-S04-END",
        place_lock_replace="Spatial lock: sunlit street doorway + wooden counter LEFT, quiet empty morning phở shop with ZERO background diners at rear wooden tables matching 17-S01..04, 17-S06..07.",
        cam_replace="Single unbroken 5-second continuous shot (65mm medium two-shot across the wooden table with the open brown leather folder in the QUIET EMPTY morning phở shop matching 17-S04 — ZERO background diners at rear tables: Phong in his navy blazer on the LEFT shaking hands eagerly with DauTu in his grey suit on the RIGHT), locked off, zero cuts",
        action_replace="Across the wooden table with the open brown leather folder in the quiet empty shop (zero diners behind), Phong grins eagerly gripping and pumping DauTu's hand; DauTu responds with a polished salesman's smile",
    ),
    "18-S02": dict(
        force_ref="REF-18-S01-END",
        cam_replace="Single unbroken 6-second continuous shot (50mm medium two-shot inside the vintage yellow-tiled phở kitchen matching 18-S01: Phong on the LEFT STILL WEARING HIS FULL LONG-SLEEVED NAVY BLAZER over his white shirt — NEVER a sleeveless waistcoat or vest — reaching calmly to undo the apron bow behind Thao on the RIGHT at the simmering stockpot; ONLY Phong and Thao in the kitchen, ABSOLUTELY ZERO extra chef or white-shirted person in the background), locked off, zero cuts",
        action_replace="Wearing his exact full long-sleeved navy suit jacket from 18-S01 (sleeves fully intact, zero waistcoat, zero extra kitchen worker behind), Phong avoids Thao's eyes as his fingers with the steel wristwatch reach calmly to untie the waist strings of her brown canvas apron so the strings drop loose; Thao stares quietly down at the simmering stockpot",
    ),
    "18-S03": dict(
        no_ref=True,
        replace_looks={"TH1": "TH2"},
        add_looks=["P_TAPDE"],
        outfit_override={"TH2": "plain grey short-sleeved kitchen T-shirt and dark trousers with ZERO apron worn on her torso (bare plain grey T-shirt completely unobstructed)"},
        cam_replace="Single unbroken 9-second continuous shot inside the vintage yellow-tiled phở kitchen: opens 65mm close on Thao's hand twisting the blue gas burner dial OFF beneath the tall steaming stockpot so the flame goes out (0.0s–2.8s), then smoothly pans right to a 50mm medium shot of Thao wearing ONLY her plain grey short-sleeved kitchen T-shirt (NO apron worn on her chest!) holding the SINGLE removed brown canvas apron in both hands, folding that single apron neatly into a square and placing it gently flat onto the clean stainless prep table (NO herb baskets cluttering the front table); zero cuts",
        action_replace="Thao's hand reaches down and twists the blue gas dial OFF beneath the tall stockpot so the blue flame dies out cleanly; panning smoothly right to the clean stainless prep table (no herb baskets in front), Thao — wearing ONLY her plain grey short-sleeved T-shirt with NO apron on her torso — neatly folds the SINGLE brown canvas apron in her hands into a flat square and lays it gently down onto the bare stainless prep table, then steps quietly away",
    ),
    "18-S04": dict(
        force_ref="REF-18-S03-END",
        cam_replace="Single unbroken 5-second continuous shot (50mm two-shot inside the vintage yellow-tiled phở kitchen strictly matching 18-S03's clean stainless prep table with the SINGLE neatly folded brown canvas apron already resting on it — ZERO teleporting green herb baskets appearing or disappearing: CoXuyen in her dark-blue apron standing on the LEFT twisting her checked towel, Tra in her white dress slipping in on the RIGHT to lift that exact brown canvas apron and slip its loop neatly over her head), locked off, zero cuts",
        action_replace="In the exact kitchen of 18-S03 (clean stainless table holding the folded brown apron, no herb basket popping in/out), CoXuyen on the left twists her checked towel bitterly muttering toward the doorway; on the right Tra slips through the curtain, picks up the single folded brown apron off the stainless table and slips it smoothly on over her white dress",
    ),
    "18-S05": dict(
        force_ref="REF-18-S04-END",
        drop_looks=["P_TAPDE"],
        cam_replace="Single unbroken 6-second continuous shot (50mm two-shot inside the exact vintage yellow-tiled phở kitchen of 18-S04 — keeping the exact same clean stainless prep table with NO sudden baskets of herbs popping back: Tra on the LEFT ALREADY WEARING the tied brown canvas apron neatly over her white dress — hands resting lightly at her waist/pockets, NOT holding an untied apron in front of her again! — turning happily toward Phong on the RIGHT wearing his full long-sleeved navy blazer), locked off, zero cuts",
        action_replace="Already wearing the single brown canvas apron neatly tied over her white dress from 18-S04 (never untying or holding it up loose again, zero extra herb baskets spawning on the table), Tra turns playfully toward Phong on the right resting her hands lightly on the apron waist asking how it looks; Phong in his full navy blazer smiles warmly with a flicker of unease",
    ),
    "19-S06": dict(
        no_ref=True,
        place_lock_replace="Axis: wooden bedside table + glowing warm lamp strictly on the LEFT of the bed; the wooden tabletop beside the lamp is COMPLETELY EMPTY before Thao arrives (ABSOLUTELY ZERO pre-existing glass or white saucer on the bedside table); dark night window behind.",
        cam_replace="Single unbroken 9-second continuous shot (35mm medium-wide from the foot of the dim warm-lit night bedroom: wooden bedside table on the LEFT with ONLY the glowing warm lamp and a COMPLETELY EMPTY wooden tabletop — ZERO glass or saucer already on it; empty smooth pillow on the bed; Thao stands right-foreground pouring warm water from a kettle into ONE single clear glass on its small white saucer, then walks quietly left carrying that single glass toward the empty left bedside table and freezes staring at the empty pillow), locked off, zero cuts",
        action_replace="By quiet habit Thao pours steaming warm water from a kettle into ONE single clear glass on its white saucer, then carries that exact glass toward the wooden bedside table on the left (whose tabletop next to the lamp is COMPLETELY EMPTY — zero pre-existing glass or saucer) and stops motionless seeing the smooth empty pillow on the bed",
    ),
    "19-S07": dict(
        force_ref="REF-19-S06-END",
        place_lock_replace="Axis: wooden bedside table + glowing warm lamp strictly on the LEFT of the bed; the tabletop is COMPLETELY EMPTY until Thao sets her SINGLE clear glass on its white saucer down onto it (ONLY ONE glass and ONE white saucer exist in the entire room).",
        cam_replace="Single unbroken 5-second continuous shot (65mm medium shot at the left bedside table strictly matching 19-S06: tabletop beside the warm lamp starts COMPLETELY EMPTY — zero existing saucer or glass — as Thao bends gently to place her SINGLE clear glass of warm water on its single white saucer down onto the empty tabletop, then sits quietly on the edge of the bed beside that ONE single glass), locked off, zero cuts",
        action_replace="After a quiet pause, Thao gently sets her SINGLE clear glass of warm water on its single white saucer down onto the previously empty left bedside table beside the warm lamp (strictly ONE glass and ONE white saucer total on the table), and sits silently on the edge of the empty bed beside it",
    ),
    "20-S07": dict(
        no_ref=True,
        cam_replace="Single unbroken 5-second continuous shot (65mm close-up strictly on the clean wooden counter in the quiet sunlit empty phở shop — ZERO people in frame, ZERO crumpled tan rags or clutter on the empty wooden dining tables behind: the SINGLE worn brown canvas apron lies crumpled/folded neatly on the clean wooden counter right beside the switched-off dark ring-light tripod with empty clamp), locked off, zero cuts",
        action_replace="Quiet static hold on the clean wooden cashier counter in the silent empty phở shop (nobody in frame, clean bare wooden tables in background without any strange fabric piles): the single worn brown canvas apron lies dropped on the wooden counter right beside the switched-off dark ring light on its tripod",
    ),
    "21-S01": dict(
        dur=8,
        drop_looks=["TR2"],
        cam_replace="Single unbroken 8-second continuous shot (50mm medium shot in the quiet modern studio apartment at night: Phong in grey T-shirt and pyjama trousers sitting alone upright on the edge of the white bed beside the white bedside shelf holding two glass teacups on a small bamboo tray, locked off), zero cuts",
        action_replace="Late at night in the quiet studio apartment, Phong sits awake alone on the edge of the bed with a dry throat and reaches slowly toward the white bedside shelf; his hand touches one of the two delicate glass teacups of cold jasmine tea on the small bamboo tray with a faint pink lipstick mark on the rim, pauses quietly, and withdraws his hand to sit alone in the cool night glow",
    ),
    "21-S02": dict(
        force_ref="REF-21-S01-END",
        add_looks=["P_LYTRA"],
        cam_replace="Single unbroken 5-second continuous shot (65mm medium close-up pushing slowly in on Phong sitting on the edge of the white bed in the quiet night studio apartment strictly matching 21-S01: on the white bedside shelf to his LEFT, the EXACT small wooden bamboo tray with TWO glass cups of pale yellow jasmine tea STILL sits clearly visible — NEVER vanishing or turning into a white ceramic vase — soft ring light behind on the right), slow push-in, zero cuts",
        action_replace="Keeping the exact small bamboo tray holding the two untouched glass cups of cold pale-yellow jasmine tea clearly visible on the white bedside shelf to his left from 21-S01, Phong stares down quietly past the tea tray as a heavy unfamiliar homesickness crosses his face",
    ),
    "22-S04": dict(
        force_ref="REF-22-S03-END",
        cam_replace="Single unbroken 5-second continuous shot (50mm over-the-shoulder STRICTLY PRESERVING 22-S01..03 & 22-S05's exact hospital bed axis: hospital bed headboard on the LEFT with Phong in pale-blue hospital shirt propped up on the LEFT looking right, shot over the shoulder of Thao seated on the RIGHT in her cream blouse — NEVER flipping Phong to the right or Thao to the left!), locked off, zero cuts",
        action_replace="Strictly maintaining the hospital bed headboard and Phong on the LEFT with Thao seated on the RIGHT (matching 22-S03 & 22-S05), Phong searches Thao's face earnestly hoping for more; seen over her shoulder on the right, Thao stays calm and lifts her spoon quietly again",
    ),
    "22-S08": dict(
        force_ref="REF-22-S07-END",
        add_looks=["PH4"],
        cam_replace="Single unbroken 5-second continuous shot (50mm medium shot inside the dim blue-lit night hospital ward strictly matching 22-S07: Phong STILL VISIBLY ASLEEP in his pale-blue hospital shirt on the hospital bed on the LEFT-centre, BeCom in her white school uniform, red scarf and PURPLE BACKPACK STILL ON HER BACK asleep face-down at the bedside beside him, Thao leaning gently in from the RIGHT draping a thin pale-green hospital blanket over BeCom's shoulders), locked off, zero cuts",
        action_replace="Keeping Phong visibly asleep on the hospital bed and BeCom's purple backpack still resting on her shoulders from 22-S07 (neither Phong nor the purple backpack disappears), Thao leans in quietly from the right and spreads a thin pale-green hospital blanket gently over her sleeping daughter",
    ),
    "23-S02": dict(
        force_ref="REF-23-S01-END",
        cam_replace="Single unbroken 9-second continuous shot (35mm medium-wide inside the EXACT dim 3:00 AM VINTAGE YELLOW-TILED PHỞ KITCHEN of 23-S01 & 23-S03 — tall stainless stockpot simmering on blue flame on the LEFT, stainless prep table with green herb baskets & stacked white bowls on the RIGHT, dark open kitchen doorway at back; ABSOLUTELY ZERO bright modern white refrigerator or white apartment kitchen! Thin unshaven Phong in creased grey jacket kneels on both knees on the old kitchen tiles at the back-left doorway while Thao in cream blouse stands motionless on the right), locked off, zero cuts",
        action_replace="Inside the exact dim 3:00 AM vintage yellow-tiled phở kitchen of 23-S01 (tall stainless stockpot simmering, green herb baskets and stacked white bowls intact, never a white modern kitchen), thin unshaven Phong in his creased grey jacket drops onto both knees on the tiled doorway floor with hands flat on his thighs and raises his wet eyes pleading earnestly toward Thao standing silent on the right",
    ),
    "23-S06": dict(
        drop_looks=["P_MUOI"],
        action_replace="BaLanh, home from hospital, nods gently over her teacup on the left with quiet relief; Thao answers calmly on the right without smiling, her eyes resting quietly on the single old wooden-handled ladle hanging on its nail on the plain yellow plaster wall",
    ),
    "24-S03": dict(
        cam_replace="50mm medium close two-shot right outside the quiet green primary-school gate in soft morning light: BeCom (school uniform, red scarf, purple backpack, round glasses) standing on the left, Phong (navy wool sweater over white collar, NO eyeglasses) crouched down at eye level on the right so both faces and lips are large and clearly visible; locked off, zero cuts",
        action_replace="Crouched at eye level beside the school gate with face and lips clearly visible in front three-quarter view, Phong straightens BeCom's red scarf gently and speaks clearly and warmly to her in crisp Northern Hanoi Vietnamese (voice clear above soft distant street ambience); BeCom listens with quiet cautious hope and nods once",
    ),
    "25-S03": dict(
        force_ref="REF-25-S02-END",
        soft_night=True,
        cam_replace="Single unbroken 10-second continuous shot (35mm medium-wide inside the EXACT warm-lit evening living room of 25-S01 & 25-S02 — dark brown low wooden dinner table centre-left holding the EXACT THREE WHITE BOWLS, woven mat on the floor right, iron-banister stairs behind, warm ceiling lamp and dark evening window left: Thao seated on the LEFT beside the dark brown low table matching 25-S01/02 — NEVER flipped right and NEVER changing to a bright light-wood dining table — while Phong in his navy blazer comes up the back stairs and pauses centre-right avoiding the table), locked off, zero cuts",
        action_replace="Strictly keeping Thao on the LEFT beside the exact dark-brown low wooden table with three bowls from 25-S01/02 (never flipping Thao right or swapping the table), Phong comes up the dark stairs late in his navy blazer loosening his collar and waves the dinner away; leaning slightly closer, Thao catches the faint scent on his blazer collar and names it softly while Phong brushes her off dismissively",
    ),
    "25-S04": dict(
        force_ref="REF-25-S02-END",
        soft_night=True,
        prev_5s_replace="In the quiet warm-lit evening living room, BeCom sits calmly on the woven mat holding her two small cloth dolls while Thao sits on the left beside the dark-brown low wooden dinner table with three bowls.",
        cam_replace="Single unbroken 8-second continuous shot (50mm calm medium two-shot in the EXACT warm-lit evening living room of 25-S01 & 25-S02: Thao seated on the LEFT beside the dark-brown low wooden dinner table with three white bowls still clearly visible, BeCom — matching 25-S01/02's exact look — seated calmly on the woven mat on the RIGHT holding her EXACT two small cloth dolls from 'Đạo cụ · Hai búp bê' looking gently up at her mother), locked off, zero cuts",
        action_replace="Under the warm evening ceiling lamp with the dark-brown low wooden table and three bowls still visible on the left, BeCom sits calmly on the woven mat holding her exact two small soft cloth dolls (boy doll in white shirt/grey pants and girl doll in brown dress with black yarn bun) and looks up innocently to ask her mother a quiet question; Thao (bare face, NO glasses) pauses holding her spoon over her bowl and stares at her daughter in stunned quiet silence",
    ),
    "25-S05": dict(
        force_ref="REF-25-S04-END",
        soft_night=True,
        cam_replace="Single unbroken 5-second continuous shot (50mm two-shot at the child's eye level strictly matching 25-S04's exact lighting, dark-brown low table on the left, BeCom's exact appearance and glasses consistency, and the EXACT SAME two soft cloth dolls — boy doll and girl doll with black yarn bun — without any doll or glasses morphing: Thao kneeling on the LEFT, BeCom seated on the mat on the RIGHT), locked off, zero cuts",
        action_replace="Strictly matching BeCom's exact look and two cloth dolls from 25-S04 (zero morphing of glasses or doll hair), BeCom waits calmly with both cloth dolls in her lap; Thao kneels down to her daughter's eye level on the left, gently takes the exact girl cloth doll from her hand, and answers with quiet unwavering resolve",
    ),
    "25-S06": dict(
        dur=6,
        no_ref=True,
        drop_looks=["PH3"],
        cam_replace="Single unbroken 6-second continuous shot (50mm quiet medium shot inside the warm-lit evening bedroom: wooden bedside table with warm lamp on the left — completely clear wooden surface with NO glass of water tonight; Thao in cream cotton blouse standing calmly beside the wooden bedside table looking down at the empty tabletop, locked off), zero cuts",
        action_replace="In the quiet warm-lit evening bedroom, Thao stands calmly beside the small wooden bedside table on the left under the warm lamp; the wooden tabletop beside the lamp is completely empty with no glass of water and no saucer tonight; Thao looks steadily at the empty wooden surface for a long beat, then turns quietly away with calm resolve",
    ),
    "26-S01": dict(
        no_ref=True,
        drop_looks=["P_MUOI"],
        cam_replace="Single unbroken 5-second continuous shot (50mm two-shot inside BaLanh's grey-lit alley house STRICTLY LOCKING 26-S02..06's exact axis: wooden altar shelf on far LEFT, BaLanh seated on the LEFT picking green beans in a flat tray at her low stool, ONE SINGLE old wooden-handled soup ladle hanging quietly on its nail on the bare yellow plaster wall behind them, Thao standing dry-eyed and straight on the RIGHT right inside the open alley doorway — NEVER flipping Thao to the left!), locked off, zero cuts",
        action_replace="Strictly keeping BaLanh seated on the LEFT shelling green beans beside the left altar shelf, ONE single old wooden-handled ladle hanging on the plain yellow plaster wall, and Thao standing straight and dry-eyed inside the RIGHT alley doorway, Thao speaks at once calmly and firmly; BaLanh's hands pause still over the green beans without looking up",
    ),
    "26-S04": dict(
        force_ref="REF-26-S03-END",
        cam_replace="Single unbroken 7-second continuous shot (50mm warm medium two-shot inside BaLanh's grey-lit alley house strictly matching 26-S03 & 26-S05: BaLanh standing on the LEFT, Thao standing on the RIGHT, plain bare yellow plaster wall behind with NO extra ladle on the wall — ONLY ONE solid unbroken old soup ladle with round dented aluminium bowl and single dark wooden handle with red string loop exists in frame, NEVER morphing into a flat board or splitting into two pieces!), locked off, zero cuts",
        dur=7,
        action_replace="In the quiet grey-lit room with the wall behind completely bare (no second ladle), BaLanh stands on the left holding the ONE solid unbroken old wooden-handled aluminium soup ladle upright in both hands and places it cleanly and reverently into Thao's waiting palms on the right; Thao cradles that exact solid round-bowled wooden-handled soup ladle steadily in both hands (ladle stays solid and unbroken through every frame, matching 26-S05) and looks down at it with glistening eyes",
    ),
    "27-S05": dict(
        force_ref="REF-27-S04-END",
        cam_replace="Single unbroken 5-second continuous shot (50mm over-the-shoulder inside the warm yellow-tiled phở kitchen STRICTLY PRESERVING 27-S04 & 27-S06's exact table axis: Phong's dark navy blazer shoulder in the LEFT foreground, Thao in her crisp white shirt seated sharp facing left on the RIGHT across the stainless kitchen table with the white divorce paper and envelope lying flat between them — NEVER flipping Thao to the left or Phong to the right!), locked off, zero cuts",
        action_replace="Strictly maintaining Phong on the LEFT foreground and Thao in her crisp white shirt seated on the RIGHT across the stainless kitchen table (matching 27-S04 & 27-S06, divorce paper resting flat on the table), Thao looks steadily left at Phong and delivers her calm decided terms clearly without anger",
    ),
    "27-S07": dict(
        force_ref="REF-27-S06-END",
        cam_replace="Single unbroken 10-second continuous shot (50mm two-shot inside the EXACT WARM YELLOW-TILED VINTAGE PHỞ KITCHEN of 27-S06 & 27-S08 — warm yellow-cream walls, tall stainless stockpot on left, green herb baskets and stacked white porcelain bowls on right, ABSOLUTELY NO cold blue-teal tiled modern room!: Tra in her red dress slips in from the LEFT stopping beside the table, Thao in her crisp white shirt stands calm and poised on the RIGHT), locked off, zero cuts",
        action_replace="Inside the exact warm yellow-tiled vintage phở kitchen of 27-S06 & 27-S08 (keeping warm daylight, tall stockpot, herb baskets and stacked bowls — never cold blue tiles), Tra enters from the left in her red dress pressing a hand dramatically over her heart as fake tears well up apologizing sweetly; Thao stands composed and dry-eyed on the right answering calmly and evenly without a trace of anger",
    ),
    "28-S03": dict(
        force_ref="REF-28-S02-END",
        cam_replace="Single unbroken 5-second continuous shot (65mm close-up in the empty newly reopened phở shop with red opening ribbons and gold balloons behind: the glowing white ring light stands upright on its tripod with a BLACK SMARTPHONE CLEARLY CLAMPED RIGHT IN THE CENTRE OF THE RING LIGHT — rear camera lens visibly pointing forward into the empty room, NEVER an empty hollow ring without a phone!), locked off, zero cuts",
        action_replace="In the suddenly empty shop draped with gold balloons and red opening ribbon, the bright white ring light stays switched ON with the black smartphone clearly clamped right inside the centre of the ring, its rear camera lens still actively pointing out into the room",
    ),
    "28-S06": dict(
        no_ref=True,
        cam_replace="Single unbroken 5-second continuous shot (50mm medium shot in the mossy Hanoi alley: CoXuyen in her maroon quilted vest, blue apron and shoulder towel seated on a low wooden stool with a BLACK SMARTPHONE CLEARLY PROPPED UP ON HER LAP/KNEE facing her — phone clearly visible throughout all 5 seconds!), locked off. Eyeline: CoXuyen looks down laughing at the phone propped on her knee, never into the camera lens",
        action_replace="Seated on a low stool in the mossy old alley with a black smartphone visibly propped upright on her knee/lap (screen angled away from camera), CoXuyen rocks back laughing hard and slaps her knee beside the phone in sharp Hanoi delight",
    ),
    "29-S03": dict(
        force_ref="REF-29-S02-END",
        cam_replace="Single unbroken 5-second continuous shot (50mm over-the-shoulder in the overcast mossy alley STRICTLY LOCKING 29-S01 & 29-S02's exact doorway axis: Tra in her dark grey hooded sweatshirt on the LEFT foreground, Thao in her dusty-pink puffer jacket, grey scarf and navy apron standing at her wooden doorway on the RIGHT handing ONE clear glass of warm water on its white saucer leftward into Tra's hands — NEVER flipping Thao to the left or Tra to the right!), locked off, zero cuts",
        action_replace="Strictly maintaining Tra in her dark grey hoodie on the LEFT and Thao in her pink puffer jacket at the wooden doorway on the RIGHT (matching 29-S01 & 29-S02), Thao speaks softly as to a tired child handing the clear glass of warm water on its white saucer from RIGHT to LEFT into Tra's hands; Tra accepts the glass bewildered, staring down into the warm water as one unguarded tear falls",
    ),
    "29-S05": dict(
        force_ref="REF-29-S04-END",
        cam_replace="Single unbroken 7-second continuous shot (35mm medium-wide in the rainy dark night Hanoi alley STRICTLY LOCKING 29-S04 & 29-S07's exact axis and props: Thao in her dusty-pink puffer jacket, grey scarf and navy apron standing under the tin awning on the LEFT beside ONLY ONE SINGLE glowing charcoal stove with its simmering pot — ABSOLUTELY ONLY ONE STOVE, NEVER two or three charcoal stoves! — while Phong in his wet creased grey jacket drops onto both knees on the wet paving stones on the RIGHT facing left toward Thao), locked off, zero cuts",
        action_replace="Strictly keeping Thao under the tin awning on the LEFT beside ONLY ONE single glowing charcoal stove (zero extra stoves!) and Phong on the RIGHT matching 29-S04, Phong drops onto both knees on the rain-slick stones on the right looking up through the rain pleading desperately; Thao stands calm and quiet on the left answering without anger",
    ),
    "29-S06": dict(
        force_ref="REF-29-S05-END",
        cam_replace="Single unbroken 9-second continuous shot (35mm medium-wide in the rainy dark night alley STRICTLY MAINTAINING 29-S04 & 29-S05's exact axis and SINGLE charcoal stove: Thao on the LEFT beside the ONE single glowing charcoal stove under the awning lays down her bamboo fan, steps calmly rightward into the rain toward kneeling Phong on the RIGHT, lifts him up by both elbows and brushes the mud gently off his trouser knees so Thao stays on the LEFT and Phong stands facing her on the RIGHT ready to hand off directly into 29-S07!), locked off, zero cuts",
        action_replace="Strictly keeping ONLY ONE single glowing charcoal stove under the left awning and Thao on the LEFT / Phong on the RIGHT (matching 29-S04, 29-S05 and 29-S07), Thao lays down her bamboo fan, steps calmly into the rain, lifts Phong upright by both elbows and brushes the wet mud softly from his trouser knees while delivering her quiet final truth",
    ),
    "30-S11": dict(
        force_ref="REF-30-S10-END",
        add_looks=["TH4", "BL3", "CO4"],
        cam_replace="Single unbroken 5-second continuous shot (28mm wide slow pull-back from 30-S10's misty winter morning alley phở stall under the tin awning: ALL THREE named family members visibly present at the warm bustling stall — Thao in her dusty-pink puffer jacket and navy apron holding her clear glass of warm water in both hands smiling serenely, BaLanh in her green quilted jacket and headscarf ladling steaming broth at the tall stockpot, 10-year-old BeCom in her red winter coat and cream knit beanie seated writing at the small low table — plus blurred morning customers in winter jackets queuing along the mossy wall, while across the quiet misty street the old shop's metal shutter stands closed and empty; ZERO random black-jacketed strangers dominating the foreground), slow smooth pull-back, zero cuts",
        action_replace="Slow serene pull-back revealing the whole warm misty morning phở stall alive with rising steam: Thao in her dusty-pink puffer jacket holding her warm water glass in both hands smiling gently, BaLanh in her green quilted jacket proudly ladling broth at the steaming stockpot, BeCom in her red coat and knit beanie at her low table, and blurred winter customers waiting happily along the alley wall, while across the misty street the old shop shutter remains closed and silent",
    ),
    "26-S05": dict(
        no_ref=True,
        drop_looks=["P_MUOI"],
        action_replace="In the quiet grey-lit room (plain bare yellow plaster wall behind with NO extra ladle on the wall), BaLanh stands on the left speaking the three words she has never said before; Thao stands one step right holding that SINGLE old wooden-handled soup ladle close in both arms with head bowed; BaLanh reaches up gently and strokes her daughter's hair once with trembling tenderness",
    ),
}


def credit_cost(dur_s):
    """Bảng tín dụng xác minh thực tế trên Google Flow (Omni 1.2 Flash · 720p · x1)."""
    if dur_s <= 10:
        return dur_s * 3
    return 30 + (dur_s - 10) * 6


def sanitize_offscreen(text, present_pers):
    out = text
    for per, alias in OFFSCREEN_ALIAS.items():
        if per not in present_pers:
            out = re.sub(r"\b" + re.escape(per) + r"\b", alias, out)
    return out


def flow_asset_name(c):
    return LOOK[c][1] if c in LOOK else PROPS[c][0]


def raw_refs_for_looks(looks, place):
    r = []
    for c in looks:
        if not base.is_x(c):
            nm = flow_asset_name(c)
            if nm not in r:
                r.append(nm)
    if LOC.get(place):
        r.append(LOC[place])
    return r


def split_sentences_for_timing(lines):
    """Tách câu thoại dài >= 7 từ có nhiều vế (., !, ?) thành các nhịp thở 0.4s để Omni không vấp hay lặp chữ."""
    expanded = []
    for c, txt in lines:
        parts = [p.strip() for p in re.split(r"(?<=[.!?…])\s+", txt.strip()) if p.strip()]
        if len(parts) >= 2 and len(txt.split()) >= 7:
            for p in parts:
                expanded.append((c, p, True))
        else:
            expanded.append((c, txt.strip(), False))
    return expanded


def format_dialogue_times(lines, start_at=LEAD):
    expanded = split_sentences_for_timing(lines)
    t = start_at
    out = []
    prev_c = None
    for c, s, is_split in expanded:
        if prev_c is not None:
            t += (0.40 if c == prev_c else GAP)
        d = max(0.85, base.syl(s) / RATE)
        out.append((c, s, round(t, 1), round(t + d, 1)))
        t += d
        prev_c = c
    end_t = out[-1][3] if out else start_at
    return out, round(end_t, 1)


def calc_merged_duration(raw_shots, custom_dur=None):
    """Tính thời lượng chuẩn 5–15 giây cho 1 step (khóa chống dư khoảng lặng ở clip có thoại để Omni không lặp chữ)."""
    all_lines = []
    for s in raw_shots:
        all_lines.extend(s[7])
    if custom_dur is not None:
        return custom_dur
    if not all_lines:
        raw_sum = sum(max(3.5, s[2] * 0.85) for s in raw_shots)
        return max(MIN_STEP_S, min(MAX_STEP_S, int(round(raw_sum))))
    # Có thoại: khóa đệm vào tối đa 1.4s và đệm ra 1.2–1.8s (không bao giờ để dư > 2.2s tránh Omni tự điền lặp thoại!)
    silent_before = 0.0
    seen_line = False
    silent_after = 0.0
    for s in raw_shots:
        if s[7]:
            seen_line = True
        elif not seen_line:
            silent_before += 0.8
        else:
            silent_after += 0.6
    start_at = round(min(1.6, LEAD + min(0.8, silent_before)), 1)
    timed, end_t = format_dialogue_times(all_lines, start_at=start_at)
    need = end_t + min(1.8, max(TAIL, 0.8 + silent_after))
    return max(MIN_STEP_S, min(MAX_STEP_S, int(math.ceil(need))))


# ─────────────────── KẾ HOẠCH STEP THỦ CÔNG CHẤT LƯỢNG ĐẠO DIỄN ───────────────────
# Cảnh 01 (8 step 6–13s, bao trọn 100% 15 shot gốc và 100% thoại Cảnh 01)
# + 3 step Tua trước (13-S05, 13-S06, 08-S07) được thiết kế chi tiết từng mốc giây và prev_clip_ref.

CUSTOM_SCENE_STEPS = {
 "01": [
  dict(
   code="01-S01", name="Nồi nước dùng, hớt bọt & rót nước ấm", dur=12, place="BEPQUAN_3H",
   raw_codes=["01-01", "01-02", "01-03"],
   looks=["TH1", "P_NOI", "P_COC"],
   prev_clip_ref=None,
   prev_clip_note="",
   cam="Single unbroken 12-second shot starting close on the simmering stockpot, then smoothly pulling back to a 50mm medium shot of Thao at the pot and gliding slightly right to frame her hands pouring warm water at the prep table beside the stove; no cuts",
   prev_5s="Opening of Scene 01 (six months earlier, 3:00 AM in the dark phở shop kitchen, rising smoothly out of a 0.8s dip-to-black from the cold open): the tall dented aluminium stockpot has already been simmering quietly for hours over a low blue gas flame under one bare warm bulb.",
   action="Clear beef broth trembles at a bare simmer around marrow bones and charred ginger with thin wisps of steam rising; as the camera pulls back smoothly, Thao stands alone skimming foam with a wire skimmer, tastes a small spoonful and gives one calm satisfied nod; she then turns half a step to the prep table beside the stove, lifts a kettle and pours steaming warm water into a plain clear glass resting on a small white saucer, the small pale burn scar on her left wrist catching the warm bulb light",
   timed_beats="0.0s–3.0s: close on the simmering stockpot and rising steam (entry cushion) | 3.0s–7.2s: smooth unbroken pull-back to Thao skimming foam, tasting a spoonful and nodding softly | 7.2s–10.8s: Thao tilts the kettle to pour steaming warm water to three-quarters full in the glass on its white saucer (scar on left wrist visible) | 10.8s–12.0s: kettle pulled clear, steady hold on the single steaming glass on its saucer.",
   next_5s="Hold the single steaming clear glass standing on its small white saucer completely steady for the final 1.2s (kettle out of frame, hands calm) to hand off cleanly via a 0.40s dissolve into 01-S02 (Thao carrying this exact glass upstairs into the 3:00 AM bedroom).",
   lines=[], line_times=[],
   extra="a slow bubble breaking, broth at a low simmer, water pouring into a glass",
   transition_out=dict(type="dissolve", video_s=0.40, audio_s=0.40, audio_mode="crossfade", reason="Chuyển không gian liền mạch: từ bếp 3h sáng tầng 1 lên phòng ngủ tầng 2"),
  ),
  dict(
   code="01-S02", name="Đặt cốc nước đầu giường", dur=7, place="NGU_DEM",
   raw_codes=["01-04"],
   looks=["TH1", "PH3", "P_COC"],
   prev_clip_ref="BL2-01-S01",
   prev_clip_note="Use attached previous video clip (BL2-01-S01) strictly to lock Thao's exact appearance, her brown apron, the exact clear glass of warm water on its small white saucer, and the dim 3:00 AM warm-bulb mood. Do NOT replay the kitchen footage; open directly in the upstairs bedroom.",
   cam="35mm medium-wide from the foot of the bed, Phong sleeping on the right, wooden bedside table on the left, locked off",
   prev_5s="5 seconds earlier (01-S01): Thao finished pouring steaming warm water into the plain clear glass on its white saucer in the 3:00 AM kitchen. Carrying that exact single glass on its white saucer upstairs into the dim bedroom, she tiptoes quietly to the left side of the bed.",
   action="Phong sleeps peacefully on the right side of the bed; standing right beside the small wooden side table to the left of the bed, Thao gently sets the single clear glass of warm water on its white saucer onto the flat wooden tabletop right next to the glowing bedside lamp and leaves it standing neatly beside the lamp; then with both hands empty she reaches over to tuck the blanket gently up over Phong's shoulder and quietly steps back",
   timed_beats="0.0s–1.0s: quiet entry cushion as Thao approaches the left bedside table holding the single glass on saucer while Phong sleeps right | 1.0s–5.4s: sets glass firmly on the bedside table centre, leaves it there, tucks blanket with both hands clearly empty and steps quietly back | 5.4s–7.0s: calm silent hold — glass undisturbed on table, Thao's hands completely empty, zero prop duplication.",
   next_5s="Hold the quiet dim bedroom completely steady for the final 1.4s (single glass resting undisturbed on the left bedside table, Thao stepped back with empty hands) to hand off cleanly into a 0.80s dip-to-black 4-hour time jump (3:00 AM → 7:00 AM).",
   lines=[], line_times=[],
   extra="a glass touching wood softly",
   transition_out=dict(type="dip_to_black", video_s=0.80, audio_s=0.60, audio_mode="fade", reason="Bước nhảy thời gian 4 tiếng: từ phòng ngủ 3h sáng sang quán phở 7h sáng"),
  ),
  dict(
   code="01-S03", name="Quán kín bàn & Phong dẻo miệng", dur=11, place="QUAN_SANG",
   raw_codes=["01-05", "01-06"],
   looks=["PH1", base.KHACHLON],
   prev_clip_ref=None,
   prev_clip_note="",
   cam="Single unbroken 11-second shot opening wide 28mm across the packed morning phở shop (cashier counter on the left, steaming tables centre, curtained kitchen doorway on the right) and gliding smoothly forward into a 50mm two-shot at the left wooden cashier counter, Phong behind the counter on the left, the older female customer on the right; no cuts",
   prev_5s="4-hour time jump rising cleanly out of a 0.80s dip-to-black from the quiet 3:00 AM bedroom (01-S02): it is now 7:00 AM golden morning rush in the ground-floor Hanoi phở shop, low sunlight slanting in from the tree-lined street and every wooden table packed with diners.",
   action="Morning diners bend over steaming phở bowls as the camera glides smoothly to the wooden cashier counter on the left; behind the counter Phong hands the cheerful 50-year-old female customer her change with a charming wink and a small playful bow; delighted, she laughs and lightly swats his forearm",
   timed_beats="0.0s–3.2s: wide establishing glide across the bustling 7:00 AM sunlit phở shop arriving at the left cashier counter (lips closed) | 3.2s–8.6s: Phong hands change with a wink and speaks first, the customer laughs, taps his arm and replies in authentic Northern Hanoi Vietnamese | 8.6s–11.0s: both hold warm natural smiles in morning bustle, lips closed.",
   next_5s="Hold Phong's easy grin behind the left counter and the smiling customer steady with lips closed for the final 1.5s, establishing the master 7:00 AM sunlit phở shop look and handing off smoothly via a 0.35s dissolve into 01-S04 (Phong stepping across to charm a younger customer at a table).",
   lines=[("PH1", "Chị Hoa hôm nay trẻ ra đấy nhé."), (base.KHACHLON, "Cái anh này, dẻo mồm!")],
   line_times=[("PH1", "Chị Hoa hôm nay trẻ ra đấy nhé.", 3.6, 5.9), (base.KHACHLON, "Cái anh này, dẻo mồm!", 6.5, 8.2)],
   extra="chopsticks and spoons on bowls, cheerful morning chatter",
   transition_out=dict(type="dissolve", video_s=0.35, audio_s=0.35, audio_mode="crossfade", reason="Nối mượt nhịp dẻo miệng của Phong từ quầy thu ngân sang bàn khách"),
  ),
  dict(
   code="01-S04", name="Phở anh nấu ngon thế", dur=7, place="QUAN_SANG",
   raw_codes=["01-07"],
   looks=["PH1", base.KHACHNU],
   prev_clip_ref="BL2-01-S03",
   prev_clip_note="Use attached previous video clip (BL2-01-S03) strictly to lock the exact 7:00 AM golden sunlight, phở shop tables, Phong's exact face, white rolled-sleeve shirt, steel watch and Northern Hanoi voice timbre. Do NOT replay the counter scene and do NOT include the older customer from 01-S03.",
   cam="50mm two-shot at a sunlit wooden table, the seated young female customer on the left, Phong standing on the right leaning one hand on the table, locked off",
   prev_5s="5 seconds earlier (01-S03): Phong charmed an older customer at the left cashier counter during the 7:00 AM rush. Moments later in the exact same golden sunlit dining room, he stands on the right beside a wooden table where a young female office worker sits on the left over her steaming bowl of phở.",
   action="The young female customer looks up from her steaming bowl beaming with genuine admiration; Phong leans one hand casually on her table with a proud easy grin and effortlessly claims credit for the broth",
   timed_beats="0.0s–0.8s: silent entry cushion at the sunlit table matching 01-S03 light (lips closed) | 0.8s–5.2s: young customer praises the phở and Phong grins claiming family craft in crisp Northern Hanoi Vietnamese | 5.2s–7.0s: Phong holds his proud charming smile, lips closed.",
   next_5s="Hold Phong's proud easy grin and the delighted customer steady with lips closed for the final 1.4s, handing off via a sharp L-cut (0.35s audio carry) straight behind the kitchen curtain into 01-S05 where the cook overhears his boast.",
   lines=[(base.KHACHNU, "Phở anh nấu ngon thế!"), ("PH1", "Nghề gia truyền mà em.")],
   line_times=[(base.KHACHNU, "Phở anh nấu ngon thế!", 0.8, 2.5), ("PH1", "Nghề gia truyền mà em.", 3.1, 4.9)],
   extra="",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.35, audio_mode="l_cut", reason="L-cut điện ảnh: giữ dư âm 'Nghề gia truyền mà em' cắt thẳng vào bếp thấy Thảo khựng tay"),
  ),
  dict(
   code="01-S05", name="Thảo nghe hết · Gia truyền nhà ai · Kệ anh ấy", dur=8, place="BEPQUAN",
   raw_codes=["01-08", "01-09", "01-10"],
   looks=["CX1", "TH1"],
   prev_clip_ref="BL2-01-S01",
   prev_clip_note="Use attached kitchen frame (REF-01-S01-BEP) strictly to lock the exact cramped kitchen layout, stockpot corner and Thao's exact face/bun/brown apron — now lit by bright 7:00 AM morning daylight from the window mixed with one warm bulb.",
   cam="Single unbroken 8-second 50mm two-shot inside the steamy morning kitchen beside the curtained dining-room doorway: CoXuyen stacking white bowls on the left, Thao ladling broth at the prep table on the right; locked off, no cuts",
   prev_5s="5 seconds earlier (01-S04): just beyond the faded kitchen curtain, the husband off camera boasted 'Nghề gia truyền mà em.' Inside the steamy 7:00 AM kitchen, both women hear every word.",
   action="Thao's ladling hand pauses for half a beat above a steaming white bowl then calmly resumes pouring; CoXuyen on the left jerks her chin sharply toward the curtain and mutters out of the side of her mouth; Thao gives a tiny tired shake of her head, wipes the bowl rim with her thumb and answers softly glancing left at CoXuyen before sliding the finished bowl left",
   timed_beats="0.0s–1.4s: silent entry — Thao's ladling hand pauses half a second overhearing the boast, then resumes pouring (lips closed) | 1.4s–3.1s: CoXuyen (left) mutters crisply | 3.8s–6.6s: Thao (right) shakes her head gently, wipes the bowl rim and answers softly in two calm phrases | 6.6s–8.0s: Thao slides the finished bowl left with a small tired smile, lips closed.",
   next_5s="Hold Thao's calm lowered gaze and the quiet steamy kitchen steady with lips closed for the final 1.2s as the bowl rests ready, handing off cleanly via a 0.40s dissolve out to the bright sunlit shop entrance in 01-S06.",
   lines=[("CX1", "Gia truyền nhà ai không biết."), ("TH1", "Kệ anh ấy, cô ạ. Khách vui là được.")],
   line_times=[("CX1", "Gia truyền nhà ai không biết.", 1.4, 3.1), ("TH1", "Kệ anh ấy, cô ạ.", 3.8, 5.0), ("TH1", "Khách vui là được.", 5.3, 6.6)],
   extra="broth simmering, clinking porcelain bowls",
   transition_out=dict(type="dissolve", video_s=0.40, audio_s=0.40, audio_mode="crossfade", reason="Chuyển không gian mượt từ bếp ấm tĩnh sang cửa quán nắng rực đón Trà bước vào"),
  ),
  dict(
   code="01-S06", name="Cô gái váy trắng & Dựng chân máy", dur=11, place="QUAN_SANG",
   raw_codes=["01-11", "01-12"],
   looks=["TR1", "P_CHANMAY"],
   prev_clip_ref="BL2-01-S04",
   prev_clip_note="Use attached earlier dining-room video clip (BL2-01-S04) strictly to lock the exact 7:00 AM sunlit phở shop interior, cream tiled walls, worn wooden tables and PACKED blurred morning diners eating phở at surrounding tables (NEVER an empty zero-diner shop). Do NOT include the husband or customer from 01-S04 — only Tra is the featured subject here.",
   cam="Single unbroken 11-second shot opening 35mm medium-wide toward the bright sunlit street doorway with 5–7 blurred morning diners seated eating steaming phở at surrounding tables, then panning smoothly with Tra — visibly carrying her folded slim black ring-light tripod in her hand from frame 1 so the tripod NEVER teleports out of thin air — as she steps to one free wooden table and sets up her tripod; no cuts",
   prev_5s="5 seconds earlier (01-S05): inside the steamy kitchen the cook finished a bowl saying 'Khách vui là được.' Dissolving back out into the bustling 7:00 AM dining room packed with morning diners, golden sunlight pours through the open street doorway.",
   action="Backlit from the sunlit street, Tra steps gracefully across the threshold in her crisp white dress ALREADY CARRYING her slim folded black tripod and unlit ring light visibly in her right hand (phone in her left hand), pausing with a bright smile as nearby seated blurred morning diners glance over from their phở bowls; she glides smoothly to one free wooden table among the occupied tables, opens and stands that exact tripod on the wooden table, clamps her black smartphone squarely in the centre of the ring (back visible, screen unreadable) and clicks the switch so bright white ring light blooms onto her smiling face",
   timed_beats="0.0s–4.0s: backlit entrance into the busy diner-filled shop — Tra enters carrying her folded tripod visibly in hand as blurred diners glance over | 4.0s–9.6s: smooth pan as she walks to a free wooden table, sets up the tripod, clamps her smartphone squarely inside the ring and clicks the white ring light ON | 9.6s–11.0s: glowing white ring light with clamped phone illuminates Tra's radiant smile steadily, blurred diners visible behind, lips closed.",
   next_5s="Keep the white ring light switched ON and glowing steadily onto Tra's smiling face for the final 1.4s, handing off directly via a continuous hard cut into 01-S07 (close-up of Tra with that exact glowing ring light reflected in her eyes).",
   lines=[], line_times=[],
   extra="soft morning chatter softening, a crisp plastic switch click",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt nối đúng khoảnh khắc đèn tròn vừa bật sáng sang cận mặt Trà mở đầu livestream"),
  ),
  dict(
   code="01-S07", name="Cả nhà ơi · Quán siêu xinh", dur=8, place="QUAN_SANG",
   raw_codes=["01-13", "01-14"],
   looks=["TR1", "P_CHANMAY"],
   prev_clip_ref="BL2-01-S06",
   prev_clip_note="Use attached final frame from previous clip (REF-01-S06-END) strictly to lock Tra's exact white dress, beauty mark, table position, glowing white ring-light tripod and 7:00 AM shop light. Pick up right after the ring light turned ON — do NOT replay her entrance or setup.",
   cam="Single unbroken 8-second shot opening 85mm close-up with the glowing white ring light reflected as two tiny circles in Tra's eyes, then pulling back smoothly into a 50mm medium shot arcing gently left beside the tripod; no cuts. Eyeline: Tra looks directly at her phone clamped in the glowing ring light, speaking to her viewers.",
   prev_5s="5 seconds earlier (01-S06): Tra placed her slim tripod on the wooden table in the sunlit 7:00 AM phở shop and clicked the ring light ON. This shot picks up immediately on the next breath with the white ring light already glowing onto her face.",
   action="Tra tilts her head, presses both palms lightly to her cheeks and greets her phone in a honeyed Northern Hanoi voice; then as the camera pulls back and arcs gently left beside the glowing tripod, she sweeps one graceful hand around the sunlit shop like a charming hostess, eyes sparkling",
   timed_beats="0.0s–0.8s: silent entry close-up with glowing ring-light catchlights in Tra's eyes (lips closed) | 0.8s–2.0s: honeyed greeting 'Cả nhà ơi…' with palms to cheeks | 2.0s–2.6s: smooth pullback & gentle left arc | 2.6s–6.0s: sweeps hand around the shop delivering 'Hôm nay Trà ghé một quán phở siêu xinh ạ.' in sweet Northern Hanoi Vietnamese | 6.0s–8.0s: holds radiant sparkling smile toward her phone as the arc settles, lips closed.",
   next_5s="Hold Tra's sparkling smile toward the glowing tripod steady with lips closed for the final 1.5s, handing off directly via a continuous hard cut across the room to 01-S08 (the shop owner behind the left counter watching her).",
   lines=[("TR1", "Cả nhà ơi…"), ("TR1", "Hôm nay Trà ghé một quán phở siêu xinh ạ.")],
   line_times=[("TR1", "Cả nhà ơi…", 0.8, 2.0), ("TR1", "Hôm nay Trà ghé một quán phở siêu xinh ạ.", 2.6, 6.0)],
   extra="",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt đối góc phản ứng trong quán phở: từ Trà quay livestream sang Phong đứng sau quầy"),
  ),
  dict(
   code="01-S08", name="Phong nhìn", dur=6, place="QUAN_SANG",
   raw_codes=["01-15"],
   looks=["PH1"],
   prev_clip_ref="BL2-01-S03",
   prev_clip_note="Use attached earlier counter video clip (BL2-01-S03) strictly to lock Phong standing behind the exact same left wooden cashier counter, same rolled-sleeve white shirt, steel watch and 7:00 AM sunlight. Do NOT include any customer at the counter and keep the foreground completely clear.",
   cam="85mm close-up behind the left wooden cashier counter, slow push-in; keep foreground completely clear of any passing extras. Eyeline: Phong looks toward screen-right at the young woman in white off camera, never into the lens.",
   prev_5s="5 seconds earlier (01-S07): in the centre of the morning phở shop under her glowing ring light, the young woman in white off-screen right brightly greeted her viewers and praised the shop. Across the room behind the left cashier counter, Phong hears her voice and freezes.",
   action="Behind the wooden cashier counter on the left, Phong stops still with the till drawer half open under his hand and stares intently toward screen-right; as the lens pushes in slowly, a fascinated, unguarded smile spreads across his face",
   timed_beats="0.0s–1.0s: silent entry behind the left counter, hand frozen on the open till drawer | 1.0s–4.8s: slow push-in as Phong gazes intently toward screen-right and a slow fascinated smile blooms | 4.8s–6.0s: holds that quiet fascinated smile cleanly, lips closed, zero passers-by in foreground.",
   next_5s="Hold Phong's slow fascinated smile toward screen-right completely steady through the final 1.2s to close Scene 01 cleanly into a 0.60s dip-to-black before Scene 02.",
   lines=[], line_times=[],
   extra="morning shop ambience softly receding",
   transition_out=dict(type="dip_to_black", video_s=0.60, audio_s=0.50, audio_mode="fade", reason="Khép nhịp treo Cảnh 01 · Ba giờ sáng, chuyển sang Cảnh 02 · Cô gái váy trắng"),
  ),
 ],
}

# Các shot ưu tiên cho đoạn Tua trước (Cold Open) — map trực tiếp sang step của Cảnh 13 & Cảnh 08
COLD_OPEN_SHOT_OVERRIDES = {
 "13-06": dict(
   prev_5s="5 seconds earlier (13-05): in the crowded morning phở shop, Tra dropped onto both knees on the tiled floor with her fruit basket tipped beside her, sobbing loudly in front of the standing cook off-screen right. This shot opens immediately with Tra already kneeling, tears glistening, looking up toward screen-right.",
   next_5s="Hold Tra's tearful pleading gaze upward toward screen-right for the final 1.2s with lips closed and shoulders trembling softly, handing off directly via a continuous cut to 13-07.",
   dur=6,
 ),
 "13-07": dict(
   prev_5s="5 seconds earlier (13-06): kneeling on the tiled floor off-screen left, the young woman in white sobbed 'Chị mắng em đi ạ. Em có lỗi với chị.' before the staring diners. This shot cuts immediately to Thao standing frozen above her, ladle gripped tightly in her right hand.",
   next_5s="Hold Thao's stunned helpless gaze scanning the staring shop steady for the final 1.2s, ladle still in hand and lips closed, handing off cleanly to the next shot.",
   dur=5,
 ),
 "08-11": dict(
   prev_5s="5 seconds earlier (08-10): alone in her pastel studio apartment at night, Tra locked her phone, dropped it on the white pillow and rolled flat onto her back. This overhead close-up opens immediately on her face resting on the white pillow, totally alone.",
   next_5s="Hold Tra's cold private half-smirk steady for the final 1.2s under soft pink-white night light, eyes unblinking and mouth closed, handing off cleanly to the next shot (or a 0.8s dip-to-black into 01-S01 in the cold open).",
   dur=6,
 ),
}


def can_merge_group(group, nxt):
    """Quy tắc gom các shot liền nhau cùng bối cảnh vào 1 Step 5–15 giây an toàn trên Omni 1.2 Flash."""
    # Không gom các shot đặc biệt dùng riêng cho Cold Open để vẫn cắt gọn được làm tua trước
    if any(s[0] in ("13-06", "13-07", "08-11") for s in group) or nxt[0] in ("13-06", "13-07", "08-11"):
        return False
    # 1. Phải cùng bối cảnh (place)
    if group[-1][3] != nxt[3]:
        return False
    # 2. Tối đa 3 shot gốc trong 1 step để hành động không quá rối
    if len(group) >= 3:
        return False
    cand = group + [nxt]
    # 3. Kiểm tra không quá 2 người nói khác nhau và không trùng bộ đồ khác nhau của cùng 1 người
    all_looks = []
    for s in cand:
        for c in s[4]:
            if c not in all_looks:
                all_looks.append(c)
    all_lines = []
    for s in cand:
        all_lines.extend(s[7])
    speakers = {c for c, _ in all_lines}
    if len(speakers) > 2:
        return False
    named = [c for c in all_looks if c in LOOK]
    pers = [LOOK[c][0] for c in named]
    if len(pers) != len(set(pers)):
        return False
    # Không tự động gom lên 3 nhân vật (trừ khi 1 shot gốc vốn đã có 3 người); giữ tối đa 2 nhân vật để khung 50mm luôn rõ mặt & đúng trục trái/phải
    if len(named) > 2:
        return False
    # Không gom 2 cận 85mm của 2 nhân vật khác nhau thành cùng 1 góc cận (chỉ gom khi cùng người hoặc ít nhất 1 shot là 2 người / 50mm-35mm)
    prev_named = {c for s in group for c in s[4] if c in LOOK}
    nxt_named = {c for c in nxt[4] if c in LOOK}
    if prev_named and nxt_named and prev_named != nxt_named:
        if all(re.match(r"85mm", s[5]) for s in cand):
            return False
    # Không gom nếu shot gốc có "off-screen" / "out of frame" chỉ người sắp xuất hiện trong cùng step
    if any(re.search(r"off-screen|out of frame", s[6], re.I) for s in cand) and len(named) >= 2:
        return False
    # 4. Tổng ảnh thành phần (tính cả 1 slot dự phòng cho prev_clip_ref) <= 7
    if len(raw_refs_for_looks(all_looks, nxt[3])) + 1 > 7:
        return False
    # 5. Không gom Macro/Insert cận tay với shot có thoại (tránh lỗi khẩu hình trên máy)
    has_macro = any(re.search(r"Macro|on the hands|on their hands|on his hands|on her hands|insert", s[5]) for s in cand)
    if has_macro and all_lines:
        return False
    # 6. Không gom shot có người nói quay lưng / over-the-shoulder ngược với shot nói của chính người bị quay lưng
    for s in cand:
        m = re.search(r"from behind (\w+)", s[5])
        if m:
            back_per = m.group(1)
            for spk, _ in all_lines:
                if spk in LOOK and LOOK[spk][0] == back_per:
                    return False
    # 7. Không gom 2 shot câm phía trước 1 shot có thoại (tránh đệm vào > 2s khiến Omni lặp chữ)
    if all_lines:
        silent_prefix = 0
        for s in cand:
            if s[7]:
                break
            silent_prefix += 1
        if silent_prefix >= 2:
            return False
    # 8. Tổng thời lượng sau khi gom phải nằm trong 5–12 giây (step có thoại tối đa 10s, step câm tối đa 13s)
    dur = calc_merged_duration(cand)
    if all_lines and dur > 10:
        return False
    if dur > 13:
        return False
    # 9. Không gom quá 3 câu thoại trong 1 step để đảm bảo khẩu hình & giọng Bắc cực nét
    if len(all_lines) > 3:
        return False
    return True


def compile_auto_scene(sc, S):
    """Tự động gom các shot gốc của Cảnh sc thành chuỗi Step 5–15 giây kèm prev_clip_ref."""
    raw_shots = S["shots"]
    groups = []
    cur = []
    for s in raw_shots:
        if not cur:
            cur = [s]
        elif can_merge_group(cur, s):
            cur.append(s)
        else:
            groups.append(cur)
            cur = [s]
    if cur:
        groups.append(cur)

    compiled = []
    # Lưu lịch sử step theo bối cảnh để chọn prev_clip_ref thông minh:
    # QUY TẮC VÀNG #5 (Chống đổi mặt): CHỈ đính REF của step cùng bối cảnh có CHUNG ít nhất 1 nhân vật (hoặc không có nhân vật)
    # — TUYỆT ĐỐI không đính khung cận của nhân vật A sang shot đơn của nhân vật B (như Thảo -> Cô Xuyến ở 03-S06 v1)!
    history_by_place = {}
    for idx, grp in enumerate(groups):
        code = f"{sc}-S{idx + 1:02d}"
        place = grp[0][3]
        raw_codes = [s[0] for s in grp]
        looks = []
        for s in grp:
            for c in s[4]:
                if c not in looks:
                    looks.append(c)
        all_lines = []
        for s in grp:
            all_lines.extend(s[7])
            for spk, _ in s[7]:
                if base.is_x(spk) and spk not in looks:
                    looks.append(spk)
        present_pers = {LOOK[c][0] for c in looks if c in LOOK}

        # Chọn thời lượng & timed lines (chặt chống dư khoảng trống gây lặp thoại)
        ov = COLD_OPEN_SHOT_OVERRIDES.get(raw_codes[0]) if len(raw_codes) == 1 else None
        dur = ov["dur"] if ov else calc_merged_duration(grp)
        silent_before = 0.0
        for s in grp:
            if s[7]:
                break
            silent_before += 0.8
        start_at = round(min(1.6, LEAD + min(0.8, silent_before)), 1) if all_lines else LEAD
        line_times, end_t = format_dialogue_times(all_lines, start_at=start_at) if all_lines else ([], 0.0)
        if all_lines and end_t + TAIL > dur:
            dur = min(MAX_STEP_S, int(math.ceil(end_t + TAIL)))
            if end_t + TAIL > MAX_STEP_S:
                line_times, end_t = format_dialogue_times(all_lines, start_at=LEAD)
                dur = min(MAX_STEP_S, max(MIN_STEP_S, int(math.ceil(end_t + TAIL))))
        # Nếu dư quá > 2.2s sau câu cuối -> rút thời lượng cho khít để Omni không lặp lời
        if all_lines and not ov and (dur - end_t) > 2.3:
            dur = max(MIN_STEP_S, int(math.ceil(end_t + TAIL)))

        # Tên step
        if len(grp) == 1:
            name = grp[0][1]
        else:
            name = " · ".join(s[1] for s in grp[:2]) + (f" (+{len(grp) - 2})" if len(grp) > 2 else "")

        # Camera + Eyeline (nếu 1 người có thoại; nếu >= 2 người tuyệt đối không dùng 85mm cận đơn)
        if len(grp) == 1:
            cam = grp[0][5]
            ey = base.eyeline(grp[0])
            if ey:
                cam = f"{cam}.{ey}"
        else:
            named = [c for c in looks if c in LOOK]
            if len(named) >= 2:
                # Ưu tiên máy 2-shot/medium đã có trái-phải (LOẠI TRỪ shot cận tay/Macro để không cắt mất mặt khi đối thoại!)
                two_cams = [
                    x[5] for x in grp
                    if not re.search(r"85mm|Macro|on (?:her|his|their|the)(?: \w+)? hands|insert", x[5], re.I)
                    and re.search(r"left|right|behind|shoulder", x[5], re.I)
                ]
                if two_cams:
                    best_cam = max(two_cams, key=len)
                else:
                    p_left = LOOK[named[0]][0]
                    p_right = LOOK[named[1]][0]
                    best_cam = f"50mm two-shot, {p_left} on the left, {p_right} on the right, locked off"
                ey = ""
            else:
                non_hand_cams = [x[5] for x in grp if not re.search(r"Macro|on (?:her|his|their|the)(?: \w+)? hands|insert", x[5], re.I)]
                pool = non_hand_cams if non_hand_cams else [x[5] for x in grp]
                best_cam = max(pool, key=lambda s_cam: (1 if re.search(r"left|right|behind|shoulder", s_cam, re.I) else 0, len(s_cam)))
                if len(named) >= 1 and non_hand_cams and len(non_hand_cams) < len(grp):
                    if not re.search(r"28mm|35mm|Wide", best_cam, re.I):
                        best_cam = f"50mm medium close-up framing both face and hands ({best_cam}), locked off"
                ey = ""
                if len(named) == 1 and not any(base.is_x(c) for c in looks) and all_lines:
                    first_line_shot = next(s for s in grp if s[7])
                    ey = base.eyeline(first_line_shot)
            cam = f"Single unbroken {dur}-second continuous shot ({best_cam}), subtly reframing as the beats unfold with zero cuts" + (f".{ey}" if ey else "")

        # Hành động gom gọn theo mạch thời gian
        actions = [sanitize_offscreen(s[6].rstrip("."), present_pers) for s in grp]
        action = "; then ".join(actions)
        extras = [s[8] for s in grp if s[8]]
        extra = "; ".join(dict.fromkeys(extras))

        # Áp dụng tinh chỉnh đạo diễn riêng (nếu có)
        sp = STEP_PATCHES.get(code)
        if sp:
            if "replace_looks" in sp:
                looks = [sp["replace_looks"].get(c, c) for c in looks]
                present_pers = {LOOK[c][0] for c in looks if c in LOOK}
            if "drop_looks" in sp:
                looks = [c for c in looks if c not in sp["drop_looks"]]
            if "add_looks" in sp:
                for al in sp["add_looks"]:
                    if al not in looks:
                        looks.append(al)
                present_pers = {LOOK[c][0] for c in looks if c in LOOK}
            if "dur" in sp:
                dur = sp["dur"]
                cam = re.sub(r"Single unbroken \d+-second", f"Single unbroken {dur}-second", cam)
            if "cam_replace" in sp:
                cam = sp["cam_replace"]
            if "action_replace" in sp:
                action = sp["action_replace"]
            if "action_append" in sp:
                action = action.rstrip(".") + "; " + sp["action_append"]
            if "merge_line_indices" in sp and line_times:
                new_lt = list(line_times)
                for i1, i2 in sp["merge_line_indices"]:
                    if i2 < len(new_lt) and new_lt[i1][0] == new_lt[i2][0]:
                        c1, t1, a1, _ = new_lt[i1]
                        _, t2, _, b2 = new_lt[i2]
                        new_lt[i1:i2 + 1] = [(c1, f"{t1} {t2}", a1, b2)]
                line_times = new_lt

        # Chọn prev_clip_ref CHỈ trong CÙNG BỐI CẢNH (place) VÀ thỏa Quy tắc vàng #5 & #7:
        # - prev_pers PHẢI là tập con của present_pers (prev_pers <= present_pers) để TUYỆT ĐỐI không có nhân vật thừa dính kính/mặt/thân sang người khác!
        # - Không dùng shot cận tay/Macro làm REF cho shot mặt/toàn thân!
        prev_clip_ref = None
        prev_clip_note = ""
        if sp and sp.get("force_ref"):
            prev_clip_ref = sp["force_ref"]
            prev_clip_note = (
                f"Use attached saved frame from earlier clip ({prev_clip_ref}) strictly to lock the exact lighting, room layout, props, colours and 180-degree spatial axis in this space. "
                f"Continue smoothly after the previous moment — do NOT replay it and do NOT add any person from it who is not listed in [CHARACTERS]."
            )
        else:
            cands_in_place = [] if (sp and sp.get("no_ref")) else history_by_place.get(place, [])
            chosen_prev = None
            for prev_item in reversed(cands_in_place):
                if re.search(r"Macro|on (?:her|his|their|the) hands|insert", prev_item["cam"], re.I):
                    continue
                prev_pers = {LOOK[c][0] for c in prev_item["looks"] if c in LOOK}
                if prev_pers <= present_pers:
                    chosen_prev = prev_item
                    break
            if chosen_prev is not None and len(raw_refs_for_looks(looks, place)) + 1 <= 7:
                prev_clip_ref = f"REF-{chosen_prev['code']}-END"
                prev_clip_note = (
                    f"Use attached saved frame from earlier clip ({prev_clip_ref}) strictly to lock the exact lighting, room layout, colours and character continuity in this space. "
                    f"Continue smoothly after the previous moment — do NOT replay it and do NOT add any person from it who is not listed in [CHARACTERS]."
                )

        # [PREV 5s]
        if sp and "prev_5s_replace" in sp:
            prev_5s = sp["prev_5s_replace"]
        elif ov and "prev_5s" in ov:
            prev_5s = ov["prev_5s"]
        elif idx == 0:
            prev_5s = f"Opening step of Scene {sc} ({S['khi']} · {S['noi']}), rising cleanly out of a 0.60s dip-to-black from the preceding scene: establish exact light, layout and posture immediately from 0.0s."
        else:
            p_item = compiled[-1]
            p_act = sanitize_offscreen(p_item["action"], present_pers)
            if len(p_act) > 150:
                p_act = p_act[:147].rstrip(" ,;") + "..."
            if p_item["place"] == place:
                prev_5s = f"5 seconds earlier ({p_item['code']}, same space & light): {p_act}. Continue seamlessly from 0.0s keeping exact positions, props and lighting."
            else:
                prev_5s = f"5 seconds earlier ({p_item['code']}, adjacent space): {p_act}. Pick up the narrative momentum immediately in this space from 0.0s."

        # [TIMED BEATS]
        if line_times:
            fa, lb = line_times[0][2], line_times[-1][3]
            timed_beats = (
                f"0.0s–{fa:.1f}s: silent visual entry cushion matching previous step (lips closed) | "
                f"{fa:.1f}s–{lb:.1f}s: core continuous action + Northern Hanoi Vietnamese dialogue delivered naturally on beat | "
                f"{lb:.1f}s–{dur:.1f}s: silent reaction & steady final hold (lips closed, props fixed)."
            )
        else:
            mid_e = round(max(2.0, dur - 1.2), 1)
            timed_beats = (
                f"0.0s–1.0s: steady entry cushion matching previous step | "
                f"1.0s–{mid_e:.1f}s: core continuous silent action at feature-film cadence | "
                f"{mid_e:.1f}s–{dur:.1f}s: quiet hold on final pose & fixed props (zero teleportation)."
            )

        item = dict(
            code=code, name=name, dur=dur, place=place, raw_codes=raw_codes,
            looks=looks, prev_clip_ref=prev_clip_ref, prev_clip_note=prev_clip_note,
            cam=cam, prev_5s=prev_5s, action=action, timed_beats=timed_beats,
            next_5s="", lines=all_lines, line_times=line_times, extra=extra,
            transition_out=None, drop_loc=bool(sp and sp.get("drop_loc")),
            soft_night=bool(sp and sp.get("soft_night")),
            place_lock_replace=(sp.get("place_lock_replace") if sp else None),
            outfit_override=(sp.get("outfit_override") if sp else None),
        )
        compiled.append(item)
        history_by_place.setdefault(place, []).append(item)

    # Pass 2: điền [NEXT 5s] và transition_out nhìn sang step tiếp theo
    for idx, item in enumerate(compiled):
        present_pers = {LOOK[c][0] for c in item["looks"] if c in LOOK}
        ov = COLD_OPEN_SHOT_OVERRIDES.get(item["raw_codes"][0]) if len(item["raw_codes"]) == 1 else None
        nxt = compiled[idx + 1] if idx + 1 < len(compiled) else None
        if nxt is None:
            tr = dict(type="dip_to_black", video_s=0.60, audio_s=0.50, audio_mode="fade", reason=f"Kết Cảnh {sc}, chuyển sang cảnh tiếp theo")
            n5 = f"Hold final posture, eyeline and props completely steady for the final 1.2s (lips closed) to hand off cleanly into a 0.60s dip-to-black closing Scene {sc}."
        elif nxt["place"] == item["place"]:
            tr = dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cùng bối cảnh và mạch thời gian, cắt liên tục kèm cầu âm 0.25s")
            n_act = sanitize_offscreen(nxt["action"], present_pers)
            if len(n_act) > 125:
                n_act = n_act[:122].rstrip(" ,;") + "..."
            n5 = f"Hold final pose, hands, props and eyeline completely steady for the final 1.2s (nothing resets), handing off directly via continuous cut + 0.25s audio bridge into {nxt['code']} ({n_act})."
        else:
            tr = dict(type="dissolve", video_s=0.40, audio_s=0.40, audio_mode="crossfade", reason=f"Chuyển không gian trong cùng cảnh ({item['place']} → {nxt['place']})")
            n_act = sanitize_offscreen(nxt["action"], present_pers)
            if len(n_act) > 125:
                n_act = n_act[:122].rstrip(" ,;") + "..."
            n5 = f"Hold final pose, props and expression calm for the final 1.2s, handing off smoothly via a 0.40s dissolve into {nxt['code']} ({n_act})."
        item["transition_out"] = tr
        item["next_5s"] = ov["next_5s"] if (ov and "next_5s" in ov) else n5

    return compiled


def compile_all_scenes():
    all_steps = {}
    # Tính tập các step cần bấm `Lưu khung hình` (chỉ những step thực sự được step sau tham chiếu!)
    referenced_codes = set()
    for sc, steps in all_steps.items():
        for st in steps:
            if st.get("prev_clip_ref"):
                rc = st["prev_clip_ref"].replace(f"{PREFIX}-", "").replace("REF-", "").replace("-END", "").replace("-BEP", "")
                referenced_codes.add(rc)

    for sc, S in SCENES.items():
        if sc in CUSTOM_SCENE_STEPS:
            all_steps[sc] = CUSTOM_SCENE_STEPS[sc]
        else:
            all_steps[sc] = compile_auto_scene(sc, S)
    # Riêng 3 step Tua trước (tạo đầu tiên trước khi quay Cảnh 08/13):
    # - 13-06 & 08-11 là điểm mở độc lập (prev_clip_ref = None để tạo ngay được)
    # - 13-07 đính trực tiếp clip của 13-06 làm prev_clip_ref!
    c13 = all_steps["13"]
    s1306 = next((st for st in c13 if "13-06" in st["raw_codes"]), None)
    s1307 = next((st for st in c13 if "13-07" in st["raw_codes"]), None)
    c08 = all_steps["08"]
    s0811 = next((st for st in c08 if "08-11" in st["raw_codes"]), None)
    if s1306:
        s1306["prev_clip_ref"] = None
        s1306["prev_clip_note"] = ""
    if s0811:
        s0811["prev_clip_ref"] = None
        s0811["prev_clip_note"] = ""
    if s1306 and s1307:
        s1307["prev_clip_ref"] = f"{PREFIX}-{s1306['code']}"
        s1307["prev_clip_note"] = (
            f"Use attached immediately previous video clip ({PREFIX}-{s1306['code']}) strictly to lock the exact 7:00 AM crowded phở shop lighting, "
            "walls and morning bustle. Pick up right after her sobbing plea — do NOT show the kneeling woman in frame; focus solely on Thao standing frozen."
        )
    return all_steps


def step_refs(st):
    """Danh sách đầy đủ Thành phần cần đính trên Flow (gồm cả prev_clip_ref Video nếu có)."""
    r = raw_refs_for_looks(st["looks"], None if st.get("drop_loc") else st["place"])
    if st.get("prev_clip_ref"):
        r.append(f"{st['prev_clip_ref']} (Video clip trước)")
    return r


def sanitize_flow_safety(text):
    """Chuẩn hóa vài từ dễ bị bộ lọc an toàn Flow hiểu nhầm sang diễn đạt điện ảnh trung tính mà giữ nguyên 100% ý nghĩa."""
    reps = [
        (r"\bgropes\b", "reaches slowly"),
        (r"\bgroping\b", "outstretched"),
        (r"\blunges\b", "steps quickly"),
        (r"\bclenched fists?\b", "tightly closed hands"),
        (r"\bfists?\b", "closed hand"),
        (r"\bagainst (her|his) chest\b", r"close in \1 arms"),
        (r"\bto (her|his) chest\b", r"in \1 arms"),
        (r"\bon (her|his) chest\b", r"over \1 heart"),
        (r"\bchest\b", "arms"),
    ]
    out = text
    for pat, repl in reps:
        out = re.sub(pat, repl, out, flags=re.I)
    return out


def render_step_prompt(st, act, grade=None):
    dur = st["dur"]
    place = st["place"]
    pl, snd = PLACES[place]
    loc = None if st.get("drop_loc") else LOC.get(place)
    place_lock = st.get("place_lock_replace") or PLACE_LOCK_NOTES.get(place, "")
    if st.get("drop_loc") and place == "HOITRUONG":
        place_lock = ""
    if st.get("code") in ("17-S01", "17-S02"):
        place_lock = "Spatial lock: sunlit street doorway + wooden cashier counter on LEFT, quiet post-scandal phở shop with only 1–2 sparse blurred diners at rear tables, curtained kitchen doorway on RIGHT."
    if st.get("code") == "25-S06":
        place_lock = "Axis: wooden bedside table + warm lamp strictly on LEFT of bed with COMPLETELY EMPTY wooden tabletop (no glass, no saucer tonight)."

    if place in NIGHT_PLACES and not st.get("soft_night"):
        night_lock = (
            f" Late-night darkness outside every window and doorway, lit only by dim warm indoor practical lighting as described (no daylight or sunlit street outside). "
            f"Match ONLY the architectural layout of attached '{loc}', keeping the room in realistic night darkness."
            if loc else " Late-night darkness with only dim practical lighting (no daylight)."
        )
        pl_line = f"[PLACE] {pl}{night_lock}" + (f" {place_lock}" if place_lock else "")
    elif st.get("soft_night"):
        pl_line = f"[PLACE] {pl} Warm evening indoor lamp lighting with dark evening sky visible through the windows; match attached '{loc}' room layout." + (f" {place_lock}" if place_lock else "")
    else:
        pl_line = f"[PLACE] {pl}" + (f" Match attached '{loc}' layout; lighting as described." if loc else "") + (f" {place_lock}" if place_lock else "")

    out = [
        f"A single continuous {dur}-second shot, 16:9, one camera angle, no cuts.",
        "",
        f"[LOOK] {CINE_V2} {grade if grade and not place.startswith(('PHONGTRA', 'QUAN_DEM')) else GRADE[act]}",
        "",
        pl_line,
        "",
    ]

    chars = [c for c in st["looks"] if c in LOOK]
    props = [c for c in st["looks"] if c in PROPS]
    xs = list(dict.fromkeys([c for c in st["looks"] if base.is_x(c)] + [c for c, _ in st["lines"] if base.is_x(c)]))
    pers_set = {LOOK[c][0] for c in chars}

    if chars:
        out.append("[CHARACTERS] Match attached Flow character(s) exactly (face, hair, outfit & Northern Hanoi Vietnamese voice):")
        for c in chars:
            per, flow, outfit, _ = LOOK[c]
            p = PEOPLE[per]
            # Ma trận chống lây đặc điểm chéo tự động (QUY_DINH_FLOW_CHONG_LOI_AI.md §1.2)
            guards = []
            if per == "Thao":
                if "BeCom" in pers_set:
                    guards.append("bare face without glasses — only BeCom wears round glasses")
                if "Tra" in pers_set:
                    guards.append("plain bare 35-year-old face with NO beauty mark and low wooden-pin bun")
            elif per == "Tra" and "Thao" in pers_set:
                guards.append("distinct 26-year-old face with dark-brown wavy hair and small dark beauty mark under outer eye corner")
            elif per == "Phong" and ("BeCom" in pers_set or "DauTu" in pers_set):
                guards.append("no eyeglasses")
            guard_txt = f" [{'; '.join(guards)}]" if guards else ""
            oo = (st.get("outfit_override") or {}).get(c)
            if oo:
                out.append(f"- @{per} ({p['vn']}, {p['short']}): exact face, hair & Northern Hanoi voice of attached '{flow}', wearing {oo}.{guard_txt}")
            else:
                out.append(f"- @{per} ({p['vn']}, {p['short']}): exact outfit/face/voice of attached '{flow}'.{guard_txt}")
        for x in xs:
            out.append(f"- Unnamed in frame: {x.split('|')[1]}.")
        out.append("Each named person appears once. Keep foreground edges clear of unlisted faces/silhouettes; background people stay distant and blurred.")
    elif xs:
        out.append("[CHARACTERS] " + " ".join(f"In frame: {x.split('|')[1]}." for x in xs) + " Other people stay distant and blurred.")
    else:
        out.append("[CHARACTERS] No named characters; background people stay distant and blurred.")

    if props:
        out += ["", "[PROPS] Match attached object(s) exactly: " + "; ".join(f"{PROPS[p][1]} ({PROPS[p][0]})" for p in props) + "."]

    if st.get("prev_clip_ref"):
        out += ["", f"[PREV CLIP REFERENCE] {st['prev_clip_note']}"]

    out += [
        "",
        f"[CAMERA] {sanitize_flow_safety(st['cam'].rstrip('.'))}.",
        "",
        f"[PREV STEP] {sanitize_flow_safety(st['prev_5s'])}",
        "",
        f"[ACTION] {sanitize_flow_safety(st['action'].rstrip('.'))}.",
        "",
        f"[TIMED BEATS] {st['timed_beats']}",
        "",
        f"[NEXT STEP] {sanitize_flow_safety(st['next_5s'])}",
        "",
    ]

    if st["line_times"]:
        out.append("[DIALOGUE] Strictly authentic Northern Hanoi Vietnamese (giọng Bắc Hà Nội chuẩn, tuyệt đối không giọng Nam/Trung), exact lip-sync, each phrase spoken strictly ONCE by visible speaker:")
        seen_spk_voice = set()
        for c, txt, a, b in st["line_times"]:
            who_tag, voice, _ = base.speaker(c)
            if who_tag not in seen_spk_voice:
                v_short = voice.replace(f"{HANOI_VOICE}; ", "Hanoi accent; ")
                out.append(f"- {a:.1f}s–{b:.1f}s, {who_tag} ({v_short}): {txt}")
                seen_spk_voice.add(who_tag)
            else:
                out.append(f"- {a:.1f}s–{b:.1f}s, {who_tag} (same Hanoi voice): {txt}")
        out.append(f"Silent (lips closed) before {st['line_times'][0][2]:.1f}s and after {st['line_times'][-1][3]:.1f}s until {dur:.1f}s. Never repeat any phrase. Never read directions aloud.")
    else:
        out.append("[DIALOGUE] None. Every mouth stays closed for the entire shot; no voices.")

    tail = ". No melody, no singing, no recognisable song." if place == "HOITRUONG" else ". No music."
    avoid_line = AVOID_V2 + (" Any daylight, sunlit street, or bright daytime window outside." if (place in NIGHT_PLACES and not st.get("soft_night")) else "")
    out += ["", f"[SOUND] {snd}" + (f"; {st['extra']}" if st["extra"] else "") + tail, "", f"[AVOID] {avoid_line}", ""]
    return "\n".join(out)


def gate_steps(all_steps):
    errs, warns = [], []
    # Kiểm tra đối chiếu 100% câu thoại gốc & mã shot gốc
    orig_lines = []
    orig_codes = []
    # Tính tập các step cần bấm `Lưu khung hình` (chỉ những step thực sự được step sau tham chiếu!)
    referenced_codes = set()
    for sc, steps in all_steps.items():
        for st in steps:
            if st.get("prev_clip_ref"):
                rc = st["prev_clip_ref"].replace(f"{PREFIX}-", "").replace("REF-", "").replace("-END", "").replace("-BEP", "")
                referenced_codes.add(rc)

    for sc, S in SCENES.items():
        for s in S["shots"]:
            orig_codes.append(s[0])
            for c, t in s[7]:
                orig_lines.append((sc, c, t))

    comp_lines = []
    comp_codes = []
    seen_step_codes = set()
    max_chars = (0, "")

    for sc, steps in all_steps.items():
        S = SCENES[sc]
        for st in steps:
            code = st["code"]
            dur = st["dur"]
            if code in seen_step_codes:
                errs.append(f"{code}: trùng mã step")
            seen_step_codes.add(code)
            comp_codes.extend(st["raw_codes"])
            for c, t in st["lines"]:
                comp_lines.append((sc, c, t))

            # Thời lượng bắt buộc 5–15 giây
            if not (MIN_STEP_S <= dur <= MAX_STEP_S):
                errs.append(f"{code}: thời lượng {dur}s ngoài khoảng 5–15 giây")

            # Tham chiếu <= 7 thành phần (tính cả prev_clip_ref)
            r = step_refs(st)
            if len(r) > 7:
                errs.append(f"{code}: {len(r)} thành phần (vượt giới hạn 7 của Omni)")

            # Kiểm tra prev_clip_ref phải đã xuất hiện trước đó
            if st.get("prev_clip_ref"):
                ref_code = st["prev_clip_ref"].replace(f"{PREFIX}-", "").replace("REF-", "").replace("-END", "").replace("-BEP", "")
                if ref_code not in seen_step_codes or ref_code == code:
                    errs.append(f"{code}: prev_clip_ref {st['prev_clip_ref']} không phải clip đã tạo trước đó")

            # Kiểm tra nhân vật & người nói
            named = [c for c in st["looks"] if c in LOOK]
            pers = [LOOK[c][0] for c in named]
            if len(pers) != len(set(pers)):
                errs.append(f"{code}: một nhân vật xuất hiện 2 bộ đồ trong cùng step")
            if len(named) > 3:
                warns.append(f"{code}: {len(named)} nhân vật tham chiếu — dễ lẫn mặt")
            if len({c for c, _ in st["lines"]}) > 2:
                errs.append(f"{code}: hơn 2 người nói trong cùng step")

            for c, txt, a, b in st["line_times"]:
                if not base.is_x(c) and c not in st["looks"]:
                    errs.append(f"{code}: người nói {c} không có trong khung")
                if b > dur - 0.8:
                    errs.append(f"{code}: câu '{txt}' kết thúc {b}s quá sát cuối clip {dur}s (dễ cụt đuôi thoại)")
                _, v_desc, _ = base.speaker(c)
                if "Northern Hanoi Vietnamese" not in v_desc:
                    errs.append(f"{code}: thiếu khóa giọng Bắc Hà Nội cho {c}")

            # Không để lọt tên nhân vật vắng mặt
            check_txt = " ".join([st["cam"], st["action"], st["prev_5s"], st["next_5s"], st.get("prev_clip_note", "")])
            for per in PEOPLE:
                if re.search(r"\b%s\b" % per, check_txt) and per not in pers:
                    errs.append(f"{code}: prompt/continuity nhắc tên {per} vắng mặt — Omni có thể vẽ nhầm người")

            # Kiểm tra độ dài prompt
            p_txt = render_step_prompt(st, S["act"], S.get("grade"))
            if len(p_txt) > max_chars[0]:
                max_chars = (len(p_txt), code)
            if len(p_txt) > 4800:
                warns.append(f"{code}: prompt dài {len(p_txt)} ký tự (> 4800) — nên gọn hơn để Flow không cắt đuôi")

            # Kiểm tra transition_out
            tr = st.get("transition_out")
            if not tr or tr.get("type") not in ("cut", "dissolve", "dip_to_black"):
                errs.append(f"{code}: thiếu hoặc sai transition_out")

    if orig_codes != comp_codes:
        errs.append(f"Lệch danh sách shot gốc: gốc {len(orig_codes)} vs biên dịch {len(comp_codes)}")
    if orig_lines != comp_lines:
        errs.append(f"Lệch lời thoại gốc: gốc {len(orig_lines)} câu vs biên dịch {len(comp_lines)} câu")

    return errs, warns, max_chars


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    only = sys.argv[1:] or list(SCENES)
    all_steps = compile_all_scenes()
    errs, warns, max_chars = gate_steps(all_steps)

    flat = []
    md = [
        f"# {TEN} — Danh sách Step 5–15 giây (V2 · Giọng Bắc Hà Nội + Tham chiếu clip trước)",
        "",
        "*Sinh bởi `_tools/build_phim_v2.py` từ nguồn duy nhất `_tools/build_phim.py`.*",
        "- **Flow:** `Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash`, `16:9`, `720p`, `x1`, **mỗi step 5–15 giây**.",
        "- **Tham chiếu clip trước:** đính trực tiếp clip Video trước đó (`BL2-XX-SYY`) bằng `+` / `Thêm vào câu lệnh` chung với Nhân vật (đã khóa giọng Bắc Hà Nội) + Đạo cụ + Bối cảnh (tổng ≤ 7 thành phần).",
        "- **Dựng local (`_tools/ghep_phim.py`):** chỉ ghép clip Flow, chuẩn hóa âm lượng và chạy chuyển cảnh theo cột *Chuyển ra* — không dựng cảnh giả lập.",
        "",
    ]
    cl = [
        f"# {TEN} · Tiến độ tạo clip V2 (Step 5–15s + Tham chiếu clip trước)",
        "",
        "Đặt tên trên Flow: `BL2-<step> · <tên>`. Tải 720p MP4 lưu về `film/v2/clips/BL2-<step>.mp4`.",
        "",
        "**3 step Tua trước (tạo đầu tiên):** `13-S05` (13-06 · 6s), `13-S06` (13-07 · 5s · đính `BL2-13-S05`), `08-S07` (08-11 · 6s).",
        "",
    ]

    tot_steps = tot_s = tot_cr = prev_ref_cnt = 0
    part_stats = {}
    cur_act = None

    # Tính tập các step cần bấm `Lưu khung hình` (chỉ những step thực sự được step sau tham chiếu!)
    referenced_codes = set()
    for sc, steps in all_steps.items():
        for st in steps:
            if st.get("prev_clip_ref"):
                rc = st["prev_clip_ref"].replace(f"{PREFIX}-", "").replace("REF-", "").replace("-END", "").replace("-BEP", "")
                referenced_codes.add(rc)

    for sc, S in SCENES.items():
        steps = all_steps[sc]
        act = S["act"]
        if act != cur_act:
            cur_act = act
            cl += [f"## {ACTS[act]}", ""]

        md += [
            f"## Cảnh {sc} · {S['ten']}",
            f"*{S['khi']} · {S['noi']}*",
            "",
            "| Step | Gồm shot gốc | Giây | Tín dụng | Clip trước đính kèm | Chuyển ra | Thành phần (tổng ≤ 7) | Thoại |",
            "|---|---|---:|---:|---|---|---|---|",
        ]
        cl += [
            f"### Cảnh {sc} · {S['ten']}",
            "",
            "| Step | Tên | Giây | Clip trước | Thành phần | Prompt | Trạng thái |",
            "|---|---|---:|---|---|---|---|",
        ]

        for st in steps:
            code = st["code"]
            dur = st["dur"]
            cr = credit_cost(dur)
            tot_steps += 1
            tot_s += dur
            tot_cr += cr
            if st["prev_clip_ref"]:
                prev_ref_cnt += 1
            ps = part_stats.setdefault(act, [0, 0, 0])
            ps[0] += 1; ps[1] += dur; ps[2] += cr

            p_txt = render_step_prompt(st, act, S.get("grade"))
            if sc in only:
                write(f"{FILM_V2}/c{sc}/{code}.txt", p_txt)

            refs_all = step_refs(st)
            tr = st["transition_out"]
            tr_lbl = f"{tr['type']} ({tr['video_s']}s / {tr['audio_mode']} {tr['audio_s']}s)"
            dl = " / ".join(f"{base.who(c)}: {t}" for c, t in st["lines"])
            raw_lbl = ", ".join(st["raw_codes"])
            p_ref_lbl = st["prev_clip_ref"] or "— (mở cảnh/nhảy giờ)"

            md.append(f"| `{code}` · {st['name']} | {raw_lbl} | {dur}s | {cr} | {p_ref_lbl} | {tr_lbl} | {', '.join(refs_all)} | {dl} |")
            cl.append(f"| `{code}` | {st['name']} | {dur}s | {p_ref_lbl} | {', '.join(refs_all)} | `c{sc}/{code}.txt` | Chưa tạo |")

            flat.append(dict(
                step=code, scene=sc, part=act, name=st["name"], raw_codes=st["raw_codes"],
                duration_s=dur, credits_x1=cr, place=st["place"],
                prev_clip_ref=st["prev_clip_ref"],
                needs_save_frame=(code in referenced_codes),
                refs=raw_refs_for_looks(st["looks"], None if st.get("drop_loc") else st["place"]),
                all_ingredients=refs_all,
                lines=[dict(speaker=(c if not base.is_x(c) else base.x_name(c)), text=t, start=a, end=b) for c, t, a, b in st["line_times"]],
                prev_5s=st["prev_5s"], timed_beats=st["timed_beats"], next_5s=st["next_5s"],
                transition_out=tr,
                prompt_file=f"{FILM_V2}/c{sc}/{code}.txt",
                prompt_chars=len(p_txt),
                model="omni_flash 1.2", aspect="16:9", resolution="720p",
            ))

        md.append("")
        cl.append("")

    md.append(f"**Tổng kết V2:** **{tot_steps} step** (gom từ 418 shot gốc · {prev_ref_cnt}/{tot_steps} step đính trực tiếp clip Video trước) · **{tot_s} giây** ({tot_s/60:.1f} phút) · **~{tot_cr:,} tín dụng Flow (x1)**.")
    write(f"{FILM_V2}/STEPS.md", "\n".join(md) + "\n")
    write(f"{FILM_V2}/steps.json", json.dumps(flat, ensure_ascii=False, indent=1))
    if os.environ.get("CON_LAI") == "1" or not os.path.exists(os.path.join(ROOT, FILM_V2, "CON_LAI.md")):
        write(f"{FILM_V2}/CON_LAI.md", "\n".join(cl) + "\n")

    kt = [
        "# Cổng kiểm tra tự động V2 (Step 5–15 giây + Tham chiếu clip trước + Giọng Bắc Hà Nội)",
        "",
        f"- Tổng số step: **{tot_steps}** (100% trong dải `5–15 giây`, gom trọn vẹn 418 shot gốc & 100% lời thoại nguyên văn)",
        f"- Số step đính trực tiếp clip Video trước (`prev_clip_ref`): **{prev_ref_cnt}/{tot_steps}** ({prev_ref_cnt*100/tot_steps:.1f}%)",
        f"- Tổng thời lượng & tín dụng Flow (`x1`, `720p`): **{tot_s} giây** (~**{tot_cr:,} tín dụng**)",
        f"- Độ dài prompt lớn nhất: **{max_chars[0]} ký tự** (`{max_chars[1]}`)",
        f"- Lỗi: **{len(errs)}** · Cảnh báo: **{len(warns)}**",
        "",
    ]
    kt += [f"- ❌ {e}" for e in errs] + [f"- ⚠️ {w}" for w in warns]
    write(f"{FILM_V2}/KIEM_TRA.md", "\n".join(kt) + "\n")

    # Báo cáo Review Prompt V2 chi tiết
    c01_steps = all_steps["01"]
    s1306 = next(st for st in all_steps["13"] if "13-06" in st["raw_codes"])
    s1307 = next(st for st in all_steps["13"] if "13-07" in st["raw_codes"])
    s0811 = next(st for st in all_steps["08"] if "08-11" in st["raw_codes"])

    rv = [
        f"# {TEN} — Rà soát & Chuẩn hóa Prompt V2 (Step 5–15s · Tham chiếu clip trước · Giọng Bắc Hà Nội)",
        "",
        "## 1. Tóm tắt chuẩn V2 sau khi nâng cấp",
        "",
        f"- **Quy mô:** 30 cảnh, **{tot_steps} step** (giảm cắt vụn từ 418 shot 4s → **{tot_steps} step liền mạch 5–15 giây**, giữ nguyên 100% lời thoại & toàn bộ tình tiết kịch bản).",
        f"- **Tham chiếu clip trước (`prev_clip_ref`):** **{prev_ref_cnt}/{tot_steps} step** đính trực tiếp clip Video trước vào mục `Thành phần (Ingredients)` của Google Flow (`+` / `Thêm vào câu lệnh`) chung với Nhân vật + Đạo cụ + Bối cảnh (tổng luôn ≤ 7 thành phần).",
        "- **Giọng Bắc Hà Nội 100%:** khóa đồng thời ở 2 lớp — (1) `Tuỳ chỉnh đặc điểm giọng nói` trong hồ sơ từng Nhân vật trên Google Flow và (2) tiêu đề + từng dòng `[DIALOGUE]` trong prompt.",
        "- **Flow-only cảnh quay:** 100% khung hình sinh qua Google Flow; máy local (`_tools/ghep_phim.py`) chỉ ghép clip, chuẩn hóa `-14 LUFS` và chạy chuyển cảnh (`cut + l_cut`, `dissolve`, `dip_to_black`) theo `steps.json`.",
        f"- **Cổng kiểm tra tự động:** **{len(errs)} lỗi, {len(warns)} cảnh báo** · Prompt dài nhất `{max_chars[1]}` ({max_chars[0]} ký tự).",
        f"- **Quỹ tín dụng Flow (`x1`, `720p`):** toàn bộ 30 cảnh hết **~{tot_cr:,} tín dụng** (3 tín dụng/s cho 5–10s, +6 tín dụng/s cho 11–15s), nằm gọn trong quỹ ~11.500 tín dụng.",
        "",
        "## 2. Phân bổ theo 5 phần phim",
        "",
        "| Phần | Số step (5–15s) | Tổng giây | Tín dụng Flow (x1) |",
        "|---|---:|---:|---:|",
    ]
    for a, (k, g, cr) in part_stats.items():
        rv.append(f"| {ACTS[a]} | {k} | {g}s ({g/60:.1f} phút) | {cr:,} |")

    rv += [
        "",
        "## 3. Lộ trình 11 step Mở đầu (Tua trước 3 step + Cảnh 01 · 8 step)",
        "",
        "| Thứ tự | Step | Tên | Giây | Tín dụng | Tham chiếu clip trước | Chuyển ra (FFmpeg) |",
        "|---:|---|---|---:|---:|---|---|",
    ]
    pilot = [s1306, s1307, s0811] + c01_steps
    p_s = p_cr = 0
    for i, st in enumerate(pilot, 1):
        cr = credit_cost(st["dur"])
        p_s += st["dur"]; p_cr += cr
        tr = st["transition_out"]
        tr_s = f"{tr['type']} {tr['video_s']}s / {tr['audio_mode']} {tr['audio_s']}s"
        if st["code"] == s0811["code"]:
            tr_s = "dip_to_black 0.80s (Tua trước → 6 tháng trước)"
        rv.append(f"| {i} | `{st['code']}` | {st['name']} | {st['dur']}s | {cr} | {st['prev_clip_ref'] or '—'} | {tr_s} |")
    rv += [
        "",
        f"**Tổng đợt Mở đầu + Cảnh 01:** **11 step · {p_s} giây · {p_cr} tín dụng Flow (x1)**.",
        "",
    ]
    write("REVIEW_PROMPT_V2.md", "\n".join(rv) + "\n")

    print(f"V2 DONE: {tot_steps} steps (5–15s) · {tot_s}s ({tot_s/60:.1f}m) · ~{tot_cr} credits (x1) · prev_clip_ref={prev_ref_cnt}/{tot_steps} · max_chars={max_chars} · {len(errs)} lỗi, {len(warns)} cảnh báo")
    print(f"Cold Open codes: 13-06->{s1306['code']} ({s1306['dur']}s), 13-07->{s1307['code']} ({s1307['dur']}s, ref={s1307['prev_clip_ref']}), 08-11->{s0811['code']} ({s0811['dur']}s)")
    print(f"Pilot 11 steps total: {p_s}s (~{p_cr} credits)")
    for e in errs:
        print("LỖI:", e)
    for w in warns[:20]:
        print("CB:", w)
    if len(warns) > 20:
        print(f"... và {len(warns) - 20} cảnh báo khác (xem film/v2/KIEM_TRA.md)")


if __name__ == "__main__":
    main()
