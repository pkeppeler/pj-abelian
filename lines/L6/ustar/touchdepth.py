"""Depth (rows) at which the Y_n patch begins, at and around its wall-touch column xi_n, for several W.
Y_n = (1, 2, n) is an integer quadratic, so its cells are detected exactly: dxx = 1, dyy = 2, dxy = const
on a 3x3 block.  If the minimum depth over columns near xi_n stays O(1) rows as W grows, Y_n reaches the wall
(lattice layer only); if it grows like L, there is a continuum layer between Y_n and the wall."""
import numpy as np, sys
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
from scipy.ndimage import minimum_filter, maximum_filter
IDS = "/tmp/claude-0/s/341368454067/scratchpad/ids"
cases = [(1200, f"{IDS}/w1200_h1800.raw"), (2400, f"{IDS}/w2400_h3600.raw"),
         (4800, "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz"),
         (7200, "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz")]
touch = {-1: 0.291102, -2: 0.156864, -3: 0.08156}
for W, path in cases:
    H = 3 * W // 2; L = W + 1
    U = exact_U(load(path, W, H))[: int(0.15 * L), : W // 2 + 2]
    P = np.pad(U, 1)
    dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
    dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
    row = []
    for n, xi in touch.items():
        m = (dxx == 1) & (dyy == 2) & (np.abs(dxy) == abs(n))
        m = minimum_filter(m.astype(np.uint8), 3).astype(bool)
        c0 = int(round(xi * L)) - 1
        cols = range(max(0, c0 - int(0.01 * L)), c0 + int(0.01 * L))
        depths = []
        for c in cols:
            r = np.where(m[:, c])[0]
            depths.append(r.min() + 1 if len(r) else 10**9)
        j = int(np.argmin(depths))
        row.append((n, int(min(depths)), round(min(depths) / L, 5), round((cols[j] + 1) / L, 5)))
    print(W, row, flush=True)
