"""L31: selection rules among top_step.py survivors, scored over the table.
 R0: none (c unique among survivors).
 R1: prefer survivors with yd > 0 when any exists.
 R2: R1, then among yd > 0 prefer the yd whose Y1 contact cell has the largest area.
 R3: R1, then prefer the largest b.
Reports, per rule, how often the selected c is unique and correct.
usage: python3 lines/L31/top_rules.py"""
import json, gzip, os, sys
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); sys.argv=[sys.argv[0]]
src=open(os.path.join(here,'top_step.py')).read().split("args=[a for")[0]
SUMID=True; CHAIN=False   # rules use the extracted Y0 centre cell
exec(src)
T=lambda n:n*(n+1)//2
F=[d for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')) if d['W']<=int(os.environ.get('L31_WMAX','99999'))]  # L31_WMAX=1479 restricts to the earlier table
C=Counter(); fails=[]
for d in F:
    s=run(d)
    if not s: continue
    W=d['W']; xc=W//2+1; a0,b0=d['Y0']['t'][:2]; eT=T(-a0-1)
    area={}
    for q in d['Y1']['cells']:
        aq,bq,eq,n=q[:4]; y=eq+(a0-aq)*(b0-1-bq)-eT; area[y]=max(area.get(y,0),n)
    rules={'R0':s}
    pos=[x for x in s if x[1]>0]
    r1=pos if pos else s; rules['R1']=r1
    if pos:
        m=max(area.get(x[1],0) for x in pos); rules['R2']=[x for x in pos if area.get(x[1],0)==m]
    else: rules['R2']=s
    mb=max(x[0] for x in r1); rules['R3']=[x for x in r1 if x[0]==mb]
    C['n']+=1
    for k,v in rules.items():
        cs=set(x[2] for x in v); C[k]+= cs=={d['c']}
    if set(x[2] for x in rules['R2'])!={d['c']} and len(fails)<8: fails.append((W,d['c'],d['b'],d['yd'],s))
print({k:f"{v}/{C['n']}" for k,v in C.items() if k!='n'})
for f in fails: print('  R2 fails: W',f[0],'true (c,b,yd)',f[1:4],'survivors',f[4])
