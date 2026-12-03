# -*- coding: utf-8 -*-
"""Sinh spec tạo nhân vật trên Flow (Chân dung + Cơ thể) từ data.py -> film/char_spec.json (thứ tự: bộ gốc trước bộ dẫn xuất)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import PEOPLE, OUTFITS, AGE_EDIT
TAIL = ("facing the camera with a calm natural expression, the face filling most of the frame, eyes sharp and in focus; plain light-grey studio background, "
        "soft even daylight, natural skin texture with pores and fine wrinkles, photorealistic. Fictional adult, not resembling any real person. No text, no logo.")
spec = []
for c, (person, flow, outfit, _, _, base) in OUTFITS.items():
    P = PEOPLE[person]
    if base is True:
        p1, att = f"Head-and-shoulders close-up portrait photo of {P['face']}, wearing {outfit}; {TAIL}", None
    elif c in AGE_EDIT:
        p1, att = f"{AGE_EDIT[c]} Head-and-shoulders close-up portrait photo, wearing {outfit}; {TAIL}", OUTFITS[base][1]
    else:
        p1, att = (f"Same person as the attached character: exactly the same face, hair and age. Head-and-shoulders close-up portrait photo, now wearing {outfit}; {TAIL}",
                   OUTFITS[base][1])
    p2 = (f"Full-body photo of exactly the same person as the attached portrait (same face, same hair), standing straight and facing the camera, arms relaxed at the sides, "
          f"head to feet fully in frame, wearing {outfit}. Plain light-grey studio background, soft even daylight, natural skin texture, realistic proportions. No text, no logo.")
    spec.append(dict(code=c, flow=flow, attach=att, p1=p1, p2=p2))
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(root, "film"), exist_ok=True)
json.dump(spec, open(os.path.join(root, "film", "char_spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(spec, ensure_ascii=False, separators=(',', ':')))
