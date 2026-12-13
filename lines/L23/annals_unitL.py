"""L23 M14 (R14-5): left-lattice adjacency for unit-circle tile odometers, and compatibility of L-adjacent ones.
Unit circle C = (1, w), w = 1 + 2z, z = x + i y (x, y integers; symbolic here). A_C = ((1 + Re w)/2, Im w/2,
(1 - Re w)/2) (annals_odo.AC with c = 1). Tile odometer (Def. 9.3, corrected base value m = Im z, sec. 3): on s_0,
h(0) = h(1) = h(i) = 0, h(1+i) = y. Semi-proper data (the base quadruple, translated): v = (-1-i, 1, i), a = A_C v.
DEFINITION (R14-5). Unit tile odometers h, h' of the same unit circle C are left-lattice adjacent if
cent(h') - cent(h) = +-e and slope(h') - slope(h) = +-A_C e for some e in {-1-i, 1, i}; i.e.
h'(x) = h(x - e) + (A_C e).x + const.
Checks (sympy, exact, symbolic in x, y and the translation t):
  BASEA  a_i0 = A_C v_i0 for the base quadruple (z = 0), from annals_odo's corrected base a-vectors.
  COMP   L-adjacent unit odometers are compatible: for e = 1 and e = i (edge contact, 2 common vertices) h' - h is
         constant on the common edge; for e = 1 + i (corner contact, 1 common vertex) trivially.
  TELE   along any G1 string the slope differences telescope: sum of A_C e_m = A_C (sum e_m) (linearity), which is
         what Lemma 9.8's slope argument uses.
Usage: python3 annals_unitL.py"""
import sys
import sympy as sp
import annals_odo as AO
x, y, t1, t2 = sp.symbols("x y t1 t2", integer=True)
fail = []
w = (1 + 2 * x, 2 * y)
A = (sp.Rational(1, 2) * (1 + w[0]), sp.Rational(1, 2) * w[1], sp.Rational(1, 2) * (1 - w[0]))
def Av(e): return (A[0] * e[0] + A[1] * e[1], A[1] * e[0] + A[2] * e[1])
base = {(0, 0): 0, (1, 0): 0, (0, 1): 0, (1, 1): y}
def h(t, al, p):   # odometer translation of the base by t with slope shift al, at point p
    return base[(p[0] - t[0], p[1] - t[1])] + al[0] * p[0] + al[1] * p[1]
t = (t1, t2)
for e in ((1, 0), (0, 1), (1, 1)):
    tp = (t1 + e[0], t2 + e[1]); al = Av(e)
    common = [(t1 + a, t2 + b) for (a, b) in base if (a - e[0], b - e[1]) in base]
    diffs = {sp.expand(h(tp, al, p) - h(t, (0, 0), p)) for p in common}
    ok = len(diffs) <= 1
    print("  COMP e = %s: %d common vertices, h' - h on them: %s -> %s" % (e, len(common), sorted(map(str, diffs)), "compatible" if ok else "FAIL"))
    if not ok: fail.append(("COMP", e))
# BASEA
q0 = (1, (1, 0)); v = ((-1, -1), (1, 0), (0, 1))
a0 = (AO.ga((1, 1), (0, 0)), (-1, 0), AO.gs((0, -1), (0, 0)))   # corrected base a21, a32, a13 at z = 0
a21, a32, a13 = a0
as_ = (AO.ga(a13, AO.gi(a21)), AO.ga(a21, AO.gi(a32)), AO.ga(a32, AO.gi(a13)))
A0 = AO.AC(q0)
for vi, ai in zip(v, as_):
    ok = AO.Av(A0, vi) == ai
    print("  BASEA v_i0 = %s: a_i0 = %s, A_C v_i0 = %s %s" % (vi, ai, AO.Av(A0, vi), "ok" if ok else "FAIL"))
    if not ok: fail.append(("BASEA", vi))
print("  TELE: A_C is linear, so sum_m A_C e_m = A_C sum_m e_m  [trivial]")
print("RESULT", "PASS" if not fail else "FAIL"); sys.exit(1 if fail else 0)
