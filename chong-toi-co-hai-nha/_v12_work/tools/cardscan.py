import sys, subprocess, numpy as np, os
V=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V12.mp4')
name=sys.argv[1]; ref=int(sys.argv[2]); x0,y0,x1,y1=map(int,sys.argv[3:7]); fa,fb=int(sys.argv[7]),int(sys.argv[8])
x0-=x0%2; y0-=y0%2; W,H=(x1-x0)//2*2,(y1-y0)//2*2
def dec(f0,n):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{f0/24-0.01:.4f}','-i',V,'-frames:v',str(n),'-vf',f'crop={W}:{H}:{x0}:{y0}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W)
R=dec(ref,1)[0].astype(np.int16)
mask=R>200
X=dec(fa,fb-fa+1).astype(np.int16)
sc=[(fa+i, float((x[mask]>170).mean()), float(np.abs(x-R)[~mask].mean())) for i,x in enumerate(X)]
print(name,'mask px',int(mask.sum()))
on=[f for f,a,b in sc if a>0.85 and b<30]
runs=[];
for f in on:
    if runs and f==runs[-1][1]+1: runs[-1][1]=f
    else: runs.append([f,f])
print('runs',runs)
print('on frames:', (on[0],on[-1],len(on)) if on else None)
for f,a,b in sc:
    if f in (on[0]-3,on[0]-2,on[0]-1,on[0],on[0]+1,on[-1]-1,on[-1],on[-1]+1,on[-1]+2,on[-1]+3) if on else False: print(f,round(a,3),round(b,1))
