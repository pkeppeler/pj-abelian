"""R22: which parent of q is the base (junction-face) instance centre, by q's order. Usage: r23_base_centre.py K"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L23"))
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from collections import Counter
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
st = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
    for face, src in S.faces(q):
        if not all("@0" in p for p in face.split()): continue
        kind, ix, D0, s_ = S.instance([piece(m) for m in src], quads)
        st[("mirror q" if S.mirror(q) else "Annals q", kind, "s=%d" % s_, "centre = stored P2" if D0 == q.P[1] else "centre = stored P3" if D0 == q.P[2] else "centre OTHER")] += 1
for k in sorted(st): print(k, st[k])
