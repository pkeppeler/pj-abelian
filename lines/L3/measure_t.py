"""Measure per-Farey-interval shape parameter t (and test the cross law, sum law, and the
'separation' law of the constant-tau baseline) directly from fitted seam data.
Uses only gradients/values at seam points (no integral of S), so it is independent of any closure."""
import json, numpy as np, sys
from fractions import Fraction as Fr
ROOT = "/home/user/pj-abelian/legacy/"
TAU = 1.714805916675  # real root of 2t^3 - t^2 - 3t - 2
def load(which):
    d = {}
    if which == "7200":
        for x in json.load(open(ROOT + "agentA/ford_all_7200.json")):
            d[Fr(x["p"], x["q"])] = (np.array(x["S"]), np.array(x["v"]), x["u"])
    else:
        for c, S, v, u in json.load(open(ROOT + "data/ford_seam.json")):
            d[Fr(c).limit_denominator(20)] = (np.array(S), np.array(v), u)
    out = {}
    for c, (S, v, u) in d.items():
        H = np.array([[1, float(c)], [float(c), 1.]])
        w = v - H @ S; rho = u - v @ S + 0.5 * S @ H @ S
        out[c] = (S, w, rho)
    return out
def farey_pairs(keys):
    ks = sorted(keys); pairs = []
    for i, a in enumerate(ks):
        for b in ks[i+1:]:
            if b.numerator*a.denominator - a.numerator*b.denominator == 1: pairs.append((a, b))
    return pairs
def analyse(d, a, b):
    Sa, wa, ra = d[a]; Sb, wb, rb = d[b]; D = float(b - a); ka, kb = a.denominator, b.denominator; r = kb/ka
    m = np.array([(wa - wb)[1], (wa - wb)[0]]) / D          # mean of S on [a,b] (xi, eta)
    cov = (rb - ra)/D - m[0]*m[1]                           # Cov(S_xi, S_eta) on [a,b]
    lawx = (kb**2*(m[0]-Sa[0])**2 - ka**2*(m[0]-Sb[0])**2 - 2*ka*kb*cov)
    lawy = (kb**2*(m[1]-Sa[1])**2 - ka**2*(m[1]-Sb[1])**2 - 2*ka*kb*cov)
    X = lambda s: s[0]+s[1]; Y = lambda s: s[0]-s[1]
    thX = (X(m)-X(Sa))/(X(Sb)-X(Sa)); thY = (Y(m)-Y(Sa))/(Y(Sb)-Y(Sa))
    tX = r*thX/(1-thX); tY = (1-thY)/(r*thY)
    scale = ka*kb*np.abs(Sb-Sa).max()**2
    return dict(a=str(a), b=str(b), r=r, thX=thX, thY=thY, tX=tX, tY=tY, lawx=lawx/scale, lawy=lawy/scale,
                dX=X(Sb)-X(Sa), dY=Y(Sb)-Y(Sa))
if __name__ == "__main__":
    for which in ("4800", "7200"):
        d = load(which); P = farey_pairs(d.keys())
        print(f"\n== data {which}: {len(d)} points, {len(P)} Farey pairs.  tau(const) = {TAU:.6f}")
        print("   [a, b]        r     thetaX  thetaY    tX       tY     lawxi/scale lawEta/scale   dX      dY")
        rows = []
        for a, b in P:
            z = analyse(d, a, b); rows.append(z)
            print(f"  [{z['a']:>6},{z['b']:>6}] {z['r']:5.2f}  {z['thX']:.4f}  {z['thY']:.4f}  {z['tX']:7.4f}  {z['tY']:7.4f}   {z['lawx']:+.1e}    {z['lawy']:+.1e}   {z['dX']:.4f} {z['dY']:.4f}")
        json.dump(rows, open(f"measured_t_{which}.json", "w"), indent=0)
