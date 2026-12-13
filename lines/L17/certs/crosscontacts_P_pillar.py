"""L17: pillar-range extension of the P half of lines/L11/crosscontacts.py (left wall vs seam-P), copied with the
eps range changed to [0, 1] (pillar level m = -1; L17 NOTES 3.2). The Y half (top wall vs seam-Y) is not redone here;
at rho = 1 it follows from the P half by the diagonal reflection (NOTES 9). Log: crosscontacts_P_pillar.log.
Original docstring follows.
L11: cross-family contact distinctness (Lemma G item 4), top wall vs seam-Y and left wall vs seam-P, all unit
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
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "L11"))
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "crosscontacts_P_pillar.log"), "w")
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
    if case == 3: return cover_strict(ex)
    ex2 = sp.together(ex.subs(e, s / t**2))
    ok, _ = C.nonneg(ex2)
    return ok and bool(arbval(ex2.subs(s, 0)) > 0) and bool(arbval(ex2.subs(s, 1)) > 0)
def cover_strict(ex, e0=sp.Integer(0), e1=sp.Integer(1), depth=5):
    ex2 = sp.together(ex.subs(e, e0 + s * (e1 - e0)))
    ok, _ = C.nonneg(ex2)
    if ok and bool(arbval(ex2.subs(s, 0)) > 0) and bool(arbval(ex2.subs(s, 1)) > 0): return True
    if depth == 0: return False
    em = (e0 + e1) / 2
    return cover_strict(ex, e0, em, depth - 1) and cover_strict(ex, em, e1, depth - 1)
one = sp.Integer(1)
Sa = Spt(X0 * lam, e * Y0 * mu); dX = X0 * (1 - lam); dY = e * Y0 * (1 - mu)
sx1 = t**2 * (1 + t + 1) / ((1 + t) * K); sy1 = (t + t + 1) / ((t + 1) * K)
Sm = (Sa[0] + Spt(sx1 * dX, sy1 * dY)[0], Sa[1] + Spt(sx1 * dX, sy1 * dY)[1])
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
for case in (3,):
    for nm, Vs, sg in (("left-wall left child", LWL, 1), ("left-wall right child", LWR, 1), ("P left child", PL, -1), ("P right child", PR, -1)):
        check(all(strict_case(sg * sideP(p), case) for p in Vs), f"case {case}: {nm}: all vertices strictly on its side of l")
    Dvm1 = vv(0) - vv(-1)
    check(strict_case(Sa[0] - Dvm1, case), f"case {case}: (P m, left wall m-1): Dv_(m-1) < S_xi(m) strictly (containers disjoint)")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
