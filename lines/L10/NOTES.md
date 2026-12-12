# L10: the degenerate-side Apollonian construction (seam and wall gaps)

Branch `claude/line-L10-seam-fill`. Tags: **[proved]** every inequality written out (symbolic steps checked by the
named script), **[num]** numerical with stated precision, **[R]** from a source not re-checked here, **[open]**.

Conventions as in L7 sec. 1: X = S_xi + S_eta, Y = S_xi - S_eta, tau real root of 2t^3 - t^2 - 3t - 2,
K = tau^2 + tau + 1, lam real root of 7l^3 - 10l^2 + 11l - 4, mu = 1/K.

## 1. The seam curve  (task 1; script `seam_curve.py`, log `seam_curve.log`)

### 1.1 Definition (this is the candidate u*'s seam, not a hypothesis about the limit)

* Integers [R: L3c secs. 8-9, proved there given the seam laws; here simply the definition]:
  X(-n) = X0 lam^n, Y(-n) = Y0 mu^n, X0 = (tau+1)/(tau^2+1) = 0.68894, Y0 = 1 - X0 = 0.31106 (so S_xi(0) = 1/2,
  S_eta(0) = beta = 0.1889392312).
* Farey interval [a, b] (neighbours, denominators k_a, k_b, r = k_b/k_a), mediant m:
  X(m) = X(a) + sX(r)(X(b) - X(a)), Y(m) = Y(a) + sY(r)(Y(b) - Y(a)), with

      sX(r) = tau^2 (r + tau + 1) / ((r + tau) K),      sY(r) = (r tau + tau + 1) / ((r tau + 1) K).

  sX is L3c's sigma (mean additivity with constant t, separated branch S5); sY is the same formula for the
  Y family (theta_Y = 1/(1 + r t)). [proved, sympy: both equal the additivity expression of `seam_solver.sigma`;
  sY(r) = 1 - sX(1/r), i.e. the Y profile is the X profile with the interval reversed.]
* Children: [a, m] has r_L = 1 + r, [m, b] has r_R = r/(1 + r) (Calkin-Wilf), so the rule is a function of the
  Stern-Brocot address only, the same in every unit interval. Hence the exact corner self-similarity
  X(c - 1) = lam X(c), Y(c - 1) = mu Y(c) for every Farey point c (both sides are the same linear recursion with
  endpoint values scaled by lam, resp. mu).
* Cross-check [num]: agrees with L6 `seam.py` (L3's solver, a different code path) to 2.5e-16 at all Farey points of
  depth <= 6 in [-1, 0].

### 1.2 Theorem 1 (seam regularity)  [proved]

(a) For r > 0 and t > 1: 0 < sX < 1, 0 < sY < 1, both strictly decreasing in r, and
    max(sX, 1 - sX, sY, 1 - sY) < kappa := 1 - 1/K = 1 - mu = 0.823177.
(b) X and Y extend from the Farey points to continuous, strictly increasing functions on (-inf, 0], with
    X, Y -> 0 as c -> -inf. Modulus: on each unit interval, |X(c) - X(c')| <= 2 kappa^d (X(-n) - X(-n-1)) whenever
    |c - c'| < ell_d (minimum length of a depth-d Stern-Brocot interval, ell_d >= 1/F_{d+2}^2), hence Hoelder with
    exponent ln(1/kappa)/(2 ln phi) = 0.20 (phi the golden ratio; not optimised). Same for Y.
(c) S_xi = (X + Y)/2 is strictly increasing, and for all c < c':  |S_eta(c') - S_eta(c)| < S_xi(c') - S_xi(c).
(d) Hence the seam is the graph eta = f(xi) of a function f on [0, 1/2] with f(0) = 0, f(1/2) = beta and
    |f(x) - f(x')| < |x - x'| for x != x'. Every line of slope s with |s| >= 1 (including vertical lines) meets the
    seam in at most one point. The seam is rectifiable, length <= sqrt2 / 2.
(e) The constant 1 is sharp: chord slopes approach +1 along iterated left children and -1 along iterated right
    children.

Proof.
(a) `seam_curve.py` [2] writes each of sX, 1 - sX, sY, 1 - sY, kappa - sX, kappa - (1 - sY) as a ratio of
    polynomials in (r, t) with all coefficients positive:
    sX = t^2 (r + t + 1)/((r + t)K), 1 - sX = (rt + r + t)/((r + t)K), sY = (rt + t + 1)/((rt + 1)K),
    1 - sY = t^2(rt + r + 1)/((rt + 1)K) (numerator r t^3 + r t^2 + t^2), kappa - sX = rt/((r + t)K),
    kappa - (1 - sY) = t/((rt + 1)K). The remaining two need t > 1; with t = 1 + e:
    kappa - (1 - sX) has numerator e^3 + e^2 r + 4e^2 + 2er + 4e + 1 > 0, kappa - sY has numerator
    e^3 r + 4e^2 r + e^2 + 4er + 2e + r > 0 (denominators positive). Monotonicity: d sX/dr = -t^2/((r + t)^2 K),
    d sY/dr = -t^2/((rt + 1)^2 K). tau = 1.7148 > 1.
(b) Unit interval [-n-1, -n], increments dX_0 = X(-n) - X(-n-1) = X0 lam^n (1 - lam) > 0. By induction on depth,
    the increment of every depth-d interval is a product of dX_0 with d factors from {sX(r), 1 - sX(r)}, each in
    (0, kappa): so it is positive and <= kappa^d dX_0. Positivity of all increments gives strict monotonicity on
    the Farey points. If c < c' are Farey points with c' - c < ell_d, they lie in one depth-d interval or in two
    adjacent ones (every depth-d interval is longer than c' - c), so 0 < X(c') - X(c) <= 2 kappa^d dX_0. So X is
    uniformly continuous on the dense set of Farey points of the closed unit interval, and extends uniquely to a
    continuous nondecreasing function; strictness survives because between any two reals there are two Farey points.
    Interval endpoints are shared, so the extensions glue at integers. ell_d: a depth-d interval has length
    1/(k_a k_b) with k_a, k_b <= F_{d+2} (denominators along the Stern-Brocot tree are at most Fibonacci). For c <= -n,
    0 < X(c) <= X0 lam^n -> 0. Identical for Y with dY_0 = Y0 mu^n (1 - mu) > 0 (Y0 = 1 - X0 > 0 because
    X0 = (tau + 1)/(tau^2 + 1) < 1 iff tau^2 > tau, true).
(c) For c < c': dX = X(c') - X(c) > 0 and dY = Y(c') - Y(c) > 0 by (b). Then
    dS_xi = (dX + dY)/2 > 0 and |dS_eta| = |dX - dY|/2 < (dX + dY)/2 = dS_xi, because |p - q| < p + q for p, q > 0.
(d) S_xi is a continuous strictly increasing bijection (-inf, 0] -> (0, 1/2], extended by S(-inf) = (0, 0); put
    f = S_eta o S_xi^{-1}. (c) gives the strict 1-Lipschitz bound. If two distinct seam points lay on a line of slope
    s, |s| >= 1, then |d eta| = |s||d xi| >= |d xi| (vertical: d xi = 0, d eta != 0), contradicting (c). Length of a
    1-Lipschitz graph over an interval of length 1/2 is <= sqrt2/2.
(e) The chord slope of [a, b] is (1 - rho)/(1 + rho), rho = dY/dX. Left child: rho_L = rho sY(r)/sX(r); right child:
    rho_R = rho (1 - sY(r))/(1 - sX(r)). From (a) and monotonicity, sY(r) < sY(0) = (tau + 1)/K and
    sX(r) > sX(inf) = tau^2/K, so sY/sX < (tau + 1)/tau^2 = 0.923 < 1 (tau^2 > tau + 1: 2.9406 > 2.7148); likewise
    (1 - sY)/(1 - sX) > (1 - (tau + 1)/K)/(1 - tau^2/K) = tau^2/(tau + 1) > 1. Iterating, rho -> 0 (slope -> +1) or
    rho -> inf (slope -> -1). []

Consequence for L9 (checklist item 3, Lemma R (ii)): with e1 vertical and e2 of slope 2, the seam meets every line of
either family at most once. This item is now **proved for the constructed u***, no longer numerical.

What the proof uses: tau > 1, lam in (0, 1), mu in (0, 1), Y0 > 0, and the form of sX, sY. It does not use the seam
laws, walls or centre beyond the definition. If the coupled (non-separated) branch of L3c sec. 8.2 were used at some
nodes, (c)-(d) survive as long as the replaced sigma's stay in (0, 1): positivity of increments is all that is needed.

### 1.3 Numerics on the shape [num]

`seam_curve.log` [4]-[5], depth 16 on [-1, 0] (65536 leaves; increments carried multiplicatively, no cancellation):
* every leaf has dX >= 3.4e-12 > 0, dY >= 2.6e-12 > 0; leaf chord slopes in [-1.000000, 1.000000] (sharpness (e)).
* The slope distribution concentrates at +-1 with depth. xi-weighted fraction of leaves with |slope| > 0.9:
  0.18 (depth 4), 0.50 (8), 0.69 (12), 0.81 (16); xi-weighted mean |slope|: 0.61, 0.78, 0.87, 0.92.
  **Conjecture [open]: f' = +-1 a.e. in xi**, i.e. the measures dX and dY on c are mutually singular (Gibbs-type
  measures of the Stern-Brocot tree with different weights sX(r) != sY(r)). If true, the seam is a 45-degree zigzag
  at every scale: locally along one of the two zero lines of P_c - Y_c. Not needed for Lemma R; relevant for the
  shape of seam gaps (sec. 2).
