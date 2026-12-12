#!/usr/bin/env python3
"""Sinh prompt clip 15s theo skill flow-lam-phim cho phần còn lại (26-07 -> 30)."""
import json, os, re, math
OUT = os.path.join(os.path.dirname(__file__), '..', 'film', 'v2')
ACC = "standard Hà Nội Northern Vietnamese"
CH = {
 'Anh':  dict(name='Ánh', age=36, look='petite 36-year-old Vietnamese woman, about 1.52 m, round face with a determined jaw, sharp observant dark eyes, straight black chin-length bob',
             voice='Vietnamese woman of 36, firm clear alto, quick dry composed delivery with a little humour underneath, Hà Nội Northern accent', rate=3.6),
 'Vinh': dict(name='Vinh', age=40, look='tall handsome 40-year-old Vietnamese man, short neat black hair with a side part, gentle crinkled eyes, clean-shaven, light tan',
             voice='Vietnamese man of 40, soft smooth unhurried baritone, gentle patient teacher-like tone that never rises, Hà Nội Northern accent', rate=3.4),
 'Han':  dict(name='Hân', age=27, look='tall slender 27-year-old Vietnamese woman, about 1.68 m, soft oval face, big gentle eyes, long straight black hair',
             voice='Young Vietnamese woman of 27, soft clear warm mezzo voice, gentle steady heartfelt tone, never sharp, Hà Nội Northern accent', rate=3.6),
 'Tram': dict(name='Trâm', age=25, look='glamorous 25-year-old Vietnamese woman, heart-shaped face, sharp cat-eye eyeliner, bold red lipstick, long wavy chestnut-brown hair, large round gold hoop earrings',
             voice='Young Vietnamese woman of 25, bright high-mid voice with a sharp coy edge, clipped confident cadence, Hà Nội Northern accent', rate=3.8),
 'BaSinh': dict(name='Bà Sinh', age=64, look='sturdy 64-year-old Vietnamese woman, broad proud face, sharp eyes behind thin wire glasses, silver-grey hair in a tight low bun',
             voice='Older Vietnamese woman of 64, strong slightly nasal mature voice, blunt measured commanding tone, Hà Nội Northern accent', rate=3.4),
 'CoLoan': dict(name='Cô Loan', age=58, look='plump cheerful 58-year-old Vietnamese woman, round face, bright lively eyes, short tightly curled permed black hair',
             voice='Vietnamese woman of 58, big resonant warm announcer voice, crisp lively diction, Hà Nội Northern accent', rate=3.6),
 'Bo':   dict(name='Bơ', age=21, look='lanky 21-year-old Vietnamese young man, thin face, big expressive eyes, messy black hair',
             voice='Vietnamese young man of 21, light quick bright tenor, eager playful tone, Hà Nội Northern accent', rate=4.0),
 'BaThom': dict(name='Bà Thơm', age=60, look='small weathered 60-year-old Vietnamese countryside woman, sun-browned skin, kind tired eyes, greying hair',
             voice='Older Vietnamese countryside woman of 60, soft slow plain warm voice with dry gentle wit, rural Hà Nội Northern accent', rate=3.0),
}
WARD = {
 'Anh_trang':'crisp white long-sleeved button-down shirt tucked into black trousers, small red plastic whistle on a red cord around her neck, no bangle',
 'Anh_101':'faded blue denim jacket over a pale-blue T-shirt, black trousers, red whistle on a red cord, completely bare hands and wrists (NO ring, NO bangle)',
 'Vinh_trang':'freshly pressed white long-sleeved dress shirt, dark charcoal trousers, polished black shoes',
 'Vinh_bat':'old faded light-grey T-shirt under a dark-brown dishwashing apron, rumpled dark trousers, slightly messy hair',
 'Han_xanh':'crisp pale-blue cotton shirt, beige trousers, hair tied up in a neat high ponytail without headband, bare wrists (no bangle)',
 'Tram_vay':'sleek deep-crimson fitted midi dress, loose wavy hair, red lipstick, gold hoop earrings, a small black handbag',
 'BaThom':'crisp new pale-blue floral blouse still showing faint fold creases, loose black trousers, a thin dark headscarf',
 'CoLoan_nhung':'deep-plum velvet áo dài over silk trousers',
 'CoLoan_bo':'floral house set under a lilac zip sun-jacket',
 'BaSinh_lua':'dignified dark-burgundy silk traditional buttoned blouse, black trousers',
 'BaSinh_len':'buttoned brown knit cardigan over a cream blouse, dark trousers',
 'Bo_quan':'neat pale-olive short-sleeved button-down shirt over a white tee, olive bucket hat, black headphones around his neck',
 'Bo_mu':'olive bucket hat, black headphones around his neck, casual peach T-shirt, loose cargo pants',
}
LOC = {
 'dining': dict(ref='Private dining room in restaurant', light='Clean bright midday daylight through sheer white curtains mixed with soft warm ceiling light; real window source on the LEFT.',
   desc='An upscale quiet private dining room in a Northern Vietnamese restaurant: round table with a crisp white cloth and a modest vase of fresh flowers on the LEFT, dark-wood sliding door to the corridor on the RIGHT, warm neutral panelled walls, sheer white curtains on the back wall; no menus, no readable signs.'),
 'lobby': dict(ref='Bối cảnh · Sảnh nhà hàng', light='Clean natural midday light streaming through the glass entrance doors on the RIGHT, soft fill from the cream walls.',
   desc='The bright quiet ground-floor waiting lobby of a mid-scale Northern Vietnamese restaurant: upholstered low wooden waiting bench along a cream wall on the LEFT, potted indoor palms and glass entrance doors on the RIGHT, polished tile floor; no signage or logos.'),
 'court': dict(ref='Front courtyard of house', light='Natural mid-afternoon daylight filtering through pink bougainvillea, soft real shadows on the tiles.',
   desc='The tiled front courtyard of a traditional Northern Vietnamese house draped with pink bougainvillea: wooden veranda and the house front door on the LEFT, open iron gate to a quiet neighbourhood lane on the RIGHT, potted kumquat and bonsai along the wall; no house numbers or readable text.'),
 'mpv': dict(ref='Bối cảnh · Trong xe hội', light='Soft muted late-afternoon sunlight slanting through the side windows across grey cloth seats.',
   desc='Inside the cabin of an older dark-grey seven-seater family MPV in late afternoon: worn grey cloth seats, middle-row bench facing forward, driver seat ahead on the left, side windows showing a softly blurred passing street; no dashboard text or logos.'),
 'roof': dict(ref='Rooftop terrace with plants and', light='Warm golden early-morning sunlight from the RIGHT low over the city roofs, long soft shadows.',
   desc="The rooftop terrace headquarters of the Sisters' Club atop a narrow Northern city house at dawn: iron staircase landing on the LEFT, corrugated tin awning over a round metal table and plastic stools on the RIGHT, potted bougainvillea along the parapet, neighbouring roofs blurred beyond; no readable signs."),
 'kitchen': dict(ref='Bối cảnh · Bếp nhà bà Sinh', light='Bright crisp morning sunlight streaming through the barred kitchen window on the LEFT.',
   desc="A modest older Northern Vietnamese home kitchen in bright morning light: stainless-steel sink piled with soapy ceramic bowls on the LEFT under a barred window, old pale-green wall tiles, plain wooden kitchen table on the RIGHT; no readable labels."),
 'cafe': dict(ref='Vietnamese garden cafe with tables', light='Soft dappled daylight through green vine leaves.',
   desc='A quiet Northern Vietnamese garden café with dappled sunlight through green vine trellises, wooden tables between potted ferns; no readable signs.'),
}
PROPS = {
 'bangle':('Silver bangle with blue-green stone','sleek silver cuff bangle(s) each set with a single oval blue-green stone'),
 'tray':('Small wooden serving tray','a small rectangular smooth natural-wood serving tray with low raised edges'),
 'clip':('Closed black clipboard folder','a plain matte-black clipboard folder always held with its blank back facing the camera so no writing is visible'),
 'loa':('White loudspeaker with pistol grip','a small white hand-held loudspeaker with a pistol grip and a grey shoulder strap'),
 'loakeo':('Black portable trolley loudspeaker','a compact black portable trolley speaker on two wheels with no brand logo'),
 'fan':('Palm leaf hand fan with bamboo h','a round traditional woven palm-leaf hand fan with a bamboo handle'),
 'ring':('Plain gold wedding band','a simple smooth plain yellow-gold wedding band'),
 'env':('White envelope with crayon drawings','a plain white paper envelope decorated with childish crayon flowers, no text'),
}
CHREF = {'Anh_trang':'Ánh · Sơ mi trắng','Anh_101':'Ánh · Đơn 101','Vinh_trang':'Vinh · Sơ mi trắng','Vinh_bat':'Vinh · Tạp dề rửa bát',
 'Han_xanh':'Hân · Sơ mi xanh buộc tóc','Tram_vay':'Trâm · Váy đỏ sẫm','BaThom':'Bà Thơm · Áo mới đi phố','CoLoan_nhung':'Cô Loan · Áo dài nhung',
 'CoLoan_bo':'Cô Loan · Đồ bộ hoa','BaSinh_lua':'Bà Sinh · Áo lụa sẫm','BaSinh_len':'Bà Sinh · Áo len nâu','Bo_quan':'Bơ · Sơ mi ra quân','Bo_mu':'Bơ · Mũ tai bèo'}

def syl(t): return len([w for w in re.sub(r"[^\w\sÀ-ỹ]"," ",t).split() if w])

def build(c):
    cast = c['cast']  # list of wardrobe keys
    tags = {w: '@'+w.split('_')[0] for w in cast}
    loc = LOC[c['loc']]
    shots = c['shots']  # list of dict(t0,t1,cam,frame,turns=[(who,text,pace)],beats=[...])
    cuts = [s['t1'] for s in shots[:-1]]
    L = []
    L.append(f"A 15-second live-action film sequence of {len(shots)} shots, 16:9 widescreen, 24 fps, with hard cuts only at {', '.join(str(x)+'s' for x in cuts)}; {c['moment']}, sound and action continuous across the cuts.")
    L.append('\n[STYLE]\nPhotorealistic documentary-grounded Vietnamese live-action family drama in a Northern city today; ARRI Alexa 35 look, unpolished lived-in realism, natural skin texture with pores and fine wrinkles, subtle 35mm film grain, shallow depth of field, restrained truthful acting.')
    L.append('\n[LIGHTING]\n'+loc['light'])
    L.append('\n[LOCATION]\n'+loc['desc']+(' '+c.get('locx','') if c.get('locx') else '')+' Match the attached location image.')
    L.append('\n[CHARACTERS]\nKeep every face, hairstyle and outfit exactly consistent. Attached reference images show faces and clothes only — never copy their grey studio backgrounds and never flash a reference card; all characters are already in place in the very first frame.')
    for w in cast:
        k=w.split('_')[0]; d=CH[k]
        L.append(f"- {tags[w]} = {d['name']}, {d['age']}, {d['look']}; wearing {WARD[w]}.")
    if c.get('extra'): L.append('- Extra: '+c['extra'])
    pr = c.get('props',[])
    if pr: L.append('Props as attached: '+'; '.join(PROPS[p][1] for p in pr)+'.')
    L.append('No other people appear in focus.')
    # shot list
    L.append(f"\n[SHOT LIST — {len(shots)} shots, hard cuts only at the marked seconds]")
    for i,s in enumerate(shots,1):
        L.append(f"- Shot {i}, {s['t0']}–{s['t1']}s: {s['cam']} — {s['frame']}")
    L.append(f"- Incoming handoff: {c['inh']}")
    L.append(f"- Outgoing handoff: {c['outh']}")
    L.append("- Every cut keeps exact lighting, set layout, costumes and screen direction (180-degree rule: "+c['axis']+"); every spoken line finishes at least 0.5s BEFORE each cut so ZERO speech bleeds into the next shot.")
    # turns timing
    turns=[]
    for i,s in enumerate(shots,1):
        t=s['t0']+0.4
        for (who,text,pace) in s.get('turns',[]):
            k=who; rate={'slow':3.0,'fast':4.2}.get(pace,3.6)
            dur=syl(text)/rate+0.2
            st=round(t,1); en=round(st+dur,1)
            assert en <= s['t1']-0.5+1e-6, (c['id'],i,text,en,s['t1'])
            turns.append(dict(shot=i,who=who,text=text,pace=pace,st=st,en=en)); t=en+0.5
    # timeline
    L.append('\n[TIMELINE — second by second]\nRestrained everyday Vietnamese realism, subtle truthful micro-expressions; one clear physical action per second; clothing stays fully worn.')
    for sec in range(15):
        s_i=[i for i,s in enumerate(shots) if s['t0']<=sec<s['t1']][0]; s=shots[s_i]
        tag=f"(Shot {s_i+1})" if sec!=s['t0'] or s_i==0 else f"(CUT to Shot {s_i+1})"
        bi=sec-s['t0']; beats=s['beats']; b=beats[min(bi,len(beats)-1)]
        spk=[t for t in turns if t['st']<sec+1 and t['en']>sec]
        if spk:
            t=spk[0]; nm=tags.get(next(w for w in cast if w.startswith(t['who'])), t['who'])
            if t['st']>=sec: sp=f" {nm} starts speaking at {t['st']}s."
            elif t['en']<=sec+1: sp=f" {nm} finishes the line cleanly by {t['en']}s and closes the mouth completely."
            else: sp=f" {nm} keeps speaking; only {nm}'s lips move, everyone else keeps mouths closed."
        else: sp=" Silence, mouths closed."
        if sec==14: b=b.rstrip('.')+'. The sequence settles on this as its final frame.'
        L.append(f"- {sec}–{sec+1}s {tag}: {b}{sp}")
    # audio
    L.append('\n[AUDIO]')
    if turns:
        L.append(f"- Dialogue in Vietnamese with exact lip-sync, {len(turns)} spoken turn(s) in this order, each said exactly once (no subtitles):")
        for n,t in enumerate(turns,1):
            w=next(w for w in cast if w.startswith(t['who'])); d=CH[t['who']]
            pc={'slow':'speaking slowly, unhurried','fast':'speaking quickly'}.get(t['pace'],'speaking at a natural, even conversational pace')
            L.append(f"- Turn {n}, {t['st']}–{t['en']}s, spoken on camera by {tags[w]} ({d['voice']}, {pc}): \"{t['text']}\"")
        L.append(f"- Every turn ends at least 0.5s before the next cut; only the active speaker moves the lips. All speech is over by {max(t['en'] for t in turns)}s.")
    else:
        L.append('- No dialogue at all: a completely silent scene, every mouth stays closed.')
    L.append(f"- Voices: every speaker uses {ACC} (never Southern or Central accents), age and gender clearly distinct; speak only the Vietnamese words inside the double quotes, never read directions, names or tags aloud.")
    L.append(f"- SFX: {c['sfx']} Ambience continues to 15.0s. No music.")
    L.append('\n[AVOID]\nOn-screen text of any kind (subtitles, captions, character tag overlays, @-mentions, age labels, titles, watermarks, logos), readable writing anywhere, voice bleeding across a shot cut, theatrical grimacing, exaggerated expressions, melodramatic hand waving, physical contact or violence, characters walking toward walls or windows instead of the real doorway, people vanishing between shots, props teleporting, background music, letterbox bars, rounded corners, cuts at any moment other than '+', '.join(str(x)+'s' for x in cuts)+', extra people in focus, extra or fused fingers, face, hairstyle or costume changes, repeated or echoed words, an off-screen narrator, Southern or Central Vietnamese accents'+(', '+c['avoidx'] if c.get('avoidx') else '')+'.')
    txt='\n'.join(L)+'\n'
    refs=[loc['ref']]+[CHREF[w] for w in cast]+[PROPS[p][0] for p in pr]
    if c.get('xref'): refs+=c['xref']
    assert len(refs)<=7,(c['id'],refs)
    return txt, refs, turns

from v2_spec import CLIPS
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); man=[]
    for c in CLIPS:
        txt,refs,turns=build(c)
        open(os.path.join(OUT,c['id']+'.txt'),'w').write(txt)
        man.append(dict(id=c['id'],refs=refs,d=15,replaces=c['replaces'],lines=[(t['who'],t['text']) for t in turns]))
    json.dump(man,open(os.path.join(OUT,'clips.json'),'w'),ensure_ascii=False,indent=1)
    print(len(man),'clips')
