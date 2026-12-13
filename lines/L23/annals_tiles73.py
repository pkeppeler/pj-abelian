"""L23: machine check of Annals sec. 5 (Lemma 5.1), sec. 6 (hypotheses/side conditions of Lemma 6.1 as applied),
sec. 7 (Lemma 7.3 T1-T6, Claims 7.5-7.7, 7.9 and the L^+ path claim, Thm 7.4) on real tiles.
Uses annals_odo.py for the tree, the a/v vectors and the Def. 7.1 tiles (the tiles agree with lines/L20/gtiles.py,
checked by annals_odo.py --compare-gtiles).

Definitions (Annals sec. 7): dT = vertices of T with an incident square not in T; T1, T2 TOUCH if they share no square
and dT1 n dT2 is a simple path with >= 2 vertices (we take "simple path" = the induced subgraph of Z^2 on the vertex
set is a path; we also record whether that induced path uses an edge that is not a boundary edge of both tiles);
a degenerate tile (point p) touches T' iff p in dT'. A TOUCHING TRIPLE: pairwise touching, exactly one common
boundary vertex.

Checks per circle C0, 1 < c0 <= K:
  L51  Lemma 5.1 (a), (d) [v^2 = c_j w_i - c_i w_j and 2 v a = w_i + w_j for all six tangent pairs], (e) [all
       three rotations].
  T1   T0 is a disc, |T0| = c0; T0 minus T_i^+- is a disc that touches T_i^+- (degenerate: point in dT0).
  T2   T0 is 90-degree symmetric about its centroid.
  T3   (T0, T0 + v_i0, T0 - v_j0) touching triple, all rotations (i,j,k).
  T4   (T0, T0 + v_i0, T_i) touching triple, cent(T_i) - cent(T0) = (v_i0 + v_0i)/2.
  T5   (T0, T_i, T_j) touching triple, cent(T_i) - cent(T0) = (v_i0 + v_0i)/2, cent(T_j) - cent(T0) = (v_j0 - v_0j)/2.
  T6   [two parents > 1] the footprint inclusions: foot(T_1^s) n foot(T_m^s) in foot(X) for the piece X of T_1^s of
       circle C_m; foot(T1+) n foot(T1-) in foot(Q4) u U (foot X n foot Y), X a piece of T1+, Y a piece of T1-, of
       DIFFERENT circles in {C2, C3} (the paper's (Q2+ n S3-) and (Q3+ n S2-)).
  C75  Claim 7.5, generic form: every triple of pairwise intersecting tiles among {T_i^+-, R_i^t} (e.leftdecomp),
       not all T's, is a touching triple (unless all three are unit squares).
  C76  Q4 (piece of T1+) = S4 (piece of T1-) as square sets, Q4 = the T1+ n T1- overlap; generic triple check in the
       double decomposition {T2+-, T3+-, Q's, S's} (triples not inside one T1+-).
  C78  Claim 7.9: no square outside T1+ u T1- has a vertex in foot(Q4), unless |T3-| = |T2+| = 1 (we record the
       unit exceptions).
  LP   L^+ (edges of dQ4 with both incident squares in T1+) is the edge set of a path; L^+ u L^- = all edges of dQ4.
  C77  the tilde tiling (T1+ \\ Q4, T1-, T2+-, T3+- and their translates by L = i Lambda = span(v_0i)): squares distinct mod Lambda, total c0;
       every intersecting pair meets in a simple path with >= 2 vertices; no vertex in 4 tiles; average degree 6.
  T74  Thm 7.4: T0 + Lambda is a tiling, T0 meets exactly 6 translates, each in a simple path with >= 2 vertices.
  L61  footprint side conditions of Lemma 6.1: CHORD edges (both ends in foot(T), neither incident square in T) and
       PHANTOM squares (not in T, all four corners in foot(T)) for every tile and tilde tile.
  FIG  Weisfeiler-Lehman signature of the 18-tile intersection graph {T_i^+-, R_i^t} (vertex colour = T/R and the
       curvature rank of its circle) vs the graph of Annals Fig. f.righttile (tile4.tikz), if given with --fig.
Usage: python3 annals_tiles73.py K [--fig [path/to/tile4.tikz]]  (default: the committed fig_tile4_adjacency.txt) [--shard i n]  (checks circles with index = i mod n)
Lattices used: T3/T4/T74 use Lambda = span(v_i0); the R_i^t tiles use v_0i = i v_i0 (as e.leftdecomp); the tilde
tiling C77 uses L = i Lambda = span(v_0i). Sanity: C77 asserts no two placed tilde tiles share a square and total area c0.
"""
import sys, time
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of, interior_boundary

def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def cj(a): return (a[0], -a[1])

class Fail(Exception): pass
def need(c, *m):
    if not c: raise Fail(m)

def is_disc(sq):
    sq = set(sq)
    if not sq: return False
    s0 = next(iter(sq)); st = [s0]; seen = {s0}
    while st:
        s = st.pop()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            t = (s[0] + d[0], s[1] + d[1])
            if t in sq and t not in seen: seen.add(t); st.append(t)
    if len(seen) != len(sq): return False
    xs = [s[0] for s in sq]; ys = [s[1] for s in sq]
    box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)}
    comp = box - sq; s0 = (min(xs) - 1, min(ys) - 1); st = [s0]; seen = {s0}
    while st:
        s = st.pop()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            t = (s[0] + d[0], s[1] + d[1])
            if t in comp and t not in seen: seen.add(t); st.append(t)
    return len(seen) == len(comp)

class Tile:
    """placed tile: squares (lower-left corners) or a degenerate point."""
    __slots__ = ("sq", "pt", "V", "B", "name", "C")
    def __init__(self, sq=None, pt=None, name="", C=None):
        self.sq = frozenset(sq) if sq is not None else None; self.pt = pt; self.name = name; self.C = C
        if self.sq is not None:
            self.V = verts_of(self.sq); self.B = interior_boundary(self.sq)[1]
        else:
            self.V = {pt}; self.B = {pt}
    @property
    def deg(self): return self.sq is None

def bedges(sq):
    """boundary edges (as frozensets of two vertices) of a square set"""
    cnt = Counter()
    for (x, y) in sq:
        for e in (((x, y), (x + 1, y)), ((x, y), (x, y + 1)), ((x + 1, y), (x + 1, y + 1)), ((x, y + 1), (x + 1, y + 1))):
            cnt[frozenset(e)] += 1
    return {e for e, k in cnt.items() if k == 1}

def is_path(Vs):
    """induced subgraph of Z^2 on Vs is a simple path (|Vs| >= 1)"""
    Vs = set(Vs)
    if not Vs: return False
    E = 0; degs = []
    for v in Vs:
        d = sum(1 for e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (v[0] + e[0], v[1] + e[1]) in Vs)
        degs.append(d); E += d
    E //= 2
    if E != len(Vs) - 1 or max(degs) > 2: return False
    v0 = next(iter(Vs)); st = [v0]; seen = {v0}
    while st:
        v = st.pop()
        for e in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            w = (v[0] + e[0], v[1] + e[1])
            if w in Vs and w not in seen: seen.add(w); st.append(w)
    return len(seen) == len(Vs)

def touch(A, B, stats=None):
    if A.deg and B.deg: return False
    if A.deg: return A.pt in B.B
    if B.deg: return B.pt in A.B
    if A.sq & B.sq: return False
    I = A.B & B.B
    ok = len(I) >= 2 and is_path(I)
    if ok and stats is not None:
        # does the induced path use an edge that is not a common boundary edge?
        be = bedges(A.sq) & bedges(B.sq)
        for v in I:
            for e in ((1, 0), (0, 1)):
                w = (v[0] + e[0], v[1] + e[1])
                if w in I and frozenset((v, w)) not in be: stats["touch_path_uses_nonboundary_edge"] += 1
    return ok

def triple(A, B, C, stats=None):
    if not (touch(A, B, stats) and touch(B, C, stats) and touch(A, C, stats)): return False
    return len(A.B & B.B & C.B) == 1

def shiftT(T, u, name):
    if T.deg: return Tile(pt=(T.pt[0] + u[0], T.pt[1] + u[1]), name=name, C=T.C)
    return Tile(sq={(x + u[0], y + u[1]) for (x, y) in T.sq}, name=name, C=T.C)

def chords_phantoms(sq):
    V = verts_of(sq); ch = 0; ph = 0
    for v in V:
        for e in ((1, 0), (0, 1)):
            w = (v[0] + e[0], v[1] + e[1])
            if w in V:
                s1 = (v[0], v[1]) if e == (1, 0) else (v[0] - 1, v[1])
                s2 = (v[0], v[1] - 1) if e == (1, 0) else (v[0], v[1])
                if s1 not in sq and s2 not in sq: ch += 1
    cand = {(v[0] - a, v[1] - b) for v in V for a in (0, 1) for b in (0, 1)}
    for s in cand:
        if s in sq: continue
        if all(c in V for c in ((s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1))): ph += 1
    return ch, ph

def wl(nodes, edges, colour, rounds=4):
    col = {n: str(colour[n]) for n in nodes}
    adj = {n: [] for n in nodes}
    for (a, b) in edges: adj[a].append(b); adj[b].append(a)
    for _ in range(rounds):
        col = {n: col[n] + "|" + ",".join(sorted(col[m] for m in adj[n])) for n in nodes}
        # compress
        keys = sorted(set(col.values())); idx = {k: str(i) for i, k in enumerate(keys)}
        col = {n: idx[col[n]] + ":" + str(colour[n]) for n in nodes}
    return tuple(sorted(Counter(col.values()).items()))

def fig_graph(path):
    """parse tile4.tikz: gray polygons followed by a node label; squares = unit squares inside the polygon."""
    import re
    lines = open(path).read().split("\n")
    polys = []; cur = None
    gray = True
    for ln in lines:
        if "[thick]" in ln: gray = False
        if not gray: continue
        if "--" in ln:
            cur = [tuple(float(t) for t in p.split(",")) for p in re.findall(r"\(([-\d.]+,[-\d.]+)\)", ln)]
        m = re.search(r"node \{\$(.)_(\d)\^(.)\$\}", ln)
        if m and cur is not None:
            polys.append((m.group(1) + m.group(2) + m.group(3), cur)); cur = None
    def inside(pt, poly):
        x, y = pt; c = False
        for i in range(len(poly) - 1):
            (x1, y1), (x2, y2) = poly[i], poly[i + 1]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
        return c
    tiles = {}
    for lab, poly in polys:
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        sq = {(int(x - 0.5), int(y - 0.5)) for x in range(int(min(xs)), int(max(xs)) + 1)
              for y in range(int(min(ys)), int(max(ys)) + 1) if inside((x, y), poly)}
        tiles[lab] = sq
    return tiles

FIG_TXT = __file__.rsplit("/", 1)[0] + "/fig_tile4_adjacency.txt"

def fig_from_txt(path=FIG_TXT):
    """(names, edges, rank) from the committed derived-facts file (rank = (T/R, size rank))."""
    names, edges, rank = [], [], {}
    for ln in open(path):
        if ln.startswith("TILE"):
            _, lab, n, r = ln.split(); names.append(lab); rank[lab] = (lab[0], int(r))
        elif ln.startswith("EDGE"):
            _, a, b = ln.split(); edges.append((a, b))
    return sorted(names), edges, rank

def fig_signature(path):
    """WL signature and edge count of the figure graph, from tile4.tikz (if path ends in .tikz) or the derived file."""
    if path.endswith(".tikz"):
        ft = fig_graph(path)
        sizes = sorted({len(s) for lab, s in ft.items() if lab[0] == "T"}, reverse=True)
        return graph_sig(ft, {lab: (lab[0], sizes.index(len(s))) for lab, s in ft.items()})
    names, E, rank = fig_from_txt(path)
    return wl(names, E, rank), len(E)

def graph_sig(tiles, rank):
    """tiles: name -> square set; rank: name -> colour. Edge if footprints intersect."""
    names = sorted(tiles); Vs = {n: verts_of(tiles[n]) for n in names}
    E = [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if Vs[a] & Vs[b]]
    return wl(names, E, rank), len(E)

def main():
    K = int(sys.argv[1]); t0 = time.time()
    figsig = None
    if "--fig" in sys.argv:
        fpath = sys.argv[sys.argv.index("--fig") + 1] if len(sys.argv) > sys.argv.index("--fig") + 1 and not sys.argv[sys.argv.index("--fig") + 1].startswith("--") else FIG_TXT
        figsig = fig_signature(fpath)
        print("FIG: graph from", fpath.rsplit("/", 1)[-1], "edges", figsig[1])
    quads = AO.enumerate_quads(K)
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    st = Counter(); fails = []; sigs = Counter()
    shard, nshard = (int(sys.argv[sys.argv.index("--shard") + 1]), int(sys.argv[sys.argv.index("--shard") + 2])) \
        if "--shard" in sys.argv else (0, 1)
    for qi, q in enumerate(sorted(quads.values(), key=lambda q: (q.C[0], q.C[1]))):
        try:
            AO.build(q, get, Counter())
            if qi % nshard != shard: continue
            c0 = q.C[0]
            P1, P2, P3 = q.P; v21, v32, v13 = q.v; a21, a32, a13 = q.a
            vs, as_ = AO.vi0(q)
            Cs = (q.C, P1, P2, P3)
            # ---- L51
            need(ga(ga(v21, v32), v13) == (0, 0) and ga(ga(a21, a32), a13) == (0, 0), "L51a", q.C)
            pairs = [(P2, P1, v21, a21), (P3, P2, v32, a32), (P1, P3, v13, a13)] + \
                    [(P, q.C, v, a) for P, v, a in zip(q.P, vs, as_)]
            for (Ci, Cj, v, a) in pairs:
                need(gm(v, v) == gs(gk(Cj[0], Ci[1]), gk(Ci[0], Cj[1])), "L51d v^2", q.C, Ci, Cj)
                need(gk(2, gm(v, a)) == ga(Ci[1], Cj[1]), "L51d va", q.C, Ci, Cj)
            for (x, y, c) in ((v13, v21, P1[0]), (v21, v32, P2[0]), (v32, v13, P3[0])):
                e = ga(gm(cj(x), y), gm(x, cj(y)))
                need(e == (-2 * c, 0), "L51e", q.C, e, c)
            st["L51"] += 1
            # ---- tiles
            T0 = Tile(sq=q.sq, name="T0", C=q.C)
            need(is_disc(q.sq) and len(q.sq) == c0, "T1 disc/area", q.C)
            D0 = q.D
            subs = {}
            for u in q.subs:
                if u["deg"]: subs[u["lab"]] = Tile(pt=u["pt"], name=str(u["lab"]), C=u["C"])
                else: subs[u["lab"]] = Tile(sq=u["sq"], name=str(u["lab"]), C=u["C"])
            for lab, T in subs.items():
                if T.deg:
                    need(T.pt in T0.B, "T1 degenerate subtile not on dT0", q.C, lab)
                else:
                    rest = q.sq - T.sq
                    need(is_disc(rest), "T1 T0 minus subtile not a disc", q.C, lab)
                    need(touch(Tile(sq=rest), T, st), "T1 T0 minus subtile does not touch it", q.C, lab)
            st["T1"] += 1
            # T2: rot90 about centroid: (x,y) square centre (2x+1, 2y+1) doubled; rotate about D0
            rot = {((-(2 * y + 1 - D0[1]) + D0[0] - 1) // 2, ((2 * x + 1 - D0[0]) + D0[1] - 1) // 2) for (x, y) in q.sq}
            need(rot == set(q.sq), "T2", q.C); st["T2"] += 1
            # ---- T3, T4, T5, T74
            v0 = [gi(v) for v in vs]          # v_0i = i v_i0
            def placed_parent(i, dD):
                """tile of parent i placed with doubled centroid D0 + dD"""
                P = get(q.P[i])
                if P is None:
                    need(dD[0] % 2 == 0 and D0[0] % 2 == 0 or (D0[0] + dD[0]) % 2 == 0, "deg pt", q.C)
                    Dt = ga(D0, dD); need(Dt[0] % 2 == 0 and Dt[1] % 2 == 0, "T4/5 degenerate point not a vertex", q.C)
                    return Tile(pt=(Dt[0] // 2, Dt[1] // 2), C=q.P[i])
                dd = gs(ga(D0, dD), P.D); need(dd[0] % 2 == 0 and dd[1] % 2 == 0, "T4/5 non-integral placement", q.C)
                t = (dd[0] // 2, dd[1] // 2)
                return Tile(sq={(x + t[0], y + t[1]) for (x, y) in P.sq}, C=q.P[i])
            for (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                A_ = shiftT(T0, vs[i], "T0+vi0"); B_ = shiftT(T0, gk(-1, vs[j]), "T0-vj0")
                need(triple(T0, A_, B_, st), "T3", q.C, (i + 1, j + 1))
                Ti = placed_parent(i, ga(vs[i], v0[i])); Tj = placed_parent(j, gs(vs[j], v0[j]))
                need(triple(T0, A_, Ti, st), "T4", q.C, i + 1)
                need(triple(T0, Ti, Tj, st), "T5", q.C, (i + 1, j + 1))
            st["T3-T5"] += 1
            # T74: tiling, 6 neighbours
            det = vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0]
            from fractions import Fraction as Fr
            reps = set()
            for (x, y) in q.sq:
                X, Y = 2 * x + 1, 2 * y + 1
                a_ = Fr(X * vs[1][1] - Y * vs[1][0], 2 * det); b_ = Fr(vs[0][0] * Y - vs[0][1] * X, 2 * det)
                reps.add((a_ - (a_.numerator // a_.denominator), b_ - (b_.numerator // b_.denominator)))
            need(len(reps) == c0, "T74 not a tiling", q.C)
            nbrs = []
            for m in range(-3, 4):
                for n in range(-3, 4):
                    if (m, n) == (0, 0): continue
                    u = ga(gk(m, vs[0]), gk(n, vs[1]))
                    S_ = shiftT(T0, u, "nb")
                    if S_.V & T0.V:
                        need(not (S_.sq & T0.sq), "T74 overlap", q.C)
                        I = S_.V & T0.V
                        need(len(I) >= 2 and is_path(I), "T74 intersection not a path", q.C, u)
                        nbrs.append(u)
            need(len(nbrs) == 6, "T74 not 6 neighbours", q.C, len(nbrs)); st["T74"] += 1
            # ---- L61 chords / phantoms on T0
            ch, ph = chords_phantoms(q.sq); st["L61_chords_T0"] += ch; st["L61_phantoms_T0"] += ph
            if ch or ph:
                st["L61_tiles_with_chord_or_phantom"] += 1
                if st["L61_tiles_with_chord_or_phantom"] <= 3: print("L61 example:", q.C, "chords", ch, "phantoms", ph)
            # ---- R tiles, C75, FIG signature
            nd = {lab: T for lab, T in subs.items()}
            two_big = sorted(p[0] for p in q.P)[1] > 1
            fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
            proof_scope = not fd      # Annals sec. 7 proof: no line among the parents, at most one unit parent
            R = {}
            for idx, (i, j, k) in enumerate(((0, 1, 2), (1, 2, 0), (2, 0, 1))):
                Tp, Tm = nd[(i + 1, "+")], nd[(i + 1, "-")]
                R[(i + 1, 0)] = shiftT(Tp, v0[k], "R%d0" % (i + 1))
                R[(i + 1, 1)] = shiftT(Tp, gk(-1, v0[j]), "R%d1" % (i + 1))
                R[(i + 1, 2)] = shiftT(Tm, gk(-1, v0[k]), "R%d2" % (i + 1))
                R[(i + 1, 3)] = shiftT(Tm, v0[j], "R%d3" % (i + 1))
            allT = {("T",) + lab: T for lab, T in nd.items()}
            allT.update({("R",) + lab: T for lab, T in R.items()})
            nondeg = {k_: T for k_, T in allT.items() if not T.deg}
            names = sorted(nondeg)
            inter = {}
            for a_i, a in enumerate(names):
                for b in names[a_i + 1:]:
                    inter[(a, b)] = len(nondeg[a].V & nondeg[b].V) >= 2
            for a_i, a in enumerate(names if proof_scope else []):
                for b_i in range(a_i + 1, len(names)):
                    b = names[b_i]
                    if not inter[(a, b)]: continue
                    for c in names[b_i + 1:]:
                        if not (inter[(a, c)] and inter[(b, c)]): continue
                        if a[0] == b[0] == c[0] == "T": continue
                        A_, B_, C_ = nondeg[a], nondeg[b], nondeg[c]
                        if all(len(X.sq) == 1 for X in (A_, B_, C_)): continue
                        if not triple(A_, B_, C_, st):
                            st["C75_fail"] += 1
                            if st["C75_fail"] <= 3: print("C75 non-touching triple:", q.C, a, b, c)
            st["C75_checked"] += 1
            if two_big and figsig is not None and all(not T.deg for T in allT.values()):
                cur = sorted({q.P[0][0], q.P[1][0], q.P[2][0]}, reverse=True)
                rank = {}
                for k_, T in nondeg.items():
                    rank[k_] = (k_[0], cur.index(T.C[0]))
                sig = graph_sig({k_: T.sq for k_, T in nondeg.items()}, rank)
                sigs[sig == figsig] += 1
            # ---- double decomposition (two parents > 1)
            if two_big and not any(T.deg for T in nd.values()):
                st["dd_circles"] += 1
                C4 = AO.soddy(q.C, P1, P2, P3)
                def pieces(lab):
                    u = [u_ for u_ in q.subs if u_["lab"] == lab][0]
                    out = {}
                    for w in u["P"].subs:
                        if w["deg"]: out[(w["C"], w["lab"][1])] = Tile(pt=ga(w["pt"], u["t"]), C=w["C"]); continue
                        out[(w["C"], w["lab"][1])] = Tile(sq={(x + u["t"][0], y + u["t"][1]) for (x, y) in w["sq"]}, C=w["C"])
                    return out
                Qp, Sm = pieces((1, "+")), pieces((1, "-"))
                Q4 = [T for (C, s), T in Qp.items() if C == C4]; S4 = [T for (C, s), T in Sm.items() if C == C4]
                if C4[0] == 0:
                    st["dd_c4=0"] += 1
                else:
                    over = nd[(1, "+")].sq & nd[(1, "-")].sq
                    ok = any(Qx.sq == Sx.sq == over for Qx in Q4 for Sx in S4)
                    need(ok, "C76 Q4 != S4 or != overlap", q.C)
                    Q4t = [Qx for Qx in Q4 if Qx.sq == over][0]
                    # C78
                    U = nd[(1, "+")].sq | nd[(1, "-")].sq
                    bad = 0
                    cand = {(v[0] - a, v[1] - b) for v in Q4t.V for a in (0, 1) for b in (0, 1)}
                    for s_ in cand:
                        if s_ not in U: bad += 1
                    small = len(nd[(3, "-")].sq) == 1 and len(nd[(2, "+")].sq) == 1
                    if bad:
                        st["C78_violations" + ("_unit_exception" if small else "")] += 1
                        if not small and st["C78_violations"] <= 3: print("C78 violation:", q.C)
                    # LP
                    be = bedges(Q4t.sq)
                    def Lset(Tsq):
                        out = set()
                        for e in be:
                            a_, b_ = sorted(e)
                            if a_[1] == b_[1]: s1, s2 = (a_[0], a_[1]), (a_[0], a_[1] - 1)
                            else: s1, s2 = (a_[0], a_[1]), (a_[0] - 1, a_[1])
                            if s1 in Tsq and s2 in Tsq: out.add(e)
                        return out
                    Lp = Lset(nd[(1, "+")].sq); Lm = Lset(nd[(1, "-")].sq)
                    def edge_path(E):
                        if not E: return False
                        deg = Counter()
                        for e in E:
                            for v in e: deg[v] += 1
                        if max(deg.values()) > 2 or len(deg) != len(E) + 1: return False
                        adj = {}
                        for e in E:
                            a_, b_ = tuple(e); adj.setdefault(a_, []).append(b_); adj.setdefault(b_, []).append(a_)
                        v0_ = next(iter(adj)); stck = [v0_]; seen = {v0_}
                        while stck:
                            v = stck.pop()
                            for w in adj[v]:
                                if w not in seen: seen.add(w); stck.append(w)
                        return len(seen) == len(adj)
                    if not edge_path(Lp) or not edge_path(Lm): st["LP_not_path"] += 1
                    if (Lp | Lm) != be:
                        st["LP_union_not_all" + ("_unit_exception" if small else "")] += 1
                    # T6 inclusions
                    for m in (2, 3):
                        for s in ("+", "-"):
                            I = nd[(1, s)].V & nd[(m, s)].V
                            if not I: continue
                            X = [T for (C, s2), T in (Qp if s == "+" else Sm).items() if C == q.P[m - 1]]
                            if not any(I <= T.V for T in X):
                                st["T6_incl1_fail"] += 1
                    I = nd[(1, "+")].V & nd[(1, "-")].V
                    allowed = set(Q4t.V)
                    for (Cx, sx), X in Qp.items():
                        for (Cy, sy), Y in Sm.items():
                            if Cx != Cy and Cx in (P2, P3) and Cy in (P2, P3) and not X.deg and not Y.deg:
                                allowed |= (X.V & Y.V)
                    if not I <= allowed:
                        st["T6_incl2_fail"] += 1
                        if st["T6_incl2_fail"] <= 3: print("T6 inclusion 2 fails:", q.C)
                    # C76 generic triples in the double decomposition
                    dd = {("T",) + lab: nd[lab] for lab in ((2, "+"), (2, "-"), (3, "+"), (3, "-"))}
                    for (C, s), T in Qp.items(): dd[("Q", C, s)] = T
                    for (C, s), T in Sm.items():
                        if not (C == C4 and T.sq == Q4t.sq): dd[("S", C, s)] = T
                    names2 = [k_ for k_ in sorted(dd, key=str) if not dd[k_].deg]
                    for a_i, a in enumerate(names2):
                        for b_i in range(a_i + 1, len(names2)):
                            b = names2[b_i]
                            if len(dd[a].V & dd[b].V) < 2: continue
                            for c in names2[b_i + 1:]:
                                if not (len(dd[a].V & dd[c].V) >= 2 and len(dd[b].V & dd[c].V) >= 2): continue
                                inQ = all(x[0] == "Q" for x in (a, b, c))
                                inS = all(x[0] == "S" or (x[0] == "Q" and dd[x].sq == Q4t.sq) for x in (a, b, c))
                                if inQ or inS: continue    # all inside one T1+- (Q4 = S4 lies in both)
                                if all(len(dd[x].sq) == 1 for x in (a, b, c)): continue
                                if any(dd[x].sq & dd[y].sq for (x, y) in ((a, b), (a, c), (b, c))):
                                    yp = max(get(P1).P, key=lambda P: P[0]) == C4
                                    st["C76_triple_with_overlapping_pair_(C4_youngest_parent_of_C1=%s)" % yp] += 1
                                    continue
                                if not triple(dd[a], dd[b], dd[c], st):
                                    st["C76_triple_fail"] += 1
                                    if st["C76_triple_fail"] <= 3: print("C76 non-touching triple:", q.C, a, b, c)
                    # C77 tilde tiling
                    tl = [Tile(sq=nd[(1, "+")].sq - Q4t.sq)] + [nd[lab] for lab in ((1, "-"), (2, "+"), (2, "-"), (3, "+"), (3, "-"))]
                    for T in tl:
                        need(is_disc(T.sq), "C77 tilde tile not a disc", q.C)
                        ch, ph = chords_phantoms(T.sq); st["L61_chords_tilde"] += ch; st["L61_phantoms_tilde"] += ph
                    need(sum(len(T.sq) for T in tl) == c0, "C77 area", q.C)
                    # the tilde collection of Claim 7.7 lives on L = span(v_01, v_02, v_03) = i Lambda (right-lattice
                    # translates, as in Fig. f.righttile); Lemma 7.3 then transfers to Lambda by 90-degree symmetry (T2)
                    placed = []
                    for m_ in range(-2, 3):
                        for n_ in range(-2, 3):
                            u = ga(gk(m_, v0[0]), gk(n_, v0[1]))
                            for ti, T in enumerate(tl): placed.append(((m_, n_), ti, shiftT(T, u, "")))
                    cover = Counter()
                    for (_, _, T) in placed:
                        for s_ in T.sq: cover[s_] += 1
                    need(max(cover.values()) == 1, "C77 tilde tiles overlap", q.C)
                    degs = Counter(); vcount = Counter()
                    for (_, _, T) in placed:
                        for v in T.V: vcount[v] += 1
                    def bbox(T):
                        xs = [v[0] for v in T.V]; ys = [v[1] for v in T.V]
                        return (min(xs), max(xs), min(ys), max(ys))
                    bb = [bbox(T) for (_, _, T) in placed]
                    for ia, (ua, ta, A_) in enumerate(placed):
                        if ua != (0, 0): continue
                        for ib, (ub, tb, B_) in enumerate(placed):
                            if (ub, tb) == (ua, ta): continue
                            if bb[ia][1] < bb[ib][0] or bb[ib][1] < bb[ia][0] or bb[ia][3] < bb[ib][2] or bb[ib][3] < bb[ia][2]:
                                continue
                            I = A_.V & B_.V
                            if I:
                                degs[ta] += 1
                                if not (len(I) >= 2 and is_path(I)):
                                    st["C77_intersection_not_path" + ("_unit_exception" if (len(nd[(3, "-")].sq) == 1 and len(nd[(2, "+")].sq) == 1) else "")] += 1
                    inner = [v for v in tl[0].V]  # vertices in the centre copy region
                    small = len(nd[(3, "-")].sq) == 1 and len(nd[(2, "+")].sq) == 1
                    tagx = "_unit_exception" if small else ""
                    if max(vcount[v] for T in tl for v in T.V) >= 4:
                        st["C77_vertex_in_4_tiles" + tagx] += 1
                        if not small:
                            st["C77_4tile_c4=%d_unitparent=%d" % (C4[0], sum(1 for p in q.P if p[0] == 1))] += 1
                            if st["C77_vertex_in_4_tiles"] <= 3: print("C77 4-tile vertex:", q.C, q.P, "C4", C4)
                    if sum(degs.values()) != 36: st["C77_avg_degree_not_6" + tagx] += 1
            st["circles"] += 1
        except Fail as e:
            fails.append(e.args[0]); print("FAIL", e.args[0])
            if len(fails) > 20: break
    print("K =", K, " time %.1fs" % (time.time() - t0))
    for k_ in sorted(st): print("  ", k_, st[k_])
    if figsig is not None: print("FIG signature matches (two parents > 1):", dict(sigs))
    bad = [k_ for k_ in st if k_ in ("C75_fail", "C76_triple_fail", "C78_violations", "LP_not_path", "LP_union_not_all",
                                     "T6_incl1_fail", "T6_incl2_fail", "C77_intersection_not_path",
                                     "C77_vertex_in_4_tiles", "C77_avg_degree_not_6") and st[k_]]
    print("RESULT", "PASS" if not fails and not bad else "FAIL %s %s" % (fails[:3], bad))
    sys.exit(0 if not fails and not bad else 1)

if __name__ == "__main__":
    main()
