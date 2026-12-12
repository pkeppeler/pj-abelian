"""Thickness of the top-wall degenerate layer vs W: at fixed xi, the depth (rows from the wall) where the
window-averaged Hessian first equals the wall Ford piece W_{-2/3} = (1/9, 2, -2/3) (resp. W_{-1/2} = (1/4, 2, -1/2)).
If depth/L is constant in W the layer is a continuum feature; if depth (rows) is constant it is a lattice layer."""
import numpy as np, sys, lzma
from scipy.ndimage import uniform_filter
sys.path.append("/home/user/pj-abelian")
from sandpile.core import load, exact_U
IDS = "/tmp/claude-0/s/341368454067/scratchpad/ids"
cases = [(1200, f"{IDS}/w1200_h1800.raw"), (2400, f"{IDS}/w2400_h3600.raw"),
         (4800, "/home/user/pj-abelian/data/identities/w4800_h7200.2bit.xz"),
         (7200, "/home/user/pj-abelian/data/identities/w7200_h10800.2bit.xz")]
targets = [(-2/3, 1/9, 0.345), (-1/2, 1/4, 0.3956), (-3/4, 1/16, 0.32)]
for W, path in cases:
    H = 3 * W // 2; L = W + 1
    a = load(path, W, H)
    U = exact_U(a)[: int(0.2 * L), : W // 2 + 2].astype(float)
    P = np.pad(U, 1)
    dxx = P[1:-1, 2:] - 2 * P[1:-1, 1:-1] + P[1:-1, :-2]; dyy = P[2:, 1:-1] - 2 * P[1:-1, 1:-1] + P[:-2, 1:-1]
    dxy = P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1]
    w = 36
    A, B, C = (uniform_filter(d, w, mode="nearest") for d in (dxx, dyy, dxy))
    out = []
    for c, aa, xi in targets:
        col = int(round(xi * L)) - 1
        m = (np.abs(A[:, col] - aa) < 0.01) & (np.abs(B[:, col] - 2) < 0.01) & (np.abs(np.abs(C[:, col]) - abs(c)) < 0.01)
        r = np.where(m)[0]
        out.append((c, (r.min() + 1) if len(r) else None, ((r.min() + 1) / L) if len(r) else None, (r.max() + 1) / L if len(r) else None))
    print(W, [(round(c, 3), d, None if f is None else round(f, 5), None if g is None else round(g, 5)) for c, d, f, g in out], flush=True)
