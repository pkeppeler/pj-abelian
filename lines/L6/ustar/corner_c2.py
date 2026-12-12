"""(C2) for L9 Prop. C: corner self-similarity of the piece families.
R^n f(x) = lam^{2n} f(x / lam^n) + n xi eta maps a piece at cross term c to one at c + n (sign chosen so level n -> level 0).
For each base fraction c0 in [-1, 0] (Farey depth <= 3) and each family (P, Y Ford pieces; top/left wall pieces via the
same construction), compare R^n q_{c0 - n} with q_{c0}: defect in the linear part and the constant, n = 1..10.
Expect boundedness and decay like (mu/lam)^n, mu/lam = 0.3400714."""
import numpy as np, json
from fractions import Fraction
from pieces import piece_table
import seam_solver as ss
kinds, T, A, h = piece_table(N=40, depth=6)
lam, mu = ss.corner_modes(ss.TAU)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
base = sorted(set(Fraction(c).limit_denominator(100) for c in T[:, 0] if -1 <= c <= 0 and Fraction(c).limit_denominator(100).denominator <= 8))
out = {}
for kind in ("P", "Y"):
    rows = []
    for n in range(1, 11):
        dl, dc = [], []
        for c0 in base:
            if c0 == 0: continue
            i0 = idx.get((kind, round(float(c0), 12))); i1 = idx.get((kind, round(float(c0 - n), 12)))
            if i0 is None or i1 is None: continue
            _, k0, a0, b0, cc0, gx0, ge0, r0 = T[i0]; _, k1, a1, b1, cc1, gx1, ge1, r1 = T[i1]
            assert abs(cc1 + n - cc0) < 1e-12 and abs(a1 - a0) < 1e-12
            gl = np.array([gx1, ge1]) * lam ** n; rc = r1 * lam ** (2 * n)
            dl.append(np.abs(gl - np.array([gx0, ge0])).max()); dc.append(abs(rc - r0))
        rows.append((n, max(dl), max(dc)))
    out[kind] = rows
    print(kind, "family: n, max |lam^n g_{c0-n} - g_{c0}|, max |lam^2n r_{c0-n} - r_{c0}|, ratio to previous")
    prev = None
    for n, a, b in rows:
        print("   %2d  %.3e  %.3e  %s" % (n, a, b, "" if prev is None else "%.4f %.4f" % (a / prev[0], b / prev[1])))
        prev = (a, b)
print("mu/lam =", mu / lam, " (mu/lam)^2 =", (mu / lam) ** 2)
json.dump(dict(lam=lam, mu=mu, rows=out), open("corner_c2.json", "w"), indent=1)
