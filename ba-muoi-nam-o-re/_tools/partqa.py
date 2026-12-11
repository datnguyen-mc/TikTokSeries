import subprocess, sys, numpy as np, json
res = {}
for n in sys.argv[2:]:
    p = f'{sys.argv[1]}/v2/p{int(n):02d}'
    b = subprocess.run(['ffmpeg','-v','error','-i',p+'.v.mp4','-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a = np.frombuffer(b,np.uint8).reshape(-1,90,160).astype(np.float32); d = np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
    spikes = [(round((i+1)/24,2), round(float(d[i]),1)) for i in range(1,len(d)-1) if d[i] > 30 and d[i] > 2.2*max(d[i-1], d[i+1])]
    pr = subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,duration','-of','csv=p=0',p+'.mp4'],capture_output=True,text=True).stdout.split()
    print(f'P{n}', 'frames', len(a), 'spikes(hard cuts)', spikes, 'av', pr)
