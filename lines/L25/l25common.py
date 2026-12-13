"""L25 common: placed pieces, adjacency relations (L*, L, R, S) and the diagonal-pair descent DIAG.

Built on L23's literal Annals construction (lines/L23/annals_odo.py, annals_web.py). Purely combinatorial: a piece
is a placed tile odometer record (circle, doubled centroid D, slope S, squares, vertices, t, al, Q); no odometer
VALUES are used by any relation or by DIAG.

Relations between two placed pieces p1, p2 (Annals sec. 9):
  L   left-lattice adjacent (Annals' definition, generators +-v_{j0});
  R   right-lattice adjacent;
  S   subtile-lattice adjacent (either direction; the direction is the parent -> child curvature order);
  L*  same circle C, cent(p2) - cent(p1) = lam in Lambda_C minus {0} (Lambda = Z^2 for unit circles) and
      slope(p2) - slope(p1) = A_C lam.  L implies L*.  Two L*-related pieces whose footprints meet have the same
      global extension (LAP Lemma 0, its proof works for every lam in Lambda_C; unit circles: referee 12 F1).
"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, gs, gi, gk, dot, N4, verts_of, interior_boundary

def sqs_at(x):
    """the four squares at vertex x, cyclic order NE, NW, SW, SE (square named by its lower-left corner)."""
    return ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))

DIAGS = ((0, 2), (1, 3), (2, 0), (3, 1))

class World:
    def __init__(self, K):
        self.quads = AO.enumerate_quads(K)
        self.V, _ = AW.collect_vectors(self.quads)
        self.units = {}
        for q in sorted(self.quads.values(), key=lambda q: q.C[0]):
            AO.build(q, self.get, __import__("collections").Counter())
        self.lat = {}
    def get(self, C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in self.units: self.units[C] = AO.unit_quad(C)
            return self.units[C]
        return self.quads[C]
    def is_fd(self, q):
        return any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
    def in_lattice(self, C, lam):
        if C[0] == 1: return True
        if C not in self.lat:
            vs, _ = AO.vi0(self.quads[C])
            self.lat[C] = (vs[0], vs[1], vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0])
        v1, v2, det = self.lat[C]
        return (lam[0] * v2[1] - lam[1] * v2[0]) % det == 0 and (v1[0] * lam[1] - v1[1] * lam[0]) % det == 0
    def lstar(self, p1, p2):
        if p1[0] != p2[0]: return False
        dD = gs(p2[1], p1[1])
        if dD[0] % 2 or dD[1] % 2 or dD == (0, 0): return False
        lam = (dD[0] // 2, dD[1] // 2)
        if not self.in_lattice(p1[0], lam): return False
        A = AO.AC(p1[0])
        Al = AO.Av(A, lam)
        return (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]) == (Fr(Al[0]), Fr(Al[1]))
    def rel(self, p1, p2):
        r = set()
        if p1[0][0] > 1 or p2[0][0] > 1:
            r = AW.relation(p1, p2, self.quads, self.V)
        if self.lstar(p1, p2): r.add("L*")
        return r

def place(P, t, al):
    return AW.place(P, t, al)

def subs_of(p):
    """non-degenerate subtiles of a placed piece, as (placed piece, label)."""
    return AW.subs_of(p)

class DiagFail(Exception): pass

def _case(W, dec, k, oth, x):
    """proof case of a DIAG step (CHAINS.md sec. 2): E1 partner owns >= 2 squares at x; E2 partner owns 1 and the
    chosen subtile k owns >= 2; SPLIT partner owns 1 and k owns only the diagonal square (corner case)."""
    sq = sqs_at(x)
    no = sum(1 for s_ in sq if s_ in oth[3]); nk = sum(1 for s_ in sq if s_ in k[3])
    c = "E1" if no >= 2 else ("E2" if nk >= 2 else "SPLIT")
    DIAG_STATS["case %s at %s" % (c, kind_of(W, dec[0]))] += 1

from collections import Counter as _Counter
DIAG_STATS = _Counter()   # kinds of pieces DIAG decomposes ("gen", "ford", "diamond")

def kind_of(W, C):
    if C[0] <= 1: return "unit"
    q = W.quads[C]
    if any(p[0] == 0 for p in q.P): return "ford"
    if sum(1 for p in q.P if p[0] == 1) >= 2: return "diamond"
    return "gen"

def diag(W, pA, pB, sA, sB, trace=None, depth=0):
    """DIAG descent. pA owns square sA, pB owns square sB, sA and sB diagonally opposite at a common vertex.
    Returns (A', B', steps): pieces A' (descendant-or-equal of pA) owning sA, B' of pB owning sB, with A', B' L*-related.
    Each step uses only the trichotomy of Annals Lemma 9.6, asserted here on the actual pair."""
    r = W.rel(pA, pB)
    if trace is not None: trace.append((depth, pA[0][0], pB[0][0], "".join(sorted(r))))
    if "L*" in r: return pA, pB, depth
    # stop rule (DIAG'): a member owning exactly 3 squares at x is by itself a chain (Lemma C1)
    _x0 = next(iter(set(verts_of({sA})) & set(verts_of({sB}))))
    for _P in (pA, pB):
        if sum(1 for s_ in sqs_at(_x0) if s_ in _P[3]) == 3:
            DIAG_STATS["stop: a member owns 3 squares"] += 1
            return _P, _P, depth
    if "R" in r:
        # Lemma 9.6, R part: a subtile of pA that meets pB is S-adjacent to pB (pA's circle = pB's circle).
        # R is symmetric: decompose the piece owning FEWER squares at x (needed for Ford tiles, see lemma96.py).
        _x = next(iter(set(verts_of({sA})) & set(verts_of({sB}))))
        if sum(1 for s_ in sqs_at(_x) if s_ in pA[3]) > sum(1 for s_ in sqs_at(_x) if s_ in pB[3]):
            pA, pB, sA, sB = pB, pA, sB, sA
        ks = [k for (k, lab) in subs_of(pA) if sA in k[3]]
        DIAG_STATS["R-step decomposes " + kind_of(W, pA[0])] += 1
        for k in ks:
            if "S" not in W.rel(k, pB): raise DiagFail(("9.6R violated", pA[0], pB[0]))
        _case(W, pA, ks[0], pB, _x0)
        return diag(W, ks[0], pB, sA, sB, trace, depth + 1)
    if "S" in r:
        # the larger-curvature piece is the one decomposed (the S-adjacent piece is of a parent circle)
        _dec, _oth = (pA, pB) if pA[0][0] > pB[0][0] else (pB, pA)
        _x = next(iter(set(verts_of({sA})) & set(verts_of({sB}))))
        _nd = sum(1 for s_ in sqs_at(_x) if s_ in _dec[3]); _no = sum(1 for s_ in sqs_at(_x) if s_ in _oth[3])
        DIAG_STATS["S-step decomposes %s (owns %d, partner %d)" % (kind_of(W, _dec[0]), _nd, _no)] += 1
        if pA[0][0] > pB[0][0]:
            ks = [k for (k, lab) in subs_of(pA) if sA in k[3]]
            for k in ks:
                rr = W.rel(k, pB)
                if not (rr & {"L*", "S"}): raise DiagFail(("9.6S violated", pA[0], pB[0], k[0], rr))
            _case(W, pA, ks[0], pB, _x0)
            return diag(W, ks[0], pB, sA, sB, trace, depth + 1)
        else:
            ks = [k for (k, lab) in subs_of(pB) if sB in k[3]]
            for k in ks:
                rr = W.rel(pA, k)
                if not (rr & {"L*", "S"}): raise DiagFail(("9.6S violated", pB[0], pA[0], k[0], rr))
            _case(W, pB, ks[0], pA, _x0)
            return diag(W, pA, ks[0], sA, sB, trace, depth + 1)
    raise DiagFail(("not admissible", pA[0], pB[0], tuple(sorted(r))))
