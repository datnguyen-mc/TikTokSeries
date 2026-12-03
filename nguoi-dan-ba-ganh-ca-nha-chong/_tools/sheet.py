#!/usr/bin/env python3
"""Contact sheet: python3 sheet.py PART [cols] -> film/_qc/pPART.jpg ; 3 frames per clip (20%,50%,85%)"""
import sys,os,glob,subprocess,json
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong')
p=sys.argv[1]; clips=sorted(glob.glob(f'{R}/film/clips/{p}-*.mp4'))
tmp=f'{os.path.expanduser("~")}/qc_tmp'; os.makedirs(tmp,exist_ok=True)
for f in glob.glob(tmp+'/*'): os.remove(f)
rows=[]
for c in clips:
    sid=os.path.basename(c)[:-4]
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c],capture_output=True,text=True).stdout)
    fr=[]
    for k,t in enumerate([0.2,0.5,0.85]):
        o=f'{tmp}/{sid}_{k}.jpg'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(d*t),'-i',c,'-frames:v','1','-vf',f"scale=320:-2,drawtext=text='{sid}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6" if k==0 else 'scale=320:-2',o])
        fr.append(o)
    r=f'{tmp}/row_{sid}.jpg'
    subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',x] for x in fr],[])+['-filter_complex','hstack=inputs=3',r]); rows.append(r)
# two rows-columns: stack rows in 2 columns
half=(len(rows)+1)//2
cols=[rows[:half],rows[half:]]
outs=[]
for i,cl in enumerate(cols):
    if not cl: continue
    o=f'{tmp}/col{i}.jpg'
    if len(cl)==1: subprocess.run(['cp',cl[0],o])
    else: subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',x] for x in cl],[])+['-filter_complex',f'vstack=inputs={len(cl)}',o])
    outs.append(o)
os.makedirs(f'{R}/film/_qc',exist_ok=True)
out=f'{R}/film/_qc/p{p}.jpg'
if len(outs)==2:
    # pad shorter column
    subprocess.run(['ffmpeg','-v','error','-y','-i',outs[0],'-i',outs[1],'-filter_complex','[1][0]scale2ref=w=iw:h=ih:force_original_aspect_ratio=decrease[b][a];[b]pad=960:ih*0+%d:0:0:black[bp];[a][bp]hstack'%0,out],capture_output=True)
    if not os.path.exists(out) or os.path.getsize(out)<1000:
        h0=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=height','-of','csv=p=0',outs[0]],capture_output=True,text=True).stdout)
        subprocess.run(['ffmpeg','-v','error','-y','-i',outs[0],'-i',outs[1],'-filter_complex',f'[1]pad=960:{h0}:0:0:black[b];[0][b]hstack',out])
else: subprocess.run(['cp',outs[0],out])
print(out, len(clips))
