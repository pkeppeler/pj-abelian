"""L23: compare the 18-tile layout {T_i^+-, R_i^t} of every circle with Annals Fig. f.righttile (tile4.tikz from the
arXiv source; pass its path). Adjacency = footprints share >= 2 vertices ("drawn adjacently": share a portion of
boundary). Reports circles whose layout differs from the figure (Weisfeiler-Lehman signature, vertex colour = T/R and
curvature rank) and pairs that meet in exactly ONE vertex (corner contacts, absent from the figure).
Scope: non-Ford, non-Diamond circles with two parents of curvature > 1 (the paper's c1 >= c2 > 1).
Usage: python3 annals_fig.py K [path/to/tile4.tikz | fig_tile4_adjacency.txt]  (default: the committed derived file)Lattice used: the R_i^t tiles are T_i^+- shifted by v_0i = i v_i0 (e.leftdecomp); nothing else is translated.
"""
import sys
from collections import Counter
import annals_odo as AO, annals_tiles73 as A7
from annals_odo import verts_of, gi, gk
def sig(tiles, rank, thr):
    names = sorted(tiles); Vs = {n: verts_of(tiles[n]) for n in names}
    E = [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if len(Vs[a] & Vs[b]) >= thr]
    one = [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if len(Vs[a] & Vs[b]) == 1]
    return A7.wl(names, E, rank), len(E), one
K = int(sys.argv[1])
_names, _E, _rank = A7.fig_from_txt(sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].endswith(".tikz") else A7.FIG_TXT) \
    if not (len(sys.argv) > 2 and sys.argv[2].endswith(".tikz")) else (None, None, None)
if _names is None:
    ft = A7.fig_graph(sys.argv[2])
    sizes = sorted({len(s) for lab, s in ft.items() if lab[0] == "T"}, reverse=True)
    fsig = sig(ft, {lab: (lab[0], sizes.index(len(s))) for lab, s in ft.items()}, 2)
else:
    fsig = (A7.wl(_names, _E, _rank), len(_E), [])
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
st = Counter(); bad = []
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    AO.build(q, get, Counter())
    if any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2: continue
    if sorted(p[0] for p in q.P)[1] <= 1: continue
    vs, _ = AO.vi0(q); v0 = [gi(v) for v in vs]
    nd = {u["lab"]: set(u["sq"]) for u in q.subs}
    tiles = {}
    for (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        P, M = nd[(i + 1, "+")], nd[(i + 1, "-")]
        sh = lambda T, u: {(x + u[0], y + u[1]) for (x, y) in T}
        tiles["T%d+" % (i + 1)] = P; tiles["T%d-" % (i + 1)] = M
        tiles["R%d0" % (i + 1)] = sh(P, v0[k]); tiles["R%d1" % (i + 1)] = sh(P, gk(-1, v0[j]))
        tiles["R%d2" % (i + 1)] = sh(M, gk(-1, v0[k])); tiles["R%d3" % (i + 1)] = sh(M, v0[j])
    cur = sorted({p[0] for p in q.P}, reverse=True)
    circ = {"1": q.P[0][0], "2": q.P[1][0], "3": q.P[2][0]}
    rank = {n: (n[0], cur.index(circ[n[1]])) for n in tiles}
    s = sig(tiles, rank, 2)
    st["circles"] += 1
    if s[0] == fsig[0]: st["layout = figure"] += 1
    else:
        st["layout != figure"] += 1
        if len(bad) < 12: bad.append((q.C, [p[0] for p in q.P], s[1], s[2]))
    if s[2]: st["circles with corner-only contacts"] += 1
print("figure: edges", fsig[1], "corner contacts", fsig[2])
for k in sorted(st): print("  ", k, st[k])
print("differing circles (C, parent curvatures, #edges, corner contacts):")
for b in bad: print("  ", b)
