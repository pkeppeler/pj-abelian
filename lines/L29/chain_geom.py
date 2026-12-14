"""Continuum region vs true patch, per Hessian, in the two W = 4800 wrong-cell clusters (sec. 3i), at several widths.

For each width W, the two regions of interest are the 4800 cluster bboxes scaled by W/4800 (plus a margin). For every
continuum piece in the ROI with at least MINAREA cells, the true patch(es) of U* with the same Hessian are found
(L15 segmentation, seg29) and compared:
  area_c, area_t, IoU, centroid shift (cells), and the fate of continuum cells outside the true patch
  (web of U* / another true patch).
Prints a table per W and writes results/chain_geom.txt. Needs cached cont_W_H.pkl and seg_W.pkl in $L29_SCRATCH.
usage: python chain_geom.py [W ...]
"""
import sys, os, pickle
from fractions import Fraction as Fr
import numpy as np
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seg29  # noqa: F401  (makes L15's segment module importable for unpickling)
from common29 import SCR, qdims

ROIS = {"chain1": (729, 984, 994, 1198), "chain2": (220, 352, 493, 646)}   # 4800 quarter coords (y0,y1,x0,x1)
MARGIN = 0.25; MINAREA_4800 = 100

def rat(x, d=10 ** 4):
    return Fr(x).limit_denominator(d)

def run(W, out):
    import glob
    f = sorted(glob.glob(os.path.join(SCR, f"cont_{W}_*.pkl")))[0]; H = int(f.rsplit("_", 1)[1][:-4])
    Wq, Hq = qdims(W, H)
    cont = pickle.load(open(f, "rb")); PID = cont["PID"]; pl = cont["plist"]
    sg = pickle.load(open(os.path.join(SCR, f"seg_{W}.pkl"), "rb")); pats = sg["pats"]; own = sg["owner"][:Hq, :Wq]
    s = W / 4800; minarea = max(10, int(MINAREA_4800 * s * s))
    out(f"\n===== W = {W} (scale {s:.3f} of 4800, min continuum area {minarea})")
    for name, (y0, y1, x0, x1) in ROIS.items():
        dy, dx = (y1 - y0) * MARGIN, (x1 - x0) * MARGIN
        Y0, Y1 = int((y0 - dy) * s), int((y1 + dy) * s) + 1; X0, X1 = int((x0 - dx) * s), int((x1 + dx) * s) + 1
        P = PID[Y0:Y1, X0:X1]; O = own[Y0:Y1, X0:X1]
        out(f"-- {name}: ROI y {Y0}-{Y1} x {X0}-{X1}; continuum pieces {len(np.unique(P))}, true patches "
            f"{len(np.unique(O[O >= 0]))}, web fraction {np.mean(O < 0):.3f}")
        tA = defaultdict(list)
        for v in np.unique(O[O >= 0]): tA[tuple(pats[v].A)].append(v)
        ids, cnts = np.unique(P[P >= 0], return_counts=True)
        rows = []
        for pid, n in zip(ids, cnts):
            if n < minarea: continue
            A = tuple(rat(x) for x in pl[pid][:3])
            mc = P == pid
            yc, xc = np.nonzero(mc)
            # true patch(es) with the same Hessian, ROI-restricted; take the one overlapping most (else nearest)
            best = None
            for v in tA.get(A, []):
                mt = O == v; ov = int((mc & mt).sum())
                yt, xt = np.nonzero(mt)
                d = float(np.hypot(yc.mean() - yt.mean(), xc.mean() - xt.mean()))
                key = (ov, -d)
                if best is None or key > best[0]: best = (key, v, mt, ov, d)
            outside = mc if best is None else mc & ~best[2]
            web = int((outside & (O < 0)).sum()); other = int((outside & (O >= 0)).sum())
            if best is None:
                rows.append((A, int(n), 0, 0.0, None, web, other))
            else:
                _, v, mt, ov, d = best
                iou = ov / float((mc | mt).sum())
                rows.append((A, int(n), int(mt.sum()), iou, d, web, other))
        rows.sort(key=lambda r: -r[1])
        cA = defaultdict(int)
        for pid, n in zip(ids, cnts): cA[tuple(rat(x) for x in pl[pid][:3])] += int(n)
        out("   true patches in the ROI (area in ROI, continuum area of the same Hessian in ROI):")
        tl = sorted(((int((O == v).sum()), tuple(pats[v].A)) for As in tA.values() for v in As), reverse=True)
        out("   " + "; ".join(f"({A[0]},{A[1]},{A[2]}) {a}/{cA.get(A, 0)}" for a, A in tl))
        out(f"   {'Hessian':34s} {'area_c':>7s} {'area_t':>7s} {'IoU':>5s} {'shift':>6s} {'c->web':>7s} {'c->other':>8s}")
        for A, ac, at, iou, d, web, other in rows:
            As = f"({A[0]}, {A[1]}, {A[2]})"
            out(f"   {As:34s} {ac:7d} {at:7d} {iou:5.2f} {('-' if d is None else f'{d:6.1f}'):>6s} {web:7d} {other:8d}")

if __name__ == "__main__":
    Ws = [int(x) for x in sys.argv[1:]] or [3001, 4800, 7801]
    lines = []
    def out(x): print(x, flush=True); lines.append(x)
    for W in Ws:
        run(W, out)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "chain_geom.txt"), "w").write("\n".join(lines) + "\n")
