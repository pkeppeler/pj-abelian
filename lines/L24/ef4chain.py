"""L24 ef4chain.py: L24 copy of L27 pchain_check.py at 842cc26 (logic read-only; all of its gates, N1-N4 and the
descent gates included; exits 1 on FAIL; L23 imported from L23_DIR at 8870f90) with ONE added block: at every
Diamond-centred chain terminal whose two-square member A_n is a DIAMOND (the post-Diamond case; A_n a Q copy OR Q's big
Diamond parent, per R25 referee_26 sec. 7.4), descend A_n's tower to the split and check the (EF-4) TILE PART there:
split tile c = 4, same sign, and for i = 1, 2 the piece of circle C(S_i) at t(S_i) + r_i e_i is an actual piece in the
hierarchy of one of the other two terminal members and owns s_i'.
Gates added: post-Diamond splits witnessed and all pass; A_n class counted (Q copy / big Diamond parent), no OTHER;
--expect N: the total number of post-Diamond terminals must equal N (1760 at K = 1500, R25's count).
MUTANT --mutant-ef4 (partner circle replaced by the other child's circle) must FAIL.
Usage: python3 ef4chain.py K [--expect N] [--mutant-ef4 | --mutant-cut | --mutant-sign]
Base docstring of pchain_check.py follows.
L27 PCHAIN.md: (P) at junction base states via the successor chain (no (R1), no ct_predict).
ydeep.py plus the Ford terminal record: for every junction face of every generic C0 (Annals and mirror order, at
most one unit parent), follow the canonical chain tracking A's tower. At a Ford terminal, record whether A_n's two
squares lie in two pieces (a split) and whether the two pieces' sign labels agree (same-sign seam end), by instance
kind and parity of s.  Also the Y_D exits of ydeep.py.  Gates: every chain terminal; Ford terminals witnessed in both row kinds, all split, all same-sign; Y_D exits E1 and
E2 witnessed, every E2 a pole, Y_D always reached; no even-s T4 / overlap-adjacent rows; A_j always a tower piece.
Mutants (must FAIL): --mutant-cut (chains cut after level 0), --mutant-sign (sign test inverted).
Usage: python3 pchain_check.py K [--mutant-cut | --mutant-sign]"""
import sys, os
sys.path.insert(0, os.environ["L23_DIR"])
K = int(sys.argv[1]); MUTFLAGS = list(sys.argv); sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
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
    isford = lambda C: C in quads and any(p[0] == 0 for p in quads[C].P)
    isdia = lambda C: C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2
    kindc = lambda C: "U" if C[0] == 1 else ("F" if isford(C) else "D" if isdia(C) else "g")
    def sqs_at(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
    def pieces_of(C, t):
        """Def. 9.3 pieces of the tile of circle C placed at translation t: list of (circle, squares)."""
        if C[0] == 1: return []
        Q = quads[C]; out = []
        for u in Q.subs:
            if u["deg"]: continue
            out.append((u["C"], {(a + t[0] + u["t"][0], b + t[1] + u["t"][1]) for (a, b) in u["P"].sq}))
        return out
    st = Counter(); ex = []; NOTES = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        T0, META0 = S.config(q, quads)
        for face, src0 in S.faces(q):
            if not all("@0" in part for part in face.split()[0:3]): continue
            common = set.intersection(*[verts_of(T0[n]) for n in src0]); (x0,) = tuple(common)
            Am = [n for n in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-") if sum(s in T0[n] for s in sqs_at(x0)) == 2]
            (nA,) = Am; sqA = {s for s in sqs_at(x0) if s in T0[nA]}
            # tower in T0's frame
            tower = [(META0[nA][0], set(T0[nA]), META0[nA][2])]
            while True:
                C, sq, t = tower[-1]
                nxt = [(c, p) for (c, p) in pieces_of(C, t) if sqA <= p]
                if not nxt: break
                (c, p), = nxt
                g = get(c); tt = (min(a for a, b in p) - min(a for a, b in g.sq), min(b for a, b in p) - min(b for a, b in g.sq))
                tower.append((c, p, tt))
            kinds = [kindc(c) for c, _, _ in tower]
            iD = next((i for i, k in enumerate(kinds) if k == "D"), None)
            st[("A kind", kinds[0], "Y_D depth below A", iD)] += 1
            if iD is not None:
                st[("Y_D parent kind", kinds[iD - 1] if iD > 0 else "T0 (generic)")] += 1
            towersets = [frozenset(p) for _, p, _ in tower]
            sqA0 = set(sqA)
            def bottom_split(i0):
                """tower below index i0: kinds of the pieces, and the bottom piece's split (holders, same sign?)"""
                C_, sq_, t_ = tower[-1]
                pcs_ = pieces_of(C_, t_); labs_ = [u["lab"] for u in quads[C_].subs if not u["deg"]] if C_[0] > 1 else []
                hold = [i for i, (c, s2) in enumerate(pcs_) if sqA0 & s2]
                same = len(hold) == 2 and labs_[hold[0]][1] == labs_[hold[1]][1]
                return [kindc(c) for c, _, _ in tower[i0:]], tower[-1][0], len(hold), same
            cum = (0, 0); reached = None; exitinfo = None
            path = []; rows = []
            cur_q, cur_face = q, face; prevA = set(T0[nA]); prevmeta = META0[nA]; first = None; log = []
            st["chains started"] += 1
            for lev in range(1 if "--mutant-cut" in MUTFLAGS else 40):
                T, META = S.config(cur_q, quads); src = dict(S.faces(cur_q))[cur_face]
                common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
                own = [n for n in src if sqA <= T[n]]
                st[("N1 exactly one member holds both A-squares", len(own) == 1)] += 1
                cover = all(sum(s in T[n] for n in src) == 1 for s in sqs_at(x))
                st[("N3 members own the four squares at x once each", cover)] += 1
                (n,) = own; An = T[n]
                back = frozenset((a + cum[0], b + cum[1]) for (a, b) in An)
                st[("A_j is a tower piece", back in towersets)] += 1
                if back not in towersets and len(ex) < 3: ex.append((q.C, cur_face, lev, len(back), [len(t) for t in towersets], cum))
                if back in towersets:
                    ti = towersets.index(back)
                    if iD is not None and ti >= iD and reached is None: reached = lev
                    if iD is not None and ti > iD and exitinfo is None: exitinfo = "E1 (A_j a piece of Y_D, both squares in it)"
                path.append((cur_face.split()[0][:3] + " " + " ".join(p.split("@")[0] for p in cur_face.split()[1:3]) if False else cur_face, n))
                st[("N2 A_j+1 inside A_j", An <= prevA)] += 1
                if An != prevA and first is None:
                    C, P, t = prevmeta
                    pcs = pieces_of(C, t)
                    hit = [c for (c, sq) in pcs if sq == An]
                    st[("N4 first strict step: A_j+1 is a Def 9.3 piece of A_j", len(hit) == 1)] += 1
                    first = (lev, kindc(META[n][0]) + ("(c=%d)" % META[n][0][0] if kindc(META[n][0]) != "D" else ""))
                    # both A-squares in one piece of A_j => not a split tip of A_j (and A_j = A)
                    st[("first strict step: A_j is A itself", prevA == T0[nA] if lev > 0 else True)] += 1
                    st[("first strict step at level", lev, "A_j+1 kind", first[1])] += 1
                prevA = set(An); prevmeta = META[n]
                piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
                ins = S.instance([piece(m) for m in src], quads)
                kind, ix, D0, s_ = ins; Q = quads[D0]
                fd = any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2
                ovl = False
                if not fd:
                    tX0 = META[src[ix]][2]; xq0 = (x[0] - tX0[0], x[1] - tX0[1])
                    TQ, _ = S.config(Q, quads)
                    for m in src:
                        if m == src[ix] or META[m][0] != Q.P[0]: continue
                        mS = {(a - tX0[0], b - tX0[1]) for (a, b) in T[m]}; t1 = TQ["T1+"]
                        off = (min(a for a, b in mS) - min(a for a, b in t1), min(b for a, b in mS) - min(b for a, b in t1))
                        _v, _ = AO.vi0(Q); _L1, _L2 = gi(_v[0]), gi(_v[1]); _d = _L1[0] * _L2[1] - _L1[1] * _L2[0]
                        _inLo = (off[0] * _L2[1] - off[1] * _L2[0]) % _d == 0 and (_L1[0] * off[1] - _L1[1] * off[0]) % _d == 0
                        # M51/M52 fix (L23 annals_r2.py 2361ec0): the placement must be an L_Q-translate of T1+
                        if {(a + off[0], b + off[1]) for (a, b) in t1} == mS and _inLo:
                            if "Q4-" in TQ and xq0 in verts_of({(a + off[0], b + off[1]) for (a, b) in TQ["Q4-"]}): ovl = True
                typ = ("T5" if kind == "T5" else "T4 odd s" if s_ % 2 else "T4 even s") + (" OVERLAP-ADJ" if ovl else "") + (" [terminal]" if fd else "")
                rows.append(typ); st[("row", typ)] += 1
                if fd:
                    term = "Ford" if isford(D0) else "Diamond"
                    st[("terminal", term)] += 1; st["chains terminal"] += 1
                    st[("ROW PATH", tuple(rows))] += 1
                    st[("row types used (any even-s T4 / overlap?)", any("even" in r for r in rows), any("OVERLAP" in r for r in rows))] += 1
                    tk = kindc(META[n][0])
                    st[("terminal: kind of A_n", tk, "terminal Q", term)] += 1
                    if term == "Diamond" and kindc(META[n][0]) == "D":
                        # descent below a Diamond A_n at a pole (L24 Lemma 10.4): Diamonds down to a c = 4 Ford block
                        # that splits same-sign
                        back_n = frozenset((a + cum[0], b + cum[1]) for (a, b) in T[n])
                        if back_n in towersets:
                            ks_, Cb, nh, same = bottom_split(towersets.index(back_n))
                            ok = all(k == "D" for k in ks_[:-1]) and Cb[0] == 4 and nh == 2 and same
                            st[("DESCENT below Diamond A_n: Diamonds then c=4 Ford, same-sign split", ok)] += 1
                        else: st[("DESCENT below Diamond A_n: A_n not on tower", True)] += 1
                    if term == "Diamond" and kindc(META[n][0]) == "F":
                        # Diamond-centred terminal whose two-square member is the c = 4 Ford parent (L23 11.21(b))
                        C_, P_, t_ = META[n]; pcs_ = pieces_of(C_, t_)
                        hold = [i for i, (c, sq) in enumerate(pcs_) if sqA & sq]
                        labs_ = [u["lab"] for u in quads[C_].subs if not u["deg"]]
                        same = (labs_[hold[0]][1] == labs_[hold[1]][1]) if len(hold) == 2 else None
                        st[("DIAMOND-centred terminal, A_n = Ford c=%d" % C_[0], kind, "s%2", s_ % 2, "split" if len(hold) == 2 else "one piece", "same-sign" if same else "opposite/none")] += 1
                    if term == "Diamond" and kindc(META[n][0]) == "D":
                        # L24: post-Diamond split, (EF-4) tile part at the split
                        def pcs_t(C, t):
                            if C[0] == 1: return []
                            return [(u["C"], (t[0] + u["t"][0], t[1] + u["t"][1]), {(a + t[0] + u["t"][0], b + t[1] + u["t"][1]) for (a, b) in u["P"].sq}, u["lab"]) for u in quads[C].subs if not u["deg"]]
                        def has(C, t, Cw, tw, s):
                            stack = [(C, t, {(a + t[0], b + t[1]) for (a, b) in get(C).sq}, None)]
                            while stack:
                                X_ = stack.pop()
                                if X_[0] == Cw and X_[1] == tw and s in X_[2]: return True
                                if s in X_[2]: stack.extend(pcs_t(X_[0], X_[1]))
                            return False
                        Cn, Pn, tn = META[n]; s12 = sorted(s for s in sqs_at(x) if s in T[n])
                        cur_ = (Cn, tn, set(T[n]), None); okt = True
                        while True:
                            ps = pcs_t(cur_[0], cur_[1]); ow = [[p for p in ps if s in p[2]] for s in s12]
                            if any(len(o) != 1 for o in ow): okt = False; break
                            if ow[0][0][1] == ow[1][0][1] and ow[0][0][0] == ow[1][0][0]: cur_ = ow[0][0]; continue
                            break
                        res = "tower not unique"
                        if okt:
                            S1, S2 = ow[0][0], ow[1][0]
                            same_ = S1[3][1] == S2[3][1]
                            oks = []
                            for Si, si, So in ((S1, s12[0], S2), (S2, s12[1], S1)):
                                outs = [(si[0] + e[0], si[1] + e[1]) for e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (si[0] + e[0], si[1] + e[1]) in sqs_at(x) and (si[0] + e[0], si[1] + e[1]) not in T[n]]
                                if len(outs) != 1: oks.append(False); continue
                                sp = outs[0]; e = (sp[0] - si[0], sp[1] - si[1]); r = 1 if Si[0][0] == 1 else int(round(Si[0][0] ** 0.5))
                                tw = (Si[1][0] + r * e[0], Si[1][1] + r * e[1])
                                Cw = So[0] if "--mutant-ef4" in MUTFLAGS else Si[0]
                                oks.append(any(has(META[m][0], META[m][2], Cw, tw, sp) for m in src if m != n))
                            res = ("split tile c=%d" % cur_[0][0][0] if False else "split tile c=%d" % cur_[0][0], "same sign" if same_ else "OPPOSITE", "both partners" if all(oks) else "PARTNER MISSING")
                        mcl = "Q copy" if Cn == D0 else ("big Diamond parent of Q" if Cn in quads[D0].P else "OTHER")
                        st[("POST-DIAMOND split (EF-4)", kind, "s%2", s_ % 2, "Q c=12" if D0[0] == 12 else "Q c>12") + tuple(res if isinstance(res, tuple) else (res,))] += 1
                        st[("POST-DIAMOND terminal, A_n class", mcl, kind)] += 1
                    if term == "Ford":
                        C_, P_, t_ = META[n]; pcs_ = pieces_of(C_, t_)
                        hold = [i for i, (c, sq) in enumerate(pcs_) if sqA & sq]
                        labs_ = [u["lab"] for u in quads[C_].subs if not u["deg"]]
                        same = labs_[hold[0]][1] == labs_[hold[1]][1] if len(hold) == 2 else None
                        if "--mutant-sign" in MUTFLAGS and same is not None: same = not same    # mutant: sign test inverted
                        if len(hold) == 2: st[("FORD split signs same", same)] += 1
                        isA = frozenset((a + cum[0], b + cum[1]) for (a, b) in T[n]) == towersets[0]
                        st[("FORD terminal: A_n kind", kindc(META[n][0]), "A_n is base A", isA, kind, "s%2", s_ % 2, "A-squares in", "one piece" if len(hold) == 1 else "two pieces (split)")] += 1
                    if iD is not None:
                        if reached is None: st["Y_D NOT REACHED by the chain"] += 1; print("NOTREACHED", q.C, face, kinds, rows)
                        elif exitinfo is None:
                            C, P, t = META[n]; pcs = pieces_of(C, t)
                            holders = [i for i, (c, sq) in enumerate(pcs) if sqA & sq]
                            exitinfo = "E2: Y_D in terminal %s s%%2=%d, %s" % (kind, s_ % 2, "pole" if len(holders) == 1 else "SPLIT")
                        st[("Y_D exit", "Y_D depth", iD, exitinfo)] += 1
                    if False:
                        role = "centre X" if src[ix] == n else "parent placement (%s, c=%d)" % (kindc(META[n][0]), META[n][0][0])
                        # is x a split tip of A_j at the terminal? check directly via A_j's own pieces
                        C, P, t = META[n]; pcs = pieces_of(C, t)
                        holders = [i for i, (c, sq) in enumerate(pcs) if sqA & sq]
                        pic = "one piece" if len(holders) == 1 else "two pieces"
                        st[("no strict step; terminal role of A", role, kind, "s%2", s_ % 2, "A-squares in", pic)] += 1
                        if len(ex) < 8: ex.append((q.C, face, lev, role, kind, s_, pic))
                    break
                # successor face
                tX = META[src[ix]][2]; xq = (x[0] - tX[0], x[1] - tX[1])
                srcQ = {m: {(a - tX[0], b - tX[1]) for (a, b) in T[m]} for m in src}
                vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1]); det = L1[0] * L2[1] - L1[1] * L2[0]
                def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
                good = []
                for f, rf, mem, how in (S.faces_of(Q, quads) or []):
                    lam = (xq[0] - rf[0], xq[1] - rf[1])
                    if not inL(lam): continue
                    ok = True; hits = set()
                    for m, Sm in mem.items():
                        S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                        hit = [k for k in src if S_ <= srcQ[k]]
                        if len(hit) != 1: ok = False; break
                        hits.add(hit[0])
                    if ok and len(hits) == 3: good.append((f, lam))
                if len(good) != 1: st["UNMATCHED"] += 1; break
                f, lam = good[0]; sh = (tX[0] + lam[0], tX[1] + lam[1])
                mv = lambda Sx: {(a - sh[0], b - sh[1]) for (a, b) in Sx}
                prevA = mv(prevA); sqA = mv(sqA); cum = (cum[0] + sh[0], cum[1] + sh[1])
                C, P, t = prevmeta; prevmeta = (C, P, (t[0] - sh[0], t[1] - sh[1]))
                cur_q, cur_face = Q, f
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("EX", e)
    # gates (R22 standard): every verdict needs a witness, and every chain must reach a terminal
    G = {}
    G["every chain terminal"] = st["chains started"] > 0 and st["chains terminal"] == st["chains started"] and "UNMATCHED" not in st
    ford = {k: v for k, v in st.items() if k[0] == "FORD terminal: A_n kind"}
    G["Ford terminals witnessed (both T4 odd s and T5 even s)"] = any(k[4] == "T4" and k[6] == 1 for k in ford) and any(k[4] == "T5" and k[6] == 0 for k in ford)
    G["every Ford terminal splits"] = len(ford) > 0 and all(k[-1] == "two pieces (split)" for k in ford)
    G["every Ford split same-sign (and some witnessed)"] = st[("FORD split signs same", True)] > 0 and st[("FORD split signs same", False)] == 0
    G["same-sign count equals the Ford-terminal count"] = st[("FORD split signs same", True)] == st[("terminal", "Ford")] > 0
    # L24 (R25 referee_26 sec. 10 (1)): scale-aware. Below the first non-terminal T5 row this gate cannot be exercised;
    # it is then reported "not exercised at this K" and left out of RESULT. From K >= T5MIN (first T5 row, measured:
    # see LAP 14.9) it is required.
    T5MIN = 600
    if st[("row", "T5")] == 0 and K < T5MIN:
        NOTES.append("GATE non-terminal T5 rows witnessed (step 2 exercised): not exercised at this K (K = %d < %d)" % (K, T5MIN))
    else:
        G["non-terminal T5 rows witnessed (step 2 exercised)"] = st[("row", "T5")] > 0
    yd = {k: v for k, v in st.items() if k[0] == "Y_D exit"}
    G["Y_D exits witnessed: E1 and E2"] = any(str(k[3]).startswith("E1") for k in yd) and any(str(k[3]).startswith("E2") for k in yd)
    G["every E2 exit a pole"] = all(not str(k[3]).startswith("E2") or str(k[3]).endswith("pole") for k in yd)
    G["Y_D always reached"] = st["Y_D NOT REACHED by the chain"] == 0
    G["no even-s T4 / overlap-adjacent row (and rows witnessed)"] = st[("row types used (any even-s T4 / overlap?)", False, False)] > 0 and all(not (k[0] == "row types used (any even-s T4 / overlap?)" and (k[1] or k[2])) for k in st)
    G["tower walk: A_j always a tower piece"] = st[("A_j is a tower piece", True)] > 0 and st[("A_j is a tower piece", False)] == 0
    dF = {k: v for k, v in st.items() if str(k[0]).startswith("DIAMOND-centred terminal, A_n = Ford")}
    G["Diamond-centred terminals with A_n = c4 Ford: witnessed, all split same-sign (11.21(b))"] = len(dF) > 0 and all(k[4] == "split" and k[5] == "same-sign" for k in dF)
    for nm in ("N1 exactly one member holds both A-squares", "N2 A_j+1 inside A_j", "N3 members own the four squares at x once each",
               "N4 first strict step: A_j+1 is a Def 9.3 piece of A_j"):
        G[nm + " (all, witnessed)"] = st[(nm, True)] > 0 and st[(nm, False)] == 0
    G["descent below every Diamond A_n: Diamonds then a same-sign c = 4 split (witnessed)"] = st[("DESCENT below Diamond A_n: Diamonds then c=4 Ford, same-sign split", True)] > 0 and st[("DESCENT below Diamond A_n: Diamonds then c=4 Ford, same-sign split", False)] == 0 and st[("DESCENT below Diamond A_n: A_n not on tower", True)] == 0
    pdk = [k for k in st if k[0] == "POST-DIAMOND split (EF-4)"]
    G["L24: post-Diamond splits witnessed, all c=4 same-sign with both (EF-4) partners"] = len(pdk) > 0 and all(k[5] == "split tile c=4" and k[6] == "same sign" and k[7] == "both partners" for k in pdk)
    ncl = Counter()
    for k in st:
        if k[0] == "POST-DIAMOND terminal, A_n class": ncl[k[1]] += st[k]
    print("  L24 post-Diamond terminals by A_n class:", dict(ncl), "total", sum(ncl.values()))
    G["L24: A_n class is Q copy or big Diamond parent (no OTHER)"] = ncl["OTHER"] == 0 and sum(ncl.values()) > 0
    if "--expect" in MUTFLAGS:
        N_ = int(MUTFLAGS[MUTFLAGS.index("--expect") + 1])
        G["L24: post-Diamond terminal total == %d" % N_] = sum(ncl.values()) == N_
    for g, v in G.items(): print("GATE", g, v)
    for n_ in NOTES: print(n_)
    print("RESULT", ("PASS" if all(G.values()) else "FAIL") + (" (note: %d gate(s) not exercised at this K)" % len(NOTES) if NOTES else ""))
    if not all(G.values()): sys.exit(1)

if __name__ == "__main__":
    main()
