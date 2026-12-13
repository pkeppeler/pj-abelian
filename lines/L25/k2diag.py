"""L25: K2 by the diagonal-pair descent (DIAG), tested on every k = 2 point.

For each generic C0 (1 < c0 <= K) and each x in int T0 with k(x) = 2, x != cent(T0) (k = number of non-degenerate
subtiles whose boundary contains x), let A, B be the two subtiles. Strategies, in order:
  D1  some diagonal (sA in A, sB in B) at x with (A, B) admissible (L*, R or S) and DIAG succeeding;
  D2  some pieces A1 of A, B1 of B (depth <= 2 below A, B; A1 = A or B1 = B allowed) owning a diagonal, admissible,
      DIAG succeeding.
DIAG ends at an L*-pair (A', B') owning opposite squares at x: {A', B'} is a chain covering Nbar(x) with
x on dA' (checked here: covering, boundary, non-overlap).  Counted by the type of the seam (A, B):
  S-seam (A, B S-adjacent), P-seam (T_1^s | T_m^s, same sign), O-seam (T_1^+ | T_1^-).
Usage: python3 k2diag.py K [--fd]
"""
import sys, time
from collections import Counter
from l25common import *

def descendants(p, d):
    """(piece, label path) for p and its descendants to depth d"""
    out = [(p, ())]; fr = [(p, ())]
    for _ in range(d):
        nf = []
        for (x, path) in fr:
            for (k, lab) in subs_of(x): nf.append((k, path + ("%d%s" % lab,)))
        out += nf; fr = nf
    return out

def check_chain(Ap, Bp, x):
    nb = [x] + [ga(x, d) for d in N4]
    assert all(y in Ap[4] or y in Bp[4] for y in nb), "chain does not cover Nbar(x)"
    assert not (Ap[3] & Bp[3]), "chain members overlap"
    assert x in interior_boundary(Ap[3])[1], "x not on the boundary of a member"

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); ex = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        fd = W.is_fd(q)
        if fd and "--fd" not in sys.argv: continue
        T0 = place(q, (0, 0), (0, 0))
        subs = subs_of(T0)
        ib = [(s, lab, interior_boundary(s[3])[1]) for (s, lab) in subs]
        inn, bd = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn:
            at = [(s, lab) for (s, lab, b_) in ib if x in b_]
            if len(at) != 2 or x == cent: continue
            (A, la), (B, lb) = at
            if la[0] != lb[0] and la[1] != lb[1]: seam = "S-seam"
            elif la[0] == lb[0]: seam = "O-seam"
            else: seam = "P-seam"
            sq = sqs_at(x)
            done = None
            for (i, j) in DIAGS:
                if sq[i] in A[3] and sq[j] in B[3]:
                    try:
                        Ap, Bp, dep = diag(W, A, B, sq[i], sq[j]); check_chain(Ap, Bp, x)
                        done = ("D1", dep); break
                    except DiagFail as e:
                        st["D1 diagfail " + seam + " " + str(e.args[0][0])] += 1
            if done is None:
                dA = descendants(A, 2); dB = descendants(B, 2)
                cands = []
                for (i, j) in DIAGS:
                    for (A1, pa) in dA:
                        if sq[i] not in A1[3]: continue
                        for (B1, pb) in dB:
                            if sq[j] not in B1[3]: continue
                            try:
                                Ap, Bp, dep = diag(W, A1, B1, sq[i], sq[j]); check_chain(Ap, Bp, x)
                                r = "".join(sorted(W.rel(A1, B1)))
                                cands.append((len(pa) + len(pb), ("%d%s" % la,) + pa, ("%d%s" % lb,) + pb, r, dep))
                            except DiagFail: pass
                if cands:
                    best = min(cands)
                    done = ("D2", best[4])
                    if "--detail" in sys.argv:
                        # name pieces by circle relation to q.P: X = circle index in parents of the top subtile
                        st["D2 %s best %s|%s %s" % (seam, "/".join(best[1]), "/".join(best[2]), best[3])] += 1
            if done is None:
                st[seam + " FAIL"] += 1
                if len(ex) < 10: ex.append((q.C, q.P, x, la, lb))
            else:
                st["%s %s" % (seam, done[0])] += 1
                st["descent steps %d" % done[1]] += 1
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("FAIL:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
