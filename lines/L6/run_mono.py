import numpy as np, sys, time, json
from monotone import Scheme, option_list
from mono_nb import solve, interp_up
from apollo import circles
import argparse
ap = argparse.ArgumentParser()
ap.add_argument("--N", type=int, nargs="+", default=[40, 80])
ap.add_argument("--r0", type=float, default=0.25)
ap.add_argument("--R", type=int, default=2)
ap.add_argument("--L", type=float, default=1.0)
ap.add_argument("--omega", type=float, default=1.0)
ap.add_argument("--noobst", action="store_true")
ap.add_argument("--nocircles", action="store_true")
ap.add_argument("--floor", type=float, default=None)
ap.add_argument("--fromband", action="store_true")
ap.add_argument("--tag", default="")
ap.add_argument("--gz", action="store_true", help="inner approx: integer Hessians only")
a = ap.parse_args()
C = circles(min(a.r0, 0.01))
opts = option_list(C, a.r0) if not a.nocircles else np.zeros((0, 3))
floor = a.r0 if a.floor is None else a.floor
if a.gz:
    opts = np.array([(1.0 if (j % 2) else 0.0, j, 2 * k) for j in range(-3, 6) for k in range(-7, 8)])
    floor = -1e9
print("options", len(opts), "floor", floor, flush=True)
prev = None
rows = []
for N in a.N:
    S = Scheme(N, a.L, opts, floor=floor, R=a.R, obstacle=not a.noobst)
    if prev is None or a.fromband:
        u0 = S.band.copy() if not a.noobst else np.minimum(S.band, 1.5 * S.band)
    else:
        u0 = interp_up(prev[1], prev[0], N, a.L)
    t = time.time()
    u, it, res = solve(S, u0, omega=a.omega, tol=1e-13)
    v = u - S.band
    i0 = N // 2 - 1   # interior index of xi = 1/2 (grid point i = N/2)
    col = v[:, i0]
    pos = np.where(col > 1e-10)[0]
    d = (pos.max() + 1) / N
    # sub-grid free boundary: sqrt(2 v) linear near the end (as for the obstacle problem)
    k = pos.max(); y = (np.arange(len(col)) + 1) / N
    sel = slice(max(k - 4, 0), k + 1)
    p = np.polyfit(y[sel], np.sqrt(2 * np.maximum(col[sel], 0)), 1)
    r = dict(N=N, r0=a.r0, floor=floor, R=a.R, its=it, res=res, depth=d, h_fit=-p[1] / p[0],
             u_centre_min=float(u[:, i0].min()), secs=round(time.time() - t, 1))
    print(r, flush=True)
    rows.append(r)
    prev = (N, u)
    np.save(f"/tmp/claude-0/s/341368454067/scratchpad/mono{a.tag}_N{N}_r{a.r0}_R{a.R}.npy", u)
json.dump(rows, open(f"mono{a.tag}_r{a.r0}_R{a.R}.json", "w"), indent=1)
