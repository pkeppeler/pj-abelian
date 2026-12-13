import sys, pickle
sys.path.insert(0, __import__("os").environ.get("REPO", "../../../..") + "/lines/L11")
exec(open("ys_base.py").read())
import sympy as sp
gS=sp.symbols('g')
CUBG=gS**3-gS**2-6*gS-8
def tosig(e):  # sympy expr in t,s,q -> in g (sigma), reduced
    return sp.rem(sp.expand(sp.sympify(e).subs(t, gS/2)), CUBG, gS)
def from_flint(P):
    return sp.Integer(0)+sum(sp.Rational(int(c.p), int(c.q))*t**m[0]*s**m[1]*q**m[2] for m,c in zip(P.monoms(),P.coeffs()))
out={}
for nm in ["Sa","Sb","gLmb"]:
    X,Y,W,Wd=HOM[nm]
    Xs,Ys,Ws=[tosig(from_flint(P)) for P in (X,Y,W)]
    k=sp.ilcm(*[sp.Rational(c).q for e in (Xs,Ys,Ws) for c in sp.Poly(e,s,q,gS).coeffs()])
    out[nm]=tuple(sp.expand(k*e) for e in (Xs,Ys,Ws))
    print(nm, "W", sp.factor(Wd), "Wsign", WSIGN[nm], "deg X", sp.Poly(Xs,s,q,gS).degree(s))
# band 0
(a0,a1),(b0,b1)=BOUND[0],BOUND[1]
print("BOUND0", BOUND[0])
c0=tosig(from_flint(b0)); c1=tosig(from_flint(b1))
w=sp.symbols('w')
Qn=sp.expand(-c0*w); Qd=sp.expand(c1)
kq=sp.ilcm(*[sp.Rational(c).q for e in (Qn,Qd) for c in sp.Poly(e,s,w,gS).coeffs()])
Qn=sp.expand(kq*Qn); Qd=sp.expand(kq*Qd)
pickle.dump(dict(pts=out,Qn=Qn,Qd=Qd,WSIGN={k:WSIGN[k] for k in ["Sa","Sb","gLmb"]}),open("m3b.pkl","wb"))
