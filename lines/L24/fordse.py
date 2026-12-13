"""L24: SG's split clause at Ford tiles, from Annals Lemma 4.1 alone (no sec. 9-10 code).
g_pq on [0,q]^2 \\ [2,q-2]^2 is ceil(p x1 x2 / q); the three translation rules extend it. A point y adjacent to
[0,q]^2 is moved into the outer two layers by one lattice step (tried in turn). The subtile E_i's global extension is
the parent odometer placed as in Lemma 4.1. At each of the four seam ends of [0,q]^2,
   (q1, 0) [E1|E3], (0, q1) [E1|E4], (q2, q) [E4|E2], (q, q2) [E3|E2],
and the outside neighbour y, compute eps_i = g_pq(y) - G_{E_i}(y) for both subtiles.
Usage: python3 fordse.py QMAX"""
import sys
from math import gcd
from collections import Counter

def cdiv(a, b): return -((-a) // b)

def parents(p, q):
    for q1 in range(0, q):
        if (1 + q1 * p) % q == 0: p1 = (1 + q1 * p) // q; break
    for q2 in range(1, q + 1):
        if (q2 * p - 1) % q == 0: p2 = (q2 * p - 1) // q; break
    return (p1, q1), (p2, q2)

def g_near(p, q, x):
    """g_pq at x within distance 2 of [0,q]^2, via Lemma 4.1."""
    if q == 1:
        return x[0] * (x[0] - 1) // 2 + p * x[0] * x[1]
    (p1, q1), (p2, q2) = parents(p, q)
    def inB(z): return 0 <= z[0] <= q and 0 <= z[1] <= q and not (2 <= z[0] <= q - 2 and 2 <= z[1] <= q - 2)
    # rules: g(z + v) = g(z) + a.z + b
    rules = [((0, -q), (-p, 0), 0), ((q, q1), (p1, p), q1 * p), ((-q, q2), (p2, -p), -q * p2)]
    if inB(x): return cdiv(p * x[0] * x[1], q)
    for (v, a, b) in rules:
        # x = z + v  =>  g(x) = g(z) + a.z + b
        z = (x[0] - v[0], x[1] - v[1])
        if inB(z): return cdiv(p * z[0] * z[1], q) + a[0] * z[0] + a[1] * z[1] + b
        # x = z - v  =>  g(z) = g(x) + a.x + b  =>  g(x) = g(z) - a.x - b
        z = (x[0] + v[0], x[1] + v[1])
        if inB(z): return cdiv(p * z[0] * z[1], q) - a[0] * x[0] - a[1] * x[1] - b
    raise RuntimeError(("no rule", p, q, x))

def G_E(p, q, i, x):
    (p1, q1), (p2, q2) = parents(p, q)
    if i == 1: return g_near(p1, q1, x)
    if i == 2: return g_near(p1, q1, (x[0] - q2, x[1] - q2)) + p2 * x[0] + p2 * x[1] - p2 * q2 + 1
    if i == 3: return g_near(p2, q2, (x[0] - q1, x[1])) + p1 * x[1]
    if i == 4: return g_near(p2, q2, (x[0], x[1] - q1)) + p1 * x[0]

def main():
    QMAX = int(sys.argv[1])
    st = Counter()
    for q in range(2, QMAX + 1):
        for p in range(0, q + 1):
            if gcd(p, q) != 1: continue
            (p1, q1), (p2, q2) = parents(p, q)
            ends = [((q1, 0), (q1, -1), (1, 3)), ((0, q1), (-1, q1), (1, 4)),
                    ((q2, q), (q2, q + 1), (4, 2)), ((q, q2), (q + 1, q2), (3, 2))]
            for (x, y, (i, j)) in ends:
                for e in (i, j):
                    eps = g_near(p, q, y) - G_E(p, q, e, y)
                    st[("E%d|E%d" % (i, j), "E%d" % e, eps)] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("QMAX =", QMAX)

if __name__ == "__main__":
    main()
