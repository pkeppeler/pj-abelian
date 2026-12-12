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

## 2. Seam gaps  (task 2; scripts `l10core.py`, `gapgeom.py`, `contact_shape.py`, `tiling_check.py`, `delta_check.py`)

### 2.0 Moments are exact  [proved]

The closed-form interval moments (mean X = X(a) + thX(r) dX with thX = tau/(tau + r), Var X = vX(r) dX^2 with
vX = r(tau^2 - 1)/(2(tau + r)^2); Y: thY = 1/(1 + r tau), vY(r) = vX(1/r)) are the true moments of the limit profile on
every Farey interval. Proof: they are additive under the mediant split (L3c sec. 8.1; mean additivity defines sX, sY,
second-moment additivity is the cubic for tau; for Y use sY(r) = 1 - sX(1/r), i.e. the Y profile on [a, b] is the
reversed X profile of an interval with ratio 1/r, so its moments are the reversed X moments). Summing over the depth-d
leaves of [a, b] gives the closed form exactly at every depth; each leaf's closed-form mean lies in its range
[X(a_leaf), X(b_leaf)] (thX in (0, 1)), so the closed form differs from the Riemann sums by at most
(b - a) max_leaf dX -> 0 (sec. 1.2 (b)). Same for second moments. Numerical check: int X^2 and int Y^2 on [-1, 0]
inside the depth-16 Riemann bracket (`l10core.py` cross-check). `l10core.py` therefore computes I, R exactly (no
truncation): wall laws at c = 0, -1, -2 hold to 4e-16, I_X/X = tau at c = 0, max |Farey gap| 7e-16, P/Y contacts at S(c).

### 2.1 Contact points (explicit)  [proved, algebra in L7 Lemma 4]

For Farey neighbours a < b (r = k_b/k_a), with m = mean of S on [a, b]:
* P_a/P_b contact: z^P_ab = (m_xi, m_eta + r (m_xi - S_xi(a)) + (S_xi(b) - m_xi)/r).
* Y_a/Y_b contact: z^Y_ab = (m_xi + r (m_eta - S_eta(a)) + (S_eta(b) - m_eta)/r, m_eta).
(critical points of P_a - P_b, Y_a - Y_b; checked against direct critical-point solves to 1e-15.)
In particular z^P_ab - S(a) has eta-offset beyond the mean of exactly
o = [dX (r tau + 1)/(tau + r) + dY (r + tau)/(1 + r tau)]/2 > 0.

### 2.2 Theorem 2 (universal shape of the Farey contact triangles; acuteness for every Farey triple)  [proved]

For every Farey triple (a, m, b) (m the mediant, r = k_b/k_a), put Lam_P = dX (r tau + 1) + dY (r + tau),
Lam_Y = dX (r tau + 1) - dY (r + tau), c(r) = tau (tau + 1)/D2(r),
D2(r) = (6tau^2 + 10tau + 4) r^2 + (17tau^2 + 17tau + 10) r + (6tau^2 + 10tau + 4) > 0. Then

    P side:  z_am - z_ab = c Lam_P (-2, -(2r+1)),     z_mb - z_ab = c Lam_P (2r, -(r+2)),
    Y side:  z_am - z_ab = c Lam_Y (-(2r+1), -2),     z_mb - z_ab = c Lam_Y (-(r+2), 2r).

So every P-side contact triangle (z_am, z_mb, z_ab) is similar (same orientation) to
T(r) = {(0,0), (-2, -(2r+1)), (2r, -(r+2))}, and every Y-side one to the coordinate swap of T(r), scaled by Lam_Y
(point-reflected when Lam_Y < 0). Every angle of T(r) lies in [arccos(3/5), arccos(5/13)] = [53.13, 67.38] degrees
for all r > 0. Hence **every P-side Farey contact triangle is acute, uniformly**, and so is every Y-side one with
Lam_Y != 0.

Proof. `contact_shape.py`: each of the 8 component identities, with general S(a), dX, dY, r, has numerator that
vanishes modulo 2t^3 - t^2 - 3t - 2 (it does not vanish for general t: the shape is universal exactly at tau).
Angles: dot products of T(r)'s edge vectors at its three vertices are 2r^2 + r + 2, 2r^2 + 3r + 3, 3r^2 + 3r + 2 > 0.
For the bounds, with u, v the two edge vectors at a vertex, 169 (u.v)^2 - 25|u|^2|v|^2 and 9|u|^2|v|^2 - 25 (u.v)^2
factor as 16 (r-1)^2 (11r^2+8r+11), 16 (r+1)^2 (5r^2+4r+5) (vertex z_ab), 16 (r+2)^2 (11r^2+14r+14),
16 r^2 (5r^2+6r+6) (z_am), 16 (2r+1)^2 (14r^2+14r+11), 16 (6r^2+6r+5) (z_mb): all >= 0. []

Remarks.
* This is LPS's acuteness hypothesis (Cor. 1.4 / Thm 7.2) for **every** Farey triple, not only the 3060 L6 checked
  (L6's range [53.26, 67.38] is inside the proved [53.13, 67.38]; 53.13 is the r -> 0, inf limit, 67.38 is r = 1).
* Lam_P > 0 always. Lam_Y can vanish only if rho = dY/dX = (r tau + 1)/(r + tau); then the three Y contacts coincide
  (degenerate gap, nothing to fill). Numerically [num] |Lam_Y|/Lam_P >= 0.127 on all 4095 nodes of depth <= 12 in
  [-1, 0], with Lam_Y < 0 at 1872 of them. A proof that Lam_Y never vanishes: [open] (on unit intervals r = 1 it would
  need rho = 1, and there rho = (Y0/X0)((1-mu)/(1-lam))(mu/lam)^n <= 0.774 < 1).
* Interpretation: the cubic for tau is exactly the condition that makes the contact geometry rigid (r-dependent
  shape only, no dependence on the seam's local aspect ratio rho).

### 2.3 Local structure at a rational seam point S(a)  [proved]

Let c_j -> a be the Farey neighbours of a on one side (r -> inf on the right, r -> 0 on the left).
* Seam: one-sided chord slopes -> -1 from the left and +1 from the right, uniformly over all c between consecutive
  c_j (the Y increment of [c_{j+1}, a] is at least (1 - sY) >= 0.52 of that of [c_j, a], while dX/dY -> 0 along the
  chain by sec. 1.2 (e)). So **the seam has a corner at every rational point**: a local minimum of eta (peak toward
  the top wall) with one-sided slopes -+1. [num: slopes -0.9979/+0.9988 at j = 8, -1.0/+1.0 at j = 16, a = -1/2.]
* P_a/P_{c_j} contacts approach S(a) vertically from below: z - S(a) = (O(1/r), (tau dX + dY/tau)/2 + O(1/r)) on the
  right (r -> inf), (O(r), (dX/tau + tau dY)/2 + O(r)) on the left. So the P_a patch has a **cusp at S(a) tangent to
  the line xi = S_xi(a)** (the line where P_a - q_a = (xi - S_xi(a))^2/2k^2 vanishes), inside the 90-degree wedge
  below the seam corner.
* Y_a/Y_{c_j} contacts approach S(a) horizontally from both sides: the Y_a patch boundary is tangent to
  eta = S_eta(a) at S(a) (a smooth boundary point, not a cusp). [num: directions (+-0.9985, 0.055) at j = 16.]
* So the P-side seam gaps at S(a) have a 45-degree corner between the P_a cusp and the seam arm; so do the Y-side ones
  between the Y_a tangent and the seam arm.

### 2.4 The decomposition of a seam gap, and what is proved about it

Picture (LPS-type, one side degenerate). The P-side seam gap G(a, b) is the region bounded by the patch boundary of
P_a from S(a) to z_ab, that of P_b from z_ab to S(b), and the seam arc S([a, b]). It splits into
the P_m patch (curvilinear triangle with vertices z_am, z_mb, S(m), cusp at S(m)), the acute gap Delta(a, m, b)
(vertices z_am, z_mb, z_ab; LPS fill), and G(a, m), G(m, b). The boundary of P_a facing G(a, b) runs through the
contacts z_{a, c_j} and, between consecutive ones, along the P_a side of the acute gap Delta(a, c_{j+1}, c_j).

Status:
* (G1) [R: LPS Thm 5.5, Lemma 6.1, Sec. 7] each acute gap's region lies in its closed contact triangle; its fill is
  C^{1,1} with Hessians on dGamma; its boundary arcs are the outer pieces' patch boundaries. Acuteness: Theorem 2.
* (G2) [num] contact triangles of all Farey triples are pairwise interior-disjoint and do not meet the seam:
  depth 12 on [-1, 0], 4095 triangles per side, 0 overlapping pairs, 0 meeting the seam (`delta_check.py`).
  (The straight vertex triangles (z_am, z_mb, S(m)) do overlap their descendants: the Ford patches are not inside
  their vertex triangles, because of the cusp at S(m). Expected, not a defect: `tiling_check.log`.)
* (G3) [proved] every contact z_cc' with [c, c'] in [a, b] satisfies |z_cc' - S(a)| <= 2.17 (dX + dY):
  |S(c) - S(a)| <= (dX + dY)/sqrt2 (|dS_eta| <= dS_xi), and |z_cc' - S(c)| <= (dX' + dY') sqrt(1/4 + (1 + tau)^2/4)
  <= 1.46 (dX + dY), from sec. 2.1 using (r tau + 1)/(tau + r) <= tau and (r + tau)/(1 + r tau) <= tau.
  [num: the sup of |z - S(a)|/(dX + dY) is 0.885 at depth 9.]
* (G4) [open] the topological statement: the curves above are simple and bound regions that tile G(a, b) as stated.
  Follows from (G1)-(G2) if (G2) holds at all depths (then the arcs lie in disjoint closed triangles, meet only at
  shared contact points, and accumulate only at seam points).

Consequences, conditional on (G1), (G2) for all depths and (G4):
* **Unfilled area -> 0.** By (G1)/(G3), G(a, b) lies in the convex hull of S([a, b]) and the subtree contacts, so in
  the disc of radius 2.17 (dX + dY) about S(a). The depth-d seam gaps in a unit interval have total area
  <= pi (2.17)^2 sum (dX + dY)^2 <= pi (2.17)^2 * 2 kappa^d * (dX_0 + dY_0) * (dX_0 + dY_0) -> 0 geometrically
  (kappa = 0.823). Everything not in a depth-d seam gap is in a Ford patch, an acute gap (LPS: full measure), or on
  countably many curves. Intersection over d of the depth-d seam gaps = the seam (diameters -> 0).
* **C^1 across the seam.** Each piece Q whose patch lies in cl G(a, b) satisfies
  |DQ(x) - Dq_a(S(a))| <= M diam G(a, b) + |DP_c(z) - Dq_a(S(a))| for a contact z of the subtree, M a Hessian bound
  on compacts. DP_c(z) = Dq_c(z) + ((z_xi - S_xi(c))/k^2, 0), Dq_c(z) = H(c) z - J I(c) is continuous in (c, z), and
  |z_xi - S_xi(c)| <= 2.17 (dX + dY). So the oscillation of Du* over G(a, b) is O(dX + dY) (M bounded on compacts),
  and Du* extends continuously to the seam with Du*(S(c)) = Dq_c(S(c)) for every real c.
* **Lemma R hypotheses** then hold near the seam: D_j = open Ford patches and open acute-gap regions (Du Lipschitz with
  the Hessian bound; inside acute gaps by LPS Thm 7.2 [R]); N' = seam (meets steep lines once, Theorem 1) plus
  countably many patch-boundary arcs (each an LPS curve with monotone tangent angle [R], so finitely many hits per
  line) plus contact points.

Addendum to 2.3: the seam's one-sided tangents at a rational S(a) (slopes -1 left, +1 right) are exactly the two
45-degree lines through S(a) on which P_a - Y_a = ((xi - S_xi)^2 - (eta - S_eta)^2)/2k^2 vanishes. So locally the
seam follows the zero set of P_a - Y_a (the lower half of the X), with the P_a cusp inside the lower quadrant and the
Y_a patch above the horizontal tangent.

## 3. Wall gaps  (task 3; scripts `wall.py`, `wall_check.py`, logs `wall.log`, `wall_check.log`)

### 3.1 Theorem 3 (the wall families are linear and explicit)  [proved]

Top wall (the left wall is the same after xi <-> eta, P <-> Y). A quadratic with Hessian (1/k^2, 2, c) whose minimum on
the wall eta = 0 is 0, attained at xi = w, is exactly

    W = eta (eta + c xi + g) + (xi - w)^2/(2k^2)                        (two parameters w, g)

(the eta-free part must vanish to second order at w). Y_n has this form with k = 1 by the integer wall law, and
w_n = I_eta(n) = (tau X(n) - Y(n)/tau)/2 (minimiser of Y_n on eta = 0; I_X = tau X, I_Y = Y/tau at integers, L3c).

(a) Contact of two such pieces (Farey neighbours a < b, D = b - a = 1/(k_a k_b)). W_a - W_b =
    eta((a - b) xi + g_a - g_b) + (xi - w_a)^2/2k_a^2 - (xi - w_b)^2/2k_b^2. Its critical point has
    xi* = (g_a - g_b)/(b - a); the critical value is (xi* - w_a)^2/2k_a^2 - (xi* - w_b)^2/2k_b^2, so gap = 0 iff
    (xi* - w_a)/k_a = +-(xi* - w_b)/k_b. Branch '-': xi* = (k_b w_a + k_a w_b)/(k_a + k_b) (between), and then
    eta* = k_a k_b [(xi* - w_a)/k_a^2 + (w_b - xi*)/k_b^2] = w_b - w_a. Branch '+': xi* = (k_b w_a - k_a w_b)/(k_b - k_a)
    and eta* = -(w_b - w_a). So **with ordered touches (w_a < w_b) the contact lies in the domain iff branch '-'**, and
    then the contact is (xi*_ab, w_b - w_a).
(b) Child at the mediant m (k_m = k_a + k_b), unknowns (w_m, g_m): g_a - g_m = (m - a) xi*_am, g_m - g_b = (b - m) xi*_mb
    (branch '-' for both, forced by (a) with w_a < w_m < w_b). Adding and using g_a - g_b = (b - a) xi*_ab:
    w_m [1/(k_a + k_m) + 1/(k_m + k_b)] = w_a/(k_a + k_m) + w_b/(k_m + k_b), i.e.

        w_m = w_a + sW(r) (w_b - w_a),    sW(r) = (2 + r)/(3(1 + r)) in (1/3, 2/3),    r = k_b/k_a,

    and g_m = g_a - (m - a) xi*_am. Unique. tau-free: the whole wall layer is the rational de Rham curve with weights
    sW, seeded by the integer touches w_n.
(c) Contact triangle of (W_a, W_m, W_b): with Dw = w_b - w_a,
    z_am - z_ab = Dw/(3(1 + r)) (-2, -(2r+1)),  z_mb - z_ab = Dw/(3(1 + r)) (2r, -(r+2)):
    **the same universal triangle T(r) as on the seam** (sec. 2.2), hence acute with angles in [53.13, 67.38] degrees.
    (From (a)-(b): normalised by w_a = 0, Dw = 1, z_ab = (1/(1+r), 1), z_am = (1/(3(1+r)), sW), z_mb = ((3+2r)/(3(1+r)), 1-sW).)
(d) Every contact of the subtree of [a, b] lies in the box [w_a, w_b] x (0, w_b - w_a] (its xi* is a weighted mean of
    two touches in [w_a, w_b], its height a touch increment). Touch increments contract by max(sW, 1 - sW) < 2/3 per level.
(e) Local structure at a touch (w_a, 0): neighbour contacts approach vertically (xi* - w_a = Dw_j/(1 + r_j) with
    r_j -> inf on the right; xi* - w_a = -r_j Dw_j/(1 + r_j) on the left, r_j -> 0), so the W_a patch has a cusp at
    its wall touch tangent to the vertical. Along a chain toward a touch, heights shrink by 1 - sW -> 1/3 or sW -> 1/3
    per step (L6's 'x 1/3 fold rate'), and the two gap branches of (a) merge as w_m -> w_a (L6's fold).

Checks [num] (`wall.log`): closed-form touches = L6's numerically solved `wallexact` touches to 2.5e-12 (15 nodes);
Y_n/Y_{n+1} contact = ((w_n + w_{n+1})/2, w_{n+1} - w_n) to 1e-15 on [-1,0], [-2,-1], [-3,-2]; |gap| <= 4e-17 for all
Farey pairs to depth 9; contact formula to 7e-13; angles in [53.23, 67.38]. Left wall: L6's touches
P_-1 0.323177, P_0 0.681397 give w_{-1/2} = 0.502287 and w_{-1/3} = 0.601793 by (b), as L6 found by root-finding.

Consequences:
* L6's 'the integer wall law is selected' has a one-line reason: the wall family exists in this form only if Y_n
  touches the wall (min = 0); with min = delta != 0 the seeds are not of the form W and the tree has to absorb delta.
* L6's uniqueness of the admissible root at every node is (a)-(b).

### 3.2 Wall-gap fill, area, C^1  (same structure as sec. 2.4; the wall is a straight 'seam')

The wall gap G_W(a, b) is bounded by the W_a patch boundary from (w_a, 0) to z_ab, the W_b patch boundary from z_ab to
(w_b, 0), and the wall segment. It splits into the W_m patch (vertices z_am, z_mb, (w_m, 0), vertical cusp at the
wall), the acute gap (W_a, W_m, W_b) (LPS), and G_W(a, m), G_W(m, b).
* [proved] (d): G_W(a, b) is in the box [w_a, w_b] x [0, Dw] provided acute-gap regions lie in their contact
  triangles [R: LPS]. Depth-d wall gaps in [n, n+1] have total area <= sum Dw^2 <= (2/3)^d (w_{n+1} - w_n)^2 -> 0.
* [num] contact triangles pairwise interior-disjoint and strictly above the wall: depth 12, 4095 per unit interval on
  [-1,0] and [-2,-1], 0 overlaps, min height 1.8e-6 > 0 (`wall_check.log`). [open] proof at all depths (the wall
  subtree normalised by (w_a, Dw) depends on r only, so a self-similar containment polygon P(r) with P(1+r), P(r/(1+r))
  placed inside P(r) and disjoint from T(r) would prove it; the box of (d) is not enough: for r < 1, T(r) dips into
  the box of [a, m]).
* C^1 at the wall and u* = 0 there: every degenerate wall piece l_c = eta(eta + c xi + g_c) vanishes on eta = 0; on
  pieces whose patch lies in cl G_W(a, b), u* agrees with W_a to first order at a contact in the box, so
  |u* - W_a| <= M Dw^2 there (M a Hessian bound), and |W_a| <= Dw (|psi(w_a)| + O(Dw)) on the box (W_a = 0 and
  D W_a = (0, psi(w_a)) at (w_a, 0)): u* = O(Dw) on G_W(a, b), so u* -> 0 at the wall. Du* on G_W(a, b) is within O(Dw) of (0, c w + g_c)|_{c = a}: Du* extends
  continuously to the wall with Du* = (0, psi(xi)), psi(w_c) = c w_c + g_c. This is the continuum version of the data's
  boundary layer u = eta^2 + eta psi(xi) (L6 7.2).

## 4. Lemma R / Theorem V hypotheses for the assembled u*  (task 4)

Domain: Omega = (0, 1) x (0, 3/2); everything below is for the top-left quadrant Q = (0, 1/2) x (0, 3/4) and extends
by the reflections xi -> 1 - xi, eta -> 3/2 - eta (all c = 0 pieces and the band are invariant; sec. 4.3).

### 4.1 The decomposition

Pieces (all Hessians on dGamma_3 a.e. where they are used):
* seam families P_c, Y_c (c rational <= 0), from sec. 1-2; degenerate q_c only on the seam (measure 0);
* top-wall family W_c (c rational in (n, n+1), n <= -1) and left-wall family (Hessian (2, 1/k^2, c)), sec. 3;
  degenerate l_c only on the walls;
* LPS gasket pieces inside every acute contact triangle (four kinds: seam P side, seam Y side, top wall, left wall);
* the band b = xi(xi - 1) on eta > h.

Open sets D_j:
* the open patches of the Ford pieces P_c, Y_c, W_c, W^L_c (curvilinear triangles; vertices: two Farey contacts and
  the seam point S(c) or wall touch; the integer pieces Y_n, P_n are quadrilaterals with vertices
  z_{n-1,n}, S(n), z_{n,n+1} and the wall touch);
* the open acute-gap regions (each filled by LPS);
* the band {h < eta < 3/2 - h}, and P_0, Y_0 patches, which contain the symmetry axis.
Around each pair Y_n, Y_{n+1}: they touch at z^Y_{n,n+1} = ((w_n + w_{n+1})/2, w_{n+1} - w_n) (sec. 3.1), which is a
common vertex of the Y-side seam gap G^Y(n, n+1) and the top-wall gap G_W(n, n+1). So the Y side of Q is exactly
union_n [Y_n patch, G^Y(n, n+1), G_W(n, n+1)] plus the corner; same for the P side with the left wall, down to the
band. [This adjacency is proved at the level of contact points (sec. 3.1 identity); the region statement is (G4).]

Residual N' = seam (and its mirror) + countably many patch-boundary arcs + countably many contact / touch points +
the line eta = h (and its mirror) + the axis pieces' boundaries.

### 4.2 Checklist (L9 sec. 4.5 numbering), status after L10

| # | item | status |
|---|---|---|
| 1 | Hessians in dGamma_3: Ford P_c, Y_c, W_c, W^L_c are Ford circles tangent to x = 0 or x = +-2; gaskets are LPS circles; band diag(2,0) | Ford/wall: [R] LPS circle description (+ L6 num 1e-9); band [proved, L9]; gaskets [R] |
| 2a | C^1 at every Farey contact (seam and wall families) | **[proved]**: seam (L7 Lemma 4 + exact moments, sec. 2.0); walls (sec. 3.1 (a)-(b), gap = 0 by construction) |
| 2b | C^1 across acute gaps | [R] LPS Thm 7.2 (C^{1,1} fill), acuteness **[proved]** for every triple (Thm 2, Thm 3 (c)) |
| 2c | C^1 across the seam (incl. irrational points) | [proved given (G1), (G2), (G4)]: sec. 2.4, oscillation O(dX + dY) |
| 2d | C^1 at the walls, u* = 0 there | [proved given (G1), (G2'), (G4')]: sec. 3.2 |
| 2e | P_0 / band along eta = h; axis xi = 1/2 | **[proved]**: P_0 - b = (eta - h)^2/2; q_0, P_0, Y_0 symmetric about xi = 1/2 because S_xi(0) = 1/2, I_eta(0) = 1/2 |
| 3 | seam is a 1-Lipschitz graph; meets every line of slope >= 1 in absolute value at most once | **[proved]** (Thm 1) |
| 3' | patch-boundary arcs meet a.e. line in e1 (vertical), e2 (slope 2) finitely often | [R] LPS (monotone tangent angle of Apollonian curves); the arcs at seam points / wall touches end with vertical or horizontal tangents (secs. 2.3, 3.1 (e)), consistent |
| 3'' | |N'| = 0 (unfilled area -> 0) | [proved given (G1), (G2), (G4)]: seam gaps <= 4.71 pi kappa^d (dX0 + dY0)^2, wall gaps <= (2/3)^d Dw0^2; inside acute gaps [R] LPS |
| 4 | Hessians bounded on compacts of Omega | **[proved]**: piece entries <= |c| + 3, and a compact K at positive distance from the corners meets only pieces with c >= -N_K (level n pieces lie within O(lam^n + mu^n) of the corner) |
| 5 | acute triangles filled by LPS | acuteness **[proved]**; fill [R] |
| 6 | wall layers exist and satisfy 1-5 | explicit **[proved]** (Thm 3); tiling as for the seam |
| 7 | u* continuous on cl Omega, 0 on the walls and at the corners | walls: sec. 3.2 (given G'); corners: values of level-n pieces on their region are O(|n| (lam^2n + mu^2n) + lam^n + mu^n) -> 0 [proved for the pieces; region containment as (G3)] |
| 8 | u* - b = 0 exactly for h <= eta <= 3/2 - h | **[proved]** by construction |

Open geometric inputs (everything else reduces to them plus LPS):
* (G2) all Farey contact triangles (seam P and Y sides) pairwise interior-disjoint and off the seam: [num] depth 12.
* (G2') same for the wall families: [num] depth 12 (one-parameter self-similar, the natural first target).
* (G4), (G4') the tiling statement (curves simple, regions as described).
* Lam_Y != 0 at every node (else a Y-side gap degenerates to a point; harmless for the tiling, but it would need a
  separate word in (G4)).
* LPS statements [R] (orchestrator asked for verbatim Thm 5.5, Lemma 6.1, Defs 5.6-5.8, Cor 1.4, Thm 7.2).

### 4.3 What L10 hands to L6 / L8

Exact formulas (no root-finding anywhere):
* seam: X, Y by the mediant rule with sX(r), sY(r) (sec. 1.1); exact moments thX, vX, thY, vY (sec. 2.0); q_c, P_c,
  Y_c from I, R (`l10core.py`, class Seam: S, q, P, Yp at any Farey point, exact up to float rounding);
* contacts: z^P_ab, z^Y_ab (sec. 2.1); contact triangles = c Lam T(r) (Thm 2);
* walls: W_c = eta(eta + c xi + g_c) + (xi - w_c)^2/2k^2, w_m = w_a + (2+r)/(3(1+r)) (w_b - w_a),
  g_m = g_a - (m - a) xi*_am, contact (xi*_ab, w_b - w_a), seeds w_n = I_eta(n) (`wall.py`, build()).
For L8: Theorem 1 (a)-(c) and Theorem 3 (a)-(c) are finite algebra (positivity of explicit polynomials, linear
recursion) and should formalise directly; Theorem 2 needs arithmetic in Q(tau) (identities mod 2t^3 - t^2 - 3t - 2).

## 5. Toward (G2): reduction of the P side to two one-parameter problems  (`seam_modes.py`, `wall_hull.py`)

* For a fixed Stern-Brocot address below [a, b], every subtree contact and seam point is S(a) + dX u + dY v with u, v
  depending only on the address (all formulas of secs. 1-2 are linear in the endpoint increments). Hence the subtree
  of [a, b] lies in S(a) + dX H_X(r) + dY H_Y(r) (Minkowski sum), where H_X(r), H_Y(r) are the hulls of the pure modes
  dY = 0 and dX = 0. Each pure mode is a one-parameter (r) self-similar family, like the wall (children of a pure mode
  stay pure, since rho -> rho sY/sX or rho (1 - sY)/(1 - sX) keeps 0 and inf fixed).
* P side: T_ab = dX T_X + dY T_Y vertexwise with T_X, T_Y homothetic (Lam_P > 0 in both modes). So if one direction n
  separates T(r) from the left-child hull in BOTH modes (and likewise for the right child, and left from right child),
  it separates them for every (dX, dY) >= 0, and (G2) on the P side follows by induction over the tree (two triangles
  are separated at their lowest common ancestor). [num] A common separating direction exists at every tested r in
  {0.02, 0.1, 0.3, 0.7, 1, 1.5, 3, 8, 40}, for T vs left child, T vs right child, and left vs right child (depth-11
  hulls, normals on a 0.05-degree grid). [open] a proof for all r (needs explicit containment polygons for the pure-mode
  hulls, as for the wall).
* Y side: the reduction **fails**: Lam_Y = dX (r tau + 1) - dY (r + tau) has opposite signs in the two modes, so the
  Y-mode triangle is point-reflected and no common separating direction exists (checked: none at any tested r, for
  any of the three pairs). The Y side genuinely depends on rho; (G2) there needs a two-parameter argument. This is
  also where L3c's branch ambiguity lives (rho near 1), so it is the delicate side.
* Wall (G2'): one parameter only. [num] convex hulls of the two child subtrees (with their wall endpoints) avoid the
  interior of T(r) and each other at r in {0.01, ..., 100} (`wall_hull.py`). The hulls have vertical tangents at the
  wall endpoints (the cusps), so a proof needs containment polygons with vertical sides; the constraint at the
  junction is explicit: the right-side height of the left child's polygon (normalised) must satisfy
  y_R(1 + r) <= 3(1 + r)/(2(2 + r)) so that its edge from z_am stays below T's bottom edge (slope (r-1)/(2(1+r))).
