"""Baseline (shoot.py, unchanged logic) predictions at integer c vs exact-fit data: S, int S (= -J w), int S_xi S_eta (= rho)."""
import json, numpy as np, warnings; warnings.filterwarnings("ignore")
from fractions import Fraction as Fr
from scipy.optimize import brentq, fsolve
import baseline as B
from test3 import load
tau = B.TAU; thX, thY = tau/(1+tau), 1/(1+tau); v = (tau**2-1)/(2*(1+tau)**2); qX, qY = v+thX**2, v+thY**2
a1 = lambda l: l + thX*(1-l); a2 = lambda l: l*l + 2*l*thX*(1-l) + qX*(1-l)**2
lam = brentq(lambda l: a2(l)/(1-l*l) - 0.5*(a1(l)**2/(1-l)**2 - 1), 0.2, 0.9, xtol=1e-15)
mu = brentq(lambda m: (m + thY*(1-m)) - (1-lam)*(1-m)/a1(lam), 1e-9, 0.999, xtol=1e-15)
def unit(xa, xb, ya, yb):
    dX, dY = xb-xa, yb-ya
    return (xa+thX*dX, ya+thY*dY, xa*xa+2*xa*thX*dX+qX*dX*dX, ya*ya+2*ya*thY*dY+qY*dY*dY)
def climb(eps, N=40):
    X, Y = lam**N, eps*mu**N
    IX = X*a1(lam)/(1-lam); IY = Y*(mu+thY*(1-mu))/(1-mu)
    IX2 = X*X*a2(lam)/(1-lam*lam); IY2 = Y*Y*(mu*mu+2*mu*thY*(1-mu)+qY*(1-mu)**2)/(1-mu*mu)
    hist = [(X, Y, IX, IY, IX2, IY2)]
    for n in range(N-1, -1, -1):
        def walls(z):
            x, y = z; i = unit(X, x, Y, y); ix, iy, ix2, iy2 = IX+i[0], IY+i[1], IX2+i[2], IY2+i[3]
            return [(ix*iy-x*y)/X**2, (0.25*(ix2-iy2)-0.5*((ix+iy)**2/4-((x+y)/2)**2))/X**2]
        x, y = fsolve(walls, [X/lam, Y/mu], xtol=1e-15)
        i = unit(X, x, Y, y); IX += i[0]; IY += i[1]; IX2 += i[2]; IY2 += i[3]; X, Y = x, y; hist.append((X, Y, IX, IY, IX2, IY2))
    return hist[::-1]
cen = lambda e: (lambda h: (h[0][2]-h[0][3])/(h[0][0]+h[0][1]) - 1)(climb(e))
e = brentq(cen, 0.01, 1.0, xtol=1e-14); H = climb(e); s = 1/(H[0][0]+H[0][1])
D = {W: load(f"data/seam_W{W}.json") for W in (2880, 4800, 7200)}
print(f"baseline beta {(H[0][0]-H[0][1])*s/2:.6f}")
print(" c  quantity          baseline    W=2880     W=4800     W=7200")
for n in range(3):
    X, Y, IX, IY, IX2, IY2 = H[n]
    pred = dict(S_xi=(X+Y)/2*s, S_eta=(X-Y)/2*s, I_xi=(IX+IY)/2*s, I_eta=(IX-IY)/2*s, rho=0.25*(IX2-IY2)*s*s)
    for k, p in pred.items():
        vals = []
        for W in (2880, 4800, 7200):
            d = D[W][Fr(-n)]; m = dict(S_xi=d["S"][0], S_eta=d["S"][1], I_xi=-d["w"][1], I_eta=-d["w"][0], rho=d["rho"])
            vals.append(m[k])
        print(f" {-n:2d} {k:8s}  {p:10.6f}  " + "  ".join(f"{x:9.6f}" for x in vals) + f"   diff(7200) {vals[-1]-p:+.6f}")
