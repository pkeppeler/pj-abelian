"""Referee R30, sec. 18 (L33 de72397). Exact arithmetic in Q(tau) (qtau.py; signs certified by a rational
enclosure of tau). Expected last line: ALL SEC18 CHECKS PASS.

A. QUnits.zid on the real configuration: the seam-Y contact zY (ContactY.zYx/zYy, r = 1) of the unit interval
   [n, n+1] equals the top-wall contact wz = ((w_n + w_{n+1})/2, w_{n+1} - w_n), w = (tau X - Y/tau)/2, exactly.
   Both sides are linear in the X-part (scale lam^k) and the Y-part (scale mu^k), lam != mu, so checking the two parts
   separately proves it for every k.
B. The cheap contact-triangle instance of FillLPS / FillPairs (arcs = triangle sides between node contacts), on the
   real unit-interval tree [-1, 0] (Xa = X0 lam, Ya = Y0 mu, r = 1, dX = X0 (1 - lam), dY = Y0 (1 - mu)), for the
   P frame (contact zP) and the Y frame (contact zY), to depth 4 (31 nodes, 93 segments, all pairs):
   FillLPS.arc/meet (nondegenerate triangles), FillPairs.zc_inj, FillPairs.meet (segments of distinct nodes meet
   only at a shared contact label). FillLPS.hex is Lean (R31.tri_subset_hex / tri_subset_hexY, sec. 17).
   FillPairs.seam is not checked (it needs the seam function). Finite depth: evidence, not a proof for all nodes.
"""
import sys, itertools
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from qtau import Q, T, sign
from fractions import Fraction as F
ok = True
def check(n, c):
    global ok; print(("PASS " if c else "FAIL ") + n); ok &= bool(c)

t = T
check("A0 tau satisfies 2t^3 - t^2 - 3t - 2 = 0 in Q(tau)", (2 * t * t * t - t * t - 3 * t - 2).is_zero())
K = t * t + t + 1; lam = t * t / K; mu = 1 / K
X0 = (t + 1) / (t * t + 1); Y0 = 1 - X0

def zY(Xa, Ya, r, dX, dY):
    A = Xa + t / (t + r) * dX; B = Ya + 1 / (1 + r * t) * dY
    return ((A + B) / 2 + r * ((A - B) / 2 - (Xa - Ya) / 2) + ((Xa + dX - (Ya + dY)) / 2 - (A - B) / 2) / r, (A - B) / 2)
def zP(Xa, Ya, r, dX, dY):
    A = Xa + t / (t + r) * dX; B = Ya + 1 / (1 + r * t) * dY
    x = (A + B) / 2
    return (x, (A - B) / 2 + r * (x - (Xa + Ya) / 2) + ((Xa + dX + Ya + dY) / 2 - x) / r)

for name, (Xa, Ya, dX, dY, Xb, Yb) in (("X", (lam, Q(0), 1 - lam, Q(0), Q(1), Q(0))), ("Y", (Q(0), mu, Q(0), 1 - mu, Q(0), Q(1)))):
    x, y = zY(Xa, Ya, Q(1), dX, dY)
    wn = (t * Xa - Ya / t) / 2; wn1 = (t * Xb - Yb / t) / 2
    check(f"A1 zid, {name}-part: zY = ((w_n + w_(n+1))/2, w_(n+1) - w_n) exactly", (x - (wn + wn1) / 2).is_zero() and (y - (wn1 - wn)).is_zero())

# ---------- B ----------
KT = t * t + t + 1
def sX(r): return t * t * (r + t + 1) / ((r + t) * KT)
def sY(r): return (r * t + t + 1) / ((r * t + 1) * KT)
def step(s, b):
    Xa, Ya, r, dX, dY = s
    if b: return (Xa + sX(r) * dX, Ya + sY(r) * dY, r / (1 + r), (1 - sX(r)) * dX, (1 - sY(r)) * dY)
    return (Xa, Ya, 1 + r, sX(r) * dX, sY(r) * dY)
root = (X0 * lam, Y0 * mu, Q(1), X0 * (1 - lam), Y0 * (1 - mu))
D = 4
nodes = {(): root}
for d in range(D + 1):
    for sig in [s for s in nodes if len(s) == d]:
        for b in (False, True): nodes[(b,) + sig] = step(nodes[sig], b)   # cons convention: b :: sigma
inner = [s for s in nodes if len(s) <= D]
def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def eqp(p, q): return (p[0] - q[0]).is_zero() and (p[1] - q[1]).is_zero()
def between(p, a, b):   # p collinear with a, b: is p in the closed segment?
    return all(sign(min_ := (p[i] - a[i]) * (p[i] - b[i])) <= 0 for i in (0, 1))
def violations(Z, segs):
    bad = 0
    for (e1, n1), (e2, n2) in itertools.combinations(segs, 2):
        if n1 == n2: continue
        a, b = Z[e1[0]], Z[e1[1]]; c, d = Z[e2[0]], Z[e2[1]]
        shared = set(e1) & set(e2)
        d1, d2, d3, d4 = sign(cross(c, d, a)), sign(cross(c, d, b)), sign(cross(a, b, c)), sign(cross(a, b, d))
        if d1 == d2 == d3 == d4 == 0:   # collinear: allowed only if they touch at most at a shared endpoint
            touch = [p for p in (a, b) if between(p, c, d)] + [p for p in (c, d) if between(p, a, b)]
            if any(not any(eqp(p, Z[l]) for l in shared) for p in touch) or (touch and not shared): bad += 1
            continue
        if d1 * d2 < 0 and d3 * d4 < 0: bad += 1; continue
        touch = [p for p, dd in ((a, d1), (b, d2)) if dd == 0 and between(p, c, d)] + \
                [p for p, dd in ((c, d3), (d, d4)) if dd == 0 and between(p, a, b)]
        for p in touch:
            if not any(eqp(p, Z[l]) for l in shared): bad += 1; break
    return bad
for fname, zf in (("P", zP), ("Y", zY)):
    Z = {s: zf(*nodes[s]) for s in nodes}
    segs = []
    for s in inner:
        segs.append(((s, (False,) + s), s))            # a-arm: z_sigma -> z_(false::sigma)
        segs.append(((s, (True,) + s), s))             # b-arm
        segs.append((((False,) + s, (True,) + s), s))  # m-arc
    check(f"B1 {fname}: FillLPS.arc/meet - every node triangle is nondegenerate (31 nodes)",
          all(sign(cross(Z[s], Z[(False,) + s], Z[(True,) + s])) != 0 for s in inner))
    pts = list(Z.items())
    check(f"B2 {fname}: FillPairs.zc_inj - the {len(pts)} contacts are pairwise distinct",
          all(not eqp(p, q) for (s1, p), (s2, q) in itertools.combinations(pts, 2)))
    bad = violations(Z, segs)
    check(f"B3 {fname}: FillPairs.meet - sides of distinct node triangles meet only at shared contact labels "
          f"({len(segs)} segments, 0 violations; found {bad})", bad == 0)
# negative control: move the root's right-child contact onto a deep left-subtree contact; the checker must object
Zm = {s_: zP(*nodes[s_]) for s_ in nodes}; Zm[(True,)] = Zm[(False, False, False)]
segs_m = [(((s_, (False,) + s_)), s_) for s_ in inner] + [(((s_, (True,) + s_)), s_) for s_ in inner] + \
         [((((False,) + s_, (True,) + s_)), s_) for s_ in inner]
check("B4 negative control: a moved contact produces violations", violations(Zm, segs_m) > 0)
print("ALL SEC18 CHECKS PASS" if ok else "SOME SEC18 CHECK FAILED"); sys.exit(0 if ok else 1)
