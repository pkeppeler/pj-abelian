"""R17 (task 2): Lemma 7.3 T6, read LITERALLY in a circle's own (clockwise) labels, on Annals-order and mirror circles.
T6's hypothesis c1 >= c2 > 1 holds for both orders (mirror: c1 > c3 > c2 > 1), so T6 as printed claims both.
  (T6b) foot(T1+) n foot(T2+) <= foot(Q2+) n foot(T2+)
  (T6c) foot(T1+) n foot(T1-) <= (foot(Q2+) n foot(S3-)) u foot(Q4-) u (foot(Q3+) n foot(S2-))
  (T6a) among the 18 labelled tiles of Fig. f.righttile, T_i^+- meets only tiles drawn adjacent / overlapping
        (figure adjacency from L23's parsed fig_tile4_adjacency.txt, labels as printed).
Also the relabelled forms (labels through L23's mren) on mirror circles.
Usage: python3 r17_t6lit.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2])
from collections import Counter
import annals_odo as AO
import annals_succ as SU
import annals_tiles73 as A7
from annals_odo import verts_of

K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
adj = {frozenset(e) for e in E}
st = Counter(); ex = {}
for q in sorted(quads.values(), key=lambda q: q.C):
    if any(p[0] <= 1 for p in q.P): continue
    c = [p[0] for p in q.P]
    k = "annals" if c[0] > c[1] > c[2] else "mirror" if c[0] > c[2] > c[1] else None
    if k is None: continue
    T, _ = SU.config(q, quads)
    if "Q4-" not in T: continue
    V = {n: verts_of(S) for n, S in T.items()}
    st[(k, "own labels: T1+ meets T2+", bool(V["T1+"] & V["T2+"]), "T1+ meets T3+", bool(V["T1+"] & V["T3+"]))] += 1
    for rl in ("literal", "relabelled") if k == "mirror" else ("literal",):
        L = (lambda n: SU.mren(n)) if rl == "relabelled" else (lambda n: n)
        f = lambda n: V[L(n)] if not (n[0] in "QS" and n[1] == "4") else V[n]
        b = (f("T1+") & f("T2+")) <= (f("Q2+") & f("T2+"))
        cc = (f("T1+") & f("T1-")) <= ((f("Q2+") & f("S3-")) | V["Q4-"] | (f("Q3+") & f("S2-")))
        a = True
        for x in [n for n in names if n[0] == "T"]:
            for y in names:
                if y == x: continue
                meets = bool(V[L(x)] & V[L(y)])
                if meets and frozenset((x, y)) not in adj: a = False
        for tag, ok in (("T6a", a), ("T6b", b), ("T6c", cc)):
            st[(k, rl, tag, "holds" if ok else "FAILS")] += 1
            if not ok and (k, rl, tag) not in ex: ex[(k, rl, tag)] = q.C
for key in sorted(st, key=str): print(key, st[key])
for key in sorted(ex): print("first failure", key, ex[key])
