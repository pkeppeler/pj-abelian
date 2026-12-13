"""L27 W2.md 10.13, N3 (level-0 cover) audit. For every generic C0 with a Diamond parent and every junction face, let
A be the T-piece owning two squares at x. Record: A's label (T1 / T2 / T3), A's kind, the source member nested in A,
its kind (unit or not), whether it holds both squares (N3), and the face type (T-only / overlap).
Reduction (W2.md 10.13): if the source member inside a Diamond A is a non-unit piece, N3 holds by SHAPE + Lemma 4.5.
This script certifies that the unit-source case never occurs with a two-square A.  Usage: python3 n3_check.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from annals_odo import verts_of
from collections import Counter
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
isford = lambda C: C in quads and any(p[0] == 0 for p in quads[C].P)
isdia = lambda C: C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2
kindc = lambda C: "U" if C[0] == 1 else ("F" if isford(C) else "D" if isdia(C) else "g")
st = Counter()
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    for face, src in S.faces(q):
        if not all("@0" in part for part in face.split()[0:3]): continue
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        sq4 = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        (A,) = [n for n in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-") if sum(s in T[n] for s in sq4) == 2]
        sqA = {s for s in sq4 if s in T[A]}
        inA = [n for n in src if T[n] <= T[A]]
        ftype = "overlap" if face.split()[1].startswith("T1-") else "T-only"
        for n in inA:
            st[(ftype, "A=" + A[:2], "A kind", kindc(META[A][0]), "source in A", "=" if n == A else "sub",
                "kind", kindc(META[n][0]), "N3 (holds both)", sqA <= T[n])] += 1
for k in sorted(st, key=str): print("  ", k, st[k])
bad = [k for k in st if k[3] == "D" and k[7] == "U"]
print("Diamond A with a unit source member:", sum(st[k] for k in bad))
print("RESULT", "PASS" if not bad and all(k[-1] for k in st) else "FAIL")
