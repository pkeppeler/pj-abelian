"""Model patch outlines for one seam gap, built only from contact points and the LPS Apollonian-curve recursion
(LPS Lemma 6.1: arc from p1 to p2 with end-tangent intersection c; splitting point = centroid(p1, p2, c), tangent there
parallel to p1p2; recurse on (p1, c1, s), (s, c2, p2)). End tangents: LPS Thm 5.5 (parent i at its contact with j:
physical angle arg(C_j - C_i)/2), checked against true gasket contacts in lps_check3.py.

Outputs patch_outlines.json with, for side P (and Y) of the seam gap [a, b] = [-1, 0]:
  * 'patch_m': closed outline of the P_m patch (m = -1/2): arc facing the acute gap (a, m, b), then the boundary facing
    G(m, b) (chain of contacts z_{m, c'_j}, c'_j -> m from the right, joined by arcs of the chain fills), down to S(m),
    then up the boundary facing G(a, m);
  * 'bdry_a': boundary of P_a facing G(a, b), from z_ab to S(a);   'bdry_b': boundary of P_b facing G(a, b), z_ab to S(b);
  * 'fill_hex': the LPS fill hexagons of the acute gaps used, and the three fill-region boundary arcs of (a, m, b).
Usage: python3 patch_outline.py [a_num a_den b_num b_den] [chain_len]"""
import json, sys
import numpy as np
from fractions import Fraction as Fr
from l10core import SeamPath, gap
from lps_check import circ, med
from lps_check2 import tangent_line_intersect
s = SeamPath()
def ang(v): return np.arctan2(v[1], v[0])
def arc(p1, c, p2, depth=7):
    if depth == 0: return [p1, p2]
    sp = (p1 + p2 + c) / 3; d = p2 - p1
    c1 = tangent_line_intersect(sp, ang(d), p1, ang(c - p1)); c2 = tangent_line_intersect(sp, ang(d), p2, ang(c - p2))
    return arc(p1, c1, sp, depth - 1)[:-1] + arc(sp, c2, p2, depth - 1)
def parent_arc(F, i, j, k):
    """boundary arc of piece i facing the fill of the Farey triple {i, j, k}: from z_ij to z_ik."""
    pi, pj, pk = F(i), F(j), F(k)
    Ci, Cj, Ck = circ(pi)[0], circ(pj)[0], circ(pk)[0]
    zij, zik = gap(pi, pj)[0], gap(pi, pk)[0]
    c = tangent_line_intersect(zij, ang(Cj - Ci) / 2, zik, ang(Ck - Ci) / 2)
    return arc(zij, c, zik)
def chain_boundary(F, x, other, n):
    """boundary of piece x facing the seam gap between x and its Farey neighbour 'other': from z_{x,other} toward S(x)
    through the contacts with the chain d_1 = x (+) other, d_{j+1} = x (+) d_j."""
    pts = []; d = other
    for _ in range(n):
        dn = med(x, d)
        pts += parent_arc(F, x, d, dn)[:-1]
        d = dn
    pts.append(gap(F(x), F(d))[0]); pts.append(s.S(x))
    return pts
def main():
    a, b = (Fr(int(sys.argv[1]), int(sys.argv[2])), Fr(int(sys.argv[3]), int(sys.argv[4]))) if len(sys.argv) > 4 else (Fr(-1), Fr(0))
    n = int(sys.argv[5]) if len(sys.argv) > 5 else 12
    m = med(a, b); res = {"a": str(a), "m": str(m), "b": str(b), "coords": "(xi, eta), eta down, units of L"}
    for side, F in (("P", s.P), ("Y", s.Yp)):
        top = parent_arc(F, m, a, b)                       # z_am -> z_mb along the fill of (a, m, b)
        right = chain_boundary(F, m, b, n)                  # z_mb -> ... -> S(m)
        left = chain_boundary(F, m, a, n)[::-1]             # S(m) -> ... -> z_am
        outline = top[:-1] + right[:-1] + left
        R = {"patch_m": [list(map(float, p)) for p in outline],
             "bdry_a": [list(map(float, p)) for p in chain_boundary(F, a, b, n)],
             "bdry_b": [list(map(float, p)) for p in chain_boundary(F, b, a, n)],
             "fill_abm": {k: [list(map(float, p)) for p in parent_arc(F, *t)] for k, t in
                          (("arc_a", (a, b, m)), ("arc_m", (m, a, b)), ("arc_b", (b, m, a)))},
             "contacts": {"z_ab": list(map(float, gap(F(a), F(b))[0])), "z_am": list(map(float, gap(F(a), F(m))[0])),
                          "z_mb": list(map(float, gap(F(m), F(b))[0])), "S_a": list(map(float, s.S(a))),
                          "S_m": list(map(float, s.S(m))), "S_b": list(map(float, s.S(b)))},
             "piece_m": list(map(float, F(m)))}
        P = np.array(R["patch_m"])
        print(side, f"P_m patch outline: {len(P)} points, xi in [{P[:,0].min():.4f}, {P[:,0].max():.4f}], "
              f"eta in [{P[:,1].min():.4f}, {P[:,1].max():.4f}]; S(m) = {np.round(s.S(m), 4)}")
        A = np.array(R["bdry_a"]); print(side, f"  P_a boundary facing G(a,b): xi max {A[:,0].max():.4f} (S_xi(a) = {s.S(a)[0]:.4f})")
        res[side] = R
    json.dump(res, open(f"patch_outlines_{str(a).replace('/','_')}_{str(b).replace('/','_')}.json", "w"))
if __name__ == "__main__":
    main()
