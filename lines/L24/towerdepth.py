"""L24: depth of the piece tower at a vertex (number of nested pieces down to a unit square), max and mean over the
vertices of T0, per band of curvature, generic circles. This is the state a finite-type recursion for SE must carry.
Usage: python3 towerdepth.py K"""
import sys
from collections import defaultdict
from l24common import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    memo = {}
    def depth_map(C):
        # square -> depth of the unit piece containing it, in the canonical tile of C
        if C in memo: return memo[C]
        qq = quads.get(C)
        if qq is None: return {(0, 0): 0}
        res = {}
        for u in qq.subs:
            if u["deg"]: continue
            sub = depth_map(u["C"]) if u["C"][0] > 1 else {s: 0 for s in u["P"].sq}
            for s, dd in sub.items():
                s2 = ga(s, u["t"])
                res[s2] = max(res.get(s2, 0), dd + 1)
        memo[C] = res; return res
    band = defaultdict(list)
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        dm = depth_map(q.C)
        band[(q.C[0] - 1) // 250].append((max(dm.values()), sum(dm.values()) / len(dm)))
    for b in sorted(band):
        v = band[b]
        print("c in [%d,%d]: circles %d, max tower depth %d, mean of per-tile mean %.2f" % (
            250 * b + 1, 250 * (b + 1), len(v), max(m for m, _ in v), sum(a for _, a in v) / len(v)))

if __name__ == "__main__":
    main()
