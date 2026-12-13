"""Where does the level-k ladder barrier leak (k >= 2), and does adding the patches in the gap close it?
Barrier B = cells of all P_k, Y_k sub-patches. If the corner component of the complement reaches the symmetry edges,
report the smallest dilation radius that closes it, the gap cells (complement cells within that radius of both P_k and
Y_k), and the patches owning cells near the gap. Then enlarge the barrier with those patches, retest closure, and if
it closes, run the blind least fill (boundary values = the barrier patches' exact formulas only) and compare with U*.
usage: python corner_leak.py W k [k ...]
"""
import sys, json, time
import numpy as np
from fractions import Fraction as Fr
from scipy.ndimage import label, binary_dilation, distance_transform_cdt
from common29 import load_identity
from prep import segmentation
from catalog import Canon
from psys import real_lower_bound
from fillc import least_fill_c

W = int(sys.argv[1]); ks = [int(x) for x in sys.argv[2:]]
eq, U, H, src = load_identity(W); Hq, Wq = U.shape
sg = segmentation(W); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
lb = real_lower_bound(W, H, Hq, Wq).reshape(Hq, Wq)
import os as _os
if _os.environ.get("L29_START") == "V":   # continuum V: below U* at every width tested [measured, L14]; result is compared anyway
    from cont29 import continuum as _cont
    _V = _cont(W, H)["V"]; lb = np.where(np.isfinite(_V), np.floor(np.nan_to_num(_V, nan=0, posinf=0, neginf=0)), lb).astype(np.int64)
A_ = lambda P: ",".join(str(a) for a in P.A)


def closed(B):
    lab, n = label(~B)
    if lab[0, 0] == 0: return None, False
    C = lab == lab[0, 0]
    return C, not (C[:, -1].any() or C[-1, :].any())


def try_fill(B, members):
    C, ok = closed(B)
    if not ok: return dict(closed=False)
    P_ = np.pad(C, 1); layer = (P_[:-2, 1:-1] | P_[2:, 1:-1] | P_[1:-1, :-2] | P_[1:-1, 2:]) & ~C
    fval = np.zeros((Hq, Wq), np.int64); known = np.zeros((Hq, Wq), bool)
    for P in members:
        m = own == P.id; ys, xs = np.nonzero(m); fval[ys, xs] = Canon(P)(xs + 1, ys + 1); known |= m
    if not known[layer].all(): return dict(closed=True, layer_known=False)
    G = np.pad(np.where(C, lb, fval), 1); M = np.pad(C, 1).astype(np.uint8)
    G, it = least_fill_c(G, M); G = G[1:-1, 1:-1]
    return dict(closed=True, layer_known=True, C_cells=int(C.sum()), fill_wrong_cells=int((G[C] != U[C]).sum()))


for k in ks:
    t0 = time.time()
    Pk = [P for P in pats if tuple(P.A) == (Fr(2), Fr(1), Fr(-k))]; Yk = [P for P in pats if tuple(P.A) == (Fr(1), Fr(2), Fr(-k))]
    BP = np.isin(own, [P.id for P in Pk]); BY = np.isin(own, [P.id for P in Yk]); B = BP | BY
    res = dict(W=W, k=k, P_subpatches=len(Pk), Y_subpatches=len(Yk))
    C, ok = closed(B)
    res["closed"] = ok
    if not ok and Pk and Yk:
        dP = distance_transform_cdt(~BP, metric="chessboard"); dY = distance_transform_cdt(~BY, metric="chessboard")
        for r in range(1, 60):
            if closed(binary_dilation(B, iterations=r))[1]: break
        gap = (~B) & (dP <= r) & (dY <= r)
        ys, xs = np.nonzero(gap)
        res.update(close_radius=r, gap_cells=int(gap.sum()), gap_bbox_rowcol=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None)
        near = binary_dilation(gap, iterations=r + 2)
        ids = set(int(o) for o in np.unique(own[near]) if o >= 0) - {P.id for P in Pk + Yk}
        res["patches_near_gap"] = sorted({A_(pats[i]) for i in ids})
        res["gap_cells_in_no_patch"] = int((own[gap] < 0).sum())
        members = Pk + Yk + [pats[i] for i in ids]
        B2 = B | np.isin(own, list(ids))
        res["with_gap_patches"] = try_fill(B2, members)
    elif ok:
        res["fill"] = try_fill(B, Pk + Yk)
    res["seconds"] = round(time.time() - t0, 1)
    print(json.dumps(res), flush=True)
