"""Exact-branch wall-family solver.  For fixed wall-touch xw, gap(W, F) is a quadratic polynomial in ge
(gap = dr - 1/2 dg.dA^{-1}.dg with dg linear in ge), so both branches ge_+-(xw) are closed form.  Scan xw on a fine
grid between the parents' touch points, follow each branch, bracket sign changes of the gap with the other parent,
and polish.  Also reports the minimum |gap| on admissible branches (to detect double roots)."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.optimize import brentq
from wallfamily import Yq, gapz, wall_contact

def mk(xw, ge, k, c):
    a = 1 / k ** 2; gx = -a * xw
    return dict(H=np.array([[a, float(c)], [float(c), 2.0]]), g=np.array([gx, ge]), r=gx * gx / (2 * a), c=c, k=k)

def ge_branches(xw, k, c, F):
    # gap(ge) = alpha ge^2 + beta ge + gamma; get coefficients by sampling 3 points (exact for a quadratic)
    g0 = np.array([-1.0, 0.0, 1.0])
    v = np.array([gapz(mk(xw, g, k, c), F)[0] for g in g0])
    al = (v[2] + v[0] - 2 * v[1]) / 2; be = (v[2] - v[0]) / 2; ga = v[1]
    disc = be * be - 4 * al * ga
    if disc < 0 or al == 0: return [np.nan, np.nan]
    s = np.sqrt(disc)
    return sorted([(-be - s) / (2 * al), (-be + s) / (2 * al)])

def children(fa, fb, c, k, nx=20001):
    xa, xb = sorted((wall_contact(fa), wall_contact(fb)))
    xs = np.linspace(xa, xb, nx)[1:-1]
    sols, minabs = [], np.inf
    for pb, pa in ((fb, fa), (fa, fb)):
        G = np.array([ge_branches(x, k, c, pb) for x in xs])
        for j in range(2):
            vals = np.full(len(xs), np.nan); ok = np.zeros(len(xs), bool)
            for i, x in enumerate(xs):
                g = G[i, j]
                if not np.isfinite(g): continue
                f = mk(x, g, k, c)
                gb, zb = gapz(f, pb); gaa, za = gapz(f, pa)
                vals[i] = gaa; ok[i] = zb[1] > 0 and za[1] > 0
            if ok.any(): minabs = min(minabs, np.nanmin(np.abs(vals[ok])))
            for i in range(len(xs) - 1):
                if ok[i] and ok[i + 1] and np.sign(vals[i]) != np.sign(vals[i + 1]):
                    F = lambda x: gapz(mk(x, ge_branches(x, k, c, pb)[j], k, c), pa)[0]
                    x0 = brentq(F, xs[i], xs[i + 1], xtol=1e-15)
                    f = mk(x0, ge_branches(x0, k, c, pb)[j], k, c)
                    if not any(abs(wall_contact(s) - x0) < 1e-9 for s in sols): sols.append(f)
    return sols, minabs

def build(fa, fb, d, D, rec):
    if d >= D: return True
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    sols, minabs = children(fa, fb, c, k)
    rec.append(dict(c=str(c), n=len(sols), minabs=float(minabs), xw=[float(wall_contact(s)) for s in sols]))
    for f in sols:
        if build(fa, f, d + 1, D, rec) and build(f, fb, d + 1, D, rec): return True
    return False

if __name__ == "__main__":
    D = int(sys.argv[1]); res = {}
    for n in (-1, -2, -3):
        for delta in (0.0, 1e-5, -1e-5, 1e-4, -1e-4):
            fa, fb = dict(Yq(n)), dict(Yq(n + 1)); fa["r"] += delta; fb["r"] += delta
            rec = []; ok = build(fa, fb, 0, D, rec)
            bad = [r for r in rec if r["n"] == 0]
            print("[%d,%d] delta=%+.0e depth %d: consistent=%s nodes %d no-root %s" % (n, n + 1, delta, D, ok, len(rec), [(r["c"], "%.1e" % r["minabs"]) for r in bad][:3]), flush=True)
            res["%d_%g" % (n, delta)] = dict(ok=ok, rec=rec)
    json.dump(res, open("wallexact_D%d.json" % D, "w"), indent=1)
