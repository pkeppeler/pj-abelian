"""Distances of the binding cells of every P_1 window candidate from the P0-P1 contact (L31's question).
For P_1 = (2, 1, -1) (U* convention) on its continuum domain (eroded by delta), each candidate v (translate and integer
linear part within K of the continuum slope) sits at c_v = max_D (U* - F_v); its binding (touch) cells are the argmax
set. The contact z of the main P0 and P1 sub-patches is the critical point of their difference, F_P0 - F_P1 =
X Y + dbeta . (X, Y) + const, i.e. z = (X, Y) = (-dbeta_Y, -dbeta_X) [exact rational].
Prints, per candidate: beta, whether it is a true sub-patch, #touch cells, min / median / max distance of the touch
cells from z (cells, and / L).
usage: python binddist.py W [--delta 3] [--K 2]
"""
import sys, json, argparse
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import binary_erosion
from common29 import load_identity, find_file
from prep import segmentation
from cont29 import continuum
from exp_cont import catalogue, match
from catalog import Canon

ap = argparse.ArgumentParser(); ap.add_argument("W", type=int); ap.add_argument("--delta", type=int, default=3)
ap.add_argument("--K", type=float, default=2)
o = ap.parse_args(); W = o.W; L_ = W + 1
eq, U, H, src = load_identity(W); Hq, Wq = U.shape
sg = segmentation(W); pats = sg["pats"]; cat = catalogue(pats)
c = continuum(W, H); PID = c["PID"]; pl = c["plist"]
def subs(A):
    return sorted([P for P in pats if tuple(P.A) == A and ((P.ys < Hq) & (P.xs < Wq)).sum() >= 20], key=lambda P: -len(P.ys))
A0 = (Fr(2), Fr(1), Fr(0)); A1 = (Fr(2), Fr(1), Fr(-1))
P0 = subs(A0)[0]; P1s = subs(A1); P1 = P1s[0]
db = (P0.beta[0] - P1.beta[0], P0.beta[1] - P1.beta[1])
z = (-db[1], -db[0])     # (X, Y)
truth = {tuple(P.beta) for P in P1s}
pid = [i for i, p in enumerate(pl) if max(abs(p[0] - 2), abs(p[1] - 1), abs(p[2] + 1)) < 1e-9][0]
m = binary_erosion(PID == pid, iterations=o.delta)
ys, xs = np.nonzero(m); Ud = U[ys, xs]
p = pl[pid]; Cn = Canon(match(cat, (2.0, 1.0, -1.0)))
bc = (Fr(L_ * p[3]).limit_denominator(10 ** 6), Fr(L_ * p[4]).limit_denominator(10 ** 6))
print(json.dumps(dict(W=W, P0_main_beta=[str(x) for x in P0.beta], P1_main_beta=[str(x) for x in P1.beta],
                      contact_XY=[str(z[0]), str(z[1])], P1_subpatches=[[str(x) for x in b] for b in truth], domain_cells=len(ys))))
for (tx, ty, mx, my, bx, by) in Cn.versions([bc], o.K):
    F = Cn.eval_version(xs + 1, ys + 1, tx, ty, mx, my)
    cv = int(np.max(Ud - F)); t = np.nonzero(F + cv == Ud)[0]
    d = np.hypot(xs[t] + 1 - float(z[0]), ys[t] + 1 - float(z[1]))
    print(json.dumps(dict(beta=[str(bx), str(by)], true_subpatch=(bx, by) in truth, touch=int(len(t)),
                          dist_min=round(float(d.min()), 1), dist_med=round(float(np.median(d)), 1), dist_max=round(float(d.max()), 1),
                          dist_min_over_L=round(float(d.min()) / L_, 4))))
