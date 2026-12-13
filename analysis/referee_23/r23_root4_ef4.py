"""R22 (referee_23 sec. 12): independent check of L23 REPORT 11.21(d), the (EF-4) tile part at the ROOT4 centres
(Q = the two c0 = 4 roots: two units and a line). Own code; reads only annals_odo (tiles, v_i0, Def. 9.3 children).
For each root Q, each instance from the real tiles (T4 (s, i); T5 (s, i, j), all ordered i != j; s = 0..3; the line
excluded as a member, as in 11.21):
  members X = T_Q, Y, Z placed as in Lemma 7.3 (T4: Y = T_Q + i^s v_i0, Z = T_i at i^s (v_i0 + i v_i0)/2;
  T5: Y = T_i at i^s (v_i0 + i v_i0)/2, Z = T_j at i^s (v_j0 - i v_j0)/2);
  x = the unique vertex common to the three members (else: "no common vertex", out of scope);
  U = the member owning two of the four squares at x (the others own one each);
  split: U's two squares at x lie in two different Def. 9.3 children of U; same-sign: the children have the same sign;
  partner of a split child P (owning u in U at x): a piece with P's circle, among the other two members and their
  Def. 9.3 children, owning an outside square at x edge-adjacent to u.
Claims (11.21(d)): U is always a Q copy; every same-sign split has BOTH partners.
Gate: at least one touching instance, at least one same-sign split, every split examined (non-vacuity).
Mutant --mut-orient: U's children reflected (transpose about U's centre), a wrong Def. 9.3 orientation at c = 4.
Usage: python3 r23_root4_ef4.py [--mut-orient]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L23"))
MUT = "--mut-orient" in sys.argv; sys.argv = [sys.argv[0]]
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
def iz(z): return (-z[1], z[0])
st = Counter(); bad = 0
for q in roots:
    vs, _ = AO.vi0(q); D = q.D
    kids0 = [(u["C"], u["lab"][1], frozenset(u["sq"])) for u in q.subs if not u["deg"]]
    if MUT:   # transpose U's children about T_Q's centre (doubled centre D): (x, y) square -> reflected square
        def tp(s):   # reflect the square's doubled centre across the diagonal through T_Q's doubled centre D
            cx, cy = D; X, Y = 2 * s[0] + 1, 2 * s[1] + 1; X2, Y2 = cx + (Y - cy), cy + (X - cx)
            return ((X2 - 1) // 2, (Y2 - 1) // 2)
        kids0 = [(c, sg, frozenset(tp(s) for s in S)) for (c, sg, S) in kids0]
        assert frozenset().union(*[S for _, _, S in kids0]) == frozenset(q.sq), "mutant must keep T_Q's squares"
    def qcopy(off): return ("Q", q.C, frozenset((x + off[0], y + off[1]) for (x, y) in q.sq),
                            [(c, sg, frozenset((x + off[0], y + off[1]) for (x, y) in S)) for (c, sg, S) in kids0])
    def parent(i, D2):
        P = get(q.P[i])
        if P is None: return None
        d = sub(D2, P.D); assert d[0] % 2 == 0 and d[1] % 2 == 0
        t = (d[0] // 2, d[1] // 2); return ("P", q.P[i], frozenset((x + t[0], y + t[1]) for (x, y) in P.sq), [])
    combos = []
    for s in range(4):
        for i in range(3):
            vi = rot(vs[i], s); w = rot(add(vs[i], iz(vs[i])), s)
            combos.append((("T4", s, i), [qcopy((0, 0)), qcopy(vi), parent(i, add(D, w))]))
            for j in range(3):
                if j == i: continue
                wj = rot(sub(vs[j], iz(vs[j])), s)
                combos.append((("T5", s, i, j), [qcopy((0, 0)), parent(i, add(D, w)), parent(j, add(D, wj))]))
    for name, mem in combos:
        if any(m is None for m in mem): st["line member: excluded"] += 1; continue
        common = AO.verts_of(mem[0][2]) & AO.verts_of(mem[1][2]) & AO.verts_of(mem[2][2])
        if len(common) != 1: st["no unique common vertex (out of scope)"] += 1; continue
        (x,) = tuple(common); four = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        own = [[s_ for s_ in four if s_ in m[2]] for m in mem]
        if sorted(len(o) for o in own) != [1, 1, 2]: st["not 2-1-1 at x"] += 1; continue
        ui = [k for k in range(3) if len(own[k]) == 2][0]; U = mem[ui]
        st[("U kind", "Q copy" if U[0] == "Q" else "parent tile")] += 1
        if U[0] != "Q": bad += 1; print("FAIL U not a Q copy", q.C, name); continue
        ch = [[c for c in U[3] if s_ in c[2]] for s_ in own[ui]]
        if any(len(c) != 1 for c in ch): st["U-square in 0 or 2 children (overlap)"] += 1; continue
        c0, c1 = ch[0][0], ch[1][0]
        if c0 is c1 or c0[2] == c1[2]: st["no split (one child owns both)"] += 1; continue
        if c0[1] != c1[1]: st["opposite-sign split"] += 1; continue
        st["same-sign split"] += 1
        outside = [s_ for s_ in four if s_ not in U[2]]
        others = [mem[k] for k in range(3) if k != ui]
        cand = [(m[1], m[2]) for m in others] + [(c[0], c[2]) for m in others for c in m[3]]
        nboth = 0
        for u, c in zip(own[ui], (c0, c1)):
            adj = [o for o in outside if abs(o[0] - u[0]) + abs(o[1] - u[1]) == 1]
            hit = [p for p in cand if p[0] == c[0] and any(o in p[1] for o in adj)]
            kind = ("partner exists", "member itself" if any(p[1] in [m[2] for m in others] for p in hit) else "piece of a member") if hit else ("partner MISSING",)
            st[kind] += 1; nboth += bool(hit)
        if nboth != 2: bad += 1; print("FAIL partner missing", q.C, name)
print("roots:", [(q.C, [p[0] for p in q.P]) for q in roots])
for k in sorted(st, key=str): print("  ", k, st[k])
gate = len(roots) == 2 and st["same-sign split"] > 0 and sum(v for k, v in st.items() if isinstance(k, tuple) and k[0] == "U kind") > 0
print("GATE non-vacuity (2 roots, touching instances, same-sign splits examined):", gate)
print("RESULT", "PASS" if bad == 0 and gate else "FAIL")
sys.exit(0 if bad == 0 and gate else 1)
