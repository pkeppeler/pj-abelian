# L28 pre-registration K7-3: near-return consistency on the 2-torus (written before running it)

Class: c(W) = floor(hL) + F(phi, psi, W mod 2), L = W + 1, phi = {hL}, psi = {beta L}, F piecewise constant on
finitely many polygons (total boundary length Lambda < infinity) of the torus.
Data: data/c_W.tsv, W = 200..3002. k(W) = c(W) - floor(hL).
Statistic: over all pairs W < W' of the same parity, d = torus distance sqrt(dphi^2 + dpsi^2) (unscaled), and
D(delta) = fraction of pairs with d < delta that have k(W) != k(W').
Prediction under the class: a pair at distance d straddles the boundary with probability <= C Lambda d, so
D(delta) -> 0 at least linearly; halving delta roughly halves D.
Decision, fixed now (delta grid 0.04, 0.02, 0.01, 0.005; need >= 30 pairs at 0.005, else INCONCLUSIVE):
* PASS (consistent with K7_2): D(0.005) / D(0.04) <= 0.35  (linear decay gives 0.125).
* FAIL (evidence against K7_2 with finite boundary length): D(0.005) / D(0.04) >= 0.7  (no decay).
* INCONCLUSIVE in between.
Caveat stated in advance: close returns come from few differences W' - W (simultaneous approximations of (h, beta)),
so pairs at small delta are not independent; the test is a measurement, not a certificate. An exclusion certificate
for the class is check_k7_2d.py (>= 28 convex pieces); this test only says whether more pieces are likely.
Script: k7_nearreturn.py (committed with this file, run unchanged).

## Result (bdfba45 + this commit): INCONCLUSIVE as pre-registered
PREREG_K7_3_score.txt: 8485 pairs below 0.04 (D = 0.067), 19 below 0.02 (all from one shift s = 2784, 0 disagree),
none below 0.01. The design was wrong: the points {(hL, beta L)} lie on ONE rotation orbit, so pair distances take only
the values |({hs}, {beta s})| for the shifts s = W' - W, and close returns are rare (my density estimate assumed
independent points). Recorded as inconclusive, not reinterpreted.

## Post-hoc analysis (NOT pre-registered; k7_shift_profile.py, k7_shift_profile.txt)
Per even shift s with |shift| < 0.08 (28 shifts): disagreement rate between W and W + s. For a window of finite
boundary length the rate is <= C |shift| (symmetric difference of the window and its translate), so it should go to 0
at zero shift. Weighted fit over shifts with > 100 pairs: rate = 0.0425 (+- 0.0125) + 0.78 |shift|. The intercept is
3.4 s.e. above 0. [measured, post hoc] About 4% of widths disagree with their near-returns however small the shift,
which a few-polygon (finite-boundary) window cannot produce. This is consistent with T4's failure and with a hidden
variable.

## Forward pre-registration K7-3b (fixed now, to be scored when certified c(W) beyond W = 3002 exists)
On the first contiguous certified range extending past 3002 (at least to 3500), with the same script logic applied to
W = 200..Wnew: pool all even shifts s with |shift| < 0.025 that have >= 100 pairs.
* FAIL for K7_2 (finite boundary): pooled disagreement rate >= 0.03.
* Consistent with K7_2: pooled rate <= 0.015.
* Inconclusive in between, or if fewer than 500 pooled pairs.

## Addendum K7-3b' (committed BEFORE any width past 3002 is computed; the scan starts after this commit)
Problem found in K7-3b as worded: pooling over W = 200..Wnew includes pairs with both widths <= 3002, which were
already seen post hoc (shifts 1720 and 1990, rates 0.050 and 0.069). Those pairs alone would push the pooled rate over
0.03, so K7-3b is contaminated. K7-3b will still be scored as written, but the PRIMARY test is now:
* K7-3b': same shifts (|shift| < 0.025, even s), pairs (W, W + s) with W >= 200 and W + s in 3003..Wnew only (every
  pair involves at least one unseen width). Endpoint rule: Wnew = 3500; extend in steps of 100 only if there are fewer
  than 500 such pairs (the count depends only on the range: 1741 at 3500, so Wnew = 3500).
  FAIL for K7_2 (finite boundary): rate >= 0.03. Consistent: rate <= 0.015. Inconclusive between.
Data: L28's own hs.c chains, contiguous 3003..3500, each width certified; table rows appended to data/c_W.tsv only
after the whole range is done. Scorer: k7_3b_score.py (committed now).
