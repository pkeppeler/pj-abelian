"""L22: the contracted labelled map of a cluster (lines/L20/general_repair.md sec. 2), and its canonical form.

A cluster is a list of placed copies (C, d) (doubled offset d of the copy's centroid).  Its sub-pieces are the
non-degenerate subtiles of its copies, deduplicated (Theorem R).  Every square q of D = union of the copies gets the
LABEL lab(q) = set of sub-pieces containing q (nonempty by G1); squares outside D get the label OUT = {}.

Vertices.  At a lattice vertex v look at the labels of its four squares in counterclockwise order.
  * uniform: one label (v is interior to a face);
  * ordinary: exactly two labels, each occupying a contiguous arc of the four squares, and v is not the centroid
    of a copy;
  * special: everything else (three or four labels; two labels on diagonals; a copy centroid on a boundary).
An ARC is a maximal lattice path through ordinary vertices along label boundaries; it joins two special vertices
(darts), or is a closed loop with no special vertex (recorded separately).

The map M(K) = (special vertices with their 4-square label pattern and centroid flags; darts with their rotation
system; faces' labels) is a planar labelled map.  canon(M) is a canonical string, invariant under translation and
rotation by 90 degrees, and under renaming of copies and sub-pieces; it keeps, for every sub-piece, the list of its
owners (copy number, parent index i in 1..3, sign).  Arc LENGTHS are discarded: this is the normalisation
"contract every arc to one edge".

Uses lines/L20/gtiles.py (ground truth for tiles).
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L20"))
import gtiles as G

SQ = ((1, 1), (-1, 1), (-1, -1), (1, -1))        # squares at a vertex, ccw: NE, NW, SW, SE (doubled offsets)
DIRS = ((2, 0), (0, 2), (-2, 0), (0, -2))         # E, N, W, S (ccw)
# edge in direction e from v separates squares (SQ index) a and b:  E: NE|SE (0,3); N: NE|NW (0,1); W: NW|SW (1,2); S: SW|SE (2,3)
EDGE_SQ = ((3, 0), (0, 1), (1, 2), (2, 3))        # (right square, left square) when walking out along the dart


def placed(nodes, piece):
    C, d = piece
    return G.shift(G.tile_of(nodes, C), d)


def subpieces_of(nodes, piece):
    """[(P, offset, i, sign)] for the non-degenerate subtiles of a placed copy"""
    C, d = piece
    if C[0] <= 1: return []
    return [(P, (d[0] + dP[0], d[1] + dP[1]), lab, sg) for (P, dP, Tp, sg, lab) in nodes[C].subs if Tp is not None]


class Cluster:
    """lattice data of a cluster: labels, owners, centres"""
    def __init__(self, nodes, copies):
        self.nodes = nodes
        self.copies = list(copies)
        subs = {}; owners = {}
        for j, cp in enumerate(self.copies):
            for (P, off, i, sg) in subpieces_of(nodes, cp):
                key = (P, off)
                if key not in subs: subs[key] = len(subs); owners[subs[key]] = []
                owners[subs[key]].append((j, i, sg))
        self.subs = [None] * len(subs)
        for k, v in subs.items(): self.subs[v] = k
        self.owners = owners
        lab = {}
        for s, (P, off) in enumerate(self.subs):
            for q in placed(nodes, (P, off)):
                lab.setdefault(q, set()).add(s)
        self.lab = {q: frozenset(v) for q, v in lab.items()}
        self.D = set()
        self.copysq = []
        for cp in self.copies:
            T = placed(nodes, cp); self.copysq.append(T); self.D |= T
        assert set(self.lab) == self.D, "G1 cover fails"
        # centroids that are lattice vertices
        par = None
        q0 = next(iter(self.D)); vpar = ((q0[0] + 1) % 2, (q0[1] + 1) % 2)
        self.centre = {}
        for j, (C, d) in enumerate(self.copies):
            if (d[0] % 2, d[1] % 2) == vpar: self.centre.setdefault(d, []).append(j)

    def L(self, q):
        return self.lab.get(q, frozenset())

    def pattern(self, v):
        return tuple(self.L((v[0] + a, v[1] + b)) for (a, b) in SQ)


def vkind(pat, is_centre):
    s = set(pat)
    if len(s) == 1: return "uniform" if not is_centre else "special"
    if len(s) == 2 and not is_centre:
        # contiguous: number of label changes around the cycle is 2
        ch = sum(pat[i] != pat[(i + 1) % 4] for i in range(4))
        if ch == 2: return "ordinary"
    return "special"


def build_map(cl):
    """returns (specials, darts, loops).  darts: dict (v, dirindex) -> (w, dirindex_in, right_label, left_label, length)."""
    verts = set()
    for q in cl.D:
        for (a, b) in SQ: verts.add((q[0] - a, q[1] - b))
    kind = {}
    for v in verts:
        kind[v] = vkind(cl.pattern(v), v in cl.centre)
    specials = [v for v in verts if kind[v] == "special"]
    darts = {}
    used = set()      # boundary edges walked
    def bnd(v, e):
        pat = cl.pattern(v); r, l = EDGE_SQ[e]; return pat[r] != pat[l]
    for v in specials:
        for e in range(4):
            if not bnd(v, e): continue
            pat = cl.pattern(v); r, l = EDGE_SQ[e]; R, Lb = pat[r], pat[l]
            u, ee, n = v, e, 0
            while True:
                du = DIRS[ee]; w = (u[0] + du[0], u[1] + du[1]); n += 1
                used.add(frozenset((u, w)))
                if kind[w] == "special":
                    darts[(v, e)] = (w, (ee + 2) % 4, R, Lb, n); break
                # ordinary: continue along the other boundary edge
                back = (ee + 2) % 4
                nxt = [f for f in range(4) if f != back and bnd(w, f)]
                assert len(nxt) == 1, ("ordinary vertex with != 2 boundary edges", w)
                u, ee = w, nxt[0]
    # closed loops without special vertices
    loops = []
    for v in verts:
        if kind[v] != "ordinary": continue
        for e in range(4):
            if not bnd(v, e): continue
            du = DIRS[e]; w = (v[0] + du[0], v[1] + du[1])
            if frozenset((v, w)) in used: continue
            # walk the loop
            pat = cl.pattern(v); r, l = EDGE_SQ[e]
            loopset = set(); u, ee = v, e; n = 0
            while True:
                du = DIRS[ee]; w = (u[0] + du[0], u[1] + du[1]); n += 1
                used.add(frozenset((u, w))); loopset.add(w)
                if w == v: break
                back = (ee + 2) % 4
                ee = [f for f in range(4) if f != back and bnd(w, f)][0]; u = w
            loops.append((pat[r], pat[l], n))
    return specials, darts, loops


def canon(cl, specials, darts, loops, root_filter=None):
    """canonical code of the map: the lexicographically least BFS dart code over all start darts whose local
    invariant is minimal (the invariant is isomorphism-invariant, so this is still canonical)."""
    rot = {}
    for (v, e) in darts: rot.setdefault(v, []).append(e)
    for v in rot: rot[v].sort()
    pats = {v: cl.pattern(v) for v in rot}
    rs = {}
    def rsig(L):
        if L not in rs:
            rs[L] = tuple(sorted(tuple(sorted((i, sg) for (j, i, sg) in cl.owners[s])) for s in L))
        return rs[L]
    def inv(d):
        v, e = d; w, ein, R, Lb, n = darts[d]
        l0 = EDGE_SQ[e][1]; p = pats[v]; q = pats[w]; m0 = EDGE_SQ[ein][1]
        return (len(rot[v]), tuple(rsig(p[(l0 + t) % 4]) for t in range(4)), len(cl.centre.get(v, [])),
                len(rot[w]), tuple(rsig(q[(m0 + t) % 4]) for t in range(4)), len(cl.centre.get(w, [])))
    starts = list(darts) if root_filter is None else [d for d in darts if root_filter(d)]
    if not starts: return (None, tuple(sorted(("L", len(a), len(b)) for (a, b, n) in loops)))
    invs = {d: inv(d) for d in starts}
    m = min(invs.values())
    best = None
    for st in starts:
        if invs[st] != m: continue
        code = encode(cl, darts, rot, st, pats)
        if best is None or code < best: best = code
    lc = sorted(("L", len(a), len(b)) for (a, b, n) in loops)   # crude: loops are rare
    return (best, tuple(lc))


def encode(cl, darts, rot, start, pats):
    """BFS over darts from `start`; returns a tuple code.  Darts are numbered in discovery order; each vertex's darts
    are taken ccw starting at the dart of discovery.  Labels (sets of sub-pieces) are numbered by first appearance;
    the sub-piece / copy structure is appended at the end in a form that depends only on the label numbering."""
    dnum = {}; order = []
    vnum = {}
    labnum = {}
    def add_vertex_from(d):
        v, e = d
        vnum[v] = len(vnum)
        es = rot[v]; k = es.index(e)
        for t in range(len(es)):
            dd = (v, es[(k + t) % len(es)])
            dnum[dd] = len(dnum); order.append(dd)
    def labcode(L):
        x = labnum.get(L)
        if x is None: x = labnum[L] = len(labnum)
        return x
    add_vertex_from(start)
    i = 0
    out = []
    cens = []
    while i < len(order):
        d = order[i]; i += 1
        v, e = d
        w, ein, R, Lb, n = darts[d]
        if w not in vnum: add_vertex_from((w, ein))
        pat = pats[v]
        l0 = EDGE_SQ[e][1]
        pc = (labcode(pat[l0]), labcode(pat[(l0 + 1) % 4]), labcode(pat[(l0 + 2) % 4]), labcode(pat[(l0 + 3) % 4]))
        if v in cl.centre: cens.append((vnum[v], tuple(cl.centre[v])))
        out.append((vnum[v], len(rot[v]), pc, dnum[(w, ein)], labcode(R), labcode(Lb)))
    # sub-piece s -> frozenset of label numbers containing it
    srep = {}
    for L, x in labnum.items():
        for s in L: srep.setdefault(s, []).append(x)
    srep = {s: tuple(sorted(v)) for s, v in srep.items()}
    copies = {}
    for s, ow in cl.owners.items():
        if s not in srep: continue
        for (j, ii, sg) in ow: copies.setdefault(j, []).append((srep[s], ii, sg))
    crep = {j: tuple(sorted(v)) for j, v in copies.items()}
    cl_sorted = sorted(set(crep.values()))
    out.append(tuple(cl_sorted))
    out.append(tuple(sorted((vn, tuple(sorted(cl_sorted.index(crep[j]) for j in js))) for vn, js in set(cens))))
    return tuple(out)
