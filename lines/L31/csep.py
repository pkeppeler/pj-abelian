"""L31 c-only route, step 2: the P0-P1 zero-saddle separator as fixed in PREREG_CSEP.md.
usage: python3 lines/L31/csep.py calib|holdout|calib2|holdout2 [ctable.tsv feats.jsonl.gz]
  calib/holdout: rule 1 on data/ctable_extracted.tsv, W < 1480 / W >= 1480 (part 1 of PREREG_CSEP.md).
  calib2: rule 2 (also try the tangent P0 cell when pd' > 0) on all of data/ctable_extracted.tsv (part 2).
  holdout2: rule 2 on every width of the given ctable file (fresh widths), with the given feats file."""
import os,sys,gzip,json
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(here,'top_step.py')).read()
g={'__file__':os.path.join(here,'top_step.py')}; exec(src[:src.index("args=[a for a")],g); quad,sad,T=g['quad'],g['sad'],g['T']
part=sys.argv[1] if len(sys.argv)>1 else 'calib'
CT=sys.argv[2] if len(sys.argv)>2 else os.path.join(here,'data','ctable_extracted.tsv')
FF=sys.argv[3] if len(sys.argv)>3 else os.path.join(here,'data','feats.jsonl.gz')
F={json.loads(l)['W']:json.loads(l) for l in gzip.open(FF,'rt')}
rule2=part in ('calib2','holdout2')
C=Counter(); wrong=[]; per_surv=Counter()
for line in open(CT).read().splitlines()[1:]:
    W,b,yd,c,s=line.split('\t'); W,c=int(W),int(c)
    if part in ('calib','holdout') and (part=='calib')!=(W<1480): continue
    d=F[W]; xc=W//2+1; gg=xc*(W+1-xc); P1=[q[:3] for q in (d.get('P1') or {}).get('cells',[])]
    survs=[tuple(map(int,x.split(','))) for x in s.split(';')]
    kept=set()
    for (bb,yy,cp) in survs:
        R=gg-(T(bb)-yy); pd=T(cp+1)-R
        tries=[(-(W+1),-(cp+1),T(cp+1)) if pd==0 else (-(W+1),-cp,T(cp+1)-pd)]
        if rule2 and pd>0: tries.append((-(W+1),-(cp+1),T(cp+1)))
        ok=any((r:=sad(quad('P',0,p0),quad('P',1,tuple(q)))) and r[0]==0 for p0 in tries for q in P1)
        per_surv[(cp-c,ok)]+=1
        if ok: kept.add(cp)
    if len(kept)==1:
        k=kept.pop(); C['right' if k==c else 'wrong']+=1
        if k!=c: wrong.append(W)
    else: C[f'undecided ({len(kept)} kept)']+=1
print(f'{part}: {dict(C)}; wrong at W {wrong[:20]}')
print(f'   per survivor (c\' - c, passes): {dict(sorted(per_surv.items()))}')
