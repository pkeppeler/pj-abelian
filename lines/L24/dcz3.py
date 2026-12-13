r"""L24: Diamond continuation, machine-proved (z3, all k >= 2, Annals' sec. 4 frame).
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
    s_ = z3.Solver(); s_.add(k >= 2, z3.Sum(*[z3.If(t, 1, 0) for t in T2]) != 2)
    ok &= s_.check() == z3.unsat
    # mutant: swapped owner
    badm = z3.Or(*[z3.And(T2[j], z3.Or(z3.Not(Z.piece_has(k, other, s4[j])), Z.piece_has(k, want_own, s4[j]))) for j in range(4)])
    ok &= check([k >= 2, badm], z3.sat, "  mutant: owner swapped to %s at pole %s" % (other, str(pt)))
# DC2 nesting: pole of T_k equals pole of the nested T_{k-1} placement (pure arithmetic)
ok &= check([k >= 2, z3.Not(2 * (k - 1) + 2 == 2 * k)], z3.unsat, "DC2 (0,2k) = (0, 2(k-1)) + (0,2)")
# DC3 at k = 1
T1 = {(-1, 0), (0, 0), (-1, 1), (0, 1)}
L1 = [(0, -2), (0, 2), (2, 1), (-2, -1), (-2, 1), (2, -1)]
def owners(s): return [lam for lam in L1 if (s[0] - lam[0], s[1] - lam[1]) in T1]
for p, outs in (((0, 0), [(-1, -1), (0, -1)]), ((0, 2), [(-1, 2), (0, 2)]), ((-1, 1), [(-2, 0), (-2, 1)]), ((1, 1), [(1, 0), (1, 1)])):
    o = [tuple(owners(s)) for s in outs]
    two = len(set(o)) == 1 and len(o[0]) == 1
    want = p in ((0, 0), (0, 2))
    print("  DC3 T_1 side midpoint %s: outside squares in translates %s -> %s" % (p, o, "two-tile" if two else "triple"))
    ok &= two == want
print("RESULT", "PASS" if ok else "FAIL")
