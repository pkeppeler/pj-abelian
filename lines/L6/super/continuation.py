"""Continuation in H: start from the LB-R spline (all pieces in the P_0 cone, H = 0.7072, feasible), then repeatedly:
lower H by dH, assign to each triangle the cone of Gamma-bar with the largest margin for the previous solution's Hessian
(among unit circles, the r >= 1/20 circles and the floor), re-solve.  Keep the last feasible H."""
import numpy as np, sys, json
sys.path.append("..")
from spline import solve, mesh
from apollo import circles
Cl = circles(1 / 20)
opts = np.array([(cx + 2 * j, cy + 2 * k, r) for (cx, cy, r) in Cl for j in range(-3, 4) for k in range(-8, 9)])
def best_cone(a, b, c):
    best = ("floor", 0.0); bestm = 2 - (a + b)
    n11 = opts[:, 0] / 2 + 1 + opts[:, 2] / 2; n22 = -opts[:, 0] / 2 + 1 + opts[:, 2] / 2; n12 = opts[:, 1] / 2
    p, q, s = n11 - a, n22 - b, n12 - c
    lam = (p + q) / 2 - np.sqrt(((p - q) / 2) ** 2 + s * s)
    j = lam.argmax()
    if lam[j] > bestm: best = ("circle", (opts[j, 0], opts[j, 1], opts[j, 2], 0.0))
    return best
nx, ny = int(sys.argv[1]), int(sys.argv[2]); dH = float(sys.argv[3]) if len(sys.argv) > 3 else 0.002
H = 0.7072
assign = None
hist = []
prevC, prevH = None, None
for it in range(200):
    if assign is None:
        cone_of = lambda x, y, HH: ("circle", (1.0, 0.0, 1.0, 0.0))
    else:
        cone_of = assign
    st, Cv, tris = solve(nx, ny, H, cone_of)
    ok = st in ("optimal", "optimal_inaccurate")
    hist.append((H, st)); print("H=%.4f %s" % (H, st), flush=True)
    if not ok:
        break
    prevC, prevH = Cv, H
    # new assignment from this solution, mapped to the next H by scaling eta
    Hn = H - dH
    tri_c = np.array([np.mean(t, 0) for t in tris]); hes = np.array([(2 * c[3], 2 * c[5], c[4]) for c in Cv])
    def make(tri_c, hes, Hold):
        def f(x, y, HH):
            yy = y * Hold / HH
            j = np.argmin((tri_c[:, 0] - x) ** 2 + (tri_c[:, 1] - yy) ** 2)
            return best_cone(*hes[j])
        return f
    assign = make(tri_c, hes, H)
    H = Hn
print("last feasible H = %s" % prevH)
np.save("cont_%d_%d.npy" % (nx, ny), prevC if prevC is not None else np.zeros(1))
json.dump(dict(nx=nx, ny=ny, dH=dH, hist=hist, H=prevH), open("cont_%d_%d.json" % (nx, ny), "w"))
