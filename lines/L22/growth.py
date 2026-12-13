"""L22 milestone 1: growth of normalised types over the Theorem R recursion, all circles 1 < c <= K.

Per cluster: k = number of copies; reach r = max j such that copies 0 and j share a footprint vertex (r = 0 for
k = 1); m = max number of sub-pieces containing one square (the label alphabet size of any local normalisation);
N1 type = clmap.canon (contract every label-boundary arc).
Reports, per band of 250 in the top curvature: max r, max m, and the number of NEW N1 types, split by
(k = 1 | k = 2 | k >= 3) x (r <= 1 | r >= 2).
Usage: python3 growth.py K [--log]
"""
import sys, os, time
from collections import Counter, defaultdict
import clmap as M
from ntypes import clusters_of
G = M.G
HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    K = int(sys.argv[1]); t0 = time.time()
    nodes = G.build_all(K, check=False)
    seen = set(); new = defaultdict(Counter); mr = Counter(); mm = Counter(); ex = {}
    ncl = 0
    for C in sorted(nodes, key=lambda C: (C[0], C[1])):
        b = (C[0] - 1) // 250
        for cl in clusters_of(nodes, C):
            ncl += 1
            k = len(cl)
            X = M.Cluster(nodes, cl)
            fp = [G.foot(t) for t in X.copysq]
            r = max([j for j in range(1, k) if fp[0] & fp[j]] or [0])
            m = max(len(v) for v in X.lab.values())
            if r > mr[b]: mr[b] = r; ex[("r", b)] = (C, cl[0][0], k)
            if m > mm[b]: mm[b] = m; ex[("m", b)] = (C, cl[0][0], k)
            sp, da, lo = M.build_map(X)
            t = (k, M.canon(X, sp, da, lo))
            if t not in seen:
                seen.add(t)
                kb = "k=1" if k == 1 else ("k=2" if k == 2 else "k>=3")
                rb = "r<=1" if r <= 1 else "r>=2"
                new[b][(kb, rb)] += 1
    cols = [(kb, rb) for kb in ("k=1", "k=2", "k>=3") for rb in ("r<=1", "r>=2")]
    out = [f"growth.py K={K}: {len(nodes)} circles, {ncl} clusters, {len(seen)} N1 types, {time.time() - t0:.0f}s",
           "band       max_r max_m | new N1 types: " + " ".join(f"{a},{c}" for a, c in cols)]
    for b in sorted(mr):
        out.append(f"{b * 250 + 1:5d}-{b * 250 + 250:<5d} {mr[b]:5d} {mm[b]:5d} | " +
                   " ".join(f"{new[b][c]:>9d}" for c in cols))
    tot = Counter()
    for b in new: tot.update(new[b])
    out.append("total      " + " " * 12 + "| " + " ".join(f"{tot[c]:>9d}" for c in cols))
    for key in sorted(ex): out.append(f"  extreme {key}: (top C, copied circle, k) = {ex[key]}")
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"growth_{K}.log"), "w").write("\n".join(out) + "\n")
