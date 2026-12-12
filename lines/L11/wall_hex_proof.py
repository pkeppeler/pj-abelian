"""L11: (G2') for the LPS fill HEXAGONS of the wall families (L10 Thm 5: Z = z_ab + Dw/(3(1+r)) H(r)).
Exact over Q(s), s = r/(1+r): no floating point in the proof. Exits nonzero on failure. Log: wall_hex_proof.log.

H(r) - z_ab = [(0,0), (-1,-r), (-2,-(2r+1)), (r-1,-2(r+1)), (2r,-(r+2)), (r,-1)]  for [z_ab, c_a, z_am, c_m, z_mb, c_b].
Container (normalised w_a = 0, Dw = 1): Pi(s) = conv{O=(0,0), E=(1,0), B, c_b, z_ab, c_a, A}, A = line(z_am, c_a)
at x = 0, B = line(c_b, z_mb) at x = 1: the roof follows the hexagon's upper chain z_am c_a z_ab c_b z_mb, with
vertical sides at the two wall touches.

Lemma WZ (all s in (0,1)): (i) Pi(s) convex; (ii) Z(s), A_L Pi(s_L), A_R Pi(s_R) subset Pi(s); (iii) Z and the left
child container are separated by a line through z_am that is a side line of Z (one of the two tangent lines at z_am),
likewise at z_mb for the right child; (iv) children separated by x = sW; (v) Z subset {y >= 1/3} (off the wall).
"""
import os, sys
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "wall_hex_proof.log"), "w")
FAIL = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); out.write(x + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)

s, t = sp.symbols("s t")
def sign_cert(p):
    p = sp.Poly(sp.expand(p), s); n = p.degree()
    if n <= 0:
        c = p.as_expr(); return 0 if c == 0 else (1 if c > 0 else -1)
    q = sp.Poly(sp.expand(sp.cancel(p.as_expr().subs(s, t / (1 + t)) * (1 + t) ** n)), t)
    cs = q.all_coeffs()
    if all(c >= 0 for c in cs): return 1
    if all(c <= 0 for c in cs): return -1
    return None
def nonneg(expr):
    """certificate: expr(s) >= 0 on (0,1) (one-sign Bernstein-type coefficients of numerator and denominator)."""
    expr = sp.factor(sp.together(expr))
    if expr == 0: return True, "0 (exact)"
    num, den = sp.fraction(expr)
    a, b = sign_cert(num), sign_cert(den)
    ok = a is not None and b is not None and a * b == 1
    return ok, str(expr)

r = s / (1 - s)                       # r in (0, inf)
def M(x, y): return sp.Matrix([x, y])
def hexagon(rr):
    zab = M(1 / (1 + rr), 1)
    Hs = [M(0, 0), M(-1, -rr), M(-2, -(2 * rr + 1)), M(rr - 1, -2 * (rr + 1)), M(2 * rr, -(rr + 2)), M(rr, -1)]
    return [(zab + h / (3 * (1 + rr))).applyfunc(sp.cancel) for h in Hs]
def line_at_x(p, q, x): return sp.cancel(p[1] + (q[1] - p[1]) / (q[0] - p[0]) * (x - p[0]))
def container(rr):
    zab, ca, zam, cm, zmb, cb = hexagon(rr)
    return [M(0, 0), M(1, 0), M(1, line_at_x(cb, zmb, 1)), cb, zab, ca, M(0, line_at_x(zam, ca, 0))]
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def orient(p, q, x): return sp.cancel(cross(q - p, x - p))
sW = (2 + r) / (3 * (1 + r))
AL = lambda p: (sW * p).applyfunc(sp.cancel)
AR = lambda p: (M(sW, 0) + (1 - sW) * p).applyfunc(sp.cancel)
rL, rR = 1 + r, r / (1 + r)

Zh = hexagon(r); zab, ca, zam, cm, zmb, cb = Zh
log("Part 0: hexagon facts (L10 Thm 5 / orchestrator's H(r)), exact")
check(all(sp.simplify(e) == 0 for e in AL(hexagon(rL)[0]) - zam), "z_am = A_L(z_ab(child)) (shared contact with the left child)")
check(all(sp.simplify(e) == 0 for e in AR(hexagon(rR)[0]) - zmb), "z_mb = A_R(z_ab(child))")
check(all(sp.simplify(e) == 0 for e in cm - M(sW, sp.Rational(1, 3))), "c_m = (sW, 1/3): directly above the touch w_m")
for nm, (p, q, x) in {"z_ab": (cb, zab, ca), "z_am": (ca, zam, cm), "z_mb": (cm, zmb, cb)}.items():
    u, v = q - p, x - q
    check(sp.simplify(u.dot(v)) == 0, f"right angle of Z at {nm}")

V = container(r); n = len(V)
log("(i) Pi(s) convex (CCW O, E, B, c_b, z_ab, c_a, A)")
for i in range(n):
    ok, txt = nonneg(orient(V[i], V[(i + 1) % n], V[(i + 2) % n])); check(ok, f"turn at {i + 1}: {txt} >= 0")
log("(ii) Z, A_L Pi(s_L), A_R Pi(s_R) inside Pi(s)")
groups = [("Z", Zh), ("L", [AL(p) for p in container(rL)]), ("R", [AR(p) for p in container(rR)])]
for name, pts in groups:
    for j, p in enumerate(pts):
        res = [nonneg(orient(V[i], V[(i + 1) % n], p)) for i in range(n)]
        check(all(o for o, _ in res), f"{name}{j} inside: " + ", ".join(tx for _, tx in res))
log("(iii) Z vs children: exact tangent-line separators at the shared contacts")
def try_sep(v0, cands, other, label):
    for (a, b, nm) in cands:
        zs = [orient(a, b, x) for x in Zh]; os_ = [orient(a, b, x) for x in other]
        for sg in (1, -1):
            res = [nonneg(sg * e) for e in zs] + [nonneg(-sg * e) for e in os_]
            if all(o for o, _ in res):
                check(True, f"{label}: separated by the line {nm} (Z on the {'left' if sg == 1 else 'right'})"); return
    check(False, f"{label}: no tangent-line separator certified")
try_sep(zam, [(zam, ca, "z_am c_a"), (zam, cm, "z_am c_m")], groups[1][1], "Z vs left child")
try_sep(zmb, [(zmb, cb, "z_mb c_b"), (zmb, cm, "z_mb c_m")], groups[2][1], "Z vs right child")
log("(iii') strictness for closed disjointness (1a): the line through z_am, c_m meets the left container exactly in")
log("  its edge [z_am, c_b(left)] (vertices 3, 4 on the line, all others strictly on the far side); same on the right")
def strict(e):
    ok, txt = nonneg(e); return ok and txt != "0 (exact)", txt
Lv = groups[1][1]; Rv = groups[2][1]
for j, p in enumerate(Lv):
    e = -orient(zam, cm, p)
    if j in (3, 4): check(sp.simplify(e) == 0, f"L{j} exactly on line z_am c_m")
    else: ok, txt = strict(e); check(ok, f"L{j} strictly beyond line z_am c_m: {txt}")
for j, p in enumerate(Rv):
    e = orient(zmb, cm, p)
    if j in (4, 5): check(sp.simplify(e) == 0, f"R{j} exactly on line z_mb c_m")
    else: ok, txt = strict(e); check(ok, f"R{j} strictly beyond line z_mb c_m: {txt}")
for j, p in enumerate(Zh):
    ok1, _ = strict(p[0]); ok2, _ = strict(1 - p[0]); check(ok1 and ok2, f"Z{j}: 0 < x < 1 strictly (hexagon in the open strip of its node)")

log("(iv) children on either side of x = sW")
for j, p in enumerate(groups[1][1]):
    ok, txt = nonneg(sW - p[0]); check(ok, f"L{j}: sW - x = {txt}")
for j, p in enumerate(groups[2][1]):
    ok, txt = nonneg(p[0] - sW); check(ok, f"R{j}: x - sW = {txt}")
log("(v) Z off the wall: every vertex has y >= 1/3")
for j, p in enumerate(Zh):
    ok, txt = nonneg(p[1] - sp.Rational(1, 3)); check(ok, f"Z{j}: y - 1/3 = {txt}")
log("(vi) Z inside the strip 0 <= x <= 1 (needed for different unit intervals)")
for j, p in enumerate(Zh):
    ok1, _ = nonneg(p[0]); ok2, _ = nonneg(1 - p[0]); check(ok1 and ok2, f"Z{j}: 0 <= x <= 1")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
