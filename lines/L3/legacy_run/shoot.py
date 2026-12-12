import sys, json; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from scipy.optimize import brentq, fsolve
from recur import split_eqs
def resid(r, tau, s):
    sig = brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1-1e-12)
    return split_eqs(r, tau, sig, tau, tau, s)[1]
tau = brentq(lambda T: resid(1.0, T, 1), 1.5, 1.72, xtol=1e-15)
thX, thY = tau/(1+tau), 1/(1+tau); v = (tau**2-1)/(2*(1+tau)**2); qX, qY = v + thX**2, v + thY**2
a1 = lambda l: l + thX*(1-l); a2 = lambda l: l*l + 2*l*thX*(1-l) + qX*(1-l)**2
lam = brentq(lambda l: a2(l)/(1-l*l) - 0.5*(a1(l)**2/(1-l)**2 - 1), 0.2, 0.9, xtol=1e-15)
mu = brentq(lambda m: (m + thY*(1-m)) - (1-lam)*(1-m)/a1(lam), 1e-9, 0.999, xtol=1e-15)
print(f"tau {tau:.12f}  lambda {lam:.10f}  mu (Y-mode ratio) {mu:.10f}")
def unit(xa, xb, ya, yb):   # moments over a unit interval from left values (deeper, a) to right values (b)
    dX, dY = xb - xa, yb - ya
    return (xa + thX*dX, ya + thY*dY, xa*xa + 2*xa*thX*dX + qX*dX*dX, ya*ya + 2*ya*thY*dY + qY*dY*dY)
def climb(eps, N=40):
    X, Y = lam**N, eps*mu**N
    IX = X*a1(lam)/(1-lam)*1.0; IY = Y*(mu + thY*(1-mu))/(1-mu)
    IX2 = X*X*a2(lam)/(1-lam*lam); bY2 = (mu*mu + 2*mu*thY*(1-mu) + qY*(1-mu)**2)/(1-mu*mu); IY2 = Y*Y*bY2
    hist = [(X, Y)]
    for n in range(N-1, -1, -1):
        def walls(z):
            x, y = z; i = unit(X, x, Y, y)
            ix, iy, ix2, iy2 = IX + i[0], IY + i[1], IX2 + i[2], IY2 + i[3]
            R = 0.25*(ix2 - iy2); Ixi, Sxi = (ix + iy)/2, (x + y)/2
            return [(ix*iy - x*y)/X**2, (R - 0.5*(Ixi**2 - Sxi**2))/X**2]
        x, y = fsolve(walls, [X/lam, Y/mu if Y != 0 else 0], xtol=1e-15)
        i = unit(X, x, Y, y); IX += i[0]; IY += i[1]; IX2 += i[2]; IY2 += i[3]; X, Y = x, y; hist.append((X, Y))
    return X, Y, IX, IY, IX2, IY2, hist[::-1]
def center(eps):
    X, Y, IX, IY, *_ = climb(eps); return (IX - IY)/(X + Y) - 1
for e in (0.0, 1e-6, 1e-4, 1e-2, 1.0, 1e2, 1e4, 1e6):
    try: print(f"eps {e:g}: center residual {center(e):+.6f}")
    except Exception as ex: print(e, ex)
import warnings; warnings.filterwarnings("ignore")
lo, hi = 0.01, 1.0
for it in range(200):
    mid = np.sqrt(lo*hi) if it < 60 else 0.5*(lo+hi)
    if center(mid) > 0: lo = mid
    else: hi = mid
eps = 0.5*(lo+hi)
X0, Y0, IX, IY, IX2, IY2, hist = climb(eps)
s = 1/(X0 + Y0)
beta = (X0 - Y0)*s/2
print(f"\neps* = {eps:.12f}   center residual {center(eps):+.2e}")
print(f"beta = {beta:.10f}    h = I_xi(0) = {(IX+IY)*s/2:.10f}   h^2+beta^2 = {((IX+IY)*s/2)**2+beta**2:.12f}")
print(f"switch ratio 2*sqrt(1/2 - beta^2) = {2*np.sqrt(0.5-beta**2):.10f}   (measured 1.3629 +/- 0.0001, beta 0.1886)")
F = sorted(json.load(open("/home/user/pj-abelian/legacy/data/ford_seam.json")), key=lambda t: t[0])
meas = {round(c, 6): np.array(S) for c, S, v, u in F}
for n in range(3):
    x, y = hist[n]; S = np.array([(x+y)/2, (x-y)/2])*s
    print(f"  S({-n}) predicted {S.round(5)}   measured {np.round(meas[float(-n)], 5)}")
# check walls residual along the climb
