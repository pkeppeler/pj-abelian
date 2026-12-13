"""Upward question: given only the level-1 ladder data (exact formulas of all P_1, Y_1 sub-patches on their cells),
is everything ABOVE level 1 (P0, Y0, c, the band) fixed by one least-action fill? Region R = the full grid minus the
level-1 barrier minus the corner region C_1 below it (mirrored to all four quarters). By the locality lemma
(L18 item 6 / L15) the least admissible function on R with the barrier's values is U*. The question is size, not
exactness: |R| against W. Fill from the proved lower bound or V (L29_START=V), then compare and read off c.
usage: python up_fill.py W
"""
import sys, json, time, os
import numpy as np
from fractions import Fraction as Fr
from scipy.ndimage import label
from common29 import load_identity
from prep import segmentation
from catalog import Canon
from psys import real_lower_bound
from fillc import least_fill_c

W = int(sys.argv[1]); t0 = time.time()
eq, U, H, src = load_identity(W); Hq, Wq = U.shape
sg = segmentation(W); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
lb = real_lower_bound(W, H, Hq, Wq).reshape(Hq, Wq)
if os.environ.get("L29_START") == "V":
    from cont29 import continuum
    V = continuum(W, H)["V"]; lb = np.where(np.isfinite(V), np.floor(np.nan_to_num(V, posinf=0, neginf=0)), lb).astype(np.int64)
lev = [P for P in pats if tuple(P.A) in ((Fr(2), Fr(1), Fr(-1)), (Fr(1), Fr(2), Fr(-1)))]
B = np.isin(own, [P.id for P in lev])
fval = np.zeros((Hq, Wq), np.int64)
for P in lev:
    ys, xs = np.nonzero(own == P.id); fval[ys, xs] = Canon(P)(xs + 1, ys + 1)
lab, n = label(~B); C1 = lab == lab[0, 0]
closed = not (C1[:, -1].any() or C1[-1, :].any())
R = ~B & ~C1
def full(a):   # quarter -> full grid by reflection
    xs = np.arange(W); xq = np.minimum(xs, W - 1 - xs); ys = np.arange(H); yq = np.minimum(ys, H - 1 - ys)
    return a[yq][:, xq]
Rf = full(R); G0 = np.where(Rf, full(lb), full(np.where(B, fval, U)))   # values outside R are never read except on B
# cells outside R that neighbour R must be barrier cells (C1 is enclosed by B), so only B's formula values are read
Pd = np.pad(Rf, 1); nbr = (Pd[:-2, 1:-1] | Pd[2:, 1:-1] | Pd[1:-1, :-2] | Pd[1:-1, 2:]) & ~Rf
assert full(B)[nbr].all(), "region touches a non-barrier cell"
G, it = least_fill_c(np.pad(G0, 1), np.pad(Rf, 1).astype(np.uint8)); G = G[1:-1, 1:-1]
Uf = full(U)
wrong = int((G[Rf] != Uf[Rf]).sum())
Bnd = (np.arange(Wq) + 1) * (np.arange(Wq) + 1 - (W + 1))
Gq = G[:Hq, :Wq]
c_fill = int(np.nonzero((Gq != Bnd[None, :]).any(1))[0].max()) + 1
c_true = int(np.nonzero((U != Bnd[None, :]).any(1))[0].max()) + 1
print(json.dumps(dict(W=W, level1_subpatches=len(lev), corner_closed=closed, region_cells_quarter=int(R.sum()),
                      region_frac_quarter=round(float(R.mean()), 4), halfstrip_cells=int(c_true * Wq),
                      raises=it, fill_wrong_cells=wrong, c_from_fill=c_fill, c_true=c_true, seconds=round(time.time() - t0, 1))))
