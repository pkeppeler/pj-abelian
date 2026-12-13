"""L24: print, for one circle, the owners of the squares of T0 and the maps G_S - g around T0 (* = vertex of T0).
Usage: python3 viewD.py K "(c, (w1, w2))" """
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from l24common import *
K = int(sys.argv[1]); target = eval(sys.argv[2])
quads, units, globs, laps, fd, get = build_all(K)
q = quads[target]
print("circle", q.C, "parents", q.P)
nd = [u for u in q.subs if not u["deg"]]
for u in nd: print(u["lab"], u["C"], "t", u["t"])
xs = [x for x, y in q.h]; ys = [y for x, y in q.h]
G = {u["lab"]: sub_glob(globs, u) for u in nd}
own = {}
for u in nd:
    for s in u["sq"]: own.setdefault(s, []).append("%d%s" % u["lab"])
# map squares to labels
print("squares owners:")
for y in range(max(ys) - 1, min(ys) - 1, -1):
    print("".join(("".join(own.get((x, y), ["."]))[:2]).ljust(3) for x in range(min(xs), max(xs))))
for lab in G:
    print("G_S - g for S =", lab)
    for y in range(max(ys) + 2, min(ys) - 3, -1):
        row = []
        for x in range(min(xs) - 2, max(xs) + 3):
            d = G[lab]((x, y)) - globs[q.C]((x, y))
            row.append(("%d" % d if abs(d) < 100 else "#").rjust(3) + ("*" if (x, y) in q.h else " "))
        print("".join(row))
