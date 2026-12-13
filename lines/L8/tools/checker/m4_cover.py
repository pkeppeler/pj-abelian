import sys, pickle
sys.path.insert(0, "__REPO__/lines/L11")
exec(open("ys_base2.py").read())
import sympy as sp
gS = sp.symbols('g'); CUBG = gS**3 - gS**2 - 6*gS - 8
def redg(e): return sp.rem(sp.expand(e), CUBG, gS)
def tosig(e): return redg(sp.sympify(e).subs(t, gS/2))
def ff(P): return sp.Integer(0) + sum(sp.Rational(int(c.p), int(c.q))*t**m[0]*s**m[1] for m, c in zip(P.monoms(), P.coeffs()))
def lst(e):
    Pp = sp.Poly(sp.expand(e), s, gS)
    if Pp.is_zero: return []
    rows = []
    for i in range(Pp.degree(s)+1):
        c = tuple(int(Pp.coeff_monomial(s**i*gS**k)) for k in range(3))
        rows.append([c] if c != (0,0,0) else [])
    while rows and rows[-1] == []: rows.pop()
    return rows
curve = {0: ("R4", -3, "band0"), 21: ("Q4", 4, "last"), 23: ("R4", -3, "curve"), 25: ("P4", -2, "curve"),
         27: ("L4", -1, "curve"), 29: ("Q0", 0, "curve"), 31: ("Q1", 1, "curve"), 33: ("Qhi", 2, "curve"), 35: ("Q3", 3, "curve")}
out = {}
r_ = s/(1-s)
for k, (nm, j, kind) in curve.items():
    c0, c1 = CURVES[nm]
    C0, C1 = tosig(ff(c0)), tosig(ff(c1))
    kk = sp.ilcm(*[sp.Rational(c).q for e in (C0, C1) for c in sp.Poly(e, s, gS).coeffs()])
    gN, gD = sp.expand(-kk*C0), sp.expand(kk*C1)   # g = -c0/c1
    # sanity: Q(s, g) = rho0 tau^(2j) numerically
    tv = 1.7148059167339865; sv = 0.37
    num = lambda e: float(e.subs({gS: 2*tv, s: sv}))
    g = num(gN)/num(gD); r = sv/(1-sv)
    Q = g/(1-g)*(r+tv)/(r*tv+1); rho0 = 2+tv-tv**2
    print(k, nm, j, Q / (rho0*tv**(2*j)))
    out[k] = dict(j=j, kind=kind, gN=lst(gN), gD=lst(gD))
pickle.dump(out, open("m4_cover.pkl", "wb"))
