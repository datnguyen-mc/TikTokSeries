# -*- coding: utf-8 -*-
"""Người Đàn Bà Gánh Cả Nhà Chồng — dữ liệu chung: nhân vật, giọng, bộ đồ, bối cảnh, look, avoid."""
import re

NAME = {"Hanh": "Hạnh", "Tung": "Tùng", "BaThin": "Bà Thìn", "Na": "Bé Na", "Bach": "Cu Bách", "Loan": "Loan",
        "HaiRong": "Hai Rong", "Tham": "Cô Thắm", "BacSi": "Bác sĩ trạm xá", "BacSiVien": "Bác sĩ bệnh viện", "TruongThon": "Ông trưởng thôn"}
ROLE = {"Hanh": "the eldest daughter-in-law", "Tung": "Hạnh's husband", "BaThin": "Tùng's mother", "Na": "their daughter",
        "Bach": "their little son", "Loan": "the owner of the village drinking shack", "HaiRong": "Tùng's drinking buddy",
        "Tham": "a vegetable seller at the market", "BacSi": "the commune health-station doctor", "BacSiVien": "a district hospital doctor",
        "TruongThon": "the village chief"}
FACE = {
    "Hanh": "a 30-year-old Vietnamese countrywoman with a fine gentle face, slightly sun-darkened skin, tired kind eyes with faint dark circles, long black hair hastily twisted into a low bun with loose strands, thin lips, rough calloused hands",
    "Tung": "a 34-year-old Vietnamese village man, handsome in a rough way, a ruddy flushed drinker's face, thick messy black hair, faint stubble, broad shoulders going soft",
    "BaThin": "a thin 62-year-old Vietnamese countrywoman, silver-white hair in a small low bun, a deeply lined stern face, sunken cheeks, sharp tired eyes",
    "Na": "an 8-year-old Vietnamese girl with two braided pigtails, a small serious face, big watchful dark eyes",
    "Bach": "a chubby 4-year-old Vietnamese boy with round cheeks, a short bowl haircut, big sleepy eyes",
    "Loan": "a strikingly pretty 32-year-old Vietnamese woman, sharp features, glossy shoulder-length wavy black hair, bold red lipstick, knowing eyes, a ready laugh",
    "HaiRong": "a 36-year-old Vietnamese village man with a big beer belly, a round sunburnt face, a thin moustache, small laughing eyes",
    "Tham": "a plump 45-year-old Vietnamese market woman with a round shrewd face",
    "BacSi": "a 50-year-old Vietnamese country doctor with greying hair and tired eyes",
    "BacSiVien": "a 35-year-old Vietnamese woman doctor with short hair and a brisk manner",
    "TruongThon": "a 60-year-old Vietnamese village chief, balding, with an awkward kind face",
}
VOICE = {
    "Hanh": "woman of 30, warm low alto, soft and slightly hoarse from exhaustion, never raises her voice",
    "Tung": "man of 34, big baritone, loud and booming when drunk, mumbling when sober",
    "BaThin": "woman of 62, low trembling voice, slow",
    "Na": "girl of 8, clear innocent child's voice",
    "Bach": "boy of 4, tiny toddler voice",
    "Loan": "woman of 32, sweet bright lilting voice, laughs often",
    "HaiRong": "man of 36, loud quick voice, cackling laugh",
    "Tham": "woman of 45, quick gossipy market voice",
    "BacSi": "man of 50, calm tired voice",
    "BacSiVien": "woman of 35, brisk professional voice",
    "TruongThon": "man of 60, slow awkward voice",
}
RATE = {"Na": 3.3, "Bach": 2.5, "BaThin": 3.1, "HaiRong": 4.6, "Loan": 4.3, "Tham": 4.5}
TEXT_ONLY = {"Tham": "a faded floral blouse, black trousers, a conical hat pushed back, a head torch on her forehead",
             "BacSi": "a white coat over a checked shirt, a stethoscope",
             "BacSiVien": "a white coat, a surgical mask pulled down to her chin",
             "TruongThon": "a beige short-sleeved shirt, dark trousers, a tape measure in one hand"}
TAG = {k: "@" + k for k in NAME}

# bộ đồ = một "nhân vật" riêng trên Flow: mã: (người, tên trên Flow, mô tả)
LOOKS = {
    "H1": ("Hanh", "Hạnh · Bà ba nâu đi chợ", "a faded brown áo bà ba blouse with cloth buttons, loose black trousers, worn plastic sandals, a conical nón lá hat"),
    "H2": ("Hanh", "Hạnh · Áo xám làm bếp", "a washed-out grey short-sleeved cotton blouse, dark trousers rolled to the calf, bare feet"),
    "H3": ("Hanh", "Hạnh · Áo len cũ", "an old moss-green knitted cardigan over a thin brown blouse, black trousers, plastic sandals"),
    "H4": ("Hanh", "Hạnh · Áo dài tím cũ", "an old faded lilac-purple áo dài, slightly too big, over white trousers, worn low sandals"),
    "H6": ("Hanh", "Hạnh · Sơ mi trắng", "a simple clean white long-sleeved shirt, black trousers, plain sandals, hair neatly tied"),
    "T1": ("Tung", "Tùng · Sơ mi hoa đi nhậu", "a loud short-sleeved floral shirt worn untucked and half unbuttoned, grey trousers, plastic slippers"),
    "T2": ("Tung", "Tùng · Ba lỗ ở nhà", "a yellowed white tank top, faded shorts, bare feet"),
    "T3": ("Tung", "Tùng · Đồ thợ xây", "a long-sleeved work shirt and trousers splashed with dried lime plaster, a towel around the neck, rubber boots"),
    "T4": ("Tung", "Tùng · Áo khoác cũ", "a worn dark-brown zip jacket soaked by rain over a floral shirt, grey trousers"),
    "T5": ("Tung", "Tùng · Sơ mi trắng nhàu", "a creased plain white shirt with sleeves rolled up, dark trousers, older and thinner, a few grey hairs"),
    "TH1": ("BaThin", "Bà Thìn · Áo cánh nâu", "a faded brown traditional áo cánh blouse with cloth buttons, black satin trousers, plastic sandals"),
    "TH2": ("BaThin", "Bà Thìn · Áo bệnh viện", "a striped blue-and-white hospital gown, a thin blanket over her legs"),
    "TH3": ("BaThin", "Bà Thìn · Áo len xám khăn", "a grey knitted cardigan with a brown wool scarf wrapped around her head and neck, black trousers"),
    "N1": ("Na", "Bé Na · Đồng phục cũ", "an old white school shirt slightly too small, a red neckerchief, a navy skirt, a worn cloth school bag"),
    "N2": ("Na", "Bé Na · Áo hoa ở nhà", "a faded pink floral short-sleeved top and matching cropped trousers, bare feet"),
    "B1": ("Bach", "Cu Bách · Ba lỗ", "a small white tank top and red shorts"),
    "L1": ("Loan", "Loan · Áo hoa bó", "a tight red floral blouse, a short black skirt, gold hoop earrings, red lipstick"),
    "L2": ("Loan", "Loan · Sơ mi giản dị", "a plain cream shirt, dark trousers, hair pulled back, almost no makeup"),
    "R1": ("HaiRong", "Hai Rong · Ba lỗ khăn vai", "a stretched grey tank top over his beer belly, baggy shorts, plastic slippers, a small towel slung over one shoulder"),
}

# bối cảnh: mã: (tên ngắn cho máy quay, mô tả đầy đủ, tên ảnh trên Flow, tiếng động)
PLACE = {
    "Q1": ("the straw-fire kitchen",
           "a smoke-blackened straw-fuelled kitchen in a poor Northern Vietnamese village house before dawn: an earthen hearth of three bricks with a blackened cast-iron rice pot, bundles of dry rice straw, soot-stained brick walls, a low wooden table with a woven bamboo food cover, a small oil lamp; dark except for the orange glow of the straw fire",
           "Bối cảnh · Bếp rơm", "straw crackling in the fire, a lid rattling softly, a rooster far away"),
    "Q2": ("the brick yard",
           "the brick-paved front yard of a poor Northern Vietnamese village house at misty dawn: a mossy stone well with a bucket on a rope, a clothesline with faded clothes, a tall areca palm, a low brick gate opening onto a narrow village lane, a covered porch with a low wooden table; pale cold blue-grey morning mist",
           "Bối cảnh · Sân giếng", "a bucket rope creaking, roosters, dripping water, a broom on bricks far away"),
    "Q3": ("the main room",
           "the main room of a poor three-room Northern Vietnamese village house at night: a dark wooden ancestral altar cabinet with incense and old framed photos too dim to see, a wide wooden plank bed, a wooden door to a curtained side room, peeling lime-washed walls; a single weak yellow bare bulb, deep shadows",
           "Bối cảnh · Gian nhà chính", "crickets outside, a clock ticking, a moth tapping the bulb"),
    "Q4": ("the dawn market",
           "a countryside market at four in the morning: rows of vendors squatting on bare ground behind flat bamboo baskets of water spinach, herbs and vegetables, head torches and handheld torches making white pools of light, mist and breath in the cold air, dark sky; cold blue night with harsh white torch beams",
           "Bối cảnh · Chợ 4 giờ sáng", "low murmuring voices, baskets set down, a motorbike engine idling far off"),
    "Q5": ("the drinking shack",
           "a cheap roadside drinking shack at the edge of a village at night: red plastic tables and low stools, stacked beer crates, a karaoke screen glowing with only abstract colours, peanut shells on the concrete floor, drifting cigarette smoke; harsh cheap pink-and-red LED strip light",
           "Bối cảnh · Quán nhậu", "clinking beer bottles, a muffled karaoke beat with no melody, laughter at the next table"),
    "Q6": ("the dike-top drinking mat",
           "a woven straw mat spread on the grassy top of a river dike in late afternoon: a few plastic cups, a bottle of rice wine, a plate of peanuts, the river and fields below, a bicycle lying in the grass; warm low golden sunlight, long shadows",
           "Bối cảnh · Chiếu trên đê", "wind in the grass, cups clinking, cicadas, a distant boat engine"),
    "Q7": ("the paddy ridge",
           "a narrow earthen ridge between flooded rice paddies at dusk: young green rice, still water reflecting a burning orange-and-violet sky, a distant line of bamboo and village roofs; deep sunset backlight",
           "Bối cảnh · Bờ ruộng hoàng hôn", "frogs starting up, wind through the rice, a far-off temple bell"),
    "Q8": ("the commune health station",
           "a small commune health station room at night: two old iron-frame beds with thin mats, pale-green lime-washed walls, a metal cabinet, a ceiling fan, a bare fluorescent tube; cold white light",
           "Bối cảnh · Trạm y tế xã", "the fluorescent tube buzzing, a ceiling fan turning, crickets outside"),
    "Q9": ("the district hospital corridor",
           "a crowded district hospital corridor at night: patients' relatives sleeping on straw mats along both walls, a few metal beds in the corridor, a closed operating-room door with a small red light above it, a worn tiled floor, plastic basins and thermoses; flat greenish fluorescent light",
           "Bối cảnh · Hành lang bệnh viện huyện", "coughing far down the corridor, slippers shuffling, a distant monitor beep"),
    "Q10": ("the ferry landing",
            "a small river ferry landing at foggy dawn: a muddy bank with a few wooden steps, a long narrow hand-poled wooden ferry boat, a wide grey river vanishing into thick mist, bamboo silhouettes; soft cold grey fog light",
            "Bối cảnh · Bến đò sương", "water lapping, a bamboo pole dipping, a heron calling in the fog"),
    "Q11": ("the small bedroom",
            "a tiny bedroom in a poor village house at night: a wooden bed under a white mosquito net, a straw mat on the floor with bundles of split bamboo strips and half-woven baskets, a small kerosene oil lamp; warm yellow lamp glow in darkness",
            "Bối cảnh · Phòng ngủ đèn dầu", "the lamp flame hissing faintly, bamboo strips rustling, crickets, a child breathing in sleep"),
    "Q12": ("the village school gate",
            "the gate of a small village primary school at noon: a simple iron gate, a faded yellow wall, a dusty yard with an old banyan tree, a blank blackboard seen through an open classroom door, bicycles leaning on the wall; flat hot midday sun",
            "Bối cảnh · Cổng trường làng", "children's voices fading away, bicycle bells, cicadas in the banyan tree"),
}

LOOK = ("A frame from a premium Vietnamese arthouse family drama, shot on ARRI Alexa 35 with vintage spherical lenses, 24 fps, 16:9 full frame without letterbox bars: "
        "real film actors with natural sun-worn skin, pores and micro-expressions, quiet restrained performances like an award-winning Asian festival film; "
        "deliberate blocking with foreground elements and layered depth, motivated natural available light only, soft haze in the air, muted earthy palette, "
        "gentle halation, fine 35mm film grain, shallow depth of field. A poor Northern Vietnamese village, honest and unglamorous — never CGI, "
        "never a TV-soap look, never an advertisement.")
GRADE = {"Q5": "Colour: cheap saturated pink-and-red LED light, smoky, sickly and seductive.",
         "_": "Colour: cold blue-grey world with one small warm practical light source."}
AVOID = ("On-screen text, burned-in subtitles or captions, a TV channel logo or broadcaster bug in any corner of the frame, logos, watermarks, "
         "readable writing on paper, money, booklets, screens or signs; any cut or second camera angle; the same person appearing twice, twins, clones "
         "or look-alike doubles; extra people in focus; extra or disembodied hands, more than two hands on one person, distorted hands or fused fingers; "
         "props that appear, vanish, duplicate or change colour within the shot; cartoon motion lines, vibration marks or graphic effects; "
         "face, hair or costume changes; plastic or waxy skin; glossy TV-drama lighting; flashing or cutting to an attached reference portrait or a "
         "plain grey studio backdrop; film crew, cameras, light stands or microphones; robotic or text-to-speech sounding voices; repeated, echoed or "
         "stuttered words; an off-screen narrator; background music; Southern or Central Vietnamese accents.")

PACE = {"fast": (1.2, "speaking quickly in short phrases, every word clear"),
        "normal": (1.0, "speaking at a natural conversational pace"),
        "slow": (0.9, "speaking slowly and softly with small natural pauses")}
SIZE = {"ECU": "100mm extreme close-up on {a}", "CU": "85mm close-up on {a}, eyes in sharp focus, background soft",
        "MCU": "65mm medium close-up on {a}", "MS": "50mm medium shot of {a}",
        "OTS": "50mm over-the-shoulder shot from behind {b}'s soft-focus shoulder onto {a}",
        "2S": "35mm medium two-shot of {a} and {b}, both faces readable", "WS": "24mm wide shot of {place}",
        "INS": "100mm macro insert shot", "POV": "point-of-view shot", "LOW": "low-angle 35mm shot looking up at {a}",
        "TOP": "overhead top-down shot"}
MOVE = {"push": "a slow, steady push-in", "pull": "a slow pull-back", "dolly": "a slow lateral dolly", "track": "a smooth tracking move that follows the action",
        "crane": "a slow crane-down", "handheld": "a subtle restless handheld float", "static": "locked off on a tripod, perfectly still",
        "tilt": "a slow tilt down", "rack": "a deliberate rack focus as described"}
CAM_VI = {"ECU": "Đặc tả", "CU": "Cận", "MCU": "Cận trung", "MS": "Trung", "OTS": "Qua vai", "2S": "Hai người", "WS": "Toàn",
          "INS": "Chèn chi tiết", "POV": "Góc nhìn", "LOW": "Góc thấp", "TOP": "Từ trên xuống"}
MOVE_VI = {"push": "đẩy vào", "pull": "kéo ra", "dolly": "lia ngang", "track": "bám theo", "crane": "cẩu hạ", "handheld": "cầm tay",
           "static": "đứng yên", "tilt": "nghiêng xuống", "rack": "chuyển nét"}
RISKY = re.compile(r"\b(slap\w*|punch\w*|strik(e|es|ing)|kick\w*|strangl\w*|chok(e|es|ing)|grab\w*|seiz\w*|lunge\w*|attack\w*|fight\w*|weapon|gun|knife|"
                   r"blade|blood\w*|gore|violent|blast|thrown|throat|kiss\w*|in bed|undress\w*|naked|nude|shirtless|crash\w*|smash\w*|hit|hits|hitting|"
                   r"shoot\w*|fist\w*|shov\w*|drag\w*|tied|threaten\w*|beat\w*|bang\w*|throw\w*|shove\w*)\b", re.I)


def S(d, cam, who, act, say=None, loc=None, look=None, light=None):
    return dict(d=d, cam=cam, who=who, act=act, say=say, loc=loc, look=look or {}, light=light)


def P(num, title, loc, looks, hook, cliff, tr, shots, light=None):
    return dict(num=num, title=title, loc=loc, looks=looks, hook=hook, cliff=cliff, tr=tr, shots=shots, light=light)


def syllables(text):
    return len([w for w in re.split(r"\s+", re.sub(r"[^\w'À-ỹ\s]", " ", text)) if w.strip("'")])


def speech_secs(name, pace, line):
    return syllables(line) / (RATE.get(name, 4.0) * PACE[pace][0])
