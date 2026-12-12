"""Bisection on H with cone assignment from a numerical continuum solution (inner scheme, r0 = 1/4, R = 4, N = 160)."""
import numpy as np, sys, json
sys.path.append("..")
from spline import solve
from apollo import circles
u = np.load("/tmp/claude-0/s/341368454067/scratchpad/hI_N160_r0.25_R4_gz0_fl0.npy")
N = 160
M = u.shape[0] + 1
F = np.zeros((M + 1, N + 1)); F[1:M, 1:N] = u; xb = np.arange(N + 1) / N; F[M] = xb * (xb - 1)
hh = 1 / N
A = (F[1:-1, 2:] - 2 * F[1:-1, 1:-1] + F[1:-1, :-2]) / hh**2
B = (F[2:, 1:-1] - 2 * F[1:-1, 1:-1] + F[:-2, 1:-1]) / hh**2
Cx = (F[2:, 2:] - F[2:, :-2] - F[:-2, 2:] + F[:-2, :-2]) / (4 * hh * hh)
Cl = circles(1 / 20)
opts = []
for (cx, cy, r) in Cl:
    for j in range(-3, 4):
        for k in range(-8, 9):
            opts.append((cx + 2 * j, cy + 2 * k, r))
opts = np.array(opts)
h_true = 0.6813970699
SLACK = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
def cone_of(x, y, H):
    # numerical Hessian at the corresponding point of the true solution, with eta rescaled by h_true/H
    yy = min(y, h_true - 1e-9)
    i = min(max(int(round(x * N)) - 1, 0), N - 2); j = min(max(int(round(yy * N)) - 1, 0), M - 2)
    a, b, c = A[j, i], B[j, i], Cx[j, i]
    best = ("floor", SLACK); bestm = 2 - (a + b)
    for (z1, z2, r) in opts:
        n11 = z1 / 2 + 1 + r / 2; n22 = -z1 / 2 + 1 + r / 2; n12 = z2 / 2
        m = np.linalg.eigvalsh(np.array([[n11 - a, n12 - c], [n12 - c, n22 - b]]))[0]
        if m > bestm: bestm = m; best = ("circle", (z1, z2, r, SLACK))
    return best
nx, ny = int(sys.argv[1]), int(sys.argv[2])
lo, hi = 0.68, 0.7072
res = []
st, Cv, tris = solve(nx, ny, hi, cone_of)
print("H=%.4f status %s" % (hi, st), flush=True)
for it in range(12):
    mid = (lo + hi) / 2
    st, Cv, tris = solve(nx, ny, mid, cone_of)
    print("H=%.5f status %s" % (mid, st), flush=True)
    res.append((mid, st))
    if st in ("optimal", "optimal_inaccurate"): hi = mid
    else: lo = mid
print("smallest feasible H (numerical) = %.5f -> ratio %.5f" % (hi, 2 * hi))
json.dump(dict(nx=nx, ny=ny, slack=SLACK, hist=res, H=hi), open("super_%d_%d.json" % (nx, ny), "w"))
