"""L11: (alpha_Y) interior part: top-wall containers and seam-Y containers of all unit intervals have pairwise
disjoint interiors (hence so do their hexagons). Exits nonzero on failure. Log: alpha_proof.log.
Pairs (Y container of I_m = [m, m+1], wall container of [n, n+1]):
 n <= m-2 and n >= m+1: vertical lines (A1) min xi(Y_m) >= w_(m-1), (A2) max xi(Y_m) <= w_(m+1);
 n = m-1: horizontal line eta = S_eta(m): (B) wall_(m-1) vertices have eta <= S_eta(m) (Y_m vertices have
   eta >= S_eta(m) by yside_hex_proof.py Part 4 (a));
 n = m, m <= -2: the line through z_(m,m+1) of direction (1,1) (Y_m's tangent ray): (C) wall vertices on one closed
   side, Y octagon vertices on the other;
 n = m = -1 (eps = 1): (D) each fan triangle of the Y octagon against the convex wall container, exact.
Same eps-normalisation as topwall_beta3.py / yside2_parts.py.
"""
import os, sys
import numpy as np
import sympy as sp
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "alpha_proof.log"), "w")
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

def octagon(epsv=None):
    return {"Sa": Sa, "A": A, "ca": ca, "Z": z, "cb": cb, "B": B, "Sb": Sb, "Ap": Ap}
OCT = {"Sa": Sa, "A": A, "ca": ca, "Z": z, "cb": cb, "B": B, "Sb": Sb, "Ap": Ap}
def wv(i):   # w_(m+i) normalised by lam^k, m = -1-k  (index m+i = -1-k+i)
    return (t * X0 * lam**(1 - i) - e * Y0 * mu**(1 - i) / t) / 2
def wall_cont(i):  # wall container of [m+i, m+i+1], r = 1
    wa_, wb_ = wv(i), wv(i + 1); Dw_ = wb_ - wa_
    zab_ = (wa_ + Dw_ / 2, Dw_)
    hp = lambda h: (zab_[0] + Dw_ / 6 * h[0], zab_[1] + Dw_ / 6 * h[1])
    ca_, zam_, zmb_, cb_ = hp((-1, -1)), hp((-2, -3)), hp((2, -3)), hp((1, -1))
    lx = lambda a, b, x: a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])
    return {"O": (wa_, sp.Integer(0)), "E": (wb_, sp.Integer(0)), "B": (wb_, lx(cb_, zmb_, wb_)), "cb": cb_, "z": zab_, "ca": ca_, "A": (wa_, lx(zam_, ca_, wa_))}
def nonneg_case(ex, case):
    ex = sp.together(ex)
    if case == 1:
        v = red(sp.together(ex.subs(e, 1)))
        return v == 0 or bool(arbval(v) >= 0)
    ok, _ = C.nonneg(sp.together(ex.subs(e, s / t**2)))
    return ok
for case, name in ((1, "eps = 1 (m = -1)"), (2, "eps in [0, tau^-2] (m <= -2)")):
    log(f"=== {name}")
    for nm, p in OCT.items():
        check(nonneg_case(p[0] - wv(-1), case), f"(A1) Y_m vertex {nm}: xi >= w_(m-1)")
        check(nonneg_case(wv(1) - p[0], case), f"(A2) Y_m vertex {nm}: xi <= w_(m+1)")
    W1 = wall_cont(-1)
    for nm, p in W1.items():
        check(nonneg_case(Sa[1] - p[1], case), f"(B) wall_(m-1) vertex {nm}: eta <= S_eta(m)")
    W0 = wall_cont(0)
    check(sp.simplify(red(sp.together(W0["z"][0] - z[0]))) == 0 and sp.simplify(red(sp.together(W0["z"][1] - z[1]))) == 0,
          "z_wall(m) = z^Y(m) identically in eps (shared contact; exact, mod the cubic)")
    if case == 2:
        side = lambda p: (p[1] - z[1]) - (p[0] - z[0])
        for nm, p in W0.items(): check(nonneg_case(-side(p), case), f"(C) wall_m vertex {nm}: on the side eta - xi <= const")
        for nm, p in OCT.items(): check(nonneg_case(side(p), case), f"(C) Y_m vertex {nm}: on the side eta - xi >= const")
# (D) m = -1: fan of the Y octagon at eps = 1 against the wall container, exact
log("=== (D) m = -1, eps = 1: Y octagon fan pieces vs wall container of [-1,0]")
E1 = {k: (red(sp.together(v[0].subs(e, 1))), red(sp.together(v[1].subs(e, 1)))) for k, v in OCT.items()}
W = {k: (red(sp.together(v[0].subs(e, 1))), red(sp.together(v[1].subs(e, 1)))) for k, v in wall_cont(0).items()}
order = ["Sa", "A", "ca", "Z", "cb", "B", "Sb", "Ap"]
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
fanc = None
for ci in range(8):
    v = E1[order[ci]]; Vs = [E1[order[(ci + j) % 8]] for j in range(1, 8)]
    if exact_fan_ok(v, Vs):
        fanc = ci; break
check(fanc is not None, f"Y octagon of [-1,0] is a valid fan (winding 1: three-arc test, exact) from {order[fanc] if fanc is not None else '-'}")
pieces = [(order[fanc], order[(fanc + j) % 8], order[(fanc + j + 1) % 8]) for j in range(1, 7)]
Wl = list(W.items())
for pc in pieces:
    tri = [E1[x] for x in pc]
    found = None
    cands = [(a, b) for a in list(E1.items()) + Wl for b in list(E1.items()) + Wl if a[0] != b[0] or a is not b]
    for (na, pa), (nb, pb) in cands:
        if pa == pb: continue
        o1 = [sgn(orient(pa, pb, p)) for p in tri]; o2 = [sgn(orient(pa, pb, p)) for _, p in Wl]
        if (all(x >= 0 for x in o1) and all(x <= 0 for x in o2)) or (all(x <= 0 for x in o1) and all(x >= 0 for x in o2)):
            found = (na, nb); break
    check(found is not None, f"(D) piece {pc} separated from the wall container by line {found}")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
