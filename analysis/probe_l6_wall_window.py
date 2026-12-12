# Orchestrator probe of L6's forcing claim: at the failing node -4/5 on [-1,0], how robust is the delta = 0 root?
import sys, numpy as np
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lines', 'L6', 'ustar'))
from fractions import Fraction
from wallfamily import Yq, gapz, wall_contact
import wallexact as we
def child(fa, fb):
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    s, m = we.children(fa, fb, c, k, nx=4001); return s, c, k
def curve(fa, fb, c, k, nx=4001):
    xa, xb = sorted((wall_contact(fa), wall_contact(fb))); xs = np.linspace(xa, xb, nx)[1:-1]; out = []
    for pb, pa in ((fb, fa), (fa, fb)):
        for j in range(2):
            v = []
            for x in xs:
                g = we.ge_branches(x, k, c, pb)[j]
                if not np.isfinite(g): v.append(np.nan); continue
                f = we.mk(x, g, k, c); gb, zb = gapz(f, pb); ga, za = gapz(f, pa)
                v.append(ga if (zb[1] > 0 and za[1] > 0) else np.nan)
            v = np.array(v); ok = np.isfinite(v)
            if ok.sum() < 3: continue
            sc = np.where(ok[:-1] & ok[1:] & (np.sign(v[:-1]) != np.sign(v[1:])))[0]
            slope = [(v[i+1]-v[i])/(xs[i+1]-xs[i]) for i in sc]
            out.append(dict(branch=(j, 'tan-b' if pb is fb else 'tan-a'), n_ok=int(ok.sum()), vmin=float(np.nanmin(v)), vmax=float(np.nanmax(v)),
                            roots=[float(xs[i]) for i in sc], slopes=[float(s) for s in slope], xrange=float(xb-xa)))
    return out
for delta in (0.0, 1e-6, -1e-6, 1e-5, -1e-5):
    Y1, Y0 = dict(Yq(-1)), dict(Yq(0)); Y1["r"] += delta; Y0["r"] += delta
    s, c, k = child(Y1, Y0); A = s[0]            # -1/2
    s, c, k = child(Y1, A); B = s[0]             # -2/3
    s, c, k = child(Y1, B); C = s[0] if s else None  # -3/4
    if C is None: print(delta, "fails at -3/4"); continue
    c = Fraction(-4, 5); k = 5
    print("delta=%+.0e node -4/5 (parents Y_-1, -3/4):" % delta)
    for r in curve(Y1, C, c, k): print("   ", r)
