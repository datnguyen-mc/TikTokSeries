import numpy as np, subprocess, os, sys, time
V=os.path.expanduser(sys.argv[3] if len(sys.argv)>3 else '~/mnt/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V12.mp4')
OUTF=sys.argv[4] if len(sys.argv)>4 else '/tmp/ct/v12.rgb'
N=int(sys.argv[5]) if len(sys.argv)>5 else 41289
B=np.memmap(OUTF,dtype=np.uint8,mode='w+' if not os.path.exists(OUTF) else 'r+',shape=(N,54,96,3))
a=int(sys.argv[1]); b=min(N,int(sys.argv[2])); n=b-a; t=time.time()
p=subprocess.Popen(['ffmpeg','-v','error']+(['-ss',f'{a/24-0.01:.5f}'] if a>0 else [])+['-i',V,'-frames:v',str(n),'-vf','scale=96:54:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
FS=54*96*3; i=0
while i<n:
    buf=p.stdout.read(FS)
    if len(buf)<FS: break
    B[a+i]=np.frombuffer(buf,np.uint8).reshape(54,96,3); i+=1
p.wait(); B.flush(); print(a,b,'got',i,round(time.time()-t,1))
