#!/usr/bin/env python3
"""Dựng v2: chuyển cảnh, cân âm, mốc thời gian, nhá hàng, phụ đề.
python3 render2.py review|final [parts]"""
import os,sys,json,re,subprocess,time
sys.argv_saved=sys.argv; sys.argv=['x']
exec(open(os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong/_tools/build_film.py')).read().split("if __name__")[0])
sys.argv=sys.argv_saved
GAIN=json.load(open(f'{R}/film/_run/gains.json'))
LC=json.load(open(f'{R}/film/_run/line_changes.json'))
D=0.5
DIS={'01-03','01-04','01-10','02-04','03-04','03-07','04-13','05-08','05-11','06-05','06-08','08-06','08-09','11-09','14-08','17-03','17-12','18-04','18-10','19-12','20-10'}  # dissolve AFTER this shot
SPECIAL={'20-07':('fadeblack',1.2)}
DIP_END={'08','11','12','15','18'}; DIP_START={'01','09','12','13','16','19'}
SUPERS={'02-05':[('Đêm hôm trước',0.3,3.0,52,'h*0.80')],'14-09':[('Tối hôm ấy',0.3,3.0,52,'h*0.80')],'18-11':[('Mấy hôm sau',0.3,3.0,52,'h*0.80')],'20-08':[('Một năm sau',0.4,3.6,52,'h*0.80')]}
def line_of(i):
    if i in LC and 'line' in LC[i]:
        t=LC[i]['line']; 
        if t.startswith('('): return None,None
    else: t=None
    p=f"{R}/flow/p{i[:2]}/{i}.txt"; s=open(p).read()
    m=re.search(r'^- ([\d.]+)s–([\d.]+)s, [^\n]*?\): (.+)$',s,re.M)
    if not m: return None,None
    w=tuple(LC[i]['win']) if i in LC and 'win' in LC[i] else (float(m.group(1)),float(m.group(2)))
    return (t or m.group(3).strip()), w
def teaser():
    o=f'{S}/00-teaser.mp4'
    if os.path.exists(o) and os.path.getsize(o)>1000: return o
    segs=[('12-07',0.8,3.0),('09-05',0.6,2.6),('17-14',0.6,2.6),('16-12',0.5,3.7)]
    ins=[]; fc=[]
    for k,(i,a,b) in enumerate(segs):
        ins+=['-i',f'{S}/{i}.mp4']
        fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS[v{k}];[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,volume=0.22[a{k}]")
    ins+=['-i',f'{S}/18-13.mp4']; n=len(segs)
    tot=sum(b-a for _,a,b in segs)
    fc.append(''.join(f'[v{k}][a{k}]' for k in range(n))+f"concat=n={n}:v=1:a=1[vc][ac]")
    fc.append(f"[{n}:a]atrim=0.2:3.4,asetpts=PTS-STARTPTS,volume=1.6,adelay=5600|5600[vo]")
    fc.append(f"[ac][vo]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={tot-0.5:.2f}:d=0.5[ao]")
    fc.append(f"[vc]fade=t=in:d=0.3,fade=t=out:st={tot-0.5:.2f}:d=0.5,format=yuv420p[vo2]")
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vo2]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','-ar','48000',o])
    return o
INS_BEFORE={}  # bỏ nhá hàng + title: vào thẳng phim (28/11)
def esc(s): return s.replace("'", "’").replace(':','\\:')
def render2(mode='review',parts=None,budget=165):
    T0=time.time(); od=f'{B}/{mode}2'; os.makedirs(od,exist_ok=True)
    P=sorted({m['id'][:2] for m in man})
    for p in (parts or P):
        if time.time()-T0>budget: log(mode,'budget hit at',p); return False
        sh=[m for m in man if m['id'][:2]==p]
        ORD=json.load(open(f'{R}/film/_run/order.json')) if os.path.exists(f'{R}/film/_run/order.json') else {}
        if p in ORD: pos={k:n for n,k in enumerate(ORD[p])}; sh=sorted(sh,key=lambda m:pos.get(m['id'],999))
        items=[]  # (file, id or None)
        for m in sh:
            for fn in INS_BEFORE.get(m['id'],[]): items.append((fn(),None))
            items.append((f"{S}/{m['id']}.mp4",m['id']))
        out=f'{od}/part_{p}.mov'
        key='v5|'+mode+'|'+'|'.join(f"{os.path.basename(f)}:{os.path.getmtime(f):.0f}:{GAIN.get(i,0)}" for f,i in items)
        if os.path.exists(out) and os.path.exists(out+'.key') and open(out+'.key').read()==key: continue
        # gain-applied shots (video copy)
        GD=f'{B}/g'; os.makedirs(GD,exist_ok=True)
        files=[]
        for f,i in items:
            if not i: files.append(f); continue
            g=GAIN.get(i,0); o=f'{GD}/{i}.mov'; k2=f"pcm|{os.path.getmtime(f):.0f}|{g}"
            if not (os.path.exists(o) and os.path.exists(o+'.key') and open(o+'.key').read()==k2):
                nf=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
                vd=nf/24
                subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-map','0:v','-map','0:a','-c:v','copy','-af',f'volume={g}dB,apad=whole_dur={vd:.6f},atrim=duration={vd:.6f}','-c:a','pcm_s16le','-ar','48000','-ac','2',o]); open(o+'.key','w').write(k2)
            files.append(o)
        durs=[int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',x],capture_output=True,text=True).stdout.strip())/24 for x in files]
        # segments split at transitions
        segs=[[0]]; trs=[]
        for k in range(1,len(items)):
            prev_id=items[k-1][1]; tr=SPECIAL.get(prev_id) or (('fade',D) if prev_id in DIS else None)
            if tr: segs.append([k]); trs.append(tr)
            else: segs[-1].append(k)
        segf=[]
        for j,sg in enumerate(segs):
            lst=f'{od}/seg_{p}_{j}.txt'; open(lst,'w').write(''.join(f"file '{files[k]}'\n" for k in sg))
            o=f'{od}/seg_{p}_{j}.mov'
            subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',o]); segf.append(o)
        sd=[sum(durs[k] for k in sg) for sg in segs]
        ins=[]; fc=[]
        for j,o in enumerate(segf):
            ins+=['-i',o]; fc.append(f"[{j}:v]fps=24,format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[v{j}];[{j}:a]asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[a{j}]")
        acc_v,acc_a='v0','a0'; L=sd[0]; segstart=[0.0]
        for j in range(1,len(segf)):
            t,dd=trs[j-1]
            fc.append(f"[{acc_v}][v{j}]xfade=transition={t}:duration={dd}:offset={L-dd:.3f}[cv{j}];[{acc_a}][a{j}]acrossfade=d={dd}[ca{j}]")
            segstart.append(L-dd); L=L-dd+sd[j]; acc_v,acc_a=f'cv{j}',f'ca{j}'
        starts=[0.0]*len(items)
        for j,sg in enumerate(segs):
            t=segstart[j]
            for k in sg: starts[k]=t; t+=durs[k]
        vf=[]; srt=[]; sub=[]
        for k,(f,i) in enumerate(items):
            if not i: continue
            t=starts[k]
            for (txt,a,b,sz,y) in SUPERS.get(i,[]): vf.append(dt(txt,t+a,t+b,sz,y))
            srt.append(f"{len(srt)+1}\n{tc(t)} --> {tc(t+durs[k]-0.05)}\n{i}\n")
            ln,win=line_of(i)
            if ln: sub.append(f"{len(sub)+1}\n{tc(t+max(0,win[0]-0.1))} --> {tc(t+min(durs[k]-0.1,win[1]+0.6))}\n{ln}\n")
        open(f'{od}/ids_{p}.srt','w').write('\n'.join(srt)); open(f'{od}/sub_{p}.srt','w').write('\n'.join(sub))
        if mode=='review':
            vf.append(f"subtitles={od}/ids_{p}.srt:force_style='FontName=DejaVu Sans,FontSize=11,PrimaryColour=&H0000FFFF,BorderStyle=3,OutlineColour=&H80000000,Alignment=1,MarginL=12,MarginV=10'")
            vf.append(f"subtitles={od}/sub_{p}.srt:force_style='FontName=DejaVu Sans,FontSize=17,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=1.6,Shadow=0,Alignment=2,MarginV=34'")
        if p in DIP_START: vf.append('fade=t=in:d=0.4')
        if p in DIP_END: vf.append(f'fade=t=out:st={L-0.4:.3f}:d=0.4')
        if p=='20': vf.append(f'fade=t=out:st={L-1.8:.3f}:d=1.8')
        af=['loudnorm=I=-18:TP=-1.5:LRA=11','aresample=48000','aformat=sample_fmts=fltp:channel_layouts=stereo']
        if p=='20': af.append(f'afade=t=out:st={L-1.8:.3f}:d=1.8')
        if p in DIP_END: af.append(f'afade=t=out:st={L-0.4:.3f}:d=0.4')
        if p in DIP_START: af.append('afade=t=in:d=0.4')
        Lf=round(L*24)/24
        vf+=['format=yuv420p','tpad=stop_mode=clone:stop_duration=1',f'trim=duration={Lf:.6f}','setpts=PTS-STARTPTS']
        af+=[f'apad=whole_dur={Lf:.6f}',f'atrim=duration={Lf:.6f}','asetpts=PTS-STARTPTS']
        fc.append(f"[{acc_v}]{','.join(vf)}[vout];[{acc_a}]{','.join(af)}[aout]")
        cmd=['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-c:v','libx264','-preset','veryfast' if mode=='review' else 'faster','-crf','20' if mode=='review' else '18','-pix_fmt','yuv420p','-profile:v','high','-r','24','-c:a','pcm_s16le','-ar','48000',out]
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode: log('ERR2 part',p,r.stderr[-600:]); continue
        open(out+'.key','w').write(key); log(mode+'2','part',p,'ok',round(L,1))
    fl=[f'{od}/part_{p}.mov' for p in P if os.path.exists(f'{od}/part_{p}.mov') and os.path.getsize(f'{od}/part_{p}.mov')>1000]
    open(f'{od}/join.txt','w').write(''.join(f"file '{x}'\n" for x in fl))
    name='NDB_review_v2_1080p.mp4' if mode=='review' else 'Nguoi-Dan-Ba-Ganh-Ca-Nha-Chong_1080p.mp4'
    r=subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{od}/join.txt','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'{E}/{name}'],capture_output=True,text=True)
    log(mode+'2','joined',len(fl),r.returncode,r.stderr[-200:]); return True
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'review'
    render2(m, sys.argv[2].split(',') if len(sys.argv)>2 else None)
