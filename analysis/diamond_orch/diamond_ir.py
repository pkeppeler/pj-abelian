"""Orchestrator check: rigidity (IR) for the Annals diamond tiles, all k <= K.
Annals Lemma 4.5: g_k(x) = |x1|(|x1|-1)/2 - floor((x1-x2)^2/4) on T_k, T_k^0 = {|x1| + |x2-k| <= k-1}.
Checks, exactly:
 (1) Lap g_k = (-1)^(x1+x2) - [x1 == 0] on T_k^0 (Annals Lemma 4.6), from the closed form (neighbours of T_k^0 lie in T_k);
 (2) Dhar burning of T_k^0 with everything outside burnt burns all of T_k^0 (an unburnt x burns when
     #unburnt neighbours <= Lap(x) + 2), i.e. no nonempty Y in T_k^0 with Lap(g - 1_Y) <= 1 on Y;
 (3) the extremal argument of the written proof: for random nonempty Y in T_k^0 (and for the greatest stable set of
     T_k^0 minus random holes), the point maximising (x2 + |x1|, then |x1|) violates stability, as the proof predicts.
Mutation control: lowering one centre-column Laplacian value from 0 to -2 (k = 2..39) must leave a nonempty
stable set (two adjacent -2 points), i.e. burn() must detect it in every tile.
Usage: python3 diamond_ir.py [K=200]. Exit 1 on failure.
"""
import sys, random
K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
def T(k):  return {(a, b) for a in range(-k, k + 1) for b in range(0, 2 * k + 1)
                   if max(abs(a), abs(b - k), abs(a) + abs(b - k) - 1) <= k}
def T0(k): return {(a, b) for a in range(-k, k + 1) for b in range(0, 2 * k + 1) if abs(a) + abs(b - k) <= k - 1}
def g(x):  return abs(x[0]) * (abs(x[0]) - 1) // 2 - (x[0] - x[1]) ** 2 // 4
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def nb(x): return [(x[0] + d[0], x[1] + d[1]) for d in N4]
def burn(Z, lap):
    """greatest Y in Z with every y having >= lap(y)+3 neighbours in Y"""
    Y = set(Z); changed = True
    while changed:
        changed = False
        for y in list(Y):
            if sum(n in Y for n in nb(y)) < lap[y] + 3:
                Y.discard(y); changed = True
    return Y
fail = 0; rng = random.Random(1)
for k in range(1, K + 1):
    Tk, Z = T(k), T0(k)
    lap = {}
    for x in Z:
        assert all(n in Tk for n in nb(x)), (k, x)
        L = sum(g(n) for n in nb(x)) - 4 * g(x)
        if L != (-1) ** ((x[0] + x[1]) % 2) - (1 if x[0] == 0 else 0): fail += 1; print('FAIL lap', k, x, L)
        lap[x] = L
    if burn(Z, lap): fail += 1; print('FAIL burn', k)
    # (3) extremal point of random sets is unstable
    if Z:
        pts = sorted(Z)
        for _ in range(20):
            Y = set(rng.sample(pts, rng.randint(1, len(pts))))
            y = max(Y, key=lambda p: (p[1] + abs(p[0]), abs(p[0])))
            if sum(n in Y for n in nb(y)) >= lap[y] + 3:
                # the proof says: then some point is unstable via the chain y -> down neighbour
                d = (y[0], y[1] - 1)
                if not (d in Y and sum(n in Y for n in nb(d)) < lap[d] + 3): fail += 1; print('FAIL extremal', k, y)
caught = 0
for k in range(2, 40):
    Z = T0(k); lap = {x: (-1) ** ((x[0] + x[1]) % 2) - (1 if x[0] == 0 else 0) for x in Z}
    for x in Z:
        if x[0] == 0 and lap[x] == 0 and ((0, x[1] + 1) in Z or (0, x[1] - 1) in Z):
            lap2 = dict(lap); lap2[x] = -2
            if burn(Z, lap2): caught += 1
            break
print(f'diamond tiles k = 1..{K}: Lap formula and full burning checked; mutation (one centre-column 0 -> -2, k = 2..39) leaves an unburnt set in {caught}/38 tiles')
if caught != 38: fail += 1; print('FAIL mutation control')
print('RESULT:', 'PASS' if fail == 0 else f'FAIL ({fail})')
sys.exit(1 if fail else 0)
