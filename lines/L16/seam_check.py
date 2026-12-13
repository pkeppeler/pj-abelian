"""Sec. 3.2 checks on the centre-column seam records written by hs.c (HS_SEAM=file).
Record: W c xc v(xc,0) v(xc,1) runs 'dxx:dyy:first:len' (U = B + v; dyy_U = dyy_v).
Checks per W: (a) moment identity g(xc) = sum j n_j, sum n_j = -1 - s0; (b) pattern n in {0,1,2}, a top block of 2s
with <= 1 non-2 row, then 1s with <= 1 zero row; (c) exact rule T(c) < R <= T(c+1), R = g(xc) - sum{j: n_j = 2};
(d) decomposition delta = -X + rho; (e) contiguous (v0,s0) model hit rate.
usage: python3 seam_check.py seam.tsv [more.tsv ...]
"""
import sys, math, collections
import numpy as np
h = 0.68139706993323; beta = 0.188939   # beta: L1 / model value, only used for the descriptive split in (d)
T = lambda n: n * (n + 1) // 2
recs = {}
for f in sys.argv[1:]:
    for line in open(f):
        p = line.split('\t')
        W, c, xc, v0, v1 = map(int, p[:5])
        recs[W] = (c, xc, v0, v1, [tuple(map(int, r.split(':'))) for r in p[5].split()])
cnt = collections.Counter(); Erat = []; X = {0: [], 1: []}; rho = {0: [], 1: []}; s0hit = [0, 0]
for W in sorted(recs):
    c, xc, v0, v1, runs = recs[W]
    if W < 3: continue
    n = {}
    for dxx, dyy, f, l in runs:
        for j in range(f, f + l): n[j] = dyy
    assert sorted(n) == list(range(1, c + 1))
    s0 = v1 - v0
    cnt['a_ok'] += (v0 == sum(j * n[j] for j in n) + (c + 1)) and (sum(n.values()) == -1 - s0)
    two = [j for j in n if n[j] == 2]; b = max(two, default=0)
    top = [j for j in range(1, b + 1) if n[j] != 2]; bot = [j for j in range(b + 1, c + 1) if n[j] != 1]
    pat = set(n.values()) <= {0, 1, 2} and len(top) <= 1 and all(n[j] == 1 for j in top) and len(bot) <= 1 and all(n[j] == 0 for j in bot)
    cnt['b_ok'] += pat; cnt[f'Ydef={len(top)},Pdef={len(bot)}'] += 1
    R = v0 - sum(two)
    cnt['c_ok'] += T(c) < R <= T(c + 1)
    cnt['c_formula_ok'] += c == math.ceil(math.sqrt(2 * R + 0.25) - 0.5) - 1
    if W >= 200:
        L = W + 1; ys = int(0.45 * L)
        # v(xc, y) from the bottom: v(c+1) = 0, v(c) = 1, v(y-1) = 2 v(y) - v(y+1) + n_y
        a, bnext = 1, 0
        for y in range(c, ys, -1):
            a, bnext = 2 * a - bnext + n[y], a
        Erat.append((a - (h * L - ys) ** 2 / 2) / L)
        assert all(n[j] in (0, 1) for j in range(ys, c + 1)), W
        L = W + 1; x = (sum(two) - beta ** 2 * L * L / 2) / (h * L)
        X[W % 2].append(x); rho[W % 2].append(c - h * L + x)
    # contiguous model from (v0, s0)
    cands = set()
    for cc in range(int(0.6 * W), int(0.75 * W) + 3):
        for k in (0, 1):
            bb = -1 - s0 - cc + k
            if 0 <= bb <= cc:
                rem = T(cc + 1) + T(bb) - v0
                if (k == 0 and rem == 0) or (k == 1 and bb < rem <= cc): cands.add(cc)
    s0hit[0] += cands == {c}; s0hit[1] += 1
N = sum(1 for W in recs if W >= 3)
print(f'records W>=3: {N}, W range {min(recs)}..{max(recs)}')
for k in ['a_ok', 'b_ok', 'c_ok', 'c_formula_ok']: print(f'  {k}: {cnt[k]} / {N}')
print('  defect counts:', {k: v for k, v in cnt.items() if k.startswith('Ydef')})
for par in (0, 1):
    if X[par]:
        print(f'  W>=200 parity {par}: X in [{min(X[par]):.3f}, {max(X[par]):.3f}], rho in [{min(rho[par]):.3f}, {max(rho[par]):.3f}]')
print(f'  W>=200: rows 0.45L..c have n in {{0,1}} (N2, K<=1): all; (v(xc,0.45L) - Q)/L in [{min(Erat):.4f}, {max(Erat):.4f}]')
print(f'  contiguous (v0,s0) model exact: {s0hit[0]} / {s0hit[1]}')
