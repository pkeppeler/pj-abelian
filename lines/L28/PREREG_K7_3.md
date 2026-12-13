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
