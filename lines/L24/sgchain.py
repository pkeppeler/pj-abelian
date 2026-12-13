"""L24 test 12: does ghost inheritance (SG) come from chains? At each SG configuration of sginherit.py (generic C0,
x in dT0, subtile S of T0 owning T0's squares at x, or one of two at a seam end), test whether some chain (pieces of
T0 and its six neighbours, one circle, one global extension) with global extension EQUAL to G_S covers N(x) \\ T0.
If so, SG at x follows from Lemma 0 + chain existence (L25's statement).  Usage: python3 sgchain.py K"""
import sys, time
from collections import Counter, defaultdict
from l24common import *
from thick import key_of
from thickweb import hierarchy_at
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_web as AW

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    V, conflicts = AW.collect_vectors(quads)
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        H = hierarchy_at(q, (0, 0), (0, 0), 0)
        for (u, al, beta) in q.nb: H += hierarchy_at(q, u, al, beta)
        groups = defaultdict(set)
        for (C, t, al, b, sq, depth) in H: groups[key_of(globs, C, t, al, b)] |= verts_of(sq)
        nd = [u for u in q.subs if not u["deg"]]
        inn0, bd0 = interior_boundary(q.sq)
        for x in bd0:
            mine = [s for s in sqs_at(x) if s in q.sq]
            out = [ga(x, d) for d in N4 if ga(x, d) not in q.h]
            if not out: continue
            for u in nd:
                if not any(s in u["sq"] for s in mine): continue
                kS = key_of(globs, u["C"], u["t"], u["al"], u["b"])
                cov = groups.get(kS, set())
                own = all(y in cov for y in out)
                st["S's own chain covers the outside neighbours: %s" % own] += 1
                if own: continue
                pS = AW.place(get(u["C"]), u["t"], u["al"])
                allok = True
                for y in out:
                    okk = False
                    for (C, t, al, b, sq, depth) in H:
                        if x not in verts_of(sq) or y not in verts_of(sq) or set(sq) & set(u["sq"]): continue
                        sq4 = sqs_at(x)
                        e = {(1, 0): (0, 3), (0, 1): (0, 1), (-1, 0): (1, 2), (0, -1): (2, 3)}[gs(y, x)]
                        if not all(sq4[i] in sq or sq4[i] in u["sq"] for i in e): continue
                        if C[0] <= 1 and C not in quads and u["C"][0] <= 1: pass
                        r = AW.relation(pS, AW.place(get(C), t, al), quads, V)
                        if r: okk = True; break
                    allok &= okk
                st["  rest: every outside neighbour across a covered edge of an L/R/S pair (S, B'): %s" % allok] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
