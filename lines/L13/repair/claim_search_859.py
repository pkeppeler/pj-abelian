"""L13: the search behind "859 configurations for q < 22" in ../C1a_followup.md sec. 2 (committed at referee 5's request, B2).
Annals Prop 4.3's Claim (as quoted in C1a_followup.md): if Y in [1,q-1]^2 u (part of dT) is simply connected and its
boundary part is connected and meets at most one parent copy E_i, then some x in Y has Lap g(x) - Lap 1_Y(x) > 1.
Search: for each Ford tile p/q (3 <= q < 22) and each m in [0, q), hold unburnt the top-right L
S_m = {(q,t): t > m} u {(t,q): t > m}, burn the interior with the Claim's test (x leaves Y when Lap g(x) - (nb_Y(x) - 4) > 1,
neighbours in S_m counted as in Y), and for every component C of (leftover u S_m) that contains interior points, test the
Claim's hypotheses (simply connected, C n S_m connected, C n S_m meets at most one E_i). Each such C is a counterexample.
COUNTING UNIT: one count per (tile, m, component). The same set C can recur for several m; the number of distinct
(tile, C) pairs is printed as well. Uses Lemma 4.1's tile from ../ford_odometer_cert.py (its log is preserved).
"""
import os, sys
_flog = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ford_odometer_cert.log'); _saved = open(_flog).read()
_argv=sys.argv; sys.argv=['x','1']
import importlib.util, io, contextlib
spec=importlib.util.spec_from_file_location('fc',os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ford_odometer_cert.py'))
with contextlib.redirect_stdout(io.StringIO()):
    fc=importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(fc)
    except SystemExit: pass
sys.argv=_argv; open(_flog,'w').write(_saved)
from math import gcd
N4=((1,0),(-1,0),(0,1),(0,-1))
def comps(S):
    S=set(S); out=[]
    while S:
        st=[S.pop()]; c=set(st)
        while st:
            x=st.pop()
            for d in N4:
                y=(x[0]+d[0],x[1]+d[1])
                if y in S: S.discard(y); c.add(y); st.append(y)
        out.append(c)
    return out
def simply_connected(Y,q):
    box={(a,b) for a in range(-1,q+2) for b in range(-1,q+2)}
    return len(comps(box-Y))==1
cnt=0; distinct=set(); out=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'claim_search_859.log'),'w')
def log(*a):
    t=' '.join(map(str,a)); print(t); out.write(t+'\n')
for q in range(3,22):
  for p in range(q):
    if gcd(p,q)!=1: continue
    g=fc.Odo(p,q); L={(a,b):fc.lap(g,(a,b)) for a in range(0,q+1) for b in range(0,q+1)}
    (p1,q1),(p2,q2)=fc.parents(p,q)
    E=[(0,q1,0,q1),(q2,q,q2,q),(q1,q,0,q2),(0,q2,q1,q)]
    for m in range(0,q):
        S={(q,t) for t in range(m+1,q+1)}|{(t,q) for t in range(m+1,q+1)}
        Y={(a,b) for a in range(1,q) for b in range(1,q)}
        ch=True
        while ch:
            ch=False
            for x in list(Y):
                nb=sum((x[0]+d0,x[1]+d1) in Y or (x[0]+d0,x[1]+d1) in S for d0,d1 in N4)
                if L[x]-(nb-4)>1: Y.discard(x); ch=True
        if not Y: continue
        for C in comps(Y|S):
            if not (C-S): continue
            Z=C; B=Z&S
            hitsE=sum(1 for (x0,x1,y0,y1) in E if any(x0<=a<=x1 and y0<=b<=y1 for (a,b) in B))
            if simply_connected(Z,q) and len(comps(B))<=1 and hitsE<=1:
                cnt+=1; distinct.add((p,q,frozenset(Z)))
                if cnt<=5: log("Claim counterexample? p/q",p,q,"m",m,"|Z|",len(Z),"|B|",len(B),"hitsE",hitsE)
log("total (tile, m, component) counts, 3 <= q < 22:",cnt)
log("distinct (tile, component) pairs:",len(distinct))
log("smallest q:",min(k[1] for k in distinct) if distinct else None)
