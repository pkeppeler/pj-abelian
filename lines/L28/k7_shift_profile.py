"""Exploratory (NOT pre-registered, run after PREREG_K7_3 came out inconclusive): disagreement rate of
k = c - floor(hL) between W and W + s (s even, same parity) as a function of the torus shift |({hs}, {beta s})|.
For a window with finite boundary length Lambda, rate(s) <= C * Lambda * |shift(s)| for small shifts (measure of the
symmetric difference of the window and its translate). usage: python3 k7_shift_profile.py"""
import math
import numpy as np
from common import load_c
c = load_c(); Wmax = max(c)
h = 0.68139706993302407; be = math.sqrt(0.5 - h * h)
tor = lambda a: min(a % 1, 1 - a % 1)
k = {W: c[W] - math.floor(h * (W + 1)) for W in range(200, Wmax + 1)}
rows = []
for s in range(2, Wmax - 200, 2):
    d = math.hypot(tor(h * s), tor(be * s))
    if d < 0.08:
        pairs = [(W, W + s) for W in range(200, Wmax + 1 - s)]
        dis = sum(k[a] != k[b] for a, b in pairs)
        rows.append((d, s, len(pairs), dis))
rows.sort()
print('shift |d|   s     pairs  disagree  rate    rate/|d|')
for d, s, n, x in rows:
    print('%.4f  %5d  %5d  %5d   %.4f   %.2f' % (d, s, n, x, x / n, x / n / d))
