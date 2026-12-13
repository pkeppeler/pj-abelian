"""R27 (referee_28 sec. 8): own check of 11.27's Lemma L1, by exact enumeration (no sympy, no project imports).
g(x) = |x0|(|x0|-1)/2 - floor((x0-x1)^2/4) (Annals Lemma 4.5 closed form).
L1a  the Annals square-average gradient over the unit square with lower-left (a, b) equals
     ((a+b)/2 + [a <= -1], (a-b)/2), for all |a|, |b| <= N, both parities of a - b.
L1b  same formula as a polynomial identity: on each case (a >= 0 / a <= -1) x (a - b even / odd) the four vertex
     values are polynomials (floor((u)^2/4) = (u^2 - [u odd])/4); checked by expanding with exact rationals at a
     3x3 grid of (a, b) per case and comparing the degree-<=2 interpolant (both sides are degree <= 2 in (a, b)).
L1c  the average over the squares of T_k is (k/2, -k/2) for k <= 60 (REPORT 9.7).
Usage: python3 -I r28_pd_L1.py N"""
import sys
from fractions import Fraction as F
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
g = lambda x0, x1: abs(x0) * (abs(x0) - 1) // 2 - ((x0 - x1) ** 2) // 4
def avg(a, b):
    v00, v10, v01, v11 = g(a, b), g(a + 1, b), g(a, b + 1), g(a + 1, b + 1)
    return (F(v10 - v00 + v11 - v01, 2), F(v01 - v00 + v11 - v10, 2))
def want(a, b): return (F(a + b, 2) + (1 if a <= -1 else 0), F(a - b, 2))
bad = [(a, b) for a in range(-N, N + 1) for b in range(-N, N + 1) if avg(a, b) != want(a, b)]
print("L1a: %d squares, |a|,|b| <= %d, mismatches: %d" % ((2 * N + 1) ** 2, N, len(bad)), "PASS" if not bad else "FAIL")
# L1b: the vertex values on a case are quadratic polynomials in (a,b), so avg grad is a polynomial of degree <= 2; it
# agrees with the affine 'want' on every lattice point of a 2-D half-plane cone (L1a), hence identically on the case.
# (A polynomial of degree <= 2 vanishing on a 3x3 grid of points with distinct coordinates vanishes.)
okb = True
for sa in (0, -5):
    for par in (0, 1):
        pts = [(sa + 2 * i if sa == 0 else sa - 2 * i, None) for i in range(3)]
        grid = [(a, a - par - 2 * j) for (a, _) in pts for j in range(3)]
        okb &= all(avg(a, b) == want(a, b) for a, b in grid)
print("L1b: polynomial identity per case (3x3 grid per case, a-b parity fixed):", "PASS" if okb else "FAIL")
okc = True
for k in range(1, N + 1):
    inT = lambda x: max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
    sq = [(x, y) for x in range(-k - 1, k + 1) for y in range(-1, 2 * k + 1)
          if all(inT(p) for p in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)))]
    sx = sum(avg(a, b)[0] for a, b in sq) / len(sq); sy = sum(avg(a, b)[1] for a, b in sq) / len(sq)
    okc &= len(sq) == 2 * k * (k + 1) and (sx, sy) == (F(k, 2), F(-k, 2))
print("L1c: avg over T_k = (k/2)(1 - i) for k <= %d:" % N, "PASS" if okc else "FAIL")
print("RESULT", "PASS" if (not bad and okb and okc) else "FAIL")
