#!/usr/bin/env python3
"""Move NDB_<id>[vN]_*.mp4 from Downloads into film/clips/<id>.mp4 (first take) or film/takes/<id>_vN.mp4; report status."""
import os,re,glob,json,shutil,subprocess
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong'); D=os.path.expanduser('~/mnt/Downloads')
os.makedirs(f'{R}/film/clips',exist_ok=True); os.makedirs(f'{R}/film/takes',exist_ok=True)
man={m['id']:m for m in json.load(open(f'{R}/flow/manifest.json'))}
moved=[]
seenf=f'{R}/film/_run/copied.json'; seen=set(json.load(open(seenf))) if os.path.exists(seenf) else set()
for f in sorted(glob.glob(f'{D}/NDB_*.mp4')+glob.glob(f'{R}/film/_zip/NDB_*.mp4'),key=os.path.getmtime):
    if os.path.basename(f) in seen: continue
    m=re.match(r'NDB_(\d\d-\d\d)(v\d+)?[_.]',os.path.basename(f))
    if not m: continue
    sid,v=m.group(1),m.group(2)
    dst=f'{R}/film/clips/{sid}.mp4' if not v else f'{R}/film/takes/{sid}_{v}.mp4'
    if os.path.exists(dst): dst=f'{R}/film/takes/{sid}_{v or "v1"}_{int(os.path.getmtime(f))}.mp4'
    shutil.copyfile(f,dst); seen.add(os.path.basename(f)); moved.append(os.path.basename(dst))
json.dump(sorted(seen),open(seenf,'w'))
have=sorted(os.path.basename(x)[:-4] for x in glob.glob(f'{R}/film/clips/*.mp4'))
bad=[]
dcf=f'{R}/film/_run/dur.json'; dc=json.load(open(dcf)) if os.path.exists(dcf) else {}
for h in have:
    p=f'{R}/film/clips/{h}.mp4'; key=f'{h}:{os.path.getsize(p)}'
    if key not in dc: dc[key]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout or 0)
    d=dc[key]
    if abs(d-man[h]['dur'])>0.4: bad.append((h,man[h]['dur'],round(d,2)))
json.dump(dc,open(dcf,'w'))
print('moved',len(moved),moved[-6:]); print('clips',len(have),'/',len(man),'dur mismatch',bad)
