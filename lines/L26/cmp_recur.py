r"""L26 test 5: the defect points of each pattern P_C = Lap g_C are isolated, which gives recurrence R(C).

R(C): no finite nonempty A in Z^2 has 2 + P_C(p) < deg_A(p) for every p in A (no forbidden subconfiguration of
the configuration 2 + P_C). COMPARE.md Lemma R: R(C) follows if P_C >= -1 everywhere and no point with P_C = -1 is
4-adjacent to a point with P_C <= 0. This script checks those two facts for every circle C <= K (Ford, Diamond and
generic), over one period (the vertices of T_C and their neighbours meet every class), and also records whether two
points with P_C <= 0 are ever adjacent.
Usage: python3 cmp_recur.py K
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        G = globs[q.C]; tag = "FD" if fd[q.C] else "gen"
        pts = set(q.h)
        for x in list(pts): pts.update(ga(x, e) for e in N4)
        P = {x: lap_at(G, x) for x in pts}
        st["%s circles" % tag] += 1
        st["%s min P >= -1: %s" % (tag, min(P.values()) >= -1)] += 1
        bad = any(P[x] == -1 and any(ga(x, e) in P and P[ga(x, e)] <= 0 for e in N4) for x in q.h)
        st["%s some P=-1 point adjacent to a P<=0 point: %s" % (tag, bad)] += 1
        adj0 = any(P[x] <= 0 and any(ga(x, e) in P and P[ga(x, e)] <= 0 for e in N4) for x in q.h)
        st["%s two adjacent P<=0 points: %s" % (tag, adj0)] += 1
        st["%s has a P=-1 point: %s" % (tag, any(v == -1 for v in P.values()))] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
