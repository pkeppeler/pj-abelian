"""PREREG_corner.md test: is the corner mismatch D a fixed quadratic correction plus O(1)?
usage: python3 corner_fit.py DUMPDIR W0,W1,...   (chain widths; dumps v<W>.bin from hs.c)"""
import sys
import numpy as np
D0 = sys.argv[1]; chain = [int(t) for t in sys.argv[2].split(',')]
def ld(W):
    a = np.fromfile(f'{D0}/v{W}.bin', dtype=np.int32); c = a.size // W; return a.reshape(c, W).astype(np.int64)
p1 = 0; p2 = 0
for W, Wp in zip(chain, chain[1:]):
    v, vp = ld(W), ld(Wp); d = Wp - W; H = vp.shape[0]; Lp = Wp + 1
    X, Y = np.meshgrid(np.arange(1, Wp + 1), np.arange(1, H + 1))
    vv = np.zeros((H, Wp), np.int64); r = min(v.shape[0], H); vv[:r, :W] = v[:r]
    D = (vv + d * X - X * Y - vp).astype(float)
    t = int(0.1 * Lp); B = D[:t, :t]; x = X[:t, :t].ravel().astype(float); y = Y[:t, :t].ravel().astype(float)
    M = np.stack([x * x, x * y, y * y, x, y, np.ones_like(x)], 1)
    coef, *_ = np.linalg.lstsq(M, B.ravel(), rcond=None)
    res = np.abs(B.ravel() - M @ coef).max(); mx = np.abs(B).max()
    ok1 = res >= 0.25 * mx; ok2 = 5e-5 <= mx / Lp**2 <= 2e-4
    p1 += ok1; p2 += ok2
    print(f'{W}->{Wp}: box {t}, max|D| = {mx:.0f} ({mx / Lp**2:.2e} L^2), quadratic-fit max residual = {res:.1f} '
          f'({res / mx:.2f} of max|D|); P1 {"holds" if ok1 else "fails"}, P2 {"holds" if ok2 else "fails"}')
print(f'P1 holds at {p1}/{len(chain) - 1} steps, P2 at {p2}/{len(chain) - 1}')
