#!/usr/bin/env python3
"""Hoàn thiện sau render2 final:
  times  -> film/_build/final_times.json (mốc shot + phụ đề trên bản cuối)
  mix    -> bản không nhạc + lót nhạc (music_bed.py) + bản có nhạc + .srt
  sheets -> export/review_v2/sheet_XX.jpg (30 shot/tờ, mã shot + mm:ss)
python3 finish.py times|mix|sheets"""
import os,sys,json,re,subprocess,time
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong')
B=f'{R}/film/_build'; E=f'{R}/film/export'; OD=f'{B}/final2'
MAIN=f'{E}/Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_1080p.mp4'
NOMUS=f'{E}/Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_1080p_khong-nhac.mp4'
SRT=f'{E}/Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_phu-de-tieng-Viet.srt'
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def ts(s):
    h,m,r=s.split(':'); sec,ms=r.split(','); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def tc(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}'
def blocks(p):
    out=[]
    for b in open(p).read().strip().split('\n\n'):
        L=b.strip().split('\n')
        if len(L)>=3: a,c=L[1].split(' --> '); out.append((ts(a),ts(c),'\n'.join(L[2:])))
    return out
def times():
    P=sorted(f[5:7] for f in os.listdir(OD) if re.match(r'part_\d\d\.mov$',f))
    T={}; subs=[]; parts={}; off=0.0
    for p in P:
        parts[p]=off
        for a,c,i in blocks(f'{OD}/ids_{p}.srt'): T[i]=round(off+a,3)
        if os.path.exists(f'{OD}/sub_{p}.srt'):
            for a,c,t in blocks(f'{OD}/sub_{p}.srt'): subs.append([round(off+a,3),round(off+c,3),t])
        off+=dur(f'{OD}/part_{p}.mov')
    json.dump({'T':T,'parts':parts,'total':round(off,3),'subs':subs},open(f'{B}/final_times.json','w'),ensure_ascii=False,indent=0)
    print('times: shots',len(T),'subs',len(subs),'total',round(off,2))
def mix():
    times()
    r=subprocess.run(['ffmpeg','-v','error','-y','-i',MAIN,'-c','copy','-movflags','+faststart',NOMUS],capture_output=True,text=True); print('nomusic',r.returncode,r.stderr[-200:])
    r=subprocess.run(['python3',f'{R}/_tools/music_bed.py'],capture_output=True,text=True); print(r.stdout[-400:],r.stderr[-300:])
    r=subprocess.run(['ffmpeg','-v','error','-y','-i',NOMUS,'-i',f'{B}/music_bed.wav','-filter_complex',
        '[0:a][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.82:level=false[a]',
        '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',MAIN],capture_output=True,text=True)
    print('mix',r.returncode,r.stderr[-300:])
    FT=json.load(open(f'{B}/final_times.json'))
    open(SRT,'w').write('\n'.join(f"{k+1}\n{tc(a)} --> {tc(c)}\n{t}\n" for k,(a,c,t) in enumerate(FT['subs'])))
    print('srt',len(FT['subs']))
def sheets(budget=165):
    from PIL import Image,ImageDraw,ImageFont
    T0=time.time(); FT=json.load(open(f'{B}/final_times.json')); T=FT['T']
    ids=sorted(T,key=lambda k:T[k]); SH=f'{B}/sh'; os.makedirs(SH,exist_ok=True)
    stamp=f'{os.path.getmtime(MAIN):.0f}'
    for k,i in enumerate(ids):
        if time.time()-T0>budget: print('sheets: budget, run again'); return
        o=f'{SH}/{i}.jpg'
        if os.path.exists(o) and os.path.exists(o+'.k') and open(o+'.k').read()==stamp+str(T[i]): continue
        nxt=T[ids[k+1]] if k+1<len(ids) else FT['total']
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{(T[i]+nxt)/2:.2f}','-i',MAIN,'-frames:v','1','-vf','scale=384:216',o]); open(o+'.k','w').write(stamp+str(T[i]))
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
    os.makedirs(f'{E}/review_v2',exist_ok=True)
    for s in range(0,len(ids),30):
        chunk=ids[s:s+30]; W,H,C=384,216,6; im=Image.new('RGB',(W*C,(H+26)*((len(chunk)+C-1)//C)),(20,20,20)); d=ImageDraw.Draw(im)
        for n,i in enumerate(chunk):
            x,y=(n%C)*W,(n//C)*(H+26); im.paste(Image.open(f'{SH}/{i}.jpg'),(x,y+26))
            d.text((x+6,y+3),f'{i}   {int(T[i]//60)}:{int(T[i]%60):02d}',fill=(255,220,0),font=f)
        im.save(f'{E}/review_v2/sheet_{s//30+1:02d}.jpg',quality=85)
    print('sheets',(len(ids)+29)//30)
if __name__=='__main__':
    {'times':times,'mix':mix,'sheets':sheets}[sys.argv[1]]()
