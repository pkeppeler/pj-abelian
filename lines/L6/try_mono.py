import numpy as np, sys, time
from monotone import Scheme, option_list
from apollo import circles
N = int(sys.argv[1]); r0 = float(sys.argv[2]); R = int(sys.argv[3])
C = circles(min(r0, 0.01))
opts = option_list(C, r0)
print("options", len(opts))
S = Scheme(N, 1.0, opts, floor=r0, R=R)
u0 = S.band.copy()
t = time.time()
u, it = S.solve(u0, tol=1e-11, verbose=True, check=500)
v = u - S.band
col = v[:, (N - 1) // 2 - 0]
d = np.where(col > 1e-9)[0].max() + 1
print("N", N, "r0", r0, "R", R, "its", it, "time", time.time() - t, "centre depth", d / N)
np.save(f"/tmp/claude-0/s/341368454067/scratchpad/mono_N{N}_r{r0}_R{R}.npy", u)
