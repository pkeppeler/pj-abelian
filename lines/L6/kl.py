"""Integrality relaxation K_L: U real, U >= B, U = 0 on sink, and at every site there is an integer n with
dxx U <= 3 - n, dyy U <= n  (equivalently dxx U + ceil(dyy U) <= 3).  U_id is in K_L (its second
differences are integers summing to e <= 3), K_L is closed under min, so its minimal element is <= U_id.
Computed with the monotone scheme at N = W + 1 (lattice units), axis directions only (R = 1),
options = 'unit circles' z1 = 3 - 2n, n in [-10, 13]; floor disabled (contained in the union)."""
import numpy as np, sys, json, time
from monotone import Scheme
from howard2 import solve_nested

NS = list(range(-10, 14))
OPTS = np.array([(1.0, 3.0 - 2 * n, 0.0) for n in NS])


def solve_kl(W, L=0.8, u0=None):
    N = W + 1
    S = Scheme(N, L, OPTS, floor=-1e9, R=1, obstacle=True)
    if u0 is None: u0 = S.band.copy()
    u, a1, a2, res = solve_nested(S, u0)
    return S, u, res


def depth(S, u):
    v = u - S.band
    i0 = S.N // 2 - 1
    col = v[:, i0]
    pos = np.where(col > 1e-12)[0]
    return int(pos.max()) + 1, v


if __name__ == "__main__":
    out = []
    for W in map(int, sys.argv[1:]):
        t = time.time()
        S, u, res = solve_kl(W)
        d, v = depth(S, u)
        prof = (v > 1e-12).sum(0)
        r = dict(W=W, res=float(res), centre_depth_rows=d, max_depth_rows=int(prof.max()), depth_frac=d / (W + 1),
                 secs=round(time.time() - t, 1))
        print(r, flush=True); out.append(r)
        np.save(f"/tmp/claude-0/s/341368454067/scratchpad/kl_W{W}.npy", u)
    json.dump(out, open("kl_" + "_".join(sys.argv[1:]) + ".json", "w"), indent=1)
