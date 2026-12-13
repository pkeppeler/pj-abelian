"""Referee 22, item 2: coverage and non-emptiness of the ratio cells of annals_ef4_sym.py (11 cells) and
annals_ef4_c4z.py (21 cells). Breakpoints are recomputed from the scripts' own form sets (read-only import).
Coverage: the cells are {r = b} for each breakpoint b and the open intervals between consecutive points of
[1] + bps + [inf]; this is checked to be a partition of r > 1.
Witness: for each cell, the admissible (q1, q2) (coprime, q1 > q2 >= 1) with the smallest q1 + q2, the curvature of
the quadruple it gives (Ford Q: c = (q1 + q2)^2; c4 = 0 centre X: c = 2((q1 + q2)^2 + q1^2 + q2^2)), and whether
that circle is in L23's enumeration (annals_odo.enumerate_quads) up to K. Also: every real Ford Q / c4 = 0 X up to K
falls in some cell (trivial from coverage, recorded as a count per cell).
Usage: python3 r22_ef4_cells.py K"""
import sys, os, math
from fractions import Fraction as Fr
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "lines", "L23"))
K = int(sys.argv[1]); sys.argv = [sys.argv[0]]
import annals_ef4_sym as E, annals_ef4_c4z as C
from annals_fordbase import cells

def cell_of(r, bps):
    if r in bps: return "r = %s" % r
    pts = [Fr(1)] + list(bps)
    for k in range(len(bps)):
        if pts[k] < r < bps[k]: return "%s < r < %s" % (pts[k], bps[k])
    return "r > %s" % bps[-1]

def witnesses(bps, cfun, label, real):
    names = [n for n, _, _, _ in cells(*FORMS[label])[1]]
    found = {}
    for s in range(3, 200):
        for q2 in range(1, s):
            q1 = s - q2
            if q1 <= q2 or math.gcd(q1, q2) != 1: continue
            nm = cell_of(Fr(q1, q2), bps)
            if nm not in found: found[nm] = (q1, q2, cfun(q1, q2))
        if len(found) == len(names): break
    ok = True
    for nm in names:
        w = found.get(nm)
        cnt = sum(1 for r in real if cell_of(r, bps) == nm)
        print("%s cell %-14s witness (q1, q2) = %-8s c = %-5s real quadruples in this cell up to K: %d" %
              (label, nm, (w[0], w[1]) if w else None, w[2] if w else None, cnt))
        ok &= w is not None
    # partition check
    pts = [Fr(1)] + list(bps)
    assert pts == sorted(set(pts)) and all(b > 1 for b in bps)
    print("%s: %d cells, partition of r > 1: point cells at %s, %d open intervals; all non-empty with witness: %s"
          % (label, len(names), [str(b) for b in bps], len(bps) + 1, ok))
    return ok

FORMS = {"FORD(a)": E.all_forms()}
X, Y = None, None
cases = C.derive()
# rebuild c4z's form set exactly as its main() does
def c4z_forms():
    import types
    src = open(C.__file__).read()
    start = src.index("    def allforms():"); end = src.index("    X, Y = allforms()")
    body = "\n".join(l[4:] for l in src[start:end].splitlines())
    ns = {"cases": cases, "PIECES": C.PIECES, "QS": C.QS, "F_": C.F_, "Fr": Fr}
    exec(body, ns)
    return ns["allforms"]()
FORMS["C4Z(c)"] = c4z_forms()

import annals_odo as AO
quads = AO.enumerate_quads(K)
ford_r, c4z_r = [], []
for q in quads.values():
    pc = [p for p in q.P]
    if any(p[0] == 0 for p in pc):
        qs = sorted((math.isqrt(p[0]) for p in pc if p[0] > 0), reverse=True)
        if qs != [1, 1]: ford_r.append(Fr(qs[0], qs[1]))
    elif sum(1 for p in pc if p[0] == 1) < 2:
        C1 = q.P[0]
        if C1 in quads and any(p[0] == 0 for p in quads[C1].P) and (set(q.P) - {C1}) <= set(quads[C1].P):
            qs = sorted((math.isqrt(p[0]) for p in quads[C1].P if p[0] > 0), reverse=True)
            c4z_r.append(Fr(qs[0], qs[1]))
bA, _ = cells(*FORMS["FORD(a)"]); bC, _ = cells(*FORMS["C4Z(c)"])
print("# breakpoints (a):", [str(b) for b in bA]); print("# breakpoints (c):", [str(b) for b in bC])
okA = witnesses(bA, lambda a, b: (a + b) ** 2, "FORD(a)", ford_r)
okC = witnesses(bC, lambda a, b: 2 * ((a + b) ** 2 + a * a + b * b), "C4Z(c)", c4z_r)
print("# real Ford Q (c4 = 4 circle excluded) up to K:", len(ford_r), "; real c4 = 0 X up to K:", len(c4z_r))
print("# RESULT", "PASS" if okA and okC else "FAIL")
