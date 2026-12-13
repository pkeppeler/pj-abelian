"""L27: the endpoint identity behind the slope half of CH (CH.md sec. 6).
For every proper quadruple with c0 <= K and every parent C_i (c_i > 0) with v = v_i0, a = a_i0 (annals_odo.vi0):
  (5.1a) |v|^2 = c0 + c_i                         [Annals Lemma 5.1, cited]
  (5.1b) v^2 = w_i c0 - w0 c_i  (complex square)  [Lemma 5.1 / e.lattice.matrix family, cited]
  (E)    A_{C_i}(i v) = -i a, i.e. a_0i := -i a_i0 = A_{C_i} v_0i with v_0i = i v_i0
and (E) is derived from (5.1a), (5.1b) and a = A_{C0} v in CH.md sec. 6; here all three are checked numerically.
Usage: python3 endpoint_check.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
import annals_odo as AO
from annals_odo import gi, gk
from fractions import Fraction as Fr
from collections import Counter
K = int(sys.argv[1]); st = Counter()
for q in AO.enumerate_quads(K).values():
    vs, as_ = AO.vi0(q); c0, w0 = q.C
    A0 = AO.AC(q.C)
    for i, (v, a) in enumerate(zip(vs, as_)):
        ci, wi = q.P[i]
        if ci == 0: st["line parent (excluded)"] += 1; continue
        st["a = A_C0 v"] += AO.Av(A0, v) == (Fr(a[0]), Fr(a[1]))
        st["|v|^2 = c0 + ci"] += v[0] ** 2 + v[1] ** 2 == c0 + ci
        st["v^2 = wi c0 - w0 ci"] += (v[0] ** 2 - v[1] ** 2, 2 * v[0] * v[1]) == (wi[0] * c0 - w0[0] * ci, wi[1] * c0 - w0[1] * ci)
        m = gk(-1, gi(a))
        st["(E) A_Ci(i v) = -i a"] += AO.Av(AO.AC(q.P[i]), gi(v)) == (Fr(m[0]), Fr(m[1]))
        st["pairs"] += 1
for k in sorted(st): print("  ", k, st[k])
ok = all(st[k] == st["pairs"] for k in st if k not in ("pairs", "line parent (excluded)"))
print("RESULT", "PASS" if ok else "FAIL")
