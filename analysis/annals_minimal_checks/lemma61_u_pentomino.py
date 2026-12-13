# Independent check: U-pentomino vs Lemma 6.1 (arXiv 1309.3267v4) under the paper's literal footprint convention
# (footprint = subgraph of Z^2 INDUCED by the vertices of the tile's squares), and under the "square-edge" convention.
from itertools import product
T0={(0,0),(0,1),(1,0),(2,0),(2,1)}          # squares by lower-left corner
e1=(-1,-2); e2=(-2,1); e3=(e1[0]+e2[0],e1[1]+e2[1])
det=e1[0]*e2[1]-e1[1]*e2[0]
print("area",len(T0),"|det L|",abs(det))
def tr(S,v): return {(x+v[0],y+v[1]) for x,y in S}
def verts(S): return {(x+a,y+b) for x,y in S for a in(0,1) for b in(0,1)}
def sq_edges(S):
    E=set()
    for x,y in S:
        c=[(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
        for i in range(4): E.add(frozenset((c[i],c[(i+1)%4])))
    return E
def path_exists(a,b,V,Eallowed=None):
    if a not in V or b not in V: return False
    st=[a]; seen={a}
    while st:
        p=st.pop()
        if p==b: return True
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            q=(p[0]+d[0],p[1]+d[1])
            if q in V and q not in seen and (Eallowed is None or frozenset((p,q)) in Eallowed):
                seen.add(q); st.append(q)
    return False
def add(u,v): return (u[0]+v[0],u[1]+v[1])
def neg(u): return (-u[0],-u[1])
# is I(T0) a disk? (polyomino edge-connected with edge-connected complement, no pinch points)
# faces of the triangular graph containing tile 0: {0,e1,e3},{0,e3,e2},{0,e2,-e1},{0,-e1,-e3},{0,-e3,-e2},{0,-e2,e1}
rhoA=(0,0)   # on the orbit of face {0,e1,e3}
rhoB=(0,1)   # on the orbit of face {0,e2,e3}
def rho(face):
    """face = sorted tuple of 3 lattice vectors; returns rho by translating to a canonical representative"""
    for base in face:
        rel=sorted(add(v,neg(base)) for v in face)
        if rel==sorted([(0,0),e1,e3]): return add(rhoA,base)
        if rel==sorted([(0,0),e2,e3]): return add(rhoB,base)
    raise Exception(face)
for conv in ("IND (paper's literal convention)","EDGE (square edges only)"):
    ok_ints=ok_three=ok_in=True
    for d,(n1,n2) in {e1:(e3,neg(e2)), e2:(e3,neg(e1)), e3:(e1,e2)}.items():
        # edge {0,d}; its two faces are {0,d,n1} and {0,d,n2}
        A=T0; B=tr(T0,d); V=verts(A)&verts(B)
        if len(V)<2: ok_ints=False
        r1=rho(tuple(sorted([(0,0),d,n1]))); r2=rho(tuple(sorted([(0,0),d,n2])))
        for r,n in((r1,n1),(r2,n2)):
            if not (r in verts(A) and r in verts(B) and r in verts(tr(T0,n))): ok_in=False
        Eal=None if conv.startswith("IND") else (sq_edges(A)&sq_edges(B))
        pe=path_exists(r1,r2,V,Eal)
        print(f"  {conv[:4]} edge 0~{d}: common vertices {sorted(V)}, rho {r1}->{r2}, path: {pe}")
        if not pe: ok_three=False
    print(conv,": P.ints",ok_ints,"| rho in triple intersections",ok_in,"| P.threes",ok_three)
# conclusion: is T0+L a tiling?
cover={}
for i,j in product(range(-6,7),repeat=2):
    v=(i*e1[0]+j*e2[0],i*e1[1]+j*e2[1])
    for s in tr(T0,v): cover.setdefault(s,[]).append(v)
win=[(x,y) for x in range(-4,5) for y in range(-4,5)]
print("squares in window covered 0/1/2+ times:",[sum(1 for s in win if len(cover.get(s,[]))==k) for k in (0,1)],sum(1 for s in win if len(cover.get(s,[]))>=2))
print("square (2,0) lies in translates:",cover[(2,0)])
