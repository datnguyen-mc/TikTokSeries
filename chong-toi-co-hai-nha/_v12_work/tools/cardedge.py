import sys, subprocess, numpy as np, os
V=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V12.mp4')
def dec(f0,n,x0,y0,W,H):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{f0/24-0.01:.4f}','-i',V,'-frames:v',str(n),'-vf',f'crop={W}:{H}:{x0}:{y0}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W)
for spec in sys.argv[1:]:
    name,ref,x0,y0,x1,y1,a,b=spec.split(','); ref,x0,y0,x1,y1,a,b=map(int,(ref,x0,y0,x1,y1,a,b))
    x0-=x0%2;y0-=y0%2;W=(x1-x0)//2*2;H=(y1-y0)//2*2
    R=dec(ref,1,x0,y0,W,H)[0].astype(int); m=R>200
    out=[]
    for f0 in (a-6,b-5):
        X=dec(f0,12,x0,y0,W,H).astype(int)
        out.append(' '.join(f'{f0+i}:{(x[m]>170).mean():.2f}' for i,x in enumerate(X)))
    print(name,'|',out[0],'||',out[1])
