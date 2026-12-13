"""L31: cross-level scaling test (orchestrator item 4). Rule family: a_k = round(a_{k+1}/lam) + delta, |delta| <= C,
plus the local laws (which on mirror levels leave exactly the parity class of a, lawfamily_proof.py). The rule leaves a
unique survivor per level iff the true a_k is determined by a_{k+1} within one parity step. Measured on the table:
  - residual delta_k = a_k - a_{k+1}/lam on the tangent Y cells (extract.py 't'), per level: range and spread;
  - preimage counts: for each value of a_{k+1}, the number of distinct true a_k (if > 1, no rule a_k = f(a_{k+1}),
    with any correction, can be unique: a collision certificate);
  - same with (a_{k+1}, b_{k+1}) and with (a_{k+1}, W mod 2) as input.
lam = tau^2/(tau^2 + tau + 1) ~ 0.519 (tau the real root of 2t^3 - t^2 - 3t - 2, as in ladder_tests.py).
usage: python3 lines/L31/scaling_test.py"""
import json, gzip, os
from collections import defaultdict
here=os.path.dirname(os.path.abspath(__file__))
t=1.8
for _ in range(100): t-=(2*t**3-t*t-3*t-2)/(6*t*t-2*t-3)
lam=t*t/(t*t+t+1); print(f'lam = {lam:.6f}')
F=[d for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')) if d['W']<=int(os.environ.get('L31_WMAX','99999'))]
for fam in 'YP':
    print(f'family {fam} (first slope of the tangent cell; for P the wall slope b):')
    for k in range(0,7):
        res=[]; pre=defaultdict(set); pre2=defaultdict(set); pre3=defaultdict(set)
        for d in F:
            p,q=d.get(f'{fam}{k}'),d.get(f'{fam}{k+1}')
            if not (p and q and p['t'] and q['t']): continue
            i=0 if fam=='Y' else 1
            ak,ak1=p['t'][i],q['t'][i]
            res.append(ak-ak1/lam); pre[ak1].add(ak); pre2[(ak1,q['t'][1-i])].add(ak); pre3[(ak1,d['W']%2)].add(ak)
        if not res: continue
        res.sort(); n=len(res)
        def coll(P): return sum(1 for v in P.values() if len(v)>1), max(len(v) for v in P.values())
        print(f'  k={k} <- k+1: n={n}, residual a_k - a_(k+1)/lam: min {res[0]:.2f}, 5% {res[n//20]:.2f}, median {res[n//2]:.2f},'
              f' 95% {res[19*n//20]:.2f}, max {res[-1]:.2f}; inputs with >1 true a_k (count, max): a_(k+1) {coll(pre)},'
              f' (a,b)_(k+1) {coll(pre2)}, (a_(k+1), W mod 2) {coll(pre3)}')
