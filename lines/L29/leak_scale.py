"""Leak gap vs level scale: for k = 2, total cells and bbox extent of the P_k and Y_k sub-patches, and the leak's closing
radius (from corner_leak), at W = 600 and 3001.
usage: python leak_scale.py"""
import json
import numpy as np
from fractions import Fraction as Fr
from common29 import load_identity
from prep import segmentation
radius = {600: 5, 3001: 31}   # corner_leak.py output (results/corner_up_3001.jsonl; PIECES.md sec. 3b)
for W in (600, 3001):
    eq, U, H, s = load_identity(W); Hq, Wq = U.shape
    sg = segmentation(W); own = sg["owner"][:Hq, :Wq]
    out = dict(W=W, close_radius=radius[W])
    for nm, A in (("P2", (Fr(2), Fr(1), Fr(-2))), ("Y2", (Fr(1), Fr(2), Fr(-2)))):
        ids = [P.id for P in sg["pats"] if tuple(P.A) == A]
        m = np.isin(own, ids); ys, xs = np.nonzero(m)
        out[nm] = dict(subpatches=len(ids), cells=int(m.sum()), sqrt_cells=round(float(np.sqrt(m.sum())), 1),
                       extent=int(max(np.ptp(ys), np.ptp(xs))) + 1)
    out["radius_over_sqrtP2"] = round(radius[W] / out["P2"]["sqrt_cells"], 3)
    print(json.dumps(out))
