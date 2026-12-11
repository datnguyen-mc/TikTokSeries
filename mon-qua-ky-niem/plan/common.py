# Món Quà Kỷ Niệm — khoá dùng chung cho mọi prompt (nguồn duy nhất, không sửa tay trong prompt)
GLOBAL = ("Realistic premium-cinema family drama. One continuous shot, full-frame 16:9, no cuts. "
          "No on-screen text, subtitles, logos or name labels. No music. Vietnamese dialogue with a Southern accent, "
          "only the written lines, each spoken once. Nobody looks at the camera.")

CHAR = {
 "Daniel": "American man, 38, tall, lean athletic build, short neat dark-brown hair with a side parting, clean-shaven, warm brown eyes. VOICE: deep, warm, slow.",
 "Vanessa": "American woman, 35, tall, slim, long honey-blonde hair in soft waves to mid-back, green eyes, red lipstick. VOICE: higher, sharp, quick, cool.",
 "Ryan": "American man, 36, medium height, wavy black hair to the ears, short trimmed beard, tanned skin, easy smile. VOICE: light, smooth, quick.",
 "Lily": "American girl, 8, light-brown hair in one long braid. VOICE: soft, clear child's voice.",
 "Margaret": "American woman, 62, upright posture, silver-grey chin-length bob, single-strand pearl necklace. VOICE: older woman, slightly husky, slow and clear.",
 "Marcus": "African American man, 40, shaved head, short neat beard, thin metal-frame glasses. VOICE: low, calm, measured.",
}

WARD = {
 "DA1": "navy fine-knit crew-neck sweater, beige chinos",
 "DA2": "white shirt with rolled sleeves, grey trousers",
 "DA3": "charcoal suit, white shirt with open collar, no tie",
 "DA4": "black tuxedo, black bow tie",
 "VA1": "ivory silk shirt and matching wide-leg trousers, hair loose",
 "VA2": "white square-neck midi dress, hair loose",
 "VA3": "blush-pink blazer, white trousers, hair loose",
 "VA4": "emerald-green floor-length evening gown, hair in a high bun",
 "VA5": "long beige coat over a plain grey dress, hair loose, no lipstick",
 "R1": "beige blazer over a black T-shirt, dark trousers",
 "R2": "black shirt with open collar, black trousers",
 "R3": "navy tuxedo, black bow tie",
 "L1": "white shirt, navy cardigan, grey pleated skirt",
 "L2": "white dress with a bow at the waist",
 "L3": "pale-blue pyjamas",
 "M1": "navy long-sleeve silk dress",
 "M2": "cream cardigan, ivory blouse, grey trousers",
 "M3": "silver-grey long velvet dress",
 "MR1": "light-grey suit, white shirt, no tie",
}
WARD_OWNER = {"DA": "Daniel", "VA": "Vanessa", "R": "Ryan", "L": "Lily", "M": "Margaret", "MR": "Marcus"}

LOC = {
 "LOC-1A": "open living room and kitchen of a modern glass house on a hill. Floor-to-ceiling glass wall with a soft-focus view of a coastal city. Cream L-shaped sofa, white stone kitchen island with exactly 3 high stools, copper pendant lamps, light oak floor, one glass door to a terrace.",
 "LOC-1B": "a child's bedroom. Single bed with white bedding, moon-shaped night lamp, sheer curtains, low bookshelf.",
 "LOC-2A": "dining room of a classic mansion. Long wooden table with 8 chairs, crystal chandelier, stone fireplace, moss-green velvet curtains.",
 "LOC-2B": "rose garden of the mansion. Gravel path, white rose bushes, white iron tea table with exactly 2 chairs.",
 "LOC-3": "art gallery after closing. White walls, exactly 4 large abstract paintings, polished concrete floor, one black leather bench, spotlights on the paintings.",
 "LOC-4A": "hotel ballroom. High ceiling, 3 crystal chandeliers, round tables with white cloths, white flowers, a low stage with one lectern, plain navy velvet backdrop with no text.",
 "LOC-4B": "empty hotel corridor behind the ballroom. Wood-panelled walls, navy carpet, warm wall lamps.",
 "LOC-5": "open-plan architecture studio. One large drafting table, white wooden house models, shelves of rolled drawings, steel-framed windows.",
 "LOC-6": "rooftop cafe. Rattan chairs, round stone table, large potted plants, white fabric parasol, soft-focus city behind.",
}

# Ảnh tham chiếu bối cảnh: mã ảnh -> (mã LOC, giờ và ánh sáng)
LOCREF = {
 "LOC-1A-day": ("LOC-1A", "Morning, soft early sunlight through the glass wall"),
 "LOC-1A-night": ("LOC-1A", "Night, warm lamp light inside, city lights sparkling outside"),
 "LOC-1B": ("LOC-1B", "Night, only the moon-shaped lamp is on"),
 "LOC-2A": ("LOC-2A", "Night, warm chandelier and candle light"),
 "LOC-2B": ("LOC-2B", "Afternoon, low golden sunlight"),
 "LOC-3": ("LOC-3", "Evening, only the spotlights on the paintings are on"),
 "LOC-4A": ("LOC-4A", "Night, warm chandelier light"),
 "LOC-4B": ("LOC-4B", "Night, warm wall lamps"),
 "LOC-5-day": ("LOC-5", "Morning, slanting sunlight with soft dust in the air"),
 "LOC-5-night": ("LOC-5", "Night, a single warm desk lamp, the rest of the room dark"),
 "LOC-6": ("LOC-6", "Midday, bright soft daylight under the parasol"),
}

WATCH = "men's dress watch, steel case, plain navy-blue dial with no text, brown leather strap"

SCENES = []

def scene(n, title, locref, order, wardrobe, clips, time=None, caption=None, note=None):
    loc, t = LOCREF[locref]
    SCENES.append(dict(n=n, title=title, loc=loc, locref=locref, time=time or t, order=order,
                       wardrobe=wardrobe, clips=clips, caption=caption, note=note))

def C(dur, who, shot, action, dlg=None, props="none", emo="", end="", guests=False, back=None):
    # who = người rõ mặt trong khung (tối đa 3); back = người chỉ thấy từ phía sau hoặc mờ
    return dict(dur=dur, who=who, shot=shot, action=action, dlg=dlg or [], props=props, emo=emo, end=end,
                guests=guests, back=back or [])
