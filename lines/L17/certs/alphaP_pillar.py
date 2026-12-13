"""L17: pillar-regime extension of lines/L11/alphaP_proof.py (copied; only the eps range changed).
Pillar level k = 0 (m = -1) has eps in [0, 1] (L17 NOTES 3.2); m <= -2 has eps <= tau^-2 (L11's run).
Case 3 = eps in [0, 1]: 1D Bernstein in e on [0, 1] (exact mod the cubic), with adaptive bisection of [0, 1] when a
single Bernstein box does not decide. Log: alphaP_pillar.log.  Original docstring follows.
L11: (alpha_P) interior part: left-wall containers and seam-P containers of all unit intervals have pairwise
disjoint interiors. Exits nonzero on failure. Log: alphaP_proof.log.
P container of I_m = [m, m+1] (r = 1): S(m) + dX L_X Pi_X + dY L_Y Pi_Y (Minkowski sum, sec. 2.5); its vertices are
among the 49 sums of mode-pentagon vertices. Left-wall container of [n, n+1]: the wall heptagon of sec. 1.5 with
(along, height) = (eta, xi), touches v_n = (tau X(n) + Y(n)/tau)/2.
 n <= m-1: (A) every left-wall container of [m-1, m] has xi <= Dv_(m-1) <= S_xi(m) <= xi on the P container;
   for n < m-1 the heights Dv_n are smaller (Dv_n = v_(n+1) - v_n increases with n, checked);
 n >= m+1: (B) every P-container vertex has eta <= v_(m+1), the bottom of those wall strips;
 n = m: (C) the line through the shared contact z with direction (1, 1) (the shared tangent ray): wall vertices on
   one closed side, P-container vertex sums on the other; z^P = z_wall exactly.
eps-normalisation as in alpha_proof.py.
"""
import os, sys
import numpy as np
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "L11"))
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "alphaP_pillar.log"), "w")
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
r = sp.Integer(1)
D2 = (6 * t**2 + 10 * t + 4) * r**2 + (17 * t**2 + 17 * t + 10) * r + (6 * t**2 + 10 * t + 4)
cc = t * (t + 1) / D2
Hv = [(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]
def pent(mode):
    if mode == "X": zab = (t / (t + r), (r * t + 1) / (t + r)); L = r * t + 1; sh = lambda p: (2 * p[0], 2 * (p[1] - p[0]))
    else: zab = (1 / (1 + r * t), (r + t) / (1 + r * t)); L = r + t; sh = lambda p: (2 * p[0], 2 * (p[1] + p[0]))
    hx = [(zab[0] + sh((cc * L * h[0], cc * L * h[1]))[0], zab[1] + sh((cc * L * h[0], cc * L * h[1]))[1]) for h in Hv]
    zb, ca, zam, cm, zmb, cb = hx
    lx = lambda a, b, x: a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])
    V = [(0, 0), (1, 0), (1, lx(cb, zmb, 1)), cb, zb, ca, (0, lx(zam, ca, 0))]
    real = (lambda p: (p[0] / 2, (p[1] + p[0]) / 2)) if mode == "X" else (lambda p: (p[0] / 2, (p[1] - p[0]) / 2))
    return [real(p) for p in V], real(zb)
PX, zX = pent("X"); PY, zY = pent("Y")
Sa = Spt(X0 * lam, e * Y0 * mu); dX = X0 * (1 - lam); dY = e * Y0 * (1 - mu)
SUMS = [(Sa[0] + dX * u[0] + dY * v[0], Sa[1] + dX * u[1] + dY * v[1]) for u in PX for v in PY]
zP = (Sa[0] + dX * zX[0] + dY * zY[0], Sa[1] + dX * zX[1] + dY * zY[1])
def vv(i): return (t * X0 * lam**(1 - i) + e * Y0 * mu**(1 - i) / t) / 2      # v_(m+i), m = -1-k
def lw(i):
    va, vb = vv(i), vv(i + 1); Dv = vb - va
    zab = (va + Dv / 2, Dv); hp = lambda h: (zab[0] + Dv / 6 * h[0], zab[1] + Dv / 6 * h[1])
    ca, zam, zmb, cb = hp((-1, -1)), hp((-2, -3)), hp((2, -3)), hp((1, -1))
    lx = lambda a, b, x: a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])
    W = [(va, sp.Integer(0)), (vb, sp.Integer(0)), (vb, lx(cb, zmb, vb)), cb, zab, ca, (va, lx(zam, ca, va))]
    return [(p[1], p[0]) for p in W], (zab[1], zab[0]), Dv     # (xi, eta)
def nonneg_case(ex, case):
    ex = sp.together(ex)
    if case == 1:
        v = red(sp.together(ex.subs(e, 1))); return v == 0 or bool(arbval(v) >= 0)
    if case == 3: return cover01(ex)
    ok, _ = C.nonneg(sp.together(ex.subs(e, s / t**2))); return ok
def cover01(ex, e0=sp.Integer(0), e1=sp.Integer(1), depth=5):
    ok, _ = C.nonneg(sp.together(ex.subs(e, e0 + s * (e1 - e0))))
    if ok: return True
    if depth == 0: return False
    em = (e0 + e1) / 2
    return cover01(ex, e0, em, depth - 1) and cover01(ex, em, e1, depth - 1)
for case, name in ((3, "eps in [0, 1] (pillar, m = -1)"),):
    log(f"=== {name}")
    Wm1, _, Dvm1 = lw(-1)
    check(nonneg_case(Sa[0] - Dvm1, case), "(A) Dv_(m-1) <= S_xi(m)")
    check(nonneg_case(lw(0)[2] - Dvm1, case), "(A) Dv_(m-1) <= Dv_m (heights increase with n; by self-similarity also for all n <= m-1)")
    okA = all(nonneg_case(Sa[0] - p[0], case) for p in Wm1)
    check(okA, "(A) all left-wall vertices of [m-1, m] have xi <= S_xi(m)")
    okP = all(nonneg_case(p[0] - Sa[0], case) for p in SUMS)
    check(okP, "(A) all P-container vertex sums have xi >= S_xi(m)")
    okB = all(nonneg_case(vv(1) - p[1], case) for p in SUMS)
    check(okB, "(B) all P-container vertex sums have eta <= v_(m+1)")
    W0, zw, _ = lw(0)
    check(red(sp.together(zw[0] - zP[0])) == 0 and red(sp.together(zw[1] - zP[1])) == 0, "z_wall(m) = z^P(m) identically in eps")
    side = lambda p: (p[1] - zw[1]) - (p[0] - zw[0])
    check(all(nonneg_case(side(p), case) for p in W0), "(C) left-wall vertices: eta - xi >= const")
    check(all(nonneg_case(-side(p), case) for p in SUMS), "(C) P-container vertex sums: eta - xi <= const")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
