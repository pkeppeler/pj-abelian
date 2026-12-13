"""L24: the min form one level deeper is false. For each C0 (1 < c0 <= K) and each piece P of the full hierarchy of
T0 at depth >= 2, test g <= G_P on T0. Prints the smallest failing C0 (by curvature), generic and FD separately.
Usage: python3 mt0deep.py K"""
import sys
from collections import Counter
from l24common import *
from thick import hierarchy

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); first = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        tag = "FD" if fd[q.C] else "gen"
        for (C, t, al, b, sq, depth, top) in hierarchy(q, quads, globs):
            G = globs[C]
            bad = [x for x, hx in q.h.items() if hx > G(gs(x, t)) + dot(al, x) + b]
            st["%s depth%d %s" % (tag, min(depth, 3), "ok" if not bad else "FAIL")] += 1
            if bad and (tag, depth) not in first:
                first[(tag, depth)] = (q.C, q.P, "piece circle", C, "depth", depth, "under", top, "at", bad[0])
    for k in sorted(st): print("  ", k, st[k])
    for k in sorted(first): print("first failure", k, first[k])

if __name__ == "__main__":
    main()
