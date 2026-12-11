# -*- coding: utf-8 -*-
"""Quay theo chuỗi: clip gốc (Ingredients) rồi Kéo dài (Extend). Dựng lệnh Flow, bảng chuỗi, và tự kiểm tra.
Dữ liệu chia clip nằm ở s1.py .. s4.py (viết tay); lời thoại lấy thẳng từ KICH_BAN.md nên không bao giờ lệch kịch bản."""
import re, os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse, core2 as C

R = parse.R
OUT = f'{R}/flow'
PARTS = {}
_p = _s = _c = None
LEAD, GAP, TAIL, PAUSE = 0.8, 0.6, 1.1, 1.5
MAXCLIP, MINCLIP, MAXCHAIN, MAXSRC = 10, 5, 40, 29

LT = C.LT

INIT = C.INIT


def part(n):
    global _p, _s, _c
    _p = PARTS[n] = dict(num=n, scenes=[]); _s = _c = None


def scene(place, light, side=None, pos='', tl='now', cast=None, st0=None, title=None, mem=None, layout=None, sound=None):
    """tl='now': hiện tại (trạng thái đồ mặc chạy xuyên phim) · tl='iso': hồi tưởng hoặc mốc thời gian riêng."""
    global _s, _c
    _s = dict(place=place, light=light, side=side or {}, pos=pos, tl=tl, cast=cast or {}, st0=st0 or {}, title=title,
              mem=(tl == 'iso') if mem is None else mem, layout=layout, sound=sound, chains=[])
    _p['scenes'].append(_s); _c = None


def chain(pos=None):
    global _c
    _c = dict(pos=pos, clips=[]); _s['chains'].append(_c)


def k(cam, who, beats, act, **kw):
    if _c is None: chain()
    _c['clips'].append(dict(cam=cam, who=who.split(), beats=beats, act=act, **kw))


SIZE = {'W': 'Wide shot{s} on a 24mm lens', 'MW': 'Medium-wide shot{s} on a 32mm lens, figures framed from the knees up',
        'MS': 'Medium shot{s} on a 40mm lens, framed from the waist up', 'MCU': 'Medium close-up{s} on a 50mm lens, framed from the chest up, at eye level',
        'CU': 'Close-up{s} on an 85mm lens, the face filling the frame, shallow focus', 'INS': 'Tight insert close-up{s} on a 100mm macro lens, very shallow focus',
        '2S': 'Medium two-shot{s} on a 35mm lens, both framed from the waist up in the same frame',
        '3S': 'Medium-wide three-shot{s} on a 32mm lens, all three framed from the hips up in the same frame'}
VN_SIZE = {'W': 'toàn', 'MW': 'trung rộng', 'MS': 'trung', 'MCU': 'trung cận', 'CU': 'cận', 'INS': 'đặc tả', '2S': 'cảnh đôi', '3S': 'cảnh ba'}
MOVE = {'s': 'Locked-off static framing, perfectly still.', 'p': 'The camera makes a very slow, barely perceptible push-in and never pans away.',
        'h': 'Gentle handheld, breathing slightly, staying with the subject.', 't': 'The camera tracks slowly and steadily with the subject.'}


def cam_text(cam):
    head, _, extra = cam.partition(';')
    left, _, mv = head.strip().partition('/')
    size, _, subj = left.strip().partition(' ')
    mv = mv or ('p' if size in ('MCU', 'CU') else 's')
    names = ['@' + x for x in subj.split('+') if x]
    s = SIZE[size].format(s=(' of ' + (names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1])) if names else '')
    if extra.strip(): s += '; ' + extra.strip()
    return s + '. ' + MOVE[mv], size


def sents(vi):
    return [x for x in re.split(r'(?<=[.!?…])\s+', vi.strip()) if x]


def parse_beats(spec):
    out = []
    for tok in filter(None, [t.strip() for t in str(spec).split(',')]):
        m = re.match(r'^(\d+)\[(\d*):(\d*)\]$', tok)
        if m: out.append((int(m[1]), (int(m[2] or 0), int(m[3]) if m[3] else None)))
        elif '-' in tok:
            a, b = tok.split('-'); out += [(i, None) for i in range(int(a), int(b) + 1)]
        else: out.append((int(tok), None))
    return out


def delivery(it):
    if it.get('dl'): return it['dl']
    for vn, en in C.DELIVERY:
        if en and vn in it['note']: return en
    return ''


def sequence(K, beats, errs, cid):
    seq = []; pz = list(K.get('pz', []))
    for j, sl in parse_beats(K['beats']):
        if j >= len(beats): errs.append(f'{cid}: nhịp {j} không có trong kịch bản'); continue
        b = beats[j]
        if b['k'] == 'line':
            vi = b['vi']
            if sl: vi = ' '.join(sents(vi)[sl[0]:sl[1]])
            seq.append(dict(t='line', who=b['who'], vi=vi, note=b['note'], j=j, sl=sl, dl=K.get('dl', {}).get(j)))
        else:
            seq.append(dict(t='pause', s=pz.pop(0) if pz else PAUSE, j=j))
    for s in K.get('say', []):
        it = dict(t='line', who=s[0], vi=s[1], note='', j=None, sl=None, dl=s[2] if len(s) > 2 else None)
        if len(s) > 3: seq.insert(s[3], it)
        else: seq.append(it)
    t = 0.0
    for it in seq:
        if it['t'] == 'pause': t += it['s']; continue
        t = max(t, LEAD); it['t0'] = t; it['t1'] = t + max(0.5, C.speech_secs(it['who'], it['vi'])); t = it['t1'] + GAP
    if seq and seq[-1]['t'] == 'line': need = seq[-1]['t1'] + TAIL
    else: need = t + 0.3
    return seq, need


def face_of(w, look):
    L = C.LOOKS[look]
    return L[3] if len(L) > 3 and L[3] else C.FACE[w]


def voice_of(w, look):
    L = C.LOOKS.get(look, ())
    return L[4] if len(L) > 4 and L[4] else C.VOICE[w]


def char_line(w, look, st, img, short=False):
    L = C.LOOKS[look]; f = C.SHORT[w] if short and w in C.SHORT and not (len(L) > 3 and L[3]) else face_of(w, look)
    s = f"- @{w} = {C.NAME[w]}, {C.ROLE[w]}: {f}; wears {L[2]}"
    if st: s += f"; right now: {st}"
    return s + (f'. Attached Flow character: {C.FLOW_CHAR[look]}.' if img else '. No image attached: keep this person exactly as described and as seen earlier.')


def side_text(who, side):
    lab = {'L': 'on the frame-left side', 'R': 'on the frame-right side', 'C': 'in the centre'}
    vis = [w for w in who if w in side]
    if len(vis) in (2, 3) and len({side[w] for w in vis}) == 1:
        pl = ['on the left', 'on the right'] if len(vis) == 2 else ['on the left', 'in the middle', 'on the right']
        return 'Within this framing ' + ', '.join(f"@{w} is {p}" for w, p in zip(vis, pl)) + '. Nobody swaps places.'
    if len(vis) >= 2:
        return 'Screen sides: ' + '; '.join(f"@{w} {lab[side[w]]}" for w in vis) + '. Nobody swaps sides.'
    if len(vis) == 1 and side[vis[0]] in 'LR':
        w = vis[0]; o = 'right' if side[w] == 'L' else 'left'
        return f"@{w} belongs {lab[side[w]]} of this scene: when looking at the others, @{w} looks toward frame-{o}."
    return ''


def strip_p(s):
    return s.rstrip('.!?… ')


def build():
    script = {p['num']: p for p in parse.parts()}
    raw = open(f'{R}/KICH_BAN.md', encoding='utf-8').read()
    now = dict(INIT); clips = []; errs = []; warns = []
    cover = {}
    for n in sorted(PARTS):
        beats = script[n]['beats']; letter = 0; saytexts = []
        for S in PARTS[n]['scenes']:
            st = now if S['tl'] == 'now' else {}
            st.update(S['st0'])
            cast = dict(C.NOW if S['tl'] == 'now' else C.FB); cast.update(S['cast'])
            pos = S['pos']; P = C.PLACE[S['place']]; title = S['title']
            for CH in S['chains']:
                ch = chr(65 + letter); letter += 1; tot = 0; prevcam = None
                if CH['pos']: pos = CH['pos']
                for i, K in enumerate(CH['clips'], 1):
                    cid = f'{n:02d}-{ch}{i}'
                    st.update(K.get('sb', {}))
                    if K.get('pos'): pos = K['pos']
                    seq, need = sequence(K, beats, errs, cid)
                    dur = K.get('dur') or max(MINCLIP, math.ceil(need - 0.05))
                    if dur < need - 0.05: errs.append(f'{cid}: {dur}s không đủ cho nội dung {need:.1f}s')
                    if dur > MAXCLIP or dur < MINCLIP: errs.append(f'{cid}: dài {dur}s, ngoài khoảng {MINCLIP}–{MAXCLIP}s (nội dung {need:.1f}s)')
                    for j, sl in parse_beats(K['beats']):
                        if j < len(beats): cover.setdefault((n, j), []).append((cid, sl))
                    mode = 'BASE' if i == 1 else ('HOLD' if K['cam'] == prevcam else 'CUT')
                    if i > 1 and tot > MAXSRC: errs.append(f'{cid}: chuỗi đã dài {tot}s trước khi kéo dài (phải dưới 30s)')
                    tot += dur
                    who = [w for w in K['who']]
                    for w in who:
                        if w not in cast: errs.append(f'{cid}: {w} chưa có bộ đồ trong cảnh này')
                    who = [w for w in who if w in cast]
                    if K.get('refs'): refs = K['refs']
                    else:
                        # Flow cho tối đa 3 nhân vật mỗi lần tạo (đã thử); ưu tiên người nói trong clip
                        spk = [it['who'] for it in seq if it['t'] == 'line' and it['who'] in who]
                        pri = list(dict.fromkeys(spk + who))
                        if mode == 'BASE': refs = ['SET'] + pri[:3] + (['PROP'] if K.get('prop') else [])
                        else:
                            refs = ((who[:1] + ['PROP'] + who[1:2]) if K.get('prop') else who[:3])
                            if mode == 'CUT' and len(refs) < 3: refs = refs + ['SET']
                    if len([r for r in refs if r not in ('SET', 'PROP')]) > 3 or len(refs) > (5 if mode == 'BASE' else 3): errs.append(f'{cid}: quá nhiều ảnh tham chiếu ({len(refs)})')
                    pk = K.get('prop'); pk = 'panel' if pk is True else pk
                    names = [C.FLOW_SET[S['place']] if r == 'SET' else C.FLOW_PROP[pk] if r == 'PROP' else C.FLOW_CHAR[cast[r]] for r in refs]
                    noimg = [w for w in who if w not in refs]
                    if noimg and mode == 'BASE': warns.append(f'{cid}: clip gốc có {", ".join(noimg)} không kèm ảnh')
                    dlg = []; syl = 0; lines = []
                    for it in seq:
                        if it['t'] != 'line': continue
                        w = it['who']; syl += C.syllables(it['vi']); d = delivery(it)
                        voice = voice_of(w, cast.get(w, '')) + (f'; {d}' if d else '')
                        tm = f"{it['t0']:.1f}s–{it['t1']:.1f}s"
                        phone = any(x in it['note'] for x in C.PHONE_NOTES)
                        off = w not in who
                        if off and not (phone or w == 'CoGai' or w in K.get('off', []) or any(x in it['note'] for x in C.OFF_NOTES)):
                            errs.append(f'{cid}: {w} nói mà không có trong khung hình')
                        if phone: dlg.append(f'- {tm} · the small tinny voice of {C.NAME[w]} coming from the phone speaker ({voice}); the person on screen only listens, lips closed. The phone says: {it["vi"]}')
                        elif off: dlg.append(f'- {tm} · OFF-SCREEN voice of {C.NAME[w]} ({voice}), not seen in this shot; nobody on screen moves their lips during this line. The voice says: {it["vi"]}')
                        else: dlg.append(f'- {tm} · @{w} says ({voice}): {it["vi"]}')
                        lines.append(dict(who=w, vi=it['vi'], t0=round(it['t0'], 2), t1=round(it['t1'], 2), off=bool(off)))
                        if it['j'] is None:
                            saytexts.append(it['vi'])
                            if strip_p(it['vi']) not in raw: errs.append(f'{cid}: câu chèn tay không khớp kịch bản: {it["vi"]}')
                    if syl > 31: errs.append(f'{cid}: {syl} âm tiết trong một clip (tối đa 31)')
                    m = C.RISKY.search(K['act'])
                    if m: errs.append(f'{cid}: từ dễ bị chặn trong hành động: "{m.group(0)}"')
                    camtxt, size = cam_text(K['cam'])
                    chars = [char_line(w, cast[w], st.get(w, ''), w in refs, short=len(who) >= 5) for w in who]
                    nvis = len(who)
                    ctail = (f"Exactly {nvis} {'person' if nvis == 1 else 'people'} in focus; each named person appears once." if nvis else 'No person in frame.')
                    sd = dict(S['side']); sd.update(K.get('side', {}))
                    stx = side_text(who, sd)
                    mem = (' ' + C.MEMORY) if S['mem'] else ''
                    place_full = (f"[PLACE] {P[1][0].upper() + P[1][1:]}. Light: {S['light']}." +
                                  (f" The attached image {C.FLOW_SET[S['place']]} is this exact set: match its architecture, furniture and props from this camera angle; never show the image itself." if 'SET' in refs else '') +
                                  f" Layout rule: {S['layout'] or P[4]}")
                    blocking = f"[BLOCKING] {pos}." + (f' {stx}' if stx else '')
                    dtxt = (f'[DIALOGUE] Vietnamese, {C.ACCENT}, lips in sync. Each spoken line is written after a colon at the end of its row; it is only spoken aloud, never shown as text or subtitles. Times count from the start of this clip.\n' + '\n'.join(dlg) +
                            '\nOnly these lines are spoken, once each, by the named speaker; all other mouths stay closed.') if dlg else '[DIALOGUE] None. Every mouth stays closed; no voices.'
                    snd = f"[SOUND] {S['sound'] or P[3]}{'; ' + K['snd'] if K.get('snd') else ''}. No music."
                    end = '[END] Everyone holds pose and expression, mouths closed, for the final half second.'
                    propl = (f'\nThe attached image {C.FLOW_PROP[pk]} shows {C.PROPS[pk][1]}.' if 'PROP' in refs else '')
                    cblock = ('[CHARACTERS] Each person matches their attached image exactly (face, hair, outfit); never copy its background.\n' + '\n'.join(chars) + '\n' + ctail) if chars else '[CHARACTERS] ' + ctail
                    if mode == 'BASE':
                        prompt = '\n\n'.join([
                            f'A single continuous {dur}-second shot, 16:9, one camera setup, no cuts.',
                            f'[LOOK] {C.LOOK}{mem}', place_full, cblock + propl, blocking, f'[CAMERA] {camtxt}', f"[ACTION] {K['act']}", dtxt, snd, end, f'[AVOID] {C.AVOID}'])
                    else:
                        head = (f'EXTEND the previous clip by {dur} seconds. Continue from its final frame with no time skip: the same place, the same light and colour grade, '
                                f'the same people with exactly the same faces, hair, clothes and voices. Same premium Vietnamese family-drama look with real actors and natural light, 16:9, no letterbox.' + mem)
                        if mode == 'CUT':
                            camb = ("[CUT] On the very first frame make one straight editor's hard cut (not a pan, zoom, whip or dissolve) to a new camera setup in the same place, then hold it with no further cuts.\n"
                                    f'[CAMERA] {camtxt}')
                            plc = (f"[PLACE] Still {P[0]}, the same set as the previous clip. Light: {S['light']}." +
                                   (f" The attached image {C.FLOW_SET[S['place']]} is this set: match it from the new camera angle; never show the image itself." if 'SET' in refs else '') +
                                   f" Layout rule: {S['layout'] or P[4]}")
                        else:
                            camb = f'[CAMERA] No cut. Keep exactly the same camera setup, framing and focus as the previous clip: {camtxt}'
                            plc = f"[PLACE] Still {P[0]}; nothing in the place changes. Light: {S['light']}."
                        cont = '[CONTINUITY] Nothing changes from the previous clip unless the action below says so: same positions, same clothes, same props in the same hands, same time of day.'
                        prompt = '\n\n'.join([head, camb, plc, cont, cblock + propl, blocking, f"[ACTION] {K['act']}", dtxt, snd, end, f'[AVOID] {C.AVOID_EXT}'])
                    # ── lệnh quay riêng từng clip (Flow này không có Kéo dài): ảnh cảnh + tối đa 3 nhân vật Flow ──
                    spk2 = [it['who'] for it in seq if it['t'] == 'line' and it['who'] in who]
                    pri2 = list(dict.fromkeys(spk2 + who))
                    srefs = ['SET'] + pri2[:3] + (['PROP'] if K.get('prop') else [])
                    if K.get('refs'):
                        srefs = [r for r in K['refs'] if r != 'PROP'] + (['PROP'] if K.get('prop') else [])
                        if 'SET' not in srefs: srefs = ['SET'] + srefs
                    sl = []
                    for w in who:
                        lk = cast[w]; tg = C.FLOW_CHAR[lk]; stt = st.get(w, '')
                        if w in srefs:
                            sl.append(f"- @{w} = {C.LOOKS[lk][1]}; wears {C.LOOKS[lk][2]}" + (f"; right now: {stt}" if stt else '') + f". Matches the attached Flow character {tg} exactly.")
                        else:
                            fc = C.SHORT.get(w) if (w in C.SHORT and not (len(C.LOOKS[lk]) > 3 and C.LOOKS[lk][3])) else face_of(w, lk)
                            sl.append(f"- @{w} = {C.LOOKS[lk][1]}: {fc}; wears {C.LOOKS[lk][2]}" + (f"; right now: {stt}" if stt else '') + ". No image attached: keep exactly as described.")
                    keepbg = re.search(r'guests?|crowd|villagers?|from behind|out of focus', ' '.join([pos, str(K['cam']), K['act']]), re.I)
                    stail = ctail if keepbg or not nvis else (f"Exactly {nvis} {'person' if nvis == 1 else 'people'} in frame; frame the shot so that nobody else is visible, not even blurred in the background; each named person appears once.")
                    sppl = ('PEOPLE (each matches their attached Flow character: face, hair, outfit; never copy its background):\n' + '\n'.join(sl) + '\n' + stail) if sl else 'PEOPLE: ' + ctail
                    sprop = (f"\nPROP: the attached image {C.FLOW_PROP[pk]} shows {C.PROPS[pk][1]}." if 'PROP' in srefs else '')
                    sset = (f"SET: the attached image {C.FLOW_SET[S['place']]} is this exact place ({P[0]}); match its architecture, furniture and props from this angle and never show the image itself. "
                            f"Light: {S['light']}. Layout: {S['layout'] or P[4]}")
                    sdlg = ('DIALOGUE: Vietnamese, ' + C.ACCENT + ', lip-synced. Each line after the colon is only spoken aloud, never shown as text. Times count from the clip start.\n' + '\n'.join(dlg) +
                            '\nOnly these lines, once each; all other mouths stay closed.') if dlg else 'DIALOGUE: none. Every mouth stays closed; no voices.'
                    photo = re.search(r'photographer|tripod|camera', ' '.join([pos, str(K['cam']), K['act']]), re.I)
                    solo = '\n\n'.join([f"One continuous {dur}-second shot, 16:9, a single unbroken take, no cuts. {C.SOLO_LOOK}" + (' ' + C.SOLO_MEMORY if S['mem'] else ''),
                                         sset, sppl + sprop, (blocking.replace('[BLOCKING] ', 'BLOCKING: ') if nvis else 'BLOCKING: nobody is in the frame; only the place and the objects named in ACTION are visible.'), 'CAMERA: ' + camtxt, 'ACTION: ' + K['act'], sdlg,
                                         snd.replace('[SOUND] ', 'SOUND: '), 'END: everyone holds pose and expression, mouths closed, for the final half second.', 'AVOID: ' + (C.SOLO_AVOID_P if photo else C.SOLO_AVOID)])
                    snames = [C.FLOW_SET[S['place']] if r == 'SET' else C.FLOW_PROP[pk] if r == 'PROP' else C.FLOW_CHAR[cast[r]] for r in srefs]
                    alt = None
                    if mode == 'CUT':
                        alt = '\n\n'.join([f'A single continuous {dur}-second shot, 16:9, one camera setup, no cuts.', f'[LOOK] {C.LOOK}{mem}', place_full, cblock + propl, blocking,
                                           f'[CAMERA] {camtxt}', f"[ACTION] {K['act']}", dtxt, snd, end, f'[AVOID] {C.AVOID}'])
                    tagmap = {w: C.FLOW_CHAR[cast[w]] for w in cast}
                    def _tag(t):
                        return re.sub(r'@(\w+)', lambda m: '@' + tagmap.get(m.group(1), m.group(1)), t)
                    prompt = _tag(prompt); alt = _tag(alt) if alt else alt
                    solo = _tag(solo)
                    if '"' in solo: errs.append(f'{cid}: lệnh riêng còn ngoặc kép')
                    if '"' in prompt or (alt and '"' in alt): errs.append(f'{cid}: lệnh còn dấu ngoặc kép (Omni có thể in thành chữ)')
                    if len(prompt) > 4250: warns.append(f'{cid}: lệnh dài {len(prompt)} ký tự')
                    clips.append(dict(id=cid, part=n, chain=f'{n:02d}-{ch}', n=i, mode=mode, dur=dur, need=round(need, 1), place=S['place'], tl=S['tl'], cam=K['cam'], size=size,
                                      who=who, tags=[C.FLOW_CHAR[cast[w]] for w in who], refs=names, solo=solo, srefs=snames, lines=lines, beats=K['beats'], title=title if (i == 1 and title) else None, prompt=prompt, alt=alt,
                                      vn=[beats[j]['vi'] for j, _ in parse_beats(K['beats']) if j < len(beats) and beats[j]['k'] != 'line']))
                    if i == 1: title = None
                    prevcam = K['cam']
                    st.update(K.get('st', {}))
                if tot > MAXCHAIN: errs.append(f'{n:02d}-{ch}: chuỗi dài {tot}s (tối đa {MAXCHAIN}s)')
        for j, b in enumerate(beats):
            c = cover.get((n, j), [])
            if b['k'] != 'line':
                if not c: errs.append(f'P{n} nhịp {j} ({b["k"]}) chưa có clip: {b["vi"][:50]}')
                for q in re.findall(r'"([^"]+)"', b['vi']):
                    if strip_p(q) not in ' '.join(saytexts) and q not in C.QUOTE_OK: errs.append(f'P{n} nhịp {j}: câu trong ngoặc chưa được nói: {q}')
            else:
                ns = len(sents(b['vi'])); got = []
                for cid, sl in c: got += list(range(ns))[slice(*sl)] if sl else list(range(ns))
                if sorted(got) != list(range(ns)): errs.append(f'P{n} thoại {j} ({b["who"]}) phủ sai: {sorted(got)} / {ns} câu · {[x[0] for x in c]}')
    return clips, errs, warns


def vn(x, d=0):
    """Số viết kiểu Việt: 5.235 và 29,1."""
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def write(clips):
    os.makedirs(OUT, exist_ok=True)
    for c in clips:
        d = f"{OUT}/p{c['part']:02d}"; os.makedirs(d, exist_ok=True)
        open(f"{d}/{c['id']}.txt", 'w', encoding='utf-8').write(c['prompt'] + '\n')
        if c.get('alt'):
            d2 = f"{OUT}/du-phong/p{c['part']:02d}"; os.makedirs(d2, exist_ok=True)
            open(f"{d2}/{c['id']}_goc.txt", 'w', encoding='utf-8').write(c['alt'] + '\n')
    json.dump(clips, open(f'{OUT}/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    jobs = [dict(id=c['id'], dur=c['dur'], refs=c['srefs'], prompt=c['solo']) for c in clips]
    json.dump(jobs, open(f'{OUT}/jobs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for c in clips:
        d = f"{OUT}/rieng/p{c['part']:02d}"; os.makedirs(d, exist_ok=True)
        open(f"{d}/{c['id']}.txt", 'w', encoding='utf-8').write(c['solo'] + '\n')
    script = {p['num']: p for p in parse.parts()}
    MODE = {'BASE': 'GỐC · Ingredients', 'CUT': 'KÉO DÀI · cắt sang góc mới', 'HOLD': 'KÉO DÀI · giữ nguyên góc'}
    raw = sum(c['dur'] for c in clips)
    tab = [f'# Bảng chuỗi — {C.TITLE}', '',
           f"{len({c['chain'] for c in clips})} chuỗi · {len(clips)} clip · {vn(raw)} giây quay ({vn(raw / 60, 1)} phút), ước sau dựng {vn(est(clips) / 60, 1)} phút · khoảng {vn(raw * 3)} tín dụng ở 720p.", '',
           'Mỗi chuỗi = một clip gốc (Ingredients) rồi bấm Kéo dài (Extend) lần lượt theo thứ tự. Lệnh từng clip nằm ở `pNN/<mã>.txt`, bản dán tay ở `pNN/LENH_pNN.md`.', '']
    for n in sorted({c['part'] for c in clips}):
        pc = [c for c in clips if c['part'] == n]
        tab += [f"## Phần {n} · {script[n]['title']} — {len({c['chain'] for c in pc})} chuỗi, {len(pc)} clip, {sum(c['dur'] for c in pc)} giây", '',
                '| Mã | Cách tạo | Giây | Cỡ cảnh | Ảnh kèm | Thoại |', '|---|---|---|---|---|---|']
        sheet = [f"# Lệnh Flow · Phần {n} · {script[n]['title']}", '',
                 'Model: Gemini Omni 1.2 Flash · 720p · 16:9. Clip **GỐC**: chế độ Ingredients, kèm đúng các ảnh ghi ở dòng "Ảnh". Clip **KÉO DÀI**: mở clip vừa xong của chính chuỗi đó, bấm Extend (Kéo dài), chọn số giây, kèm ảnh, dán lệnh.', '']
        last = None
        for c in pc:
            if c['chain'] != last:
                cc = [x for x in pc if x['chain'] == c['chain']]
                sheet += [f"## Chuỗi {c['chain']} — {len(cc)} clip, {sum(x['dur'] for x in cc)} giây · {C.PLACE[c['place']][2].replace('Bối cảnh · ', '')}", '']
                last = c['chain']
            th = ' / '.join(f"{C.NAME[l['who']]}: {l['vi']}" for l in c['lines']) or '—'
            tab.append(f"| {c['id']} | {MODE[c['mode']]} | {c['dur']} | {VN_SIZE[c['size']]} | {' + '.join(c['refs'])} | {th} |")
            sheet += [f"### {c['id']} — {MODE[c['mode']]} — {c['dur']} giây", '', f"Ảnh: {' + '.join(c['refs'])}" + (f"  \nMốc hồi tưởng: \"{c['title']}\" (chỉ để người dựng biết, không chèn chữ lên hình)" if c['title'] else ''), '', '```', c['prompt'], '```', '']
        tab.append('')
        open(f'{OUT}/p{n:02d}/LENH_p{n:02d}.md', 'w', encoding='utf-8').write('\n'.join(sheet))
    open(f'{OUT}/BANG_CHUOI.md', 'w', encoding='utf-8').write('\n'.join(tab))


def est(clips):
    """Ước lượng độ dài sau dựng: mỗi chỗ cắt bỏ khoảng 0,6 giây; clip không thoại chỉ dùng phần hành động."""
    t = 0
    for c in clips:
        d = c['dur'] - (0 if c['mode'] == 'HOLD' else 0.6)
        if not c['lines']: d = min(d, max(3.5, c['dur'] - 1.5))
        t += d
    return t


def report(clips, errs, warns):
    raw = sum(c['dur'] for c in clips); cut = est(clips)
    ch = {}
    for c in clips: ch.setdefault(c['chain'], []).append(c)
    print(f"{len({c['part'] for c in clips})} phần · {len(ch)} chuỗi · {len(clips)} clip · quay {raw}s = {raw / 60:.1f} phút · ước sau dựng {cut / 60:.1f} phút · tín dụng {raw * 3}")
    print('gốc', sum(c['mode'] == 'BASE' for c in clips), '· kéo dài cắt', sum(c['mode'] == 'CUT' for c in clips), '· kéo dài giữ góc', sum(c['mode'] == 'HOLD' for c in clips),
          '· chuỗi 1 clip', sum(len(v) == 1 for v in ch.values()), '· dòng thoại', sum(len(c['lines']) for c in clips),
          '· lệnh dài nhất', max(len(c['prompt']) for c in clips), 'ký tự')
    for n in sorted({c['part'] for c in clips}):
        pc = [c for c in clips if c['part'] == n]
        print(f"  P{n:02d}: {len({c['chain'] for c in pc})} chuỗi {len(pc):2d} clip {sum(c['dur'] for c in pc):3d}s  " + ' '.join(f"{k[-1]}{sum(x['dur'] for x in v)}" for k, v in ch.items() if k.startswith(f'{n:02d}-')))
    print('LỖI', len(errs)); [print('  ✗', e) for e in errs]
    print('LƯU Ý', len(warns)); [print('  ·', w) for w in warns]


if __name__ == '__main__':
    import importlib
    import chains as M
    for m in ('s1', 's2', 's3', 's4'):
        if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + '.py')): importlib.import_module(m)
    clips, errs, warns = M.build()
    M.report(clips, errs, warns)
    if not errs or '--force' in sys.argv: M.write(clips); print('đã ghi', M.OUT)
