"""Certificate that the min-over-pieces representation needs cell-precise domains (oracle side).
For every true sub-patch s (exact function F_s from the segmentation of U*, constant included), list the cells at
4-distance exactly 1 from the patch where F_s < U* (Lemma 6 channels). Any domain containing such a cell forces
k_s > the true constant (Lemma 2), so the true sub-patch is not reproduced. Exact integer arithmetic.
usage: python cert_dilate.py W
"""
import sys, json
import numpy as np
from scipy.ndimage import binary_dilation
from common29 import load_identity
from prep import segmentation
from catalog import Canon

W = int(sys.argv[1])
eq, U, H, src = load_identity(W)
Hq, Wq = U.shape
sg = segmentation(W)
out = []; nund = 0; tot = 0
for P in sg["pats"]:
    m = np.zeros(sg["shapeE"], bool); m[P.ys, P.xs] = True
    m = m[:Hq, :Wq]
    if m.sum() < 20: continue
    tot += 1
    ring = binary_dilation(m) & ~m
    ys, xs = np.nonzero(ring)
    F = Canon(P)(xs + 1, ys + 1)
    assert np.array_equal(Canon(P)(np.nonzero(m)[1] + 1, np.nonzero(m)[0] + 1), U[m]), "patch function mismatch"
    bad = F < U[ys, xs]
    if bad.any():
        nund += 1
        j = int(np.argmin(F - U[ys, xs]))
        out.append(dict(A=[str(a) for a in P.A], beta=[str(b) for b in P.beta], cells=int(m.sum()),
                        ring_undercut_cells=int(bad.sum()), example_cell_rowcol=[int(ys[j]), int(xs[j])],
                        F_minus_U=int(F[j] - U[ys[j], xs[j]])))
print(json.dumps(dict(W=W, subpatches=tot, undercut_at_distance_1=nund)))
for r in out[:10]: print(json.dumps(r))
