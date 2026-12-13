"""Merge hs.c scan TSVs into cW.tsv (W, c), keeping only certified rows; dedupe by W (rows for a W must agree).
H_switch = 2c+3 and delta = c - h(W+1) are derived, not stored.
usage: python3 build_table.py out.tsv scan1.tsv [scan2.tsv ...]
"""
import sys
out, files = sys.argv[1], sys.argv[2:]
c = {}
for f in files:
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        if p[0] == 'W': continue
        W, cw, cert = int(p[0]), int(p[1]), int(p[14])
        assert cert == 1, (f, W)
        assert c.get(W, cw) == cw, (f, W, c[W], cw)
        c[W] = cw
Ws = sorted(c)
for a, b in zip(Ws, Ws[1:]):
    if b == a + 1: assert c[b] - c[a] in (0, 1), (a, b)   # Lemma M gives >= 0; <= 1 is measured
with open(out, 'w') as o:
    o.write('# exact c(W) = last nonzero row of v_inf (Lean capC); H_switch = 2c+3; all rows certified by hs.c\n')
    o.write('W\tc\n')
    for W in Ws: o.write(f'{W}\t{c[W]}\n')
print(len(Ws), 'widths;', Ws[0], '..', Ws[-1])
