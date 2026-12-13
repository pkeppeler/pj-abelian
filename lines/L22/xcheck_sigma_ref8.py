"""L22: cross-check of sigma_types.py (normalisation N2) on referee 8's independent tiles and pattern
(analysis/referee_8/ref8_tiles.py; integer coordinates, squares by lower-left corner).

Same definitions: W = Z - F, separating edges, Sigma, d = 3 - s - Lap; contract degree-2 d = 0 vertices; mark
(Sigma-degree, d, s); AHU canonical code. Also records: number of d = 1 points per component, whether every
component lies in the interior of a single copy, and the copy count k of the first cluster showing each type.
Usage: python3 xcheck_sigma_ref8.py K [--log]
"""
import sys, os, time
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8"))
import ref8_tiles as R
from xcheck_ref8 import children
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def contract(comp, adj, mark):
    keep = {x for x in comp if len(adj[x]) != 2 or mark[x][1] != 0}
    if not keep: keep = {min(comp)}
    cadj = {x: [] for x in keep}
    for x in keep:
        for y in adj[x]:
            prev, cur = x, y
            while cur not in keep:
                nxt = [z for z in adj[cur] if z != prev][0]; prev, cur = cur, nxt
            cadj[x].append(cur)
    return cadj


def ahu(cadj, mark, v, p=None):
    return "(" + str(mark[v]) + "".join(sorted(ahu(cadj, mark, u, v) for u in cadj[v] if u != p)) + ")"


if __name__ == "__main__":
    K = int(sys.argv[1]); t0 = time.time()
    quads, tiles, get = R.build(K)
    first = {}; cnt = Counter(); nd1 = Counter(); multi_copy = 0; ncomp = 0
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]; T.lap = R.lap_pattern(T, get)
        fI = R.inner(T.S); lap = dict(T.lap); lap.update({x: 1 for x in R.foot(T.S) - fI})
        todo = [[(C, (0, 0))]]
        while todo:
            clu = todo.pop()
            ch, sub, sq = children(clu, get)
            todo += ch
            inn = [R.inner(R.placed(cp, get)) for cp in clu]
            Z = set().union(*inn)
            F = set().union(*(R.inner(S) for S in sq)) if sq else set()
            W = Z - F
            own = {}
            for i, S in enumerate(sq):
                for q in S: own.setdefault(q, set()).add(i)
            def sep(u, v):
                a, b = R.edge_sq(u, v); return not (own.get(a, set()) & own.get(b, set()))
            adj = {}; s = {}
            for y in W:
                sp = [(y[0] + e[0], y[1] + e[1]) for e in N4 if sep(y, (y[0] + e[0], y[1] + e[1]))]
                s[y] = len(sp); adj[y] = [z for z in sp if z in W]
            d = {y: 3 - s[y] - lap[y] for y in W}
            mark = {y: (len(adj[y]), d[y], s[y]) for y in W}
            done = set()
            for x in W:
                if x in done: continue
                comp = [x]; done.add(x); i = 0
                while i < len(comp):
                    for y in adj[comp[i]]:
                        if y not in done: done.add(y); comp.append(y)
                    i += 1
                ncomp += 1
                nd1[sum(d[y] == 1 for y in comp)] += 1
                if not any(all(y in I for y in comp) for I in inn): multi_copy += 1
                ca = contract(comp, adj, mark)
                t = min(ahu(ca, mark, r) for r in ca)
                cnt[t] += 1
                if t not in first: first[t] = (C, clu[0][0], len(clu))
    out = [f"xcheck_sigma_ref8.py K={K}: {len(tiles)} circles, {ncomp} Sigma-components, {len(first)} N2 types, "
           f"{time.time() - t0:.0f}s",
           f"  components by number of d=1 points: {dict(sorted(nd1.items()))}",
           f"  components not inside the interior of a single copy: {multi_copy}"]
    for t in sorted(first): out.append(f"  {cnt[t]:7d}  first {first[t]}  {t}")
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"xcheck_sigma_ref8_{K}.log"), "w").write("\n".join(out) + "\n")
