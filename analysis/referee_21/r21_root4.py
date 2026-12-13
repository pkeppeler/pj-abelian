"""R21: Lemma 7.3 T3-T5 at the c0 = 4 roots (two unit parents and a line), checked directly, every rotation s = 0..3
(not via T2), in the EDGE sense, with my own touching test (no annals_tiles73 code). These quadruples are the Q2 of the
72 one-unit-parent circles with c2 = 4 at c <= 600 (r21_split.py); neither 11.14 (Ford, 4 < c) nor 11.15 (Diamond,
k >= 2) covers them. Up to the period there are exactly two such quadruples, so this finite check is a proof for them.
EDGE-touch(A, B): no common square; the common boundary EDGES form one simple path with >= 2 vertices, and every common
vertex lies on it. A line parent is a point p: it touches A iff p is a vertex of dA. Triple: pairwise EDGE-touching and
exactly one common vertex.
T3 (T0, T0 + i^s v_i0, T0 - i^s v_j0); T4 (T0, T0 + i^s v_i0, T_i at i^s (v_i0 + v_0i)/2);
T5 (T0, T_i at i^s (v_i0 + v_0i)/2, T_j at i^s (v_j0 - v_0j)/2), (i, j) rotation pairs of the stored order.
Mutant: T5 with the reversed pairs (j, i) (must fail somewhere).
Usage: python3 r21_root4.py L23_DIR"""
import sys
sys.path.insert(0, sys.argv[1])
from collections import Counter
import annals_odo as AO
from annals_odo import gi, ga, gs, gk
quads = AO.enumerate_quads(12); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def edges(S):
    out = Counter()
    for (x, y) in S:
        for e in (((x, y), (x + 1, y)), ((x, y), (x, y + 1)), ((x + 1, y), (x + 1, y + 1)), ((x, y + 1), (x + 1, y + 1))):
            out[frozenset(e)] += 1
    return {e for e, n in out.items() if n == 1}
def V(S): return {v for (x, y) in S for v in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))}
def bV(S): return {v for e in edges(S) for v in e}
def is_simple_path(E):
    if not E: return False
    deg = Counter(v for e in E for v in e)
    if any(d > 2 for d in deg.values()) or sum(1 for d in deg.values() if d == 1) != 2: return False
    adj = {}
    for e in E:
        a, b = tuple(e); adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    start = next(v for v, d in deg.items() if d == 1); seen = {start}; st = [start]
    while st:
        for w in adj[st.pop()]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen) == len(deg)
def touch(A, B):
    if isinstance(A, tuple) and isinstance(B, tuple): return False
    if isinstance(A, tuple): return A in bV(B)
    if isinstance(B, tuple): return B in bV(A)
    if A & B: return False
    E = edges(A) & edges(B)
    return is_simple_path(E) and {v for e in E for v in e} == (bV(A) & bV(B))
def verts(X): return {X} if isinstance(X, tuple) else bV(X)
def triple(A, B, C): return touch(A, B) and touch(B, C) and touch(A, C) and len(verts(A) & verts(B) & verts(C)) == 1
def rot(s, v):
    for _ in range(s): v = gi(v)
    return v
st = Counter(); bad = []
roots = [q for q in quads.values() if q.C[0] == 4]
for q in roots:
    vs, _ = AO.vi0(q); D0 = q.D; T0 = set(q.sq)
    def sh(S, u): return {(x + u[0], y + u[1]) for (x, y) in S}
    def placed(i, dD):
        P = get(q.P[i]); Dt = ga(D0, dD)
        if P is None:
            assert Dt[0] % 2 == 0 and Dt[1] % 2 == 0; return (Dt[0] // 2, Dt[1] // 2)
        dd = gs(Dt, P.D); assert dd[0] % 2 == 0 and dd[1] % 2 == 0
        return sh(P.sq, (dd[0] // 2, dd[1] // 2))
    for rev in (False, True):
        for (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            if rev: i, j = j, i
            for s in range(4):
                vi, vj = rot(s, vs[i]), rot(s, vs[j])
                A = sh(T0, vi); B = sh(T0, gk(-1, vj))
                Ti = placed(i, ga(vi, gi(vi))); Tj = placed(j, gs(vj, gi(vj)))
                tag = "MUT reversed T5" if rev else ""
                if not rev:
                    for nm, ok in (("T3", triple(T0, A, B)), ("T4", triple(T0, A, Ti))):
                        st[(nm, ok)] += 1
                        if not ok: bad.append((q.C, nm, i, j, s))
                    ok = triple(T0, Ti, Tj); st[("T5", ok)] += 1
                    if not ok: bad.append((q.C, "T5", i, j, s))
                else:
                    st[("MUT reversed-pair T5 holds", triple(T0, Ti, Tj))] += 1
print("roots:", [(q.C, [p[0] for p in q.P]) for q in roots])
for k in sorted(st, key=str): print(k, st[k])
mut_teeth = st[("MUT reversed-pair T5 holds", False)] > 0
print("failures:", bad); print("# RESULT", "PASS" if not bad and len(roots) == 2 and mut_teeth else "FAIL")
sys.exit(0 if not bad and mut_teeth else 1)
