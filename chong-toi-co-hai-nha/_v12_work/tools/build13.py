import subprocess, numpy as np, os, sys, json, time
NF=41289; W,H=1280,720; YS=W*H; CS=YS//4; FS=YS+2*CS
BASE=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha')
V=BASE+'/phim/full/Chong_toi_co_hai_nha_FULL_V11.mp4'
D=os.path.expanduser('~/mnt/Downloads/')
W12=BASE+'/_v12_work/'; OUT=W12+'seg13/'; TOOLS=W12+'tools/'
X264=['-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-profile:v','high','-level','3.1','-g','250']
pts=np.load('/tmp/ct/v11pts.npy')
def t_of(k):
    if k<=1: return 0
    if k<=16141: return k-1
    if k<=29225: return k-2
    return k-3
DUPS={1,16142,29226}
old_plan=json.load(open(W12+'plan.json'))
new_plan=json.load(open(TOOLS+'plan13_new.json'))
def segments(plan):
    pr=sorted([(p['a'],p['b']) for p in plan]); merged=[]
    for a,b in pr:
        if merged and a<=merged[-1][1]+1: merged[-1][1]=max(merged[-1][1],b)
        else: merged.append([a,b])
    segs=[]; cur=0
    def add_plain(a,b):
        s=a
        for d in sorted(DUPS):
            if a<=d<=b:
                if s<=d-1: segs.append(('plain',s,d-1))
                segs.append(('dup',d,d)); s=d+1
        if s<=b: segs.append(('plain',s,b))
    for a,b in merged:
        if cur<a: add_plain(cur,a-1)
        segs.append(('patch',a,b)); cur=b+1
    if cur<NF: add_plain(cur,NF-1)
    S2=[]
    for k,a,b in segs:
        if k=='plain':
            while b-a+1>6000: S2.append((k,a,a+5999)); a+=6000
        S2.append((k,a,b))
    return S2
old_segs=segments(old_plan)
oldfile={}
for i,s in enumerate(old_segs):
    oldfile[s]=W12+('seg4/p06.mp4' if i==5 else f'seg3/q{i:03d}.mp4')
plan=old_plan+new_plan
segs=segments(plan)
def segpath(i):
    s=segs[i]
    if s in oldfile: return oldfile[s]
    return OUT+f'r_{s[0]}_{s[1]}_{s[2]}.mp4'
def split(buf):
    y=np.frombuffer(buf,np.uint8,YS,0).reshape(H,W); u=np.frombuffer(buf,np.uint8,CS,YS).reshape(H//2,W//2); v=np.frombuffer(buf,np.uint8,CS,YS+CS).reshape(H//2,W//2)
    return [y,u,v]
def flip(fr): return [p[:, ::-1] for p in fr]
def dec_clip(path, idxs):
    need=max(idxs)+1
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-frames:v',str(need),'-vsync','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],capture_output=True).stdout
    n=len(raw)//FS; assert n>=need,(path,n,need)
    return {i:split(raw[i*FS:(i+1)*FS]) for i in set(idxs)}
def blend(x,y,al):  # al*x+(1-al)*y per plane
    return [np.clip(np.round(al*a.astype(np.float32)+(1-al)*b.astype(np.float32)),0,255).astype(np.uint8) for a,b in zip(x,y)]
def run(i):
    kind,a,b=segs[i]; out=segpath(i)
    if segs[i] in oldfile: return ('reuse',out)
    if os.path.exists(out): return ('done',out)
    t=time.time(); tmp=out+'.part.mp4'; n=b-a+1
    if kind in ('plain','dup'):
        j0=t_of(a); ss=pts[j0]-0.002
        if kind=='dup': n=1
        cmd=['ffmpeg','-v','error','-y','-ss',f'{max(0,ss):.5f}','-i',V,'-frames:v',str(n),'-an','-vf','setpts=N/24/TB','-vsync','passthrough','-r','24']+X264+[tmp]
        subprocess.run(cmd,check=True)
    else:
        ps=[p for p in plan if p['a']>=a and p['b']<=b]
        j0=t_of(a-1) if a>0 else 0; nread=n+(1 if a>0 else 0)
        dec=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,pts[j0]-0.002):.5f}','-i',V,'-frames:v',str(nread),'-vsync','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
        enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','24','-i','-']+X264+[tmp],stdin=subprocess.PIPE)
        prev=split(dec.stdout.read(FS)) if a>0 else None
        cache={}
        for p in ps:
            if p['kind'] in ('src','srcblend'): cache[id(p)]=dec_clip(D+p['file'],p['map'])
        for k in range(n):
            f=a+k; cur=split(dec.stdout.read(FS)); o=cur
            for p in ps:
                if p['a']<=f<=p['b']:
                    j=f-p['a']
                    if p['kind']=='hflip': o=flip(cur)
                    elif p['kind']=='dup': o=prev
                    elif p['kind']=='src': o=cache[id(p)][p['map'][j]]
                    elif p['kind']=='srcblend': o=blend(cache[id(p)][p['map'][j]],cur,p['alpha'][j])
            enc.stdin.write(b''.join(np.ascontiguousarray(x).tobytes() for x in o))
            prev=cur
        enc.stdin.close(); enc.wait(); dec.wait()
    os.rename(tmp,out)
    nf=subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    return (f'built n={n} got={nf} {time.time()-t:.0f}s',out)
if __name__=='__main__':
    if sys.argv[1]=='list':
        for i,s in enumerate(segs): print(i,s,'REUSE' if s in oldfile else ('OK' if os.path.exists(segpath(i)) else 'TODO'))
    elif sys.argv[1]=='build':
        budget=float(sys.argv[2]); t0=time.time()
        only=set(int(x) for x in sys.argv[3].split(',')) if len(sys.argv)>3 else None
        for i in range(len(segs)):
            if only is not None and i not in only: continue
            k,a,b=segs[i]
            if segs[i] in oldfile or os.path.exists(segpath(i)): continue
            est=(b-a+1)/80.0+3 if k=='plain' else (b-a+1)/40.0+5
            if time.time()-t0+est>budget: print('stop before',i,segs[i]); break
            print(i,segs[i],run(i)[0],flush=True)
    elif sys.argv[1]=='concat':
        lines=[]
        for i,s in enumerate(segs):
            p=segpath(i); assert os.path.exists(p),p; lines.append(f"file '{p}'")
        open(OUT+'list.txt','w').write('\n'.join(lines)+'\n'); print(len(lines),'segments')
