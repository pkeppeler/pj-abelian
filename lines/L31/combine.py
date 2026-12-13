"""L31: combine the two sides (L30's suggestion). c candidates from
  P side: c' such that the tangent P0(c') = (-(W+1), -(c'+1), T(c'+1)) has a zero saddle with some stored P1 cell;
  Y side: the c' implied by top_step.py's (b, yd) survivors (Y1 data + S(0) rung).
Reports how often the intersection is exactly {true c}, for both top-cell modes (chain = blind, extracted).
usage: python3 lines/L31/combine.py"""
import json, gzip, os, sys
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); sys.argv=[sys.argv[0]]
src=open(os.path.join(here,'top_step.py')).read().split("args=[a for")[0]
SUMID=True; CHAIN=True
exec(src)
T=lambda n:n*(n+1)//2
zs=lambda A,B: A[2]-B[2]==(A[0]-B[0])*(A[1]-B[1])
F=[d for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')) if d['W']<=int(os.environ.get('L31_WMAX','99999'))]  # L31_WMAX=1479 restricts to the earlier table
for mode in (False,True):
    C=Counter(); fails=[]
    for d in F:
        W=d['W']
        if W<60 or not d.get('P1'): continue
        s=run(d,chain=mode)
        if not s: continue
        ys={x[2] for x in s}
        P1=[tuple(q[:3]) for q in d['P1']['cells']]
        ps={cp for cp in range(d['c']-8,d['c']+9) if any(zs((-(W+1),-(cp+1),T(cp+1)),p) for p in P1)}
        both=ys&ps
        C['n']+=1; C['Y side unique & correct']+=ys=={d['c']}; C['P side unique & correct']+=ps=={d['c']}
        C['intersection = {c}']+=both=={d['c']}; C['intersection empty']+=not both
        if both!={d['c']} and len(fails)<6: fails.append((W,d['c'],sorted(ys),sorted(ps)))
    print('Y0 top cell from', 'Y0-Y1 chain (blind)' if mode else 'extraction', dict(C))
    for f in fails: print('   fail: W',f[0],'c',f[1],'Y-side',f[2],'P-side',f[3])
