"""L27 PCHAIN sec. 9, part B (certificate on actual pieces): (EF-4) SLOPE at post-Diamond c = 4 splits on the real
junction chains. sinst_check.py's trace (all three members tracked as ACTUAL pieces of C0's hierarchy, slope =
canonical S + accumulated Def. 9.3 shifts) plus, at every Diamond-centred terminal whose two-square member U is a
Diamond: descend U's actual tower to the split S_1, S_2; for each i find the actual partner (the piece of circle
C(S_i) owning s_i', among the other members and their Def. 9.3 children) and check slope(P_i) - slope(S_i) =
A_C(e_i), C = C(S_i). Gates: every such terminal has a split and two partners, every slope identity holds, witnessed;
--mut-al (descent without accumulating the Def. 9.3 slope shift) must FAIL. Exits 1 on failure.
Usage: python3 postdiam_chain.py K [--mut-al]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); MUTAL = "--mut-al" in sys.argv; MUTR = "--mutant-R" in sys.argv; MUT3 = "--mutant-SM3" in sys.argv; MUT4 = "--mutant-SM4" in sys.argv; sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from fractions import Fraction as Fr
from collections import Counter

def main():
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    isfd = lambda C: C[0] == 1 or any(p[0] == 0 for p in quads[C].P) or sum(1 for p in quads[C].P if p[0] == 1) >= 2
    def children(pc):
        """actual Def. 9.3 children of an actual piece pc = (C, t, al)."""
        C, t, al = pc
        if C[0] == 1: return []
        return [(u["C"], (t[0] + u["t"][0], t[1] + u["t"][1]), (al[0] + u["al"][0], al[1] + u["al"][1]))
                for u in quads[C].subs if not u["deg"]]
    def sqs(pc):
        C, t, al = pc; return frozenset((a + t[0], b + t[1]) for (a, b) in get(C).sq)
    def slope(pc):
        C, t, al = pc; Sc = get(C).S; return (Sc[0] + al[0], Sc[1] + al[1])
    def mul(z, w): return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
    def powr(base, s_):
        r = (1, 0)
        for _ in range(s_): r = mul(r, base)
        return r
    half = lambda z: (Fr(z[0], 2), Fr(z[1], 2))
    FSC = {}
    def figslopes(qq):
        """Annals figure slopes of G(qq)'s pieces (L23 REPORT 11.23): T_i^+- by Def. 9.3; R_i^t = the T piece's slope
        +- a_0k / a_0j with a_0m = -i a_m0; Q/S = Def. 9.3 inside T1+-.  Absolute (canonical S of each circle + al)."""
        if qq.C in FSC: return FSC[qq.C]
        vs_, as2 = AO.vi0(qq); a0 = {m + 1: ((-as2[m][1], as2[m][0]) if MUTR else (as2[m][1], -as2[m][0])) for m in range(3)}   # -i * a_m0 (mutant: +i)
        sub_ = {u["lab"]: u for u in qq.subs}; F = {}
        for i in (1, 2, 3):
            for sg in "+-":
                u = sub_[(i, sg)]
                if u["deg"]: continue
                Su = get(u["C"]).S; F["T%d%s" % (i, sg)] = (Su[0] + u["al"][0], Su[1] + u["al"][1])
        for (i, j, k) in S.R.ROT:
            for nm, base, w in (("R%d0" % i, "T%d+" % i, a0[k]), ("R%d1" % i, "T%d+" % i, (-a0[j][0], -a0[j][1])),
                                ("R%d2" % i, "T%d-" % i, (-a0[k][0], -a0[k][1])), ("R%d3" % i, "T%d-" % i, a0[j])):
                if base in F: F[nm] = (F[base][0] + w[0], F[base][1] + w[1])
        Q1 = quads[qq.P[0]]; C4 = [P for P in Q1.P if P not in qq.P][0]; idx = {C4: 4, qq.P[1]: 2, qq.P[2]: 3}
        for sgT, pre in (("+", "Q"), ("-", "S")):
            t1 = sub_[(1, sgT)]
            for u in Q1.subs:
                if u["deg"]: continue
                Su = get(u["C"]).S
                F["%s%d%s" % (pre, idx[u["C"]], u["lab"][1])] = (Su[0] + u["al"][0] + t1["al"][0], Su[1] + u["al"][1] + t1["al"][1])
        FSC[qq.C] = F; return F
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        T0, META0 = S.config(q, quads)
        tops = {u["lab"]: (u["C"], u["t"], u["al"]) for u in q.subs if not u["deg"]}
        actual0 = {}
        for nm in T0:
            if nm[0] == "T": actual0[nm] = tops[(int(nm[1]), nm[2])]
        for sgn, par in (("+", "Q"), ("-", "S")):
            for ch in children(tops[(1, sgn)]):
                for nm in T0:
                    if nm[0] == par and frozenset(T0[nm]) == sqs(ch): actual0[nm] = ch
        for face, src0 in S.faces(q):
            if not all("@0" in part for part in face.split()[0:3]): continue
            cur_q, cur_face, cum = q, face, (0, 0)
            st["chains started"] += 1
            act = {n: actual0[n] for n in src0}
            for lev in range(1 if MUT4 else 40):
                T, META = S.config(cur_q, quads); src = dict(S.faces(cur_q))[cur_face]
                # consistency: actual pieces = the configuration's member squares (moved to T0's frame)
                okid = all(frozenset((a + cum[0], b + cum[1]) for (a, b) in T[n]) == sqs(act[n]) for n in src)
                st[("actual member = configuration member (squares)", okid)] += 1
                # (S-trace): actual slope - figure slope is the same constant for the three members of the level
                Fq = figslopes(cur_q)
                offs = {(slope(act[n])[0] - Fq[n][0], slope(act[n])[1] - Fq[n][1]) for n in src}
                st[("S-trace: actual - figure slope constant over the source triple", len(offs) == 1)] += 1
                rk = tuple(sorted({n[0] for n in src}))
                st[("S-trace member types", rk, len(offs) == 1)] += 1
                piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
                kind, ix, D0, s_ = S.instance([piece(m) for m in src], quads)
                Q = quads[D0]; vs, as_ = AO.vi0(Q)
                X = src[ix]; others = [m for m in src if m != X]
                # identify Y, Z by the instance offsets (as in annals_succ.instance)
                Xc = piece(X)[1]
                def rot(s2, v):
                    for _ in range(s2): v = gi(v)
                    return v
                pred = None
                for (Yn, Zn) in ((others[0], others[1]), (others[1], others[0])):
                    dY = gs(piece(Yn)[1], Xc); dZ = gs(piece(Zn)[1], Xc)
                    for m_, P_ in enumerate(Q.P):
                        vi, ai = vs[m_], as_[m_]
                        if kind == "T4" and META[Yn][0] == D0 and META[Zn][0] == P_ and dY == rot(s_, gk(2, vi)) and dZ == rot(s_, ga(vi, gi(vi))):
                            pred = (Yn, Zn, mul(powr((0, -1), s_), ai), half(mul(powr((0, -1), s_), gs(ai, gi(ai)))),
                                    mul(powr((0, 1), s_), ai), half(mul(powr((0, 1), s_), gs(ai, gi(ai)))))
                        for n_, Pj in enumerate(Q.P):
                            vj, aj = vs[n_], as_[n_]
                            if kind == "T5" and Pj != P_ and META[Yn][0] == P_ and META[Zn][0] == Pj and dY == rot(s_, ga(vi, gi(vi))) and dZ == rot(s_, gs(vj, gi(vj))):
                                pred = (Yn, Zn, half(mul(powr((0, -1), s_), gs(ai, gi(ai)))), half(mul(powr((0, -1), s_), ga(aj, gi(aj)))),
                                        half(mul(powr((0, 1), s_), gs(ai, gi(ai)))), half(mul(powr((0, 1), s_), ga(aj, gi(aj)))))
                    if pred: break
                st[("instance Y/Z identified", pred is not None)] += 1
                if pred:
                    Yn, Zn, pY, pZ, nY, nZ = pred
                    sX, sY, sZ = slope(act[X]), slope(act[Yn]), slope(act[Zn])
                    dY_ = (sY[0] - sX[0], sY[1] - sX[1]); dZ_ = (sZ[0] - sX[0], sZ[1] - sX[1])
                    ok = dY_ == pY and dZ_ == pZ
                    st[("SI slope offsets = twin offsets", kind, "s%2", s_ % 2, "mirrorQ" if S.mirror(Q) else "annalsQ" if S.generic(Q) else "FD/other", ok)] += 1
                    if not ok and len(ex) < 6: ex.append((q.C, face, lev, kind, s_, dY_, pY, dZ_, pZ))
                    neg = dY_ == nY and dZ_ == nZ
                    st[("NEG control (un-conjugated i^s) holds", "s%2", s_ % 2, neg)] += 1
                if isfd(D0) and not any(p[0] == 0 for p in Q.P):
                    # post-Diamond split: U = the Diamond Q-copy member with two squares at x
                    x = tuple(set.intersection(*[verts_of(T[n]) for n in src]))[0]
                    xx = (x[0] + cum[0], x[1] + cum[1])
                    sq4 = [(xx[0], xx[1]), (xx[0] - 1, xx[1]), (xx[0] - 1, xx[1] - 1), (xx[0], xx[1] - 1)]
                    isdiaC = lambda C_: C_[0] > 1 and C_ in quads and sum(1 for p in quads[C_].P if p[0] == 1) >= 2 and all(p[0] > 0 for p in quads[C_].P)
                    Us = [n for n in src if isdiaC(act[n][0]) and sum(s2 in sqs(act[n]) for s2 in sq4) == 2]
                    if Us: st[("PD U role", "Q copy" if act[Us[0]][0] == D0 else "parent D_{k-1}")] += 1
                    st["PD Diamond-centred terminals"] += 1
                    if not Us:
                        F4 = [n for n in src if act[n][0][0] == 4 and sum(s2 in sqs(act[n]) for s2 in sq4) == 2]
                        st[("PD terminal with U = c4 Ford parent (A2)", len(F4) == 1)] += 1
                    if Us:
                        (nu,) = Us; cur = act[nu]; sqU = {s2 for s2 in sq4 if s2 in sqs(cur)}
                        while True:
                            ch = [c for c in children(cur) if sqU & sqs(c)]
                            if MUTAL: ch = [(c[0], c[1], cur[2]) for c in ch]
                            if len(ch) == 1: cur = ch[0]; continue
                            break
                        st[("PD split with two pieces", len(ch) == 2)] += 1
                        if len(ch) == 2:
                            for S_ in ch:
                                (si,) = tuple(sqU & sqs(S_))
                                (sp,) = [s2 for s2 in sq4 if s2 not in sqU and abs(s2[0] - si[0]) + abs(s2[1] - si[1]) == 1]
                                e = (sp[0] - si[0], sp[1] - si[1])
                                cand = [P_ for n in src if n != nu for P_ in [act[n]] + children(act[n]) if P_[0] == S_[0] and sqs(P_) == {sp}]
                                st[("PD partner unique", len(cand) == 1)] += 1
                                if len(cand) == 1:
                                    d = (slope(cand[0])[0] - slope(S_)[0], slope(cand[0])[1] - slope(S_)[1])
                                    st[("PD SLOPE slope(P) - slope(S) = A_C(e)", d == AO.Av(AO.AC(S_[0]), e))] += 1
                if isfd(D0): st[("terminal", "Ford" if any(p[0] == 0 for p in Q.P) else "Diamond")] += 1; st["chains terminal"] += 1; break
                # successor face (as in ydeep / dgg_inv)
                tX = META[X][2]; x = tuple(set.intersection(*[verts_of(T[n]) for n in src]))[0]
                xq = (x[0] - tX[0], x[1] - tX[1])
                srcQ = {m: {(a - tX[0], b - tX[1]) for (a, b) in T[m]} for m in src}
                L1, L2 = gi(vs[0]), gi(vs[1]); det = L1[0] * L2[1] - L1[1] * L2[0]
                def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
                good = []
                for f, rf, mem, how in (S.faces_of(Q, quads) or []):
                    lam = (xq[0] - rf[0], xq[1] - rf[1])
                    if not inL(lam): continue
                    hits = {}
                    for m, Sm in mem.items():
                        S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                        h = [k for k in src if S_ <= srcQ[k]]
                        if len(h) != 1: hits = None; break
                        hits[m] = (h[0], frozenset((a + tX[0] + cum[0], b + tX[1] + cum[1]) for (a, b) in S_))
                    if hits is not None and len({h[0] for h in hits.values()}) == 3: good.append((f, lam, hits))
                if len(good) != 1: st["UNMATCHED"] += 1; break
                f, lam, hits = good[0]
                nact = {}
                for m, (k, sq0) in hits.items():
                    if sqs(act[k]) == sq0: nact[m] = act[k]; st["nest ="] += 1
                    else:
                        ch = [c for c in children(act[k]) if sqs(c) == sq0]
                        st[("nest sub: actual Def. 9.3 child found", len(ch) == 1)] += 1
                        tc = act[k][0]
                        st[("nest sub: target is", "a T_Q copy" if (tc == D0 and not MUT3) else "Q's C1 tile (P[0])" if tc == Q.P[0] else "OTHER parent tile")] += 1
                        if len(ch) != 1: nact = None; break
                        nact[m] = ch[0]
                if nact is None: break
                act = nact; cum = (cum[0] + tX[0] + lam[0], cum[1] + tX[1] + lam[1])
                cur_q, cur_face = Q, f
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("EX", e)
    bad = [k for k in st if (k[0] == "SI slope offsets = twin offsets" and k[-1] is False) or (k[0] != "NEG control (un-conjugated i^s) holds" and k[-1] is False)]
    neg_bites = any(k[0] == "NEG control (un-conjugated i^s) holds" and k[2] == 1 and k[3] is False for k in st)
    print("NEG control bites at odd s:", neg_bites)
    if MUTR:
        print("MUTANT (R-tile figure slope with a_0k = +i a_k0): S-trace failures:", sum(v for k, v in st.items() if k[0] == "S-trace: actual - figure slope constant over the source triple" and k[1] is False))
    # gates (R22, referee_23 sec. 6.3): every chain reaches a terminal; every "sub" nesting targets a T_Q copy, and
    # such nestings occur (non-vacuity)
    g_term = st["chains started"] > 0 and st["chains terminal"] == st["chains started"]
    n_sub_tq = st[("nest sub: target is", "a T_Q copy")]
    n_sub_other = sum(v for k, v in st.items() if k[0] == "nest sub: target is" and k[1] != "a T_Q copy")
    g_sub = n_sub_tq > 0 and n_sub_other == 0
    print("GATE every chain terminal:", g_term, st["chains terminal"], "/", st["chains started"])
    print("GATE every sub nesting into a T_Q copy (and some occur):", g_sub, n_sub_tq, "other", n_sub_other)
    g_pd = st[("PD split with two pieces", True)] > 0 and st[("PD split with two pieces", False)] == 0 and st[("PD partner unique", False)] == 0 and st[("PD SLOPE slope(P) - slope(S) = A_C(e)", True)] > 0 and st[("PD SLOPE slope(P) - slope(S) = A_C(e)", False)] == 0
    print("GATE post-Diamond splits: two pieces, unique partners, slope identity (witnessed):", g_pd)
    # N5 (R28): every Diamond-centred terminal is either a post-Diamond split (Diamond U) or has U = the c = 4 Ford parent
    n_pd = st[("PD split with two pieces", True)] + st[("PD split with two pieces", False)]
    n_f4 = st[("PD terminal with U = c4 Ford parent (A2)", True)]
    g_n5 = st["PD Diamond-centred terminals"] > 0 and n_pd + n_f4 == st["PD Diamond-centred terminals"] and st[("PD terminal with U = c4 Ford parent (A2)", False)] == 0
    print("GATE N5 Diamond-centred terminals = post-Diamond splits + c4-Ford-parent terminals:", g_n5, n_pd, "+", n_f4, "=", st["PD Diamond-centred terminals"])
    g_pd = g_pd and g_n5
    ok_all = not bad and "UNMATCHED" not in st and neg_bites and g_term and g_sub and g_pd
    print("RESULT", "PASS" if ok_all else "FAIL")
    if not ok_all: sys.exit(1)

if __name__ == "__main__":
    main()
