#!/usr/bin/env python3
import json,os,subprocess
R=os.path.expanduser('~/mnt/TikTokSeries/nguoi-dan-ba-ganh-ca-nha-chong')
r=subprocess.run(['python3',f'{R}/_tools/collect.py'],capture_output=True,text=True).stdout.strip().splitlines()
M=[m['id'] for m in json.load(open(f'{R}/flow/manifest.json'))]
have={f[:-4] for f in os.listdir(f'{R}/film/clips')}
idx=[M.index(h) for h in have]; top=max(idx) if idx else 0
miss=[M[i] for i in range(0,max(0,top-6)) if M[i] not in have]
print(r[-1] if r else '', '| top', M[top], '| MISSING', json.dumps(miss))
