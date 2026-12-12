import sys, subprocess, numpy as np, os
from PIL import Image, ImageDraw
V=os.path.expanduser(os.environ.get('VID','~/mnt/TikTokSeries/chong-toi-co-hai-nha/phim/full/Chong_toi_co_hai_nha_FULL_V12.mp4'))
name=sys.argv[1]; cols=int(sys.argv[2]); W=int(sys.argv[3]); H=W*9//16
ims=[]
for f in [int(x) for x in sys.argv[4:]]:
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{f/24-0.01:.4f}','-i',V,'-frames:v','1','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    im=Image.fromarray(np.frombuffer(raw,np.uint8)[:W*H*3].reshape(H,W,3).copy()); d=ImageDraw.Draw(im); s=f/24
    lab=f'f{f} {int(s//60):02d}:{s%60:05.2f}'; d.rectangle([0,0,len(lab)*6+6,12],fill=(0,0,0)); d.text((3,1),lab,fill=(255,255,0)); ims.append(im)
rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(cols*W+(cols-1)*3,rows*H+(rows-1)*3),(40,40,40))
for i,im in enumerate(ims): sh.paste(im,((i%cols)*(W+3),(i//cols)*(H+3)))
out=os.path.expanduser(f'~/mnt/TikTokSeries/chong-toi-co-hai-nha/_v12_work/zoom/{name}.jpg'); sh.save(out,quality=85); print(out,sh.size)
