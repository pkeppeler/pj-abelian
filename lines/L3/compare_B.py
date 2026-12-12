"""Compare the constant-tau model's seam points with measured seam points at W=4800 and W=7200."""
import json, numpy as np, warnings; warnings.filterwarnings("ignore")
from fractions import Fraction as Fr
import sys; sys.path.insert(0, "legacy_run")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import shoot as sh
from node_lin import sigB
from scipy.optimize import brentq
e = brentq(lambda e: (lambda X, Y, IX, IY, *_: (IX - IY)/(X + Y) - 1)(*sh.climb(e, 40)), 0.01, 1.0, xtol=1e-15)
X0, Y0, IX, IY, IX2, IY2, hist = sh.climb(e, 40); s = 1/(X0+Y0)
XY = {Fr(-n): (hist[n][0]*s, hist[n][1]*s) for n in range(8)}
def fill(a, b, depth):
    if depth == 0: return
    mu = Fr(a.numerator + b.numerator, a.denominator + b.denominator); r = b.denominator/a.denominator
    (xa, ya), (xb, yb) = XY[a], XY[b]
    XY[mu] = (xa + sigB(r, 1)*(xb - xa), ya + sigB(r, -1)*(yb - ya)); fill(a, mu, depth-1); fill(mu, b, depth-1)
for n in range(3): fill(Fr(-n-1), Fr(-n), 12)
m48 = {Fr(c).limit_denominator(20): np.array(S) for c, S, v, u in json.load(open("../../legacy/data/ford_seam.json"))}
m72 = {Fr(x["p"], x["q"]): np.array(x["S"]) for x in json.load(open("../../legacy/agentA/ford_all_7200.json"))}
print("   c        pred S              d4800 (xi,eta)        d7200 (xi,eta)")
rows = []
for c in sorted(set(m48) | set(m72)):
    if c not in XY: continue
    x, y = XY[c]; P = np.array([(x+y)/2, (x-y)/2])
    d4 = m48[c]-P if c in m48 else None; d7 = m72[c]-P if c in m72 else None
    if c.denominator <= 5:
        print(f"  {str(c):>6}  ({P[0]:.5f},{P[1]:.5f})  " + (f"({d4[0]:+.5f},{d4[1]:+.5f})" if d4 is not None else " "*19) + "   " + (f"({d7[0]:+.5f},{d7[1]:+.5f})" if d7 is not None else ""))
    rows.append((str(c), P.tolist(), None if d4 is None else d4.tolist(), None if d7 is None else d7.tolist()))
json.dump(rows, open("compare_B.json", "w"))
both = [(np.abs(np.array(a)).max(), np.abs(np.array(b)).max()) for _, _, a, b in rows if a is not None and b is not None]
print("points in both:", len(both), " mean max|d| 4800:", np.mean([a for a, b in both]).round(5), " 7200:", np.mean([b for a, b in both]).round(5))
