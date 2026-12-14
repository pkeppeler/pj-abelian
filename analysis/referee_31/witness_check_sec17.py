"""Referee R30, sec. 17 (L33 979ca23): CuspPattern against N 9.1's printed ray vectors. Exact rationals.
Expected last line: ALL SEC17 CHECKS PASS.

N 9.1 (lines/L10/NOTES.md l. 645-655): at z_am, parent rays c_a - z_am = (1, r+1), c_m - z_am = (r+1, -1); child
H(1+r) rays (-1, -(r+1)) (l_a, opposite) and (r+1, -1) (l_m, same). At z_mb, parent rays (-(r+1), -r) (l_m) and
(-r, r+1) (l_b); child H(r/(1+r)) rays times (1+r): (-(r+1), -r) (same) and (r, -(r+1)) (opposite).
Lean: hexP (HexCone.lean:168), vertex order z_ab, c_a, z_am, c_m, z_mb, c_b.
"""
from fractions import Fraction as F
import sys
ok = True
def check(n, c):
    global ok; print(("PASS " if c else "FAIL ") + n); ok &= bool(c)
def H(r): return [(F(0), F(0)), (F(-1), -r), (F(-2), -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, F(-1))]
sub = lambda a, b: (a[0] - b[0], a[1] - b[1]); sc = lambda k, a: (k * a[0], k * a[1])
rs = [F(1), F(1, 3), F(5, 2), F(7, 11), F(13, 4), F(1, 100)]
okp = okl = okr = True
for r in rs:
    P = H(r)
    okp &= sub(P[1], P[2]) == (1, r + 1) and sub(P[3], P[2]) == (r + 1, -1)          # N's parent rays at z_am
    okp &= sub(P[3], P[4]) == (-(r + 1), -r) and sub(P[5], P[4]) == (-r, r + 1)      # N's parent rays at z_mb
    C = H(1 + r)
    okl &= sub(C[1], C[0]) == (-1, -(r + 1)) and sub(C[5], C[0]) == (r + 1, -1)       # child_rays_left vs N
    D = H(r / (1 + r))
    okr &= sc(1 + r, sub(D[1], D[0])) == (-(r + 1), -r) and sc(1 + r, sub(D[5], D[0])) == (r, -(r + 1))
check("1 hexP parent rays at z_am, z_mb equal N 9.1's printed vectors (6 values of r)", okp)
check("2 left child H(1+r): rays to c_a', c_b' = N's (-1,-(r+1)) [opposite l_a] and (r+1,-1) [same l_m]", okl)
check("3 right child (1+r) H(r/(1+r)): rays = N's (-(r+1),-r) [same l_m] and (r,-(r+1)) [opposite l_b]", okr)
# sign rule: child ray = (s'/s) * parent shared ray, -(s'/s) * parent opposite ray; cusp at m iff s'/s > 0
for s, s2, want in ((F(2), F(1, 3), "m"), (F(-2), F(-1, 3), "m"), (F(2), F(-1, 3), "a"), (F(-1), F(5), "a")):
    k = s2 / s
    cusp = "m" if k > 0 else "a"
    check(f"4 scales ({s}, {s2}): same ray for {cusp} (expected {want}: {'child' if want == 'm' else 'parent'}-cusp)", cusp == want)
print("ALL SEC17 CHECKS PASS" if ok else "SOME SEC17 CHECK FAILED"); sys.exit(0 if ok else 1)
