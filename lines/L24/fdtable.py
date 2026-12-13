"""L24 test 17: the intrinsic FD cross table (SG's split clause at Ford/Diamond tiles).
For every FD circle C (1 < c <= K) with canonical tile T (sec. 9-10 construction, L23 annals_odo), every x in dT
where T's squares at x lie in exactly two non-degenerate subtiles S1, S2 (a seam end on dT), every y in N(x) \\ T and
each S in {S1, S2}: eps = G_T(y) - G_S(y). Key: (Ford/Diamond, the labels of S1, S2, the label of S, the direction
y - x, the square pattern at x). Reports whether eps is a function of the key, the values, and the range of keys.
Usage: python3 fdtable.py K"""
import sys, time
from collections import Counter, defaultdict
from l24common import *

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    tab = defaultdict(Counter); first = {}; nfd = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not fd[q.C]: continue
        kind = "Ford" if any(p[0] == 0 for p in q.P) else "Diamond"
        nfd[kind] += 1
        g = globs[q.C]
        nd = [u for u in q.subs if not u["deg"]]
        GS = {u["lab"]: sub_glob(globs, u) for u in nd}
        inn0, bd0 = interior_boundary(q.sq)
        for x in bd0:
            sq4 = sqs_at(x)
            mine = [s for s in sq4 if s in q.sq]
            owners = [frozenset(u["lab"] for u in nd if s in u["sq"]) for s in mine]
            labs = sorted(set().union(*owners)) if owners else []
            if len(labs) != 2 or any(len(o) != 1 for o in owners): continue
            pat = tuple(("%d%s" % next(iter(o)) if s in q.sq else "out") if (o := next((oo for ss, oo in zip(mine, owners) if ss == s), None)) else "out" for s in sq4)
            for d in N4:
                y = ga(x, d)
                if y in q.h: continue
                for lab in labs:
                    eps = g(y) - GS[lab](y)
                    key = (kind, tuple("%d%s" % l for l in labs), "%d%s" % lab, d, pat)
                    tab[key][int(eps)] += 1
                    if key not in first: first[key] = q.C[0]
    amb = {k: c for k, c in tab.items() if len(c) > 1}
    print("FD circles:", dict(nfd), " keys:", len(tab), " keys with two eps values:", len(amb))
    print("eps values overall:", dict(sum(tab.values(), Counter())))
    print("largest curvature at which a new key first appears:", max(first.values()) if first else None)
    for k in sorted(tab, key=str)[:60]: print("  ", k, dict(tab[k]))
    for k in list(amb)[:5]: print("AMBIGUOUS", k, dict(amb[k]))
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
