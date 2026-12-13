"""L22: joint distribution of chain length k and reach r (copies 0 and j share a footprint vertex), and whether the
copied circle P sits in a parabolic run (precursor of P = youngest parent of P's youngest parent P1).
Usage: python3 kr.py K"""
import sys
from collections import Counter, defaultdict
import clmap as M
from ntypes import clusters_of
G = M.G
K = int(sys.argv[1])
nodes = G.build_all(K, check=False)
kr = defaultdict(Counter)
for C in sorted(nodes):
    for cl in clusters_of(nodes, C):
        k = len(cl)
        if k < 2: continue
        fp = [G.foot(M.placed(nodes, p)) for p in cl]
        r = max([j for j in range(1, k) if fp[0] & fp[j]] or [0])
        kr[k][r] += 1
print(f"kr.py K={K}: k -> {{reach: clusters}}")
for k in sorted(kr): print(f"  k={k}: {dict(sorted(kr[k].items()))}")
