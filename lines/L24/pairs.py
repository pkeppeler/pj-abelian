"""L24 test 2: ghost differences for adjacent pairs of placed tile odometers.
Pieces: T0 (canonical tile of C0), its six left-lattice translates, their subtiles (level 1) and sub-subtiles
(level 2), as in lines/L23/annals_web.py. Each piece p gets its global extension G_p (affine image of g_{C(p)},
constant fixed so that G_p = g_{C0} on T(p); this is CHECKED on all of T(p)).
For every pair (p1, p2) related by L, R or S (annals_web.relation) and every x in T(p1) n T(p2) with x in int T0
(so that only T0's own pieces matter), record
   cfg = for each square NE, NW, SW, SE at x: membership in T(p1), T(p2) (as squares),
   D   = (G_p2 - G_p1)(y) for y = E, N, W, S neighbours.
Checks (counted, not asserted):
   GA   ghost agreement across covered edges: D(y) = 0 whenever both squares along the edge xy lie in T(p1) u T(p2)
        (this implies L23's Lemma 10.2*: all four squares covered => D = 0 on N(x) => Lap = Lap G_p1(x) = 1 when
        x is on dT(p1));
   D01  |D(y)| <= 1 at every neighbour.
Output: the GA / D01 counts, then the table cfg -> Counter of (D, Lap g(x)), per relation type.
Usage: python3 pairs.py K [depth of pieces, default 2] [--table]
"""
import sys, time
from collections import Counter, defaultdict
from l24common import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_web as AW

NB = ((1, 0), (0, 1), (-1, 0), (0, -1))   # E, N, W, S

def pieces_of(q, globs, depth=2):
    g = globs[q.C]
    lvl0 = [AW.place(q, (0, 0), (0, 0))] + [AW.place(q, u, al) for (u, al, beta) in q.nb]
    allp = [(p, 0) for p in lvl0]
    for p in lvl0:
        for (s1, lab1) in AW.subs_of(p):
            allp.append((s1, 1))
            for (s2, lab2) in AW.subs_of(s1):
                allp.append((s2, 2))
                if depth >= 3:
                    for (s3, lab3) in AW.subs_of(s2):
                        allp.append((s3, 3))
    out = []
    for (p, lv) in allp:
        C, t, al = p[0], p[5], p[6]
        Gc = globs[C]
        x0 = next(iter(p[4]))
        b = g(x0) - (Gc(gs(x0, t)) + dot(al, x0))
        def Gp(x, Gc=Gc, t=t, al=al, b=b): return Gc(gs(x, t)) + dot(al, x) + b
        for x in p[4]: assert Gp(x) == g(x), ("piece extension != g on piece", q.C, C, x)
        out.append((p, lv, Gp))
    return out

def main():
    global DEPTH
    K = int(sys.argv[1]); t0 = time.time()
    DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 2
    quads, units, globs, laps, fd, get = build_all(K)
    V, conflicts = AW.collect_vectors(quads)
    table = defaultdict(Counter); ex = {}; st = Counter(); gafail = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        inn0, bd0 = interior_boundary(q.sq)
        P = pieces_of(q, globs, DEPTH)
        idx = defaultdict(list)
        for j, (p, lv, Gp) in enumerate(P):
            for x in p[4] & inn0: idx[x].append(j)
        rc = {}
        for x, js in idx.items():
            for a in range(len(js)):
                for b in range(len(js)):
                    if a == b: continue
                    i, j = js[a], js[b]
                    key = (min(i, j), max(i, j))
                    if key not in rc: rc[key] = AW.relation(P[key[0]][0], P[key[1]][0], quads, V)
                    r = rc[key]
                    if not r: continue
                    p1, p2 = P[i][0], P[j][0]
                    if p1[3] == p2[3]: continue
                    rt = "".join(sorted(r))
                    if "S" in r and len(r) == 1:
                        # orient: S means one is sla to the other; mark which is the smaller-curvature one
                        rt = "S(p1<p2)" if p1[0][0] < p2[0][0] else "S(p1>p2)"
                    cfg = "".join(("1" if s in p1[3] else "") + ("2" if s in p2[3] else "") + ("" if (s in p1[3] or s in p2[3]) else "0") + "|" for s in sqs_at(x))
                    G1, G2 = P[i][2], P[j][2]
                    D = tuple(G2(ga(x, d)) - G1(ga(x, d)) for d in NB)
                    lp = laps[q.C][x]
                    table[(rt, cfg)][(D, lp)] += 1
                    sq4 = sqs_at(x); cov = [s in p1[3] or s in p2[3] for s in sq4]
                    for (d, (a_, b_)), Dv in zip((((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3))), D):
                        if cov[a_] and cov[b_]:
                            st["GA_" + rt + ("_ok" if Dv == 0 else "_FAIL")] += 1
                            if Dv != 0 and len(gafail) < 10: gafail.append((q.C, x, rt, cfg, D))
                        st["D01_" + ("ok" if abs(Dv) <= 1 else "FAIL")] += 1
                    if (rt, cfg, D, lp) not in ex: ex[(rt, cfg, D, lp)] = (q.C, x)
    for k in sorted(st): print("  ", k, st[k])
    for e in gafail: print("GA failure", e)
    if "--table" in sys.argv:
        for key in sorted(table):
            print(key, dict(table[key]))
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
