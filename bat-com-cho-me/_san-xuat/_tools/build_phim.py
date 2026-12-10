#!/usr/bin/env python3
"""Bát Cơm Chờ Mẹ — sinh toàn bộ hồ sơ quay từ một nguồn duy nhất.

Chạy:  python3 bat-com-cho-me/_san-xuat/_tools/build_phim.py [01 02 ...]
Sinh:  NHAN_VAT_FLOW.md · kich-ban/README.md · kich-ban/canh-NN.md
       film/v1/cNN/NN-SS.txt (prompt dán thẳng vào Flow) · film/v1/SHOTS.md · film/v1/shots.json
       film/v1/KIEM_TRA.md (kết quả cổng kiểm tra tự động)

Chuẩn: Gemini Omni 1.2 Flash (1.1 bị Flow gỡ từ 8/12/2026) · Ingredients (Thành phần) · 16:9 · 720p · mỗi shot 4/6/8/10 giây.
Sửa kịch bản ở đây rồi chạy lại; không sửa tay các file sinh ra.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILM = "film/v1"
OMNI_DURS = tuple(range(3, 16))    # Omni 1.2 Flash (flowkit/docs/OMNI_FLASH.md): 3–15 giây, bước 1 giây
RATE = 3.6                          # âm tiết/giây khi nói (an toàn, < 4,5)
LEAD, GAP, TAIL = 0.5, 0.5, 0.9     # im lặng trước câu đầu, giữa hai câu, sau câu cuối

# ───────────────────────── NHÂN VẬT: khóa mặt + giọng ─────────────────────────
PEOPLE = {
 "AnhThat": dict(short="a 38-year-old Vietnamese construction worker", vn="Anh Thật", role="the husband, a construction worker",
   face="a gentle, weathered 38-year-old Vietnamese construction worker from the Northern countryside, lean and wiry, sun-darkened skin, "
        "short black hair with a few early grey strands at the temples, kind tired eyes with crow's feet, a quiet shy smile, "
        "rough calloused hands with pale lime-burn marks on the knuckles",
   voice="man of 38, soft low baritone, slow and plain, few words, never raises his voice"),
 "ChiHue": dict(short="a 34-year-old Vietnamese woman with a small mole above her lip", vn="Chị Huệ", role="the wife",
   face="an attractive 34-year-old Vietnamese woman from the Northern countryside, slim, oval face with high cheekbones, expressive "
        "almond eyes that look tired under the makeup, a small mole above the right corner of her lips, shoulder-length wavy "
        "dark-brown dyed hair",
   voice="woman of 34, bright clear mezzo voice, fast and restless, laughs easily, turns sharp when cornered"),
 "BeNa": dict(short="a 12-year-old Vietnamese girl with one uneven braid", vn="Na", role="their 12-year-old daughter",
   face="a serious, slender 12-year-old Vietnamese girl, thin face, big watchful dark eyes, a straight nose, long black hair in a "
        "single uneven self-made braid",
   voice="girl of 12, quiet clear voice, calm and grown-up beyond her age"),
 "BeBin": dict(short="a chubby 6-year-old Vietnamese boy with a missing front tooth", vn="Bin", role="their 6-year-old son",
   face="a chubby, cheerful 6-year-old Vietnamese boy, round face, big curious eyes, a short bowl haircut, one missing front baby tooth",
   voice="boy of 6, high small voice, slightly lisping, full of questions"),
 "BaSau": dict(short="a 66-year-old Vietnamese grandmother in a black velvet headband", vn="Bà Sáu", role="the husband's mother, the next-door neighbour",
   face="a sharp-tongued 66-year-old Vietnamese grandmother from the Northern countryside, thin and wiry, sunken cheeks, "
        "betel-darkened teeth, grey hair wrapped in a black velvet headband, hard eyes that soften around children",
   voice="woman of 66, rough nasal voice, blunt and fast, scolding"),
 "Long": dict(short="a 42-year-old Vietnamese man with slicked-back hair and a thin moustache", vn="Long", role="the pawnshop owner",
   face="a slick 42-year-old Vietnamese man, stocky, gel-slicked black hair combed back, a thin moustache, a smile that never reaches "
        "his narrow eyes",
   voice="man of 42, smooth husky voice, slow, smug and honeyed"),
 "BaTuLien": dict(short="a plump 55-year-old Vietnamese woman with permed hair", vn="Bà Tư Liên", role="the woman who hosts the card game",
   face="a plump 55-year-old Vietnamese woman, short permed hair, heavy-lidded shrewd eyes, thick gold rings on several fingers",
   voice="woman of 55, hoarse loud voice"),
}

# ─────────────── BỘ ĐỒ: mỗi bộ = một nhân vật riêng trên Flow (bài học V3) ───────────────
# mã: (người, tên trên Flow, bộ đồ, cảnh dùng, ghi chú)   ★ = bộ gốc tạo bằng prompt đầy đủ
LOOK = {
 "AT1": ("AnhThat", "Anh Thật · Áo công trình", "a faded navy-blue work jacket with grey reflective strips over a grey T-shirt, dusty khaki work trousers, "
         "cement-stained canvas shoes, an old dented orange hard hat", "03, 11, 12, 13", "★ Công trình, đi về trên đê"),
 "AT2": ("AnhThat", "Anh Thật · Sơ mi kẻ ở nhà", "a clean faded blue-and-white checked cotton shirt with sleeves rolled up, dark trousers, rubber sandals",
         "03, 04, 06", "Ở nhà cuối tuần (03 thay sau khi về; 06 lúc nấu)"),
 "AT3": ("AnhThat", "Anh Thật · Áo mưa đêm", "a dark-green rubber rain poncho dripping wet over the faded navy-blue work jacket, khaki work trousers, mud-splashed canvas shoes",
         "14", "Chạy xe trong mưa về trạm xá"),
 "AT4": ("AnhThat", "Anh Thật · Áo len xám", "an old grey hand-knitted wool sweater with a darned left elbow over a collared shirt, dark trousers, rubber sandals",
         "06, 07, 16, 17, 18", "Tối kỷ niệm (thay áo), mùa rét, kết"),
 "HU1": ("ChiHue", "Chị Huệ · Áo dạ đỏ đi chơi", "a fitted bright-red wool coat over a short black knit dress, sheer black tights, black heeled ankle boots, "
         "a shiny black imitation-leather handbag, bold red lipstick, large gold-coloured hoop earrings, loose wavy hair",
         "01, 02, 03, 05, 06, 07, 09, 12, 13, 14", "★ Đi chơi, chiếu bài, quán hát"),
 "HU2": ("ChiHue", "Chị Huệ · Đồ bộ ở nhà", "a pastel floral cotton two-piece house set, hair pinned up with a cheap plastic claw clip, rubber slippers, faint traces of old red lipstick",
         "04, 08", "Ở nhà ban ngày"),
 "HU3": ("ChiHue", "Chị Huệ · Đồng phục công nhân", "a plain light-blue factory worker's jacket and trousers with no logo or name tag, hair in a neat low ponytail held by "
         "a small pearl hair clip, no makeup, plain black flat shoes; a gold wedding band hanging on a thin red string around her neck",
         "18", "Ba tháng sau: gầy hơn, bình thản hơn"),
 "HU4": ("ChiHue", "Chị Huệ · Áo khoác giản dị", "a plain dark-brown padded jacket over a cream sweater, faded jeans, flat shoes, hair tied back, no makeup at all",
         "15, 16, 17", "Từ sau đêm trạm xá: bỏ son phấn"),
 "NA1": ("BeNa", "Na · Đồng phục", "a white school blouse with a red Young Pioneer neck scarf under a navy-blue cardigan, navy-blue trousers, worn white sneakers, "
         "a worn blue schoolbag", "03, 10, 12, 18", "★ Đi học"),
 "NA2": ("BeNa", "Na · Đồ ở nhà", "an oversized faded yellow T-shirt (an adult's hand-me-down) over a thin grey long-sleeve top, black three-quarter trousers, plastic sandals",
         "01, 05, 06, 12, 13, 17, 18", "Ở nhà, nấu cơm"),
 "NA3": ("BeNa", "Na · Áo mưa", "a transparent plastic raincoat over a pink sweater, black trousers soaked at the knees, red rubber boots, hair plastered by rain",
         "13, 14", "Đêm mưa đưa em đi trạm xá"),
 "BI1": ("BeBin", "Bin · Đồng phục lớp 1", "a white short-sleeved school shirt under a red zip-up jacket, navy shorts, a small yellow school cap, a little green dinosaur backpack",
         "10", "★ Đi học"),
 "BI2": ("BeBin", "Bin · Áo khủng long", "a green dinosaur-print long-sleeve T-shirt and matching trousers, plastic sandals",
         "01, 03, 06, 12, 16, 17, 18", "Ở nhà"),
 "BI3": ("BeBin", "Bin · Quấn chăn", "a dinosaur-print pyjama set wrapped in a thick red flowered cotton blanket, flushed cheeks, a damp folded cloth on his forehead",
         "13, 14", "Đêm sốt"),
 "BS1": ("BaSau", "Bà Sáu · Áo cánh nâu", "a faded brown traditional blouse with cloth buttons, loose black satin trousers, a black velvet headband wrapped around her hair, "
         "wooden clogs", "04, 08, 12, 16", "★ Thường ngày"),
 "BS2": ("BaSau", "Bà Sáu · Áo bông đêm", "a thick dark-green quilted jacket over the faded brown blouse, a woollen scarf over her head, holding a glowing kerosene storm lantern",
         "13", "Đêm mưa"),
 "LO1": ("Long", "Long · Sơ mi hoa", "an open-collared black silk shirt with a gold paisley print, a heavy gold chain, a big gold wristwatch, tight beige trousers, "
         "shiny pointed leather shoes", "01, 02, 06, 07, 09, 11, 15, 16", "★ Một bộ duy nhất"),
 "TL1": ("BaTuLien", "Bà Tư Liên · Áo nhung", "a maroon velvet blouse, black trousers, a folding paper fan", "01, 12", "★ Một bộ duy nhất"),
}

# ─────────── ĐẠO CỤ: ảnh tham chiếu riêng để không đổi hình giữa các shot (bài học di ảnh cảnh 16) ───────────
PROPS = {
 "P_LONGBAN": ("Đạo cụ · Lồng bàn", "a round green plastic dome food cover (lồng bàn) over a single white porcelain rice bowl on a low wooden table; it is the only food cover in the kitchen, never a woven or beige cover"),
 "P_HEO": ("Đạo cụ · Heo đất", "a small glossy green ceramic piggy bank with a coin slot and one ear mended with clear tape"),
 "P_HEOMOI": ("Đạo cụ · Heo đất mới", "a brand-new small glossy pink ceramic piggy bank with a coin slot"),
 "P_SOTAY": ("Đạo cụ · Sổ xanh của Na", "a small worn sky-blue school notebook with a plain blank white label on the cover and dog-eared pages, no readable writing"),
 "P_NHAN": ("Đạo cụ · Nhẫn cưới", "a plain, slightly scratched yellow-gold wedding band"),
 "P_KEP": ("Đạo cụ · Kẹp tóc ngọc trai", "a small cheap hair clip decorated with a row of five faux pearls"),
 "P_SODO": ("Đạo cụ · Sổ đỏ", "a closed pinkish-red land-use certificate booklet with worn corners and no readable text or emblem, wrapped in a faded blue cotton cloth"),
 "P_ANHCUOI": ("Đạo cụ · Ảnh cưới", "a dusty framed wedding photograph from thirteen years ago: a shy young groom of 25 in an ill-fitting grey suit and a "
               "radiant 21-year-old bride in a white wedding áo dài, the same two people as Anh Thật and Chị Huệ but much younger"),
 "P_XEMAY": ("Đạo cụ · Xe máy cũ", "an old red-and-cream step-through motorbike with no badges or logos, a cracked seat patched with tape, a wire basket on the front"),
 "P_XEDAP": ("Đạo cụ · Xe đạp của Na", "an old faded pink girl's bicycle with a metal rear rack and a wire front basket, no badges"),
}

# ───────────────────────────── BỐI CẢNH + ÂM THANH ─────────────────────────────
# Ánh sáng khóa theo bối cảnh (skill camera-guide: lighting consistency)
PLACES = {
 "BEP": ("The small brick kitchen-dining room of a poor but tidy village house in the Red River Delta: a two-burner gas stove beside an old clay "
         "wood stove, soot-dark pots on hooks, a low wooden table on a worn tiled floor, plastic stools, a buzzing fluorescent tube; evening, "
         "warm tungsten from a bare bulb over the stove mixed with cold fluorescent light.",
         "rice pot bubbling, a gecko clicking, distant village dogs"),
 "BEP_DEM": ("The same small village kitchen-dining room late at night: only the fluorescent tube on, cold blue-white light, deep shadows in the "
             "corners, the low wooden table cleared.", "a wall clock ticking, a mosquito whine, crickets outside"),
 "BEP_SANG": ("The same small village kitchen-dining room at early morning: pale grey dawn light through a small window, steam-less and cold.",
              "a rooster, a bicycle bell far away"),
 "NHA": ("The main room of the same village house: whitewashed walls with damp stains, a framed wedding photo on the wall, a small TV cabinet, "
         "a low wooden table with a woven mat, wooden doors open to the courtyard; soft daylight.", "a ceiling fan turning slowly, chickens outside"),
 "NHA_TOI": ("The main room of the same village house at night: a low wooden table set for a family meal on a woven mat on the floor, one "
             "warm tungsten bulb hanging above, wooden doors open to the dark courtyard.", "chopsticks on bowls, crickets, a gecko"),
 "NHA_DEM": ("The bedroom corner of the same village house at night: a wooden bed with a mosquito net, a plastic wardrobe, a canvas bag half-packed "
             "on the bed, one small lamp; cold dim light.", "near silence, rain dripping from the eaves"),
 "NA_GIUONG": ("A narrow wooden bed with a pink mosquito net in the children's corner of the village house at night, a thin cotton blanket; "
               "almost dark, lit only by a small flashlight or a phone screen.", "crickets, the soft breathing of a sleeping child"),
 "SAN": ("The small bare-earth-and-brick courtyard of the village house: a clothesline with children's clothes, a hand-pump well, potted chilli "
         "plants, a low brick wall with an iron gate; soft hazy morning sunlight of late autumn.", "sparrows, a neighbour's radio far off"),
 "CONG": ("The rusty iron gate of the village house opening onto a narrow concrete lane between low brick walls and banana trees; daylight.",
          "a motorbike passing in the lane, chickens"),
 "CONG_DEM": ("The rusty iron gate of the village house at night: one weak streetlamp down the lane, banana leaves black against a deep blue sky, "
              "the house dark behind.", "crickets, a dog barking far off, wind in banana leaves"),
 "NGO_DEM": ("The mouth of the narrow village lane at night where it meets the dike road: a single orange streetlamp, mist over the fields beyond.",
             "a scooter engine idling, crickets"),
 "DE_SANG": ("The top of a grassy Red River dike road at sunrise: harvested rice fields on one side, the wide river and sandbanks on the other, "
             "a thin morning mist, low golden sun.", "wind, a skylark, a motorbike engine"),
 "DE_CHIEU": ("The same Red River dike in late afternoon in deep winter: grey sky, cold wind bending the dry grass, the river pale and wide.",
              "strong cold wind, dry grass rustling"),
 "DE_XUAN": ("The Red River dike in spring: tall kapok trees in full red bloom, fallen red flowers on the road, young green rice, soft warm sunlight.",
             "birds, a light breeze"),
 "RAO": ("A low bamboo fence between two village houses, a small vegetable patch and a banana tree on one side; midday hazy sun.",
         "hens clucking, a radio playing faintly"),
 "RAO_DEM": ("The same low bamboo fence at night in cold driving rain, lit by a kerosene storm lantern.", "heavy rain, wind, a gate banging"),
 "NHA_BA": ("The dim front room of a grandmother's old tile-roofed house: a dark lacquered ancestral altar with candles, an incense bowl and a fruit "
            "tray (no portrait photo), below it a carved wooden chest; dusty beams of sunlight through wooden shutters.",
            "a clock ticking, a hen outside"),
 "SAN_BA": ("The grandmother's small brick courtyard with a jackfruit tree and a stone water jar; flat afternoon light.", "hens, wind"),
 "SOI": ("The back room of a village house during an evening card game among neighbours: a straw mat on the floor, women sitting "
         "cross-legged around it with playing cards, teacups and a few small paper notes, a slow ceiling fan, a single hanging bulb in a light "
         "haze; warm, murky, yellow-brown light.", "cards slapping on the mat, chatter and laughter, the ceiling fan"),
 "TIEM": ("A small pawnshop in a district town: a glass counter with gold jewellery under hard white light, a green metal safe, a cheap wall "
          "clock, a tinted glass door to the street; harsh cold light with a pink neon glow from outside.",
          "the hum of a fridge, motorbikes passing outside"),
 "TIEM_NGOAI": ("The street outside the same small pawnshop at night: a tinted glass door glowing pink and white, motorbikes parked on the "
                "pavement, wet asphalt.", "town traffic, a dull bass thump far away"),
 "KARAOKE": ("A cheap private karaoke room in a district town: a padded purple sofa, a low glass table with fruit plates and beer cans with no "
             "labels, a big screen showing only abstract coloured lights, purple and blue neon.", "a dull muffled bass thump through the walls"),
 "KARAOKE_NGOAI": ("The corridor outside the karaoke rooms: a narrow hallway with a tinted glass panel in a door, purple light spilling out.",
                   "a dull muffled bass thump through the door"),
 "CONGTRUONG": ("A half-built concrete apartment block in Hà Nội at night: bare concrete pillars, rebar, bamboo scaffolding, harsh white "
                "floodlights, the city glowing beyond.", "a generator humming, distant traffic, metal clanking"),
 "TRUONG": ("The gate of a small village primary school in cold rain late in the afternoon: a tiled gate roof, a puddled schoolyard, "
            "the last parents' raincoats disappearing down the road; grey wet light.", "steady rain on the tiles, a motorbike leaving"),
 "DUONG_TRUONG": ("A flooded concrete village road between rice fields in cold rain, grey sky, puddles reflecting the light.", "rain, splashing footsteps"),
 "DUONG_MUA": ("A dark village road at night in heavy cold rain and wind, mud and puddles, a line of bamboo bending in the gusts, only the weak "
               "headlamp of a bicycle and flashes of distant lightning.", "heavy rain, wind howling, a bicycle chain rattling"),
 "TRAMYTE": ("The small treatment room of a commune health station at night: whitewashed walls, a metal bed with a thin mattress, an IV stand, "
             "one fluorescent tube, rain on the window; cold pale light.", "rain on the window, the tube buzzing"),
 "TRAMYTE_CUA": ("The open doorway of the same commune health station at dawn: blue-grey light outside, wet steps, mist.", "dripping water, a rooster"),
 "DAULANG": ("A roadside bus stop at the village entrance at dawn: a concrete shelter, a banyan tree, mist over the fields, the highway empty.",
             "a coach engine approaching, birds"),
 "LOP": ("A secondary-school classroom set up for a parents' meeting: rows of small wooden desks, parents seated, a blackboard with nothing written "
         "on it, open windows with green trees; bright soft morning light.", "a quiet murmur of parents, a fan"),
 "LOP_NGOAI": ("The school corridor outside the same classroom, looking in through an open window.", "children's voices far off"),
 "SAN_CHIEU": ("The doorstep of the village house in late afternoon of spring: warm golden light, the courtyard swept clean.", "sparrows, a breeze"),
}

# Ảnh bối cảnh trên Flow (đính kèm để giữ nhà, ngõ, tiệm... giống nhau giữa các shot)
LOC = {"BEP": "Bối cảnh · Bếp nhà Thật", "BEP_DEM": "Bối cảnh · Bếp nhà Thật", "BEP_SANG": "Bối cảnh · Bếp nhà Thật",
       "NHA": "Bối cảnh · Nhà trong nhà Thật", "NHA_TOI": "Bối cảnh · Nhà trong nhà Thật",
       "SAN": "Bối cảnh · Sân nhà Thật", "SAN_CHIEU": "Bối cảnh · Sân nhà Thật",
       "CONG": "Bối cảnh · Cổng nhà Thật", "CONG_DEM": "Bối cảnh · Cổng nhà Thật",
       "SOI": "Bối cảnh · Chiếu bài nhà bà Tư Liên", "TIEM": "Bối cảnh · Tiệm cầm đồ", "KARAOKE": "Bối cảnh · Phòng karaoke",
       "NHA_BA": "Bối cảnh · Nhà bà Sáu", "TRAMYTE": "Bối cảnh · Trạm y tế xã",
       "DE_SANG": "Bối cảnh · Đê sông Hồng", "DE_CHIEU": "Bối cảnh · Đê sông Hồng", "DE_XUAN": "Bối cảnh · Đê sông Hồng",
       "TRUONG": "Bối cảnh · Cổng trường tiểu học", "CONGTRUONG": "Bối cảnh · Công trường Hà Nội"}
VOICE = {"AnhThat": "Algieba", "ChiHue": "Autonoe", "BeNa": "Leda", "BeBin": "Fenrir", "BaSau": "Gacrux", "Long": "Algenib", "BaTuLien": "Kore"}

GRADE = {1: "Grade: warm but muted autumn tones.", 2: "Grade: cooler, desaturated early-winter tones.",
         3: "Grade: cold blue-grey winter night tones, deep shadows.", 4: "Grade: soft warm spring tones, gentle and hopeful."}

CINE = ("Feature-film cinematography for a premium Vietnamese rural family drama: shot on ARRI Alexa 35 with Cooke S4/i lenses, 24 fps, "
        "16:9 full frame without letterbox bars; motivated natural light, layered depth with foreground elements, rich true-to-life Vietnamese "
        "skin tones, fine 35mm grain, shallow depth of field. Restrained, truthful acting with micro-expressions, like an award-winning Asian "
        "festival film; never CGI, never a video game, never an advertisement.")

AVOID = ("On-screen text, TV channel logos or broadcaster bugs in any corner, character names written on screen, subtitles, captions, logos, "
         "watermarks, brand badges on motorbikes, cars or phones, readable writing on paper, booklets, phone screens or signs; any cut or second "
         "camera angle; the same person appearing twice, twins or look-alike doubles; extra people in focus; distorted hands or fused fingers; "
         "bodies merging in an embrace; face, hair or costume changes; plastic or waxy skin; flashing or cutting to an attached reference "
         "portrait or a plain grey studio backdrop; repeated, echoed or stuttered words; an off-screen narrator; background music; a "
         "recognisable song; Southern or Central Vietnamese accents.")

REF_TAIL = ("; plain light-grey studio background, soft even daylight, natural skin texture with pores and fine wrinkles, realistic proportions, 8K. "
            "Not resembling any real person.")

# ─────────────────────────────────── CẢNH ───────────────────────────────────
# shot: (mã, tên, giây tối thiểu, bối cảnh, [bộ đồ/đạo cụ], máy quay, hành động, [(người nói, câu)], âm thanh thêm)
# người nói = mã bộ đồ có mặt trong khung (quy tắc: nhân vật đang nói luôn ở trong hình),
#             hoặc "X|mô tả người qua đường đứng trong khung|giọng"
T = lambda c, s: (c, s)
TEACHER = "X|an unnamed young female teacher in a light-blue áo dài holding a black umbrella, standing beside BeBin, her face clearly visible|woman of 25, gentle worried voice"
NURSE = "X|an unnamed middle-aged female nurse in a white coat, standing at the bed, her face clearly visible|woman of 45, calm brisk voice"

SCENES = {
"01": dict(act=1, ten="Phần mẹ", khi="Tối thứ Năm, giữa tháng Mười", noi="Bếp nhà Thật · chiếu bài nhà bà Tư Liên", shots=[
 ("01-01", "Nồi cơm sôi", 4, "BEP", [], "Macro insert on the rice pot on the gas stove, locked off", "The aluminium lid jitters and steam curls up into the dim kitchen", [], "the pot lid rattling"),
 ("01-02", "Bốn cái bát", 4, "BEP", ["NA2"], "35mm medium-wide at table height, locked off", "BeNa sets four bowls and four pairs of chopsticks on the low table, alone, carefully and neatly", [], ""),
 ("01-03", "Phần mẹ", 4, "BEP", ["NA2", "P_LONGBAN"], "65mm close-up on her hands and face, locked off",
  "BeNa scoops rice into the fourth bowl, adds the best piece of fried fish, and covers it with the green plastic dome food cover", [T("NA2", "Phần mẹ.")], ""),
 ("01-04", "Mẹ có về không", 6, "BEP", ["BI2", "NA2"], "50mm two-shot across the low table, locked off",
  "BeBin, chopsticks clenched in his fist, asks hopefully; BeNa answers without looking up from her bowl",
  [T("BI2", "Tối nay mẹ có về ăn cơm không chị?"), T("NA2", "Có. Mẹ đi họp hội phụ nữ.")], ""),
 ("01-05", "Quân bài đập chiếu", 4, "SOI", ["HU1"], "Top-down overhead shot on the straw mat, subtle handheld",
  "ChiHue's hand with red-painted nails slaps a fan of playing cards down onto the mat between piles of folded paper money; other players' hands soft at the frame edges", [], "a sharp card slap"),
 ("01-06", "Ù rồi", 4, "SOI", ["HU1"], "50mm medium close-up in the soft haze of the hanging bulb, locked off",
  "ChiHue throws her head back laughing, fans her winning hand of cards out on the mat and points around the circle in triumph", [T("HU1", "Ù rồi! Chung đi các bà!")], ""),
 ("01-07", "Điện thoại rung", 4, "SOI", ["HU1"], "Macro insert on the mat, shallow focus",
  "Her phone buzzes beside the money, its screen glowing with an unreadable caller; her red-nailed hand flips it face down", [], "a phone vibrating on straw"),
 ("01-08", "Kệ nó", 6, "SOI", ["TL1", "HU1"], "35mm two-shot, BaTuLien fanning herself on the left, ChiHue on the right, locked off",
  "BaTuLien nods at the buzzing phone; ChiHue waves it off and picks up new cards",
  [T("TL1", "Con bé nhà mày gọi kìa."), T("HU1", "Kệ nó. Đang đỏ.")], ""),
 ("01-09", "Theo một cửa", 6, "SOI", ["LO1", "HU1"], "50mm over-the-shoulder from behind Long, ChiHue sharp, locked off",
  "Long crouches beside ChiHue and sets a thick stack of folded notes by her knee with a slow smile", [T("LO1", "Chị Huệ đỏ thế, cho em theo một cửa.")], ""),
 ("01-10", "Nụ cười được nịnh", 4, "SOI", ["HU1"], "85mm close-up, slow push-in",
  "ChiHue looks at the money, then up at him; a flattered, dangerous half-smile spreads across her face", [], ""),
 ("01-11", "Bát cơm úp lồng bàn", 6, "BEP_DEM", ["P_LONGBAN"], "50mm medium-wide from the doorway, locked off; the low table and the green food cover fill the lower third of the frame",
  "Hours later the kitchen is empty; the bright green plastic dome food cover sits alone on the cleared table under the cold tube light; nothing moves", [], ""),
]),
"02": dict(act=1, ten="Nhẫn cưới", khi="Chiều thứ Sáu", noi="Tiệm cầm đồ thị trấn huyện", shots=[
 ("02-01", "Tủ kính vàng", 4, "TIEM", [], "Macro slow dolly along the glass counter", "Gold chains and rings glitter under hard white light; a pink neon glow reflects in the glass", [], ""),
 ("02-02", "Đẩy nhẫn qua kính", 4, "TIEM", ["HU1", "P_NHAN"], "65mm close-up on the counter, locked off",
  "ChiHue slides her plain gold wedding band across the glass, then hesitates with one fingertip still resting on it", [], ""),
 ("02-03", "Nhẫn cưới mà cũng cầm", 6, "TIEM", ["LO1", "HU1", "P_NHAN"], "50mm two-shot across the counter, locked off",
  "Long picks up the ring, weighs it in his palm and looks at her with amused pity", [T("LO1", "Nhẫn cưới mà cũng mang cầm à chị?")], ""),
 ("02-04", "Hỏi lắm", 4, "TIEM", ["HU1"], "85mm close-up, locked off", "ChiHue snaps at him, avoiding his eyes", [T("HU1", "Cầm thì cầm, hỏi lắm.")], ""),
 ("02-05", "Gấp ba", 6, "TIEM", ["LO1", "HU1"], "Over-the-shoulder from behind ChiHue, 50mm, Long sharp, locked off",
  "Long slides a white envelope across the glass counter to her with a slow, generous smile", [T("LO1", "Chị cứ cầm lấy. Lúc nào có thì trả em.")], ""),
 ("02-06", "Bàn tay trên tay", 4, "TIEM", ["LO1", "HU1"], "Macro insert on the glass counter, only the two hands and the white envelope in frame; behind them the evening shop is a soft blur of pink neon and cold white light",
  "Long's ringed hand comes to rest on top of her red-nailed hand over the white envelope; her hand stays where it is", [], ""),
 ("02-07", "Anh Long tốt thế", 4, "TIEM", ["HU1"], "85mm close-up, locked off", "ChiHue laughs nervously, her cheeks flushing",
  [T("HU1", "Anh Long tốt thế, ai chịu nổi.")], ""),
 ("02-08", "Có sổ đỏ không", 4, "TIEM", ["LO1", "HU1"], "Over-the-shoulder from behind ChiHue, 50mm, Long sharp, locked off",
  "Long leans on the counter and gives her a long, warm smile as she turns to leave", [T("LO1", "Chị cần gì cứ qua em nhé.")], ""),
]),
"03": dict(act=1, ten="Bố về", khi="Sáng thứ Bảy", noi="Đê sông · sân nhà", shots=[
 ("03-01", "Xe máy trên đê", 6, "DE_SANG", ["AT1", "P_XEMAY"], "Wide lateral tracking shot along the dike, low golden sun behind",
  "AnhThat rides the old red-and-cream motorbike along the dike road at sunrise, a net bag of oranges swinging from the handlebar", [], "the small motorbike engine"),
 ("03-02", "Na ký giấy", 4, "SAN", ["NA1"], "50mm medium shot, locked off",
  "BeNa sits on the doorstep in her school uniform signing a school form on her knee with a ballpoint pen, pressing hard; the paper is blank-looking and unreadable", [], ""),
 ("03-03", "Bố về rồi đây", 4, "SAN", ["AT1", "NA1", "P_XEMAY"], "35mm wide from the house doorway, locked off",
  "AnhThat wheels the motorbike in through the gate and smiles; BeNa quickly hides the paper behind her back", [T("AT1", "Bố về rồi đây.")], ""),
 ("03-04", "Con ký thay", 6, "SAN", ["AT1", "NA1"], "50mm two-shot, locked off",
  "AnhThat gently takes the paper from behind her back; BeNa looks down at her shoes", [T("NA1", "Mẹ bận. Con ký thay rồi bố ạ.")], ""),
 ("03-05", "Gấp tờ giấy", 4, "SAN", ["AT1"], "85mm close-up, locked off",
  "AnhThat looks at the paper for a long beat, swallows, then folds it carefully into his shirt pocket", [], ""),
 ("03-06", "Hàn quai dép", 6, "SAN", ["AT2", "BI2"], "50mm low two-shot at child height, locked off",
  "AnhThat, now in his home shirt, squats and melts the broken strap of a small plastic sandal with a lighter, pressing it together; BeBin watches amazed",
  [T("BI2", "Bố giỏi thế! Mẹ bảo vứt đi.")], "a lighter clicking"),
 ("03-07", "Huệ về muộn", 4, "CONG", ["HU1"], "35mm wide from inside the courtyard, locked off",
  "Late morning: ChiHue walks in through the gate still in last night's red coat, sunglasses pushed up, yawning", [], ""),
 ("03-08", "Kẹp tóc ngọc trai", 6, "SAN", ["AT2", "HU1", "P_KEP"], "50mm two-shot, locked off",
  "AnhThat holds out a small pearl hair clip on his rough palm; ChiHue takes it with a distracted smile", [T("AT2", "Anh mua ở chợ công trình. Em cài thử.")], ""),
 ("03-09", "Tiền điện", 6, "SAN", ["AT2", "HU1"], "65mm over-the-shoulder from behind AnhThat, locked off",
  "ChiHue drops the hair clip into her coat pocket without looking, then holds out her open palm towards him as she asks; AnhThat looks at her hand for a moment and reaches into his shirt pocket",
  [T("HU1", "Anh có lương chưa? Em đóng tiền điện.")], ""),
 ("03-10", "Bàn tay còn ngửa", 4, "SAN", ["AT2"], "85mm close-up, locked off",
  "AnhThat watches her walk into the house, his empty hand still open where the envelope was", [], ""),
]),
"04": dict(act=1, ten="Bên kia rào tre", khi="Trưa thứ Bảy", noi="Rào tre giữa hai nhà · nhà trong", shots=[
 ("04-01", "Gọi qua rào", 4, "RAO", ["BS1"], "50mm medium shot over the bamboo fence, locked off",
  "BaSau spits red betel juice into the vegetable patch and calls across the fence", [T("BS1", "Thật! Sang đây mẹ bảo.")], ""),
 ("04-02", "Đêm nào cũng ngồi", 6, "RAO", ["BS1", "AT2"], "50mm two-shot across the fence, locked off",
  "AnhThat comes to the fence; BaSau lowers her voice and jabs a finger toward the lane", [T("BS1", "Vợ mày đêm nào cũng ngồi nhà Tư Liên.")], ""),
 ("04-03", "Đi làm thêm", 4, "RAO", ["AT2"], "65mm close-up, locked off", "AnhThat answers quietly, eyes down", [T("AT2", "Cô ấy đi làm thêm, mẹ ạ.")], ""),
 ("04-04", "Son đỏ như cờ", 4, "RAO", ["BS1"], "85mm close-up, locked off", "BaSau snorts with contempt", [T("BS1", "Làm thêm gì mà son đỏ như cờ!")], ""),
 ("04-05", "Gói xôi", 6, "RAO", ["BS1", "AT2"], "50mm two-shot, locked off",
  "BaSau shoves a banana-leaf parcel of sticky rice over the fence into his hands", [T("BS1", "Nhà này nghèo nhưng chưa nợ ai đồng nào.")], ""),
 ("04-06", "Ảnh cưới", 4, "NHA", ["P_ANHCUOI"], "50mm slow push-in on the wall", "The dusty framed wedding photo hangs slightly crooked on the damp-stained wall", [], ""),
 ("04-07", "Ngón tay trống", 4, "NHA", ["HU2"], "Macro insert on her hands, shallow focus",
  "ChiHue peels an orange at the low table; her ring finger is bare, with a pale band of skin where a ring used to be", [], ""),
 ("04-08", "Nhẫn đâu", 4, "NHA", ["AT2"], "85mm close-up, locked off", "AnhThat's eyes stop on her hand; he asks very softly", [T("AT2", "Nhẫn cưới của em đâu?")], ""),
 ("04-09", "Tháo ra rửa bát", 4, "NHA", ["HU2"], "65mm close-up, locked off", "ChiHue keeps peeling, too quickly, not meeting his eyes",
  [T("HU2", "Em tháo ra rửa bát. Để trong tủ.")], ""),
 ("04-10", "Gật đầu", 4, "NHA", ["AT2"], "85mm close-up, very slow push-in", "AnhThat nods slowly, says nothing, and looks back at the wedding photo", [], ""),
]),
"05": dict(act=1, ten="Con heo đất", khi="Khuya thứ Tư tuần sau", noi="Bếp nhà Thật", shots=[
 ("05-01", "Về lúc nửa đêm", 4, "CONG_DEM", ["HU1"], "35mm wide, locked off", "ChiHue slips through the gate at midnight with her heeled boots in her hand, mascara smudged", [], "the gate creaking softly"),
 ("05-02", "Túi rỗng", 6, "BEP_DEM", ["HU1"], "50mm medium shot, locked off",
  "ChiHue turns her handbag upside down over the table: only a lipstick and a few coins fall out; she whispers to herself", [T("HU1", "Ván cuối… chỉ cần ván cuối.")], "coins rolling"),
 ("05-03", "Con heo trên kệ", 4, "BEP_DEM", ["P_HEO"], "50mm slow push-in", "On a wooden shelf the green ceramic piggy bank sits beside a jar of salt", [], ""),
 ("05-04", "Đập heo", 6, "BEP_DEM", ["HU1", "P_HEO"], "50mm medium shot, locked off",
  "ChiHue wraps the piggy bank in a towel and knocks it once against the table edge; it breaks and small folded notes spill out", [], "a muffled ceramic crack"),
 ("05-05", "Na ở cửa", 4, "BEP_DEM", ["NA2"], "85mm close-up in the dark doorway, backlit", "BeNa stands barefoot in the doorway, watching, perfectly still", [], ""),
 ("05-06", "Mẹ mượn", 6, "BEP_DEM", ["HU1", "NA2"], "50mm two-shot, locked off", "ChiHue freezes with the notes in her fist, then forces a bright smile",
  [T("HU1", "Mẹ mượn. Mai mẹ trả gấp đôi.")], ""),
 ("05-07", "Vâng", 4, "BEP_DEM", ["NA2"], "85mm close-up, locked off", "BeNa answers in a flat whisper and turns back into the dark", [T("NA2", "Vâng.")], ""),
 ("05-08", "Nhặt mảnh vỡ", 6, "BEP_DEM", ["HU1"], "35mm wide, high angle, locked off",
  "Alone, ChiHue sweeps the green ceramic shards into her palm; her hands shake", [], ""),
 ("05-09", "Mẹ nợ con", 6, "NA_GIUONG", ["NA2", "P_SOTAY"], "65mm close-up under the blanket, flashlight glow",
  "Under her blanket BeNa writes in the blue notebook by flashlight, whispering the words as she writes; the page is not readable",
  [T("NA2", "Mẹ nợ con: một con heo đất.")], "a pen scratching"),
]),
"06": dict(act=2, ten="Mười ba năm", khi="Tối thứ Bảy, đầu tháng Mười Một", noi="Nhà Thật · quán karaoke thị trấn", shots=[
 ("06-01", "Canh cua rau đay", 6, "BEP", ["AT2"], "50mm medium shot, slow push-in",
  "AnhThat cooks crab soup with jute leaves and fries round eggplants, sleeves rolled, humming quietly", [], "oil sizzling"),
 ("06-02", "Áo sơ mi trắng", 4, "NHA", ["AT4", "P_ANHCUOI"], "65mm medium close-up, locked off",
  "AnhThat, now in a clean collared shirt under his grey sweater, smooths his hair in front of the wedding photo", [], ""),
 ("06-03", "Nấu nhiều thế", 6, "NHA_TOI", ["AT4", "BI2"], "50mm two-shot, locked off", "BeBin stares at the dishes on the table and asks",
  [T("BI2", "Bố ơi, sao hôm nay nấu nhiều thế?")], ""),
 ("06-04", "Mười ba năm", 6, "NHA_TOI", ["AT4"], "85mm close-up, locked off", "AnhThat smiles shyly as he answers",
  [T("AT4", "Hôm nay bố mẹ cưới nhau được mười ba năm.")], ""),
 ("06-05", "Tin nhắn", 6, "NHA_TOI", ["AT4"], "Close-up over his shoulder onto the phone, shallow focus",
  "His phone lights up with a short unreadable message; he reads it aloud softly to himself", [T("AT4", "Em bận… anh với các con ăn trước.")], "a message chime"),
 ("06-06", "Ba bố con ăn", 6, "NHA_TOI", ["AT4", "NA2", "BI2", "P_LONGBAN"], "35mm wide, locked off",
  "The three of them eat in silence around the low table; the fourth bowl stays covered by the green food cover", [], ""),
 ("06-07", "Nổ máy", 4, "CONG_DEM", ["AT4", "P_XEMAY"], "35mm wide, locked off",
  "AnhThat kick-starts the old motorbike at the gate and rides off into the dark lane", [], "the engine sputtering to life"),
 ("06-08", "Qua ô kính", 6, "KARAOKE", ["LO1", "HU1"], "Long telephoto through the tinted glass panel of the door, partly obscured by the frame",
  "Inside, Long's arm is around ChiHue's shoulders; they lean close, smiling silently, sharing one microphone under purple light", [], ""),
 ("06-09", "Thật đứng lặng", 4, "KARAOKE_NGOAI", ["AT4"], "85mm close-up, purple light on his face, locked off",
  "AnhThat stands at the glass; his eyes glisten without a tear falling; he swallows hard twice", [], ""),
 ("06-10", "Quay đi", 6, "KARAOKE_NGOAI", ["AT4"], "35mm wide down the corridor, locked off",
  "AnhThat turns away from the door and walks slowly back down the purple corridor without going in", [], ""),
]),
"07": dict(act=2, ten="Đầu ngõ", khi="Khuya cùng đêm", noi="Đầu ngõ · cổng nhà", shots=[
 ("07-01", "Xe Long thả", 6, "NGO_DEM", ["LO1", "HU1"], "Long telephoto from far down the lane, locked off",
  "A big scooter stops under the orange streetlamp; ChiHue climbs off, Long squeezes her hand, then rides away", [], "a scooter pulling away"),
 ("07-02", "Ngồi ở cổng", 4, "CONG_DEM", ["AT4", "P_XEMAY"], "50mm medium shot, locked off", "AnhThat sits sideways on the motorbike at the gate in the dark, waiting", [], ""),
 ("07-03", "Em ăn cơm chưa", 4, "CONG_DEM", ["AT4", "HU1"], "50mm two-shot, locked off",
  "ChiHue stops dead when she sees him; he speaks first, gently", [T("AT4", "Em ăn cơm chưa?")], ""),
 ("07-04", "Rình em à", 4, "CONG_DEM", ["HU1"], "85mm close-up, locked off", "ChiHue's chin lifts, defensive", [T("HU1", "Anh rình em đấy à?")], ""),
 ("07-05", "Anh thấy rồi", 4, "CONG_DEM", ["AT4"], "85mm close-up, locked off", "AnhThat answers without anger", [T("AT4", "Anh thấy rồi. Ở quán hát.")], ""),
 ("07-06", "Như cái bóng", 6, "CONG_DEM", ["HU1"], "65mm close-up, slow push-in", "ChiHue's voice breaks between anger and tears",
  [T("HU1", "Anh đi biền biệt. Em ở cái nhà này như cái bóng.")], ""),
 ("07-07", "Chưa ai hỏi", 6, "CONG_DEM", ["HU1"], "100mm extreme close-up of her face from brow to chin, locked off", "Tears run through her makeup; she wipes them roughly",
  [T("HU1", "Mười ba năm, chưa ai hỏi em muốn gì.")], ""),
 ("07-08", "Thế em muốn gì", 4, "CONG_DEM", ["AT4"], "85mm close-up, locked off", "AnhThat asks it simply, really wanting to know", [T("AT4", "Thế em muốn gì?")], ""),
 ("07-09", "Đừng hỏi", 6, "CONG_DEM", ["HU1", "AT4"], "35mm two-shot, locked off",
  "ChiHue shakes her head, walks past him through the gate into the dark house", [T("HU1", "Em xin anh. Đừng hỏi.")], ""),
 ("07-10", "Một mình", 6, "CONG_DEM", ["AT4", "P_XEMAY"], "Wide high angle, locked off",
  "AnhThat stays alone at the gate under the weak streetlamp, motionless, banana leaves stirring above him", [], ""),
]),
"08": dict(act=2, ten="Cái tráp của bà", khi="Một ngày giữa tháng Mười Một", noi="Nhà bà Sáu", shots=[
 ("08-01", "Bà đi chợ", 4, "SAN_BA", ["BS1"], "35mm wide, locked off", "BaSau shuffles out of her courtyard gate with a bamboo market basket on her arm", [], "wooden clogs on brick"),
 ("08-02", "Lẻn cửa sau", 4, "NHA_BA", ["HU2"], "35mm from inside the dim room toward the back door, locked off",
  "ChiHue slips in through the back door and glances over her shoulder", [], "a door creaking"),
 ("08-03", "Mở tráp", 4, "NHA_BA", ["HU2"], "50mm medium shot, locked off", "ChiHue kneels before the carved wooden chest under the altar and lifts the heavy lid", [], ""),
 ("08-04", "Cuốn sổ đỏ", 4, "NHA_BA", ["HU2", "P_SODO"], "Macro insert, shallow focus",
  "Her hands unfold the faded blue cloth: inside lies the pinkish-red land booklet", [], ""),
 ("08-05", "Do dự", 4, "NHA_BA", ["HU2"], "85mm close-up, locked off", "ChiHue holds her breath, eyes lifting to the altar candles, the booklet against her chest", [], ""),
 ("08-06", "Nhét vào áo", 4, "NHA_BA", ["HU2"], "50mm medium shot, locked off", "She tucks the booklet inside her blouse, closes the chest and hurries out", [], ""),
 ("08-07", "Gói vải lép", 4, "NHA_BA", ["BS1"], "50mm medium shot, locked off",
  "Later: BaSau opens the chest and lifts out the faded blue cloth bundle; it hangs flat and empty", [], ""),
 ("08-08", "Đứa nào lấy", 4, "SAN_BA", ["BS1"], "35mm wide, locked off", "BaSau rushes into her courtyard holding the empty cloth and shouts at the whole lane",
  [T("BS1", "Đứa nào lấy sổ đỏ nhà tao?")], ""),
 ("08-09", "Huệ sững người", 4, "BEP", ["HU2"], "85mm close-up, locked off",
  "In her own kitchen across the fence, ChiHue freezes with a ladle in her hand", [], ""),
]),
"09": dict(act=2, ten="Hạn đến rằm", khi="Tối cùng ngày", noi="Tiệm cầm đồ thị trấn", shots=[
 ("09-01", "Đặt gói vải", 6, "TIEM", ["HU1", "LO1", "P_SODO"], "50mm two-shot across the counter, locked off",
  "ChiHue puts the blue cloth bundle on the glass counter and pushes it toward Long", [T("HU1", "Anh giúp em lần này thôi.")], ""),
 ("09-02", "Long lật sổ", 4, "TIEM", ["LO1", "P_SODO"], "85mm close-up, locked off", "Long opens the booklet slowly; his smile widens", [], ""),
 ("09-03", "Hạn rằm", 8, "TIEM", ["LO1", "HU1"], "Over-the-shoulder from behind ChiHue, 50mm, Long sharp, locked off",
  "Long slides a sheet of paper and a pen toward her", [T("LO1", "Chị ký vào đây. Hạn là rằm tháng Chạp.")], ""),
 ("09-04", "Ký", 4, "TIEM", ["HU1"], "Macro insert on the paper, shallow focus", "Her hand signs quickly; the pen trembles; nothing on the paper is readable", [], ""),
 ("09-05", "Trăm hai mươi triệu", 6, "TIEM", ["LO1"], "65mm medium close-up, locked off",
  "Long sets a thick brown envelope on the counter and pats it flat with his palm", [T("LO1", "Đủ cả đây. Chị đếm lại đi.")], ""),
 ("09-06", "Ôm tiền đi", 4, "TIEM", ["HU1"], "35mm wide, locked off", "ChiHue stuffs the fat envelope into her handbag and hurries out; the door bell jingles", [], "a door bell"),
 ("09-07", "Đất mặt đê", 6, "TIEM", ["LO1", "P_SODO"], "50mm medium shot, slow push-in",
  "Alone, Long lifts his phone to his ear, the red booklet in his other hand, and speaks low", [T("LO1", "Xong rồi. Đất mặt đê, sang năm làm đường.")], ""),
]),
"10": dict(act=2, ten="Cổng trường mưa", khi="Chiều thứ Sáu, cuối tháng Mười Một", noi="Cổng trường tiểu học", shots=[
 ("10-01", "Mưa cổng trường", 4, "TRUONG", [], "Wide shot, locked off", "Rain pours off the gate roof; the last parents' raincoats disappear down the road", [], ""),
 ("10-02", "Bin đợi", 4, "TRUONG", ["BI1"], "50mm medium shot, locked off",
  "BeBin sits alone on the gate step hugging his dinosaur backpack, swinging his legs, watching the road", [], ""),
 ("10-03", "Cô giáo", 6, "TRUONG", ["BI1"], "50mm two-shot, locked off", "The young teacher, umbrella in one hand and phone in the other, bends toward him",
  [T(TEACHER, "Mẹ con vẫn tắt máy. Có ai đón con không?")], ""),
 ("10-04", "Mẹ hứa rồi", 4, "TRUONG", ["BI1"], "85mm close-up, locked off", "BeBin answers stubbornly, lower lip trembling", [T("BI1", "Mẹ bảo mẹ đến. Mẹ hứa rồi.")], ""),
 ("10-05", "Na chạy", 6, "DUONG_TRUONG", ["NA1"], "Lateral tracking shot alongside her",
  "BeNa runs along the flooded road in her school uniform, schoolbag bouncing, rain on her face", [], "splashing running steps"),
 ("10-06", "Tàu lá chuối", 4, "TRUONG", ["NA1", "BI1"], "50mm two-shot, locked off",
  "Breathless, BeNa holds a big banana leaf over her brother's head", [T("BI1", "Mẹ quên con à chị?")], ""),
 ("10-07", "Mẹ bận thôi", 4, "TRUONG", ["NA1"], "85mm close-up, locked off", "BeNa answers firmly while her eyes fill", [T("NA1", "Mẹ không quên. Mẹ bận thôi.")], ""),
 ("10-08", "Hai chị em về", 8, "DUONG_TRUONG", ["NA1", "BI1"], "Wide from behind, slow follow",
  "The two walk home through the rain under the banana leaf, BeNa carrying both schoolbags", [], ""),
 ("10-09", "Một lần đón em", 6, "NA_GIUONG", ["NA2", "P_SOTAY"], "65mm close-up under the blanket, flashlight glow",
  "BeNa writes in the blue notebook again, whispering", [T("NA2", "Mẹ nợ con: một lần đón em.")], "a pen scratching"),
]),
"11": dict(act=2, ten="Ca đêm", khi="Tối thứ Năm, cuối tháng Mười Một", noi="Công trường Hà Nội · tiệm cầm đồ", shots=[
 ("11-01", "Hàn sắt", 6, "CONGTRUONG", ["AT1"], "50mm medium shot, slight handheld",
  "AnhThat welds rebar under the floodlights, a welding visor flipped up, sparks spraying", [], "welding crackle"),
 ("11-02", "Sổ đỏ nào", 4, "CONGTRUONG", ["AT1"], "65mm close-up, locked off", "AnhThat answers his phone, listens, and his face hardens",
  [T("AT1", "Anh là ai? Sổ đỏ nào?")], ""),
 ("11-03", "Rằm là hạn", 6, "TIEM", ["LO1"], "85mm close-up, phone at his ear, locked off", "Long leans back in his chair as he talks on the phone",
  [T("LO1", "Vợ anh ký giấy với tôi rồi. Hạn rằm tháng Chạp.")], ""),
 ("11-04", "Ngồi sụp", 6, "CONGTRUONG", ["AT1"], "Wide high angle, locked off",
  "AnhThat sinks onto a stack of bricks, takes off his hard hat and holds it in both hands, staring at nothing", [], ""),
 ("11-05", "Đến tiệm", 6, "TIEM_NGOAI", ["AT1", "P_XEMAY"], "35mm wide across the street, locked off",
  "Still in his dusty work clothes, AnhThat parks the old motorbike outside the glowing pawnshop and walks in", [], ""),
 ("11-06", "Cửa đóng", 4, "TIEM_NGOAI", [], "Static medium shot on the tinted glass door",
  "The door swings shut; through the frosted glass two blurred figures face each other across the counter; nothing can be heard", [], "only traffic"),
]),
"12": dict(act=2, ten="Bát cơm nguội", khi="Đầu tháng Chạp, nhiều đêm", noi="Nhà · chiếu bài · công trường", shots=[
 ("12-01", "Lại úp lồng bàn", 4, "BEP", ["NA2", "P_LONGBAN"], "65mm close-up, locked off",
  "Another night: BeNa, tired, covers the fourth bowl again with the green food cover", [], ""),
 ("12-02", "Vay thêm ván nữa", 8, "SOI", ["HU1", "TL1"], "50mm two-shot, locked off",
  "ChiHue, hollow-eyed, holds out an empty hand over the mat; BaTuLien shakes her head and keeps fanning",
  [T("HU1", "Cho em thêm một ván nữa thôi."), T("TL1", "Thôi Huệ ơi. Mày nợ cả làng rồi.")], ""),
 ("12-03", "Ngủ gục", 4, "CONGTRUONG", ["AT1"], "35mm wide, locked off",
  "Dawn: AnhThat sleeps sitting against a concrete pillar, an aluminium lunch box on his lap", [], ""),
 ("12-04", "Bà đút cơm", 6, "RAO", ["BS1", "BI2"], "50mm two-shot across the fence, locked off",
  "BaSau feeds BeBin a spoonful of rice over the bamboo fence", [T("BS1", "Ăn đi cháu. Bà nấu thịt kho đây.")], ""),
 ("12-05", "Bát cơm nguội", 6, "BEP_SANG", ["NA1", "P_LONGBAN"], "50mm medium shot, slow push-in",
  "Morning: BeNa in her uniform lifts the food cover; the bowl is untouched and cold; she sits and quietly eats her mother's cold rice before school", [], ""),
]),
"13": dict(act=3, ten="Đêm mưa", khi="Đêm 12 tháng Chạp", noi="Nhà · đường làng", shots=[
 ("13-01", "Mưa rét", 4, "RAO_DEM", [], "Wide shot, locked off", "Cold rain lashes the bamboo fence and banana trees; a distant flash of lightning", [], "thunder far away"),
 ("13-02", "Em nóng quá", 4, "NA_GIUONG", ["NA2", "BI3"], "50mm two-shot, phone light, locked off",
  "BeNa touches her brother's forehead and snatches her hand back", [T("NA2", "Em nóng quá. Bin ơi!")], ""),
 ("13-03", "Gọi mẹ", 4, "NA_GIUONG", ["NA2"], "85mm close-up, phone glow, locked off",
  "BeNa presses the phone to her ear; it cuts off again", [T("NA2", "Mẹ ơi, nghe máy đi mẹ…")], ""),
 ("13-04", "Điện thoại úp", 4, "KARAOKE", ["HU1"], "Macro insert on the glass table, ChiHue soft in the background",
  "ChiHue's phone lies face down on the karaoke table, vibrating unseen under purple light while she sways out of focus behind", [], "a phone buzzing under a loud muffled beat"),
 ("13-05", "Gọi bố", 4, "NA_GIUONG", ["NA2"], "85mm close-up, phone glow, locked off", "BeNa speaks fast into the phone", [T("NA2", "Bố ơi, em Bin sốt cao lắm.")], ""),
 ("13-06", "Bố về ngay", 6, "CONGTRUONG", ["AT1"], "65mm close-up, floodlight, locked off", "AnhThat is already pulling on his jacket as he answers",
  [T("AT1", "Con đưa em đi trạm xá. Bố về ngay.")], ""),
 ("13-07", "Bà theo sau", 6, "RAO_DEM", ["BS2", "NA3"], "50mm two-shot, lantern light, locked off",
  "BaSau holds up the storm lantern at the fence, leaning on it, one hand on her bad knee", [T("BS2", "Chân bà yếu. Con đi trước, bà theo sau.")], ""),
 ("13-08", "Buộc em", 6, "SAN", ["NA3", "BI3", "P_XEDAP"], "50mm medium shot, locked off; night rain",
  "In the dark rainy courtyard BeNa ties her blanket-wrapped brother onto the bicycle's rear rack with her scarf and pulls a raincoat over him", [], "heavy rain"),
 ("13-09", "Đạp xe trong mưa", 8, "DUONG_MUA", ["NA3", "BI3", "P_XEDAP"], "Lateral tracking shot alongside the bicycle",
  "BeNa pedals hard through the rain and mud, her brother slumped against her back, the weak bicycle lamp shaking", [], ""),
 ("13-10", "Tuột xích", 6, "DUONG_MUA", ["NA3", "P_XEDAP"], "Low angle, locked off",
  "The chain slips; BeNa jumps down and keeps pushing the bicycle through the mud, crying without a sound but not stopping", [], "the chain clattering loose"),
]),
"14": dict(act=3, ten="Trạm y tế", khi="Rạng sáng 13 tháng Chạp", noi="Trạm y tế xã", shots=[
 ("14-01", "Hạ sốt rồi", 6, "TRAMYTE", ["BI3"], "50mm two-shot, locked off", "The nurse lays a cool towel on the sleeping boy's forehead and checks a thermometer",
  [T(NURSE, "Hạ sốt rồi. Con bé đưa em đến kịp.")], ""),
 ("14-02", "Thật lao vào", 4, "TRAMYTE", ["AT3"], "35mm wide from the bed toward the door, locked off",
  "Two in the morning: AnhThat bursts in soaked, rain poncho streaming, breathing hard", [], "the door banging open, rain"),
 ("14-03", "Na chạy đến bố", 4, "TRAMYTE", ["AT3", "NA3"], "50mm two-shot, locked off",
  "AnhThat kneels; BeNa stumbles to him and grips the front of his wet poncho with both hands; he holds her shoulders", [], ""),
 ("14-04", "Mười một cuộc", 6, "TRAMYTE", ["NA3"], "85mm close-up, locked off", "Only now does BeNa cry", [T("NA3", "Con gọi mẹ mười một cuộc, bố ạ.")], ""),
 ("14-05", "Thật", 4, "TRAMYTE", ["AT3"], "85mm close-up, very slow push-in", "AnhThat's jaw tightens; he closes his eyes for three beats, then opens them on his son", [], ""),
 ("14-06", "Huệ ở cửa", 4, "TRAMYTE_CUA", ["HU1"], "35mm wide, locked off",
  "Dawn: ChiHue appears in the doorway in her damp red coat, mascara streaked, out of breath", [], ""),
 ("14-07", "Mẹ về ngủ đi", 4, "TRAMYTE", ["NA3"], "85mm close-up, locked off", "BeNa looks at her mother with a terrible calm", [T("NA3", "Em hạ sốt rồi. Mẹ về ngủ đi.")], ""),
 ("14-08", "Huệ vỡ", 4, "TRAMYTE", ["HU1"], "85mm close-up, locked off",
  "ChiHue goes completely still; her lips part without a sound; her eyes fill", [], ""),
 ("14-09", "Ở đây có anh", 6, "TRAMYTE", ["AT3", "HU1"], "50mm two-shot, locked off", "AnhThat speaks quietly, without looking up from the boy",
  [T("AT3", "Em về tắm đi. Ở đây có anh.")], ""),
 ("14-10", "Cuốn sổ rơi", 4, "TRAMYTE", ["HU1", "P_SOTAY"], "50mm medium shot, locked off",
  "The blue notebook has slipped from BeNa's bag onto the floor, open; ChiHue bends and picks it up", [], ""),
 ("14-11", "Huệ đọc", 8, "TRAMYTE", ["HU1", "P_SOTAY"], "85mm close-up, slow push-in; the page faces away from camera",
  "ChiHue reads aloud in a breaking whisper", [T("HU1", "Mẹ nợ con: một con heo đất. Một lần đón em…")], ""),
]),
"15": dict(act=3, ten="Người trả lãi", khi="Chiều 13 tháng Chạp", noi="Tiệm cầm đồ · mặt đê", shots=[
 ("15-01", "Mặt mộc", 4, "TIEM", ["HU4"], "35mm wide from behind the counter, locked off", "ChiHue enters the shop without makeup, in a plain brown jacket", [], "a door bell"),
 ("15-02", "Khất đến sau Tết", 6, "TIEM", ["HU4", "LO1"], "50mm two-shot across the counter, locked off", "ChiHue grips the edge of the counter",
  [T("HU4", "Anh Long, cho em khất đến sau Tết.")], ""),
 ("15-03", "Rằm là rằm", 4, "TIEM", ["LO1"], "85mm close-up, locked off", "Long doesn't look up from his phone", [T("LO1", "Rằm là rằm. Chị ký rồi.")], ""),
 ("15-04", "Anh bảo thương em", 4, "TIEM", ["HU4"], "85mm close-up, locked off", "ChiHue's voice drops", [T("HU4", "Anh bảo anh thương em cơ mà.")], ""),
 ("15-05", "Tháng nào chồng chị", 8, "TIEM", ["LO1"], "65mm close-up, slow push-in", "Long laughs, a short ugly laugh, and leans in",
  [T("LO1", "Thương? Tháng nào chồng chị cũng đến đây trả thay chị.")], ""),
 ("15-06", "Huệ chết lặng", 4, "TIEM", ["HU4"], "85mm close-up, very slow push-in",
  "ChiHue stops breathing; her pupils freeze; the colour drains from her face", [], ""),
 ("15-07", "Chị tự hiểu", 8, "TIEM", ["LO1"], "85mm close-up, locked off", "Long shrugs, bored",
  [T("LO1", "Tôi cần mảnh đất mặt đê. Còn chị… chị tự hiểu.")], ""),
 ("15-08", "Ra phố", 4, "TIEM_NGOAI", ["HU4"], "35mm wide, locked off; daylight", "ChiHue stumbles out into the cold street, clutching her jacket closed", [], "cold wind"),
 ("15-09", "Trên đê", 6, "DE_CHIEU", ["HU4"], "Wide shot, slow pull-back",
  "ChiHue sits alone on the dike in the wind, folds over her knees and sobs", [], ""),
]),
"16": dict(act=3, ten="Rằm tháng Chạp", khi="Sáng rằm tháng Chạp", noi="Cổng nhà Thật", shots=[
 ("16-01", "Người đến đo đất", 6, "CONG", ["LO1"], "35mm low angle from the courtyard, locked off",
  "Long stops at the gate; behind him two blurred men unroll a tape measure along the lane", [], "a tape measure clicking"),
 ("16-02", "Bà chắn cổng", 6, "CONG", ["BS1"], "50mm medium shot, locked off", "BaSau plants herself in the gateway with her arms spread wide",
  [T("BS1", "Đứa nào bước qua đây, tao liều với nó!")], ""),
 ("16-03", "Cả xóm", 4, "CONG", [], "Wide shot, locked off", "Neighbours crowd along the lane walls, all soft and out of focus, murmuring", [], "a murmuring crowd"),
 ("16-04", "Giấy trắng mực đen", 6, "CONG", ["LO1"], "65mm close-up, locked off", "Long waves a folded paper with nothing readable on it",
  [T("LO1", "Giấy trắng mực đen. Bà muốn kiện thì kiện.")], ""),
 ("16-05", "Thật đi ra", 4, "CONG", ["AT4"], "35mm medium-wide from the lane, locked off",
  "AnhThat walks from the house to the gate carrying a plain plastic bag", [], ""),
 ("16-06", "Không nợ ai", 4, "CONG", ["AT4"], "85mm close-up, locked off", "AnhThat speaks calmly, loud enough for the lane", [T("AT4", "Nhà tôi nghèo, nhưng không nợ ai.")], ""),
 ("16-07", "Anh đếm đi", 6, "CONG", ["AT4", "LO1"], "50mm two-shot, locked off",
  "AnhThat holds out a tightly knotted plastic bag; Long takes it, weighs it in his hand, surprised", [T("AT4", "Đủ cả rồi. Anh đếm đi.")], ""),
 ("16-08", "Xe máy của bố", 4, "CONG", ["BI2"], "85mm close-up at child height, locked off", "BeBin tugs at his father's sleeve from the edge of frame and asks",
  [T("BI2", "Bố ơi, xe máy của bố đâu?")], ""),
 ("16-09", "Em lấy sổ đỏ", 8, "CONG", ["HU4"], "50mm medium shot, locked off",
  "ChiHue pushes through the crowd and holds out her gold hoop earrings and her phone, turning to face the neighbours",
  [T("HU4", "Của em đây. Em lấy sổ đỏ, không phải anh ấy.")], ""),
 ("16-10", "Lắm người dại", 6, "CONG", ["LO1", "AT4", "P_SODO"], "35mm two-shot, locked off",
  "Long tosses the red booklet to AnhThat, who catches it; Long turns away with a smirk", [T("LO1", "Nhà này lắm người dại.")], ""),
 ("16-11", "Anh bỏ em đi", 4, "CONG", ["HU4"], "85mm close-up, locked off", "ChiHue says it quietly, only to him", [T("HU4", "Anh bỏ em đi.")], ""),
 ("16-12", "Thật nhìn con", 4, "CONG", ["AT4"], "85mm close-up, very slow push-in",
  "AnhThat does not answer; his eyes move past her to the two children at the door", [], ""),
]),
"17": dict(act=3, ten="Lần này mẹ đi làm thật", khi="Tối rằm → sáng 16 tháng Chạp", noi="Nhà · điểm chờ xe đầu làng", shots=[
 ("17-01", "Xếp đồ", 4, "NHA_DEM", ["HU4"], "50mm medium shot, locked off", "ChiHue folds a few clothes into a canvas bag on the bed", [], ""),
 ("17-02", "Đứng ở cửa", 4, "NHA_DEM", ["AT4"], "50mm medium shot from the bed toward the doorway, locked off", "AnhThat stands in the doorway, arms hanging", [], ""),
 ("17-03", "Công ty may", 6, "NHA_DEM", ["HU4", "AT4"], "Over-the-shoulder from behind AnhThat in the doorway, 50mm, ChiHue sharp at the bed, locked off", "ChiHue keeps folding while she speaks, steadier than ever before",
  [T("HU4", "Em xin vào công ty may trên khu công nghiệp.")], ""),
 ("17-04", "Em trả", 6, "NHA_DEM", ["HU4"], "85mm close-up, locked off", "She looks up at him for the first time",
  [T("HU4", "Tiền anh vay anh em công trình, em trả.")], ""),
 ("17-05", "Bọn trẻ cần mẹ", 6, "NHA_DEM", ["AT4"], "85mm close-up, locked off", "AnhThat chooses each word slowly",
  [T("AT4", "Anh không giữ em vì anh. Bọn trẻ cần mẹ.")], ""),
 ("17-06", "Để sau", 6, "NHA_DEM", ["AT4", "HU4", "P_NHAN"], "50mm two-shot, locked off",
  "AnhThat takes her hand, puts the redeemed gold wedding band in her palm and closes her fingers over it", [T("AT4", "Còn anh với em… để sau.")], ""),
 ("17-07", "Na nằm nghe", 4, "NA_GIUONG", ["NA2"], "85mm close-up in the dark, locked off",
  "BeNa lies awake behind the mosquito net, eyes open; a tear runs sideways into her hair", [], ""),
 ("17-08", "Điểm chờ xe", 4, "DAULANG", ["HU4"], "Wide shot, locked off", "Dawn mist: ChiHue waits alone at the roadside shelter with her canvas bag", [], ""),
 ("17-09", "Đi họp à", 4, "DAULANG", ["BI2", "HU4"], "50mm two-shot, locked off",
  "BeBin runs up barefoot, out of breath, and grabs the hem of her jacket", [T("BI2", "Mẹ lại đi họp à?")], "small running feet"),
 ("17-10", "Đi làm thật", 6, "DAULANG", ["HU4"], "85mm close-up, locked off", "ChiHue crouches to his height, smiling through tears",
  [T("HU4", "Không. Lần này mẹ đi làm thật.")], ""),
 ("17-11", "Xe khách đi", 6, "DAULANG", ["BI2", "NA2"], "Wide shot, locked off",
  "A coach pulls away into the mist; BeBin waves with both arms; further back BeNa stands still, hands in her pockets", [], "a coach engine fading"),
]),
"18": dict(act=4, ten="Bát cơm thứ tư", khi="Ba tháng sau · mùa hoa gạo", noi="Đê · trường cấp hai · nhà", shots=[
 ("18-01", "Hoa gạo", 6, "DE_XUAN", ["AT4", "P_XEDAP"], "Wide shot, slow pan",
  "Red kapok flowers fall on the dike road; AnhThat pedals past on his daughter's old pink bicycle, knees too high", [], "a bicycle bell"),
 ("18-02", "Họp phụ huynh", 6, "LOP", ["HU3"], "35mm wide from the back of the classroom, locked off",
  "Parents sit at the small desks; in the front row ChiHue, in her factory uniform with the pearl clip in her hair, signs the attendance book and sits up straight", [], ""),
 ("18-03", "Na nhìn qua cửa sổ", 4, "LOP_NGOAI", ["NA1"], "50mm medium shot through the open window, locked off",
  "In the corridor BeNa sees her mother through the window and presses a hand over her mouth", [], ""),
 ("18-04", "Tết tóc", 8, "SAN_CHIEU", ["HU3", "NA2"], "50mm two-shot on the doorstep, locked off",
  "ChiHue sits behind BeNa and slowly braids her long hair, neat and tight",
  [T("NA2", "Mẹ tết chặt quá."), T("HU3", "Mẹ tết bù cho mấy tháng.")], ""),
 ("18-05", "Heo đất mới", 4, "BEP", ["HU3", "P_HEOMOI"], "65mm medium close-up, locked off",
  "ChiHue sets a new pink ceramic piggy bank on the kitchen shelf where the old one used to be", [], ""),
 ("18-06", "Mâm bốn người", 6, "NHA_TOI", ["AT4", "HU3", "NA2", "BI2"], "35mm wide, locked off",
  "The four of them sit around the low table with four bowls; BeNa's hair is now in a neat tight braid; nobody has started eating", [], ""),
 ("18-07", "Tết vẫn để phần", 6, "NHA_TOI", ["BI2"], "85mm close-up, locked off", "BeBin announces it proudly to his mother",
  [T("BI2", "Tết mẹ không về, chị Na vẫn để phần mẹ.")], ""),
 ("18-08", "Cơm nóng", 6, "NHA_TOI", ["NA2", "HU3"], "50mm two-shot, locked off",
  "BeNa ladles steaming rice into the fourth bowl and hands it to her mother with both hands", [T("NA2", "Hôm nay cơm nóng, mẹ ạ.")], "steam, a rice paddle"),
 ("18-09", "Ở lại không", 4, "NHA_TOI", ["BI2"], "85mm close-up, locked off", "BeBin leans across the table", [T("BI2", "Mẹ ở lại ngủ với con không?")], ""),
 ("18-10", "Huệ nhìn Thật", 4, "NHA_TOI", ["HU3"], "85mm close-up, locked off",
  "ChiHue looks across at her husband, waiting; the wedding band on the red string at her neck catches the light", [], ""),
 ("18-11", "Ăn đi đã", 6, "NHA_TOI", ["AT4", "HU3"], "50mm two-shot, locked off",
  "AnhThat places a piece of fish into her bowl with his chopsticks", [T("AT4", "Ăn đi đã. Nguội bây giờ.")], ""),
 ("18-12", "Ô cửa vàng", 8, "NHA_TOI", ["AT4", "HU3", "NA2", "BI2"], "Slow pull-back from the doorway out into the dark courtyard",
  "The family eats together in the warm light of the doorway; the camera drifts back until they are a small golden square in the dark", [], "crickets"),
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

def timing(shot):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    t, out = LEAD, []
    for c, s in lines:
        d = max(0.8, syl(s) / RATE)
        out.append((c, s, round(t, 1), round(t + d, 1)))
        t += d + GAP
    need = (t - GAP + TAIL) if lines else mind
    dur = next((x for x in OMNI_DURS if x >= max(need, mind)), None)
    if lines and dur and mind - need < 2.5 and code not in ("14-04", "14-11"):      # chừa rộng có chủ ý (khóc, nói chậm, ký giấy) thì giữ nguyên
        # Omni 1.2 tạo đúng từng giây: shot thoại chỉ cần dài hơn phần dùng ~0,5 s (đủ chỗ nới điểm cắt),
        # ngắn hơn thì đỡ tín dụng và mô hình ít tự thêm câu thừa vào khoảng trống cuối clip
        dur = min(dur, next(x for x in OMNI_DURS if x >= max(3, need + 0.5)))
    cut = round(min(dur, need), 1) if lines else mind
    return out, dur, cut

def timing_line(timed, dur):
    """Nhịp 3 phần theo fk-scriptwriter (C2) và mốc giây theo OMNI_FLASH.md; phần cuối giữ yên để cắt sạch."""
    if timed:
        a = timed[0][2]; e = min(dur, round(timed[-1][3] + 0.3, 1))
        return (f"[TIMING] 0–{a:.1f}s: the shot opens mid-moment, everyone already in place; {a:.1f}–{e:.1f}s: the action plays out "
                f"in step with the spoken lines; {e:.1f}–{dur:.1f}s: the moment continues quietly, no new action starts and nobody speaks.")
    t1, t2 = round(dur * 0.3, 1), round(dur * 0.75, 1)
    return (f"[TIMING] 0–{t1:.1f}s: the opening of the moment as described; {t1:.1f}–{t2:.1f}s: its main beat as described; "
            f"{t2:.1f}–{dur:.1f}s: it continues quietly to the end, no new action starts.")

def prompt(shot, act):
    code, name, mind, place, looks, cam, action, lines, extra = shot
    timed, dur, _ = timing(shot)
    pl, snd = PLACES[place]
    loc = LOC.get(place)
    pl_line = f"[PLACE] {pl}" + (f" Match the attached location image ({loc}): same layout, walls and furniture; time of day and light exactly as described here." if loc else "")
    out = [f"A single continuous {dur}-second shot, 16:9, one camera angle, no cuts.", "",
           f"[LOOK] {CINE} {GRADE[act]}", "", pl_line, ""]
    chars = [c for c in looks if c in LOOK]
    props = [c for c in looks if c in PROPS]
    xs = [c for c, _ in lines if c.startswith("X|")]
    if chars:
        out.append("[CHARACTERS] Use the attached Flow character for each person: same face, same hair, same outfit and same voice, exactly.")
        for c in chars:
            per, flow, outfit, _, _ = LOOK[c]
            p = PEOPLE[per]
            out.append(f"- @{per} = {p['vn']}, {p['role']} ({p['short']}); wears {outfit}. Attached character: {flow}.")
        for x in dict.fromkeys(xs):
            out.append(f"- Also in frame: {x.split('|')[1]}. Not one of the attached people.")
        out.append("Each named person appears exactly once. Background people stay distant, blurred and clearly different from them.")
    elif xs:
        out.append("[CHARACTERS] " + " ".join(f"In frame: {x.split('|')[1]}." for x in dict.fromkeys(xs)))
    else:
        out.append("[CHARACTERS] No named characters; any people in frame are distant, blurred, seen only from behind or below the waist.")
    if props:
        out += ["", "[PROPS] Use the attached object image exactly, same shape and colour: " +
                "; ".join(f"{PROPS[p][1]} (attached image: {PROPS[p][0]})" for p in props) + "."]
    out += ["", f"[CAMERA] {cam}.", "", f"[ACTION] {action}.", "", timing_line(timed, dur), ""]
    if timed:
        out.append("[DIALOGUE] In Vietnamese with exact lip-sync, standard Northern Vietnamese accent; each line spoken exactly once, "
                   "on camera, by a person visible in frame; only the speaker moves the lips:")
        for c, s, a, b in timed:
            who, voice, _ = speaker(c)
            out.append(f'- {a:.1f}s–{b:.1f}s, {who} says: "{s}" (no subtitles) — {voice}')
        out.append(f"After the last word nobody speaks until {dur:.1f}s. Never read these directions aloud.")
    else:
        out.append("[DIALOGUE] None. Every mouth stays closed; no voices at all.")
    out += ["", f"[SOUND] {snd}" + (f"; {extra}" if extra else "") + (". No melody, no singing, no recognisable song." if place.startswith(("KARAOKE", "TIEM_NGOAI")) else ". No music."), "", f"[AVOID] {AVOID}", ""]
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
def gate():
    errs, warns = [], []
    prev_cam = None
    used_looks = set()
    for sc, S in SCENES.items():
        for s in S["shots"]:
            code, name, mind, place, looks, cam, action, lines, extra = s
            timed, dur, cut = timing(s)
            if place not in PLACES: errs.append(f"{code}: bối cảnh {place} chưa khai báo")
            for _, t in lines:
                if place.startswith("TIEM") and re.search(r"sổ đỏ|giấy tờ nhà|gấp ba|\bvay\b|\blãi\b|cầm sổ|chuộc", t.lower()):
                    warns.append(f"{code}: thoại về vay/cầm sổ đỏ — Flow đã chặn kiểu thoại này ở 02-05, 02-08 (bài học 12). Nói giảm hoặc chuyển thành hành động")
            if re.search(r"smok|cigarette|banknote|cash|counts out|(stack|pile|bundle)s? of (folded |small |paper )*(notes|money)|the bundles", (cam + " " + action).lower()):
                warns.append(f"{code}: khói thuốc/cọc tiền trong khung — Flow hay chặn (xem bài học 12), đã tạo xong thì bỏ qua")
            for c in looks:
                if c not in LOOK and c not in PROPS: errs.append(f"{code}: {c} không có trong LOOK/PROPS")
                if c in LOOK: used_looks.add(c)
            if dur is None: errs.append(f"{code}: thoại quá dài, vượt 10 giây tối đa của script")
            for c, t in lines:
                if '"' in t or "“" in t: errs.append(f"{code}: thoại có ngoặc kép")
                if not c.startswith("X|") and c not in looks: errs.append(f"{code}: người nói {c} không có trong khung (vi phạm 'đang nói phải thấy người')")
                if syl(t) > 16: warns.append(f"{code}: câu {syl(t)} âm tiết, dài — kiểm tra khẩu hình")
            speakers = {c for c, _ in lines}
            if len(speakers) > 2: errs.append(f"{code}: hơn 2 người nói trong một shot")
            if len(looks) + (1 if LOC.get(place) else 0) > 7: errs.append(f"{code}: quá 7 ảnh tham chiếu (giới hạn Omni)")
            n_named = len([c for c in looks if c in LOOK])
            if n_named > 3: warns.append(f"{code}: {n_named} nhân vật tham chiếu trong một shot (cảnh mâm cơm) — Omni có thể lẫn mặt, tạo 2 bản")
            for bad in ('"', "logo", "METACREW"):
                if bad in action: errs.append(f"{code}: hành động chứa '{bad}'")
            if prev_cam == (cam, tuple(looks)): warns.append(f"{code}: trùng cả cách đặt máy lẫn người với shot trước — đổi cỡ cảnh")
            prev_cam = (cam, tuple(looks))
    for c in LOOK:
        if c not in used_looks: warns.append(f"Bộ đồ {c} không được shot nào dùng")
    return errs, warns

# ─────────────────────────────── XUẤT FILE ───────────────────────────────
ACTS = {1: "Hồi 1 · Bát cơm thứ tư", 2: "Hồi 2 · Sổ đỏ", 3: "Hồi 3 · Đêm mưa", 4: "Kết"}

def flow_name(c):
    return LOOK[c][1] if c in LOOK else PROPS[c][0]

def refs(s):
    r = [flow_name(c) for c in s[4]]
    if LOC.get(s[3]): r.append(LOC[s[3]])
    return r

def main():
    only = sys.argv[1:] or list(SCENES)
    errs, warns = gate()
    data, md = [], ["# Bát Cơm Chờ Mẹ — Danh sách shot (bản 1)", "",
                    "*Sinh bởi `_tools/build_phim.py`.* Flow: **Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash**, 16:9, 720p, x2. "
                    "Đính kèm đúng các nhân vật/bối cảnh/đạo cụ ghi ở mỗi shot. Tên trên Flow: `B1-<shot> · <tên>`.", ""]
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
                write(f"{FILM}/c{sc}/{s[0]}.txt", prompt(s, S["act"]))
            att = ", ".join(refs(s)) or "— (Text-to-Video)"
            dl = " / ".join(f"{(PEOPLE[LOOK[c][0]]['vn'] if not c.startswith('X|') else c.split('|')[1].split(',')[0].replace('an unnamed ',''))}: {t}" for c, t in s[7])
            md.append(f"| {s[0]} · {s[1]} | {dur} | {cut} | {att} | {dl} |")
            scene_md.append(f"| {s[0]} | {s[1]} | {dur}s | {cut}s | {s[5]} | {att} | {dl} |")
            data.append(dict(shot=s[0], scene=sc, name=s[1], duration_s=dur, cut_s=cut, place=s[3],
                             refs=refs(s), lines=[dict(speaker=c, text=t, start=a, end=b) for c, t, a, b in timed],
                             prompt_file=f"{FILM}/c{sc}/{s[0]}.txt", model="omni_flash 1.2", aspect="16:9", resolution="720p"))
        md.append("")
        write(f"kich-ban/canh-{sc}.md", "\n".join(scene_md) + "\n")
    n = sum(len(S["shots"]) for S in SCENES.values())
    md.append(f"**Tổng {n} shot · tạo {tot_gen} giây ({tot_gen/60:.1f} phút tín dụng Flow, x2 = {2*tot_gen/60:.1f}) · "
              f"dùng khi dựng ≈ {tot_cut/60:.1f} phút, cộng tiêu đề và thẻ chữ ≈ {(tot_cut+60)/60:.1f} phút.**")
    write(f"{FILM}/SHOTS.md", "\n".join(md) + "\n")
    write(f"{FILM}/shots.json", json.dumps(data, ensure_ascii=False, indent=1))

    # README kịch bản
    rd = ["# Bát Cơm Chờ Mẹ — Kịch bản từng cảnh", "", "*Sinh bởi `_tools/build_phim.py` từ `CAU_CHUYEN.md`.*", "",
          f"**{len(SCENES)} cảnh · {n} shot · dựng ≈ {tot_cut/60:.1f} phút.**", "",
          "| Cảnh | Tên | Hồi | Thời điểm (thẻ chữ) | Shot | Dùng (s) |", "|---|---|---|---|---|---|"]
    for sc, S in SCENES.items():
        rd.append(f"| [{sc}](canh-{sc}.md) | {S['ten']} | {ACTS[S['act']]} | {S['khi']} | {len(S['shots'])} | "
                  f"{round(sum(timing(s)[2] for s in S['shots']))} |")
    write("kich-ban/README.md", "\n".join(rd) + "\n")

    # Nhân vật Flow
    nv = ["# Bát Cơm Chờ Mẹ — Nhân vật, bộ đồ và đạo cụ trên Flow", "",
          "*Sinh bởi `_tools/build_phim.py`.* Mỗi bộ đồ là **một nhân vật riêng trên Flow**, đặt đúng tên ở cột *Tên trên Flow*. "
          "Thứ tự tạo: (1) bộ gốc ★ của từng người bằng **Prompt đầy đủ** (Nano Banana Pro, ảnh dọc 9:16); (2) bộ còn lại: đính ảnh bộ gốc "
          "và dùng **Prompt sửa** để giữ nguyên khuôn mặt; (3) đạo cụ: tạo ảnh ngang 16:9, riêng *Ảnh cưới* đính ảnh ★ của Anh Thật và Chị Huệ.", "",
          "## Khóa mặt và giọng", "", "Mọi bộ đồ của cùng một người dùng **cùng một giọng Flow** (cột Giọng Flow) để giọng không đổi giữa các cảnh.", "",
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
    nv += ["", "## Bối cảnh (ảnh tham chiếu riêng, 16:9, không người)", "", "| Tên trên Flow | Dùng cho bối cảnh trong script |", "|---|---|"]
    inv = {}
    for k, v in LOC.items(): inv.setdefault(v, []).append(k)
    for v, ks in inv.items(): nv.append(f"| {v} | {', '.join(ks)} |")
    nv += ["", "## Cảnh nào dùng bộ nào", "", "| Cảnh | Bộ đồ và đạo cụ |", "|---|---|"]
    for sc, S in SCENES.items():
        u = []
        for s in S["shots"]:
            for c in s[4]:
                if c not in u: u.append(c)
        nv.append(f"| {sc} | {', '.join(u)} |")
    write("NHAN_VAT_FLOW.md", "\n".join(nv) + "\n")

    kt = ["# Cổng kiểm tra tự động", "", f"Lỗi: **{len(errs)}** · Cảnh báo: **{len(warns)}**", ""]
    kt += [f"- ❌ {e}" for e in errs] + [f"- ⚠️ {w}" for w in warns]
    write(f"{FILM}/KIEM_TRA.md", "\n".join(kt) + "\n")
    print(n, "shot · tạo", tot_gen, "s · dựng", round(tot_cut), "s ·", len(errs), "lỗi,", len(warns), "cảnh báo")
    for e in errs: print("LỖI", e)
    for w in warns: print("CB", w)

if __name__ == "__main__":
    main()
