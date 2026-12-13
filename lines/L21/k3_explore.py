"""L21 K3: anatomy of the k = 3 points of every generic tile (lines/L21/K3.md). ref8 tiles + referee 10's toppled
odometer (as in r2_dom.py). For each generic circle (no line parent, at most one unit parent) and each x in int T_0
interior to no subtile with k(x) = 3: who owns the four squares at x, which subtile owns two of them, the ghost gap
Delta = G_S(y) - g(y) at the one neighbour y outside T(S), Lap g(x), and the type (I: the triple contains T_1^+ and
T_1^-; II: otherwise). Also the number of k = 3 points per generic tile.
Usage: python3 k3_explore.py K
"""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_dom as D
R8=D.R8; R10=D.R10
from collections import Counter
K=int(sys.argv[1])
quads,tiles,get=R8.build(K)
order=sorted(tiles,key=lambda C:(C[0],C[1])); G={}
for C in order:
    T=tiles[C]; T.lap=R8.lap_pattern(T,get); fI=R8.inner(T.S); fT=R8.foot(T.S)
    G[C]=R10.odometer(T,{x:(T.lap[x] if x in fI else 1) for x in fT})
def ext(g,P,sh):
    S=R8.shift(get(P).S,sh); V=R8.foot(S); gp=D.unit_odo(P) if P[0]==1 else G[P]
    d={y:g(y)-gp(D.gs(y,sh)) for y in V}; y0=min(V); exx=eyy=None
    for y in V:
        if exx is None and D.ga(y,(1,0)) in d: exx=d[D.ga(y,(1,0))]-d[y]
        if eyy is None and D.ga(y,(0,1)) in d: eyy=d[D.ga(y,(0,1))]-d[y]
    return (lambda y: gp(D.gs(y,sh))+d[y0]+exx*(y[0]-y0[0])+eyy*(y[1]-y0[1]))
def at(v): return [(v[0],v[1]),(v[0]-1,v[1]),(v[0]-1,v[1]-1),(v[0],v[1]-1)]  # NE NW SW SE
st=Counter(); ex={}
for C in order:
    T=tiles[C]; g=G[C]
    ps=[p[0][0] for p in [(T.quad[1],),(T.quad[2],),(T.quad[3],)]]
    cs=sorted(p[0] for p in T.quad[1:4])
    if cs[0]==0 or cs[1]==1: continue
    subs=[]
    for i,(P,sh,pt) in enumerate(T.subs):
        if sh is None: continue
        S=set(R8.shift(get(P).S,sh)); subs.append(((i//2+1,'+-'[i%2]),S,set(R8.foot(S)),R8.inner(S),ext(g,P,sh)))
    fI=R8.inner(T.S)
    W=[x for x in fI if not any(x in s[3] for s in subs)]
    n3=0
    for x in W:
        k=sum(1 for s in subs if x in s[2])
        if k!=3: continue
        n3+=1
        sq=at(x)
        own=[[s[0] for s in subs if q in s[1]] for q in sq]
        # subtiles with two adjacent squares at x
        lap=sum(g(D.ga(x,e)) for e in D.N4)-4*g(x)
        cand=[]
        for s in subs:
            m=[q in s[1] for q in sq]
            if sum(m)>=2:
                outs=[y for y in (D.ga(x,e) for e in D.N4) if y not in s[2]]
                cand.append((s[0],[(g(y)-s[4](y)) for y in outs]))
        key=(tuple(sorted(tuple(o) for o in own)),)
        typ=tuple(sorted(len(o) for o in own))
        two=[s[0] for s in subs if sum(q in s[1] for q in sq)==2][0]
        ones=sorted(o[0] for o in own if o[0]!=two)
        T1big = 'c4>0' if (2*sum(p[0] for p in T.quad[1:4])-C[0])>0 else 'c4=0'
        tk=('type I' if set(o[0] for o in own)>= {(1,'+'),(1,'-')} else 'type II'); st[('triple',two,tuple(ones),T1big)]+=1; st[(tk,)]+=1; ex.setdefault((tk,),(C,x,own,two))
        st[('own sizes',typ)]+=1
        st[('lap',lap)]+=1
        st[('cands',tuple(sorted(tuple(c[1]) for c in cand)))]+=1
        ex.setdefault(('cands',tuple(sorted(tuple(c[1]) for c in cand))),(C,x,own))
    st[('n3 per generic tile',n3)]+=1
for k,v in sorted(st.items(),key=str): print(k,v, ex.get(k,''))
