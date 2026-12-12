"""Robust top-wall Ford family: each child W_c (Hessian (1/k^2, 2, c)) is parametrised by its wall-touch point xw
(min on the wall = 0 fixes gx, r0) and ge; ge(xw) solves gap(W, parent_b) = 0 (all roots, 1-D bracketing),
then xw solves gap(W, parent_a) = 0 (1-D bracketing on a fine grid over the parents' range).  Admissible: xw strictly
between the parents' touch points, both contact points in the domain (eta > 0).  Full branch search to depth D.
Optional shift delta of the Y_n constants tests whether the integer wall law is forced."""
import numpy as np, sys, json
from fractions import Fraction
from scipy.optimize import brentq
from wallfamily import Yq, gapz, wall_contact

def mk(xw, ge, k, c):
    a = 1 / k ** 2; gx = -a * xw
    return dict(H=np.array([[a, float(c)], [float(c), 2.0]]), g=np.array([gx, ge]), r=gx * gx / (2 * a), c=c, k=k)

def roots1d(f, lo, hi, n):
    xs = np.linspace(lo, hi, n); v = np.array([f(x) for x in xs])
    out = []
    for i in range(n - 1):
        if np.isfinite(v[i]) and np.isfinite(v[i + 1]) and np.sign(v[i]) != np.sign(v[i + 1]):
            try: out.append(brentq(f, xs[i], xs[i + 1], xtol=1e-15))
            except Exception: pass
    return out

def children(fa, fb, c, k, nx=400, ng=4000):
    xa, xb = sorted((wall_contact(fa), wall_contact(fb)))
    gref = 0.5 * (fa["g"][1] + fb["g"][1])
    def ges(xw, parent):
        return roots1d(lambda g: gapz(mk(xw, g, k, c), parent)[0], gref - 1.5, gref + 1.5, ng)
    sols = []
    for parent_b, parent_a in ((fb, fa), (fa, fb)):
        branches = {}
        xs = np.linspace(xa, xb, nx + 2)[1:-1]
        for x in xs:
            gs = [g for g in ges(x, parent_b) if gapz(mk(x, g, k, c), parent_b)[1][1] > 0]
            for j, g in enumerate(sorted(gs)):
                branches.setdefault(j, []).append((x, g))
        for j, pts in branches.items():
            for (x1, g1), (x2, g2) in zip(pts[:-1], pts[1:]):
                f1 = gapz(mk(x1, g1, k, c), parent_a)[0]; f2 = gapz(mk(x2, g2, k, c), parent_a)[0]
                if np.sign(f1) != np.sign(f2):
                    def F(x):
                        gs = [g for g in ges(x, parent_b) if gapz(mk(x, g, k, c), parent_b)[1][1] > 0]
                        gs = sorted(gs)
                        return gapz(mk(x, gs[j], k, c), parent_a)[0] if len(gs) > j else np.nan
                    try:
                        x0 = brentq(F, x1, x2, xtol=1e-14)
                        gs = sorted(g for g in ges(x0, parent_b) if gapz(mk(x0, g, k, c), parent_b)[1][1] > 0)
                        f = mk(x0, gs[j], k, c)
                        if abs(gapz(f, fa)[0]) < 1e-12 and abs(gapz(f, fb)[0]) < 1e-12 and gapz(f, fa)[1][1] > 0 and gapz(f, fb)[1][1] > 0:
                            if not any(abs(wall_contact(s) - x0) < 1e-9 for s in sols): sols.append(f)
                    except Exception: pass
        if sols: break
    return sols

def build(fa, fb, d, D, rec, path=""):
    if d >= D: return True
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator)
    k = fa["k"] + fb["k"]
    sols = children(fa, fb, c, k)
    rec.append(dict(c=str(c), n=len(sols), xw=[wall_contact(s) for s in sols]))
    for f in sols:
        if build(fa, f, d + 1, D, rec) and build(f, fb, d + 1, D, rec):
            rec.append(dict(c=str(c), chosen=wall_contact(f), za=gapz(f, fa)[1].tolist(), zb=gapz(f, fb)[1].tolist()))
            return True
    return False

if __name__ == "__main__":
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    out = {}
    for n in (-1, -2):
        for delta in (0.0, 1e-3, -1e-3):
            fa, fb = dict(Yq(n)), dict(Yq(n + 1)); fa["r"] += delta; fb["r"] += delta
            rec = []
            ok = build(fa, fb, 0, D, rec)
            chosen = [r for r in rec if "chosen" in r]
            nmult = sum(1 for r in rec if "n" in r and r["n"] > 1); nzero = sum(1 for r in rec if "n" in r and r["n"] == 0)
            print("[%d,%d] delta=%+g depth %d: consistent=%s  nodes visited %d (no root %d, >1 root %d)" % (n, n + 1, delta, D, ok, sum(1 for r in rec if "n" in r), nzero, nmult), flush=True)
            if delta == 0.0:
                out["%d" % n] = dict(ok=ok, chosen=chosen)
                for r in sorted(chosen, key=lambda r: float(Fraction(r["c"])))[:40]:
                    print("    c=%-7s touch xi=%.6f  contacts %s %s" % (r["c"], r["chosen"], np.round(r["za"], 5), np.round(r["zb"], 5)))
    json.dump(out, open("wall1d.json", "w"), indent=1)
