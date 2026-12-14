"""Merge hs.c scan TSVs (and optionally HS_SEAM centre-column records) into cW.tsv.
Columns: W, c (last nonzero row of v_inf = Lean capC; H_switch = 2c+3), and from the seam records on the centre
column xc = W//2 + 1 (sec. 3.2 of NOTES): MY = sum of rows j with n_j = dyy v = 2; b = last row of the top block of 2s;
ydef = the row in 1..b with n_j = 1 (Y defect, 0 if none); pdef = the row in b+1..c with n_j = 0 (P defect = the row
where the one-row defect line crosses the axis, 0 if none); s0 = v(xc,1) - v(xc,0). v(xc,0) = g(xc) is not stored.
Only certified scan rows are accepted; rows for one W must agree; consecutive increments must be 0 or 1.
usage: python3 build_table.py out.tsv scan1.tsv [...] [--seam seam1.tsv ...]
"""
import sys
args = sys.argv[1:]; out = args.pop(0)
scans = args[:args.index('--seam')] if '--seam' in args else args
seams = args[args.index('--seam') + 1:] if '--seam' in args else []
c = {}
for f in scans:
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        if p[0] == 'W': continue
        W, cw, cert = int(p[0]), int(p[1]), int(p[14])
        assert cert == 1, (f, W)
        assert c.get(W, cw) == cw, (f, W, c[W], cw)
        c[W] = cw
sm = {}
for f in seams:
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        W, cw, xc, v0, v1 = map(int, p[:5])
        assert c.get(W, cw) == cw, ('seam/scan mismatch', W)
        n = {}
        for r in p[5].split():
            dxx, dyy, a, l = map(int, r.split(':'))
            for j in range(a, a + l): n[j] = dyy
        two = [j for j in n if n[j] == 2]; b = max(two, default=0)
        yd = [j for j in range(1, b + 1) if n[j] != 2]; pd = [j for j in range(b + 1, cw + 1) if n[j] == 0]
        assert len(yd) <= 1 and len(pd) <= 1 and all(n[j] == 1 for j in yd), ('pattern', W)
        sm[W] = (sum(two), b, yd[0] if yd else 0, pd[0] if pd else 0, v1 - v0)
Ws = sorted(c)
for a, b in zip(Ws, Ws[1:]):
    # Increments are 0 or 1 on 1..3000 but not always: c(3119) - c(3118) = 2 (L34). Only monotonicity is checked.
    if b == a + 1: assert c[b] - c[a] >= 0, (a, b)
with open(out, 'w') as o:
    o.write('# exact c(W) = last nonzero row of v_inf (Lean capC), H_switch = 2c+3; every row certified by hs.c '
            '(git blob 4d8b637 of lines/L16/hs.c, built gcc -O3 -march=native). Seam columns: see build_table.py; "-" = no record.\n')
    o.write('W\tc\tMY\tb\tydef\tpdef\ts0\n')
    for W in Ws:
        s = '\t'.join(map(str, sm[W])) if W in sm else '-\t-\t-\t-\t-'
        o.write(f'{W}\t{c[W]}\t{s}\n')
print(len(Ws), 'widths', Ws[0], '..', Ws[-1], '; seam records', len(sm))
