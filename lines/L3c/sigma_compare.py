"""Task 1 comparison: prescribed universal mediant rules vs the exact law-consistent one.
For a prescribed sigma(r) the moments follow from the (contracting) moment recursion; report the law residual
E(r) = r A1^2 - (1-A1)^2/r - 2(A2 - A1^2) and the lambda the wall law would give from the r=1 moments."""
import numpy as np
from tree_solve import cw_level, lam_from
from consts import TAU, LAM
def moments(sig, D=22):
    lv = cw_level(D); A1 = np.full_like(lv[D], 0.5); A2 = np.full_like(lv[D], 1 / 3)
    for d in range(D - 1, -1, -1):
        r = lv[d]; s = sig(r); w1, w2 = r / (1 + r), 1 / (1 + r)
        L1, R1, L2, R2 = A1[0::2], A1[1::2], A2[0::2], A2[1::2]
        A1 = w1 * s * L1 + w2 * (s + (1 - s) * R1)
        A2 = w1 * s**2 * L2 + w2 * (s**2 + 2 * s * (1 - s) * R1 + (1 - s)**2 * R2)
        if d == 3: keep = (r.copy(), A1.copy(), A2.copy())
    return A1[0], A2[0], keep
exact = lambda r: TAU**2 * (r + TAU + 1) / ((r + TAU) * (TAU**2 + TAU + 1))
rules = {"sigma = 1/2 (Minkowski)": lambda r: 0.5 + 0 * r, "sigma = 1/(1+r)": lambda r: 1 / (1 + r),
         "sigma = r/(1+r)": lambda r: r / (1 + r), "exact tau rule": exact}
for name, sg in rules.items():
    a1, a2, (r, A1, A2) = moments(sg)
    E = r * A1**2 - (1 - A1)**2 / r - 2 * (A2 - A1**2)
    E1 = a1**2 - (1 - a1)**2 - 2 * (a2 - a1**2)
    try: lam = lam_from(a1, a2)
    except Exception: lam = float("nan")
    print(f"{name:26s} A1(1)={a1:.6f} A2(1)={a2:.6f} law residual r=1: {E1:+.2e}, max over depth-3 nodes {np.abs(E).max():.2e}; wall lambda {lam:.6f} (exact {LAM:.6f})")
print("exact sigma(r) samples:", {x: round(exact(x), 6) for x in (0.25, 0.5, 1, 2, 4)})
