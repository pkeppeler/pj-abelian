"""R17: L23 M40 (annals_fordbase.py). VAL maps half of the real Ford circles onto the canonical model by an
orientation-REVERSING square symmetry (g1: (q-1-a, b), g4: (b, a); det -1). For a reflection lin, lin(i v) = -i lin(v),
so a real T4/T5 statement (tiles at (v + i v)/2, (v - i v)/2) becomes a canonical statement at the CONJUGATE positions:
  T4m_i: (F, F + V_i0, tile_i at (V_i0 - i V_i0)/2)     [eps = -1 class; for eps = +1 apply sigma]
  T5m_(i,j): (F, tile_i at (V_i0 - i V_i0)/2, tile_j at (V_j0 + i V_j0)/2)
The cell table of M40 checks only the unconjugated forms. This script:
  (1) records which D4 element VAL uses per circle (det +1 / -1);
  (2) evaluates the conjugated forms T4m (i = 1,2,3) and T5m (all 6 ordered pairs) in every M40 cell, with M40's own
      cell machinery (objects extended; breakpoints recomputed over the extended form set);
  (3) checks T4 and T5 (rotation pairs, by SLOT as Lemma 7.3 states them) directly on the real Ford tiles in their
      real frame, real v_i0 (annals_odo), every Ford circle 4 < c <= K.
Usage: python3 r17_fordbase_mirror.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2])
K = int(sys.argv[1]); sys.argv = sys.argv[:2]
from collections import Counter
from fractions import Fraction as Fr
import annals_fordbase as FB
import annals_odo as AO
from annals_odo import verts_of

# (2) conjugated forms in cells
O = FB.objects()
for i in (1, 2, 3):
    O["T4m%d" % i] = FB.tile_at(i, FB.vadd(FB.CENT, FB.vsc(Fr(1, 2), FB.vadd(FB.V0[i], FB.vneg(FB.V0i[i])))))
    O["T5mb%d" % i] = FB.tile_at(i, FB.vadd(FB.CENT, FB.vsc(Fr(1, 2), FB.vadd(FB.V0[i], FB.V0i[i]))))
xs, ys = FB.forms(O); bps, reps = FB.cells(xs, ys)
print("extended forms: %d x, %d y; breakpoints %s" % (len(xs), len(ys), [str(b) for b in bps]))
tab = Counter()
for name, r, q1, q2 in reps:
    C = {n: FB.concrete(U, q1, q2) for n, U in O.items()}
    Fc = C["F"]
    row = []
    for i in (1, 2, 3):
        ok = FB.tripleE(Fc, C["F+v%d0" % i] if ("F+v%d0" % i) in C else None, C["T4m%d" % i]); row.append(("T4m%d" % i, ok)); tab[("T4m%d" % i, ok)] += 1
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            if i == j: continue
            ok = FB.tripleE(Fc, C["T4m%d" % i], C["T5mb%d" % j]); tab[("T5m(%d,%d)" % (i, j), ok)] += 1
    print("CELL %-18s (%d,%d): %s" % (name, q1, q2, " ".join("%s=%s" % (k, "Y" if v else "n") for k, v in row)))
for k in sorted(tab, key=str): print("#", k, tab[k])

# (1)+(3) real data
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def gi(v): return (-v[1], v[0])
def touch(A, B):
    if A & B: return False
    return len(verts_of(A) & verts_of(B)) >= 2
def tile_sq(C, Dd):   # canonical tile of circle C placed with doubled centroid Dd
    if C[0] == 0: return None
    P = get(C); t = ((Dd[0] - P.D[0]) // 2, (Dd[1] - P.D[1]) // 2)
    assert (Dd[0] - P.D[0]) % 2 == 0 and (Dd[1] - P.D[1]) % 2 == 0
    return {(x + t[0], y + t[1]) for (x, y) in P.sq}
st = Counter()
for q in quads.values():
    if not any(p[0] == 0 for p in q.P) or q.C[0] <= 4: continue
    vs, _ = AO.vi0(q); F = q.sq; D = q.D
    for i in range(3):
        if q.P[i][0] == 0: continue
        Ti = tile_sq(q.P[i], (D[0] + vs[i][0] + gi(vs[i])[0], D[1] + vs[i][1] + gi(vs[i])[1]))
        Fv = {(x + vs[i][0], y + vs[i][1]) for (x, y) in F}
        ok = touch(F, Fv) and touch(F, Ti) and touch(Fv, Ti) and len(verts_of(F) & verts_of(Fv) & verts_of(Ti)) == 1
        st[("real T4 (non-line slot)", ok)] += 1
    for (i, j) in ((0, 1), (1, 2), (2, 0)):
        if q.P[i][0] == 0 or q.P[j][0] == 0: continue
        Ti = tile_sq(q.P[i], (D[0] + vs[i][0] + gi(vs[i])[0], D[1] + vs[i][1] + gi(vs[i])[1]))
        Tj = tile_sq(q.P[j], (D[0] + vs[j][0] - gi(vs[j])[0], D[1] + vs[j][1] - gi(vs[j])[1]))
        ok = touch(F, Ti) and touch(F, Tj) and touch(Ti, Tj) and len(verts_of(F) & verts_of(Ti) & verts_of(Tj)) == 1
        st[("real T5 rotation pair, both non-line", ok)] += 1
for k in sorted(st, key=str): print("# REAL", k, st[k])

# (4) which canonical pairs the real slot-rotation pairs become, by orientation of the real frame
or_ = Counter()
for q in quads.values():
    if not any(p[0] == 0 for p in q.P) or q.C[0] <= 4: continue
    vs, _ = AO.vi0(q)
    role = {m: (3 if p[0] == 0 else (1 if p == q.P[0] else 2)) for m, p in enumerate(q.P)}
    inv = {r: m for m, r in role.items()}
    a, b = vs[inv[1]], vs[inv[2]]
    det = a[0] * b[1] - a[1] * b[0]          # canonical det(V10, V20) = q^2 > 0
    pairs = tuple(sorted((role[i], role[j]) for (i, j) in ((0, 1), (1, 2), (2, 0))))
    or_[("orientation-preserving" if det > 0 else "orientation-REVERSING", "slot rotation pairs as role pairs", pairs)] += 1
for k in sorted(or_, key=str): print("# PAIRS", k, or_[k])
