"""L27: the corner-tower rule (CORNER.md sec. 6), checked against actual towers.

Level step (CT). T = canonical tile of a circle C (generic), x a convex corner of T (T owns exactly one square s0 at
x), and u one of T's six neighbour vectors (+-v_i0, parent C_i = q.P[i]) such that the neighbour T + u owns a square
at x sharing an edge with s0. Prediction from data that involve NO odometer values:
  - R^-+ := the C_i tiles with doubled centroids D_T + u -+ i u  (Lemma 9.7 / boundary string, e.rioffset);
  - the string R^- -> R^+ in the lattice-adjacency graph of Lambda_{C_i} (edges +-vi0(C_i); units: +-1, +-i, +-(1+i)),
    computed as the closed form of STRINGS.md (admissible points ordered by the window coordinate);
  - R := the interior string tile whose footprint (canonical C_i tile translated to its centroid) contains s0.
Claims checked:
  (CT1) some neighbour direction u at x gives an R (prediction exists);
  (CT2) R is a piece of T: T's hierarchy contains a piece of circle C_i with exactly R's translation, owning s0;
  (CT3) arc-end rule: if x is a triple point of C's tiling, R is the second or second-to-last tile of its string;
  (CT4) recursion: in R's own world (x - t_R), x is again a convex corner of R's canonical tile.
The recursion then restarts at R's circle while it is generic (stops at units and Ford/Diamond circles).
Library use (read-only): sys.path.insert(0, "lines/L27"); from corner_tower import ct_predict, ct_string, ct_tile_at
(after l24common.build_all(K) -> quads, units, globs, laps, fd, get). See ct_predict's docstring.
Usage: python3 corner_tower.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

UNIT_E = [(1, 0), (0, 1), (1, 1)]

def _cr(u, v): return u[0] * v[1] - u[1] * v[0]

def unit_diag(C, C0):
    """diagonal lattice-adjacency vector of a unit circle C = (1, w) used as a parent of C0 = (c0, w0).
    Invariant rule (R14 sec. 14): delta^2 = w_U - w_C, where U is the unit circle tangent to C that bounds C0's gap,
    i.e. U = C + 2i if C0's centre w0/c0 lies above C's centre (Im), and C - 2i if below. So delta = 1 + i (above)
    or 1 - i (below), up to sign. (On the z = 0 class this agrees with the earlier parity rule: (1,1) -> 1+i,
    (1,1+2i) -> 1-i.)"""
    from fractions import Fraction as _Fr
    above = _Fr(C0[1][1], C0[0]) > C[1][1]
    assert _Fr(C0[1][1], C0[0]) != C[1][1], ("C0 level with its unit parent", C, C0)
    return (1, 1) if above else (1, -1)

def ct_edges(quads, C, C0=None):
    """lattice-adjacency edge vectors of Lambda_C (undoubled): +-vi0(C); units (C a parent of C0): +-1, +-i,
    +-unit_diag(C, C0)."""
    base = [(1, 0), (0, 1), unit_diag(C, C0)] if C[0] == 1 else list(AO.vi0(quads[C])[0])
    return base + [gk(-1, e) for e in base]

def ct_string(quads, C, Dm, Dp, C0=None):
    """the unique simple string from doubled centroid Dm to Dp in the lattice-adjacency graph of Lambda_C
    (STRINGS.md (U)/Corollary): list of doubled centroids, Dm first, Dp last. Asserts it is a lattice path."""
    d = gs(Dp, Dm)
    E2 = [gk(2, e) for e in ct_edges(quads, C, C0)]
    m = max(_cr(d, e) for e in E2)
    es = [e for e in E2 if _cr(d, e) == m][0]
    D = lambda P: _cr(d, gs(P, Dm))
    adm = lambda P: D(P) >= 0 and any(D(ga(P, e)) < 0 for e in E2)
    w = lambda P: _cr(gs(P, Dm), es)
    hi = w(Dp)
    seen = {Dm}; stack = [Dm]
    while stack:
        P = stack.pop()
        for e in E2:
            Q_ = ga(P, e)
            if Q_ in seen or not adm(Q_) or not (0 <= w(Q_) <= hi): continue
            seen.add(Q_); stack.append(Q_)
    path = sorted(seen, key=w)
    assert path[0] == Dm and path[-1] == Dp, ("string ends", C)
    for a, b in zip(path, path[1:]): assert gs(b, a) in E2, ("string not a path", C)
    return path

def ct_canon(get, units, C):
    return get(C) if C[0] > 1 else (units.get(C) or AO.unit_quad(C))

def ct_tile_at(get, units, C, Dc):
    """canonical tile of circle C placed at doubled centroid Dc: (translation t, set of squares), or (None, None)."""
    qc = ct_canon(get, units, C)
    dd = gs(Dc, qc.D)
    if dd[0] % 2 or dd[1] % 2: return None, None
    t = (dd[0] // 2, dd[1] // 2)
    return t, {ga(s, t) for s in qc.sq}

def ct_predict(quads, units, get, q, k, s0):
    """Lemma CT (CORNER.md sec. 6), level step. q: canonical generic quadruple (built, with q.nb), in its own
    frame; k: neighbour index 0..5 (q.nb[k] = (u, slope, const), u = +-v_i0, i = k // 2); s0: T's square at the
    convex corner. Returns (C_i, j, n, t): the circle, the index j of the string tile containing s0 among
    P_0..P_n, and its translation t (piece = canonical C_i tile + t). None if C_i is a line or no tile contains s0."""
    Ci = q.P[k // 2]
    if Ci[0] == 0: return None
    u = q.nb[k][0]
    Dm = ga(q.D, gs(u, gi(u))); Dp = ga(q.D, ga(u, gi(u)))
    path = ct_string(quads, Ci, Dm, Dp, q.C)
    hit = []
    for j, Dc in enumerate(path[1:-1], 1):
        t, sqs = ct_tile_at(get, units, Ci, Dc)
        if sqs and s0 in sqs: hit.append((j, t))
    if len(hit) != 1: return None
    return (Ci, hit[0][0], len(path) - 1, hit[0][1])


def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); fails = []
    depth_hist = Counter()
    def level(q, x, s0, lvl, root_key):
        """q canonical generic, x convex corner with square s0. returns next (q', x', s0') or None."""
        W = full_world(q, (0, 0), (0, 0), 0)
        roots = [i for i, p in enumerate(W) if p["depth"] == 0]
        top = {}
        for i_, p in enumerate(W):
            top[i_] = i_ if p["pid"] is None else top[p["pid"]]
        sq4 = sqs_at(x)
        own = {s: [r for r in roots if s in W[r]["sq"]][0] for s in sq4}
        triple = len({own[s] for s in sq4}) == 3
        adjsq = [s for s in sq4 if s != s0 and abs(s[0] - s0[0]) + abs(s[1] - s0[1]) == 1]
        dirs = sorted({roots.index(own[s]) - 1 for s in adjsq})
        preds = []
        for k in dirs:
            try:
                r = ct_predict(quads, units, get, q, k, s0)
            except AssertionError as e:
                st[("string error", str(e.args[0][0]))] += 1; continue
            if r is not None:
                Ci, j, n, t = r
                preds.append((k, Ci, j, n, t))
        st[(lvl, "CT1 prediction exists", bool(preds))] += 1
        if not preds:
            if len(fails) < 8: fails.append(("CT1", root_key, lvl, q.C, x)); 
            return None
        ok2 = []
        for (k, Ci, j, n, t) in preds:
            inT = [i_ for i_ in range(len(W)) if top[i_] == 0 and W[i_]["depth"] >= 1 and W[i_]["C"] == Ci
                   and W[i_]["t"] == t and s0 in W[i_]["sq"]]
            ok2.append((k, Ci, j, n, t, bool(inT)))
        st[(lvl, "CT2 predicted tile is in T's tower", all(o[5] for o in ok2))] += 1
        if not all(o[5] for o in ok2) and len(fails) < 8: fails.append(("CT2", root_key, lvl, q.C, x, ok2))
        if triple:
            st[(lvl, "CT3 arc end: R is 2nd or 2nd-to-last", all(o[2] in (1, o[3] - 1) for o in ok2))] += 1
        st[(lvl, "pattern", "triple" if triple else "two-tile", "directions predicting", len(ok2))] += 1
        # recurse along the first prediction
        k, Ci, j, n, t, _ = ok2[0]
        if Ci[0] == 1 or fd.get(Ci, False):
            st[(lvl, "stop at", "unit" if Ci[0] == 1 else "Ford/Diamond")] += 1
            return None
        x2 = gs(x, t); s2 = gs(s0, t); q2 = quads[Ci]
        conv = sum(1 for s in sqs_at(x2) if s in q2.sq) == 1 and s2 in q2.sq
        st[(lvl, "CT4 convex corner again", conv)] += 1
        if not conv:
            if len(fails) < 8: fails.append(("CT4", root_key, lvl, q.C, x))
            return None
        return (q2, x2, s2)
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        for x in verts_of(q.sq):
            mine = [s for s in sqs_at(x) if s in q.sq]
            if len(mine) != 1: continue
            cur = (q, x, mine[0]); lvl = 0
            while cur is not None:
                cur = level(cur[0], cur[1], cur[2], lvl, (q.C, x)); lvl += 1
            depth_hist[lvl] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])
    print("levels per corner:", dict(sorted(depth_hist.items())))
    for f in fails: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
