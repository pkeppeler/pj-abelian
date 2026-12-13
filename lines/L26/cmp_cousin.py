r"""L26 test 4: local twins of the SG / SE configurations among cousin pairs (the obstruction of COMPARE.md sec. 6).

For generic C0 <= K, pieces = T0, its six neighbours and their hierarchies to depth DMAX (L24 seamend.tree). For every
two touching pieces p1, p2 (neither an ancestor of the other, no common square) and every vertex x near T0 at which
the four squares are all owned by p1 or p2 (n1 + n2 = 4, n_i >= 1), put D = G_p2 - G_p1. Then (Lemma F0 applied to
both pieces) D = 0 on T(p1) n T(p2), Lap D(x) = Lap G_p2(x) - Lap G_p1(x) = 0, so the values of D at the neighbours
of x off T(p1) n T(p2) sum to 0. Tabulated: the split (n1, n2), whether p1, p2 lie in the same tile or across the
web, and the multiset of those values. A pattern other than all-zero is a configuration that satisfies every local
datum a comparison argument can use (integrality, the zero set, the flux identity, both Laplacians) but where the
values are not 0.
Usage: python3 cmp_cousin.py K [DMAX=2]
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *
import seamend as SEm

def main():
    K = int(sys.argv[1]); dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2; t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        SEm.base[0] = 0
        Ps = SEm.tree(q, (0, 0), (0, 0), 0, "T0", dmax)
        for (u, al, beta) in q.nb: Ps += SEm.tree(q, u, al, beta, "nb", dmax)
        byid = {p[0]: p for p in Ps}
        def anc(p):
            a = set(); cur = p[1]
            while cur is not None: a.add(cur); cur = byid[cur][1]
            return a
        def root_of(p):
            cur = p
            while cur[1] is not None: cur = byid[cur[1]]
            return cur[0]
        A = {p[0]: anc(p) for p in Ps}
        V = {p[0]: verts_of(p[6]) for p in Ps}
        near = set(q.h)
        at = {}
        for p in Ps:
            for x in V[p[0]] & near: at.setdefault(x, []).append(p)
        def G(p, y):
            Gc = globs[p[2]]; return Gc(gs(y, p[3])) + dot(p[4], y) + p[5]
        g = globs[q.C]
        # GHOST: every piece P, x in dT(P) near T0 with Lap g(x) = 1 and exactly two neighbours off T(P):
        # u_P = G_P - g sums to 0 there (Lemma F0); tabulate the pair of values, P's square count at x, and whether
        # the configuration is an SG one (P a subtile of a level-0 tile owning all of that tile's squares at x).
        for p in Ps:
            for x in V[p[0]] & near:
                offp = [ga(x, e) for e in N4 if ga(x, e) not in V[p[0]]]
                if len(offp) != 2 or lap_at(g, x) != 1: continue
                vals = tuple(sorted(int(G(p, z) - g(z)) for z in offp))
                sq4 = sqs_at(x); n = sum(1 for s in sq4 if s in p[6])
                par = byid[p[1]] if p[1] is not None else None
                sg = par is not None and par[1] is None and all((s in p[6]) for s in sq4 if s in par[6])
                st["GHOST depth %d | P owns %d square(s) at x | %s | u_P at the two off-T(P) neighbours %s" % (
                    p[7], n, "SG config" if sg else "not SG", vals)] += 1
                if any(vals) and len(ex) < 6:
                    ex.append(("GHOST", q.C, "x", x, "P", p[2], "depth", p[7], "off", offp, "u", vals,
                               "owners at x", [[pp[2] for pp in at.get(x, []) if s in pp[6]] for s in sq4]))
        for x, ps in at.items():
            sq4 = sqs_at(x)
            for i in range(len(ps)):
                for j in range(len(ps)):
                    if i == j: continue
                    p1, p2 = ps[i], ps[j]
                    if p1[0] in A[p2[0]] or p2[0] in A[p1[0]] or p1[6] & p2[6]: continue
                    n1 = sum(1 for s in sq4 if s in p1[6]); n2 = sum(1 for s in sq4 if s in p2[6])
                    if n1 + n2 != 4 or n1 == 0 or n2 == 0: continue
                    if root_of(p1) == root_of(p2) and p1[1] == p2[1]: rel = "siblings"
                    elif root_of(p1) == root_of(p2): rel = "same tile, cousins"
                    else: rel = "across web"
                    off = [ga(x, e) for e in N4 if not (ga(x, e) in V[p1[0]] and ga(x, e) in V[p2[0]])]
                    vals = tuple(sorted(int(G(p2, z) - G(p1, z)) for z in off))
                    lD = lap_at(lambda z: G(p2, z) - G(p1, z), x)
                    tag = "split (n1,n2)=(%d,%d) | %s | depths (%d,%d) | Lap D(x)=%d | D off common footprint %s" % (
                        n1, n2, rel, p1[7], p2[7], lD, vals)
                    st[tag] += 1
                    if any(vals) and len(ex) < 6 :
                        ex.append((q.C, "x", x, "p1", p1[2], "depth", p1[7], "p2", p2[2], "depth", p2[7], rel,
                                   "off", off, "D", vals, "sq", [(s in p1[6], s in p2[6]) for s in sq4], "x in T0 interior", x in interior_boundary(q.sq)[0]))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("example", e)
    print("K =", K, "DMAX =", dmax, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
