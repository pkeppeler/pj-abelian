"""L24: identify each L31 shift-table family with its band-packing circle and parents (L23 enumerate_quads).
Usage: python3 shiftcircles.py path/to/w4800_patches.json"""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
from fractions import Fraction as F
import annals_odo as AO
d = json.load(open(sys.argv[1])); P = d['pieces']
SH = {4:0,9:0,16:0,25:0,12:F(1,24),24:F(1,16),28:F(1,28),33:F(2,33),40:F(3,40),52:F(1,26),57:F(1,19),64:F(9,128),72:F(7,144),73:F(6,73),88:F(7,88),36:F(7,8),49:F(17,8)}
quads = AO.enumerate_quads(100)
# canonical circle key: (c, z mod 2c in both coords up to sign/conj)
def canon(c, zr, zi):
    out = set()
    for (a, b) in ((zr, zi), (-zr, zi), (zr, -zi), (-zr, -zi)):
        out.add((a % (2 * c), b % (2 * c)))
    return min(out)
byc = {}
for C, q in quads.items():
    byc.setdefault((C[0], canon(C[0], C[1][0], C[1][1])), q)
seen = set()
for r in P:
    a, b, cxy = [F(x) for x in r['A']]
    rad = a + b - 2
    if rad == 0: continue
    c = 1 / rad
    if c.denominator != 1 or int(c) not in SH: continue
    c = int(c)
    zr, zi = (a - b) / rad, 2 * cxy / rad
    key = (c, canon(c, int(zr), int(zi)))
    if key in seen: continue
    seen.add(key)
    q = byc.get(key)
    par = q.P if q else None
    pc = sorted(p[0] for p in par) if par else None
    print(c, (zr, zi), "parents", par, "curv", pc, "shift", SH[c], "shift*c", SH[c] * c)
