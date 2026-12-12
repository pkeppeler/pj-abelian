"""L11 task 2: proof of (G2) on the P side, via the two pure modes (L10 NOTES sec. 5). Exits nonzero on failure.
Log: pside_proof.log.  Certification engine: certify.py (exact reduction mod the tau cubic + Bernstein coefficients
enclosed in arb + exact-rational bisection of s in [0, 1]).

Setup. For Farey neighbours a < b, r = k_b/k_a, increments dX, dY >= 0 (not both 0), every subtree point (seam point
or P-side contact, any address below [a, b]) is S(a) + dX u(addr, r) + dY v(addr, r) (L10 sec. 5; re-derived here).
Pure modes: X mode (dX = 1, dY = 0) in shear coordinates (x, y) = (2 xi, 2(eta - xi)); Y mode (dX = 0, dY = 1) in
(x, y) = (2 xi, 2(eta + xi)). In both, the seam of [a, b] runs from (0,0) to (1,0), and
    X mode: z_ab = (tau/(tau+r), (r tau + 1)/(tau + r)), split at sX(r);
    Y mode: z_ab = (1/(1+r tau), (r + tau)/(1 + r tau)),  split at sY(r);
children: A_L(p) = sigma p (ratio 1 + r), A_R(p) = (sigma, 0) + (1 - sigma) p (ratio r/(1+r)), sigma = sX or sY.
Containment pentagon (as for the wall): Pi(r) = conv{(0,0), (1,0), B, z_ab, A}, A = line(z_am, z_ab) at x = 0,
B = line(z_ab, z_mb) at x = 1.
"""
import os, sys
import sympy as sp
from certify import Cert, s, t, TAU, LAM, reduce_t
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "pside_proof.log"), "w")
FAIL = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); out.write(x + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)
def is_zero(e): return reduce_t(sp.numer(sp.together(e))) == 0

r = sp.symbols("r", positive=True)
K = t**2 + t + 1
sX = t**2 * (r + t + 1) / ((r + t) * K); sY = (r * t + t + 1) / ((r * t + 1) * K)
thX = t / (t + r); thY = 1 / (1 + r * t)

# ------------------------------------------------------------------ Part 1: linear structure and pure-mode formulas
log("Part 1: P-side contact (L10 sec. 2.1) in general position, decomposition into pure modes")
Xa, Ya, dX, dY = sp.symbols("X_a Y_a dX dY")
def Spt(X, Y): return sp.Matrix([(X + Y) / 2, (X - Y) / 2])
def zP(rr, Xa_, Ya_, dX_, dY_):
    mX = Xa_ + thX.subs(r, rr) * dX_; mY = Ya_ + thY.subs(r, rr) * dY_
    m = Spt(mX, mY); Sa = Spt(Xa_, Ya_); Sb = Spt(Xa_ + dX_, Ya_ + dY_)
    return sp.Matrix([m[0], m[1] + rr * (m[0] - Sa[0]) + (Sb[0] - m[0]) / rr])
z = zP(r, Xa, Ya, dX, dY) - Spt(Xa, Ya)
uX = z.subs({dX: 1, dY: 0}); uY = z.subs({dX: 0, dY: 1})
check(all(sp.simplify(e) == 0 for e in (z - dX * uX - dY * uY)), "z_ab - S(a) = dX u_X(r) + dY u_Y(r) (linear, no X_a, Y_a)")
shX = lambda p: sp.Matrix([2 * p[0], 2 * (p[1] - p[0])]); shY = lambda p: sp.Matrix([2 * p[0], 2 * (p[1] + p[0])])
check(all(sp.simplify(e) == 0 for e in (shX(uX) - sp.Matrix([t / (t + r), (r * t + 1) / (t + r)]))), "X mode: z_ab = (tau/(tau+r), (r tau+1)/(tau+r))")
check(all(sp.simplify(e) == 0 for e in (shY(uY) - sp.Matrix([1 / (1 + r * t), (r + t) / (1 + r * t)]))), "Y mode: z_ab = (1/(1+r tau), (r+tau)/(1+r tau))")
check(all(sp.simplify(e) == 0 for e in (shX(Spt(1, 0)) - sp.Matrix([1, 0]))) and all(sp.simplify(e) == 0 for e in (shY(Spt(0, 1)) - sp.Matrix([1, 0]))),
      "seam of [a,b]: (0,0) -> (1,0) in both shear frames")
log("  children (L10 sec. 1.1): left [a,m] increments (sX dX, sY dY), ratio 1+r; right [m,b] start S(m), increments")
log("  ((1-sX) dX, (1-sY) dY), ratio r/(1+r). By induction every subtree point is S(a) + dX u + dY v with u (v) the")
log("  same-address point of the X (Y) mode; each mode is the one-parameter family with maps A_L, A_R below.")

# ------------------------------------------------------------------ Part 2: invariant pentagons for each mode
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def orient(p, q, x): return sp.together(cross(q - p, x - p))
fam = {"X": (sp.Matrix([t / (t + r), (r * t + 1) / (t + r)]), sX),
       "Y": (sp.Matrix([1 / (1 + r * t), (r + t) / (1 + r * t)]), sY)}
rs = s / (1 - s)                 # r in terms of s in (0,1)
def S_(e, rr): return sp.together(e.subs(r, rr))

def pentagon(mode, rr):
    zf, sg = fam[mode]; g = S_(sg, rr)
    zab = zf.subs(r, rr); zam = g * zf.subs(r, 1 + rr); zmb = sp.Matrix([g, 0]) + (1 - g) * zf.subs(r, rr / (1 + rr))
    hL = zab[1] + (zam[1] - zab[1]) / (zam[0] - zab[0]) * (0 - zab[0])
    hR = zab[1] + (zmb[1] - zab[1]) / (zmb[0] - zab[0]) * (1 - zab[0])
    V = [sp.Matrix([0, 0]), sp.Matrix([1, 0]), sp.Matrix([1, hR]), zab, sp.Matrix([0, hL])]
    return [v.applyfunc(sp.together) for v in V], [p.applyfunc(sp.together) for p in (zam, zab, zmb)], sp.together(g)

C = Cert(maxdepth=14)
def nn(e, msg):
    ok, txt = C.nonneg(sp.together(e.subs(r, rs)))
    check(ok, f"{msg}: {txt}")
    return ok

for mode in "XY":
    log(f"Part 2 ({mode} mode): Lemma P_{mode}, for all s in (0,1)")
    V, (zam, zab, zmb), g = pentagon(mode, r)
    VL = [(g * p).applyfunc(sp.together) for p in pentagon(mode, 1 + r)[0]]
    VR = [(sp.Matrix([g, 0]) + (1 - g) * p).applyfunc(sp.together) for p in pentagon(mode, r / (1 + r))[0]]
    check(is_zero((VL[3] - zam)[0]) and is_zero((VL[3] - zam)[1]) and is_zero((VR[3] - zmb)[0]) and is_zero((VR[3] - zmb)[1]),
          "child pentagons' apexes are z_am, z_mb (exact)")
    nn(g, "sigma > 0"); nn(1 - g, "1 - sigma > 0")
    log(" (i) convexity of Pi(s) (CCW O, E, B, Z, A)")
    for i in range(5): nn(orient(V[i], V[(i + 1) % 5], V[(i + 2) % 5]), f"orient(V{i},V{i+1},V{i+2}) >= 0")
    log(" (ii) T, A_L Pi(s_L), A_R Pi(s_R) inside Pi(s)")
    for name, pts in (("T", [zam, zab, zmb]), ("L", VL), ("R", VR)):
        for j, p in enumerate(pts):
            for i in range(5): nn(orient(V[i], V[(i + 1) % 5], p), f"{name}{j} vs edge {i}")
    log(" (iii) line z_am -> z_mb: z_ab strictly left, child pentagons on the closed right")
    nn(orient(zam, zmb, zab), "orient(z_am, z_mb, z_ab) > 0")
    for name, pts in (("L", VL), ("R", VR)):
        for j, p in enumerate(pts): nn(-orient(zam, zmb, p), f"{name}{j}: -orient(z_am, z_mb, .) >= 0")
    log(" (iv) children on either side of x = sigma")
    for j, p in enumerate(VL): nn(g - p[0], f"L{j}: sigma - x >= 0")
    for j, p in enumerate(VR): nn(p[0] - g, f"R{j}: x - sigma >= 0")

# ------------------------------------------------------------------ Part 3: common normals
log("Part 3: the separating directions are common to both modes")
# (a) T_X and T_Y are positive homothets in real coordinates (L10 Thm 2): z_mb - z_am in real coords, both modes
def real_from(mode, p):
    return sp.Matrix([p[0] / 2, (p[1] + p[0]) / 2]) if mode == "X" else sp.Matrix([p[0] / 2, (p[1] - p[0]) / 2])
DX = real_from("X", pentagon("X", r)[1][2] - pentagon("X", r)[1][0])
DY = real_from("Y", pentagon("Y", r)[1][2] - pentagon("Y", r)[1][0])
check(is_zero(cross(DX, DY)), "z_mb - z_am (real coords) parallel in the X and Y modes (exact mod cubic)")
nn(DX.dot(DY), "and positively oriented (dot > 0)")
EX = real_from("X", pentagon("X", r)[1][1] - pentagon("X", r)[1][0]); EY = real_from("Y", pentagon("Y", r)[1][1] - pentagon("Y", r)[1][0])
check(is_zero(cross(EX, EY)), "z_ab - z_am parallel in both modes (T_X, T_Y homothetic)")
log("  shear maps (x,y) -> real have det 1/4 > 0 in both modes, so orientation signs transfer; vertical lines")
log("  x = const are vertical in both frames (x = 2 xi).")

# ------------------------------------------------------------------ Part 4: unit intervals
log("Part 4: different unit intervals: every pentagon lies in 0 <= x <= 1, i.e. S_xi(a) <= xi <= S_xi(b);")
log("  S_xi is strictly increasing (L10 Thm 1 (c)), so subtrees of different unit intervals lie in interior-disjoint")
log("  vertical slabs.")


# ------------------------------------------------------------------ Part 5: [num] cross-check on the real seam tree
log("Part 5 [num]: real P-side tree (L10 l10core.Seam, contacts as critical points of P_a - P_b, an independent code")
log("  path) on [-1,0]: every contact triangle and seam point of every subtree inside that node's real polygon")
log("  S(a) + dX Pi_X + dY Pi_Y (Minkowski sum, mapped back from the shear frames)")
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(HERE, "..", "L10"))
import l10core
tauf = float(TAU.mid())
penf = {m: sp.lambdify(r, sp.Matrix([[c for v in pentagon(m, r)[0] for c in v]]).subs(t, tauf), "numpy") for m in "XY"}
def realpoly(m, rr):
    a = np.array(penf[m](rr), dtype=float).reshape(5, 2)
    return np.stack([a[:, 0] / 2, (a[:, 1] + a[:, 0]) / 2 if m == "X" else (a[:, 1] - a[:, 0]) / 2], 1)
def hull(P):
    P = sorted(set(map(tuple, np.round(P, 15))))
    def half(Q):
        h = []
        for q in Q:
            while len(h) >= 2 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(q[0]-h[-2][0]) <= 0: h.pop()
            h.append(q)
        return h
    lo = half(P); up = half(P[::-1]); return np.array(lo[:-1] + up[:-1])
def inside(H, p, tol):
    for i in range(len(H)):
        a, b = H[i], H[(i + 1) % len(H)]
        if (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0]) < -tol: return False
    return True
DEP = 9
sm = l10core.Seam(DEP + 2)
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
nodes = []
def build(a, b, d):
    if d == 0: return
    m = med(a, b)
    tri = [l10core.gap(sm.P(a), sm.P(m))[0], l10core.gap(sm.P(m), sm.P(b))[0], l10core.gap(sm.P(a), sm.P(b))[0]]
    nodes.append((a, b, tri, [sm.S(a), sm.S(m), sm.S(b)]))
    build(a, m, d - 1); build(m, b, d - 1)
build(Fr(-1), Fr(0), DEP)
viol = 0; tested = 0
for (a, b, _, _) in nodes:
    ka, kb = sm.at(a)[0], sm.at(b)[0]; rr = kb / ka
    Sa, Sb = sm.S(a), sm.S(b); dXr = (Sb - Sa).sum(); dYr = (Sb - Sa)[0] - (Sb - Sa)[1]
    H = hull(np.array([Sa + dXr * u + dYr * v for u in realpoly("X", rr) for v in realpoly("Y", rr)]))
    sc = dXr + dYr
    for (c, e, tri, sps) in nodes:
        if a <= c and e <= b:
            for p in list(tri) + sps:
                tested += 1
                if not inside(H, p, 1e-9 * sc): viol += 1
check(viol == 0, f"{len(nodes)} nodes (depth {DEP}), {tested} point-in-polygon tests, {viol} violations (tol 1e-9 (dX+dY))")

log(f"certification cover: {C.cells} Bernstein cells in total; smallest certified |Bernstein coefficient| "
    f"(unnormalised numerators) = {C.minpos:.3e}")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
