"""L27: the slope step of consecutive boundary-string tiles, for every pair of tangent parents, including the
unit-unit pairs that produce the diagonal step 1 - i of the upper unit circle (R14 sec. 14 Finding 3).
For every proper quadruple with c0 <= K and each stored parent pair (C_j, C_i) with vector v = v_ji, slope a = a_ji
(q.v = (v21, v32, v13), q.a likewise), c_i > 0, check:
  (5.1a) |v|^2 = c_i + c_j            (5.1b) v^2 = c_i w_j - c_j w_i            (5.1d) 2 v a = w_i + w_j
and the consequence (E')  a = A_{C_i} v  (complex: A_C v = (v/c + (w/c) conj v)/2), derived in UPRIME.md sec. 5.
Usage: python3 slope_step_check.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
import annals_odo as AO
from fractions import Fraction as Fr
from collections import Counter
def cm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
K = int(sys.argv[1]); st = Counter()
for q in AO.enumerate_quads(K).values():
    v21, v32, v13 = q.v; a21, a32, a13 = q.a; P = q.P
    for (j, i, v, a) in ((1, 0, v21, a21), (2, 1, v32, a32), (0, 2, v13, a13)):
        (ci, wi), (cj, wj) = P[i], P[j]
        if ci == 0: continue
        typ = ("unit" if ci == 1 else "circle") + "-" + ("line" if cj == 0 else "unit" if cj == 1 else "circle")
        st[(typ, "pairs")] += 1
        st[(typ, "5.1a")] += v[0] ** 2 + v[1] ** 2 == ci + cj
        st[(typ, "5.1b")] += cm(v, v) == (ci * wj[0] - cj * wi[0], ci * wj[1] - cj * wi[1])
        va = cm(v, a); st[(typ, "5.1d")] += (2 * va[0], 2 * va[1]) == (wi[0] + wj[0], wi[1] + wj[1])
        st[(typ, "E'")] += AO.Av(AO.AC(P[i]), v) == (Fr(a[0]), Fr(a[1]))
        if ci == 1 and cj == 1: st[("unit-unit step vectors", tuple(v))] += 1
for k in sorted(st, key=str): print("  ", k, st[k])
ok = all(st[(t, n)] == st[(t, "pairs")] for (t, n) in st if n in ("5.1a", "5.1b", "5.1d", "E'"))
print("RESULT", "PASS" if ok else "FAIL")
