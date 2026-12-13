"""L24 test 9 (SG, ghost inheritance): for C0 (1 < c0 <= K), x in dT0 such that ONE non-degenerate subtile S owns all
the squares of T0 at x, and y in N(x) \\ T0: is G_S(y) = g(y) (= G_{T0}(y))? Also the variant where the T0-squares at x
are split between two subtiles (a seam of T0's decomposition ending on dT0): G_S(y) - g(y) for each of them.
Usage: python3 sginherit.py K"""
import sys, time
from collections import Counter
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        g = globs[q.C]; tag = "FD" if fd[q.C] else "gen"
        nd = [u for u in q.subs if not u["deg"]]
        GS = [(u, sub_glob(globs, u)) for u in nd]
        inn0, bd0 = interior_boundary(q.sq)
        for x in bd0:
            mine = [s for s in sqs_at(x) if s in q.sq]
            owners = [frozenset(u["lab"] for u in nd if s in u["sq"]) for s in mine]
            allown = set().union(*owners)
            single = [u for u in nd if all(u["lab"] in o for o in owners)]
            out = [ga(x, d) for d in N4 if ga(x, d) not in q.h]
            if not out: continue
            if single:
                for u in single:
                    G = dict(GS)[id(u)] if False else [Gx for (uu, Gx) in GS if uu is u][0]
                    dev = tuple(sorted(G(y) - g(y) for y in out))
                    st["%s one subtile owns all: dev %s" % (tag, dev)] += 1
                    if any(dev) and len(ex) < 5: ex.append((q.C, x, u["lab"], dev))
            else:
                for u in nd:
                    if u["lab"] not in allown: continue
                    G = [Gx for (uu, Gx) in GS if uu is u][0]
                    dev = tuple(sorted(G(y) - g(y) for y in out))
                    st["%s split (seam ends on dT0): dev %s" % (tag, dev)] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("SG failure", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
