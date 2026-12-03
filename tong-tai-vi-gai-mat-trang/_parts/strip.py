import cv2,numpy as np,subprocess,sys,os
C=os.path.expanduser('~/mnt/TikTokSeries/tong-tai-vi-gai-mat-trang/output_videos/clips')
det=cv2.FaceDetectorYN.create(os.path.expanduser('~/yunet.onnx'),'',(640,360),0.6,0.3,50)
rows=[]
for cid in sys.argv[2:]:
    f=f'{C}/{cid}.mp4'
    b=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-af','highpass=f=300,lowpass=f=3400','-f','s16le','-'])
    a=np.frombuffer(b,np.int16).astype(float)
    cap=cv2.VideoCapture(f); n=int(cap.get(7)); tiles=[]
    E=[np.sqrt(np.mean(a[int(t*16000):int((t+0.2)*16000)]**2)) for t in np.arange(0,n/24,0.5)]
    emax=max(E)
    for k,t in enumerate(np.arange(0.25,n/24-0.1,0.5)[:20]):
        cap.set(1,int(t*24)); ok,fr=cap.read(); fr=cv2.resize(fr,(640,360))
        _,faces=det.detect(fr); tile=cv2.resize(fr,(160,90)); tile=cv2.resize(tile,(128,128))
        if faces is not None and len(faces):
            fc=max(faces,key=lambda x:x[2]*x[3]); x,y,w,h=[int(v) for v in fc[:4]]
            x0=max(0,x);y0=max(0,y+h//3);x1=min(640,x+w);y1=min(360,y+h+h//6)
            if x1-x0>10 and y1-y0>10: tile=cv2.resize(fr[y0:y1,x0:x1],(128,128))
        e=np.sqrt(np.mean(a[int((t-0.1)*16000):int((t+0.1)*16000)]**2))/emax
        cv2.rectangle(tile,(0,118),(int(128*min(e,1)),128),(0,255,0) if e>0.25 else (0,0,255),-1)
        cv2.putText(tile,f'{cid} {t:.1f}',(2,12),0,0.4,(0,255,255),1)
        tiles.append(tile)
    while len(tiles)<20: tiles.append(np.zeros((128,128,3),np.uint8))
    rows.append(np.vstack([np.hstack(tiles[:10]),np.hstack(tiles[10:])]))
cv2.imwrite(sys.argv[1],np.vstack(rows))
