"""R17: Lemma 7.3 T6 first clause (EDGE/square sense) at Ford circles, on the REAL tiles in the real frame, with the
R tiles of e.leftdecomp built from the real v_0i = i v_i0 in SLOT labels, read (i) literally and (ii) through L23's
relabelling phi (annals_succ.mren: slots 2<->3, R index (1,0,3,2)). Split by the orientation of the real frame relative
to L23's canonical Ford model (det(v_role1, v_role2) > 0: orientation-preserving; < 0: reversing; see
r17_fordbase_mirror.py). Degenerate (line) pieces are empty square sets (no edges), so they never violate the EDGE
clause. Also records the slot of the line, and the VERTEX-sense non-adjacent contacts (footprints meet, not figure-adjacent).
Usage: python3 r17_ford_t6_real.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2]); K = int(sys.argv[1]); sys.argv = sys.argv[:1]
from collections import Counter
import annals_odo as AO, annals_succ as SU, annals_tiles73 as A7
from annals_odo import gi
names, E, _ = A7.fig_from_txt(A7.FIG_TXT); Eset = {frozenset(e) for e in E}
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def edges(S):
    out = set()
    for (x, y) in S:
        out |= {((x, y), (x + 1, y)), ((x, y), (x, y + 1)), ((x + 1, y), (x + 1, y + 1)), ((x, y + 1), (x + 1, y + 1))}
    return out
ROT = ((1, 2, 3), (2, 3, 1), (3, 1, 2))
st = Counter(); ex = {}
for q in quads.values():
    if not any(p[0] == 0 for p in q.P) or q.C[0] <= 4: continue
    nonline = sorted(p[0] for p in q.P if p[0] > 0)
    if nonline[0] < 4: continue                                    # T6 needs c2 > 1 (q2 >= 2)
    vs, _ = AO.vi0(q); v0 = {m + 1: gi(vs[m]) for m in range(3)}
    role = {m: (3 if p[0] == 0 else (1 if p == q.P[0] else 2)) for m, p in enumerate(q.P)}
    inv = {r: m for m, r in role.items()}
    a, b = vs[inv[1]], vs[inv[2]]; orient = "preserving" if a[0] * b[1] - a[1] * b[0] > 0 else "REVERSING"
    line_slot = [m + 1 for m, p in enumerate(q.P) if p[0] == 0][0]
    T = {}
    for u in q.subs:
        T["T%d%s" % u["lab"]] = set() if u["deg"] else set(u["sq"])
    def sh(S, v): return {(x + v[0], y + v[1]) for (x, y) in S}
    for (i, j, k) in ROT:
        T["R%d0" % i] = sh(T["T%d+" % i], v0[k]); T["R%d1" % i] = sh(T["T%d+" % i], (-v0[j][0], -v0[j][1]))
        T["R%d2" % i] = sh(T["T%d-" % i], (-v0[k][0], -v0[k][1])); T["R%d3" % i] = sh(T["T%d-" % i], v0[j])
    Ed = {n: edges(S) for n, S in T.items()}
    for tag, L in (("literal slot labels", lambda n: n), ("phi-transported", SU.mren)):
        bad = [(x, y) for x in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-") for y in names
               if y != x and ((Ed[L(x)] & Ed[L(y)]) or (T[L(x)] & T[L(y)])) and frozenset((x, y)) not in Eset]
        def vts(S): return {(x + a, y + b) for (x, y) in S for a in (0, 1) for b in (0, 1)}
        vb = sorted({tuple(sorted((x, y))) for x in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-") for y in names
                     if y != x and T[L(x)] and T[L(y)] and (vts(T[L(x)]) & vts(T[L(y)])) and frozenset((x, y)) not in Eset})
        st[(orient, tag, "VERTEX-sense non-adjacent contacts", str(vb), "sizes", str(sorted({len(vts(T[L(x)]) & vts(T[L(y)])) for x, y in vb})))] += 1
        key = (orient, "line in slot %d" % line_slot, tag, "PASS" if not bad else "FAIL")
        st[key] += 1
        if bad and key not in ex: ex[key] = (q.C, bad[:3])
for k in sorted(st, key=str): print(k, st[k])
for k, v in ex.items(): print("example", k, v)
