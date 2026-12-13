"""Which constraint pins the integer data of a ladder piece (L31's question).

For a piece with Hessian A (in U* = X(X - L) + v_inf convention: P_k = (2, 1, -k), Y_k = (1, 2, -k)), take its continuum
domain D (eroded by delta) and every candidate version v in the window (all lattice translates / integer linear
parts within K of the continuum slope). By Theorem 3 each candidate sits at its least admissible constant
c_v = max_D (U* - F_v); the BINDING cells are the argmax set. The true version touches U* on its whole patch; any other
candidate is lifted off the patch by its binding cells. For each candidate we report the linear part, the number of patch
cells it reproduces at c_v, and its binding cells: position, and which true patch (Hessian, linear part) owns them, or
'none' (residue / crease). Exact integers throughout.
usage: python binding.py W [--delta 3] [--K 2] [--A "2,1,-1" ...]
"""
import sys, json, argparse
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import binary_erosion
from common29 import load_identity
from prep import segmentation
from cont29 import continuum
from exp_cont import catalogue, match
from catalog import Canon

ap = argparse.ArgumentParser()
ap.add_argument("W", type=int); ap.add_argument("--delta", type=int, default=3); ap.add_argument("--K", type=float, default=2)
ap.add_argument("--A", nargs="*", default=["2,1,0", "2,1,-1", "2,1,-2", "1,2,0", "1,2,-1", "1,2,-2"])
o = ap.parse_args()
W = o.W
eq, U, H, src = load_identity(W)
Hq, Wq = U.shape
sg = segmentation(W); pats = sg["pats"]; cat = catalogue(pats); own = sg["owner"][:Hq, :Wq]
c = continuum(W, H); PID = c["PID"]; pl = c["plist"]
L_ = W + 1
def lab(o_):
    if o_ < 0: return "none"
    P = pats[o_]; return "A=(%s) beta=(%s)" % (",".join(str(x) for x in P.A), ",".join(str(x) for x in P.beta))
out = []
for As in o.A:
    A = tuple(Fr(x) for x in As.split(","))
    pids = [i for i, p in enumerate(pl) if max(abs(p[0] - float(A[0])), abs(p[1] - float(A[1])), abs(p[2] - float(A[2]))) < 1e-9]
    P = match(cat, tuple(float(x) for x in A))
    if not pids or P is None:
        print(json.dumps(dict(W=W, A=As, note="no continuum piece or no pattern")), flush=True); continue
    for pid in pids:
        m = binary_erosion(PID == pid, iterations=o.delta)
        if m.sum() < 20: continue
        ys, xs = np.nonzero(m); Ud = U[ys, xs]
        p = pl[pid]
        Cn = Canon(P)
        bc = (Fr(L_ * p[3]).limit_denominator(10 ** 6), Fr(L_ * p[4]).limit_denominator(10 ** 6))
        rows = []
        for (tx, ty, mx, my, bx, by) in Cn.versions([bc], o.K):
            F = Cn.eval_version(xs + 1, ys + 1, tx, ty, mx, my)
            cv = int(np.max(Ud - F)); val = F + cv
            touch = val == Ud
            bind = np.nonzero(touch)[0]
            owners = {}
            for j in bind:
                owners[lab(int(own[ys[j], xs[j]]))] = owners.get(lab(int(own[ys[j], xs[j]])), 0) + 1
            rows.append(dict(beta=[str(bx), str(by)], beta_minus_Lg=[round(float(bx) - L_ * p[3], 3), round(float(by) - L_ * p[4], 3)],
                             touch_cells=int(touch.sum()),
                             touch_bbox=[int(ys[bind].min()), int(ys[bind].max()), int(xs[bind].min()), int(xs[bind].max())],
                             touch_owners=dict(sorted(owners.items(), key=lambda kv: -kv[1])[:3])))
        rows.sort(key=lambda r: -r["touch_cells"])
        rec = dict(W=W, A=As, continuum_piece=pid, domain_cells=int(m.sum()), candidates=len(rows), top=rows[:6])
        out.append(rec)
        print(json.dumps(rec), flush=True)
