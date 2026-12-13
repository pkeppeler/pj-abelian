"""Orchestrator check of the inputs the diamond reduction needs (Annals Lemma 4.5 / 4.6, second clause), k <= K:
 (a) T_k + L_k covers Z^2 (every residue class mod L_k = <(0, -2k), (k+1, k)>, |det| = 2k(k+1), meets T_k) and the
     interiors T_k^0 + v are pairwise disjoint (T_k^0 has distinct residues). Tiles overlap only along their webs,
     as the Ford squares [0, q]^2 do;
 (b) the three translation rules of Lemma 4.5 give consistent values of g_k at every point within distance 1 of T_k
     (all ways of reaching the point from T_k by one rule agree);
 (c) Lap g_k = 1 on T_k minus T_k^0 (Lemma 4.6), computed from (b);
 (d) the web R_k = T_k minus T_k^0 is 4-connected and meets each of its six neighbouring translates in a 4-adjacent
     pair or a common point, so the union of the web over L_k is connected.
Usage: python3 diamond_web.py [K=60]. Exit 1 on failure."""
import sys
K = int(sys.argv[1]) if len(sys.argv) > 1 else 60
def T(k):  return {(a, b) for a in range(-k, k + 1) for b in range(0, 2 * k + 1)
                   if max(abs(a), abs(b - k), abs(a) + abs(b - k) - 1) <= k}
def T0(k): return {(a, b) for a in range(-k, k + 1) for b in range(0, 2 * k + 1) if abs(a) + abs(b - k) <= k - 1}
def g0(x): return abs(x[0]) * (abs(x[0]) - 1) // 2 - (x[0] - x[1]) ** 2 // 4
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
fail = 0
for k in range(1, K + 1):
    Tk, Z = T(k), T0(k); R = Tk - Z
    rules = [((0, -2 * k), lambda x: -k * x[0] + (k - 1) * x[1] - k * (k - 2)),
             ((k + 1, k),  lambda x: k * x[0] + x[1] + k * (k + 1) // 2),
             ((-k - 1, k), lambda x: -k * x[1] - k * (k + 1) // 2)]
    # (a) tiling
    det = abs(0 * k - (-2 * k) * (k + 1))
    def red(x):  # reduce mod L_k: canonical form via the basis (0,-2k), (k+1,k)
        a, b = x; t = a // (k + 1); a -= t * (k + 1); b -= t * k; return (a, b % (2 * k))
    if len({red(x) for x in Tk}) != det or len({red(x) for x in Z}) != len(Z): fail += 1; print('FAIL tiling', k)
    # (b) values near T_k
    G = {x: g0(x) for x in Tk}; ext = {}
    near = {(x[0] + d[0], x[1] + d[1]) for x in Tk for d in N4} - Tk
    for y in near:
        vals = set()
        for u, f in rules:
            x = (y[0] - u[0], y[1] - u[1])
            if x in Tk: vals.add(G[x] + f(x))          # y = x + u
            x = (y[0] + u[0], y[1] + u[1])
            if x in Tk: vals.add(G[x] - f(y))          # x = y + u
        if len(vals) != 1: fail += 1; print('FAIL ext', k, y, vals); continue
        ext[y] = vals.pop()
    G.update(ext)
    # (c) Lap = 1 on the web
    for x in R:
        L = sum(G[(x[0] + d[0], x[1] + d[1])] for d in N4) - 4 * G[x]
        if L != 1: fail += 1; print('FAIL web lap', k, x, L)
    # (d) web connected, touching its translates
    start = next(iter(R)); seen = {start}; st = [start]
    while st:
        x = st.pop()
        for d in N4:
            y = (x[0] + d[0], x[1] + d[1])
            if y in R and y not in seen: seen.add(y); st.append(y)
    if seen != R: fail += 1; print('FAIL web connected', k)
    for u in [(0, -2 * k), (k + 1, k), (-k - 1, k), (0, 2 * k), (-k - 1, -k), (k + 1, -k)]:
        Ru = {(x[0] + u[0], x[1] + u[1]) for x in R}
        if not any((x[0] + d[0], x[1] + d[1]) in Ru for x in R for d in N4 + ((0, 0),)):
            fail += 1; print('FAIL web touch', k, u)
print(f'diamond k = 1..{K}: tiling, consistent extension, Lap = 1 on the web, web connected and touching its 6 translates')
print('RESULT:', 'PASS' if fail == 0 else f'FAIL ({fail})')
sys.exit(1 if fail else 0)
