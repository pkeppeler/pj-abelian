"""Exact balanced-word test (lemma (B) of check_k1k2k4k8.py) on L31's per-level ladder data, sparse domains allowed.
usage: python3 check_ladder_beatty.py path/to/L31/table.tsv"""
import sys, itertools
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if not l.startswith('#')]
hdr, rows = rows[0], rows[1:]
col = {h: i for i, h in enumerate(hdr)}
Ws = [int(r[0]) for r in rows]
# check L31 identity c = 2W + 2 a1 + b1 where both defined
ok = tot = 0
for r in rows:
    if r[col['P1_a']] != '-' and r[col['P1_b']] != '-':
        tot += 1; ok += int(r[col['c']]) == 2 * int(r[0]) + 2 * int(r[col['P1_a']]) + int(r[col['P1_b']])
print('c = 2W + 2 a1 + b1 holds on %d of %d widths where P1 tangent cell exists' % (ok, tot))
qs = ['P0_a', 'P0_b', 'P1_a', 'P1_b', 'P2_a', 'P2_b', 'Y0_a', 'Y0_b', 'Y1_a', 'Y1_b', 'Y2_a', 'Y2_b', 'yd', 'MY', 'b']
for q in qs:
    f = {int(r[0]): int(r[col[q]]) for r in rows if r[col[q]] != '-'}
    res = []
    for m in range(1, 13):
        found = None
        for n in range(m, 400, m):
            D = {}
            for W in f:
                if W + n in f: D.setdefault(W % m, []).append((f[W + n] - f[W], W))
            for r_, lst in D.items():
                lo, hi = min(lst), max(lst)
                if hi[0] - lo[0] >= 2:
                    found = (m, lo[1], hi[1], n, lo[0], hi[0]); break
            if found: break
        res.append(found)
    excl = [m for m, x in zip(range(1, 13), res) if x]
    print('%-5s defined on %4d widths: residue-class Beatty EXCLUDED for m = %s; NOT excluded for m = %s'
          % (q, len(f), excl if len(excl) < 12 else '1..12', [m for m in range(1, 13) if m not in excl]))
    if res[0]: print('        m=1 witness: W=%d, %d, n=%d, increments %d vs %d' % (res[0][1], res[0][2], res[0][3], res[0][4], res[0][5]))
