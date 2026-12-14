"""L31 c-only route, step 2: the P0-P1 zero-saddle separator as fixed in PREREG_CSEP.md.
usage: python3 lines/L31/csep.py calib|holdout   (calib: data/ctable_extracted.tsv W < 1480; holdout: W >= 1480)"""
import os,sys,gzip,json
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(here,'top_step.py')).read()
g={'__file__':os.path.join(here,'top_step.py')}; exec(src[:src.index("args=[a for a")],g); quad,sad,T=g['quad'],g['sad'],g['T']
F={json.loads(l)['W']:json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')}
part=sys.argv[1] if len(sys.argv)>1 else 'calib'
C=Counter(); wrong=[]; per_surv=Counter()
for line in open(os.path.join(here,'data','ctable_extracted.tsv')).read().splitlines()[1:]:
    W,b,yd,c,s=line.split('\t'); W,c=int(W),int(c)
    if (part=='calib')!=(W<1480): continue
    d=F[W]; xc=W//2+1; gg=xc*(W+1-xc); P1=[q[:3] for q in (d.get('P1') or {}).get('cells',[])]
    survs=[tuple(map(int,x.split(','))) for x in s.split(';')]
    kept=set()
    for (bb,yy,cp) in survs:
        R=gg-(T(bb)-yy); pd=T(cp+1)-R
        p0=(-(W+1),-(cp+1),T(cp+1)) if pd==0 else (-(W+1),-cp,T(cp+1)-pd)
        ok=any((r:=sad(quad('P',0,p0),quad('P',1,tuple(q)))) and r[0]==0 for q in P1)
        per_surv[(cp-c,ok)]+=1
        if ok: kept.add(cp)
    if len(kept)==1:
        k=kept.pop(); C['right' if k==c else 'wrong']+=1
        if k!=c: wrong.append(W)
    else: C[f'undecided ({len(kept)} kept)']+=1
print(f'{part}: {dict(C)}; wrong at W {wrong[:20]}')
print(f'   per survivor (c\' - c, passes): {dict(sorted(per_surv.items()))}')
