import json,sys,os
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(B,'..','film','v1')
tim=json.load(open(os.path.join(B,'flow_tim.json')))
shots={s['shot']:s for s in json.load(open(os.path.join(R,'shots.json')))}
for code in sys.argv[1:]:
    s=shots[code]; p=open(os.path.join(R,s['prompt_file'] if os.path.isabs(s['prompt_file']) else os.path.join(R,s['prompt_file']))).read() if False else None
    pf=s['prompt_file']; 
    for cand in [pf, os.path.join(R,pf), os.path.join(R,'..','..',pf), os.path.join(B,'..',pf)]:
        if os.path.exists(cand): p=open(cand).read(); break
    one=' '.join(p.split())
    print('##',code,s['duration_s'],'s')
    print('REFS:',' || '.join(tim.get(r,r) for r in s['refs']))
    print('PROMPT:',one)
