"""L24: for adjacent level-1 subtiles A, R of T0 with R's circle a parent of A's: does G_A = g hold on all of T(R)
(would make R a piece of A's own tiling)? Prints the distribution of g - G_A on T(R). Usage: python3 sadjpiece.py K"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from l24common import *
from collections import Counter
quads, units, globs, laps, fd, get = build_all(int(sys.argv[1]))
st = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if fd[q.C]: continue
    nd = [u for u in q.subs if not u["deg"]]
    for A in nd:
        for R in nd:
            if A is R or A["C"] not in quads or R["C"] not in quads[A["C"]].P: continue
            if not (verts_of(A["sq"]) & verts_of(R["sq"])): continue
            kind = "Sadj" if A["lab"][1] != R["lab"][1] else "same"
            GA_ = sub_glob(globs, A)
            dev = Counter(q.h[y] - GA_(y) for y in verts_of(R["sq"]))
            st[(kind, "G_A = g on T(R): %s" % (set(dev) == {0}), tuple(sorted(dev.items())) if set(dev) != {0} else ())] += 1
for k, v in sorted(st.items(), key=lambda kv: -kv[1])[:12]: print(v, k)
