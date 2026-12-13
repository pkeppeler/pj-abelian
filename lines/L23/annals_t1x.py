"""L23: T1 in the overlapping-index form used by lines/L21/R2_upper.md sec. 4.2 step 4(iii):
T0 \\ (T_1^+ \\ Q) and T0 \\ (T_1^- \\ Q) are discs (Q = T_1^+ n T_1^-), for every circle with overlap.
No translates are used (no lattice). Usage: python3 annals_t1x.py K"""
import sys
from collections import Counter
import annals_odo as AO, annals_tiles73 as A7
K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
st = Counter(); bad = []
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    AO.build(q, get, Counter())
    nd = {u["lab"]: set(u["sq"]) for u in q.subs if not u["deg"]}
    if (1, "+") not in nd or (1, "-") not in nd: continue
    Q = nd[(1, "+")] & nd[(1, "-")]
    if not Q: continue
    st["circles with overlap"] += 1
    for s in "+-":
        R = set(q.sq) - (nd[(1, s)] - Q)
        if A7.is_disc(R): st["disc"] += 1
        else: st["NOT disc"] += 1; bad.append((q.C, s))
for k in sorted(st): print("  ", k, st[k])
print("failures:", bad[:10]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
