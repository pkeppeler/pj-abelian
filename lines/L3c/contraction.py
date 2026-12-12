"""Local uniqueness bound for the symmetric corner equation.
On the law manifold a node with ratio r is described by one number t (A1 = t/(t+r), Var = r(t^2-1)/(2(t+r)^2)).
Node map: t_parent = F(r; t_L, t_R) (solve the law for sigma given the children, compute A1, convert back).
At the fixed point t = tau everywhere. Sufficient for local uniqueness (sup-norm contraction):
k(r) = |dF/dt_L| + |dF/dt_R| < 1 for all r. Also checks a finite-size (nonlinear) ball."""
import numpy as np
from tree_solve import node
from consts import TAU
def mom(r, t):
    th = t / (t + r); v = r * (t * t - 1) / (2 * (t + r)**2); return th, v + th**2
def F(r, tL, tR):
    L1, L2 = mom(1 + r, tL); R1, R2 = mom(r / (1 + r), tR)
    s, A1, A2, nb, nn = node(np.atleast_1d(r), np.atleast_1d(L1), np.atleast_1d(L2), np.atleast_1d(R1), np.atleast_1d(R2))
    return r * A1 / (1 - A1)
r = np.exp(np.linspace(np.log(1e-4), np.log(1e4), 4001)); h = 1e-6
dL = (F(r, TAU + h, TAU) - F(r, TAU - h, TAU)) / (2 * h); dR = (F(r, TAU, TAU + h) - F(r, TAU, TAU - h)) / (2 * h)
k = np.abs(dL) + np.abs(dR)
print(f"fixed point check max|F - tau| = {np.abs(F(r, TAU, TAU) - TAU).max():.1e}")
print(f"k(r) = |dF/dtL| + |dF/dtR|: max {k.max():.4f} at r = {r[k.argmax()]:.3g}; min {k.min():.4f}; k(1) = {k[2000]:.4f} (dL {dL[2000]:.4f}, dR {dR[2000]:.4f})")
for rr in (1e-4, 1e-2, 0.1, 1, 10, 1e2, 1e4):
    i = np.argmin(abs(r - rr)); print(f"   r={rr:g}: dF/dtL={dL[i]:+.4f} dF/dtR={dR[i]:+.4f}")
# nonlinear: worst one-step expansion over a ball |t - tau| <= eps
for eps in (0.05, 0.2, 0.5):
    worst = 0
    for a in np.linspace(-eps, eps, 9):
        for b in np.linspace(-eps, eps, 9):
            if a == 0 and b == 0: continue
            out = np.abs(F(r, TAU + a, TAU + b) - TAU)
            worst = max(worst, np.nanmax(out) / max(abs(a), abs(b)))
    print(f"ball radius {eps}: max |F - tau| / max(|dtL|,|dtR|) = {worst:.4f}")

# global test over the whole admissible range t >= 1 (Var >= 0): sup |F - tau| / max(|tL - tau|, |tR - tau|)
grid = np.concatenate([np.linspace(1.0, 4.0, 31), [5, 7, 10, 20, 50, 100]])
worst, arg = 0, None; img = []
for a in grid:
    for b in grid:
        if a == TAU and b == TAU: continue
        out = F(r, a, b); img.append((np.nanmin(out), np.nanmax(out)))
        if np.isnan(out).any(): print("no admissible sigma at", a, b); continue
        q = np.max(np.abs(out - TAU)) / max(abs(a - TAU), abs(b - TAU))
        if q > worst: worst, arg = q, (a, b)
img = np.array(img)
print(f"global t in [1,100]: worst ratio {worst:.4f} at (tL,tR)={arg}; image of F ranges over [{img[:,0].min():.4f}, {img[:,1].max():.4f}]")
