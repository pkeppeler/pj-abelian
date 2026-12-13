"""L31 ladder tests on data/feats.jsonl.gz.  Pieces Y_k, P_k and their tangent cells: see extract.py.
(A) W-renormalisation: hit rate of exact equality  tangent(Y_k)(W) == tangent(Y_{k-1})(W')  for some W' within
    round(lambda W) +- 12, per level k (and the same for P). Equality of the slope pair (a, b) of the tangent cells means
    the two pieces are identical as integer quadratics (e is fixed by tangency), i.e. w_W' = w_W + x y on that piece,
    w = v - (W+1) x.
(B) Same-W ladder maps: is tangent(Y_{k+1}) a function of tangent(Y_k) (deeper from shallower), or the reverse, or
    of (tangent(Y_k), tangent(P_k))? Collision certificates as in recur_tests.py.
usage: python3 lines/L31/ladder_tests.py"""
import json, gzip, os
here=os.path.dirname(os.path.abspath(__file__))
F={}
for l in gzip.open(os.path.join(here,'data/feats.jsonl.gz'),'rt'):
    d=json.loads(l); F[d['W']]=d
t=1.8
for _ in range(100): t-=(2*t**3-t*t-3*t-2)/(6*t*t-2*t-3)
lam=t*t/(t*t+t+1)
def tg(W,fam,k):
    p=F.get(W,{}).get(f'{fam}{k}')
    return tuple(p['t'][:2]) if p and p['t'] else None
Ws=sorted(F)
print(f'table {len(F)} widths {Ws[0]}..{Ws[-1]}')
print('(A) exact renormalisation hits, tangent(fam_k)(W) == tangent(fam_{k-1})(W\'), |W\'-round(lam W)| <= 12:')
for fam in 'YP':
    for k in range(1,8):
        n=hit=0; offs={}
        for W in Ws:
            a=tg(W,fam,k); c=round(lam*W)
            if a is None or c-12<Ws[0] or c+12>Ws[-1]: continue
            n+=1
            m=[Wp-c for Wp in range(c-12,c+13) if tg(Wp,fam,k-1)==a]
            if m: hit+=1; offs[m[0]]=offs.get(m[0],0)+1
        if n: print(f'  {fam}{k}: {hit}/{n} = {hit/n:.3f}   first-offset histogram {dict(sorted(offs.items()))}')
def coll(name,inp,out):
    M={}; rep=0; conf=None
    for W in Ws:
        i=inp(W); o=out(W)
        if i is None or o is None: continue
        if i in M:
            rep+=1
            if M[i][0]!=o and conf is None: conf=(M[i][1],W,i,M[i][0],o)
        else: M[i]=(o,W)
    v='EXCLUDED [cert]' if conf else ('not excluded (vacuous: no repeats)' if rep==0 else f'consistent on all {rep} repeats')
    print(f'  {name}: inputs {len(M)}, repeats {rep}: {v}'+(f'\n      witness W1={conf[0]} W2={conf[1]} input {conf[2]} outputs {conf[3]} != {conf[4]}' if conf else ''))
print('(B) same-W ladder maps:')
for fam in 'YP':
    for k in range(0,5):
        coll(f'{fam}{k+1} <- {fam}{k}', lambda W:tg(W,fam,k), lambda W:tg(W,fam,k+1))
        coll(f'{fam}{k} <- {fam}{k+1}', lambda W:tg(W,fam,k+1), lambda W:tg(W,fam,k))
        coll(f'{fam}{k} <- ({fam}{k+1}, W mod 2)', lambda W:(tg(W,fam,k+1),W%2) if tg(W,fam,k+1) else None, lambda W:tg(W,fam,k))
for k in range(0,5):
    coll(f'(Y{k+1},P{k+1}) <- (Y{k},P{k})', lambda W:(tg(W,'Y',k),tg(W,'P',k)) if tg(W,'Y',k) and tg(W,'P',k) else None,
         lambda W:(tg(W,'Y',k+1),tg(W,'P',k+1)) if tg(W,'Y',k+1) and tg(W,'P',k+1) else None)
# (C) literal conjecture form: ladder(W) at levels >= k0 equals ladder(W') at levels >= k0-1 (shift by one level, i.e.
#     w_W' = w_W + x y on every such piece) for ONE W' in [0.42 W, 0.68 W]. Tested on tangent cells and on all stored cells.
#     Caveat: "all cells" depends on extraction completeness (cells of area >= 8, at most 8 per piece); tangent cells are
#     the large wall-touching cells and are robust.
def cellset(W,fam,k):
    p=F.get(W,{}).get(f'{fam}{k}'); return frozenset(tuple(c[:3]) for c in p['cells']) if p else None
print('(C) one partner W\' in [0.42W, 0.68W] reproducing all levels >= k0 (W >= 600):')
for k0 in (2,3,4,5):
    res={}
    for W in Ws:
        lo,hi=int(0.42*W),int(0.68*W)
        if W<600 or lo<Ws[0]: continue
        levels=[k for k in range(k0,10) if F[W].get(f'Y{k}') or F[W].get(f'P{k}')]
        if not levels: continue
        for mode,get in (('tangent',tg),('all cells',cellset)):
            ok=any(all(get(W,f,k)==get(Wp,f,k-1) for k in levels for f in 'YP') for Wp in range(lo,hi+1))
            res[(mode,ok)]=res.get((mode,ok),0)+1
    print(f'  k0={k0}: partner exists (tangent) {res.get(("tangent",True),0)}/{res.get(("tangent",True),0)+res.get(("tangent",False),0)}, '
          f'(all cells) {res.get(("all cells",True),0)}/{res.get(("all cells",True),0)+res.get(("all cells",False),0)}')
