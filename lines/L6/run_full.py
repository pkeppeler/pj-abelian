"""Full rectangle [0,1] x [0,rho], u = 0 on all four walls, no obstacle: does u >= band come out?"""
import numpy as np, sys, json, time
from monotone import Scheme, option_list
from howard import solve_howard
from apollo import circles
N, rho, r0, R = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
gz = len(sys.argv) > 5 and sys.argv[5] == "gz"
C = circles(0.01)
opts = option_list(C, r0); floor = r0 if len(sys.argv) <= 6 else float(sys.argv[6])
if gz:
    opts = np.array([(1.0 if (j % 2) else 0.0, j, 2 * k) for j in range(-3, 6) for k in range(-7, 8)]); floor = -1e9
out = {}
for obst in (False, True):
    S = Scheme(N, rho, opts, floor=floor, R=R, obstacle=obst, full=True)
    t = time.time()
    u, npi, ngs, res = solve_howard(S, 1.5 * S.band)
    d = u - S.band
    i0 = N // 2 - 1
    print(dict(obst=obst, res=res, min_u_minus_band=float(d.min()), argmin=np.unravel_index(d.argmin(), d.shape),
               centre_row_u_minus_band=float(d[d.shape[0] // 2, i0]), secs=round(time.time() - t, 1)), flush=True)
    out[obst] = u
np.save(f"/tmp/claude-0/s/341368454067/scratchpad/full_N{N}_rho{rho}_r{r0}_R{R}_gz{int(gz)}.npy", out[False])
print("max |u_noobst - u_obst|", np.abs(out[False] - out[True]).max())
