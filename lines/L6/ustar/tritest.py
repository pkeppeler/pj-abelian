"""Test the Apollonian-triangulation structure on the seam Farey tree.
Gap of Farey neighbours (a, b) (P family): vertices z_ab (P_a/P_b contact), S(a), S(b) (seam contacts).
New piece m = mediant: contacts z_am, z_mb, S(m).  Hypothesis: z_am lies on segment [z_ab, S(a)], z_mb on [z_ab, S(b)],
so patch(P_m) = triangle(z_am, z_mb, S(m)) and the gap splits into patch + sub-gaps."""
import numpy as np
from fractions import Fraction
from pieces import piece_table
kinds, T, A, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
Sd = {round(r[0], 12): np.array([r[2], r[3]]) for r in A}
def quad(kind, c):
    t = T[idx[(kind, round(float(c), 12))]]; return np.array([[t[2], t[4]], [t[4], t[3]]]), t[5:7], t[7]
def contact(kind, c1, c2):
    A1, g1, _ = quad(kind, c1); A2, g2, _ = quad(kind, c2); return np.linalg.solve(A1 - A2, -(g1 - g2))
def onseg(p, a, b):
    d = b - a; t = (p - a) @ d / (d @ d); perp = abs(d[0] * (p - a)[1] - d[1] * (p - a)[0]) / np.linalg.norm(d)
    return t, perp
res = []
for kind in ("P", "Y"):
    worst_perp, ts = 0, []
    stack = [(Fraction(-1), Fraction(0), 0)]
    while stack:
        a, b, d = stack.pop()
        if d >= 6: continue
        m = Fraction(a.numerator + b.numerator, a.denominator + b.denominator)
        zab = contact(kind, a, b); zam = contact(kind, a, m); zmb = contact(kind, m, b)
        Sa, Sb, Sm = Sd[round(float(a), 12)], Sd[round(float(b), 12)], Sd[round(float(m), 12)]
        t1, p1 = onseg(zam, zab, Sa); t2, p2 = onseg(zmb, zab, Sb)
        worst_perp = max(worst_perp, p1 / np.linalg.norm(Sa - zab), p2 / np.linalg.norm(Sb - zab)); ts += [t1, t2]
        stack += [(a, m, d + 1), (m, b, d + 1)]
    print(kind, "max relative distance of new contacts from the gap edges: %.2e ; edge parameters t in [%.4f, %.4f]" % (worst_perp, min(ts), max(ts)))
