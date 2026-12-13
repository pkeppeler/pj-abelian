r"""L24 (LAP 13.5): wall-adjacent cells of L29's side-wall records. For each record with U_XX = 2 owning cells in column
X = 1 (owner map), the values F(0, Y) of its formula on the wall column at those rows. By the identity
F(0,Y) = Lap F(1,Y) - Lap U*(1,Y) (when U* = F at (1,Y) and its three non-wall neighbours, U*(0,Y) = 0), these are the
boundary Laplacian deficits. Usage: python3 walldeficit.py w4800_patches.json w4800_patch_owner.npz"""
import json, sys
import numpy as np
from fractions import Fraction as F
from collections import Counter
P = json.load(open(sys.argv[1]))['pieces']; own = np.load(sys.argv[2])['owner']
co = lambda r: [F(x) for x in r['A']] + [F(x) for x in r['beta']] + [F(r['gamma'])]
def resid(r, row, col):
    a, b, dd = r['lattice_hnf']; rr = row % a; kk = (row - rr) // a
    return "%d,%d" % (rr, (col - kk * b) % dd)
def U(r, X, Y):
    a, b, c, bx, by, g = co(r)
    return a*X*X/2 + c*X*Y + b*Y*Y/2 + bx*X + by*Y + g + F(r['p'][resid(r, Y-1, X-1)])
st = Counter()
for i, r in enumerate(P):
    if F(r['A'][0]) != 2: continue
    rows = np.nonzero(own[:, 0] == i)[0]
    if len(rows) == 0: continue
    vals = Counter(U(r, 0, int(rr) + 1) for rr in rows)
    st["F(0,Y) at owned wall-adjacent rows takes values %s; attains 0: %s" % (sorted(str(v) for v in vals), 0 in vals)] += 1
for k, v in sorted(st.items()): print(v, k)
