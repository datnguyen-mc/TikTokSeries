#!/usr/bin/env python3
"""Assemble the film from shots.json.
step 'norm'  : normalize each available clip -> film/_norm/<id>.mp4 (1280x720, 24fps, AAC 48k stereo, micro audio fades). Resumable; --budget seconds.
step 'cut'   : concat normalized clips in script order -> film/<OUT>_raw.mp4, then loudnorm -> film/<OUT>.mp4; writes film/EDL.csv
step 'status': print availability per scene
"""
import json,os,subprocess,sys,time,csv
P=os.path.expanduser('~/mnt/TikTokSeries/cuon-sach-trao-tay'); os.chdir(P)
SH=json.load(open('film/shots.json'))
def src(s):
    if s.get('existing'): return 'output_videos/'+s['existing']
    return f"film/clips/{s['id']}.mp4"
def dur(p):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip()
    return float(r or 0)
step=sys.argv[1]; budget=float(sys.argv[2]) if len(sys.argv)>2 else 150
os.makedirs('film/_norm',exist_ok=True)
if step=='status':
    sc={}
    for s in SH:
        a=sc.setdefault(s['scene'],[0,0,[]]); a[1]+=1
        if os.path.exists(src(s)): a[0]+=1
        else: a[2].append(s['id'])
    for k in sorted(sc): print(k, f"{sc[k][0]}/{sc[k][1]}", 'missing:',' '.join(sc[k][2]))
elif step=='norm':
    t0=time.time(); done=0
    for s in SH:
        if time.time()-t0>budget: break
        i=src(s); o=f"film/_norm/{s['id']}.mp4"
        if not os.path.exists(i) or os.path.exists(o): continue
        d=dur(i)
        af=f"aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.06):.3f}:d=0.06"
        cmd=['ffmpeg','-v','error','-y','-i',i,'-vf','scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=24,format=yuv420p,setsar=1',
             '-af',af,'-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',o+'.tmp.mp4']
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode==0: os.rename(o+'.tmp.mp4',o); done+=1
        else: print('FAIL',s['id'],r.stderr[-300:])
    left=sum(1 for s in SH if os.path.exists(src(s)) and not os.path.exists(f"film/_norm/{s['id']}.mp4"))
    print('normalized',done,'left',left)
elif step=='cut':
    out=sys.argv[3] if len(sys.argv)>3 else 'CUON_SACH_TRAO_TAY'
    lst=[];edl=[];t=0.0;miss=[]
    for s in SH:
        o=f"film/_norm/{s['id']}.mp4"
        if not os.path.exists(o): miss.append(s['id']); continue
        d=dur(o); lst.append(f"file '{os.path.abspath(o)}'"); edl.append([s['id'],s['scene'],s['name'],f"{t:.2f}",f"{d:.2f}"]); t+=d
    open('film/_norm/list.txt','w').write('\n'.join(lst)+'\n')
    raw=f'/tmp/{out}_raw.mp4'
    r=subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','film/_norm/list.txt','-c','copy','-movflags','+faststart',raw],capture_output=True,text=True)
    if r.returncode: print(r.stderr[-500:]); sys.exit(1)
    r=subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'film/{out}.mp4'],capture_output=True,text=True)
    if r.returncode: print(r.stderr[-500:]); sys.exit(1)
    os.remove(raw)
    with open('film/EDL.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['shot','scene','name','start_s','dur_s']); w.writerows(edl)
    print(f"OK film/{out}.mp4  shots={len(edl)}  duration={t/60:.0f}:{t%60:04.1f}  missing={len(miss)}")
