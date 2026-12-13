"""R21 (item 2, W2 10.15): DT1 checked on the real tiles, independently of dt1_z3.py's model, for every Diamond
quadruple Q = D_k (two unit parents, no line) with c <= K, k = 2 included, both chains.
For every rotation s = 0..3: T4 (each parent i) and T5 (each ORDERED pair (i, j) of distinct parents), placed as in
Lemma 7.3 (doubled centroid offsets i^s 2v_i0 / i^s (v_i0 + i v_i0) / i^s (v_j0 - i v_j0)). Checks:
  (a) T5 is touching (EDGE sense, unique common vertex; own test) iff (i, j) is a rotation pair of Q's stored order;
      every T4 is touching. (dt1_z3's "24 non-touching keys" should be exactly the reversed pairs.)
  (b) DT1 on every touching instance: each Diamond member M owning exactly two squares at x is classified from M's OWN
      Def. 9.3 pieces (annals_odo subs, placed): SPLIT if the two squares lie in two different unit pieces of M,
      POLE if both lie in one non-unit piece and x is a tip of M (|x - cent M| = radius along an axis); compare
      with the rule "pole iff T4 s odd or T5 s even".
Usage: python3 r21_dt1_real.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2])
from collections import Counter
import annals_odo as AO
from annals_odo import gi, ga, gs, gk
K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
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
def bV(S): return {v for e in edges(S) for v in e}
def simple_path(E):
    if not E: return False
    deg = Counter(v for e in E for v in e)
    if any(d > 2 for d in deg.values()) or sum(1 for d in deg.values() if d == 1) != 2: return False
    adj = {}
    for e in E:
        a, b = tuple(e); adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    st0 = next(v for v, d in deg.items() if d == 1); seen = {st0}; stk = [st0]
    while stk:
        for w in adj[stk.pop()]:
            if w not in seen: seen.add(w); stk.append(w)
    return len(seen) == len(deg)
def touch(A, B):
    if A & B: return False
    E = edges(A) & edges(B); return simple_path(E) and {v for e in E for v in e} == (bV(A) & bV(B))
def isdia(C): return C in quads and C[0] > 4 and sum(p[0] == 1 for p in quads[C].P) >= 2 and all(p[0] > 0 for p in quads[C].P)
def rad(C): return [m for m in range(0, 400) if 2 * m * (m + 1) == C[0]][0]
def rot(s, v):
    for _ in range(s): v = gi(v)
    return v
st = Counter(); bad = []
for Q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not isdia(Q.C): continue
    k = rad(Q.C); vs, _ = AO.vi0(Q); P = list(Q.P)
    rotp = {(P[0], P[1]), (P[1], P[2]), (P[2], P[0])}
    def place(C, dD):
        g = get(C); Dt = ga(Q.D, dD)
        assert (Dt[0] - g.D[0]) % 2 == 0 and (Dt[1] - g.D[1]) % 2 == 0
        t = ((Dt[0] - g.D[0]) // 2, (Dt[1] - g.D[1]) // 2)
        return (C, t, {(a + t[0], b + t[1]) for (a, b) in g.sq}, Dt)
    insts = []
    for s in range(4):
        for m, Pi in enumerate(P):
            vi = rot(s, vs[m])
            insts.append(("T4", s, None, [place(Q.C, (0, 0)), place(Q.C, gk(2, vi)), place(Pi, ga(vi, gi(vi)))]))
            for n, Pj in enumerate(P):
                if n == m: continue
                vj = rot(s, vs[n])
                insts.append(("T5", s, (Pi, Pj) in rotp, [place(Q.C, (0, 0)), place(Pi, ga(vi, gi(vi))), place(Pj, gs(vj, gi(vj)))]))
    for kind, s, isrot, mem in insts:
        S = [m_[2] for m_ in mem]
        com = bV(S[0]) & bV(S[1]) & bV(S[2])
        tch = touch(S[0], S[1]) and touch(S[1], S[2]) and touch(S[0], S[2]) and len(com) == 1
        lab = kind if kind == "T4" else ("T5 rotation pair" if isrot else "T5 reversed pair")
        st[("(a)", lab, "touching", tch)] += 1
        if (kind == "T4" or isrot) != tch: bad.append(("touch", Q.C, kind, s, isrot))
        if not tch: continue
        (x,) = tuple(com); sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        for (C, t, Sq, Dt) in mem:
            if not isdia(C): continue
            mine = [q_ for q_ in sqs if q_ in Sq]
            if len(mine) != 2: continue
            g = get(C); pieces = [u for u in g.subs if not u["deg"]]
            def owners(sq_):
                return [i for i, u in enumerate(pieces) if (sq_[0] - t[0] - u["t"][0], sq_[1] - t[1] - u["t"][1]) in u["P"].sq]
            o = [owners(q_) for q_ in mine]
            r = rad(C); off = (2 * x[0] - Dt[0], 2 * x[1] - Dt[1])
            tip = off in ((2 * r, 0), (-2 * r, 0), (0, 2 * r), (0, -2 * r))
            unit = lambda i: pieces[i]["C"][0] == 1
            if len(o[0]) == 1 and len(o[1]) == 1 and o[0] != o[1] and unit(o[0][0]) and unit(o[1][0]): v = "SPLIT"
            elif set(o[0]) & set(o[1]) and tip: v = "POLE"
            else: v = "OTHER"
            rule = "POLE" if (kind == "T4" and s % 2 == 1) or (kind == "T5" and s % 2 == 0) else "SPLIT"
            st[("(b)", kind, "s%2", s % 2, "k=2" if k == 2 else "k>=3", v)] += 1
            if v != rule: bad.append(("DT1", Q.C, kind, s, v))
for key in sorted(st, key=str): print(key, st[key])
print("failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
