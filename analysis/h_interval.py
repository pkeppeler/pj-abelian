"""Which values of the cap slope h are consistent with the large-grid cap predictions.

The predictions use the band rule of lines/L14 (FINDINGS.md, "the only integer in h(W+1) + [-0.12, 0.93]",
the empirical offset band from L1's widths): cap(W) is predicted as the unique integer in
[h(W+1) - 0.12, h(W+1) + 0.93]. A measured cap is therefore consistent with h exactly when
(cap - 0.93)/(W+1) <= h <= (cap + 0.12)/(W+1).

Measured caps (verified identities): 13084 at W = 19200, 16355 at W = 24000 (lines/L14, lines/L16).
Prints the h interval each measurement allows, their intersection, and the 28800 prediction for the closed form
and for the earlier fitted value 0.681425. Exact rational arithmetic; the closed-form h is computed from tau.

Usage: python3 -I h_interval.py
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext

getcontext().prec = 40
LO, HI = F(-12, 100), F(93, 100)
MEASURED = {19200: 13084, 24000: 16355}


def tau():
    # real root of 2t^3 - t^2 - 3t - 2, by bisection in exact rationals (80 halvings of [1.7, 1.8])
    f = lambda t: 2 * t**3 - t**2 - 3 * t - 2
    a, b = F(17, 10), F(18, 10)
    assert f(a) < 0 < f(b)
    for _ in range(80):
        m = (a + b) / 2
        if f(m) < 0:
            a = m
        else:
            b = m
    return a, b


def h_of(t):
    return (t * t + 2 * t - 1) / (2 * (1 + t * t))


def allowed(W, cap):
    return (cap - HI) / (W + 1), (cap - LO) / (W + 1)


def predict(W, h):
    lo, hi = h * (W + 1) + LO, h * (W + 1) + HI
    ints = [k for k in range(int(lo) - 1, int(hi) + 2) if lo <= k <= hi]
    return ints


def d(x, n=7):
    return f"{float(x):.{n}f}"


ta, tb = tau()
h_lo_cf, h_hi_cf = sorted((h_of(ta), h_of(tb)))
assert h_hi_cf - h_lo_cf < F(1, 10**15)
h_cf = h_lo_cf
print("closed-form h =", d(h_cf, 10))
I = None
for W, cap in MEASURED.items():
    a, b = allowed(W, cap)
    print(f"W = {W}: cap {cap} allows h in [{d(a, 6)}, {d(b, 6)}]")
    I = (a, b) if I is None else (max(I[0], a), min(I[1], b))
print(f"intersection: [{d(I[0], 6)}, {d(I[1], 6)}], total width {float(I[1] - I[0]):.2e}")
for name, h in (("closed form", h_cf), ("0.681425", F(681425, 10**6))):
    inside = I[0] <= h <= I[1]
    print(f"{name}: inside intersection = {inside}; predicted caps", {W: predict(W, h) for W in (19200, 24000, 28800)})
