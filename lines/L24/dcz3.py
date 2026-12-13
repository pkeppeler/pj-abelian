r"""L24: Diamond continuation (z3 for DC1, DC2, the nesting step and one-owner => not a tip, all k >= 2, Annals' sec. 4
frame). Status (R25, referee_26): proved GIVEN the cited Diamond piece model (Annals Lemma 4.5/4.6; LAP 8.5's
G_{D_lo} = g_{k-1}, G_{D_hi} = g_{k-1}(. - (0,2)) + affine) and the FD-ID + rho/shift transfer of LAP 8.5 ([cited] +
[cert]). The conclusion is the SPLIT only; it does not give the (EF-4) partners at the split (those: LAP 14.9).
R25 fixes in this version: G1 non-vacuity gate (exit 1 if DC1's hypothesis is vacuous); the DC2 pole two-square check
is printed; F2 one-owner => not a tip (tips split between two different unit pieces, R25 G2); G3 no unit piece at a
pole; F4 the real in-frame nesting (z3 for k >= 3, explicit sets for k = 2..60, after R25 G4/G6) replacing the old
tautological query; F5 L_1 COMPUTED from the Ford p/q = 1/2 lattice (fordse.parents) with the frame pinned by R25's G5
(Diamond g_1 = Ford(1/2) odometer translated by (1,0) up to affine terms; the 90-degree rotation is not), and the
literal L1 below must equal it.
DC1  The boundary vertices of T_k at which T_k owns exactly two squares are exactly the tips (k, k), (-k, k) and the
     two poles (0, 0), (0, 2k).
DC2  At the pole (0, 0) both squares are in D_lo = T_{k-1} and not in D_hi; at (0, 2k) both are in D_hi = T_{k-1} + (0,2)
     and not in D_lo. The pole (0,0) of T_k is the pole (0,0) of T_{k-1}, and (0, 2k) is the pole (0, 2(k-1)) of
     T_{k-1} + (0, 2). So a pole descends through nested diamonds as a pole, and never splits (it is not a tip).
DC3  At k = 1, T_1 is the c = 4 Ford tile (squares (-1,0), (0,0), (-1,1), (0,1)). Its poles (0,0) and (0,2) are
     two-tile points of its world (L_1 = <(0,-2), (2,1)>): both outside squares lie in T_1 -+ (0, 2). Its other two
     side midpoints (-1,1), (1,1) are triple points. By fordiface.py (c = 4 case: the opposite-sign ends are triple
     points), the poles are its SAME-SIGN seam ends.
Consequence: a Diamond piece owning both of A's squares at a non-tip two-square boundary vertex x has x at a pole, and
the tower descends through Diamond pieces to a c = 4 Ford piece, splitting there at a same-sign seam end.
Non-vacuity: the poles are two-square vertices for every k (checked in DC2); swapping D_lo/D_hi in DC2 is sat; at
k = 1 the side midpoints (-1,1), (1,1) are triple points, so DC3 distinguishes.
Usage: python3 dcz3.py"""
import z3
import diamondz3 as Z
ok = True
k = z3.Int("k"); x1, x2 = z3.Ints("x1 x2"); x = (x1, x2)
sq = Z.around(x)
nT = z3.Sum(*[z3.If(Z.sqT(k, s), 1, 0) for s in sq])
ends = z3.Or(z3.And(x1 == k, x2 == k), z3.And(x1 == -k, x2 == k), z3.And(x1 == 0, x2 == 0), z3.And(x1 == 0, x2 == 2 * k))
def check(cons, want, what):
    s = z3.Solver(); s.add(*cons); r = s.check(); good = r == want
    print("  %-78s %s %s" % (what, r, "OK" if good else "FAIL")); return good
ok &= check([k >= 2, nT == 2, z3.Not(ends)], z3.unsat, "DC1 two-square boundary vertices are only tips and poles")
for (px, py, want_own, other) in ((0, 0, "Dlo", "Dhi"), (0, None, "Dhi", "Dlo")):
    pt = (0, 0) if py == 0 else (0, 2 * k)
    s4 = Z.around(pt); inside = [s_ for s_ in s4]
    T2 = [z3.And(Z.sqT(k, s_)) for s_ in s4]
    # the two T-squares at the pole are in the owner piece and not in the other piece
    bad = z3.Or(*[z3.And(T2[j], z3.Or(z3.Not(Z.piece_has(k, want_own, s4[j])), Z.piece_has(k, other, s4[j]))) for j in range(4)])
    ok &= check([k >= 2, bad], z3.unsat, "DC2 pole %s: both squares in %s only" % (str(pt), want_own))
    ok &= check([k >= 2, z3.Sum(*[z3.If(t, 1, 0) for t in T2]) != 2], z3.unsat, "DC2 pole %s is a two-square vertex for all k >= 2" % (pt,))
    # mutant: swapped owner
    badm = z3.Or(*[z3.And(T2[j], z3.Or(z3.Not(Z.piece_has(k, other, s4[j])), Z.piece_has(k, want_own, s4[j]))) for j in range(4)])
    ok &= check([k >= 2, badm], z3.sat, "  mutant: owner swapped to %s at pole %s" % (other, str(pt)))
# G1 (R25): non-vacuity of DC1, and the four ends are two-square vertices for all k >= 2
ok &= check([k >= 2, nT == 2], z3.sat, "G1 DC1 hypothesis (k >= 2, exactly two T_k squares at x) satisfiable")
def nTp(kk, p, sh=(0, 0)): return z3.Sum(*[z3.If(Z.sqT(kk, (q[0] - sh[0], q[1] - sh[1])), 1, 0) for q in Z.around(p)])
for nm, p in (("tip (k,k)", (k, k)), ("tip (-k,k)", (-k, k)), ("pole (0,0)", (0, 0)), ("pole (0,2k)", (0, 2 * k))):
    ok &= check([k >= 2, nTp(k, p) != 2], z3.unsat, "G1 %s is a two-square vertex for all k >= 2" % nm)
# F2 (R25 G2): one-owner => not a tip: at each tip the two T-squares lie in two DIFFERENT pieces (units), each owned
for p in ((k, k), (-k, k)):
    sq_ = Z.around(p)
    both = [z3.And(Z.sqT(k, sq_[i]), Z.sqT(k, sq_[j]), Z.piece_has(k, P, sq_[i]), Z.piece_has(k, P, sq_[j]))
            for P in Z.PIECES for i in range(4) for j in range(i + 1, 4)]
    ok &= check([k >= 2, z3.Or(*both)], z3.unsat, "F2 tip %s: no piece holds both T-squares (one-owner => not a tip)" % (p,))
    ok &= check([k >= 2, z3.Or(*[z3.And(Z.sqT(k, q), z3.Not(z3.Or(*[Z.piece_has(k, P, q) for P in Z.PIECES]))) for q in sq_])],
                z3.unsat, "F2 tip %s: every T-square has an owner" % (p,))
# G3 (R25): no unit piece holds a square at a pole
for p in ((0, 0), (0, 2 * k)):
    ok &= check([k >= 2, z3.Or(*[Z.piece_has(k, U, q) for U in Z.PIECES[2:] for q in Z.around(p)])], z3.unsat,
                "G3 pole %s: no unit piece holds a square there" % (p,))
# F4 (R25 G4): the real nesting, in the sec. 4 frame, k >= 3: the pole of T_k is a two-square, non-tip POLE of the
# owning diamond piece (D_lo = T_{k-1}, D_hi = T_{k-1} + (0,2)). The frame of D_lo's own hierarchy (no rotation) is the
# cited input LAP 8.5 G_{D_lo} = g_{k-1} + FD-ID.
for p, sh in (((0, 0), (0, 0)), ((0, 2 * k), (0, 2))):
    ok &= check([k >= 3, nTp(k - 1, p, sh) != 2], z3.unsat, "F4 k>=3: %s has exactly two squares of T_{k-1}+%s" % (p, sh))
    tipc = z3.Or(z3.And(p[0] - sh[0] == k - 1, p[1] - sh[1] == k - 1), z3.And(p[0] - sh[0] == -(k - 1), p[1] - sh[1] == k - 1))
    ok &= check([k >= 3, tipc], z3.unsat, "F4 k>=3: %s is not a tip of T_{k-1}+%s" % (p, sh))
    polec = z3.Or(z3.And(p[0] - sh[0] == 0, p[1] - sh[1] == 0), z3.And(p[0] - sh[0] == 0, p[1] - sh[1] == 2 * (k - 1)))
    ok &= check([k >= 3, z3.Not(polec)], z3.unsat, "F4 k>=3: %s is a pole of T_{k-1}+%s" % (p, sh))
ok &= check([k >= 3, nTp(k - 1, (0, 2 * k), (0, 1)) != 2], z3.sat, "  F4 mutant: D_hi misplaced by (0,1) -> counterexample")
# F4 explicit, k = 2..60 (after R25 G6): from each pole follow the unique owning diamond piece down to T_1
import diamondsg as DS
def sqs(kk, sh=(0, 0)): return {(a + sh[0], b + sh[1]) for (a, b) in DS.sqset(kk)}
nchain = 0; expl_ok = True
for K in range(2, 61):
    for pole in ((0, 0), (0, 2 * K)):
        kk, sh = K, (0, 0)
        while True:
            T = sqs(kk, sh); mine = [q for q in Z.around(pole) if q in T]
            if len(mine) != 2 or pole not in ((sh[0], sh[1]), (sh[0], sh[1] + 2 * kk)): expl_ok = False; break
            if kk == 1: break
            P = [("Dlo", sqs(kk - 1, sh)), ("Dhi", sqs(kk - 1, (sh[0], sh[1] + 2)))] + \
                [("U", {(c[0] + sh[0], c[1] + sh[1])}) for c in ((kk - 1, kk), (kk - 1, kk - 1), (-kk, kk), (-kk, kk - 1))]
            own = [n for (n, S_) in P if mine[0] in S_ and mine[1] in S_]
            if len(own) != 1 or own[0] == "U": expl_ok = False; break
            if own[0] == "Dhi": sh = (sh[0], sh[1] + 2)
            kk -= 1
        nchain += 1
print("  %-78s %s" % ("F4 explicit k = 2..60: %d pole descents, every level one diamond owner, end at a pole of T_1" % nchain, "OK" if expl_ok else "FAIL"))
ok &= expl_ok
# DC3 at k = 1
T1 = {(-1, 0), (0, 0), (-1, 1), (0, 1)}
L1 = [(0, -2), (0, 2), (2, 1), (-2, -1), (-2, 1), (2, -1)]
# F5: compute L_1 from the Ford p/q = 1/2 lattice (Lemma 4.1 rules: (0,-q), (q,q1), (-q,q2)) and pin the frame (R25 G5)
import fordse as FS
(p1_, q1_), (p2_, q2_) = FS.parents(1, 2)
base_ = [(0, -2), (2, q1_), (-2, q2_)]
L1c = sorted(set(base_ + [(-a, -b) for (a, b) in base_]))
pts_ = []
rot_ = lambda p: (-(p[1] - 1), p[0] + 1)
for a_ in range(-3, 4):
    for b_ in range(-2, 5):
        try:
            DS.g(1, (a_, b_)); FS.g_near(1, 2, (a_ + 1, b_)); FS.g_near(1, 2, (rot_((a_, b_))[0] + 1, rot_((a_, b_))[1])); pts_.append((a_, b_))
        except RuntimeError:
            pass
def affeq(f, h):
    d = {p: f(p) - h(p) for p in pts_}
    a = d[(1, 0)] - d[(0, 0)]; b = d[(0, 1)] - d[(0, 0)]; c = d[(0, 0)]
    return all(d[p] == a * p[0] + b * p[1] + c for p in pts_)
fr1 = affeq(lambda p: DS.g(1, p)[0], lambda p: FS.g_near(1, 2, (p[0] + 1, p[1])))
fr2 = affeq(lambda p: DS.g(1, p)[0], lambda p: FS.g_near(1, 2, (rot_(p)[0] + 1, rot_(p)[1])))
f5 = fr1 and not fr2 and L1c == sorted(L1)
print("  %-78s %s" % ("F5 frame: Diamond g_1 = Ford(1/2) at +(1,0) up to affine (%s), 90-deg rotation not (%s); L1 computed = L1 used (%s), %d pts"
                      % (fr1, not fr2, L1c == sorted(L1), len(pts_)), "OK" if f5 else "FAIL"))
ok &= f5
def owners(s): return [lam for lam in L1 if (s[0] - lam[0], s[1] - lam[1]) in T1]
for p, outs in (((0, 0), [(-1, -1), (0, -1)]), ((0, 2), [(-1, 2), (0, 2)]), ((-1, 1), [(-2, 0), (-2, 1)]), ((1, 1), [(1, 0), (1, 1)])):
    o = [tuple(owners(s)) for s in outs]
    two = len(set(o)) == 1 and len(o[0]) == 1
    want = p in ((0, 0), (0, 2))
    print("  DC3 T_1 side midpoint %s: outside squares in translates %s -> %s" % (p, o, "two-tile" if two else "triple"))
    ok &= two == want
print("RESULT", "PASS" if ok else "FAIL")
import sys as _sys
_sys.exit(0 if ok else 1)
