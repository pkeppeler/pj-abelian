"""L24 test 7: at the junction (k = 3) points of generic tiles, is there an L/R/S pair of pieces (levels 0-2, as in
pairs.py) giving Lap g(x) >= 0 from the pair facts GA and D01 alone?
Pair (p1, p2), x in T(p1) n T(p2), x on dT(p1), Nbar(x) in T(p1) u T(p2) (vertices). Then
   Lap g(x) = 1 + sum_{y in N(x) \\ T(p1)} D(y),  D = G_p2 - G_p1,
GA kills the y whose edge xy has both squares in T(p1) u T(p2); D01 bounds the others below by -1.
BOUND(p1, p2) = 1 - #{y in N(x) \\ T(p1): edge xy has a square outside T(p1) u T(p2)}.
Records max BOUND over pairs at each junction (>= 0 is what (K3+) needs), and the relation types that achieve it.
With "k2": also every k = 2 point; there BOUND = 1 (no uncovered-edge neighbour outside T(p1)) gives Lap = 1
from GA alone, with no chain needed. The centre (c4 = 0) is always included.
(k3pair_circ: also counts the F instances used.) Usage: python3 k3pair_circ.py K [k2|k3] [depth of pieces, default 2]"""
import sys, time
from collections import Counter, defaultdict
from l24common import *
from pairs import pieces_of
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_web as AW

ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))

def main():
    global MODE
    K = int(sys.argv[1]); t0 = time.time()
    MODE = sys.argv[2] if len(sys.argv) > 2 else "k3"
    global DEPTH
    DEPTH = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    quads, units, globs, laps, fd, get = build_all(K)
    V, conflicts = AW.collect_vectors(quads)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        nd = [u for u in q.subs if not u["deg"]]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        kk = {x: sum(1 for u in nd if x in interior_boundary(u["sq"])[1]) for x in inn0}
        J = [x for x in inn0 if kk[x] == 3 or (kk[x] == 2 and (MODE == "k2" or x == cent))]
        if not J: continue
        P = pieces_of(q, globs, DEPTH)
        for x in J:
            nb = [ga(x, d) for d in N4]
            here = [j for j, (p, lv, Gp) in enumerate(P) if x in p[4]]
            best = None; how = None
            for i in here:
                for j in here:
                    if i == j: continue
                    p1, p2 = P[i][0], P[j][0]
                    if not all(y in p1[4] or y in p2[4] for y in nb): continue
                    if x not in interior_boundary(p1[3])[1]: continue
                    r = AW.relation(p1, p2, quads, V)
                    if not r: continue
                    sq4 = sqs_at(x); cov = [s in p1[3] or s in p2[3] for s in sq4]
                    b = 1 - sum(1 for (d, (a_, b_)) in ESQ if ga(x, d) not in p1[4] and not (cov[a_] and cov[b_]))
                    if best is None or b > best:
                        best = b; how = ("".join(sorted(r)), P[i][1], P[j][1])
                        nGA = sum(1 for (d, (a_, b_)) in ESQ if ga(x, d) not in p1[4] and (cov[a_] and cov[b_]))
                        nD1 = sum(1 for (d, (a_, b_)) in ESQ if ga(x, d) not in p1[4] and not (cov[a_] and cov[b_]))
                        used = (nGA, nD1)
            tag = "k%d%s" % (kk[x], "c" if x == cent else "")
            st["%s best bound %s" % (tag, best)] += 1
            if best is not None:
                st["achieved by %s" % (how,)] += 1
                st["%s: F instances used at x (all at x in U): covered-edge (GA) %d, uncovered (D01) %d" % (tag, used[0], used[1])] += 1
            if (best is None or best < 0) and len(ex) < 8: ex.append((q.C, x))
            if tag == "k2" and (best is None or best < 1) and "first k2 without pair equality" not in st:
                st["first k2 without pair equality"] = 1; print("first k = 2 point where pairs give only Lap >= %s:" % best, q.C, x)
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("no pair bound >= 0 at", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
