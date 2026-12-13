# L28 pre-registration K7-4: is the Y-defect row predictable from (W, {hL}, {beta L})? (before computing W > 3500)

Why not a 3-coordinate window on c: the only candidate third coordinate (the phase of the defect-line crossings on the
centre column, ydef / pdef) is read off the solved v_inf, not computed from the continuum and W. A near-return test of
c in (phi, psi, phase) would therefore be circular, so it is NOT run. No continuum-only formula for that phase is
known to L28. Instead: test whether the phase itself is a function of the 2-torus point.

Variable: y(W) = ydef / b if ydef > 0, else 0 (no Y defect); b = end of the top block of 2s on the centre column
(from MY: T(b-1) < MY <= T(b)); phi = {hL}, psi = {beta L}, L = W + 1. Hypothesis H: y = G(phi, psi, W mod 2) with
G piecewise continuous, finite boundary length. Then near-return pairs (small torus shift) have |y(W) - y(W')| small
except across boundaries, at a rate -> 0 with the shift.
Shifts (fixed now, all even, |shift| < 0.025): s = 1720, 1990, 2784, 3054. Pairs (W, W + s), W >= 200,
W + s in 3501..3800 (unseen: these widths are computed after this commit), 1200 pairs.
Statistic: F = fraction of pairs with |y(W) - y(W + s)| > 0.1, or exactly one of the two has a Y defect.
Decision: PASS (H supported) if F <= 0.2; FAIL (y not a function of the 2-torus point) if F >= 0.5; else inconclusive.
Reference (not a threshold): for unrelated pairs with y roughly uniform on (0, 1) and ~42% defect-free widths, F is
about 0.8.
Also reported, with the same pairs and no decision: the c-disagreement rate (K7-3b' statistic) on these new widths.
Data: L28's hs.c chains on 3501..3800, every width certified, appended to data/c_W.tsv when complete.
Scorer: k7_4_score.py (committed with this file).
