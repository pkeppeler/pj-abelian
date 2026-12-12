"""Coupled (finite asymmetry) uniqueness test on the unit interval [-1, 0].
Per Farey interval: normalised X moments (A1, A2), Y moments (B1, B2), rho = dY/dX over the interval (top-down),
unknowns sigma_X = s, sigma_Y = u. Exact laws (NOTES sec. 2):
  (D) r^2 A1 B1 = (1 - A1)(1 - B1)
  (S) [r A1^2 - (1-A1)^2/r - 2 VarA] + rho^2 [r B1^2 - (1-B1)^2/r + 2 VarB] = 0
The decoupled tau-solution satisfies both for any rho. Test: perturbed leaf closures for X and Y at depth D,
bottom-up 2x2 Newton per node, rho re-assigned top-down, iterate. Does the root return to the decoupled solution?"""
import numpy as np
from tree_solve import cw_level
from consts import TAU, LAM, MU, X0, Y0
sXe = lambda r: TAU**2 * (r + TAU + 1) / ((r + TAU) * (TAU**2 + TAU + 1))
sYe = lambda r: 1 - sXe(1 / r)
def combine(r, s, L1, L2, R1, R2):
    w1, w2 = r / (1 + r), 1 / (1 + r)
    return (w1 * s * L1 + w2 * (s + (1 - s) * R1),
            w1 * s**2 * L2 + w2 * (s**2 + 2 * s * (1 - s) * R1 + (1 - s)**2 * R2))
def resid(r, rho, s, u, X, Y):
    A1, A2 = combine(r, s, *X); B1, B2 = combine(r, u, *Y)
    f1 = r**2 * A1 * B1 - (1 - A1) * (1 - B1)
    f2 = (r * A1**2 - (1 - A1)**2 / r - 2 * (A2 - A1**2)) + rho**2 * (r * B1**2 - (1 - B1)**2 / r + 2 * (B2 - B1**2))
    return f1, f2, (A1, A2), (B1, B2)
def solve(D, leafX, leafY, rho0, iters=8):
    lv = cw_level(D)
    S = [sXe(l) for l in lv[:D]]; Uu = [sYe(l) for l in lv[:D]]
    for it in range(iters):
        rho = [np.array([rho0])]
        for d in range(D - 1):
            rr, s, u = rho[d], S[d], Uu[d]
            rho.append(np.stack([rr * u / s, rr * (1 - u) / (1 - s)], 1).ravel())
        X = leafX(lv[D]); Y = leafY(lv[D])
        for d in range(D - 1, -1, -1):
            r = lv[d]; Xc = (X[0][0::2], X[1][0::2], X[0][1::2], X[1][1::2]); Yc = (Y[0][0::2], Y[1][0::2], Y[0][1::2], Y[1][1::2])
            s, u = S[d].copy(), Uu[d].copy()
            for k in range(30):
                f1, f2, _, _ = resid(r, rho[d], s, u, Xc, Yc); h = 1e-7
                a1, a2, _, _ = resid(r, rho[d], s + h, u, Xc, Yc); b1, b2, _, _ = resid(r, rho[d], s, u + h, Xc, Yc)
                J11, J21, J12, J22 = (a1 - f1) / h, (a2 - f2) / h, (b1 - f1) / h, (b2 - f2) / h
                det = J11 * J22 - J12 * J21
                ds = (J22 * f1 - J12 * f2) / det; du = (-J21 * f1 + J11 * f2) / det
                s, u = np.clip(s - ds, 1e-6, 1 - 1e-6), np.clip(u - du, 1e-6, 1 - 1e-6)
                if max(abs(ds).max(), abs(du).max()) < 1e-14: break
            S[d], Uu[d] = s, u
            _, _, X, Y = resid(r, rho[d], s, u, Xc, Yc)
    f1, f2, X, Y = resid(lv[0], rho[0], S[0], Uu[0], Xc, Yc)
    return S[0][0], Uu[0][0], X, Y, max(abs(f1).max(), abs(f2).max())
def fam(t, mirror=False):
    def f(r):
        if mirror: th = 1 / (1 + r * t); v = r * (t * t - 1) / (2 * (1 + r * t)**2)
        else: th = t / (t + r); v = r * (t * t - 1) / (2 * (t + r)**2)
        return th, v + th**2
    return f
lin = lambda r: (np.full_like(r, 0.5), np.full_like(r, 1 / 3))
rho0 = (1 - MU) * Y0 / ((1 - LAM) * X0)
print(f"rho on [-1,0] = {rho0:.4f}; exact sigma_X(1) = {sXe(1.0):.10f}, sigma_Y(1) = {sYe(1.0):.10f}")
for D in (6, 10, 14):
    for name, lx, ly in (("linear/linear", lin, lin), ("tau 1.3 / mirror 2.5", fam(1.3), fam(2.5, True)),
                         ("tau 2.5 / mirror 1.3", fam(2.5), fam(1.3, True)), ("X ok / Y linear", fam(TAU), lin)):
        for rr in (rho0, 3.0):
            s, u, X, Y, res = solve(D, lx, ly, rr)
            print(f" D={D:2d} rho0={rr:.3f} {name:22s}: sigma_X(1)-exact {s - sXe(1.0):+.2e}  sigma_Y(1)-exact {u - sYe(1.0):+.2e}  resid {res:.1e}")
