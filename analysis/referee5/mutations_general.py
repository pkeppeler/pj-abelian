"""Referee 5: mutation tests for lines/L13/odometer_cert_general.py (certify()). Load the module from a SCRATCH copy
(its import truncates the log next to it). Usage: python3 mutations_general.py /path/to/scratch/odometer_cert_general.py
Each mutation must make certify() fail; controls must pass. Exits nonzero if any expectation is violated.
"""
import sys, importlib.util, io, contextlib
from fractions import Fraction as F
path = sys.argv[1]; sys.argv = sys.argv[:1]
src = open(path).read()
def load(text, name):
    mod = type(sys)(name); mod.__file__ = path
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(text.split('if __name__ == "__main__":')[0], path, "exec"), mod.__dict__)
    return mod
M = load(src, "ocg")
def A_of(k, x1, x2, rscale=F(1)):
    r = F(1, k) * rscale; return [[(r + x1) / 2, x2 / 2], [x2 / 2, (r - x1) / 2]]
circles = [(12, F(7, 12), F(1)), (28, F(1, 4), F(5, 7)), (33, F(17, 33), F(10, 11)), (52, F(7, 52), F(7, 13)),
           (9, F(1, 9), F(2, 3)), (25, F(1, 25), F(4, 5))]
bad = 0
def expect(tag, res, want):
    global bad
    msg, ok = res
    flag = "ok " if ok == want else "BAD"
    if ok != want: bad += 1
    print(f"  [{flag}] {tag}: {'PASS' if ok else 'FAIL'} -- {msg}")
print("controls (true peaks): expect PASS")
for c in circles: expect(f"peak {c}", M.certify(A_of(*c), "peak"), True)
print("M1: same centre, radius halved (A < A_C, not maximal): expect FAIL")
for c in circles: expect(f"half {c}", M.certify(A_of(*c, F(1, 2)), "half"), False)
print("M2: Laplacian check disabled is NOT a mutation we test: a matrix above a peak (radius x 3/2) makes the")
print("    least-action search run until its iteration budget, so a FAIL there would be a budget artefact. Instead:")
print("M2': same centre, radius x 3/4 (A < A_C strictly): expect FAIL")
for c in circles: expect(f"x0.75 {c}", M.certify(A_of(*c, F(3, 4)), "x0.75"), False)
print("M3: burning test with Lap lowered by 1 at every cell point with Lap = 0: expect FAIL")
t3 = src.replace("if lapw[x] - (nb - 4) > 1:", "if lapw[x] - (1 if lapw[x] == 0 else 0) - (nb - 4) > 1:")
assert t3 != src
M3 = load(t3, "m3")
for c in circles: expect(f"m3 {c}", M3.certify(A_of(*c), "m3"), False)
print("M4: web = all of {Lap = 1} classes removed except those of one point (W too small): expect FAIL")
t4 = src.replace("Wcls = {o.red(x) for x in big}", "Wcls = {o.red(min(big))}")
assert t4 != src
M4 = load(t4, "m4")
for c in circles: expect(f"m4 {c}", M4.certify(A_of(*c), "m4"), False)
print("RESULT:", "PASS" if bad == 0 else f"FAIL ({bad} unexpected)")
sys.exit(1 if bad else 0)
