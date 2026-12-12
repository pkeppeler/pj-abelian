"""Predicted seam S(c) on [-1, 0] (and below by self-similarity) from the exact corner solution, vs measured Farey points.
X profile: mediant rule sigma_X(r) = tau^2 (r+tau+1) / ((r+tau)(tau^2+tau+1)) on interval [a,b], r = k_b/k_a,
Y profile: mirror, sigma_Y(r) = 1 - sigma_X(1/r). Endpoints: X(0)=X0, Y(0)=Y0, X(-1)=lam X0, Y(-1)=mu Y0."""
import json, numpy as np
from fractions import Fraction as Fr
from consts import TAU, LAM, MU, X0, Y0
sX = lambda r: TAU**2 * (r + TAU + 1) / ((r + TAU) * (TAU**2 + TAU + 1))
sY = lambda r: 1 - sX(1 / r)

def seam(depth=14):
    """dict Fraction c in [-1,0] -> (X, Y), by Stern-Brocot subdivision."""
    vals = {Fr(-1): (LAM * X0, MU * Y0), Fr(0): (X0, Y0)}
    stack = [(Fr(-1), Fr(0), 0)]
    while stack:
        a, b, d = stack.pop()
        if d >= depth: continue
        ka, kb = a.denominator, b.denominator
        m = Fr(a.numerator + b.numerator, ka + kb); r = kb / ka
        Xa, Ya = vals[a]; Xb, Yb = vals[b]
        vals[m] = (Xa + sX(r) * (Xb - Xa), Ya + sY(r) * (Yb - Ya))
        stack += [(a, m, d + 1), (m, b, d + 1)]
    return vals

def S_at(c, vals):
    """S at any rational c <= 0 via self-similarity X(c-1) = lam X(c), Y(c-1) = mu Y(c)."""
    k = 0
    while c < -1: c += 1; k += 1
    X, Y = vals[c]; X *= LAM**k; Y *= MU**k
    return np.array([(X + Y) / 2, (X - Y) / 2])

if __name__ == "__main__":
    vals = seam()
    for fn in ("../../legacy/agentA/ford_all_7200.json", "../../legacy/agentA/ford8_4800.json"):
        F = json.load(open(fn)); print(fn, len(F), "points")
        dev = []
        for row in sorted(F, key=lambda r: -r["c"]):
            c = Fr(row["c"]).limit_denominator(64)
            try: Sp = S_at(c, vals)
            except KeyError: continue
            Sm = np.array(row["S"]); dv = Sm - Sp; dev.append((float(c), *dv))
            print(f"  c={str(c):>7}  meas ({Sm[0]:.5f},{Sm[1]:.5f})  pred ({Sp[0]:.5f},{Sp[1]:.5f})  diff ({dv[0]:+.5f},{dv[1]:+.5f})  gap {row.get('gap',0):+.1e} cells {row.get('cells')}")
        dev = np.array(dev); print(f"  max |diff| {np.abs(dev[:,1:]).max():.5f}, rms {np.sqrt((dev[:,1:]**2).mean()):.5f}")
