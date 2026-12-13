"""L31: machine proof that the local laws leave a free integer at every mirror level, for ALL W and k (sympy).
Pieces (extract.py conventions, k symbolic): v = (W+1)x + Q + a x + b y + e on a cell, with
   Q_Y(k) = -x(x-1)/2 + y^2 - k x y,     Q_P(k) = y(y-1)/2 - k x y.
Local laws (sec. 2.2-2.4, L24):
  (T)  wall touch: a Y cell has e = T(-a-1) (touches the top data at x = -a); a P cell has e = T(-b) (side wall, y = -b);
  (Z)  zero saddle: the difference of two neighbouring piece functions is an indefinite quadratic whose critical value
       is 0 (it factors into two lattice lines). Neighbours: Y_k-Y_{k+1}, P_k-P_{k+1} (chains), P_k-Y_k (rung).
Theorem [proved below, symbolically in W, k, a1, b1, a]. Let level k+1 be a mirror pair: Y_{k+1} = (a1, b1, T(-a1-1)),
P_{k+1} = (b1, a1 + 1, T(-a1-1)). For EVERY integer a with a + a1 odd put
   b = b1 + (a + a1 + 1)/2,   Y_k = (a, b, T(-a-1)),   P_k = (b, a + 1, T(-a-1)).
Then all of (T) for the four records, (Z) for Y_k-Y_{k+1}, P_k-P_{k+1} and P_k-Y_k hold, and level k is again a mirror
pair. Hence the set of level-k data satisfying every law is at least the one-parameter family indexed by a, and by
induction the data at levels k, k-1, ... carry one free integer each.
Range: the laws themselves impose no bound. The geometric conditions we can justify (contacts inside the half strip and
ordered along the wall: 0 < -a1 < -a <= W/2 + 1 on the top wall, 0 < -(a1+1) < -(a+1) on the side wall) still leave
about (W/2 + 1 + a1)/2 values of a, i.e. Theta(W) when the level k+1 contact is o(W).
What this rules out: any rule that decides level k (or c, via c = 2W + 2a1 + b1 at level 1) using only (T) and (Z) on
the ladder pieces, integrality and parity, and the contact ordering above. With the earlier no-go for contact-set Lap
tests (sec. 2.7, blind no-go), no rule built from these local laws determines c.
What it does not rule out: global minimality (the completion/removable-set test that does decide, sec. 2.7);
inequality constraints (each piece lying weakly above U* on its domain, L29 Thm 3); consistency of the Ford/Farey web
generated from a candidate ladder; piece-level completions; cross-level scaling laws (a_k ~ lambda a_{k+1} + O(1)).
usage: python3 lines/L31/lawfamily_proof.py"""
import sympy as sp
x,y,W,k,a1,b1,a=sp.symbols('x y W k a1 b1 a')
T=lambda n:n*(n+1)/2
QY=lambda k:-x*(x-1)/2+y**2-k*x*y
QP=lambda k:y*(y-1)/2-k*x*y
def fY(k,c): return (W+1)*x+QY(k)+c[0]*x+c[1]*y+c[2]
def fP(k,c): return (W+1)*x+QP(k)+c[0]*x+c[1]*y+c[2]
def zero_saddle(D):
    """critical value of the quadratic D and its Hessian determinant"""
    D=sp.expand(D); sol=sp.solve([sp.diff(D,x),sp.diff(D,y)],[x,y],dict=True)
    H=sp.hessian(D,(x,y)); det=sp.simplify(H.det())
    assert len(sol)==1, sol
    return sp.simplify(D.subs(sol[0])), det
b=b1+(a+a1+1)/2
Y1=(a1,b1,T(-a1-1)); P1=(b1,a1+1,T(-(a1+1)))
Yk=(a,b,T(-a-1));    Pk=(b,a+1,T(-(a+1)))
ok=True
# (T) wall touch: by construction e = T(-a-1) for Y and e = T(-b) for P; check P's constants equal T(-a-1) form used
for name,c,e in (('Y_{k+1}',Y1,T(-a1-1)),('P_{k+1}',P1,T(-(a1+1))),('Y_k',Yk,T(-a-1)),('P_k',Pk,T(-(a+1)))):
    assert sp.simplify(c[2]-e)==0
print('(T) wall touch holds for all four records by construction (constants = T(.) of the wall contact).')
for name,D in (('Y_k - Y_{k+1} (chain)',fY(k,Yk)-fY(k+1,Y1)),('P_k - P_{k+1} (chain)',fP(k,Pk)-fP(k+1,P1)),('P_k - Y_k (rung)',fP(k,Pk)-fY(k,Yk))):
    val,det=zero_saddle(D)
    print(f'(Z) {name}: Hessian determinant {det} (indefinite iff < 0), critical value {val}')
    ok&= (val==0) and bool(sp.simplify(det)<0) if det.is_number else (val==0)
# Level k is again a mirror pair: P_k = (b, a+1) with b = Y_k's second slope, a+1 = Y_k's first slope + 1.
print('level k mirror pair: P_k slopes = (b_Y, a_Y + 1):', Pk[0]==Yk[1] and sp.simplify(Pk[1]-(Yk[0]+1))==0)
# integrality: b is an integer iff a + a1 is odd; the constants T(.) are integers for integer arguments.
print('integrality: b - b1 = (a + a1 + 1)/2, an integer iff a + a1 is odd; constants T(n) are integers.')
print('THEOREM', 'PROVED' if ok else 'FAILED', ': for all W, k, integers a1, b1 and every integer a with a + a1 odd, the mirror'
      ' level-k data satisfy every wall touch and every zero-saddle law; one free integer per level.')
