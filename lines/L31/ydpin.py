"""L31: is Y0's Y-defect row yd pinned by the Y0-Y1 chain alone? (orchestrator request)
For each W in the table with a Y defect (yd > 0) and a Y0 tangent cell T0 = (a0, b0, T(-a0-1)):
the below-defect cell has slopes (a0, b0 - 1) and constant e_B. Its zero saddle with a Y1 cell q,
  e_B - e_q = (a0 - a_q)(b0 - 1 - b_q),
fixes e_B, so yd_cand(q) = e_B - T(-a0-1). Candidates over all stored Y1 cells q, kept if 0 < yd_cand < b.
Reports how often the true yd is a candidate, how often it is the only one, and the candidate-set sizes.
usage: python3 lines/L31/ydpin.py"""
import json, gzip, os
from collections import Counter
T=lambda n:n*(n+1)//2
F=[json.loads(l) for l in gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','feats.jsonl.gz'),'rt')]
C=Counter(); sizes=Counter(); bad=[]
for d in F:
    if d['yd']==0 or not d.get('Y0') or not d['Y0']['t'] or not d.get('Y1'): continue
    a0,b0=d['Y0']['t'][:2]; eT=T(-a0-1)
    cands=set()
    for q in d['Y1']['cells']:
        aq,bq,eq=q[:3]; eB=eq+(a0-aq)*(b0-1-bq); y=eB-eT
        if 0<y<d['b']: cands.add(y)
    C['tested']+=1; C['true in cands']+=d['yd'] in cands; C['unique & true']+=cands=={d['yd']}; sizes[len(cands)]+=1
    if d['yd'] not in cands: bad.append(d['W'])
print(dict(C)); print('candidate-set sizes:',dict(sorted(sizes.items()))); print('true yd missing at W =',bad[:15])
