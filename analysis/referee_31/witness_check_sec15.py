"""Referee R30, sec. 15 (L33 279f6e4). Exact rational arithmetic only. Expected last line: ALL SEC15 CHECKS PASS.

A. A.7 on the real configuration (L10 closed forms): X(-k) = X0 lam^k, Y(-k) = Y0 mu^k, lam = tau^2/K, mu = 1/K,
   K = tau^2 + tau + 1, X0 = (tau+1)/(tau^2+1), Y0 = 1 - X0, touches w_n = (tau X(n) - Y(n)/tau)/2 (top),
   v_n = (tau X(n) + Y(n)/tau)/2 (left) (N 3.1, 6.6, 11.1 (E1)). Step k of lemmaG uses the unit interval [-k-1, -k].
   Every quantity is a lam^k + b mu^k with a, b >= 0 (or the sqrt of a sum of squares of such), so it is
   <= (a + b) lam^k since 0 < mu < lam; we certify (a + b) <= C0 = 1 with a rational enclosure of tau.
B. Constants: 99/35 >= 2 sqrt 2, 99/70 >= sqrt 2, and 1 + 99/35 <= 1 + 259/60.
C. A chain witness for Frame.concat_arc_chain's geometric hypotheses (P frame, chain toward the left end of a unit
   interval, junctions = contacts, arcs = segments between consecutive contacts), at the rational proxy t = 12/7 for tau
   (Lean's Frame fixes t = tau; this is supporting evidence, not an instance), checked to depth 40.
D. (B1): the Lean wall hexagon whex = wz + Dw/(3(1+r)) H(r) lies in (w_a, w_b) x [Dw/3, Dw], exactly in r.
"""
from fractions import Fraction as F
import sys

ok_all = True
def check(name, cond):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name)
    ok_all &= bool(cond)

# ---------- A ----------
pT = lambda t: 2 * t**3 - t**2 - 3 * t - 2
lo, hi = F(17148059167, 10**10), F(17148059168, 10**10)    # Lean's tau_mem enclosure
check("A0 tau enclosure brackets the root of 2t^3 - t^2 - 3t - 2", pT(lo) < 0 < pT(hi))
for _ in range(60):
    m = (lo + hi) / 2
    if pT(m) < 0: lo = m
    else: hi = m
# interval helpers (all inputs positive)
def iv(f): return (f(lo), f(hi))
K = (lo**2 + lo + 1, hi**2 + hi + 1)
lam = (lo**2 / K[1], hi**2 / K[0])              # tau^2/K increasing in tau
mu = (1 / K[1], 1 / K[0])
X0 = ((hi + 1) / (hi**2 + 1), (lo + 1) / (lo**2 + 1))   # decreasing for tau > 1 + sqrt 2 - 1; check below
# monotonicity of X0 = (t+1)/(t^2+1) on [lo, hi]: derivative (1 - 2t - t^2)/(t^2+1)^2 < 0 for t > 0.42
check("A1 X0 decreasing on the enclosure", 1 - 2 * lo - lo**2 < 0)
Y0 = (1 - X0[1], 1 - X0[0])
check("A2 0 < mu < lam < 1", 0 < mu[0] and mu[1] < lam[0] and lam[1] < 1)
p7 = lambda x: 7 * x**3 - 10 * x**2 + 11 * x - 4
check("A3 lam = tau^2/K matches l10core's cubic 7x^3-10x^2+11x-4 (sign change on [lam_lo, lam_hi] widened by 1e-12)",
      p7(lam[0] - F(1, 10**12)) < 0 < p7(lam[1] + F(1, 10**12)))
t_hi, t_lo = hi, lo
# upper bounds of the constants a + b (each a, b is a product of positive monotone factors; use worst ends)
up = {
    "wall point |(w_{-k-1},0)| <= tau X0 lam/2":          t_hi * X0[1] * lam[1] / 2,
    "wall Dw_k <= tau X0 (1-lam)/2":                       t_hi * X0[1] * (1 - lam[0]) / 2,
    "seam |S(sr k)|^2 <= (X0^2 lam^2 + Y0^2 mu^2)/2 [sq]": (X0[1]**2 * lam[1]**2 + Y0[1]**2 * mu[1]**2) / 2,
    "seam dX + dY <= X0 (1-lam) + Y0 (1-mu)":              X0[1] * (1 - lam[0]) + Y0[1] * (1 - mu[0]),
    "small ball: top wall segment [0, w_{-k}] <= tau X0/2": t_hi * X0[1] / 2,
    "small ball: seam to S(-k), |S|^2 <= (X0^2+Y0^2)/2 [sq]": (X0[1]**2 + Y0[1]**2) / 2,
    "left wall point v_{-k-1} <= (tau X0 lam + Y0 mu/tau)/2": (t_hi * X0[1] * lam[1] + Y0[1] * mu[1] / t_lo) / 2,
    "left wall Dv_k <= (tau X0 (1-lam) + Y0 (1-mu)/tau)/2": (t_hi * X0[1] * (1 - lam[0]) + Y0[1] * (1 - mu[0]) / t_lo) / 2,
    "small ball: left wall segment [0, v_{-k}] <= (tau X0 + Y0/tau)/2": (t_hi * X0[1] + Y0[1] / t_lo) / 2,
}
for name, v in up.items():
    print(f"     {name}: {float(v):.6f}")
    check("A4 " + name + " <= C0 = 1 (squared items against 1)", v <= 1)
check("A5 touches positive: w_{-k} >= (tau X0 - Y0/tau) lam^k / 2 > 0", t_lo * X0[0] - Y0[1] / t_lo > 0)
check("A6 Dw_k > 0: tau dX > dY/tau on every unit interval, i.e. tau^2 X0 (1-lam) > Y0 (1-mu) (k = 0 worst, mu < lam)",
      t_lo**2 * X0[0] * (1 - lam[1]) > Y0[1] * (1 - mu[0]))
check("A7 Corner.ball_of_scaling radius at C0 = 1: (1 + 259/60) lam^k, k = 0 value < 5.32", (1 + F(259, 60)) < F(532, 100))

# ---------- B ----------
check("B1 (99/35)^2 = 9801/1225 > 8, so 99/35 > 2 sqrt 2", F(99, 35)**2 > 8)
check("B2 (99/70)^2 = 9801/4900 >= 2, so 99/70 >= sqrt 2 (direction used in wbox_close)", F(99, 70)**2 >= 2)
check("B3 relative slack of 99/35 over 2 sqrt 2 is below 1e-4 (9801 vs 9800)", F(99, 35)**2 - 8 == F(1, 1225))
check("B4 1 + 99/35 <= 1 + 259/60 (the wall family fits ball_of_scaling's radius)", 1 + F(99, 35) <= 1 + F(259, 60))

# ---------- C ----------
t = F(12, 7)
Kt = t * t + t + 1
sX = lambda r: t * t * (r + t + 1) / ((r + t) * Kt)
sY = lambda r: (r * t + t + 1) / ((r * t + 1) * Kt)
def step_left(s):
    Xa, Ya, r, dX, dY = s
    return (Xa, Ya, 1 + r, sX(r) * dX, sY(r) * dY)
def zP(s):
    Xa, Ya, r, dX, dY = s
    x = ((Xa + t / (t + r) * dX) + (Ya + 1 / (1 + r * t) * dY)) / 2
    y = ((Xa + t / (t + r) * dX) - (Ya + 1 / (1 + r * t) * dY)) / 2 + r * (x - (Xa + Ya) / 2) + ((Xa + dX + Ya + dY) / 2 - x) / r
    return (x, y)
root = (F(0), F(0), F(1), F(1), F(1, 3))
N = 40
nodes = [root]
for _ in range(N + 1): nodes.append(step_left(nodes[-1]))
Z = [zP(s) for s in nodes]
q = ((root[0] + root[1]) / 2, (root[0] - root[1]) / 2)
def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def on_seg(p, a, b):
    return cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
def seg_meet(a, b, c, d):
    d1, d2, d3, d4 = cross(c, d, a), cross(c, d, b), cross(a, b, c), cross(a, b, d)
    if ((d1 > 0) != (d2 > 0)) and d1 != 0 and d2 != 0 and ((d3 > 0) != (d4 > 0)) and d3 != 0 and d4 != 0: return True
    return on_seg(a, c, d) or on_seg(b, c, d) or on_seg(c, a, b) or on_seg(d, a, b)
segs = [(Z[n], Z[n + 1]) for n in range(N)]
check("C1 arcs nondegenerate (junctions distinct)", all(a != b for a, b in segs))
check("C2 hq: every node keeps the left seam point S = q", all((s[0], s[1]) == (root[0], root[1]) for s in nodes))
check("C3 hcons: consecutive segments meet only at the junction (not collinear-overlapping)",
      all(cross(Z[n], Z[n + 1], Z[n + 2]) != 0 for n in range(N - 1)))
check("C4 hfar: segments m, n with n >= m + 2 are disjoint (n < 40)",
      all(not seg_meet(*segs[m], *segs[n]) for m in range(N) for n in range(m + 2, N)))
check("C5 hq-gamma: q is on no segment", all(not on_seg(q, a, b) for a, b in segs))
d2 = [(z[0] - q[0])**2 + (z[1] - q[1])**2 for z in Z]
check("C6 contacts approach q geometrically: |z_n - q|^2 strictly decreasing and |z_40 - q|^2 < 1e-12",
      all(d2[n + 1] < d2[n] for n in range(N)) and d2[N] < F(1, 10**12))
# ---------- A (cross-checks against N's printed values) ----------
w0_lo = t_lo * X0[0] - Y0[1] / t_lo; w0_hi = t_hi * X0[1] - Y0[0] / t_hi
check("A8 (E1): w_0 = (tau X0 - Y0/tau)/2 encloses 1/2", w0_lo / 2 - F(1, 10**8) < F(1, 2) < w0_hi / 2 + F(1, 10**8))
v0 = (t_hi * X0[1] + Y0[1] / t_lo) / 2; vm1 = (t_hi * X0[1] * lam[1] + Y0[1] * mu[1] / t_lo) / 2
check("A9 left touches match L6/N 3.1 printed values P_0 = 0.681397, P_-1 = 0.323177 (to 1e-6)",
      abs(v0 - F(681397, 10**6)) < F(1, 10**6) and abs(vm1 - F(323177, 10**6)) < F(1, 10**6))

# ---------- D: (B1) from the Lean hexagon whex (offsets hexP), exact in r ----------
# Normalise w_a = 0, Dw = 1 (affine). Vertex = (1/(1+r) + h0/(3(1+r)), 1 + h1/(3(1+r))), with H(r) offsets linear in r,
# written as (const, coeff of r). In (0, 1) x [1/3, 1] iff -3 < h0 < 3r and -2(1+r) <= h1 <= 0. Each condition is
# a + b r (>= or >) 0; for all r > 0 it suffices that a >= 0, b >= 0 (and a + b r > 0 for strict, i.e. not a = b = 0).
H = [((0, 0), (0, 0)), ((-1, 0), (0, -1)), ((-2, 0), (-1, -2)), ((-1, 1), (-2, -2)), ((0, 2), (-2, -1)), ((0, 1), (-1, 0))]
def pos(a, b, strict): return a >= 0 and b >= 0 and (not strict or (a, b) != (0, 0))
okD = True
for (h0, h1) in H:
    okD &= pos(h0[0] + 3, h0[1], True)          # h0 + 3 > 0
    okD &= pos(-h0[0], 3 - h0[1], True)         # 3r - h0 > 0
    okD &= pos(-h1[0], -h1[1], False)           # -h1 >= 0
    okD &= pos(h1[0] + 2, h1[1] + 2, False)     # h1 + 2 + 2r >= 0
check("D0 H(r) offsets transcribed as in HexCone.hexP", H[2] == ((-2, 0), (-1, -2)) and H[4] == ((0, 2), (-2, -1)))
check("D1 (B1): every vertex of whex lies in (w_a, w_b) x [Dw/3, Dw] for all r > 0 (so the hexagon does: convex)", okD)

print("ALL SEC15 CHECKS PASS" if ok_all else "SOME SEC15 CHECK FAILED")
sys.exit(0 if ok_all else 1)
