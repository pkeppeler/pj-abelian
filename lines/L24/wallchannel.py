r"""L24 (LAP 13.7): the channel condition of Theorem 13.3, certified at one width.
For every side-wall record F (U_XX = 2) owning cells in column X = 1, on the FULL grid (quarter reflected; sink outside):
N = {p : F(p) < U*(p) + 1}; C = the 4-connected component(s) of N containing the record's owned cells. Reports which
sink sides C is adjacent to, and whether C is adjacent to a sink cell s off the record's own wall X = 0 with F(s) <= 0
(the only way Theorem 13.3 allows min F(0,.) >= 1).
Usage: python3 wallchannel.py w4800_patches.json w4800_patch_owner.npz U4800.npy   (U* quarter from L29 common29)"""
import sys, json
import numpy as np
from fractions import Fraction as F
from math import lcm
from scipy import ndimage
P = json.load(open(sys.argv[1])); meta = P['meta']; P = P['pieces']
own = np.load(sys.argv[2])['owner']; Uq = np.load(sys.argv[3])
W, H = meta['W'], meta['H']; Hq, Wq = Uq.shape
U = np.zeros((H, W), np.int64)
U[:Hq, :Wq] = Uq; U[:Hq, Wq:] = Uq[:, ::-1]; U[Hq:, :Wq] = Uq[::-1, :]; U[Hq:, Wq:] = Uq[::-1, ::-1]
rows, cols = np.mgrid[0:H, 0:W]
X = cols + 1; Y = rows + 1
def Fgrid(r, XX, YY, RR, CC):
    a, b, c = [F(x) for x in r['A']]; bx, by = [F(x) for x in r['beta']]; g = F(r['gamma'])
    pv = {tuple(map(int, k.split(','))): F(v) for k, v in r['p'].items()}
    D = lcm(*[x.denominator for x in [a / 2, b / 2, c, bx, by, g] + list(pv.values())])
    A_, B_, d_ = r['lattice_hnf']
    rr = RR % A_; kk = (RR - rr) // A_; cc = (CC - kk * B_) % d_
    ptab = np.zeros((A_, d_), np.int64)
    for (i, j), v in pv.items(): ptab[i, j] = int(v * D)
    val = (int(a / 2 * D) * XX * XX + int(c * D) * XX * YY + int(b / 2 * D) * YY * YY + int(bx * D) * XX + int(by * D) * YY
           + int(g * D) + ptab[rr, cc])
    return val, D
from collections import Counter
st = Counter(); ex = []
for i, r in enumerate(P):
    if F(r['A'][0]) != 2 or not (own[:, 0] == i).any(): continue
    Fv, D = Fgrid(r, X, Y, rows, cols)
    N = Fv < (U + 1) * D
    lab, n = ndimage.label(N)
    ow = np.zeros((H, W), bool); ow[:Hq, :Wq] = own == i
    comps = set(np.unique(lab[ow])) - {0}
    C = np.isin(lab, list(comps))
    sides = []
    # adjacency to sink: left wall (col 0 -> X = 0), right (col W-1), top (row 0 -> Y = 0), bottom (row H-1)
    def sinkF(XX, YY, RR, CC): return Fgrid(r, XX, YY, RR, CC)[0]
    bad = False
    for name, sel, sx, sy in (("left X=0", C[:, 0], lambda k: 0, lambda k: k + 1), ("right", C[:, W - 1], lambda k: W + 1, lambda k: k + 1),
                              ("top Y=0", C[0, :], lambda k: k + 1, lambda k: 0), ("bottom", C[H - 1, :], lambda k: k + 1, lambda k: H + 1)):
        idx = np.nonzero(sel)[0]
        if len(idx) == 0: continue
        sides.append(name)
        if name != "left X=0":
            XX = np.array([sx(k) for k in idx]); YY = np.array([sy(k) for k in idx])
            fv = sinkF(XX, YY, YY - 1, XX - 1)
            if (fv <= 0).any(): bad = True
    st["component of {F < U*+1} through the record reaches sink sides %s; off-wall sink cell with F <= 0: %s" % (sides, bad)] += 1
    if bad and len(ex) < 3: ex.append((i, r['A']))
for k, v in sorted(st.items()): print(v, k)
print("examples:", ex)
