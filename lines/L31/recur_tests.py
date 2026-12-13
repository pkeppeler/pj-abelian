"""L31 recursion tests on the per-W table (data/feats.jsonl.gz, built by run_range.sh + build_data.py).
(1) linear correlations of centre/ladder observables at W with the same at W' = round(lambda W) (and controls);
(2) collision certificates: for a candidate class "output(W) = F(input(W'), W mod m)", two widths with equal input
    and different output exclude the class [cert, given the table]; classes whose inputs never repeat are reported
    as NOT excluded (vacuous test).
usage: python3 lines/L31/recur_tests.py"""
import json, gzip, os, math, numpy as np
from collections import defaultdict
here=os.path.dirname(os.path.abspath(__file__))
F={}
for l in gzip.open(os.path.join(here,'data/feats.jsonl.gz'),'rt'):
    d=json.loads(l); F[d['W']]=d
t=1.8
for _ in range(100): t-=(2*t**3-t*t-3*t-2)/(6*t*t-2*t-3)
tau=t; lam=t*t/(t*t+t+1); mu=1/(t*t+t+1)
h=(tau**2+2*tau-1)/(2*(tau**2+1)); beta=math.sqrt(0.5-h*h)
Ws=sorted(F); lo=max(300,Ws[0]); hi=Ws[-1]
print(f'table: {len(F)} widths, {Ws[0]}..{Ws[-1]}; tests on W in [{lo},{hi}]; h={h:.12f} beta={beta:.9f} lambda={lam:.12f}')
def obs(W):
    d=F[W]; L=W+1
    return {'yd/L':d['yd']/L,'pd/L':d['pd']/L,'b-betaL':d['b']-beta*L,'delta=c-hL':d['c']-h*L,
            'MYexcess':(d['MY']-beta**2*L*L/2)/(h*L)}
names=list(obs(Ws[-1]).keys())
print('\n(1) correlation matrix rows = obs(W), cols = obs(W\'):')
for lab,f in [('round(lam W)',lambda W:round(lam*W)),('round(lam L)-1',lambda W:round(lam*(W+1))-1),
              ('round(W/lam)',lambda W:round(W/lam)),('round(mu W)',lambda W:round(mu*W)),('W-1 (control)',lambda W:W-1),('W-2 (control)',lambda W:W-2)]:
    A=[];B=[]
    for W in range(lo,hi+1):
        W2=f(W)
        if W in F and W2 in F and W2>=150: A.append(list(obs(W).values())); B.append(list(obs(W2).values()))
    if len(A)<30: print(f"  W'={lab:16s} n={len(A):5d} (too few pairs, skipped)"); continue
    M=np.corrcoef(np.array(A).T,np.array(B).T)[:len(names),len(names):]
    print(f"  W'={lab:16s} n={len(A):5d} max|r| = {np.abs(M).max():.3f}   diag = {np.round(np.diag(M),3).tolist()}")
print('   observables:',names)
def coll(name,inp,out):
    M={}; rep=0; conf=None
    for W in range(lo,hi+1):
        try: i=inp(W); o=out(W)
        except KeyError: continue
        if i in M:
            rep+=1
            if M[i][0]!=o and conf is None: conf=(M[i][1],W,i,M[i][0],o)
        else: M[i]=(o,W)
    verdict='EXCLUDED [cert]' if conf else ('not excluded (no repeated input: vacuous)' if rep==0 else 'consistent on repeats')
    print(f'  {name}\n      distinct inputs {len(M)}, repeats {rep}: {verdict}' + (f"\n      witness W1={conf[0]}, W2={conf[1]}, input={conf[2]}, outputs {conf[3]} != {conf[4]}" if conf else ''))
r=lambda W: round(lam*W)
print('\n(2) collision certificates (output at W from input at W\' = round(lambda W)):')
for m in (1,2,4,12):
    coll(f'c(W)-floor(hL) <- (c-floor(hL))(W\'), W mod {m}', lambda W:(F[r(W)]['c']-math.floor(h*(r(W)+1)),W%m), lambda W:F[W]['c']-math.floor(h*(W+1)))
    coll(f'yd(W)==0 <- (yd(W\')==0, pd(W\')==0), W mod {m}', lambda W:(F[r(W)]['yd']==0,F[r(W)]['pd']==0,W%m), lambda W:F[W]['yd']==0)
coll('c(W)-c(W-1) <- (c(W\')-c(W\'-1), c(W\'+1)-c(W\'), W mod 2)', lambda W:(F[r(W)]['c']-F[r(W)-1]['c'],F[r(W)+1]['c']-F[r(W)]['c'],W%2), lambda W:F[W]['c']-F[W-1]['c'])
coll('yd(W) <- (yd(W\'), W mod 2)', lambda W:(F[r(W)]['yd'],W%2), lambda W:F[W]['yd'])
coll('(b,yd)(W)-(b,yd)... : MY(W)-T(round(beta L)) <- (MY(W\')-T(round(beta L\')), W mod 2)',
     lambda W:(F[r(W)]['MY']-round(beta*(r(W)+1))*(round(beta*(r(W)+1))+1)//2,W%2), lambda W:F[W]['MY']-round(beta*(W+1))*(round(beta*(W+1))+1)//2)
coll('MY(W) <- (MY,b,yd,pd,c)(W\'), W mod 2', lambda W:(F[r(W)]['MY'],F[r(W)]['b'],F[r(W)]['yd'],F[r(W)]['pd'],F[r(W)]['c'],W%2), lambda W:F[W]['MY'])
