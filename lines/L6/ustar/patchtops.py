"""For selected wall-Ford pieces W_c = (1/k^2, 2, c), find (window 60) the patch's top depth (min eta), its xi range
at that depth, and compare W = 4800 vs 7200.  Constant top depth/L -> the patch does not touch the wall in the continuum."""
import numpy as np, sys
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
targets = [(-1.0, 1), (-3/4, 4), (-2/3, 3), (-4/5, 5), (-7/9, 9), (-5/7, 7), (-3/5, 5), (-1/2, 2), (-5/4, 4), (-4/3, 3), (-3/2, 2), (-6/5, 5)]
for W, path in [(2400, "/tmp/claude-0/s/341368454067/scratchpad/ids/w2400_h3600.raw"),
                (4800, "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz"),
                (7200, "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz")]:
    H = 3 * W // 2; L = W + 1
    U = exact_U(load(path, W, H))[: int(0.08 * L), : W // 2 + 2].astype(float)
    P = np.pad(U, 1)
    dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
    dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
    w = 60
    A, B, C = (uniform_filter(d, w, mode="nearest") for d in (dxx, dyy, dxy))
    out = []
    for c, k in targets:
        m = (np.abs(A - 1 / k ** 2) < 0.01) & (np.abs(B - 2) < 0.01) & (np.abs(np.abs(C) - abs(c)) < 0.01)
        m[:, : int(0.15 * L)] &= True
        m[:, int(0.45 * L):] = False; m[:, : int(0.15 * L)] = False
        r, cc = np.where(m)
        if len(r) == 0: out.append((round(c, 3), None)); continue
        top = r.min(); xs = cc[r <= top + 2]
        out.append((round(c, 3), round((top + 1) / L, 4), round((xs.min() + 1) / L, 4), round((xs.max() + 1) / L, 4), int(len(r))))
    print(W, "window/2 = %.4f L" % (w / 2 / L), flush=True)
    for o in out: print("   ", o)
