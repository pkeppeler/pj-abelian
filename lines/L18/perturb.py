"""Sensitivity of the local least-action solve to single-cell boundary errors (task 3/4).
Region and layer as in locality.py (exact U* on the layer). For n random layer cells, add +1 or -1 to that one cell,
re-solve, and record how many interior cells change e, and how far they reach from the perturbed cell.
(+1 on a boundary value can only raise the least solution; -1 only lower it.)
Usage: python3 perturb.py W a b side path n"""
import os, sys, json
import numpy as np
from fractions import Fraction as Fr
from matplotlib.path import Path
from scipy.ndimage import binary_dilation
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fill import build  # noqa
from detect import Data  # noqa
from locality import interstice, interstice_outline, lower_bound, lsolve  # noqa


def main():
    W = int(sys.argv[1]); a, b, side, path, n = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6])
    path = "" if path == "R" else path
    work = os.environ.get("L18_WORK", ".")
    D = Data(os.path.join(work, f"U{W}.npz"))
    pcs, z, _ = build(Fr(a), Fr(b), side, min_size=40 / D.L)
    tri = interstice(pcs, z, path); out, lab = interstice_outline(pcs, z, tri)
    oc = np.array([D.to_cell(p) for p in out])
    r0, r1 = int(oc[:, 0].min()) - 6, int(oc[:, 0].max()) + 7; c0, c1 = int(oc[:, 1].min()) - 6, int(oc[:, 1].max()) + 7
    rr, cc = np.mgrid[r0:r1, c0:c1]
    mask = Path(oc).contains_points(np.c_[rr.ravel(), cc.ravel()]).reshape(rr.shape)
    mask[[0, -1], :] = False; mask[:, [0, -1]] = False
    layer = binary_dilation(mask) & ~mask
    Uex = D.U[r0:r1, c0:c1].astype(np.int64)
    eex = None
    lc = np.argwhere(layer); rng = np.random.default_rng(1)
    corners = np.array([D.to_cell(z[(tri[s], tri[(s + 1) % 3])]) for s in range(3)]) - [r0, c0]
    diam = float(np.ptp(oc, 0).max())
    recs = []
    V0base = lower_bound(mask, Uex)
    for k in rng.choice(len(lc), size=min(n, len(lc)), replace=False):
        for sgn in (+1, -1):
            B = Uex.copy(); B[tuple(lc[k])] += sgn
            V0 = V0base.copy(); V0[tuple(lc[k])] += sgn
            if sgn > 0: V0[mask] = V0base[mask]          # still a valid lower bound (solution only rises)
            else: V0[mask] = V0base[mask] - 1
            V, _ = lsolve(V0, mask)
            d = np.where(mask | layer, V - Uex, 0); d[tuple(lc[k])] = 0
            P = np.pad(d, 1); lapd = P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * P[1:-1, 1:-1]
            ch = (lapd != 0) & mask
            pts = np.argwhere(ch)
            reach = float(np.sqrt(((pts - lc[k]) ** 2).sum(1)).max()) if len(pts) else 0.0
            recs.append(dict(cell=lc[k].tolist(), sign=sgn, e_changed=int(ch.sum()), V_changed=int(((V != Uex) & mask).sum()),
                             reach=reach, corner_dist=float(np.sqrt(((corners - lc[k]) ** 2).sum(1)).min())))
    res = dict(W=W, gap=[a, b], side=side, path=path, cells=int(mask.sum()), diam=diam, trials=recs)
    ec = np.array([r["e_changed"] for r in recs]); re = np.array([r["reach"] for r in recs])
    res["summary"] = dict(frac_no_change=float((ec == 0).mean()), e_changed_q50_q90_max=[float(np.median(ec)), float(np.quantile(ec, .9)), int(ec.max())],
                          reach_over_diam_q50_q90_max=[float(np.median(re) / diam), float(np.quantile(re, .9) / diam), float(re.max() / diam)])
    print(json.dumps(res["summary"]), "cells", res["cells"], "diam", round(diam))
    tag = f"pert_{side}{a}_{b}_{path or 'root'}_W{W}".replace("/", "o")
    json.dump(res, open(os.path.join(work, tag + ".json"), "w"))


if __name__ == "__main__":
    main()
