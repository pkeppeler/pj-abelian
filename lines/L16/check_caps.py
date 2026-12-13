"""Task 1: re-extract c(W) from every stored verified identity and check it against the Lean statement.

Lean (Switch.lean e_values, band_row_iff, band_of_twos_iff), for H >= 2c+3 (1-based rows):
  rows c+2 .. H-c-1 of e are all 2;  row c+1 has values in {2,3} with at least one 3;  H_switch = 2c+3.
So the number of rows above the central full-width band of 2s ("cap" in L1, cap_rows) equals c+1.
This script does NOT trust L1's cap function: it locates c from the rows directly and checks the full
pattern (row c+1 in {2,3} with a 3, every row from c+2 to the centre all 2). Quarter files are checked on
the quarter (rows 0..Hq-1 contain the centre row or the row next to it, columns cover x <= ceil(W/2)).
usage: python3 lines/L16/check_caps.py [hs_scan.tsv ...]   (optional: compare with directly computed c)
"""
import os, sys, csv, glob, tarfile, io, re
import numpy as np
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, REPO)
from sandpile.core import load


def c_from_rows(e, H):
    """e: top rows 0..n-1 (0-based) of the identity, n >= ceil(H/2). Returns c or raises."""
    n = e.shape[0]
    full = np.all(e == 2, axis=1)
    centre = (H - 1) // 2          # 0-based row index of the (upper) centre row, present in the quarter
    assert centre < n and full[centre], 'centre row not all 2: H < 2c+3?'
    t = centre
    while t > 0 and full[t - 1]:
        t -= 1
    # t = 0-based first band row = 1-based row c+2  ->  c = t - 1; row c+1 is 0-based t-1
    c = t - 1
    r = e[t - 1]
    assert set(np.unique(r)) <= {2, 3} and (r == 3).any(), 'row c+1 not in {2,3} with a 3'
    assert H >= 2 * c + 3
    return c


def main():
    L1 = {int(r['W']): (int(r['H']), int(r['cap'])) for r in csv.DictReader(open(os.path.join(REPO, 'lines/L1/table.csv')))}
    got = {}
    # small raw identities
    with tarfile.open(os.path.join(REPO, 'data/identities/small_identities_raw.tar.xz')) as tf:
        for m in tf.getmembers():
            mm = re.search(r'w(\d+)_h(\d+)\.raw$', m.name)
            if not mm: continue
            W, H = int(mm.group(1)), int(mm.group(2))
            if W not in L1 or L1[W][0] != H: continue
            e = np.frombuffer(tf.extractfile(m).read(), np.uint8)[:W * H].reshape(H, W)
            assert (e == e[::-1]).all() and (e == e[:, ::-1]).all()
            got[W] = (H, c_from_rows(e, H), 'full raw')
    for W, H in [(4800, 7200), (7200, 10800)]:
        e = load(os.path.join(REPO, f'data/identities/w{W}_h{H}.2bit.xz'), W, H)
        got.setdefault(W, (H, c_from_rows(e, H), 'full 2bit'))
    for f in glob.glob(os.path.join(REPO, 'lines/L1/data/w*_h*.q.2bit.xz')):
        W, H = map(int, re.search(r'w(\d+)_h(\d+)', f).groups())
        Wq, Hq = (W + 1) // 2, (H + 1) // 2
        e = load(f, Wq, Hq)
        c = c_from_rows(e, H)
        if W in got: assert got[W][1] == c
        else: got[W] = (H, c, 'quarter 2bit')
    hs = {}
    for f in sys.argv[1:]:
        for r in csv.DictReader(open(f), delimiter='\t'):
            if r['certified'] == '1': hs[int(r['W'])] = int(r['c'])
    print('| W | H | source | c(W) | L1 cap | cap - c | H_switch = 2c+3 | first band row c+2 | c direct (hs) |')
    print('|---|---|---|---|---|---|---|---|---|')
    bad = 0
    for W in sorted(L1):
        H, cap = L1[W]
        if W not in got:
            print(f'| {W} | {H} | NO STORED IDENTITY | | {cap} | | | | {hs.get(W, "")} |'); continue
        _, c, src = got[W]
        ok = cap == c + 1 and (W not in hs or hs[W] == c)
        bad += not ok
        print(f'| {W} | {H} | {src} | {c} | {cap} | {cap - c} | {2 * c + 3} | {c + 2} | {hs.get(W, "")} |')
    print(f'\nwidths {len(L1)}, re-extracted {len(got)}, mismatches {bad}')
    return bad

if __name__ == '__main__':
    sys.exit(main())
