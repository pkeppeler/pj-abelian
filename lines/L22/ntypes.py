"""L22: count normalised cluster types (clmap.canon) over the Theorem R recursion, for all circles 1 < c <= K.

Clusters as in lines/L20/stepA.py: start with {T_C}; children = classes of sub-pieces under "share a square",
keeping those with circle curvature > 1.
Output: per chain length k, the number of distinct normalised types, and the growth (new types per curvature band).
Usage: python3 ntypes.py K [--log NAME]
"""
import sys, os, time
from collections import Counter, defaultdict
import clmap as M
G = M.G


def children(nodes, cluster):
    sub = []
    for p in cluster:
        for (P, off, i, sg) in M.subpieces_of(nodes, p):
            if (P, off) not in sub: sub.append((P, off))
    sq = [M.placed(nodes, s) for s in sub]
    par = list(range(len(sub)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    owner = {}
    for i, T in enumerate(sq):
        for s in T:
            if s in owner: par[find(i)] = find(owner[s])
            else: owner[s] = i
    groups = defaultdict(list)
    for i in range(len(sub)): groups[find(i)].append(sub[i])
    out = []
    for g in groups.values():
        if g[0][0][0] > 1: out.append(sorted(g, key=lambda p: p[1]))
    return out


def clusters_of(nodes, C):
    todo = [[(C, (0, 0))]]
    while todo:
        cl = todo.pop()
        yield cl
        todo += children(nodes, cl)


if __name__ == "__main__":
    K = int(sys.argv[1])
    t0 = time.time()
    nodes = G.build_all(K, check=False)
    first = {}                # type -> (c, C, k)
    cnt = Counter()
    bands = defaultdict(Counter)
    for C in sorted(nodes, key=lambda C: (C[0], C[1])):
        for cl in clusters_of(nodes, C):
            k = len(cl)
            X = M.Cluster(nodes, cl)
            sp, da, lo = M.build_map(X)
            t = (k, M.canon(X, sp, da, lo))
            cnt[t] += 1
            if t not in first:
                first[t] = (cl[0][0][0], C, k)
                bands[k][(C[0] - 1) // 100] += 1
    lines = [f"ntypes.py K={K}: {len(nodes)} circles, {sum(cnt.values())} clusters, {len(first)} normalised types, "
             f"{time.time() - t0:.0f}s"]
    for k in sorted(bands):
        tot = sum(bands[k].values())
        lines.append(f"  k={k}: {tot} types; new types by top-circle band of 100: "
                     + " ".join(f"{b * 100 + 1}-{b * 100 + 100}:{bands[k][b]}" for b in sorted(bands[k])))
    print("\n".join(lines))
