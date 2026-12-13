"""L31: off-axis datum as a HARD constraint (orchestrator request): Y0 side-cell contact / vertical-edge geometry.
For Y0's top cell T0 = (a0, b0, eT): the side cell S = (a0 + 1, b0, e_S) gets e_S from a zero saddle with a Y1 cell.
T0 and S tie on the vertical line x = eT - e_S (Y0's vertical defect edge, sec. 2.6). Call the edge present if some Y1
cell gives x_V = eT - e_S with lo*W < xc - x_V < hi*W (inside Y0's half-span, left of the axis).
Hard rule: edge present => require yd > 0; edge absent => require yd = 0. Applied to top_step.py's survivors.
Reports c-unique-and-correct counts on the extracted and the blind (chain) sets, and the edge rule's own accuracy
against the true yd (edge present <=> yd > 0).
usage: python3 lines/L31/sidecell.py [lo hi]   (default 0.005 0.12)"""
import json, gzip, os, sys
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__))
lo,hi=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (0.005,0.12)
sys.argv=[sys.argv[0]]
src=open(os.path.join(here,'top_step.py')).read().split("args=[a for")[0]
SUMID=True; CHAIN=True
exec(src)
T=lambda n:n*(n+1)//2
F=[d for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')) if d['W']<=int(os.environ.get('L31_WMAX','99999'))]  # L31_WMAX=1479 restricts to the earlier table
def tops(d,chain):
    W=d['W']; xc=W//2+1
    if not chain:
        return [tuple(d['Y0']['t'][:2])] if d.get('Y0') and d['Y0']['t'] and d['Y0']['t'][0]==-xc else []
    out=set()
    for q in d.get('Y1',{}).get('cells',[]):
        a1,b1,e1=q[:3]
        if e1!=T(-a1-1): continue
        for a0 in (-xc,-xc+1):
            if (a0+a1+1)%2==0: out.add((a0,b1+(a0+a1+1)//2))
    return sorted(out)
for chain in (False,True):
    C=Counter()
    for d in F:
        W=d['W']; xc=W//2+1
        if W<60 or not d.get('Y1'): continue
        ts=tops(d,chain)
        if not ts: continue
        s=run(d,chain=chain)
        if not s: continue
        edge=False
        for a0,b0 in ts:
            eT=T(-a0-1)
            for q in d['Y1']['cells']:
                aq,bq,eq=q[:3]; eS=eq+(a0+1-aq)*(b0-bq); xV=eT-eS
                if lo*W<xc-xV<hi*W: edge=True
        C['n']+=1; C['edge rule correct (edge <=> yd>0)']+=edge==(d['yd']>0)
        keep=[x for x in s if (x[1]>0)==edge]
        cs={x[2] for x in keep}
        C['c unique & correct (with rule)']+=cs=={d['c']}; C['c unique & correct (without)']+={x[2] for x in s}=={d['c']}
        C['true survives rule']+=(d['b'],d['yd'],d['c']) in keep
    print('blind chain' if chain else 'extracted', dict(C))
