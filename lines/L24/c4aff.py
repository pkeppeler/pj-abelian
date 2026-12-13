# L24 LAP 14.5 AFF control: with L23's annals_odo (read-only, L23_DIR at 8870f90), for every c4 > 0 circle X with a Ford
# parent A whose pred (the newer non-A parent) also has A and Y among its parents: is pred = X.P[0], and, when pred's
# own first parent is not A or Y (pred is itself a chain member past the start), is v(X) = step(v(pred)) with the
# identity rotation (v21 - i v32, v32, v13 + i v32)?  (R16 FIX: the control now INCLUDES the chain start, where
# pred.P[0] is A or Y, and reports both groups.)  Usage: python3 c4aff.py K
import sys, os
sys.path.insert(0, os.environ["L23_DIR"])
import annals_odo as AO
from collections import Counter
qs = AO.enumerate_quads(int(sys.argv[1])); st = Counter()
isF = lambda C: C in qs and any(p[0] == 0 for p in qs[C].P)
for q in qs.values():
    P = q.P
    if any(p[0] == 0 for p in P): continue
    if 2 * sum(p[0] for p in P) - q.C[0] <= 0: continue
    for A in P:
        if not isF(A): continue
        Y, pred = sorted([p for p in P if p != A], key=lambda c: c[0])
        if pred in qs and A in qs[pred].P and Y in qs[pred].P:
            p = qs[pred]; inner = p.P[0] not in (A, Y)
            st[("pred is X.P[0]", P[0] == pred, "pred past chain start (pred.P[0] not in {A,Y})", inner)] += 1
            v21, v32, v13 = p.v; a21, a32, a13 = p.a
            nv = (AO.gs(v21, AO.gi(v32)), v32, AO.ga(v13, AO.gi(v32)))
            na = (AO.ga(a21, AO.gi(a32)), a32, AO.gs(a13, AO.gi(a32)))
            ok = tuple(q.v) == nv and tuple(q.a) == na
            st[("v(X), a(X) = identity-rotation step of pred", ok, "pred past chain start", inner)] += 1
for k, v in sorted(st.items(), key=str): print(" ", k, v)
