import sys, subprocess, numpy as np, os
from PIL import Image, ImageDraw
V12=os.path.expanduser('~/mnt/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V12.mp4')
B=np.memmap('/tmp/ct/v12.rgb',dtype=np.uint8,mode='r',shape=(41289,54,96,3))
name=sys.argv[1]; clip=os.path.expanduser('~/mnt/Downloads/'+sys.argv[2]); off=int(sys.argv[3]); W=int(sys.argv[4]); H=W*9//16
frames=[int(x) for x in sys.argv[5:]]
def grab_v12(f):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,(f-2)/24-0.01):.4f}','-i',V12,'-frames:v','5','-vf','scale=96:54:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    X=np.frombuffer(raw,np.uint8).reshape(-1,54,96,3); best=int(np.argmin([np.abs(x.astype(int)-B[f].astype(int)).mean() for x in X]))
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,(f-2)/24-0.01):.4f}','-i',V12,'-frames:v',str(best+1),'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw,np.uint8).reshape(-1,H,W,3)[best].copy())
def grab_clip(k):
    raw=subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf',f'select=eq(n\\,{k}),scale={W}:{H}','-vsync','0','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw,np.uint8)[:W*H*3].reshape(H,W,3).copy())
rows=[]
for f in frames:
    a=grab_v12(f); b=grab_clip(f-off)
    for im,lab in ((a,f'V12 f{f}'),(b,f'NEW k{f-off}')):
        d=ImageDraw.Draw(im); d.rectangle([0,0,len(lab)*6+6,12],fill=(0,0,0)); d.text((3,1),lab,fill=(255,255,0))
    rows.append((a,b))
sh=Image.new('RGB',(2*W+3,len(rows)*(H+3)),(40,40,40))
for i,(a,b) in enumerate(rows): sh.paste(a,(0,i*(H+3))); sh.paste(b,(W+3,i*(H+3)))
out=os.path.expanduser(f'~/mnt/TikTokSeries/chong-toi-co-hai-nha/_v12_work/zoom/{name}.jpg'); sh.save(out,quality=85); print(out,sh.size)
