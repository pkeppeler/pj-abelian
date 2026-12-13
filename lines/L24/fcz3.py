r"""L24: Ford continuation, machine-proved (z3, all q1, q2 >= 1, Annals' sec. 4 frame, Lemma 4.1 layout).
F = [0,q]^2 with blocks E1 = [0,q1]^2 (C1), E2 = [q2,q]^2 (C1), E3 = [q1,q] x [0,q2] (C2), E4 = [0,q2] x [q1,q] (C2);
each block is its parent's Ford tile placed by a TRANSLATION, so in the same orientation as F. The LINE-FACING sides of
F are the bottom (y = 0) and top (y = q): their outside squares lie in F -+ v30 = F -+ (0, q), the world translate
along the line (fordiface.py).
FC1 (bottom) For every non-corner vertex x = (t, 0), 1 <= t <= q-1: if t = q1, x is the same-sign seam end E1|E3;
    otherwise both of F's squares at x lie in ONE block (E1 if t < q1, E3 if t > q1), and x is a non-corner vertex of
    that block's bottom side, which is again its line-facing side.
FC2 (top) For x = (t, q): t = q2 is the same-sign seam end E4|E2; otherwise one block (E4 if t < q2, E2 if t > q2)
    owns both squares, and x is a non-corner vertex of its top side.
FC3 The outside squares at every bottom/top non-corner vertex lie in F -+ (0, q) (two-tile along the line).
Consequence (induction on q): a tower that owns both squares at a non-corner vertex of a line-facing side of a Ford
piece ends in a same-sign Ford split (the blocks keep the line-facing side; q decreases; a q = 1 block has no non-corner
side vertex, so the split happens before).
Non-vacuity: the left side (x = 0) at t = q1 is an OPPOSITE-sign end (E1|E4), so FC1's claim fails there (sat).
Usage: python3 fcz3.py"""
import z3
q1, q2, t = z3.Ints("q1 q2 t"); q = q1 + q2
def blk(name, s):
    x, y = s
    return {"E1": z3.And(x >= 0, x < q1, y >= 0, y < q1), "E2": z3.And(x >= q2, x < q, y >= q2, y < q),
            "E3": z3.And(x >= q1, x < q, y >= 0, y < q2), "E4": z3.And(x >= 0, x < q2, y >= q1, y < q)}[name]
BOX = {"E1": (0, q1, 0, q1), "E2": (q2, q, q2, q), "E3": (q1, q, 0, q2), "E4": (0, q2, q1, q)}
def check(cons, want, what):
    s = z3.Solver(); s.add(*cons); r = s.check(); good = r == want
    print("  %-84s %s %s" % (what, r, "OK" if good else "FAIL")); return good
ok = True
base = [q1 >= 1, q2 >= 1, t >= 1, t <= q - 1]
for side, y, seam, lo, hi in (("bottom", 0, q1, "E1", "E3"), ("top", q, q2, "E4", "E2")):
    ins = [(t - 1, 0), (t, 0)] if y == 0 else [(t - 1, q - 1), (t, q - 1)]
    for cond, B in ((t < seam, lo), (t > seam, hi)):
        own = z3.And(*[blk(B, s) for s in ins])
        x0, x1_, y0, y1 = BOX[B]
        noncorner_side = z3.And(t > x0, t < x1_, (y0 == 0) if y == 0 else (y1 == q))
        ok &= check(base + [cond, z3.Not(z3.And(own, noncorner_side))], z3.unsat,
                    "FC %s, %s: both squares in %s, x a non-corner vertex of %s's %s side" % (side, "t<seam" if B == lo else "t>seam", B, B, side))
    # at the seam the two squares are in the two named blocks (the same-sign end)
    sq_l, sq_r = ins
    ok &= check(base + [t == seam, z3.Not(z3.And(blk(lo, sq_l), blk(hi, sq_r)))], z3.unsat, "FC %s seam end t = %s: %s | %s" % (side, "q1" if y == 0 else "q2", lo, hi))
    # outside squares in F -+ (0, q)
    outs = [(t - 1, -1), (t, -1)] if y == 0 else [(t - 1, q), (t, q)]
    sh = q if y == 0 else -q
    inF = lambda s: z3.And(s[0] >= 0, s[0] < q, s[1] + sh >= 0, s[1] + sh < q)
    ok &= check(base + [z3.Not(z3.And(*[inF(s) for s in outs]))], z3.unsat, "FC3 %s: outside squares in F %s (0, q)" % (side, "-" if y == 0 else "+"))
# non-vacuity: left side at t = q1 is E1|E4 (opposite sign): the 'one block owns both' claim fails there
ins = [(0, q1 - 1), (0, q1)]
ok &= check([q1 >= 1, q2 >= 1, z3.Or(z3.And(blk("E1", ins[0]), blk("E1", ins[1])), z3.And(blk("E4", ins[0]), blk("E4", ins[1])))], z3.unsat,
            "non-vacuity: left side at y = q1 is a split (E1 | E4), not one block")
print("RESULT", "PASS" if ok else "FAIL")
