"""L32 VAL for dt2b_sym.py (DT2(b) extended) on the real tilings. Read-only use of L23 (annals_succ, annals_odo); the
successor matcher below is copied from L27 ydeep.py / L23 annals_succ.py (L_Q-translate test and one-to-one nesting).

Modes:
  log [PATH]   parse L23's annals_succ_unit_600.log (default path). For the six faces of the claim, every matched
               (non-terminal) row: the logged (kind, s) equals dt2b_sym's (L) prediction, and the logged successor face
               equals the claim.
  rows K       recompute every (circle, face) row at c0 <= K (both orientations, <= 1 unit parent; annals_succ's
               universe). For EVERY non-terminal T4 odd-s / T5 row (all 12 faces, not only the six), read the instance in
               Q's stored labels (kind, parent slot i, [j], s) and check: (S) predicts the matched successor face from
               (Q orientation, kind, i, j, s); T5 readings are on rotation pairs j = i + 1. Plus the six-face checks.
  chains K     L27 ydeep's universe: from each of the four junction faces of every generic q (c0 <= K), follow the
               canonical successor chain to its terminal. Every step is checked as in `rows`, and every chain must be
               (junction face) -> (T5 face of the predicted sign)^r -> terminal.
Exit 1 on any failure; '# RESULT PASS' only if none.
Usage: python3 dt2b_val.py log [PATH] | rows K | chains K"""
import sys, os, re, itertools
from collections import Counter
_h = os.path.dirname(os.path.abspath(__file__)); L23 = os.path.join(_h, "..", "L23"); sys.path.insert(0, L23)
MODE = sys.argv[1]; ARG = sys.argv[2] if len(sys.argv) > 2 else None

# ---- the (S) table and the (L) predictions, from dt2b_sym.py (executed up to its table-definitions marker) ----
_src = open(os.path.join(_h, "dt2b_sym.py")).read()
_argv = sys.argv; sys.argv = ["dt2b_sym.py"]
NS = {"__file__": os.path.join(_h, "dt2b_sym.py")}
exec(compile(_src[:_src.index("# ---- END OF TABLE DEFINITIONS")], "dt2b_sym.py", "exec"), NS)
sys.argv = _argv
T5P, T5M = NS["T5P"], NS["T5M"]
ORIENT = {"A": "Annals Q (G)", "M": "mirror Q (G_m = phi(G))"}
STAB = {}
for o, tname in ORIENT.items():
    for s in range(4):
        for i in (1, 2, 3):
            if s % 2:
                h = NS["level_q"]("T4", i, s, None, NS["TABLES"][tname])
                STAB[(o, "T4", i, None, s)] = h[0][0] if isinstance(h, list) and len(h) == 1 else ("NONE" if h == [] else repr(h))
            for j in (1, 2, 3):
                if j != i:
                    h = NS["level_q"]("T5", i, s, j, NS["TABLES"][tname])
                    STAB[(o, "T5", i, j, s)] = h[0][0] if isinstance(h, list) and len(h) == 1 else ("NONE" if h == [] else repr(h))
# (L): dt2b_sym proves these (kind, s) for both q orientations (log dt2b_sym.log); the claim is the successor.
SIX = {"T1+@0 T2+@0 T3-@0": ("T-only+", ("T4", 3), T5P), "T1-@0 T2-@0 T3+@0": ("T-only-", ("T4", 1), T5M),
       "T1+@0 T1-@0 T2+@0": ("overlap(T2+)", ("T4", 1), T5M), "T1+@0 T1-@0 T2-@0": ("overlap(T2-)", ("T4", 3), T5P),
       T5P: ("T5+", ("T5", 0), T5P), T5M: ("T5-", ("T5", 2), T5M)}
st = Counter(); bad = []
def fail(msg):
    st["FAIL"] += 1
    if len(bad) < 20: bad.append(msg)

if MODE == "log":
    path = ARG or os.path.join(L23, "annals_succ_unit_600.log")
    for ln in open(path):
        if not ln.startswith("SUCC"): continue
        p = [x.strip() for x in ln.split("|")]
        face = p[1]
        if face not in SIX: continue
        nm, ks, claim = SIX[face]
        m = re.match(r"(T4|T5) centre \S+ s=(\d)", p[3]); kind, s = m.group(1), int(m.group(2))
        if (kind, s) != ks: fail("log (kind, s) %s != (L) %s: %s" % ((kind, s), ks, ln.strip()))
        if p[4].startswith("successor face"):
            f = p[4][len("successor face "):].split(" via ")[0].replace(" [mirror]", "")
            st[("six faces, matched rows", nm, "successor = claim" if f == claim else "WRONG")] += 1
            if f != claim: fail("successor %s != claim %s: %s" % (f, claim, ln.strip()))
        else:
            st[("six faces, other rows", nm, p[4].split(" (")[0].split(";")[0][:22])] += 1
else:
    K = int(ARG); sys.argv = ["x", "--unit"]
    import annals_succ as S, annals_odo as AO
    S.UNIT = True   # annals_succ reads --unit at import; dt2b_sym imported it first, so set it explicitly
    from annals_odo import gi, verts_of
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())

    def readings(pcs):
        """All T4/T5 readings (kind, index of X, slot i, slot j, s), slots in the centre quadruple's STORED labels.
        Same patterns as annals_succ.instance (L23), but every reading is returned, with parent slots."""
        out = []
        for perm in itertools.permutations(range(3)):
            X, Y, Z = (pcs[k] for k in perm); D0 = X[0]
            if D0 not in quads: continue
            vs, _ = AO.vi0(quads[D0]); par = list(zip(quads[D0].P, vs))
            def rot(s_, v):
                for _ in range(s_): v = gi(v)
                return v
            dY = AO.gs(Y[1], X[1]); dZ = AO.gs(Z[1], X[1])
            for i, (Pi, vi) in enumerate(par, 1):
                for s_ in range(4):
                    if Y[0] == D0 and Z[0] == Pi and dY == rot(s_, AO.gk(2, vi)) and dZ == rot(s_, AO.ga(vi, gi(vi))):
                        out.append(("T4", perm[0], i, None, s_))
                    for j, (Pj, vj) in enumerate(par, 1):
                        if j != i and Y[0] == Pi and Z[0] == Pj and dY == rot(s_, AO.ga(vi, gi(vi))) and dZ == rot(s_, AO.gs(vj, gi(vj))):
                            out.append(("T5", perm[0], i, j, s_))
        return out

    def step(q, face):
        """One canonical step from `face` of G(q). Returns (record dict, (Q, f) or None)."""
        T, META = S.config(q, quads); src = dict(S.faces(q))[face]
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
        rd = readings([piece(n) for n in src])
        rec = {"face": face}
        if not rd: rec["status"] = "NO INSTANCE"; return rec, None
        if len({(r[0], r[4]) for r in rd}) != 1 or len({quads[piece(src[r[1]])[0]].C for r in rd}) != 1:
            rec["status"] = "AMBIGUOUS READING %s" % rd; return rec, None
        kind, ix, i, j, s_ = rd[0]; D0 = piece(src[ix])[0]; Q = quads[D0]
        rec.update(kind=kind, s=s_, readings={(r[2], r[3]) for r in rd})
        if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2:
            rec["status"] = "terminal"; return rec, None
        if not (S.generic(Q) or S.mirror(Q)):
            rec["status"] = "Q outside scope %s" % (Q.P,); return rec, None
        rec["orient"] = "M" if S.mirror(Q) else "A"
        # matcher (copied from L27 ydeep.py / L23 annals_succ.py)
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
            if ok and len(hits) == 3: good.append(f)
        if len(good) != 1: rec["status"] = "UNMATCHED %s" % good; return rec, None
        rec["status"] = "matched"; rec["succ"] = good[0]
        return rec, (Q, good[0])

    def judge(rec, tag):
        """Check one step record against (S) and the six-face (L)/claim table."""
        if rec["status"] in ("NO INSTANCE",) or rec["status"].startswith(("AMBIG", "UNMATCHED")):
            fail("%s step status %s" % (tag, rec["status"])); return
        kind, s_ = rec["kind"], rec["s"]
        if kind == "T5":
            rp = all(j == i % 3 + 1 for i, j in rec["readings"])
            st[("T5 readings on rotation pairs j = i+1 (Q stored labels)", rp)] += 1
            if not rp: fail("%s T5 reading not on a rotation pair: %s" % (tag, rec))
        if rec["face"] in SIX:
            nm, ks, claim = SIX[rec["face"]]
            if (kind, s_) != ks: fail("%s %s: (kind, s) %s != (L) %s" % (tag, nm, (kind, s_), ks))
            st[("six faces", nm, rec["status"])] += 1
            if rec["status"] == "matched":
                okc = rec["succ"] == claim
                st[("six faces, matched", nm, "Q " + rec["orient"], "successor = claim" if okc else "WRONG")] += 1
                if not okc: fail("%s %s: successor %s != claim" % (tag, nm, rec["succ"]))
        if rec["status"] != "matched": return
        if kind == "T4" and s_ % 2 == 0:
            st[("(S) not applicable: T4 even s", "rows")] += 1; return
        preds = {STAB[(rec["orient"], kind, i, j, s_)] for i, j in rec["readings"]}
        okS = preds == {rec["succ"]}
        st[("(S) predicts the successor", kind, "s=%d" % s_, "Q " + rec["orient"], okS)] += 1
        if not okS: fail("%s (S) predicts %s, matched %s: %s" % (tag, preds, rec["succ"], rec))

    gen = [q for q in sorted(quads.values(), key=lambda q: q.C[0]) if S.generic(q) or S.mirror(q)]
    if MODE == "rows":
        for q in gen:
            for face, _ in S.faces(q):
                rec, _n = step(q, face); judge(rec, "row %s %s" % (q.C, face)); st[("rows", rec["status"].split(" ")[0])] += 1
    elif MODE == "chains":
        SIGN = {T5P: "+", T5M: "-"}
        for q in gen:
            for face, _ in S.faces(q):
                if not all("@0" in part for part in face.split()): continue
                cur = (q, face); path = []; n_ = 0
                while True:
                    rec, nxt = step(*cur); judge(rec, "chain %s %s step %d" % (q.C, face, n_))
                    path.append(rec); n_ += 1
                    if nxt is None or n_ > 40: break
                    cur = nxt
                st["chains"] += 1; st["steps"] += len(path)
                end = path[-1]["status"]
                st[("chain end", end.split(" ")[0])] += 1
                # shape: junction face, then T5 faces of the predicted sign, then a terminal
                exp = SIX[face][2]
                shape = all(r["face"] == exp for r in path[1:]) and end == "terminal"
                st[("chain shape: junction -> (T5 %s)^r -> terminal" % SIGN[exp], SIX[face][0], "r=%d" % (len(path) - 1), shape)] += 1
                if not shape: fail("chain %s %s shape %s" % (q.C, face, [(r["face"], r["status"]) for r in path]))
    else:
        sys.exit("unknown mode")

for k in sorted(st, key=str): print("  ", k, st[k])
for b in bad: print("BAD", b)
print("# RESULT", "PASS" if st["FAIL"] == 0 else "FAIL (%d)" % st["FAIL"]); sys.exit(0 if st["FAIL"] == 0 else 1)
