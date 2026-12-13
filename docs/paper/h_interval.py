"""Which values of h reproduce the observed large-grid caps under the L14 prediction rule?

L14's rule (FINDINGS 2026-12-13 17:14Z, lines/L14 PREDICTIONS.md): the predicted cap at width W is the unique
integer in h*(W+1) + [LO, HI], with [LO, HI] = [-0.12, 0.93] the empirical offset band from L1's 34 widths.
A cap C at width W is therefore predicted by every h with C - HI <= h*(W+1) <= C - LO.

Observed (verified identities): cap 13084 at W = 19200, cap 16355 at W = 24000.
Exact rationals throughout; output rounded only for display.
Usage: python3 docs/paper/h_interval.py
"""
from fractions import Fraction as Fr
import math

LO, HI = Fr(-12, 100), Fr(93, 100)
OBSERVED = {19200: 13084, 24000: 16355}

def interval(W, cap):
    L = W + 1
    return (Fr(cap) - HI) / L, (Fr(cap) - LO) / L

def predicted_cap(h, W):
    """Integers in h(W+1) + [LO, HI]; the rule needs exactly one."""
    x = Fr(h) * (W + 1)
    return list(range(math.ceil(x + LO), math.floor(x + HI) + 1))

lo, hi = Fr(0), Fr(1)
for W, cap in OBSERVED.items():
    a, b = interval(W, cap)
    print(f"W = {W}: cap {cap} predicted for h in [{float(a):.6f}, {float(b):.6f}]")
    lo, hi = max(lo, a), min(hi, b)
print(f"intersection: h in [{float(lo):.6f}, {float(hi):.6f}], total width {float(hi - lo):.2e}")

# closed form h = (tau^2 + 2 tau - 1)/(2(1 + tau^2)), tau the real root of 2t^3 - t^2 - 3t - 2 (bisection, exact)
a, b = Fr(1), Fr(2)
for _ in range(80):
    m = (a + b) / 2
    a, b = (m, b) if 2 * m**3 - m**2 - 3 * m - 2 < 0 else (a, m)
tau = a
h_cubic = (tau**2 + 2 * tau - 1) / (2 * (1 + tau**2))
h_fit = Fr("0.681425")   # OLS slope of the 10 brief caps, W = 840..7200 (FINDINGS 2026-12-12 15:00Z)
for name, h in [("closed form", h_cubic), ("fit 0.681425", h_fit)]:
    inside = lo <= h <= hi
    preds = {W: predicted_cap(h, W) for W in (19200, 24000, 28800)}
    print(f"{name}: h = {float(h):.7f}, inside interval: {inside}, predicted caps {preds}")
