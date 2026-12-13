"""Referee 12: the edge fact used by the ghost-rule count (L24 LAP.md sec. 4) and by Lemma 1's bookkeeping:
for a tile T and adjacent vertices x, y of foot(T), some square of T contains the edge xy.
Checked directly on every canonical tile T_C, 1 < c <= K (ref8 tiles).  Usage: python3 -I ref12_edges.py K"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_8"))
import ref8_tiles as R8
K = int(sys.argv[1]); quads, tiles, get = R8.build(K)
bad = []; n = 0; e = 0
for C, T in tiles.items():
    S = T.S; F = {(q[0] + a, q[1] + b) for q in S for a in (0, 1) for b in (0, 1)}; n += 1
    for x in F:
        for d in ((1, 0), (0, 1)):
            y = (x[0] + d[0], x[1] + d[1])
            if y not in F: continue
            e += 1
            sq = [x, (x[0], x[1] - 1)] if d == (1, 0) else [x, (x[0] - 1, x[1])]
            if not any(s in S for s in sq): bad.append((C, x, y))
print(f"ref12_edges.py K = {K}: {n} tiles, {e} foot edges, uncarried: {len(bad)}", bad[:10])
print("RESULT:", "PASS" if not bad else "FAIL")
