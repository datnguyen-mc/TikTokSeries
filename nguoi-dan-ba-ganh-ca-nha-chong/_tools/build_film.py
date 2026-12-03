#!/usr/bin/env python3
"""Dựng phim: python3 build_film.py norm|concat|review|all
norm   : chuẩn hoá từng shot -> film/_build/s/<id>.mp4 (1080p24, crop/delogo theo film/_run/fix.json)
concat : ghép -> film/_build/full_raw.mp4 (+ shots.srt mốc shot)
review : bản review 1080p có mã shot góc dưới + tiêu đề -> film/export/NDB_review_1080p.mp4
"""
import os,sys,json,subprocess,glob
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong')
B=f'{R}/film/_build'; S=f'{B}/s'; E=f'{R}/film/export'
for d in (B,S,E): os.makedirs(d,exist_ok=True)
man=json.load(open(f'{R}/flow/manifest.json'))
fixf=f'{R}/film/_run/fix.json'; FIX=json.load(open(fixf)) if os.path.exists(fixf) else {}
trimf=f'{R}/film/_run/trim.json'; TRIM=json.load(open(trimf)) if os.path.exists(trimf) else {}
takef=f'{R}/film/_run/takes_choice.json'; TAKE=json.load(open(takef)) if os.path.exists(takef) else {}
LOG=open(f'{B}/build.log','a')
def log(*a):
    s=' '.join(str(x) for x in a); print(s); LOG.write(s+'\n'); LOG.flush()
def src(i): return f'{R}/film/'+TAKE[i] if i in TAKE else f'{R}/film/clips/{i}.mp4'
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout or 0)
BARF=f'{R}/film/_run/bars.json'
def bars(p):
    BC=json.load(open(BARF)) if os.path.exists(BARF) else {}
    key=f"{os.path.basename(p)}:{os.path.getsize(p)}"
    if key not in BC:
        r=subprocess.run(['ffmpeg','-i',p,'-vf','select=not(mod(n\\,5)),cropdetect=limit=24:round=2:reset=0','-f','null','-'],capture_output=True,text=True).stderr
        import re
        m=re.findall(r'crop=(\d+):(\d+):(\d+):(\d+)',r)
        BC[key]=[int(x) for x in m[-1]] if m else [1280,720,0,0]
        json.dump(BC,open(BARF,'w'))
    w,h,x,y=BC[key]; bot=720-h-y
    if h<716 and y<=80 and bot<=80 and (y>=4 or bot>=4):
        if max(y,bot)>30: y+=4; h-=8   # letterbox thật: chừa 4px an toàn
        w2=int(h*16/9)//2*2; return f'crop={w2}:{h}:{(1280-w2)//2}:{y}'
    return ''
JCF=f'{R}/film/_run/jcut.json'; JC=json.load(open(JCF)) if os.path.exists(JCF) else {}
HEADF=f'{R}/film/_run/head.json'; HEAD=json.load(open(HEADF)) if os.path.exists(HEADF) else {}
def norm(force=False,budget=150):
    import time; T0=time.time(); n=0
    for m in man:
        if time.time()-T0>budget: log('norm: budget hit, run again'); break
        i=m['id']; p=src(i); o=f'{S}/{i}.mp4'
        if not os.path.exists(p): log('MISSING',i); continue
        bc=bars(p)
        hd=HEAD.get(i,0)
        jc=JC.get(i)
        key=f"{os.path.getsize(p)}|{FIX.get(i,'')}|{bc}|{TRIM.get(i,'')}"+(f"|h{hd}" if hd else '')+(f"|jc2{jc[0]}:{jc[1]}:{os.path.getsize(src(jc[0]))}" if jc else '')
        stamp=o+'.key'
        if not force and os.path.exists(o) and os.path.exists(stamp) and open(stamp).read()==key: continue
        vf=[bc] if bc else []
        fx=FIX.get(i,'')
        if fx: vf.append(fx)
        vf+=['scale=1920:1080:flags=lanczos','setsar=1','fps=24','format=yuv420p']
        d=min(dur(p),m['dur']+0.05)
        if i in TRIM: d=min(d,TRIM[i])
        d=d-hd
        cmd=['ffmpeg','-v','error','-y']+(['-ss',f'{hd:.3f}'] if hd else [])+['-i',p,'-t',f'{d:.3f}','-vf',','.join(vf),
             '-af',f'aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.015,afade=t=out:st={max(0,d-0.03):.3f}:d=0.03',
             '-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','-ar','48000',o]
        if jc:  # J-cut: tiếng đầu shot sau vào sớm trên hình cuối shot này
            nx,h=jc; ms=int((d-h)*1000)
            cmd=['ffmpeg','-v','error','-y','-i',p,'-t',f'{h:.3f}','-i',src(nx),'-t',f'{d:.3f}','-filter_complex',
                 f"[0:v]{','.join(vf)}[v];[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.015,afade=t=out:st={d-h:.3f}:d=0.15[a0];"
                 f"[1:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.08,adelay={ms}|{ms}[a1];[a0][a1]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={d:.3f},atrim=duration={d:.3f},afade=t=out:st={max(0,d-0.03):.3f}:d=0.03[a]",
                 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','-ar','48000',o]
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode: log('ERR',i,r.stderr[-300:]); continue
        open(stamp,'w').write(key); n+=1
    log('norm done, encoded',n)
def tc(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}'
def concat():
    lst=[]; srt=[]; t=0; k=1; parts={}
    for m in man:
        o=f'{S}/{m["id"]}.mp4'
        if not os.path.exists(o): continue
        d=dur(o); lst.append(f"file '{o}'")
        srt.append(f"{k}\n{tc(t)} --> {tc(t+d)}\n{m['id']}\n"); k+=1
        parts.setdefault(m['id'][:2],t); t+=d
    open(f'{B}/list.txt','w').write('\n'.join(lst)+'\n')
    open(f'{B}/shots.srt','w').write('\n'.join(srt))
    json.dump({'parts':parts,'total':t},open(f'{B}/timeline.json','w'),indent=1)
    r=subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{B}/list.txt','-c','copy',f'{B}/full_raw.mp4'],capture_output=True,text=True)
    log('concat',r.returncode,r.stderr[-300:],'total',round(t,1))
FONT='/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
TITLES={'20-08':[('Một năm sau',0.2,3.4,52,'h*0.80')]}
def dt(s,t0,t1,size,y,fade=0.8):
    a=f"if(lt(t,{t0:.2f}+{fade}),(t-{t0:.2f})/{fade},if(gt(t,{t1:.2f}-{fade}),({t1:.2f}-t)/{fade},1))"
    return f"drawtext=fontfile={FONT}:text='{s}':fontsize={size}:fontcolor=white:x=(w-text_w)/2:y={y}:shadowcolor=black@0.7:shadowx=2:shadowy=2:alpha='{a}':enable='between(t,{t0:.2f},{t1:.2f})'"
def titlecard():
    o=f'{S}/00-title.mp4'
    if os.path.exists(o) and os.path.getsize(o)>1000: return o
    vf=','.join([dt('NGƯỜI ĐÀN BÀ',0.4,4.3,72,'h*0.42-50',0.9),dt('GÁNH CẢ NHÀ CHỒNG',0.8,4.3,72,'h*0.42+50',0.9),'format=yuv420p'])
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','color=c=black:s=1920x1080:r=24:d=4.8','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','4.8','-vf',vf,
        '-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','-ar','48000',o])
    return o
INSERT_AFTER={'01-03':titlecard}
def render(mode='review',parts=None,budget=165):
    import time; T0=time.time()
    od=f'{B}/{mode}'; os.makedirs(od,exist_ok=True)
    P=sorted({m['id'][:2] for m in man})
    for p in (parts or P):
        if time.time()-T0>budget: log(mode,'budget hit at',p); return False
        sh=[m for m in man if m['id'][:2]==p and os.path.exists(f"{S}/{m['id']}.mp4")]
        out=f'{od}/part_{p}.mp4'; key='v2|'+'|'.join(f"{m['id']}:{os.path.getmtime(S+'/'+m['id']+'.mp4'):.0f}" for m in sh)
        if os.path.exists(out) and os.path.exists(out+'.key') and open(out+'.key').read()==key: continue
        files=[]; vf=[]; t=0; srt=[]
        for k,m in enumerate(sh):
            fp=f"{S}/{m['id']}.mp4"; d=dur(fp); files.append(fp)
            for (txt,a,b,sz,y) in TITLES.get(m['id'],[]): vf.append(dt(txt,t+a,t+b,sz,y))
            srt.append(f"{len(srt)+1}\n{tc(t)} --> {tc(t+d)}\n{m['id']}\n"); t+=d
            if m['id'] in INSERT_AFTER:
                tf=INSERT_AFTER[m['id']](); files.append(tf); t+=dur(tf)
        lst=f'{od}/list_{p}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in files))
        if mode=='review':
            open(f'{od}/ids_{p}.srt','w').write('\n'.join(srt))
            vf.append(f"subtitles={od}/ids_{p}.srt:force_style='FontName=DejaVu Sans,FontSize=11,PrimaryColour=&H0000FFFF,BorderStyle=3,OutlineColour=&H80000000,Alignment=1,MarginL=12,MarginV=10'")
        if not vf: vf=['null']
        cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vf',','.join(vf),'-af','loudnorm=I=-18:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo',
             '-c:v','libx264','-preset','veryfast' if mode=='review' else 'medium','-crf','20' if mode=='review' else '18','-r','24','-c:a','aac','-b:a','192k','-ar','48000',out]
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode: log('ERR part',p,r.stderr[-400:]); continue
        open(out+'.key','w').write(key); log(mode,'part',p,'ok',round(t,1),'s')
    # join
    fl=[f'{od}/part_{p}.mp4' for p in P if os.path.exists(f'{od}/part_{p}.mp4') and os.path.getsize(f'{od}/part_{p}.mp4')>1000]
    open(f'{od}/join.txt','w').write(''.join(f"file '{x}'\n" for x in fl))
    name='NDB_review_1080p.mp4' if mode=='review' else 'Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_1080p.mp4'
    r=subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{od}/join.txt','-c','copy','-movflags','+faststart',f'{E}/{name}'],capture_output=True,text=True)
    log(mode,'joined',len(fl),'parts',r.returncode,r.stderr[-200:]); return True
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'norm'
    if a=='norm': norm('force' in sys.argv)
    if a=='concat': concat()
    if a in('review','final'): render(a, sys.argv[2].split(',') if len(sys.argv)>2 else None)
