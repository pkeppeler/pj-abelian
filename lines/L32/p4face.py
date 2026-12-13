"""L32: L21 JC 2.49's [cert] input, proved: on even-s T4 rows the successor face is one of the 8 Claim-7.5 faces,
never one of the 4 P2 faces (T-only+-, overlap+-), in both the X-centred and the Y-centred reading.

Input as L21 uses it (JC 2.49, after Lemma C' of 2.47). W is the two-square T_Q-translate (X or Y; W = X if Z owns two
squares). In W's frame, Lemma C' gives x = rho(f) + lam for a face f of the complex centred on W (K = Claim 7.7's
complex, or K_sigma = sigma(K) when Z is a full T1+), with exactly three cells at x, one per source member; the W-cell
is one of W's pieces at L-offset 0 and the Z-cell IS Z. Claim: f is a Claim-7.5 face (of G, G_m = phi(G), or their
sigma-images).

Proof (identities + one observation on the face list).
 (F) The 4 P2 faces are exactly the faces of G whose three cells sit at ONE common L-offset (all '@0'); every Claim-7.5
     face has two different offsets. phi (offsets by M, linear) and sigma (offsets negated) preserve this property.
 (Z) Z's L-offset mu in W's frame is NONZERO for every even-s T4 type (i = 1, 2, 3; s = 0, 2):
       X-centred: Z - X = i^s (v_i0 + v_0i)/2;   Y-centred: Z - Y = i^(s+2) (v_i0 - v_0i)/2  (Y = X + i^s v_i0);
     by input (a) (exact identities, re-derived here) Z = T_i^sig + mu with mu an integer L-vector, mu != 0.
 Then f + lam contains a cell at offset 0 (W's) and one at offset mu != 0 (Z's), so f is not a common-offset face. QED.
 No NL, no third-member nesting, no vertex positions. Terminal rows (Q Ford / Diamond / the c0 = 4 root) have no
 successor face, so the statement is vacuous there; one-unit-parent Q are covered (the identities do not see curvature).

Modes:
  sym            (F) and (Z) as checks, plus for each type and reading the candidate faces through a W-cell at 0 and
                 Z's cell (all of them Claim-7.5). '--mutate' forces mu = 0: P2 faces become admissible -> FAIL.
  val K          on the real tiles (both orientations, <= 1 unit parent): for every even-s T4 non-terminal row read the
                 three Q-cells at x in the X-centred and the Y-centred complex (K, and K_sigma), name the face, and check
                 it is Claim-7.5 and contains a W-cell at 0 and Z's cell; gate non-vacuity per type and reading.
                 Also recompute L21 p4plus's (P4+) verdict on EVERY (circle, face) row (copied logic) and link each
                 even-s successor (Q, f) to its p4plus row: it must be 2-1-1 with a FULL-piece two-square source.
Usage: python3 p4face.py sym [--mutate] | val K"""
import sys, os, itertools
from collections import Counter
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
MODE = sys.argv[1]; ARG = sys.argv[2] if len(sys.argv) > 2 else None; MUTATE = "--mutate" in sys.argv
_src = open(os.path.join(_h, "dt2b_sym.py")).read(); _argv = sys.argv; sys.argv = ["dt2b_sym.py"]
NS = {"__file__": os.path.join(_h, "dt2b_sym.py")}
exec(compile(_src[:_src.index("# ---- END OF TABLE DEFINITIONS")], "dt2b_sym.py", "exec"), NS)
sys.argv = _argv
I, vi0, v0, norm, G = NS["I"], NS["vi0"], NS["v0"], NS["norm"], NS["G"]
P2FACES = {"T1+@0 T2+@0 T3-@0", "T1-@0 T2-@0 T3+@0", "T1+@0 T1-@0 T2+@0", "T1+@0 T1-@0 T2-@0"}
def sig_cell(c): n, (a, b) = c; return (n[:2] + ("-" if n[2] == "+" else "+"), (-a, -b))
TAB = {}   # complex name -> {normalised cells: face name}
for oname, tname in (("A", "Annals Q (G)"), ("M", "mirror Q (G_m = phi(G))")):
    base = NS["TABLES"][tname]
    TAB[(oname, "K")] = dict(base)
    TAB[(oname, "Ksigma")] = {norm([sig_cell(c) for c in k]): f for k, f in base.items()}
RES = []
def check(name, ok, det=""):
    RES.append(ok); print("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  | " + det) if det else ""))

def zcell(i, s, reading):
    off = I ** s * (vi0[i] + v0[i]) / 2 if reading == "X" else I ** ((s + 2) % 4) * (vi0[i] - v0[i]) / 2
    c = NS["cell_of_parent"](i, off)
    if MUTATE: c = (c[0], (0, 0))
    return c

if MODE == "sym":
    # (F)
    common = {f for f, cells in G.items() if len({o for _, o in cells}) == 1}
    check("(F) the faces of G with one common L-offset are exactly the 4 P2 faces", common == P2FACES, str(sorted(common)))
    for key, tab in TAB.items():
        cf = {f for k, f in tab.items() if len({o for _, o in k}) == 1}
        check("(F) %s: common-offset faces = the P2 face names" % (key,), cf == P2FACES, str(sorted(cf)))
    # (Z) and the candidate faces
    for reading in ("X", "Y"):
        for s in (0, 2):
            for i in (1, 2, 3):
                z = zcell(i, s, reading)
                check("(Z) %s-centred T4 i=%d s=%d: Z = %s@%s, offset nonzero (input (a) identity)" % (reading, i, s, z[0], z[1]),
                      z is not None and z[1] != (0, 0))
                for key, tab in TAB.items():
                    cand = set()
                    for k, f in tab.items():
                        for c in k:
                            if c[0] != z[0]: continue
                            lam = (z[1][0] - c[1][0], z[1][1] - c[1][1])
                            sh = [(n, (a + lam[0], b + lam[1])) for n, (a, b) in k]
                            if any(cc != z and cc[1] == (0, 0) for cc in sh): cand.add(f)
                    bad = cand & P2FACES
                    check("    %s %s-centred i=%d s=%d: faces through a W-cell at 0 and Z's cell are all Claim-7.5" % (key, reading, i, s),
                          bool(cand) and not bad, "%d candidates%s" % (len(cand), ("; P2: %s" % sorted(bad)) if bad else ""))
elif MODE == "val":
    K = int(ARG); sys.argv = ["x", "--unit"]
    import annals_succ as S, annals_odo as AO
    from annals_odo import gi, verts_of
    S.UNIT = True
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    st = Counter()
    # --- L21 p4plus (P4+) on every (circle, face) row; logic copied from lines/L21/p4plus.py (JC 2.49) ---
    P4P = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        T, META = S.config(q, quads)
        for face, src in S.faces(q):
            common = set.intersection(*[verts_of(T[n]) for n in src])
            if len(common) != 1: P4P[(q.C, face)] = "P4 not unique"; continue
            (x,) = tuple(common)
            sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            own = [[n for n in src if s_ in T[n]] for s_ in sqs]
            if any(len(o) != 1 for o in own): res = "not 2-1-1"
            else:
                cnt = Counter(o[0] for o in own); res = "2-1-1" if sorted(cnt.values()) == [1, 1, 2] else "not 2-1-1"
            two = [n for n in src if sum(1 for o in own if o == [n]) == 2]
            kind = "full piece" if two and two[0][0] in "TR" else ("Q/S sub-piece" if two else "-")
            P4P[(q.C, face)] = (res, kind); st[("p4plus rows", "2-1-1" if res == "2-1-1" else "other")] += 1
    st[("p4plus total rows",)] = len(P4P)
    # --- even-s T4 rows: the face at x in both readings ---
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        T, META = S.config(q, quads)
        for face, src in S.faces(q):
            (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
            piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
            ins = S.instance([piece(n) for n in src], quads)
            if ins is None or ins[0] != "T4" or ins[3] % 2: continue
            kind, ix, D0, s_ = ins; Q = quads[D0]
            if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2:
                st[("even-s T4 rows, terminal (no successor; vacuous)",)] += 1; continue
            o = "M" if S.mirror(Q) else "A"
            Xn = src[ix]; Yn = [n for j_, n in enumerate(src) if j_ != ix and META[n][0] == D0][0]
            Zn = [n for n in src if META[n][0] != D0][0]; i = list(Q.P).index(META[Zn][0]) + 1
            TQ, _ = S.config(Q, quads); vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1])
            sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            nsq = {n: sum(1 for s2 in sqs if s2 in T[n]) for n in src}
            Wn = Xn if nsq[Zn] == 2 else [n for n in (Xn, Yn) if nsq[n] == 2]
            Wn = Wn if isinstance(Wn, str) else (Wn[0] if Wn else None)
            for reading, Rn in (("X", Xn), ("Y", Yn)):
                tR = META[Rn][2]
                for cx in ("K", "Ksigma"):
                    def cell_at(sq):
                        hits = []
                        for a, b in itertools.product(range(-3, 4), repeat=2):
                            mu = (a * L1[0] + b * L2[0], a * L1[1] + b * L2[1])
                            for nm in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-"):
                                cs = TQ[nm]
                                if "Q4-" in TQ and ((cx == "K" and nm == "T1+") or (cx == "Ksigma" and nm == "T1-")):
                                    cs = cs - TQ["Q4-"]
                                if (sq[0] - tR[0] - mu[0], sq[1] - tR[1] - mu[1]) in cs: hits.append((nm, (a, b)))
                        return hits
                    cells = [cell_at(sq) for sq in sqs]
                    if any(len(c) != 1 for c in cells):
                        st[("cell search", reading, cx, "not exactly one cell per square (!)")] += 1; continue
                    cset = sorted({c[0] for c in cells})
                    if len(cset) != 3: st[("cells at x", reading, cx, "count %d (!)" % len(cset))] += 1; continue
                    tab = TAB[(o, "K" if cx == "K" else "Ksigma")]
                    f = tab.get(norm(cset))
                    if f is None: st[("cells at x", reading, cx, "not a face (!)")] += 1; continue
                    isP2 = f in P2FACES
                    st[("face at x is Claim-7.5", reading, cx, not isP2)] += 1
                    st[("type rows", o, "i=%d" % i, "s=%d" % s_, reading, cx)] += 1
                    st[("face class witnessed", reading, cx, f)] += 1
                    if cx == "K" and reading == "X":
                        # matcher copied from L27 ydeep.py / L23 annals_succ.py: the canonical successor face
                        tX = META[Xn][2]; xq = (x[0] - tX[0], x[1] - tX[1])
                        srcQ = {m: {(a - tX[0], b - tX[1]) for (a, b) in T[m]} for m in src}
                        det = L1[0] * L2[1] - L1[1] * L2[0]
                        inL = lambda u: (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
                        good = []
                        for f2, rf, mem, how in (S.faces_of(Q, quads) or []):
                            lam = (xq[0] - rf[0], xq[1] - rf[1])
                            if not inL(lam): continue
                            hs = set(); okm = True
                            for m, Sm in mem.items():
                                S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                                hit = [kk for kk in src if S_ <= srcQ[kk]]
                                if len(hit) != 1: okm = False; break
                                hs.add(hit[0])
                            if okm and len(hs) == 3: good.append(f2)
                        st[("cell face (X, K) = annals_succ matched successor", good == [f])] += 1
                        # the matched canonical successor (annals_succ) must be this face; link to p4plus's (Q, f) row
                        pr = P4P.get((Q.C, f))
                        okp = isinstance(pr, tuple) and pr == ("2-1-1", "full piece")
                        st[("linked p4plus row (Q, f) is 2-1-1 with a full-piece two-square source", okp)] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])
    for reading in ("X", "Y"):
        for cx in ("K", "Ksigma"):
            n_ok, n_bad = st[("face at x is Claim-7.5", reading, cx, True)], st[("face at x is Claim-7.5", reading, cx, False)]
            check("%s-centred, %s: the face at x is a Claim-7.5 face on every even-s non-terminal row" % (reading, cx), n_ok > 0 and n_bad == 0, "%d rows, %d P2" % (n_ok, n_bad))
            nt = sum(1 for k in st if k[0] == "type rows" and k[4] == reading and k[5] == cx)
            check("    non-vacuity: all 12 (orientation, i, s) types occur (%s, %s)" % (reading, cx), nt == 12, "%d" % nt)
    check("cell face (X, K) equals the matched canonical successor on every row",
          st[("cell face (X, K) = annals_succ matched successor", True)] > 0 and st[("cell face (X, K) = annals_succ matched successor", False)] == 0)
    check("no cell-search anomalies", not any("(!)" in str(k) for k in st))
    check("every even-s successor's p4plus row is 2-1-1 with a full-piece source",
          st[("linked p4plus row (Q, f) is 2-1-1 with a full-piece two-square source", True)] > 0 and
          st[("linked p4plus row (Q, f) is 2-1-1 with a full-piece two-square source", False)] == 0)
print("# RESULT", "PASS" if all(RES) else "FAIL"); sys.exit(0 if all(RES) else 1)
