"""L27 W2.md 10.17: R20 (referee_21) consumer check.  The only place where dgg_chain.py, dgg_inv.py and ydeep.py read
face OFFSETS (not names) is the junction-face filter "all three face tiles at @0".  Check, on every generic circle
(Annals and mirror order, at most one unit parent), that the faces passing this filter are exactly the level-1
junctions of T0: rho(F) has its four squares owned by three distinct T-pieces of T0 (offset 0), and every such
junction of T0 is rho of exactly one filtered face.  Usage: python3 mirror_face_check.py K"""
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
st = Counter(); TN = ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-")
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    o = "mirror" if S.mirror(q) else "annals"
    T, META = S.config(q, quads)
    owner = {}
    for n in TN:
        for s in T[n]: owner[s] = n
    junc = set()
    for v in verts_of(set(owner)):
        sq = [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)]
        if all(s in owner for s in sq) and len({owner[s] for s in sq}) == 3: junc.add(v)
    hit = Counter()
    for face, src in S.faces(q):
        if not all("@0" in part for part in face.split()[0:3]): continue
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        st[(o, "filtered face rho is a T0 junction", x in junc)] += 1; hit[x] += 1
    st[(o, "every T0 junction is rho of exactly one filtered face", all(hit[v] == 1 for v in junc) and len(junc) == 4)] += 1
for k in sorted(st, key=str): print("  ", k, st[k])
print("RESULT", "PASS" if all(k[-1] for k in st) else "FAIL")
