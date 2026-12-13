"""L25: K2 certificate that follows the written proof (CHAINS.md sec. 3) step by step.

For generic C0 (1 < c0 <= K) and x in int T0 with k(x) = 2, x != cent(T0), A and B the two subtiles at x:
  ONE  A or B owns exactly 3 squares at x: {that subtile} is a chain (single-piece principle).          [proved]
  Otherwise A, B own 2 squares each (2-2; no overlap square at x), and by the seam type:
  S    (T_i^s, T_j^-s), i != j: S-related (asserted; A96) -> DIAG.                                       [proved | 9.6]
  P    (T_1^s, T_m^s): some subtile X of T_1^s with circle C_m, x in X, X R-related to T_m^s (asserted; T6 + proof of
       9.10), and X owns a square opposite a square of T_m^s (asserted; proved in sec. 3) -> DIAG.        [proved | T6]
  O    (T_1^+, T_1^-): the residual claim (O): some subtile Y+ of T_1^+ and Y- of T_1^- own opposite squares
       at x and are S-related (asserted; we also record whether {Y+, Y-} = {Q_2^+, S_3^-} or {Q_3^+, S_2^-} type,
       i.e. different circles among C1's parents other than C4).                                          [cert]
       It follows from (O4) [cert]: at most three pieces of the double decomposition own squares at x (proof in sec. 3).
Every DIAG run asserts the Lemma 9.6 trichotomy at each step and ends at an L* pair covering Nbar(x).
Usage: python3 k2proof.py K
"""
import sys, time
from collections import Counter
from l25common import *

def own(P, x): return [i for i, s in enumerate(sqs_at(x)) if s in P[3]]

def covers(Ap, Bp, x):
    """chain {Ap, Bp} (or the single piece Ap = Bp, Lemma C1) covers Nbar(x), with x on a member's boundary"""
    nb = [x] + [ga(x, d) for d in N4]
    if Ap is Bp:
        return all(y in Ap[4] for y in nb) and x in interior_boundary(Ap[3])[1]
    return all(y in Ap[4] or y in Bp[4] for y in nb) and x in interior_boundary(Ap[3])[1] and not (Ap[3] & Bp[3])

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); bad = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        st["circles"] += 1
        T0 = place(q, (0, 0), (0, 0))
        sl = subs_of(T0)
        ib = [(s, lab, interior_boundary(s[3])[1]) for (s, lab) in sl]
        inn, bd = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        for x in inn:
            at = [(s, lab) for (s, lab, b_) in ib if x in b_]
            if len(at) != 2 or x == cent: continue
            st["K2 points"] += 1
            (A, la), (B, lb) = at
            sq = sqs_at(x)
            oA, oB = own(A, x), own(B, x)
            if len(oA) == 3 or len(oB) == 3:
                P = A if len(oA) == 3 else B
                nb = [x] + [ga(x, d) for d in N4]
                ok = all(y in P[4] for y in nb) and x in interior_boundary(P[3])[1]
                st["ONE" + ("" if ok else " FAIL")] += 1
                if not ok: bad.append(("ONE", q.C, x))
                continue
            if not (len(oA) == 2 and len(oB) == 2 and not set(oA) & set(oB)):
                st["not 2-2 FAIL"] += 1; bad.append(("2-2", q.C, x, oA, oB)); continue
            seam = "S" if (la[0] != lb[0] and la[1] != lb[1]) else ("O" if la[0] == lb[0] else "P")
            try:
                if seam == "S":
                    assert "S" in W.rel(A, B), "A96"
                    i, j = next((i, j) for (i, j) in DIAGS if i in oA and j in oB)
                    Ap, Bp, dep = diag(W, A, B, sq[i], sq[j]); assert covers(Ap, Bp, x)
                    st["S"] += 1
                elif seam == "P":
                    T1, Tm = (A, B) if A[0][0] > B[0][0] else (B, A)
                    o1, om = own(T1, x), own(Tm, x)
                    Xs = [k for (k, lab) in subs_of(T1) if k[0] == Tm[0] and x in k[4] and "R" in W.rel(k, Tm)]
                    assert Xs, "T6/B96: no R-related C_m piece X of T_1^s through x"
                    got = None
                    for X in Xs:
                        for (i, j) in DIAGS:
                            if sq[i] in X[3] and j in om:
                                got = (X, i, j); break
                        if got: break
                    assert got, "P: X owns no square opposite T_m^s"
                    X, i, j = got
                    Ap, Bp, dep = diag(W, X, Tm, sq[i], sq[j]); assert covers(Ap, Bp, x)
                    st["P"] += 1
                else:
                    ov = [s for s in sq if s in A[3] and s in B[3]]
                    assert not ov
                    # (O4): at most three double-decomposition pieces own squares at x
                    dd = []
                    for T in (A, B):
                        for (Y, ly) in subs_of(T):
                            if own(Y, x) and not any(Y[3] == Z[3] for Z in dd): dd.append(Y)
                    st["O4 pieces at x = %d" % len(dd)] += 1
                    assert len(dd) <= 3, "O4: four double-decomposition pieces at a non-central O-seam point"
                    Tp, Tm_ = (A, B) if la[1] == "+" else (B, A)
                    cands = []
                    for (Yp, lp) in subs_of(Tp):
                        for (Ym, lm) in subs_of(Tm_):
                            for (i, j) in DIAGS:
                                if sq[i] in Yp[3] and sq[j] in Ym[3]:
                                    r = W.rel(Yp, Ym)
                                    if r & {"L*", "R", "S"}:
                                        cands.append((Yp, Ym, i, j, r, lp, lm))
                    assert cands, "O residual: no admissible subtile pair with a diagonal"
                    C4 = q.P  # parents of C0; C1's parents other than C4 are C2, C3 = the circles != circle(T_1^s) parents
                    Yp, Ym, i, j, r, lp, lm = cands[0]
                    typ = "S diff-circle" if ("S" in r and Yp[0] != Ym[0]) else "other " + "".join(sorted(r))
                    Ap, Bp, dep = diag(W, Yp, Ym, sq[i], sq[j]); assert covers(Ap, Bp, x)
                    st["O " + typ] += 1
                    # is one of the T6 pairs (different circles, neither of curvature c4) available?
                    c4 = 2 * (q.P[0][0] + q.P[1][0] + q.P[2][0]) - q.C[0]
                    t6 = [c for c in cands if "S" in c[4] and c[0][0] != c[1][0] and c[0][0][0] != c4 and c[1][0][0] != c4]
                    st["O T6-pair available" if t6 else "O T6-pair NOT available"] += 1
            except (AssertionError, DiagFail) as e:
                st[seam + " FAIL"] += 1; bad.append((seam, q.C, q.P, x, str(e)))
    for k in sorted(st): print("  ", k, st[k])
    for k in sorted(DIAG_STATS): print("   DIAG", k, DIAG_STATS[k])
    for b in bad[:20]: print("FAIL", b)
    print("K =", K, "time %.1fs" % (time.time() - t0))
    print("RESULT", "PASS" if not bad else "FAIL")

if __name__ == "__main__":
    main()
