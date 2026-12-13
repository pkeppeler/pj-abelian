"""L26 test 2: the two-sided extremum principle, and how tight the boundary data are.

For generic C0 (1 < c0 <= K), on the box B = bbox(T0) grown by MARG:
  E1  u_S = G_S - g for each non-degenerate subtile S. For every level m, every 4-connected component of {u_S >= m}
      and of {u_S <= m} inside B that does not touch the edge of B ("finite"). Prediction (COMPARE.md Prop. E):
      every finite component contains a point of U + Lambda.
  E2  D = G_S - G_S' for every ordered pair of distinct non-degenerate subtiles. Prediction (Prop. E'): no finite
      level-set component at all.
  T1  tightness on dT0: at points x of dT0 outside T(S), how often u_S(x) = 0; at points of U outside T(S), how
      often u_S = 0.
Usage: python3 cmp_extremum.py K [MARG=8]
"""
import sys, os, time
from collections import Counter, deque
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L24"))
from l24common import *

def finite_components(f, mark):
    """f: dict box -> int. Returns list of (kind, level, size, hits_mark) for every finite component of {f >= m}
    (kind 'sup') or {f <= m} (kind 'sub'), for all m in the value range. A component is finite if no point of it has
    a neighbour outside the box. Union-find over the points sorted by value."""
    out = []
    for kind, sgn in (("sup", 1), ("sub", -1)):
        par = {}; edge = {}; size = {}; hit = {}
        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]; a = par[a]
            return a
        bylev = {}
        for p, v in f.items(): bylev.setdefault(sgn * v, []).append(p)
        roots = set()
        for lv in sorted(bylev, reverse=True):
            for p in bylev[lv]:
                par[p] = p; size[p] = 1; hit[p] = p in mark
                edge[p] = any(ga(p, e) not in f for e in N4); roots.add(p)
            for p in bylev[lv]:
                for e in N4:
                    r = ga(p, e)
                    if r in par:
                        a, b = find(p), find(r)
                        if a != b:
                            if size[a] < size[b]: a, b = b, a
                            par[b] = a; size[a] += size[b]; edge[a] = edge[a] or edge[b]; hit[a] = hit[a] or hit[b]
                            roots.discard(b)
            for a in roots:
                if not edge[a]: out.append((kind, sgn * lv, size[a], hit[a]))
    return out

def main():
    K = int(sys.argv[1]); MARG = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    t0 = time.time()
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        g = globs[q.C]
        nd = [u for u in q.subs if not u["deg"]]
        inn0, bd0 = interior_boundary(q.sq)
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        SB = [(u, sub_glob(globs, u), verts_of(u["sq"]), interior_boundary(u["sq"])[1]) for u in nd]
        kk = {x: sum(1 for (u, G, V, bd) in SB if x in bd) for x in inn0}
        U = {x for x in inn0 if kk[x] >= 3 or (x == cent and kk[x] >= 2)}
        def key(x):
            a_, b_ = g.coords(x); return (a_ - floorfr(a_), b_ - floorfr(b_))
        Ukeys = {key(x) for x in U}
        xs = [p[0] for p in q.h]; ys = [p[1] for p in q.h]
        box = [(a, b) for a in range(min(xs) - MARG, max(xs) + MARG + 1) for b in range(min(ys) - MARG, max(ys) + MARG + 1)]
        gv = {p: g(p) for p in box}
        UL = {p for p in box if key(p) in Ukeys}
        ov = "c4>0" if any(len([1 for (u, G, V, bd) in SB if s_ in u["sq"]]) > 1 for s_ in q.sq) else "c4=0"
        Gv = []
        for (u, G, V, bd) in SB:
            f = {p: G(p) - gv[p] for p in box}
            Gv.append((u, V, {p: G(p) for p in box}))
            for (kind, m, sz, hit) in finite_components(f, UL):
                st["E1 %s finite %s-level comp of u_S: %s" % (ov, kind, "contains U+L" if hit else "U-FREE (violation)")] += 1
                if not hit and len(ex) < 10: ex.append(("E1", q.C, u["lab"], kind, m, sz))
            # T1
            for x in bd0 - V:
                st["T1 u_S on dT0 \\ T(S): %s" % ("0" if f[x] == 0 else (">0" if f[x] > 0 else "<0"))] += 1
            for x in U - V:
                st["T1 u_S at U \\ T(S): %s" % ("0" if f[x] == 0 else (">0" if f[x] > 0 else "<0"))] += 1
        for i in range(len(Gv)):
            for j in range(len(Gv)):
                if i == j: continue
                f = {p: Gv[i][2][p] - Gv[j][2][p] for p in box}
                fc = finite_components(f, set())
                st["E2 pairs tested"] += 1
                st["E2 finite level comps of G_S - G_S': %d" % min(len(fc), 1)] += 1
                if fc and len(ex) < 14: ex.append(("E2", q.C, Gv[i][0]["lab"], Gv[j][0]["lab"], fc[:3]))
    for k in sorted(st): print("  ", k, st[k])
    for e in ex: print("example", e)
    print("K =", K, "MARG =", MARG, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
