"""WINDOW.md sec. 6: min-of-pieces upper barriers from L29's exact piece records, exact integer check.

U convention (full W x H grid, U = 0 on the sink): U is admissible iff Lap U <= 3 on the grid; U* is the least
admissible function, and on cap rows U* = X(X - L) + v_inf (Lean band_row_iff). So any w with Lap w <= 3 on the grid
(and w >= 0 on the sink) satisfies w >= U*, and the readout (sec. 1.2) bounds c from w's value at one axis point.

Candidate: w_r = min(0, min_i F_i on D_i(r)). F_i is record i's exact formula (integer quadratic + periodic part,
evaluated in exact integer arithmetic and checked to reproduce U* on its owned cells). D_i(r) is its owned set dilated
by r (Chebyshev). U = 0 is admissible everywhere and serves as the fallback.
Test: Lap w <= 3 at every quarter cell, with the grid's mirror symmetry for neighbours across the quarter edges
(a centre column for odd W; a doubled centre for even W, and the same for rows). Reports:
* the cells with Lap w > 3;
* how many of them touch an unowned cell (owner -1);
* min(w - U*);
* w - v at the axis point (xc, y1 = floor(0.45 L)), and the readout bound on c.
usage: python3 piece_barrier.py pieces.json owner.npz v<W>.bin [r1,r2,...] [save_violations.npy]
"""
import sys, json, math
from fractions import Fraction as Fr
import numpy as np
from scipy.ndimage import maximum_filter


def val(t):
    return eval(t) if isinstance(t, str) and t[:1] in '[{' else t


d = json.load(open(sys.argv[1])); meta = d['meta']; W = int(meta['W']); H = int(meta['H']); L = W + 1
Hq, Wq = meta['quarter_shape']
owner = np.load(sys.argv[2])['owner'].astype(np.int64)
a = np.fromfile(sys.argv[3], dtype=np.int32); c = a.size // W; vcap = a.reshape(c, W).astype(np.int64)
assert c == int(meta['c_last_nonband_row_Y']), (c, meta['c_last_nonband_row_Y'])
Xg = np.arange(1, Wq + 1)[None, :]; Yg = np.arange(1, Hq + 1)[:, None]
band = Xg * (Xg - L) + 0 * Yg
Ustar = band.copy(); Ustar[:c, :] += vcap[:, :Wq]


def evaluate(rec, r0, r1, c0, c1):
    """exact integer values of record rec on quarter rows r0..r1-1, cols c0..c1-1"""
    A = [Fr(t) for t in val(rec['A'])]; be = [Fr(t) for t in val(rec['beta'])]; ga = Fr(val(rec['gamma']))
    p = {tuple(map(int, k.split(','))): Fr(v) for k, v in val(rec['p']).items()}
    ha, hb, hd = [int(t) for t in val(rec['lattice_hnf'])]
    coef = [A[0] / 2, A[2], A[1] / 2, be[0], be[1], ga] + list(p.values())
    D = 1
    for q in coef: D = D * q.denominator // math.gcd(D, q.denominator)
    rows = np.arange(r0, r1)[:, None] + 0 * np.arange(c0, c1)[None, :]; cols = 0 * rows + np.arange(c0, c1)[None, :]
    X = cols + 1; Y = rows + 1
    i = rows % ha; k = (rows - i) // ha; j = (cols - k * hb) % hd
    P = np.zeros(rows.shape, dtype=np.int64)
    for (ii, jj), pv in p.items(): P[(i == ii) & (j == jj)] = int(pv * D)
    Fd = (int(A[0] / 2 * D) * X * X + int(A[2] * D) * X * Y + int(A[1] / 2 * D) * Y * Y
          + int(be[0] * D) * X + int(be[1] * D) * Y + int(ga * D) + P)
    assert (Fd % D == 0).all(), 'non-integer formula value'
    return Fd // D


def ext(M):  # neighbours: sink 0 on top/left, mirror across the right/bottom quarter edges
    E = np.zeros((Hq + 2, Wq + 2), dtype=M.dtype)
    E[1:-1, 1:-1] = M
    E[1:-1, -1] = M[:, -2] if W % 2 == 1 else M[:, -1]     # odd W: quarter ends at the centre column X = (W+1)/2
    E[-1, 1:-1] = M[-2, :] if H % 2 == 1 else M[-1, :]
    return E


recs = d['pieces']; ids = [int(val(r['id'])) for r in recs]
boxes = [[int(t) for t in val(r['bbox_rowcol'])] for r in recs]
for rec, rid, (b0, b1, b2, b3) in zip(recs, ids, boxes):
    F = evaluate(rec, b0, b1 + 1, b2, b3 + 1); m = owner[b0:b1 + 1, b2:b3 + 1] == rid
    assert (F[m] == Ustar[b0:b1 + 1, b2:b3 + 1][m]).all(), ('record does not reproduce U*', rid)

xc = min(W // 2 + 1, Wq); y1 = (45 * L) // 100
rs = [int(t) for t in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0, 2, 5, 10]
unowned = owner < 0
touch = maximum_filter(unowned, size=3, mode='nearest')
print(f'W={W} H={H} c={c} records={len(recs)} owned={int((~unowned).sum())} of {Hq * Wq} '
      f'({(~unowned).mean():.3f}); axis point (xc,y1)=({xc},{y1}), owner there: {owner[y1 - 1, xc - 1]}')
for r in rs:
    w = np.zeros((Hq, Wq), dtype=np.int64)
    for rec, rid, (b0, b1, b2, b3) in zip(recs, ids, boxes):
        r0, r1, c0, c1 = max(0, b0 - r), min(Hq, b1 + r + 1), max(0, b2 - r), min(Wq, b3 + r + 1)
        Dm = owner[r0:r1, c0:c1] == rid
        if r: Dm = maximum_filter(Dm, size=2 * r + 1, mode='constant', cval=False)
        F = evaluate(rec, r0, r1, c0, c1)
        sub = w[r0:r1, c0:c1]; np.minimum(sub, np.where(Dm, F, 0 if False else np.iinfo(np.int64).max), out=sub)
    E = ext(w); lap = E[:-2, 1:-1] + E[2:, 1:-1] + E[1:-1, :-2] + E[1:-1, 2:] - 4 * w
    bad = lap > 3; nb = int(bad.sum())
    exc = w - Ustar
    vax = int(w[y1 - 1, xc - 1] - band[y1 - 1, xc - 1]); vtrue = int(Ustar[y1 - 1, xc - 1] - band[y1 - 1, xc - 1])
    k = 0
    while k * (k + 1) // 2 < vax: k += 1
    print(f'r={r:2d}: Lap w > 3 at {nb} cells ({nb / (Hq * Wq):.4f} of quarter, {nb / L:.2f} per L), '
          f'of which next to an unowned cell: {int((bad & touch).sum())}; min(w-U*)={int(exc.min())}, '
          f'cells with w<U*: {int((exc < 0).sum())}; axis: w-v = {vax - vtrue}; readout c <= {y1 - 1 + k} (true {c})'
          + ('  [VALID upper barrier]' if nb == 0 else ''), flush=True)
    if len(sys.argv) > 5:
        np.save(sys.argv[5].replace('.npy', f'_r{r}.npy'), bad); np.save(sys.argv[5].replace('.npy', f'_w_r{r}.npy'), w)
