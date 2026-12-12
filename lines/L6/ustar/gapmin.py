"""Inside the gasket gap of the Farey triple (P_a, P_m, P_b): on the cells of the gasket piece's patch (curvature-12 / 28
Hessian matched), compare min(P_a, P_m, P_b) with u_data, in units of 1/L (W = 4800).  If >= -O(1)/L the min of the
three parents is an admissible placeholder fill (>= u) in that gap."""
import numpy as np, sys
from scipy.ndimage import uniform_filter
from fractions import Fraction
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
W, H = 4800, 7200; L = W + 1
U = exact_U(load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H))[: int(0.70 * L), : W // 2 + 1].astype(float)
ud = U / L ** 2
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]; del P
A_, B_, C_ = (uniform_filter(d.astype(float), 24, mode="nearest") for d in (dxx, dyy, dxy)); del dxx, dyy, dxy
kinds, T, Ad, h = piece_table(N=30, depth=8)
Y, X = np.mgrid[0:U.shape[0], 0:U.shape[1]]; eta, xi = (Y + 1) / L, (X + 1) / L
def q(kind, c):
    i = np.where((kinds == kind) & (np.abs(T[:, 0] - c) < 1e-12))[0][0]; _, k, a, b, cc, gx, ge, r0 = T[i]
    return 0.5 * (a * xi ** 2 + 2 * cc * xi * eta + b * eta ** 2) + gx * xi + ge * eta + r0
for (a, b, hes) in ((-1.0, 0.0, (4 / 3, 3 / 4, -1 / 2)), (-1.0, -0.5, (8 / 7, 25 / 28, -9 / 14)), (-0.5, 0.0, (8 / 7, 25 / 28, -5 / 14))):
    m = Fraction(a).limit_denominator(10); n = Fraction(b).limit_denominator(10)
    med = float(Fraction(m.numerator + n.numerator, m.denominator + n.denominator))
    cells = (np.abs(A_ - hes[0]) + np.abs(B_ - hes[1]) + np.abs(C_ - hes[2])) < 0.01
    mn = np.minimum(np.minimum(q("P", a), q("P", med)), q("P", b))
    d = ((mn - ud) * L)[cells]
    print("gap (P_%s, P_%s, P_%s): %d gasket cells; min(parents) - u: min %+.2f, median %+.2f, max %+.2f (units 1/L)" % (m, Fraction(med).limit_denominator(10), n, cells.sum(), d.min(), np.median(d), d.max()))
