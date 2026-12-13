"""L24: at each k = 3 point of a generic tile, every chain (pieces of one circle, one global extension) that covers
x and at least three neighbours, with x on a member boundary: which neighbours it covers and (g - G)(missing one).
Usage: python3 k3chains.py K"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from l24common import *
from thick import hierarchy, key_of
from collections import Counter, defaultdict
quads, units, globs, laps, fd, get = build_all(int(sys.argv[1]))
names = {(1,0):"E",(0,1):"N",(-1,0):"W",(0,-1):"S"}
st = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if fd[q.C]: continue
    H = hierarchy(q, quads, globs)
    groups = defaultdict(list)
    for (C, t, al, b, sq, depth, top) in H:
        groups[key_of(globs, C, t, al, b)].append((verts_of(sq), interior_boundary(sq)[1], depth, C, t, al, b))
    nd = [u for u in q.subs if not u["deg"]]
    inn0, bd0 = interior_boundary(q.sq)
    for x in inn0:
        at = [u for u in nd if x in interior_boundary(u["sq"])[1]]
        if len(at) != 3: continue
        res = []
        for gk, mem in groups.items():
            if not any(x in m[0] for m in mem): continue
            cov = "".join(names[d] for d in names if any(ga(x, d) in m[0] for m in mem))
            if len(cov) < 3: continue
            m = mem[0]; G = globs[m[3]]
            miss = [d for d in names if not any(ga(x, d) in m[0] for m in mem)]
            dev = [q.h[ga(x, d)] - (G(gs(ga(x, d), m[4])) + dot(m[5], ga(x, d)) + m[6]) for d in miss]
            onb = any(x in mm[1] for mm in mem)
            res.append((cov, tuple(dev), onb, min(mm[2] for mm in mem)))
        res.sort()
        st[tuple((r[0], r[1], r[2]) for r in res if r[2])] += 1
for k, v in sorted(st.items(), key=lambda kv: -kv[1])[:30]: print(v, k)
