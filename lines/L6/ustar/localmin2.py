"""Scale of the local-min failure: for big pieces, min over cells within distance delta of the patch (the Hessian-matched
cell set, dilated) of (q - u)*L, for delta = 2, 5, 10, 20, 40, 80 lattice cells, W = 4800."""
import numpy as np, sys, json
from scipy.ndimage import uniform_filter, distance_transform_edt
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
from fractions import Fraction
W, H = 4800, 7200; L = W + 1
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[: int(0.70 * L), : W // 2 + 1].astype(float)
ud = U / L ** 2
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]; del P
w = 24
A_, B_, C_ = (uniform_filter(d.astype(float), w, mode="nearest") for d in (dxx, dyy, dxy)); del dxx, dyy, dxy
kinds, T, Ad, h = piece_table(N=30, depth=8)
Y, X = np.mgrid[0:U.shape[0], 0:U.shape[1]]
eta, xi = (Y + 1) / L, (X + 1) / L
out = []
for kind, c in [("P", -1), ("Y", -1), ("P", -0.5), ("P", -2/3), ("Y", -2/3), ("P", -2), ("Y", 0), ("P", -1/3)]:
    i = np.where((kinds == kind) & (np.abs(T[:, 0] - c) < 1e-9))[0][0]
    _, k, a, b, cc, gx, ge, r0 = T[i]
    m = (np.abs(A_ - a) + np.abs(B_ - b) + np.abs(C_ - cc)) < 0.01
    # shrink by w/2 is already implied; dilate by distance transform
    dist = distance_transform_edt(~m)
    q = 0.5 * (a * xi ** 2 + 2 * cc * xi * eta + b * eta ** 2) + gx * xi + ge * eta + r0
    d = (q - ud) * L
    row = [kind + "_" + str(Fraction(c).limit_denominator(10)), int(m.sum())]
    for delta in (0, 12, 24, 48, 96, 192):
        sel = (dist <= delta) & (eta < h)
        j = np.argmin(np.where(sel, d, np.inf))
        row.append((delta, round(float(d.flat[j]), 2), (round(float(xi.flat[j]), 4), round(float(eta.flat[j]), 4))))
    print(row, flush=True); out.append(row)
json.dump(out, open("localmin2.json", "w"), indent=1)
