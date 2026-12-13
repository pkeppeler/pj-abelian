"""R22 (referee_23 sec. 10): independent check of L21 c4z3's CEN clause, not importing it.
(a) Explicit enumeration over a, b in 1..N (a != b): canonical boxes of JC 2.41 (L1), T1+-'s layout = fcz3's E-blocks
    mapped about the block centre by the transpose (line in slot 2, i.e. a < b) or the quarter turn (slot 3, a > b)
    (L2/L3). At the centre (0,0): T1+ and T1- each own exactly a vertical pair of the four squares; each square lies in
    EXACTLY ONE E-block (no T1+-/T1- overlap ambiguity, which c4z3's encoding does not exclude); the two E-labels are
    different and form a same-sign pair {E1,E3} or {E2,E4}. Control: the wrong orientation must fail somewhere.
(b) z3, all a, b >= 1, a != b: the uniqueness strengthening (each centre square in exactly one E-block, the pair
    same-sign) and a non-vacuity gate (hypotheses SAT; the conclusion is not a tautology: SAT with the other
    orientation for the opposite-sign reading).
Usage: python3 r23_cen_check.py [N]"""
import sys, itertools
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
def boxes(a, b):
    n = a + b
    return {"T1+": ((-n, 0), (-a, n - a)), "T1-": ((0, n), (-b, n - b)), "T2+": ((0, a), (-n, a - n)),
            "T2-": ((-a, 0), (b, n)), "T3+": ((0, b), (a, n)), "T3-": ((-b, 0), (-n, b - n))}
def inb(bx, s): (x0, x1), (y0, y1) = bx; return x0 <= s[0] < x1 and y0 <= s[1] < y1
def E(q, q1, q2): return {"E1": ((0, q1), (0, q1)), "E2": ((q2, q), (q2, q)), "E3": ((q1, q), (0, q2)), "E4": ((0, q2), (q1, q))}
def labels(loc, q, q1, q2, rot):
    s = (loc[1], q - 1 - loc[0]) if rot else (loc[1], loc[0])     # inverse of quarter turn / transpose
    return [k for k, bx in E(q, q1, q2).items() if inb(bx, s)]
SAME = ({"E1", "E3"}, {"E2", "E4"})
cen = [(0, 0), (-1, 0), (-1, -1), (0, -1)]
bad = 0; ctl = 0; cases = 0
for a in range(1, N + 1):
    for b in range(1, N + 1):
        if a == b: continue
        B = boxes(a, b); n = a + b; q1, q2 = max(a, b), min(a, b)
        # tiling sanity: every centre square in exactly one block
        for s in cen:
            if sum(inb(bx, s) for bx in B.values()) != 1: bad += 1
        for T in ("T1+", "T1-"):
            own = [s for s in cen if inb(B[T], s)]
            if len(own) != 2 or own[0][0] != own[1][0]: bad += 1; continue
            (x0, _), (y0, _) = B[T]; loc = [(s[0] - x0, s[1] - y0) for s in own]
            for rot, want in ((a > b, True), (not (a > b), False)):
                L = [labels(l, n, q1, q2, rot) for l in loc]
                ok = all(len(l) == 1 for l in L) and L[0][0] != L[1][0] and {L[0][0], L[1][0]} in SAME
                if want: cases += 1; bad += not ok
                else: ctl += not ok
print("(a) explicit, a, b <= %d: %d (circle, T1+-) cases; failures %d; wrong-orientation control fails in %d (must be > 0)" % (N, cases, bad, ctl))
ok_a = bad == 0 and ctl > 0
import z3
a, b = z3.Ints("a b"); n = a + b; q1 = z3.If(a > b, a, b); q2 = z3.If(a > b, b, a)
BASE = [a >= 1, b >= 1, a != b]
def zin(bx, s): (x0, x1), (y0, y1) = bx; return z3.And(s[0] >= x0, s[0] < x1, s[1] >= y0, s[1] < y1)
def zlab(loc, rot):
    s = (loc[1], z3.If(rot, n - 1 - loc[0], loc[0]))
    return {k: zin(bx, s) for k, bx in E(n, q1, q2).items()}
def exactly_one(m): return z3.Or(*[z3.And(m[k], *[z3.Not(m[j]) for j in m if j != k]) for k in m])
ok_b = True
for T, corner, pair in (("T1+", (-n, -a), [(-1, 0), (-1, -1)]), ("T1-", (0, -b), [(0, 0), (0, -1)])):
    loc = [(s[0] - corner[0], s[1] - corner[1]) for s in pair]
    for rotv in (True, False):
        cond = (a > b) if rotv else (a < b)
        m0, m1 = zlab(loc[0], rotv), zlab(loc[1], rotv)
        same = z3.Or(*[z3.And(m0[p], m1[r]) for p, r in (("E1", "E3"), ("E3", "E1"), ("E2", "E4"), ("E4", "E2"))])
        concl = z3.And(exactly_one(m0), exactly_one(m1), same)
        s = z3.Solver(); s.add(*BASE, cond, z3.Not(concl)); r = s.check()
        g = z3.Solver(); g.add(*BASE, cond); rg = g.check()                       # gate: hypotheses satisfiable
        w0, w1 = zlab(loc[0], not rotv), zlab(loc[1], not rotv)                    # control: wrong orientation
        wsame = z3.Or(*[z3.And(w0[p], w1[r]) for p, r in (("E1", "E3"), ("E3", "E1"), ("E2", "E4"), ("E4", "E2"))])
        c = z3.Solver(); c.add(*BASE, cond, z3.Not(z3.And(exactly_one(w0), exactly_one(w1), wsame))); rc = c.check()
        good = r == z3.unsat and rg == z3.sat and rc == z3.sat; ok_b &= good
        print("(b) %s, %s: strengthened CEN %s; gate %s; wrong-orientation control %s -> %s" % (T, "a>b (quarter turn)" if rotv else "a<b (transpose)", r, rg, rc, "OK" if good else "FAIL"))
print("RESULT", "PASS" if ok_a and ok_b else "FAIL")
sys.exit(0 if ok_a and ok_b else 1)
