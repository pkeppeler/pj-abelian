"""L25: (M) in chain form by the diagonal-pair descent, tested at every web point.

For generic C0 (1 < c0 <= K) and x in dT0: the tiles of T0 + Lambda at x are T0 and some of its six left-lattice
neighbours T0' = T0 + u (placed with the odometer translation of Lemma 10.1). For every diagonal (s in T0, s' in T0')
at x, search descendants A1 of T0, B1 of T0' (depth 1..d, PROPER pieces) owning s, s', with (A1, B1) admissible
(L*, R, S) and DIAG succeeding. Report, per x, the smallest depth pair found, its relation, and failures.
Usage: python3 webdiag.py K [d] [--fd]
"""
import sys, time
from collections import Counter
from l25common import *
import annals_odo as AO
from k2diag import descendants, check_chain

def main():
    K = int(sys.argv[1]); d = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 2
    t0 = time.time()
    W = World(K)
    st = Counter(); ex = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        fd = W.is_fd(q)
        if fd and "--fd" not in sys.argv: continue
        T0 = place(q, (0, 0), (0, 0))
        vs, as_ = AO.vi0(q)   # Lemma 10.1 / 5.2: the six left-lattice neighbours, slope shift a_i0
        nbs = [place(q, gk(sg, v), gk(sg, a)) for v, a in zip(vs, as_) for sg in (1, -1)]
        inn, bd = interior_boundary(q.sq)
        tiles = [T0] + nbs
        dT = [[(p, pa) for (p, pa) in descendants(N, d) if pa] for N in tiles]
        for x in bd:
            sq = sqs_at(x)
            best = None
            ntiles = 1 + sum(1 for N in nbs if any(s in N[3] for s in sq))
            for (i, j) in DIAGS:
                for m, M in enumerate(tiles):
                    if sq[i] not in M[3]: continue
                    for n, N in enumerate(tiles):
                        if sq[j] not in N[3]: continue
                        for (A1, pa) in dT[m]:
                            if sq[i] not in A1[3]: continue
                            for (B1, pb) in dT[n]:
                                if sq[j] not in B1[3]: continue
                                if A1[3] & B1[3]: continue   # nested or overlapping pieces
                                r = W.rel(A1, B1)
                                if not (r & {"L*", "R", "S"}): continue
                                try:
                                    Ap, Bp, dep = diag(W, A1, B1, sq[i], sq[j]); check_chain(Ap, Bp, x)
                                except DiagFail as e:
                                    st["diagfail " + str(e.args[0][0])] += 1; continue
                                key = (max(len(pa), len(pb)), len(pa) + len(pb))
                                if best is None or key < best[0]:
                                    best = (key, "".join(sorted(r)) + ("" if m != n else " same-tile"), 0 in (m, n))
            tag = "triple" if ntiles == 3 else "seam"
            if best is None:
                st[tag + " FAIL"] += 1
                if len(ex) < 10: ex.append((q.C, q.P, x, ntiles))
            else:
                st["%s depth%d %s%s" % (tag, best[0][0], best[1], "" if best[2] else " (pair avoids T0)")] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("FAIL:", e)
    print("K =", K, "d =", d, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
