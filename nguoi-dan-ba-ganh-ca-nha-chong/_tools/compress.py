import json,sys,os,re,glob
sys.path.insert(0,'_tools'); from core import *
man=json.load(open('flow/manifest.json'))
P={m['id']:open(f"flow/p{m['id'][:2]}/{m['id']}.txt").read() for m in man}
lib=[LOOK]+list(dict.fromkeys(GRADE.values()))+[AVOID]
for k,(short,desc,setname,sfx) in PLACE.items():
    base=desc.rsplit(';',1)[0]; lib+= [base[0].upper()+base[1:], '; '+desc.rsplit(';',1)[1].strip()+'. ', sfx+'. No music.',
      f'. The attached image "{setname}" shows this exact set: match its architecture, furniture and props, seen from this shot\'s camera angle, with the light described here; never show the reference image itself.']
for n in NAME:
    lib.append(f"{TAG[n]} = {NAME[n]}, {ROLE[n]}: {FACE[n]}; wears ")
    lib.append(f"{TAG[n]} ({ROLE[n]})"); lib.append(f"{TAG[n]} ({VOICE[n]}; ")
for c,(n,nm,out) in LOOKS.items(): lib.append(f"{out}. Attached image: \"{nm}\".")
for n,o in TEXT_ONLY.items(): lib.append(f"{o}. No attached image.")
for v in PACE.values(): lib.append(v[1]+'; ')
lib+=["[CHARACTERS] Use the attached character image for each person: same face, same hair, same outfit, exactly; only face and clothes come from it, never its background.",
 "Each named person appears exactly once. Nobody else is in focus.","[CHARACTERS] No named characters on screen; any people in frame are distant, blurred and unidentifiable.",
 "[DIALOGUE] In Vietnamese with exact lip-sync, standard Hà Nội Northern Vietnamese accent; spoken exactly once, on camera:",
 "[DIALOGUE] In Vietnamese, standard Hà Nội Northern Vietnamese accent; one line heard once from off-screen; the speaker is never seen:",
 "A real actor recorded close on set with natural breaths, never a voice-over; never read these directions aloud.","[DIALOGUE] None. Every mouth stays closed; no voices.",
 "-second shot, 16:9, one camera angle, no cuts.","A single continuous ","listens with the mouth closed","Every mouth on screen stays closed. ","After the last word nobody speaks until "]
for v in MOVE.values(): lib.append(v)
lib=[x for x in dict.fromkeys(lib) if len(x)>12]
order=sorted(range(len(lib)),key=lambda i:-len(lib[i]))
assert not any('§' in p for p in P.values())
C={}
for k,p in P.items():
    t=p
    for i in order:
        if lib[i] in t: t=t.replace(lib[i],f'§{i}§')
    e=re.sub(r'§(\d+)§',lambda m:lib[int(m.group(1))],t)
    assert e==p,k
    C[k]=t
json.dump(lib,open('film/_run/lib.json','w'),ensure_ascii=False)
json.dump(C,open('film/_run/comp.json','w'),ensure_ascii=False)
tot=sum(len(v) for v in P.values()); ct=sum(len(v) for v in C.values())
print(len(lib),sum(len(x) for x in lib),tot,ct)
print(C['01-03'])
