"""L22: cross-check of growth.py's cluster statistics against analysis/referee_8/ref8_tiles.py (independent tiles,
different coordinates; shares no code with lines/L20/gtiles.py).

Runs the Theorem R recursion (groups = sub-pieces sharing a square) on ref8 tiles and reports per band of 250:
number of clusters, max reach r, max label size m, and per k the number of clusters. Compare with growth.py
(r, m) and with ntypes / stepA cluster counts.
Usage: python3 xcheck_ref8.py K
"""
import sys, os
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "analysis", "referee_8"))
import ref8_tiles as R


def foot(S): return R.foot(S)


def children(clu, get):
    sub = list(dict.fromkeys(p for cp in clu for p in R.subpieces(cp, get)))
    sq = [R.placed(p, get) for p in sub]
    par = list(range(len(sub)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    own = {}
    for i, S in enumerate(sq):
        for q in S:
            if q in own: par[find(i)] = find(own[q])
            else: own[q] = i
    groups = defaultdict(list)
    for i in range(len(sub)): groups[find(i)].append(sub[i])
    out = []
    for g in groups.values():
        if g[0][0][0] > 1: out.append(sorted(g, key=lambda p: p[1]))
    return out, sub, sq


if __name__ == "__main__":
    K = int(sys.argv[1])
    quads, tiles, get = R.build(K)
    ncl = Counter(); mr = Counter(); mm = Counter(); bk = Counter()
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        b = (C[0] - 1) // 250
        todo = [[(C, (0, 0))]]
        while todo:
            clu = todo.pop()
            ncl[b] += 1; bk[min(len(clu), 3)] += 1
            fp = [foot(R.placed(cp, get)) for cp in clu]
            r = max([j for j in range(1, len(clu)) if fp[0] & fp[j]] or [0])
            ch, sub, sq = children(clu, get)
            cnt = Counter()
            for S in sq:
                for q in S: cnt[q] += 1
            mr[b] = max(mr[b], r); mm[b] = max(mm[b], max(cnt.values()))
            todo += ch
    print(f"xcheck_ref8.py K={K}: {len(tiles)} circles, {sum(ncl.values())} clusters, by k: "
          f"k=1 {bk[1]}, k=2 {bk[2]}, k>=3 {bk[3]}")
    for b in sorted(ncl): print(f"  {b * 250 + 1}-{b * 250 + 250}: clusters {ncl[b]}, max r {mr[b]}, max m {mm[b]}")
