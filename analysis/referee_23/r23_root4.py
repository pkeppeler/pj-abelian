"""R22 (referee_23 sec. 11): independent re-derivation of the ROOT4 base: Lemma 7.3 T3, T4, T5 at the c0 = 4
quadruples (C; U, U', L) of one period, every slot choice and every rotation s = 0..3, in the EDGE sense.
Written from the definitions (annals_tiles73 docstring; REPORT 6.1 EDGE), NOT from analysis/referee_21/r21_root4.py.
Tiles, v_i0 and the canonical parent tiles come from annals_odo (L23), read-only.
EDGE touch (A, B tiles = square sets): no common square; the common edges (unit edges with one incident square in A
and the other in B) form a simple path with >= 1 edge whose vertex set is foot(A) n foot(B).
Degenerate tile (line parent, a point p): touches B iff p is a boundary vertex of B (some incident square not in B).
Touching triple: pairwise touching, and exactly one vertex common to all three feet (a point's foot is {p}).
Instances (Q's frame, offsets from cent(T0)):
  T3 (s, i, j): (T0, T0 + i^s v_i0, T0 - i^s v_j0)
  T4 (s, i):    (T0, T0 + i^s v_i0, T_i at i^s (v_i0 + i v_i0)/2)
  T5 (s, i, j): (T0, T_i at i^s (v_i0 + i v_i0)/2, T_j at i^s (v_j0 - i v_j0)/2)
Expected: T3 and T5 on rotation pairs j = i + 1 (cyclic, stored slots) hold for every s; T4 holds for every i, s.
Controls (must fail somewhere): T5 on reversed pairs j = i - 1; T4 with Z shifted by one square.
Info only: T3 on reversed pairs (T3 is symmetric in i, j up to s + 2); T4 with Z at i^s (v_i0 - i v_i0)/2.
Usage: python3 r23_root4.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L23"))
sys.argv = [sys.argv[0]]
import annals_odo as AO
from collections import Counter
quads = AO.enumerate_quads(6); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
roots = [q for q in quads.values() if q.C[0] == 4]
def rot(z, s):
    for _ in range(s): z = (-z[1], z[0])
    return z
def add(z, w): return (z[0] + w[0], z[1] + w[1])
def sub(z, w): return (z[0] - w[0], z[1] - w[1])
def place(P, D2):
    """tile of circle P with doubled centroid D2 (None P: a line, returns ('pt', p))."""
    if P is None:
        assert D2[0] % 2 == 0 and D2[1] % 2 == 0, "line point not a vertex"; return ("pt", (D2[0] // 2, D2[1] // 2))
    d = sub(D2, P.D); assert d[0] % 2 == 0 and d[1] % 2 == 0, "non-integral placement"
    t = (d[0] // 2, d[1] // 2); return ("sq", frozenset((x + t[0], y + t[1]) for (x, y) in P.sq))
def foot(T):
    if T[0] == "pt": return {T[1]}
    return AO.verts_of(T[1])
def bdry(S):
    out = set()
    for (x, y) in S:
        for p in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)):
            if any(s not in S for s in ((p[0], p[1]), (p[0] - 1, p[1]), (p[0] - 1, p[1] - 1), (p[0], p[1] - 1))): out.add(p)
    return out
def touch(A, B):
    if A[0] == "pt" and B[0] == "pt": return False
    if A[0] == "pt": A, B = B, A
    if B[0] == "pt": return B[1] in bdry(A[1])
    SA, SB = A[1], B[1]
    if SA & SB: return False
    E = []
    for (x, y) in SA:
        for nb, e in (((x + 1, y), ((x + 1, y), (x + 1, y + 1))), ((x - 1, y), ((x, y), (x, y + 1))),
                      ((x, y + 1), ((x, y + 1), (x + 1, y + 1))), ((x, y - 1), ((x, y), (x + 1, y)))):
            if nb in SB: E.append(e)
    if not E: return False
    V = set(p for e in E for p in e)
    if V != (AO.verts_of(SA) & AO.verts_of(SB)): return False
    deg = Counter(p for e in E for p in e)
    if max(deg.values()) > 2 or len(V) != len(E) + 1: return False        # path: tree with max degree 2
    adj = {p: [] for p in V}
    for u, w in E: adj[u].append(w); adj[w].append(u)
    st = [next(iter(V))]; seen = set(st)
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen: seen.add(w); st.append(w)
    return seen == V
def triple(A, B, C):
    if not (touch(A, B) and touch(A, C) and touch(B, C)): return False
    return len(foot(A) & foot(B) & foot(C)) == 1
st = Counter(); bad = 0
print("c0 = 4 quadruples:", [(q.C, q.P) for q in roots])
for q in roots:
    vs, _ = AO.vi0(q); T0 = ("sq", frozenset(q.sq)); D = q.D
    par = [get(P) for P in q.P]
    def tr(T, off): return ("sq", frozenset((x + off[0], y + off[1]) for (x, y) in T[1]))
    for s in range(4):
        for i in range(3):
            vi = rot(vs[i], s); vii = rot(add(vs[i], (-vs[i][1], vs[i][0])), s); vim = rot(sub(vs[i], (-vs[i][1], vs[i][0])), s)
            Y = tr(T0, vi)
            for nm, off2 in (("T4", vii), ("T4 with Z at (v - iv)/2 (info: tiny tiles, not discriminating)", vim),
                             ("T4-control Z shifted by one square", add(vii, (2, 0)))):
                Z = place(par[i], add(D, off2)); ok = triple(T0, Y, Z)
                st[(nm, ok)] += 1
                if nm == "T4" and not ok: bad += 1; print("FAIL T4", q.C, s, i)
            for j in range(3):
                if j == i: continue
                cyc = j == (i + 1) % 3
                vj = rot(vs[j], s); vjm = rot(sub(vs[j], (-vs[j][1], vs[j][0])), s)
                ok3 = triple(T0, Y, tr(T0, (-vj[0], -vj[1])))
                ok5 = triple(T0, place(par[i], add(D, vii)), place(par[j], add(D, vjm)))
                st[("T3", "rotation pair" if cyc else "reversed pair (control)", ok3)] += 1
                st[("T5", "rotation pair" if cyc else "reversed pair (control)", ok5)] += 1
                if cyc and not (ok3 and ok5): bad += 1; print("FAIL", "T3" if not ok3 else "T5", q.C, s, i, j)
for k in sorted(st, key=str): print("  ", k, st[k])
ctl = all(st[k] > 0 for k in (("T4-control Z shifted by one square", False), ("T5", "reversed pair (control)", False)))
print("controls fail somewhere:", ctl)
print("RESULT", "PASS" if bad == 0 and len(roots) == 2 and ctl else "FAIL")
sys.exit(0 if bad == 0 and len(roots) == 2 and ctl else 1)
