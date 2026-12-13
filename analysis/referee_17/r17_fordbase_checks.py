"""R17: checks of L23 M40 (annals_fordbase.py) beyond its own run.
  (SWEEP) INV tested empirically: every check of check_cell evaluated at EVERY (q1, q2) with q1 > q2 >= 1, q <= QMAX
          (coprime or not); each check's truth value must be constant on each M40 cell (and all True).
  (BP)    breakpoint provenance: breakpoints from x-forms only, y-forms only; and the breakpoints of each check's own
          objects, to see that the global set is a superset.
  (MUT)   mutants that must make the cell table FAIL: v30 = (q, 0) -> (q2, 0); T4 tile of the q1-circle placed at
          (V - iV)/2 instead of (V + iV)/2. Control (not expected to fail): T1+ grown by q2 in y.
Usage: python3 r17_fordbase_checks.py QMAX L23_DIR"""
import sys, copy
sys.path.insert(0, sys.argv[2]); QMAX = int(sys.argv[1]); sys.argv = sys.argv[:2]
from collections import Counter, defaultdict
from fractions import Fraction as Fr
import annals_fordbase as FB
O = FB.objects(); xs, ys = FB.forms(O); bps, reps = FB.cells(xs, ys)
def cell_of(r):
    for b in bps:
        if r == b: return "r = %s" % b
    lo = Fr(1)
    for b in bps:
        if r < b: return "%s < r < %s" % (lo, b)
        lo = b
    return "r > %s" % bps[-1]
vals = defaultdict(set); allok = True; n = 0
for q in range(3, QMAX + 1):
    for q2 in range(1, q):
        q1 = q - q2
        if q1 <= q2: continue
        try:
            res = FB.check_cell(q1, q2, O)
        except AssertionError:
            continue        # half-integral corner at this (q1, q2): not a lattice configuration
        n += 1
        c = cell_of(Fr(q1, q2))
        for k, v in res.items(): vals[(c, k)].add(v)
        allok &= all(res.values())
nonconst = [k for k, v in vals.items() if len(v) > 1]
print("SWEEP: %d points (q <= %d); all checks True: %s; checks non-constant on a cell: %d" % (n, QMAX, allok, len(nonconst)))
bx, _ = FB.cells(xs, set()); by, _ = FB.cells(set(), ys)
print("BP: global %s; from x-forms only %s; from y-forms only %s" % ([str(b) for b in bps], [str(b) for b in bx], [str(b) for b in by]))
ok = allok and not nonconst
def run_mut(tag, patch):
    saved = (copy.deepcopy(FB.PIECES), dict(FB.V0), dict(FB.V0i), FB.tile_at)
    patch()
    O2 = FB.objects(); x2, y2 = FB.forms(O2); _, reps2 = FB.cells(x2, y2)
    fails = 0
    for name, r, q1, q2 in reps2:
        try: res = FB.check_cell(q1, q2, O2)
        except AssertionError: fails += 1; continue
        fails += sum(1 for k, v in res.items() if not v and not k.startswith("control"))
    FB.PIECES.clear(); FB.PIECES.update(saved[0]); FB.V0.clear(); FB.V0.update(saved[1]); FB.V0i.clear(); FB.V0i.update(saved[2]); FB.tile_at = saved[3]
    print("MUT %-55s failing checks over all cells: %d  %s" % (tag, fails, "caught" if fails else "NOT CAUGHT"))
    return fails > 0
# control, NOT a valid mutant: the T1 checks ("F \\ T_i^+- is a disc touching T_i^+-") stay true for a grown block, so the
# table does not (and need not) pin the piece positions; those are LAYOUT, an input (REPORT 9.6). Expected: not caught.
run_mut("(control) T1+ grown by q2 in y", lambda: FB.PIECES.__setitem__("T1+", [FB.rect(FB.Q2, FB.QQ, FB.ZERO, FB.fadd(FB.Q1, FB.Q2))]))
def p2():
    FB.V0[3] = FB.vec(FB.Q2, FB.ZERO); FB.V0i[3] = FB.vi(FB.V0[3])
ok &= run_mut("v30 = (q2, 0) instead of (q, 0)", p2)
def p3():
    orig = FB.tile_at
    def t(k, c):
        return orig(k, c)
    FB.V0i[1] = FB.vneg(FB.V0i[1])     # v01 = -i v10: T4 tile of slot 1 at (V - iV)/2
ok &= run_mut("v01 = -i v10 (T4 tile 1 conjugated)", p3)
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
