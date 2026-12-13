"""L25: (M) in chain form, certificate that follows the written proof (CHAINS.md sec. 4) step by step.

Generic C0 (1 < c0 <= K). Every web point is Lambda-equivalent to a point x in dT0; the tiles of T0 + Lambda at x are
T0 and some of its six neighbours T0 +- v_i0 (placed with slope shift +- a_i0, Lemma 10.1 / 5.2).
  W31  some tile M owns exactly 3 squares at x.
         ONE   a subtile of M owns all 3: it is a one-member chain.                                       [proved]
         BS2   two subtiles of M own the 3 squares: S-related (BS, proved from Mass-Lemma runs + T6) -> DIAG.
         BS3   three subtiles own them: the end pair is a P-pair (T_1^s, T_2^s); X (C_2-subtile of T_1^s) owns
               T_1^s's square, opposite the T_2^s square, X R-related to T_2^s -> DIAG.                     [proved | T6]
  W22  two tiles, two squares each, seam direction i (tiles differ by +-v_i0):
         ALL   every C_i-tile (tiling R_i^- + Lambda_{C_i}) owning a square at x is an INTERIOR STRING TILE, i.e. a
               piece of one of the two tiles, and these pieces are pairwise L* (one chain) -> covers Nbar(x).
               c_i > 1: [proved | Lemmas 8.2, 9.7, 9.8, Thm 7.4]; c_i = 1: claim (U) [cert].
  W211 triple point (three tiles, 2 + 1 + 1). A = the 2-owner, B, C the 1-owners; (A, B) and (A, C) have different
       directions, at most one of which is a unit-parent direction (generic: at most one unit parent).
         END   for a pair (A, B) whose direction has c_i > 1: the two string pieces at x (the first interior tiles
               of the two strings) own opposite squares and are L*.                                    [proved | 8.2, 9.7, 9.8]
Usage: python3 mproof.py K
"""
import sys, time
from collections import Counter
from l25common import *
import annals_odo as AO

def own(P, x): return [i for i, s in enumerate(sqs_at(x)) if s in P[3]]

def all_pieces(p):
    """all iterated subtiles of p, each placement once (the overlapping twins T_1^+- share the subtree of Q, so a
    tree walk would repeat it at every level)."""
    out = []; st = [p]; seen = set()
    while st:
        y = st.pop()
        for (k, lab) in subs_of(y):
            key = (k[0], k[5], k[6])
            if key in seen: continue
            seen.add(key); out.append(k); st.append(k)
    return out

def covers(Ap, Bp, x):
    nb = [x] + [ga(x, d) for d in N4]
    return all(y in Ap[4] or y in Bp[4] for y in nb) and x in interior_boundary(Ap[3])[1] and not (Ap[3] & Bp[3])

class Seam:
    """the C_i string tiles of the seam T0 n (T0 + v_i0): for each vertex x of the seam, the C_i-tile of each square
    and the piece(s) of T0 / T0 + v_i0 equal to it (if any)."""
    def __init__(self, W, q, i, T0, P0, repcache):
        Ci = q.P[i]; Pi = W.get(Ci)
        vs, as_ = AO.vi0(q)
        v, a = vs[i], as_[i]
        self.T1 = T1 = place(q, v, a)
        P1 = all_pieces(T1)
        iv = gi(v); DR = ga(q.D, gs(v, iv)); dd = gs(DR, Pi.D)
        assert dd[0] % 2 == 0 and dd[1] % 2 == 0
        self.tR = tR = (dd[0] // 2, dd[1] // 2)
        if Ci not in repcache:
            if Ci[0] == 1: repcache[Ci] = None
            else:
                wv, _ = AO.vi0(W.quads[Ci]); w1, w2 = wv[0], wv[1]
                det = w1[0] * w2[1] - w1[1] * w2[0]
                def cls(s, w1=w1, w2=w2, det=det):
                    return ((s[0] * w2[1] - s[1] * w2[0]) % det, (w1[0] * s[1] - w1[1] * s[0]) % det)
                rep = {cls(s): s for s in Pi.sq}
                assert len(rep) == Ci[0]
                repcache[Ci] = (cls, rep)
        self.rc = repcache[Ci]; self.Ci = Ci
        self.pc = {}
        for p in P0 + P1:
            if p[0] != Ci: continue
            lam = gs(p[5], tR)
            if self.rc is not None and self.rc[0](lam) != self.rc[0]((0, 0)): continue
            self.pc.setdefault(lam, []).append(p)
    def tile_of(self, s):
        y = gs(s, self.tR)
        if self.rc is None: return y
        cls, rep = self.rc
        return gs(y, rep[cls(y)])
    def at(self, x):
        """per square at x: list of pieces equal to that C_i-tile (empty if the tile is not a piece)."""
        return [self.pc.get(self.tile_of(s), []) for s in sqs_at(x)]

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); bad = []; repcache = {}
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        st["circles"] += 1
        T0 = place(q, (0, 0), (0, 0))
        P0 = all_pieces(T0)
        vs, as_ = AO.vi0(q)
        seams = [Seam(W, q, i, T0, P0, repcache) for i in range(3)]
        nbr = {}
        for i in range(3):
            for sg in (1, -1):
                nbr[gk(sg, vs[i])] = (place(q, gk(sg, vs[i]), gk(sg, as_[i])), i, sg)
        inn, bd = interior_boundary(q.sq)
        def seam_lookup(lam, mu, x):
            """tiles T0 + lam, T0 + mu touching (mu - lam = +- v_i0): (i, x') with the pair = translate of
            (T0, T0 + v_i0) and x' the corresponding point."""
            d = gs(mu, lam)
            for i in range(3):
                if d == vs[i]: return i, gs(x, lam)
                if d == gk(-1, vs[i]): return i, gs(x, mu)
            raise RuntimeError("tiles not left-lattice adjacent")
        for x in bd:
            tiles = [((0, 0), T0)] + [(u, N[0]) for u, N in nbr.items() if own(N[0], x)]
            st["web points"] += 1
            try:
                three = [(u, M) for (u, M) in tiles if len(own(M, x)) == 3]
                if three:
                    u, M = three[0]
                    o = own(M, x)
                    ks = [k for (k, lab) in subs_of(M) if own(k, x)]
                    if any(len(own(k, x)) == 3 for k in ks):
                        st["W31 ONE"] += 1; continue
                    miss = [j for j in range(4) if j not in o][0]
                    e1, e2 = (miss + 1) % 4, (miss + 3) % 4
                    sq = sqs_at(x)
                    owners = [k for k in ks]
                    if len(owners) == 2:
                        kA = [k for k in ks if sq[e1] in k[3]][0]; kB = [k for k in ks if sq[e2] in k[3]][0]
                        assert "S" in W.rel(kA, kB), "BS: two boundary owners not S-related"
                        Ap, Bp, dep = diag(W, kA, kB, sq[e1], sq[e2]); assert covers(Ap, Bp, x)
                        st["W31 BS2"] += 1
                    else:
                        assert len(owners) == 3, "BS: more than 3 owners"
                        kA = [k for k in ks if sq[e1] in k[3]][0]; kB = [k for k in ks if sq[e2] in k[3]][0]
                        T1s, Tms = (kA, kB) if kA[0][0] > kB[0][0] else (kB, kA)
                        Xs = [k for (k, lab) in subs_of(T1s) if k[0] == Tms[0] and "R" in W.rel(k, Tms)
                              and any(sq[e] in k[3] for e in (e1, e2))]
                        assert Xs, "BS3: no X"
                        X = Xs[0]; eX = e1 if sq[e1] in X[3] else e2; eM = e2 if eX == e1 else e1
                        Ap, Bp, dep = diag(W, X, Tms, sq[eX], sq[eM]); assert covers(Ap, Bp, x)
                        st["W31 BS3"] += 1
                    continue
                if len(tiles) == 2:
                    (l0, A), (l1, B) = tiles
                    i, xp = seam_lookup(l0, l1, x)
                    S_ = seams[i]
                    pcs = S_.at(xp)
                    assert all(pcs), "W22: a C_i-tile at x is not a string piece"
                    flat = [p for L in pcs for p in L]
                    assert all(p is r or (p[1] == r[1] and p[2] == r[2]) or W.lstar(p, r) for p in flat for r in flat), "W22: not one class"
                    st["W22 ALL " + ("ci=1" if S_.Ci[0] == 1 else "ci>1")] += 1
                    continue
                assert len(tiles) == 3, "web point in more than 3 tiles"
                A = [(u, M) for (u, M) in tiles if len(own(M, x)) == 2]
                assert len(A) == 1
                (lA, MA) = A[0]
                ok = False; tried = []
                for (lB, MB) in tiles:
                    if lB == lA: continue
                    i, xp = seam_lookup(lA, lB, x)
                    S_ = seams[i]
                    if S_.Ci[0] == 1:
                        tried.append("unit"); continue
                    pcs = S_.at(xp)
                    sq_ok = any(pcs[j] and pcs[(j + 2) % 4] and any(W.lstar(p, r) for p in pcs[j] for r in pcs[(j + 2) % 4]) for j in range(4))
                    tried.append(sq_ok)
                    if sq_ok: ok = True; break
                assert ok, "W211: no non-unit direction with a diagonal string pair %s" % tried
                st["W211 END"] += 1
            except (AssertionError, DiagFail) as e:
                st["FAIL"] += 1
                if len(bad) < 20: bad.append((q.C, q.P, x, str(e)))
    for k in sorted(st): print("  ", k, st[k])
    for k in sorted(DIAG_STATS): print("   DIAG", k, DIAG_STATS[k])
    for b in bad: print("FAIL", b)
    print("K =", K, "time %.1fs" % (time.time() - t0))
    print("RESULT", "PASS" if not st["FAIL"] else "FAIL")

if __name__ == "__main__":
    main()
