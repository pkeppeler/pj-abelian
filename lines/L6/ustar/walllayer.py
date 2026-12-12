"""Wall layers in the W=4800 identity: regions whose mean Hessian lies on the packing lines
x = -2 (top wall family (0, 2, c)) or x = +2 (left wall family (2, 0, c)), c continuous.
Reports their extent and checks the layer form u = eta^2 + eta psi(xi) (top) on the data."""
import numpy as np, sys
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
W, H = 4800, 7200; L = W + 1
a = load("/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz", W, H)
U = exact_U(a)[: H // 2, : W // 2 + 2].astype(np.float64)
P = np.pad(U, 1)
dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]
dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
for win in (16, 32):
    A_, B_, C_ = (uniform_filter(d, win, mode="nearest") for d in (dxx, dyy, dxy))
    top = (np.abs(A_) < 0.02) & (np.abs(B_ - 2) < 0.02)
    left = (np.abs(A_ - 2) < 0.02) & (np.abs(B_) < 0.02)
    cap_rows = int(0.6814 * L)
    print("win", win, "top-layer fraction of quadrant cap %.4f, left-layer %.4f" % (top[:cap_rows].mean(), left[:cap_rows].mean()))
    # depth profile of the top layer: for each column (sampled), deepest row with top-layer Hessian contiguous from the wall
    cols = np.arange(win, W // 2, W // 40)
    prof = []
    for c in cols:
        col = top[:cap_rows, c]
        d = 0
        while d < len(col) and col[d + win // 2] if d + win // 2 < len(col) else False: d += 1
        prof.append(d)
    print("  top-layer thickness (rows/L) at xi =", (cols / L).round(3))
    print("   ", (np.array(prof) / L).round(4))
    if win == 32:
        colsl = np.arange(win, cap_rows, cap_rows // 30)
        profl = []
        for r in colsl:
            row = left[r, :]
            d = 0
            while d + win // 2 < len(row) and row[d + win // 2]: d += 1
            profl.append(d)
        print("  left-layer thickness (cols/L) at eta =", (colsl / L).round(3))
        print("   ", (np.array(profl) / L).round(4))
# top layer form: u + ... check d_eta of (u - eta^2)/eta constant in eta (= psi(xi)) for a few columns
for xcol in (600, 1200, 1800, 2399):
    y = np.arange(1, 60)
    psi = (U[y - 1, xcol] / L ** 2 - (y / L) ** 2) / (y / L)
    print("xi=%.3f psi(eta) for eta-rows 1..60 step 10:" % (xcol / L), psi[::10].round(5))
