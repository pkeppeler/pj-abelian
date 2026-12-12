"""Full rectangle [0,1] x [0,rho] (u = 0 on all walls, obstacle u >= band), centre block measurement:
the central 'square/pillar' piece (1,1,0) region along the centre row and column."""
import numpy as np, sys, json, time
from monotone import Scheme, option_list
from howard2 import solve_nested
from apollo import circles
N, rho, r0, R = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
floor = float(sys.argv[5]) if len(sys.argv) > 5 else r0
C = circles(0.01)
opts = option_list(C, r0)
S = Scheme(N, rho, opts, floor=floor, R=R, obstacle=True, full=True)
t = time.time()
u, a1, a2, res = solve_nested(S, S.band.copy())
M = u.shape[0] + 1
F = np.zeros((M + 1, N + 1)); F[1:M, 1:N] = u
h = 1 / N
a = (F[1:-1, 2:] - 2 * F[1:-1, 1:-1] + F[1:-1, :-2]) / h**2
b = (F[2:, 1:-1] - 2 * F[1:-1, 1:-1] + F[:-2, 1:-1]) / h**2
jc, ic = (M - 2) // 2, N // 2 - 1
sq = (np.abs(a - 1) < 0.05) & (np.abs(b - 1) < 0.05)
band = np.abs(u - S.band) < 1e-12
row = sq[jc]; col = sq[:, ic]
def run_len(mask, c):
    if not mask[c]: return 0
    lo = hi = c
    while lo > 0 and mask[lo - 1]: lo -= 1
    while hi < len(mask) - 1 and mask[hi + 1]: hi += 1
    return (hi - lo + 1)
r = dict(N=N, rho=rho, r0=r0, floor=floor, R=R, res=float(res), secs=round(time.time() - t, 1),
         centre_is_band=bool(band[jc, ic]), centre_is_square=bool(sq[jc, ic]),
         square_width=run_len(row, ic) / N, square_height=run_len(col, jc) / N)
print(r, flush=True)
np.save(f"/tmp/claude-0/s/341368454067/scratchpad/rect_N{N}_rho{rho}_r{r0}_R{R}_fl{floor}.npy", u)
