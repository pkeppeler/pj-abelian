import numpy as np, sys
from fractions import Fraction
from wallfamily import Yq, gapz, wall_contact
import wall1d as w
mode = sys.argv[1]
if mode == "m2":
    for nx in (400, 2000):
        fa, fb = dict(Yq(-2)), dict(Yq(-1)); rec = []
        def build(fa, fb, d, D):
            if d >= D: return True
            c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
            sols = w.children(fa, fb, c, k, nx=nx)
            print("  nx=%d node c=%s k=%d parents touch %.6f %.6f -> %d roots %s" % (nx, c, k, wall_contact(fa), wall_contact(fb), len(sols), [round(wall_contact(s), 6) for s in sols]), flush=True)
            for f in sols:
                if build(fa, f, d + 1, D) and build(f, fb, d + 1, D): return True
            return False
        print("nx", nx, "consistent:", build(fa, fb, 0, 4), flush=True)
else:
    for delta in (1e-7, -1e-7, 1e-6, -1e-6, 1e-5, -1e-5, 1e-4, -1e-4):
        fa, fb = dict(Yq(-1)), dict(Yq(0)); fa["r"] += delta; fb["r"] += delta
        rec = []
        ok = w.build(fa, fb, 0, 3, rec)
        print("delta=%+.0e depth 3 consistent=%s, nodes %d, no-root %d" % (delta, ok, sum(1 for r in rec if "n" in r), sum(1 for r in rec if "n" in r and r["n"] == 0)), flush=True)
