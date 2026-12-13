"""L21 gs_check.py (JC.md sec. 2.19): (GS) for every tile T of circle c <= K, classified generic / Ford / Diamond:
at each boundary vertex x of T where T owns exactly 2 squares and they lie in 2 different subtiles (a seam end of T's
decomposition on dT, the subtile overlap Q = T_1^+ cap T_1^- excluded by requiring no common owner), count the
level-0 tiles of T's own world (T + Lambda_C) owning the 4 squares at x: 2 = two-tile point, 3 = triple point.
Also: at two-square boundary vertices with ONE owning subtile (no split), the same count.
Usage: python3 gs_check.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h)
import r2_dom as RD
from collections import Counter
R8 = RD.R8
def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def main():
    K = int(sys.argv[1]); quads, tiles, get = R8.build(K); st = Counter()
    for C, T in tiles.items():
        if C[0] <= 4: continue
        qcs = sorted(Q[0] for Q in T.quad[1:4])
        typ = "Ford" if qcs[0] == 0 else ("Diamond" if qcs[1] == 1 else "generic")
        lat = R8.lattice_of(T)
        nbs = [frozenset(R8.shift(T.S, (s * v[0], s * v[1]))) for v in lat for s in (1, -1)]
        subs = [frozenset(R8.shift(get(P).S, sh)) for (P, sh, pt) in T.subs if sh is not None]
        inner = R8.inner(T.S)
        for x in R8.foot(T.S):
            if x in inner: continue
            sq = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            mine = [q for q in sq if q in T.S]
            if len(mine) != 2: continue
            own = [set(i for i, U in enumerate(subs) if q in U) for q in mine]
            split = not (own[0] & own[1])
            ntiles = 1 + sum(1 for N in nbs if any(q in N for q in sq if q not in T.S))
            st[(typ, "split (seam end)" if split else "one subtile owns both", "world tiles at x", ntiles)] += 1
    out = ["gs_check.py: K = %d, tiles with c > 4" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "gs_check_%d.log" % K), "w").write("\n".join(out) + "\n")
main()
