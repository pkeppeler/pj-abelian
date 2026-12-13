"""M3 prototype: point lemmas for Sa, Sb, gLmb and the band-0 test orient(Sb, Sa, gLmb) through the checker."""
import sympy as sp, pickle, sys
exec(open("ybuild.py").read())   # F class, builders
CUBG = g**3-g**2-6*g-8
s_, q_ = s, q
def redg(e): return sp.rem(sp.expand(e), CUBG, g)
def cancel_lit(f):
    e=sp.cancel(f.n.as_expr()/f.d.as_expr())
    n,d=sp.fraction(sp.together(e))
    n,d=redg(n),redg(d)
    # integer coefficients
    L=sp.ilcm(*([sp.Rational(c).q for c in sp.Poly(n,s,q,g).coeffs()]+[sp.Rational(c).q for c in sp.Poly(d,s,q,g).coeffs()]))
    return lit(sp.expand(n*L), sp.expand(d*L))
def lean_p2(P, v2=q):
    """P: Poly/expr in (s, v2, g) -> Lean P2 literal (rows over s, entries over v2)."""
    e=sp.expand(P.as_expr() if hasattr(P,'as_expr') else P)
    Pp=sp.Poly(e, s, v2, g)
    if Pp.is_zero: return "[]"
    ds=Pp.degree(s); dw=max(Pp.degree(v2),0)
    rows=[]
    for i in range(ds+1):
        row=[]
        for j in range(dw+1):
            c=[Pp.coeff_monomial(s**i*v2**j*g**k) for k in range(3)]
            assert all(sp.Rational(x).q==1 for x in c), c
            row.append("⟨%d, %d, %d⟩"%tuple(int(x) for x in c))
        while row and row[-1]=="⟨0, 0, 0⟩": row.pop()
        rows.append("["+", ".join(row)+"]")
    while rows and rows[-1]=="[]": rows.pop()
    return "["+", ".join(rows)+"]"
defs=[]; 
def emit_lit(name, f):
    defs.append(f"def {name}_n : P2 := {lean_p2(f.n)}\ndef {name}_d : P2 := {lean_p2(f.d)}")
    return f"(RE.lit {name}_n {name}_d)"
rR = lift(s)/(1-lift(s))
Q=lift(q)
o=(lift(0),lift(0))
# args for left child
a1=cancel_lit(1+rR); a2=cancel_lit(sXR(rR,T)*(1-Q)); a3=cancel_lit(sYR(rR,T)*Q)
A1=emit_lit("gLa1",a1); A2=emit_lit("gLa2",a2); A3=emit_lit("gLa3",a3)
G=hexYR(T,a1,a2,a3,o,4)
gx=cancel_lit(G[0]); gy=cancel_lit(G[1])
GX=emit_lit("gLmbx",gx); GY=emit_lit("gLmby",gy)
Sb=contYR(T,rR,1-Q,Q,o,6)
sbx=cancel_lit(Sb[0]); sby=cancel_lit(Sb[1])
SBX=emit_lit("Sbx",sbx); SBY=emit_lit("Sby",sby)
sax=cancel_lit(o[0]); say=cancel_lit(o[1])
SAX=emit_lit("Sax",sax); SAY=emit_lit("Say",say)
# orient of lits (exact kernel norm)
def orientF(p,qq,x): return (qq[0]-p[0])*(x[1]-p[1])-(qq[1]-p[1])*(x[0]-p[0])
OR=orientF((sbx,sby),(sax,say),(gx,gy))
N=OR.n.as_expr(); Dd=OR.d.as_expr()
print("orient N deg", sp.Poly(N,s,q,g).degree(s), sp.Poly(N,s,q,g).degree(q), "D deg", sp.Poly(Dd,s,q,g).degree(s), sp.Poly(Dd,s,q,g).degree(q))
# band 0: q = w * (-c0/c1)
t,w=sp.symbols('t w')
c0=sp.sympify(open("c0.txt").read()); c1=sp.sympify(open("c1.txt").read())
tog=lambda e: redg(sp.expand(e.subs(t, g/2)))
Qn=tog(-w*c0); Qd=tog(c1)
# make integer: scale Qn,Qd by common L
Lq=sp.ilcm(*[sp.Rational(c).q for c in sp.Poly(Qn,s,w,g).coeffs()+sp.Poly(Qd,s,w,g).coeffs()])
Qn=sp.expand(Qn*Lq); Qd=sp.expand(Qd*Lq)
nq=max(sp.Poly(N,s,q,g).degree(q), sp.Poly(Dd,s,q,g).degree(q))
def subst(P):
    Pp=sp.Poly(sp.expand(P), q)
    return redg(sum(Pp.coeff_monomial(q**j)*Qn**j*Qd**(nq-j) for j in range(nq+1)))
Ns=subst(N); Ds=subst(Dd)
# leaf
D=pickle.load(open("ys_leaves.pkl","rb"))
Pred=sp.sympify(D["OUT"][("S3","gLmb","P")][1][0]["p"].replace('^','**'))
Lf=sp.Poly(Pred,t,s,w); LL=sp.ilcm(*[sp.Rational(c).q for c in Lf.coeffs()])
Leaf=redg(sp.expand(4*Pred*LL).subs(t,g/2))
# ratio (Ns/Ds)/Leaf -> A/B in Q(g)(s,w); compute with g symbolic then reduce
print("cancelling ratio..."); sys.stdout.flush()
R=sp.cancel(sp.together(Ns/(Ds*Leaf)))
An,Bd=sp.fraction(R)
An=redg(An); Bd=redg(Bd)
LA=sp.ilcm(*[sp.Rational(c).q for c in sp.Poly(An,s,w,g).coeffs()+sp.Poly(Bd,s,w,g).coeffs()])
An=sp.expand(An*LA); Bd=sp.expand(Bd*LA)
chk=redg(sp.expand(Ns*Bd - Leaf*An*Ds))
print("identity residual zero:", chk==0, "A deg", sp.Poly(An,s,w,g).degree(s), "B deg", sp.Poly(Bd,s,w,g).degree(s))
pickle.dump(dict(defs=defs, A1=A1,A2=A2,A3=A3,GX=GX,GY=GY,SBX=SBX,SBY=SBY,SAX=SAX,SAY=SAY,
  Qn=lean_p2(Qn,w),Qd=lean_p2(Qd,w),An=lean_p2(An,w),Bd=lean_p2(Bd,w),Leaf=lean_p2(Leaf,w),nq=nq),open("m3_data.pkl","wb"))
