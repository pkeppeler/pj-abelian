"""For each Hessian with several patches in a width's segmentation: are their sandpile Laplacian patterns the same up
to a lattice translation? (L32's question; L15 NOTES reports non-unique patterns at tangency-point Hessians.)
usage: python pattern_unique.py W"""
import sys, json
from collections import defaultdict
import numpy as np
from prep import segmentation
from catalog import Canon
W = int(sys.argv[1]); pats = segmentation(W)["pats"]
byA = defaultdict(list)
for P in pats: byA[tuple(P.A)].append(P)
def pattern(P):
    a, b, d = P.lat; C = Canon(P)
    pts = [(1 + j, 1 + i) for i in range(a) for j in range(d)]
    def e(x, y):
        X = np.array([x, x + 1, x - 1, x, x]); Y = np.array([y, y, y, y + 1, y - 1]); v = C(X, Y)
        return int(v[1] + v[2] + v[3] + v[4] - 4 * v[0])
    return {(x, y): e(x, y) for (x, y) in pts}, C, e
out = []
for A, Ps in byA.items():
    if len(Ps) < 2: continue
    p0, C0, e0 = pattern(Ps[0]); a, b, d = Ps[0].lat
    classes = 1; distinct = []
    for P in Ps[1:]:
        if P.lat != Ps[0].lat: distinct.append(("lattice differs", P.id)); continue
        _, C1, e1 = pattern(P)
        ok = False
        for ti in range(a):
            for tj in range(d):
                if all(e1(x + tj, y + ti) == v for (x, y), v in p0.items()): ok = True; break
            if ok: break
        if not ok: distinct.append(("pattern differs", P.id))
    if distinct:
        r = (A[0] + A[1] - 2)
        out.append(dict(A=[str(x) for x in A], patches=len(Ps), radius=str(r), nonmatching=len(distinct), kinds=sorted({k for k, _ in distinct})))
print(json.dumps(dict(W=W, hessians_with_several_patches=sum(1 for Ps in byA.values() if len(Ps) > 1), nonunique=len(out))))
for r in out: print(json.dumps(r))
