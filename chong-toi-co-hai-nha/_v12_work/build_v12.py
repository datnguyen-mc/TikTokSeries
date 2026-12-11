import subprocess, numpy as np, os, sys, json, time
H,W=720,1280; FS=H*W*3
BASE=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha')
V=BASE+'/phim/full/Chong_toi_co_hai_nha_FULL_V11.mp4'
D=os.path.expanduser('~/mnt/Downloads/')
OUT=BASE+'/_v12_work/chunks/'
E={'car':D+'Edit_reference_video_final_shot_e2c595a3.mp4','dino':D+'Hand_picks_up_dinosaur_toy_c7c29944.mp4',
   'sign':D+'Editing_reference_video_hands_si…_5b445139.mp4','s295':D+'Editing_reference_video_shot_c538504b.mp4'}
def read_frames(path, start=0, n=None):
    cmd=['ffmpeg','-v','error']
    if start>0: cmd+=['-ss',f'{(start-0.5)/24:.5f}']
    cmd+=['-i',path]
    if n: cmd+=['-frames:v',str(n)]
    cmd+=['-f','rawvideo','-pix_fmt','rgb24','-']
    raw=subprocess.run(cmd,capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)
def vframe(f): return read_frames(V,f,1)[0]
plan=json.load(open('/tmp/ct/plan.json'))
CH=6000; NF=41289
def chunk_patches(c0,c1):
    return [p for p in plan if p['a']<c1 and p['b']>=c0]
def run_chunk(ci):
    c0=ci*CH; c1=min(NF,c0+CH); n=c1-c0; out=OUT+f'c{ci:02d}.mp4'
    enc=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-profile:v','high','-level','3.1','-g','250','-movflags','+faststart',out]
    ps=chunk_patches(c0,c1)
    t=time.time()
    if not ps:
        cmd=['ffmpeg','-v','error','-y']+(['-ss',f'{(c0-0.5)/24:.5f}'] if c0>0 else [])+['-i',V,'-frames:v',str(n),'-an','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-profile:v','high','-level','3.1','-g','250','-movflags','+faststart',out]
        subprocess.run(cmd,check=True); return f'c{ci} plain {n} {time.time()-t:.0f}s'
    # preload sources
    src={}
    for p in ps:
        if p['kind']=='src' and p['e'] not in src:
            lo=min(p['map']); hi=max(p['map'])
            arr=read_frames(E[p['e']],0,hi+1)[lo:hi+1]; src[p['e']]=(lo,arr)
    dec=subprocess.Popen(['ffmpeg','-v','error']+(['-ss',f'{(c0-0.5)/24:.5f}'] if c0>0 else [])+['-i',V,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    encp=subprocess.Popen(enc,stdin=subprocess.PIPE)
    prev=None; cnt=0; log=[]
    # precompute static deltas
    deltas={}
    for p in ps:
        if p['kind']=='blendfix':
            ef=read_frames(E[p['e']],0,p['eframe']+1)[p['eframe']].astype(np.int16); of=vframe(p['orig']).astype(np.int16)
            deltas[id(p)]=ef-of
        if p['kind']=='mirrorblend':
            A=vframe(p['orig']).astype(np.int16); deltas[id(p)]=A[:,::-1]-A
    for k in range(n):
        f=c0+k; buf=dec.stdout.read(FS)
        if len(buf)<FS: log.append(f'short at {f}'); break
        fr=np.frombuffer(buf,np.uint8).reshape(H,W,3)
        outf=fr
        for p in ps:
            if p['a']<=f<=p['b']:
                if p['kind']=='src':
                    lo,arr=src[p['e']]; outf=arr[p['map'][f-p['a']]-lo]
                elif p['kind']=='hflip': outf=fr[:,::-1]
                elif p['kind']=='dup': outf=prev
                elif p['kind'] in ('blendfix','mirrorblend'):
                    j=f-p['a']; al=p['alpha'][j]
                    outf=np.clip(fr.astype(np.int16)+((1-al)*deltas[id(p)]).astype(np.int16),0,255).astype(np.uint8)
                cnt+=1
        encp.stdin.write(np.ascontiguousarray(outf).tobytes()); prev=fr if outf is fr else outf
        if outf is not fr: prev=fr  # dup uses original previous frame
    encp.stdin.close(); encp.wait(); dec.wait()
    return f'c{ci} patched {n} frames, {cnt} replaced, {time.time()-t:.0f}s {log}'
if __name__=='__main__':
    for ci in map(int,sys.argv[1:]): print(run_chunk(ci),flush=True)
