"""WINDOW.md sec. 2: check (N2') and the one-point readout on certified v_inf.

(N2') at row y1:  v(xc, y1) <= T(c + 1 - y1),  T(k) = k(k+1)/2.
Readout [proved, sec. 1, Lemma 5/Cor. 6]:  c <= y1 - 1 + k(v(xc, y1)) always, with equality under (N2');
k(V) = least k >= 0 with T(k) >= V.
For each W: y_top = least y1 >= 1 such that (N2') holds at y1 (then it holds at every row below, Lemma 4);
checks (N2') at y* = floor(0.45 L) and the readout at y* and at y_top. All integer arithmetic.

Inputs: L16 seam records (hs.c with HS_SEAM=file: W c xc v(xc,0) v(xc,1) runs dxx:dyy:first:len), and/or
dumps v<W>.bin (int32, rows 1..c). usage: python3 n2_check.py [--seam seam.tsv ...] [--dump W:file ...]   (no args: scans W = 3..300 itself)
"""
import sys, math


def T(k): return k * (k + 1) // 2


def kinv(V):
    k = max(0, math.isqrt(2 * max(V, 0)) - 1)
    while T(k) < V: k += 1
    return k


def check(W, c, col):  # col[y] = v(xc, y), y = 0..c+1
    L = W + 1; ys = (45 * L) // 100
    ok_ys = col[ys] <= T(c + 1 - ys)
    ytop = next(y for y in range(1, c + 2) if all(col[z] <= T(c + 1 - z) for z in range(y, c + 2)))
    up_ys = c <= ys - 1 + kinv(col[ys])
    eq_ys = c == ys - 1 + kinv(col[ys])
    eq_top = c == ytop - 1 + kinv(col[ytop])
    m = [y + kinv(col[y]) for y in range(1, c + 1)]          # Lemma 4: nonincreasing, min = c + 1
    mono = all(m[i] >= m[i + 1] for i in range(len(m) - 1)) and min(m) == c + 1
    return ok_ys and mono, ytop, up_ys, eq_ys, eq_top


def from_seam(line):
    p = line.split('\t'); W, c, xc, v0, v1 = map(int, p[:5])
    n = {}
    for r in p[5].split():
        dxx, dyy, f, l = map(int, r.split(':'))
        for j in range(f, f + l): n[j] = dyy
    col = [0] * (c + 3); col[c] = 1
    for y in range(c, 0, -1): col[y - 1] = 2 * col[y] - col[y + 1] + n[y]
    assert col[0] == v0 and col[1] == v1, W
    return W, c, col


def from_dump(W, fn):
    import numpy as np
    a = np.fromfile(fn, dtype=np.int32); c = a.size // W; a = a.reshape(c, W)
    xc = W // 2 + 1
    col = [xc * (W + 1 - xc)] + [int(a[y - 1, xc - 1]) for y in range(1, c + 1)] + [0, 0]
    assert all(int(a[y - 1].max()) == col[y] for y in range(1, c + 1)), 'row max not at centre'
    return W, c, col


recs = []
args = sys.argv[1:]; mode = None
if not args:   # self-contained default: certified scan W = 3..300 with L16's hs.c
    import os, subprocess, tempfile
    here = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix='l30n2_')
    subprocess.run(['gcc', '-O2', '-o', tmp + '/hs', here + '/../L16/hs.c', '-lm'], check=True)
    subprocess.run([tmp + '/hs', 'scan', '3', '300', '0.75', tmp + '/o.tsv'], check=True, capture_output=True,
                   env=dict(os.environ, HS_SEAM=tmp + '/seam.tsv'))
    args = ['--seam', tmp + '/seam.tsv']
for t in args:
    if t in ('--seam', '--dump'): mode = t; continue
    if mode == '--seam':
        recs += [from_seam(l) for l in open(t) if l.strip()]
    else:
        w, f = t.split(':'); recs.append(from_dump(int(w), f))
bad = []; n = 0; worst = 0
for W, c, col in recs:
    if W < 20: continue
    n += 1
    ok_ys, ytop, up_ys, eq_ys, eq_top = check(W, c, col)
    worst = max(worst, ytop / (W + 1))
    if not (ok_ys and up_ys and eq_ys and eq_top): bad.append((W, ok_ys, ytop, up_ys, eq_ys, eq_top))
print(f'widths checked (W >= 20): {n}, W range {min(r[0] for r in recs)}..{max(r[0] for r in recs)}')
print(f"(N2') at y* = floor(0.45L), m(y) = y + k(v(xc,y)) nonincreasing with min c+1, readout c = y*-1+k(v(xc,y*)) and c = y_top-1+k(v(xc,y_top)): failures {len(bad)}")
print(f'max over W of y_top/L (highest row from which the readout is exact): {worst:.4f}')
for b in bad[:20]: print('  FAIL', b)
