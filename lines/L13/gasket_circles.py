"""L13 follow-up: which circles occur as gasket pieces of our acute-gap fills (C1(a), family 5).

Our acute gaps are bounded by Ford triples (C_a, C_m, C_b), a, b Farey neighbours, m their mediant, of the band packing:
P side: centres (1/k^2, 2c), radii 1/k^2 (tangent to x = 0 from the right); Y side: the mirror (-1/k^2, 2c); walls:
P translated by (-2, 0) (and the swap for the left wall). Translating the circle plane by (0, 2) maps the family to
itself (c -> c + 1), and adds a common integer matrix (with an integer harmonic witness) to all Hessians. Mirrors and
the translation by (-2, 0) are symmetries of the band packing. So up to these symmetries the gasket circles are the
circles of the downward packings A^-(C_a, C_m, C_b) minus the roots, for Farey triples in [-1, 0] (P side).

This script enumerates them with exact rational arithmetic (complex Descartes; the band packing is integral with rational
centres), up to curvature K, and reports counts by curvature, the number of distinct circles modulo the vertical period
2, and checks that none is tangent to a boundary line (i.e. none is a Ford circle), so that Annals sec. 4.2 does not
cover them. Log: gasket_circles.log
"""
import os, sys
from fractions import Fraction as F
from math import isqrt
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
out = open(os.path.join(HERE, "gasket_circles.log"), "w")
def log(*a):
    t = " ".join(str(v) for v in a); print(t); out.write(t + "\n")

def ford(c):  # c Fraction -> (curvature k^2, centre (1/k^2, 2c)) as (curv, x, y)
    k = c.denominator
    return (k * k, F(1, k * k), 2 * c)

def sqrt_exact(n):
    s = isqrt(n); assert s * s == n, n; return s

def successor(C1, C2, C3):
    """inner Soddy circle of three mutually externally tangent circles (curv, x, y), exact rationals."""
    k = [C[0] for C in (C1, C2, C3)]
    s = k[0] * k[1] + k[1] * k[2] + k[2] * k[0]
    k0 = k[0] + k[1] + k[2] + 2 * sqrt_exact(s)
    # complex Descartes: k0 z0 = sum k z + 2 sqrt(sum k_i k_j z_i z_j); try both roots via tangency check
    zs = [(C[1], C[2]) for C in (C1, C2, C3)]
    def cm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    S = (sum(k[i] * zs[i][0] for i in range(3)), sum(k[i] * zs[i][1] for i in range(3)))
    T = (0, 0)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        p = cm(zs[i], zs[j]); T = (T[0] + k[i] * k[j] * p[0], T[1] + k[i] * k[j] * p[1])
    # complex sqrt of T exactly: find (u, v) with u^2 - v^2 = T0, 2uv = T1
    mod2 = T[0] * T[0] + T[1] * T[1]
    from fractions import Fraction
    def fsqrt(q):
        q = Fraction(q); n, d = q.numerator, q.denominator
        return Fraction(sqrt_exact(n), sqrt_exact(d))
    m = fsqrt(mod2)
    u = fsqrt((m + T[0]) / 2) if m + T[0] != 0 else Fraction(0)
    v = fsqrt((m - T[0]) / 2) if m - T[0] != 0 else Fraction(0)
    if u * v * 2 != T[1]: v = -v
    for sg in (1, -1):
        z0 = ((S[0] + 2 * sg * u) / k0, (S[1] + 2 * sg * v) / k0)
        ok = all((z0[0] - z[0]) ** 2 + (z0[1] - z[1]) ** 2 == (F(1, k0) + F(1, kk)) ** 2 for z, kk in zip(zs, k))
        if ok: return (k0, z0[0], z0[1])
    raise RuntimeError("no successor")

circles = {}
def fill(C1, C2, C3):
    C0 = successor(C1, C2, C3)
    if C0[0] > K: return
    key = (C0[0], C0[1], C0[2] % 2)
    circles[key] = circles.get(key, 0) + 1
    fill(C0, C1, C2); fill(C0, C2, C3); fill(C0, C3, C1)

def farey(a, b, depth):
    if depth == 0: return
    m = F(a.numerator + b.numerator, a.denominator + b.denominator)
    if m.denominator ** 2 > K: return
    fill(ford(a), ford(m), ford(b))
    farey(a, m, depth - 1); farey(m, b, depth - 1)

farey(F(-1), F(0), 60)
# checks: no gasket circle is tangent to x = 0 or x = 2 (x - r = 0 or x + r = 2)
ford_like = [c for c in circles if c[1] - F(1, c[0]) == 0 or c[1] + F(1, c[0]) == 2]
log(f"gasket_circles.py: curvature <= {K}; Farey triples of [-1, 0] (P side) with k_m^2 <= {K}")
log(f"  distinct gasket circles modulo the vertical period 2: {len(circles)}; tangent to a boundary line (Ford): {len(ford_like)}")
cnt = Counter(c[0] for c in circles)
log("  smallest curvatures (curvature: count):", ", ".join(f"{k}: {cnt[k]}" for k in sorted(cnt)[:25]))
mult = Counter(circles.values())
log("  each circle occurs in how many root fills:", dict(mult))
log("  examples (curvature, centre x, centre y mod 2):", sorted(circles)[:8])
out.close()
sys.exit(1 if ford_like else 0)
