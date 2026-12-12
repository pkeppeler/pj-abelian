"""Label W=4800 patches by their local mean Hessian (window-averaged second differences of U_id), match to the
closed-form piece with that Hessian (P_{p/k}: (1+1/k^2, 1, p/k); Y: (1, 1+1/k^2, p/k); G/P0: (2,1,0); band (2,0,0)),
then (i) value error of the matched closed-form piece, (ii) adjacency of labels: tangent or not."""
import numpy as np, collections, sys
from fractions import Fraction
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from pieces import piece_table
W, H = 4800, 7200; L = W + 1
a = load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H)
U = exact_U(a)[: H // 2, : W // 2 + 2].astype(np.float64)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]
dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
win = int(sys.argv[1]) if len(sys.argv) > 1 else 60
A_, B_, C_ = (uniform_filter(d, win, mode="nearest") for d in (dxx, dyy, dxy))
# also flatness: the Hessian is constant over the window if the window-averaged values at window offsets agree
kinds, T, Ad, h = piece_table(N=30, depth=8)
sel = ((kinds == "P") | (kinds == "Y")) & (T[:, 0] >= -12) & (T[:, 1] <= 40)
Tp, kp = T[sel], kinds[sel]
st = 10
ys = np.arange(win, U.shape[0] - win, st); xs = np.arange(win, W // 2 - win // 2, st)
Y, X = np.meshgrid(ys, xs, indexing="ij")
aa, bb, cc = A_[Y, X], B_[Y, X], C_[Y, X]
# sign convention: our c (top-left quadrant, eta down) is xi-eta mixed derivative; dxy here is forward mixed difference
H3 = np.stack([Tp[:, 2], Tp[:, 3], Tp[:, 4]], 1)
cand = np.vstack([H3, [2, 1, 0], [2, 0, 0]])
D = np.abs(aa[..., None] - cand[:, 0]) + np.abs(bb[..., None] - cand[:, 1]) + np.abs(cc[..., None] - cand[:, 2])
lab = D.argmin(-1); dmin = D.min(-1)
ok = dmin < 0.01
print("window", win, "points", ok.size, "Hessian-matched (L1 dist < 0.01):", ok.mean().round(4))
# value error of the matched closed-form piece (excluding G/band labels)
eta, xi = (Y + 1) / L, (X + 1) / L
uval = U[Y, X] / L ** 2
ev = np.full(Y.shape, np.nan)
m = ok & (lab < len(Tp))
t = Tp[lab[m]]
ev[m] = (t[:, 2] * xi[m] ** 2 / 2 + t[:, 3] * eta[m] ** 2 / 2 + t[:, 4] * xi[m] * eta[m] + t[:, 5] * xi[m] + t[:, 6] * eta[m] + t[:, 7] - uval[m]) * L
mg = ok & (lab == len(Tp))
ev[mg] = (xi[mg] * (xi[mg] - 1) + 0.5 * (eta[mg] - h) ** 2 - uval[mg]) * L
e = np.abs(ev[ok & (lab <= len(Tp))])
print("value error of matched piece, units of 1/L: median %.3f, 90%% %.3f, 99%% %.3f, max %.3f" % tuple(np.quantile(e, [0.5, 0.9, 0.99, 1.0])))
# adjacency
def labinfo(i):
    if i == len(Tp): return ("G", Fraction(0), 1)
    if i == len(Tp) + 1: return ("B", Fraction(0), 1)
    return (str(kp[i]), Fraction(Tp[i, 0]).limit_denominator(10**5), int(Tp[i, 1]))
def tangent(l1, l2):
    (k1, c1, _), (k2, c2, _) = l1, l2
    if {k1, k2} & {"G", "B"}:
        return {k1, k2} == {"G", "B"} or (k1, c1) in (("P", 0),) or (k2, c2) in (("P", 0),) or ("G" in (k1, k2) and ("P", Fraction(0)) in ((k1, c1), (k2, c2)))
    if k1 != k2: return c1 == c2
    return abs(c1.numerator * c2.denominator - c2.numerator * c1.denominator) == 1
pairs = collections.Counter()
for dy, dx in ((0, 1), (1, 0)):
    l1, l2 = lab[: lab.shape[0] - dy, : lab.shape[1] - dx], lab[dy:, dx:]
    g = ok[: lab.shape[0] - dy, : lab.shape[1] - dx] & ok[dy:, dx:] & (l1 != l2)
    for p, q in zip(l1[g], l2[g]): pairs[tuple(sorted((int(p), int(q))))] += 1
tan = sum(n for pr, n in pairs.items() if tangent(labinfo(pr[0]), labinfo(pr[1])))
non = [(n, labinfo(pr[0]), labinfo(pr[1])) for pr, n in pairs.items() if not tangent(labinfo(pr[0]), labinfo(pr[1]))]
print("adjacent (at window resolution) label pairs:", len(pairs), " tangent boundary samples:", tan, " non-tangent:", sum(n for n, _, _ in non))
for n, l1, l2 in sorted(non, key=lambda t: -t[0])[:20]:
    print("  ", n, l1, l2)
