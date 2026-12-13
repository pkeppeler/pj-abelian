"""Emit the exact patch data of a verified identity, read off U* by segmentation (L15 algorithm), in the format of
data/w600_pieces.json. Every patch the segmentation finds is included (seeds >= 40 cells, periods <= 12, as L15), owned cells only (owner map of the segmentation).
These records are TRUE data taken from U*. They are not outputs of the piece system; use emit.py for those.
usage: python emit_seg.py W   ->  data/w{W}_patches.json, data/w{W}_patch_owner.npz (quarter, int16/int32)
"""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
from common29 import load_identity
from prep import segmentation
import segment as S
from catalog import Canon

HERE = os.path.dirname(os.path.abspath(__file__))
W = int(sys.argv[1])
eq, U, H, src = load_identity(W)
Hq, Wq = U.shape
sg = segmentation(W)
own = sg["owner"][:Hq, :Wq]
recs = []; remap = {}
for P in sg["pats"]:
    cl = np.nonzero(own == P.id)
    if len(cl[0]) == 0: continue
    ys, xs = cl
    a, b, d = P.lat
    aa, bb, cc = P.A
    # exact check on every owned cell
    assert np.array_equal(Canon(P)(xs + 1, ys + 1), U[ys, xs])   # exact integer evaluation of the record
    remap[P.id] = len(recs)
    recs.append(dict(id=len(recs), A=[str(aa), str(bb), str(cc)], circle_radius=str(aa + bb - 2),
                     circle_centre=[str(aa - bb), str(2 * cc)], lattice_hnf=list(P.lat),
                     beta=[str(P.beta[0]), str(P.beta[1])], gamma=str(P.gamma),
                     p={f"{i},{j}": str(v) for (i, j), v in sorted(P.p.items())},
                     cells_owned=int(len(ys)), bbox_rowcol=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())]))
owner = np.full((Hq, Wq), -1, np.int32)
for pid, r in remap.items(): owner[own == pid] = r
B = (np.arange(Wq) + 1) * (np.arange(Wq) + 1 - (W + 1))
c = int(np.nonzero((U != B[None, :]).any(1))[0].max()) + 1
meta = dict(W=W, H=H, source=src, kind="true patch data from segmentation of U* (not system output)",
            quarter_shape=[Hq, Wq], c_last_nonband_row_Y=c, records=len(recs), cells_owned=int((owner >= 0).sum()),
            cells_unowned=int((owner < 0).sum()), all_owned_cells_checked=True)
json.dump(dict(meta=meta, pieces=recs), open(os.path.join(HERE, "data", f"w{W}_patches.json"), "w"), indent=0)
np.savez_compressed(os.path.join(HERE, "data", f"w{W}_patch_owner.npz"), owner=owner.astype(np.int16 if len(recs) < 32000 else np.int32))
print(json.dumps(meta))
