"""Referee 6: sanity check of the K2 upper-bound mechanism on independent identities.
R1 says u_1 = P_0 (Laplacian 3) on the open rectangle (Dv, xiL) x (0.38, 1/2) (xi from the left wall, units of
n = W + 1) and its reflections, and u_1 = q_0 (Laplacian 2) on the pillar. Mean of e over the cells of a slightly
shrunk rectangle should tend to 3; over the pillar it should be 2; over a thin strip just outside the pillar edge
(inside the rectangle) also ~3. Also: U/n^2 against u*_1 = P_0 on that rectangle (exact closed form).
usage: python3 -I density.py DIR W [W ...]
"""
import sys, os
import numpy as np
TAU = 1.714805916733985
K = TAU**2 + TAU + 1; LAM = TAU**2 / K
XIL = 1 / (2 * TAU); DV = (1 - LAM) / 2; K0 = -1 / 8 - XIL**2 / 2
def P0(xi, eta): return (xi - .5)**2 / 2 + (eta - .5)**2 / 2 + K0 + (xi - XIL)**2 / 2
for W in map(int, sys.argv[2:]):
    D = sys.argv[1]; n = W + 1
    e = np.fromfile(os.path.join(D, f'e{W}.bin'), np.uint8).reshape(W, W).astype(float)
    U = np.fromfile(os.path.join(D, f'U{W}.bin'), np.int64).reshape(W, W).astype(float)
    X = np.arange(1, W + 1) / n                      # cell X <-> zeta = X / n
    def box(x0, x1, y0, y1):                          # xi = column/n, eta = row/n
        cx = (X > x0) & (X < x1); cy = (X > y0) & (X < y1)
        return np.ix_(cy, cx)
    rect = box(DV + .01, XIL - .01, .39, .49)
    strip = box(XIL - .03, XIL - .005, .39, .49)
    pill = box(XIL + .005, 1 - XIL - .005, XIL + .005, 1 - XIL - .005)
    yy, xx = np.meshgrid(X, X, indexing='ij')
    err = np.abs(U / n**2 - P0(xx, yy))[rect].max()
    print(f"W={W}: mean e on rect {e[rect].mean():.4f} ({e[rect].size} cells), strip by pillar edge {e[strip].mean():.4f}, "
          f"pillar {e[pill].mean():.4f}; max |U/n^2 - P_0| on rect = {err:.2e} (n^-1 = {1/n:.1e})")
