"""L23 M33: the two finite/symbolic inputs that close the write-up gaps of Lemma 7.3 T1 (i = 1) and T2 (REPORT sec. 5.3).

(SYM) [proved, sympy, exact; POLY: degree 1 in the Gaussian integers v21, v32 (v13 = -v21 - v32)]
  For each rotation (i,j,k) of (1,2,3), with w_i = (v_kj - i v_kj)/2 the Def. 7.1 offset of T_i^+ (T_i^- at -w_i), the
  centroid offsets of the four right tiles (e.leftdecomp)
      R_i^0 = T_i^+ + v_0k,  R_i^1 = T_i^+ - v_0j,  R_i^2 = T_i^- - v_0k,  R_i^3 = T_i^- + v_0j
  relative to cent(T_0) are permuted by multiplication by i, as the 4-cycle t -> t+1 (mod 4).
  Also: the T_i^+/T_i^- offsets are +-w_i (point symmetry about cent(T_0)).
(RING) [proved, finite, on Claim 7.7's quotient graph G, the same for every generic circle (P3)]
  The neighbours, at nonzero lattice offset, of the six tiles at offset 0 (T_0's cluster) are exactly the 12
  placements of the R_i^t. So every tile of the tilde tiling that meets T_0 without being one of its pieces is
  contained in S = union of the R_i^t.
Usage: python3 annals_t12.py"""
import sys
import sympy as sp
import annals_77graph as G
import annals_tiles73 as A7

def sym():
    a, b, c, d = sp.symbols('a b c d', integer=True); I = sp.I
    v21 = a + I * b; v32 = c + I * d; v13 = -v21 - v32
    vi0 = {1: v13 - I * v21, 2: v21 - I * v32, 3: v32 - I * v13}; v0 = {m: I * vi0[m] for m in vi0}
    vkj = {1: v32, 2: v13, 3: v21}
    ok = True
    assert sp.expand(sum(vi0.values())) == 0
    for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        w = (vkj[i] - I * vkj[i]) / 2
        offs = [w + v0[k], w - v0[j], -w - v0[k], -w + v0[j]]
        perm = [[t2 for t2, o2 in enumerate(offs) if sp.expand(I * o - o2) == 0] for o in offs]
        good = perm == [[1], [2], [3], [0]]
        ok &= good
        print("SYM i=%d: i * offset(R_i^t) = offset(R_i^{t+1}): %s  %s" % (i, perm, "PASS" if good else "FAIL"))
    return ok

def ring():
    names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
    edges = set()
    for (x, y) in E:
        (a, la), (b, lb) = G.place[x], G.place[y]; dd = G.add(lb, G.neg(la))
        edges.add((a, b, dd)); edges.add((b, a, G.neg(dd)))
    N = {(b, dd) for (a, b, dd) in edges if dd != (0, 0)}
    Rset = {v for k, v in G.place.items() if k[0] == "R"}
    good = N == Rset
    print("RING: cluster neighbours at nonzero offset = %d, R placements = %d, equal: %s  %s" % (len(N), len(Rset), N == Rset, "PASS" if good else "FAIL"))
    return good

if __name__ == "__main__":
    r = sym() & ring()
    print("# RESULT", "PASS" if r else "FAIL"); sys.exit(0 if r else 1)
