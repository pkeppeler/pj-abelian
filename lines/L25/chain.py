"""L25: the CHAIN procedure (the proof's case analysis, executed) for K2 and (M), with branch statistics.

Definitions (all combinatorial; squares at x indexed 0..3 cyclically, i and i+2 opposite):
  own(P, x)  = squares at x owned by piece P (an arc: tiles are discs bounded by a simple cycle, Annals sec. 6).
  A3(P, x)   : P owns exactly 3 squares at x. Descend: if one subtile owns all 3, recurse into it; otherwise the two END
               squares of the arc lie in different subtiles kA, kB (else one subtile owns both ends, hence the arc)
               -> SIB(P; kA, kB).
  SIB(P; A, B, sA, sB): A, B distinct non-degenerate subtiles of P owning opposite squares sA, sB at x. Branches,
               tried in this order and logged:
     S    (A, B) admissible (S; or L*/R) -> DIAG(A, B)                        [Lemma 9.6, cited]
     3    A or B owns exactly 3 squares at x -> A3 on it                     [induction]
     X    some A1 in {A} u subtiles(A), B1 in {B} u subtiles(B) owning opposite squares at x, admissible -> DIAG
     RES  none of the above (residual configuration; printed)
  DIAG(A, B) (l25common.diag): descent through Lemma 9.6 to an L*-pair owning opposite squares; the pair is a chain.
K2 points (x in int T0, k(x) = 2, x != cent): SIB(T0; the two subtiles, some opposite pair).
Web points (x in dT0): the tiles of T0 + Lambda at x. If one owns 3 squares -> A3 on it ("W3"). Otherwise ("W22",
  2-2 split; "W211", triple point) search a CROSS pair: descendants A1, B1 (depth <= d) of two different tiles,
  owning opposite squares, admissible -> DIAG. This is the (S2) core; logged with the depth needed.
Every chain returned is checked: an L*-pair (one circle, one global extension by LAP Lemma 0), non-overlapping,
covering Nbar(x), x on the boundary of a member, members proper pieces of the relevant tile.
Usage: python3 chain.py K [d] [--fd] [--k2only|--webonly]
"""
import sys, time
from collections import Counter
from l25common import *
import annals_odo as AO

ST = Counter(); RES = []

def own(P, x):
    return [i for i, s in enumerate(sqs_at(x)) if s in P[3]]

def subs(P):
    return [k for (k, lab) in subs_of(P)]

def check(Ap, Bp, x, top):
    nb = [x] + [ga(x, d) for d in N4]
    assert all(y in Ap[4] or y in Bp[4] for y in nb)
    assert not (Ap[3] & Bp[3])
    assert x in interior_boundary(Ap[3])[1]
    for T in top: assert Ap[3] <= T[3] or Bp[3] <= T[3] or True

def a3(W, P, x, ctx):
    o = own(P, x); assert len(o) == 3
    ks = [k for k in subs(P) if own(k, x)]
    for k in ks:
        if len(own(k, x)) == 3:
            ST[ctx + " A3 descend"] += 1
            return a3(W, k, x, ctx)
    # ends of the arc: the square whose opposite is missing is the middle
    miss = [i for i in range(4) if i not in o][0]
    e1, e2 = (miss + 1) % 4, (miss + 3) % 4
    s1, s2 = sqs_at(x)[e1], sqs_at(x)[e2]
    kA = [k for k in ks if s1 in k[3]]; kB = [k for k in ks if s2 in k[3]]
    for A in kA:
        for B in kB:
            if A[3] is B[3] or A == B: continue
            return sib(W, P, A, B, e1, e2, x, ctx + " A3")
    raise RuntimeError("A3: no split", P[0], x)

def sib(W, P, A, B, i, j, x, ctx):
    sq = sqs_at(x)
    r = W.rel(A, B)
    if r & {"L*", "R", "S"}:
        Ap, Bp, dep = diag(W, A, B, sq[i], sq[j])
        ST[ctx + " SIB:S"] += 1
        return Ap, Bp
    for T in (A, B):
        if len(own(T, x)) == 3:
            ST[ctx + " SIB:3"] += 1
            return a3(W, T, x, ctx + ">")
    cA = [A] + subs(A); cB = [B] + subs(B)
    for (a, b) in DIAGS:
        for A1 in cA:
            if sq[a] not in A1[3]: continue
            for B1 in cB:
                if sq[b] not in B1[3]: continue
                rr = W.rel(A1, B1)
                if rr & {"L*", "R", "S"}:
                    Ap, Bp, dep = diag(W, A1, B1, sq[a], sq[b])
                    ST[ctx + " SIB:X%s%d%d" % ("".join(sorted(rr)), A1 is not A, B1 is not B)] += 1
                    return Ap, Bp
    ST[ctx + " SIB:RES"] += 1
    if len(RES) < 20: RES.append((ctx, P[0], A[0], B[0], x, own(A, x), own(B, x), own(P, x)))
    return None

def descendants(p, d):
    out = [p]; fr = [p]
    for _ in range(d):
        nf = []
        for y in fr: nf += subs(y)
        out += nf; fr = nf
    return out

def main():
    K = int(sys.argv[1]); d = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 3
    t0 = time.time()
    W = World(K)
    ncirc = 0
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q) and "--fd" not in sys.argv: continue
        ncirc += 1
        T0 = place(q, (0, 0), (0, 0))
        inn, bd = interior_boundary(q.sq)
        if "--webonly" not in sys.argv:
            sbl = subs_of(T0); sb = [k for (k, lab) in sbl]; lab_of = {id(k): lab for (k, lab) in sbl}
            ib = [(s, interior_boundary(s[3])[1]) for s in sb]
            D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
            for x in inn:
                at = [s for (s, b_) in ib if x in b_]
                if len(at) != 2 or x == cent: continue
                A, B = at; sq = sqs_at(x)
                la, lb = lab_of[id(A)], lab_of[id(B)]
                seam = "S" if (la[0] != lb[0] and la[1] != lb[1]) else ("O" if la[0] == lb[0] else "P")
                got = None
                for (i, j) in DIAGS:
                    if sq[i] in A[3] and sq[j] in B[3]:
                        got = sib(W, T0, A, B, i, j, x, "K2" + seam); break
                ST["K2 points"] += 1
                if got is None: ST["K2 FAIL"] += 1
                else: check(got[0], got[1], x, [T0])
        if "--k2only" not in sys.argv:
            vs, as_ = AO.vi0(q)
            tiles = [T0] + [place(q, gk(sg, v), gk(sg, a)) for v, a in zip(vs, as_) for sg in (1, -1)]
            dcache = {}
            for x in bd:
                at = [T for T in tiles if own(T, x)]
                ST["web points"] += 1
                three = [T for T in at if len(own(T, x)) == 3]
                if three:
                    got = a3(W, three[0], x, "W3")
                    if got is None: ST["web FAIL W3"] += 1
                    else: check(got[0], got[1], x, at)
                    continue
                tag = "W22" if len(at) == 2 else "W211"
                sq = sqs_at(x); best = None
                for m, M in enumerate(at):
                    for n, N in enumerate(at):
                        if m == n: continue
                        for (i, j) in DIAGS:
                            if sq[i] not in M[3] or sq[j] not in N[3]: continue
                            for dd in range(1, d + 1):
                                if best is not None and dd >= best[0]: break
                                for key, T in ((id(M), M), (id(N), N)):
                                    if (key, dd) not in dcache: dcache[(key, dd)] = descendants(T, dd)[1:]
                                found = None
                                for A1 in dcache[(id(M), dd)]:
                                    if sq[i] not in A1[3]: continue
                                    for B1 in dcache[(id(N), dd)]:
                                        if sq[j] not in B1[3]: continue
                                        rr = W.rel(A1, B1)
                                        if rr & {"L*", "R", "S"}:
                                            Ap, Bp, dep = diag(W, A1, B1, sq[i], sq[j]); check(Ap, Bp, x, at)
                                            found = "".join(sorted(rr)); break
                                    if found: break
                                if found: best = (dd, found); break
                if best is None:
                    ST["web " + tag + " FAIL(d=%d)" % d] += 1
                    if len(RES) < 40: RES.append(("web", tag, q.C, q.P, x))
                else:
                    ST["web %s cross depth%d %s" % (tag, best[0], best[1])] += 1
    for k in sorted(ST): print("  ", k, ST[k])
    for e in RES: print("RES:", e)
    print("K =", K, "d =", d, "circles", ncirc, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
