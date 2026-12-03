import json,subprocess,numpy as np,os,sys
W=os.path.expanduser('~/work/ttvg'); F=os.path.expanduser('~/mnt/TikTokSeries/tong-tai-vi-gai-mat-trang/output_videos/tong-tai-vi-gai-mat-trang_FULL_DIEN_ANH.mp4')
d=json.load(open(W+'/plan.json')); c=json.load(open(W+'/cmds.json'))
D=[int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',x[-1]]))/24 for x in c]
st=[sum(D[:i]) for i in range(len(D))]
def frames(f,ss,n):
    b=subprocess.check_output(['ffmpeg','-v','error','-ss','%.4f'%ss,'-i',f,'-frames:v',str(n),'-vf','crop=iw*0.8:ih*0.6,scale=96:40,format=gray','-f','rawvideo','-'])
    return np.frombuffer(b,np.uint8).reshape(-1,96*40).astype(float)
def pcm(f,ss,t):
    b=subprocess.check_output(['ffmpeg','-v','error','-ss','%.4f'%ss,'-t',str(t),'-i',f,'-vn','-ac','1','-ar','8000','-f','s16le','-'])
    return np.frombuffer(b,np.int16).astype(float)
a,b=int(sys.argv[1]),int(sys.argv[2]); out=[]
for i in range(a,min(b,len(d['plan']))):
    p=d['plan'][i]
    if not p['src'] or p['clip'].startswith('X'): continue
    t=3.0
    ref=frames(p['src'],t,1)[0]; win=frames(F,st[i]+t-0.25,13)   # ±6 frames
    z=lambda v:(v-v.mean())/(v.std()+1e-6); err=[-np.mean(z(w)*z(ref)) for w in win]; voff=(int(np.argmin(err))-6)/24
    r=pcm(p['src'],t,3); s=pcm(F,st[i]+t-0.5,4); cc=np.correlate(s,r,'valid'); aoff=np.argmax(cc)/8000-0.5
    out.append((p['clip'],round(voff,3),round(aoff,3),round(-min(err),3)))
for o in out: print(*o)
