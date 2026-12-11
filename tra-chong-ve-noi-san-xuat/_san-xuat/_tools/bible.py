#!/usr/bin/env python3
"""Trả Chồng Về Nơi Sản Xuất — Bible nhân vật, bộ đồ theo bối cảnh, đạo cụ, bối cảnh & trạng thái Google Flow.

Đồng bộ trực tiếp với Google Flow Project:
https://flow.google.com/project/013e6792-2b91-4401-a522-cc38a48365c6
"""

FLOW_PROJECT_URL = "https://flow.google.com/project/013e6792-2b91-4401-a522-cc38a48365c6"
FLOW_PROJECT_ID = "013e6792-2b91-4401-a522-cc38a48365c6"
FLOW_ACCOUNT = "Td0704 Td (tdtd.130496@gmail.com · ULTRA)"

# ───────────────────────── NHÂN VẬT: khóa mặt + giọng Flow đã chốt ─────────────────────────
PEOPLE = {
    "Anh": dict(
        vn="Ánh",
        role="head of the Sisters' Club, the wife",
        short="a 36-year-old Vietnamese woman, petite (1m52), chin-length black bob hair, sharp observant eyes",
        face=(
            "a 36-year-old Northern Vietnamese woman, petite and sturdy (about 1m52), clean chin-length straight black bob hair, "
            "expressive sharp dark eyes, natural light makeup, small determined mouth, natural skin texture"
        ),
        voice_flow="kore",
        voice="firm clear Northern alto, crisp and dry",
    ),
    "Vinh": dict(
        vn="Vinh",
        role="driving instructor, the husband",
        short="a tall 40-year-old Vietnamese man, handsome, neatly side-parted black hair, calm charming smile",
        face=(
            "a handsome 40-year-old Northern Vietnamese man, tall (about 1m76), clean-shaven, neatly side-parted thick black hair, "
            "warm disarming eyes, practiced gentle smile, well-kept hands"
        ),
        voice_flow="algieba",
        voice="soft smooth Northern baritone, slow and unhurried, never raises his voice",
    ),
    "Han": dict(
        vn="Hân",
        role="kindergarten teacher, client number 100",
        short="a tall 27-year-old Vietnamese woman (1m68, half a head taller than Ánh), slim, long straight black hair",
        face=(
            "a gentle 27-year-old Northern Vietnamese woman, tall and slender (about 1m68, half a head taller than Ánh), "
            "soft oval face, clear trusting dark eyes, long straight black hair, light natural look"
        ),
        voice_flow="despina",
        voice="soft gentle Northern soprano, sincere and slightly shy",
    ),
    "Tram": dict(
        vn="Trâm",
        role="Vinh's new driving student, the scheming mistress",
        short="a striking 25-year-old Vietnamese woman, wavy dyed-brown hair, red lipstick, large gold hoop earrings",
        face=(
            "a stylish, sharp-featured 25-year-old Northern Vietnamese woman, slender (about 1m64), glossy wavy dyed-brown hair, "
            "confident dark eyes, bright red lipstick, polished makeup, large round gold hoop earrings"
        ),
        voice_flow="laomedeia",
        voice="sweet polished Northern voice, calm and unapologetic",
    ),
    "BaSinh": dict(
        vn="Bà Sinh",
        role="Vinh's mother, the mother-in-law",
        short="a 64-year-old Vietnamese woman, grey hair in a neat bun, sharp dignified gaze",
        face=(
            "a dignified 64-year-old Northern Vietnamese woman, slim and upright, salt-and-pepper grey hair in a neat low bun, "
            "sharp scrutinising eyes, fine wrinkles, composed austere expression"
        ),
        voice_flow="gacrux",
        voice="crisp authoritative Northern older woman voice, blunt and measured",
    ),
    "CoLoan": dict(
        vn="Cô Loan",
        role="former ward loudspeaker announcer, club announcer",
        short="a sturdy 58-year-old Vietnamese woman, short permed black hair, lively expressive face",
        face=(
            "a warm, sturdy 58-year-old Northern Vietnamese woman, round lively face, short permed black hair, "
            "bright expressive eyes, energetic posture"
        ),
        voice_flow="pulcherrima",
        voice="big resonant Northern announcer voice, lively and emphatic",
    ),
    "Bo": dict(
        vn="Bơ",
        role="Cô Loan's nephew, honorary sister and club scout",
        short="a lean 21-year-old Vietnamese young man, bright curious eyes, quick grin",
        face=(
            "a lean, cheerful 21-year-old Northern Vietnamese young man, short messy black hair, quick observant eyes, "
            "playful honest face, youthful build"
        ),
        voice_flow="puck",
        voice="bright quick Northern young man voice, playful and earnest",
    ),
    "BaThom": dict(
        vn="Bà Thơm",
        role="Hân's mother from the countryside",
        short="a 60-year-old Vietnamese country mother, warm weathered face, traditional headscarf",
        face=(
            "a warm, weathered 60-year-old Northern Vietnamese country woman, gentle sun-tanned lined face, "
            "kind steady eyes, dark hair tucked neatly under a traditional headscarf"
        ),
        voice_flow="sulafat",
        voice="warm plainspoken Northern older woman voice, calm and loving",
    ),
}

# ─────────────── BỘ ĐỒ: mỗi bộ = 1 nhân vật riêng trên Flow, đổi theo từng bối cảnh ───────────────
# mã: dict(person, flow_name, short_desc, outfit, note, on_flow, base_code)
LOOK = {
    # ── ÁNH (7 bộ theo từng bối cảnh & chặng phim) ──
    "AN1": dict(
        person="Anh",
        flow_name="Ánh · Áo khoác bò",
        short_desc="faded denim jacket over white T-shirt, black trousers, red whistle on a red cord around her neck",
        outfit="faded blue denim jacket over a plain white T-shirt, black straight trousers, white sneakers, a small red plastic whistle on a red cord around her neck, plain gold wedding band on left ring finger",
        note="★ Đi đơn & ngoài phố Hồi 1–3 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "AN2": dict(
        person="Anh",
        flow_name="Ánh · Áo len ở nhà",
        short_desc="oatmeal knit sweater, dark-green kitchen apron, grey house trousers, no whistle",
        outfit="thin oatmeal knit sweater, dark-green kitchen apron tied at the waist, loose grey house trousers, white soft house slippers, plain gold wedding band, no whistle",
        note="Ở nhà nấu ăn/bếp/cổng tối (đã có trên Flow)",
        on_flow=True,
        base_code="AN1",
    ),
    "AN3": dict(
        person="Anh",
        flow_name="Ánh · Không còi",
        short_desc="faded denim jacket over white T-shirt, black trousers, nothing around her neck (no whistle, no cord)",
        outfit="faded blue denim jacket over a plain white T-shirt, black straight trousers, white sneakers, plain gold wedding band, nothing around her neck: no whistle, no cord",
        note="Cảnh 18 sau khi tháo còi đặt xuống bàn (đã có trên Flow)",
        on_flow=True,
        base_code="AN1",
    ),
    "AN4": dict(
        person="Anh",
        flow_name="Ánh · Đồ ngủ ở nhà",
        short_desc="soft pale-sage cotton pyjama set, bare face, gold wedding band, no whistle",
        outfit="soft pale-sage cotton long-sleeved pyjama set, bare face without makeup, plain gold wedding band, silver bangle with blue-green stone on left wrist, house slippers, no apron, no whistle",
        note="Cảnh 10 phòng ngủ ban đêm (đã tạo trên Flow · id d5a2f004)",
        on_flow=True,
        base_code="AN1",
    ),
    "AN5": dict(
        person="Anh",
        flow_name="Ánh · Sơ mi thăm mẹ",
        short_desc="neat beige cotton button-down shirt, dark-navy trousers, silver bangle, no whistle",
        outfit="neat beige cotton three-quarter-sleeve button-down shirt, dark-navy straight trousers, flat dark loafers, silver bangle with blue-green stone and gold wedding band, no denim jacket and no whistle",
        note="Cảnh 11 sang nhà bà Sinh mang hoa quả (đã tạo trên Flow · id 804e31a1)",
        on_flow=True,
        base_code="AN1",
    ),
    "AN6": dict(
        person="Anh",
        flow_name="Ánh · Sơ mi trắng",
        short_desc="crisp white button-down shirt, black trousers, red whistle on red cord, no silver bangle",
        outfit="crisp white long-sleeved button-down shirt tucked into black straight trousers, flat black shoes, small red plastic whistle on a red cord around her neck, gold wedding band on left hand, bare right wrist with NO silver bangle",
        note="Cảnh 24–29 Ngày ra quân / Trả hàng (CẦN TẠO MỚI — trang phục chính thức đơn 100)",
        on_flow=False,
        base_code="AN1",
    ),
    "AN7": dict(
        person="Anh",
        flow_name="Ánh · Đơn 101",
        short_desc="faded denim jacket over pale-blue T-shirt, red whistle on cord, bare hands with NO ring and NO bangle",
        outfit="faded blue denim jacket over a fresh pale-blue T-shirt, black straight trousers, white sneakers, red plastic whistle on red cord around her neck, completely bare hands and wrists with NO wedding ring and NO silver bangle",
        note="Cảnh 30 Một tháng sau (CẦN TẠO MỚI — tay không nhẫn không vòng)",
        on_flow=False,
        base_code="AN1",
    ),

    # ── VINH (5 bộ theo từng bối cảnh & chặng phim) ──
    "VI1": dict(
        person="Vinh",
        flow_name="Vinh · Polo đi dạy",
        short_desc="crisp white polo shirt with aviator sunglasses hooked on the collar, beige chinos",
        outfit="crisp white polo shirt with aviator sunglasses hooked on the collar, beige chinos, brown leather loafers",
        note="★ Đi dạy lái, đón vợ, đi chơi Hồi 1–3 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "VI2": dict(
        person="Vinh",
        flow_name="Vinh · Tạp dề ở nhà",
        short_desc="navy-blue T-shirt under a blue-and-white striped kitchen apron, grey shorts",
        outfit="navy-blue T-shirt under a blue-and-white striped kitchen apron, grey shorts, navy house slippers, no sunglasses",
        note="Nấu ăn / ở bếp nhà Ánh (đã có trên Flow)",
        on_flow=True,
        base_code="VI1",
    ),
    "VI3": dict(
        person="Vinh",
        flow_name="Vinh · Đồ ngủ ở nhà",
        short_desc="soft grey cotton T-shirt and dark-navy pyjama trousers, barefoot",
        outfit="soft heather-grey cotton crew-neck T-shirt and dark-navy cotton pyjama trousers, barefoot, no apron, no sunglasses",
        note="Cảnh 10 phòng ngủ & nhà tắm đêm khuya (đã tạo trên Flow · id babe34d7)",
        on_flow=True,
        base_code="VI1",
    ),
    "VI4": dict(
        person="Vinh",
        flow_name="Vinh · Sơ mi trắng",
        short_desc="pressed crisp white dress shirt, dark charcoal dress trousers, polished black shoes",
        outfit="pressed crisp white long-sleeved dress shirt tucked into dark charcoal dress trousers with black leather belt, polished black shoes, no sunglasses",
        note="Cảnh 24–29 Ngày ra mắt mẹ Hân & bị trả về cổng bà Sinh (CẦN TẠO MỚI)",
        on_flow=False,
        base_code="VI1",
    ),
    "VI5": dict(
        person="Vinh",
        flow_name="Vinh · Tạp dề rửa bát",
        short_desc="faded old light-grey T-shirt under a dark-brown dishwashing apron, rumpled dark trousers",
        outfit="faded old light-grey T-shirt under a plain dark-brown rubber-front dishwashing apron, rumpled dark trousers, slightly messy hair, plastic house sandals",
        note="Cảnh 30 Bếp nhà bà Sinh rửa bát (CẦN TẠO MỚI — đối lập hoàn toàn bộ chồng quốc dân)",
        on_flow=False,
        base_code="VI1",
    ),

    # ── HÂN (4 bộ theo diễn biến tâm lý & bối cảnh) ──
    "HA1": dict(
        person="Han",
        flow_name="Hân · Áo len vàng kem",
        short_desc="cream-yellow knit sweater, cream fabric headband, long straight black hair, silver bangle",
        outfit="soft cream-yellow knit sweater, cream fabric headband on long straight black hair, brown trousers, flat shoes, beige canvas tote bag, silver bangle with blue-green stone on wrist",
        note="★ Giai đoạn ngây thơ/hiền Hồi 1–3 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "HA2": dict(
        person="Han",
        flow_name="Hân · Đồ ngủ phòng trọ",
        short_desc="soft pale-peach cotton lounge T-shirt, hair loose without headband, bare face",
        outfit="soft pale-peach cotton lounge T-shirt and loose cream house trousers, long straight black hair hanging loose with NO headband, bare tear-streaked face, silver bangle with blue-green stone on wrist",
        note="Cảnh 15 cuối phòng trọ đêm muộn ghi âm hủy đơn (đã tạo trên Flow · id 46f4e423)",
        on_flow=True,
        base_code="HA1",
    ),
    "HA3": dict(
        person="Han",
        flow_name="Hân · Áo khoác tối màu",
        short_desc="charcoal hooded zip jacket, no headband, long straight black hair falling forward hiding her face",
        outfit="oversized charcoal-grey hooded zip jacket over a dark T-shirt, dark jeans, sneakers, NO headband, long straight black hair worn loose falling forward partly shielding her face, silver bangle on wrist",
        note="Cảnh 20–21 Đi nghe lén ở quán sân vườn (CẦN TẠO MỚI)",
        on_flow=False,
        base_code="HA1",
    ),
    "HA4": dict(
        person="Han",
        flow_name="Hân · Sơ mi xanh buộc tóc",
        short_desc="crisp pale-blue shirt, hair tied up in a high ponytail without headband, bare wrist (no bangle)",
        outfit="crisp pale-blue long-sleeved button-down shirt tucked into dark-navy trousers, clean white sneakers, long black hair tied neatly in a high ponytail with NO headband, completely bare wrists with NO silver bangle",
        note="Cảnh 23–30 Lột xác hết hiền, ngày ra quân & gia nhập hội (CẦN TẠO MỚI)",
        on_flow=False,
        base_code="HA1",
    ),

    # ── TRÂM (2 bộ theo bối cảnh ngoài đường vs nhà hàng) ──
    "TR1": dict(
        person="Tram",
        flow_name="Trâm · Áo đỏ",
        short_desc="fitted bright-red top, sunglasses perched on wavy brown hair, pink hair scrunchie, large hoop earrings",
        outfit="fitted bright-red short-sleeved top, dark slim jeans, sunglasses perched on glossy wavy dyed-brown hair with a pink satin hair scrunchie, red lipstick, large gold hoop earrings, silver bangle with blue-green stone",
        note="★ Sân tập lái & quán cà phê sân vườn cảnh 19–21 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "TR2": dict(
        person="Tram",
        flow_name="Trâm · Váy đỏ sẫm",
        short_desc="sleek deep-crimson midi dress, loose wavy dyed-brown hair, red lipstick, large hoop earrings",
        outfit="sleek deep-crimson fitted knee-length dress, glossy wavy dyed-brown hair worn loose without sunglasses, red lipstick, large gold hoop earrings, small black handbag, red low heels, silver bangle with blue-green stone",
        note="Cảnh 24–26 Phòng riêng nhà hàng & cảnh 30 gọi điện (CẦN TẠO MỚI)",
        on_flow=False,
        base_code="TR1",
    ),

    # ── BÀ SINH (2 bộ: thường ngày vs lễ nhận hàng cổng nhà) ──
    "BS1": dict(
        person="BaSinh",
        flow_name="Bà Sinh · Áo len nâu",
        short_desc="buttoned brown knit cardigan over cream blouse, neat grey bun, dark trousers",
        outfit="buttoned brown knit cardigan over a pale cream collared blouse, loose dark trousers, dark flat slippers, grey hair in a neat low bun",
        note="★ Ở nhà, ngõ chợ & bếp cảnh 02, 11, 16, 17, 22, 30 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "BS2": dict(
        person="BaSinh",
        flow_name="Bà Sinh · Áo lụa sẫm",
        short_desc="dignified dark-burgundy silk traditional buttoned blouse, black trousers, neat grey bun",
        outfit="dignified dark-burgundy silk traditional long-sleeved buttoned blouse, neat black trousers, dark cloth flats, grey hair in a neat low bun",
        note="Cảnh 28–29 Đứng cổng nhận hàng đầy uy nghiêm (CẦN TẠO MỚI — phân biệt với ngày thường)",
        on_flow=False,
        base_code="BS1",
    ),

    # ── CÔ LOAN (2 bộ: thường ngày vs ngày ra quân đơn 100) ──
    "CL1": dict(
        person="CoLoan",
        flow_name="Cô Loan · Đồ bộ hoa",
        short_desc="floral house set under a lilac zip sun-jacket, short permed black hair",
        outfit="patterned floral house set under an open light-lilac zip sun-protection jacket, flat sandals, short permed black hair",
        note="★ Đi đơn thường ngày & sân thượng cảnh 01–23, 30 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "CL2": dict(
        person="CoLoan",
        flow_name="Cô Loan · Áo dài nhung",
        short_desc="deep-plum velvet Vietnamese áo dài with silk trousers, short permed black hair",
        outfit="rich deep-plum velvet traditional Vietnamese áo dài with matching pale-cream silk trousers, small pearl stud earrings, low dress shoes, short permed black hair neatly styled",
        note="Cảnh 24–29 Ngày ra quân ('Đơn một trăm phải mặc đẹp!') (CẦN TẠO MỚI)",
        on_flow=False,
        base_code="CL1",
    ),

    # ── BƠ (2 bộ: thường ngày vs ngày ra quân đơn 100) ──
    "BO1": dict(
        person="Bo",
        flow_name="Bơ · Mũ tai bèo",
        short_desc="olive bucket hat, black headphones around neck, casual peach T-shirt, loose cargo pants",
        outfit="olive-beige bucket hat, black over-ear headphones resting around his neck, casual peach-tan T-shirt, loose olive cargo trousers, sneakers",
        note="★ Thường ngày, đi bám đuôi & sân thượng cảnh 01–23, 30 (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
    "BO2": dict(
        person="Bo",
        flow_name="Bơ · Sơ mi ra quân",
        short_desc="neat pale-olive short-sleeved button-down shirt over white tee, olive bucket hat, headphones around neck",
        outfit="neat pale-olive short-sleeved button-down shirt worn unbuttoned over a crisp white T-shirt, dark chinos, clean sneakers, olive-beige bucket hat and black headphones around his neck",
        note="Cảnh 24–29 Ngày ra quân / Bàn giao (CẦN TẠO MỚI — gọn gàng hơn khi vào nhà hàng & nhà bà Sinh)",
        on_flow=False,
        base_code="BO1",
    ),

    # ── BÀ THƠM (1 bộ duy nhất cảnh 27) ──
    "BT1": dict(
        person="BaThom",
        flow_name="Bà Thơm · Áo mới đi phố",
        short_desc="crisp new blouse with faint fold creases, traditional dark headscarf, countryside woven basket",
        outfit="crisp new pale-blue floral blouse still showing faint fold creases, loose black trousers, dark traditional crow-beak headscarf, flat plastic sandals",
        note="★ Cảnh 27 Dưới sảnh nhà hàng (đã có trên Flow)",
        on_flow=True,
        base_code=None,
    ),
}

# ─────────── 13 ĐẠO CỤ (TOÀN BỘ ĐÃ CÓ TRÊN GOOGLE FLOW!) ───────────
# mã: dict(flow_title, label_vn, desc, on_flow)
PROPS = {
    "P_VONG": dict(
        flow_title="Silver bangle with blue-green stone",
        label_vn="Đạo cụ · Vòng bạc đá xanh",
        desc="a sleek silver cuff bangle set with a single oval blue-green stone",
        on_flow=True,
    ),
    "P_COI": dict(
        flow_title="Red referee whistle on cord",
        label_vn="Đạo cụ · Còi đỏ dây đeo",
        desc="a small bright-red plastic referee whistle on a thin red neck cord",
        on_flow=True,
    ),
    "P_LOA": dict(
        flow_title="White loudspeaker with pistol grip",
        label_vn="Đạo cụ · Loa cầm tay",
        desc="a small white hand-held loudspeaker with a pistol grip and a grey shoulder strap",
        on_flow=True,
    ),
    "P_LOAKEO": dict(
        flow_title="Black portable trolley loudspeaker",
        label_vn="Đạo cụ · Loa kéo",
        desc="a compact black portable trolley loudspeaker with a telescoping handle and no brand logo",
        on_flow=True,
    ),
    "P_ONGNHOM": dict(
        flow_title="Black binoculars with neck strap",
        label_vn="Đạo cụ · Ống nhòm",
        desc="a pair of matte-black compact binoculars on a black woven neck strap",
        on_flow=True,
    ),
    "P_CHIAKHOA": dict(
        flow_title="Keys on steel ring",
        label_vn="Đạo cụ · Chùm chìa khóa vô lăng",
        desc="a bunch of four metal keys on a steel ring with a small silver steering-wheel charm",
        on_flow=True,
    ),
    "P_DAYTOC": dict(
        flow_title="Pink satin hair scrunchie",
        label_vn="Đạo cụ · Dây buộc tóc hồng",
        desc="a soft pink satin hair scrunchie",
        on_flow=True,
    ),
    "P_PHONGBI": dict(
        flow_title="White envelope with crayon drawings",
        label_vn="Đạo cụ · Phong bì vẽ hoa sáp màu",
        desc="a thick plain white paper envelope decorated with childish colourful flowers drawn in wax crayon, with no text",
        on_flow=True,
    ),
    "P_KHAY": dict(
        flow_title="Small wooden serving tray",
        label_vn="Đạo cụ · Khay gỗ",
        desc="a small rectangular smooth natural-wood serving tray with low raised edges",
        on_flow=True,
    ),
    "P_BIAKEP": dict(
        flow_title="Closed black clipboard folder",
        label_vn="Đạo cụ · Bìa kẹp hồ sơ",
        desc="a plain matte-black clipboard folder held with its blank back facing the camera so no writing is visible",
        on_flow=True,
    ),
    "P_QUAT": dict(
        flow_title="Palm leaf hand fan with bamboo h…",
        label_vn="Đạo cụ · Quạt nan",
        desc="a traditional woven bamboo palm-leaf hand fan with a smooth bamboo handle",
        on_flow=True,
    ),
    "P_XE": dict(
        flow_title="White sedan in studio (Đạo cụ · Xe trắng)",
        label_vn="Đạo cụ · Xe trắng",
        desc="a clean white mid-size four-door sedan with no brand badges and no driving-school lettering",
        on_flow=True,
    ),
    "P_NHAN": dict(
        flow_title="Plain gold wedding band (Đạo cụ · Nhẫn cưới)",
        label_vn="Đạo cụ · Nhẫn cưới",
        desc="a simple smooth plain yellow-gold wedding band",
        on_flow=True,
    ),
}

# ───────────────────────────── 22 BỐI CẢNH KHÓA CỨNG (100% SHOT ĐỀU CÓ ẢNH BỐI CẢNH!) ─────────────────────────────
# Mọi bối cảnh đều khóa trục 180°, ánh sáng & âm thanh môi trường riêng.
# flow_title = tên ảnh hiện có trên Flow (nếu on_flow=True) hoặc tên ảnh mới cần tạo bằng Nano Banana 3 (0 tín dụng).
PLACES = {
    # ── 13 BỐI CẢNH ĐÃ CÓ TRÊN FLOW ──
    "CAFE_VIAHE": dict(
        flow_title="Busy cafe pavement in city",
        label_vn="Bối cảnh · Quán cà phê vỉa hè",
        on_flow=True,
        desc="A busy Northern Vietnamese pavement café under old street trees in bright morning sunlight: low wooden tables and plastic stools along the kerb, coffee cups, motorbikes passing blurred in the street, no readable shop signs",
        light="bright golden morning sunlight dappled through street trees",
        audio="spoons clinking on glasses, city morning traffic, distant chatter",
        ref_prompt="",
    ),
    "CAFE_CHIEU": dict(
        flow_title="Busy cafe pavement in city",
        label_vn="Bối cảnh · Trước quán cà phê chiều",
        on_flow=True,
        desc="The kerb in front of the same pavement café in warm late-afternoon sunlight, a white sedan pulled up beside the pavement, old street trees, no readable shop signs",
        light="warm golden late-afternoon sun",
        audio="gentle afternoon traffic, birds in street trees",
        ref_prompt="",
    ),
    "BEP_ANH": dict(
        flow_title="Kitchen interior with steaming pot",
        label_vn="Bối cảnh · Bếp nhà Ánh",
        on_flow=True,
        desc="The warm kitchen-dining room of a narrow three-storey Northern city house: stove and counter on the left with a steaming soup pot, small wooden dining table on the right with warm tungsten pendant light, a small wall nail by the doorway, no readable text",
        light="warm tungsten pendant lamp, motivated practicals",
        audio="soup simmering softly, a fridge humming, quiet evening indoors",
        grade="warm, cosy tones",
        ref_prompt="",
    ),
    "GARA_DEM": dict(
        flow_title="Sedan parked in city garage",
        label_vn="Bối cảnh · Gara nhà Ánh đêm",
        on_flow=True,
        desc="The narrow ground-floor home garage of a Northern Vietnamese tube house at night: concrete floor, tiled lower walls, a white mid-size sedan parked facing the closed roller door, cool overhead fluorescent strip light casting sharp shadows",
        light="cool dim fluorescent tube overhead, deep garage shadows",
        audio="night silence, faint fridge hum from upstairs, distant motorbike",
        grade="cool muted garage tones, quiet mounting tension",
        ref_prompt="",
    ),
    "TRONG_XE_GARA": dict(
        flow_title="Bối cảnh · Ghế phụ xe trắng gara",
        label_vn="Bối cảnh · Ghế phụ xe trắng (đỗ trong gara)",
        on_flow=False,
        desc="View from the open right-hand passenger side into the front passenger seat of a parked white mid-size sedan switched off inside a quiet dim home garage at night: beige fabric front passenger seat noticeably slid far back with generous empty legroom facing a plain smooth glovebox and neutral passenger dashboard with NO steering wheel in front of the seat, cool dim garage fluorescent light filtering through the windshield",
        light="cool dim fluorescent garage light filtering through the windshield into deep shadows",
        audio="dead quiet car interior, faint night silence outside the closed garage door",
        grade="cool muted garage tones, quiet mounting tension",
        extra_neg="steering wheel, driver seat, driving",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: side view from the open right-hand passenger door looking into the front passenger seat of a parked white mid-size sedan inside a dim home garage at night, beige fabric front passenger seat slid noticeably far back facing a plain empty glovebox and smooth beige-grey dashboard with NO steering wheel on this side, cool dim garage fluorescent light, deep realistic shadows.",
    ),
    "SANTHUONG_SANG": dict(
        flow_title="Rooftop terrace with plants and …",
        label_vn="Bối cảnh · Sân thượng hội (ngày)",
        on_flow=True,
        desc="The rooftop terrace headquarters of the Sisters' Club atop a narrow Northern city house: iron staircase landing on the LEFT, corrugated tin awning over a round metal table and plastic stools on the RIGHT, potted bougainvillea and herbs along the parapet, neighbouring city roofs blurred beyond, no readable signs",
        light="bright natural daylight under the open awning",
        audio="pigeons cooing, soft city hum, breeze through potted leaves",
        ref_prompt="",
    ),
    "SANTHUONG_DEM": dict(
        flow_title="Bối cảnh · Sân thượng hội ban đêm",
        label_vn="Bối cảnh · Sân thượng hội (đêm)",
        on_flow=False,
        desc="The same rooftop terrace headquarters at night: iron staircase landing on the LEFT, round metal table and plastic stools on the RIGHT under a string of warm bare yellow bulbs, potted bougainvillea in soft shadow, distant glowing city windows blurred behind, no readable text",
        light="warm overhead string bulbs against deep blue night sky",
        audio="night city hum, crickets, soft evening breeze",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: rooftop terrace of a narrow Northern Vietnamese city house at night, iron staircase landing on the left, metal table and plastic stools on the right under a corrugated awning lit by warm bare yellow bulbs, potted bougainvillea along the low wall, dark night sky and distant blurred apartment lights.",
    ),
    "CAFE_SANVUON": dict(
        flow_title="Vietnamese garden cafe with tables",
        label_vn="Bối cảnh · Quán cà phê sân vườn",
        on_flow=True,
        desc="A quiet Northern Vietnamese garden café with dappled sunlight through green vine trellises: wooden tables spaced between potted ferns and a low koi pond wall, warm timber beams, a secondary table positioned directly behind the main table separated by a low leafy planter, no readable signs",
        light="soft dappled afternoon daylight filtering through vine leaves",
        audio="soft water trickle, leaves rustling, clinking ice in glasses",
        ref_prompt="",
    ),
    "BAIDAT_RAU": dict(
        flow_title="Vegetable plots on city edge",
        label_vn="Bối cảnh · Bãi đất trồng rau",
        on_flow=True,
        desc="An open empty urban-edge dirt lot planted with neat rows of green morning-glory and leafy vegetables, a small rusty water barrel and narrow footpath between raised earth beds, distant new apartment blocks blurred against a late-afternoon sky, no billboards or readable text",
        light="low muted late-afternoon sun casting long cool shadows",
        audio="open wind across the field, distant traffic hum, birds",
        ref_prompt="",
    ),
    "PHONGKHACH_BASINH": dict(
        flow_title="Vietnamese house front room inte…",
        label_vn="Bối cảnh · Phòng khách nhà bà Sinh",
        on_flow=True,
        desc="The traditional front living room of an older Northern Vietnamese house: polished dark-wood carved salon set, porcelain teapot on a low table, pale cream tiled walls, old pendulum wall clock, warm evening lamp light, no readable calendars or text",
        light="warm overhead ceiling bulb with soft indoor shadows",
        audio="steady wall clock ticking, quiet neighbourhood outside",
        ref_prompt="",
    ),
    "SAN_BASINH": dict(
        flow_title="Front courtyard of house",
        label_vn="Bối cảnh · Sân và cổng nhà bà Sinh",
        on_flow=True,
        desc="The tiled front courtyard and iron gate of a traditional Northern Vietnamese house draped with pink bougainvillea: house veranda and wooden front door on the LEFT, open iron gate leading to a quiet neighbourhood lane on the RIGHT, potted kumquat and bonsai along the wall, no house numbers or readable text",
        light="natural afternoon daylight filtering through bougainvillea",
        audio="leaves rustling, distant sparrows, quiet residential alley",
        ref_prompt="",
    ),
    "CONG_ANH_DEM": dict(
        flow_title="House exterior at night",
        label_vn="Bối cảnh · Cổng sắt xanh nhà Ánh đêm",
        on_flow=True,
        desc="The front entrance of a narrow Northern city house at night: warm house porch and open green iron gate on the LEFT, narrow paved residential alley lit by a yellow streetlamp on the RIGHT, potted plants beside the gate, no house number signs",
        light="warm yellow streetlamp mixed with amber porch light in blue night shadows",
        audio="crickets, distant television murmur, quiet night lane",
        ref_prompt="",
    ),
    "TRONG_XE_TRANG": dict(
        flow_title="White sedan interior at night",
        label_vn="Bối cảnh · Trong xe trắng",
        on_flow=True,
        desc="Inside the front cabin of a clean white mid-size sedan: beige fabric seats, steering wheel on the left, front passenger seat noticeably slid far back with generous legroom, neutral dashboard with no glowing logos or readable screens, night streetlamps or daylight visible through the windows",
        light="dim amber streetlamp glow passing across the car interior in deep shadows",
        audio="quiet engine idle, soft car air conditioning, muffled street outside",
        ref_prompt="",
    ),
    "NGO_CHO": dict(
        flow_title="Crowded market lane with motorbikes",
        label_vn="Bối cảnh · Ngõ chợ trước nhà cô Loan",
        on_flow=True,
        desc="A bustling Northern Vietnamese morning market lane: the open wooden doorway of Cô Loan's ground-floor house on the LEFT, vegetable baskets and passing shoppers blurred in the middle, and across the narrow road on the RIGHT a parked white sedan by the opposite kerb, harsh bright morning light, no readable signs or banners",
        light="harsh bright morning sun in a busy open street lane",
        audio="lively morning market chatter, motorbike horns far off, footsteps",
        ref_prompt="",
    ),
    "SAN_TAPLAI": dict(
        flow_title="Sedan parked near fence",
        label_vn="Bối cảnh · Hàng rào sân tập lái",
        on_flow=True,
        desc="View from outside a tall chain-link wire fence looking into a sunlit driving practice yard: a clean white sedan parked on worn asphalt beside orange traffic cones, green trees along the far boundary, no readable signage or number plates",
        light="bright late-afternoon sun glaring off the asphalt and wire fence",
        audio="distant car engines revving, breeze through chain-link fence",
        ref_prompt="",
    ),
    "PHONGRIENG_NHAHANG": dict(
        flow_title="Private dining room in restaurant",
        label_vn="Bối cảnh · Phòng riêng nhà hàng",
        on_flow=True,
        desc="An upscale quiet private dining room in a Northern Vietnamese restaurant: round dining table dressed with a crisp white cloth and a modest vase of fresh flowers on the LEFT, dark-wood sliding door on the RIGHT, warm neutral panelled walls, sheer white curtains filtering clear midday light, no menus or readable signs",
        light="clean bright midday daylight through sheer curtains mixed with soft warm ceiling light",
        audio="quiet muffled restaurant ambience behind closed wood door, air conditioner hum",
        ref_prompt="",
    ),

    # ── 8 BỐI CẢNH MỚI CẦN TẠO BẰNG NANO BANANA 3 (0 TÍN DỤNG!) ──
    "QUANNUOC_DEM": dict(
        flow_title="Tea stall on pavement at night…",
        label_vn="Bối cảnh · Quán nước tối đối diện ngõ trọ",
        on_flow=True,
        desc="A modest Northern Vietnamese street-side iced-tea stall at night under an old tree: low plastic tables and tiny blue stools on the pavement in the foreground on the LEFT, looking across a quiet asphalt street lit by warm yellow streetlamps toward the mouth of a narrow rented-room alley on the RIGHT, no readable shop signs",
        light="warm yellow streetlamp glow against dark night shadows",
        audio="evening street traffic, distant motorbike passing, crickets, clinking tea glasses",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: a quiet Northern Vietnamese pavement iced-tea stall at night under a street tree on the left with low plastic stools and small table, looking across a dim street lit by warm yellow streetlamps toward the entrance of a narrow residential alley on the right, cinematic realistic lighting.",
    ),
    "PHONGNGU_DEM": dict(
        flow_title="Cozy bedroom at night",
        label_vn="Bối cảnh · Phòng ngủ nhà Ánh (đêm)",
        on_flow=True,
        desc="A cosy modest master bedroom upstairs in a Northern Vietnamese city house at night: wooden double bed with soft cream linen centred against a pale wall, warm bedside table lamp on the LEFT, sheer curtains over a dark window and wooden wardrobe on the RIGHT, no readable text",
        light="soft warm bedside lamp casting gentle shadows in a dim quiet bedroom",
        audio="soft air-conditioner hum, distant night traffic, quiet bedroom stillness",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: a cosy Northern Vietnamese married couple's bedroom at night, wooden double bed with cream cotton bedding, warm glowing bedside lamp on a wooden nightstand on the left, wooden wardrobe and sheer curtains over a dark window on the right, natural lived-in realism.",
    ),
    "NHATAM_DEM": dict(
        flow_title="Modern Vietnamese home bathroom …",
        label_vn="Bối cảnh · Nhà tắm nhà Ánh (đêm)",
        on_flow=True,
        desc="A compact tiled domestic bathroom inside a Northern city house late at night: white ceramic sink with a running chrome tap on the LEFT, plain wall mirror slightly misted above it, frosted glass shower partition on the RIGHT, cool overhead white bathroom light, no brand labels on bottles",
        light="cool pale-white overhead bathroom bulb, slight specular reflection on tiles",
        audio="steady tap water running into ceramic sink, muffled quiet house outside",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: a compact modern Northern Vietnamese home bathroom late at night, pale ceramic wall tiles, white washbasin with chrome faucet on the left under a plain mirror, frosted glass shower door on the right, cool white overhead lighting, unlabelled plain soap bottle.",
    ),
    "PHONGTRO_HAN": dict(
        flow_title="Small bedroom with desk and bed…",
        label_vn="Bối cảnh · Phòng trọ Hân (đêm)",
        on_flow=True,
        desc="A small neat rented room of a young kindergarten teacher at night: a single bed with pale floral sheets on the LEFT, a small wooden desk with a warm yellow desk lamp and a jar of handmade paper flowers on the RIGHT, pale cream painted wall, simple curtain over a barred window, no readable posters or text",
        light="single warm yellow desk lamp casting quiet lonely shadows",
        audio="late-night stillness, faint ceiling fan turning, distant cricket",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: a small tidy Vietnamese rented bedroom at night belonging to a kindergarten teacher, single bed with pale patterned sheets on the left, small wooden desk with a glowing warm desk lamp and a jar of handmade colourful paper flowers on the right, plain cream wall, quiet intimate mood.",
    ),
    "TIEM_BAC": dict(
        flow_title="Bối cảnh · Tiệm bạc nhỏ",
        label_vn="Bối cảnh · Tiệm bạc nhỏ",
        on_flow=False,
        desc="The interior of a small neighbourhood silver jewellery shop in daytime: a bright glass display counter running across the foreground lined with grey velvet trays of plain silver bangles, wooden shelves and warm recessed spotlights behind, no brand names, price tags or readable signs",
        light="bright clean glass-counter spotlights mixed with daylight from the open front",
        audio="quiet indoor hum, muffled street traffic outside",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: interior of a small traditional Northern Vietnamese silver jewellery shop in daylight, glass display counter in the foreground with grey velvet trays holding simple silver bangles, warm cabinet lights, blurred street beyond glass entrance, no price tags or text.",
    ),
    "SANH_NHAHANG": dict(
        flow_title="Bối cảnh · Sảnh nhà hàng",
        label_vn="Bối cảnh · Sảnh nhà hàng",
        on_flow=False,
        desc="The bright quiet ground-floor waiting lobby of a mid-scale Northern Vietnamese restaurant at midday: upholstered low wooden waiting bench along a cream stone wall on the LEFT, potted indoor palms and glass entrance doors letting in daylight on the RIGHT, polished tile floor, no signage or logos",
        light="clean natural midday light streaming through glass lobby doors",
        audio="soft footsteps on tile, faint distant clinking dishes, air conditioning",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: ground-floor waiting lobby of a polite Northern Vietnamese restaurant at midday, cushioned wooden waiting bench on the left, potted indoor palms and bright glass entrance doors on the right, cream tiled floor, clean natural daylight.",
    ),
    "TRONG_XE_HOI": dict(
        flow_title="Bối cảnh · Trong xe hội",
        label_vn="Bối cảnh · Trong xe hội (MPV 7 chỗ)",
        on_flow=False,
        desc="Inside the cabin of an older dark-grey seven-seater family MPV belonging to the Sisters' Club in late afternoon: worn grey cloth seats, middle row bench facing forward, steering wheel ahead, soft warm late-afternoon light slanting through the side windows, no dashboard text or logos",
        light="soft muted late-afternoon sunlight slanting across grey cloth seats",
        audio="quiet car engine idling, gentle tyres on tarmac, still interior silence",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: interior cabin of an older dark-grey seven-seater Vietnamese family MPV car seen from the front looking slightly toward the middle-row worn grey fabric seats, warm late-afternoon sunlight slanting through side windows, realistic film look.",
    ),
    "BEP_BASINH": dict(
        flow_title="Bối cảnh · Bếp nhà bà Sinh",
        label_vn="Bối cảnh · Bếp nhà bà Sinh",
        on_flow=False,
        desc="A modest older Northern Vietnamese home kitchen in bright morning light: stainless-steel sink piled with soapy ceramic bowls and plates on the LEFT beside a grilled window letting in warm sun, old pale-green wall tiles, plain wooden kitchen table on the RIGHT with a kettle, no readable labels",
        light="bright crisp morning sunlight streaming through the barred kitchen window",
        audio="running water in stainless sink, ceramic plates clinking, morning birds outside",
        ref_prompt="Photorealistic empty location reference, no people, 16:9, 8K, no readable text anywhere: a modest older Northern Vietnamese home kitchen in bright morning sunlight, stainless-steel sink stacked with soapy ceramic bowls on the left under a barred window, vintage pale-green wall tiles, small worn wooden table on the right, crisp warm daylight.",
    ),
}

# ───────────────────────── MÀU SẮC & PHONG CÁCH ĐIỆN ẢNH ─────────────────────────
GRADE = {
    1: "warm, sunny, lively comedy tones",
    2: "warm daylight shifting toward cooler muted tension",
    3: "stark bright daylight turning cool desaturated slate",
    4: "clean crisp honest daylight, warm golden dawn at the finale",
}

ACTS = {
    1: "Hồi 1 · Nhận đơn (Thứ Bảy → Ngày 2)",
    2: "Hồi 2 · Thuộc bài (Ngày 3 → Ngày 4)",
    3: "Hồi 3 · Đánh nhầm người (Ngày 5 → Ngày 6)",
    4: "Hồi 4 · Trả hàng (Ngày 7 & Một tháng sau)",
}

# ───────────────────────── TRẠNG THÁI ĐỒNG BỘ TRÊN GOOGLE FLOW (10/12/2026) ─────────────────────────
# Danh sách shot đã tạo xong trên Flow (đối chiếu từ 61 clip kiểm kê thực tế)
FLOW_DONE_SHOTS = {
    # Cảnh 01 (14/14 xong)
    "01-01": "Đã tạo trên Flow (#59 · Man feeding cake to woman · 4s)",
    "01-02": "Đã tạo trên Flow (#58 · Woman blowing red whistle · 4s)",
    "01-03": "Đã tạo trên Flow (#57 · Woman makes loudspeaker announce… · 8s)",
    "01-04": "Đã tạo trên Flow (#56 · Woman sits opposite man talking · 6s)",
    "01-05": "Đã tạo trên Flow (#55 · Man staring at whistle · 4s)",
    "01-06": "Đã tạo trên Flow (#54 · Man half rises at café · 5s)",
    "01-07": "Đã tạo trên Flow (#53 · Woman sets keys on table · 3s)",
    "01-08": "Đã tạo trên Flow (#52 · Keys landing on cafe table · 4s)",
    "01-09": "Đã tạo trên Flow (#51 · Boy blocking phone camera · 4s)",
    "01-10": "Đã tạo trên Flow (#50 · Woman speaking at cafe table · 4s)",
    "01-11": "Đã tạo trên Flow (#49 · Woman speaking at pavement café · 6s)",
    "01-12": "Đã tạo trên Flow (#48 · Two people celebrating high-five · 4s)",
    "01-13": "Đã tạo trên Flow (#47 · Woman answering phone at café · 4s)",
    "01-14": "Đã tạo trên Flow (#46 · Woman making phone call · 5s)",
    # Cảnh 02 (13/13 xong; #32/#34 là clip bếp dự phòng)
    "02-01": "Đã tạo trên Flow (#45 · Man steps out of sedan · 4s)",
    "02-02": "Đã tạo trên Flow (#44 · Man opening car door for woman… · 6s)",
    "02-03": "Đã tạo trên Flow (#43 · Woman and man talking outside · 5s)",
    "02-04": "Đã tạo trên Flow (#42 · Man hangs keys and stirs soup… · 4s)",
    "02-05": "Đã tạo trên Flow (#41 · Woman on phone fanning herself · 6s)",
    "02-06": "Đã tạo trên Flow (#40 · Woman holding phone in kitchen · 4s)",
    "02-07": "Đã tạo trên Flow (#39 · Vinh takes phone from Ánh · 4s)",
    "02-08": "Đã tạo trên Flow (#38 · Woman talking on phone · 4s)",
    "02-09": "Đã tạo trên Flow (#37 · Vinh raises glass to Ánh · 6s)",
    "02-10": "Đã tạo trên Flow (#36 · Man opening velvet box · 4s)",
    "02-11": "Đã tạo trên Flow (#35 · Man sliding bangle onto wrist · 5s)",
    "02-12": "Đã tạo trên Flow (#33 · Woman turns bangle in kitchen · 4s)",
    "02-13": "Đã tạo trên Flow (#31 · Man and woman in kitchen · 6s)",
    # Cảnh 03 (14/14 xong; 03-14 có 2 bản test #60/#61)
    "03-01": "Đã tạo trên Flow (#30 · Rooftop terrace in morning sun · 4s)",
    "03-02": "Đã tạo trên Flow (#29 · Woman climbs rooftop stairs · 4s)",
    "03-03": "Đã tạo trên Flow (#28 · Hân talking to Ánh · 8s)",
    "03-04": "Đã tạo trên Flow (#27 · Woman speaking on rooftop terrace · 5s)",
    "03-05": "Đã tạo trên Flow (#26 · Woman speaking with loudspeaker · 5s)",
    "03-06": "Đã tạo trên Flow (#25 · Two women talking on rooftop · 7s)",
    "03-07": "Đã tạo trên Flow (#24 · Woman looking at phone screen · 4s)",
    "03-08": "Đã tạo trên Flow (#23 · Woman places scrunchie on table · 6s)",
    "03-09": "Đã tạo trên Flow (#22 · Boy reacting to phone screen · 4s)",
    "03-10": "Đã tạo trên Flow (#21 · Two women talking on rooftop · 5s)",
    "03-11": "Đã tạo trên Flow (#20 · Woman showing silver bangle · 6s)",
    "03-12": "⚠️ Lỗi QC mặt lạ/tóc buộc (cần tạo lại bằng 03-12.txt · 5s)",
    "03-13": "Đã tạo trên Flow (#17 · Woman descending rooftop stairs · 4s)",
    "03-14": "Đã có bản test (#60/#61 · Young man whispers to woman · 8s — rà soát màu hoặc tạo lại)",
    # Cảnh 04 (10/10 xong)
    "04-01": "Đã tạo trên Flow (#16 · Woman holding loudspeaker on roo… · 5s)",
    "04-02": "Đã tạo trên Flow (#15 · Woman lowers loudspeaker on rooftop · 5s)",
    "04-03": "Đã tạo trên Flow (#14 · Bơ speaks in disbelief · 4s)",
    "04-04": "Đã tạo trên Flow (#13 · Woman speaking on rooftop terrace · 5s)",
    "04-05": "Đã tạo trên Flow (#12 · Woman placing whistle on table · 4s)",
    "04-06": "Đã tạo trên Flow (#11 · Woman explains rules on rooftop · 8s)",
    "04-07": "Đã tạo trên Flow (#10 · Two women talking on rooftop · 6s)",
    "04-08": "Đã tạo trên Flow (#9 · Two women looking at each other… · 4s)",
    "04-09": "Đã tạo trên Flow (#8 · Woman touching bangle and whistle · 4s)",
    "04-10": "Đã tạo trên Flow (#5 · Boy holding pink scrunchie · 5s)",
    # Cảnh 05 (11/11 đã tạo; 05-10 & 05-11 cần tạo lại vì QC phát hiện vô lăng ghế lái!)
    "05-01": "Đã tạo trên Flow (#7 · Vinh serves fish to Ánh · 4s)",
    "05-02": "Đã tạo trên Flow (#6 · Vinh speaking in kitchen · 6s)",
    "05-03": "Đã tạo trên Flow (#4 · Woman speaking over dinner table · 7s)",
    "05-04": "Đã tạo trên Flow (#3 · Man spins keys on table · 5s)",
    "05-05": "Đã tạo trên Flow (#2 · Man spinning keys on finger · 4s)",
    "05-06": "Đã tạo trên Flow (#1 · Man talking with chopsticks · 7s)",
    "05-07": "⚠️ Lỗi QC mất tiếng -47.1dB (cần tạo lại bằng 05-07.txt · 5s)",
    "05-08": "Đã tạo trên Flow (Man eating rice and laughing · 5s · id 9bfdee8a)",
    "05-09": "Đã tạo trên Flow (Woman opening car door garage · 5s · id d243798a)",
    "05-10": "⚠️ Đã tạo nhưng lỗi QC ghế lái (Woman sitting in car cabin · 5s · id 4c5890dd — cần tạo lại bằng ảnh Bối cảnh · Ghế phụ xe trắng gara)",
    "05-11": "⚠️ Đã tạo nhưng lỗi QC ghế lái (Woman sitting in parked car · 7s · id a9e5fafc — cần tạo lại bằng ảnh Bối cảnh · Ghế phụ xe trắng gara)",
    # Cảnh 06 (8/8 xong — đã duyệt hình ảnh khớp bối cảnh & nhân vật!)
    "06-01": "Đã tạo trên Flow (Two women sitting at table · 4s · id 9b0e76b2)",
    "06-02": "Đã tạo trên Flow (Woman speaking about her fiancé · 7s · id 5301dddb)",
    "06-03": "Đã tạo trên Flow (Woman freezing in recognition · 5s · id 899c932f)",
    "06-04": "Đã tạo trên Flow (Woman holding envelope in garden · 8s · id f6179468)",
    "06-05": "Đã tạo trên Flow (Two women talking in garden · 7s · id 1c57070a)",
    "06-06": "Đã tạo trên Flow (Woman stirs iced glass speaking · 7s · id d3ed6ce9)",
    "06-07": "⚠️ Lỗi QC cụt chữ cuối trong clip 4s (cần tạo lại bằng 06-07.txt · 5s)",
    "06-08": "Đã tạo trên Flow (Two women talking in garden · 8s · id ab4b117d)",
    # Cảnh 07 (8/8 xong — hoàn tất 100% Hồi 1!)
    "07-01": "Đã tạo trên Flow (Women walking in urban garden · 5s · id 4be0e565)",
    "07-02": "Đã tạo trên Flow (Woman gesturing at vegetable garden · 7s · id cd57279a)",
    "07-03": "Đã tạo trên Flow (Woman pacing and speaking in lot… · 7s · id 99f1e509)",
    "07-04": "Đã tạo trên Flow (Two women talking in field · 6s · id dd5e4617)",
    "07-05": "Đã tạo trên Flow (Farmer speaking in vegetable garden · 7s · id e5ef8999)",
    "07-06": "Đã tạo trên Flow (Woman speaking in urban lot · 5s · id ffc1f184)",
    "07-07": "Đã tạo trên Flow (Woman speaking in dirt lot · 5s · id f6ec82d7)",
    "07-08": "Đã tạo trên Flow (Woman walking and speaking outdoors · 6s · id f4592cc2)",
    # Cảnh 08 (7/7 xong!)
    "08-01": "Đã tạo trên Flow (Two people talking on rooftop · 6s · id 84f04cba)",
    "08-02": "Đã tạo trên Flow (Bơ and Ánh talking rooftop · 6s · id 619ec3ae)",
    "08-03": "Đã tạo trên Flow (Two people talking on rooftop · 6s · id 72449aea)",
    "08-04": "Đã tạo trên Flow (Man drops head on table · 5s · id 4d3e82a6)",
    "08-05": "Đã tạo trên Flow (Two people talking on rooftop · 7s · id 0624502a)",
    "08-06": "Đã tạo trên Flow (Woman lifting binoculars on rooftop · 6s · id 43e9192a)",
    "08-07": "Đã tạo trên Flow (Woman looking through binoculars · 6s · id ccfc7ff2)",
    # Cảnh 09 (7/7 xong!)
    "09-01": "Đã tạo trên Flow (Three people sitting at tea stal… · 5s · id 8bc42ab2)",
    "09-02": "Đã tạo trên Flow (Woman raising binoculars on street · 4s · id 24b33564)",
    "09-03": "Đã tạo trên Flow (Man opening car door for woman… · 6s · id d50b3bb6)",
    "09-04": "Đã tạo trên Flow (Two women conversing at street s… · 6s · id bc1e3b96)",
    "09-05": "⚠️ Đang trong Thùng rác Flow (khôi phục hoặc tạo lại 09-05.txt)",
    "09-06": "⚠️ Đang trong Thùng rác Flow (khôi phục hoặc tạo lại 09-06.txt)",
    "09-07": "⚠️ Đang trong Thùng rác Flow (khôi phục hoặc tạo lại 09-07.txt)",
}
