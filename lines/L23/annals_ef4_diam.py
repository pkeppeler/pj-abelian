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
M62: also LAT (C(P) = C(S), r e in Lambda_C) and SLOPE (slope(P) - slope(S) = A_C r e), with member slopes from
(S-inst)'s twin rule (11.23) in Q's a-vectors and Def. 9.3 offsets inside members. Q's a-vectors are those of the
enumerated period (z = 0 class); other translates follow by J-invariance (REPORT 10.15(1) "All translates": A -> A + J,
a -> a + Jv, so slope - A cent offsets are unchanged).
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
        vs, as_ = AO.vi0(Q); par = {P: vs[m] for m, P in enumerate(Q.P)}; apar = {P: as_[m] for m, P in enumerate(Q.P)}
        from fractions import Fraction as Fr
        def mi(v): return (v[1], -v[0])                      # multiply by -i (twin of gi)
        def roti(s, v):
            for _ in range(s): v = mi(v)
            return v
        # M62: member slopes (relative to X) by (S-inst)'s twin rule; a piece's slope = member slope + Def. 9.3 offset
        def pieces(T, t, sl):
            if T.C[0] == 1 or not getattr(T, "subs", None): return [((T.C, "unit"), {(a + t[0], b + t[1]) for (a, b) in T.sq}, sl)]
            return [((u["C"], u["lab"]), {(a + u["t"][0] + t[0], b + u["t"][1] + t[1]) for (a, b) in u["P"].sq},
                     (sl[0] + u["P"].S[0] + u["al"][0] - T.S[0], sl[1] + u["P"].S[1] + u["al"][1] - T.S[1]))
                    for u in T.subs if not u["deg"]]
        def member(T, t, kind, sl=(Fr(0), Fr(0))):
            return (kind, {(a + t[0], b + t[1]) for (a, b) in T.sq}, [(l, S_) for l, S_, _ in pieces(T, t, sl)], sl, T.C, pieces(T, t, sl))
        def rot(s, v):
            for _ in range(s): v = gi(v)
            return v
        def placed(P, w2, sl):   # parent tile whose doubled centre is Q.D + w2, slope sl relative to X
            T = get(P); d = (Q.D[0] + w2[0] - T.D[0], Q.D[1] + w2[1] - T.D[1])
            assert d[0] % 2 == 0 and d[1] % 2 == 0
            return member(T, (d[0] // 2, d[1] // 2), "Ford parent" if isford(P) else ("unit" if P[0] == 1 else "parent"), sl)
        def h2(v): return (Fr(v[0], 2), Fr(v[1], 2))
        tiles = [P for P in Q.P if P[0] > 0]
        for s in range(4):
            combos = []
            for Pi in tiles:
                vi_ = par[Pi]; ai_ = apar[Pi]
                combos.append(("s %d T4 %s" % (s, Pi), (member(Q, (0, 0), "Q copy"), member(Q, rot(s, vi_), "Q copy", tuple(map(Fr, roti(s, ai_)))),
                                                       placed(Pi, rot(s, ga(vi_, gi(vi_))), h2(roti(s, ga(ai_, mi(ai_))))))))
                for Pj in tiles:
                    if Pj == Pi: continue
                    vj = par[Pj]; aj = apar[Pj]
                    combos.append(("s %d T5 %s %s" % (s, Pi, Pj), (member(Q, (0, 0), "Q copy"), placed(Pi, rot(s, ga(vi_, gi(vi_))), h2(roti(s, ga(ai_, mi(ai_))))),
                                                                  placed(Pj, rot(s, (vj[0] - gi(vj)[0], vj[1] - gi(vj)[1])), h2(roti(s, (aj[0] - mi(aj)[0], aj[1] - mi(aj)[1])))))))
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
                # M66: parity dichotomy (PCHAIN Remark): with a Ford U, same-sign split <=> (T4, s odd) or (T5, s even)
                kd = "T4" if " T4 " in name else "T5"; sp_ = int(name.split()[1])
                cls_ = "T4 odd / T5 even" if ((kd == "T4") == (sp_ % 2 == 1)) else "T4 even / T5 odd"
                outc = "no split" if la == lb else ("opposite-sign" if la[1][1] != lb[1][1] else "same-sign")
                st["PARITY %s: %s" % (cls_, outc)] += 1
                if (outc == "same-sign") != (cls_ == "T4 odd / T5 even"): st["PARITY DICHOTOMY FAILS"] += 1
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
                    if ow[1] == part: res.append("partner = owner (%s) itself" % ow[0]); Cp, sP = ow[4], ow[3]
                    elif any(S2 == part for _, S2 in ow[2]):
                        res.append("partner = a piece of the owner (%s)" % ow[0]); Cp, sP = [(l[0], sl) for l, S2, sl in ow[5] if S2 == part][0]
                    else: res.append("PARTNER FAILS"); continue
                    Cs, sS = [(l2[0], sl) for l2, S2, sl in U[5] if S2 == S_][0]
                    re_ = (r * e[0], r * e[1])
                    L_ = ((1, 0), (0, 1)) if Cs[0] == 1 else AO.vi0(quads[Cs])[0][:2]
                    det = L_[0][0] * L_[1][1] - L_[0][1] * L_[1][0]
                    latok = Cp == Cs and (re_[0] * L_[1][1] - re_[1] * L_[1][0]) % det == 0 and (L_[0][0] * re_[1] - L_[0][1] * re_[0]) % det == 0
                    sok = (sP[0] - sS[0], sP[1] - sS[1]) == AO.Av(AO.AC(Cs), re_)
                    st["slope given (S-inst): LAT %s, SLOPE %s" % ("PASS" if latok else "FAILS", "PASS" if sok else "FAILS")] += 1
                st["Q %s, U Ford same-sign split: %s" % (Q.C, sorted(res))] += 1
                print("  Q %s %s: x = %s, %s" % (Q.C, name, x, sorted(res)))
    for k, v in sorted(st.items()): print("#", k, v)
    bad = sum(v for k, v in st.items() if "FAILS" in k) + (len(DQ) != st["cert: Diamond Q with a Ford parent has c = 12 and parents (1, 1, 4)"])
    print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
