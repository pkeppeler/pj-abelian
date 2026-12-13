"""L25: the C_i-string geometry at web points (the core of (M) / L23's (S2)).

For generic C0 (1 < c0 <= K), i = 1, 2, 3, T0' = T0 + v_i0 (left-lattice neighbour, slope shift a_i0). Let T_i be the
C_i tiling R_i^- + Lambda_{C_i}, with cent(R_i^-) = cent(T0) + (1 - i) v_i0 / 2 (Annals sec. 8; R_i^- is the start
of the C_i boundary string of T0).  For every vertex x in T0 n T0' (seam points AND seam ends), record:
  - the T_i-tiles owning the squares at x (each square lies in exactly one tile of the tiling T_i);
  - which of them are PIECES (iterated subtiles, any depth) of T0 or of T0' ("string tiles");
  - whether all piece-tiles at x are in one L*-class (one global extension; LAP Lemma 0);
  - the ownership pattern of x w.r.t. the C0 tiling (W22, W211 = triple point, W31, W13).
Classes:
  ALL     every T_i-tile at x is a piece of T0 or T0' (so they cover all four squares)
  DIAG    not ALL, but piece-tiles at x own two opposite squares (string pair covers Nbar(x))
  NONE    the piece-tiles at x own no opposite pair
and for each, whether the piece-tiles form one L*-class.
Usage: python3 strings.py K
"""
import sys, time
from collections import Counter, defaultdict
from l25common import *
import annals_odo as AO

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

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); ex = []
    repcache = {}
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        T0 = place(q, (0, 0), (0, 0))
        vs, as_ = AO.vi0(q)
        P0 = all_pieces(T0)
        for i in range(3):
            Ci = q.P[i]
            Pi = W.get(Ci)
            v, a = vs[i], as_[i]
            T1 = place(q, v, a)
            P1 = all_pieces(T1)
            # R_i^- placement (squares only): doubled centroid D0 + (v - i v)
            iv = gi(v)
            DR = ga(q.D, gs(v, iv))
            dd = gs(DR, Pi.D)
            assert dd[0] % 2 == 0 and dd[1] % 2 == 0, "R_i^- not integral"
            tR = (dd[0] // 2, dd[1] // 2)
            # square -> T_i tile (by Lambda_{C_i} class of square)
            if Ci not in repcache:
                if Ci[0] == 1:
                    repcache[Ci] = None
                else:
                    wv, _ = AO.vi0(W.quads[Ci]); w1, w2 = wv[0], wv[1]
                    det = w1[0] * w2[1] - w1[1] * w2[0]
                    def cls(s, w1=w1, w2=w2, det=det):
                        a_ = (s[0] * w2[1] - s[1] * w2[0]) % det; b_ = (w1[0] * s[1] - w1[1] * s[0]) % det
                        return (a_, b_)
                    rep = {cls(s): s for s in Pi.sq}
                    assert len(rep) == Ci[0]
                    repcache[Ci] = (cls, rep)
            def tile_of(s):
                y = gs(s, tR)
                if repcache[Ci] is None: return gs(y, (0, 0))   # unit: tile = the square itself
                cls, rep = repcache[Ci]
                r = rep[cls(y)]
                return gs(y, r)          # lambda
            # pieces of circle C_i in T_i, by lambda
            pc = {}
            for p in P0 + P1:
                if p[0] != Ci: continue
                lam = gs(p[5], tR)
                if repcache[Ci] is not None:
                    cls, rep = repcache[Ci]
                    if cls(lam) != cls((0, 0)): continue
                pc.setdefault(lam, []).append(p)
            seam = T0[4] & T1[4]
            for x in seam:
                sq = sqs_at(x)
                inT = [0 if s in T0[3] else 1 if s in T1[3] else 2 for s in sq]
                n0, n1, n2 = inT.count(0), inT.count(1), inT.count(2)
                pat = "W%d%d%s" % (max(n0, n1), min(n0, n1), "+%d" % n2 if n2 else "")
                tiles = [tile_of(s) for s in sq]
                ispiece = [tiles[k] in pc for k in range(4)]
                pieces_at = []
                for k in range(4):
                    if ispiece[k]: pieces_at += pc[tiles[k]]
                # L* class: all pieces at x pairwise L* or equal placement
                onecls = all(p is r or (p[1] == r[1] and p[2] == r[2]) or W.lstar(p, r) for p in pieces_at for r in pieces_at)
                if all(ispiece): cl = "ALL"
                elif any(ispiece[k] and ispiece[(k + 2) % 4] for k in range(4)): cl = "DIAG"
                else: cl = "NONE"
                st["%s %s %s %s" % ("ci=1" if Ci[0] == 1 else "ci>1", pat, cl, "one-class" if onecls else "MULTI")] += 1
                if (cl == "NONE" or (pat == "W31" and cl == "DIAG")) and len([e for e in ex if e[0] == pat + cl]) < 4:
                    ex.append((pat + cl, q.C, q.P, i, x, inT, [str(t) for t in tiles], ispiece))
                if False:
                    ex.append((q.C, q.P, i, x, inT, [str(t) for t in tiles], ispiece))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("EX:", e)
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
