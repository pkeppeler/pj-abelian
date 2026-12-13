"""L20: general Annals tiles T_C and the Laplacian pattern of g_C, for every circle C of the band packing B.

Independent implementation of Annals (LPS, arXiv 1309.3267 v4):
  * sec. 5 (lattice vectors): the forest of semi-proper Descartes quadruples, starting from the base quadruple
    ((1,1), (1,1+2i), (0,1), (0,-1)) with v(C3,C2) = 0, v(C2,C1) = 1, v(C1,C3) = -1, and the successor rule
        v(C2,C0) = v(C2,C1) - i v(C3,C2),  v(C0,C3) = v(C1,C3) + i v(C3,C2).
    The child's lattice vectors v(Ci,C0) come from Lemma 5.1(b): v10 = v13 - i v21 (and rotations).
  * sec. 7 (tiles), Definition 7.1: T_0 = union of T_i^+-, T_i^+- a tile of C_i with
        cent(T_i^+-) - cent(T_0) = +-(1/2)(v_kj - i v_kj),  (i,j,k) a rotation of (1,2,3).
    Lines have degenerate (empty) tiles whose footprint is the single point at that centroid; curvature-1 circles have a
    single square. We build T_0 directly from this formula (it is equivalent to the Lemma 7.2 construction).
  * Lemma 10.3 (interior Laplacian): for x in T_0 minus dT_0 on k >= 2 subtile boundaries, Lap g = 3 - k - 1[x = cent].
    Otherwise (k <= 1) x is interior to a subtile and Lap g(x) is that subtile's pattern. That rule is not Lemma 10.3:
    it is the sec. 9 subodometer restriction (g_C is, up to an affine term, the subtile odometer on each subtile).
    k counts only non-degenerate subtiles; degenerate ones (lines: one-point footprints) are ignored.
    Lap g = 1 on dT_0 (Lemma 10.2).

Coordinates: everything is stored DOUBLED (integer 2x), so that square centres and tile centroids (which may be
half-integers) are integers. A square is stored by its doubled centre; its corners are centre +-1 +-1i.
Gaussian integers are pairs (re, im).

All arithmetic is exact. This module is imported by the checks in this directory.
"""
from fractions import Fraction as F

# ---------------------------------------------------------------- Gaussian integers
def gadd(a, b): return (a[0] + b[0], a[1] + b[1])
def gsub(a, b): return (a[0] - b[0], a[1] - b[1])
def gneg(a): return (-a[0], -a[1])
def gmuli(a): return (-a[1], a[0])          # i * a
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gconj(a): return (a[0], -a[1])
def gscale(k, a): return (k * a[0], k * a[1])

# a circle in complex curvature coordinates: (c, w) with w = c * centre (Gaussian integer); lines (0, +-1)
def soddy(a, b, c, d):
    """2(b + c + d) - a"""
    return (2 * (b[0] + c[0] + d[0]) - a[0],
            gsub(gscale(2, gadd(gadd(b[1], c[1]), d[1])), a[1]))

class Node:
    """A proper Descartes quadruple (C0; P1, P2, P3) with the parent vectors
    v21 = v(P2,P1), v32 = v(P3,P2), v13 = v(P1,P3). P1 is the youngest parent (the one C0 succeeds)."""
    __slots__ = ("C", "P", "v21", "v32", "v13", "depth", "tile", "lap", "subs", "cent0")
    def __init__(self, C, P, v21, v32, v13, depth):
        self.C, self.P, self.v21, self.v32, self.v13, self.depth = C, P, v21, v32, v13, depth
    @property
    def c(self): return self.C[0]
    def vi0(self):
        """v(P1,C0), v(P2,C0), v(P3,C0) (Lemma 5.1(b) and rotations): v10 = v13 - i v21 etc."""
        v10 = gsub(self.v13, gmuli(self.v21))
        v20 = gsub(self.v21, gmuli(self.v32))
        v30 = gsub(self.v32, gmuli(self.v13))
        return v10, v20, v30
    def sub_offsets(self):
        """doubled centroid offsets of T_i^+- relative to cent(T_0), i = 1, 2, 3 (Def. 7.1):
        T_1: v32, T_2: v13, T_3: v21; offset = +-(v - i v)/2, doubled = +-(v - i v)."""
        out = []
        for P, v in ((self.P[0], self.v32), (self.P[1], self.v13), (self.P[2], self.v21)):
            d = gsub(v, gmuli(v))
            out.append((P, d, gneg(d)))
        return out

def successors(C0, P, v21, v32, v13, depth):
    """the three successor quadruples of (C0; P1, P2, P3): rotate parents, then replace the first one."""
    rots = [(P, v21, v32, v13),
            ((P[1], P[2], P[0]), v32, v13, v21),
            ((P[2], P[0], P[1]), v13, v21, v32)]
    for (Q, a21, a32, a13) in rots:
        N = soddy(Q[0], C0, Q[1], Q[2])
        # new quadruple (N; C0, Q2, Q3): v(Q2, C0) = a21 - i a32, v(Q3, Q2) = a32, v(C0, Q3) = a13 + i a32
        yield N, (C0, Q[1], Q[2]), gsub(a21, gmuli(a32)), a32, gadd(a13, gmuli(a32)), depth + 1

def build_tree(K):
    """all circles of B with 1 < curvature <= K between the unit circles centred 1 and 1+2i (one vertical period),
    as Nodes keyed by C = (c, w)."""
    base = ((1, (1, 0)), ((1, (1, 2)), (0, (1, 0)), (0, (-1, 0))), (1, 0), (0, 0), (-1, 0))
    nodes = {}
    stack = []
    for N, P, a, b, c, dp in successors(*base, 0):
        if 1 < N[0] <= K: stack.append((N, P, a, b, c, dp))
    while stack:
        N, P, a, b, c, dp = stack.pop()
        if N in nodes: raise RuntimeError(("circle reached twice", N))
        nodes[N] = Node(N, P, a, b, c, dp)
        for t in successors(N, P, a, b, c, dp):
            if t[0][0] <= K: stack.append(t)
    return nodes

# ---------------------------------------------------------------- tiles (doubled coordinates)
UNIT_TILE = frozenset([(0, 0)])     # one square, doubled centre at the centroid 0

def tile_of(nodes, C):
    """canonical tile of circle C: frozenset of doubled square centres, centroid at 0. None for a line."""
    if C[0] == 0: return None
    if C[0] == 1: return UNIT_TILE
    return nodes[C].tile

def corners(s):
    return ((s[0] - 1, s[1] - 1), (s[0] + 1, s[1] - 1), (s[0] - 1, s[1] + 1), (s[0] + 1, s[1] + 1))

def foot(T):
    """vertex set (doubled coords) of a tile given by doubled square centres"""
    out = set()
    for s in T: out.update(corners(s))
    return out

def interior_boundary(T):
    """(interior vertices, boundary vertices): a vertex is interior iff all 4 incident squares are in T"""
    cnt = {}
    for s in T:
        for v in corners(s): cnt[v] = cnt.get(v, 0) + 1
    inner = {v for v, k in cnt.items() if k == 4}
    return inner, set(cnt) - inner

def shift(T, d): return frozenset((s[0] + d[0], s[1] + d[1]) for s in T)

def make_tile(nodes, nd):
    """Definition 7.1 for node nd, assuming the parents' tiles exist. Returns (tile, subs) with
    subs = list of (P, doubled centroid offset, placed squares or None, sign, label)."""
    T = set(); subs = []
    for idx, (P, dp, dm) in enumerate(nd.sub_offsets()):
        base = tile_of(nodes, P)
        for sg, d in (("+", dp), ("-", dm)):
            if base is None:
                subs.append((P, d, None, sg, idx + 1))    # degenerate: footprint point d (doubled)
            else:
                Tp = shift(base, d); subs.append((P, d, Tp, sg, idx + 1)); T |= Tp
    return frozenset(T), subs

def rot90(T): return frozenset((-s[1], s[0]) for s in T)

def is_disc(T):
    """I(T) a topological disc: squares edge-connected and complement (in a box) edge-connected"""
    T = set(T)
    if not T: return False
    st = [next(iter(T))]; seen = {st[0]}
    while st:
        s = st.pop()
        for d in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            t = (s[0] + d[0], s[1] + d[1])
            if t in T and t not in seen: seen.add(t); st.append(t)
    if len(seen) != len(T): return False
    xs = [s[0] for s in T]; ys = [s[1] for s in T]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    comp = {(x, y) for x in range(x0, x1 + 1, 2) for y in range(y0, y1 + 1, 2)} - T
    st = [(x0, y0)]; seen = {st[0]}
    while st:
        s = st.pop()
        for d in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            t = (s[0] + d[0], s[1] + d[1])
            if t in comp and t not in seen: seen.add(t); st.append(t)
    return len(seen) == len(comp)

def lap_pattern(nodes, nd):
    """Lemma 10.3 recursion: Lap g on the interior vertices of the canonical tile (doubled coords), plus k(x)."""
    T = nd.tile
    inner, _ = interior_boundary(T)
    nsubs = [(P, d, Tp) for (P, d, Tp, sg, lab) in nd.subs if Tp is not None]
    sb = []
    for P, d, Tp in nsubs:
        ii, bb = interior_boundary(Tp); sb.append((P, d, ii, bb))
    lap = {}; kk = {}
    for x in inner:
        k = sum(1 for (_, _, _, bb) in sb if x in bb)
        kk[x] = k
        if k >= 2:
            lap[x] = 3 - k - (1 if x == (0, 0) else 0)
        else:
            vals = set()
            for P, d, ii, bb in sb:
                if x in ii:
                    if P[0] == 1: raise RuntimeError("unit tile has no interior")
                    vals.add(nodes[P].lap[(x[0] - d[0], x[1] - d[1])])
            if len(vals) != 1: raise RuntimeError(("Lemma 10.3 recursion: ambiguous/no value", nd.C, x, vals, k))
            lap[x] = vals.pop()
    return lap, kk

def build_all(K, check=True):
    """tree + tiles + Laplacian patterns for all circles with curvature <= K. Checks (if check):
    Lambda in L_C (A_C v in Z^2), det Lambda = c, |T| = c, T a disc, 90-degree symmetry, translates by Lambda disjoint."""
    nodes = build_tree(K)
    order = sorted(nodes.values(), key=lambda n: (n.c, n.depth))
    for nd in order:
        T, subs = make_tile(nodes, nd)
        nd.tile, nd.subs = T, subs
        if check:
            assert len(T) == nd.c, ("area", nd.C, len(T))
            assert rot90(T) == T, ("90 symmetry", nd.C)
            assert is_disc(T), ("not a disc", nd.C)
            par = {((s[0] % 2), (s[1] % 2)) for s in T}
            assert len(par) == 1, ("squares not on one grid", nd.C)
            for (P, d, Tp, sg, lab) in subs:
                if Tp is None:
                    pass   # degenerate footprint: d must be a vertex (checked in footprint test below)
            v10, v20, v30 = nd.vi0()
            assert gadd(gadd(v10, v20), v30) == (0, 0)
            det = v10[0] * v20[1] - v10[1] * v20[0]
            assert abs(det) == nd.c, ("det", nd.C, det)
            # A_C v in Z^2 with A_C = (1/2)[[r + x1, x2], [x2, r - x1]], r = 1/c, centre = w/c
            c = nd.c; x1 = F(nd.C[1][0], c); x2 = F(nd.C[1][1], c); r = F(1, c)
            for v in (v10, v20, v30):
                a0 = ((r + x1) * v[0] + x2 * v[1]) / 2; a1 = (x2 * v[0] + (r - x1) * v[1]) / 2
                assert a0.denominator == 1 and a1.denominator == 1, ("Lambda not in L_C", nd.C, v)
            # T + Lambda is a tiling: |T| = det and the squares of T are pairwise distinct mod Lambda
            reps = set()
            for s in T:
                # doubled centre s = 2(a v10 + b v20) + r; reduce (a, b) mod 1
                a = F(s[0] * v20[1] - s[1] * v20[0], 2 * det); b = F(v10[0] * s[1] - v10[1] * s[0], 2 * det)
                reps.add((a - (a.numerator // a.denominator), b - (b.numerator // b.denominator)))
            assert len(reps) == len(T), ("T + Lambda is not a tiling", nd.C)
        nd.lap, _ = lap_pattern(nodes, nd)
    return nodes

def placed_vertex_parity(nd):
    """parity class (mod 2, doubled coords) of the tile's vertices; vertices are lattice points of Z^2 after a shift."""
    s = next(iter(nd.tile)); return ((s[0] + 1) % 2, (s[1] + 1) % 2)

def periodic_lap(nd):
    """Lap g on one fundamental domain, as a function on the vertices of the canonical tile footprint:
    interior pattern from Lemma 10.3, value 1 on the tile boundary (Lemma 10.2). Doubled coords."""
    inner, bd = interior_boundary(nd.tile)
    out = dict(nd.lap)
    for x in bd: out[x] = 1
    return out
