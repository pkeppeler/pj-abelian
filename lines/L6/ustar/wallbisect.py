"""Consistency window of the top-wall Ford tree in delta (shift of both Y_n constants), per depth d, by bisection:
delta_+ = sup{delta > 0: tree consistent to depth d}, delta_- likewise; centre and width.  Also the gap scale of each node
at delta = 0: max |gap with parent_a| along its admissible branch (parametrised by the wall touch xw)."""
import numpy as np, sys, json
from fractions import Fraction
from wallfamily import Yq, gapz, wall_contact
import wallexact as we

NX = 4001
def consistent(n, delta, D):
    fa, fb = dict(Yq(n)), dict(Yq(n + 1)); fa["r"] += delta; fb["r"] += delta
    def build(fa, fb, d):
        if d >= D: return True
        c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
        sols, _ = we.children(fa, fb, c, k, nx=NX)
        return any(build(fa, f, d + 1) and build(f, fb, d + 1) for f in sols)
    return build(fa, fb, 0)

def edge(n, D, sign):
    lo, hi = 0.0, 1e-2
    if consistent(n, sign * hi, D): return np.inf
    for _ in range(30):
        mid = np.sqrt(max(lo, 1e-12) * hi) if lo > 0 else hi / 10
        if consistent(n, sign * mid, D): lo = mid
        else: hi = mid
        if lo > 0 and hi / lo < 1.05: break
    return lo

def scales(n, D):
    fa, fb = dict(Yq(n)), dict(Yq(n + 1)); out = []
    def walk(fa, fb, d):
        if d >= D: return
        c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
        xa, xb = sorted((wall_contact(fa), wall_contact(fb)))
        xs = np.linspace(xa, xb, NX)[1:-1]; mx = 0.0
        for pb, pa in ((fb, fa),):
            for x in xs:
                for g in we.ge_branches(x, k, c, pb):
                    if not np.isfinite(g): continue
                    f = we.mk(x, g, k, c); gb, zb = gapz(f, pb); ga, za = gapz(f, pa)
                    if zb[1] > 0 and za[1] > 0: mx = max(mx, abs(ga))
        sols, _ = we.children(fa, fb, c, k, nx=NX)
        out.append(dict(c=str(c), depth=d, scale=mx, n_roots=len(sols)))
        if sols:
            walk(fa, sols[0], d + 1); walk(sols[0], fb, d + 1)
    walk(fa, fb, 0); return out

if __name__ == "__main__":
    n = int(sys.argv[1]); Dmax = int(sys.argv[2]); res = dict(n=n, windows=[], scales=None)
    for D in range(1, Dmax + 1):
        dp, dm = edge(n, D, +1), edge(n, D, -1)
        cen = (dp - dm) / 2 if np.isfinite(dp) and np.isfinite(dm) else np.nan
        print("[%d,%d] depth %d: delta_+ = %.3e  delta_- = %.3e  centre = %+.2e  width = %.2e  centre/width = %+.3f"
              % (n, n + 1, D, dp, -dm, cen, dp + dm, cen / (dp + dm) if np.isfinite(cen) else np.nan), flush=True)
        res["windows"].append(dict(D=D, dplus=dp, dminus=-dm))
    sc = scales(n, Dmax); res["scales"] = sc
    for d in range(Dmax):
        v = [s["scale"] for s in sc if s["depth"] == d]
        print("  depth %d node gap scales: min %.2e max %.2e" % (d + 1, min(v), max(v)), flush=True)
    json.dump(res, open("wallbisect_%d.json" % n, "w"), indent=1, default=float)
