"""Exhaustive branch search for the top-wall Ford family on one unit interval [n, n+1].
At each node all real solutions of {gap(W, parent_a) = 0, gap(W, parent_b) = 0, min_wall W = 0} are kept;
a solution is admissible if both child-parent contact points have eta >= 0 (in the domain) and the wall contact
lies strictly between the parents' wall contacts.  We search for any assignment making every node admissible
to depth D.  Optional: perturb the Y_n wall offsets (shift Y_n by +delta) to test whether the integer wall laws
are forced."""
import numpy as np, sys, itertools
from fractions import Fraction
from wallfamily import Yq, gapz, wall_contact, solve_child

def admissible(f, fa, fb):
    xw = wall_contact(f); xa, xb = wall_contact(fa), wall_contact(fb)
    z1, z2 = gapz(f, fa)[1], gapz(f, fb)[1]
    return (min(xa, xb) < xw < max(xa, xb)) and z1[1] >= -1e-12 and z2[1] >= -1e-12, (xw, z1, z2)

def search(fa, fb, d, D, log):
    """returns True if some branch choice works down to depth D under (fa, fb)."""
    if d >= D: return True
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator)
    k = fa["k"] + fb["k"]
    sols = solve_child(fa, fb, c, k)
    any_ok = False
    for f in sols:
        ok, info = admissible(f, fa, fb)
        if not ok: continue
        if search(fa, f, d + 1, D, log) and search(f, fb, d + 1, D, log):
            return True
    log.append((str(c), len(sols), [ (round(admissible(f, fa, fb)[1][0], 5), admissible(f, fa, fb)[1][1].round(5).tolist(), admissible(f, fa, fb)[1][2].round(5).tolist()) for f in sols]))
    return False

if __name__ == "__main__":
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for n in (-1, -2):
        for delta in (0.0,):
            fa, fb = Yq(n), Yq(n + 1)
            log = []
            ok = search(fa, fb, 0, D, log)
            print("interval [%d,%d] depth %d: consistent assignment exists: %s" % (n, n + 1, D, ok))
            for l in log[:6]: print("   dead end at c=%s (%d roots):" % (l[0], l[1]), l[2])
