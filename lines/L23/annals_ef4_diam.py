"""L23 M58: (EF-4), tile part, at Diamond centre quadruples (REPORT 11.21). Finite, exact.

Which Diamond centres can carry a Ford two-square member U at all. The members of a T4/T5 instance with centre Q are
copies of Q's tile and tiles of Q's parents. A Diamond Q (two unit parents) is not Ford, so U must be Q's third
parent C3, and C3 must be Ford (line parent L). Q's parents are mutually tangent, so C3 is tangent to both units and
to L; the units are tangent to L too, so C3 is the Descartes child of (unit, unit, L): sqrt(c3) = 1 + 1, c3 = 4. Then
Q is the other child of (unit, unit, C3): c = 1 + 1 + 4 + 2 sqrt(1 + 4 + 4) = 12. [proved, by hand.] There is one such
Q per c = 4 circle, i.e. two. The script asserts this on all quadruples up to K ([cert], corroboration).

For each of the two quadruples, every instance combination is enumerated from the REAL tiles (translates only, as in
annals_succ.instance): s in 0..3; T4: X = Q's tile, Y = X + i^s v_i0, Z = parent i's tile with doubled centre
X.D + i^s (v_i0 + i v_i0); T5: Y = parent i at i^s (v_i0 + i v_i0), Z = parent j at i^s (v_j0 - i v_j0), i != j; line
parents excluded (a line piece is a point, never a member). The same checks as annals_ef4_sym.py: single triple point,
2+1+1 squares at x, which member is U,
(combinations whose three tiles have no common vertex are skipped: they are not touching triples, and a face's
source triple always is one with a unique triple point (P3/P4, 11.7), so they are out of scope), same-sign split, partner = owner itself or one of the owner's Def. 9.3 pieces.
The configuration around Q depends on Q only, so this covers every face of every G(q) with this centre.
Usage: python3 annals_ef4_diam.py K"""
import sys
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
    st = Counter()
    def isford(C): return C in quads and any(p[0] == 0 for p in quads[C].P)
    DQ = [q for q in quads.values() if sum(1 for p in q.P if p[0] == 1) >= 2 and any(isford(p) for p in q.P)]
    for q in DQ:
        st["cert: Diamond Q with a Ford parent has c = 12 and parents (1, 1, 4)"] += (q.C[0] == 12 and sorted(p[0] for p in q.P) == [1, 1, 4])
    print("# Diamond centres with a Ford parent, c <= %d: %s" % (K, sorted(q.C for q in DQ)))
    for Q in sorted(DQ, key=lambda q: q.C):
        vs, _ = AO.vi0(Q); par = {P: vs[m] for m, P in enumerate(Q.P)}
        def pieces(T, t):
            if T.C[0] == 1 or not getattr(T, "subs", None): return [((T.C, "unit"), {(a + t[0], b + t[1]) for (a, b) in T.sq})]
            return [((u["C"], u["lab"]), {(a + u["t"][0] + t[0], b + u["t"][1] + t[1]) for (a, b) in u["P"].sq})
                    for u in T.subs if not u["deg"]]
        def member(T, t, kind): return (kind, {(a + t[0], b + t[1]) for (a, b) in T.sq}, pieces(T, t))
        def rot(s, v):
            for _ in range(s): v = gi(v)
            return v
        def placed(P, w2):       # parent tile whose doubled centre is Q.D + w2
            T = get(P); d = (Q.D[0] + w2[0] - T.D[0], Q.D[1] + w2[1] - T.D[1])
            assert d[0] % 2 == 0 and d[1] % 2 == 0
            return member(T, (d[0] // 2, d[1] // 2), "Ford parent" if isford(P) else ("unit" if P[0] == 1 else "parent"))
        tiles = [P for P in Q.P if P[0] > 0]
        for s in range(4):
            combos = []
            for Pi in tiles:
                vi_ = par[Pi]
                combos.append(("s %d T4 %s" % (s, Pi), (member(Q, (0, 0), "Q copy"), member(Q, rot(s, vi_), "Q copy"),
                                                       placed(Pi, rot(s, ga(vi_, gi(vi_)))))))
                for Pj in tiles:
                    if Pj == Pi: continue
                    vj = par[Pj]
                    combos.append(("s %d T5 %s %s" % (s, Pi, Pj), (member(Q, (0, 0), "Q copy"), placed(Pi, rot(s, ga(vi_, gi(vi_)))),
                                                                  placed(Pj, rot(s, (vj[0] - gi(vj)[0], vj[1] - gi(vj)[1]))))))
            for name, M in combos:
                common = set.intersection(*[AO.verts_of(m[1]) for m in M])
                if len(common) != 1: st["skip: not a single common vertex (%d)" % len(common)] += 1; continue
                (x,) = tuple(common); sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
                cnt = [sum(s_ in m[1] for s_ in sqs) for m in M]
                if sorted(cnt) != [1, 1, 2] or not all(sum(s_ in m[1] for m in M) == 1 for s_ in sqs):
                    st["skip: squares at x not 2+1+1"] += 1; continue
                U = M[cnt.index(2)]
                if not (U[0] == "Ford parent"): st["U is a %s (not Ford: outside (EF-4))" % U[0]] += 1; continue
                s_two = [s_ for s_ in sqs if s_ in U[1]]
                own = {s_: [(l, S_) for l, S_ in U[2] if s_ in S_][0] for s_ in s_two}
                (la, Sa), (lb, Sb) = own[s_two[0]], own[s_two[1]]
                if la == lb: st["U Ford, no split"] += 1; continue
                if la[1][1] != lb[1][1]: st["U Ford, opposite-sign split"] += 1; continue
                res = []
                for s_ in s_two:
                    l, S_ = own[s_]
                    sp = [t for t in sqs if t not in U[1] and abs(t[0] - s_[0]) + abs(t[1] - s_[1]) == 1][0]
                    e = (sp[0] - s_[0], sp[1] - s_[1]); r = int(round(len(S_) ** 0.5))
                    assert r * r == len(S_)
                    part = {(a + r * e[0], b + r * e[1]) for (a, b) in S_}
                    ow = [m for m in M if sp in m[1]][0]
                    if ow[1] == part: res.append("partner = owner (%s) itself" % ow[0])
                    elif any(S2 == part for _, S2 in ow[2]): res.append("partner = a piece of the owner (%s)" % ow[0])
                    else: res.append("PARTNER FAILS")
                st["Q %s, U Ford same-sign split: %s" % (Q.C, sorted(res))] += 1
                print("  Q %s %s: x = %s, %s" % (Q.C, name, x, sorted(res)))
    for k, v in sorted(st.items()): print("#", k, v)
    bad = sum(v for k, v in st.items() if "FAILS" in k) + (len(DQ) != st["cert: Diamond Q with a Ford parent has c = 12 and parents (1, 1, 4)"])
    print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
