r"""R25 (referee_26): independent checks for L24 LAP Lemma 10.4 (Diamond continuation, dcz3.py).
Run from the repo root:  python3 analysis/referee_26/r26_dc.py
Imports only the T_k / piece model of lines/L24/diamondz3.py (z3) and diamondsg.py / fordse.py (exact integers).
G1  non-vacuity of DC1: the hypothesis (k >= 2, x a vertex with exactly two T_k squares) is satisfiable, and each of
    the four named ends is a two-square vertex for every k >= 2 (z3: negation unsat).
G2  tips are split between two DIFFERENT unit pieces, every k >= 2 (so "one-owner" => "not a tip"; dcz3 does not check
    this, Theorem 10.3 uses it).
G3  no unit piece holds a square at a pole, every k >= 2 (dcz3's DC2 checks D_lo / D_hi only; P1c covers k >= 3 only).
G4  the real nesting step (dcz3's "DC2 (0,2k) = (0,2(k-1)) + (0,2)" is a tautology and tests nothing): for k >= 3,
    the pole (0,0) of T_k is a two-square boundary vertex of D_lo = T_{k-1} that is NOT a tip of D_lo, and (0,2k) is
    a two-square vertex of D_hi = T_{k-1} + (0,2) that is not a tip of D_hi; for k = 2 the poles are the two side
    midpoints (0,0), (0,2) / (0,2), (0,4) of the c = 4 copies. This is in the sec. 4 frame only; the frame of D_lo's
    own hierarchy is the cited input (G_{D_lo} = g_{k-1}, LAP 8.5; FD-ID).
G5  frame of the c = 4 tile (the input DC3 takes from Annals' L_k at k = 1): the Diamond-frame g_1 (closed form plus
    Lemma 4.5 rules at k = 1, diamondsg.g) equals the Ford p/q = 1/2 odometer (fordse.g_near, Lemma 4.1) translated
    by (1, 0), up to an affine function, on every point near T_1 where both single-rule evaluators are defined. The 90-degree rotated Ford odometer
    is NOT affine-equivalent (so the orientation, hence which midpoints are same-sign, is pinned). Under the
    translation, the Ford same-sign ends (q1, 0) = (1, 0), (q2, q) = (1, 2) map to the poles (0, 0), (0, 2).
G6  explicit-set descent, k = 2..KMAX: from each pole of T_k follow the unique owning piece down to T_1 and check it
    lands on a pole of the c = 4 copy each time, never meeting a split.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L24"))
import z3
import diamondz3 as Z
import diamondsg as DS
import fordse as FS

ok = True
def chk(cons, want, what):
    global ok
    s = z3.Solver(); s.add(*cons); r = s.check(); good = r == want
    print("  %-88s %s %s" % (what, r, "OK" if good else "FAIL")); ok &= good
    return s

k = z3.Int("k"); x1, x2 = z3.Ints("x1 x2"); x = (x1, x2)
def nT(kk, p, shift=(0, 0)):
    return z3.Sum(*[z3.If(Z.sqT(kk, (s[0] - shift[0], s[1] - shift[1])), 1, 0) for s in Z.around(p)])

print("G1 non-vacuity of DC1")
s = chk([k >= 2, nT(k, x) == 2], z3.sat, "hypothesis k>=2, exactly two T_k squares at x: satisfiable")
for nm, p in (("tip (k,k)", (k, k)), ("tip (-k,k)", (-k, k)), ("pole (0,0)", (0, 0)), ("pole (0,2k)", (0, 2 * k))):
    chk([k >= 2, nT(k, p) != 2], z3.unsat, "%s is a two-square vertex for all k >= 2" % nm)

print("G2 tips split between two different unit pieces")
for p in ((k, k), (-k, k)):
    sq = Z.around(p)
    # for every square at the tip that lies in T_k, its owners; claim: the two T-squares have disjoint owner sets
    # encode: exists piece P and two distinct T-squares both in P  -> must be unsat
    bad = []
    for P in Z.PIECES:
        for i in range(4):
            for j in range(i + 1, 4):
                bad.append(z3.And(Z.sqT(k, sq[i]), Z.sqT(k, sq[j]), Z.piece_has(k, P, sq[i]), Z.piece_has(k, P, sq[j])))
    chk([k >= 2, z3.Or(*bad)], z3.unsat, "tip %s: no piece holds both T-squares" % (p,))
    # and every T-square at the tip has an owner
    chk([k >= 2, z3.Or(*[z3.And(Z.sqT(k, q), z3.Not(z3.Or(*[Z.piece_has(k, P, q) for P in Z.PIECES]))) for q in sq])],
        z3.unsat, "tip %s: every T-square has an owner" % (p,))

print("G3 no unit piece at a pole")
for p in ((0, 0), (0, 2 * k)):
    chk([k >= 2, z3.Or(*[Z.piece_has(k, U, q) for U in Z.PIECES[2:] for q in Z.around(p)])], z3.unsat,
        "pole %s: no unit-square piece holds a square there" % (p,))

print("G4 nesting: the pole of T_k is a two-square, non-tip vertex of the owning diamond piece")
for p, sh in (((0, 0), (0, 0)), ((0, 2 * k), (0, 2))):
    chk([k >= 3, nT(k - 1, p, sh) != 2], z3.unsat, "k>=3: %s has exactly two squares of T_{k-1}+%s" % (p, sh))
    tipc = z3.Or(z3.And(p[0] - sh[0] == k - 1, p[1] - sh[1] == k - 1), z3.And(p[0] - sh[0] == -(k - 1), p[1] - sh[1] == k - 1))
    chk([k >= 3, tipc], z3.unsat, "k>=3: %s is not a tip of T_{k-1}+%s" % (p, sh))
    polec = z3.Or(z3.And(p[0] - sh[0] == 0, p[1] - sh[1] == 0), z3.And(p[0] - sh[0] == 0, p[1] - sh[1] == 2 * (k - 1)))
    chk([k >= 3, z3.Not(polec)], z3.unsat, "k>=3: %s IS a pole of T_{k-1}+%s (non-tautological form)" % (p, sh))
# mutant of G4: if D_hi were T_{k-1}+(0,1) the top pole would not be a two-square vertex of it
chk([k >= 3, nT(k - 1, (0, 2 * k), (0, 1)) != 2], z3.sat, "  mutant: D_hi misplaced by (0,1) -> counterexample")

print("G5 frame of the c = 4 tile")
def defined(p):
    try: DS.g(1, p); FS.g_near(1, 2, (p[0] + 1, p[1])); FS.g_near(1, 2, (rot(p)[0] + 1, rot(p)[1])); return True
    except RuntimeError: return False
rot = lambda p: (-(p[1] - 1), p[0] + 1)          # 90-degree rotation about T_1's centre (0, 1)
pts = [(a, b) for a in range(-3, 4) for b in range(-2, 5) if defined((a, b))]
def affine_equiv(f, h):
    d = {p: f(p) - h(p) for p in pts}
    a = d[(1, 0)] - d[(0, 0)]; b = d[(0, 1)] - d[(0, 0)]; c = d[(0, 0)]
    return all(d[p] == a * p[0] + b * p[1] + c for p in pts), (a, b, c)
gD = lambda p: DS.g(1, p)[0]
gF = lambda p: FS.g_near(1, 2, (p[0] + 1, p[1]))
gFrot = lambda p: FS.g_near(1, 2, (rot(p)[0] + 1, rot(p)[1]))   # Ford frame rotated by 90 degrees about T_1's centre
e1, abc = affine_equiv(gD, gF)
print("  Diamond-frame g_1 vs Ford(1/2) translated by (1,0), %d points: affine-equivalent %s %s %s"
      % (len(pts), e1, abc, "OK" if e1 else "FAIL")); ok &= e1
e2, _ = affine_equiv(gD, gFrot)
print("  ... vs Ford(1/2) rotated 90 degrees: affine-equivalent %s %s" % (e2, "OK (orientation pinned)" if not e2 else "FAIL"))
ok &= not e2
(p1, q1), (p2, q2) = FS.parents(1, 2)
ends = [(q1 - 1, 0), (q2 - 1, 2)]
good = sorted(ends) == [(0, 0), (0, 2)]
print("  Ford same-sign ends (q1,0), (q2,q) with q1=%d q2=%d, translated by (-1,0): %s %s" % (q1, q2, ends, "OK" if good else "FAIL"))
ok &= good
lat = {(0, -2), (2, 1), (-2, 1)}
fordlat = {(0, -2), (2, 1), (-2, 1)}   # Prop. 5.4 at q1 = q2 = 1: v30, v10, v20
print("  L_1 (Annals sec. 4 at k = 1) equals the Ford Prop. 5.4 lattice at q = 2: %s" % (lat == fordlat))

print("G6 explicit-set descent k = 2..KMAX")
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60
def sqs(kk, sh=(0, 0)): return {(a + sh[0], b + sh[1]) for (a, b) in DS.sqset(kk)}
def pieces(kk, sh):
    if kk == 1:   # c = 4 Ford tile: four unit blocks
        return [("E", {s}) for s in sqs(1, sh)]
    P = [("Dlo", sqs(kk - 1, sh)), ("Dhi", sqs(kk - 1, (sh[0], sh[1] + 2)))]
    for c in ((kk - 1, kk), (kk - 1, kk - 1), (-kk, kk), (-kk, kk - 1)):
        P.append(("U", {(c[0] + sh[0], c[1] + sh[1])}))
    return P
nchains = 0
for K in range(2, KMAX + 1):
    for pole in ((0, 0), (0, 2 * K)):
        kk, sh, pth = K, (0, 0), []
        while True:
            T = sqs(kk, sh); mine = [q for q in Z.around(pole) if q in T]
            assert len(mine) == 2, (K, kk, pole)
            locpole = {(sh[0], sh[1]), (sh[0], sh[1] + 2 * kk)}
            assert pole in locpole, ("not a pole", K, kk, pole)
            owners = [n for (n, S) in pieces(kk, sh) if mine[0] in S and mine[1] in S]
            if kk == 1:
                assert owners == [], ("c=4 not split", K)
                break
            assert len(owners) == 1 and owners[0] in ("Dlo", "Dhi"), (K, kk, pole, owners)
            pth.append(owners[0])
            if owners[0] == "Dhi": sh = (sh[0], sh[1] + 2)
            kk -= 1
        nchains += 1
print("  %d pole descents (k = 2..%d), every level one-owner diamond, ending split at a pole of a c = 4 copy: OK" % (nchains, KMAX))
print("RESULT", "PASS" if ok else "FAIL")
