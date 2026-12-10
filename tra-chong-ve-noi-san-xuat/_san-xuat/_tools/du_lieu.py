"""Trả Chồng Về Nơi Sản Xuất — nhân vật, bộ đồ, đạo cụ, bối cảnh (nguồn duy nhất)."""

PEOPLE = {
 "Anh": dict(short="a petite 36-year-old Vietnamese woman with a chin-length bob", vn="Ánh", role="the leader of the 'Sisters' Club', a hired jealousy-confrontation service",
   face="a petite 36-year-old Vietnamese woman from a Northern city, about 1.52 m tall, compact and energetic, a round face with a determined jaw, "
        "sharp observant dark eyes, straight black hair cut in a neat chin-length bob, no makeup except a little lip balm",
   voice="woman of 36, firm clear alto, quick and dry, a little humour under it"),
 "Vinh": dict(short="a tall, handsome 40-year-old Vietnamese man", vn="Vinh", role="Ánh's husband, a driving instructor",
   face="a tall, handsome 40-year-old Vietnamese man, well-groomed, short neat black hair with a side part, a warm easy smile with even white teeth, "
        "gentle crinkled eyes, clean-shaven, a light tan",
   voice="man of 40, soft smooth baritone, slow and kind, never raises his voice, sounds like a patient teacher"),
 "Han": dict(short="a tall, gentle 27-year-old Vietnamese woman with long straight hair", vn="Hân", role="a kindergarten teacher, the client of order number one hundred",
   face="a tall, slender 27-year-old Vietnamese woman, about 1.68 m, half a head taller than Ánh, a soft oval face, big innocent eyes, a shy smile, "
        "long straight black hair down to mid-back",
   voice="woman of 27, soft sweet gentle voice, a little hesitant, polite"),
 "Tram": dict(short="a glamorous 25-year-old Vietnamese woman with permed brown hair and red lipstick", vn="Trâm", role="a new driving student, the third woman",
   face="a glamorous 25-year-old Vietnamese woman, medium height, a heart-shaped face with sharp cat-eye eyeliner, bold red lipstick, "
        "long permed chestnut-brown hair, large round gold hoop earrings",
   voice="woman of 25, bright sugary voice with a cold edge, lazy and confident"),
 "BaSinh": dict(short="a 64-year-old Vietnamese grandmother with a grey bun and a palm-leaf fan", vn="Bà Sinh", role="Vinh's mother",
   face="a sturdy 64-year-old Vietnamese woman, a broad proud face, sharp eyes behind thin wire glasses, silver-grey hair pulled into a tight low bun",
   voice="woman of 64, strong nasal Northern voice, scolding, used to being obeyed"),
 "CoLoan": dict(short="a plump 58-year-old Vietnamese woman with curly permed hair and a loudspeaker", vn="Cô Loan", role="the club's 'loudspeaker', a former ward announcer",
   face="a plump, cheerful 58-year-old Vietnamese woman, round face, bright lively eyes, short tightly curled permed black hair, laugh lines",
   voice="woman of 58, big resonant official announcer's voice, crisp diction, warm when quiet"),
 "Bo": dict(short="a lanky 21-year-old Vietnamese young man in a bucket hat", vn="Bơ", role="Cô Loan's nephew, the only young man in the club",
   face="a lanky, goofy 21-year-old Vietnamese young man, thin face, big expressive eyes, messy black hair under a bucket hat, a boyish grin",
   voice="young man of 21, light quick voice, excitable"),
 "BaThom": dict(short="a 60-year-old Vietnamese countryside mother in a thin wool headscarf", vn="Bà Thơm", role="Hân's mother, up from the countryside",
   face="a small, weathered 60-year-old Vietnamese countryside woman, sun-browned skin, kind tired eyes, a gentle mouth, greying hair under a thin wool headscarf",
   voice="woman of 60, soft slow countryside Northern voice, plain and dry-witted"),
}
VOICE = {"Anh": "Kore", "Vinh": "Algieba", "Han": "Despina", "Tram": "Laomedeia", "BaSinh": "Gacrux",
         "CoLoan": "Pulcherrima", "Bo": "Puck", "BaThom": "Sulafat"}

WHISTLE = "a small red plastic whistle on a red cord around her neck"
RING = "a plain gold wedding band on her left ring finger"
# mã: (người, tên trên Flow, bộ đồ, cảnh dùng, ghi chú)   ★ = bộ gốc
LOOK = {
 "AN1": ("Anh", "Ánh · Áo khoác bò", f"a faded blue denim jacket over a plain white T-shirt, black straight trousers, white sneakers, {WHISTLE}, {RING}",
         "01–04, 06–09, 11, 16, 18, 19 (đầu), 21 (cuối)–23", "★ Đi đơn"),
 "AN6": ("Anh", "Ánh · Áo khoác bò, không còi", f"a faded blue denim jacket over a plain white T-shirt, black straight trousers, white sneakers, no whistle around her neck, {RING}",
         "18 (sau khi tháo còi)–21", "Đã tháo còi"),
 "AN2": ("Anh", "Ánh · Áo len ở nhà", f"a thin oatmeal knit sweater, loose grey house trousers, a dark-green kitchen apron, soft slippers, no whistle, {RING}",
         "02 (tối), 05, 12, 13, 15", "Ở nhà"),
 "AN5": ("Anh", "Ánh · Đồ ngủ", f"a pale-blue cotton pyjama set, no whistle, {RING}", "10", "Phòng ngủ"),
 "AN3": ("Anh", "Ánh · Sơ mi ra quân", f"a crisp white long-sleeved shirt tucked into black trousers, black flat shoes, {WHISTLE}, {RING}", "24–29", "Ngày ra quân"),
 "AN4": ("Anh", "Ánh · Một tháng sau", "a faded blue denim jacket over a grey T-shirt, black trousers, white sneakers, a small red whistle on a red cord around her neck, bare wrists and bare fingers, no rings, no bracelet",
         "30", "Không nhẫn, không vòng"),
 "VI1": ("Vinh", "Vinh · Polo đi dạy", "a crisp white polo shirt, aviator sunglasses hooked on the collar, beige chinos, brown loafers", "02, 09, 12–16, 19, 22", "★ Đi dạy"),
 "VI2": ("Vinh", "Vinh · Tạp dề ở nhà", "a navy-blue T-shirt under a blue-and-white striped kitchen apron, grey shorts, house slippers", "02, 05", "Nấu ăn"),
 "VI5": ("Vinh", "Vinh · Đồ ngủ", "a soft grey cotton pyjama set", "10", "Phòng ngủ"),
 "VI3": ("Vinh", "Vinh · Sơ mi ra mắt", "a freshly pressed white long-sleeved dress shirt, dark-grey trousers, polished black shoes", "24–29", "Ngày ra mắt"),
 "VI4": ("Vinh", "Vinh · Rửa bát", "an old faded grey T-shirt, a plain yellow apron, yellow rubber dishwashing gloves", "30", "Một tháng sau"),
 "HA1": ("Han", "Hân · Áo len vàng kem", "a cream-yellow knit cardigan over a white collared blouse, a long beige pleated skirt, white canvas shoes, a soft floral fabric headband, a plain canvas tote bag",
         "01, 03, 06, 07, 09, 12–16", "★ Hiền"),
 "HA2": ("Han", "Hân · Áo khoác tối", "a dark navy hooded jacket over a black top, dark jeans, long hair loose and falling over her face, no headband", "20–21", "Đi nghe lén"),
 "HA3": ("Han", "Hân · Sơ mi xanh", "a light-blue cotton shirt, beige straight trousers, white sneakers, long hair tied in a high ponytail, no headband", "23–30", "Hết hiền"),
 "TR1": ("Tram", "Trâm · Áo đỏ", "a fitted bright-red knit top, a white mini skirt, white ankle boots, black sunglasses pushed up on her head, a pink satin scrunchie holding part of her hair",
         "19, 20, 21, 30", "★"),
 "TR2": ("Tram", "Trâm · Váy đỏ sẫm", "a dark-red satin slip dress with a cropped black jacket, black heels, hair loose with no scrunchie", "24–26", "Ngày ra mắt"),
 "BS1": ("BaSinh", "Bà Sinh · Áo len nâu", "a brown buttoned wool cardigan over a cream blouse, black trousers, cloth slippers", "02, 07*, 11, 16, 17, 22, 28–30", "★ Một bộ (quạt nan là đạo cụ)"),
 "CL1": ("CoLoan", "Cô Loan · Đồ bộ hoa", "a bright floral two-piece cotton house set under a lightweight lilac sun-protection jacket, plastic sandals",
         "01–04, 08, 09, 16–19, 23, 30", "★ Thường ngày"),
 "CL2": ("CoLoan", "Cô Loan · Áo dài nhung", "a burgundy velvet áo dài over black trousers, low heels", "24–29", "Ngày ra quân"),
 "BO1": ("Bo", "Bơ · Mũ tai bèo", "an olive bucket hat, an oversized pale-orange T-shirt, baggy cargo trousers, sneakers, black headphones around his neck", "01–04, 08, 09, 18–20, 23–26, 28–30", "★ Một bộ"),
 "BT1": ("BaThom", "Bà Thơm · Áo mới đi phố", "a new purple floral blouse still showing fold creases, black trousers, a thin grey wool headscarf, a woven rattan basket of country gifts", "27", "★ Một bộ"),
}

PROPS = {
 "P_VONG": ("Đạo cụ · Vòng bạc đá xanh", "a slim polished silver bangle set with one small oval blue-green stone; all three bangles in the film are identical copies of this one"),
 "P_COI": ("Đạo cụ · Còi đỏ", "a small red plastic referee whistle on a red cord"),
 "P_LOA": ("Đạo cụ · Loa cầm tay", "a small white hand-held loudspeaker with a pistol grip and a grey strap, no brand marks"),
 "P_LOAKEO": ("Đạo cụ · Loa kéo", "a black portable trolley loudspeaker on two wheels with a pull-up handle, no brand marks"),
 "P_ONGNHOM": ("Đạo cụ · Ống nhòm", "a pair of compact black binoculars with a black neck strap"),
 "P_CHIAKHOA": ("Đạo cụ · Chùm chìa khóa", "a bunch of four keys on a steel ring with a small silver keychain shaped like a steering wheel"),
 "P_BUOCTOC": ("Đạo cụ · Dây buộc tóc hồng", "a bright-pink satin hair scrunchie"),
 "P_PHONGBI": ("Đạo cụ · Phong bì vẽ hoa", "a plain white paper envelope decorated with childish crayon drawings of red and yellow flowers, no writing"),
 "P_KHAY": ("Đạo cụ · Khay gỗ", "a small rectangular dark wooden serving tray"),
 "P_BIAKEP": ("Đạo cụ · Bìa kẹp hồ sơ", "a plain black clipboard folder, always held with its back toward the camera so no page is visible"),
 "P_QUAT": ("Đạo cụ · Quạt nan", "a round traditional woven palm-leaf hand fan with a bamboo handle"),
 "P_XETRANG": ("Đạo cụ · Xe trắng", "a clean white mid-size four-door sedan with no badges, no logos and a blank plain number plate"),
 "P_NHAN": ("Đạo cụ · Nhẫn cưới", "a plain gold wedding band"),
}

PLACES = {
 "QUAN_VH": ("A busy pavement café in a Northern Vietnamese city on a sunny Saturday morning: low plastic tables and stools under a tree, glasses of iced tea, "
             "motorbikes parked along the kerb, the shopfront behind with no readable sign.", "street traffic, spoons on glasses, chatter"),
 "TUONG_HOA": ("A quiet street beside a low wall painted with big cheerful flowers and suns in a child's style, no words; soft morning light.", "birds, a distant motorbike"),
 "CUA_QUAN": ("The kerb in front of the same pavement café in warm late-afternoon light, a white sedan pulling up.", "traffic, a car door"),
 "BEP": ("The warm kitchen-dining room of a narrow three-storey city house: wooden table for two, a gas stove with a steaming pot, a row of hooks with a nail by the door, "
         "a small window with a potted herb, a warm pendant lamp; evening.", "soup simmering, a fridge humming"),
 "GARA": ("The narrow ground-floor garage of the same city house at night, a white sedan parked inside, one bare bulb, a rolled-down metal shutter behind.", "a bulb buzzing, distant traffic"),
 "PHONG_NGU": ("A tidy bedroom in the same house at night: a double bed with white sheets, a bedside lamp, a glass of ginger tea on the nightstand.", "a clock ticking, an air conditioner"),
 "NHA_TAM": ("A small tiled bathroom of the same house at night, a tap running into the basin, a mirror fogging, cold white light.", "running water"),
 "SAN_THUONG": ("The rooftop terrace headquarters of the Sisters' Club on top of a narrow city house: potted bougainvillea and chilli plants, a clothesline, a folding table "
                "with plastic stools, a thermos and tea glasses, a tin-roofed corner, other rooftops and tangled cables behind; bright daylight.", "pigeons, city hum, wind"),
 "SAN_THUONG_DEM": ("The same rooftop terrace at night: a string of warm bulbs, city lights and dark rooftops behind, the folding table under the light.", "night traffic far below, wind"),
 "SAN_THUONG_SANG": ("The same rooftop terrace at sunrise one month later, soft warm golden light, mist over the rooftops.", "birds, a first motorbike"),
 "QUAN_SV": ("A leafy garden café: wooden tables between potted palms and climbing vines, sunlight filtering through leaves, wicker chairs, glasses of juice.", "birds, soft chatter, leaves"),
 "BAI_DAT": ("A narrow strip of vegetable plots on the edge of the city in late-afternoon light: rows of greens and herbs, bamboo stakes, a watering ditch, "
             "half-built houses on the far side.", "wind, a watering can, crickets starting"),
 "QUAN_NUOC": ("A tiny street tea stall at night opposite the mouth of a narrow residential lane: low plastic stools, a glass jar of snacks, a dim bulb, a kettle.", "a kettle, traffic"),
 "NGO_TRO": ("The mouth of a narrow residential lane at night, a white sedan parked by the kerb under a yellow streetlamp, seen from across the road.", "a scooter passing"),
 "CONG_XANH": ("The front of a narrow city house at night: a green-painted steel sliding gate and a front door with a doorbell, a small porch with potted plants, "
               "a yellow porch light, a quiet lane.", "crickets, a TV next door"),
 "XE_TRONG": ("The front seats inside a white sedan at night, city lights sliding across the windscreen.", "the engine, indicator ticking"),
 "PHONG_TRO": ("A small rented room at night: a single bed, a desk with children's crayon drawings pinned above it, a desk lamp.", "a fan, a neighbour's radio"),
 "SAN_BASINH": ("The front courtyard of an older two-storey house with a bougainvillea arch over a low iron gate, potted plants, a plastic chair; afternoon sun.", "hens next door, a radio"),
 "NHA_BASINH": ("The front room of the same older house: a dark wooden sofa set, a lace-covered table, a family altar with incense (no portrait photo); evening lamp light.", "a clock ticking"),
 "CONG_BASINH": ("The street in front of the same older house: the bougainvillea arch over the low iron gate, a narrow lane, neighbours' doors; afternoon.", "lane noise, a dog"),
 "BEP_BASINH": ("The kitchen of the same older house: a big sink full of bowls, tiled walls, a window, morning light.", "water, dishes clinking"),
 "NGO_CHO": ("A narrow, crowded market lane on a weekday morning in front of a narrow house with a rooftop terrace: vegetable baskets, plastic stools, shoppers with bags, "
             "motorbikes edging through, no readable signs.", "market chatter, a motorbike horn, a vendor calling"),
 "NGO_CHO_XE": ("The far side of the same market lane where a white sedan is parked half on the kerb, seen across the passing crowd.", "market chatter"),
 "DAU_NGO": ("The quieter end of the same market lane where it meets a bigger street, an old electricity pole, a tea vendor's empty stool.", "traffic"),
 "TIEM_BAC": ("A small silver-jewellery shop: a glass counter with silver bangles and rings on dark velvet, a work bench with a magnifying lamp; bright white light.", "a fan, faint filing"),
 "SAN_TAP": ("The edge of a driving-practice yard behind a chain-link fence: painted lanes and cones, a white sedan parked by the fence; flat afternoon light.", "cones, an engine, wind"),
 "PHONG_RIENG": ("A private dining room in a mid-range restaurant: a round table with a white cloth and a vase of fresh flowers, a sliding wooden door, a window; bright noon.", "muffled restaurant noise"),
 "SANH": ("The lobby of the same restaurant: a row of cushioned chairs by a large potted plant, a marble floor, a glass front door; noon light.", "muffled voices, a door chime"),
 "XE_HOI": ("Inside an old grey seven-seat minivan driving through the city in late afternoon, the club's loudspeaker and tray on the seats.", "the engine, city noise"),
 "DUONG_PHO": ("A city pavement outside an office building at sunrise, blank glass doors, no signs.", "morning traffic"),
 "PHONG_TRAM": ("A rented modern studio apartment, a messy vanity table with makeup, a ring light switched off, morning.", "an air conditioner"),
}

LOC = {"QUAN_VH": "Bối cảnh · Quán vỉa hè", "CUA_QUAN": "Bối cảnh · Quán vỉa hè",
       "BEP": "Bối cảnh · Bếp nhà Ánh", "GARA": "Bối cảnh · Gara nhà Ánh", "CONG_XANH": "Bối cảnh · Cổng xanh nhà Ánh",
       "SAN_THUONG": "Bối cảnh · Sân thượng hội", "SAN_THUONG_DEM": "Bối cảnh · Sân thượng hội", "SAN_THUONG_SANG": "Bối cảnh · Sân thượng hội",
       "QUAN_SV": "Bối cảnh · Quán sân vườn", "BAI_DAT": "Bối cảnh · Bãi rau",
       "SAN_BASINH": "Bối cảnh · Nhà bà Sinh", "CONG_BASINH": "Bối cảnh · Nhà bà Sinh", "NHA_BASINH": "Bối cảnh · Trong nhà bà Sinh",
       "NGO_CHO": "Bối cảnh · Ngõ chợ", "NGO_CHO_XE": "Bối cảnh · Ngõ chợ", "DAU_NGO": "Bối cảnh · Ngõ chợ",
       "SAN_TAP": "Bối cảnh · Sân tập lái", "PHONG_RIENG": "Bối cảnh · Phòng riêng nhà hàng", "SANH": "Bối cảnh · Phòng riêng nhà hàng",
       "XE_TRONG": "Bối cảnh · Trong xe trắng"}

GRADE = {1: "Grade: warm, sunny, lively comedy tones.", 2: "Grade: slightly cooler, evening blues creeping in.",
         3: "Grade: harsher contrast, grey-blue shadows, uneasy.", 4: "Grade: bright clean whites, then warm golden light at the end."}

CINE = ("Feature-film cinematography for a premium Vietnamese urban family comedy-drama: shot on ARRI Alexa 35 with Cooke S4/i lenses, 24 fps, "
        "16:9 full frame without letterbox bars; motivated natural light, layered depth, rich true-to-life Vietnamese skin tones, fine 35mm grain, "
        "shallow depth of field. Grounded, truthful acting with precise comic timing and micro-expressions; never CGI, never a sitcom set, never an advertisement.")

AVOID = ("On-screen text, TV channel logos or broadcaster bugs in any corner, character names written on screen, subtitles, captions, logos, watermarks, "
         "brand badges on cars, phones or loudspeakers, readable writing on paper, folders, envelopes, phone screens, number plates or signs; any cut or second camera angle; "
         "the same person appearing twice, twins or look-alike doubles; extra people in focus; distorted hands or fused fingers; any slapping, pushing, grabbing, "
         "hair-pulling or physical contact in a confrontation; bodies merging; face, hair or costume changes; plastic or waxy skin; flashing or cutting to an attached "
         "reference portrait or a plain grey studio backdrop; repeated, echoed or stuttered words; an off-screen narrator; background music; Southern or Central "
         "Vietnamese accents.")

REF_TAIL = ("; plain light-grey studio background, soft even daylight, natural skin texture with pores and fine wrinkles, realistic proportions, 8K. "
            "Not resembling any real person.")

# Thoại dự phòng nếu Flow chặn chữ "đánh" (script sinh thêm bản _b.txt cho shot nào có chữ này)
ALT = [("đánh ghen thuê", "hỏi tội thuê"), ("đánh ghen", "ra quân"), ("Đánh tao", "Xử tao"), ("bị đánh", "bị hỏi tội"),
       ("Đánh hộ", "Làm hộ"), ("đánh hộ", "làm hộ"), ("đánh con", "xử con"), ("đánh", "xử")]


# ── Chuẩn prompt Flow (fk-scriptwriter §C/§F, fk-character-bible §1, OMNI_FLASH "Prompts") ──
# Ảnh tham chiếu giữ mặt và trang phục; prompt chỉ nhắc trạng thái trang phục ngắn gọn.
WARD = {
 "AN1": "denim jacket, red whistle on a cord round her neck", "AN6": "denim jacket, no whistle round her neck",
 "AN2": "oatmeal sweater and green kitchen apron", "AN5": "pale-blue pyjamas", "AN3": "crisp white shirt, red whistle round her neck",
 "AN4": "denim jacket, red whistle, bare wrists, no ring", "VI1": "white polo, sunglasses hooked on the collar", "VI2": "navy T-shirt and striped apron",
 "VI5": "grey pyjamas", "VI3": "pressed white dress shirt", "VI4": "old grey T-shirt, yellow apron, rubber gloves",
 "HA1": "cream-yellow cardigan, floral headband", "HA2": "dark navy hood up, hair loose over her face", "HA3": "light-blue shirt, high ponytail, no headband",
 "TR1": "bright-red top, sunglasses on her head, pink scrunchie", "TR2": "dark-red satin dress, hair loose", "BS1": "brown cardigan",
 "CL1": "floral house set and lilac jacket", "CL2": "burgundy velvet áo dài", "BO1": "olive bucket hat, orange T-shirt, headphones round his neck",
 "BT1": "new purple floral blouse, grey wool headscarf",
}
# Ánh sáng khóa theo bối cảnh (fk-camera-guide: Lighting; fk-scriptwriter §C9)
LIGHT = {
 "QUAN_VH": "bright late-morning sun, soft shade under the tree", "TUONG_HOA": "soft morning daylight", "CUA_QUAN": "warm golden late-afternoon sun",
 "BEP": "warm tungsten pendant lamp, motivated practicals", "GARA": "single bare bulb, hard shadows", "PHONG_NGU": "warm bedside lamp, then blue darkness",
 "NHA_TAM": "cold white bathroom light", "SAN_THUONG": "bright natural daylight", "SAN_THUONG_DEM": "warm string bulbs against blue night",
 "SAN_THUONG_SANG": "warm golden sunrise, light mist", "QUAN_SV": "dappled sunlight through leaves", "BAI_DAT": "low golden late-afternoon sun",
 "QUAN_NUOC": "dim yellow bulb and streetlamp", "NGO_TRO": "yellow streetlamp at night", "CONG_XANH": "yellow porch light at night",
 "XE_TRONG": "city lights sliding across faces at night", "PHONG_TRO": "single desk lamp at night", "SAN_BASINH": "warm afternoon sun through bougainvillea",
 "NHA_BASINH": "warm evening lamp light", "CONG_BASINH": "flat afternoon daylight", "BEP_BASINH": "soft morning window light",
 "NGO_CHO": "harsh morning sun, busy shadows", "NGO_CHO_XE": "harsh morning sun", "DAU_NGO": "flat morning daylight",
 "TIEM_BAC": "bright white shop light", "SAN_TAP": "flat afternoon daylight", "PHONG_RIENG": "bright clean noon window light",
 "SANH": "bright noon light through glass doors", "XE_HOI": "late-afternoon sun flickering through the windows", "DUONG_PHO": "cool early-morning light",
 "PHONG_TRAM": "soft morning light",
}
NEG = ("subtitles, captions, watermark, text overlay, logos, readable text, cuts, duplicate faces, extra people in focus, "
       "fused fingers, physical contact, costume changes, background music")
STYLE = "Cinematic Vietnamese family drama, 35mm grain, shallow depth of field"
