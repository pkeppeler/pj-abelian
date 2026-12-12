import sys, json, warnings; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run"); warnings.filterwarnings("ignore")
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import brentq
import shoot as sh
from recur import split_eqs
tau = sh.tau
def sigma(r, s): return brentq(lambda g: split_eqs(r, tau, g, tau, tau, s)[0], 1e-12, 1-1e-12)
# robustness in truncation depth
for N in (25, 40, 60):
    c = lambda e: (lambda X, Y, IX, IY, *_: (IX - IY)/(X + Y) - 1)(*sh.climb(e, N))
    e = brentq(c, 0.01, 1.0, xtol=1e-15); X0, Y0, IX, IY, IX2, IY2, hist = sh.climb(e, N); s = 1/(X0+Y0)
    print(f"N={N}: beta {(X0-Y0)*s/2:.12f}  h {(IX+IY)*s/2:.12f}  ratio {(IX+IY)*s:.12f}")
e = brentq(lambda e: (lambda X, Y, IX, IY, *_: (IX - IY)/(X + Y) - 1)(*sh.climb(e, 40)), 0.01, 1.0, xtol=1e-15)
X0, Y0, IX, IY, IX2, IY2, hist = sh.climb(e, 40); s = 1/(X0+Y0)
XY = {Fr(-n): (hist[n][0]*s, hist[n][1]*s) for n in range(6)}
# fill Farey points by the universal split rule
def fill(a, b, depth):
    if depth == 0: return
    mu = Fr(a.numerator + b.numerator, a.denominator + b.denominator); r = b.denominator/a.denominator
    (xa, ya), (xb, yb) = XY[a], XY[b]
    XY[mu] = (xa + sigma(r, 1)*(xb - xa), ya + sigma(r, -1)*(yb - ya))
    fill(a, mu, depth-1); fill(mu, b, depth-1)
for n in range(3): fill(Fr(-n-1), Fr(-n), 4)
F = sorted(json.load(open("/home/user/pj-abelian/legacy/data/ford_seam.json")), key=lambda t: t[0])
print("\n  c        predicted S          measured S          |diff|")
errs = []
for c, Sm, v, u in F:
    f = Fr(c).limit_denominator(10); x, y = XY[f]; S = np.array([(x+y)/2, (x-y)/2]); d = np.abs(S - np.array(Sm)).max(); errs.append(d)
    print(f"  {str(f):>5}   ({S[0]:.4f}, {S[1]:.4f})   ({Sm[0]:.4f}, {Sm[1]:.4f})   {d:.4f}")
print(f"max |diff| over {len(errs)} measured seam points: {max(errs):.4f}, mean {np.mean(errs):.4f}")
