"""WINDOW.md sec. 8: what the Y0-P0 rung at S(0) forces on Y0's data (b, yd). Exact integer enumeration.

Centre-column model (L16 sec. 3.2, notation of cW.tsv): n_j = dyy v(xc, j) is
  2 on rows 1..b, except n_yd = 1 (yd = 0: no Y defect);   1 on rows b+1..c, except n_pd = 0 (pd = 0: none);
  n_{c+1} = 1.
Identities [proved, L16]: g(xc) = sum_{j=1}^{c+1} j n_j and s0 = v(xc,1) - g(xc) = -1 - sum_{j=1}^{c} n_j.

Rung lemma [proved, WINDOW.md sec. 8]: the zero saddle of (Y0 lower cell) - (P0 upper cell) is equivalent to the two
cells agreeing on two consecutive axis rows. Given the pattern above, that holds automatically at rows (b, b+1).
So the rung adds no equation beyond the pattern itself. This script measures what the pattern plus each extra datum
leaves free:
  S1: (b', yd') with b' in b +- 12 and yd' in {0} u [1, b'] such that some (c', pd') solves the g-identity
      (rung + identity only; s0 free);
  S2: (b', c', pd') with the TRUE s0 and yd (Y0's own cell, i.e. its top slope and defect) solving both identities;
  S3: as S2, but yd' free too (s0 only).
usage: python3 rung_check.py cW.tsv [W1,W2,...] [--dump W:v.bin ...]   (default 600,1000)
"""
import sys
import numpy as np


def T(k): return k * (k + 1) // 2


def profile_sums(b, yd, c, pd):
    """(sum_{j<=c+1} j n_j, sum_{j<=c} n_j) for the pattern; None if the pattern is malformed"""
    if not (0 <= yd <= b < c) or (yd and yd > b) or (pd and not (b < pd <= c)):
        return None
    S1 = 2 * T(b) - yd + (T(c) - T(b)) - pd + (c + 1)
    S0 = 2 * b - (1 if yd else 0) + (c - b) - (1 if pd else 0)
    return S1, S0


def solve_c_pd(g, b, yd):
    """all (c, pd) with the g-identity: T(c+1) + T(b) - yd - pd = g, pd in {0} u (b, c]"""
    out = []
    R = g - T(b) + yd
    c = 0
    while T(c + 1) < R: c += 1
    for cc in (c - 1, c, c + 1):
        if cc <= b: continue
        pd = T(cc + 1) - R
        if pd == 0 or b < pd <= cc: out.append((cc, pd))
    return out


def axis_from_dump(W, fn):
    a = np.fromfile(fn, dtype=np.int32); c = a.size // W; a = a.reshape(c, W).astype(np.int64)
    xc = W // 2 + 1; col = [xc * (W + 1 - xc)] + [int(a[y - 1, xc - 1]) for y in range(1, c + 1)] + [0, 0]
    n = {j: col[j - 1] + col[j + 1] - 2 * col[j] for j in range(1, c + 1)}
    b = max(j for j in n if n[j] == 2)
    yd = next((j for j in range(1, b + 1) if n[j] != 2), 0)
    pd = next((j for j in range(b + 1, c + 1) if n[j] != 1), 0)
    return dict(c=c, b=b, yd=yd, pd=pd, s0=col[1] - col[0], g=col[0], n=n)


rows = {}
args = sys.argv[1:]
cw = args[0]
for line in open(cw):
    if line.startswith('#') or line.startswith('W'): continue
    p = line.split('\t')
    try:
        W, c, MY, b, yd, pd, s0 = map(int, p[:7])
    except ValueError:
        continue
    rows[W] = dict(c=c, b=b, yd=yd, pd=pd, s0=s0)
Ws = [int(t) for t in args[1].split(',')] if len(args) > 1 and not args[1].startswith('--') else [600, 1000]
if '--dump' in args:
    for t in args[args.index('--dump') + 1:]:
        w, f = t.split(':'); rows[int(w)] = axis_from_dump(int(w), f)
        if int(w) not in Ws: Ws.append(int(w))
for W in Ws:
    r = rows[W]; xc = W // 2 + 1; g = xc * (W + 1 - xc)
    c, b, yd, pd, s0 = r['c'], r['b'], r['yd'], r['pd'], r['s0']
    ps = profile_sums(b, yd, c, pd)
    assert ps is not None and ps[0] == g and ps[1] == -1 - s0, ('table row violates the identities', W, ps, g, s0)
    S1 = [(bb, yy) for bb in range(b - 12, b + 13) for yy in [0] + list(range(1, bb + 1)) if solve_c_pd(g, bb, yy)]
    S2 = [(bb, cc, pp) for bb in range(b - 12, b + 13) for cc, pp in solve_c_pd(g, bb, yd)
          if profile_sums(bb, yd, cc, pp) and profile_sums(bb, yd, cc, pp)[1] == -1 - s0]
    S3 = [(bb, yy, cc, pp) for bb in range(b - 12, b + 13) for yy in [0] + list(range(1, bb + 1))
          for cc, pp in solve_c_pd(g, bb, yy) if profile_sums(bb, yy, cc, pp)[1] == -1 - s0]
    cs3 = sorted({t[2] for t in S3})
    print(f'W={W}: true (b, yd, c, pd, s0) = ({b}, {yd}, {c}, {pd}, {s0})')
    print(f'  S1 rung+identity, s0 free: {len(S1)} survivors (b, yd) in the window b+-12; '
          f'c ranges over {sorted({cc for bb, yy in S1 for cc, _ in solve_c_pd(g, bb, yy)})[:3]}...'
          f'{sorted({cc for bb, yy in S1 for cc, _ in solve_c_pd(g, bb, yy)})[-3:]}')
    print(f'  S2 with true (s0, yd): {len(S2)} survivors {S2}')
    print(f'  S3 with true s0, yd free: {len(S3)} survivors; their c values {cs3}')
