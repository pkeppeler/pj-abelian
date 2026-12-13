# Independent check of the q=3 counterexample to the Claim in the proof of Prop 4.3 (arXiv 1309.3267v4).
# Builds g_{p,q} ONLY from the paper's Lemma 4.1 (recursive E_i rules + base case), then checks the Claim's hypotheses/conclusion.
from math import ceil
from fractions import Fraction
from functools import lru_cache
from itertools import combinations

def parents(p,q):
    # p1*q - q1*p = 1, 0<=q1<q ; p2*q - q2*p = -1, 0<q2<=q
    for q1 in range(0,q):
        if (1+q1*p)%q==0: p1=(1+q1*p)//q; break
    for q2 in range(1,q+1):
        if (q2*p-1)%q==0: p2=(q2*p-1)//q; break
    return (p1,q1),(p2,q2)

@lru_cache(None)
def tile(p,q):
    """g_pq on [0,q]^2 via Lemma 4.1's last four rules (recursion), base q=1 closed form."""
    if q==1:
        return {(x,y): x*(x-1)//2+p*x*y for x in range(2) for y in range(2)}
    (p1,q1),(p2,q2)=parents(p,q)
    g={}
    def put(k,v):
        if k in g: assert g[k]==v,("inconsistent",p,q,k,g[k],v)
        g[k]=v
    if q1>=1:
        t1=tile(p1,q1)
        for (x,y),v in t1.items(): put((x,y),v)                                   # E1
        for (x,y),v in t1.items(): X,Y=x+q2,y+q2; put((X,Y),v+p2*X+p2*Y-p2*q2+1)  # E2
    t2=tile(p2,q2)
    for (x,y),v in t2.items(): X,Y=x+q1,y; put((X,Y),v+p1*Y)                      # E3
    for (x,y),v in t2.items(): X,Y=x,y+q1; put((X,Y),v+p1*X)                      # E4
    assert len(g)==(q+1)**2
    # cross-check with the closed form on the outer two layers
    for (x,y),v in g.items():
        if not (2<=x<=q-2 and 2<=y<=q-2): assert v==ceil(Fraction(p*x*y,q)),(p,q,x,y)
    return g

def lap(g,x,y): return g[x+1,y]+g[x-1,y]+g[x,y+1]+g[x,y-1]-4*g[x,y]
def lapY(Y,x,y): return sum(((x+dx,y+dy) in Y) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))-4*((x,y) in Y)

def connected(S):
    S=set(S)
    if not S: return True
    st=[next(iter(S))]; seen={st[0]}
    while st:
        x,y=st.pop()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if n in S and n not in seen: seen.add(n); st.append(n)
    return seen==S

p,q=1,3
g=tile(p,q); (p1,q1),(p2,q2)=parents(p,q)
print("parents",(p1,q1),(p2,q2))
E=[{(x,y) for x in range(0,q1+1) for y in range(0,q1+1)},
   {(x,y) for x in range(q2,q+1) for y in range(q2,q+1)},
   {(x,y) for x in range(q1,q+1) for y in range(0,q2+1)},
   {(x,y) for x in range(0,q2+1) for y in range(q1,q+1)}]
for y in range(q,-1,-1): print(" ".join(f"{g[x,y]:2d}" for x in range(q+1)))
I={(x,y) for x in range(1,q) for y in range(1,q)}
print("Lap on interior:",{pt:lap(g,*pt) for pt in sorted(I)})
Y={(2,2),(3,2),(3,3),(2,3)}
box={(x,y) for x in range(-1,q+2) for y in range(-1,q+2)}
print("simply connected:",connected(box-Y))
print("Y∩I nonempty:",Y&I)
B=Y-I
print("Y\\I connected:",connected(B)," meets E_i:",[i+1 for i in range(4) if B&E[i]])
for x in Y&I: print("x",x,"Lap g",lap(g,*x),"Lap 1_Y",lapY(Y,*x),"diff",lap(g,*x)-lapY(Y,*x),"(Claim needs >1)")
# What the Proposition actually needs: no nonempty Y inside the interior with Lap(g-1_Y)<=1 on Y. Brute force for small q.
def interior_rigid(p,q):
    g=tile(p,q); I=[(x,y) for x in range(1,q) for y in range(1,q)]
    # burning: greatest valid Y
    Y=set(I); ch=True
    while ch:
        ch=False
        for pt in list(Y):
            if lap(g,*pt)-lapY(Y,*pt)>1: Y.discard(pt); ch=True
    return not Y
from math import gcd
bad=[(p,q) for q in range(1,41) for p in range(0,q+1) if gcd(p,q)==1 and not interior_rigid(p,q)]
print("interior rigidity (what Prop 4.3 needs) fails for q<=40:",bad)
