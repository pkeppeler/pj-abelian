"""L17: pillar-regime extension of lines/L11/yside2_parts.py (copied; eps range [0, 1] for the unit interval [-1, 0]).
In the band normalisation (X amplitude X0_band, Y amplitude e Y0_band) the pillar's axis xi = 1/2 sits at
xi_ax(e) = X0_band tau (1 - e x*)/2, x* = (tau - 1)/(tau^2 + tau) (= 1/2 at e = 1), and the Y region's lower boundary
is the seam extended by the pillar top eta = etaT on [xiL, xi_ax] (L17 NOTES 3.3).
(iv) Y-container vertices of [-1, 0]: eta > 0, xi > 0, xi < xi_ax (S(0) itself: xi <= xi_ax, equality only at e = 1).
(iii) the root contact z^Y of [-1, 0] lies strictly below the extended seam graph: per e-subinterval, below the
Lipschitz cone of one seam point or the flat cone of S(0).
Strict 1D certificates (Bernstein >= 0 on the cell plus exact positive endpoint values). Log: yside2_pillar.log.
Original docstring follows.
L11: the unit-interval ingredients of (2) for the Y side. Exits nonzero on failure. Log: yside2_parts.log.

(iv) every vertex of the Y-side octagon container U(I_n) of a unit interval [n, n+1] (r = 1) has eta > 0, and for
     n = -1 also xi < 1/2 (for n <= -2 the whole container is far inside xi < 1/2: checked too);
(iii) the root contact z^Y of [n, n+1] lies strictly below the seam graph (Lipschitz cones of exact seam points, as
     in topwall_beta3.py).
Normalisation by lam^k for [n, n+1] = [-1-k, -k]: points affine in eps = (mu/lam)^k = tau^(-2k), rho = rho_0 eps,
real values eps = 1 or eps in (0, tau^-2]. Absolute normalised coordinates: S(n) = ((X0 lam + eps Y0 mu)/2, ...).
These are the parts of (2) that need no node-level input; the rest of (2) needs contacts off the seam (S1-S4 of
ystrict_proof.py, certified on the real set) and the connectivity of the union of fills (NOTES 4.2).
"""
import os, sys
import numpy as np
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "L11"))
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "yside2_pillar.log"), "w")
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
def pos_iv(ex, e0, e1):
    ex2 = sp.together(sp.together(ex).subs(e, e0 + s * (e1 - e0)))
    ok, _ = C.nonneg(ex2)
    return ok and bool(arbval(ex2.subs(s, 0)) > 0) and bool(arbval(ex2.subs(s, 1)) > 0)
def nonneg_iv(ex, e0, e1):
    ok, _ = C.nonneg(sp.together(sp.together(ex).subs(e, e0 + s * (e1 - e0)))); return ok
def cover(f, ex, e0=sp.Integer(0), e1=sp.Integer(1), depth=5):
    if f(ex, e0, e1): return True
    if depth == 0: return False
    em = (e0 + e1) / 2
    return cover(f, ex, e0, em, depth - 1) and cover(f, ex, em, e1, depth - 1)
xs = (t - 1) / (t**2 + t)
xax = X0 * t * (1 - e * xs) / 2
check(red(sp.together(xax.subs(e, 1) - sp.Rational(1, 2))) == 0, "xi_ax(1) = 1/2 (band axis), exact")
log("case eps in [0, 1] (pillar, [-1, 0])")
for nm, p in OCT.items():
    check(cover(pos_iv, p[1]), f"(iv) {nm}: eta > 0")
    check(cover(pos_iv, p[0]), f"(iv) {nm}: xi > 0")
    if nm == "Sb":
        check(cover(nonneg_iv, xax - p[0]), "(iv) Sb = S(0): xi <= xi_ax (the pillar corner; equality only at death e = 1)")
        continue
    check(cover(pos_iv, xax - p[0]), f"(iv) {nm}: xi < xi_ax")
Dp = 5
XY = [(X0 * lam, Y0 * mu), (X0, Y0)]
def rec(xa, ya, xb, yb, ka, kb, d):
    if d == 0: return
    rr = sp.Rational(kb, ka)
    xm = red(xa + sXf(rr) * (xb - xa)); ym = red(ya + sYf(rr) * (yb - ya)); XY.append((xm, ym))
    rec(xa, ya, xm, ym, ka, ka + kb, d - 1); rec(xm, ym, xb, yb, ka + kb, kb, d - 1)
rec(XY[0][0], XY[0][1], XY[1][0], XY[1][1], 1, 1, Dp)
tf = float(TAU.mid())
def fnum(ex, ev): return float(sp.N(sp.sympify(ex).subs({t: tf, e: ev})))
P = [((x + e * y) / 2, (x - e * y) / 2) for x, y in XY]
S0 = P[1]
def tests_for(kind, Pp):
    if kind == 'flat': return [Pp[1] - z[1], Pp[1] - z[1] + (z[0] - Pp[0])]
    return [Pp[1] - z[1] - (z[0] - Pp[0]), Pp[1] - z[1] + (z[0] - Pp[0])]
def numok(kind, Pp, e0, e1):
    return min(fnum(tt, ev) for tt in tests_for(kind, Pp) for ev in np.linspace(float(e0), float(e1), 5))
def certify_on(e0, e1, depth):
    cands = sorted([('flat', S0)] + [('cone', Pp) for Pp in P], key=lambda kp: -numok(kp[0], kp[1], e0, e1))
    for kind, Pp in cands[:3]:
        if numok(kind, Pp, e0, e1) <= 0: break
        if all(pos_iv(tt, e0, e1) for tt in tests_for(kind, Pp)): return [(e0, e1, kind)]
    if depth == 0: return None
    em = (e0 + e1) / 2
    a = certify_on(e0, em, depth - 1); b = certify_on(em, e1, depth - 1) if a is not None else None
    return None if b is None else a + b
pcs = certify_on(sp.Integer(0), sp.Integer(1), 5)
check(pcs is not None, "(iii) root contact z^Y of [-1,0] strictly below the extended seam graph, all e in [0,1]: "
      + (", ".join(f"[{a},{b}]:{k}" for a, b, k in pcs) if pcs else "no cover"))
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
