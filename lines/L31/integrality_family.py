"""L31: integrality test along the free P1 family (RECURSION.md 2.7). For W in the table: P0 = tangent cell
(-(W+1), -(c+1)); P1 = tangent cell (A1, B1) with A1 = A0 - (B0 + B1 - 1)/2 (zero saddle with P0), B1 within 8 of the
actual value. Generates Q(1/2) from wall tangency (-1/8) + zero saddles with P0 and P1, applies the geometric branch rule,
and prints the selected (beta_x, beta_y, gamma + o) in L29 convention.
usage: python3 lines/L31/integrality_family.py W B1_actual      (e.g. 1000 -325; 600 -195)"""
import sympy as sp, json, gzip, sys
x,y=sp.symbols('x y'); R=sp.Rational; b1,b2,g=sp.symbols('b1 b2 g')
T=lambda n:n*(n+1)//2
W=int(sys.argv[1]); d={json.loads(l)['W']:json.loads(l) for l in gzip.open('__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"data/feats.jsonl.gz")','rt')}[W]; c=d['c']
def Pcell(k,a,b,e): return x**2 + y**2/2 - k*x*y + a*x + (b-R(1,2))*y + e
def saddle(E1,E2):
    D=sp.expand(E1-E2); s=sp.solve([sp.diff(D,x),sp.diff(D,y)],[x,y],dict=True)[0]; return sp.expand(D.subs(s)),(s[x],s[y])
def walltan(E):
    e0=sp.expand(E.subs(x,0)); ys=sp.solve(sp.diff(e0,y),y)[0]; return sp.expand(e0.subs(y,ys)+R(1,8)), ys
A0,B0=-(W+1),-(c+1); P0=Pcell(0,A0,B0,T(-B0))
true_B1=int(sys.argv[2])
for B1 in range(true_B1-8,true_B1+9):
    if (B0+B1-1)%2: continue
    A1=A0-(B0+B1-1)//2; P1=Pcell(1,A1,B1,T(-B1))
    E=x**2 + R(-1,2)*x*y + R(1,8)*y**2 + b1*x + b2*y + g
    sols=[s for s in sp.solve([walltan(E)[0],saddle(E,P0)[0],saddle(E,P1)[0]],[b1,b2,g],dict=True) if all(v.is_rational for v in s.values())]
    yw0=walltan(P0)[1]; yw1=walltan(P1)[1]; picked=[]
    for s in sols:
        Es=E.subs(s); yw=walltan(Es)[1]; p0=saddle(Es,P0)[1]; p1=saddle(Es,P1)[1]
        if min(yw0,yw1)<yw<max(yw0,yw1) and p0[0]>0 and p1[0]>0: picked.append(s)
    print(B1, A1, '(true)' if B1==true_B1 else '      ', [(str(s[b1]),str(s[b2]),str(s[g])) for s in picked])
