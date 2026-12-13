"""L23 M6d: side condition of the string-concatenation lemma (Lemma 8.1 / S81 in REPORT sec. 9.8): for every circle
C0 (1 < c0 <= K) and every parent C_i with c_i > 0, the endpoints R_i^-, R_i^+ of C0's C_i boundary string are NOT
neighbours in the C_i tiling, i.e. v_0i = R_i^+ - R_i^- is not +-v(P, C_i) for a parent P of C_i.
(If they were neighbours, the string R_i^- -> R_i^+ would be the 2-tile string and the decomposition of Lemma 9.7
would be false.) Lattice: Lambda_{C_i} (neighbour vectors of the C_i tiling). Usage: python3 annals_s81.py K"""
import sys
from collections import Counter
import annals_odo as AO, annals_web as AW
from annals_odo import gi
K = int(sys.argv[1]); quads = AO.enumerate_quads(K); V, _ = AW.collect_vectors(quads)
st = Counter(); bad = []
for q in quads.values():
    vs, _ = AO.vi0(q)
    for i, P in enumerate(q.P):
        if P[0] <= 1: st["c_i <= 1 skipped"] += 1; continue
        v0i = gi(vs[i])
        nbr = {vv for PP in quads[P].P for (vv, _) in V[(PP, P)]} | {(-vv[0], -vv[1]) for PP in quads[P].P for (vv, _) in V[(PP, P)]}
        if v0i in nbr: bad.append((q.C, P))
        else: st["endpoints not adjacent"] += 1
print(dict(st), "violations:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
