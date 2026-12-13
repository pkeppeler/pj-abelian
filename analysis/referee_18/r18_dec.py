"""Referee R17 (files named referee_18 per the brief): L23 REPORT 10.15 at c_i = 1, tested by REBUILDING each unit
boundary string with the 9.7 induction itself and comparing it with the delta-graph string. Nothing from lines/.

Engine: R14's from-LaTeX engine analysis/referee_14/r14_96.py (Def. 7.1 tiles, sec. 5 data with the corrected base
a-vectors, Def. 9.3 subodometer placements), exec'd in translation class m (circle (c, w) -> (c, w + 2 c m i); base
a-data shifted by m J v, the shift R15's r15_unitU.py uses for m = 1; the engine's own e.lattice.matrix asserts check
it). DFS strings: R14's r14_strings.strings (Annals string definition, brute force, up to 3 strings).

For every proper C0 <= K in class m and every unit parent C_i (Ford and two-unit-parent C0 included):
  DELTA  delta = v(U, C_i), U = the other unit circle bounding C0's gap (U = C_i +- 2i towards C0's centre), READ from
         the stored rotation pairs v(P_j, P_i) of the enumerated quadruples (not from a curvature or parity rule).
  DEC    the C_i string of T0 is rebuilt recursively as in Annals 9.7 / L23 9.4: halves (R^-, T_i^-), (T_i^-, R^+);
         a half is replaced by the C_i boundary string of a non-unit subtile U whose endpoints R^-+(U) match it in
         centroid AND slope, else it is a 2-tile piece. Recorded: the circle (curvature) of the quadruple at which
         every 2-tile piece (= consecutive pair) is created.
  STR    the rebuilt sequence equals the unique Annals string R^- -> R^+ in the graph Z^2 + {+-1, +-i, +-delta}
         (this is 8.1's concatenation under delta plus DEC; it is what makes (PA_1) / "respects" true).
  MUT    the same with the wrong diagonal: the rebuilt sequence is NOT the string there (mutant must die).
  PIECE  every interior tile of the rebuilt sequence is an actual unit piece of C_i in T0's Def. 9.3 hierarchy
         (centroid and slope), and the square it occupies is covered by no unit piece of another circle.
  LSTAR  consecutive tiles, endpoints included, are L*: same circle, slope difference A_{C_i} lambda (A_C from the
         circle's own w, independent of the a-data).
  STEP   every consecutive pair is +-(v(P, C_i), a(P, C_i)) with P in {the two lines, U} (centroid and slope). Where
         only (C_i, P) is a stored rotation pair, +-(v, a)(P, C_i) := +-(i v, -i a)(C_i, P) (e.lattice.flip form; the
         orientation of the flip only changes the common sign); where both are stored, this is checked up to sign.
Usage: python3 -I r18_dec.py K m1 [m2 ...] [--generic]   (--generic: only C0 with no line and at most one unit parent,
the C0 the three users need; Ford C0 near c = 500 make the full run slow)"""
import sys, io, os, contextlib
from collections import Counter
GENERIC = "--generic" in sys.argv; sys.argv = [a for a in sys.argv if a != "--generic"]
K = sys.argv[1]; CLASSES = [int(x) for x in sys.argv[2:]] or [0]
HERE = os.path.dirname(os.path.abspath(__file__)); R14D = os.path.join(HERE, "..", "referee_14")
SRC = open(os.path.join(R14D, "r14_96.py")).read()
OLD_BIG = "BIG0, BIG1, L1, L2 = (1, (1, 0)), (1, (1, 2)), (0, (1, 0)), (0, (-1, 0))"
OLD_A = "BASE_A = ((1, 1), (-1, 0), (0, -1))"
assert OLD_BIG in SRC and OLD_A in SRC

def engine(m):
    src = SRC.replace(OLD_BIG, "BIG0, BIG1, L1, L2 = (1, (1, %d)), (1, (1, %d)), (0, (1, 0)), (0, (-1, 0))" % (2 * m, 2 * m + 2))
    src = src.replace(OLD_A, "BASE_A = ((1, %d), (-1, 0), (0, %d))" % (1 + m, -1 - m))
    sys.argv = ["r14_96.py", K]; G = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, "r14_96_class%d.py" % m, "exec"), G)
    s2 = open(os.path.join(R14D, "r14_strings.py")).read()
    seg = s2[s2.index("def strings(A, B, N, cap=3):"):s2.index("stats = defaultdict(int); fails = []")]
    SG = {}
    exec("from collections import defaultdict\n" + "\n".join(l for l in s2.splitlines() if l.startswith(("def add", "def sub", "def cross", "def dot"))) + "\n" + seg, SG)
    return G, SG["strings"]

def run(m, st, bad):
    G, strings = engine(m)
    AQ, TILE, place, subs, rel_L = G["AQ"], G["TILE"], G["place"], G["subs"], G["rel_L"]
    add, sub, mi, sc, vi0, ai0, neg = G["add"], G["sub"], G["mi"], G["sc"], G["vi0"], G["ai0"], G["neg"]
    mmi = G["mmi"]
    # stored ordered pairs v(Pj, Pi), a(Pj, Pi) from every quadruple's rotation data (v21, v32, v13) = v(P2,P1) ...
    VP, AP = {}, {}
    for C0, q in AQ.items():
        P, v, a = q[1], q[2], q[3]
        for (j, i), vv, aa in (((1, 0), v[0], a[0]), ((2, 1), v[1], a[1]), ((0, 2), v[2], a[2])):
            key = (P[j], P[i])
            if key in VP and (VP[key], AP[key]) != (vv, aa): bad.append((m, "pair data not unique", key))
            VP[key] = vv; AP[key] = aa
    def ends(h, Ci):
        C = h["C"]; P = AQ[C][1]; s = P.index(Ci)
        V = vi0(*AQ[C][2]); Aa = ai0(*AQ[C][3]); v, a = V[s], Aa[s]
        Rm = {"C": Ci, "X": add(h["X"], sub(v, mi(v))), "S": add(h["S"], add(a, mi(a)))}
        Rp = {"C": Ci, "X": add(h["X"], add(v, mi(v))), "S": add(h["S"], sub(a, mi(a)))}
        return Rm, Rp, s
    def key(p): return (p["C"], p["X"], p["S"])
    def dec(h, Ci, origin):
        Rm, Rp, s = ends(h, Ci)
        sb = subs(h)
        Tm = [k for k, lab in sb if lab == (s, -1)][0]
        out = None
        for X, Y in ((Rm, Tm), (Tm, Rp)):
            hit = None
            for k, lab in sb:
                if k["C"][0] <= 1 or Ci not in AQ[k["C"]][1]: continue
                km, kp, _ = ends(k, Ci)
                if km["X"] == X["X"] and kp["X"] == Y["X"]:
                    if km["S"] != X["S"] or kp["S"] != Y["S"]: bad.append((m, "DEC positions match, slopes do not", h["C"], Ci))
                    hit = k
            if hit is not None: piece = dec(hit, Ci, origin)
            else:
                piece = [X, Y]; origin.append(h["C"])
            out = piece if out is None else out + piece[1:]
        return out
    def units(h, acc):
        if h["C"][0] == 1:
            for t in h["sq"]: acc.setdefault(t, []).append(h)
            return
        for k, _ in subs(h): units(k, acc)
    for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
        if C0 not in TILE: continue
        P = q[1]
        kind = "Ford" if any(p[0] == 0 for p in P) else ("two unit parents" if sum(p[0] == 1 for p in P) >= 2 else "generic")
        if GENERIC and kind != "generic": continue
        h0 = place(C0, TILE[C0][1], (0, 0))
        acc = {}; units(h0, acc)
        for s in range(3):
            Ci = P[s]
            if Ci[0] != 1: continue
            up = C0[1][1] > Ci[1][1] * C0[0]           # C0's centre above C_i's
            U = (1, (Ci[1][0], Ci[1][1] + (2 if up else -2)))
            if (U, Ci) not in VP: bad.append((m, "no stored v(U, C_i)", C0, Ci)); continue
            dl = VP[(U, Ci)]
            if dl not in ((1, 1), (-1, -1), (1, -1), (-1, 1)): bad.append((m, "v(U,C_i) not a diagonal", C0, Ci, dl)); continue
            dpos = dl if dl[0] > 0 else neg(dl)                  # representative with x = +1
            wrong = (1, -dpos[1])
            st[(m, kind, "delta = v(U,C_i)", "C_i below C0" if up else "C_i above C0", dpos)] += 1
            origin = []
            seq = dec(h0, Ci, origin)
            Rm, Rp, _ = ends(h0, Ci)
            # STR
            N = {(2, 0), (-2, 0), (0, 2), (0, -2), sc(2, dpos), neg(sc(2, dpos))}
            sAB, ov = strings(Rm["X"], Rp["X"], N)
            ok = len(sAB) == 1 and not ov and sAB[0] == [p["X"] for p in seq]
            st[(m, kind, "STR rebuilt sequence = unique delta-graph string", ok)] += 1
            if not ok: bad.append((m, "STR", C0, Ci, len(sAB)))
            Nw = {(2, 0), (-2, 0), (0, 2), (0, -2), sc(2, wrong), neg(sc(2, wrong))}
            sw, ovw = strings(Rm["X"], Rp["X"], Nw)
            killed = not (len(sw) == 1 and sw[0] == [p["X"] for p in seq])
            st[(m, kind, "MUT wrong diagonal: rebuilt sequence is not its string (mutant killed)", killed)] += 1
            if not killed: bad.append((m, "MUT survived", C0, Ci))
            # PIECE
            pc = True
            for p in seq[1:-1]:
                t = p["X"]
                cov = acc.get(t, [])
                if not (len(cov) == 1 and key(cov[0]) == key(p)): pc = False
            st[(m, kind, "PIECE interior tiles are the unique unit pieces on their squares, circle C_i", pc)] += 1
            if not pc: bad.append((m, "PIECE", C0, Ci))
            # LSTAR and STEP
            ls = all(rel_L(seq[j], seq[j + 1]) for j in range(len(seq) - 1))
            st[(m, kind, "LSTAR consecutive pairs, endpoints included", ls)] += 1
            if not ls: bad.append((m, "LSTAR", C0, Ci))
            gap = [(0, (1, 0)), (0, (-1, 0)), U]
            stp = True
            for j in range(len(seq) - 1):
                d = sub(seq[j + 1]["X"], seq[j]["X"]); dS = sub(seq[j + 1]["S"], seq[j]["S"])
                # (v, a)(P, C_i) as stored, or via the flip v(P, C) = i v(C, P), a(P, C) = -i a(C, P) when only
                # (C_i, P) is a stored rotation pair (e.lattice.flip form; the engine's fl())
                cand = []
                for P_ in gap:
                    if (P_, Ci) in VP: cand.append((VP[(P_, Ci)], AP[(P_, Ci)]))
                    if (Ci, P_) in VP: cand.append((mi(VP[(Ci, P_)]), mmi(AP[(Ci, P_)])))
                    if (P_, Ci) in VP and (Ci, P_) in VP and (VP[(P_, Ci)], AP[(P_, Ci)]) not in (
                            (mi(VP[(Ci, P_)]), mmi(AP[(Ci, P_)])), (neg(mi(VP[(Ci, P_)])), neg(mmi(AP[(Ci, P_)])))):
                        bad.append((m, "flip fails for stored pair", P_, Ci))
                if not any(d == sc(2 * t, vv) and dS == sc(2 * t, aa) for (vv, aa) in cand for t in (1, -1)):
                    stp = False
            st[(m, kind, "STEP every pair is +-(v,a)(P,C_i), P in {lines, U}", stp)] += 1
            if not stp: bad.append((m, "STEP", C0, Ci))
            # is a pair created at c0 > 4 nevertheless, as a pair of placed odometers, a pair of some c0 = 4 base
            # string (R^-, T^-, R^+) of a tile in T0's hierarchy?  (10.15(1)'s reduction would need this)
            basepairs = set()
            def b4(h):
                if h["C"][0] <= 1: return
                if h["C"][0] == 4 and Ci in AQ[h["C"]][1]:
                    km, kp, s4 = ends(h, Ci); tm = [k for k, lab in subs(h) if lab == (s4, -1)][0]
                    basepairs.add((key(km), key(tm))); basepairs.add((key(tm), key(kp)))
                for k, _ in subs(h): b4(k)
            b4(h0)
            for j, oc in enumerate(origin):
                if oc[0] > 4:
                    inb = (key(seq[j]), key(seq[j + 1])) in basepairs
                    st[(m, kind, "c0 > 4 pair equal to a c0 = 4 base pair of the hierarchy", inb)] += 1
                    if not inb and (m, kind) not in EX: EX[(m, kind)] = (C0, Ci, "pair", j, "created at", oc)
            for oc in origin:
                st[(m, kind, "pairs created at a quadruple with c0 = 4" if oc[0] == 4 else "pairs created at a quadruple with c0 > 4")] += 1
            st[(m, kind, "strings with a pair created at c0 > 4", any(oc[0] > 4 for oc in origin))] += 1
            st[(m, "pairs total")] += len(seq) - 1
            if len(origin) != len(seq) - 1: bad.append((m, "origin count", C0, Ci))

EX = {}
st = Counter(); bad = []
for m in CLASSES: run(m, st, bad)
print("K =", K, "classes", CLASSES, "(generic C0 only)" if GENERIC else "(all C0 with a unit parent)")
for k_ in sorted(st, key=str): print("  ", k_, st[k_])
print("first uncovered example per class/kind (C0, C_i, pair index, origin circle):")
for k_ in sorted(EX): print("  ", k_, EX[k_])
print("violations:", len(bad))
for b in bad[:10]: print("   ", b)
print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
