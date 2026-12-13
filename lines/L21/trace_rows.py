"""L21 trace_rows.py (JC.md sec. 2.50): which (R2) row families do the successor-face chains from EVERY level-1 junction
face (all four @0 faces, every generic/mirror circle, any type of two-square member) pass through? In particular: does
any chain from a junction use an even-s T4 row? Copy of L24 c4r2trace.py (copy of L27 dgg_chain.py at 8870f90 + the
M51 inL fix), unchanged except the START selection (all junction faces) and the per-step tally, and L23_DIR defaulting
to this checkout's lines/L23 (read-only).  Usage: python3 trace_rows.py K [--log]
Original docstring follows.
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
sys.path.insert(0, os.environ.get("L23_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23")))
LOG = "--log" in sys.argv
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
    memo = {}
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
    NCIRC = 0; BADCHAIN = 0
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        NCIRC += 1
        T, META = S.config(q, quads)
        for face, src in S.faces(q):
            if not all("@0" in part for part in face.split()[0:3]): continue      # the four junction faces
            common = set.intersection(*[verts_of(T[n]) for n in src])
            if len(common) != 1: st[("start: common vertex not unique",)] += 1; continue
            (x,) = tuple(common)
            sq4 = ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
            two = [n for n in src if sum(s in T[n] for s in sq4) == 2]
            if len(two) != 1: st[("start: no unique two-square member",)] += 1; continue
            Ac = META[two[0]][0]
            ytype = kindc(Ac)          # here: the TYPE OF THE TWO-SQUARE MEMBER A
            st[("start junction faces", "A type", ytype)] += 1
            SEEN.setdefault(ytype, set()).add((q.C, x)); ORI[("orientation", "generic" if S.generic(q) else "mirror", ytype)] += 1
            chain = []; cur = (q, face); ended = False
            for _ in range(40):
                r = step(*cur)
                if r is None: chain.append("NOINST"); break
                kind, s_, D0, f, term, ovl = r
                typ = ("T5" if kind == "T5" else "T4 odd s" if s_ % 2 else "T4 even s") + (" OVERLAP-ADJ" if ovl else "")
                chain.append(typ)
                if term: chain.append("TERMINAL " + term); ended = True; break
                QQ_ = quads[D0]
                st[("A type %s" % ytype, "steps by row type", typ)] += 1
                st[("A type %s" % ytype, "non-terminal step Q scope", "mirror" if S.mirror(QQ_) else "Annals-orientation", "unit parent" if any(p[0] == 1 for p in QQ_.P) else "no unit parent")] += 1
                cur = (quads[D0], f)
            if not ended or chain[-1] in ("NOINST", "TERMINAL UNMATCHED"):
                BADCHAIN += 1; st[("BAD CHAIN (no instance, unmatched successor, or no terminal in 40 steps)", chain[-1])] += 1
                if len(ex) < 12: ex.append(("BAD", q.C, face, chain))
            types = set(t for t in chain if not t.startswith("TERMINAL"))
            covered = all(t in ("T5", "T4 odd s") for t in types)
            yg = "A type %s" % ytype
            st[(yg, "chain uses only canonical-proved rows (T5 / odd-s T4, no overlap-adjacent)", covered)] += 1
            st[(yg, "terminal", chain[-1])] += 1
            for t in types: st[(yg, "row type used", t)] += 1
            st[(yg, "chain length", len(chain) - 1)] += 1
            if not covered: st[(yg, "unproved row families hit", tuple(sorted(t for t in types if t not in ("T5", "T4 odd s"))))] += 1
            if not covered and len(ex) < 12: ex.append((ytype, q.C, face, chain))
    # ---- FACE GRAPH over all faces of all generic/mirror circles: (face name, orientation) -> row type, successor
    ftype = {}; fsucc = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        o = "mirror" if S.mirror(q) else "annals"
        for face, src in S.faces(q):
            r = step(q, face)
            if r is None: continue
            kind, s_, D0, f, term, ovl = r
            typ = ("T5" if kind == "T5" else "T4 odd s" if s_ % 2 else "T4 even s")
            ftype.setdefault((face, o), set()).add(typ)
            if f is not None:
                QQ_ = quads[D0]; oQ = "mirror" if S.mirror(QQ_) else "annals"
                fsucc.setdefault((face, o), set()).add((f, oQ))
    starts = {(fc, o) for (fc, o) in ftype if all("@0" in part for part in fc.split()[0:3])}
    reach = set(starts); todo = list(starts)
    while todo:
        n = todo.pop()
        for m in fsucc.get(n, ()):
            if m not in reach: reach.add(m); todo.append(m)
    gl = ["FACEGRAPH type-by-name functional: %s" % all(len(v) == 1 for v in ftype.values())]
    for n in sorted(ftype): gl.append("FACEGRAPH %s %s type %s -> succ %s %s" % (n[1], n[0], sorted(ftype[n]), sorted(fsucc.get(n, [])), "REACHABLE from junction faces" if n in reach else "not reachable"))
    gl.append("FACEGRAPH reachable even-s T4 faces: %d" % sum(1 for n in reach if "T4 even s" in ftype[n]))
    out = ["trace_rows.py: K = %d" % K]
    out += ["   %s %s" % (k, st[k]) for k in sorted(st, key=str)]
    out += ["   %s %s" % (k, ORI[k]) for k in sorted(ORI, key=str)]
    out += ["   distinct (circle, x) start points, A type %s %d" % (k, len(SEEN[k])) for k in sorted(SEEN)]
    out += ["EX %s" % (e,) for e in ex]
    out += gl
    ev = sum(v for k, v in st.items() if len(k) == 3 and k[1] == "steps by row type" and "even" in k[2])
    out.append("EVEN-S T4 STEPS ON JUNCTION CHAINS: %d" % ev)
    nstart = sum(v for k, v in st.items() if k[0] == "start junction faces")
    nbadstart = sum(v for k, v in st.items() if k[0].startswith("start:"))
    reach_even = sum(1 for n in reach if "T4 even s" in ftype[n])
    functional = all(len(v) == 1 for v in ftype.values())
    gates = {"start count = 4 x circles (%d = 4 x %d)" % (nstart, NCIRC): nstart == 4 * NCIRC and nbadstart == 0,
             "no bad chain (%d)" % BADCHAIN: BADCHAIN == 0,
             "no even-s T4 step (%d)" % ev: ev == 0,
             "row type a function of (face, orientation)": functional,
             "no reachable even-s face (%d)" % reach_even: reach_even == 0}
    for g, okg in gates.items(): out.append("GATE %s: %s" % (g, "PASS" if okg else "FAIL"))
    OK = all(gates.values())
    out.append("RESULT " + ("PASS" if OK else "FAIL"))
    print("\n".join(out))
    if LOG: open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trace_rows_%d.log" % K), "w").write("\n".join(out) + "\n")
    sys.exit(0 if OK else 1)

if __name__ == "__main__":
    main()
