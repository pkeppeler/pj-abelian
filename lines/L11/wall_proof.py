"""L11 task 1: proof of (G2') for the wall families (L10 NOTES sec. 3.1-3.2), by an exactly invariant containment
pentagon. Exits nonzero on any failed check. Log: wall_proof.log

Normalisation (L10 sec. 3.1): for Farey neighbours a < b with r = k_b/k_a, every contact of the subtree of [a, b] is
(w_a, 0) + Dw * p with p depending only on r and the Stern-Brocot address. Put s = r/(1 + r) in (0, 1).

Containment pentagon (found numerically as the exact hull bound, then verified here symbolically):
    Pi(s) = conv{ O = (0,0), E = (1,0), B = (1, s/2), Z = (1 - s, 1), A = (0, (1 - s)/2) }
          = conv{ (0,0), (1,0), (1, r/(2(1+r))), (1/(1+r), 1), (0, 1/(2(1+r))) }.

Part 1 (exact, sympy over Q(s)): the normalised maps and child parameters are derived from L10's formulas in general
position (w_a, Dw, k_a, k_b symbolic), then every inequality of the induction lemma is reduced to polynomials in s
and certified >= 0 on [0, 1] by a Bernstein-type certificate (all coefficients of (1+t)^n p(t/(1+t)) are >= 0).
No floating point is involved; this is the proof.
Part 2 (arb): ordering of the integer touches w_n (top wall) and v_n (left wall), which involves tau and lam.
Part 3 (float cross-check, [num]): the real wall tree on [-1,0], [-2,-1] to depth 12, every contact triangle inside
every ancestor's pentagon, tested in exact rationals (seeds from float tau, lam), to tie the symbolic normalisation to the real tree.
"""
import os, sys
import sympy as sp
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "wall_proof.log"), "w")
FAIL = []
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)

s, t, r = sp.symbols("s t r", positive=True)

def nonneg_on_unit(expr):
    """certificate that the rational function expr(s) is >= 0 on [0, 1] (endpoints included where defined):
    numerator and denominator each have Bernstein-type coefficients of one sign. Returns (ok, note)."""
    expr = sp.factor(sp.together(expr))
    if expr == 0: return True, "identically 0"
    num, den = sp.fraction(expr)
    def sign_cert(p):
        p = sp.Poly(sp.expand(p), s)
        n = p.degree()
        q = sp.Poly(sp.expand(sp.cancel(p.as_expr().subs(s, t / (1 + t)) * (1 + t) ** n)), t)
        cs = q.all_coeffs()
        if all(c >= 0 for c in cs) and any(c != 0 for c in cs): return 1
        if all(c <= 0 for c in cs) and any(c != 0 for c in cs): return -1
        return 0
    a, b = sign_cert(num), sign_cert(den)
    return (a * b == 1), f"{expr}"

def pos_on_open_unit(expr):
    """certificate for > 0 on (0, 1): nonneg certificate plus a numerator with no root in (0, 1) (Sturm count)."""
    ok, note = nonneg_on_unit(expr)
    num, den = sp.fraction(sp.factor(sp.together(expr)))
    roots_in = sp.Poly(sp.expand(num), s).count_roots(0, 1) - sum(
        1 for x in (0, 1) if sp.expand(num).subs(s, x) == 0)
    return ok and roots_in == 0, note

# ---------------------------------------------------------------- Part 1: derivation of the normalised maps
log("Part 1: exact normalisation from L10 sec. 3.1 formulas")
wa, Dw, ka, kb = sp.symbols("w_a Dw k_a k_b", positive=True)
def sW_r(rr): return (2 + rr) / (3 * (1 + rr))
def contact(wA, wB, kA, kB):  # L10 3.1 (a): contact of W_a, W_b
    return sp.Matrix([(kB * wA + kA * wB) / (kA + kB), wB - wA])
wb = wa + Dw; km = ka + kb
wm = wa + sW_r(kb / ka) * Dw
# contacts in units of (w_a, Dw)
norm = lambda p: sp.Matrix([sp.simplify((p[0] - wa) / Dw), sp.simplify(p[1] / Dw)])
zab = norm(contact(wa, wb, ka, kb)); zam = norm(contact(wa, wm, ka, km)); zmb = norm(contact(wm, wb, km, kb))
rr = kb / ka
check(sp.simplify(zab - sp.Matrix([1 / (1 + rr), 1])) == sp.zeros(2, 1), "z_ab = (1/(1+r), 1)")
# children: left [a,m] has offset w_a, scale sW Dw, ratio k_m/k_a = 1 + r; right [m,b] offset w_m, scale (1-sW) Dw,
# ratio k_b/k_m = r/(1+r).  Their own contact z(child) mapped back must equal zam, zmb:
sw = sW_r(rr)
check(sp.simplify(zam - sw * sp.Matrix([1 / (1 + (1 + rr)), 1])) == sp.zeros(2, 1),
      "z_am = A_L(z(1+r)), A_L(p) = sW p, child ratio 1 + r")
rR = rr / (1 + rr)
check(sp.simplify(zmb - (sp.Matrix([sw, 0]) + (1 - sw) * sp.Matrix([1 / (1 + rR), 1]))) == sp.zeros(2, 1),
      "z_mb = A_R(z(r/(1+r))), A_R(p) = (sW, 0) + (1 - sW) p, child ratio r/(1+r)")
check(sp.simplify(km / ka - (1 + rr)) == 0 and sp.simplify(kb / km - rR) == 0, "Calkin-Wilf child ratios")
# The recursion w_m = w_a + sW Dw, contacts and child data are affine in (w_a, Dw) with r-dependent coefficients,
# so by induction every subtree contact is (w_a, 0) + Dw p(address, r).

# ---------------------------------------------------------------- the pentagon in s = r/(1+r)
swS = (2 - s) / 3; sL = 1 / (2 - s); sR = s / (1 + s)
check(sp.simplify(sW_r(s / (1 - s)) - swS) == 0, "sW = (2 - s)/3")
check(sp.simplify((1 + s / (1 - s)) / (2 + s / (1 - s)) - sL) == 0, "left child s_L = 1/(2 - s)")
rs = s / (1 - s); rRs = rs / (1 + rs)
check(sp.simplify(rRs / (1 + rRs) - sR) == 0, "right child s_R = s/(1 + s)")
for e, msg in [(sL - sp.Rational(1, 2), "s_L - 1/2"), (1 - sL, "1 - s_L"), (sR, "s_R"), (sp.Rational(1, 2) - sR, "1/2 - s_R")]:
    ok, note = nonneg_on_unit(e); check(ok, f"{msg} = {note} >= 0 on [0,1]  (children stay in (0,1))")

def M(x, y): return sp.Matrix([x, y])
def Pi(u): return [M(0, 0), M(1, 0), M(1, u / 2), M(1 - u, 1), M(0, (1 - u) / 2)]   # CCW: O, E, B, Z, A
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def orient(p, q, x): return sp.factor(sp.together(cross(q - p, x - p)))
AL = lambda p: sp.simplify(swS * p)
AR = lambda p: sp.simplify(M(swS, 0) + (1 - swS) * p)
V = Pi(s)
T = [AL(Pi(sL)[3]), V[3], AR(Pi(sR)[3])]                       # z_am, z_ab, z_mb
check(sp.simplify(T[0] - M((1 - s) / 3, (2 - s) / 3)) == sp.zeros(2, 1), f"z_am = ((1-s)/3, (2-s)/3)")
check(sp.simplify(T[2] - M(1 - s / 3, (1 + s) / 3)) == sp.zeros(2, 1), f"z_mb = (1 - s/3, (1+s)/3)")
check(sp.simplify(V[3] - zab.subs(kb, ka * s / (1 - s))) == sp.zeros(2, 1), "Z = z_ab")

log("Lemma W (for every s in (0,1)): (i) Pi(s) convex, CCW; (ii) T(s), A_L Pi(s_L), A_R Pi(s_R) subset Pi(s);")
log("  (iii) line z_am z_mb has z_ab strictly on its left and both child pentagons on its closed right;")
log("  (iv) A_L Pi(s_L) in {x <= sW}, A_R Pi(s_R) in {x >= sW}; (v) T(s) in {y > 0}.")
log("(i) convexity: orient of consecutive vertex triples")
for i in range(5):
    e = orient(V[i], V[(i + 1) % 5], V[(i + 2) % 5])
    ok, note = nonneg_on_unit(e); check(ok, f"orient(V{i},V{i+1},V{i+2}) = {note} >= 0 on [0,1]")
log("(ii) containment: orient(edge, point) >= 0 for the 5 edges of Pi(s)")
groups = [("T", T), ("A_L Pi(s_L)", [AL(p) for p in Pi(sL)]), ("A_R Pi(s_R)", [AR(p) for p in Pi(sR)])]
for name, pts in groups:
    for j, p in enumerate(pts):
        vals = [orient(V[i], V[(i + 1) % 5], p) for i in range(5)]
        oks = [nonneg_on_unit(v) for v in vals]
        check(all(o for o, _ in oks), f"{name} vertex {j} = {list(p)}: " + ", ".join(n for _, n in oks))
log("(iii) separation of T from the children by the line through z_am, z_mb")
ok, note = pos_on_open_unit(orient(T[0], T[2], T[1]))
check(ok, f"orient(z_am, z_mb, z_ab) = {note} > 0 on (0,1)  (T nondegenerate, on the left)")
for name, pts in groups[1:]:
    for j, p in enumerate(pts):
        ok, note = nonneg_on_unit(-orient(T[0], T[2], p))
        check(ok, f"{name} vertex {j}: -orient = {note} >= 0")
log("(iv) children on either side of x = sW")
for j, p in enumerate(groups[1][1]):
    ok, note = nonneg_on_unit(swS - p[0]); check(ok, f"left vertex {j}: sW - x = {note} >= 0")
for j, p in enumerate(groups[2][1]):
    ok, note = nonneg_on_unit(p[0] - swS); check(ok, f"right vertex {j}: x - sW = {note} >= 0")
log("(v) T above the wall")
for j, p in enumerate(T):
    ok, note = pos_on_open_unit(p[1]); check(ok, f"T vertex {j}: y = {note} > 0 on (0,1)")

# ---------------------------------------------------------------- Part 2: ordering of the integer touches (arb)
log("Part 2: integer touches strictly increasing (arb, 200 bits)")
ctx.prec = 200
def root_bisect(coeffs, lo, hi, n=190):
    """enclosure of the unique root of the polynomial in [lo, hi] (sign change verified in exact rationals)."""
    from fractions import Fraction as F
    f = lambda x: sum(F(c) * x ** (len(coeffs) - 1 - i) for i, c in enumerate(coeffs))
    lo, hi = F(lo), F(hi); flo = f(lo)
    assert flo * f(hi) < 0
    for _ in range(n):
        m = (lo + hi) / 2
        if (f(m) < 0) == (flo < 0): lo = m
        else: hi = m
    return arb(lo.numerator) / lo.denominator, arb(hi.numerator) / hi.denominator
def enclose(coeffs, lo, hi):
    a, b = root_bisect(coeffs, lo, hi)
    return a.union(b)
# uniqueness of the real root: discriminant sign / derivative check, by sympy (exact)
x = sp.symbols("x")
check(sp.Poly(2 * x**3 - x**2 - 3 * x - 2, x).count_roots() == 1, "2t^3 - t^2 - 3t - 2 has exactly one real root")
check(sp.Poly(7 * x**3 - 10 * x**2 + 11 * x - 4, x).count_roots() == 1, "7l^3 - 10l^2 + 11l - 4 has exactly one real root")
TAU = enclose([2, -1, -3, -2], "3/2", 2); LAM = enclose([7, -10, 11, -4], "2/5", "3/5")
K = TAU * TAU + TAU + 1; MU = 1 / K; X0 = (TAU + 1) / (TAU * TAU + 1); Y0 = 1 - X0
log(f"  tau in {TAU}, lam in {LAM}, mu in {MU}")
# w_n = (tau X(n) - Y(n)/tau)/2 with X(-m) = X0 lam^m, Y(-m) = Y0 mu^m.
# w_{-m} - w_{-m-1} = [tau X0 lam^m (1-lam) - Y0 mu^m (1-mu)/tau]/2 = mu^m/2 [tau X0 (1-lam)(lam/mu)^m - Y0(1-mu)/tau]
# > 0 for all m >= 0 iff lam/mu >= 1 and the m = 0 bracket is > 0.
g0 = TAU * X0 * (1 - LAM) - Y0 * (1 - MU) / TAU
check(LAM > MU, f"lam > mu: lam - mu in {LAM - MU}")
check(g0 > 0, f"tau X0 (1-lam) - Y0 (1-mu)/tau in {g0} > 0  => top-wall touches w_n strictly increasing")
check(X0 > 0 and Y0 > 0 and LAM < 1 and MU < 1,
      "X0, Y0 > 0, lam, mu < 1 => left-wall touches v_n = (tau X(n) + Y(n)/tau)/2 strictly increasing")

# ---------------------------------------------------------------- Part 3: float cross-check on the real tree
log("Part 3 [num]: real wall tree vs the pentagons (touch seeds from float64 tau, lam; tree in exact rationals)")
from fractions import Fraction as Fr
tau = float(TAU.mid()); lam = float(LAM.mid()); mu = 1 / (tau * tau + tau + 1)
x0 = (tau + 1) / (tau * tau + 1); y0 = 1 - x0
def wtouch(n):
    m = -n; return Fr((tau * x0 * lam ** m - y0 * mu ** m / tau) / 2)
def sWf(q): return (2 + q) / (3 * (1 + q))
def in_pent(p, wa_, dw, q, tol=0):
    u = q / (1 + q); P = [(0, 0), (1, 0), (1, u / 2), (1 - u, 1), (0, (1 - u) / 2)]
    x_, y_ = (p[0] - wa_) / dw, p[1] / dw
    for i in range(5):
        (ax, ay), (bx, by) = P[i], P[(i + 1) % 5]
        if (bx - ax) * (y_ - ay) - (by - ay) * (x_ - ax) < -tol: return False
    return True
D = 12; bad = 0; ntri = 0
for n in (-1, -2):
    def rec(wa_, wb_, ka_, kb_, anc, d):
        global bad, ntri
        if d == 0: return
        q = Fr(kb_, ka_); dw = wb_ - wa_; wm_ = wa_ + sWf(q) * dw; km_ = ka_ + kb_
        z = lambda A, B, kA, kB: ((kB * A + kA * B) / (kA + kB), B - A)
        tri = [z(wa_, wm_, ka_, km_), z(wa_, wb_, ka_, kb_), z(wm_, wb_, km_, kb_)]
        ntri += 1
        for (A_, dw_, q_) in anc + [(wa_, dw, q)]:
            if not all(in_pent(p, A_, dw_, q_) for p in tri): bad += 1
        anc2 = anc + [(wa_, dw, q)]
        rec(wa_, wm_, ka_, km_, anc2, d - 1); rec(wm_, wb_, km_, kb_, anc2, d - 1)
    rec(wtouch(n), wtouch(n + 1), 1, 1, [], D)
check(bad == 0, f"{ntri} real contact triangles (depth {D}, two unit intervals), each inside every ancestor pentagon "
      f"(exact rational test, no tolerance): {bad} violations")

log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
