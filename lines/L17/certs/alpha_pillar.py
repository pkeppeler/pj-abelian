"""L17: pillar-regime extension of lines/L11/alpha_proof.py (copied; the eps range changed, part (D) replaced).
Pillar level k = 0 (m = -1) has eps in [0, 1] (L17 NOTES 3.2); levels m <= -2 have eps <= tau^-2: L11's run covers them.
Here: (A1), (A2), (B) for m = -1 on eps in [0, 1]; (C) (separating line through the shared contact z with direction
(1, 1)) on as much of [0, 1] as it holds, by adaptive bisection; the remainder, if any, is reported (not certified).
1D certificates: Bernstein in s on each e-subinterval (exact mod the cubic) + exact endpoint signs where strictness is
claimed. Log: alpha_pillar.log.  Original docstring follows.
L11: (alpha_Y) interior part: top-wall containers and seam-Y containers of all unit intervals have pairwise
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
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "L11"))
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "alpha_pillar.log"), "w")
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
def nonneg_iv(ex, e0, e1):
    ok, _ = C.nonneg(sp.together(sp.together(ex).subs(e, e0 + s * (e1 - e0))))
    return ok
def cover(ex, e0=sp.Integer(0), e1=sp.Integer(1), depth=4):
    """list of e-subintervals of [e0, e1] on which ex >= 0 is certified (adaptive bisection)."""
    if nonneg_iv(ex, e0, e1): return [(e0, e1)]
    if depth == 0: return []
    em = (e0 + e1) / 2
    return cover(ex, e0, em, depth - 1) + cover(ex, em, e1, depth - 1)
def full(iv): return sum(b - a for a, b in iv) == 1
log("=== pillar: m = -1, eps in [0, 1]")
for nm, p in OCT.items():
    check(full(cover(p[0] - wv(-1))), f"(A1) Y_m vertex {nm}: xi >= w_(m-1) on all of [0,1]")
    check(full(cover(wv(1) - p[0])), f"(A2) Y_m vertex {nm}: xi <= w_(m+1) = w_0 on all of [0,1]")
W1 = wall_cont(-1)
for nm, p in W1.items():
    check(full(cover(Sa[1] - p[1])), f"(B) wall_(m-1) vertex {nm}: eta <= S_eta(m) on all of [0,1]")
W0 = wall_cont(0)
check(sp.simplify(red(sp.together(W0["z"][0] - z[0]))) == 0 and sp.simplify(red(sp.together(W0["z"][1] - z[1]))) == 0,
      "z_wall(m) = z^Y(m) identically in eps (shared contact; exact, mod the cubic)")
side = lambda p: (p[1] - z[1]) - (p[0] - z[0])
allC = []
for nm, p in W0.items():
    iv = cover(-side(p)); allC.append(iv); log(f"  (C) wall_m vertex {nm}: eta - xi <= const certified on {[(str(a), str(b)) for a, b in iv]}")
for nm, p in OCT.items():
    iv = cover(side(p)); allC.append(iv); log(f"  (C) Y_m vertex {nm}: eta - xi >= const certified on {[(str(a), str(b)) for a, b in iv]}")
# intersection of all covers
import itertools
grid = [sp.Rational(i, 16) for i in range(17)]
okc = [all(any(a <= g0 and g1 <= b for a, b in iv) for iv in allC) for g0, g1 in zip(grid[:-1], grid[1:])]
lo = [str(g) for g, ok in zip(grid[:-1], okc) if ok]
log(f"  (C) holds for all vertices on the e-cells starting at: {lo} (cells of width 1/16)")
log("  (C) not used on the remaining cells; they are done by (D') below")

# (D') for the part of [0, 1] where (C) is not certified: fan of the Y octagon against the wall container of [-1, 0],
# per e-cell of width 1/16; fan centre and separating lines chosen numerically at the cell midpoint, every sign
# condition certified on the whole cell (Bernstein, exact mod the cubic). Fan test as L11's exact_fan_ok (referee 3b
# three-arc winding test, >= 0) plus "no vertex at the centre" certified as squared distance >= 1e-12.
log("=== (D') e-cells not covered by (C): Y octagon fan pieces vs the wall container of [-1, 0]")
tf = float(TAU.mid())
def fv(ex, ev): return float(sp.N(sp.together(ex).subs({t: tf, e: ev})))
def orient_e(a, b, c): return sp.together((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
order = ["Sa", "A", "ca", "Z", "cb", "B", "Sb", "Ap"]
Wd = wall_cont(0); Wl = list(Wd.items())
DELTA = sp.Rational(1, 10**12)
OPEN = []
ESTAR = 1 / TAU.mid()   # e* = 1/tau: c_b = B on the root container (exact, NOTES 7b); numeric value only for the skip test
def do_cell(g0, g1, depth):
    if depth == 0 and float(g0) < float(ESTAR) < float(g1):
        log(f"  OPEN [{g0},{g1}]: contains e* = 1/tau where c_b = B (octagon -> heptagon, reflex vertex B -> c_b); not certified here")
        OPEN.append((g0, g1)); return
    em = float(g0 + g1) / 2
    fanc = None
    for ci in range(8):
        v = OCT[order[ci]]; Vs = [OCT[order[(ci + j) % 8]] for j in range(1, 8)]
        if min(fv((p[0] - v[0])**2 + (p[1] - v[1])**2, em) for p in Vs) < 1e-10: continue
        o = [fv(orient_e(v, Vs[j], Vs[j + 1]), em) for j in range(6)] + [fv(orient_e(v, Vs[-1], Vs[0]), em)]
        if min(o) < 1e-9: continue
        # three-arc split, numerically, then certify
        n_ = 7; split = None
        for a_ in range(1, n_ - 1):
            for b_ in range(a_ + 1, n_ - 1):
                arcs = ((0, a_), (a_, b_), (b_, n_ - 1))
                if all(fv(orient_e(v, Vs[p_], Vs[j]), em) >= 1e-9 for (p_, q_) in arcs for j in range(p_ + 2, q_ + 1)):
                    split = arcs; break
            if split: break
        if split is None: continue
        conds = [(p[0] - v[0])**2 + (p[1] - v[1])**2 - DELTA for p in Vs]
        conds += [orient_e(v, Vs[j], Vs[j + 1]) for j in range(6)] + [orient_e(v, Vs[-1], Vs[0])]
        conds += [orient_e(v, Vs[p_], Vs[j]) for (p_, q_) in split for j in range(p_ + 2, q_ + 1)]
        if all(nonneg_iv(c, g0, g1) for c in conds):
            fanc = ci; break
    if fanc is None:
        if depth > 0:
            gm = (g0 + g1) / 2; log(f"  [{g0},{g1}]: no single valid fan centre on the cell; splitting")
            do_cell(g0, gm, depth - 1); do_cell(gm, g1, depth - 1); return
        check(False, f"[{g0},{g1}]: Y octagon of [-1,0] is a valid fan on the whole cell"); return
    check(True, f"[{g0},{g1}]: Y octagon of [-1,0] is a valid fan from {order[fanc]} on the whole cell")
    pieces = [(order[fanc], order[(fanc + j) % 8], order[(fanc + j + 1) % 8]) for j in range(1, 7)]
    pts = list(OCT.items()) + Wl
    for pc in pieces:
        tri = [OCT[x] for x in pc]
        cands = []
        for (na, pa) in pts:
            for (nb, pb) in pts:
                if na == nb and pa is pb: continue
                if fv((pa[0] - pb[0])**2 + (pa[1] - pb[1])**2, em) < 1e-10: continue
                o1 = [fv(orient_e(pa, pb, p), em) for p in tri]; o2 = [fv(orient_e(pa, pb, p), em) for _, p in Wl]
                for sg in (1, -1):
                    if min(sg * x for x in o1) >= -1e-12 and max(sg * x for x in o2) <= 1e-12:
                        cands.append((min(min(sg * x for x in o1 if abs(x) > 1e-12) if any(abs(x) > 1e-12 for x in o1) else 0,
                                          min(-sg * x for x in o2 if abs(x) > 1e-12) if any(abs(x) > 1e-12 for x in o2) else 0), na, nb, pa, pb, sg))
        cands.sort(key=lambda c: -c[0])
        found = None
        for _, na, nb, pa, pb, sg in cands[:3]:
            if all(nonneg_iv(sg * orient_e(pa, pb, p), g0, g1) for p in tri) and all(nonneg_iv(-sg * orient_e(pa, pb, p), g0, g1) for _, p in Wl):
                found = (na, nb); break
        check(found is not None, f"[{g0},{g1}] (D') piece {pc} separated from the wall container by line {found}")
for g0, g1, ok in zip(grid[:-1], grid[1:], okc):
    if not ok: do_cell(g0, g1, 2)
log(f"OPEN cells (not certified): {[(str(a), str(b)) for a, b in OPEN]}")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
