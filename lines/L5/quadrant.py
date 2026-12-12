"""Fit the largest component of each listed Hessian in the top-left quadrant; dump continuum coefs."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pieces import *

HESS = [(1, 1, 0), (2, 1, 0), (1, 2, 0), (2, 1, -1), (1, 2, -1), (2, 1, -2), (1, 2, -2), (2, 1, -3), (1, 2, -3)]


def quadrant(W, H, path=None, hess=HESS):
    a, U, D = get(W, H, path)
    dxx, dyy, dxy = D
    out = {}
    for h in hess:
        m = (dxx == h[0]) & (dyy == h[1]) & (dxy == h[2])
        m = ndimage.binary_erosion(m, iterations=1)
        m[(H + 1) // 2:, :] = False; m[:, (W + 1) // 2:] = False
        lab, n = ndimage.label(m)
        if n == 0: continue
        sz = ndimage.sum(m, lab, range(1, n + 1))
        l = int(np.argmax(sz)) + 1
        mm = lab == l
        sol, res = fit(U, mm, h)
        ys, xs = np.nonzero(mm)
        out[str(h)] = dict(coef=list(to_cont(sol, W, h)), res=float(res), n=int(mm.sum()),
                           centroid=[float((xs.mean() + 1) / (W + 1)), float((ys.mean() + 1) / (W + 1))])
    return out


if __name__ == "__main__":
    res = {}
    for spec in sys.argv[2:]:
        W, H = map(int, spec.split("x"))
        res[spec] = quadrant(W, H)
        print(spec, {k: [round(c, 5) for c in v['coef']] + [v['n']] for k, v in res[spec].items()}, flush=True)
    json.dump(res, open(sys.argv[1], "w"), indent=1)
