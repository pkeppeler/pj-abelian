r"""L24 (LAP 13.10): joint least action for wall records. For a set S of wall records, lower U* by 1 on
A = the union of their owned cells. G' fails admissibility at p in A iff e(p) + out_A(p) >= 4, with the sink counted
outside A. Reported: whether it fails at all, and whether it still fails after discounting the side wall X = 0
(sink neighbours on that wall counted as lowered). Run for (a) every zero-saddle pair of wall records, (b) the big
zero-saddle component, (c) all wall records, (d) all records of the quarter. Also lists the isolated wall records.
Usage: python3 wallpin2.py w4800_patches.json w4800_patch_owner.npz U4800.npy"""
import sys, json
import numpy as np
from collections import Counter
from fractions import Fraction as F
P = json.load(open(sys.argv[1]))['pieces']; own = np.load(sys.argv[2])['owner']; U = np.load(sys.argv[3])
Hq, Wq = U.shape
Up = np.zeros((Hq + 2, Wq + 2), np.int64); Up[1:-1, 1:-1] = U; Up[-1, 1:-1] = U[-1, :]; Up[1:-1, -1] = U[:, -1]
e = Up[:-2, 1:-1] + Up[2:, 1:-1] + Up[1:-1, :-2] + Up[1:-1, 2:] - 4 * U
wallcol = np.zeros((Hq, Wq), bool); wallcol[:, 0] = True
toprow = np.zeros((Hq, Wq), bool); toprow[0, :] = True
def test(A):
    Ap = np.zeros((Hq + 2, Wq + 2), bool); Ap[1:-1, 1:-1] = A; Ap[-1, 1:-1] = A[-1, :]; Ap[1:-1, -1] = A[:, -1]
    out = 4 - (Ap[:-2, 1:-1].astype(int) + Ap[2:, 1:-1] + Ap[1:-1, :-2] + Ap[1:-1, 2:])
    f = A & (e + out >= 4)
    f2 = A & (e + out - wallcol.astype(int) >= 4)
    f3 = A & (e + out - wallcol.astype(int) - toprow.astype(int) >= 4)
    return bool(f.any()), bool(f2.any()), bool(f3.any()), int(f2.sum())
co = lambda r: [F(x) for x in r['A']] + [F(x) for x in r['beta']] + [F(r['gamma'])]
wall = [i for i, r in enumerate(P) if F(r['A'][0]) == 2 and r['bbox_rowcol'][2] <= 30]
pmin = {i: min(F(v) for v in P[i]['p'].values()) for i in wall}
pairs = []
for ii, i in enumerate(wall):
    for j in wall[ii + 1:]:
        a1, b1, c1, x1, y1, g1 = co(P[i]); a2, b2, c2, x2, y2, g2 = co(P[j])
        if c1 == c2: continue
        Yc = -(x1 - x2) / (c1 - c2)
        if (b1 - b2) / 2 * Yc * Yc + (y1 - y2) * Yc + (g1 + pmin[i]) - (g2 + pmin[j]) == 0: pairs.append((i, j))
st = Counter()
for (i, j) in pairs:
    r = test((own == i) | (own == j))
    st["(a) pair: fails %s; still fails without side wall %s" % (r[0], r[1])] += 1
for k, v in sorted(st.items()): print(v, k)
adj = {i: set() for i in wall}
for i, j in pairs: adj[i].add(j); adj[j].add(i)
big = max(({i} | adj[i] for i in wall), key=len)
seen = set(); comps = []
for s in wall:
    if s in seen: continue
    comp = {s}; stack = [s]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in comp: comp.add(w); stack.append(w)
    seen |= comp; comps.append(comp)
big = max(comps, key=len)
r = test(np.isin(own, list(big)))
print("(b) big component (%d records): fails %s; without side wall %s; without side and top walls %s; failing cells w/o side wall %d" % (len(big), *r))
r = test(np.isin(own, wall))
print("(c) all wall records: fails %s; without side wall %s; without side and top walls %s; failing cells w/o side wall %d" % r)
r = test(own >= 0)
print("(d) all owned cells: fails %s; without side wall %s; without side and top walls %s; failing cells w/o side wall %d" % r)
for c in comps:
    if len(c) == 1:
        i = next(iter(c)); rr = P[i]
        print("isolated:", i, rr['A'], "beta", rr['beta'], "cells", rr['cells_owned'], "bbox", rr['bbox_rowcol'], "owns column 1:", bool((own[:, 0] == i).any()))
