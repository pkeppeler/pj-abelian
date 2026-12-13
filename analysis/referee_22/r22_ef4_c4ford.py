"""Referee 22, item 2: (EF-4) tile part at the c = 4 Ford centre (parents L, unit, unit; Ford parameters q1 = q2 = 1,
ratio r = 1), which REPORT 11.21 (a)'s ratio cells (r > 1) do not cover and (b) (Diamond: no line parent) excludes.
Finite and exact, in the style of L23 annals_ef4_diam.py: every T4/T5 instance combination (s in 0..3, ordered
parent pairs, line excluded) is built from the REAL tiles; single common vertex; 2+1+1 at x; U; same-sign split
of U into Def. 9.3 pieces; partner = owner itself or one of the owner's Def. 9.3 pieces. Here U may be a Q copy (Q is
Ford). Also: the same check on (a)'s canonical model evaluated at (q1, q2) = (1, 1) (annals_ef4_sym.check), as a
cross-check of whether the model extends to r = 1.
Usage: python3 r22_ef4_c4ford.py K"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "lines", "L23"))
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gi

def main():
    K = int(sys.argv[1])
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    def isford(C): return C in quads and any(p[0] == 0 for p in quads[C].P)
    FQ = [q for q in quads.values() if q.C[0] == 4 and any(p[0] == 0 for p in q.P)]
    print("# c = 4 Ford centres: %s, parents %s" % (sorted(q.C for q in FQ), [sorted(p[0] for p in q.P) for q in FQ]))
    st = Counter()
    for Q in sorted(FQ, key=lambda q: q.C):
        vs, _ = AO.vi0(Q); par = {P: vs[m] for m, P in enumerate(Q.P)}
        def pieces(T, t):
            if T.C[0] == 1 or not getattr(T, "subs", None): return [((T.C, "unit"), {(a + t[0], b + t[1]) for (a, b) in T.sq})]
            return [((u["C"], u["lab"]), {(a + u["t"][0] + t[0], b + u["t"][1] + t[1]) for (a, b) in u["P"].sq})
                    for u in T.subs if not u["deg"]]
        def member(T, t, kind): return (kind, {(a + t[0], b + t[1]) for (a, b) in T.sq}, pieces(T, t))
        def rot(s, v):
            for _ in range(s): v = gi(v)
            return v
        def placed(P, w2):
            T = get(P); d = (Q.D[0] + w2[0] - T.D[0], Q.D[1] + w2[1] - T.D[1])
            assert d[0] % 2 == 0 and d[1] % 2 == 0
            return member(T, (d[0] // 2, d[1] // 2), "unit" if P[0] == 1 else ("Ford parent" if isford(P) else "parent"))
        tiles = [P for P in Q.P if P[0] > 0]
        for s in range(4):
            combos = []
            for Pi in tiles:
                v = par[Pi]
                combos.append(("s %d T4 %s" % (s, Pi), (member(Q, (0, 0), "Q copy"), member(Q, rot(s, v), "Q copy"), placed(Pi, rot(s, ga(v, gi(v)))))))
                for Pj in tiles:
                    if Pj == Pi: continue
                    w = par[Pj]
                    combos.append(("s %d T5 %s %s" % (s, Pi, Pj), (member(Q, (0, 0), "Q copy"), placed(Pi, rot(s, ga(v, gi(v)))),
                                                                  placed(Pj, rot(s, (w[0] - gi(w)[0], w[1] - gi(w)[1]))))))
            for name, M in combos:
                common = set.intersection(*[AO.verts_of(m[1]) for m in M])
                if len(common) != 1: st["skip: not a single common vertex (%d)" % len(common)] += 1; continue
                (x,) = tuple(common); sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
                cnt = [sum(s_ in m[1] for s_ in sqs) for m in M]
                if sorted(cnt) != [1, 1, 2] or not all(sum(s_ in m[1] for m in M) == 1 for s_ in sqs):
                    st["skip: squares at x not 2+1+1"] += 1; continue
                U = M[cnt.index(2)]
                if U[0] not in ("Q copy", "Ford parent"): st["U is a %s (not Ford)" % U[0]] += 1; continue
                s_two = [s_ for s_ in sqs if s_ in U[1]]
                own = {s_: [(l, S_) for l, S_ in U[2] if s_ in S_] for s_ in s_two}
                assert all(len(v) == 1 for v in own.values())
                (la, Sa), (lb, Sb) = own[s_two[0]][0], own[s_two[1]][0]
                if la == lb: st["U %s, no split" % U[0]] += 1; continue
                if la[1][-1] != lb[1][-1]: st["U %s, opposite-sign split" % U[0]] += 1; continue
                res = []
                for s_ in s_two:
                    l, S_ = own[s_][0]
                    sp = [t for t in sqs if t not in U[1] and abs(t[0] - s_[0]) + abs(t[1] - s_[1]) == 1][0]
                    e = (sp[0] - s_[0], sp[1] - s_[1]); r = int(round(len(S_) ** 0.5)); assert r * r == len(S_)
                    part = {(a + r * e[0], b + r * e[1]) for (a, b) in S_}
                    ow = [m for m in M if sp in m[1]][0]
                    if ow[1] == part: res.append("partner = owner (%s) itself" % ow[0])
                    elif any(S2 == part for _, S2 in ow[2]): res.append("partner = a piece of the owner (%s)" % ow[0])
                    else: res.append("PARTNER FAILS")
                st["U %s same-sign split (%s, %s): %s" % (U[0], la[1], lb[1], sorted(res))] += 1
                print("  Q %s %s: x = %s, split %s/%s, %s" % (Q.C, name, x, la[1], lb[1], sorted(res)))
    for k, v in sorted(st.items()): print("#", k, v)
    # cross-check: 11.21 (a)'s canonical model at (q1, q2) = (1, 1)
    import annals_ef4_sym as E
    st2 = Counter(); det = {n: set() for n, _ in E.combos()}
    try:
        E.check(1, 1, st2, det)
        for k, v in sorted(st2.items()): print("# model at (1,1):", k, v)
    except AssertionError as ex:
        print("# model at (1,1): assertion failed:", ex)
    bad = sum(v for k, v in st.items() if "FAILS" in k) + (len(FQ) == 0)
    print("# RESULT", "PASS" if not bad else "FAIL")

if __name__ == "__main__":
    main()
