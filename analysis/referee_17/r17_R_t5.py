"""R17 (task 3, M37): independent check that the (R) triples (Q2+, S3-, S4+) and (Q3+, S2-, S4+) (mirror circles:
through annals_succ.mren) are exact Lemma 7.3 T5 instances, on the REAL data, with the rotation-order constraint that
L23's symbolic check (annals_79.sym) does not impose.
T5 (l.1475): for a proper quadruple (D0; P1, P2, P3) and (i, j, k) a ROTATION of (1, 2, 3), the tiles T0 (circle D0),
T_i (circle P_i), T_j (circle P_j) form a touching triple when cent(T_i) - cent(T0) = (v_i0 + v_0i)/2 and
cent(T_j) - cent(T0) = (v_j0 - v_0j)/2; with T2 (IH) the same after rotating both offsets by i^s about cent(T0).
For each circle q (c4 > 0, both orientations, at most one unit parent) and each triple:
  - D0 = the circle of the triple with the largest curvature (must be unique, and every other circle of the triple must
    be a parent of D0 in D0's actual stored quadruple, which is the (c) genealogy rule);
  - with D0's actual stored slots and v_i0 (annals_odo.vi0), find s and slots (i, j) with the doubled real centroid
    offsets equal to i^s (v_i0 + i v_i0) and i^s (v_j0 - i v_j0);
  - record whether (i, j) is a rotation pair (required) and whether a non-rotation match also exists.
Also (c): for every tangent pair (child, parent) used, c(child) > c(parent).
Usage: python3 r17_R_t5.py K L23_DIR [--mutant]   (--mutant: demand the opposite cyclic sense; must FAIL)"""
import sys
sys.path.insert(0, sys.argv[2])
K = int(sys.argv[1]); MUT = "--mutant" in sys.argv; sys.argv = sys.argv[:1] + ["--unit"] + (["--mutant"] if MUT else [])
from collections import Counter
import annals_odo as AO, annals_succ as SU
from annals_odo import ga, gs, gi, gk

quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
ROT = 2 if "--mutant" in sys.argv[3:] or "--mutant" in sys.argv else 1   # mutant: the opposite cyclic sense
def rot(s, x):
    for _ in range(s): x = gi(x)
    return x
st = Counter(); bad = []
for q in sorted(quads.values(), key=lambda q: q.C):
    if not (SU.generic(q) or SU.mirror(q)): continue
    T, META = SU.config(q, quads)
    if "Q4-" not in T: continue
    m = SU.mren if SU.mirror(q) else (lambda n: n)
    orient = "M" if SU.mirror(q) else "A"
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    for tri in (("Q2+", "S3-", "S4+"), ("Q3+", "S2-", "S4+")):
        pcs = [piece(m(n) if n[1] != "4" else n) for n in tri]
        cs = sorted(pcs, key=lambda p: -p[0][0])
        if cs[0][0][0] == cs[1][0][0]: bad.append(("centre not unique", q.C, tri)); continue
        X = cs[0]; D0 = X[0]; Q0 = quads[D0]
        slots = {P: n for n, P in enumerate(Q0.P)}
        others = cs[1:]
        if not all(o[0] in slots for o in others): bad.append(("(c): not parents of the youngest", q.C, tri)); continue
        if not all(o[0][0] < D0[0] for o in others): bad.append(("(c) curvature", q.C, tri))
        vs, _ = AO.vi0(Q0)
        hits = set()
        for (Y, Z) in ((others[0], others[1]), (others[1], others[0])):
            i, j = slots[Y[0]], slots[Z[0]]
            dY, dZ = gs(Y[1], X[1]), gs(Z[1], X[1])
            for s in range(4):
                if dY == rot(s, ga(vs[i], gi(vs[i]))) and dZ == rot(s, gs(vs[j], gi(vs[j]))):
                    hits.add(("rotation" if (j - i) % 3 == ROT else "NON-rotation", s))
        kinds = {h[0] for h in hits}
        tag = "T5 rotation-order instance" if "rotation" in kinds else ("ONLY non-rotation" if kinds else "NO T5 instance")
        fd = "Ford/Diamond centre quadruple (sec. 4 base)" if (any(p[0] == 0 for p in Q0.P) or sum(1 for p in Q0.P if p[0] == 1) >= 2) else "generic centre quadruple (IH)"
        st[(orient, "centre", "C4" if D0 == pcs[2][0] else "C2/C3", fd)] += 1
        st[(orient, tri, tag, "also non-rotation" if "NON-rotation" in kinds and "rotation" in kinds else "")] += 1
        if tag != "T5 rotation-order instance": bad.append((tag, q.C, tri))
for k in sorted(st, key=str): print(k, st[k])
print("failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
