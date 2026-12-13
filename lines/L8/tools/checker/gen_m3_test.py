import sympy as sp, pickle
exec(open("ybuild.py").read())
exec(open("m3_helpers.py").read().split("defs=[];")[0].split('exec(open("ybuild.py").read())')[1])  # helpers: redg, cancel_lit, lean_p2
defs=[]
def emit_lit(name, f):
    defs.append(f"def {name}_n : P2 := {lean_p2(f.n)}\ndef {name}_d : P2 := {lean_p2(f.d)}")
    return f"(RE.lit {name}_n {name}_d)"
B=pickle.load(open("m3b.pkl","rb"))
gS=g
def emit_pt(nm, X, Y, W):
    defs.append(f"def {nm}X : P2 := {lean_p2(X)}\ndef {nm}Y : P2 := {lean_p2(Y)}\ndef {nm}W : P2 := {lean_p2(W)}")
for nm,(X,Y,W) in B["pts"].items(): emit_pt(nm, X, Y, W)
rR = lift(s)/(1-lift(s)); Q=lift(q)
a1=cancel_lit(1+rR); a2=cancel_lit(sXR(rR,T)*(1-Q)); a3=cancel_lit(sYR(rR,T)*Q)
A=[emit_lit("gLa1",a1), emit_lit("gLa2",a2), emit_lit("gLa3",a3)]
# check mirror values equal HOM values
G=hexYR(T,a1,a2,a3,(lift(0),lift(0)),4)
X,Y,W=B["pts"]["gLmb"]
for comp,Z in ((G[0],X),(G[1],Y)):
    assert redg(sp.expand(comp.n.as_expr()*W - Z*comp.d.as_expr()))==0
# cross and band
P=lambda e: sp.Poly(sp.expand(e), s, q, g)
pts=B["pts"]
def cross(a,b,x):
    Xa,Ya,Wa=pts[a]; Xb,Yb,Wb=pts[b]; Xx,Yx,Wx=pts[x]
    return redg(sp.expand((Xb*Wa-Xa*Wb)*(Yx*Wa-Ya*Wx)-(Yb*Wa-Ya*Wb)*(Xx*Wa-Xa*Wx)))
C=cross("Sb","Sa","gLmb")
w=sp.symbols('w'); Qn,Qd=B["Qn"],B["Qd"]
Cp=sp.Poly(C,q); assert Cp.degree()<=2
Csub=redg(sp.expand(sum(Cp.coeff_monomial(q**j)*Qn**j*Qd**(2-j) for j in range(3))))
D=pickle.load(open("ys_leaves.pkl","rb"))
t=sp.symbols('t')
Pred=sp.sympify(D["OUT"][("S3","gLmb","P")][1][0]["p"].replace('^','**'))
Leaf=redg(sp.expand(Pred).subs(t,g/2))
kL=sp.ilcm(*[sp.Rational(c).q for c in sp.Poly(Leaf,s,w,g).coeffs()]); Leaf=sp.expand(kL*Leaf)
r=sp.cancel(Csub/Leaf); print("ratio", r)
r=sp.Rational(r); k1,k2=r.q, r.p   # k1*Csub = k2*Leaf
assert redg(sp.expand(k1*Csub-k2*Leaf))==0
eps = 1 if k2>0 else -1
k1,k2 = k1, k2*eps   # use C' = eps*C: k1*eps*Csub = k2*eps... handled below
print("k1,k2,eps",k1,k2,eps)
pickle.dump(dict(defs=defs,A=A,Qn=lean_p2(Qn,w),Qd=lean_p2(Qd,w),Leaf=lean_p2(Leaf,w),k1=k1,k2=k2,eps=eps),open("m3c.pkl","wb"))
