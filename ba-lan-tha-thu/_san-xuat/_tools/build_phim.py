#!/usr/bin/env python3
"""Ba Lần Tha Thứ — sinh toàn bộ hồ sơ quay từ một nguồn duy nhất.

Chạy:  python3 ba-lan-tha-thu/_san-xuat/_tools/build_phim.py [01 02 ...]
Sinh:  NHAN_VAT_FLOW.md · kich-ban/README.md · kich-ban/canh-NN.md
       film/v1/cNN/NN-SS.txt (prompt dán thẳng vào Flow) · film/v1/SHOTS.md · film/v1/shots.json
       film/v1/KIEM_TRA.md (kết quả cổng kiểm tra tự động)

Chuẩn: Gemini Omni 1.2 Flash · Ingredients (Thành phần) · 16:9 · 720p · x1 · mỗi shot 5/6/8/10/12 giây (tối thiểu 5 giây).
Giọng: 100% giọng Bắc Hà Nội chuẩn (khóa cả trong Flow Character Voice lẫn trong [DIALOGUE]).
Continuity: mỗi shot quy định chi tiết bước trước 5 giây ([PREV 5s]), nhịp nội shot ([TIMED BEATS]), bước sau 5 giây ([NEXT 5s]) và luật chuyển cảnh (transition_out).
Khuôn máy lấy từ bat-com-cho-me/_san-xuat/_tools/build_phim.py. Sửa kịch bản ở đây rồi chạy lại; không sửa tay các file sinh ra.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = "film/v1"
PREFIX = "BL2"                      # bản V2 (giọng Bắc Hà Nội + continuity 5s trước/sau): BL2-<shot> · <tên>
OMNI_DURS = (5, 6, 7, 8, 9, 10, 12)  # Omni 1.2 Flash hỗ trợ mọi số nguyên 3–15s; tối thiểu 5s, không dư đuôi chết > 2s
RATE = 3.5                          # âm tiết/giây khi nói (tự nhiên, tròn chữ giọng Bắc Hà Nội, không nuốt âm)
LEAD, GAP, TAIL = 0.8, 0.5, 1.2     # 0.8s đệm vào (cho dissolve/L-cut), 0.5s nghỉ giữa câu, 1.2s đệm ra (không cụt đuôi thoại)

# ───────────────────────── NHÂN VẬT: khóa mặt + giọng Bắc Hà Nội ─────────────────────────
HANOI_VOICE = "strict Northern Hanoi Vietnamese accent (giọng Bắc Hà Nội chuẩn)"

PEOPLE = {
 "Thao": dict(short="a 35-year-old Vietnamese woman with a low bun held by a wooden hairpin", vn="Thảo", role="the wife, the cook of the family phở shop",
   face="a gentle, quietly pretty 35-year-old Vietnamese woman from Hanoi, slim, soft oval face without makeup, calm tired dark eyes, "
        "straight black hair in a low bun held by a plain wooden hairpin, a small old pale burn scar on the inside of her left wrist, capable working hands",
   voice=f"{HANOI_VOICE}; woman of 35 from Hanoi, soft warm alto, slow and quiet, never raises her voice"),
 "Phong": dict(short="a handsome 38-year-old Vietnamese man with a steel wristwatch", vn="Phong", role="the husband, the front-of-house owner of the phở shop",
   face="a handsome, well-groomed 38-year-old Vietnamese man from Hanoi, tall, clean-shaven, neatly side-parted black hair, an easy charming smile "
        "with a dimple in the left cheek, a steel-bracelet wristwatch on his left wrist",
   voice=f"{HANOI_VOICE}; man of 38 from Hanoi, smooth bright baritone, quick and charming, pleading when cornered"),
 "Tra": dict(short="a beautiful 26-year-old Vietnamese woman with a small beauty mark under the outer corner of her eye (matching the attached reference)", vn="Thanh Trà", role="the food-review vlogger, the other woman",
   face="a strikingly beautiful 26-year-old Vietnamese woman from Hanoi, slender, porcelain skin, large doe eyes, a small dark beauty mark under the "
        "outer corner of her eye (matching the attached character reference), long glossy dark-brown hair in soft waves, soft pink lips",
   voice=f"{HANOI_VOICE}; woman of 26 from Hanoi, high sweet breathy voice, slow and syrupy when performing, flat and cold when alone"),
 "BeCom": dict(short="a 10-year-old Vietnamese girl with two braids and round glasses", vn="Cốm", role="their 10-year-old daughter",
   face="a bright, observant 10-year-old Vietnamese girl from Hanoi, small and slim, round face, round thin-rimmed glasses, long black hair in two neat braids",
   voice=f"{HANOI_VOICE}; girl of 10 from Hanoi, clear small voice, matter-of-fact, asks direct questions"),
 "BaLanh": dict(short="a 62-year-old Vietnamese woman with grey hair in a low bun and a jade bangle", vn="Bà Lành", role="the wife's mother",
   face="a gentle, worn 62-year-old Vietnamese woman from Hanoi, small and slightly stooped, soft lined face, grey-streaked hair in a neat low bun, "
        "patient downcast eyes, a thin jade-green bangle on her right wrist",
   voice=f"{HANOI_VOICE}; woman of 62 from old Hanoi, soft slightly hoarse voice, slow and resigned"),
 "CoXuyen": dict(short="a sturdy 55-year-old Vietnamese woman with a checked towel over her shoulder", vn="Cô Xuyến", role="the long-time kitchen helper of the phở shop",
   face="a sturdy, plain-spoken 55-year-old Vietnamese woman from Hanoi, round weathered face, short permed black hair, quick sharp eyes, "
        "a checked cotton towel always over her left shoulder",
   voice=f"{HANOI_VOICE}; woman of 55 from Hanoi, loud dry crisp voice, fast and blunt, with sharp Hanoi comic timing"),
 # Hai vai phụ có thoại ở nhiều shot: phải có ảnh tham chiếu, nếu không mỗi shot một mặt (ưu tiên số 1 của skill review)
 "BacKhach": dict(short="a grey-haired 60-year-old Vietnamese man in a dark flat cap", vn="Bác khách quen", role="an old regular customer of the phở shop",
   face="a lean, dignified 60-year-old Vietnamese man from Hanoi, grey hair under a dark flat cap, deep smile lines, thoughtful narrow eyes, a thin grey moustache",
   voice=f"{HANOI_VOICE}; man of 60 from old Hanoi, slow gravelly voice, few words"),
 "DauTu": dict(short="a stout 50-year-old Vietnamese man in rimless glasses", vn="Nhà đầu tư", role="a franchise investor brought in by Tra",
   face="a stout, smooth 50-year-old Vietnamese businessman from Hanoi, round face, thinning hair combed over, rimless glasses, a practised salesman's smile",
   voice=f"{HANOI_VOICE}; man of 50 from Hanoi, brisk confident voice"),
}

# Hồ sơ giọng tùy chỉnh lưu trên Google Flow (mỗi người một giọng Bắc Hà Nội riêng gắn cho tất cả bộ đồ)
VOICE_FLOW_PROFILES = {
 "Thao": dict(name="Thảo (giọng Bắc Hà Nội)", base="Sulafat",
   desc="Native Northern Vietnamese woman from Hanoi, 35 years old. Strictly authentic standard Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, phát âm tròn chữ, rõ dấu hỏi/ngã kiểu Hà Nội, tuyệt đối không giọng Nam hay giọng Trung). Soft warm alto, slow, quiet, restrained, never raises her voice.",
   note="Thảo (35t, vợ, người nấu phở gốc Hà Nội). Nói giọng Bắc Hà Nội chuẩn, trầm ấm, chậm rãi, nhẫn nhịn."),
 "Phong": dict(name="Phong (giọng Bắc Hà Nội)", base="Algieba",
   desc="Native Northern Vietnamese man from Hanoi, 38 years old. Strictly authentic standard Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, nhanh nhạy, tròn chữ kiểu đàn ông Hà Nội, tuyệt đối không giọng Nam hay giọng Trung). Smooth bright baritone, charming, pleading when cornered.",
   note="Phong (38t, chồng, đứng quầy quán phở Hà Nội). Nói giọng Bắc Hà Nội chuẩn, dẻo miệng, sáng giọng."),
 "Tra": dict(name="Trà (giọng Bắc Hà Nội)", base="Aoede",
   desc="Native Northern Vietnamese woman from Hanoi, 26 years old. Strictly authentic standard Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, phát âm chuẩn Hà Nội kiểu gái phố trẻ, tuyệt đối không giọng Nam hay giọng Trung). High sweet breathy voice when performing; flat, crisp and cold when alone.",
   note="Thanh Trà (26t, food vlogger Hà Nội). Một giọng Bắc Hà Nội duy nhất: thảo mai ngọt ngào trước mặt người khác, lạnh nhạt sắc khi ở một mình."),
 "BeCom": dict(name="Cốm (giọng Bắc Hà Nội)", base="Leda",
   desc="Native Northern Vietnamese girl from Hanoi, 10 years old. Strictly authentic standard Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, giọng bé gái Hà Nội trong trẻo, tròn vành rõ chữ, tuyệt đối không giọng Nam hay giọng Trung). Clear small voice, observant and direct.",
   note="Cốm (10t, con gái ở Hà Nội). Nói giọng Bắc Hà Nội chuẩn, trong trẻo, hỏi thẳng và tinh ý."),
 "BaLanh": dict(name="Bà Lành (giọng Bắc Hà Nội)", base="Gacrux",
   desc="Native Northern Vietnamese elderly woman from old Hanoi, 62 years old. Strictly authentic traditional Hanoi Northern accent (giọng Bắc Hà Nội cổ chuẩn, nhẹ trầm, tuyệt đối không giọng Nam hay giọng Trung). Soft slightly hoarse voice, slow and resigned.",
   note="Bà Lành (62t, mẹ Thảo, người Hà Nội gốc). Nói giọng Bắc Hà Nội cổ chuẩn, trầm nhẹ, cam chịu."),
 "CoXuyen": dict(name="Cô Xuyến (giọng Bắc Hà Nội)", base="Kore",
   desc="Native Northern Vietnamese woman from Hanoi, 55 years old. Strictly authentic standard Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, đanh gọn sắc nét kiểu phụ nữ Hà Nội trung niên, tuyệt đối không giọng Nam hay giọng Trung). Loud dry crisp voice, fast and blunt with sharp comic timing.",
   note="Cô Xuyến (55t, phụ bếp lâu năm ở Hà Nội). Nói giọng Bắc Hà Nội chuẩn, đanh gọn, thẳng tính."),
 "BacKhach": dict(name="Bác khách quen (giọng Bắc Hà Nội)", base="Algenib",
   desc="Native Northern Vietnamese man from old Hanoi, 60 years old. Strictly authentic traditional Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, trầm ấm chậm rãi kiểu cụ ông Hà Nội, tuyệt đối không giọng Nam hay giọng Trung). Slow gravelly voice, few words.",
   note="Bác khách quen (60t, khách ăn phở lâu năm ở Hà Nội). Nói giọng Bắc Hà Nội chuẩn, trầm khàn, ít lời."),
 "DauTu": dict(name="Nhà đầu tư (giọng Bắc Hà Nội)", base="Orus",
   desc="Native Northern Vietnamese businessman from Hanoi, 50 years old. Strictly authentic standard Hanoi Northern accent (giọng Bắc Hà Nội chuẩn, sắc gọn dứt khoát, tuyệt đối không giọng Nam hay giọng Trung). Brisk confident voice.",
   note="Nhà đầu tư (50t, doanh nhân Hà Nội). Nói giọng Bắc Hà Nội chuẩn, nhanh gọn, tự tin."),
}

# ─────────────── BỘ ĐỒ: mỗi bộ = một nhân vật riêng trên Flow ───────────────
# mã: (người, tên trên Flow, bộ đồ, ghi chú)   ★ = bộ gốc tạo bằng prompt đầy đủ. Cột "cảnh dùng" script tự tính.
LOOK = {
 "TH1": ("Thao", "Thảo · Tạp dề bếp", "a plain grey short-sleeved T-shirt under a worn brown canvas bib apron, black trousers, rubber kitchen clogs, "
         "her hair in a low bun held by a plain wooden hairpin", "★ Đứng bếp quán"),
 "TH2": ("Thao", "Thảo · Đồ ở nhà", "a loose cream cotton blouse with three-quarter sleeves, dark-blue trousers, plain flat sandals, the same low bun "
         "with the wooden hairpin, no apron", "Ở nhà, sang nhà mẹ, bệnh viện"),
 "TH3": ("Thao", "Thảo · Sơ mi trắng", "a crisp plain white long-sleeved shirt tucked into black trousers, flat black shoes, the same low bun with the "
         "wooden hairpin, no apron and no jewellery", "Ngày đưa đơn và ở tòa"),
 "TH4": ("Thao", "Thảo · Áo bông gánh phở", "a padded dusty-rose winter jacket under a new dark-blue bib apron, a grey wool scarf, black trousers, "
         "the same low bun with the wooden hairpin", "Mùa rét: ngõ nhà mẹ, gánh phở"),
 "PH1": ("Phong", "Phong · Sơ mi trắng", "a white cotton shirt with the sleeves rolled to the elbows, charcoal trousers, brown leather shoes, "
         "a steel-bracelet wristwatch on his left wrist", "★ Đứng quầy (phần 1)"),
 "PH6": ("Phong", "Phong · Áo len", "a navy crew-neck wool sweater over a white collared shirt, charcoal trousers, brown leather shoes, clean-shaven, "
         "the same steel-bracelet wristwatch", "Hai tuần yên, tháng Chạp (cảnh 24)"),
 "PH2": ("Phong", "Phong · Áo vest anh chủ", "a fitted navy blazer over a white shirt with an open collar, slim grey trousers, polished black shoes, "
         "hair styled back with gel, the same steel-bracelet wristwatch", "Từ khi Trà chọn đồ cho"),
 "PH3": ("Phong", "Phong · Đồ ngủ", "a grey cotton T-shirt and dark-blue pyjama trousers, hair untidy, barefoot", "Phòng ngủ"),
 "PH4": ("Phong", "Phong · Áo bệnh nhân", "a pale-blue hospital patient pyjama set, unshaven, pale and drawn, an IV line taped to the back of his left hand, "
         "no wristwatch", "Nằm viện"),
 "PH5": ("Phong", "Phong · Áo khoác nhàu", "a creased dark-grey zip jacket over a wrinkled white shirt, charcoal trousers, two days of stubble, thinner in the face, "
         "the same steel-bracelet wristwatch", "Sau khi ra viện, cuối phim"),
 "TR1": ("Tra", "Trà · Váy trắng", "a simple white knee-length dress with short puff sleeves, a thin gold necklace, small pearl stud earrings, "
         "white low-heeled sandals, a small cream shoulder bag, light natural-looking makeup", "★ Phần 1–3"),
 "TR2": ("Tra", "Trà · Đồ ngủ lụa", "a pale-pink silk pyjama set with long sleeves, hair loose, bare face without makeup, the small pearl stud earrings",
         "Ở phòng riêng"),
 "TR3": ("Tra", "Trà · Tạp dề của Thảo", "a pastel-pink blouse and white trousers under a worn brown canvas bib apron that is slightly too big for her, "
         "pearl stud earrings, perfect makeup, hair in a high ponytail", "Livestream ở quán (cảnh 20)"),
 "TR4": ("Tra", "Trà · Váy đỏ", "a fitted bright-red knee-length dress, red lipstick, hair in glossy waves, pearl stud earrings, red high-heeled shoes",
         "Ngày khai trương (cảnh 27–28)"),
 "TR5": ("Tra", "Trà · Mặt mộc", "an oversized dark-grey hooded jacket over a plain T-shirt and jeans, hair tied back carelessly, no makeup, puffy eyes, "
         "no earrings", "Sau khi rơi mặt nạ (cảnh 29)"),
 "CO1": ("BeCom", "Cốm · Đồng phục", "a white short-sleeved school shirt with a red neck scarf, a navy-blue pleated skirt, white socks and black shoes, "
         "a purple backpack, round glasses, two braids", "★ Đi học"),
 "CO2": ("BeCom", "Cốm · Đồ ở nhà", "a yellow T-shirt with a small daisy print and grey leggings, plastic sandals, round glasses, two braids", "Ở nhà"),
 "CO3": ("BeCom", "Cốm · Váy múa", "a pink satin dance dress with a full skirt, a pink ribbon tied at the end of each braid, round glasses", "Buổi múa (cảnh 11)"),
 "CO4": ("BeCom", "Cốm · Áo ấm", "a red puffer jacket over her school uniform, a knitted cream beanie, round glasses, two braids", "Mùa rét (cảnh 30)"),
 "BL1": ("BaLanh", "Bà Lành · Áo cánh mận", "a dark plum traditional blouse with cloth buttons, loose black trousers, cloth slippers, "
         "a thin jade-green bangle on her right wrist", "★ Ở nhà"),
 "BL2": ("BaLanh", "Bà Lành · Áo bệnh nhân", "a pale-blue hospital patient gown, an IV line taped to her left forearm, hair loosened from its bun, "
         "the jade-green bangle on her right wrist", "Nằm viện (cảnh 15)"),
 "BL3": ("BaLanh", "Bà Lành · Áo bông", "a quilted dark-green winter jacket over the plum blouse, a brown wool headscarf, a dark apron, the jade-green bangle",
         "Gánh phở mùa rét (cảnh 30)"),
 "CX1": ("CoXuyen", "Cô Xuyến · Áo hoa tạp dề", "a short-sleeved floral polyester blouse under a navy bib apron, black trousers, rubber boots, "
         "a checked cotton towel over her left shoulder", "★ Phụ bếp"),
 "CX2": ("CoXuyen", "Cô Xuyến · Áo bông", "a maroon padded vest over a long-sleeved floral blouse, a navy bib apron, the same checked cotton towel over "
         "her left shoulder", "Mùa rét (từ cảnh 24)"),
 "BK1": ("BacKhach", "Bác khách quen · Áo nâu", "a faded brown cotton work jacket over a white collared shirt, grey trousers, a dark flat cap, plastic sandals",
         "★ Khách quen của quán"),
 "DT1": ("DauTu", "Nhà đầu tư · Vest xám", "a shiny grey business suit, a white shirt without a tie, rimless glasses, a leather folder under his arm",
         "★ Chỉ ở cảnh 17"),
}

# ─────────── ĐẠO CỤ: ảnh tham chiếu riêng để không đổi hình giữa các shot ───────────
PROPS = {
 "P_COC": ("Đạo cụ · Cốc nước ấm", "a plain clear straight-sided drinking glass three-quarters full of water, standing on a small plain white saucer"),
 "P_NOI": ("Đạo cụ · Nồi nước dùng", "a tall dented aluminium stockpot of clear simmering beef broth with marrow bones, charred ginger and onion, steam rising"),
 "P_MUOI": ("Đạo cụ · Muôi cán gỗ", "an old long soup ladle with a dented aluminium bowl and a dark worn wooden handle ending in a loop of red string"),
 "P_TAPDE": ("Đạo cụ · Tạp dề nâu", "a worn brown canvas bib apron with one front pocket and long cotton ties, without any print or lettering"),
 "P_CHANMAY": ("Đạo cụ · Chân máy đèn tròn", "a slim black phone tripod with a glowing white ring light and a smartphone held in the clamp at its centre, the phone seen from behind or edge-on so its screen is never visible"),
 "P_CHANMAY_TRONG": ("Đạo cụ · Chân máy trống", "the same slim black phone tripod with its ring light switched off and dark and its phone clamp empty"),
 "P_HOA": ("Đạo cụ · Bó hồng đỏ", "a large bouquet of red roses wrapped in plain brown kraft paper with a cream ribbon and no card"),
 "P_CAPLONG": ("Đạo cụ · Cặp lồng inox", "a three-tier stainless-steel stacked lunch carrier with a folding handle"),
 "P_LYTRA": ("Đạo cụ · Ly trà của Trà", "two delicate double-walled glass teacups of pale golden jasmine tea on a small bamboo tray"),
 "P_PHONGBI": ("Đạo cụ · Phong bì trắng", "a plain white paper envelope with nothing written on it"),
 "P_BUPBE": ("Đạo cụ · Hai búp bê", "two small soft cloth dolls: a boy doll in a white shirt and grey trousers, and a girl doll in a brown dress with black yarn hair in a bun"),
}

# ───────────────────────────── BỐI CẢNH + ÂM THANH ─────────────────────────────
# Quán khóa một trục: quầy bên TRÁI gần cửa, cửa bếp bên PHẢI phía trong (để vòng review không bắt lỗi trục 180°).
QUAN = ("A small family-run phở shop on the ground floor of a narrow Hanoi tube house, open at the front onto a tree-lined street: a wooden cashier "
        "counter on the left near the entrance, six worn wooden tables with steel stools in the middle, and at the back on the right a doorway with a "
        "short faded cloth curtain leading to the kitchen; cream tiled walls, a slow wall fan, baskets of herbs and limes on the tables; no readable "
        "signboard, menu or price board anywhere")
PLACES = {
 "QUAN_SANG": (QUAN + "; early-morning rush, low golden sunlight slanting in from the street, steam drifting from the kitchen doorway.",
               "chopsticks and spoons on bowls, cheerful chatter, the street waking up outside"),
 "QUAN_TRUA": (QUAN + "; late morning, half the tables taken, flat bright daylight.", "a few spoons on bowls, the wall fan, scooters passing outside"),
 "QUAN_VANG": (QUAN + "; mid-morning and almost empty, stools stacked on most of the tables, flat grey daylight.",
               "the wall fan turning, one spoon on a bowl, a scooter passing"),
 "QUAN_DEM": (QUAN + "; closed for the night, the metal shutter half down, only two warm bulbs on over the counter and stove corner, the rest in shadow.",
              "a fridge humming, a gecko clicking, the street quiet outside"),
 "QUAN_MOI": (QUAN + "; dressed for a launch party: a red ribbon across the doorway, gold and white balloons, flower stands with blank ribbons, "
              "hard white LED light and a glowing ring light; cold winter daylight outside.", "murmuring guests, a balloon squeaking, phone camera clicks"),
 "BEPQUAN": ("The cramped kitchen at the back of the phở shop: a tall aluminium stockpot on a low gas burner, a stainless-steel prep table with stacked "
             "white bowls, bunches of spring onion and herbs, a thick wooden chopping block, a small window with an extractor fan, a back door to an "
             "alley, and the curtained doorway to the dining room; daylight from the window mixed with one warm bulb, steam in the air.",
             "broth simmering, a knife on a chopping block, the extractor fan"),
 "BEPQUAN_3H": ("The same cramped shop kitchen at three in the morning: dark except for one bare warm bulb and the blue gas flame under the stockpot, "
                "the window black, steam catching the light.", "broth at a low simmer, the gas flame hissing, deep night silence outside"),
 "PHO_DEM": ("The pavement outside the phở shop late at night: closed metal shutters along the street, the shop's own shutter half raised with warm "
             "light spilling through a glass door panel, old trees, one streetlamp, a parked scooter without badges.",
             "crickets in the trees, a distant scooter, a moth tapping the lamp"),
 "NGU_DEM": ("A modest bedroom upstairs in the Hanoi tube house at night: a double bed with a wooden headboard, a small wooden bedside table on the "
             "husband's side at the left of the bed, a wardrobe with a mirror door, thin curtains over a small window; one dim warm bedside lamp.",
             "a wall clock ticking, a fan on low, the street far below"),
 "NGU_SANG": ("The same modest bedroom at dawn: flat grey light through the thin curtains, the bed unmade, the small wooden bedside table at the left of the bed.",
              "sparrows outside, a broom sweeping the street below"),
 "NHA": ("The small living room upstairs from the shop: a carved wooden sofa set with a low table, a glass-door cabinet with drawers against the wall, "
         "a staircase with an iron banister coming up at the back, a window to the street; soft afternoon daylight.", "a ceiling fan, street sounds from below"),
 "NHA_TOI": ("The same small upstairs living room in the evening: the low table set for dinner, one warm ceiling light, the staircase with its iron "
             "banister dark at the back, a woven mat on the tiled floor.", "a wall clock ticking, a television murmuring next door"),
 "NHAME": ("The small old kitchen-living room of a ground-floor house deep in a narrow Hanoi alley: yellowed lime walls, a wooden altar shelf holding "
           "only an incense bowl, a vase of yellow chrysanthemums and one old teacup (no portrait), a small table with two low stools, a nail in the wall "
           "beside a charcoal stove where an old ladle hangs, a door open onto the alley; grey morning light.",
           "a kettle ticking on the stove, sparrows, a bicycle bell in the alley"),
 "NHAME_DEM": ("The same small old kitchen-living room in the alley house late at night: one weak yellow bulb, the altar shelf with its incense bowl and "
               "no portrait in shadow, the wooden door to the dark alley.", "a clock ticking, a dog barking far off"),
 "NGO_CHIEU": ("A narrow Hanoi alley outside the old house on a grey winter afternoon: mossy walls, tangled overhead wires, a tin awning over a wooden door, "
               "potted plants on the step, a low stool.", "a distant street vendor's call, sparrows, a scooter far off"),
 "NGO_MUA": ("The same narrow Hanoi alley on a rainy winter night: rain falling through the light of a single lamp, wet paving stones shining, and under "
             "the tin awning a small charcoal stove glowing red beneath a pot.", "steady rain on tin, charcoal crackling, water running in a gutter"),
 "DAUNGO": ("The mouth of the alley where it meets a tree-lined street on a cold misty winter morning: a small phở stall under a tin awning with a tall "
            "steaming stockpot on a charcoal stove and four low plastic tables with stools along the wall; across the street an old shop with its metal "
            "shutter pulled down and no readable sign.", "broth simmering, spoons on bowls, soft morning traffic"),
 "PHONGTRA": ("A stylish small studio apartment at night: a bed with white linen, a white bedside shelf, a vanity table with a round lit mirror, "
              "a ring light on a tripod in the corner, pastel walls, a string of fairy lights; cool white and soft pink light.",
              "an air conditioner humming, city traffic far below"),
 "PHONGTRA_NGAY": ("The same stylish small studio apartment in daytime: the bed with white linen, the vanity table with its round mirror, pastel walls; "
                   "soft bright daylight through sheer curtains.", "an air conditioner humming, city traffic far below"),
 "NHAGO": ("The wooden veranda of a small hillside lodge in the misty mountains north of Hanoi at dusk: pine trees fading into fog, a wooden bench and a "
           "small table, one warm lantern.", "wind in the pines, crickets, a far-off stream"),
 "HOITRUONG": ("A primary-school hall during an evening performance: a small stage with red curtains, paper flowers and paper star lanterns for the Mid-Autumn festival, but no banner or lettering, rows of "
               "red plastic chairs filled with parents, warm stage light, the audience in half darkness.",
               "a muffled children's performance, rhythmic clapping, chairs creaking"),
 "CONGTRUONG": ("The gate of a Hanoi primary school in the afternoon: yellow walls, old trees, a green iron gate, parents waiting on scooters blurred in the "
                "background, no readable school sign.", "children's voices, a school drum, scooters idling"),
 "BV": ("A shared room in a public Hanoi hospital in daytime: metal-framed beds with pale-green sheets, an IV stand, a small steel bedside cabinet, a window "
        "with blinds, a doorway to a corridor; cold white light mixed with pale daylight.", "a monitor beeping softly, trolley wheels in the corridor, low voices"),
 "BV_DEM": ("The same shared hospital room late at night: the ceiling lights off, one dim blue-white night light over the bed, the corridor glowing through "
            "the doorway.", "a monitor beeping softly, someone coughing down the corridor"),
 "TOA": ("A quiet corridor of a district courthouse: pale-yellow walls, a long wooden bench, tall windows with cold winter light, closed wooden doors with "
         "blank plates and no readable text.", "footsteps echoing far off, a door closing, a clock"),
}

# Ảnh bối cảnh trên Flow (đính kèm để quán, nhà, ngõ... giống nhau giữa các shot)
LOC = {"QUAN_SANG": "Bối cảnh · Quán phở", "QUAN_TRUA": "Bối cảnh · Quán phở", "QUAN_VANG": "Bối cảnh · Quán phở", "QUAN_DEM": "Bối cảnh · Quán phở",
       "QUAN_MOI": "Bối cảnh · Quán phở khai trương", "BEPQUAN": "Bối cảnh · Bếp quán", "BEPQUAN_3H": "Bối cảnh · Bếp quán", "PHO_DEM": "Bối cảnh · Trước cửa quán",
       "NGU_DEM": "Bối cảnh · Phòng ngủ", "NGU_SANG": "Bối cảnh · Phòng ngủ", "NHA": "Bối cảnh · Phòng khách", "NHA_TOI": "Bối cảnh · Phòng khách",
       "NHAME": "Bối cảnh · Nhà bà Lành", "NHAME_DEM": "Bối cảnh · Nhà bà Lành", "NGO_CHIEU": "Bối cảnh · Ngõ nhà bà Lành", "NGO_MUA": "Bối cảnh · Ngõ nhà bà Lành",
       "DAUNGO": "Bối cảnh · Đầu ngõ gánh phở", "PHONGTRA": "Bối cảnh · Phòng Trà", "PHONGTRA_NGAY": "Bối cảnh · Phòng Trà",
       "BV": "Bối cảnh · Phòng bệnh", "BV_DEM": "Bối cảnh · Phòng bệnh",
       "NHAGO": "Bối cảnh · Hiên nhà gỗ", "CONGTRUONG": "Bối cảnh · Cổng trường",
       "HOITRUONG": "Bối cảnh · Hội trường", "TOA": "Bối cảnh · Hành lang tòa án"}
LOC_EDIT_FROM = {"Bối cảnh · Quán phở khai trương": "Bối cảnh · Quán phở"}
# Giọng Flow tùy chỉnh: 100% giọng Bắc Hà Nội chuẩn gắn theo VOICE_FLOW_PROFILES
VOICE = {k: f"{v['name']} · nền {v['base']}" for k, v in VOICE_FLOW_PROFILES.items()}

GRADE = {1: "Grade: warm golden tones with a soft steam haze.", 2: "Grade: cooler, cleaner tones with a hard white LED edge.",
         3: "Grade: desaturated blue-grey tones, heavier shadows.", 4: "Grade: cold blue winter tones, deep shadows.",
         5: "Grade: soft warm winter-morning tones, gentle and hopeful."}

CINE = ("Feature-film cinematography for a premium Vietnamese family drama set in present-day Hanoi: shot on ARRI Alexa 35 with Cooke S4/i lenses, "
        "24 fps, 16:9 full frame without letterbox bars; motivated natural light, layered depth with foreground elements, rich true-to-life Vietnamese "
        "skin tones, fine 35mm grain, shallow depth of field. Restrained, truthful acting with micro-expressions, like an award-winning Asian "
        "festival film; never CGI, never a video game, never an advertisement.")

AVOID = ("On-screen text, TV channel logos or broadcaster bugs in any corner, character names written on screen, subtitles, captions, logos, "
         "watermarks, brand badges on scooters, cars or phones, legible shop signboards, menus or price boards, readable writing on paper, envelopes, "
         "phone screens or signs, chat bubbles or livestream comments; any cut or second camera angle; the same person appearing twice, twins or "
         "look-alike doubles; extra people in focus or walking across the foreground; props teleporting, duplicating or reappearing in hands after being set down; "
         "distorted hands or fused fingers; bodies merging in an embrace; face, hair or costume changes; "
         "plastic or waxy skin; flashing or cutting to an attached reference portrait or a plain grey studio backdrop; repeated, echoed or stuttered "
         "words; an off-screen narrator; background music; a recognisable song; any Southern Vietnamese (giọng Nam) or Central Vietnamese (giọng Trung) accent, regional vowel drift or non-Hanoi intonation.")

REF_TAIL = ("; plain light-grey studio background, soft even daylight, natural skin texture with pores and fine wrinkles, realistic proportions, 8K. "
            "Not resembling any real person.")

# ─────────────────────────────────── CẢNH ───────────────────────────────────
# shot: (mã, tên, giây tối thiểu, bối cảnh, [bộ đồ/đạo cụ/người qua đường], máy quay, hành động, [(người nói, câu)], âm thanh thêm)
# người nói = mã bộ đồ có mặt trong khung (quy tắc: nhân vật đang nói luôn ở trong hình),
#             hoặc "X|mô tả người qua đường đứng trong khung|giọng". Người qua đường không nói mà cần rõ mặt thì để chuỗi X trong danh sách khung.
T = lambda c, s: (c, s)
CU, CUP = "85mm close-up, locked off", "85mm close-up, slow push-in"
MS, MW = "50mm medium shot, locked off", "35mm medium-wide, locked off"
MAC, HANDS = "Macro insert, shallow focus, locked off", "65mm close-up on the hands, locked off"
WIDE = "Wide 28mm establishing shot, locked off"
TWO = lambda l, r: f"50mm two-shot, {l} on the left, {r} on the right, locked off"
OTS = lambda b, f: f"50mm over-the-shoulder from behind {b}, {f} sharp and facing the camera, locked off"
# Bốn cảnh quỳ (07, 15, 23, 29) quay cùng một khuôn để người xem tự so sánh
KNEEL = lambda k, s: f"35mm medium-wide in strict profile, {k} kneeling on the left, {s} standing on the right, locked off"

KHACHNU = f"X|an unnamed young female customer in a pale office blouse sitting at a table with a bowl of phở, her face clearly visible|{HANOI_VOICE}; woman of 25 from Hanoi, cheerful light voice"
KHACHLON = f"X|an unnamed plump female customer of about 50 in a flowered blouse standing at the counter, her face clearly visible|{HANOI_VOICE}; woman of 50 from Hanoi, hearty laughing voice"
KHACH2 = f"X|an unnamed middle-aged female customer in a green blouse whispering to her friend at a table, both their faces clearly visible|{HANOI_VOICE}; woman of 45 from Hanoi, low gossiping voice"
BANHOC = f"X|an unnamed 10-year-old schoolboy in a white uniform shirt and red neck scarf standing beside BeCom, his face clearly visible|{HANOI_VOICE}; boy of 10 from Hanoi, curious loud voice"
YTA = f"X|an unnamed middle-aged female nurse in a white uniform standing at the bed, her face clearly visible|{HANOI_VOICE}; woman of 45 from Hanoi, calm brisk voice"

SCENES = {
# ═════════════════════════ PHẦN 1 · LẦN THỨ NHẤT (tháng Sáu) ═════════════════════════
"01": dict(act=1, ten="Ba giờ sáng", khi="Ba giờ sáng → bảy giờ, một ngày tháng Sáu", noi="Bếp quán · phòng ngủ · quán phở", shots=[
 ("01-01", "Nồi nước dùng", 4, "BEPQUAN_3H", ["P_NOI"], "Macro insert on the surface of the stockpot, locked off",
  "Clear broth trembles at a bare simmer around marrow bones and charred ginger; steam rises into the dark kitchen", [], "a slow bubble breaking"),
 ("01-02", "Hớt bọt", 4, "BEPQUAN_3H", ["TH1", "P_NOI"], MS,
  "Thao, alone, skims the foam off the broth with a wire skimmer, tastes a spoonful and gives one small satisfied nod", [], ""),
 ("01-03", "Rót cốc nước", 4, "BEPQUAN_3H", ["TH1", "P_COC"], HANDS,
  "Thao pours warm water from a kettle into a plain glass on a small white saucer; steam curls up; the pale burn scar on her left wrist catches the light", [], "water pouring into a glass"),
 ("01-04", "Đặt đầu giường", 6, "NGU_DEM", ["TH1", "PH3", "P_COC"], "35mm medium-wide from the foot of the bed, locked off",
  "Phong sleeps sprawled across the bed on the right; Thao tiptoes to the wooden bedside table on the left, sets the glass of warm water on its white saucer firmly in the centre of the wooden bedside table beside the lamp (well away from the mattress) and leaves it standing there, then with both hands clearly empty pulls the blanket gently over Phong's shoulder and quietly steps back", [], "a glass touching wood"),
 ("01-05", "Quán kín bàn", 4, "QUAN_SANG", [], WIDE,
  "Seven in the morning: every table is full, customers bend over steaming bowls, hands pass bowls along, morning sun slants in from the street", [], ""),
 ("01-06", "Dẻo miệng", 6, "QUAN_SANG", ["PH1"], "50mm two-shot at the front counter, Phong behind it on the left, the customer on the right, locked off",
  "Phong hands a customer her change with a wink and a little bow; she swats his arm, delighted",
  [T("PH1", "Chị Hoa hôm nay trẻ ra đấy nhé."), T(KHACHLON, "Cái anh này, dẻo mồm!")], ""),
 ("01-07", "Phở anh nấu ngon thế", 6, "QUAN_SANG", ["PH1"], "50mm two-shot at a table, the seated customer on the left, Phong standing on the right, locked off",
  "A young customer looks up from her bowl, beaming; Phong leans one hand on her table with an easy grin and takes the compliment as his own",
  [T(KHACHNU, "Phở anh nấu ngon thế!"), T("PH1", "Nghề gia truyền mà em.")], ""),
 ("01-08", "Thảo nghe hết", 4, "BEPQUAN", ["TH1"], "65mm medium close-up through the gap of the doorway curtain, locked off",
  "In the kitchen Thao hears it; her ladling hand stops for half a second above a bowl, then goes on pouring broth, eyes lowered", [], ""),
 ("01-09", "Gia truyền nhà ai", 4, "BEPQUAN", ["CX1", "TH1"], TWO("CoXuyen stacking bowls", "Thao ladling broth"),
  "CoXuyen jerks her chin toward the dining room and mutters out of the side of her mouth; Thao gives a tiny shake of the head",
  [T("CX1", "Gia truyền nhà ai không biết.")], ""),
 ("01-10", "Kệ anh ấy", 6, "BEPQUAN", ["TH1"], CU,
  "Thao answers with a small tired smile, wiping the rim of a bowl with her thumb before sending it out",
  [T("TH1", "Kệ anh ấy, cô ạ. Khách vui là được.")], ""),
 ("01-11", "Cô gái váy trắng", 4, "QUAN_SANG", ["TR1"], "35mm medium-wide from inside the shop toward the bright doorway, locked off",
  "Tra steps in from the sunlit street in her white dress, backlit, pauses on the threshold and looks around the shop with a sweet smile; heads turn", [], ""),
 ("01-12", "Dựng chân máy", 4, "QUAN_SANG", ["TR1", "P_CHANMAY"], MS,
  "Tra stands a slim tripod with a ring light on an empty table, clamps her phone into it and switches the ring light on; white light blooms on her face", [], "a soft click"),
 ("01-13", "Cả nhà ơi", 4, "QUAN_SANG", ["TR1", "P_CHANMAY"], "85mm close-up, the ring light reflected as two small circles in her eyes, locked off",
  "Tra tilts her head, presses both palms to her cheeks and greets her phone in a honeyed voice", [T("TR1", "Cả nhà ơi…")], ""),
 ("01-14", "Quán siêu xinh", 6, "QUAN_SANG", ["TR1", "P_CHANMAY"], "50mm medium shot from beside the tripod, slow arc to the left",
  "Tra sweeps one hand around the room like a hostess, speaking to her phone, eyes sparkling",
  [T("TR1", "Hôm nay Trà ghé một quán phở siêu xinh ạ.")], ""),
 ("01-15", "Phong nhìn", 4, "QUAN_SANG", ["PH1"], CUP,
  "Behind the counter Phong stops with the till drawer open and stares at her; a slow smile spreads across his face", [], ""),
]),
"02": dict(act=1, ten="Cô gái váy trắng", khi="Sáng cùng ngày", noi="Quán phở", shots=[
 ("02-01", "Khen anh chủ", 6, "QUAN_SANG", ["TR1", "PH1", "P_CHANMAY"], "50mm two-shot at the counter, Phong behind the counter on the left, Tra on the right turned toward her phone on the tripod, locked off",
  "Tra presents Phong to her phone with both hands like a prize; Phong straightens his collar, pleased",
  [T("TR1", "Anh chủ vừa đẹp trai vừa nấu khéo ạ."), T("PH1", "Em quá khen.")], ""),
 ("02-02", "Bưng bát ra", 4, "QUAN_SANG", ["TH1"], "50mm medium shot tracking back in front of her",
  "Thao comes out through the kitchen curtain carrying a steaming bowl of phở on a tray, a strand of hair stuck to her damp forehead", [], ""),
 ("02-03", "Phụ bếp ạ", 4, "QUAN_SANG", ["TR1", "TH1"], OTS("Thao", "Tra"),
  "Thao sets the bowl down in front of Tra; Tra looks her up and down with wide innocent eyes", [T("TR1", "Chị là… phụ bếp ạ?")], ""),
 ("02-04", "Phong không đính chính", 4, "QUAN_SANG", ["PH1"], CU,
  "Phong chuckles and looks down into the till drawer; he does not correct her", [], ""),
 ("02-05", "Chị là vợ anh ấy", 4, "QUAN_SANG", ["TH1"], "85mm close-up, slightly low angle, locked off",
  "Thao wipes her hands on her apron and answers evenly, looking straight at the girl in white off-screen", [T("TH1", "Chị là vợ anh ấy.")], ""),
 ("02-06", "Giản dị quá", 6, "QUAN_SANG", ["TR1"], CUP,
  "Tra gasps and claps both hands to her cheeks, eyes huge with apology", [T("TR1", "Ôi em xin lỗi chị ạ. Tại trông chị giản dị quá.")], ""),
 ("02-07", "Cô Xuyến nghe", 4, "BEPQUAN", ["CX1"], "50mm medium shot at the doorway curtain, locked off",
  "CoXuyen, peeking through the kitchen curtain with a ladle in her fist, narrows her eyes, purses her lips and shakes her head", [], ""),
 ("02-08", "Vợ anh hiền lắm", 8, "QUAN_SANG", ["PH1", "TR1"], TWO("Phong", "Tra"),
  "Phong finally speaks up, waving a hand toward the kitchen as if introducing a piece of furniture; Tra nods eagerly",
  [T("PH1", "Vợ anh đấy. Hiền lắm, chỉ biết bếp núc."), T("TR1", "Dạ, em quý chị quá ạ.")], ""),
 ("02-09", "Ngon xỉu", 4, "QUAN_SANG", ["TR1", "P_CHANMAY"], "50mm medium shot from the tripod side, locked off",
  "Tra takes one dainty sip of broth from a spoon, widens her eyes and fans her face with her hand for her phone", [T("TR1", "Ngon xỉu luôn cả nhà ơi!")], ""),
 ("02-10", "Nhận làm chị gái", 6, "QUAN_SANG", ["TR1", "TH1"], TWO("Tra", "Thao"),
  "Tra takes both of Thao's work-roughened hands in hers and swings them a little like a schoolgirl; Thao, awkward, lets her",
  [T("TR1", "Chị cho em nhận làm chị gái nhé."), T("TH1", "Ừ… em ăn đi kẻo nguội.")], ""),
 ("02-11", "Qua vai Thảo", 4, "QUAN_SANG", ["TR1", "TH1"], "85mm over Thao's shoulder, Tra's face sharp, slow push-in",
  "Still holding Thao's hands, Tra lets her eyes slide past Thao's shoulder toward the counter; the sweet smile stays, the eyes sharpen", [], ""),
 ("02-12", "Phong nhìn lại", 4, "QUAN_SANG", ["PH1"], "85mm close-up from across the room, locked off",
  "Phong meets that look, then looks away quickly and rubs the back of his neck with a guilty half-smile", [], ""),
 ("02-13", "Mắt để đâu", 8, "BEPQUAN", ["CX1", "TH1"], TWO("CoXuyen", "Thao"),
  "CoXuyen flings her checked towel down on the prep table; Thao keeps slicing spring onion, calm",
  [T("CX1", "Phụ bếp cơ đấy. Mắt để đâu không biết."), T("TH1", "Thôi cô. Người ta lỡ lời.")], ""),
 ("02-14", "Buông rèm", 4, "BEPQUAN", ["TH1"], "65mm close-up through the gap of the doorway curtain, locked off",
  "Through the gap in the curtain Thao watches her husband laughing at the counter with the girl in white; she lets the curtain fall closed", [], ""),
]),
"03": dict(act=1, ten="Quán đông", khi="Một tuần sau", noi="Quán phở", shots=[
 ("03-01", "Xếp hàng", 4, "QUAN_SANG", [], "Wide 28mm establishing shot from the pavement, slow push-in",
  "A queue of customers stretches out of the shop door along the pavement; inside every stool is taken", [], ""),
 ("03-02", "Chỉnh tóc", 4, "QUAN_SANG", ["PH1", "TR1", "P_CHANMAY"], "50mm medium shot at the counter, Phong on the left, Tra on the right with her tripod, locked off",
  "Phong checks his hair in the back of a soup spoon and poses at the counter while Tra, giggling, turns her tripod toward him", [], ""),
 ("03-03", "Anh giỏi", 6, "QUAN_SANG", ["PH1", "TH1"], TWO("Phong", "Thao"),
  "Phong catches Thao by the elbow as she passes with a tray and sweeps his arm at the full room, glowing",
  [T("PH1", "Em thấy chưa. Anh bảo phải có truyền thông mà."), T("TH1", "Vâng. Anh giỏi.")], ""),
 ("03-04", "Chị gái ơi", 8, "QUAN_SANG", ["TR1", "TH1"], "50mm two-shot at the kitchen doorway, Tra on the left, Thao on the right, locked off",
  "Tra skips up to Thao at the kitchen curtain and hugs her arm",
  [T("TR1", "Chị gái ơi! Clip nhà mình triệu view rồi ạ."), T("TH1", "Ừ. Chị cảm ơn em.")], ""),
 ("03-05", "Hũ kem", 6, "QUAN_SANG", ["TR1", "TH1"], "65mm medium close-up, Tra on the left and Thao on the right with both pairs of hands in frame, locked off",
  "Tra presses a small white jar of face cream into Thao's rough hand and folds Thao's fingers over it, all tenderness",
  [T("TR1", "Em tặng chị. Da chị xuống quá, em xót.")], ""),
 ("03-06", "Thảo nhìn hũ kem", 4, "QUAN_SANG", ["TH1"], CU,
  "Thao looks at the jar, touches her own cheek with the back of her wrist and manages a small polite smile", [], ""),
 ("03-07", "Khen hay chê", 8, "QUAN_SANG", ["CO2", "TH1"], "50mm two-shot at a corner table, BeCom seated on the left, Thao standing on the right, locked off",
  "BeCom, doing her summer-holiday homework at the corner table, pushes up her glasses and whispers up at her mother, who has stopped to wipe the table",
  [T("CO2", "Mẹ ơi. Cô ấy khen hay chê mẹ thế?"), T("TH1", "Cô ấy tặng quà mà con.")], ""),
 ("03-08", "Khen kiểu đấy", 4, "QUAN_SANG", ["CX1"], MS,
  "CoXuyen, carrying a stack of empty bowls past the corner table, snorts without slowing down", [T("CX1", "Khen kiểu đấy thì cô xin.")], ""),
 ("03-09", "Cốm nhìn theo", 4, "QUAN_SANG", ["CO2"], "50mm medium shot at table height, locked off",
  "BeCom watches the girl in white across the shop, out of frame over the rim of her glasses, unblinking, her pencil stopped on the page", [], ""),
 ("03-10", "Hậu trường bếp", 8, "QUAN_SANG", ["TR1", "PH1"], "50mm two-shot at the counter, Phong behind the counter on the left, Tra on the right leaning in, locked off",
  "Tra leans on the counter on both elbows, chin in her hands; Phong leans to meet her halfway",
  [T("TR1", "Tối đóng cửa mình quay hậu trường bếp anh nhé."), T("PH1", "Được. Tối nào anh cũng rảnh.")], ""),
 ("03-11", "Chị cứ về nghỉ", 4, "QUAN_SANG", ["TR1", "TH1"], OTS("Thao", "Tra"),
  "Tra turns to Thao with a caring little pout and pats her arm", [T("TR1", "Chị Thảo dậy sớm, chị cứ về nghỉ ạ.")], ""),
 ("03-12", "Thảo gật", 4, "QUAN_SANG", ["TH1"], "85mm close-up in profile, locked off",
  "Thao hesitates, glances toward her husband, who is already nodding, and nods too", [T("TH1", "Ừ. Thế hai anh em làm nhé.")], ""),
 ("03-13", "Trà cười", 4, "QUAN_SANG", ["TR1"], CUP,
  "Tra watches the cook walk away toward the kitchen, out of frame; the bright smile stays on her lips a beat too long", [], ""),
]),
"04": dict(act=1, ten="Sau giờ đóng cửa", khi="Đêm, mấy hôm sau", noi="Phòng khách · trước cửa quán · quán phở", shots=[
 ("04-01", "Mang cơm cho bố", 6, "NHA_TOI", ["CO2", "TH2", "P_CAPLONG"], "50mm two-shot at the low table, BeCom on the left, Thao on the right closing the lunch carrier, locked off",
  "Thao clicks the tiers of a stainless-steel lunch carrier shut; BeCom looks up from her drawing",
  [T("CO2", "Mẹ mang cơm cho bố ạ?"), T("TH2", "Ừ. Bố quay clip, chắc chưa ăn.")], ""),
 ("04-02", "Phố đêm", 4, "PHO_DEM", ["TH2", "P_CAPLONG"], "35mm lateral tracking shot along the pavement",
  "Thao walks along the quiet night street under the trees with the lunch carrier swinging gently from her hand, a soft tired smile on her face", [], "her sandals on the pavement"),
 ("04-03", "Ánh đèn trong quán", 4, "PHO_DEM", ["TH2", "P_CAPLONG"], "50mm from behind Thao toward the lit glass door panel, locked off",
  "Thao slows as she sees the light still on inside; she steps closer to the glass", [], ""),
 ("04-04", "Qua ô kính", 6, "QUAN_DEM", ["PH1", "TR1", "P_TAPDE"], "65mm shot through a glass door panel with soft reflections, locked off",
  "Inside the closed shop Phong stands close behind Tra and ties a worn brown apron around her waist, slowly; Tra looks back at him over her shoulder, smiling", [], ""),
 ("04-05", "Tay trên cán muôi", 4, "QUAN_DEM", ["PH1", "TR1"], "Macro insert on a ladle handle above a pot, Phong's hand from the left over Tra's hand from the right, shallow focus, locked off",
  "Phong's hand with the steel watch closes over Tra's slender hand on the ladle handle and guides it in a slow circle", [], ""),
 ("04-06", "Chân máy trống", 4, "QUAN_DEM", ["P_CHANMAY_TRONG"], "50mm medium shot of the corner of the room, locked off",
  "In the corner the tripod stands with its ring light dark and its phone clamp empty; nothing is being filmed", [], ""),
 ("04-07", "Mặt Thảo sau kính", 6, "PHO_DEM", ["TH2"], "85mm close-up through the glass from inside, reflections of two figures drifting across her face, slow push-in",
  "Thao's face on the far side of the glass: the small smile fades; her eyes move from the couple to the empty tripod and back; she does not blink", [], ""),
 ("04-08", "Anh dạy em nấu", 8, "QUAN_DEM", ["TR1", "PH1", "P_TAPDE"], "50mm two-shot at the stove corner, Phong close on the left, Tra in the brown apron on the right, locked off",
  "Tra, in the brown apron, pretends to struggle with the ladle; Phong laughs, enjoying being needed",
  [T("TR1", "Anh dạy em nấu đi. Em vụng lắm ạ."), T("PH1", "Vụng thế này thì anh dạy cả đời.")], ""),
 ("04-09", "Tựa đầu", 4, "QUAN_DEM", ["TR1", "PH1", "P_TAPDE"], "85mm tight two-shot in profile, Phong on the left, Tra in the brown apron on the right, locked off",
  "Tra, still wearing the brown apron, lets the back of her head rest against Phong's chest for a moment, eyes closed; he does not step away", [], ""),
 ("04-10", "Cặp lồng", 4, "PHO_DEM", ["TH2", "P_CAPLONG"], HANDS,
  "Thao's fingers tighten on the folding handle of the lunch carrier until the knuckles pale", [], ""),
 ("04-11", "Không vào, không đi", 6, "PHO_DEM", ["TH2", "P_CAPLONG"], "Wide 28mm from across the street, locked off",
  "Thao stands alone on the dark pavement outside the lit glass, the lunch carrier in her hand, not going in and not leaving; a moth circles the streetlamp", [], ""),
]),
"05": dict(act=1, ten="Chị đừng hiểu lầm", khi="Cùng đêm", noi="Quán phở", shots=[
 ("05-01", "Đẩy cửa", 4, "QUAN_DEM", ["TH2", "P_CAPLONG"], "35mm medium-wide from inside toward the glass door, locked off",
  "The glass door opens; Thao steps in with the lunch carrier in her hand, her face calm and pale", [], "a door hinge"),
 ("05-02", "Giật tay", 4, "QUAN_DEM", ["TR1", "PH1", "P_TAPDE"], "50mm medium shot at the stove corner, Phong on the left, Tra in the brown apron on the right, locked off",
  "At the stove corner Tra and Phong spring apart; Tra snatches her hand from under his, the brown apron still tied around her waist", [], ""),
 ("05-03", "Bọn em quay clip", 6, "QUAN_DEM", ["TR1", "P_TAPDE"], CU,
  "Tra's eyes redden and fill within a second; she shakes her head rapidly",
  [T("TR1", "Chị ơi chị đừng hiểu lầm. Bọn em quay clip thôi ạ.")], ""),
 ("05-04", "Em nghĩ đi đâu", 4, "QUAN_DEM", ["PH1"], "85mm close-up, slightly handheld",
  "Phong forces a laugh and spreads his hands", [T("PH1", "Em nghĩ đi đâu thế. Quay clip thôi mà.")], ""),
 ("05-05", "Máy quay đâu", 4, "QUAN_DEM", ["TH2"], CU,
  "Thao looks past both of them toward the corner of the room and asks quietly", [T("TH2", "Máy quay đâu?")], ""),
 ("05-06", "Chân máy vẫn trống", 4, "QUAN_DEM", ["P_CHANMAY_TRONG"], "50mm medium shot of the corner of the room, slow push-in",
  "The dark tripod with its empty phone clamp stands in the corner; nobody moves", [], ""),
 ("05-07", "Im lặng", 4, "QUAN_DEM", ["PH1", "TR1"], TWO("Phong", "Tra"),
  "Phong draws a breath to answer and finds nothing; Tra lowers her wet eyes to the floor", [], ""),
 ("05-08", "Tại em hết", 6, "QUAN_DEM", ["TR1", "TH2", "P_TAPDE"], OTS("Thao", "Tra"),
  "Tra unties the brown apron with trembling fingers and holds it out to Thao in both hands like an offering, one tear running exactly over the beauty mark under her right eye",
  [T("TR1", "Tại em hết. Chị đừng trách anh.")], ""),
 ("05-09", "Thảo không nhận", 4, "QUAN_DEM", ["TH2", "TR1", "P_TAPDE"], "65mm close-up on the apron held out between the two women, Tra's hands on the left, Thao on the right, locked off",
  "Thao does not take the apron; it hangs in Tra's outstretched hands between them", [], ""),
 ("05-10", "Trà chạy", 4, "QUAN_DEM", ["TR1"], "35mm medium-wide toward the glass door, locked off",
  "Tra drops the apron on a table, covers her face with both hands and runs out through the glass door into the night", [], "quick footsteps, the door swinging"),
 ("05-11", "Một giây", 4, "QUAN_DEM", ["PH1", "TH2"], TWO("Phong", "Thao"),
  "Phong looks at his wife for one long second, torn; Thao looks back at him and waits", [], ""),
 ("05-12", "Chạy theo Trà", 4, "QUAN_DEM", ["PH1"], "35mm medium-wide from beside the counter toward the door, locked off",
  "Phong turns and runs out into the night after the girl; the glass door swings shut behind him", [], "the door swinging shut"),
 ("05-13", "Cặp lồng đặt xuống", 6, "QUAN_DEM", ["TH2", "P_CAPLONG", "P_TAPDE"], MS,
  "Alone in the half-lit shop, Thao slowly sets the lunch carrier on a table, picks up her brown apron, folds it once and stands holding it against her chest", [], ""),
 ("05-14", "Tắt đèn", 4, "QUAN_DEM", ["TH2"], "Wide 28mm from the doorway, locked off",
  "Thao switches off the last bulb; the shop goes dark except for the streetlamp through the glass, her outline standing still", [], "a light switch"),
]),
"06": dict(act=1, ten="Mẹ dặn", khi="Sáng hôm sau", noi="Nhà bà Lành · phòng khách", shots=[
 ("06-01", "Cái muôi trên vách", 4, "NHAME", ["BL1", "P_MUOI"], MS,
  "BaLanh takes an old wooden-handled ladle down from its nail on the wall and wipes it slowly with a cloth, though it is already clean", [], ""),
 ("06-02", "Thảo ngồi", 4, "NHAME", ["TH2"], CU,
  "Thao sits on a low stool with a cup of tea she is not drinking, eyes swollen from a sleepless night", [], ""),
 ("06-03", "Con kể", 6, "NHAME", ["TH2", "BL1"], TWO("BaLanh wiping the ladle", "Thao on the stool"),
  "Thao speaks to the teacup in her hands; BaLanh listens without stopping her wiping",
  [T("TH2", "Anh ấy chạy theo cô ta, mẹ ạ. Không nhìn con.")], ""),
 ("06-04", "Bố mày còn hơn", 6, "NHAME", ["BL1", "P_MUOI"], CU,
  "BaLanh keeps wiping the ladle, not surprised at all", [T("BL1", "Bố mày ngày xưa còn hơn. Mẹ biết hết.")], ""),
 ("06-05", "Chín điều lành", 6, "NHAME", ["BL1", "TH2"], OTS("Thao", "BaLanh"),
  "BaLanh says it the way one recites a prayer learned long ago",
  [T("BL1", "Mẹ nhịn, nhà mới còn."), T("BL1", "Một điều nhịn, chín điều lành.")], ""),
 ("06-06", "Ham vui thôi", 8, "NHAME", ["BL1", "TH2"], TWO("BaLanh", "Thao"),
  "BaLanh pats her daughter's knee with the back of her hand; Thao shakes her head",
  [T("BL1", "Đàn ông nó ham vui thôi. Rồi nó về."), T("TH2", "Con sợ con Cốm biết, mẹ ạ.")], ""),
 ("06-07", "Bàn thờ", 4, "NHAME", [], "50mm shot of the altar shelf from below, locked off",
  "The wooden altar shelf: an incense bowl with three burnt-down sticks, a vase of yellow chrysanthemums, a single old teacup; no portrait", [], ""),
 ("06-08", "Thế mẹ có lành không", 4, "NHAME", ["TH2"], CUP,
  "Thao lifts her eyes to her mother and asks it gently, really wanting to know", [T("TH2", "Thế mẹ có lành không?")], ""),
 ("06-09", "Bà quay đi", 6, "NHAME", ["BL1", "P_MUOI"], "85mm close-up in profile, locked off",
  "BaLanh's hands stop on the ladle; she turns her face toward the altar so her daughter cannot see it; her jaw tightens; she gives no answer", [], ""),
 ("06-10", "Treo muôi", 4, "NHAME", ["BL1", "P_MUOI"], "65mm close-up on the nail in the wall, locked off",
  "BaLanh hangs the ladle back on its nail by the loop of red string; it swings twice and settles", [], "wood tapping the wall"),
 ("06-11", "Điện thoại rung", 4, "NHAME", ["TH2"], MS,
  "Thao's phone buzzes on the small table; she wipes her eyes with her wrist and picks it up", [], "a phone buzzing on wood"),
 ("06-12", "Bố mua hoa", 6, "NHA", ["CO2"], "50mm medium shot at the window, locked off",
  "At home BeCom stands on tiptoe at the window with a phone at her ear, bouncing with excitement", [T("CO2", "Mẹ ơi bố về rồi. Bố mua hoa to lắm!")], ""),
 ("06-13", "Thảo nghe", 4, "NHAME", ["TH2"], "85mm close-up, phone at her ear, locked off",
  "Thao listens with the phone at her ear; her eyes close; the breath she has been holding goes out of her", [], ""),
]),
"07": dict(act=1, ten="Quỳ lần một", khi="Chiều cùng ngày", noi="Phòng khách", shots=[
 ("07-01", "Bó hồng", 4, "NHA", ["PH1", "P_HOA"], "65mm close-up, locked off",
  "A huge bouquet of red roses in kraft paper fills the frame; Phong's hand with the steel watch fusses with the cream ribbon; only his hand and sleeve are in frame", [], "paper rustling"),
 ("07-02", "Con vỗ tay nhé", 8, "NHA", ["PH1", "CO2", "P_HOA"], "50mm two-shot at the sofa, Phong crouching on the left with the bouquet, BeCom seated on the right, locked off",
  "Phong crouches in front of BeCom with the bouquet on his knee, coaching her like an accomplice; BeCom studies him through her glasses",
  [T("PH1", "Cốm giúp bố nhé. Mẹ về là con vỗ tay."), T("CO2", "Bố lại làm mẹ buồn à?")], ""),
 ("07-03", "Thảo về", 4, "NHA", ["TH2"], "35mm medium-wide at the top of the stairs, locked off",
  "Thao comes up the stairs into the living room and stops on the last step", [], "slow footsteps on the stairs"),
 ("07-04", "Quỳ một gối", 6, "NHA", ["PH1", "TH2", "P_HOA"], KNEEL("Phong", "Thao"),
  "Phong drops onto one knee like a man proposing and holds the roses up to her with a boyish, practised smile", [], ""),
 ("07-05", "Anh thề", 4, "NHA", ["PH1", "P_HOA"], "85mm close-up from a standing eye line looking down at him, locked off",
  "Phong looks up over the roses with shining eyes", [T("PH1", "Anh sai. Anh thề. Lần cuối.")], ""),
 ("07-06", "Vỗ tay", 4, "NHA", ["CO2"], "50mm medium shot at the sofa, locked off",
  "BeCom claps her hands twice, a little late, looking from one parent to the other", [T("CO2", "Mẹ nhận đi mẹ!")], ""),
 ("07-07", "Thảo nhìn con", 4, "NHA", ["TH2"], CUP,
  "Thao looks at her daughter's hopeful face; something in her own face gives way", [], ""),
 ("07-08", "Có gì không", 8, "NHA", ["TH2", "PH1"], "50mm two-shot in profile, Phong kneeling on the left, Thao standing on the right, both faces visible, locked off",
  "Thao asks it quietly, looking down at him; he answers at once, too fast",
  [T("TH2", "Anh với cô ấy… có gì không?"), T("PH1", "Không có gì. Anh thề trên đầu anh.")], ""),
 ("07-09", "Nhận hoa", 4, "NHA", ["TH2", "P_HOA"], HANDS,
  "Thao's hands, the pale burn scar visible on her left wrist, slowly take the bouquet", [], ""),
 ("07-10", "Lần này thôi nhé", 6, "NHA", ["TH2", "P_HOA"], CU,
  "Thao holds the roses against her chest and looks down at him with a tired, forgiving half-smile", [T("TH2", "Lần này thôi nhé.")], ""),
 ("07-11", "Vợ anh là nhất", 4, "NHA", ["PH1", "TH2"], "65mm medium close-up, Phong rising on the left, Thao on the right, locked off",
  "Phong gets up, takes her free hand and presses it to his forehead, grinning with relief", [T("PH1", "Vợ anh là nhất.")], ""),
 ("07-12", "Đi ăn kem", 4, "NHA", ["PH1", "CO2"], "50mm medium shot at the sofa, Phong on the left, BeCom on the right, locked off",
  "Phong scoops BeCom's schoolbag off the sofa and swings it onto his shoulder as if nothing had happened; BeCom giggles despite herself",
  [T("PH1", "Tối nay cả nhà đi ăn kem!")], ""),
 ("07-13", "Thảo và bó hoa", 6, "NHA", ["TH2", "P_HOA"], "35mm medium-wide by the stairs, slow push-in",
  "Left alone by the stairs with the big bouquet, Thao watches the two of them; her smile slowly fades into thought", [], ""),
]),
"08": dict(act=1, ten="Gửi nhầm", khi="Đêm cùng ngày", noi="Phòng ngủ · phòng Trà", shots=[
 ("08-01", "Bình hoa", 4, "NGU_DEM", ["P_HOA"], "50mm medium shot of the wardrobe shelf, locked off",
  "The red roses stand in a glass vase on the wardrobe shelf in the dim bedroom, still in their kraft paper; one dark-red petal has already fallen onto the shelf", [], ""),
 ("08-02", "Anh uống nước đi", 6, "NGU_DEM", ["TH2", "PH3", "P_COC"], "50mm two-shot across the bed, Phong lying on the left lit by his phone, Thao standing on the right, locked off",
  "Thao sets the glass of warm water on the bedside table at the left; Phong, lying on his side, answers without looking up from his phone",
  [T("TH2", "Anh uống nước đi rồi ngủ."), T("PH3", "Ừ. Em cứ để đấy.")], ""),
 ("08-03", "Cười với điện thoại", 4, "NGU_DEM", ["PH3"], "85mm close-up, his face lit blue by the phone, locked off",
  "Phong smiles at something on his phone, thumb moving; then he yawns, lets the phone drop onto his chest and closes his eyes", [], ""),
 ("08-04", "Trà chọn ảnh", 4, "PHONGTRA", ["TR2"], "50mm medium shot from the foot of the bed, locked off",
  "In her studio apartment Tra lies on her stomach on the white bed, scrolling with one manicured nail, choosing; the screen is turned away from the camera", [], ""),
 ("08-05", "Em gửi nhầm", 6, "PHONGTRA", ["TR2"], "85mm close-up, the phone held near her lips, locked off",
  "Tra holds the phone close to her lips and records a voice message in her sweetest, most flustered voice",
  [T("TR2", "Ôi, em gửi nhầm ảnh. Chị xóa giúp em nhé.")], ""),
 ("08-06", "Điện thoại Thảo rung", 4, "NGU_DEM", ["TH2"], MS,
  "Thao sits on her edge of the bed in the dark; the phone in her hand lights up and buzzes", [], "a phone buzzing"),
 ("08-07", "Thảo nghe", 6, "NGU_DEM", ["TH2"], CUP,
  "Thao holds the phone to her ear and listens; then she lowers it and looks at the screen, its glow on one side of her face; her eyes stay on it", [], ""),
 ("08-08", "Úp máy", 4, "NGU_DEM", ["TH2"], "65mm close-up on her hands in her lap, locked off",
  "Her thumb hovers; then she turns the phone face down on the blanket and covers it with her palm", [], ""),
 ("08-09", "Nhìn chồng ngủ", 6, "NGU_DEM", ["TH2", "PH3", "P_COC"], "35mm medium-wide from the foot of the bed, Phong asleep on the left, Thao sitting on the right edge, locked off",
  "Thao sits very still on the right edge of the bed, looking at her sleeping husband's back; the glass of water steams faintly on the bedside table at the left, untouched", [], ""),
 ("08-10", "Buông điện thoại", 4, "PHONGTRA", ["TR2"], "50mm medium shot from the side of the bed, locked off",
  "Tra glances once at her phone turned away from the camera, locks it, drops it on the pillow and rolls onto her back", [], ""),
 ("08-11", "Mặt thật", 6, "PHONGTRA", ["TR2"], "85mm close-up from directly above, slow push-in",
  "Tra's face with no audience: dry-eyed, cold, bored; then one corner of her mouth lifts in a small private smirk", [], ""),
 ("08-12", "Chị hiền quá", 4, "PHONGTRA", ["TR2"], "85mm close-up in profile, locked off",
  "She stretches like a cat and speaks to the ceiling in the same voice gone flat, low and quick, all sweetness gone",
  [T("TR2", "Chị hiền quá, chị gái ạ.")], ""),
]),
# ═════════════════════ PHẦN 2 · LẦN THỨ HAI (tháng Tám → tháng Chín) ═════════════════════
"09": dict(act=2, ten="Ra khỏi khung", khi="Một buổi sáng cuối tháng Tám (nghỉ hè)", noi="Quán phở · bếp quán", shots=[
 ("09-01", "Áo mới", 4, "QUAN_TRUA", ["PH2"], MS,
  "Phong, in a new fitted navy blazer with gelled hair, admires his reflection in the glass door and turns his chin left and right", [], ""),
 ("09-02", "Chụp ảnh anh chủ", 6, "QUAN_TRUA", ["TR1", "PH2"], "35mm medium-wide at the counter, Phong posing behind the counter on the left, Tra on the right holding her phone up like a camera, locked off",
  "Tra circles half a step with her phone raised, directing him with one finger; Phong poses with arms crossed, leaning on the counter",
  [T("TR1", "Anh nghiêng mặt một chút. Đẹp quá ạ!")], ""),
 ("09-03", "Thảo bưng bát", 4, "QUAN_TRUA", ["TH1"], "50mm medium shot tracking with her from the side",
  "Thao crosses the room with a tray of two steaming bowls for a waiting table, passing behind the photo session", [], ""),
 ("09-04", "Chị lọt khung", 6, "QUAN_TRUA", ["TR1", "TH1"], OTS("Thao", "Tra"),
  "Tra lowers her phone and gives Thao a sweet, apologetic little wave to move aside",
  [T("TR1", "Chị đứng lui ra giúp em ạ. Chị lọt khung.")], ""),
 ("09-05", "Thảo lùi", 4, "QUAN_TRUA", ["TH1"], "35mm medium-wide toward the kitchen doorway, locked off",
  "Thao steps backward with her tray until she stands half hidden in the kitchen doorway curtain", [], ""),
 ("09-06", "Người nấu", 6, "BEPQUAN", ["CX1", "TH1"], TWO("CoXuyen", "Thao"),
  "CoXuyen wrings out a cloth as if it were somebody's neck; Thao sets down the tray and reaches for the next bowls",
  [T("CX1", "Người nấu thì ra khỏi khung."), T("TH1", "Cô để ý làm gì.")], ""),
 ("09-07", "Nêm nước", 4, "BEPQUAN", ["TH1", "P_NOI"], "65mm close-up over the stockpot, locked off",
  "Thao lifts the lid; steam rolls over her face; she tastes the broth and adds a pinch of salt, steady as always", [], "a pot lid lifting"),
 ("09-08", "Đứng trước máy", 6, "QUAN_TRUA", ["TR1", "PH2"], "85mm tight two-shot in profile, Phong on the left, Tra on the right, locked off",
  "Tra steps close and straightens his blazer collar with both hands, her fingertips lingering at his neck; she whispers up at him",
  [T("TR1", "Anh sinh ra để đứng trước máy."), T("TR1", "Không phải đứng cạnh nồi.")], ""),
 ("09-09", "Lời khen", 4, "QUAN_TRUA", ["PH2"], CUP,
  "Phong's eyes shine; he has waited his whole life for someone to say exactly this", [], ""),
 ("09-10", "Vợ anh chưa bao giờ", 8, "QUAN_TRUA", ["PH2", "TR1"], TWO("Phong", "Tra"),
  "Phong says it half as a joke, half as a wound; Tra tilts her head with deep understanding",
  [T("PH2", "Vợ anh chưa bao giờ khen anh thế."), T("TR1", "Chị ấy bận mà anh. Em thì em thấy.")], ""),
 ("09-11", "Cốm nhìn", 4, "QUAN_TRUA", ["CO2"], "50mm medium shot at the corner table, locked off",
  "BeCom, drawing at the corner table, watches the two of them over her glasses; she presses so hard her pencil lead snaps", [], "a pencil lead snapping"),
 ("09-12", "Hai giọng", 8, "BEPQUAN", ["CO2", "TH1"], "50mm two-shot at the prep table, BeCom on the left looking up, Thao on the right, locked off",
  "BeCom comes into the kitchen and tugs her mother's apron; Thao glances at the curtain and lowers her voice",
  [T("CO2", "Mẹ ơi. Cô Trà có hai giọng."), T("TH1", "Con đừng nói thế. Vào ăn sáng đi.")], ""),
 ("09-13", "Một giọng khi có bố", 6, "BEPQUAN", ["CO2"], "50mm medium shot at her eye level, locked off",
  "BeCom counts it off on two fingers, perfectly serious", [T("CO2", "Một giọng khi có bố. Một giọng khi không.")], ""),
 ("09-14", "Thảo sững", 4, "BEPQUAN", ["TH1"], CU,
  "Thao's hands stop over the bowls; she looks through the gap in the curtain toward the counter", [], ""),
]),
"10": dict(act=2, ten="Phong bì trong tủ", khi="Trưa, giữa tháng Chín", noi="Phòng khách · phòng Trà", shots=[
 ("10-01", "Ngăn tủ", 4, "NHA", ["PH2"], MS,
  "Phong, alone in the living room, glances toward the stairs, then slides open a drawer of the glass-door cabinet", [], "a drawer sliding"),
 ("10-02", "Phong bì dày", 4, "NHA", ["PH2", "P_PHONGBI"], "65mm close-up on the open drawer, locked off",
  "Under a child's folded school papers lies a thick, bulging plain white envelope; his hand with the steel watch lifts it out", [], ""),
 ("10-03", "Cân trên tay", 4, "NHA", ["PH2", "P_PHONGBI"], CU,
  "Phong weighs the thick envelope in his palm and bites his lip; his phone lights up on top of the cabinet", [], "a phone buzzing"),
 ("10-04", "Studio giữ chỗ", 8, "PHONGTRA_NGAY", ["TR1"], "65mm medium close-up at the vanity table, phone at her ear, locked off",
  "Tra, at her vanity table, speaks into the phone with a small brave tremble while calmly filing a nail",
  [T("TR1", "Anh ơi, studio họ giữ chỗ đến chiều thôi ạ."), T("TR1", "Em không sao. Em chỉ lo cho kênh của anh.")], ""),
 ("10-05", "Nhét túi áo", 4, "NHA", ["PH2", "P_PHONGBI"], MS,
  "Phong slips the thick envelope into the inside pocket of his blazer and pats it flat", [], ""),
 ("10-06", "Thảo về", 4, "NHA", ["TH2"], "35mm medium-wide at the top of the stairs, locked off",
  "Thao comes up the stairs with a basket of herbs and sees the cabinet drawer standing a little open", [], ""),
 ("10-07", "Anh lấy gì thế", 6, "NHA", ["TH2", "PH2"], TWO("Thao", "Phong"),
  "Thao sets down the basket; Phong turns with an easy smile, one hand flat over his blazer pocket",
  [T("TH2", "Anh lấy gì thế?"), T("PH2", "Tiền sửa bếp. Tuần sau anh bù.")], ""),
 ("10-08", "Tiền học của con", 4, "NHA", ["TH2"], CU,
  "Thao says it without accusation, only reminding him", [T("TH2", "Đấy là tiền học của con, anh ạ.")], ""),
 ("10-09", "Em cứ lo xa", 4, "NHA", ["PH2", "TH2"], OTS("Thao", "Phong"),
  "Phong laughs it off and squeezes her shoulder on his way past, already not listening", [T("PH2", "Anh biết rồi. Em cứ lo xa.")], ""),
 ("10-10", "Chỗ trống trong ngăn", 4, "NHA", ["TH2"], "65mm close-up on the open drawer and her hand, locked off",
  "Thao opens the drawer again and lifts the school papers: the place where the thick envelope lay is bare; she lays the papers back down and slides the drawer shut", [], "a drawer sliding"),
 ("10-11", "Giấy mời", 6, "NHA", ["CO2", "PH2"], "50mm two-shot by the stairs, BeCom on the left, Phong on the right, locked off",
  "BeCom runs up the stairs and holds out a folded pink paper invitation to her father with both hands",
  [T("CO2", "Thứ Bảy con múa. Bố hứa đến nhé."), T("PH2", "Bố hứa.")], ""),
 ("10-12", "Ngoéo tay", 4, "NHA", ["CO2", "PH2"], "65mm close-up on their two hands, BeCom's hand from the left, Phong's hand from the right, locked off",
  "BeCom hooks her little finger around her father's little finger and shakes it solemnly; his other hand is already reaching for his phone", [], ""),
 ("10-13", "Thảo nhìn hai bố con", 4, "NHA", ["TH2"], CUP,
  "From the cabinet Thao watches the pinky promise; she wants very much to believe it", [], ""),
]),
"11": dict(act=2, ten="Chiếc ghế trống", khi="Tối thứ Bảy, đêm hội Trung thu ở trường", noi="Hội trường trường học · nhà gỗ trên núi", shots=[
 ("11-01", "Sân khấu", 4, "HOITRUONG", [], WIDE,
  "A row of little girls in pink dance dresses files onto the small stage under warm lights; in the dark hall parents raise their phones", [], ""),
 ("11-02", "Cốm tìm bố", 4, "HOITRUONG", ["CO3"], "50mm medium shot from the foot of the stage, locked off",
  "On stage BeCom takes her position, and her eyes search the rows of parents below", [], ""),
 ("11-03", "Ghế trống", 4, "HOITRUONG", ["TH2"], "35mm medium-wide along the row of chairs, locked off",
  "Thao sits among the parents, smiling up at the stage; the red plastic chair beside her is empty, her handbag keeping it", [], ""),
 ("11-04", "Thảo gọi", 4, "HOITRUONG", ["TH2"], CU,
  "Thao holds her phone low at her ear, listening to it ring out, her eyes never leaving the stage", [], ""),
 ("11-05", "Hiên nhà gỗ", 4, "NHAGO", [], WIDE,
  "A wooden lodge veranda above a valley filling with fog at dusk, one lantern glowing, two small figures on a bench seen from behind", [], ""),
 ("11-06", "Hai ly trà", 4, "NHAGO", ["P_LYTRA"], MAC,
  "Two delicate glass cups of pale golden tea steam side by side on a small bamboo tray", [], ""),
 ("11-07", "Tựa vai", 6, "NHAGO", ["TR1", "PH2"], "50mm two-shot from the side on the bench, Tra on the left, Phong on the right, locked off",
  "Tra hugs her own bare arms as if cold and leans her head on his shoulder, watching the fog; he sits stiff for a second, then relaxes",
  [T("TR1", "Ở đây yên quá anh nhỉ. Chẳng ai gọi mình.")], ""),
 ("11-08", "Úp điện thoại", 4, "NHAGO", ["PH2"], "65mm close-up on the bench beside him, locked off",
  "Phong's phone buzzes on the bench, lighting up; his hand with the steel watch turns it face down", [], "a phone buzzing on wood"),
 ("11-09", "Chị gọi kìa", 6, "NHAGO", ["TR1", "PH2"], "85mm tight two-shot on the bench, Tra on the left, Phong on the right, both faces toward the camera, locked off",
  "Tra lifts her head from his shoulder with a look of gentle concern; Phong stares into the fog",
  [T("TR1", "Chị gọi kìa. Anh nghe đi, em không sao."), T("PH2", "Kệ. Về anh giải thích.")], ""),
 ("11-10", "Cốm múa", 6, "HOITRUONG", ["CO3"], "35mm medium-wide from the centre aisle, locked off",
  "BeCom dances in the line of girls, a beat behind the others because she keeps glancing down at the empty chair", [], ""),
 ("11-11", "Thảo vỗ tay", 4, "HOITRUONG", ["TH2"], MS,
  "Thao claps high above her head so her daughter can see her, smiling as hard as she can, her eyes wet", [], ""),
 ("11-12", "Cúi chào", 6, "HOITRUONG", ["CO3"], "50mm medium shot from below the stage, slow push-in",
  "The dance ends and the girls bow; BeCom bows last, looks once more at the empty chair, and does not smile", [], "applause"),
 ("11-13", "Trà nhìn qua vai", 4, "NHAGO", ["TR1", "PH2"], "85mm close-up over Phong's blurred shoulder, slow push-in",
  "Over Phong's shoulder Tra's eyes are open and perfectly calm; she looks down at the face-down phone and smiles to herself", [], ""),
]),
"12": dict(act=2, ten="Mùi trà nhài", khi="Ba giờ sáng Chủ nhật", noi="Bếp quán · nhà gỗ trên núi", shots=[
 ("12-01", "Một mình bên nồi", 4, "BEPQUAN_3H", ["TH1", "P_NOI"], MS,
  "Three in the morning: Thao skims the broth alone, slower than usual, her eyes ringed with sleeplessness", [], ""),
 ("12-02", "Tin nhắn thoại thứ hai", 8, "NHAGO", ["TR1"], "85mm close-up in the low lantern light, the phone near her lips, locked off",
  "Deep in the night Tra sits alone on the dark veranda, the lantern turned low, recording a voice message in a whisper full of sweet concern",
  [T("TR1", "Chị ơi, anh mệt nên em pha trà cho anh thôi ạ."), T("TR1", "Chị đừng nghĩ nhiều, kẻo già.")], ""),
 ("12-03", "Tay không dừng", 6, "BEPQUAN_3H", ["TH1", "P_NOI"], CU,
  "Thao listens to the phone propped against a jar; her skimming hand never stops; one tear falls straight down into the steam", [], ""),
 ("12-04", "Tắt", 4, "BEPQUAN_3H", ["TH1"], "65mm close-up on the phone propped against a jar, seen from the side, locked off",
  "Her wet fingertip reaches out and presses the phone once; its glow goes dark", [], ""),
 ("12-05", "Không để rơi vào nồi", 4, "BEPQUAN_3H", ["TH1", "P_NOI"], "50mm medium shot from across the stockpot, locked off",
  "She wipes her eyes with the back of her wrist, turns her face away from the pot until she is steady, then tastes the broth again", [], ""),
 ("12-06", "Cửa cuốn", 4, "QUAN_DEM", ["PH2"], "35mm medium-wide toward the half-raised shutter, locked off",
  "The metal shutter rattles halfway up; Phong ducks in from the grey pre-dawn street, blazer over his arm, his white shirt creased", [], "a metal shutter rattling"),
 ("12-07", "Vệt son", 4, "QUAN_DEM", ["PH2"], "Macro insert on his shirt collar, shallow focus, locked off",
  "On the white collar of his shirt, just below the jaw, there is a small smear of pink lipstick", [], ""),
 ("12-08", "Con tìm anh mãi", 8, "BEPQUAN_3H", ["PH2", "TH1", "P_NOI"], TWO("Phong in the doorway", "Thao at the stockpot"),
  "Phong stops in the kitchen doorway, surprised to find her; Thao stands in three-quarter profile at the stockpot so her face and lips are clearly visible as she answers calmly",
  [T("PH2", "Em dậy sớm thế. Anh đi khảo sát về muộn."), T("TH1", "Hôm qua con múa. Con tìm anh mãi.")], ""),
 ("12-09", "Anh quên mất", 4, "BEPQUAN_3H", ["PH2"], CU,
  "Phong taps his own forehead, a little too theatrically", [T("PH2", "Ôi. Anh quên mất. Anh bù cho con.")], ""),
 ("12-10", "Thảo nhìn cổ áo", 4, "BEPQUAN_3H", ["TH1"], CUP,
  "Thao turns at last; her eyes go to his collar and stay there", [], ""),
 ("12-11", "Anh uống trà ở đâu", 4, "BEPQUAN_3H", ["TH1", "PH2"], OTS("Phong", "Thao"),
  "Thao asks it very quietly, the skimmer still in her hand", [T("TH1", "Anh uống trà ở đâu?")], ""),
 ("12-12", "Sờ cổ áo", 6, "BEPQUAN_3H", ["PH2"], "85mm close-up, slightly low angle, locked off",
  "Phong's hand flies to his collar; his fingers find the smear; the excuse he was preparing never arrives", [], ""),
 ("12-13", "Quay lưng", 6, "BEPQUAN_3H", ["TH1", "PH2", "P_NOI"], "50mm medium shot across the stockpot, Thao sharp in the foreground, Phong soft in the doorway behind her, locked off",
  "Thao turns back to the stockpot and goes on skimming as if no one were there; behind her, out of focus, Phong stands in the doorway with his hand still at his collar, then backs away into the dark", [], "the gas flame hissing"),
]),
"13": dict(act=2, ten="Chị đánh em đi ạ", khi="Sáng thứ Hai, giờ đông khách", noi="Quán phở", shots=[
 ("13-01", "Anh chủ quay clip", 4, "QUAN_SANG", ["PH2"], "Wide 28mm establishing shot from the doorway, locked off",
  "Monday morning rush: every table full, bowls steaming; at the counter Phong in his blazer films himself with his own phone at arm's length, smiling for his followers, the phone's screen turned away from the camera", [], ""),
 ("13-02", "Giỏ hoa quả", 4, "QUAN_SANG", ["TR1"], "35mm medium-wide toward the bright doorway, locked off",
  "Tra walks in carrying a big cellophane-wrapped fruit basket in both arms, head lowered, eyes already pink; customers nudge one another", [], ""),
 ("13-03", "Thảo ở cửa bếp", 4, "QUAN_SANG", ["TH1"], MS,
  "Thao comes out through the kitchen curtain with a ladle in her hand and stops when she sees her", [], ""),
 ("13-04", "Em đến xin lỗi", 6, "QUAN_SANG", ["TR1", "TH1"], TWO("Tra", "Thao"),
  "In the middle of the room Tra stops one step from Thao and speaks loudly enough for every table to hear; Thao opens her hands, about to answer",
  [T("TR1", "Chị ơi. Em đến xin lỗi chị ạ.")], ""),
 ("13-05", "Quỳ sụp", 6, "QUAN_SANG", ["TR1", "TH1"], KNEEL("Tra", "Thao"),
  "Before Thao can say one word, Tra drops to both knees on the tiled floor in the middle of the shop, the fruit basket tipping over beside her, and bursts into loud sobs", [], "a gasp from the room, oranges rolling"),
 ("13-06", "Chị mắng em đi", 6, "QUAN_SANG", ["TR1"], "65mm medium close-up at kneeling height, slightly high angle, locked off",
  "Tra, an adult 26-year-old woman in a white dress kneeling on the tiled floor with her tipped fruit basket beside her, turns her face three-quarters toward screen-right and lifts a tear-streaked face with pleading eyes upward; blurred seated diners in the background turn to watch",
  [T("TR1", "Chị mắng em đi ạ."), T("TR1", "Em có lỗi với chị.")], ""),
 ("13-07", "Thảo đứng yên", 4, "QUAN_SANG", ["TH1"], "85mm close-up from a low angle, locked off",
  "Thao stands frozen with the ladle in her hand; she has not said one word; her eyes move helplessly around the room", [], ""),
 ("13-08", "Điện thoại giơ lên", 4, "QUAN_SANG", [], "35mm medium-wide across the tables, locked off",
  "All around the room customers lift their phones and point them at the middle of the shop; the phones are seen from behind, their screens not visible", [], ""),
 ("13-09", "Phong lao vào", 4, "QUAN_SANG", ["PH2", "TR1"], "50mm medium shot on the shop floor, Phong crouching on the left, Tra on the right, locked off",
  "Phong pushes through the tables, crouches beside Tra and lifts her by the shoulders; she folds against his chest", [], ""),
 ("13-10", "Em làm gì người ta", 4, "QUAN_SANG", ["PH2", "TH1"], OTS("Thao", "Phong"),
  "Phong turns on his wife in front of everyone, eyes blazing", [T("PH2", "Em làm gì người ta thế?")], ""),
 ("13-11", "Em chưa nói gì", 4, "QUAN_SANG", ["TH1"], CU,
  "Thao can barely get the words out", [T("TH1", "Em… em chưa nói gì cả.")], ""),
 ("13-12", "Bác khách quen", 4, "QUAN_SANG", ["BK1"], "50mm medium shot at his table, locked off",
  "BacKhach, an old regular at his usual table, lowers his chopsticks, looks from the kneeling girl to the cook and frowns, unconvinced", [], ""),
 ("13-13", "Nhếch mép", 6, "QUAN_SANG", ["TR1", "PH2"], "85mm close-up on Tra's face on the right pressed against Phong's shoulder on the left, slow push-in",
  "Tra's face is hidden from the room against Phong's shoulder; her shoulders keep shaking with sobs, but one corner of her mouth lifts", [], ""),
 ("13-14", "Nó cười kìa", 4, "BEPQUAN", ["CX1"], "50mm medium shot at the doorway curtain, locked off",
  "CoXuyen, in the kitchen doorway, has seen that smirk; she grips the curtain, outraged", [T("CX1", "Con ranh này… nó cười kìa!")], ""),
]),
"14": dict(act=2, ten="Mắng nhầm người", khi="Mấy ngày sau", noi="Quán phở · phòng Trà · cổng trường · phòng khách", shots=[
 ("14-01", "Quán vắng", 4, "QUAN_VANG", [], WIDE,
  "Mid-morning and the shop is almost empty: two tables taken, stools upside down on all the rest", [], ""),
 ("14-02", "Xì xào", 6, "QUAN_VANG", [], "50mm two-shot of two women customers at a table, speaker on the left, her friend on the right, locked off",
  "Two women customers lean together over their bowls; the woman on the left nods toward the kitchen and whispers softly with her mouth clearly visible",
  [T(KHACH2, "Bà chủ đấy. Ghen ghê lắm, bắt người ta quỳ.")], ""),
 ("14-03", "Thảo nghe", 4, "QUAN_VANG", ["TH1"], MS,
  "Thao, wiping the next table, hears every word; she keeps wiping the same spot", [], ""),
 ("14-04", "Lời thanh minh", 8, "BEPQUAN", ["CX1", "TH1"], TWO("CoXuyen", "Thao"),
  "CoXuyen grabs Thao's forearm with both hands; Thao gently frees herself and goes back to the bowls",
  [T("CX1", "Cháu lên tiếng đi chứ! Nó diễn đấy!"), T("TH1", "Người ta ăn phở. Có ăn lời thanh minh đâu cô.")], ""),
 ("14-05", "Hai triệu view", 4, "PHONGTRA_NGAY", ["TR2"], "50mm medium shot on the bed, locked off",
  "Tra lies on her white bed scrolling her phone with one finger, a spoon of ice cream in her other hand; she reads out a number in the same voice gone flat and amused",
  [T("TR2", "Hai triệu view. Thương em quá cơ.")], ""),
 ("14-06", "Cổng trường", 4, "CONGTRUONG", ["CO1"], "35mm medium-wide, locked off",
  "BeCom walks out of the school gate alone with her purple backpack, eyes on the ground", [], ""),
 ("14-07", "Mẹ tớ không làm gì ai", 6, "CONGTRUONG", ["CO1"], "50mm two-shot at the gate, the boy on the left, BeCom on the right, locked off",
  "A curious classmate in a white school shirt walks up beside her; BeCom pauses calmly to answer him firmly",
  [T(BANHOC, "Chuyện trên mạng về mẹ cậu có thật không?"), T("CO1", "Mẹ tớ không làm gì ai cả.")], ""),
 ("14-08", "Cốm bước nhanh", 4, "CONGTRUONG", ["CO1"], "50mm tracking shot beside her",
  "BeCom walks away fast, fists tight on her backpack straps, her chin trembling but held high", [], ""),
 ("14-09", "Mở ngăn tủ", 4, "NHA_TOI", ["TH2"], MS,
  "That evening Thao opens the cabinet drawer to see whether he has paid back the school money", [], "a drawer sliding"),
 ("14-10", "Phong bì lép", 4, "NHA_TOI", ["TH2", "P_PHONGBI"], "65mm close-up on the open drawer, locked off",
  "The white envelope is back in its place under the school papers, but flat and empty; Thao lifts it between two fingers; it weighs nothing", [], ""),
 ("14-11", "Tiền học của con đâu", 6, "NHA_TOI", ["TH2", "PH2", "P_PHONGBI"], "50mm two-shot at the low table, Thao standing on the left, Phong on the sofa on the right, locked off",
  "Thao lays the empty white envelope on the table in front of Phong, who is scrolling on his phone", [T("TH2", "Học phí kỳ này đâu anh?")], ""),
 ("14-12", "Phong im", 6, "NHA_TOI", ["PH2"], CU,
  "Phong looks at the envelope, then at the floor; his thumb stops on the phone; he has no answer", [], ""),
 ("14-13", "Anh đầu tư", 8, "NHA_TOI", ["TH2", "PH2"], TWO("Thao standing", "Phong on the sofa"),
  "Thao asks without raising her voice; Phong cannot look up",
  [T("TH2", "Anh đưa cho cô ấy rồi, đúng không?"), T("PH2", "Anh… anh đầu tư. Rồi anh lấy lại.")], ""),
 ("14-14", "Dắt con đi", 6, "NHA_TOI", ["TH2", "CO2"], "35mm medium-wide toward the stairs, Thao on the left holding BeCom's hand on the right, locked off",
  "Thao takes BeCom's hand and a small overnight bag and leads her down the stairs without looking back; BeCom looks back over her shoulder", [], "footsteps going down the stairs"),
 ("14-15", "Phong ngồi lại", 4, "NHA_TOI", ["PH2", "P_PHONGBI"], "35mm medium-wide from the stairs, locked off",
  "Phong half rises from the sofa, then sinks back; the empty white envelope lies on the table in front of him", [], "a door closing downstairs"),
]),
"15": dict(act=2, ten="Quỳ lần hai", khi="Đêm ấy → sáng hôm sau", noi="Nhà bà Lành · bệnh viện", shots=[
 ("15-01", "Gõ cửa", 4, "NHAME_DEM", ["BL1"], MS,
  "A knock; BaLanh, under the weak yellow bulb, shuffles to the wooden door and opens it", [], "knuckles on a wooden door"),
 ("15-02", "Hai mẹ con ngoài cửa", 4, "NHAME_DEM", ["TH2", "CO2"], "35mm medium-wide from inside toward the open door, BeCom on the left, Thao on the right, locked off",
  "In the doorway stand Thao with an overnight bag and BeCom, half asleep, leaning against her side", [], ""),
 ("15-03", "Con không ở được nữa", 8, "NHAME_DEM", ["BL1", "TH2"], TWO("BaLanh", "Thao"),
  "BaLanh stares from her daughter to the bag; Thao answers with her eyes down",
  [T("BL1", "Nửa đêm… sao lại dắt con về thế này?"), T("TH2", "Con không ở được nữa, mẹ ạ.")], ""),
 ("15-04", "Ôm ngực", 6, "NHAME_DEM", ["BL1"], "50mm medium shot at the door frame, locked off",
  "BaLanh's hand goes to her chest; the colour leaves her face; she reaches for the door frame and slowly sinks to her knees", [], ""),
 ("15-05", "Mẹ ơi", 4, "NHAME_DEM", ["TH2", "BL1"], "35mm medium shot at floor level, BaLanh sinking on the left, Thao catching her from the right, handheld",
  "Thao drops the bag and catches her mother under the arms before she reaches the floor", [T("TH2", "Mẹ! Mẹ ơi!")], "a bag hitting the floor"),
 ("15-06", "Phòng bệnh", 4, "BV", ["BL2"], "35mm medium-wide from the foot of the bed, locked off",
  "Morning in a hospital room: BaLanh lies propped on pillows in a patient gown, an IV line in her forearm, pale but awake", [], ""),
 ("15-07", "Mẹ xin con", 6, "BV", ["BL2", "TH2"], "50mm two-shot at the bedside, BaLanh in bed on the left, Thao seated on the right, locked off",
  "BaLanh grips her daughter's hand in both of hers",
  [T("BL2", "Đừng để con Cốm thiếu bố."), T("BL2", "Mẹ xin con.")], ""),
 ("15-08", "Bàn tay mẹ", 4, "BV", ["TH2", "BL2"], "65mm close-up on their joined hands, BaLanh's hands from the left, Thao's hand from the right, locked off",
  "The old hands clutch the younger one, the jade bangle loose on the thin wrist; Thao's fingers slowly close around them", [], ""),
 ("15-09", "Phong đến", 4, "BV", ["PH2"], "35mm medium-wide toward the doorway, locked off",
  "Phong appears in the doorway, unshaven, his blazer creased, a bag of milk and fruit in his hand, and stops as if afraid to come in", [], ""),
 ("15-10", "Quỳ hai gối", 6, "BV", ["PH2", "BL2"], "35mm medium-wide in strict profile, Phong kneeling at the bedside on the left, BaLanh propped up in the bed on the right, locked off",
  "Phong crosses the room, goes down on both knees on the hospital floor beside the bed and bows his head until it touches the edge of the mattress; BaLanh looks down at him from her pillows", [], "knees on a hard floor"),
 ("15-11", "Con xin mẹ", 6, "BV", ["PH2"], CU,
  "Phong lifts his face; this time the tears are real and he does not wipe them",
  [T("PH2", "Con xin mẹ. Con sai rồi."), T("PH2", "Anh xin em, Thảo ơi.")], ""),
 ("15-12", "Mẹ cho bố về", 4, "BV", ["CO2", "TH2"], "50mm two-shot, BeCom on the left looking up, Thao on the right, locked off",
  "BeCom tugs at the hem of her mother's blouse, looking up at her", [T("CO2", "Mẹ cho bố về đi mẹ.")], ""),
 ("15-13", "Thảo nhắm mắt", 6, "BV", ["TH2"], CUP,
  "Thao looks from her mother to her child to the man on his knees; three pairs of eyes on her; she closes her own", [], ""),
]),
"16": dict(act=2, ten="Lần này thôi nhé", khi="Một tuần sau", noi="Phòng khách · bếp quán · phòng ngủ · phòng Trà", shots=[
 ("16-01", "Điều kiện", 6, "NHA", ["TH2", "PH2"], "50mm two-shot across the low table, Thao on the left, Phong on the right, locked off",
  "Thao sits straight-backed across the low table from him, hands folded; Phong leans forward, eager",
  [T("TH2", "Anh đóng đủ học phí kỳ này."), T("TH2", "Và không gặp cô ấy nữa.")], ""),
 ("16-02", "Gật lia lịa", 6, "NHA", ["PH2"], CU,
  "Phong nods so fast the words tumble over one another", [T("PH2", "Anh hứa. Anh thề. Em bảo gì anh cũng nghe.")], ""),
 ("16-03", "Lần này thôi nhé (2)", 6, "NHA", ["TH2"], "85mm close-up in three-quarter profile, locked off",
  "Thao says it more quietly than the first time, looking at the table, not at him", [T("TH2", "Lần này thôi nhé.")], ""),
 ("16-04", "Phong bì trả lại", 4, "NHA", ["PH2", "P_PHONGBI"], "65mm close-up on the low table, locked off",
  "Phong lays a thin white envelope on the table and pushes it toward her with two fingers", [], ""),
 ("16-05", "Cô mà là mày", 8, "BEPQUAN", ["CX1", "TH1"], TWO("CoXuyen", "Thao"),
  "CoXuyen chops spring onion like an execution; Thao rinses bowls beside her",
  [T("CX1", "Cô mà là mày, lần một cô cho ra đường."), T("TH1", "Cháu còn con Cốm, cô ạ.")], ""),
 ("16-06", "Con Cốm có mắt", 4, "BEPQUAN", ["CX1"], CU,
  "CoXuyen gestures with a wooden spoon and shakes her head", [T("CX1", "Con Cốm nó có mắt đấy.")], ""),
 ("16-07", "Vẫn rót", 4, "NGU_DEM", ["TH2", "P_COC"], "65mm close-up on the bedside table, locked off",
  "Night: Thao sets the glass of warm water on his bedside table as always; her hand rests on the rim a second longer than usual", [], "a glass touching wood"),
 ("16-08", "Quay lưng", 4, "NGU_DEM", ["PH3"], MS,
  "Phong lies with his back to the bedside table, wide awake, staring at his dark phone on the pillow", [], ""),
 ("16-09", "Sáng ra còn nguyên", 6, "NGU_SANG", ["P_COC"], "65mm close-up on the bedside table, locked off",
  "Grey dawn: the glass stands exactly where she left it, full to the same line, the water cold and still; behind it the bed is empty", [], ""),
 ("16-10", "Mình dừng nhé", 4, "QUAN_DEM", ["PH2"], "85mm close-up by the half-raised shutter, locked off",
  "Phong stands by the half-raised shutter at dawn, speaking low into his phone and rubbing his forehead", [T("PH2", "Mình dừng nhé em. Anh xin lỗi.")], ""),
 ("16-11", "Em chúc anh chị", 6, "PHONGTRA", ["TR2"], "85mm close-up, phone at her ear, locked off",
  "Tra answers in her sweetest trembling voice while her eyes stay completely dry and still",
  [T("TR2", "Dạ. Em hiểu ạ. Em chúc anh chị hạnh phúc.")], ""),
 ("16-12", "Chuyển mặt", 6, "PHONGTRA", ["TR2"], CUP,
  "She lowers the phone; in one continuous beat the trembling sweetness drains out of her face and leaves it cold and amused", [], ""),
 ("16-13", "Hiền thế thì em xin", 4, "PHONGTRA", ["TR2"], "50mm medium shot into the round lit mirror of the vanity table, locked off",
  "She meets her own eyes in the lit mirror and speaks in the same voice gone flat and quick", [T("TR2", "Chị hiền thật. Hiền thế thì em xin.")], ""),
]),
# ═════════════════════ PHẦN 3 · LẦN THỨ BA (tháng Mười → tháng Mười Một) ═════════════════════
"17": dict(act=3, ten="Đường tắt", khi="Một tháng sau, tháng Mười", noi="Quán phở", shots=[
 ("17-01", "Một tháng yên", 4, "QUAN_TRUA", ["TH1", "PH2"], "35mm medium-wide across the shop, Phong at the counter on the left, Thao crossing with bowls on the right, locked off",
  "A calm late morning: Thao carries bowls out, Phong works the till; they pass each other with a careful small nod, a married couple being polite", [], ""),
 ("17-02", "Trà quay lại", 4, "QUAN_TRUA", ["TR1", "DT1"], "35mm medium-wide toward the bright doorway, Tra leading on the left, DauTu behind her on the right, locked off",
  "Tra steps in from the street in her white dress, and behind her DauTu in his grey suit with a leather folder; both walk straight to the counter", [], ""),
 ("17-03", "Phong sững", 4, "QUAN_TRUA", ["PH2"], CU,
  "Phong freezes with the till drawer half open", [], ""),
 ("17-04", "Em đến vì anh", 6, "QUAN_TRUA", ["TR1", "PH2"], TWO("Phong behind the counter", "Tra"),
  "Tra lifts both palms as if to show she carries nothing, eyes lowered, voice soft",
  [T("TR1", "Em không đến vì em đâu ạ. Em đến vì anh.")], ""),
 ("17-05", "Chuỗi mười quán", 8, "QUAN_TRUA", ["DT1", "PH2"], "50mm two-shot across the counter, Phong behind the counter on the left, DauTu on the right, locked off",
  "DauTu opens his leather folder on the counter and taps it; Phong leans in",
  [T("DT1", "Chuỗi mười quán. Nước dùng cô đặc đóng gói."), T("DT1", "Anh làm gương mặt thương hiệu.")], ""),
 ("17-06", "Mắt Phong sáng", 4, "QUAN_TRUA", ["PH2"], CUP,
  "Phong's eyes light up; his hand goes to his hair without his noticing", [], ""),
 ("17-07", "Không cần danh phận", 6, "QUAN_TRUA", ["TR1"], "85mm close-up in three-quarter profile, locked off",
  "Tra folds her hands and keeps her eyes modestly lowered",
  [T("TR1", "Em không cần danh phận."), T("TR1", "Em chỉ muốn anh được lớn.")], ""),
 ("17-08", "Thảo ở cửa bếp", 4, "QUAN_TRUA", ["TH1"], MS,
  "Thao has come to the kitchen doorway, wiping her hands on her apron; she has heard all of it", [], ""),
 ("17-09", "Không có đường tắt", 4, "QUAN_TRUA", ["TH1"], CU,
  "Thao says it plainly, the way one states the boiling point of water", [T("TH1", "Nước dùng không có đường tắt.")], ""),
 ("17-10", "Em không nhìn xa", 6, "QUAN_TRUA", ["PH2", "TH1"], OTS("Thao", "Phong"),
  "Phong turns on her, irritated, in front of the guests", [T("PH2", "Em ở mãi trong bếp nên không nhìn xa được.")], ""),
 ("17-11", "Mười hai tiếng ninh xương", 6, "QUAN_TRUA", ["TH1", "PH2"], OTS("Phong", "Thao"),
  "Thao does not raise her voice; she only asks", [T("TH1", "Mười hai tiếng ninh xương. Gói nào thay được?")], ""),
 ("17-12", "Bắt tay", 4, "QUAN_TRUA", ["PH2", "DT1"], "65mm medium close-up on a handshake across the counter, Phong on the left, DauTu on the right, both faces in frame, locked off",
  "Phong grips DauTu's hand and pumps it, grinning; DauTu smiles his salesman's smile", [], ""),
 ("17-13", "Có em lo cho anh", 4, "QUAN_TRUA", ["TR1", "TH1"], TWO("Tra", "Thao"),
  "Tra glides over to Thao and touches her arm with two fingers, smiling up at her", [T("TR1", "Chị yên tâm. Có em lo cho anh ạ.")], ""),
 ("17-14", "Không nhìn vợ", 4, "QUAN_TRUA", ["TH1"], CUP,
  "Thao looks across the room toward her husband, out of frame, waiting for him to meet her eyes; he does not", [], ""),
]),
"18": dict(act=3, ten="Cởi tạp dề", khi="Sáng hôm sau", noi="Bếp quán", shots=[
 ("18-01", "Thợ bếp mới", 4, "BEPQUAN", [], "35mm medium-wide from the back door, locked off",
  "Two young men in white kitchen jackets, their faces turned away, unpack cartons of unmarked foil pouches onto the steel prep table", [], "cartons being torn open"),
 ("18-02", "Em nghỉ đi", 6, "BEPQUAN", ["PH2", "TH1", "P_NOI"], TWO("Phong", "Thao"),
  "Phong speaks briskly, like a manager; Thao stands at the stockpot with the skimmer in her hand",
  [T("PH2", "Em nghỉ ở nhà chăm con đi."), T("PH2", "Bếp để thợ làm.")], ""),
 ("18-03", "Mười hai năm", 4, "BEPQUAN", ["TH1"], CU,
  "Thao looks at him as if she has misheard", [T("TH1", "Bếp này em đứng mười hai năm, anh ạ.")], ""),
 ("18-04", "Thay đổi", 4, "BEPQUAN", ["PH2"], "85mm close-up, slightly low angle, locked off",
  "Phong does not quite look at her", [T("PH2", "Thì giờ thay đổi. Em phải hiểu cho anh.")], ""),
 ("18-05", "Cởi nút", 6, "BEPQUAN", ["PH2", "TH1"], "65mm close-up from behind Thao on the apron knot at the small of her back, locked off",
  "Phong's fingers with the steel watch undo the knot of her apron strings himself; the strings fall loose", [], ""),
 ("18-06", "Nhìn nồi nước", 6, "BEPQUAN", ["TH1", "P_NOI"], "85mm tight close-up on her face, the stockpot steaming out of focus in front of her, locked off",
  "Thao looks at the stockpot as the steam drifts across her face; she does not cry", [], ""),
 ("18-07", "Tắt bếp", 4, "BEPQUAN", ["TH1", "P_NOI"], "65mm close-up on the gas knob under the stockpot, locked off",
  "Thao's hand, the small pale burn scar on her wrist, turns the gas knob; only her hand and forearm are in frame; the blue flame under the stockpot shrinks and goes out", [], "the gas flame dying"),
 ("18-08", "Gấp tạp dề", 6, "BEPQUAN", ["TH1", "P_TAPDE"], MS,
  "Thao lifts the loosened brown apron over her head, folds it carefully in four, lays it on the steel prep table and smooths it once with her palm", [], ""),
 ("18-09", "Đuổi như đuổi người làm", 4, "BEPQUAN", ["CX1"], CU,
  "CoXuyen watches her go, twisting the checked towel in both hands", [T("CX1", "Mười hai năm. Đuổi như đuổi người làm.")], ""),
 ("18-10", "Trà nhặt tạp dề", 4, "BEPQUAN", ["TR1", "P_TAPDE"], MS,
  "Tra slips in through the doorway curtain, sees the folded brown apron on the steel table and picks it up by its neck strap", [], ""),
 ("18-11", "Ướm", 6, "BEPQUAN", ["TR1", "P_TAPDE"], "85mm medium close-up into the dull reflection of a steel splashback, slow push-in",
  "Tra holds the brown apron against her white dress and studies her dull reflection in the steel, turning a little, pleased", [], ""),
 ("18-12", "Hợp với em không", 6, "BEPQUAN", ["TR1", "PH2", "P_TAPDE"], TWO("Tra holding the apron against herself", "Phong"),
  "Tra turns to him with the apron held against her dress like a girl trying on a gown; Phong smiles, uneasy for only a second",
  [T("TR1", "Hợp với em không anh?"), T("PH2", "Em mặc gì cũng đẹp.")], ""),
 ("18-13", "Áo còn ấm", 4, "BEPQUAN", ["CX1"], "50mm medium shot at the sink, locked off",
  "CoXuyen, at the sink, watches the girl in white out of frame and bangs a clean pot down on the drainer", [T("CX1", "Áo người ta còn ấm đã mặc.")], "a pot banging on steel"),
]),
"19": dict(act=3, ten="Nước lọc", khi="Tối hôm ấy", noi="Phòng ngủ · phòng khách", shots=[
 ("19-01", "Vali", 4, "NGU_DEM", ["PH2"], MS,
  "Phong lays shirts into an open black suitcase on the bed, fast, without folding them properly", [], ""),
 ("19-02", "Anh đi đâu", 6, "NGU_DEM", ["TH2", "PH2"], TWO("Thao in the doorway", "Phong at the bed"),
  "Thao stops in the bedroom doorway; Phong keeps packing",
  [T("TH2", "Anh đi đâu?"), T("PH2", "Anh cần thở, Thảo ạ.")], ""),
 ("19-03", "Nước lọc", 6, "NGU_DEM", ["PH2"], CU,
  "Phong straightens up and finally says what he has rehearsed",
  [T("PH2", "Sống với em như uống nước lọc."), T("PH2", "Không sai, nhưng nhạt. Anh ngạt.")], ""),
 ("19-04", "Thảo nghe", 6, "NGU_DEM", ["TH2"], CUP,
  "The words land; Thao does not flinch; only her eyes fill, slowly", [], ""),
 ("19-05", "Có đêm nào anh khát", 6, "NGU_DEM", ["TH2"], "85mm close-up in three-quarter profile, locked off",
  "Thao answers in the same quiet voice as always, looking at the bedside table",
  [T("TH2", "Mười hai năm anh uống nước em rót."), T("TH2", "Có đêm nào anh khát đâu.")], ""),
 ("19-06", "Kéo khóa", 4, "NGU_DEM", ["PH2"], "65mm close-up on the suitcase, locked off",
  "He zips the black suitcase shut in one hard pull", [], "a long zip"),
 ("19-07", "Tại anh", 4, "NGU_DEM", ["PH2", "TH2"], OTS("Thao", "Phong"),
  "Phong lifts the suitcase off the bed and says it to a point just beside her face", [T("PH2", "Anh xin lỗi. Tại anh, không phải tại em.")], ""),
 ("19-08", "Cốm trên cầu thang", 6, "NHA_TOI", ["CO2"], "35mm medium-wide from below the stairs, locked off",
  "BeCom stands on the stairs with both arms wrapped around the iron banister, watching", [], ""),
 ("19-09", "Bố hứa rồi bố quên", 6, "NHA_TOI", ["PH2", "CO2"], "35mm medium-wide at the foot of the stairs, Phong with the suitcase on the left, BeCom on the stairs on the right, locked off",
  "Phong stops at the foot of the stairs and opens his arms a little; BeCom does not come down; he lowers them",
  [T("CO2", "Bố lại hứa rồi bố quên.")], ""),
 ("19-10", "Cửa đóng", 4, "NHA_TOI", [], "50mm medium shot down the dark stairwell, locked off",
  "The front door at the bottom of the stairs clicks shut; the light from the street disappears from the steps", [], "a door closing, suitcase wheels fading on the pavement"),
 ("19-11", "Rót theo thói quen", 4, "NGU_DEM", ["TH2", "P_COC"], HANDS,
  "By habit Thao pours warm water from the kettle into the glass on its small white saucer", [], "water pouring into a glass"),
 ("19-12", "Chiếc gối trống", 6, "NGU_DEM", ["TH2", "P_COC"], "35mm medium-wide from the foot of the bed, locked off",
  "She carries the glass to his side of the bed and stops: the pillow is smooth and empty, the wardrobe door hangs open on bare hangers; she stands holding the glass", [], ""),
 ("19-13", "Vẫn đặt xuống", 6, "NGU_DEM", ["TH2", "P_COC"], "65mm medium close-up at the bedside table, locked off",
  "After a long moment she sets the glass down on his bedside table anyway and sits on the edge of the bed beside it", [], "a glass touching wood"),
]),
"20": dict(act=3, ten="Bà chủ nhỏ", khi="Mấy hôm sau", noi="Quán phở · bếp quán", shots=[
 ("20-01", "Bật đèn tròn", 4, "QUAN_TRUA", ["TR3", "P_CHANMAY"], MS,
  "Tra, in pastel pink with the worn brown apron tied over it, switches on the ring light at the counter and checks her lipstick in the back of a spoon", [], "a soft click"),
 ("20-02", "Bí quyết gia truyền", 4, "QUAN_TRUA", ["TR3", "P_CHANMAY"], "85mm close-up, the ring light reflected in her eyes, locked off",
  "Tra pats the bib of the apron proudly for her phone", [T("TR3", "Bí quyết gia truyền của nhà em đấy ạ.")], ""),
 ("20-03", "Bằng cả trái tim", 4, "QUAN_TRUA", ["PH2", "TR3"], TWO("Phong", "Tra"),
  "Phong stands at her side inside the frame of her live, an arm almost around her, smiling like a man on a poster", [T("PH2", "Nhà mình nấu bằng cả trái tim.")], ""),
 ("20-04", "Gói nước dùng", 4, "BEPQUAN", [], "Macro insert over a pot of boiling water, locked off",
  "A young cook's hands tear open an unmarked foil pouch and squeeze brown concentrate into a pot of boiling water", [], "foil tearing"),
 ("20-05", "Bác khách quen nếm", 6, "QUAN_TRUA", ["BK1"], "65mm medium close-up at his table, locked off",
  "BacKhach lifts a spoon of broth, tastes and stops; his eyebrows draw together; he tastes again to be sure", [], ""),
 ("20-06", "Không phải nước của cô Thảo", 6, "QUAN_TRUA", ["BK1"], "50mm medium shot at his table, locked off",
  "BacKhach lays his chopsticks across the full bowl, leaves a folded note under the saucer and gets to his feet",
  [T("BK1", "Không phải nước của cô Thảo.")], ""),
 ("20-07", "Cô Xuyến cởi tạp dề", 4, "QUAN_TRUA", ["CX1"], MS,
  "CoXuyen, who has watched the old man leave, unties her own navy apron and bunches it in her fist", [], ""),
 ("20-08", "Thảo thật, thảo mai", 6, "QUAN_TRUA", ["CX1", "PH2"], TWO("Phong behind the counter", "CoXuyen"),
  "CoXuyen plants herself in front of the counter and holds up one finger, then a second",
  [T("CX1", "Nhà này có một người thảo thật,"), T("CX1", "với một người thảo mai.")], ""),
 ("20-09", "Giữ nhầm người", 6, "QUAN_TRUA", ["CX1"], CU,
  "CoXuyen looks him straight in the eye",
  [T("CX1", "Anh giữ nhầm người rồi."), T("CX1", "Phở này tôi không dám bưng.")], ""),
 ("20-10", "Bỏ về", 4, "QUAN_TRUA", ["CX1", "PH2"], "35mm medium-wide toward the street door, Phong behind the counter on the left, CoXuyen striding out on the right, locked off",
  "CoXuyen drops her navy apron on the counter in front of him, flips the checked towel back over her shoulder and walks out into the street", [], ""),
 ("20-11", "Thả tim", 4, "QUAN_TRUA", ["TR3", "P_CHANMAY"], "85mm close-up in profile toward the ring light, locked off",
  "Tra keeps smiling into the ring light as if nothing had happened, her eyes flicking sideways once",
  [T("TR3", "Cả nhà thả tim cho quán em nhé!")], ""),
 ("20-12", "Tắt live", 4, "QUAN_TRUA", ["TR3", "P_CHANMAY"], "65mm close-up on her hand at the tripod, locked off",
  "Her finger taps the phone in its clamp; the ring light goes dark", [], "a soft click"),
 ("20-13", "Hôi mùi hành", 6, "QUAN_TRUA", ["TR3"], MS,
  "The second the light dies her smile drops; she unties the brown apron, holds it away from her body between two fingertips and flicks it onto the counter, speaking in the same voice gone flat",
  [T("TR3", "Hôi mùi hành.")], ""),
 ("20-14", "Tạp dề trên quầy", 4, "QUAN_TRUA", ["P_TAPDE", "P_CHANMAY_TRONG"], "65mm close-up on the counter, locked off",
  "The worn brown apron lies crumpled on the counter beside the dark ring light", [], ""),
]),
"21": dict(act=3, ten="Mùi bệnh viện", khi="Đêm → hôm sau", noi="Phòng Trà · quán phở · bệnh viện", shots=[
 ("21-01", "Khát", 4, "PHONGTRA", ["PH3"], MS,
  "Deep night in the studio apartment: Phong wakes on the white bed, throat dry, and gropes toward the bedside shelf without opening his eyes", [], ""),
 ("21-02", "Ly trà nguội", 6, "PHONGTRA", ["PH3", "P_LYTRA"], "Macro insert on the white bedside shelf, shallow focus, locked off",
  "Phong's groping hand finds only a glass teacup of cold dark tea with a pink lipstick print on the rim; the hand stops, and slowly withdraws", [], ""),
 ("21-03", "Trà ngủ quay lưng", 4, "PHONGTRA", ["TR2", "PH3"], "35mm medium-wide from the foot of the bed, Phong sitting on the left edge, Tra asleep on the right side with her back turned, locked off",
  "Tra sleeps on the far side of the bed in her silk pyjamas with her back turned; Phong sits up alone on the near edge in the cold light of a charging phone", [], ""),
 ("21-04", "Nhớ cốc nước", 4, "PHONGTRA", ["PH3"], CUP,
  "Phong stares at the empty bedside shelf; for the first time something like homesickness crosses his face", [], ""),
 ("21-05", "Đau gập người", 6, "QUAN_VANG", ["PH2"], "50mm medium shot at the counter, locked off",
  "Next day, behind the counter of the half-empty shop, Phong suddenly doubles over, one hand clamped to his stomach, the other gripping the counter edge; he slides down out of sight", [], "a stool scraping"),
 ("21-06", "Phòng bệnh", 4, "BV", ["PH4"], "35mm medium-wide from the foot of the bed, locked off",
  "Phong lies in a hospital bed in patient pyjamas, grey-faced, an IV line taped to his hand", [], ""),
 ("21-07", "Trà ở cửa", 4, "BV", ["TR1"], "50mm medium shot of the doorway, locked off",
  "Tra stands in the doorway of the room and comes no further, a folded white handkerchief held just under her nose", [], ""),
 ("21-08", "Dị ứng mùi bệnh viện", 6, "BV", ["TR1"], CU,
  "She lowers the handkerchief just enough to speak, wrinkling her nose prettily",
  [T("TR1", "Em dị ứng mùi bệnh viện ạ."), T("TR1", "Em còn lịch quay. Anh cố nhé.")], ""),
 ("21-09", "Với tay", 4, "BV", ["PH4"], "85mm close-up from the side of the pillow, locked off",
  "Phong lifts the hand with the IV toward the doorway, then lets it fall back on the sheet", [], ""),
 ("21-10", "Mai em gọi", 6, "BV", ["PH4", "TR1"], "35mm medium-wide, Phong in the bed on the left, Tra in the doorway on the right, locked off",
  "Phong pleads from the pillow; Tra pauses in the doorway, turning her face clearly toward him and the camera as she answers",
  [T("PH4", "Em ở lại với anh một lát."), T("TR1", "Mai em gọi anh ạ.")], ""),
 ("21-11", "Tiếng gót giày", 4, "BV", [], "50mm low shot along the corridor floor from the doorway, locked off",
  "A pair of white low-heeled sandals walks quickly away down the hospital corridor and turns the corner", [], "heels clicking away"),
 ("21-12", "Một mình", 6, "BV", ["PH4"], "35mm medium-wide across two beds, locked off",
  "Phong lies alone, staring at the ceiling; at the next bed, soft in the foreground, a family feeds their patient spoon by spoon", [], ""),
 ("21-13", "Cặp lồng", 4, "BV", ["TH2", "P_CAPLONG"], "65mm close-up on the steel bedside cabinet, locked off",
  "A stainless-steel lunch carrier is set down on the bedside cabinet by Thao's hand, the small pale burn scar on her wrist; only her hand and forearm are in frame", [], "steel touching steel"),
 ("21-14", "Thảo", 6, "BV", ["PH4", "TH2", "P_CAPLONG"], "50mm two-shot, Phong on the pillow on the left, Thao standing at the cabinet on the right, locked off",
  "Phong turns his head on the pillow and sees his wife standing there, unscrewing the lid of the lunch carrier, not looking at him", [], ""),
]),
"22": dict(act=3, ten="Nghĩa", khi="Mấy ngày sau đó", noi="Bệnh viện", shots=[
 ("22-01", "Bón cháo", 6, "BV", ["TH2", "PH4"], "50mm two-shot at the bedside, Phong propped up on the left, Thao seated on the right, locked off",
  "Thao blows on a spoonful of rice porridge and feeds it to him; he swallows, watching her face; she watches the spoon", [], ""),
 ("22-02", "Lau mặt", 4, "BV", ["TH2", "PH4"], "85mm close-up, Phong's face on the left and Thao's hand from the right, locked off",
  "Thao wipes Phong's forehead and unshaven jaw with a warm damp cloth, efficient and gentle, the way one cares for a patient", [], ""),
 ("22-03", "Sao em còn đến", 4, "BV", ["PH4"], CU,
  "Phong's eyes fill", [T("PH4", "Sao em còn đến?")], ""),
 ("22-04", "Bố của Cốm", 4, "BV", ["TH2"], "85mm close-up in three-quarter profile, locked off",
  "Thao answers while wringing out the cloth over a basin, not unkindly and not warmly", [T("TH2", "Anh là bố của Cốm.")], ""),
 ("22-05", "Chỉ thế thôi à", 6, "BV", ["PH4", "TH2"], OTS("Thao", "Phong"),
  "Phong searches her face for more; Thao, seen over her shoulder, lifts the spoon again",
  [T("PH4", "Chỉ thế thôi à?")], ""),
 ("22-06", "Ăn cho nóng", 4, "BV", ["TH2", "PH4"], OTS("Phong", "Thao"),
  "Thao holds the spoon steady in front of him", [T("TH2", "Anh ăn hết đi cho nóng.")], ""),
 ("22-07", "Người nhà", 6, "BV", ["TH2"], "50mm two-shot at the foot of the bed, the nurse on the left with a clipboard, Thao on the right, locked off",
  "A nurse stops at the foot of the bed with a clipboard; Thao hesitates over one word",
  [T(YTA, "Chị là người nhà anh ấy à?"), T("TH2", "Vâng. Tôi là… vợ.")], ""),
 ("22-08", "Cốm đến", 4, "BV", ["CO1"], "50mm medium shot at the foot of the bed, locked off",
  "BeCom comes in after school with her purple backpack, stops at the foot of the bed and studies her father gravely", [], ""),
 ("22-09", "Bố đau không", 6, "BV", ["CO1", "PH4"], "50mm two-shot, BeCom standing on the left, Phong on the pillow on the right, locked off",
  "BeCom asks it like a doctor; Phong tries to smile",
  [T("CO1", "Bố đau không?"), T("PH4", "Bố đau. Bố đáng bị đau.")], ""),
 ("22-10", "Ngủ gục", 6, "BV_DEM", ["CO1", "PH4"], "50mm medium shot at mattress height, BeCom asleep on the left, Phong in bed on the right, locked off",
  "Night: BeCom has fallen asleep sitting on a stool with her head on the edge of the mattress, her small hand wrapped around one of her father's fingers", [], ""),
 ("22-11", "Đắp chăn cho con", 4, "BV_DEM", ["TH2", "CO1"], "50mm medium shot, BeCom asleep on the left, Thao leaning in from the right, locked off",
  "Thao spreads a thin hospital blanket over her sleeping daughter's shoulders", [], ""),
 ("22-12", "Phong nhìn hai mẹ con", 6, "BV_DEM", ["PH4"], CUP,
  "Phong watches the two of them in the dim blue light; his face crumples without a sound", [], ""),
 ("22-13", "Không ai gọi", 4, "BV_DEM", ["PH4"], "65mm close-up on the phone in his hand, seen edge-on, locked off",
  "He wakes his phone with his thumb; its glow shows him nothing new; he lets it sink face down on the sheet", [], ""),
 ("22-14", "Anh ngủ đi", 6, "BV_DEM", ["PH4", "TH2"], "50mm two-shot in the dim night light, Phong on the pillow on the left, Thao on a stool on the right, locked off",
  "Phong whispers so as not to wake the child; Thao pulls his blanket straight",
  [T("PH4", "Anh cảm ơn em, Thảo ạ."), T("TH2", "Anh ngủ đi.")], ""),
]),
"23": dict(act=3, ten="Quỳ lần ba", khi="Ba giờ sáng, đêm đầu tiên sau khi ra viện", noi="Bếp quán · phòng khách · nhà bà Lành", shots=[
 ("23-01", "Nồi nhỏ", 4, "BEPQUAN_3H", ["TH2", "P_NOI"], MS,
  "Three in the morning: the big stockpot stands cold and empty; beside it Thao simmers one small pot of broth, just enough for a child's breakfast", [], ""),
 ("23-02", "Nêm", 4, "BEPQUAN_3H", ["TH2"], CU,
  "She tastes from a spoon and, for the first time in weeks, almost smiles at the taste", [], ""),
 ("23-03", "Tiếng động", 4, "BEPQUAN_3H", ["TH2"], "50mm medium shot from the doorway side, locked off",
  "A sound behind her; she turns from the stove", [], "cloth brushing a door frame"),
 ("23-04", "Quỳ ở cửa bếp", 6, "BEPQUAN_3H", ["PH5", "TH2"], KNEEL("Phong", "Thao"),
  "Phong, just out of hospital, thin and unshaven in a creased jacket, is on both knees on the tiled floor in the kitchen doorway, hands flat on his thighs, head bowed", [], ""),
 ("23-05", "Thề trên đầu con", 4, "BEPQUAN_3H", ["PH5"], "85mm close-up from a standing eye line looking down at him, locked off",
  "Phong raises a gaunt face", [T("PH5", "Lần cuối. Anh thề trên đầu con.")], ""),
 ("23-06", "Ai thương anh", 6, "BEPQUAN_3H", ["PH5", "TH2"], OTS("Thao", "Phong"),
  "Still on his knees, Phong looks up at her past her shoulder", [T("PH5", "Nằm viện anh mới biết ai thương anh.")], ""),
 ("23-07", "Nhìn rất lâu", 8, "BEPQUAN_3H", ["TH2"], CUP,
  "Thao looks down at him for a very long time; the small pot ticks behind her; nothing in her face moves", [], ""),
 ("23-08", "Tắt bếp nhỏ", 4, "BEPQUAN_3H", ["TH2"], "65mm close-up on the gas knob, locked off",
  "She turns away from him and switches off the flame under the small pot", [], "the gas flame dying"),
 ("23-09", "Lần này thôi nhé (3)", 6, "BEPQUAN_3H", ["TH2"], "85mm close-up in profile facing the stove, locked off",
  "She says it to the stove, not to him", [T("TH2", "Lần này thôi nhé.")], ""),
 ("23-10", "Phong gục đầu", 4, "BEPQUAN_3H", ["PH5"], MS,
  "Phong's shoulders drop with relief; he presses his forehead against the door frame", [], ""),
 ("23-11", "Bố về hẳn chưa", 6, "NHA", ["CO1", "PH5"], "50mm two-shot across the low table, BeCom on the left with a small bowl, Phong on the right, locked off",
  "Morning: BeCom eats a small bowl of phở before school; her father sits opposite, watching her eat as if it were a miracle, and holds out his little finger",
  [T("CO1", "Bố về hẳn chưa?"), T("PH5", "Về hẳn. Bố hứa.")], ""),
 ("23-12", "Không ngoéo tay", 4, "NHA", ["CO1"], "50mm medium shot at table height, locked off",
  "BeCom looks at the little finger he is holding out, then picks up her spoon again without hooking it", [], ""),
 ("23-13", "Nhịn là nó về", 6, "NHAME", ["BL1", "TH2"], TWO("BaLanh", "Thao"),
  "BaLanh, home from hospital, nods over her tea with quiet satisfaction; Thao answers without any",
  [T("BL1", "Thấy chưa. Nhịn là nó về."), T("TH2", "Vâng. Nó về rồi, mẹ ạ.")], ""),
 ("23-14", "Cái muôi trên vách", 4, "NHAME", ["TH2", "P_MUOI"], "85mm close-up on Thao, the old ladle on its nail soft in the foreground, slow push-in",
  "Thao's eyes rest on the old ladle hanging on its nail; she does not look relieved", [], ""),
]),
# ═════════════════════════ PHẦN 4 · LẦN THỨ TƯ (tháng Chạp) ═════════════════════════
"24": dict(act=4, grade="Grade: soft warm tones, a fragile calm before winter.", ten="Hai tuần yên", khi="Tháng Chạp, hai tuần sau", noi="Bếp quán · quán phở · cổng trường · phòng ngủ · phòng Trà", shots=[
 ("24-01", "Thảo lại đứng bếp", 4, "BEPQUAN", ["TH1", "P_NOI"], MS,
  "Thao is back at the big stockpot in her brown apron, ladling; steam fills the kitchen again", [], ""),
 ("24-02", "Cô về vì cháu", 6, "BEPQUAN", ["CX2", "TH1"], TWO("CoXuyen", "Thao"),
  "CoXuyen ties on her apron over a padded vest and jabs a thumb toward the dining room; Thao smiles for real",
  [T("CX2", "Cô về vì cháu. Không phải vì nó."), T("TH1", "Cháu biết. Cháu cảm ơn cô.")], ""),
 ("24-03", "Nước của cô Thảo", 6, "QUAN_SANG", ["BK1"], "65mm medium close-up at his table, locked off",
  "BacKhach, back at his usual table, tastes one spoonful, closes his eyes and nods slowly",
  [T("BK1", "Đây mới là nước của cô Thảo.")], ""),
 ("24-04", "Đưa con đi học", 4, "CONGTRUONG", ["PH6", "CO1"], "35mm medium-wide tracking behind them toward the gate",
  "Phong walks BeCom to the school gate carrying her purple backpack on one shoulder; she lets him", [], ""),
 ("24-05", "Bốn rưỡi", 6, "CONGTRUONG", ["CO1", "PH6"], "50mm two-shot at the gate, BeCom on the left, Phong crouching on the right, locked off",
  "At the gate BeCom takes her backpack and looks at him carefully; Phong crouches to her height",
  [T("CO1", "Chiều bố đón con nhé."), T("PH6", "Bốn rưỡi. Bố đứng đúng chỗ này.")], ""),
 ("24-06", "Uống cạn", 6, "NGU_DEM", ["PH3", "P_COC"], MS,
  "At night Phong sits on the edge of the bed and drinks the whole glass of warm water in one go, then looks at the empty glass as if seeing it for the first time", [], ""),
 ("24-07", "Nước lọc thôi mà", 6, "NGU_DEM", ["PH3", "TH2", "P_COC"], "50mm two-shot across the bed, Phong on the left with the empty glass, Thao on the right, locked off",
  "Phong turns the empty glass in his fingers; Thao, folding a blanket, answers lightly",
  [T("PH3", "Nước em rót… ngon thật."), T("TH2", "Nước lọc thôi mà anh.")], ""),
 ("24-08", "Tắt đèn", 6, "NGU_DEM", ["TH2", "PH3"], "35mm medium-wide from the foot of the bed, Phong on the left, Thao on the right, locked off",
  "Thao switches off the bedside lamp; in the dark she lies down and, for the first time in months, rests her hand lightly on Phong's arm; he covers it with his own", [], "a lamp switch"),
 ("24-09", "Trước gương", 4, "PHONGTRA", ["TR2"], "50mm medium shot at the vanity table, locked off",
  "Tra sits at her round lit mirror in silk pyjamas, a tissue box at her elbow, studying her own face like a tool", [], ""),
 ("24-10", "Tập khóc", 8, "PHONGTRA", ["TR2"], "85mm close-up into the lit mirror, slow push-in",
  "She holds her eyes wide without blinking until they glisten; one tear gathers and rolls exactly over the beauty mark under her right eye; she checks the effect, dabs it away with a tissue and does it again", [], ""),
 ("24-11", "Tập giọng", 6, "PHONGTRA", ["TR2"], "65mm medium close-up into the lit mirror, locked off",
  "Tra holds her phone with its screen turned away and rehearses her opening to the mirror twice, the second time with a perfect little break in her voice; then she taps once",
  [T("TR2", "Anh ơi."), T("TR2", "Anh ơi… em xin lỗi.")], ""),
 ("24-12", "Họ chỉ ký nếu", 8, "PHONGTRA", ["TR2"], "85mm close-up in three-quarter profile, phone at her ear, locked off",
  "Her voice trembles beautifully; her face in the mirror behind her stays perfectly calm",
  [T("TR2", "Anh ơi. Họ chỉ ký nếu có em với anh."), T("TR2", "Ký xong em đi. Em không cần gì cả.")], ""),
 ("24-13", "Phong nghe máy", 6, "QUAN_DEM", ["PH6"], CUP,
  "Phong stands alone in the dark closed shop with the phone at his ear; he should hang up; he does not", [], ""),
 ("24-14", "Một lần thôi", 4, "QUAN_DEM", ["PH6"], "85mm close-up in profile against the half-lowered shutter, locked off",
  "He closes his eyes and gives in, using his wife's words without hearing them", [T("PH6", "Một lần thôi nhé. Ký xong là thôi.")], ""),
]),
"25": dict(act=4, ten="Câu hỏi của Cốm", khi="Một tối, mấy hôm sau", noi="Phòng khách · phòng ngủ", shots=[
 ("25-01", "Ba cái bát", 4, "NHA_TOI", ["TH2"], MW,
  "Thao sets three bowls on the low dining table and glances at the dark stairwell; the third place stays empty", [], ""),
 ("25-02", "Búp bê quỳ", 4, "NHA_TOI", ["CO2", "P_BUPBE"], "50mm medium shot at floor level, locked off",
  "On the woven mat BeCom plays with two cloth dolls: she bends the boy doll down onto its knees in front of the girl doll", [], ""),
 ("25-03", "Búp bê nói", 6, "NHA_TOI", ["CO2", "P_BUPBE"], "65mm medium close-up at floor level, locked off",
  "She wiggles the girl doll as it speaks, copying her mother's tired voice exactly", [T("CO2", "Lần này thôi nhé.")], ""),
 ("25-04", "Thảo nghe", 4, "NHA_TOI", ["TH2"], CU,
  "Thao, ladling soup at the low table, goes completely still", [], ""),
 ("25-05", "Về muộn", 4, "NHA_TOI", ["PH2"], "35mm medium-wide at the top of the stairs, locked off",
  "Phong comes up the stairs late, in the navy blazer again, loosening his collar and avoiding the table", [], "slow footsteps on the stairs"),
 ("25-06", "Mùi trà nhài", 6, "NHA_TOI", ["PH2", "TH2"], TWO("Phong", "Thao"),
  "Phong waves the dinner away; Thao, close enough to catch the scent on him, says it without anger",
  [T("PH2", "Anh ăn rồi. Anh đi bàn việc."), T("TH2", "Áo anh thơm mùi trà nhài.")], ""),
 ("25-07", "Em lại nghĩ nhiều", 4, "NHA_TOI", ["PH2"], "85mm close-up as he passes the camera, locked off",
  "He goes past her toward the bedroom without stopping", [T("PH2", "Em lại nghĩ nhiều rồi.")], ""),
 ("25-08", "Con cũng nói thế hả mẹ", 8, "NHA_TOI", ["CO2", "TH2", "P_BUPBE"], "50mm two-shot at floor level, BeCom on the mat on the left looking up, Thao at the low table on the right, locked off",
  "BeCom looks up from the dolls in her lap, simply wanting to know",
  [T("CO2", "Mẹ ơi. Sau này chồng con có cô khác,"), T("CO2", "con cũng nói thế hả mẹ?")], ""),
 ("25-09", "Cái muôi rơi", 4, "NHA_TOI", ["TH2"], "65mm close-up on the tiled floor beside the low table, locked off",
  "A soup ladle slips from Thao's fingers, only her hand in frame, and clatters onto the tiles, spinning once before it lies still", [], "a ladle clattering on tiles"),
 ("25-10", "Thảo nhìn con", 8, "NHA_TOI", ["TH2"], CUP,
  "Thao stares at her daughter; the question goes through her like cold water; no answer comes", [], ""),
 ("25-11", "Cốm chờ", 4, "NHA_TOI", ["CO2", "P_BUPBE"], "50mm medium shot at her eye level, locked off",
  "BeCom waits for the answer with the two dolls in her lap, calm and patient", [], ""),
 ("25-12", "Con không được nói thế", 6, "NHA_TOI", ["TH2", "CO2", "P_BUPBE"], "50mm two-shot at the child's eye level, Thao kneeling on the left, BeCom on the right, locked off",
  "Thao kneels down to her daughter's height and gently takes the girl doll out of her hand",
  [T("TH2", "Không. Con không được nói thế.")], ""),
 ("25-13", "Đầu giường trống", 6, "NGU_DEM", [], "65mm close-up on the bedside table, locked off",
  "Night: the bedside table on his side is bare, no saucer and no glass, only a pale ring mark on the wood where a glass has stood for twelve years", [], ""),
 ("25-14", "Không nhận ra", 6, "NGU_DEM", ["PH3", "TH2"], "35mm medium-wide from the foot of the bed, Phong asleep on the left, Thao lying awake on the right, locked off",
  "Phong drops onto the bed, pulls up the blanket and falls asleep at once without a glance at the table; Thao lies on her side with her eyes open in the dark", [], ""),
]),
"26": dict(act=4, ten="Mẹ sai rồi", khi="Sáng hôm sau", noi="Nhà bà Lành", shots=[
 ("26-01", "Thảo đến", 4, "NHAME", ["TH2"], "35mm medium-wide from inside toward the open door, locked off",
  "Thao stands in her mother's doorway in the grey morning light, dry-eyed, straighter than she has ever stood", [], ""),
 ("26-02", "Con không nhịn nữa", 4, "NHAME", ["TH2"], CU,
  "Thao says it at once, before she can lose it", [T("TH2", "Mẹ. Con không nhịn nữa.")], ""),
 ("26-03", "Bà im", 6, "NHAME", ["BL1"], CUP,
  "BaLanh, shelling beans at the small table, stops; she does not look up; one bean drops from her fingers into the bowl", [], "a bean dropping into a tin bowl"),
 ("26-04", "Con Cốm hỏi con", 8, "NHAME", ["TH2", "BL1"], TWO("BaLanh at the table", "Thao standing"),
  "Thao comes to the table and tells her; BaLanh's hands lie still among the beans",
  [T("TH2", "Con Cốm hỏi con, mẹ ạ."), T("TH2", "Sau này chồng nó thế, nó có phải tha không.")], ""),
 ("26-05", "Nhìn bàn thờ", 6, "NHAME", ["BL1"], "50mm medium shot from the side, the altar shelf soft above her, locked off",
  "BaLanh slowly raises her eyes to the altar shelf with its incense bowl and no portrait; her chin trembles", [], ""),
 ("26-06", "Bốn mươi năm", 6, "NHAME", ["BL1"], CU,
  "BaLanh speaks to the altar, not to her daughter",
  [T("BL1", "Mẹ nhịn bốn mươi năm."), T("BL1", "Mẹ tưởng mẹ giữ nhà.")], ""),
 ("26-07", "Dạy con chịu đau", 4, "NHAME", ["BL1", "TH2"], OTS("Thao", "BaLanh"),
  "Now she turns and looks at her daughter", [T("BL1", "Hóa ra mẹ chỉ dạy con chịu đau.")], ""),
 ("26-08", "Thảo khóc", 6, "NHAME", ["TH2"], CUP,
  "Only now do Thao's eyes overflow; she has waited her whole life to hear it", [], ""),
 ("26-09", "Gỡ muôi", 4, "NHAME", ["BL1", "P_MUOI"], "65mm close-up on the nail in the wall, locked off",
  "BaLanh's old hand with the jade bangle lifts the wooden-handled ladle off its nail by the loop of red string", [], ""),
 ("26-10", "Đặt vào tay con", 6, "NHAME", ["BL1", "TH2", "P_MUOI"], "65mm close-up on both pairs of hands, BaLanh's hands from the left, Thao's hands from the right, locked off",
  "BaLanh lays the ladle across her daughter's open palms and closes the younger fingers around the worn handle with her own", [], ""),
 ("26-11", "Mẹ sai rồi", 6, "NHAME", ["BL1"], "85mm close-up, slightly low angle, locked off",
  "BaLanh says the three words she has never said in her life",
  [T("BL1", "Mẹ sai rồi."), T("BL1", "Về đây với mẹ.")], ""),
 ("26-12", "Hai mẹ con", 6, "NHAME", ["TH2", "BL1", "P_MUOI"], "35mm medium-wide, BaLanh standing on the left, Thao one step away on the right, locked off",
  "Thao stands one step from her mother with the ladle held against her chest, head bowed; BaLanh reaches up and strokes her daughter's hair once, awkwardly, as if for the first time; their bodies do not touch", [], ""),
 ("26-13", "Nước dùng của nhà mình", 6, "NHAME", ["BL1", "TH2"], TWO("BaLanh", "Thao"),
  "BaLanh wipes her eyes with her sleeve and becomes practical; Thao nods",
  [T("BL1", "Nước dùng ấy là của nhà mình. Mang về."), T("TH2", "Vâng.")], ""),
]),
"27": dict(act=4, ten="Tờ đơn", khi="Sáng ngày khai trương", noi="Quán phở · bếp quán", shots=[
 ("27-01", "Trang hoàng", 4, "QUAN_MOI", ["P_CHANMAY"], WIDE,
  "The shop dressed for a launch: a red ribbon across the doorway, gold and white balloons, a ring light on its tripod, flower stands with blank ribbons", [], ""),
 ("27-02", "Váy đỏ", 6, "QUAN_MOI", ["TR4"], "50mm medium shot by the counter, slow push-in",
  "Tra turns from a mirror by the counter in a fitted bright-red dress and red lipstick; for the first time she is not in white; she smooths the dress over her hips, radiant", [], ""),
 ("27-03", "Ngày của anh", 4, "QUAN_MOI", ["TR4", "PH2"], TWO("Phong by the counter", "Tra"),
  "Tra brushes an invisible thread off his blazer lapel", [T("TR4", "Hôm nay là ngày của anh đấy ạ.")], ""),
 ("27-04", "Thảo đến", 4, "QUAN_MOI", ["TH3", "P_PHONGBI"], "35mm medium-wide toward the doorway under the red ribbon, locked off",
  "Thao stands in the doorway under the red ribbon in a plain white shirt and black trousers, no apron, a white envelope in her hand", [], ""),
 ("27-05", "Vào bếp với em", 4, "QUAN_MOI", ["TH3", "PH2"], OTS("Phong", "Thao"),
  "Thao speaks to her husband only, as if the woman in red were not there", [T("TH3", "Anh vào bếp với em một lát.")], ""),
 ("27-06", "Phong bì trên bàn thép", 6, "BEPQUAN", ["TH3", "PH2", "P_PHONGBI"], "65mm close-up on the steel prep table between them, Phong's hands on the left, Thao's hands on the right, locked off",
  "Thao lays the white envelope on the steel prep table, exactly where she once laid her folded apron, and slides it toward him", [], ""),
 ("27-07", "Em ký rồi", 4, "BEPQUAN", ["TH3"], CU,
  "Thao says it in the same quiet voice she uses for everything", [T("TH3", "Đơn ly hôn. Em ký rồi.")], ""),
 ("27-08", "Phong mở", 4, "BEPQUAN", ["PH2", "P_PHONGBI"], "85mm close-up over the sheet of paper in his hands, the page seen only from behind, locked off",
  "Phong pulls a folded sheet out of the envelope, reads down to the bottom, and the colour leaves his face", [], "paper unfolding"),
 ("27-09", "Em chỉ xin con", 6, "BEPQUAN", ["TH3", "PH2"], OTS("Phong", "Thao"),
  "Thao has thought about every word",
  [T("TH3", "Quán em để lại."), T("TH3", "Em chỉ xin con.")], ""),
 ("27-10", "Hôm nào cũng thế", 6, "BEPQUAN", ["PH2", "TH3"], TWO("Phong", "Thao"),
  "Phong glances toward the dining room, lowering his voice; Thao almost smiles",
  [T("PH2", "Em đừng làm thế hôm nay."), T("TH3", "Hôm nào thì cũng thế thôi anh.")], ""),
 ("27-11", "Trà bước vào", 4, "BEPQUAN", ["TR4"], "50mm medium shot at the doorway curtain, locked off",
  "Tra slips through the curtain in her red dress; in the space of one step her eyes go from sharp to brimming", [], ""),
 ("27-12", "Em xin lỗi chị", 4, "BEPQUAN", ["TR4", "TH3"], TWO("Tra", "Thao"),
  "Tra presses a hand to her chest, a tear already on its way", [T("TR4", "Chị ơi, em xin lỗi chị ạ…")], ""),
 ("27-13", "Thứ chị không giữ nữa", 6, "BEPQUAN", ["TH3"], "85mm close-up, slightly low angle, locked off",
  "Thao looks at her calmly, without hatred",
  [T("TH3", "Em không có lỗi với chị."), T("TH3", "Em chỉ lấy thứ chị không giữ nữa.")], ""),
 ("27-14", "Cửa sau", 6, "BEPQUAN", ["TH3"], "35mm medium-wide toward the back door, locked off",
  "Thao walks out through the back door of the kitchen into the white daylight of the alley without looking back; the door swings shut", [], "a door swinging shut"),
 ("27-15", "Trà nhìn tờ đơn", 4, "BEPQUAN", ["TR4", "PH2"], "85mm close-up on Tra, Phong blurred behind her holding the paper, slow push-in",
  "Tra blinks the tears away in a second and looks at the paper in his hand with open delight", [], ""),
 ("27-16", "Cô Xuyến theo ra", 6, "BEPQUAN", ["CX2"], "35mm medium-wide by the back door, locked off",
  "CoXuyen unties her navy apron, hangs it on the hook by the back door, flips the checked towel over her shoulder, turns toward the kitchen with her face clearly visible as she delivers her line, then opens the back door and steps out into the alley",
  [T("CX2", "Bếp này hết người nấu rồi.")], "a door swinging shut"),
]),
"28": dict(act=4, ten="Quên tắt live", khi="Trưa cùng ngày", noi="Quán phở · ngõ nhà bà Lành", shots=[
 ("28-01", "Lên sóng", 4, "QUAN_MOI", ["TR4", "PH2", "P_CHANMAY"], "35mm medium-wide behind the red ribbon, Phong on the left, Tra on the right, locked off",
  "Tra and Phong stand side by side behind the red ribbon facing the phone on its tripod, the ring light blazing; guests with raised phones crowd at the edges of the frame", [], ""),
 ("28-02", "Chuỗi mười quán", 8, "QUAN_MOI", ["TR4", "P_CHANMAY"], "85mm close-up, the ring light reflected in her eyes, locked off",
  "Tra beams into her phone, one hand on her heart",
  [T("TR4", "Cả nhà ơi, hôm nay em với anh Phong"), T("TR4", "sẽ cùng nhau mở chuỗi mười quán ạ!")], ""),
 ("28-03", "Phong gượng", 4, "QUAN_MOI", ["PH2"], CU,
  "Phong smiles for the camera with hollow, vacant eyes; his hand in his blazer pocket is closed around a folded paper", [], ""),
 ("28-04", "Cắt băng", 4, "QUAN_MOI", ["TR4", "PH2"], "65mm close-up on the scissors and the ribbon, Phong's hand from the left, Tra's hand from the right, locked off",
  "Tra's hand and Phong's hand on one pair of scissors cut the red ribbon; hers guides, his follows", [], "scissors, scattered applause"),
 ("28-05", "Yêu cả nhà", 4, "QUAN_MOI", ["TR4", "P_CHANMAY"], "50mm medium shot from beside the tripod, locked off",
  "Tra waves, blows a kiss and reaches toward the phone as if to end the live; her fingertip brushes the edge of the phone and misses",
  [T("TR4", "Em chào cả nhà. Yêu cả nhà ạ!")], ""),
 ("28-06", "Đèn vẫn sáng", 4, "QUAN_MOI", ["P_CHANMAY"], MAC,
  "The ring light still glows; in the clamp the phone's small lens still points into the room", [], ""),
 ("28-07", "Bà vợ tự ký", 4, "QUAN_MOI", ["TR4", "P_CHANMAY"], "50mm medium shot facing Tra in three-quarter front view so her face and lips are clearly visible, with the glowing ring light on its tripod standing untouched behind her in the background, locked off",
  "The guests drift toward the food; Tra stands facing away from the tripod, kicks off one red shoe, holds a second, smaller phone to her ear and speaks in the same voice gone flat, low and quick; behind her the tripod and its glowing ring light stand untouched",
  [T("TR4", "Xong rồi. Bà vợ tự ký.")], ""),
 ("28-08", "Cái ví biết đi", 4, "QUAN_MOI", ["TR4"], "85mm close-up in profile, phone at her ear, locked off",
  "She laughs through her nose, examining her nails", [T("TR4", "Lão Phong á? Cái ví biết đi.")], ""),
 ("28-09", "Tao biến", 6, "QUAN_MOI", ["TR4", "P_CHANMAY"], "35mm medium-wide, Tra pacing with the phone at her ear, the ring light glowing behind her, locked off",
  "Tra paces barefoot on one side with the small phone at her ear, the ring light glowing behind her back; she never touches the tripod",
  [T("TR4", "Ký nhượng quyền xong là tao biến."), T("TR4", "Mùi phở á? Tao buồn nôn.")], ""),
 ("28-10", "Khách xem", 4, "QUAN_MOI", [], "50mm medium shot of a table of guests, locked off",
  "At a table three lingering guests stare down at one phone held between them, seen from behind, then slowly look up across the room at her back", [], ""),
 ("28-11", "Nó quên tắt máy", 4, "NGO_CHIEU", ["CX2"], MS,
  "CoXuyen sits on a low stool in the alley with a phone propped on her knee, rocking with laughter and tapping her knee",
  [T("CX2", "Ối giời ơi! Nó quên tắt máy!")], ""),
 ("28-12", "Phong nghe", 6, "QUAN_MOI", ["PH2"], CUP,
  "Behind the counter Phong holds his own phone at chest height; he looks from the phone to the woman in red across the room; his face empties", [], ""),
 ("28-13", "Trà quay lại", 6, "QUAN_MOI", ["TR4", "P_CHANMAY"], "85mm close-up past the glowing ring light in the soft foreground onto her face, locked off",
  "Tra turns, sees the ring light still shining, and understands; her face turns pale in shock", [], ""),
 ("28-14", "Em bị cắt ghép", 4, "QUAN_MOI", ["TR4", "P_CHANMAY"], "65mm medium close-up at the tripod, handheld",
  "She lunges to the tripod, grabs it with both hands, and the tears switch on, the same tear over the same beauty mark",
  [T("TR4", "Cả nhà ơi, em bị cắt ghép ạ…")], ""),
 ("28-15", "Không ai tin", 4, "QUAN_MOI", [], "35mm medium-wide across the room of guests, locked off",
  "The guests look at her, at their phones, at one another; a young man snorts; someone begins to laugh", [], "a laugh spreading through the room"),
 ("28-16", "Ai nấu", 6, "QUAN_MOI", ["BK1", "PH2"], "50mm two-shot across the counter, Phong behind the counter on the left, BacKhach on the right, locked off",
  "BacKhach comes up to the counter and asks him straight; Phong answers at last, to everyone and to no one",
  [T("BK1", "Thế rốt cuộc ai nấu?"), T("PH2", "Vợ tôi. Từ đầu đến giờ là vợ tôi.")], ""),
 ("28-17", "Tờ đơn trong tay", 4, "QUAN_MOI", ["PH2"], "65mm close-up on his hands at the counter, locked off",
  "He takes the folded paper out of his pocket and holds it in both hands as if it might still be undone", [], ""),
]),
"29": dict(act=4, ten="Lần thứ tư", khi="Chiều → đêm mưa, mấy hôm sau", noi="Ngõ nhà bà Lành", shots=[
 ("29-01", "Trà gõ cửa", 4, "NGO_CHIEU", ["TR5"], "35mm medium-wide along the alley, locked off",
  "Grey afternoon: Tra, bare-faced under a dark hood, stands at the wooden door under the tin awning and knocks with one knuckle, glancing over her shoulder", [], "a knuckle on wood"),
 ("29-02", "Thảo mở cửa", 4, "NGO_CHIEU", ["TH4"], "50mm medium shot of the doorway, locked off",
  "Thao opens the door in a padded jacket and a dark-blue apron, a dish towel in her hand; she is not surprised", [], ""),
 ("29-03", "Nói giúp em một câu", 8, "NGO_CHIEU", ["TR5", "TH4"], TWO("Tra", "Thao in the doorway"),
  "Tra clasps her hands in front of her chest; the words come out fast",
  [T("TR5", "Chị ơi, em xin lỗi chị ạ."), T("TR5", "Chị nói giúp em một câu trên mạng…")], ""),
 ("29-04", "Họ hủy hết rồi", 4, "NGO_CHIEU", ["TR5"], CU,
  "For once her face is blotchy and unlovely with real fear", [T("TR5", "Họ hủy hết hợp đồng của em rồi.")], ""),
 ("29-05", "Cốc nước lọc", 6, "NGO_CHIEU", ["TH4", "P_COC"], "50mm medium shot of the doorway, slow push-in",
  "Thao goes inside for a moment and comes back with a plain glass of water on its small white saucer; she holds it out in both hands", [], ""),
 ("29-06", "Em uống nước đi", 6, "NGO_CHIEU", ["TH4", "TR5", "P_COC"], OTS("Tra", "Thao"),
  "Thao speaks gently, as to a tired child",
  [T("TH4", "Em uống nước đi."), T("TH4", "Khóc nhiều khát lắm.")], ""),
 ("29-07", "Trà cầm cốc", 6, "NGO_CHIEU", ["TR5", "P_COC"], CUP,
  "Tra takes the glass without understanding; she looks down into the clear water; a tear comes that she did not order, and it misses the beauty mark", [], ""),
 ("29-08", "Khép cửa", 4, "NGO_CHIEU", ["TH4"], "50mm medium shot from inside the alley toward the door, locked off",
  "Thao steps back and closes the wooden door gently, all the way, until the latch clicks", [], "a latch clicking"),
 ("29-09", "Mưa", 4, "NGO_MUA", [], WIDE,
  "Night; rain falls through the single lamp of the alley; under the tin awning a small charcoal stove glows red beneath a pot", [], ""),
 ("29-10", "Quạt bếp than", 4, "NGO_MUA", ["TH4"], MS,
  "Thao crouches under the awning fanning the charcoal with a palm-leaf fan; steam and sparks rise", [], "a palm-leaf fan beating"),
 ("29-11", "Phong trong mưa", 4, "NGO_MUA", ["PH5"], "35mm medium-wide down the length of the alley, locked off",
  "At the mouth of the alley Phong stands in the rain without an umbrella, his jacket soaked, a folded paper in his fist; he walks toward the glow", [], "footsteps in puddles"),
 ("29-12", "Quỳ lần tư", 6, "NGO_MUA", ["PH5", "TH4"], KNEEL("Phong", "Thao under the awning"),
  "Phong goes down on both knees on the wet paving stones in the middle of the alley, rain streaming down his face", [], "knees on wet stone"),
 ("29-13", "Lần cuối", 4, "NGO_MUA", ["PH5"], "85mm close-up from a standing eye line looking down at him, locked off",
  "Phong looks up through the rain", [T("PH5", "Thảo ơi. Lần cuối…")], ""),
 ("29-14", "Ba lần rồi", 4, "NGO_MUA", ["TH4"], "85mm close-up under the awning, firelight on one cheek, locked off",
  "Thao answers without anger, almost tenderly", [T("TH4", "Câu đó anh nói ba lần rồi.")], ""),
 ("29-15", "Đỡ anh dậy", 8, "NGO_MUA", ["TH4", "PH5"], "35mm medium-wide in strict profile, Phong on the left, Thao on the right, locked off",
  "Thao lays down the fan, walks out into the rain, takes him by both elbows and lifts him to his feet; then she bends and brushes the mud from the knees of his trousers, one knee, then the other", [], ""),
 ("29-16", "Tha thứ không có nghĩa là ở lại", 8, "NGO_MUA", ["TH4"], "85mm close-up in the rain, slow push-in",
  "Rain runs down her face; she looks straight at him and says it slowly, so that he will remember every word",
  [T("TH4", "Em tha cho anh rồi. Tha thật."), T("TH4", "Nhưng tha thứ không có nghĩa là ở lại.")], ""),
 ("29-17", "Cây bút", 6, "NGO_MUA", ["TH4", "PH5"], "65mm close-up on their hands in the rain, Phong's hand on the left, Thao's hand on the right, locked off",
  "Thao takes a ballpoint pen from her apron pocket, opens Phong's wet fist and lays the pen in his palm on top of the crumpled paper", [], ""),
 ("29-18", "Phong nhìn cây bút", 6, "NGO_MUA", ["PH5"], CUP,
  "Phong looks at the pen in his hand; rain and tears can no longer be told apart; he nods, once", [], ""),
]),
# ═════════════════════════════════ KẾT ═════════════════════════════════
"30": dict(act=5, ten="Cốc nước", khi="Mấy tuần sau · ba tháng sau, một sáng rét", noi="Hành lang tòa án · đầu ngõ", shots=[
 ("30-01", "Hai chữ ký", 6, "TOA", ["TH3", "PH5"], "65mm close-up on a folder resting on the wooden bench, Phong's hand from the left, Thao's hand from the right, the page seen at a flat angle, locked off",
  "Two hands sign at the bottom of a sheet of paper, one after the other: first Thao's hand with the small pale burn scar on her wrist, then Phong's hand with the steel watch; only their hands and forearms are in frame", [], "a pen scratching twice"),
 ("30-02", "Hai đầu ghế", 4, "TOA", ["TH3", "PH5"], "Wide 28mm down the corridor, Phong at the left end of the bench, Thao at the right end, locked off",
  "Thao and Phong sit at opposite ends of the long wooden bench, a wide empty space between them", [], ""),
 ("30-03", "Từ bao giờ", 4, "TOA", ["PH5"], "85mm close-up in three-quarter front view, locked off",
  "Phong stares straight ahead down the corridor as he asks it, his face and lips clearly visible", [T("PH5", "Em hết thương anh từ bao giờ?")], ""),
 ("30-04", "Thôi rót nước", 6, "TOA", ["TH3"], "85mm close-up in three-quarter profile, window light on her face, locked off",
  "Thao thinks about it honestly before she answers",
  [T("TH3", "Từ đêm em thôi rót nước."), T("TH3", "Anh không nhận ra.")], ""),
 ("30-05", "Phong hiểu", 6, "TOA", ["PH5"], CUP,
  "Phong's eyes move as he searches his memory for that night and finds nothing; that is the answer", [], ""),
 ("30-06", "Thảo đứng dậy", 4, "TOA", ["TH3"], "35mm medium-wide down the corridor toward the tall window, locked off",
  "Thao stands, straightens her white shirt and walks away down the corridor toward the tall bright window, her steps even", [], "even footsteps"),
 ("30-07", "Gánh phở", 6, "DAUNGO", [], "Wide 28mm establishing shot, slow push-in",
  "Three months later, a cold misty morning: a small phở stall under a tin awning at the mouth of the alley, a stockpot steaming on a charcoal stove, a line of customers in winter jackets waiting along the wall", [], ""),
 ("30-08", "Cái muôi cán gỗ", 4, "DAUNGO", ["BL3", "P_MUOI"], MS,
  "BaLanh, in a quilted jacket and headscarf, ladles broth into a bowl with the old wooden-handled ladle, proud and exact", [], ""),
 ("30-09", "Chính chủ nhé", 6, "DAUNGO", ["CX2", "BK1"], "50mm two-shot at a low table, CoXuyen standing on the left with a bowl, BacKhach seated on the right, locked off",
  "CoXuyen sets a steaming bowl down in front of BacKhach with a flourish; he rubs his cold hands and smiles",
  [T("CX2", "Phở cô Thảo đây. Chính chủ nhé!"), T("BK1", "Tôi tìm mãi mới ra.")], ""),
 ("30-10", "Cốm làm bài", 4, "DAUNGO", ["CO4"], "50mm medium shot at table height, locked off",
  "BeCom, in a red puffer jacket and a cream beanie, does her homework at the end of a low table, counting on her fingers", [], ""),
 ("30-11", "Bên kia đường", 6, "DAUNGO", ["PH5"], "35mm medium-wide across the street, locked off",
  "Across the street the old shop's metal shutter is down; Phong stands in front of it with his hands in his jacket pockets, watching the stall", [], ""),
 ("30-12", "Con chào bố đi", 6, "DAUNGO", ["CO4", "TH4"], "50mm two-shot at the stall, BeCom on the left pointing across the street, Thao on the right wiping a bowl, locked off",
  "BeCom looks up, sees him and glances at her mother; Thao follows her look across the street and nods; BeCom raises her arm and waves",
  [T("CO4", "Bố kìa mẹ."), T("TH4", "Ừ. Con chào bố đi.")], ""),
 ("30-13", "Phong vẫy lại", 4, "DAUNGO", ["PH5"], "85mm close-up, the closed shutter soft behind him, locked off",
  "Phong lifts one hand to his daughter; he tries to smile and almost manages", [], ""),
 ("30-14", "Thiếu nước thì không", 6, "DAUNGO", ["CX2"], "65mm medium close-up, the stall steaming behind her, locked off",
  "CoXuyen looks across the street, the checked towel over her shoulder, and delivers her verdict to no one in particular",
  [T("CX2", "Thiếu trà thì sống được."), T("CX2", "Thiếu nước thì không.")], ""),
 ("30-15", "Rót cho mình", 4, "DAUNGO", ["TH4", "P_COC"], HANDS,
  "Thao pours warm water from a kettle into a plain glass on a small white saucer; steam rises in the cold air", [], "water pouring into a glass"),
 ("30-16", "Tự uống", 8, "DAUNGO", ["TH4", "P_COC"], CUP,
  "She wraps both hands around the glass, lifts it and drinks it herself, slowly, eyes closed; when she opens them she is looking at the morning, and she smiles a small real smile", [], ""),
 ("30-17", "Toàn cảnh", 6, "DAUNGO", [], "Wide 28mm, slow pull-back",
  "The little stall in the mist: steam rising, the line of customers, an old woman ladling, a child at a table, a woman holding a glass in both hands; across the street the shutter is closed and the pavement in front of it is empty", [], ""),
]),
}

# ───────────────────────── HƯỚNG NHÌN (Eyeline) CHO CẬN 1 NGƯỜI ─────────────────────────
# Quy tắc khớp với vị trí trái/phải của từng cảnh để cặp shot – đáp shot không nhìn cùng một phía.
# Giá trị: "left" / "right" (nhìn sang người đứng ngoài khung phía trái/phải), "phone" (nói vào điện thoại livestream),
# "mirror" (nhìn vào gương), "call" (nói điện thoại áp tai, nhìn ra khoảng trống), "down" (nhìn xuống đạo cụ/bát),
# "altar" (nhìn lên bàn thờ), "forward" (nhìn thẳng về trước trong khung 3/4, không nhìn vào ống kính).
NHIN = {
 "01": {"Thao": "left", "Phong": "right", "CoXuyen": "right"},
 "02": {"Thao": "left", "Tra": "right", "Phong": "right"},
 "03": {"Thao": "left", "Tra": "right", "CoXuyen": "left", "BeCom": "right"},
 "05": {"Thao": "left", "Phong": "right", "Tra": "left"},
 "06": {"BaLanh": "right", "Thao": "left", "BeCom": "call"},
 "07": {"Phong": "up-right", "Thao": "down-left", "BeCom": "left"},
 "08": {"Tra": "call", "Thao": "left", "Phong": "right"},
 "09": {"BeCom": "right", "Thao": "left", "Phong": "right", "Tra": "left"},
 "10": {"Thao": "right", "Phong": "left", "Tra": "call"},
 "12": {"Phong": "right", "Thao": "left", "Tra": "call"},
 "13": {"Tra": "up-right", "Thao": "left", "Phong": "right", "CoXuyen": "left"},
 "14": {"Tra": "down", "Thao": "right", "Phong": "left", "BeCom": "left"},
 "15": {"Phong": "up-right", "BaLanh": "down-left", "Thao": "left"},
 "16": {"Phong": "left", "Thao": "right", "CoXuyen": "right", "Tra": "call"},
 "17": {"Tra": "left", "Thao": "left", "Phong": "right"},
 "18": {"Thao": "left", "Phong": "right", "CoXuyen": "right"},
 "19": {"Phong": "left", "Thao": "right"},
 "20": {"BacKhach": "down", "CoXuyen": "left", "Tra": "down", "Phong": "right"},
 "21": {"Tra": "left", "Phong": "right"},
 "22": {"Phong": "right", "Thao": "left"},
 "23": {"Phong": "up-right", "Thao": "right"},
 "24": {"BacKhach": "down", "Tra": "call", "Phong": "call"},
 "25": {"BeCom": "down", "Phong": "right", "Thao": "left"},
 "26": {"Thao": "left", "BaLanh": "right"},
 "27": {"Thao": "left", "Phong": "right", "CoXuyen": "left"},
 "28": {"Tra": "call", "CoXuyen": "down", "Phong": "right"},
 "29": {"Tra": "right", "Phong": "up-right", "Thao": "down-left"},
 "30": {"Phong": "forward", "Thao": "left", "CoXuyen": "left"},
}
EYE = {
 "01-13": "phone", "01-14": "phone", "02-09": "phone", "20-02": "phone", "20-11": "phone",
 "28-02": "phone", "28-05": "phone", "28-14": "phone",
 "08-05": "call", "08-12": "forward", "12-02": "call", "16-10": "call", "16-11": "call",
 "16-13": "mirror", "24-11": "mirror", "24-12": "call", "24-14": "call",
 "28-07": "call", "28-08": "call", "28-09": "call",
 "26-06": "altar", "29-16": "left", "30-03": "forward", "30-14": "left",
}

def eyeline(shot):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    chars = [c for c in looks if c in LOOK]
    xs = [c for c in looks if is_x(c)] + [c for c, _ in lines if is_x(c)]
    if len(chars) != 1 or xs or not lines:
        return ""
    per = LOOK[chars[0]][0]
    d = EYE.get(code) or NHIN.get(code[:2], {}).get(per, "")
    if d == "phone":
        return f" Eyeline: {per} looks directly at her phone clamped in the ring light, speaking to her viewers."
    if d == "mirror":
        return f" Eyeline: {per} looks straight at her own reflection in the lit mirror, never into the camera lens."
    if d == "call":
        return f" Eyeline: {per} speaks into the phone, eyes angled toward screen-left, never into the camera lens."
    if d == "down":
        return f" Eyeline: {per} looks down toward the table/prop in front of them, never into the camera lens."
    if d == "altar":
        return f" Eyeline: {per} looks upward toward screen-left at the altar shelf, never into the camera lens."
    if d == "forward":
        return f" Eyeline: {per} looks ahead off-axis in three-quarter front view, never into the camera lens."
    if d == "up-right":
        return f" Eyeline: {per} looks up toward screen-right at the standing person off camera, never into the lens."
    if d == "down-left":
        return f" Eyeline: {per} looks down toward screen-left at the kneeling person off camera, never into the lens."
    if d in ("left", "right"):
        return f" Eyeline: {per} looks toward screen-{d}, at the person just off camera, never into the lens."
    return ""

# ─────────────── QUY ĐỊNH STEP TRƯỚC / SAU 5 GIÂY & MA TRẬN CHUYỂN CẢNH ───────────────
# Mọi shot tối thiểu 5 giây; mỗi shot khóa chặt 3 lớp logic:
#   [PREV 5s]     : Trạng thái đầu vào kế thừa từ 5 giây trước (không gian, ánh sáng, vị trí trái/phải, tư thế, đạo cụ).
#   [TIMED BEATS] : Nhịp diễn biến theo từng mốc giây trong shot (0.0s–entry đệm vào | lõi hành động & thoại giọng Bắc | đuôi ổn định khung).
#   [NEXT 5s]     : Trạng thái khóa cuối shot (tay, đạo cụ, hướng nhìn) + hiệu ứng chuyển cảnh FFmpeg bàn giao sang 5 giây tiếp theo.
# Quy tắc an toàn Omni: trong [PREV 5s]/[NEXT 5s] TUYỆT ĐỐI không nêu tên riêng nhân vật vắng mặt trong shot hiện tại.

OFFSCREEN_ALIAS = {
 "Thao": "the cook off camera",
 "Phong": "the husband off camera",
 "Tra": "the young woman in white off camera",
 "BeCom": "the child off camera",
 "BaLanh": "the elderly mother off camera",
 "CoXuyen": "the kitchen helper off camera",
 "BacKhach": "the old regular customer off camera",
 "DauTu": "the investor off camera",
}

def sanitize_offscreen(text, present_pers):
    out = text
    for per, alias in OFFSCREEN_ALIAS.items():
        if per not in present_pers:
            out = re.sub(r"\b" + re.escape(per) + r"\b", alias, out)
    return out

CONTINUITY_OVERRIDES = {
 "13-06": dict(
   prev_5s="5 seconds earlier (13-05): in the crowded morning phở shop, Tra dropped onto both knees on the tiled floor with her fruit basket tipped beside her, sobbing loudly in front of the standing cook off-screen right. This shot picks up immediately with Tra already kneeling, face wet with tears, looking up toward screen-right.",
   next_5s="Hold Tra's pleading tearful upward gaze toward screen-right for the final 1.2s with lips closed and shoulders trembling softly, handing off cleanly via a continuous cut to 13-07 (the cook standing frozen above her holding the ladle).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt đáp phản ứng liên tục trong cùng quán phở"),
 ),
 "13-07": dict(
   prev_5s="5 seconds earlier (13-06): kneeling on the tiled floor off-screen left, the young woman in white sobbed and pleaded 'Chị mắng em đi ạ. Em có lỗi với chị.' before the staring tables. This shot cuts immediately to Thao standing frozen above her, ladle gripped tightly in her right hand.",
   next_5s="Hold Thao's stunned, silent face and helpless eyes scanning the staring shop for the final 1.0s with ladle steady in hand and lips closed, handing off cleanly to 13-08 (or the cold-open contrast cut to 08-11).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt liên tục cùng thời điểm trong quán phở"),
 ),
 "08-11": dict(
   prev_5s="5 seconds earlier (08-10): alone in her pastel studio apartment at night, Tra locked her phone, dropped it on the white pillow and rolled flat onto her back. This overhead shot opens immediately on her face resting on the white pillow, totally alone with no audience.",
   next_5s="Hold Tra's cold private half-smirk completely steady for the final 1.0s under soft pink-white night light, eyes unblinking and mouth silent, handing off cleanly to 08-12 (or a 0.8s dip-to-black into 01-01 in the cold open).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt liên tục phòng Trà; riêng ở Tua trước dùng dip-to-black 0.8s về 6 tháng trước"),
 ),
 "01-01": dict(
   prev_5s="Opening shot of Scene 01 (six months earlier, 3:00 AM in the dark phở shop kitchen, rising smoothly from a 0.8s fade-from-black): the tall dented aluminium stockpot has already been simmering quietly for hours over a low blue gas flame in deep pre-dawn silence.",
   next_5s="Keep the gentle simmer and thin curls of steam rising steadily through the final 1.0s with locked camera, handing off directly via a continuous cut into 01-02 (medium shot beside this exact steaming stockpot in the same 3:00 AM light).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cùng bếp 3h sáng, nối macro nồi nước dùng sang trung cảnh Thảo đứng bên nồi"),
 ),
 "01-02": dict(
   prev_5s="5 seconds earlier (01-01): macro view of the clear beef broth trembling gently inside the tall dented aluminium stockpot under the single warm bulb at 3:00 AM. This medium shot widens immediately to Thao standing alone beside this exact steaming pot with her wire skimmer already in hand.",
   next_5s="After tasting a small spoonful and giving one calm satisfied nod by 3.8s, Thao lowers the spoon calmly and rests her hands by the prep table through the final 1.0s, handing off smoothly via a 0.35s dissolve into 01-03 (pouring warm water beside the stove).",
   transition_out=dict(type="dissolve", video_s=0.35, audio_s=0.35, audio_mode="crossfade", reason="Chuyển nhịp mượt trong cùng bếp 3h sáng từ nếm nước dùng sang rót nước ấm"),
 ),
 "01-03": dict(
   prev_5s="5 seconds earlier (01-02): Thao finished tasting the simmering broth at 3:00 AM in the dim warm kitchen. Standing beside the stove in the same 3:00 AM light, she already grips the kettle handle and tilts steaming warm water steadily into the plain clear glass resting on its small white saucer.",
   next_5s="Stop pouring cleanly at three-quarters full by 3.8s, pull the kettle spout clear of the frame, and hold steadily for the final 1.0s on the single steaming glass standing on its white saucer with Thao's scarred left wrist beside it, handing off via a 0.40s dissolve to 01-04 (carrying this exact glass upstairs).",
   transition_out=dict(type="dissolve", video_s=0.40, audio_s=0.40, audio_mode="crossfade", reason="Chuyển không gian nối liền hành động: từ bếp tầng 1 lên phòng ngủ tầng 2"),
 ),
 "01-04": dict(
   prev_5s="5 seconds earlier (01-03): Thao poured steaming warm water into the plain clear glass on its white saucer in the 3:00 AM kitchen. Carrying that exact single glass on its white saucer upstairs into the dim bedroom, she tiptoes in on the left while Phong sleeps sprawled across the bed on the right.",
   next_5s="By 4.6s the single glass on its white saucer rests undisturbed in the centre of the wooden bedside table on the left beside the lamp; Thao's BOTH HANDS ARE CLEARLY EMPTY after tucking the blanket over Phong's shoulder as she steps quietly back and holds stillness for the final 1.2s, handing off into a 0.80s dip-to-black time jump (3:00 AM → 7:00 AM).",
   transition_out=dict(type="dip_to_black", video_s=0.80, audio_s=0.60, audio_mode="fade", reason="Bước nhảy thời gian 4 tiếng: từ phòng ngủ 3 giờ sáng sang quán phở 7 giờ sáng"),
 ),
 "01-05": dict(
   prev_5s="4-hour time jump rising cleanly out of the 0.80s dip-to-black from the quiet 3:00 AM bedroom (01-04): it is now 7:00 AM bright golden morning rush inside the ground-floor phở shop. Wooden cashier counter on the left near the sunlit entrance, six full tables in the middle, curtained kitchen doorway on the right.",
   next_5s="Hold steady wide framing of the lively golden-lit phở shop (counter left, tables centre, kitchen curtain right) through the final 1.0s, handing off smoothly via a 0.35s dissolve into 01-06 (two-shot at the left cashier counter).",
   transition_out=dict(type="dissolve", video_s=0.35, audio_s=0.35, audio_mode="crossfade", reason="Chuyển mượt từ toàn cảnh quán 7h sáng vào trung cảnh Phong ở quầy thu ngân"),
 ),
 "01-06": dict(
   prev_5s="5 seconds earlier (01-05): wide establishing shot of the packed 7:00 AM phở shop in golden morning sunlight. Cutting closer to the wooden cashier counter on the left, Phong stands behind the counter on the left while the cheerful 50-year-old female regular customer stands on the right receiving her change.",
   next_5s="After both lines finish cleanly and the delighted customer playfully taps Phong's arm, both keep smiling naturally with lips closed through the final 1.2s, handing off via a smooth 0.35s dissolve into 01-07 (Phong stepping over to a dining table to charm another guest).",
   transition_out=dict(type="dissolve", video_s=0.35, audio_s=0.35, audio_mode="crossfade", reason="Chuyển nhịp mượt nối tiếp sự dẻo miệng của Phong từ quầy sang bàn khách"),
 ),
 "01-07": dict(
   prev_5s="5 seconds earlier (01-06): Phong charmed an older regular customer at the left-side cashier counter during the 7:00 AM rush. Moments later in the same sunlit dining room, Phong stands on the right leaning casually on a wooden table where a young female customer sits on the left over her steaming bowl of phở.",
   next_5s="After Phong beams and finishes 'Nghề gia truyền mà em.', hold his proud easy grin and the happy customer's smile with lips closed for the final 1.2s, handing off via a crisp L-cut (0.35s audio carry) straight behind the kitchen curtain into 01-08.",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.35, audio_mode="l_cut", reason="L-cut điện ảnh: giữ dư âm câu 'Nghề gia truyền mà em' cắt thẳng qua rèm vào bếp thấy Thảo khựng tay"),
 ),
 "01-08": dict(
   prev_5s="5 seconds earlier (01-07): just beyond the faded kitchen doorway curtain, the husband off camera boasted cheerfully 'Nghề gia truyền mà em.' to a diner. This shot cuts immediately inside the steamy morning kitchen seen through the curtain gap as Thao's ladling hand freezes for half a second over a white bowl.",
   next_5s="Thao quietly lowers her eyes and resumes pouring clear broth smoothly into the bowl, holding calm posture through the final 1.0s, handing off cleanly via a continuous hard cut into 01-09 (two-shot inside the same steamy kitchen).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt liên tục trong cùng bếp quán từ cận Thảo sang hai người trong bếp"),
 ),
 "01-09": dict(
   prev_5s="5 seconds earlier (01-08): inside the steamy 7:00 AM kitchen, Thao overheard the boast from the dining room, paused half a second, and silently kept ladling. This two-shot opens immediately inside the same kitchen with CoXuyen on the left stacking bowls (checked towel over her left shoulder) and Thao on the right ladling broth.",
   next_5s="After CoXuyen mutters 'Gia truyền nhà ai không biết.' and Thao responds with a small quiet shake of her head, both keep their positions with lips closed for the final 1.2s, handing off via a continuous hard cut to 01-10 (close-up of Thao looking left to answer).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt đối đáp shot – đáp shot chuẩn trục trong bếp quán"),
 ),
 "01-10": dict(
   prev_5s="5 seconds earlier (01-09): inside the steamy kitchen, the kitchen helper standing off-screen left muttered 'Gia truyền nhà ai không biết.' This close-up opens immediately on Thao looking toward screen-left at her helper off camera with a small tired smile as she wipes the rim of a steaming bowl.",
   next_5s="After finishing 'Kệ anh ấy, cô ạ. Khách vui là được.', Thao completes wiping the rim and slides the finished bowl calmly toward screen-left with lips closed through the final 1.2s, handing off via a 0.40s dissolve back out to the sunlit shop entrance in 01-11.",
   transition_out=dict(type="dissolve", video_s=0.40, audio_s=0.40, audio_mode="crossfade", reason="Chuyển không gian mượt từ bếp ấm sang cửa quán đầy nắng đón nhân vật Trà xuất hiện"),
 ),
 "01-11": dict(
   prev_5s="5 seconds earlier (01-10): inside the quiet steamy kitchen the cook finished a bowl saying 'Khách vui là được.' Dissolving back out into the bright 7:00 AM dining room looking toward the sunlit front doorway, Tra steps across the threshold from the sunny street in her white dress.",
   next_5s="Tra pauses gracefully just inside the sunlit doorway with a sweet confident smile as nearby seated diners turn their heads, holding her poise steady for the final 1.0s, handing off smoothly via a 0.35s dissolve into 01-12 (setting up her tripod at an empty table).",
   transition_out=dict(type="dissolve", video_s=0.35, audio_s=0.35, audio_mode="crossfade", reason="Chuyển nhịp mượt từ bước qua ngưỡng cửa sang dựng chân máy đèn tròn ở bàn trống"),
 ),
 "01-12": dict(
   prev_5s="5 seconds earlier (01-11): Tra stepped into the sunlit phở shop in her white dress catching diners' attention. Moments later at an empty wooden table in the same bright shop, she sets her slim black tripod on the table, clamps her phone (screen hidden from camera) and clicks the ring light switch.",
   next_5s="By 3.6s the white ring light blooms brightly onto Tra's smiling face and stays switched ON steadily through the final 1.2s, handing off via a continuous hard cut directly into 01-13 (close-up of Tra with that exact glowing white ring light reflected as two tiny circles in her eyes).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt nối đúng nhịp đèn tròn bật sáng sang cận mặt Trà bắt đầu chào livestream"),
 ),
 "01-13": dict(
   prev_5s="5 seconds earlier (01-12): Tra switched on her glowing white ring light on the tripod at the table inside the busy morning phở shop. This close-up opens immediately with the white ring light already glowing onto her face and reflected as two bright small circles in her eyes.",
   next_5s="After greeting 'Cả nhà ơi…' gently into her phone by 2.2s, Tra holds her radiant smile with both palms lightly framing her cheeks and lips closed for the final 1.5s, handing off via a continuous hard cut into 01-14 (medium shot arcing beside the glowing tripod as she introduces the shop).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.20, audio_mode="l_cut_bridge", reason="Cắt nối liền mạch trong cùng lượt quay livestream của Trà"),
 ),
 "01-14": dict(
   prev_5s="5 seconds earlier (01-13): in close-up under her glowing ring light, Tra greeted her viewers 'Cả nhà ơi…' with palms to cheeks. This medium shot picks up immediately on the next breath beside the glowing tripod as the camera arcs slowly left and Tra sweeps one graceful hand around the sunlit shop.",
   next_5s="After finishing 'Hôm nay Trà ghé một quán phở siêu xinh ạ.', Tra keeps smiling sparklingly toward her phone with lips closed for the final 1.2s as the slow arc settles, handing off cleanly via a continuous hard cut across the shop to 01-15 (behind the left cashier counter).",
   transition_out=dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cắt đối góc phản ứng trong quán phở: từ Trà quay clip sang Phong đứng sau quầy"),
 ),
 "01-15": dict(
   prev_5s="5 seconds earlier (01-14): in the sunlit dining room under her glowing ring light, the young woman in white off-screen right swept her hand around brightly saying 'Hôm nay Trà ghé một quán phở siêu xinh ạ.' Behind the wooden cashier counter on the left, Phong hears her and freezes with the till drawer half open.",
   next_5s="As the slow push-in tightens on Phong's face, his gaze stays locked toward screen-right (keep foreground completely clear of passing customers) while a slow fascinated smile spreads across his face and holds steadily through the final 1.2s, closing Scene 01 cleanly into a 0.60s dip-to-black.",
   transition_out=dict(type="dip_to_black", video_s=0.60, audio_s=0.50, audio_mode="fade", reason="Khép nhịp treo Cảnh 01 · Ba giờ sáng, chuyển sang Cảnh 02 · Cô gái váy trắng"),
 ),
}

# ─────────────────────────────── TIỆN ÍCH ───────────────────────────────
def syl(text):
    return len(re.findall(r"[^\s.,!?…:;]+", text))

def is_x(c):
    return c.startswith("X|")

def x_name(c):
    return c.split("|")[1].split(",")[0].replace("an unnamed ", "")

def speaker(c):
    if is_x(c):
        _, desc, voice = c.split("|")
        return "an unnamed person (" + x_name(c) + ")", voice, None
    per = LOOK[c][0]
    return "@" + per, PEOPLE[per]["voice"], per

def timing(shot):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    t, out = LEAD, []
    for c, s in lines:
        d = max(0.8, syl(s) / RATE)
        out.append((c, s, round(t, 1), round(t + d, 1)))
        t += d + GAP
    need = (t - GAP + TAIL) if lines else max(mind, OMNI_DURS[0])
    dur = next((x for x in OMNI_DURS if x >= max(need, mind)), None)
    cut = round(min(dur or OMNI_DURS[-1], need), 1) if lines else max(mind, OMNI_DURS[0])
    return out, dur, cut

def continuity_spec(sc, idx, shots):
    """Sinh quy định chi tiết bước trước 5s, nhịp trong shot, bước sau 5s và chuyển cảnh FFmpeg."""
    shot = shots[idx]
    code, name, mind, place, looks, cam, action, lines, extra = shot
    timed, dur, _ = timing(shot)
    present_pers = {LOOK[c][0] for c in looks if c in LOOK}
    prev_s = shots[idx - 1] if idx > 0 else None
    next_s = shots[idx + 1] if idx + 1 < len(shots) else None
    ov = CONTINUITY_OVERRIDES.get(code, {})

    # 1. [PREV 5s]
    if "prev_5s" in ov:
        prev_5s = ov["prev_5s"]
    elif prev_s is None:
        S = SCENES[sc]
        prev_5s = (f"Opening of Scene {sc} ({S['khi']} · {S['noi']}), rising cleanly out of a 0.6s dip-to-black from the previous scene: "
                   f"establish the exact location, lighting and character posture immediately from 0.0s with zero abrupt jump.")
    else:
        p_code, p_name, _, p_place, p_looks, _, p_action, p_lines, _ = prev_s
        p_act_clean = sanitize_offscreen(p_action, present_pers)
        if len(p_act_clean) > 150:
            p_act_clean = p_act_clean[:147].rstrip(" ,;") + "..."
        if p_place == place:
            prev_5s = (f"5 seconds earlier ({p_code}, same location & lighting): {p_act_clean}. "
                       f"This shot continues seamlessly in the exact same space, light and axis from 0.0s without resetting props or positions.")
        else:
            prev_5s = (f"5 seconds earlier ({p_code}, adjacent space/beat): {p_act_clean}. "
                       f"This shot picks up the narrative beat immediately in the new location with matching emotional momentum from 0.0s.")

    # 2. [TIMED BEATS]
    if timed:
        first_a = timed[0][2]
        last_b = timed[-1][3]
        beats = (f"0.0s–{first_a:.1f}s: silent entry cushion matching previous 5s (lips closed) | "
                 f"{first_a:.1f}s–{last_b:.1f}s: core action + Northern Hanoi Vietnamese dialogue on beat | "
                 f"{last_b:.1f}s–{dur:.1f}s: silent reaction & steady final hold (lips closed, props fixed).")
    else:
        mid_end = round(max(2.0, dur - 1.0), 1)
        beats = (f"0.0s–1.0s: steady entry cushion matching previous 5s | "
                 f"1.0s–{mid_end:.1f}s: core silent action at feature-film pace | "
                 f"{mid_end:.1f}s–{dur:.1f}s: quiet hold on final pose & fixed props.")

    # 3. [NEXT 5s] & transition_out
    if "transition_out" in ov:
        tr = dict(ov["transition_out"])
    elif next_s is None:
        tr = dict(type="dip_to_black", video_s=0.60, audio_s=0.50, audio_mode="fade", reason=f"Kết Cảnh {sc}, chuyển sang cảnh tiếp theo")
    elif next_s[3] == place:
        tr = dict(type="cut", video_s=0.0, audio_s=0.25, audio_mode="l_cut_bridge", reason="Cùng bối cảnh và mạch thời gian, cắt liên tục kèm cầu âm 0.25s")
    else:
        tr = dict(type="dissolve", video_s=0.40, audio_s=0.40, audio_mode="crossfade", reason=f"Chuyển không gian trong cùng cảnh ({place} → {next_s[3]})")

    if "next_5s" in ov:
        next_5s = ov["next_5s"]
    elif next_s is None:
        next_5s = (f"Hold the final pose, eyeline and prop placement completely steady for the final 1.0s (mouth closed, zero stray movement) "
                   f"to hand off cleanly into a {tr['video_s']:.2f}s dip-to-black closing Scene {sc}.")
    else:
        n_code, n_name, _, n_place, _, _, n_action, _, _ = next_s
        n_act_clean = sanitize_offscreen(n_action, present_pers)
        if len(n_act_clean) > 130:
            n_act_clean = n_act_clean[:127].rstrip(" ,;") + "..."
        tr_label = "hard cut + 0.25s audio bridge" if tr["type"] == "cut" else f"{tr['video_s']:.2f}s {tr['type']}"
        next_5s = (f"Hold final posture, hand/prop state and eyeline steady for the last 1.0s (nothing resets or duplicates), "
                   f"handing off cleanly via {tr_label} to the next 5s ({n_code}: {n_act_clean}).")

    return dict(prev_5s=prev_5s, timed_beats=beats, next_5s=next_5s, transition_out=tr)

def prompt(shot, act, grade=None, sc=None, idx=0, shots=None):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    timed, dur, _ = timing(shot)
    pl, snd = PLACES[place]
    loc = LOC.get(place)
    pl_line = f"[PLACE] {pl}" + (f" Match the attached location image ({loc}): same layout, walls and furniture; time of day and light exactly as described here." if loc else "")
    cont = continuity_spec(sc, idx, shots) if (sc is not None and shots is not None) else None
    out = [f"A single continuous {dur}-second shot, 16:9, one camera angle, no cuts.", "",
           f"[LOOK] {CINE} {grade if grade and not place.startswith(('PHONGTRA', 'QUAN_DEM')) else GRADE[act]}", "", pl_line, ""]
    chars = [c for c in looks if c in LOOK]
    props = [c for c in looks if c in PROPS]
    xs = list(dict.fromkeys([c for c in looks if is_x(c)] + [c for c, _ in lines if is_x(c)]))
    if chars:
        out.append("[CHARACTERS] Use the attached Flow character for each person: same face, same hair, same outfit and same Northern Hanoi Vietnamese voice, exactly.")
        for c in chars:
            per, flow, outfit, _ = LOOK[c]
            p = PEOPLE[per]
            out.append(f"- @{per} = {p['vn']}, {p['role']} ({p['short']}); wears {outfit}. Attached character: {flow}.")
        for x in xs:
            out.append(f"- Also in frame: {x.split('|')[1]}. Not one of the attached people.")
        out.append("Each named person appears exactly once. Background people stay distant, blurred and clearly different from them.")
    elif xs:
        out.append("[CHARACTERS] " + " ".join(f"In frame: {x.split('|')[1]}." for x in xs) + " Other people stay distant and blurred.")
    else:
        out.append("[CHARACTERS] No named characters; any people in frame are distant, blurred, seen only from behind or below the waist.")
    if props:
        out += ["", "[PROPS] Use the attached object image exactly, same shape and colour: " +
                "; ".join(f"{PROPS[p][1]} (attached image: {PROPS[p][0]})" for p in props) + "."]
    out += ["", f"[CAMERA] {cam}.{eyeline(shot)}"]
    if cont:
        out += ["", f"[PREV 5s — CONTINUITY IN] {cont['prev_5s']}"]
    out += ["", f"[ACTION] {action}."]
    if cont:
        out += ["", f"[TIMED BEATS] {cont['timed_beats']}", "", f"[NEXT 5s — CONTINUITY OUT] {cont['next_5s']}"]
    out.append("")
    if timed:
        out.append("[DIALOGUE] Spoken strictly in authentic Northern Hanoi Vietnamese (giọng Bắc Hà Nội chuẩn, phát âm tròn chữ kiểu Hà Nội, tuyệt đối không giọng Nam hay giọng Trung), "
                   "with exact natural lip-sync; each line spoken exactly once, on camera, by the visible speaker; only the speaker moves their lips:")
        for c, s, a, b in timed:
            who_tag, voice, _ = speaker(c)
            out.append(f"- {a:.1f}s–{b:.1f}s, {who_tag} ({voice}): {s}")
        out.append(f"Before {timed[0][2]:.1f}s and after {timed[-1][3]:.1f}s until {dur:.1f}s nobody speaks (lips closed). Never read these directions aloud.")
    else:
        out.append("[DIALOGUE] None. Every mouth stays closed for the entire shot; no voices at all.")
    tail = ". No melody, no singing, no recognisable song." if place == "HOITRUONG" else ". No music."
    out += ["", f"[SOUND] {snd}" + (f"; {extra}" if extra else "") + tail, "", f"[AVOID] {AVOID}", ""]
    return "\n".join(out)

def ref_prompt(code):
    per, flow, outfit, note = LOOK[code]
    return f"Full-body photorealistic character reference of {PEOPLE[per]['face']}, wearing {outfit}{REF_TAIL}"

def edit_prompt(code):
    per, flow, outfit, note = LOOK[code]
    return f"Same person, same face and hair, exactly. Now wearing {outfit}. Full body, plain light-grey studio background."

def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)

def used_scenes(code):
    return ", ".join(sc for sc, S in SCENES.items() if any(code in s[4] for s in S["shots"]))

# ───────────────────────── CỔNG KIỂM TRA (Quality Gate) ─────────────────────────
def gate():
    errs, warns = [], []
    prev_cam = None
    used = set()
    for sc, S in SCENES.items():
        seen = set()
        shots = S["shots"]
        for idx, s in enumerate(shots):
            code, name, mind, place, looks, cam, action, lines, extra = s
            timed, dur, cut = timing(s)
            if not code.startswith(sc + "-"): errs.append(f"{code}: mã shot không thuộc cảnh {sc}")
            if code in seen: errs.append(f"{code}: trùng mã shot")
            seen.add(code)
            if place not in PLACES: errs.append(f"{code}: bối cảnh {place} chưa khai báo")
            text = (cam + " " + action).lower()
            if re.search(r"smok|cigarette|banknote|cash|counts out|(stack|pile|bundle)s? of (folded |small |paper )*(notes|money)", text):
                warns.append(f"{code}: khói thuốc/cọc tiền trong khung — Flow hay chặn (bài học 12 của Bát Cơm Chờ Mẹ); đổi thành phong bì")
            if re.search(r"\bkiss(es|ing)? (him|her|on)|undress|naked|in bed together|slaps? (him|her)|punch|hits (him|her)", text):
                warns.append(f"{code}: cử chỉ thân mật hoặc bạo lực — Flow có thể chặn; tả bằng cử chỉ kín")
            for c in looks:
                if c not in LOOK and c not in PROPS and not is_x(c): errs.append(f"{code}: {c} không có trong LOOK/PROPS")
                if c in LOOK or c in PROPS: used.add(c)
            if dur is None: errs.append(f"{code}: thoại quá dài, vượt {OMNI_DURS[-1]} giây tối đa của script")
            elif dur < 5: errs.append(f"{code}: thời lượng {dur}s < 5s tối thiểu theo quy định bước 5 giây")
            for c, t in lines:
                if '"' in t or "“" in t: errs.append(f"{code}: thoại có ngoặc kép")
                if not is_x(c) and c not in looks: errs.append(f"{code}: người nói {c} không có trong khung (vi phạm 'đang nói phải thấy người')")
                if syl(t) > 12: warns.append(f"{code}: câu {syl(t)} âm tiết, dài hơn 12 — kiểm tra khẩu hình")
                _, v_desc, _ = speaker(c)
                if "Northern Hanoi Vietnamese" not in v_desc:
                    errs.append(f"{code}: thiếu khóa giọng Bắc Hà Nội cho người nói {c}")
            if len({c for c, _ in lines}) > 2: errs.append(f"{code}: hơn 2 người nói trong một shot")
            n_ref = len([c for c in looks if not is_x(c)]) + (1 if LOC.get(place) else 0)
            if n_ref > 7: errs.append(f"{code}: quá 7 ảnh tham chiếu (giới hạn Omni)")
            named = [c for c in looks if c in LOOK]
            if len(named) > 3: warns.append(f"{code}: {len(named)} nhân vật tham chiếu trong một shot — Omni có thể lẫn mặt, tạo 2 bản")
            pers = [LOOK[c][0] for c in named]
            if len(pers) != len(set(pers)): errs.append(f"{code}: một người xuất hiện với hai bộ đồ trong cùng shot")
            if "BeCom" in pers and re.match(r"(85mm|Macro)", cam): warns.append(f"{code}: trẻ em quay cận — nếu Flow chặn thì chuyển sang cỡ trung")
            for bad in ('"', "logo", "METACREW"):
                if bad in action: errs.append(f"{code}: hành động chứa '{bad}'")
            cont = continuity_spec(sc, idx, shots)
            if not cont["prev_5s"] or not cont["timed_beats"] or not cont["next_5s"] or not cont["transition_out"]:
                errs.append(f"{code}: thiếu quy định bước trước/sau 5 giây hoặc transition_out")
            for per in PEOPLE:
                if re.search(r"\b%s\b" % per, cam + " " + action + " " + cont["prev_5s"] + " " + cont["next_5s"]) and per not in pers:
                    errs.append(f"{code}: prompt/continuity nhắc {per} nhưng không đính — Omni sẽ tự vẽ một khuôn mặt lạ")
            m = re.search(r"from behind (\w+)", cam)
            if m:
                for c, _ in lines:
                    if c in LOOK and LOOK[c][0] == m.group(1):
                        errs.append(f"{code}: {m.group(1)} nói khi quay lưng về máy — không thấy khẩu hình")
            if not named and re.search(r"(woman's|man's) (hand|fingers)|hands sign", action):
                warns.append(f"{code}: cận tay của nhân vật nhưng không đính nhân vật — vết bỏng, đồng hồ, tay áo dễ sai")
            if len(named) > 1 and re.match(r"(She|He|Her|His)\b", action):
                warns.append(f"{code}: hai người trong khung mà hành động mở đầu bằng đại từ — gọi đúng tên tag")
            if lines and re.search(r"Macro|on the hands|on their hands|on his hands|on her hands|insert", cam):
                errs.append(f"{code}: có thoại nhưng máy chỉ quay tay/vật — không thấy khẩu hình")
            if lines and re.search(r"seen from behind|back to the camera|from behind (him|her)|behind her hand|turns her back|three-quarters away", cam + " " + action, re.I):
                errs.append(f"{code}: có thoại nhưng người nói quay lưng hoặc che miệng")
            if len(named) >= 2 and not re.search(r"\b(left|right|behind|over [a-z]+'s shoulder|foreground|background|opposite)\b", cam + " " + action, re.I):
                errs.append(f"{code}: có {len(named)} nhân vật nhưng thiếu chỉ định trái/phải hoặc trước/sau trong [CAMERA]")
            if place.startswith("QUAN") and ("PH1" in named or "PH2" in named):
                if re.search(r"phong[^,]*on the right", cam, re.I) and "counter" in cam.lower():
                    errs.append(f"{code}: phạm trục 180° quán — Phong sau quầy phải ở bên trái")
            if len(named) == 1 and not any(is_x(c) for c in looks) and not any(is_x(c) for c, _ in lines) and lines:
                if not eyeline(s):
                    errs.append(f"{code}: cận 1 người có thoại nhưng thiếu Eyeline")
            if prev_cam == (cam, tuple(looks)): warns.append(f"{code}: trùng cả cách đặt máy lẫn người với shot trước — đổi cỡ cảnh")
            prev_cam = (cam, tuple(looks))
    for c in list(LOOK) + list(PROPS):
        if c not in used: warns.append(f"{c} không được shot nào dùng")
    return errs, warns

# ─────────────────────────────── XUẤT FILE ───────────────────────────────
ACTS = {1: "Phần 1 · Lần thứ nhất", 2: "Phần 2 · Lần thứ hai", 3: "Phần 3 · Lần thứ ba", 4: "Phần 4 · Lần thứ tư", 5: "Kết"}
TEN = "Ba Lần Tha Thứ"

def flow_name(c):
    return LOOK[c][1] if c in LOOK else PROPS[c][0]

def refs(s):
    r = [flow_name(c) for c in s[4] if not is_x(c)]
    if LOC.get(s[3]): r.append(LOC[s[3]])
    return r

def who(c):
    return PEOPLE[LOOK[c][0]]["vn"] if not is_x(c) else x_name(c)

def main():
    only = sys.argv[1:] or list(SCENES)
    errs, warns = gate()
    data, md = [], [f"# {TEN} — Danh sách shot (bản V2 · Giọng Bắc Hà Nội + Continuity 5s trước/sau)", "",
                    "*Sinh bởi `_tools/build_phim.py`.* Flow: **Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash**, 16:9, 720p, x1, tối thiểu 5 giây/shot. "
                    f"Đính kèm đúng các nhân vật/bối cảnh/đạo cụ ghi ở mỗi shot. Tên trên Flow: `{PREFIX}-<shot> · <tên>`. "
                    "Mọi cảnh quay tạo 100% trên Google Flow; dựng local chỉ ghép và chạy hiệu ứng chuyển cảnh theo `transition_out`.", ""]
    tot_gen = tot_cut = 0
    part = {}
    for sc, S in SCENES.items():
        shots = S["shots"]
        md += [f"## Cảnh {sc} · {S['ten']}", f"*{S['khi']} · {S['noi']}*", "",
               "| Shot | Tạo (s) | Dùng (s) | Chuyển ra | Đính trên Flow | Thoại |", "|---|---|---|---|---|---|"]
        scene_md = [f"# Cảnh {sc} · {S['ten']}", "", f"**{ACTS[S['act']]}** · {S['khi']} · {S['noi']}", ""]
        flows = []
        for s in shots:
            for f in refs(s):
                if f not in flows: flows.append(f)
        scene_md += ["## Ảnh tham chiếu cần đính (tên trên Flow)", ""] + [f"- {f}" for f in flows] + ["",
                     "## Bảng shot", "", "| Shot | Tên | Tạo | Dùng | Chuyển ra | Máy | Hành động | Đính | Thoại |", "|---|---|---|---|---|---|---|---|---|"]
        for idx, s in enumerate(shots):
            timed, dur, cut = timing(s)
            cont = continuity_spec(sc, idx, shots)
            tr = cont["transition_out"]
            tr_short = f"{tr['type']} ({tr['video_s']}s / {tr['audio_mode']} {tr['audio_s']}s)"
            tot_gen += dur or 0; tot_cut += cut
            p = part.setdefault(S["act"], [0, 0, 0.0]); p[0] += 1; p[1] += dur or 0; p[2] += cut
            if sc in only:
                write(f"{FILM}/c{sc}/{s[0]}.txt", prompt(s, S["act"], S.get("grade"), sc=sc, idx=idx, shots=shots))
            att = ", ".join(refs(s)) or "— (Text-to-Video)"
            dl = " / ".join(f"{who(c)}: {t}" for c, t in s[7])
            md.append(f"| {s[0]} · {s[1]} | {dur} | {cut} | {tr_short} | {att} | {dl} |")
            scene_md.append(f"| {s[0]} | {s[1]} | {dur}s | {cut}s | {tr_short} | {s[5]} | {s[6]} | {att} | {dl} |")
            data.append(dict(shot=s[0], scene=sc, part=S["act"], name=s[1], duration_s=dur, cut_s=cut, place=s[3],
                             refs=refs(s), lines=[dict(speaker=(c if not is_x(c) else x_name(c)), text=t, start=a, end=b) for c, t, a, b in timed],
                             prev_5s=cont["prev_5s"], timed_beats=cont["timed_beats"], next_5s=cont["next_5s"], transition_out=tr,
                             prompt_file=f"{FILM}/c{sc}/{s[0]}.txt", model="omni_flash 1.2", aspect="16:9", resolution="720p"))
        md.append("")
        write(f"kich-ban/canh-{sc}.md", "\n".join(scene_md) + "\n")
    n = sum(len(S["shots"]) for S in SCENES.values())
    md.append(f"**Tổng {n} shot · tạo {tot_gen} giây ({tot_gen/60:.1f} phút · ~{tot_gen*3:,} tín dụng Flow ở x1) · "
              f"dùng khi dựng ≈ {tot_cut/60:.1f} phút.**")
    write(f"{FILM}/SHOTS.md", "\n".join(md) + "\n")
    write(f"{FILM}/shots.json", json.dumps(data, ensure_ascii=False, indent=1))

    # Bảng theo dõi tạo tay trên Flow: chỉ sinh lần đầu, để không ghi đè cột Trạng thái đã điền tay
    # Muốn sinh lại từ đầu (mất cột Trạng thái): CON_LAI=1 python3 .../build_phim.py
    if os.environ.get("CON_LAI") == "1" or not os.path.exists(os.path.join(ROOT, FILM, "CON_LAI.md")):
        cl = [f"# {TEN} · các shot cần tạo (V2 · Giọng Bắc Hà Nội + Continuity 5s trước/sau)", "",
              "Tạo từng shot trong Flow: **Video · Thành phần · 16:9 · Omni 1.2 Flash · 720p · x1**. Gắn đúng các thành phần trong cột "
              "*Thành phần*, dán toàn bộ file prompt, chỉnh thời lượng đúng cột *Giây* (tối thiểu 5s). "
              f"Đặt tên kết quả `{PREFIX}-<shot> · <tên>`. Làm xong từng phần thì soát ngay rồi mới sang phần sau.", "",
              "File này chỉ được script sinh một lần (hoặc khi đặt `CON_LAI=1`). Cột *Trạng thái* điền tay.", "",
              "**Tạo trước cho đoạn mở đầu Tua trước:** 13-06, 13-07, 08-11.", ""]
        cur = None
        for sc, S in SCENES.items():
            if S["act"] != cur:
                cur = S["act"]
                cl += [f"## {ACTS[cur]}", ""]
            cl += [f"### Cảnh {sc} · {S['ten']}", "", "| Shot | Tên | Giây | Chuyển ra | Thành phần (tên trên Flow) | File prompt | Trạng thái |", "|---|---|---|---|---|---|---|"]
            for idx, sh in enumerate(S["shots"]):
                tr = continuity_spec(sc, idx, S["shots"])["transition_out"]
                cl.append(f"| {sh[0]} | {sh[1]} | {timing(sh)[1]} | {tr['type']} | {', '.join(refs(sh)) or '—'} | c{sc}/{sh[0]}.txt | Chưa tạo |")
            cl.append("")
        write(f"{FILM}/CON_LAI.md", "\n".join(cl) + "\n")

    # README kịch bản
    rd = [f"# {TEN} — Kịch bản từng cảnh", "", "*Sinh bởi `_tools/build_phim.py` từ `CAU_CHUYEN.md`.*", "",
          f"**{len(SCENES)} cảnh · {n} shot · tạo {tot_gen}s (~{tot_gen*3:,} tín dụng Flow x1) · dựng ≈ {tot_cut/60:.1f} phút.**", "",
          "| Phần | Shot | Tạo (s) | Dùng khi dựng |", "|---|---|---|---|"]
    for a, (k, g, c) in part.items():
        rd.append(f"| {ACTS[a]} | {k} | {g} | {c/60:.1f} phút |")
    rd += ["", "| Cảnh | Tên | Phần | Thời điểm | Shot | Dùng (s) |", "|---|---|---|---|---|---|"]
    for sc, S in SCENES.items():
        rd.append(f"| [{sc}](canh-{sc}.md) | {S['ten']} | {ACTS[S['act']]} | {S['khi']} | {len(S['shots'])} | "
                  f"{round(sum(timing(s)[2] for s in S['shots']))} |")
    write("kich-ban/README.md", "\n".join(rd) + "\n")

    # Nhân vật Flow
    nv = [f"# {TEN} — Nhân vật, bộ đồ, đạo cụ và bối cảnh trên Flow", "",
          "*Sinh bởi `_tools/build_phim.py`.* Mỗi bộ đồ là **một nhân vật riêng trên Flow**, đặt đúng tên ở cột *Tên trên Flow*. "
          "Thứ tự tạo: (1) bộ gốc ★ của từng người bằng **Prompt đầy đủ** (Nano Banana Pro, ảnh dọc 9:16); (2) bộ còn lại: đính ảnh bộ gốc "
          "và dùng **Prompt sửa** để giữ nguyên khuôn mặt; (3) đạo cụ và bối cảnh: tạo ảnh ngang 16:9.", "",
          "## Khóa mặt và giọng Bắc Hà Nội chuẩn (bắt buộc)", "",
          "Mọi bộ đồ của cùng một người dùng **cùng một hồ sơ giọng Bắc Hà Nội tùy chỉnh lưu trên Flow** (`VOICE_FLOW_PROFILES`), tuyệt đối không dùng giọng gốc bỏ trống mô tả vùng miền. "
          "Riêng Trà: một giọng Bắc Hà Nội duy nhất cho cả lúc ngọt lẫn lúc rơi mặt nạ; khác biệt chỉ nằm ở tốc độ và ngữ điệu ghi trong [ACTION].", "",
          "| Tag | Nhân vật | Tên giọng Flow | Giọng nền | Mô tả giọng Bắc Hà Nội dán vào Flow | Ghi chú nhân vật Flow |", "|---|---|---|---|---|---|"]
    for k, p in PEOPLE.items():
        vp = VOICE_FLOW_PROFILES[k]
        nv.append(f"| `@{k}` | {p['vn']} | {vp['name']} | {vp['base']} | {vp['desc']} | {vp['note']} |")
    nv += ["", f"## {len(LOOK)} bộ đồ", "", "| Mã | Tên trên Flow | Cảnh dùng | Ghi chú | Prompt sửa (từ ảnh gốc) | Prompt đầy đủ |", "|---|---|---|---|---|---|"]
    for c, (per, flow, outfit, note) in LOOK.items():
        star = "★" in note
        nv.append(f"| {c}{' ★' if star else ''} | {flow} | {used_scenes(c)} | {note.replace('★ ', '')} | "
                  f"{'— (tạo bằng prompt đầy đủ)' if star else edit_prompt(c)} | {ref_prompt(c)} |")
    nv += ["", f"## {len(PROPS)} đạo cụ (ảnh tham chiếu riêng)", "", "| Mã | Tên trên Flow | Cảnh dùng | Prompt |", "|---|---|---|---|"]
    for c, (flow, desc) in PROPS.items():
        nv.append(f"| {c} | {flow} | {used_scenes(c)} | Photorealistic product-style reference photo of {desc}, on a plain light-grey background, soft even light, 16:9, 8K. No text, no logos. |")
    inv = {}
    for k, v in LOC.items(): inv.setdefault(v, []).append(k)
    nv += ["", f"## {len(inv)} bối cảnh (ảnh tham chiếu riêng, 16:9, không người)", "",
           "Tạo một ảnh cho mỗi bối cảnh bằng prompt dưới đây. Thời điểm và ánh sáng của từng shot đã ghi trong prompt shot, ảnh này chỉ khóa bố cục.", "",
           "| Tên trên Flow | Dùng cho bối cảnh trong script | Prompt |", "|---|---|---|"]
    locs_json = []
    for v, ks in inv.items():
        if v in LOC_EDIT_FROM:
            p_txt = (f"Edit from attached location image ({LOC_EDIT_FROM[v]}): keep the exact same phở shop layout, counter on the left, "
                     f"tables in the middle, curtained kitchen doorway on the right, cream tiled walls, completely empty with no people, 16:9, 8K, no readable text anywhere; "
                     f"now dressed for a launch party: a red ribbon across the doorway, gold and white balloons, flower stands with blank ribbons, "
                     f"hard white LED light, cold winter daylight outside.")
        else:
            clean_pl = (PLACES[ks[0]][0]
                        .replace("parents waiting on scooters blurred in the background", "empty tree-lined pavement outside the gate")
                        .replace("rows of red plastic chairs filled with parents", "rows of empty red plastic chairs")
                        .replace(", the audience in half darkness", ", the empty hall in half darkness"))
            p_txt = f"Photorealistic completely empty location reference, zero people anywhere, 16:9, 8K, no readable text anywhere: {clean_pl}"
        nv.append(f"| {v} | {', '.join(ks)} | {p_txt} |")
        locs_json.append(dict(name=v, places=ks, edit_from=LOC_EDIT_FROM.get(v), prompt=p_txt))
    unused_loc = [k for k in PLACES if k not in LOC]
    if unused_loc:
        nv += ["", "Bối cảnh chỉ dùng trong một cảnh, không cần ảnh tham chiếu: " + ", ".join(unused_loc) + "."]
    nv += ["", "## Cảnh nào dùng bộ nào", "", "| Cảnh | Bộ đồ và đạo cụ |", "|---|---|"]
    for sc, S in SCENES.items():
        u = []
        for s in S["shots"]:
            for c in s[4]:
                if c not in u and not is_x(c): u.append(c)
        nv.append(f"| {sc} | {', '.join(u)} |")
    write("NHAN_VAT_FLOW.md", "\n".join(nv) + "\n")

    refs_data = dict(
        voices=VOICE_FLOW_PROFILES,
        looks=[dict(code=c, person=per, name=flow, star=("★" in note),
                    voice=VOICE_FLOW_PROFILES[per]["base"].lower(),
                    voice_profile=VOICE_FLOW_PROFILES[per]["name"],
                    full=ref_prompt(c), edit=edit_prompt(c)) for c, (per, flow, outfit, note) in LOOK.items()],
        props=[dict(code=c, name=flow, prompt=f"Photorealistic product-style reference photo of {desc}, on a plain light-grey background, soft even light, 16:9, 8K. No text, no logos.")
               for c, (flow, desc) in PROPS.items()],
        locations=locs_json,
    )
    write(f"{FILM}/refs.json", json.dumps(refs_data, ensure_ascii=False, indent=1))

    kt = ["# Cổng kiểm tra tự động", "", f"Lỗi: **{len(errs)}** · Cảnh báo: **{len(warns)}**", ""]
    kt += [f"- ❌ {e}" for e in errs] + [f"- ⚠️ {w}" for w in warns]
    write(f"{FILM}/KIEM_TRA.md", "\n".join(kt) + "\n")
    print(n, "shot · tạo", tot_gen, "s (~", tot_gen * 3, "tín dụng x1) · dựng", round(tot_cut), "s ·", len(errs), "lỗi,", len(warns), "cảnh báo")
    for a, (k, g, c) in part.items(): print("  ", ACTS[a], k, "shot", g, "s tạo", round(c), "s dựng")
    for e in errs: print("LỖI", e)
    for w in warns: print("CB", w)

if __name__ == "__main__":
    main()
