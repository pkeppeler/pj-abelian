"""Split the free cells of the continuum-domain system into (a) cells of true patches (some piece formula holds there:
in principle piece-level, the domain just missed them) and (b) cells in no patch (residue, creases, boundary layer:
cell-level at this W). Uses the segmentation of U* only for this bookkeeping.
usage: python freesplit.py W [--delta 3] [--minpiece 500]
"""
import sys, json, argparse
import numpy as np
from scipy.ndimage import binary_erosion
from common29 import load_identity
from prep import segmentation
from cont29 import continuum
from exp_cont import catalogue, match

ap = argparse.ArgumentParser()
ap.add_argument("W", type=int); ap.add_argument("--delta", type=int, default=3); ap.add_argument("--minpiece", type=int, default=500)
o = ap.parse_args()
eq, U, H, src = load_identity(o.W)
Hq, Wq = U.shape
sg = segmentation(o.W); cat = catalogue(sg["pats"])
own = sg["owner"][:Hq, :Wq]
c = continuum(o.W, H); PID = c["PID"]; pl = c["plist"]
cnt = np.bincount(PID[PID >= 0].ravel(), minlength=len(pl))
ok = np.zeros(len(pl), bool)
for pid in np.nonzero(cnt >= o.minpiece)[0]:
    p = pl[pid]
    ok[pid] = match(cat, (p[0], p[1], p[2])) is not None
dom0 = (PID >= 0) & ok[np.maximum(PID, 0)]
# erosion per piece = erosion of each region separately: erode the indicator of "same PID as all 4-neighbours"
dom = dom0.copy()
if o.delta > 0:
    same = np.ones_like(dom0)
    P2 = np.pad(PID, 1, constant_values=-2)
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        same &= P2[1 + dy:Hq + 1 + dy, 1 + dx:Wq + 1 + dx] == PID
    dom = binary_erosion(dom0 & same, iterations=o.delta - 1) if o.delta > 1 else dom0 & same
free = ~dom
inpatch = own >= 0
res = dict(W=o.W, delta=o.delta, minpiece=o.minpiece, cells=Hq * Wq, free=int(free.sum()), free_frac=round(float(free.mean()), 4),
           free_in_true_patches=int((free & inpatch).sum()), free_in_no_patch=int((free & ~inpatch).sum()),
           patch_coverage=round(float(inpatch.mean()), 4),
           free_in_patch_unmatched_or_small_piece=int((free & inpatch & ~dom0).sum()),
           free_in_patch_erosion_band=int((free & inpatch & dom0).sum()))
print(json.dumps(res))
