"""L12 task 1: exact identification of the LPS Apollonian recursion with de Rham trisection.
All arithmetic in exact rationals (fractions.Fraction); generic triangle with irrational-looking rational coords.
Checks, for every level n <= N:
 (A) LPS level-n triangles (p1, c, p2), in order, equal (mid(V[i-1]V[i]), V[i], mid(V[i]V[i+1])), i = 1..2^n,
     where V = T^n(Q), Q = (2p1 - c, c, 2p2 - c), T = trisection corner cutting.
 (B) normalised frame c = 0, p1 = e1, p2 = e2:  gamma(k/2^n) = (1,0) + 3^-n sum_{j<k} (v_j + v_{j+1}),
     v_j = (-s(2^n - j), s(j)) with s Stern's diatomic sequence.
 (C) the tangent (edge through gamma(k/2^n)) is parallel to v_k, and u_k = s(k)/s(2^n + k) = ?^{-1}(k/2^n).
 (D) the parallel-tangent point s of each LPS triangle has height exactly 1/3 of c above the chord.
"""
from fractions import Fraction as F
import sys
N = 10
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(k, a): return (k * a[0], k * a[1])
def mid(a, b): return mul(F(1, 2), add(a, b))
def cross(a, b): return a[0] * b[1] - a[1] * b[0]

def lps(p1, c, p2, d, out):
    if d == 0: out.append((p1, c, p2)); return
    s = mul(F(1, 3), add(add(p1, c), p2))
    c1 = add(p1, mul(F(1, 3), sub(c, p1))); c2 = add(p2, mul(F(1, 3), sub(c, p2)))
    assert cross(sub(c2, c1), sub(p2, p1)) == 0 and cross(sub(s, c1), sub(c2, c1)) == 0
    lps(p1, c1, s, d - 1, out); lps(s, c2, p2, d - 1, out)

def trisect(P):
    Q = []
    for a, b in zip(P[:-1], P[1:]):
        Q += [add(a, mul(F(1, 3), sub(b, a))), add(a, mul(F(2, 3), sub(b, a)))]
    return Q

def stern(m):
    s = [0, 1]
    for i in range(2, m + 1): s.append(s[i // 2] if i % 2 == 0 else s[i // 2] + s[i // 2 + 1])
    return s

def qmark_inv_dyadic(n):
    """Farey (Stern-Brocot) row of depth n on [0,1]: ?^{-1}(k/2^n), by definition of ? via mediants."""
    row = [F(0), F(1)]
    for _ in range(n):
        new = [row[0]]
        for a, b in zip(row[:-1], row[1:]):
            new += [F(a.numerator + b.numerator, a.denominator + b.denominator), b]
        row = new
    return row

ok = True
S = stern(2 ** (N + 1) + 2)
for frame, (p1, c, p2) in [("generic", ((F(0), F(0)), (F(3, 7), F(11, 13)), (F(1), F(-2, 5)))),
                           ("normalised", ((F(1), F(0)), (F(0), F(0)), (F(0), F(1))))]:
    P = [sub(mul(2, p1), c), c, sub(mul(2, p2), c)]
    for n in range(N + 1):
        tri = []; lps(p1, c, p2, n, tri)
        V = P
        for _ in range(n): V = trisect(V)
        assert len(V) == 2 ** n + 2
        mine = [(mid(V[i - 1], V[i]), V[i], mid(V[i], V[i + 1])) for i in range(1, 2 ** n + 1)]
        okA = (tri == mine)
        okD = all(3 * cross(sub(p2_, p1_), sub(mul(F(1, 3), add(add(p1_, c_), p2_)), p1_))
                  == cross(sub(p2_, p1_), sub(c_, p1_)) for (p1_, c_, p2_) in tri)
        ok &= okA and okD
        if frame == "normalised":
            mids = [mid(V[i], V[i + 1]) for i in range(len(V) - 1)]   # 2^n + 1 curve points gamma(k/2^n)
            v = [(-S[2 ** n - j], S[j]) for j in range(2 ** n + 1)]
            okB = True; acc = (F(1), F(0))
            for k in range(2 ** n + 1):
                okB &= (mids[k] == acc)
                if k < 2 ** n: acc = add(acc, mul(F(1, 3 ** n), add(v[k], v[k + 1])))
            edges = [sub(V[i + 1], V[i]) for i in range(len(V) - 1)]
            row = qmark_inv_dyadic(n)
            okC = all(cross(edges[k], v[k]) == 0 for k in range(2 ** n + 1)) and \
                  all(F(S[k], S[2 ** n + k]) == row[k] for k in range(2 ** n + 1))
            ok &= okB and okC
            if n in (0, 1, 2, 5, N): print(f"normalised n={n:2d}: (A) {okA} (B) Stern formula {okB} (C) tangent=?^-1 {okC} (D) {okD}")
        elif n in (0, 1, 2, 5, N): print(f"generic    n={n:2d}: (A) LPS==trisection {okA} (D) height ratio 1/3 {okD}")
print("PASS" if ok else "FAIL")
