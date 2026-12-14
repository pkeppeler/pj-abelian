"""PREREG_ladder.md test on L31's data/table.tsv. usage: python3 ladder_sum.py table.tsv"""
import sys
import numpy as np
rows = []
hdr = None
for line in open(sys.argv[1]):
    if line.startswith('#'): continue
    p = line.rstrip('\n').split('\t')
    if hdr is None: hdr = p; continue
    rows.append(dict(zip(hdr, p)))
def num(r, k):
    v = r.get(k, '-'); return None if v in ('-', '', None) else int(v)
sel = []
for r in rows:
    W = int(r['W'])
    if W < 200: continue
    a = [num(r, f'Y{k}_a') for k in range(6)]; b = [num(r, f'Y{k}_b') for k in range(6)]
    if any(t is None for t in a + b): continue
    sel.append((W, int(r['s0']), a, b))
print(f'widths used (W >= 200, tangent Y cells at levels 0..5): {len(sel)}, W {sel[0][0]}..{sel[-1][0]}')
L = np.array([w + 1 for w, *_ in sel], float)
def spread(y):
    y = np.asarray(y, float); A = np.stack([L, np.ones_like(L)], 1); c, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ c; return r.max() - r.min()
for k in range(1, 6):
    print(f'  Q1 level {k}: spread of e_k (a_k residual) = {spread([t[2][k] for t in sel]):.2f}, '
          f'b_k residual spread = {spread([t[3][k] for t in sel]):.2f}')
print(f'  Q2: s0 residual spread = {spread([t[1] for t in sel]):.2f}')
# Q3: identity at every K where the chain law holds at levels 0..K-1
fails = 0; checked = 0; chain_ok = {K: 0 for K in range(1, 6)}
for W, s0, a, b in sel:
    for K in range(1, 6):
        if all(b[k] - b[k + 1] == (a[k] + a[k + 1] + 1) // 2 and (a[k] + a[k + 1] + 1) % 2 == 0 for k in range(K)):
            chain_ok[K] += 1; checked += 1
            val = b[K] + sum((a[k] + a[k + 1] + 1) // 2 for k in range(K)) + 1
            # equivalently s0 = b_0 + 1 when K = 0; compare the stated identity
            if val != b[0] + 1: fails += 1
print(f'  Q3: chain law holds down to level K in {chain_ok} widths; telescoped value == b_0 + 1 always: '
      f'{checked - fails}/{checked}')
print(f'  s0 vs b_0 + 1 (Y0 tangent row): equal in {sum(1 for W, s0, a, b in sel if s0 == b[0] + 1)}/{len(sel)}; '
      f's0 vs L31 K=1 form b_1 + (a_0 + a_1 + 1)/2 + 1: '
      f'{sum(1 for W, s0, a, b in sel if (a[0] + a[1] + 1) % 2 == 0 and s0 == b[1] + (a[0] + a[1] + 1) // 2 + 1)}/{len(sel)}')
