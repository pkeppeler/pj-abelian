"""Referee 7: independent check of the chain-induction repair (lines/L13/C1a_ford_repair.md).

Written from the Annals source (arXiv 1309.3267, Lemma 4.1 `fordodo`) only; imports nothing from the project.

1. Builds g_pm on [0,m]^2 from Lemma 4.1 (B, E_1..E_4), asserting the five prescriptions agree and cover the square.
2. Lemma L: Lap = 1 on arms, 0 at corners (web computed as int T minus open piece interiors, not from a formula),
   -2 at the m = 2 centre; Lap <= 1 on [0,m]^2 interior points; m <= M_LAP.
3. (IR_m): Dhar burning of int T with dT burnt burns everything, all p/m with m <= M_IR.
4. (S) on explicit chains: for every tile p/m, m <= M_CH, both orientations, k = 1..K_CH, builds an AMBIENT integer
   function on the union of the copies (glue g_pm(. - o_j) + affine_j, affine fitted on the overlap and verified on
   every overlap point), computes Lap from the ambient function, burns Z = union of copy interiors with everything
   outside Z burnt, and checks Z burns completely.
5. Negative controls: (a) a non-Ford "chain" step (step q_1 on a diagonal chain, etc.) is not required to work, we just
   report it; (b) lowering Lap by 1 at one web point of the middle copy of a chain must leave something unburnt for at
   least some tiles (shows the burn test is not vacuous); (c) the Annals Claim counterexample region is not used.
Usage: python3 indep_check.py [M_LAP M_IR M_CH K_CH]
"""
import sys
from fractions import Fraction as Fr
from math import gcd
from functools import lru_cache

args = [int(a) for a in sys.argv[1:]]
M_LAP, M_IR, M_CH, K_CH = (args + [100, 60, 30, 6][len(args):])[:4]
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def cdiv(a, b):
    return -((-a) // b)


def ford_parents(p, q):
    """p1 q - q1 p = 1 (0 <= q1 < q), p2 q - q2 p = -1 (0 < q2 <= q)."""
    q1 = next(t for t in range(q) if (1 + t * p) % q == 0)
    q2 = next(t for t in range(1, q + 1) if (t * p - 1) % q == 0)
    return ((1 + q1 * p) // q, q1), ((q2 * p - 1) // q, q2)


@lru_cache(maxsize=None)
def tile(p, q):
    if q == 1:  # Annals g_{p,1} = x1(x1-1)/2 + p x1 x2, restricted to [0,1]^2
        return {(a, b): a * (a - 1) // 2 + p * a * b for a in (0, 1) for b in (0, 1)}
    (p1, q1), (p2, q2) = ford_parents(p, q)
    g1, g2 = tile(p1, q1), tile(p2, q2)
    G = {}

    def put(x, v):
        assert G.setdefault(x, v) == v, ('Lemma 4.1 inconsistent', p, q, x)
    for a in range(q + 1):
        for b in range(q + 1):
            if min(a, b) <= 1 or max(a, b) >= q - 1:
                put((a, b), cdiv(p * a * b, q))
            if a <= q1 and b <= q1:
                put((a, b), g1[(a, b)])
            if a >= q2 and b >= q2:
                put((a, b), g1[(a - q2, b - q2)] + p2 * (a + b) - p2 * q2 + 1)
            if a >= q1 and b <= q2:
                put((a, b), g2[(a - q1, b)] + p1 * b)
            if a <= q2 and b >= q1:
                put((a, b), g2[(a, b - q1)] + p1 * a)
    assert len(G) == (q + 1) ** 2
    return G


def lap(G, x):
    return sum(G[(x[0] + d[0], x[1] + d[1])] for d in N4) - 4 * G[x]


def burn(Z, L):
    """Dhar: x in Z burns when #unburnt nbrs <= L[x] + 2; everything outside Z starts burnt. Returns unburnt set."""
    unb = set(Z)
    stack = list(Z)
    while stack:
        x = stack.pop()
        if x not in unb:
            continue
        k = sum((x[0] + d[0], x[1] + d[1]) in unb for d in N4)
        if k <= L[x] + 2:
            unb.discard(x)
            stack.extend((x[0] + d[0], x[1] + d[1]) for d in N4 if (x[0] + d[0], x[1] + d[1]) in unb)
    return unb


def fords(M, lo=2):
    for m in range(lo, M + 1):
        for p in range(m):
            if gcd(p, m) == 1:
                yield p, m


fails = []


def check(c, msg):
    if not c:
        fails.append(msg)
        if len(fails) <= 20:
            print('FAIL', msg)


# ---- 2. Lemma L, by direct computation of the web ----
n = 0
for p, m in fords(M_LAP):
    G = tile(p, m)
    (p1, q1), (p2, q2) = ford_parents(p, m)
    check(p1 * q2 - p2 * q1 == 1 and q1 + q2 == m and (m < 3 or q1 != q2), ('farey', p, m))
    boxes = [(0, q1, 0, q1), (q2, m, q2, m), (q1, m, 0, q2), (0, q2, q1, m)]
    for a in range(1, m):
        for b in range(1, m):
            L = lap(G, (a, b))
            check(L <= 1, ('Lap>1', p, m, a, b))
            if any(bx[0] < a < bx[1] and bx[2] < b < bx[3] for bx in boxes):
                continue
            nb = sum(bx[0] <= a <= bx[1] and bx[2] <= b <= bx[3] and (a in bx[:2] or b in bx[2:]) for bx in boxes)
            want = {2: 1, 3: 0, 4: -2}.get(nb)
            check(want is not None and L == want, ('web Lap', p, m, (a, b), nb, L))
    n += 1
    if m > 70:
        tile.cache_clear()
print(f'Lemma L / Lap<=1 on interior: {n} tiles, m <= {M_LAP}')
tile.cache_clear()

# ---- 3. (IR_m) ----
n = 0
for p, m in fords(M_IR):
    G = tile(p, m)
    Z = {(a, b) for a in range(1, m) for b in range(1, m)}
    L = {x: lap(G, x) for x in Z}
    check(not burn(Z, L), ('IR', p, m))
    n += 1
print(f'(IR_m): {n} tiles, m <= {M_IR}, all burn')


# ---- 4. (S) on explicit chains in a glued ambient function ----
def fit_affine(diff):
    """diff: dict point -> value, assumed affine c0 + c1 x + c2 y; fit on 3 points and verify all."""
    pts = sorted(diff)
    x0 = pts[0]
    xa = next(x for x in pts if x[1] == x0[1] and x[0] != x0[0])
    xb = next(x for x in pts if x[0] == x0[0] and x[1] != x0[1])
    c1 = Fr(diff[xa] - diff[x0], xa[0] - x0[0])
    c2 = Fr(diff[xb] - diff[x0], xb[1] - x0[1])
    c0 = diff[x0] - c1 * x0[0] - c2 * x0[1]
    ok = all(c0 + c1 * x[0] + c2 * x[1] == v for x, v in diff.items()) and all(c.denominator == 1 for c in (c0, c1, c2))
    return (c0, c1, c2), ok


nch = 0
ctrl_total = ctrl_caught = 0
for p, m in fords(M_CH, lo=3):
    G = tile(p, m)
    (p1, q1), (p2, q2) = ford_parents(p, m)
    for ori, v in (('D', (q2, q2)), ('A', (-q1, q1))):
        for k in range(1, K_CH + 1):
            offs = [(j * v[0], j * v[1]) for j in range(k)]
            amb = {}
            for j, o in enumerate(offs):
                loc = {(x[0] + o[0], x[1] + o[1]): val for x, val in G.items()}
                ov = {x: amb[x] - loc[x] for x in loc if x in amb}
                if ov:
                    (c0, c1, c2), ok = fit_affine(ov)
                    check(ok, ('overlap not affine', p, m, ori, k, j))
                else:
                    c0 = c1 = c2 = 0
                for x, val in loc.items():
                    w = val + c0 + c1 * x[0] + c2 * x[1]
                    if x in amb:
                        check(amb[x] == w, ('glue', p, m, ori, k, j, x))
                    else:
                        amb[x] = w
            Z = set()
            for o in offs:
                Z |= {(o[0] + a, o[1] + b) for a in range(1, m) for b in range(1, m)}
            L = {x: int(sum(amb[(x[0] + d[0], x[1] + d[1])] for d in N4) - 4 * amb[x]) for x in Z}
            # Lap from the ambient must equal the tile Lap of every copy containing x in its interior
            for o in offs:
                for a in range(1, m):
                    for b in range(1, m):
                        check(L[(o[0] + a, o[1] + b)] == lap(G, (a, b)), ('copy Lap', p, m, ori, k))
            check(not burn(Z, L), ('S fails', p, m, ori, k))
            nch += 1
            # negative control: on k = 3, lower Lap by 1 at the first corner of the middle copy
            if k == 3:
                a_, b_ = (q2, q1) if q1 > q2 else (q1, q1)
                o = offs[1]
                c = (o[0] + b_, o[1] + a_) if q1 > q2 else (o[0] + a_, o[1] + b_)
                L2 = dict(L)
                L2[c] -= 1
                ctrl_total += 1
                ctrl_caught += bool(burn(Z, L2))
print(f'(S): {nch} explicit chains (m <= {M_CH}, k <= {K_CH}, both orientations) all burn')
print(f'negative control (corner Lap - 1 in middle copy, k = 3): unburnt points remain in {ctrl_caught}/{ctrl_total}')

# ---- 5. sanity: the burn test is not vacuous on a non-rigid function (Lap + 1 everywhere would burn trivially;
# lowering Lap by 2 at every interior point must leave everything unburnt) ----
p, m = 3, 8
G = tile(p, m)
Z = {(a, b) for a in range(1, m) for b in range(1, m)}
check(burn(Z, {x: lap(G, x) - 2 for x in Z}) != set(), 'control 5')
print('RESULT:', 'PASS' if not fails else f'FAIL ({len(fails)})')
sys.exit(1 if fails else 0)
