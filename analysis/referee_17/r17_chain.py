"""R17: L24 LAP 14.5 "AFF for {A, Y} chains": is the enumerate_quads step X_k -> X_{k+1} the IDENTITY rotation for every
k >= 1? Own chain walk on L23's annals_odo (L23_DIR as argv[2]). For every generic X (no line parent, <= 1 unit) with
c4 > 0 and a level-1 Ford piece A in slot 2/3: Y = the older (smaller curvature) of X's other two parents, pred = the
newer. Walk back X -> pred while pred's parents contain A and Y; the last circle reached is X_0 (chain start, k = 0).
For each step X_{j-1} -> X_j (j >= 1), record j and whether X_j.P[0] == X_{j-1} and whether v(X_j) equals the
identity-rotation child of v(X_{j-1}) (v21 - i v32, v32, v13 + i v32).
Usage: python3 r17_chain.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2]); K = int(sys.argv[1]); sys.argv = sys.argv[:1]
from collections import Counter
import annals_odo as AO
qs = AO.enumerate_quads(K)
def gi(a): return (-a[1], a[0])
def child_id(v):
    b21, b32, b13 = v
    return ((b21[0] - gi(b32)[0], b21[1] - gi(b32)[1]), b32, (b13[0] + gi(b32)[0], b13[1] + gi(b32)[1]))
st = Counter(); seen = set()
for X in qs.values():
    if any(p[0] == 0 for p in X.P) or sum(1 for p in X.P if p[0] == 1) > 1: continue
    if 2 * sum(p[0] for p in X.P) - X.C[0] <= 0: continue
    for m in (1, 2):
        A = X.P[m]; QA = qs.get(A)
        if QA is None or not any(p[0] == 0 for p in QA.P): continue
        rest = [p for j, p in enumerate(X.P) if j != m]
        Y, pred = sorted(rest, key=lambda p: p[0])
        chain = [X.C]; cur = X
        while True:
            pr = [p for p in cur.P if p not in (A, Y)]
            if len(pr) != 1 or pr[0] not in qs: break
            P = qs[pr[0]]
            if not (A in P.P and Y in P.P): chain.append(P.C); break
            chain.append(P.C); cur = P
        chain = chain[::-1]          # X_0, ..., X_n = X
        for j in range(1, len(chain)):
            key = (chain[j - 1], chain[j], A, Y)
            if key in seen: continue
            seen.add(key)
            Xj, Xp = qs[chain[j]], qs.get(chain[j - 1])
            p0 = Xj.P[0] == chain[j - 1]
            ident = Xp is not None and Xj.v == child_id(Xp.v)
            st[("step j", min(j, 3), "X_j.P[0] == X_{j-1}", p0, "identity rotation", ident)] += 1
for k in sorted(st, key=str): print(k, st[k])
