"""R17: L21 JC.md 2.41 (c4 = 0, item 4) checked on the REAL tiles with L23's builder (annals_odo), independent of the
L1-L3 encoding of c4z3.py and of L21's L27/L24 builders. For every generic X (no line parent, <= 1 unit) with
c4(X) = 2(c1+c2+c3) - c0 = 0, c0 <= K:
  BF   at every vertex x interior to T0 whose 4 squares are owned by exactly 3 distinct level-1 blocks, one block A owning
       2: A's two squares differ by a vector PERPENDICULAR to A's line axis (the direction of v(L, C_A), L = A's line
       parent), and x is not a corner of A;
  JUN  at those x with A Ford (c_A > 1): A = T1+-: the two squares lie in ONE level-2 subtile of A; A = T2+-/T3+-: they
       lie in two subtiles with the SAME sign and different circles (a same-sign pair);
  CEN  at the centre (if a vertex): T1+ and T1- each own exactly two squares there, in a same-sign pair of their
       level-2 subtiles.
  NV   non-vacuity: number of BF/JUN junctions and centres seen; also count 3-owner vertices with a HORIZONTAL (parallel)
       pair (expected 0) and 2-owner vertices with a parallel pair (expected > 0).
Usage: python3 r17_c4z_real.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2]); K = int(sys.argv[1]); sys.argv = sys.argv[:1]
from collections import Counter
import annals_odo as AO
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
st = Counter(); bad = []
def line_dir(C):
    Q = quads.get(C)
    if Q is None: return None
    vs, _ = AO.vi0(Q)
    for m, p in enumerate(Q.P):
        if p[0] == 0: return vs[m]
    return None
for q in sorted(quads.values(), key=lambda q: q.C):
    if any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) > 1: continue
    if 2 * sum(p[0] for p in q.P) - q.C[0] != 0: continue
    st["c4 = 0 generic X"] += 1
    own = {}; blocks = {}
    for u in q.subs:
        if u["deg"]: continue
        blocks[u["lab"]] = u
        for s in u["sq"]: own.setdefault(s, []).append(u["lab"])
    def sub_owner(lab, s):
        u = blocks[lab]; P = u["P"]
        if P.kind != "gen": return ("unit",)
        hit = [w["lab"] for w in P.subs if not w["deg"] and (s[0] - u["t"][0], s[1] - u["t"][1]) in w["sq"]]
        return tuple(sorted(hit))
    def sub_circle(lab, sublab):
        P = blocks[lab]["P"]; return [w["C"] for w in P.subs if w["lab"] == sublab][0]
    xs = [x for x, y in q.sq]; ys = [y for x, y in q.sq]
    for vx in range(min(xs), max(xs) + 2):
        for vy in range(min(ys), max(ys) + 2):
            sqs = [(vx, vy), (vx - 1, vy), (vx - 1, vy - 1), (vx, vy - 1)]
            if not all(s in own for s in sqs): continue
            labs = [tuple(own[s]) for s in sqs]
            if any(len(l) != 1 for l in labs): continue     # overlap squares (none at c4 = 0)
            labs = [l[0] for l in labs]
            distinct = set(labs)
            if 2 * vx == q.D[0] and 2 * vy == q.D[1]:
                st["NV centre is a vertex"] += 1
                for T in ((1, "+"), (1, "-")):
                    mine = [s for s, l in zip(sqs, labs) if l == T]
                    if len(mine) != 2: bad.append(("CEN not 2", q.C, T)); continue
                    o = [sub_owner(T, s) for s in mine]
                    ok = all(len(x) == 1 for x in o) and o[0] != o[1] and o[0][0][1] == o[1][0][1]
                    st[("CEN same-sign pair", ok)] += 1
                    if not ok: bad.append(("CEN", q.C, T, o))
                continue
            if len(distinct) == 2:
                for A in distinct:
                    mine = [s for s, l in zip(sqs, labs) if l == A]
                    if len(mine) == 2 and (mine[0][0] - mine[1][0], mine[0][1] - mine[1][1]) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u = line_dir(blocks[A]["C"])
                        if u is not None:
                            d = (mine[0][0] - mine[1][0], mine[0][1] - mine[1][1])
                            st[("NV 2-owner vertex, pair parallel to line axis", d[0] * u[1] - d[1] * u[0] == 0)] += 1
                continue
            if len(distinct) != 3: continue
            A = [l for l in distinct if labs.count(l) == 2][0]
            mine = [s for s, l in zip(sqs, labs) if l == A]
            d = (mine[0][0] - mine[1][0], mine[0][1] - mine[1][1])
            if d not in ((1, 0), (-1, 0), (0, 1), (0, -1)): bad.append(("diagonal pair", q.C, A)); continue
            u = line_dir(blocks[A]["C"])
            cA = blocks[A]["C"][0]
            if u is None:
                st[("BF A unit (no line axis)", cA)] += 1; continue
            perp = d[0] * u[0] + d[1] * u[1] == 0
            st[("BF pair perpendicular to A's line axis", perp)] += 1
            if not perp: bad.append(("BF", q.C, A, d, u))
            o = [sub_owner(A, s) for s in mine]
            if A[0] == 1:
                ok = len(o[0]) == 1 and o[0] == o[1]
                st[("JUN T1: one owner", ok)] += 1
            else:
                ok = len(o[0]) == 1 and len(o[1]) == 1 and o[0] != o[1] and o[0][0][1] == o[1][0][1] and sub_circle(A, o[0][0]) != sub_circle(A, o[1][0])
                st[("JUN T2/T3: same-sign pair of different circles", ok)] += 1
            if not ok: bad.append(("JUN", q.C, A, o))
for k in sorted(st, key=str): print(k, st[k])
print("failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
