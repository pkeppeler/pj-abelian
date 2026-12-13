"""R14 sec. 13: independent numerical check of L30 WINDOW.md's [proved] lemmas, with my own least solver (nothing from lines/).
Least v >= 0 on {1..W} x {1..D}, v(x,0) = g(x) = x(L-x), v = 0 on columns 0, W+1 and on row D+1, Lap v <= 1:
Kleene iteration from 0 of v(p) <- max(v(p), ceil((sum of neighbours - 1)/4)) (least fixed point), D enlarged until the
last rows vanish. Checks, every W in range:
  L1   rows increase toward the centre, v(x,y) <= v(2a+1-x,y) for all a with 2a+1 <= L, x <= a
  C5   m(y) = y + k(v(xc,y)) nonincreasing on 1..c, min = c + 1, v(xc,c) = 1, v(xc,y) >= T(c-y)+1
  L4   for every y1 and m = m(y1): v <= F_m on rows >= y1
  B    baseline barriers: c < L/sqrt2 + 1, and the lower barrier o = g - s y + 3T(y) satisfies o <= v on rows 1..Y, c >= Y
  N2'  where (N2') holds at y* = floor(0.45 L), the exact readout c = y* - 1 + k(v(xc,y*)) (reported)
Usage: python3 -I r14_window.py WMIN WMAX"""
import sys, math
import numpy as np
def T(k): return k * (k + 1) // 2
def kk(V):
    k = max(0, int(math.isqrt(max(0, 2 * V))) - 2)
    while T(k) < V: k += 1
    return k
def least(W, D):
    L = W + 1
    g = np.array([x * (L - x) for x in range(0, W + 2)], dtype=np.int64)
    v = np.zeros((W + 2, D + 2), dtype=np.int64)   # [x, y], x = 0..W+1, y = 0..D+1
    v[:, 0] = g
    while True:
        s = v[:-2, 1:-1] + v[2:, 1:-1] + v[1:-1, :-2] + v[1:-1, 2:]
        new = np.maximum(v[1:-1, 1:-1], -((-(s - 1)) // 4))
        if np.array_equal(new, v[1:-1, 1:-1]): return v
        v[1:-1, 1:-1] = new
def solve(W):
    D = int(0.75 * (W + 1)) + 4
    while True:
        v = least(W, D)
        if not v[:, D - 1:D + 1].any(): return v
        D += 8
def check(W):
    L = W + 1; v = solve(W); xc = W // 2 + 1
    rows = [y for y in range(1, v.shape[1]) if v[1:-1, y].any()]
    c = max(rows); bad = []
    # Lap <= 1 and v >= 0 sanity
    lap = v[:-2, 1:-1] + v[2:, 1:-1] + v[1:-1, :-2] + v[1:-1, 2:] - 4 * v[1:-1, 1:-1]
    if lap.max() > 1 or v.min() < 0: bad.append("not admissible")
    # L1
    for a in range(1, (L - 1) // 2 + 1):
        for x in range(1, a + 1):
            if (v[x, 1:] > v[2 * a + 1 - x, 1:]).any(): bad.append(("L1", a, x)); break
    # C5
    m = {y: y + kk(int(v[xc, y])) for y in range(1, c + 1)}
    if any(m[y + 1] > m[y] for y in range(1, c)): bad.append("m not nonincreasing")
    if min(m.values()) != c + 1 or v[xc, c] != 1: bad.append("min m != c+1")
    if any(v[xc, y] < T(c - y) + 1 for y in range(1, c + 1)): bad.append("half of N2")
    # L4
    for y1 in range(1, c + 1):
        mm = m[y1]
        F = np.array([T(mm - y) if y <= mm else 0 for y in range(v.shape[1])])
        if (v[1:-1, y1:] > F[y1:]).any(): bad.append(("L4", y1)); break
    # B
    if not c < L / math.sqrt(2) + 1: bad.append("upper baseline")
    gx = xc * (L - xc)
    s = 0
    while min(gx - s * y + 3 * T(y) for y in range(0, 4 * L)) > 0: s += 1
    Y = next(y for y in range(1, 4 * L) if gx - s * y + 3 * T(y) <= 0) - 1
    o = lambda x, y: x * (L - x) - s * y + 3 * T(y)
    if any(o(x, y) > v[x, y] for x in range(1, W + 1) for y in range(1, Y + 1)): bad.append("o <= v fails")
    if not c >= Y: bad.append("c >= Y fails")
    if not Y <= 2 * s / 3 - 1: bad.append("wall range")
    ys = int(0.45 * L)
    n2p = v[xc, ys] <= T(c + 1 - ys)
    readout = (c == ys - 1 + kk(int(v[xc, ys])))
    return c, Y, s, n2p, readout, bad
lo, hi = int(sys.argv[1]), int(sys.argv[2])
tot = 0; nb = 0
for W in range(lo, hi + 1):
    c, Y, s, n2p, ro, bad = check(W); tot += 1; nb += bool(bad)
    if True:
        print(f"W={W}: c={c} (c/L={c/(W+1):.3f}), lower baseline Y={Y} (Y/L={Y/(W+1):.3f}), N2' at y*={n2p}, readout={ro}, problems={bad}")
print(f"RESULT {'PASS' if nb == 0 else 'FAIL'}: {tot} widths, {nb} with problems")
