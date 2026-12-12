"""All real roots of the wall-piece equations at one node, by dense scan + Newton polishing (robust version of
solve_child), and a consistency search with an optional shift of the Y_n wall offsets:
Y_n -> Y_n + delta_n (so min of Y_n on the wall = delta_n).  delta = 0 is the integer wall law."""
import numpy as np, sys
from fractions import Fraction
from scipy.optimize import fsolve
from wallfamily import Yq, gapz, wall_contact

def gapfun(gx, ge, Hc, F):
    f = dict(H=Hc, g=np.array([gx, ge]), r=gx * gx / (2 * Hc[0, 0]))
    return gapz(f, F)[0]

def all_roots(fa, fb, c, k, span=3.0, n=161):
    Hc = np.array([[1 / k ** 2, float(c)], [float(c), 2.0]])
    xa, xb = wall_contact(fa), wall_contact(fb)
    gxs = -Hc[0, 0] * np.linspace(min(xa, xb) - 0.3, max(xa, xb) + 0.3, n)
    ge0 = 0.5 * (fa["g"][1] + fb["g"][1])
    ges = ge0 + np.linspace(-span, span, n)
    G1 = np.array([[gapfun(x, y, Hc, fa) for x in gxs] for y in ges])
    G2 = np.array([[gapfun(x, y, Hc, fb) for x in gxs] for y in ges])
    roots = []
    for i in range(n - 1):
        for j in range(n - 1):
            s1 = np.sign(G1[i:i + 2, j:j + 2]); s2 = np.sign(G2[i:i + 2, j:j + 2])
            if s1.min() < 0 < s1.max() and s2.min() < 0 < s2.max():
                v, info, ier, msg = fsolve(lambda v: [gapfun(v[0], v[1], Hc, fa) * 1e3, gapfun(v[0], v[1], Hc, fb) * 1e3],
                                           [gxs[j], ges[i]], full_output=True, xtol=1e-14)
                if ier == 1 and abs(gapfun(*v, Hc, fa)) + abs(gapfun(*v, Hc, fb)) < 1e-11:
                    if not any(np.hypot(*(np.array(v) - r)) < 1e-7 for r in roots): roots.append(np.array(v))
    return [dict(H=Hc, g=r, r=r[0] ** 2 / (2 * Hc[0, 0]), c=c, k=k) for r in roots]

def admissible(f, fa, fb):
    xw = wall_contact(f); xa, xb = wall_contact(fa), wall_contact(fb)
    z1, z2 = gapz(f, fa)[1], gapz(f, fb)[1]
    return (min(xa, xb) < xw < max(xa, xb)) and z1[1] >= 0 and z2[1] >= 0

def search(fa, fb, d, D, dead):
    if d >= D: return True
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator)
    k = fa["k"] + fb["k"]
    sols = all_roots(fa, fb, c, k)
    for f in sols:
        if admissible(f, fa, fb) and search(fa, f, d + 1, D, dead) and search(f, fb, d + 1, D, dead):
            return True
    dead.append((str(c), len(sols)))
    return False

def shifted(n, delta):
    f = Yq(n); f = dict(f); f["r"] = f["r"] + delta; return f

if __name__ == "__main__":
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for n in (-1,):
        for delta in [0.0] + [s * 10.0 ** e for e in (-4, -3, -2) for s in (1, -1)]:
            fa, fb = shifted(n, delta), shifted(n + 1, delta)
            dead = []
            ok = search(fa, fb, 0, D, dead)
            print("[%d,%d] delta=%+.0e depth %d consistent: %s  dead ends: %s" % (n, n + 1, delta, D, ok, dead[:4]), flush=True)
