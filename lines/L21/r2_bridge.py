"""L21 r2_bridge.py (JC.md sec. 2.45): the bridge between L23's WEAK (R2) and the canonical successor, as a cert.
For every even-s T4 row of L23's annals_r2_rot.py (6a02799; its row selection and its rotated complex K' are copied
here, not imported, since that file is not in this checkout; annals_succ / annals_odo are imported read-only from
lines/L23, with --unit as r2_rot sets it):
  - the weak triple: the K'-cells (Q's tilde L-cells rotated by 90 degrees about cent T_Q) owning the 4 squares at x;
  - the canonical successor: annals_succ's unique G(Q) face f + lambda whose members nest in the source X, Y, Z
    (Def. 9.3 pieces TQ[m] + lambda; JC.md 2.33).
Checks per row:
  (S) SAME SQUARES AT x: the partition of the 4 squares at x by K'-cell equals the partition by canonical member,
      and corresponding cells have the same circle (and, recorded separately, the same label);
  (N) NEIGHBOURHOOD: the largest r <= RMAX such that, for each corresponding pair, K'-cell and canonical member agree
      on the (2r)x(2r) box of squares centred at x (r = 1 is (S)'s box).
Rows are also classified by r2_rot's own status (X, Y, Z unions of K'-cells; 3 K'-cells at x), so the 3092 rows can
be read off.
Usage: python3 r2_bridge.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
K = int(sys.argv[1]); LOG = "--log" in sys.argv
sys.path.insert(0, os.path.join(_h, "..", "L23")); sys.argv = ['x', '--unit']
import annals_succ as S, annals_odo as AO
from collections import Counter
RMAX = 12
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
st = Counter(); first = {}; out = []
def box(xq, r): return {(xq[0] + a, xq[1] + b) for a in range(-r, r) for b in range(-r, r)}
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    for face, src in S.faces(q):
        common = set.intersection(*[AO.verts_of(T[n]) for n in src]); (x,) = tuple(common)
        kind, ix, D0, s_ = S.instance([piece(n) for n in src], quads)
        if kind != "T4" or s_ % 2: continue
        Q = quads[D0]
        if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2: continue
        vq, _ = AO.vi0(Q); L1, L2 = AO.gi(vq[0]), AO.gi(vq[1])
        tX = META[src[ix]][2]; TQ, MQ = S.config(Q, quads); D = Q.D
        # ---- copied from annals_r2_rot.py (6a02799): rotated tilde complex K'
        def rotsq(s__):
            a, b = s__; X2, Y2 = 2 * a + 1 - D[0], 2 * b + 1 - D[1]; X3, Y3 = -Y2, X2; return ((X3 + D[0] - 1) // 2, (Y3 + D[1] - 1) // 2)
        til = {m: set(TQ[m]) for m in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-")}
        if "Q4-" in TQ: til["T1+"] -= set(TQ["Q4-"])
        own = {}; lab = {}
        for a in range(-5, 6):
            for b in range(-5, 6):
                lam = (a * L1[0] + b * L2[0], a * L1[1] + b * L2[1])
                for m, U in til.items():
                    cell = frozenset(rotsq((x_ + lam[0], y_ + lam[1])) for (x_, y_) in U)
                    for s__ in cell:
                        if s__ not in own: own[s__] = cell; lab[cell] = m
        res = []
        for n in src:
            Sq = {(a - tX[0], b - tX[1]) for (a, b) in T[n]}
            cov = all(s__ in own for s__ in Sq); union = cov and all(own[s__] <= Sq for s__ in Sq)
            res.append("union" if union else ("NOT a union" if cov else "lookup incomplete"))
        xq = (x[0] - tX[0], x[1] - tX[1]); atx = [(xq[0], xq[1]), (xq[0] - 1, xq[1]), (xq[0] - 1, xq[1] - 1), (xq[0], xq[1] - 1)]
        cells = {own.get(s__) for s__ in atx}
        r2rot = "r2_rot OK (3 cells, X,Y,Z unions)" if (len(cells) == 3 and all(r == "union" for r in res)) else \
                ("r2_rot: 3 cells, some member NOT a union" if len(cells) == 3 else "r2_rot: %d cells at x" % len(cells))
        # ---- canonical successor (annals_succ logic, read-only re-use of its functions)
        FQ = S.faces_of(Q, quads)
        canon = None
        if FQ is not None:
            det = L1[0] * L2[1] - L1[1] * L2[0]
            def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
            srcQ = {n: {(a_ - tX[0], b_ - tX[1]) for (a_, b_) in T[n]} for n in src}
            good = []
            for f, rf, mem, how in FQ:
                lam = (xq[0] - rf[0], xq[1] - rf[1])
                if not inL(lam): continue
                ok = True; mm = {}
                for m, Sm in mem.items():
                    S_ = {(a_ + lam[0], b_ + lam[1]) for (a_, b_) in Sm}
                    hit = [n for n in src if S_ <= srcQ[n]]
                    if len(hit) != 1: ok = False; break
                    mm[m] = S_
                if ok and len(mm) == 3: good.append((f, mm))
            if len(good) == 1: canon = good[0][1]
        if canon is None:
            st[(r2rot, "no unique canonical successor")] += 1; continue
        # (S) squares at x
        circ = {m: MQ[m][0] for m in MQ}
        kown = {s__: own.get(s__) for s__ in atx}
        cown = {s__: [m for m in canon if s__ in canon[m]] for s__ in atx}
        if any(len(v) != 1 for v in cown.values()):
            st[(r2rot, "canonical members do not partition the squares at x")] += 1; continue
        cown = {s__: v[0] for s__, v in cown.items()}
        partK = {frozenset(s__ for s__ in atx if kown[s__] == c) for c in set(kown.values())}
        partC = {frozenset(s__ for s__ in atx if cown[s__] == m) for m in set(cown.values())}
        samepart = partK == partC
        pairs = {}
        for s__ in atx: pairs.setdefault(cown[s__], kown[s__])
        samecirc = samepart and all(circ[m] == circ[lab[c]] for m, c in pairs.items() if c is not None)
        samelab = samepart and all(m == lab[c] for m, c in pairs.items() if c is not None)
        Sres = "same squares, same circles" if samecirc else ("same partition, DIFFERENT circles" if samepart else "DIFFERENT partition")
        # (N) neighbourhood radius
        rr = 0
        if samepart:
            for r in range(1, RMAX + 1):
                B = box(xq, r)
                if all((canon[m] & B) == (set(c) & B) for m, c in pairs.items()): rr = r
                else: break
        key = (r2rot, Sres, "labels equal" if samelab else "labels differ", "agree radius r=%s" % (rr if rr < RMAX else ">=%d" % RMAX))
        st[key] += 1
        if (not samecirc) and key not in first:
            first[key] = (q.C, face, src, s_, D0, {m: (lab[c] if c else None) for m, c in pairs.items()})
        # role of each canonical member's source (X = centre T_Q translate, Y = other T_Q translate, Z = parent tile),
        # and whether the member is one of that source's own Def. 9.3 subtiles (or the source itself)
        roleof = {}
        for n in src:
            Cn = META[n][0]
            roleof[n] = "X" if n == src[ix] else ("Y" if Cn == D0 else "Z")
        srcQ2 = {n: {(a_ - tX[0], b_ - tX[1]) for (a_, b_) in T[n]} for n in src}
        for m in canon:
            n = [n for n in src if canon[m] <= srcQ2[n]][0]
            nsq = sum(1 for s__ in atx if cown[s__] == m)
            Pn = META[n][1]; tn = META[n][2]
            subs_n = [{(x_ + tn[0] + u["t"][0] - tX[0], y_ + tn[1] + u["t"][1] - tX[1]) for (x_, y_) in u["P"].sq}
                      for u in getattr(Pn, "subs", []) if not u.get("deg")]
            isdef = canon[m] == srcQ2[n] or any(canon[m] == U for U in subs_n)
            insub = any(canon[m] <= U for U in subs_n)
            if nsq == 2:
                twosq = [s__ for s__ in atx if cown[s__] == m]
                hold = [i_ for i_, U in enumerate(subs_n) if all(s__ in U for s__ in twosq)]
                split = [i_ for i_, U in enumerate(subs_n) if any(s__ in U for s__ in twosq)]
                cm = MQ[m][0]
                hc = [u for u in getattr(Pn, "subs", []) if not u.get("deg")]
                if len(hold) == 1:
                    hu = hc[hold[0]]; same = (hu["C"] == cm)
                    tower = "one Def. 9.3 subtile of the source owns both squares: circle %s canonical's" % ("=" if same else "!=")
                    if canon[m] == subs_n[hold[0]]: tower += ", and it IS the canonical member"
                elif len(hold) == 0 and len(split) >= 2: tower = "the source's own Def. 9.3 subtiles SPLIT the two squares (x is a seam end of the source)"
                else: tower = "other (%d holders, %d meeting)" % (len(hold), len(split))
                st[("TOWER at x", r2rot[:13], "two-square source role %s" % roleof[n], tower)] += 1
            st[("NEST", r2rot[:13], "source role %s" % roleof[n], "two-square" if nsq == 2 else "one-square",
                "member = source or a Def. 9.3 subtile of it" if isdef else ("inside one subtile (deeper)" if insub else "NOT inside any single subtile"))] += 1
        # HIERARCHY successor: each source member replaced by its own Def. 9.3 piece at x when it owns 2 squares
        # (the tower piece), else kept as the canonical member's hierarchy piece (source itself or its subtile)
        hier = []
        for n in src:
            Pn = META[n][1]; tn = META[n][2]; Cn = META[n][0]
            mine = [s__ for s__ in atx if (s__[0] + tX[0], s__[1] + tX[1]) in T[n]]
            if len(mine) == 2:
                us = [u for u in getattr(Pn, "subs", []) if not u.get("deg") and all(((s__[0] + tX[0] - tn[0] - u["t"][0]), (s__[1] + tX[1] - tn[1] - u["t"][1])) in u["P"].sq for s__ in mine)]
                if len(us) != 1: hier = None; break
                u = us[0]; hier.append((u["C"], (u["P"].D[0] + 2 * (tn[0] + u["t"][0]), u["P"].D[1] + 2 * (tn[1] + u["t"][1]))))
            else:
                hier.append((Cn, (Pn.D[0] + 2 * tn[0], Pn.D[1] + 2 * tn[1])))
        two_role = [("X" if n == src[ix] else ("Y" if META[n][0] == D0 else "Z")) for n in src
                    if sum(1 for s__ in atx if (s__[0] + tX[0], s__[1] + tX[1]) in T[n]) == 2]
        if hier is None: hres = "two-square member splits at x (seam end): terminal for this step"
        else:
            ins = S.instance(hier, quads) if all(h[0] in quads for h in hier) else None
            hres = ("hierarchy triple IS a %s instance (s=%d)" % (ins[0], ins[3])) if ins else "hierarchy triple is NOT a T4/T5 instance"
        # Y-CENTRED successor: read x in the two-square T_Q-translate's own frame (Y's pieces = Q's pieces exactly)
        if two_role and two_role[0] == "Y":
            nY = [n for n in src if n != src[ix] and META[n][0] == D0][0]; tY = META[nY][2]
            xY = (x[0] - tY[0], x[1] - tY[1]); srcY = {n: {(a_ - tY[0], b_ - tY[1]) for (a_, b_) in T[n]} for n in src}
            assert srcY[nY] == Q.sq
            goodY = []
            for f, rf, mem, how in FQ:
                lam = (xY[0] - rf[0], xY[1] - rf[1])
                if not inL(lam): continue
                ok_ = True; mm = {}
                for m, Sm in mem.items():
                    S_ = {(a_ + lam[0], b_ + lam[1]) for (a_, b_) in Sm}
                    hit = [n for n in src if S_ <= srcY[n]]
                    if len(hit) != 1: ok_ = False; break
                    mm[m] = (hit[0], S_)
                if ok_ and len({h[0] for h in mm.values()}) == 3: goodY.append((f, lam, mm))
            if len(goodY) == 1:
                f, lam, mm = goodY[0]
                ym = [m for m, (h, S_) in mm.items() if h == nY][0]
                isdefY = mm[ym][1] == srcY[nY] or any(mm[ym][1] == {(a_ + u["t"][0], b_ + u["t"][1]) for (a_, b_) in u["P"].sq} for u in Q.subs if not u.get("deg"))
                yres = "unique Y-centred successor; its Y-member %s is %s" % (ym, "Y or a Def. 9.3 subtile of Y" if isdefY else "NOT a Def. 9.3 subtile of Y")
            else:
                yres = "Y-centred successor: %d matches" % len(goodY)
            st[("Y-CENTRED", r2rot[:13], yres)] += 1
            if len(goodY) == 1:
                st[("SUCC FACE SOURCE (Y-centred)", tuple(sorted(mm.keys())))] += 1
                own2 = all(s__ in {(a_ + tY[0] - tX[0], b_ + tY[1] - tX[1]) for (a_, b_) in mm[ym][1]} for s__ in
                           [s_ for s_ in atx if (s_[0] + tX[0], s_[1] + tX[1]) in T[nY]])
                jc = "Y-centred: unique; U = its Y-member, %s, owns both squares: %s" % ("a Def. 9.3 piece of Y" if isdefY else "NOT a Def. 9.3 piece", own2)
            else: jc = "Y-centred: NOT unique (%d)" % len(goodY)
        else:
            st[("SUCC FACE SOURCE (X-centred)", tuple(sorted(canon.keys())))] += 1
            mu = [m for m in canon if sum(1 for s__ in atx if cown[s__] == m) == 2][0]
            nU = [n for n in src if canon[mu] <= {(a_ - tX[0], b_ - tX[1]) for (a_, b_) in T[n]}][0]
            PnU, tnU = META[nU][1], META[nU][2]
            isU = canon[mu] == {(a_ - tX[0], b_ - tX[1]) for (a_, b_) in T[nU]} or any(
                canon[mu] == {(x_ + tnU[0] + u["t"][0] - tX[0], y_ + tnU[1] + u["t"][1] - tX[1]) for (x_, y_) in u["P"].sq}
                for u in getattr(PnU, "subs", []) if not u.get("deg"))
            jc = "X-centred (canonical): U = its two-square member, %s" % ("the source or a Def. 9.3 piece of it" if isU else "NOT a hierarchy piece")
        st[("JC SUCCESSOR", "two-square source %s" % (two_role[0] if two_role else "?"), jc)] += 1
        # hypothesis H_Z of the (F2) count proof: Z's squares at x lie in Z's TILDE part (Z = T_i^sigma + mu is a full
        # piece; only for T1+ does the tilde cell differ: T1+ minus Q4-), read in the frame of the chosen centre
        nZ = [n for n in src if META[n][0] != D0][0]
        tC = tX if not (two_role and two_role[0] == "Y") else META[[n for n in src if n != src[ix] and META[n][0] == D0][0]][2]
        Zc = {(a_ - tC[0], b_ - tC[1]) for (a_, b_) in T[nZ]}
        zsq = [(s_[0] + tX[0] - tC[0], s_[1] + tX[1] - tC[1]) for s_ in atx if (s_[0] + tX[0], s_[1] + tX[1]) in T[nZ]]
        hz = "?"
        for m in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-"):
            ref = min(TQ[m]); mn = min(Zc); mu = (mn[0] - ref[0], mn[1] - ref[1])
            if {(a_ + mu[0], b_ + mu[1]) for (a_, b_) in TQ[m]} == Zc and inL(mu):   # R20 NIT: mu must lie in L_Q
                if m == "T1+" and "Q4-" in TQ:
                    q4 = {(a_ + mu[0], b_ + mu[1]) for (a_, b_) in TQ["Q4-"]}
                    hz = "H_Z fails: Z = T1+ placement, a square at x in its Q4- part" if any(z in q4 for z in zsq) else "H_Z holds (Z = T1+ placement, squares at x in the tilde part)"
                else: hz = "H_Z holds (Z = %s placement)" % m
                break
        st[("H_Z", r2rot[:13], "frame %s" % ("Y" if tC != tX else "X"), hz if hz != "?" else "Z not a single piece placement with offset in L_Q")] += 1
        st[("HIER successor", r2rot[:13], "two-square source %s" % (two_role[0] if two_role else "?"), hres)] += 1
        for m, c in pairs.items():
            nsq = sum(1 for s__ in atx if cown[s__] == m)
            st[("per member", r2rot[:13], "two-square member" if nsq == 2 else "one-square member",
                "circle equal" if c is not None and circ[m] == circ[lab[c]] else "circle DIFFERS",
                "canonical %s is %s" % (m, "an R-tile (translate of a T piece)" if m.startswith("R") else "a T piece"))] += 1
        st[("label map canonical -> K'", tuple(sorted((m, lab[c] if c else None) for m, c in pairs.items())))] += 1
out.append("r2_bridge.py: K = %d (even-s T4 rows, Q generic, <= 1 unit parent)" % K)
for k_, v in sorted(st.items(), key=str): out.append("  %s %s" % (k_, v))
for k_, v in first.items(): out.append("  FIRST %s: %s" % (k_, v))
rows = {k_: v for k_, v in st.items() if k_[0].startswith("r2_rot")}
nrows = sum(rows.values())
part_bad = sum(v for k_, v in rows.items() if len(k_) > 1 and "partition" in k_[1] and "same partition" not in k_[1]) + \
           sum(v for k_, v in rows.items() if len(k_) == 2)
def tot(pred): return sum(v for k_, v in st.items() if k_[0] == "per member" and pred(k_))
out.append("  SUMMARY rows %d; by r2_rot status: %s" % (nrows, sorted(Counter({k_[0]: 0 for k_ in rows}).keys())))
for stat in sorted({k_[0] for k_ in rows}):
    n_ = sum(v for k_, v in rows.items() if k_[0] == stat)
    out.append("  SUMMARY %s: %d rows" % (stat, n_))
out.append("  SUMMARY (S1) partition of the 4 squares at x, K'-cells vs canonical members: failures %d / %d" % (part_bad, nrows))
out.append("  SUMMARY (S2) circle of the TWO-SQUARE member equal: %d, differs: %d" % (
    tot(lambda k: k[2] == "two-square member" and k[3] == "circle equal"), tot(lambda k: k[2] == "two-square member" and k[3] != "circle equal")))
out.append("  SUMMARY (S2) circle of a one-square member equal: %d, differs: %d" % (
    tot(lambda k: k[2] == "one-square member" and k[3] == "circle equal"), tot(lambda k: k[2] == "one-square member" and k[3] != "circle equal")))
rad = Counter()
for k_, v in rows.items():
    if len(k_) == 4: rad[k_[3]] += v
out.append("  SUMMARY (N) agreement radius (all three pairs): %s" % sorted(rad.items()))
bad = part_bad
out.append("RESULT (S1) partition: " + ("PASS" if part_bad == 0 else "FAIL") + "; (S2) same circle: FAILS (see counts)")
jcbad = sum(v for k_, v in st.items() if k_[0] == "JC SUCCESSOR" and ("NOT" in k_[2] or "False" in k_[2]))
jcn = sum(v for k_, v in st.items() if k_[0] == "JC SUCCESSOR")
out.append("RESULT JC successor (X-centred if the two-square member is X or Z, Y-centred if Y): %d rows, failures %d: %s" % (jcn, jcbad, "PASS" if jcbad == 0 else "FAIL"))
print("\n".join(out))
if LOG: open(os.path.join(_h, "r2_bridge_%d.log" % K), "w").write("\n".join(out) + "\n")
sys.exit(0 if part_bad == 0 and jcbad == 0 else 1)
