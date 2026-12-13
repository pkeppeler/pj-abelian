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
Usage: python3 corner_tower.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

UNIT_E = [(1, 0), (0, 1), (1, 1)]

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); fails = []
    def canon(C):
        return get(C) if C[0] > 1 else (units.get(C) or AO.unit_quad(C))
    def edges(C):
        if C[0] == 1: base = UNIT_E
        else: base = list(AO.vi0(quads[C])[0])
        return base + [gk(-1, e) for e in base]
    def string(C, Am, Ap):
        """doubled centroids Am -> Ap; returns the list of doubled centroids of the unique simple string."""
        d = gs(Ap, Am)
        E2 = [gk(2, e) for e in edges(C)]
        m = max(cr(d, e) for e in E2)
        es = [e for e in E2 if cr(d, e) == m][0]
        # admissible lattice points between: enumerate by BFS from Am over the admissible set
        def D(P): return cr(d, gs(P, Am))
        def adm(P): return D(P) >= 0 and any(D(ga(P, e)) < 0 for e in E2)
        w = lambda P: cr(gs(P, Am), es)
        lo, hi = 0, w(Ap)
        seen = {Am}; stack = [Am]
        while stack:
            P = stack.pop()
            for e in E2:
                Q_ = ga(P, e)
                if Q_ in seen or not adm(Q_) or not (lo <= w(Q_) <= hi): continue
                seen.add(Q_); stack.append(Q_)
        path = sorted(seen, key=w)
        assert path[0] == Am and path[-1] == Ap, ("string ends", C)
        for a, b in zip(path, path[1:]): assert gs(b, a) in E2, ("string not a path", C)
        return path
    def cr(u, v): return u[0] * v[1] - u[1] * v[0]
    def tile_at(C, Dc):
        qc = canon(C)
        dd = gs(Dc, qc.D)
        if dd[0] % 2 or dd[1] % 2: return None, None
        t = (dd[0] // 2, dd[1] // 2)
        return t, {ga(s, t) for s in qc.sq}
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
            i = k // 2; Ci = q.P[i]
            if Ci[0] == 0: continue
            u = q.nb[k][0]
            Am = ga(q.D, gs(u, gi(u))); Ap = ga(q.D, ga(u, gi(u)))
            try:
                path = string(Ci, Am, Ap)
            except AssertionError as e:
                st[("string error", str(e.args[0][0]))] += 1; continue
            hit = []
            for j, Dc in enumerate(path[1:-1], 1):
                t, sqs = tile_at(Ci, Dc)
                if sqs and s0 in sqs: hit.append((j, t))
            if len(hit) == 1:
                preds.append((k, Ci, hit[0][0], len(path) - 1, hit[0][1]))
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
