r"""L26 test 10: where DIAG meets Ford pieces (the gap (DF) of lines/L25/CHAINS.md sec. 2.3).

Wraps L25's DIAG (l25common.diag) and runs L25's own K2 and (M) proofs (k2proof.py, mproof.py) unchanged. At every
S-step whose decomposed piece F is a Ford tile (a q x q block), it records:
  nF     the number of squares F owns at x;
  split  whether F's squares at x lie in two different subtiles of F (nF = 2 and split = the Ford corner
         configuration (DF) excludes);
  pos    x in F's own block coordinates: the side of dF it lies on, its distance to the nearest seam end of F on that
         side, and whether the partner P lies across dF at x or inside F's bounding box;
  pc     the partner's circle relative to F's parents (q_a block, q_b block, unit);
  how    how the pair arose: the previous DIAG step (R, S, or the initial pair).
Usage: python3 cmp_df.py K [k2|m|both]    (needs lines/L25, lines/L23 next to lines/L26)
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L25"))
import l25common as LC
from l25common import sqs_at, subs_of, kind_of, verts_of, interior_boundary

ST = Counter(); EX = []
PL = {}     # Ford circle -> list of (i, s, dD, dS, failing set of x relative to the canonical tile)

def mi(z): return (z[1], -z[0])

def placements(W, C):
    """the 2 x 4 S-adjacent placements of the parents of Ford circle C next to its canonical tile (as in L25
    lemma96.py), with the vertices where L25's 9.6D S-step fails (the Ford corner configurations)."""
    if C in PL: return PL[C]
    import annals_odo as AO
    from fractions import Fraction as Fr
    q = W.quads[C]; h0 = LC.place(q, (0, 0), (0, 0)); subs0 = subs_of(h0)
    vs, as_ = AO.vi0(q); out = []
    for i in range(3):
        Ci = q.P[i]
        if Ci[0] == 0: continue
        Pi = W.get(Ci)
        sv = LC.ga(vs[i], LC.gi(vs[i])); sa = LC.ga(as_[i], mi(as_[i]))
        for s in range(4):
            dv, da = sv, sa
            for _ in range(s): dv = LC.gi(dv); da = mi(da)
            tt = LC.gs(LC.ga(q.D, dv), Pi.D)
            t = (tt[0] // 2, tt[1] // 2)
            Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2))
            al = (int(Sh[0] - Pi.S[0]), int(Sh[1] - Pi.S[1]))
            h = LC.place(Pi, t, al)
            fail = set()
            for x in h[4] & h0[4]:
                sq = sqs_at(x)
                for (a_, b_) in LC.DIAGS:
                    if sq[a_] in h0[3] and sq[b_] in h[3]:
                        if not any(W.rel(k, h) & {"L*", "R", "S"} for (k, _) in subs0 if sq[a_] in k[3]): fail.add(x)
            out.append((i, s, LC.gs(h[1], h0[1]), (h[2][0] - h0[2][0], h[2][1] - h0[2][1]), fail))
    PL[C] = out
    return out
_orig = LC.diag

def bbox(sq):
    xs = [s[0] for s in sq]; ys = [s[1] for s in sq]
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1

def classify(W, F, P, x, how):
    sq4 = sqs_at(x)
    own = [s for s in sq4 if s in F[3]]
    nF = len(own)
    ks = [k for (k, lab) in subs_of(F) if any(s in k[3] for s in own)]
    owners = set()
    for s in own:
        owners.add(tuple(sorted(id(k) for k in ks if s in k[3])))
    split = nF >= 2 and len({frozenset(o) for o in owners}) >= 2 and not any(all(s in k[3] for s in own) for k in ks)
    x0, y0, x1, y1 = bbox(F[3]); q = x1 - x0
    a, b = x[0] - x0, x[1] - y0
    side = ("bottom" if b == 0 else "top" if b == q else "left" if a == 0 else "right" if a == q else "interior")
    # seam ends of F on dF: vertices of dF whose F-squares lie in two subtiles
    ends = []
    for v in interior_boundary(F[3])[1]:
        o = [s for s in sqs_at(v) if s in F[3]]
        if len(o) == 2 and not any(all(s in k[3] for s in o) for (k, _) in subs_of(F)): ends.append(v)
    dist = min((abs(v[0] - x[0]) + abs(v[1] - x[1]) for v in ends), default=-1)
    pq = P[0][0]
    rel = "unit" if pq == 1 else ("larger parent" if pq * 4 > F[0][0] else "smaller parent")
    nP = sum(1 for s in sq4 if s in P[3])
    # identify the partner's placement class (i, s) relative to F, and x relative to F's canonical tile
    q = W.quads[F[0]]; tF = F[5]
    dD = LC.gs(P[1], F[1]); dS = (P[2][0] - F[2][0], P[2][1] - F[2][1])
    cls = [(i, s_, fail) for (i, s_, D_, S_, fail) in placements(W, F[0]) if D_ == dD and S_ == dS]
    xr = LC.gs(x, tF)
    if not cls: ST["Ford S-step: partner matches no canonical S placement"] += 1
    for (i, s_, fail) in cls:
        ST["Ford S-step: placement class (parent %d, rotation %d) | x is a 9.6D-failure (corner) vertex: %s" % (
            i, s_, xr in fail)] += 1
        if fail and xr not in fail:
            ST["  ... at a placement that HAS corner vertices; x is %s" % ("one of its seam-end vertices" if split else "elsewhere")] += 1
    key = "Ford S-step | F owns %d | split %s | x on %s | dist to seam end %s | partner %s owns %d | via %s" % (
        nF, split, side, min(dist, 3) if dist >= 0 else "none", rel, nP, how)
    ST[key] += 1
    if split and len(EX) < 5: EX.append((F[0], P[0], x, how))

def diag(W, pA, pB, sA, sB, trace=None, depth=0):
    r = W.rel(pA, pB)
    how = trace[-1][3] if trace else "initial"
    if "L*" not in r and "R" not in r and "S" in r:
        F, P = (pA, pB) if pA[0][0] > pB[0][0] else (pB, pA)
        if kind_of(W, F[0]) == "ford":
            x = next(iter(set(verts_of({sA})) & set(verts_of({sB}))))
            classify(W, F, P, x, how)
    if trace is None: trace = []
    return _orig(W, pA, pB, sA, sB, trace, depth)

LC.diag = diag

def main():
    K = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else "both"; t0 = time.time()
    if which in ("k2", "both"):
        import k2proof; sys.argv = ["k2proof.py", K]; k2proof.diag = diag; k2proof.main()
    if which in ("m", "both"):
        import mproof; sys.argv = ["mproof.py", K]; mproof.diag = diag; mproof.main()
    print("=== DF instrumentation")
    for k in sorted(ST): print("  ", k, ST[k])
    for e in EX: print("split Ford seam end reached (a 9.6D success, not a corner configuration):", e)
    print("time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
