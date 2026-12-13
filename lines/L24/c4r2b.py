"""L24 c4r2b.py = c4r2trace.py + first-step instance probe (route (b) for (B-F, c4 > 0)).
L24 copy of L27 dgg_chain.py (at 8870f90, read-only logic) with two changes:
 (1) the overlap-adjacent test requires the T1+ offset to lie in L_Q (inL), as in L23 annals_r2.py after the M51 fix
     (the same one-line change L23 M52 used);
 (2) START faces: the level-1 junction faces of a generic/mirror circle X with c4(X) > 0 whose two-square member at the
     triple point x is a Ford circle A in parent slot 2 or 3 and whose older non-A parent Y is GENERIC (the 144 Y-generic
     (B-F, c4 > 0) junctions of LAP 14.3 / L21 JC.md 2.44). Also reported: the same for Y in {U, F, D} (control).
Each successor-face chain is followed to its terminal; recorded per step: T5 / T4 odd s / T4 even s / overlap-adjacent.
Run with L23_DIR = a read-only checkout of lines/L23 at 8870f90.  Usage: python3 c4r2trace.py K
Base docstring of dgg_chain.py follows.
L27 (T7-D) Dgg: which (R2) row types do the successor-face chains from Dgg junctions pass through?
Uses L23's annals_succ.py (read-only import) to compute, for a generic q and a face F of G(q): the T4/T5 instance
(kind, s, centre circle Q) of F's source triple and the canonical successor face f of G(Q) (or TERMINAL). Starting
at each level-1 junction face of a Dgg circle that has a Diamond member, the chain is followed to its terminal.
Recorded per step: kind, s parity, whether x lies on the Q4^- part of a T1+-placed C1 tile (overlap-adjacent, the
tilde subtlety of L23 11.18), and the terminal type (Ford / Diamond).
L23's status table (REPORT 11.18): canonical (R2) proved for T5 and odd-s T4 rows away from the overlap; even-s T4
weak only; overlap-adjacent open.  Usage: python3 dgg_chain.py K"""
import sys, os
sys.path.insert(0, os.environ["L23_DIR"])
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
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
    kindc = lambda C: "U" if C[0] == 1 else ("F" if isford(C) else "D" if (C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2) else "g")
    memo = {}; TERMINFO = {}; DIAMQ = Counter(); TWOC = {}
    MEMB = lambda tw: "-"
    def step(q, face):
        """-> (kind, s, Q circle, successor face or None, terminal type or None, overlap_adjacent)"""
        key = (q.C, face)
        if key in memo: return memo[key]
        T, META = S.config(q, quads)
        def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        src = dict(S.faces(q))[face]
        common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
        ins = S.instance([piece(n) for n in src], quads)
        if ins is None: memo[key] = None; return None
        kind, ix, D0, s_ = ins; Q = quads[D0]
        fd = any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2
        tX = META[src[ix]][2]; xq = (x[0] - tX[0], x[1] - tX[1])
        srcQ = {n: {(a - tX[0], b - tX[1]) for (a, b) in T[n]} for n in src}
        # overlap-adjacent: some non-centre member is a full T1+-placed copy of Q's C1 tile and x lies on its Q4^- part
        ovl = False
        if not fd:
            TQ, _ = S.config(Q, quads)
            if "Q4-" in TQ:
                for n in src:
                    if n == src[ix] or META[n][0] != Q.P[0]: continue
                    # the member, in Q's frame, is T1+ + mu for some mu? (compare with TQ["T1+"])
                    t1 = TQ["T1+"]; mS = srcQ[n]
                    off = (min(a for a, b in mS) - min(a for a, b in t1), min(b for a, b in mS) - min(b for a, b in t1))
                    vqq, _ = AO.vi0(Q); M1, M2 = gi(vqq[0]), gi(vqq[1]); dt = M1[0] * M2[1] - M1[1] * M2[0]
                    inLo = (off[0] * M2[1] - off[1] * M2[0]) % dt == 0 and (M1[0] * off[1] - M1[1] * off[0]) % dt == 0
                    if inLo and {(a + off[0], b + off[1]) for (a, b) in t1} == mS:   # L24: inL condition (M51 fix)
                        q4 = {(a + off[0], b + off[1]) for (a, b) in TQ["Q4-"]}
                        if xq in verts_of(q4): ovl = True
        if fd:
            # L24: terminal detail: two-square member at x, its role in the instance, and whether x is a non-corner point of
            # a LINE-FACING side of it (if it is a Ford block; line direction = its v_i0 for the line parent)
            sq4_ = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            tw = [n for n in src if sum(s__ in T[n] for s__ in sq4_) == 2]
            info = ("no unique two-square member",)
            if len(tw) == 1:
                n2 = tw[0]; C2_ = META[n2][0]
                role_ = "centre" if n2 == src[ix] else ("Q-copy" if C2_ == D0 else "parent tile")
                if isford(C2_):
                    Pq = quads[C2_]; vs_, _ = AO.vi0(Pq); li = [m for m, P_ in enumerate(Pq.P) if P_[0] == 0][0]; lv = vs_[li]
                    Sq_ = T[n2]; xs_ = [a for a, b in Sq_]; ys_ = [b for a, b in Sq_]
                    x0_, x1_, y0_, y1_ = min(xs_), max(xs_) + 1, min(ys_), max(ys_) + 1
                    if x[0] in (x0_, x1_) and y0_ < x[1] < y1_: nrm = (1, 0)
                    elif x[1] in (y0_, y1_) and x0_ < x[0] < x1_: nrm = (0, 1)
                    else: nrm = None
                    lf = nrm is not None and ((lv[1] == 0 and nrm == (1, 0)) or (lv[0] == 0 and nrm == (0, 1)))
                    info = (role_, "two-square member Ford", "x on line-facing side", lf)
                else:
                    info = (role_, "two-square member type", kindc(C2_))
            if not any(p[0] == 0 for p in Q.P): DIAMQ[(D0, MEMB(tw))] += 1
            TWOC[key] = META[tw[0]][0] if len(tw) == 1 else None
            TERMINFO[key] = (kind, s_ % 2, D0 == META[tw[0]][0] if len(tw) == 1 else None) + info
            memo[key] = (kind, s_, D0, None, "Ford" if any(p[0] == 0 for p in Q.P) else "Diamond", ovl); return memo[key]
        FQ = S.faces_of(Q, quads) or []
        good = []
        vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1]); det = L1[0] * L2[1] - L1[1] * L2[0]
        def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
        for f, rf, mem, how in FQ:
            lam = (xq[0] - rf[0], xq[1] - rf[1])
            if not inL(lam): continue
            ok = True; hits = set()
            for m, Sm in mem.items():
                S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                hit = [n for n in src if S_ <= srcQ[n]]
                if len(hit) != 1: ok = False; break
                hits.add(hit[0])
            if ok and len(hits) == 3: good.append(f)
        memo[key] = (kind, s_, D0, good[0] if len(good) == 1 else None, None if len(good) == 1 else "UNMATCHED", ovl)
        return memo[key]
    st = Counter(); ex = []; SEEN = {}; ORI = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 <= 0: continue
        T, META = S.config(q, quads)
        for face, src in S.faces(q):
            if not all("@0" in part for part in face.split()[0:3]): continue      # the four junction faces
            common = set.intersection(*[verts_of(T[n]) for n in src])
            if len(common) != 1: continue
            (x,) = tuple(common)
            sq4 = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            two = [n for n in src if sum(s in T[n] for s in sq4) == 2]
            if len(two) != 1: st[("start: no unique two-square member",)] += 1; continue
            Ac = META[two[0]][0]
            if not isford(Ac): continue
            slot = q.P.index(Ac) + 1 if Ac in q.P else 0
            if slot not in (2, 3): continue
            others = [p for p in q.P if p != Ac]
            Y = sorted(others, key=lambda c: c[0])[0]
            ytype = kindc(Y)
            st[("start junctions (Ford slot-2/3 A, c4 > 0)", "Y type", ytype)] += 1
            SEEN.setdefault(ytype, set()).add((q.C, x)); ORI[("orientation", "generic" if S.generic(q) else "mirror", ytype)] += 1
            # L24 route (b) probe: first-step instance details
            ins0 = S.instance([(META[n][0], (META[n][1].D[0] + 2 * META[n][2][0], META[n][1].D[1] + 2 * META[n][2][1])) for n in src], quads)
            if ins0:
                kd, ix0, D00, s0 = ins0
                cen = src[ix0]
                st[(("Y generic" if ytype == "g" else "Y in {U,F,D} (control)"), "FIRST STEP", kd, "s", s0, "Q == A", D00 == Ac, "centre is the two-square member", cen == two[0], "centre name", cen[:2])] += 1
                if D00 == Ac and isford(Ac):
                    tX = META[cen][2]; xq = (x[0] - tX[0], x[1] - tX[1])
                    qa = quads[Ac]; xs_ = [a for a, b in qa.sq]; ys_ = [b for a, b in qa.sq]
                    rel = (xq[0] - min(xs_), xq[1] - min(ys_))
                    import math as _m
                    qq = _m.isqrt(Ac[0]); fp = sorted([_m.isqrt(c[0]) for c in qa.P if c[0] > 0], reverse=True)
                    def nm(t):
                        for lab, val in (("0", 0), ("q", qq), ("q1", fp[0]), ("q2", fp[1] if len(fp) > 1 else -1)):
                            if t == val: return lab
                        return "other"
                    st[(("Y generic" if ytype == "g" else "Y in {U,F,D} (control)"), "FIRST STEP x rel. centre A-block (raw frame)", nm(rel[0]), nm(rel[1]))] += 1
            # second-level probe: when Q != A, look at the successor face in Q: its two-square member's circle, and A's slot
            if ins0 and D00 != Ac:
                r0 = step(q, face)
                if r0 and r0[3] is not None:
                    Qq = quads[D00]; f1 = r0[3]
                    TQ_, MQ_ = S.config(Qq, quads)
                    src1 = dict(S.faces(Qq))[f1]
                    (x1,) = tuple(set.intersection(*[verts_of(TQ_[n]) for n in src1]))
                    sq1 = ((x1[0], x1[1]), (x1[0] - 1, x1[1]), (x1[0] - 1, x1[1] - 1), (x1[0], x1[1] - 1))
                    two1 = [n for n in src1 if sum(s_ in TQ_[n] for s_ in sq1) == 2]
                    c4Q = 2 * sum(p[0] for p in Qq.P) - Qq.C[0]
                    st[("Y generic" if ytype == "g" else "Y in {U,F,D} (control)", "Q != A: successor face in Q: junction face", all("@0" in pt for pt in f1.split()[0:3]),
                        "two-square member is A", bool(two1) and MQ_[two1[0]][0] == Ac, "A slot in Q", (Qq.P.index(Ac) + 1) if Ac in Qq.P else 0, "c4(Q)>0", c4Q > 0, "A slot in X", slot)] += 1
                elif r0: st[("Q != A, terminal at first step", r0[4], "Y", ytype)] += 1
            chain = []; cur = (q, face)
            for _ in range(40):
                r = step(*cur)
                if r is None: chain.append("NOINST"); break
                kind, s_, D0, f, term, ovl = r
                typ = ("T5" if kind == "T5" else "T4 odd s" if s_ % 2 else "T4 even s") + (" OVERLAP-ADJ" if ovl else "")
                chain.append(typ)
                if term:
                    chain.append("TERMINAL " + term)
                    ti = TERMINFO.get((cur[0].C, cur[1]))
                    st[("Y generic" if ytype == "g" else "Y in {U,F,D} (control)", "TERMINAL two-square member circle == A (the junction's A)", TWOC.get((cur[0].C, cur[1])) == Ac)] += 1
                    st[("Y generic" if ytype == "g" else "Y in {U,F,D} (control)", "TERMINAL detail (kind, s parity, Q == member circle, role, ...)", term) + tuple(ti or ())] += 1
                    break
                QQ_ = quads[D0]
                st[("Y generic" if ytype == "g" else "Y in {U,F,D} (control)", "non-terminal step Q scope", "mirror" if S.mirror(QQ_) else "Annals-orientation", "unit parent" if any(p[0] == 1 for p in QQ_.P) else "no unit parent")] += 1
                cur = (quads[D0], f)
            types = set(t for t in chain if not t.startswith("TERMINAL"))
            covered = all(t in ("T5", "T4 odd s") for t in types)
            yg = "Y generic" if ytype == "g" else "Y in {U,F,D} (control)"
            st[(yg, "chain uses only canonical-proved rows (T5 / odd-s T4, no overlap-adjacent)", covered)] += 1
            st[(yg, "terminal", chain[-1])] += 1
            for t in types: st[(yg, "row type used", t)] += 1
            st[(yg, "chain length", len(chain) - 1)] += 1
            if not covered: st[(yg, "unproved row families hit", tuple(sorted(t for t in types if t not in ("T5", "T4 odd s"))))] += 1
            if not covered and len(ex) < 12: ex.append((ytype, q.C, face, chain))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for k in sorted(ORI, key=str): print("  ", k, ORI[k])
    for k in sorted(SEEN): print("   distinct (circle, x) start points, Y type", k, len(SEEN[k]))
    for k in sorted(DIAMQ, key=str): print("   Diamond terminal Q (curvature, centre)", k, DIAMQ[k])
    for e in ex: print("EX", e)

if __name__ == "__main__":
    main()
