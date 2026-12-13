"""WINDOW.md sec. 7: min-of-pieces upper barriers from L29's exact W = 600 piece records, exact integer check.

Barrier, U convention (U <= 0, Lap U <= 3; U* = X(X-L) + v_inf on cap rows, band below):
v = U - X(X - L) on cap rows; v is the least admissible half-strip function, so an upper barrier for v is an
upper barrier for U. Candidate: w_r = min(0, min_i F_i on D_i(r)), where F_i is record i's exact formula
(quadratic + periodic, extended to every cell) and D_i(r) its owned cells dilated by r (Chebyshev). The piece U = 0
(v = g(X)) is admissible everywhere and is the fallback for cells in no domain.
Checks, on the quarter with mirror extension (the grid is symmetric about col 299.5 and row 449.5):
  (A) Lap w <= 3 at every cell with designated-minimiser gluing (a minimiser whose 4 neighbours are all in its domain
      and whose own Lap is <= 3); w <= 0. If both hold, w >= U* (upper barrier), c <= readout.
  Reports violations, w - U* at the axis point (xc, y1 = floor(0.45 L)), and the readout bound on c.
usage: python3 piece_barrier.py pieces.json v600.bin [r1,r2,...]
"""
import sys, json, math
from fractions import Fraction as Fr
import numpy as np

d = json.load(open(sys.argv[1])); W = d['meta']['W']; L = W + 1
Hq, Wq = d['meta']['quarter_shape']
a = np.fromfile(sys.argv[2], dtype=np.int32); c = a.size // W; vcap = a.reshape(c, W).astype(np.int64)
assert c == d['meta']['c_last_nonband_row_Y']
X = np.arange(1, Wq + 1)[None, :]; Y = np.arange(1, Hq + 1)[:, None]
band = X * (X - L) + 0 * Y
Ustar = band.copy(); Ustar[:c, :] += vcap[:, :Wq]

def formula(rec):
    A = [Fr(t) for t in rec['A']]; be = [Fr(t) for t in rec['beta']]; ga = Fr(rec['gamma'])
    p = {tuple(map(int, k.split(','))): Fr(v) for k, v in (eval(rec['p']) if isinstance(rec['p'], str) else rec['p']).items()}
    ha, hb, hd = rec['lattice_hnf']
    rows = np.arange(Hq)[:, None] + 0 * np.arange(Wq)[None, :]; cols = 0 * rows + np.arange(Wq)[None, :]
    i = rows % ha; k = (rows - i) // ha; j = (cols - k * hb) % hd
    P = np.zeros((Hq, Wq), dtype=object)
    for (ii, jj), val in p.items(): P[(i == ii) & (j == jj)] = val
    Xo = X.astype(object); Yo = Y.astype(object)
    F = A[0] * Xo * Xo / 2 + A[2] * Xo * Yo + A[1] * Yo * Yo / 2 + be[0] * Xo + be[1] * Yo + ga + P
    Fi = np.vectorize(lambda t: t.numerator if t.denominator == 1 else None, otypes=[object])(F)
    assert not any(t is None for t in Fi.ravel()), 'non-integer formula value'
    return Fi.astype(np.int64)

owner = np.load(sys.argv[1].replace('pieces.json', 'owner.npz'))['owner']
recs = d['pieces']; Fs = [formula(r) for r in recs]
for r, F in zip(recs, Fs):
    m = owner == r['id']; assert (F[m] == Ustar[m]).all(), ('record does not reproduce U*', r['id'])

def ext(M):  # mirror-extend quarter by one cell right/bottom, pad left/top with sink 0
    E = np.zeros((Hq + 2, Wq + 2), dtype=M.dtype)
    E[1:-1, 1:-1] = M; E[1:-1, -1] = M[:, -1]; E[-1, 1:-1] = M[-1, :]
    return E

def dilate(m, r):
    out = m.copy()
    for _ in range(r):
        o = out.copy(); o[1:] |= out[:-1]; o[:-1] |= out[1:]; o[:, 1:] |= out[:, :-1]; o[:, :-1] |= out[:, 1:]
        o[1:, 1:] |= out[:-1, :-1]; o[1:, :-1] |= out[:-1, 1:]; o[:-1, 1:] |= out[1:, :-1]; o[:-1, :-1] |= out[1:, 1:]
        out = o
    return out

xc = min(W // 2 + 1, Wq); y1 = (45 * L) // 100   # even W: centre columns W/2, W/2+1 are equal by symmetry
rs = [int(t) for t in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0, 1, 2, 3, 5, 8, 12]
print(f'W={W} c={c} records={len(recs)} owned={int((owner >= 0).sum())} of {Hq * Wq}; axis point (xc,y1)=({xc},{y1})')
for r in rs:
    INF = np.int64(1) << 60
    cand = [np.zeros((Hq, Wq), dtype=np.int64)]; dom = [np.ones((Hq, Wq), bool)]
    for rec, F in zip(recs, Fs):
        D = dilate(owner == rec['id'], r); G = np.where(D, F, INF); cand.append(G); dom.append(D)
    St = np.stack(cand); w = St.min(0)
    # designated-minimiser check: some attaining piece with all 4 nbrs in its domain and own Lap <= 3
    ok = np.zeros((Hq, Wq), bool)
    for G, D in zip(cand, dom):
        Ge = ext(np.where(D, G, 0)); De = ext(D); De[0, :] = True; De[:, 0] = True   # sink cells always available
        lap = Ge[:-2, 1:-1] + Ge[2:, 1:-1] + Ge[1:-1, :-2] + Ge[1:-1, 2:] - 4 * Ge[1:-1, 1:-1]
        nb = De[:-2, 1:-1] & De[2:, 1:-1] & De[1:-1, :-2] & De[1:-1, 2:]
        ok |= (G == w) & D & nb & (lap <= 3)
    nbad = int((~ok).sum()); le0 = bool((w <= 0).all())
    exc = w - Ustar
    vax = int(w[y1 - 1, xc - 1] - band[y1 - 1, xc - 1]); vtrue = int(Ustar[y1 - 1, xc - 1] - band[y1 - 1, xc - 1])
    k = 0
    while k * (k + 1) // 2 < vax: k += 1
    print(f'r={r:2d}: designated-minimiser failures {nbad}, w<=0 {le0}, min(w-U*)={int(exc.min())}, '
          f'cells exact {int((exc == 0).sum())}; axis: w-v = {vax - vtrue} (v={vtrue}); readout bound c <= {y1 - 1 + k}'
          + ('  [VALID upper barrier]' if nbad == 0 and le0 else ''))

# ---- diagnostics for the last r: where and why the designated-minimiser test fails
if len(sys.argv) > 4 and sys.argv[4] == 'diag':
    bad = ~ok
    fb = (w == 0) & bad
    ys, xs = np.nonzero(bad)
    print(f'diag r={r}: failures {bad.sum()}, of which fallback (U=0, v=g) is the minimiser at {int(fb.sum())}')
    print('  by Y band:', [(y0, int(bad[y0:y0 + 50].sum())) for y0 in range(0, Hq, 50)])
    print('  by X band:', [(x0, int(bad[:, x0:x0 + 50].sum())) for x0 in range(0, Wq, 50)])
    print('  failures within 3 cells of the axis column:', int(bad[:, Wq - 3:].sum()),
          '; nearest failure to the axis point (Chebyshev):', int(np.max(np.abs(np.stack([ys - (y1 - 1), xs - (xc - 1)])), 0).min()))
    neg = (w - Ustar) < 0
    print('  cells with w < U* (piece dips below the solution):', int(neg.sum()))
