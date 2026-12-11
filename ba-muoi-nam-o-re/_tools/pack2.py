# Nén thêm: các dòng lặp trong p (PEOPLE) và g (DIALOGUE) thành chỉ số vào D.L
import json, glob, collections
jobs = []
for f in sorted(glob.glob('flow/fx/p*.json')): jobs += json.load(open(f))
cnt = collections.Counter(x for j in jobs for k in ('p', 'g') for x in j[k].split('\n'))
L = [x for x, v in cnt.most_common() if v >= 2]
idx = {x: i for i, x in enumerate(L)}
enc = lambda s: [idx.get(x, x) for x in s.split('\n')]
dec = lambda a: '\n'.join(L[v] if isinstance(v, int) else v for v in a)
out = collections.defaultdict(list)
for j in jobs:
    k = dict(j); k['p'] = enc(j['p']); k['g'] = enc(j['g'])
    assert dec(k['p']) == j['p'] and dec(k['g']) == j['g']
    out[j['id'][:2]].append(k)
json.dump(L, open('flow/fx2/L.json', 'w'), ensure_ascii=False, separators=(',', ':'))
tot = 0
for p, v in out.items():
    s = json.dumps(v, ensure_ascii=False, separators=(',', ':')); tot += len(s)
    open(f'flow/fx2/p{p}.json', 'w').write(s)
print(len(L), len(json.dumps(L, ensure_ascii=False)), tot)
