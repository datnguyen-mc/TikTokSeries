import json,sys
ref={j['id']:j for j in json.load(open('flow/jobs.json'))}
def cs(s):
    t=0
    for ch in s: t=(t*31+ord(ch))%1000000007
    return t
ids=sys.argv[1:]
print(' '.join(f"{i}:{cs(ref[i]['prompt'])}" for i in ids))
