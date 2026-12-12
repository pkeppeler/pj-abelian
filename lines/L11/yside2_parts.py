"""L11: the unit-interval ingredients of (2) for the Y side. Exits nonzero on failure. Log: yside2_parts.log.

(iv) every vertex of the Y-side octagon container U(I_n) of a unit interval [n, n+1] (r = 1) has eta > 0, and for
     n = -1 also xi < 1/2 (for n <= -2 the whole container is far inside xi < 1/2: checked too);
(iii) the root contact z^Y of [n, n+1] lies strictly below the seam graph (Lipschitz cones of exact seam points, as
     in topwall_beta3.py).
Normalisation by lam^k for [n, n+1] = [-1-k, -k]: points affine in eps = (mu/lam)^k = tau^(-2k), rho = rho_0 eps,
real values eps = 1 or eps in (0, tau^-2]. Absolute normalised coordinates: S(n) = ((X0 lam + eps Y0 mu)/2, ...).
These are the parts of (2) that need no node-level input; the rest of (2) needs contacts off the seam (S1-S4 of
ystrict_proof.py, two corner relations of which are open) and the connectivity of the union of fills.
"""
import os, sys
import numpy as np
import sympy as sp
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "yside2_parts.log"), "w")
FAIL = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); out.write(x + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)
CUB = 2 * t**3 - t**2 - 3 * t - 2
def red(e):
    n, d = sp.fraction(sp.together(e))
    return sp.rem(sp.expand(n), CUB, t) / sp.rem(sp.expand(d), CUB, t)
def arbval(e):
    n, d = sp.fraction(sp.together(e))
    def ev(p):
        p = sp.Poly(sp.expand(p), t); v = arb(0)
        for (k,), c in p.terms():
            c = sp.Rational(c); v += arb(int(c.p)) / int(c.q) * TAU**k
        return v
    return ev(n) / ev(d)
K = t**2 + t + 1; lam = t**2 / K; mu = 1 / K; X0 = (t + 1) / (t**2 + 1); Y0 = 1 - X0
def sXf(r): return t**2 * (r + t + 1) / ((r + t) * K)
def sYf(r): return (r * t + t + 1) / ((r * t + 1) * K)
e = sp.symbols("e")
C = Cert(maxdepth=14)
def pos_case(ex, case):
    if case == 1: return bool(arbval(red(sp.together(ex.subs(e, 1)))) > 0)
    ex2 = sp.together(ex.subs(e, s / t**2))
    ok, _ = C.nonneg(ex2)
    return ok and bool(arbval(ex2.subs(s, 0)) > 0) and bool(arbval(ex2.subs(s, 1)) > 0)

def Spt(X, Y): return ((X + Y) / 2, (X - Y) / 2)
Sa = Spt(X0 * lam, e * Y0 * mu); dX = X0 * (1 - lam); dY = e * Y0 * (1 - mu)
r = sp.Integer(1)
thX = t / (t + r); thY = 1 / (1 + r * t)
m = Spt(thX * dX, thY * dY); Sbrel = Spt(dX, dY)
z = (Sa[0] + m[0] + r * m[1] + (Sbrel[1] - m[1]) / r, Sa[1] + m[1])
D2 = (6 * t**2 + 10 * t + 4) * r**2 + (17 * t**2 + 17 * t + 10) * r + (6 * t**2 + 10 * t + 4)
sc = t * (t + 1) / D2 * (dX * (r * t + 1) - dY * (r + t))
H = [(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]
hexs = [(z[0] + sc * h[1], z[1] + sc * h[0]) for h in H]
ca, cb = hexs[1], hexs[5]
Sb = (Sa[0] + Sbrel[0], Sa[1] + Sbrel[1])
A = (ca[0] + (Sa[1] - ca[1]) * (r + 1), Sa[1]); B = (cb[0] + (Sb[1] - cb[1]) / (-r) * (r + 1), Sb[1])
ax = (Sb[1] + Sb[0] - Sa[1] + Sa[0]) / 2; Ap = (ax, Sa[1] + ax - Sa[0])
OCT = {"Sa": Sa, "A": A, "ca": ca, "Z": z, "cb": cb, "B": B, "Sb": Sb, "Ap": Ap}
for case, name in ((1, "eps = 1 ([-1,0])"), (2, "eps in [0, tau^-2] (n <= -2)")):
    log(f"case {name}")
    for nm, p in OCT.items():
        check(pos_case(p[1], case), f"(iv) {nm}: eta > 0")
        check(pos_case(p[0], case), f"(iv) {nm}: xi > 0")
        if case == 1 and nm == "Sb":
            check(red(sp.together((sp.Rational(1, 2) - p[0]).subs(e, 1))) == 0,
                  "(iv) Sb = S(0) lies exactly on xi = 1/2 (seam endpoint on the axis; fills avoid the seam)")
            continue
        check(pos_case(sp.Rational(1, 2) - p[0] if case == 1 else 1 / (2 * lam) - p[0], case),
              f"(iv) {nm}: xi < 1/2 (in normalised units: < 1/2 for n = -1, < lam^-k/2 with k >= 1 for n <= -2)")
# (iii) root contact below the seam: cones of exact seam points of [n, n+1] (depth 5) and of [n+1, n+2] (k >= 1)
Dp = 5
XY = [(X0 * lam, Y0 * mu), (X0, Y0)]
def rec(xa, ya, xb, yb, ka, kb, d):
    if d == 0: return
    rr = sp.Rational(kb, ka)
    xm = red(xa + sXf(rr) * (xb - xa)); ym = red(ya + sYf(rr) * (yb - ya)); XY.append((xm, ym))
    rec(xa, ya, xm, ym, ka, ka + kb, d - 1); rec(xm, ym, xb, yb, ka + kb, kb, d - 1)
rec(XY[0][0], XY[0][1], XY[1][0], XY[1][1], 1, 1, Dp)
tf = float(TAU.mid())
def fnum(ex, ev): return float(sp.N(ex.subs({t: tf, e: ev})))
for case, name in ((1, "eps = 1"), (2, "eps in [0, tau^-2]")):
    P = [((x + e * y) / 2, (x - e * y) / 2) for x, y in XY]
    if case == 2: P += [((x / lam + e * y / mu) / 2, (x / lam - e * y / mu) / 2) for x, y in XY]
    samples = [1.0] if case == 1 else list(np.linspace(0, tf**-2, 9))
    def marg(Pp): return min(fnum(Pp[1] - z[1], ev) - abs(fnum(z[0] - Pp[0], ev)) for ev in samples)
    done = False
    for Pp in sorted(P, key=lambda Pp: -marg(Pp))[:5]:
        tests = [Pp[1] - z[1] - (z[0] - Pp[0]), Pp[1] - z[1] + (z[0] - Pp[0])]
        if all(pos_case(tt, case) for tt in tests):
            done = True; break
    check(done, f"(iii) {name}: root contact z^Y strictly below the seam (best cone margin ~ {marg(sorted(P, key=lambda Pp: -marg(Pp))[0]):.4f})")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
