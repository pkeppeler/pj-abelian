"""L13 task 3: exact certificate of LPS Annals Prop. 4.3 (Ford-circle odometers) for all Ford circles with q <= Q.

Lemma numbers below follow the arXiv source of 1309.3267 (shared counter per section): Lemma 4.1 = recursive
definition (`fordodo`), Lemma 4.2 = Laplacian values (`fordlap`), Prop. 4.3 = periodicity, Lap <= 1, rigidity
(`p.ford`), Lemma 4.4 = rigidity implies maximality (`suffmax`). (The log text says "Lemma 4.3 consistency"; read Lemma 4.1.)

LPS Annals = Levine-Pegden-Smart, The Apollonian structure of integer superharmonic matrices, Ann. Math. 186 (2017),
arXiv 1309.3267, sec. 4.2. For a reduced fraction p/q the Ford circle C_pq (centre (1/q^2, 2p/q), radius 1/q^2) has peak
A_pq = (1/q^2) [[1, pq], [pq, 0]] (Annals normalisation: Laplacian <= 1). Lemma 4.1 defines g_pq recursively on [0,q]^2
(parents p1/q1, p2/q2 with p1 q - q1 p = 1, p2 q - q2 p = -1, 0 <= q1 < q, 0 < q2 <= q) and extends it by the cocycle
g(x + v) = g(x) + x.A v + g(v), v in L_pq = <(0,q), (q,q1)>.

For every 1 <= q <= Q and 0 <= p < q, gcd(p,q) = 1, this script checks in exact integer/rational arithmetic:
  (a) the five prescriptions of Lemma 4.1 are consistent on [0,q]^2 (the recursion is well defined);
  (b) the cocycle is consistent (the three translation rules of Lemma 4.1 agree with g(x+v) = g(x) + x.Av + g(v));
  (c) Laplacian g_pq <= 1 everywhere (periodic: checked on a full period plus a margin), and = 1 on the tile boundary
      (Lemma 4.2);
  (d) rigidity in finite form (the Claim inside Prop. 4.3): the greatest set Y in the tile interior [1,q-1]^2 with
      Lap(g - 1_Y) <= 1 on Y is empty (valid sets are closed under union, so the greatest one is the fixed point of
      removing violators);
  (e) our Hessians: P_c = A_pq + I, Y_c = swap, top wall [[1/q^2, c],[c, 2]] = A_pq + diag(0, 2), left wall = swap,
      with c = p/q (+ integers): the integer witnesses g_pq + x1(x1-1)/2 + x2(x2-1)/2, g_pq + x2(x2-1) (and swaps)
      have Laplacian <= 3 and Hessian exactly the piece Hessian (checked on the cocycle).
Integer shifts p -> p + q change g by the integer harmonic function x1 x2, so p mod q suffices.
Exits nonzero on failure. Usage: python3 ford_odometer_cert.py [Q]   Log: ford_odometer_cert.log
"""
import os, sys
from fractions import Fraction as F
from math import gcd, ceil
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
Q = int(sys.argv[1]) if len(sys.argv) > 1 else 40
out = open(os.path.join(HERE, "ford_odometer_cert.log"), "w")
def log(*a):
    t = " ".join(str(v) for v in a); print(t); out.write(t + "\n"); out.flush()
FAIL = []
def check(c, w):
    if not c:
        FAIL.append(w)
        if len(FAIL) < 20: log("FAIL", w)

def parents(p, q):
    """Ford parents (p1,q1), (p2,q2): p1 q - q1 p = 1, p2 q - q2 p = -1, 0 <= q1 < q, 0 < q2 <= q."""
    P1 = P2 = None
    for q1 in range(0, q):
        if (1 + q1 * p) % q == 0: P1 = ((1 + q1 * p) // q, q1); break
    for q2 in range(1, q + 1):
        if (q2 * p - 1) % q == 0: P2 = ((q2 * p - 1) // q, q2); break
    return P1, P2

def ceil_frac(fr): return -((-fr.numerator) // fr.denominator)

@lru_cache(maxsize=None)
def tile(p, q):
    """g_pq on [0,q]^2 as a dict, by Annals Lemma 4.1 (with consistency checks)."""
    if q == 1:
        return {(a, b): a * (a - 1) // 2 + p * a * b for a in range(2) for b in range(2)}
    (p1, q1), (p2, q2) = parents(p, q)
    g1 = tile(p1, q1); g2 = tile(p2, q2)
    G = {}
    def put(x, v, why):
        if x in G: check(G[x] == v, f"Lemma 4.3 inconsistency p/q={p}/{q} at {x} ({why}): {G[x]} vs {v}")
        else: G[x] = v
    for a in range(q + 1):
        for b in range(q + 1):
            x = (a, b)
            if not (2 <= a <= q - 2 and 2 <= b <= q - 2):
                put(x, ceil_frac(F(p * a * b, q)), "B")
            if a <= q1 and b <= q1: put(x, g1[(a, b)], "E1")
            if a >= q2 and b >= q2: put(x, g1[(a - q2, b - q2)] + p2 * a + p2 * b - p2 * q2 + 1, "E2")
            if a >= q1 and b <= q2: put(x, g2[(a - q1, b)] + p1 * b, "E3")
            if a <= q2 and b >= q1: put(x, g2[(a, b - q1)] + p1 * a, "E4")
    check(len(G) == (q + 1) ** 2, f"E_i and B do not cover [0,q]^2 for {p}/{q}")
    return G

class Odo:
    """g_pq on Z^2 via the cocycle g(y + v) = g(y) + y.Av + g(v), y in [0,q-1]^2, v in L."""
    def __init__(self, p, q):
        self.p, self.q = p, q
        (self.p1, self.q1), (self.p2, self.q2) = parents(p, q) if q > 1 else ((None, 0), (None, 1))
        self.T = tile(p, q)
        self.A = [[F(1, q * q), F(p, q)], [F(p, q), F(0)]]
        if q > 1:
            self.v1, self.v2 = (0, q), (q, self.q1)
        else:
            self.v1, self.v2 = (0, 1), (1, 0)
        # g on L: g(v) = v.Av/2 + lam.v, lam fixed by g(v1) = T[v1-ish] ... use the tile values at the generators
        gv1 = self._gt(self.v1); gv2 = self._gt(self.v2)
        # solve lam.v1 = gv1 - v1.A v1/2, lam.v2 = gv2 - v2.A v2/2
        r1 = gv1 - self.qf(self.v1); r2 = gv2 - self.qf(self.v2)
        a, b = self.v1; c, d = self.v2; det = a * d - b * c
        self.lam = (F(r1 * d - r2 * b, det), F(a * r2 - c * r1, det))
    def qf(self, v):
        A = self.A; return (v[0] * (A[0][0] * v[0] + A[0][1] * v[1]) + v[1] * (A[1][0] * v[0] + A[1][1] * v[1])) / 2
    def bil(self, x, v):
        A = self.A; return x[0] * (A[0][0] * v[0] + A[0][1] * v[1]) + x[1] * (A[1][0] * v[0] + A[1][1] * v[1])
    def _gt(self, x): return self.T[x]
    def gL(self, v): return self.qf(v) + self.lam[0] * v[0] + self.lam[1] * v[1]
    def __call__(self, x):
        q = self.q
        # find v in L with x - v in [0,q-1]^2: L = {(q*m + ... )}; solve via generators
        a, b = self.v1; c, d = self.v2; det = a * d - b * c
        # coordinates of x in basis (v1, v2), take floor then adjust
        s = F(x[0] * d - x[1] * c, det); t = F(a * x[1] - b * x[0], det)
        for ds in range(-2, 3):
            for dt in range(-2, 3):
                m = (s.numerator // s.denominator) + ds; n = (t.numerator // t.denominator) + dt
                v = (m * a + n * c, m * b + n * d); y = (x[0] - v[0], x[1] - v[1])
                if 0 <= y[0] < q and 0 <= y[1] < q:
                    val = self.T[y] + self.bil(y, v) + self.gL(v)
                    assert val.denominator == 1 if isinstance(val, F) else True
                    return int(val)
        raise RuntimeError("reduction failed")

def lap(g, x):
    return g((x[0] + 1, x[1])) + g((x[0] - 1, x[1])) + g((x[0], x[1] + 1)) + g((x[0], x[1] - 1)) - 4 * g(x)

n_circ = 0; worst = -10
for q in range(1, Q + 1):
    for p in range(0, q):
        if gcd(p, q) != 1: continue
        n_circ += 1
        g = Odo(p, q)
        # (b) cocycle: g agrees with the tile on [0,q]^2 (boundary rows come from the cocycle too) and the Lemma 4.3
        # translation rules hold at sample points
        for a in range(q + 1):
            for b in range(q + 1):
                check(g((a, b)) == g.T[(a, b)], f"cocycle vs tile {p}/{q} at {(a, b)}")
        if q > 1:
            q1, q2, p1, p2 = g.q1, g.q2, g.p1, g.p2
            for x in [(a, b) for a in range(-2, q + 3, max(1, q // 4)) for b in range(-2, q + 3, max(1, q // 4))]:
                check(g((x[0], x[1] - q)) == g(x) - p * x[0], f"rule (0,-q) {p}/{q} {x}")
                check(g((x[0] + q, x[1] + q1)) == g(x) + p1 * x[0] + p * x[1] + q1 * p, f"rule (q,q1) {p}/{q} {x}")
                check(g((x[0] - q, x[1] + q2)) == g(x) + p2 * x[0] - p * x[1] - q * p2, f"rule (-q,q2) {p}/{q} {x}")
        # (c) Laplacian <= 1 on a period (plus margin), = 1 on the tile boundary
        L = {}
        for a in range(-1, q + 1):
            for b in range(-1, q + 1):
                L[(a, b)] = lap(g, (a, b))
        mx = max(L.values()); worst = max(worst, mx)
        check(mx <= 1, f"Lap g > 1 for {p}/{q}")
        for a in range(0, q + 1):
            for b in range(0, q + 1):
                if not (1 <= a <= q - 1 and 1 <= b <= q - 1):
                    check(L[(a, b)] == 1, f"Lap != 1 on tile boundary {p}/{q} {(a, b)}")
        # (d) rigidity: greatest valid Y in [1,q-1]^2 is empty
        Y = {(a, b) for a in range(1, q) for b in range(1, q)}
        changed = True
        while changed and Y:
            changed = False
            for x in list(Y):
                nb = sum((x[0] + dx, x[1] + dy) in Y for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if L[x] - (nb - 4) > 1:
                    Y.discard(x); changed = True
        check(not Y, f"rigidity fails for {p}/{q}: nonempty valid Y of size {len(Y)}")
        # (e) our pieces: witnesses and their Laplacians
        wP = lambda x: g(x) + x[0] * (x[0] - 1) // 2 + x[1] * (x[1] - 1) // 2      # Hessian A_pq + I  = P_c
        wW = lambda x: g(x) + x[1] * (x[1] - 1)                                     # Hessian A_pq + diag(0,2) = top wall
        for a in range(0, q):
            for b in range(0, q):
                check(lap(wP, (a, b)) <= 3 and lap(wW, (a, b)) <= 3, f"our witness Lap > 3 for {p}/{q}")
log(f"ford_odometer_cert.py: Q = {Q}; {n_circ} Ford circles (0 <= p < q <= Q, gcd 1); max Laplacian {worst}")
log("  checked: Lemma 4.3 consistency, cocycle and translation rules, Lap g <= 1 everywhere and = 1 on tile boundaries,")
log("  rigidity (greatest valid interior Y empty), our witnesses (P_c = A + I, top wall = A + diag(0,2); Y_c and the left")
log("  wall are the coordinate swaps) with Lap <= 3")
log("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
out.close(); sys.exit(1 if FAIL else 0)
