r"""L26 test 13: the Ford corner configurations of (CJ), with odometer values.

For every actual corner configuration (F, P, x) of cmp_cc.py (generic C0 <= K), this computes:
- the single exit y of F at x (F owns two squares on one side of x);
- delta = G_F(y) - G_P(y), with G = the global extension of a piece normalised by G = g on its footprint;
- Lap g(x), for g = g_{C0}.
Lemma 1 for F (x ∈ ∂F, W for F's circle) gives Lap g(x) = 1 - delta, because g(y) = G_P(y). The script checks that
identity and tabulates delta by the class (end E2/E4 in F's own frame, which outside square P owns, F's circle).
Values come from L24's builder (l24common, on L23's annals_odo), pieces from L25's l25common. Both use the same
canonical frames.
Usage: python3 cmp_cj.py K
"""
import sys, os, time
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L25")); sys.path.insert(0, os.path.join(HERE, "..", "L24"))
import l25common as LC
from l25common import sqs_at, subs_of, kind_of, interior_boundary
import annals_odo as AO
import l24common as L24
import cmp_df as DF

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = LC.World(K)
    quads, units, globs, laps, fd, get = L24.build_all(K)
    st = Counter(); ex = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        g = globs[q.C]
        vs, as_ = AO.vi0(q)
        roots = [LC.place(q, (0, 0), (0, 0))]
        for v, a in zip(vs, as_):
            for sg in (1, -1): roots.append(LC.place(q, (sg * v[0], sg * v[1]), (sg * a[0], sg * a[1])))
        pieces = []
        def rec(p):
            pieces.append(p)
            for (k, lb) in subs_of(p): rec(k)
        for r in roots: rec(r)
        index = defaultdict(list)
        for p in pieces: index[(p[0], p[1], p[2])].append(p)
        def G(p, z):
            v0 = next(iter(p[4]))
            Gc = globs[p[0]]
            b = g(v0) - (Gc(LC.gs(v0, p[5])) + LC.dot(p[6], v0))
            return Gc(LC.gs(z, p[5])) + LC.dot(p[6], z) + b
        for F in pieces:
            if F[0][0] <= 1 or kind_of(W, F[0]) != "ford": continue
            for (i, s, dD, dS, fail) in DF.placements(W, F[0]):
                if not fail: continue
                key = (W.quads[F[0]].P[i], LC.ga(F[1], dD), (F[2][0] + dS[0], F[2][1] + dS[1]))
                for P in index.get(key, []):
                    if P[3] & F[3]: continue
                    for xr in fail:
                        x = LC.ga(xr, F[5])
                        sq = sqs_at(x)
                        if sum(1 for z in sq if z in F[3]) != 2 or sum(1 for z in sq if z in P[3]) != 1: continue
                        outs = [LC.ga(x, e) for e in LC.N4 if LC.ga(x, e) not in F[4]]
                        if len(outs) != 1: st["F has %d exits at x" % len(outs)] += 1; continue
                        y = outs[0]
                        if y not in P[4]: st["exit y not in T(P)"] += 1; continue
                        delta = int(G(F, y) - G(P, y))
                        lg = L24.lap_at(g, x)
                        st["identity Lap g(x) = 1 - delta: %s" % (lg == 1 - delta)] += 1
                        jP = [j for j in range(4) if sq[j] in P[3]][0]
                        st["class: F = %s, rotation class (i=%d, s=%d), P owns square %s | delta = %d" % (
                            F[0], i, s, "NE NW SW SE".split()[jP], delta)] += 1
                        st["SUMMARY delta = %d, Lap g(x) = %d" % (delta, lg)] += 1
                        # delta = [G_F - G_E'](y) + [G_E' - G_P](y): E' = F's sub-block owning the square next to P's.
                        # The first term is FD-SG's same-sign value; the second is 0 by Lemma 0 if P is L* to E'.
                        adj = [j for j in range(4) if sq[j] in F[3] and (j - jP) % 4 in (1, 3)][0]
                        Ep = [k for (k, lb) in subs_of(F) if sq[adj] in k[3]][0]
                        t1 = int(G(F, y) - G(Ep, y)); t2 = int(G(Ep, y) - G(P, y))
                        st["split: [G_F - G_E'](y) = %d (FD-SG), [G_E' - G_P](y) = %d, P L* E': %s" % (t1, t2, W.lstar(P, Ep))] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
