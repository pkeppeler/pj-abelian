# Independent check of the smallest counterexample to Lemma 10.2 (l.web) of arXiv 1309.3267v4, as literally stated.
# Uses only formulas printed in the paper:
#   Lemma 4.5 (diamond odometer g_k on T_k), Prop. 5.4 (Ford lattice vectors), Lemma 5.1(c), and the
#   definition of subtile-lattice adjacency in Sec. 9.  No code from the rest of this repository.
# Setting, in the coordinates of the paper's Sec. 4:  diamond circle k = 2, curvature 12.
from fractions import Fraction as F
k=2
def g(x1,x2): return abs(x1)*(abs(x1)-1)//2 - ((x1-x2)**2)//4            # Lemma 4.5, valid on T_k
def inT(x1,x2): return max(abs(x1),abs(x2-k),abs(x1)+abs(x2-k)-1)<=k     # T_k (vertex set)
# h1 = restriction to the 2x2 block [-1,1]x[0,2]  (a tile of the curvature-4 circle D = (4, 1+4i), Ford 1/2)
# h2 = restriction to the unit square [1,2]x[1,2] (a tile of the unit circle (1,1))
T1={(a,b) for a in range(-1,2) for b in range(0,3)}
T2={(a,b) for a in range(1,3) for b in range(1,3)}
assert all(inT(*p) for p in T1|T2)
# h1 is a translation (in the paper's sense: shift plus affine function) of the Ford odometer g_{1,2}(x)=ceil(x1 x2/2)
assert all(g(a,b) - (-(-((a+1)*b)//2)) == -b for (a,b) in T1)
def slope(T):
    sx=sy=F(0); n=0
    for (a,b) in T:
        if {(a+1,b),(a,b+1),(a+1,b+1)}<=T:
            sx+=F(g(a+1,b)-g(a,b)+g(a+1,b+1)-g(a,b+1),2); sy+=F(g(a,b+1)-g(a,b)+g(a+1,b+1)-g(a+1,b),2); n+=1
    return (sx/n,sy/n)
def cent(T): return (F(sum(a for a,b in T),len(T)),F(sum(b for a,b in T),len(T)))
dc=tuple(u-v for u,v in zip(cent(T2),cent(T1))); ds=tuple(u-v for u,v in zip(slope(T2),slope(T1)))
print("centroid(h2)-centroid(h1) =",dc,"  slope(h2)-slope(h1) =",ds)
# Prop. 5.4 for C0 = D = Ford circle 1/2 and its parent C2 = (1,1) = Ford 0/1:  v(C2,C0) = -q + q2 i, a(C2,C0) = p2 - p i
v_i0=complex(-2,1); a_i0=complex(0,-1)
v_0i=1j*v_i0; a_0i=-1j*a_i0                                             # Lemma 5.1(c)
ok=[s for s in range(4) if (1j**s)*(v_i0+v_0i)/2==complex(*map(float,dc)) and ((-1j)**s)*(a_i0+a_0i)/2==complex(*map(float,ds))]
print("subtile-lattice adjacent (centroid and slope relation, same s):",bool(ok),"s =",ok)
x=(1,1)
N=[(2,1),(0,1),(1,2),(1,0)]
print("x in T(h1) and T(h2):",x in T1 and x in T2,"| Nbar(x) in T(h1) u T(h2):",all(p in T1|T2 for p in N))
sq=[(1,1),(0,1),(0,0),(1,0)]   # lower-left corners of the four squares at x
unc=[s for s in sq if not {(s[0]+i,s[1]+j) for i in(0,1) for j in(0,1)}<=T1|T2]
print("squares at x not contained in T(h1) u T(h2):",unc,"-> Lemma 10.2 predicts Lap h(x) = 0")
print("actual Lap h(x) =",sum(g(*p) for p in N)-4*g(*x),"(Lemma 4.6 also gives 1 here: x is on the boundary of T_k)")
