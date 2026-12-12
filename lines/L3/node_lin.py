"""Linearise the EXACT per-node split system around the constant-tau solution.
Exact system per Farey node (derived in NOTES.md):  e1X = 0, e1Y = 0, e2X - rho^2 e2Y = 0
(e1 = mean additivity, e2 = second-moment additivity with the per-coordinate laws, as in legacy recur.py;
rho = dY/dX of the parent interval). The baseline additionally imposes e2X = 0 and e2Y = 0 separately.
Upward relation: dt_parent = lam*dt_L + mu*dt_R. Bounded perturbations other than 0 exist only if
|lam|+|mu| >= 1 somewhere along paths."""
import numpy as np
from scipy.optimize import brentq
TAU = np.real([z for z in np.roots([2, -1, -3, -2]) if abs(z.imag) < 1e-12][0])
def th(r, t, s):
    if s > 0: T = t/(t+r); v = r*(t*t-1)/(2*(t+r)**2)
    else:     T = 1/(1+r*t); v = r*(t*t-1)/(2*(1+r*t)**2)
    return T, v + T**2
def split(r, t, sig, tL, tR, s):
    rL, rR = 1+r, r/(1+r); wL, wR = r/(1+r), 1/(1+r)
    T, Q = th(r, t, s); TL, QL = th(rL, tL, s); TR, QR = th(rR, tR, s)
    e1 = wL*sig*TL + wR*(sig + (1-sig)*TR) - T
    e2 = wL*sig**2*QL + wR*(sig**2 + 2*sig*(1-sig)*TR + (1-sig)**2*QR) - Q
    return e1, e2
def sigB(r, s):
    t = TAU
    return t*t*(r+t+1)/((r+t)*(t*t+t+1)) if s > 0 else (r*t+t+1)/((r*t+1)*(t*t+t+1))
def resid(z, r, rho):
    t, tL, tR, sx, sy = z
    e1x, e2x = split(r, t, sx, tL, tR, 1); e1y, e2y = split(r, t, sy, tL, tR, -1)
    return np.array([e1x, e1y, e2x - rho**2*e2y]), np.array([e2x, e2y])
def lin(r, rho, h=1e-7):
    z0 = np.array([TAU, TAU, TAU, sigB(r, 1), sigB(r, -1)])
    J = np.zeros((3, 5))
    for i in range(5):
        e = np.zeros(5); e[i] = h
        J[:, i] = (resid(z0+e, r, rho)[0] - resid(z0-e, r, rho)[0])/(2*h)
    # eliminate sigma (cols 3,4) using rows 0,1 ; then row 2 gives a*dt + b*dtL + c*dtR = 0
    A = J[:2, 3:]; B = J[:2, :3]
    dsig = -np.linalg.solve(A, B)          # dsig = dsig @ (dt,dtL,dtR)
    row = J[2, :3] + J[2, 3:] @ dsig
    return -row[1]/row[0], -row[2]/row[0], np.abs(resid(z0, r, rho)[0]).max()
if __name__ == "__main__":
    print(f"tau = {TAU:.15f}  (real root of 2t^3 - t^2 - 3t - 2)")
    print("   r     rho    lam       mu     |lam|+|mu|   (base residual)")
    for r in (0.1, 0.25, 0.5, 1, 2, 4, 10):
        for rho in (0.0, 0.3, 0.7, 1.0, 1.5, 3.0):
            lam, mu, res = lin(r, rho)
            print(f"  {r:5.2f}  {rho:4.1f}  {lam:+.4f}  {mu:+.4f}   {abs(lam)+abs(mu):.4f}   {res:.1e}")
