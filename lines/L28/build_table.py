"""Assemble data/c_W.tsv from hs.c scan outputs (summary TSVs) and HS_SEAM centre-column records.
usage: python3 build_table.py out.tsv scan1.tsv [scan2.tsv ...] -- seam1.txt [seam2.txt ...]
Keeps only rows hs.c marked certified=1 (peeling certificate + row D zero + full admissibility recheck).
Columns: W c MY R ydef pdef
  MY  = sum of rows j with n_j = dyy v(xc, j) = 2 on the centre column xc = floor(W/2)+1 (L16 NOTES 3.2)
  R   = g(xc) - MY; L16's exact rule T(c) < R <= T(c+1) is re-checked here for every row
  ydef/pdef = the row of the Y-block defect (n=1 inside the top block of 2s) / P defect (n=0 below), 0 if none.
"""
import sys
T = lambda n: n * (n + 1) // 2
args = sys.argv[2:]
k = args.index('--')
scans, seams = args[:k], args[k + 1:]
c = {}
for f in scans:
    for line in open(f):
        p = line.split('\t')
        if p[0] == 'W': continue
        W, cc, cert = int(p[0]), int(p[1]), int(p[14])
        if cert != 1: continue
        if W in c: assert c[W] == cc, ('conflict', W)
        c[W] = cc
rec = {}
for f in seams:
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        W, cc, xc, v0, v1 = map(int, p[:5])
        runs = [tuple(map(int, r.split(':'))) for r in p[5].split()] if len(p) > 5 else []
        n = {}
        for dxx, dyy, a, l in runs:
            for j in range(a, a + l): n[j] = dyy
        two = [j for j in n if n[j] == 2]
        b = max(two, default=0)
        top = [j for j in range(1, b + 1) if n[j] != 2]
        bot = [j for j in range(b + 1, cc + 1) if n[j] != 1]
        MY = sum(two); R = v0 - MY
        if W >= 3:
            assert T(cc) < R <= T(cc + 1), ('rule fails', W)
            assert len(top) <= 1 and len(bot) <= 1, ('pattern', W)
        rec[W] = (cc, MY, R, top[0] if top else 0, bot[0] if bot else 0)
with open(sys.argv[1], 'w') as fo:
    fo.write('W\tc\tMY\tR\tydef\tpdef\n')
    for W in sorted(c):
        if W in rec:
            assert rec[W][0] == c[W]
            fo.write('%d\t%d\t%d\t%d\t%d\t%d\n' % ((W,) + rec[W]))
        else:
            fo.write('%d\t%d\t-1\t-1\t-1\t-1\n' % (W, c[W]))
print('rows', len(c), 'W', min(c), '..', max(c), 'with seam', sum(1 for W in c if W in rec),
      'contiguous', sorted(c) == list(range(min(c), max(c) + 1)))
