import subprocess, numpy as np, os, sys, json, time
H,W=720,1280; FS=H*W*3; NF=41289
BASE=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha')
V=BASE+'/phim/full/Chong_toi_co_hai_nha_FULL_V11.mp4'
D=os.path.expanduser('~/mnt/Downloads/')
OUT=BASE+'/_v12_work/seg/'; os.makedirs(OUT,exist_ok=True)
E={'car':D+'Edit_reference_video_final_shot_e2c595a3.mp4','dino':D+'Hand_picks_up_dinosaur_toy_c7c29944.mp4',
   'sign':D+'Editing_reference_video_hands_si…_5b445139.mp4','s295':D+'Editing_reference_video_shot_c538504b.mp4'}
X264=['-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-profile:v','high','-level','3.1','-g','250']
plan=json.load(open('/tmp/ct/plan.json'))
# build segments
pr=sorted([(p['a'],p['b']) for p in plan])
merged=[]
for a,b in pr:
    if merged and a<=merged[-1][1]+1: merged[-1][1]=max(merged[-1][1],b)
    else: merged.append([a,b])
segs=[]; cur=0
for a,b in merged:
    while cur<a:
        e=min(a-1,cur+5999); segs.append(('plain',cur,e)); cur=e+1
    segs.append(('patch',a,b)); cur=b+1
while cur<NF:
    e=min(NF-1,cur+5999); segs.append(('plain',cur,e)); cur=e+1
def read_frames(path, start=0, n=None):
    cmd=['ffmpeg','-v','error']+(['-ss',f'{(start-0.5)/24:.5f}'] if start>0 else [])+['-i',path]+(['-frames:v',str(n)] if n else [])+['-f','rawvideo','-pix_fmt','rgb24','-']
    raw=subprocess.run(cmd,capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
def run_seg(i):
    kind,a,b=segs[i]; n=b-a+1; out=OUT+f's{i:03d}.mp4'
    if os.path.exists(out) and os.path.getsize(out)>1000: return f's{i} exists'
    t=time.time(); tmp=out+'.part.mp4'
    if kind=='plain':
        cmd=['ffmpeg','-v','error','-y']+(['-ss',f'{(a-0.5)/24:.5f}'] if a>0 else [])+['-i',V,'-frames:v',str(n),'-an']+X264+[tmp]
        subprocess.run(cmd,check=True)
    else:
        start=a-1 if a>0 else 0; nread=n+(1 if a>0 else 0)
        dec=subprocess.Popen(['ffmpeg','-v','error']+(['-ss',f'{(start-0.5)/24:.5f}'] if start>0 else [])+['-i',V,'-frames:v',str(nread),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        encp=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-']+X264+[tmp],stdin=subprocess.PIPE)
        prev=None
        if a>0: prev=np.frombuffer(dec.stdout.read(FS),np.uint8).reshape(H,W,3)
        ps=[p for p in plan if p['a']>=a and p['b']<=b]
        cache={}
        for k in range(n):
            f=a+k; cur=np.frombuffer(dec.stdout.read(FS),np.uint8).reshape(H,W,3); o=cur
            for p in ps:
                if p['a']<=f<=p['b']:
                    j=f-p['a']
                    if p['kind']=='src':
                        if p['e'] not in cache:
                            lo=min(p['map']); cache[p['e']]=(lo,read_frames(E[p['e']],0,max(p['map'])+1)[lo:].copy())
                        lo,arr=cache[p['e']]; o=arr[p['map'][j]-lo]
                    elif p['kind']=='hflip': o=cur[:,::-1]
                    elif p['kind']=='dup': o=prev
                    elif p['kind']=='blendfix':
                        if 'bd' not in cache:
                            ef=read_frames(E[p['e']],0,p['eframe']+1)[p['eframe']].astype(np.int16); of=read_frames(V,p['orig'],1)[0].astype(np.int16); cache['bd']=ef-of
                        al=p['alpha'][j]; o=np.clip(cur.astype(np.int16)+((1-al)*cache['bd']).astype(np.int16),0,255).astype(np.uint8)
                    elif p['kind']=='mirrorblend':
                        if 'md' not in cache:
                            A=read_frames(V,p['orig'],1)[0].astype(np.int16); cache['md']=A[:,::-1]-A
                        al=p['alpha'][j]; o=np.clip(cur.astype(np.int16)+((1-al)*cache['md']).astype(np.int16),0,255).astype(np.uint8)
            encp.stdin.write(np.ascontiguousarray(o).tobytes())
            prev=cur
        encp.stdin.close(); encp.wait(); dec.wait()
    os.rename(tmp,out)
    nf=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip() or 0)
    return f's{i} {kind} {a}-{b} n={n} got={nf} {time.time()-t:.0f}s'
if __name__=='__main__':
    if sys.argv[1]=='list':
        for i,s in enumerate(segs): print(i,s)
    else:
        budget=float(sys.argv[2]) if len(sys.argv)>2 else 150
        t0=time.time()
        for i in range(len(segs)):
            out=OUT+f's{i:03d}.mp4'
            if os.path.exists(out): continue
            kind,a,b=segs[i]; est=(b-a+1)/95.0 if kind=='plain' else (b-a+1)/30.0+10
            if time.time()-t0+est>budget: print('stop before',i); break
            print(run_seg(i),flush=True)
