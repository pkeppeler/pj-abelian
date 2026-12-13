"""L31: generation and over-determination tests on the side-wall Farey web, with the exact laws of w600_contacts.py
(sympy; about 2-5 min).
(1) Generation: Q(1/2) (Hessian U = (2, 1/4, -1/2)) from wall tangency (R1') + zero saddles with P0 (record #0) and P1
    (records #3, #6) of L29's W = 600 data. Prints all solutions; one of them must be record #11.
(2) Over-determination: let P1 run over its one-parameter family on the ladder (tangent cell (A1, B1) with a zero
    saddle against P0; A1 = A0 - (B0 + B1 - 1)/2). Rebuild Q(1/2) from (wall, P0, P1) and Q(1/3) from (wall, P0, Q(1/2)),
    then the trace-1/12 piece T (U Hessian (7/4, 1/3, -1/2), o = -41/144) from its contacts with P0, P1 and Q(1/2).
    Check its fourth contact, with Q(1/3).
    RESULT: INCONCLUSIVE. Each solve has up to 4 rational branches, and some branch combination gives residual 0 for
    every B1. But at the actual B1 = -195, L29's T (record #18, beta (-390, -101)) is not on any zero-residual combination.
    It touches the Q(1/2) version #9, which is generated from (wall, P1, Q(1/3)), not from (wall, P0, P1) (#11).
    The test needs the version/defect combinatorics, not just the Hessians.
usage: python3 lines/L31/w600_overdet.py [path to w600_pieces.json]"""
import sympy as sp, json, sys, os
here=os.path.dirname(os.path.abspath(__file__))
path=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'../L29/data/w600_pieces.json')
P=json.load(open(path))['pieces']
x,y=sp.symbols('x y'); R=sp.Rational; b1,b2,g=sp.symbols('b1 b2 g')
def rec(i,o=None):
    p=P[i]; a,b,c=[R(t) for t in p['A']]; bx,by=[R(t) for t in p['beta']]
    o=min(R(v) for v in p['p'].values()) if o is None else o
    return a*x**2/2+c*x*y+b*y**2/2+bx*x+by*y+R(p['gamma'])+o
def saddle(E1,E2):
    D=sp.expand(E1-E2); s=sp.solve([sp.diff(D,x),sp.diff(D,y)],[x,y],dict=True)[0]; return sp.expand(D.subs(s))
def walltan(E):
    e0=sp.expand(E.subs(x,0)); ys=sp.solve(sp.diff(e0,y),y)[0]; return sp.expand(e0.subs(y,ys)+R(1,8))
def solve3(H,conds):
    E=H[0]*x**2/2+H[2]*x*y+H[1]*y**2/2+b1*x+b2*y+g
    return [(E.subs(s),s) for s in sp.solve([c(E) for c in conds],[b1,b2,g],dict=True) if all(v.is_rational for v in s.values())]
HQ2=(2,R(1,4),R(-1,2)); HQ3=(2,R(1,9),R(-1,3)); HT=(R(7,4),R(1,3),R(-1,2))
E0=rec(0)
print('(1) target record #11: beta', P[11]['beta'], ' gamma + min p =', R(P[11]['gamma'])-R(3,16))
for j in (3,6):
    Ej=rec(j); print(f'    from (wall, #0, #{j}):', [ {str(k):str(v) for k,v in s.items()} for _,s in solve3(HQ2,[walltan,lambda E:saddle(E,E0),lambda E:saddle(E,Ej)])])
T=lambda n:n*(n+1)//2
def Pk(k,A,B): return x**2+y*(y-1)/2-k*x*y+A*x+B*y+T(-B)
A0,B0=-601,-410
assert sp.expand(Pk(0,A0,B0)-E0)==0, 'record #0 is the tangent cell (-601, -410)'
print('(2) residual of the T - Q(1/3) contact, minimised over the rational branches, as P1 runs over its family:')
for B1 in range(-201,-188,2):
    A1=A0-(B0+B1-1)//2; P1=Pk(1,A1,B1); assert saddle(E0,P1)==0
    best=None
    for Q2,_ in solve3(HQ2,[walltan,lambda E:saddle(E,E0),lambda E:saddle(E,P1)]):
        Q3s=solve3(HQ3,[walltan,lambda E:saddle(E,E0),lambda E:saddle(E,Q2)])
        Ts=solve3(HT,[lambda E:saddle(E,E0),lambda E:saddle(E,P1),lambda E:saddle(E,Q2)])
        for Q3,_ in Q3s:
            for Tp,_ in Ts:
                r=saddle(Tp+R(-41,144)*0,Q3)
                best=r if best is None or abs(r)<abs(best) else best
    print(f'    B1 = {B1} (A1 = {A1}{", the actual P1" if B1==-195 else ""}): min |residual| = {best}')
