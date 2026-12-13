r"""L24: L29's periodic parts p of the Diamond families are exactly the LPS Lemma 4.5 periodic parts.
For k = 2..6: psi = g_k - x^T A_k x / 2 - l.x (l chosen so psi is L_k-periodic), p = psi - mean; compare the multiset of
p values with the L29 record of curvature c = 2k(k+1) (same multiset up to the symmetry relating frames), and
report min p. Also prints the conjectured Diamond shift (k-1)/(8(k+1)) = c_{k-1}/(8 c_k).
Usage: python3 diamondp.py path/to/w4800_patches.json"""
import sys, json
from fractions import Fraction as F
from collections import Counter
import diamondsg as D
rec = json.load(open(sys.argv[1]))['pieces']
for k in range(2, 7):
    c = 2 * k * (k + 1)
    A = [[F(k, 2 * (k + 1)), F(1, 2)], [F(1, 2), F(1 - k, 2 * k)]]
    Q = lambda x: (A[0][0] * x[0] * x[0] + 2 * A[0][1] * x[0] * x[1] + A[1][1] * x[1] * x[1]) / 2
    v1, v2 = (0, -2 * k), (k + 1, k); det = v1[0] * v2[1] - v1[1] * v2[0]
    def red(x):
        a = F(x[0] * v2[1] - x[1] * v2[0], det); b = F(v1[0] * x[1] - v1[1] * x[0], det)
        return (a - (a.numerator // a.denominator), b - (b.numerator // b.denominator))
    g = lambda x: D.g(k, x)[0]
    x0 = (0, k)
    inc = lambda v: g((x0[0] + v[0], x0[1] + v[1])) - g(x0) - (Q((x0[0] + v[0], x0[1] + v[1])) - Q(x0))
    i1, i2 = inc(v1), inc(v2)
    l0 = (i1 * v2[1] - i2 * v1[1]) / det; l1 = (v1[0] * i2 - v2[0] * i1) / det
    vals = {}
    for s in D.sqset(k):
        for x in D.V4(s): vals.setdefault(red(x), g(x) - Q(x) - l0 * x[0] - l1 * x[1])
    mean = sum(vals.values()) / len(vals)
    mine = Counter(v - mean for v in vals.values())
    match = [r['A'] for r in rec if (lambda a, b: a + b - 2)(F(r['A'][0]), F(r['A'][1])) == F(1, c) and Counter(F(v) for v in r['p'].values()) == mine]
    anyc = [r['A'] for r in rec if (lambda a, b: a + b - 2)(F(r['A'][0]), F(r['A'][1])) == F(1, c)]
    print("k=%d c=%d min p=%s  L29 records with this curvature: %d, with identical p multiset: %d  conjectured shift %s" % (
        k, c, min(mine), len(anyc), len(match), F(k - 1, 8 * (k + 1))))
