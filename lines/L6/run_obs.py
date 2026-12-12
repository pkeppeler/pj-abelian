"""Milestone 1: obstacle-relaxation lower bound, convergence in W.
Free-boundary height at the centre column estimated sub-grid from sqrt(2 v) ~ (h - y) (v ~ (h-y)^2/2 near
a regular free boundary with Lap v = 1)."""
import numpy as np, time, json, sys
from obstacle import solve_chain, kkt, depth_profile
Ws = [int(a) for a in sys.argv[1:]] or [50, 100, 200, 400, 800]
t0 = time.time()
res = solve_chain(Ws)
rows = []
for W, (v, lam, it) in res.items():
    prof = depth_profile(v)
    d = int(prof.max())
    cols = [(W - 1) // 2, W // 2]
    c = v[:, cols].mean(1)                   # centre column (average of the two middle columns if W even)
    y = np.arange(1, len(c) + 1)             # row index = distance from the top wall in lattice units
    k = np.where(c > 0)[0].max()
    sel = slice(max(k - 6, 0), k + 1)
    p = np.polyfit(y[sel], np.sqrt(2 * c[sel]), 1)
    hfb = -p[1] / p[0]                       # zero of the linear fit
    r = dict(W=W, depth_rows=d, depth_frac=d / (W + 1), h_fb=hfb / (W + 1), slope=float(p[0]),
             its=it, kkt=kkt(v, lam))
    rows.append(r)
    print(r, flush=True)
print("time", time.time() - t0)
json.dump(rows, open("obstacle_lb.json", "w"), indent=1)
