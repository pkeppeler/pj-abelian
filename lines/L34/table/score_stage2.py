"""Stage-2 scoring for the table extension (lines/L34/PREREG_table_stage2.md). Fixed before the block was read.

usage: python3 score_stage2.py EXT.tsv [--block A B] [--train-max M]
  EXT.tsv   table in the column format of lines/L28/data/c_W.tsv (W c MY R ydef pdef ...), covering the block
  defaults  block 4301..4800, training widths 200..3800 (from lines/L28/data/c_W.tsv only)
Calibration mode: pass lines/L28/data/c_W.tsv as EXT with e.g. --block 3301 3800 --train-max 2800; the output must
match the row A = 3301 of lines/L34/anatomy/E_out.txt.
"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'anatomy'))
from lib import h, beta, load_cw            # h, beta: floats from 200-bit enclosures of the cubic root
from sumrule import c_from_sigma

XI = 0.291102                               # continuum wall-touch constant of Y_-1 (lines/L2, lines/L6)
T = lambda n: n * (n + 1) // 2

def load(path):
    rows = {}
    with open(path) as f:
        hdr = f.readline().split()
        for line in f:
            p = line.split()
            rows[int(p[0])] = dict(zip(hdr, map(int, p)))
    return rows

def main():
    a = sys.argv[1:]
    ext = load(a[0]); A, B, M = 4301, 4800, 3800
    if '--block' in a: i = a.index('--block'); A, B = int(a[i + 1]), int(a[i + 2])
    if '--train-max' in a: M = int(a[a.index('--train-max') + 1])
    assert M < A, 'training must end below the block'
    base = load_cw()
    tab = {W: base[W] for W in range(200, M + 1)}
    for W in range(A - 1, B + 1):
        r = ext[W]; assert r['MY'] >= 0, ('no seam record', W)
        tab[W] = r
    def feats(Ws):
        Ws = np.array(Ws); L = Ws + 1; par = Ws % 2
        c = np.array([tab[W]['c'] for W in Ws]); MY = np.array([tab[W]['MY'] for W in Ws])
        yd = np.array([tab[W]['ydef'] for W in Ws])
        Sig = np.sqrt(2 * MY + 0.25) - 0.5 + c + 0.5 - (h + beta) * L
        p1 = np.floor(h * L - np.where(par == 0, 0.20, 0.01)).astype(int)
        b = np.array([(math.isqrt(8 * (int(m) + int(y)) + 1) - 1) // 2 for m, y in zip(MY, yd)])
        return dict(W=Ws, L=L, par=par, c=c, Sig=Sig, p1=p1, b=b, phi=(h * L) % 1, psi=(beta * L) % 1)
    tr = feats(range(200, M + 1)); bl = feats(range(A, B + 1)); pv = feats(range(A - 1, B))
    n = len(bl['W']); print('block %d..%d (%d widths), training 200..%d' % (A, B, n, M))

    # H1 sum rule, fixed centring constants
    cen = bl['Sig'] + 0.5 * bl['par'] + 1.52
    rms = math.sqrt(float((cen ** 2).mean())); out = int((np.abs(cen) > 0.45).sum())
    v1 = 'PASS' if (rms <= 0.19 and out <= 6) else 'FAIL'
    print('H1 rms %.4f (PASS <= 0.19), |centred| > 0.45: %d (PASS <= 6)  -> %s' % (rms, out, v1))

    # H2 causal torus 4-NN of Sigma plus the sum rule, against P1
    tor = lambda x: np.abs((x + 0.5) % 1 - 0.5)
    wrongT = 0
    for i in range(n):
        cand = np.where(tr['par'] == bl['par'][i])[0]
        dd = np.hypot(tor(tr['phi'][cand] - bl['phi'][i]), tor(tr['psi'][cand] - bl['psi'][i]))
        Sh = tr['Sig'][cand[np.argsort(dd)[:4]]].mean()
        wrongT += c_from_sigma(int(bl['W'][i]), float(Sh), int(bl['p1'][i]))[0] != bl['c'][i]
    wrongP = int((bl['p1'] != bl['c']).sum()); d = wrongP - int(wrongT)
    v2 = 'PASS' if d >= 5 else ('FAIL' if d <= 0 else 'INCONCLUSIVE')
    print('H2 wrong c: P1 %d, torus-Sigma %d, difference %d (PASS >= 5, FAIL <= 0)  -> %s' % (wrongP, wrongT, d, v2))

    # H3 spectral line of Sigma (block parity means removed) at XI
    eta = bl['Sig'].copy()
    for p in (0, 1): eta[bl['par'] == p] -= eta[bl['par'] == p].mean()
    v = eta - eta.mean()
    pw = lambda f: abs(np.sum(v * np.exp(-2j * np.pi * f * bl['W']))) ** 2 / len(v) / v.var()
    P = float(pw(XI)); v3 = 'PASS' if P >= 6.0 else ('FAIL' if P < 3.0 else 'INCONCLUSIVE')
    print('H3 normalised power at f = %.6f: %.3f (PASS >= 6.0, FAIL < 3.0)  -> %s' % (XI, P, v3))

    # H4 step alphabet of b
    db = bl['b'] - pv['b']; u = bl['c'] - pv['c']
    exc = [(int(W), int(x)) for W, x, p in zip(bl['W'], db, bl['par']) if x not in ((0, 1, 2) if p == 0 else (-1, 0, 1))]
    v4 = 'PASS' if len(exc) <= 1 else 'FAIL'
    print('H4 b-step exceptions: %d %s (PASS <= 1)  -> %s' % (len(exc), exc, v4))
    two = [int(W) for W, x in zip(bl['W'], u) if x == 2]
    print('   increments of 2 at %s; each has db = -2: %s' % (two, all(int(db[list(bl['W']).index(W)]) == -2 for W in two) if two else 'none to check'))

    # descriptive
    print('descriptive: parity means of Sigma even %.4f odd %.4f; P1 accuracy %.2f%%; u counts %s; delta range [%.3f, %.3f]' % (
        bl['Sig'][bl['par'] == 0].mean(), bl['Sig'][bl['par'] == 1].mean(), 100 * (1 - wrongP / n),
        {int(k): int((u == k).sum()) for k in sorted(set(u.tolist()))}, (bl['c'] - h * bl['L']).min(), (bl['c'] - h * bl['L']).max()))

main()
