"""Referee 22, item 2: census of the (EF-4) terminal faces by centre quadruple, to test the scope of REPORT 11.21.
Same face loop as L23 annals_ef4_scope.py (read-only import of annals_succ / annals_odo), but each same-sign Ford split
face with a Ford/Diamond centre Q is recorded with Q's curvature, its parents, whether Q is the c = 4 Ford circle
(Ford parameters q1 = q2 = 1, ratio r = 1, outside 11.21 (a)'s cells r > 1), the c = 12 Diamond, and the Ford ratio
r = q1/q2 (Ford parameters q_i = sqrt(c_i) of the two non-line parents, q1 >= q2).
Usage: python3 r22_ef4_terminal_census.py K"""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "lines", "L23"))
K = int(sys.argv[1]); sys.argv = ['x', '--unit']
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
def ford(C): return C in quads and any(p[0] == 0 for p in quads[C].P)
st = Counter(); allterm = Counter()
for q in quads.values():
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    for face, src in S.faces(q):
        common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
        kind, ix, D0, s_ = S.instance([piece(n) for n in src], quads); Q = quads[D0]
        isF = any(p[0] == 0 for p in Q.P); isD = (not isF) and sum(1 for p in Q.P if p[0] == 1) >= 2
        if not (isF or isD): continue
        pc = sorted(p[0] for p in Q.P)
        allterm[("Ford" if isF else "Diamond", Q.C[0] if Q.C[0] in (4, 12) else "other")] += 1
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        two = [n for n in src if sum(s in T[n] for s in sqs) == 2][0]
        Ucls = "U Ford" if ford(META[two][0]) else ("U c=4 tile (Ford by line parent)" if META[two][0][0] == 4 else "U not Ford (c=%d)" % META[two][0][0])
        split = "-"
        if ford(META[two][0]):
            C_, P_, t_ = META[two]
            kids = [] if not getattr(P_, "subs", None) else [((u["C"], u["lab"]), {(a + u["t"][0] + t_[0], b + u["t"][1] + t_[1]) for (a, b) in u["P"].sq}) for u in P_.subs if not u["deg"]]
            s_two = [s for s in sqs if s in T[two]]
            own = {s: [lab for lab, Ss in kids if s in Ss] for s in s_two}
            if len({tuple(v) for v in own.values()}) < 2: split = "no split"
            elif len({l[1][1] for v in own.values() for l in v}) != 1: split = "opposite-sign split"
            else: split = "SAME-SIGN split"
        Ucls = Ucls + ", " + split
        if isF:
            qs = sorted((math.isqrt(c) for c in pc if c > 0), reverse=True)
            r = "r=1 (c=4 Ford, q1=q2=1)" if qs == [1, 1] else ("r=%s/%s" % (qs[0], qs[1]) if qs[1] > 0 else "?")
            rc = "r=1" if qs == [1, 1] else "r>1"
            key = ("Ford Q", rc, Ucls)
        else:
            key = ("Diamond Q c=%d parents %s" % (Q.C[0], pc), Ucls)
        st[key] += 1
for k, v in sorted(allterm.items(), key=str): print("# all terminal faces", k, v)
for k, v in sorted(st.items(), key=str): print(v, k)
