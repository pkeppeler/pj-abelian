import numpy as np, sys
sys.path.append("..")
from spline import solve
P0 = ("circle", (1.0, 0.0, 1.0, 0.0)); Y0 = ("circle", (-1.0, 0.0, 1.0, 0.0)); FL = ("floor", 0.0)
Pm1 = ("circle", (1.0, -2.0, 1.0, 0.0)); Ym1 = ("circle", (-1.0, -2.0, 1.0, 0.0))
def seed(beta, xw, layer):
    def f(x, y, H):
        if y < beta * H and x > xw: return Y0
        if y < layer * H: return FL
        return P0
    return f
nx, ny = int(sys.argv[1]), int(sys.argv[2])
for beta, xw, layer in [(0.28, 0.25, 0.0), (0.28, 0.25, 0.08), (0.28, 0.35, 0.08), (0.2, 0.0, 0.0), (0.28, 0.0, 0.0), (0.35, 0.2, 0.1)]:
    lo, hi = 0.66, 0.7072
    st, _, _ = solve(nx, ny, hi, seed(beta, xw, layer))
    if st not in ("optimal", "optimal_inaccurate"):
        print("seed", (beta, xw, layer), "infeasible at 0.7072"); continue
    for _ in range(9):
        mid = (lo + hi) / 2; st, _, _ = solve(nx, ny, mid, seed(beta, xw, layer))
        if st in ("optimal", "optimal_inaccurate"): hi = mid
        else: lo = mid
    print("seed", (beta, xw, layer), "smallest feasible H ~ %.4f (ratio %.4f)" % (hi, 2 * hi), flush=True)
