"""L21 K3: the k = 3 points seen in the two-square subtile's OWN tiling (lines/L21/K3.md sec. 8).
At each k = 3 point x of a generic tile, S = the subtile owning two squares at x. Its circle C_S has the tiling
S + Lambda_{C_S} (virtual tiles), and G_S is the odometer of that tiling. Records which virtual tiles own the four
squares at x, and where x - v and y - v fall in T_0 (v the lattice vector of the virtual tile S + v meeting x,
y the neighbour outside T(S)). ref8 tiles, referee 10 odometer.
Usage: python3 k3_virtual.py K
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
def at(v): return [(v[0],v[1]),(v[0]-1,v[1]),(v[0]-1,v[1]-1),(v[0],v[1]-1)]
st=Counter(); ex={}
for C in order:
    T=tiles[C]; g=G[C]; cs=sorted(p[0] for p in T.quad[1:4])
    if cs[0]==0 or cs[1]==1: continue
    subs=[]
    for i,(P,sh,pt) in enumerate(T.subs):
        if sh is None: continue
        S=set(R8.shift(get(P).S,sh)); subs.append(((i//2+1,'+-'[i%2]),P,sh,S,set(R8.foot(S)),R8.inner(S)))
    fI=R8.inner(T.S); fT=R8.foot(T.S)
    W=[x for x in fI if not any(x in s[5] for s in subs)]
    kk={x:sum(1 for s in subs if x in s[4]) for x in W}
    def cls(z):
        if z not in fT: return 'outside T0'
        if z not in fI: return 'web'
        if z in kk: return f'W k={kk[z]}'
        return 'interior of a subtile'
    for x in W:
        if kk[x]!=3: continue
        sq=at(x)
        s=[s for s in subs if sum(q in s[3] for q in sq)==2][0]
        y=[D.ga(x,e) for e in D.N4 if D.ga(x,e) not in s[4]][0]
        P=s[1]
        if P[0]==1: st['S unit']+=1; continue
        vs=R8.lattice_of(tiles[P])
        found=[]
        virt={}
        for v in [(0,0)]+list(vs)+[D.gs((0,0),u) for u in vs]:
            Sv=set(R8.shift(get(P).S,D.ga(s[2],v)))
            for q in sq:
                if q in Sv: virt[q]=v
        realown=[[t[0] for t in subs if q in t[3]][0] for q in sq]
        pat=tuple((realown[i], 'S' if virt.get(sq[i])==(0,0) else ('V' if sq[i] in virt else '?')) for i in range(4))
        sset=s[0]
        pat2=tuple(('S' if realown[i]==sset else 'o')+('S' if virt.get(sq[i])==(0,0) else 'V') for i in range(4))
        st[('virtual pattern',pat2, len(set(v for v in virt.values())))]+=1
        for v in list(vs)+[D.gs((0,0),u) for u in vs]:
            Sv=set(R8.shift(get(P).S,D.ga(s[2],v)))
            if any(q in Sv for q in sq):   # virtual neighbour of S (in C_S's tiling) owns a square at x
                found.append((v, cls(D.gs(x,v)), cls(D.gs(y,v))))
        key=tuple(sorted((a,b) for (_,a,b) in found))
        st[key]+=1; ex.setdefault(key,(C,x,s[0]))
for k,v in sorted(st.items(),key=str): print(v,k,ex.get(k,''))
