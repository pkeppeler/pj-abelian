"""LPS completeness check: for every Farey triple (a, m = mediant, b) of P pieces (and of Y pieces), the three
pairwise contact points (critical points of the piece differences, gap = 0) form the triangle that LPS fill with the
Apollonian triangulation.  LPS (GAFA, Cor. 1.4 / Thm 7.2) need the triangle to be non-degenerate and acute.
Report min / max angles, orientation, and whether the contact points lie inside the quadrant."""
import numpy as np, json
from fractions import Fraction
from pieces import piece_table
kinds, T, A, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
def quad(i):
    c, k, a, b, cc, gx, ge, r0 = T[i]
    return np.array([[a, cc], [cc, b]]), np.array([gx, ge]), r0
def contact(i, j):
    A1, g1, r1 = quad(i); A2, g2, r2 = quad(j)
    return np.linalg.solve(A1 - A2, -(g1 - g2))
cs = sorted(set(Fraction(c).limit_denominator(10**6) for c in T[:, 0] if c >= -6))
cset = set(cs)
out = {}
for kind in ("P", "Y"):
    angs_min, angs_max, bad, n = [], [], [], 0
    for c in cs:
        # c as mediant of its two Farey parents (a < c < b), if both present
        p, q = c.numerator, c.denominator
        if q == 1: continue
        # parents: solve via continued-fraction neighbours
        a = b = None
        for qq in range(1, q):
            pp = (p * qq - 1) / q  # a = pp/qq with p*qq - q*pp = 1
            if abs(pp - round(pp)) < 1e-12:
                a = Fraction(int(round(pp)), qq)
        if a is None: continue
        b = Fraction(p - a.numerator, q - a.denominator)
        if a not in cset or b not in cset: continue
        ia, im, ib = (idx[(kind, round(float(x), 12))] for x in (a, c, b))
        z1, z2, z3 = contact(ia, im), contact(im, ib), contact(ia, ib)
        v = [z2 - z1, z3 - z2, z1 - z3]
        L_ = [np.linalg.norm(x) for x in v]
        ang = []
        for (u, w) in ((z2 - z1, z3 - z1), (z1 - z2, z3 - z2), (z1 - z3, z2 - z3)):
            ang.append(np.degrees(np.arccos(np.clip(u @ w / np.linalg.norm(u) / np.linalg.norm(w), -1, 1))))
        n += 1
        angs_min.append(min(ang)); angs_max.append(max(ang))
        if max(ang) >= 90 - 1e-9 or min(L_) < 1e-14:
            bad.append((str(a), str(c), str(b), [round(x, 3) for x in ang], [round(x, 6) for x in L_]))
    out[kind] = dict(n=n, min_angle=float(min(angs_min)), max_angle=float(max(angs_max)), n_not_acute=len(bad), examples=bad[:12])
    print(kind, "triples", n, "angles in [%.3f, %.3f] deg, not acute: %d" % (min(angs_min), max(angs_max), len(bad)))
    for e in bad[:12]: print("   ", e)
json.dump(out, open("triangles.json", "w"), indent=1)
