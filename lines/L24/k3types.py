"""L24: k = 3 points of generic tiles: number per circle and the subtiles (with their square counts) at each.
Usage: python3 k3types.py K"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from l24common import *
from collections import Counter
quads, units, globs, laps, fd, get = build_all(int(sys.argv[1]))
per = Counter(); types = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if fd[q.C]: continue
    nd = [u for u in q.subs if not u["deg"]]
    inn0, bd0 = interior_boundary(q.sq)
    n3 = 0
    for x in inn0:
        at = [u for u in nd if x in interior_boundary(u["sq"])[1]]
        if len(at) != 3: continue
        n3 += 1
        own = [tuple(sorted("%d%s" % u["lab"] for u in nd if s in u["sq"])) for s in sqs_at(x)]
        cnt = Counter(o for o in own)
        types[tuple(sorted(cnt.items()))] += 1
    per[n3] += 1
print("k=3 points per non-Ford/Diamond circle:", dict(per))
for k, v in sorted(types.items(), key=lambda kv: -kv[1]): print(v, k)
