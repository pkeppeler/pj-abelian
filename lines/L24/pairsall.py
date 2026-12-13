"""L24 test 11: the pair lemma F for ALL touching pairs of pieces (cousins included), not only L/R/S pairs.
Pieces: T0, its six left-lattice neighbours and their hierarchies to depth DMAX (seamend.tree). For every two
pieces p1, p2, neither an ancestor of the other, with a common vertex x in T0's vertex set, and every y in N(x),
D = G_p2 - G_p1:
   F-GA  D(y) = 0 when both squares along xy lie in T(p1) u T(p2);
   F-01  |D(y)| <= 1.
Pairs that share a square (overlapping) are counted separately. Generic C0 only.
Usage: python3 pairsall.py K [DMAX=2]"""
import sys, time
from collections import Counter
from l24common import *
import seamend as SEm

ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        SEm.base[0] = 0
        Ps = SEm.tree(q, (0, 0), (0, 0), 0, "T0", dmax)
        for (u, al, beta) in q.nb: Ps += SEm.tree(q, u, al, beta, "nb", dmax)
        allP = list(Ps)
        Ps = [p for p in Ps if p[7] >= 1]          # proper pieces only (level-0 tiles share g trivially)
        byid = {p[0]: p for p in allP}
        def anc(p):  # proper ancestors among pieces
            a = set(); cur = p[1]
            while cur is not None and cur in byid: a.add(cur); cur = byid[cur][1]
            return a
        A = {p[0]: anc(p) for p in Ps}
        def root_of(p):
            cur = p
            while cur[1] is not None: cur = byid[cur[1]]
            return cur[0]
        V = {p[0]: verts_of(p[6]) for p in Ps}
        near = set(q.h)
        at = {}
        for p in Ps:
            for x in V[p[0]] & near: at.setdefault(x, []).append(p)
        cache = {}
        def G(p, y):
            k = (p[0], y)
            if k not in cache:
                Gc = globs[p[2]]; cache[k] = Gc(gs(y, p[3])) + dot(p[4], y) + p[5]
            return cache[k]
        special = {}
        for p in allP:
            DQ = SEm.doubled_cent(p)
            if DQ[0] % 2 == 0 and DQ[1] % 2 == 0:
                c_ = (DQ[0] // 2, DQ[1] // 2)
                if c_ in interior_boundary(p[6])[0]: special.setdefault(c_, set()).add("centre")
        kids = {}
        for p in allP:
            kids.setdefault(p[1], []).append(p)
        for par, ks in kids.items():
            if par is None or len(ks) < 3: continue
            for x in near:
                k = sum(1 for kk in ks if x in V[kk[0]] and x not in interior_boundary(kk[6])[0])
                if k >= 3 and any(x in interior_boundary(byid[par][6])[0] for _ in [0]) if par in byid else False:
                    special.setdefault(x, set()).add("junction")
        for x, ps in at.items():
            sq4 = sqs_at(x)
            sp = "+".join(sorted(special.get(x, ()))) or "plain"
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    p1, p2 = ps[i], ps[j]
                    if p1[0] in A[p2[0]] or p2[0] in A[p1[0]]: continue
                    ov = bool(p1[6] & p2[6])
                    same = root_of(p1) == root_of(p2)
                    tag = ("same tile" if same else "across web") + ", " + ("overlapping" if ov else "disjoint") + " x:" + sp
                    for (d, (a_, b_)) in ESQ:
                        y = ga(x, d)
                        Dv = G(p2, y) - G(p1, y)
                        cov = (sq4[a_] in p1[6] or sq4[a_] in p2[6]) and (sq4[b_] in p1[6] or sq4[b_] in p2[6])
                        st["F-01 %s %s" % (tag, "ok" if abs(Dv) <= 1 else "FAIL")] += 1
                        if cov:
                            st["F-GA %s %s" % (tag, "ok" if Dv == 0 else "FAIL")] += 1
                            if Dv != 0 and "plain" in tag and "disjoint" in tag and len(ex) < 8: ex.append((tag, q.C, x, y, p1[2], p1[7], p2[2], p2[7], Dv))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("F failure", e)
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
