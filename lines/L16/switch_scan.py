"""Task 1 cross-check: locate the switch directly by scanning H with the brute-force identity (solver/brute,
which checks idempotence and the burning test). For each H: does some row y have Ustar(., y) = B and e(., y) = 2
(the Lean definition of 'band of twos')? H_switch = least such H. Compare with 2c+3, c from the hs scan.
Ustar is recovered from e exactly: DST solve, rounded, then Lap U == e checked in integers.
usage: python3 lines/L16/switch_scan.py hs_scan.tsv W1 W2 ...
"""
import os, sys, csv, subprocess, tempfile
import numpy as np
from scipy.fft import dstn, idstn
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
BR = os.path.join(REPO, 'solver', 'brute')


def ident(W, H):
    f = os.path.join(tempfile.gettempdir(), f'l16_sw_{os.getpid()}.raw')
    out = subprocess.run([BR, str(W), str(H), f], capture_output=True, text=True).stdout
    assert 'idempotent PASS' in out and 'burning PASS' in out, out
    e = np.fromfile(f, dtype=np.uint8).reshape(H, W).astype(np.int64); os.remove(f)
    return e


def potential(e):
    H, W = e.shape
    lam = (2 * np.cos(np.pi * np.arange(1, H + 1) / (H + 1)))[:, None] + (2 * np.cos(np.pi * np.arange(1, W + 1) / (W + 1)))[None, :] - 4
    U = np.rint(idstn(dstn(e.astype(float), type=1) / lam, type=1)).astype(np.int64)
    P = np.zeros((H + 2, W + 2), dtype=np.int64); P[1:-1, 1:-1] = U
    assert ((P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * U) == e).all()
    return U


def band_of_twos(W, H):
    e = ident(W, H); U = potential(e)
    x = np.arange(1, W + 1); B = x * (x - W - 1)
    rows = [y + 1 for y in range(H) if (U[y] == B).all() and (e[y] == 2).all()]
    any2 = [y + 1 for y in range(H) if (e[y] == 2).all()]
    return rows, any2


hs = {int(r['W']): int(r['c']) for r in csv.DictReader(open(sys.argv[1]), delimiter='\t') if r['certified'] == '1'}
bad = 0
for W in map(int, sys.argv[2:]):
    c = hs[W]; pred = 2 * c + 3
    res = {}
    for H in range(pred - 3, pred + 3):
        rows, any2 = band_of_twos(W, H)
        res[H] = (rows, any2)
    hsw = min([H for H in res if res[H][0]], default=None)
    mono = all(bool(res[H][0]) == (H >= hsw) for H in res) if hsw else False
    first_rows = res[pred][0][:1]
    ok = hsw == pred and mono and first_rows == [c + 2]
    # also: does a full row of 2s ever occur OUTSIDE the band (Ustar != B) in the scanned H?
    stray = sorted({H for H in res if set(res[H][1]) - set(res[H][0])})
    bad += not ok
    print(f'W={W} c={c} predicted H_switch={pred} scanned H_switch={hsw} band rows at H_switch={res[pred][0]} '
          f'monotone={mono} stray-2-rows-at-H={stray} ok={ok}', flush=True)
print('FAILS', bad)
