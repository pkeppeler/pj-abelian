"""Generate SandpileL8/YPoints.lean: roles, ptObj, HOM data, argument fractions, point lemmas, pt_eq."""
import sys, pickle
sys.path.insert(0, __import__("os").environ.get("REPO", "../../../..") + "/lines/L11")
exec(open("ys_base2.py").read())
import sympy as sp
exec(open("ybuild.py").read())        # F class (s, q, g), builders zYR, scYR, hexYR, contYR, sXR, sYR, T, lift, lit
CUBG = g**3 - g**2 - 6*g - 8
def redg(e): return sp.rem(sp.expand(e), CUBG, g)
def tosig(e): return redg(sp.sympify(e).subs(t, g/2))
def from_flint(P): return sp.Integer(0) + sum(sp.Rational(int(c.p), int(c.q))*t**m[0]*s**m[1]*q**m[2] for m, c in zip(P.monoms(), P.coeffs()))
def ints(*es):
    k = sp.ilcm(*[sp.Rational(c).q for e in es for c in sp.Poly(e, s, q, g).coeffs()] or [1])
    return [sp.expand(k*e) for e in es]
def lean_p2(e, v2=q):
    Pp = sp.Poly(sp.expand(e), s, v2, g)
    if Pp.is_zero: return "[]"
    ds = Pp.degree(s); dw = max(Pp.degree(v2), 0); rows = []
    for i in range(ds+1):
        row = []
        for j in range(dw+1):
            c = [Pp.coeff_monomial(s**i*v2**j*g**k_) for k_ in range(3)]
            assert all(sp.Rational(x).q == 1 for x in c)
            row.append("⟨%d, %d, %d⟩" % tuple(int(x) for x in c))
        while row and row[-1] == "⟨0, 0, 0⟩": row.pop()
        rows.append("[" + ", ".join(row) + "]")
    while rows and rows[-1] == "[]": rows.pop()
    return "[" + ", ".join(rows) + "]"
def cancel_lit(f):
    e = sp.cancel(f.n.as_expr()/f.d.as_expr()); n, d = sp.fraction(sp.together(e))
    n, d = ints(redg(n), redg(d)); return lit(n, d)
HOMS = {}
for nm in HOM:
    X, Y, W, _ = HOM[nm]
    HOMS[nm] = ints(*[tosig(from_flint(P)) for P in (X, Y, W)])
# roles
P_names = NAMES["P"]; L_names = NAMES["L"]; R_names = NAMES["R"]; H_names = ["Z", "ca", "ZL", "cm", "ZR", "cb"]
roles = [("P", i, P_names[i]) for i in range(8)] + [("L", i, L_names[i]) for i in range(8)] + \
        [("R", i, R_names[i]) for i in range(8)] + [("H", i, H_names[i]) for i in range(6)] + \
        [("HL", 2, "gLam"), ("HL", 4, "gLmb"), ("HR", 2, "gRam"), ("HR", 4, "gRmb")]
print(NAMES)
# argument fractions
rR = lift(s)/(1-lift(s)); Q = lift(q); o = (lift(0), lift(0))
argsP = (T, rR, 1-Q, Q, o)
La = [cancel_lit(1+rR), cancel_lit(sXR(rR, T)*(1-Q)), cancel_lit(sYR(rR, T)*Q)]
Ra = [cancel_lit(rR/(1+rR)), cancel_lit((1-sXR(rR, T))*(1-Q)), cancel_lit((1-sYR(rR, T))*Q)]
Sm = (cancel_lit(o[0]+(sXR(rR, T)*(1-Q)+sYR(rR, T)*Q)/2), cancel_lit(o[1]+(sXR(rR, T)*(1-Q)-sYR(rR, T)*Q)/2))
defs = []
for nm_, f in (("La1", La[0]), ("La2", La[1]), ("La3", La[2]), ("Ra1", Ra[0]), ("Ra2", Ra[1]), ("Ra3", Ra[2]),
               ("Smx", Sm[0]), ("Smy", Sm[1])):
    defs.append(f"def {nm_}_n : P2 := {lean_p2(f.n.as_expr())}\ndef {nm_}_d : P2 := {lean_p2(f.d.as_expr())}")
for nm in sorted(HOMS):
    X, Y, W = HOMS[nm]
    defs.append(f"def h{nm}X : P2 := {lean_p2(X)}\ndef h{nm}Y : P2 := {lean_p2(Y)}\ndef h{nm}W : P2 := {lean_p2(W)}")
# sanity: each role's mirror value equals its HOM value
argsL = (T, La[0], La[1], La[2], o); argsR = (T, Ra[0], Ra[1], Ra[2], Sm)
def mirror(role, i):
    if role == "P": return contYR(*argsP, i)
    if role == "L": return contYR(*argsL, i)
    if role == "R": return contYR(*argsR, i)
    if role == "H": return hexYR(*argsP, i)
    if role == "HL": return hexYR(*argsL, i)
    if role == "HR": return hexYR(*argsR, i)
for (role, i, nm) in roles:
    p = mirror(role, i); X, Y, W = HOMS[nm]
    for comp, Z in ((p[0], X), (p[1], Y)):
        assert redg(sp.expand(comp.n.as_expr()*W - Z*comp.d.as_expr())) == 0, (role, i, nm)
print("all", len(roles), "roles match HOM")
pickle.dump(dict(defs=defs, roles=roles, HOMS=HOMS), open("m4_points.pkl", "wb"))
