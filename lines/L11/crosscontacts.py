"""L11: cross-family contact distinctness (Lemma G item 4), top wall vs seam-Y and left wall vs seam-P, all unit
intervals. Exits nonzero on failure. Log: crosscontacts.log.

From alpha_proof.py / alphaP_proof.py the containers meet only on the separating lines. Contacts of the two families
can therefore coincide only on those lines. Wall contacts of [n, n+1] lie strictly inside the open strip
(w_n, w_(n+1)) x (0, Dw_n], or (v_n, v_(n+1)) for the left wall: a hexagon is strictly inside the open strip of its
node, wall_hex_proof.py (v). So the vertical/horizontal strip lines carry no wall contact. Remaining:
 (Y m, wall m-1), line eta = S_eta(m): non-root wall contacts of [m-1, m] have height < Dw_(m-1) (heights contract by
   sW < 1). The root wall contact z_(m-1,m) is the root Y contact of I_(m-1), strictly outside U(I_m)
   (yunit_contacts.py). Y contacts of I_m lie in U(I_m). So no coincidence except the shared pair.
 (Y m, wall m) and (P m, left wall m), line l through z of direction (1,1) (Y: m <= -2; m = -1 by explicit
   separators): every vertex of both CHILD containers of the wall root lies strictly on the wall side of l, and every
   vertex of both child containers of the seam root lies strictly on the seam side. Non-root contacts lie in child
   containers, so only z itself is on l. For Y m = -1 (eps = 1) the separation is piecewise: wall child containers
   strictly off the Y octagon (strict separating lines), and Y child containers strictly off the wall container.
 (P m, left wall m-1): vertical line xi = S_xi(m) with Dv_(m-1) < S_xi(m) strictly, so the containers are disjoint.
eps-normalisation as in alpha_proof.py.
"""
import os, sys
import numpy as np
import sympy as sp
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "crosscontacts.log"), "w")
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
def zYf(rr, dX, dY, o):
    thX = t / (t + rr); thY = 1 / (1 + rr * t)
    m = Spt(thX * dX, thY * dY); Sb = Spt(dX, dY)
    return (o[0] + m[0] + rr * m[1] + (Sb[1] - m[1]) / rr, o[1] + m[1])
def D2f(rr): return (6 * t**2 + 10 * t + 4) * rr**2 + (17 * t**2 + 17 * t + 10) * rr + (6 * t**2 + 10 * t + 4)
def Hf(rr): return [(0, 0), (-1, -rr), (-2, -(2 * rr + 1)), (rr - 1, -2 * (rr + 1)), (2 * rr, -(rr + 2)), (rr, -1)]
def yoct(rr, dX, dY, o):
    z = zYf(rr, dX, dY, o); sc = t * (t + 1) / D2f(rr) * (dX * (rr * t + 1) - dY * (rr + t))
    hx = [(z[0] + sc * h[1], z[1] + sc * h[0]) for h in Hf(rr)]
    ca, cb = hx[1], hx[5]
    Sa = o; Sbr = Spt(dX, dY); Sb = (o[0] + Sbr[0], o[1] + Sbr[1])
    A = (ca[0] + (Sa[1] - ca[1]) * (rr + 1), Sa[1]); B = (cb[0] + (Sb[1] - cb[1]) / (-rr) * (rr + 1), Sb[1])
    ax = (Sb[1] + Sb[0] - Sa[1] + Sa[0]) / 2; Ap = (ax, Sa[1] + ax - Sa[0])
    return [Sa, A, ca, z, cb, B, Sb, Ap], z
def wcont(rr, wa_, Dw_):     # wall container (normalised heptagon of sec. 1.5) placed at (wa_, Dw_)
    zab = (1 / (1 + rr), sp.Integer(1)); f = 1 / (3 * (1 + rr))
    hp = lambda h: (zab[0] + f * h[0], zab[1] + f * h[1])
    H = Hf(rr); ca, zam, zmb, cb = hp(H[1]), hp(H[2]), hp(H[4]), hp(H[5])
    lx = lambda a, b, x: a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])
    V = [(0, 0), (1, 0), (1, lx(cb, zmb, 1)), cb, zab, ca, (0, lx(zam, ca, 0))]
    return [(wa_ + Dw_ * x, Dw_ * y) for x, y in V], (wa_ + Dw_ * zab[0], Dw_ * zab[1])
def sWf(rr): return (2 + rr) / (3 * (1 + rr))
def strict_case(ex, case):
    ex = sp.together(ex)
    if case == 1:
        v = red(sp.together(ex.subs(e, 1))); return v != 0 and bool(arbval(v) > 0)
    ex2 = sp.together(ex.subs(e, s / t**2))
    ok, _ = C.nonneg(ex2)
    return ok and bool(arbval(ex2.subs(s, 0)) > 0) and bool(arbval(ex2.subs(s, 1)) > 0)
one = sp.Integer(1)
# ---------------- top wall vs Y, root [m, m+1] (normalised by lam^k)
Sa = Spt(X0 * lam, e * Y0 * mu); dX = X0 * (1 - lam); dY = e * Y0 * (1 - mu)
sx1 = t**2 * (1 + t + 1) / ((1 + t) * K); sy1 = (t + t + 1) / ((t + 1) * K)
Sm = (Sa[0] + Spt(sx1 * dX, sy1 * dY)[0], Sa[1] + Spt(sx1 * dX, sy1 * dY)[1])
YL, _ = yoct(2 * one, sx1 * dX, sy1 * dY, Sa)
YR, _ = yoct(one / 2, (1 - sx1) * dX, (1 - sy1) * dY, Sm)
YP, zY = yoct(one, dX, dY, Sa)
def wv(i): return (t * X0 * lam**(1 - i) - e * Y0 * mu**(1 - i) / t) / 2
wa, wb = wv(0), wv(1); Dw = wb - wa
WP, zW = wcont(one, wa, Dw)
WL, _ = wcont(2 * one, wa, Dw * sWf(one)); WR, _ = wcont(one / 2, wa + Dw * sWf(one), Dw * (1 - sWf(one)))
side = lambda p: (p[1] - zY[1]) - (p[0] - zY[0])     # wall side: <= 0, Y side: >= 0 (alpha_proof (C))
log("=== top wall vs seam-Y, n = m, m <= -2 (eps in [0, tau^-2]): child containers strictly off the line l")
for nm, Vs, sg in (("wall left child", WL, -1), ("wall right child", WR, -1), ("Y left child", YL, 1), ("Y right child", YR, 1)):
    ok = all(strict_case(sg * side(p), 2) for p in Vs)
    check(ok, f"{nm}: all vertices strictly on its side of l")
log("=== top wall vs seam-Y, n = m = -1 (eps = 1): strict separations")
def ev1(p): return (red(sp.together(sp.sympify(p[0]).subs(e, 1))), red(sp.together(sp.sympify(p[1]).subs(e, 1))))
E = {"YP": [ev1(p) for p in YP], "YL": [ev1(p) for p in YL], "YR": [ev1(p) for p in YR],
     "WP": [ev1(p) for p in WP], "WL": [ev1(p) for p in WL], "WR": [ev1(p) for p in WR]}
def orient(a, b, c): return red(sp.together((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])))
def sgn(x): return 0 if x == 0 else (1 if arbval(x) > 0 else -1)
def exact_fan_ok(v, Vs):
    """exact winding-1 fan test (referee 3b, C2): fan triangles >= 0, exterior wedge convex, no vertex equal to the
    centre, and the fan angles split into three consecutive arcs each <= 180 deg."""
    n_ = len(Vs)
    if any(red(sp.together(p[0] - v[0])) == 0 and red(sp.together(p[1] - v[1])) == 0 for p in Vs): return False
    if not (all(sgn(orient(v, Vs[j], Vs[j + 1])) >= 0 for j in range(n_ - 1)) and sgn(orient(v, Vs[-1], Vs[0])) >= 0):
        return False
    for a_ in range(1, n_ - 1):
        for b_ in range(a_ + 1, n_ - 1):
            if all(sgn(orient(v, Vs[p_], Vs[j])) >= 0 for (p_, q_) in ((0, a_), (a_, b_), (b_, n_ - 1)) for j in range(p_ + 2, q_ + 1)):
                return True
    return False
def fan_pieces(V):
    for ci in range(len(V)):
        v = V[ci]; Vs = [V[(ci + j) % len(V)] for j in range(1, len(V))]
        if exact_fan_ok(v, Vs):
            return [(v, Vs[j], Vs[j + 1]) for j in range(len(Vs) - 1)]
    return None
def strictly_separated(P1, P2, pool):
    """a line through two pool points with P1 on one side and P2 STRICTLY on the other."""
    for a in pool:
        for b in pool:
            if a == b: continue
            o1 = [sgn(orient(a, b, p)) for p in P1]; o2 = [sgn(orient(a, b, p)) for p in P2]
            if (all(x >= 0 for x in o1) and all(x < 0 for x in o2)) or (all(x <= 0 for x in o1) and all(x > 0 for x in o2)):
                return True
    return False
pool = E["YP"] + E["WP"] + E["WL"] + E["WR"] + E["YL"] + E["YR"]
pcs = fan_pieces(E["YP"]); check(pcs is not None, "Y root octagon of [-1,0]: valid fan (winding 1: three-arc test, exact)")
for nm in ("WL", "WR"):
    ok = all(strictly_separated(list(pc), E[nm], pool) for pc in pcs)
    check(ok, f"wall {nm[1:]} child container strictly off every fan piece of the Y root octagon")
for nm in ("YL", "YR"):
    pcc = fan_pieces(E[nm]); check(pcc is not None, f"Y {nm[1:]} child octagon: valid fan (winding 1: three-arc test, exact)")
    ok = all(strictly_separated(E["WP"], list(pc), pool) for pc in pcc)
    check(ok, f"Y {nm[1:]} child container strictly off the wall root container")
# ---------------- (Y m, wall m-1): root wall contact z_(m-1,m) height = Dw_(m-1); non-root heights smaller
log("=== (Y m, wall m-1): line eta = S_eta(m)")
for case in (1, 2):
    Dwm1 = wv(0) - wv(-1)
    check(strict_case(Dwm1 - Dwm1 * sWf(one), case) and strict_case(Dwm1 - Dwm1 * (1 - sWf(one)), case),
          f"case {case}: child wall heights sW Dw, (1-sW) Dw < Dw (so only the root wall contact reaches eta = Dw_(m-1))")
log("  root wall contact z_(m-1,m) = root Y contact of I_(m-1) (alpha_proof.py), strictly outside U(I_m) (yunit_contacts.py)")
# ---------------- left wall vs seam-P
log("=== left wall vs seam-P")
cc = t * (t + 1)
def pent(mode, rr):
    if mode == "X": zab = (t / (t + rr), (rr * t + 1) / (t + rr)); L = rr * t + 1; sh = lambda p: (2 * p[0], 2 * (p[1] - p[0]))
    else: zab = (1 / (1 + rr * t), (rr + t) / (1 + rr * t)); L = rr + t; sh = lambda p: (2 * p[0], 2 * (p[1] + p[0]))
    c_ = cc / D2f(rr) * L
    hx = [(zab[0] + sh((c_ * h[0], c_ * h[1]))[0], zab[1] + sh((c_ * h[0], c_ * h[1]))[1]) for h in Hf(rr)]
    zb, ca, zam, cm, zmb, cb = hx
    lx = lambda a, b, x: a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])
    V = [(0, 0), (1, 0), (1, lx(cb, zmb, 1)), cb, zb, ca, (0, lx(zam, ca, 0))]
    real = (lambda p: (p[0] / 2, (p[1] + p[0]) / 2)) if mode == "X" else (lambda p: (p[0] / 2, (p[1] - p[0]) / 2))
    return [real(p) for p in V], real(zb)
def pcont(rr, o, dX_, dY_):
    PX, zx = pent("X", rr); PY, zy = pent("Y", rr)
    return [(o[0] + dX_ * u[0] + dY_ * v[0], o[1] + dX_ * u[1] + dY_ * v[1]) for u in PX for v in PY], \
           (o[0] + dX_ * zx[0] + dY_ * zy[0], o[1] + dX_ * zx[1] + dY_ * zy[1])
PP, zP = pcont(one, Sa, dX, dY)
PL, _ = pcont(2 * one, Sa, sx1 * dX, sy1 * dY); PR, _ = pcont(one / 2, Sm, (1 - sx1) * dX, (1 - sy1) * dY)
def vv(i): return (t * X0 * lam**(1 - i) + e * Y0 * mu**(1 - i) / t) / 2
va, vb = vv(0), vv(1); Dv = vb - va
swap = lambda V: [(p[1], p[0]) for p in V]
LWL = swap(wcont(2 * one, va, Dv * sWf(one))[0]); LWR = swap(wcont(one / 2, va + Dv * sWf(one), Dv * (1 - sWf(one)))[0])
sideP = lambda p: (p[1] - zP[1]) - (p[0] - zP[0])   # left wall: >= 0, P: <= 0 (alphaP_proof (C))
for case in (1, 2):
    for nm, Vs, sg in (("left-wall left child", LWL, 1), ("left-wall right child", LWR, 1), ("P left child", PL, -1), ("P right child", PR, -1)):
        check(all(strict_case(sg * sideP(p), case) for p in Vs), f"case {case}: {nm}: all vertices strictly on its side of l")
    Dvm1 = vv(0) - vv(-1)
    check(strict_case(Sa[0] - Dvm1, case), f"case {case}: (P m, left wall m-1): Dv_(m-1) < S_xi(m) strictly (containers disjoint)")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
