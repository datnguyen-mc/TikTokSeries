#!/usr/bin/env python3
"""Nén prompt flow_15s (bản 2): mã ASCII {k}, thêm từ điển cỡ cảnh/chuyển động/bối cảnh/SFX/câu lặp."""
import json, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_15s as B
from build_v2 import SIZE, MOVE, SFX, PACE
from looks import LOOKS, PLACE, ROLE, VOICE
import pack_15s as P1
D = dict(P1.D)
for l,(short,desc) in PLACE.items():
    D["P"+l] = desc[0].upper()+desc[1:]+"."
    D["w"+l] = SFX[l]+". No music."
for k,v in SIZE.items():
    for w,r in ROLE.items():
        if "{a}" in v and "{b}" not in v:
            D[f"z{k}{w}"] = v.format(a=r, b="", place="")
for k,v in MOVE.items():
    D["m"+k] = ", "+v+"."
D.update({
 "n1": " No one speaks.", "n2": " speaks, face clearly on screen.", "n3": " The sequence settles on this as its final frame.",
 "n4": "- Dialogue in Vietnamese with exact lip-sync, ", "n5": " in this order, each said exactly once (no subtitles):",
 "n6": "- All speech is over by ", "n7": "; outside the turns above nobody says a word, and no line is ever repeated to fill the time.",
 "n8": "A 15-second live-action film sequence of ", "n9": "; one place and one moment, sound and action continuous across the cuts.",
 "nA": "\n\n[STYLE]\n", "nB": "\n\n[LOCATION]\n", "nC": "\n\n[CHARACTERS]\n", "nD": "\nNobody else appears in focus.\n\n[SHOT LIST — hard cuts only at the marked seconds]\n",
 "nE": "\n\n[TIMELINE — second by second]\n", "nF": "\n\n[AUDIO]\n", "nG": "\n\n[AVOID]\n", "nH": ", spoken on camera by @", "nI": "(CUT to Shot ",
})
order = sorted(D, key=lambda k: -len(D[k]))
def pack(t):
    for k in order:
        t = t.replace(D[k], "{"+k+"}")
    return t
def unpack(p):
    import re
    return re.sub(r"\{([A-Za-z0-9]+)\}", lambda m: D[m.group(1)], p)
if __name__ == "__main__":
    if sys.argv[1:2] == ["dict"]:
        print(json.dumps(D, ensure_ascii=False, separators=(',',':')))
    else:
        for f in sys.argv[1:]:
            t = open(f, encoding="utf-8").read()
            p = pack(t); assert unpack(p) == t, f
            assert "{" not in t
            print(json.dumps({"id": os.path.basename(f)[:-4], "n": len(t), "h": P1.h(t), "p": p}, ensure_ascii=False))
