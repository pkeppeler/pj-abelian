"""L17: pillar-regime extension of lines/L11/topwall_beta3.py (copied; only the eps range changed).
Pillar level k = 0 (unit interval [-1, 0]) has Y amplitude eps * Y0_band (after normalising X to X0_band) with
eps = x/x* in [0, 1], x = (rho-1)/(rho+1) (L17 NOTES 3.2). Levels k >= 1 have eps <= tau^-2: covered by L11's run.
Seam points: [-1, 0] only (beyond S(0) the boundary of the Y region is the pillar top eta = etaT; the cone of the seam
point S(0) gives eta < etaT there, and f extended by etaT on [xiL, 1/2] is still 1-Lipschitz: L17 NOTES 3.3).
Certificate: 1D Bernstein in e on [0, 1] (exact mod the cubic) plus exact endpoint signs. Log: topwall_beta3_eps.log.
Original docstring follows.
L11: (beta3) for the TOP wall: every top-wall LPS hexagon lies strictly below the seam graph, eta < f(xi).
Exits nonzero on failure. Log: topwall_beta3.log.

Argument. All top-wall hexagons of the unit interval [n, n+1] lie in the container Pi_Z of its root node (r = 1)
(wall_hex_proof.py, sec. 1.5), whose upper boundary is the roof polyline A, c_a, z_ab, c_b, B over [w_n, w_{n+1}].
The seam is the graph of f with |f(x) - f(x')| < |x - x'| (L10 Thm 1 (d)), so for every seam point P,
f(x) >= P_eta - |x - P_xi|, strictly for x != P_xi. A roof segment [U, V] lies strictly below f if one seam point P
has U_eta < P_eta - |U_xi - P_xi| and the same for V (the cone function is concave, the segment linear).
Normalisation: divide by lam^k for [n, n+1] = [-1-k, -k]. Then X-parts are fixed and Y-parts carry the factor
eps = (mu/lam)^k = tau^(-2k) (lam/mu = tau^2 exactly), so every point is affine in eps. Real values: eps = 1 (k = 0) or
eps in (0, tau^-2]. Seam points used: Farey points of [-1-k, -k] (depth D) and of the next interval [-k, -k+1]
(only for k >= 1: for k = 0 that is [0, 1], beyond the axis xi = 1/2 = w_0). All in Q(tau), exact.
Case eps = 1: exact signs (arb). Case eps in [0, tau^-2]: eps = s tau^-2, s in [0, 1]; the 1D certificate of
certify.py (Bernstein, exact mod the cubic) gives >= 0 and > 0 on (0,1); the endpoint values are checked > 0 exactly.
"""
import os, sys
import numpy as np
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "L11"))
from certify import Cert, s, t, reduce_t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "topwall_beta3_eps.log"), "w")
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
    e = sp.together(e); n, d = sp.fraction(e)
    def ev(p):
        p = sp.Poly(sp.expand(p), t); v = arb(0)
        for (k,), c in p.terms():
            c = sp.Rational(c); v += arb(int(c.p)) / int(c.q) * TAU**k
        return v
    return ev(n) / ev(d)

K = t**2 + t + 1; lam = t**2 / K; mu = 1 / K; X0 = (t + 1) / (t**2 + 1); Y0 = 1 - X0
def sX(r): return t**2 * (r + t + 1) / ((r + t) * K)
def sY(r): return (r * t + t + 1) / ((r * t + 1) * K)
D = 5
log(f"seam points: Farey points of a unit interval to depth {D}, exact in Q(tau)")
XY = [(X0 * lam, Y0 * mu), (X0, Y0)]          # [-1, 0]: X(-1) = X0 lam, Y(-1) = Y0 mu
def rec(xa, ya, xb, yb, ka, kb, d):
    if d == 0: return
    r = sp.Rational(kb, ka)
    xm = red(xa + sX(r) * (xb - xa)); ym = red(ya + sY(r) * (yb - ya)); XY.append((xm, ym))
    rec(xa, ya, xm, ym, ka, ka + kb, d - 1); rec(xm, ym, xb, yb, ka + kb, kb, d - 1)
rec(XY[0][0], XY[0][1], XY[1][0], XY[1][1], 1, 1, D)
log(f"  {len(XY)} points")
e = sp.symbols("e")
def seam_pts(next_too):
    P = [((x + e * y) / 2, (x - e * y) / 2) for x, y in XY]
    if next_too: P += [((x / lam + e * y / mu) / 2, (x / lam - e * y / mu) / 2) for x, y in XY]
    return P
wa = (t * X0 * lam - e * Y0 * mu / t) / 2; wb = (t * X0 - e * Y0 / t) / 2; Dw = wb - wa
# root wall hexagon and container roof at r = 1 (wall_hex_proof.py)
r1 = 1
zab = (wa + Dw / 2, Dw)
def hp(h): return (zab[0] + Dw / 6 * h[0], zab[1] + Dw / 6 * h[1])
ca, zam, zmb, cb = hp((-1, -1)), hp((-2, -3)), hp((2, -3)), hp((1, -1))
def lx(a, b, x): return a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])
A = (wa, lx(zam, ca, wa)); B = (wb, lx(cb, zmb, wb))
ROOF = [A, ca, zab, cb, B]
NSUB = 4
def sub_pts(U, V, m):
    return [(U[0] + (V[0] - U[0]) * sp.Rational(i, m), U[1] + (V[1] - U[1]) * sp.Rational(i, m)) for i in range(m + 1)]
tf = float(TAU.mid())
def fnum(ex, ev): return float(sp.N(ex.subs({t: tf, e: ev})))

C = Cert(maxdepth=14)
def pos_eps_interval(ex, e0=sp.Integer(0), e1=sp.Integer(1)):
    """ex(e) > 0 for e in [e0, e1]  (L17: was [0, tau^-2]; e0, e1 rational)."""
    ex2 = sp.together(ex.subs(e, e0 + s * (e1 - e0)))
    ok, _ = C.nonneg(ex2)
    if not ok: return False
    v0 = arbval(ex2.subs(s, 0)); v1 = arbval(ex2.subs(s, 1))
    return bool(v0 > 0 and v1 > 0)
for case in ("eps in [0, 1] (pillar level k = 0, unit interval [-1, 0])",):
    P = seam_pts(False)
    log(f"case {case}: {len(P)} seam points, roof segments split into {NSUB}")
    samples = list(np.linspace(0, 1, 11))
    for si, (U0, V0) in enumerate(zip(ROOF[:-1], ROOF[1:])):
        pts = sub_pts(U0, V0, NSUB)
        for (U, V) in zip(pts[:-1], pts[1:]):
            # candidate seam points ranked by numeric margin
            def marg(Pp):
                m = 9
                for ev in samples:
                    for x in (U, V):
                        m = min(m, fnum(Pp[1] - x[1] - abs(fnum(x[0] - Pp[0], ev)) * 0, ev) - abs(fnum(x[0] - Pp[0], ev)))
                return m
            S0 = P[1]                                  # S(0) = ((X0 + e Y0)/2, (X0 - e Y0)/2)
            def tests_for(kind, Pp):
                tt = []
                for x in (U, V):
                    if kind == 'flat':   # L17: f extended by etaT on [xiL, 1/2] (pillar top), still a valid lower bound
                        tt += [Pp[1] - x[1], Pp[1] - x[1] + (x[0] - Pp[0])]
                    else:
                        tt += [Pp[1] - x[1] - (x[0] - Pp[0]), Pp[1] - x[1] + (x[0] - Pp[0])]
                return tt
            def numok(kind, Pp, e0, e1):
                return min(fnum(tt, ev) for tt in tests_for(kind, Pp) for ev in np.linspace(float(e0), float(e1), 5))
            def certify_on(e0, e1, depth):
                cands = [('flat', S0)] + [('cone', Pp) for Pp in P]
                cands.sort(key=lambda kp: -numok(kp[0], kp[1], e0, e1))
                for kind, Pp in cands[:3]:
                    if numok(kind, Pp, e0, e1) <= 0: break
                    if all(pos_eps_interval(tt, e0, e1) for tt in tests_for(kind, Pp)):
                        return [(e0, e1, kind)]
                if depth == 0: return None
                em = (e0 + e1) / 2
                a = certify_on(e0, em, depth - 1)
                b = certify_on(em, e1, depth - 1) if a is not None else None
                return None if b is None else a + b
            pieces = certify_on(sp.Integer(0), sp.Integer(1), 5)
            check(pieces is not None, f"roof segment {si} piece: on every e-subinterval below one seam-point cone or the flat cone of S(0): "
                  + (", ".join(f"[{p[0]},{p[1]}]:{p[2]}" for p in pieces) if pieces else "no cover"))
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
