"""Decompose theta_X on [-1,0] into ingredients per W; I_X/X at integers vs tau; thin-interval thetas (spans 20-85 cells)."""
import json, numpy as np
from fractions import Fraction as Fr
import baseline as B
from test3 import load, interval, X, Y, neighbours
T = B.TAU; Ws = [2400, 2880, 4800, 7200]
D = {W: load(f"data/seam_W{W}.json") for W in Ws}
print(f"model: X(0) = {(T+1)/(T*T+1):.6f} theta_X = {T/(1+T):.6f} I_X/X = tau = {T:.6f}; mean X model 0.56687")
print(" W     X(-1)     X(0)      m_X       theta_X  theta_Y  I_X/X(0)  I_X/X(-1)  I_Y/Y(0) I_Y/Y(-1) (m_X-0.56687)(W+1)  S_eta(0)")
for W in Ws:
    d = D[W]; a, b = d[Fr(-1)], d[Fr(0)]; m, C = interval(d, Fr(-1), Fr(0))
    Xa, Xb = X(a["S"]), X(b["S"]); Ya, Yb = Y(a["S"]), Y(b["S"])
    I = lambda e: np.array([-e["w"][1], -e["w"][0]])   # (int S_xi, int S_eta)
    IXa, IXb = X(I(a)), X(I(b)); IYa, IYb = Y(I(a)), Y(I(b))
    thX = (X(m)-Xa)/(Xb-Xa); thY = (Y(m)-Ya)/(Yb-Ya)
    print(f" {W}  {Xa:.6f}  {Xb:.6f}  {X(m):.6f}  {thX:.5f}  {thY:.5f}  {IXb/Xb:.5f}  {IXa/Xa:.5f}   {IYb/Yb:.5f}  {IYa/Ya:.5f}   {(X(m)-0.56687)*(W+1):+.2f}   {b['S'][1]:.6f}")
print("\nThin intervals at 7200 (span of the coordinate 20-85 cells): theta at 4800 / 7200 vs model")
L = 7201
for a, b in sorted(neighbours(sorted(D[7200])), key=lambda t: t[0]):
    for name, f, s in (("X", X, 1), ("Y", Y, -1)):
        d = D[7200]; span = abs(f(d[b]["S"]-d[a]["S"]))*L
        if not 20 <= span <= 85: continue
        r = b.denominator/a.denominator; vals = []
        for W in (4800, 7200):
            dd = D[W]
            if a in dd and b in dd:
                m, _ = interval(dd, a, b); vals.append((f(m)-f(dd[a]["S"]))/f(dd[b]["S"]-dd[a]["S"]))
            else: vals.append(np.nan)
        print(f"  [{str(a):>6},{str(b):>6}] {name} span {span:5.1f} cells: theta {vals[0]:+.3f} / {vals[1]:+.3f}   model {B.theta(r, s):.3f}")
