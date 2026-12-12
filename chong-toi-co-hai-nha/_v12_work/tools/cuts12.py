import numpy as np, json
B=np.memmap('/tmp/ct/v12.rgb',dtype=np.uint8,mode='r',shape=(41289,54,96,3))
d=np.zeros(41289)
for s in range(1,41289,4000):
    e=min(41289,s+4000)
    a=B[s-1:e-1].astype(np.int16); b=B[s:e].astype(np.int16)
    d[s:e]=np.abs(a-b).mean(axis=(1,2,3))
cuts=[i for i in range(1,41289) if d[i]>18 and d[i]>2.5*np.median(d[max(0,i-6):i+6])]
json.dump(cuts,open('/tmp/ct/cuts12.json','w')); np.save('/tmp/ct/d12.npy',d); print(len(cuts))
