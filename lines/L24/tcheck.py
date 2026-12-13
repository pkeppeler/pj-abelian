r"""L24 (LAP 13.12): wall touching (T) certified on both walls. Side wall X = 0: records with U_XX = 2 owning cells in
column X = 1; touching = min over Y of F(0, Y) = 0 (Thm 13.1 form). Top wall Y = 0: records with U_YY = 2 owning cells
in row Y = 1; touching = min over X of F(X, 0) = 0. Reports, per wall, the records, how many touch, the ladder levels
present (P_k: U = (2, 1, -k); Y_k: U = (1, 2, -k)), and Ford families.
Usage: python3 tcheck.py patches.json owner.npz"""
import sys, json
import numpy as np
from fractions import Fraction as F
from collections import Counter
D = json.load(open(sys.argv[1])); W = D['meta']['W']; P = D['pieces']; own = np.load(sys.argv[2])['owner']
co = lambda r: [F(x) for x in r['A']] + [F(x) for x in r['beta']] + [F(r['gamma'])]
def resid(r, row, col):
    a, b, dd = r['lattice_hnf']; rr = row % a; kk = (row - rr) // a
    return "%d,%d" % (rr, (col - kk * b) % dd)
def Fv(r, X, Y):
    a, b, c, bx, by, g = co(r)
    return a*X*X/2 + c*X*Y + b*Y*Y/2 + bx*X + by*Y + g + F(r['p'][resid(r, Y - 1, X - 1)])
for wall in ("side", "top"):
    st = Counter(); levels = set(); fails = []
    for i, r in enumerate(P):
        a, b, c = [F(x) for x in r['A']]
        if wall == "side":
            if a != 2 or not (own[:, 0] == i).any(): continue
            bb, lin = b, co(r)[4]
            rows = np.nonzero(own[:, 0] == i)[0] + 1
            if bb == 0: m = min(Fv(r, 0, int(Y)) for Y in rows)      # degenerate (band piece): min over its rows
            else:
                t0 = -lin / bb; m = min(Fv(r, 0, Y) for Y in range(int(t0) - 400, int(t0) + 400))
            if b == 1 and c <= 0 and all(F(v) == 0 for v in r['p'].values()): levels.add(int(-c))
        else:
            if b != 2 or not (own[0, :] == i).any(): continue
            aa, lin = a, co(r)[3]
            cols = np.nonzero(own[0, :] == i)[0] + 1
            if aa == 0: m = min(Fv(r, int(X), 0) for X in cols)
            else:
                t0 = -lin / aa; m = min(Fv(r, X, 0) for X in range(int(t0) - 400, int(t0) + 400))
            if a == 1 and c <= 0 and all(F(v) == 0 for v in r['p'].values()): levels.add(int(-c))
        st["touch (min = 0)" if m == 0 else "MISS (min = %s)" % m] += 1
        if m != 0: fails.append((i, r['A'], str(m)))
    print("W = %d, %s wall: %s; ladder levels present %s; misses %s" % (W, wall, dict(st), sorted(levels), fails[:5]))
