import numpy as np, sys, time, json, argparse
from monotone import Scheme, option_list
from howard import solve_howard
from howard2 import solve_nested
from mono_nb import interp_up
from apollo import circles
ap = argparse.ArgumentParser()
ap.add_argument("--N", type=int, nargs="+", default=[40, 80])
ap.add_argument("--r0", type=float, default=0.25)
ap.add_argument("--R", type=int, default=2)
ap.add_argument("--L", type=float, default=1.0)
ap.add_argument("--gz", action="store_true")
ap.add_argument("--noobst", action="store_true")
ap.add_argument("--tag", default="")
ap.add_argument("--floor", type=float, default=None)
a = ap.parse_args()
C = circles(min(a.r0, 0.01))
opts = option_list(C, a.r0); floor = a.r0 if a.floor is None else a.floor
if a.gz:
    opts = np.array([(1.0 if (j % 2) else 0.0, j, 2 * k) for j in range(-3, 6) for k in range(-7, 8)]); floor = -1e9
print("options", len(opts), flush=True)
prev = None; rows = []
for N in a.N:
    S = Scheme(N, a.L, opts, floor=floor, R=a.R, obstacle=not a.noobst)
    u0 = S.band.copy() if prev is None else interp_up(prev[1], prev[0], N, a.L)
    if a.noobst and prev is None: u0 = 1.5 * S.band
    t = time.time()
    u, npi, ngs, res = solve_nested(S, u0)
    v = u - S.band; i0 = N // 2 - 1; col = v[:, i0]
    pos = np.where(col > 1e-10)[0]; k = pos.max(); y = (np.arange(len(col)) + 1) / N
    sel = slice(max(k - 4, 0), k + 1)
    p = np.polyfit(y[sel], np.sqrt(2 * np.maximum(col[sel], 0)), 1)
    r = dict(N=N, r0=a.r0, R=a.R, gz=a.gz, pi=npi, gs=ngs, res=float(res), depth=(k + 1) / N,
             h_fit=float(-p[1] / p[0]), umin_centre=float(u[:, i0].min()), secs=round(time.time() - t, 1))
    print(r, flush=True); rows.append(r); prev = (N, u)
    np.save(f"/tmp/claude-0/s/341368454067/scratchpad/h{a.tag}_N{N}_r{a.r0}_R{a.R}_gz{int(a.gz)}" + ("_fl%g" % floor if a.floor is not None else "") + ".npy", u)
json.dump(rows, open(f"howard{a.tag}_r{a.r0}_R{a.R}_gz{int(a.gz)}.json", "w"), indent=1)
