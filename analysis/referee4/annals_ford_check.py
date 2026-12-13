"""Referee 4: independent check of lines/L13/C1a_hessians.md (fd397f2) against LPS Annals (arXiv 1309.3267).

Written from the Annals text (sec. 4.2), not from ford_odometer_cert.py. For each Ford circle p/q (0 <= p < q <= Q):
  * tile [0,q]^2 from Lemma 4.1's five prescriptions (consistency asserted);
  * extension to a window by applying Lemma 4.1's THREE TRANSLATION RULES directly (BFS), not a closed cocycle formula;
    checks the cocycle g(x+v) = g(x) + x.A v + g(v) at sample points (exact rationals);
  * Lap g <= 1 on a period, Lap g = 1 on dE := [0,q]^2 minus [1,q-1]^2 (Lemma 4.2);
  * finite rigidity: Dhar-type peeling of [1,q-1]^2 under Lap(g - 1_Y) <= 1 leaves nothing;
  * the moreover clause of Lemma 4.2 (Lap = 1, 0, -2 at points on 2, 3, 4 of the dE_i) at every interior point;
  * witnesses for our pieces: g + x1(x1-1)/2 + x2(x2-1)/2 (Hessian A_pq + I = P_c) and g + x2(x2-1) (top wall),
    Lap <= 3; the normalisation m(C) = A_C + I for the Ford circles.
Defects:
  * D1 (Prop. 4.3 reduction, "Lap 1_X~ <= Lap 1_X"): exhibits a point where it fails, and checks L13's repaired
    inequality Lap(g + 1_X~) <= 1 on the same example;
  * D2 (Claim): a q = 3 counterexample (the Y first written down in ad774f6, used only as test input), evaluated directly, with each hypothesis of
    the Claim checked mechanically.
Mutation (--mutate): peeling with Lap g - 1 (the Laplacian of a non-maximal function) must leave a nonempty set, so the
rigidity check must FAIL.
Usage: python3 -I annals_ford_check.py [Q] [--mutate]
"""
import sys, itertools
from fractions import Fraction as F
from math import gcd
from collections import deque
Q = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 40
MUT = "--mutate" in sys.argv
FAIL = []
def check(c, w):
    if not c:
        FAIL.append(w)
        if len(FAIL) <= 5: print("FAIL", w)
def cdiv(a, b): return -((-a) // b)
def parents(p, q):
    p1q1 = [((1 + q1 * p) // q, q1) for q1 in range(0, q) if (1 + q1 * p) % q == 0][0]
    p2q2 = [((q2 * p - 1) // q, q2) for q2 in range(1, q + 1) if (q2 * p - 1) % q == 0][0]
    return p1q1, p2q2
TILES = {}
def tile(p, q):
    if (p, q) in TILES: return TILES[(p, q)]
    if q == 1:
        T = {(a, b): a * (a - 1) // 2 + p * a * b for a in range(2) for b in range(2)}
        TILES[(p, q)] = T; return T
    (p1, q1), (p2, q2) = parents(p, q)
    g1 = tile(p1, q1); g2 = tile(p2, q2)
    vals = {}
    def put(x, v):
        vals.setdefault(x, set()).add(v)
    for a in range(q + 1):
        for b in range(q + 1):
            if not (2 <= a <= q - 2 and 2 <= b <= q - 2): put((a, b), cdiv(p * a * b, q))
            if a <= q1 and b <= q1: put((a, b), g1[(a, b)])
            if a >= q2 and b >= q2: put((a, b), g1[(a - q2, b - q2)] + p2 * a + p2 * b - p2 * q2 + 1)
            if a >= q1 and b <= q2: put((a, b), g2[(a - q1, b)] + p1 * b)
            if a <= q2 and b >= q1: put((a, b), g2[(a, b - q1)] + p1 * a)
    T = {}
    for x, s in vals.items():
        check(len(s) == 1, f"Lemma 4.1 inconsistent {p}/{q} at {x}"); T[x] = min(s)
    check(len(T) == (q + 1) ** 2, f"coverage {p}/{q}")
    TILES[(p, q)] = T; return T
def extend(p, q, R):
    """g on the window [-R, q+R]^2 by BFS with the translation rules (and their inverses)."""
    T = tile(p, q)
    if q == 1: p1, q1, p2, q2 = None, 0, None, 1
    else: (p1, q1), (p2, q2) = parents(p, q)
    if q == 1:   # g_{p,1} closed form
        return lambda x: x[0] * (x[0] - 1) // 2 + p * x[0] * x[1], None
    rules = [((0, -q), lambda x: -p * x[0]), ((q, q1), lambda x: p1 * x[0] + p * x[1] + q1 * p),
             ((-q, q2), lambda x: p2 * x[0] - p * x[1] - q * p2)]
    G = dict(T); dq = deque(T.keys())
    inwin = lambda x: -R <= x[0] <= q + R and -R <= x[1] <= q + R
    while dq:
        x = dq.popleft()
        for v, f in rules:
            y = (x[0] + v[0], x[1] + v[1]); val = G[x] + f(x)            # g(x+v) = g(x) + f(x)
            if inwin(y):
                if y in G: check(G[y] == val, f"translation rules inconsistent {p}/{q} at {y}")
                else: G[y] = val; dq.append(y)
            y = (x[0] - v[0], x[1] - v[1]); val = G[x] - f(y)            # g(x) = g(y) + f(y)
            if inwin(y):
                if y in G: check(G[y] == val, f"translation rules inconsistent {p}/{q} at {y}")
                else: G[y] = val; dq.append(y)
    return (lambda x: G[x]), (q1, p1, q2, p2)
def lap(g, x): return g((x[0] + 1, x[1])) + g((x[0] - 1, x[1])) + g((x[0], x[1] + 1)) + g((x[0], x[1] - 1)) - 4 * g(x)
def peel(Lp, Y):
    Y = set(Y); changed = True
    while changed:
        changed = False
        for x in list(Y):
            nb = sum(((x[0] + d[0], x[1] + d[1]) in Y) for d in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if Lp[x] - (nb - 4) > 1: Y.discard(x); changed = True
    return Y
n = 0; nonempty = 0
for q in range(1, Q + 1):
    for p in range(q):
        if gcd(p, q) != 1: continue
        n += 1
        g, par = extend(p, q, q + 4)
        A = [[F(1, q * q), F(p, q)], [F(p, q), F(0)]]
        qf = lambda v: (A[0][0] * v[0] * v[0] + 2 * A[0][1] * v[0] * v[1] + A[1][1] * v[1] * v[1]) / 2
        # cocycle on the lattice L = {v : A v integer}
        if q > 1:
            q1 = par[0]
            for v in [(0, q), (q, q1), (-q, par[2]), (q, q1 + q)]:
                Av = (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])
                check(Av[0].denominator == 1 and Av[1].denominator == 1, f"{v} not in L_pq for {p}/{q}")
                for x in [(0, 0), (1, 2), (q - 1, 1), (2, q - 1)]:
                    y = (x[0] + v[0], x[1] + v[1])
                    if all(-q - 4 <= c <= 2 * q + 4 for c in y):
                        check(g(y) == g(x) + x[0] * Av[0] + x[1] * Av[1] + g(v), f"cocycle {p}/{q} x={x} v={v}")
        Lp = {(a, b): lap(g, (a, b)) for a in range(-1, q + 2) for b in range(-1, q + 2)}
        check(max(Lp.values()) <= 1, f"Lap > 1 for {p}/{q}")
        check(all(Lp[(a, b)] == 1 for a in range(q + 1) for b in range(q + 1) if a in (0, q) or b in (0, q)), f"Lap != 1 on dE {p}/{q}")
        if q > 1:  # Lemma 4.2 moreover clause on the interior
            (p1, q1), (p2, q2) = parents(p, q)
            Es = [((0, q1), (0, q1)), ((q2, q), (q2, q)), ((q1, q), (0, q2)), ((0, q2), (q1, q))]
            def onbd(x, E):
                (a0, a1), (b0, b1) = E
                return a0 <= x[0] <= a1 and b0 <= x[1] <= b1 and (x[0] in (a0, a1) or x[1] in (b0, b1))
            for a in range(1, q):
                for b in range(1, q):
                    k = sum(onbd((a, b), E) for E in Es)
                    if k >= 2: check(Lp[(a, b)] == {2: 1, 3: 0, 4: -2}[k], f"Lemma 4.2 moreover {p}/{q} at {(a, b)}: k={k}, Lap={Lp[(a, b)]}")
        Lu = {x: v - (1 if MUT else 0) for x, v in Lp.items()}
        Y = peel(Lu, [(a, b) for a in range(1, q) for b in range(1, q)])
        if Y: nonempty += 1
        check(not Y, f"rigidity fails {p}/{q}")
        # witnesses (Lap <= 3) and normalisation m(C) = A_C + I
        e = lambda x: x[0] * (x[0] - 1) // 2 + x[1] * (x[1] - 1) // 2
        for a in range(q):
            for b in range(q):
                check(Lp[(a, b)] + 2 <= 3, "witness P_c")
        r = F(1, q * q); o = (F(1, q * q), F(2 * p, q))
        mC = [[(r + 2 + o[0]) / 2, o[1] / 2], [o[1] / 2, (r + 2 - o[0]) / 2]]
        check(mC == [[A[0][0] + 1, A[0][1]], [A[1][0], A[1][1] + 1]], "m(C) = A_C + I")
print(f"annals_ford_check: Q = {Q}, {n} Ford circles; mutation = {MUT}; tiles with nonempty peel residue: {nonempty}")
# ---------------- D1: the Prop. 4.3 reduction ----------------
p, q = 3, 8
g, _ = extend(p, q, 12)
# X = complement of two separate finite sets K, K' (single interior points far apart); X~ = complement of K only
K = {(3, 3)}; Kp = {(5, 5)}
Xc = K | Kp
def ind(S, x): return 1 if x in S else 0
def lap1c(Sc, x):   # Lap of the indicator of the COMPLEMENT of Sc
    return sum(1 - ind(Sc, (x[0] + d[0], x[1] + d[1])) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))) - 4 * (1 - ind(Sc, x))
z = (5, 4)          # in X, adjacent to K'
lX, lXt = lap1c(Xc, z), lap1c(K, z)
print(f"D1: at z={z} (in X, next to the removed component {Kp}): Lap 1_X~ = {lXt} > Lap 1_X = {lX}  -> printed inequality false: {lXt > lX}")
check(lXt > lX, "D1 counterexample")
# repaired statement: if Lap(g + 1_X) <= 1 then Lap(g + 1_X~) <= 1, i.e. Lap(g - 1_K) <= 1. Check on all small K, K'
# configurations inside one tile where the hypothesis holds (generic check of L13's argument):
ok = True
pts = [(a, b) for a in range(1, 7) for b in range(1, 7)]
for K_ in itertools.combinations(pts, 1):
    for Kp_ in itertools.combinations(pts, 2):
        Kc = set(K_); Kpc = set(Kp_)
        if Kc & Kpc: continue
        Xc_ = Kc | Kpc
        win = [(a, b) for a in range(0, 9) for b in range(0, 9)]
        hyp = all(lap(g, x) + lap1c(Xc_, x) <= 1 for x in win)
        if hyp and not all(lap(g, x) + lap1c(Kc, x) <= 1 for x in win): ok = False
print(f"D1 repair (Lap(g+1_X) <= 1 implies Lap(g+1_X~) <= 1) on all tested pairs: {ok}")
check(ok, "D1 repair")
# ---------------- D2: the Claim ----------------
p, q = 1, 3
g, _ = extend(p, q, 2)
Y = {(2, 2), (3, 2), (3, 3), (2, 3)}
x = (2, 2)
l1Y = sum(((x[0] + d[0], x[1] + d[1]) in Y) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))) - 4
val = lap(g, x) - l1Y
print(f"D2: q=3 counterexample: Lap g(2,2) = {lap(g, x)}, Lap 1_Y(2,2) = {l1Y}, difference {val} (Claim needs > 1): Claim false: {val <= 1}")
check(val <= 1, "D2 counterexample")
# hypotheses of the Claim, checked mechanically
(p1, q1), (p2, q2) = parents(p, q)
Es = [(range(0, q1 + 1), range(0, q1 + 1)), (range(q2, q + 1), range(q2, q + 1)), (range(q1, q + 1), range(0, q2 + 1)), (range(0, q2 + 1), range(q1, q + 1))]
def conn(S):
    S = set(S)
    if not S: return True
    st = [next(iter(S))]; seen = {st[0]}
    while st:
        u = st.pop()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            w = (u[0] + d[0], u[1] + d[1])
            if w in S and w not in seen: seen.add(w); st.append(w)
    return len(seen) == len(S)
box = [(a, b) for a in range(-2, q + 3) for b in range(-2, q + 3)]
inner = [(a, b) for a in range(1, q) for b in range(1, q)]
outer = Y - set(inner)
hyps = dict(subset=all(0 <= a <= q and 0 <= b <= q for a, b in Y), simply_connected=conn([z for z in box if z not in Y]),
            meets_interior=bool(Y & set(inner)), outer_connected=conn(outer),
            at_most_one_E=sum(any(a in E[0] and b in E[1] for a, b in outer) for E in Es) <= 1)
print(f"D2: Claim hypotheses for Y: {hyps}")
check(all(hyps.values()), "D2 hypotheses")
print("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
sys.exit(1 if FAIL else 0)
