"""R21: is 11.20's induction-hypothesis case split exhaustive?
For every circle Q (c0 <= K) with exactly one unit parent and no line parent, in either stored orientation, take
C1 = the largest parent, C2 = the other non-unit parent, C3 = the unit parent, and the smaller quadruples
Q1 = quadruple of C1, Q2 = quadruple of C2 (11.20: Q1 = (C1; C4, C2, C3), Q2 = (C2; C3, C5, C6)).
Classify each of Q1, Q2 by its parents' curvatures:
  GEN1   no line, exactly one unit parent, other two parents distinct and >= 4   (11.20: "this same induction")
  DIAM   no line, two unit parents, c = 2k(k+1) with k >= 2                       (11.15's scope)
  FORD   a line parent and c > 4                                                  (11.14/11.16's scope: 4 < c = q^2)
  ROOT4  c = 4 (two units and a line)                                             (in NEITHER 11.14 nor 11.15)
  OTHER  anything else (would break exhaustiveness)
Also checks the genealogy 11.20 assumes: C3 is a parent of both C1 and C2, and C2 is a parent of C1.
Usage: python3 r21_split.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2])
from collections import Counter
import annals_odo as AO

K = int(sys.argv[1]); quads = AO.enumerate_quads(K)
def kind(Q):
    r = [p[0] for p in Q.P]; c = Q.C[0]
    z, u = r.count(0), r.count(1)
    if c == 4: return "ROOT4"
    if z >= 1: return "FORD" if c > 4 else "OTHER"
    if u == 2:
        k = next((k for k in range(2, 200) if 2 * k * (k + 1) == c), None)
        return "DIAM" if k else "OTHER"
    if u == 1:
        o = sorted(x for x in r if x != 1)
        return "GEN1" if o[0] >= 4 and o[0] != o[1] else "OTHER"
    return "OTHER"

st = Counter(); ex = {}
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    r = [p[0] for p in q.P]
    if 0 in r or r.count(1) != 1: continue
    orient = "Annals" if r[0] > r[1] > r[2] else ("mirror" if r[0] > r[2] > r[1] else "other-order")
    nonu = sorted([p for p in q.P if p[0] != 1], key=lambda p: -p[0]); C1, C2 = nonu; C3 = [p for p in q.P if p[0] == 1][0]
    assert C1 == q.P[0], ("C1 not slot 0", q.C)
    Q1, Q2 = quads[C1], quads[C2]
    gen = (C3 in Q1.P) and (C3 in Q2.P) and (C2 in Q1.P)
    st[("genealogy C3|C1, C3|C2, C2|C1", gen)] += 1
    st[("orientation", orient)] += 1
    for nm, Qx in (("Q1", Q1), ("Q2", Q2)):
        kd = kind(Qx); st[(nm, kd)] += 1
        ex.setdefault((nm, kd), (q.C, sorted(r, reverse=True), Qx.C, sorted((p[0] for p in Qx.P), reverse=True)))
    st[("pair", kind(Q1), kind(Q2))] += 1
for k in sorted(st, key=str): print(k, st[k])
print("examples (Q, parent curvatures, Qx, Qx parent curvatures):")
for k in sorted(ex): print(" ", k, ex[k])
bad = st[("Q1", "OTHER")] + st[("Q2", "OTHER")] + st[("genealogy C3|C1, C3|C2, C2|C1", False)] + st[("orientation", "other-order")]
print("# ROOT4 occurrences (not covered by 11.14 or 11.15):", st[("Q1", "ROOT4")] + st[("Q2", "ROOT4")])
print("# RESULT", "PASS (split exhaustive given ROOT4 as a 4th case)" if not bad else "FAIL (%d)" % bad)
