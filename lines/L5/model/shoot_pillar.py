"""Baseline constant-tau seam model (legacy/agentB_unfinished/shoot.py, unchanged numerics) run in the PILLAR
regime: centre data int S_eta(0) = 1/2, int S_xi(0) = rho/2, S(0) free (= pillar corner).
x = S_xi + S_eta, y = S_xi - S_eta (model's X, Y). Family parameter eps = antisymmetric corner amplitude.
Outputs rho(eps), pillar corner, x0 := (xiL + etaT)/(1 + rho), the wall law residual, and the death point."""
import sys, os, warnings
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import brentq, fsolve
from recur import split_eqs
warnings.filterwarnings("ignore")
def resid(r, tau, s):
    sig = brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1 - 1e-12)
    return split_eqs(r, tau, sig, tau, tau, s)[1]
tau = brentq(lambda T: resid(1.0, T, 1), 1.5, 1.72, xtol=1e-15)
thX, thY = tau / (1 + tau), 1 / (1 + tau); v = (tau ** 2 - 1) / (2 * (1 + tau) ** 2); qX, qY = v + thX ** 2, v + thY ** 2
a1 = lambda l: l + thX * (1 - l); a2 = lambda l: l * l + 2 * l * thX * (1 - l) + qX * (1 - l) ** 2
lam = brentq(lambda l: a2(l) / (1 - l * l) - 0.5 * (a1(l) ** 2 / (1 - l) ** 2 - 1), 0.2, 0.9, xtol=1e-15)
mu = brentq(lambda m: (m + thY * (1 - m)) - (1 - lam) * (1 - m) / a1(lam), 1e-9, 0.999, xtol=1e-15)
def unit(xa, xb, ya, yb):
    dX, dY = xb - xa, yb - ya
    return (xa + thX * dX, ya + thY * dY, xa * xa + 2 * xa * thX * dX + qX * dX * dX, ya * ya + 2 * ya * thY * dY + qY * dY * dY)
def climb(eps, N=40):
    X, Y = lam ** N, eps * mu ** N
    IX = X * a1(lam) / (1 - lam); IY = Y * (mu + thY * (1 - mu)) / (1 - mu)
    IX2 = X * X * a2(lam) / (1 - lam * lam); bY2 = (mu * mu + 2 * mu * thY * (1 - mu) + qY * (1 - mu) ** 2) / (1 - mu * mu); IY2 = Y * Y * bY2
    for n in range(N - 1, -1, -1):
        def walls(z):
            x, y = z; i = unit(X, x, Y, y)
            ix, iy, ix2, iy2 = IX + i[0], IY + i[1], IX2 + i[2], IY2 + i[3]
            R = 0.25 * (ix2 - iy2); Ixi, Sxi = (ix + iy) / 2, (x + y) / 2
            return [(ix * iy - x * y) / X ** 2, (R - 0.5 * (Ixi ** 2 - Sxi ** 2)) / X ** 2]
        x, y = fsolve(walls, [X / lam, Y / mu if Y != 0 else 0], xtol=1e-15)
        i = unit(X, x, Y, y); IX += i[0]; IY += i[1]; IX2 += i[2]; IY2 += i[3]; X, Y = x, y
    return X, Y, IX, IY
def pillar(eps):
    X, Y, IX, IY = climb(eps)
    s = 1 / (IX - IY)                    # int S_eta(0) = (IX - IY)/2 * s = 1/2
    rho = (IX + IY) / (IX - IY)          # int S_xi(0) = rho/2
    xiL, etaT = (X + Y) / 2 * s, (X - Y) / 2 * s
    return rho, xiL, etaT
print(f"tau {tau:.12f} lambda {lam:.10f} mu {mu:.10f}")
rows = []
for eps in [0.0, 0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]:
    rho, xiL, etaT = pillar(eps)
    x0 = (xiL + etaT) / (1 + rho)
    wall = xiL ** 2 + 0.25 - etaT ** 2 - rho ** 2 / 4
    rows.append((eps, rho, xiL, etaT, x0))
    print(f"eps {eps:.3f} rho {rho:.6f} xiL {xiL:.6f} etaT {etaT:.6f}  x0 {x0:.7f}  wall {wall:+.1e}")
# death: xiL = 1/2
e_d = brentq(lambda e: pillar(e)[1] - 0.5, 0.01, 1.0, xtol=1e-14)
rho_d, xiL_d, etaT_d = pillar(e_d)
x00 = rows[0][4]
print(f"death eps {e_d:.8f}: rho* {rho_d:.8f}, etaT* {etaT_d:.8f}, 2 sqrt(1/2-etaT^2) {2*np.sqrt(0.5-etaT_d**2):.8f}")
print(f"linear-law prediction from model x0(rho=1)={x00:.7f}: rho* {(1+4*x00-4*x00**2)/(1+4*x00**2):.8f}")
