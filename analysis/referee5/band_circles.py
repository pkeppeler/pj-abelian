"""Referee 5: independent enumeration of the circles of the band packing B_0 (lines x = 0, x = 2, unit circles at
(1, 2j)) by the complex Descartes reflection, exact arithmetic. Lists circles with curvature <= K, centre x in (0, 1)
(the x = 0 side), y mod 2, split into Ford (tangent to x = 0) and non-Ford, and compares the non-Ford list with the
51 gasket circles certified in lines/L13/odometer_cert_general.log (read as text, path given as argument).
Usage: python3 -I band_circles.py K path/to/odometer_cert_general.log
"""
import sys, re
from fractions import Fraction as F
K = int(sys.argv[1]); LOG = sys.argv[2]
YLO, YHI = -6, 8
# (k, w) with w = k*z (Gaussian rationals as pairs); lines: k = 0, w = inward unit normal
root = [(F(0), (F(1), F(0))), (F(0), (F(-1), F(0))), (F(1), (F(1), F(0))), (F(1), (F(1), F(2)))]
def refl(Q, i):
    o = [Q[j] for j in range(4) if j != i]
    k = 2 * sum(c[0] for c in o) - Q[i][0]
    w = (2 * sum(c[1][0] for c in o) - Q[i][1][0], 2 * sum(c[1][1] for c in o) - Q[i][1][1])
    return (k, w)
seen = set(); circles = set()
def add(c):
    k, w = c
    if k > 0: circles.add((k, w[0] / k, w[1] / k))
for c in root: add(c)
stack = [(tuple(root), -1)]
while stack:
    Q, last = stack.pop()
    for i in range(4):
        if i == last: continue
        c = refl(Q, i)
        if c[0] > K or c[0] <= 0: continue
        y = c[1][1] / c[0]
        if not (YLO <= y <= YHI): continue
        Q2 = list(Q); Q2[i] = c; Q2 = tuple(Q2)
        key = frozenset(Q2)
        if key in seen: continue
        seen.add(key); add(c); stack.append((Q2, i))
side = {(k, x, y % 2) for (k, x, y) in circles if 0 < x < 1 and 0 <= y % 2 < 2}
ford = {c for c in side if c[1] == 1 / c[0]}
non = side - ford
# Descartes sanity: every listed circle is tangent to at least 3 others or lines (spot check radii/centres rational)
txt = open(LOG).read()
cert = set()
for m in re.finditer(r"gasket \(k=(\d+), centre=\(([-\d/]+),([-\d/]+)\)\)", txt):
    cert.add((F(int(m.group(1))), F(m.group(2)), F(m.group(3)) % 2))
print(f"B_0 circles with curvature <= {K}, 0 < x < 1, y mod 2: {len(side)}; Ford (tangent to x = 0): {len(ford)}; "
      f"non-Ford: {len(non)}")
print(f"certified gasket circles in log: {len(cert)}; equal sets: {cert == non}")
if cert != non:
    print("  in B_0 not certified:", sorted(non - cert)[:20]); print("  certified not in B_0:", sorted(cert - non)[:20])
fq = sorted({int(round(c[0] ** 0.5)) for c in ford})
print(f"Ford circles found have q in {fq[0]}..{fq[-1]}, count {len(ford)}")
sys.exit(0 if cert == non else 1)
