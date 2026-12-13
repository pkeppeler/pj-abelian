"""L32: DT2(b) extended (L27 W2.md 10.12 (DT2), 10.14 step 5), the label automaton of the canonical (R2) successor,
as a finite table of exact identities.

CLAIM. q generic (Annals or mirror stored order, at most one unit parent; labels transported by phi at mirror circles).
F one of the six faces of G(q):
    T-only+-  (T1+-, T2+-, T3-+)            overlap+-  (T1+, T1-, T2+-)
    T5+  (T1+@0 T2+@(1,1) T3+@(0,1))        T5-  (T1-@0 T2-@(-1,-1) T3-@(0,-1))
If the centre quadruple Q of F's source instance is generic (non-terminal step), the successor face f of G(Q) (in Q's
transported labels) is: T-only+- -> T5+-, overlap(T2+-) -> T5-+, T5+- -> T5+-.

PROOF, in two finite tables.
(S) LEVEL-Q LEMMA (intrinsic to Q; Q generic, either orientation). Let (X, Y, Z) be a T4 instance with s odd, or a T5
    instance on a rotation pair (i, i+1) of Q's stored (clockwise) slots, in Q's frame (X = T_Q). Proposition A (local
    form, with Lemma B) puts the three Q-cells at the common vertex one in each of X, Y, Z, and they form a face f + lam of
    G(Q). The cells inside each member are listed exactly:
      X = T_Q             : its six Def. 7.1 pieces T_k^sigma at L-offset 0 (tilde: T1+ means T1+ \\ Q4^-);
      Y = T_Q + i^s v_i0  : (T4, s odd) i^s v_i0 = +- v_0i is in L_Q, so its six pieces at that L-offset;
      a parent placement  : by input (a) it is exactly one cell T_i^sigma + A v01 + B v02.
    Every L-offset and every (piece, A, B) is derived HERE as an exact identity of linear forms in Q's generic
    (v21, v32) (sympy, as annals_r2_sym.py). The enumeration against the 12 faces of G (Annals Q) and of
    G_m = phi(G) (mirror Q) is then integer combinatorics. Result: exactly one face per type, and it depends only on
    (kind, s):  T4 s=3, T5 s=0 -> T5+;  T4 s=1, T5 s=2 -> T5-   (not on the slot i).
(L) SOURCE INSTANCES (P1/P2 at Annals q, P1m/P2m at mirror q; L23 annals_75sym / annals_76sym / annals_mirror_sym
    placements, read-only). For each of the six faces, EVERY reading of its source triple as a T4/T5 instance is
    enumerated (all orderings, centres, parents, s), as exact identities in q's (v21, v32). Required: the readings
    agree on (kind, s), and a T5 reading is on the parents (C2, C3) of Q1, consecutive in Q1's clockwise order
    (C4, C2, C3) (11.5 P2; referee_17 sec. 7.2).
(C) Compose: F -> (kind, s) by (L) -> f by (S). s is label-free (v(P, Q) is a function of the pair of circles), so the
    s of (L) is the s in Q's own labels.

Prints PASS/FAIL per case; '# RESULT PASS' only if all pass; exit 1 on FAIL.
Mutants (for the mutation test; each must FAIL): --mutate=NAME, NAME in MUTANTS below.
Usage: python3 dt2b_sym.py [--mutate=NAME]"""
import sys, os, itertools
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
import sympy as sp

MUTANTS = {
    "S_parent_shift": "(S) input (a): the T5 Z placement shifted by v01 (one placement perturbed)",
    "S_T4_sign": "(S) T4: Y placed at -i^s v_i0 instead of +i^s v_i0 (one sign)",
    "S_T5_sign": "(S) T5: Z at i^s (v_j0 + v_0j)/2 instead of (v_j0 - v_0j)/2 (one sign)",
    "S_w_sign": "(S) Def. 7.1: piece offset of T2^sigma negated (sigma swapped for slot 2)",
    "L_Q2plus_shift": "(L) P2: placement of Q2+ shifted by v21 (one placement perturbed)",
    "L_S2minus_sign": "(L) P2: S2- placed with the sign of S2+ (one sign)",
    "L_R31_shift": "(L) P1: placement of R31 shifted by v32",
    "C_claim_sign": "(C) claimed table: overlap -> T5 of the SAME sign (the claim itself mutated)",
    "C_claim_even": "(C) claimed table: T-only+ -> the even-s face (T1+, T1-@(0,1), T3-@0) (a junction face sent to an even-s successor)",
    "L_parity": "(L) every reading's s shifted by 1 (junction faces read as even-s T4, T5 faces at odd s)",
}
MUT = None
for a in sys.argv[1:]:
    if a.startswith("--mutate="):
        MUT = a.split("=", 1)[1]; assert MUT in MUTANTS, "unknown mutant %s" % MUT
if MUT: print("# MUTANT %s: %s" % (MUT, MUTANTS[MUT]))

RES = []
def check(name, ok, detail=""):
    RES.append(ok); print("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  | " + detail) if detail else ""))

# ----------------------------------------------------------------------------------------------------------------
# (S) the level-Q lemma. Q's generic parameters (stored labels); same linear forms in both orientations (11.11(a):
# Def. 7.1 / e.leftdecomp / v_i0 use v21, v32, v13 and v_0i only, never v23).
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True); I = sp.I
v21 = a1 + I * a2; v32 = b1 + I * b2; v13 = -v21 - v32
vi0 = {1: v13 - I * v21, 2: v21 - I * v32, 3: v32 - I * v13}        # Lemma 5.1(b)
v0 = {k: I * v for k, v in vi0.items()}                               # Lemma 5.1(c): L_Q = span(v_0i)
w = {1: (v32 - I * v32) / 2, 2: (v13 - I * v13) / 2, 3: (v21 - I * v21) / 2}   # Def. 7.1: cent T_i^+- = +- w_i
if MUT == "S_w_sign": w[2] = -w[2]
A_, B_ = sp.symbols('A B', real=True)

def lco(expr):
    """L_Q coordinates (A, B) with expr = A v01 + B v02 as an identity in (v21, v32), A, B integer constants; else None."""
    d = sp.expand(expr - A_ * v0[1] - B_ * v0[2])
    cs = sp.Poly(d, a1, a2, b1, b2).coeffs()
    eqs = [sp.re(e) for e in cs] + [sp.im(e) for e in cs]
    sol = sp.solve(eqs, [A_, B_], dict=True)
    if sol and len(sol) == 1 and all(x.is_integer for x in sol[0].values()) and set(sol[0]) == {A_, B_}:
        return (int(sol[0][A_]), int(sol[0][B_]))
    return None

def cell_of_parent(i, off):
    """Input (a): the parent placement at centroid offset `off` is the cell T_i^sigma + (A, B). Exactly one sigma."""
    out = []
    for sig in (1, -1):
        c = lco(off - sig * w[i])
        if c is not None: out.append(("T%d%s" % (i, "+" if sig > 0 else "-"), c))
    return out[0] if len(out) == 1 else None

import annals_rho as R            # FACES: the 12 face orbits of G with offsets in (v01, v02) (P3/P4, 11.7)
import annals_77graph as G7       # figure placements (for phi's action on L-coordinates)
from annals_succ import mren      # phi on names (11.7 M32 / 11.11)

def parse(f):
    res = []
    for t in f.split():
        n, o = t.split("@"); o = (0, 0) if o == "0" else tuple(int(x) for x in o.strip("()").split(","))
        res.append((n, o))
    return res
def norm(cells):
    m = min(cells)
    return tuple(sorted((n, (o[0] - m[1][0], o[1] - m[1][1])) for n, o in cells))
G = {f: parse(f) for f, _ in R.FACES}
# phi on (vertex, L-offset): slots 2<->3 and the linear map M of L induced by e.leftdecomp; checked against mren.
SL = {1: 1, 2: 3, 3: 2}
def Mphi(o): return (o[1] - o[0], o[1])
def phiv(n): return n[0] + str(SL[int(n[1])]) + n[2:]
TABLES = {"Annals Q (G)": {norm(c): f for f, c in G.items()},
          "mirror Q (G_m = phi(G))": {norm([(phiv(n), Mphi(o)) for n, o in c]): f for f, c in G.items()}}
T5P, T5M = "T1+@0 T2+@(1,1) T3+@(0,1)", "T1-@0 T2-@(-1,-1) T3-@(0,-1)"
PIECES = ["T%d%s" % (k, s) for k in (1, 2, 3) for s in "+-"]

def level_q(kind, i, s, j, table):
    """All (face, cells) with one cell of the face (+ lam) in each member of the instance (Prop. A's conclusion)."""
    X = [(p, (0, 0)) for p in PIECES]
    if kind == "T4":
        yo = I ** s * vi0[i]
        if MUT == "S_T4_sign": yo = -yo
        y = lco(yo)
        if y is None: return None                       # Y not an L-translate of T_Q (s even): outside (S)
        Y = [(p, y) for p in PIECES]
        z = cell_of_parent(i, I ** s * (vi0[i] + v0[i]) / 2)
        if z is None: return "input (a) fails"
        Z = [z]
    else:
        y = cell_of_parent(i, I ** s * (vi0[i] + v0[i]) / 2)
        zo = I ** s * (vi0[j] - v0[j]) / 2
        if MUT == "S_T5_sign": zo = I ** s * (vi0[j] + v0[j]) / 2
        if MUT == "S_parent_shift": zo = zo + v0[1]
        z = cell_of_parent(j, zo)
        if y is None or z is None: return "input (a) fails"
        Y, Z = [y], [z]
    hits = []
    for cx, cy, cz in itertools.product(X, Y, Z):
        k = norm([cx, cy, cz])
        if k in table: hits.append((table[k], (cx, cy, cz)))
    return hits

# ---- END OF TABLE DEFINITIONS (dt2b_val.py execs the file up to here) ----
okphi = all(G7.place[mren(n)] == (phiv(v_), Mphi(o)) for n, (v_, o) in G7.place.items())
check("phi on L-coordinates agrees with mren on all %d figure placements (T and R tiles)" % len(G7.place), okphi)
check("G and G_m each have 12 distinct face orbits", all(len(t) == 12 for t in TABLES.values()))
for nm, f in (("T5+", T5P), ("T5-", T5M)):
    check("phi fixes the face %s" % nm, norm([(phiv(n), Mphi(o)) for n, o in G[f]]) == norm(G[f]))
print("\n(S) level-Q lemma: successor face of each instance type, in Q's stored labels")
LEVELQ = {}   # (orientation, kind, s) -> face, if independent of the slot(s)
for tname, table in TABLES.items():
    types = [("T4", i, s, None) for s in (1, 3) for i in (1, 2, 3)] + \
            [("T5", i, s, i % 3 + 1) for s in (0, 2) for i in (1, 2, 3)]
    for kind, i, s, j in types:
        h = level_q(kind, i, s, j, table)
        ok = isinstance(h, list) and len(h) == 1
        lab = "%s i=%d%s s=%d" % (kind, i, "" if j is None else " j=%d" % j, s)
        check("[%s] %s -> exactly one face" % (tname, lab), ok,
              (h[0][0] + "  cells " + " ".join("%s@%s" % c for c in h[0][1])) if ok else repr(h))
        if ok: LEVELQ.setdefault((tname, kind, s), set()).add(h[0][0])
    # wrong-order T5 pairs (i, i-1): reported only (not T5 statements of Lemma 7.3; referee_17 7.2)
    wrong = [(i, s, level_q("T5", i, s, (i + 1) % 3 + 1, table)) for s in (0, 2) for i in (1, 2, 3)]
    print("      [%s] T5 on reversed pairs (i, i-1), s even: faces found %s (expected none)" %
          (tname, sorted({x[0] for _, _, h in wrong if isinstance(h, list) for x in h})))
EXPECT_S = {("T4", 3): T5P, ("T5", 0): T5P, ("T4", 1): T5M, ("T5", 2): T5M}
for tname in TABLES:
    for (kind, s), f in EXPECT_S.items():
        got = LEVELQ.get((tname, kind, s), set())
        check("[%s] %s s=%d -> %s, independent of the slot" % (tname, kind, s, "T5+" if f == T5P else "T5-"), got == {f},
              "got %s" % sorted(got))

# ----------------------------------------------------------------------------------------------------------------
# (L) source instances, Annals q then mirror q. Placements are exact linear forms in q's (v21, v32) (Gaussian-rational
# coefficient vectors, annals_96sym); the mirror genealogy is installed by importing annals_mirror_sym (it patches
# v23, Q2 and the P1 quadruple table in place, exactly as L23's own P1m/P2m run).
import annals_96sym as S
import annals_76sym as P2
SRC = {   # face (transported label) -> source triple (annals_rho.FACES), and the claimed successor
    "T-only+": ("T1+@0 T2+@0 T3-@0", ("Q2+", "T2+", "T3-"), T5P),
    "T-only-": ("T1-@0 T2-@0 T3+@0", ("S2-", "T2-", "T3+"), T5M),
    "overlap(T2+)": ("T1+@0 T1-@0 T2+@0", ("Q2+", "S3-", "T2+"), T5M),
    "overlap(T2-)": ("T1+@0 T1-@0 T2-@0", ("Q3+", "S2-", "T2-"), T5P),
    "T5+": (T5P, ("R10", "R31", "T2+"), T5P),
    "T5-": (T5M, ("R12", "R33", "T2-"), T5M)}
if MUT == "C_claim_sign":
    SRC["overlap(T2+)"] = SRC["overlap(T2+)"][:2] + (T5P,); SRC["overlap(T2-)"] = SRC["overlap(T2-)"][:2] + (T5M,)
if MUT == "C_claim_even":
    SRC["T-only+"] = SRC["T-only+"][:2] + ("T1+@0 T1-@(0,1) T3-@0",)
fr = dict(R.FACES)
check("source triples agree with annals_rho.FACES", all(fr[f] == src for f, src, _ in SRC.values()))

def rot(s, x):
    for _ in range(s): x = S.vscale(S.I, x)
    return x
def readings(tri, quads):
    """Every reading of tri as a T4/T5 instance: (kind, X, Pi, Pj, s). quads: centre circle -> list of parents."""
    pc = {n: (S.pl[n][0], S.pl[n][1]) for n in S.pl}; pc.update(P2.pc)
    if MUT == "L_Q2plus_shift": pc["Q2+"] = (pc["Q2+"][0], S.vadd(pc["Q2+"][1], S.v[(2, 1)]))
    if MUT == "L_S2minus_sign": pc["S2-"] = (pc["S2-"][0], pc["S2+"][1])
    if MUT == "L_R31_shift": pc["R31"] = (pc["R31"][0], S.vadd(pc["R31"][1], S.v[(3, 2)]))
    V = S.v; H = S.HALF; out = []
    for X, Y, Z in itertools.permutations(tri):
        (cX, oX), (cY, oY), (cZ, oZ) = pc[X], pc[Y], pc[Z]
        if cX not in quads: continue
        dY = S.vadd(oY, S.vneg(oX)); dZ = S.vadd(oZ, S.vneg(oX))
        for Pi in quads[cX]:
            vi, v0i = V[(Pi, cX)], V[(cX, Pi)]
            for s in range(4):
                if cY == cX and cZ == Pi and dY == rot(s, vi) and dZ == rot(s, S.vscale(H, S.vadd(vi, v0i))):
                    out.append(("T4", X, Pi, None, s))
                for Pj in quads[cX]:
                    if Pj == Pi or cY != Pi or cZ != Pj: continue
                    vj, v0j = V[(Pj, cX)], V[(cX, Pj)]
                    if dY == rot(s, S.vscale(H, S.vadd(vi, v0i))) and dZ == rot(s, S.vscale(H, S.vadd(vj, S.vneg(v0j)))):
                        out.append(("T5", X, Pi, Pj, s))
    return out

def run_L(orient):
    if orient == "Annals q":
        quads = {1: [2, 3, 4], 2: [3]}; ren = lambda n: n
    else:
        quads = {1: [2, 3, 4], 3: [2]}; ren = mren        # mirror genealogy: Q2 = (stored 3; stored 2)
    # Q1's stored (clockwise) cyclic order is (C4, stored 2, stored 3) in BOTH orientations: P2's inverse forest step
    # u21 = v(2,4), u32 = v(3,2), u13 = v(4,3) is written in stored labels and VAL'd against the real Def. 9.3
    # placements for both orientations (11.5 P2, 11.11(a) VAL --mirror); referee_17 7.2 derives the order from the
    # successor rule (l.847). A T5 reading must be on a consecutive (clockwise) pair of this order.
    cyc = (4, 2, 3)
    out = {}
    for nm, (face, src, claimed) in SRC.items():
        tri = tuple(ren(n) for n in src)
        rd = readings(tri, quads)
        if MUT == "L_parity": rd = [r[:4] + ((r[4] + 1) % 4,) for r in rd]
        ks = {(r[0], r[4]) for r in rd}
        ok = len(ks) == 1
        det = "readings %s" % [(r[0], r[1], r[2], r[3], "s=%d" % r[4]) for r in rd]
        if ok and next(iter(ks))[0] == "T5":
            # the T5 reading is on Annals (C2, C3), a consecutive (clockwise) pair of Q1
            pairs = {(r[2], r[3]) for r in rd}
            ok = len(pairs) == 1 and all(any(cyc[k] == pi and cyc[(k + 1) % 3] == pj for k in range(3)) for pi, pj in pairs)
            det += "; parent pair consecutive in Q1's stored clockwise order (4, 2, 3): %s" % ok
        check("(L) [%s] %-13s source %s is a T4/T5 instance with a unique (kind, s)" % (orient, nm, " ".join(tri)), ok, det)
        out[nm] = next(iter(ks)) if ok else None
    return out

print("\n(L) source instances (Annals q: P1/P2)")
LA = run_L("Annals q")
import annals_mirror_sym  # noqa: F401  (installs the mirror genealogy in S / P1 / P2, as L23's P1m/P2m)
print("\n(L) source instances (mirror q: P1m/P2m, mirror genealogy)")
LM = run_L("mirror q")

# ----------------------------------------------------------------------------------------------------------------
print("\n(C) composition: face of q -> (kind, s) -> successor face of G(Q)")
for oq, LL in (("Annals q", LA), ("mirror q", LM)):
    for oQ in TABLES:
        for nm, (face, src, claimed) in SRC.items():
            ks = LL[nm]
            got = LEVELQ.get((oQ,) + ks, set()) if ks else set()
            ok = got == {claimed}
            check("(C) [%s, %s] %-13s %s -> %s" % (oq, oQ, nm, ks, {T5P: "T5+", T5M: "T5-"}.get(claimed, claimed)), ok,
                  "table gives %s" % sorted(got))

n = len(RES); nf = RES.count(False)
print("\n# %d checks, %d FAIL" % (n, nf))
print("# RESULT", "PASS" if nf == 0 else "FAIL")
sys.exit(0 if nf == 0 else 1)
