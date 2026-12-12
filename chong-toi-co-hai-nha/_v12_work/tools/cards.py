import numpy as np, subprocess, os, sys, time
V=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V12.mp4')
a=int(sys.argv[1]); b=int(sys.argv[2]); W,H=320,180
p=subprocess.Popen(['ffmpeg','-v','error']+(['-ss',f'{a/24-0.01:.4f}'] if a>0 else [])+['-i',V,'-frames:v',str(b-a),'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
FS=W*H; feats=[]; t=time.time()
# grid: 16 cols x 9 rows of 20x20 cells
while True:
    buf=p.stdout.read(FS)
    if len(buf)<FS: break
    g=np.frombuffer(buf,np.uint8).reshape(H,W).astype(np.int16)
    dark=(g<55).reshape(9,20,16,20).mean(axis=(1,3))
    bright=(g>200).reshape(9,20,16,20).mean(axis=(1,3))
    gx=np.abs(np.diff(g,axis=1)); gx=np.pad(gx,((0,0),(0,1)))
    edge=(gx>60).reshape(9,20,16,20).mean(axis=(1,3))
    feats.append(np.stack([dark,bright,edge]).astype(np.float16))
p.wait()
F=np.array(feats); np.save(f'/tmp/ct/cards_{a}_{b}.npy',F); print(a,b,F.shape,round(time.time()-t,1))
