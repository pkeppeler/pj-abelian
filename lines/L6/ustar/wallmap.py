"""Hessian map of the top-wall layer around the Y_{-1} wall contact (xi ~ 0.291), W = 4800 / 7200.
Window-averaged second differences (window w); each cell labelled by the nearest candidate Hessian among
  Y Ford (1, 1+1/k^2, p/k), wall Ford (1/k^2, 2, p/k), Y_n (1,2,n), degenerate (0, 2, c) [any c],
k <= 12, c in [-2, 0]; '?' if nothing within tol."""
import numpy as np, sys
from fractions import Fraction
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
W = int(sys.argv[1]); w = int(sys.argv[2]) if len(sys.argv) > 2 else 10
path = {4800: "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", 7200: "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz"}[W]
H = 3 * W // 2; L = W + 1
rows = int(float(sys.argv[3]) * L) if len(sys.argv) > 3 else int(0.035 * L); c0, c1 = int(0.20 * L), int(0.38 * L)
U = exact_U(load(path, W, H))[: rows + 40, : W // 2 + 2].astype(float)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
A, B, C = (uniform_filter(d, w, mode="nearest") for d in (dxx, dyy, dxy))
cands = []
fr = sorted(set(Fraction(p, k) for k in range(1, 13) for p in range(-2 * k, 1)))
for f in fr:
    k = f.denominator
    cands.append(("W", f, 1 / k ** 2, 2.0, float(f)))
    if k > 1: cands.append(("Yf", f, 1.0, 1 + 1 / k ** 2, float(f)))
cands = np.array([(x[2], x[3], x[4]) for x in cands]), [(x[0], x[1]) for x in cands]
sym = {}
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
def label(a, b, c, tol=0.03):
    d = np.abs(cands[0] - [a, b, c]).sum(1); j = d.argmin()
    if d[j] < tol:
        key = cands[1][j]
        if key not in sym: sym[key] = alphabet[len(sym) % len(alphabet)]
        return sym[key]
    if abs(a) < 0.03 and abs(b - 2) < 0.03: return "."     # degenerate line family, generic c
    return "?"
step_r = max(1, rows // 50); step_c = max(1, (c1 - c0) // 110)
print("W=%d window %d; rows 1..%d (eta up to %.4f), xi %.3f..%.3f; Y_-1 touch at xi=0.2911 -> col marker '|'" % (W, w, rows, rows / L, c0 / L, c1 / L))
mark = int(round(0.291102 * L)) - 1
for r in range(w // 2, rows, step_r):
    s = "%6.4f " % ((r + 1) / L)
    for c in range(c0, c1, step_c):
        ch = label(A[r, c], B[r, c], C[r, c])
        if abs(c - mark) < step_c / 2 and ch in ".?": ch = "|"
        s += ch
    print(s)
inv = {v: k for k, v in sym.items()}
print("legend:", {k: (v[0], str(v[1])) for k, v in sorted(inv.items())})
