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
  **f' = +-1 a.e. in xi [proved, L12: lines/L12/NOTES.md sec. 4, d69fb3b]** (originally stated here as an open conjecture), i.e. the measures dX and dY on c are mutually singular (Gibbs-type
  measures of the Stern-Brocot tree with different weights sX(r) != sY(r)). If true, the seam is a 45-degree zigzag
  at every scale: locally along one of the two zero lines of P_c - Y_c. Not needed for Lemma R; relevant for the
  shape of seam gaps (sec. 2). L12's proof: at every node the left child gets the fraction sX(r) >= tau^2/K > 1/2 of dX
  and sY(r) <= (tau+1)/K < 1/2 of dY, so the martingale strong law gives disjoint carrying sets for dX and dY. L12 also
  gives the closed form dX = X0 lam^n (1 - lam) lam^l mu^r (k_b + tau k_a)/(tau + 1) for every seam increment (mirror for
  dY), checked by the orchestrator against the mediant rule on 24573 intervals to 1.8e-43.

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

## 6. Round 2: LPS identification, (G2) redone, P5, corners  (after the orchestrator's 17:46-18:04 messages)

Targets (L9 Theorem I, sec. 4.0 of L9 NOTES): P2 (C^1 at seam, walls, Farey interfaces), P4 (local Hessian bounds),
P5 (residual in countably many rectifiable curves), P1a near the corners, and (C1)-(C2) of L9 Prop. C.

### 6.1 The construction is LPS's, exactly  [num, 1e-8]

LPS conventions (orchestrator's quotes): circle of Hessian (a, b, c) has centre (a - b, 2c), radius a + b - 2; a
direction at packing angle alpha corresponds to physical angle alpha/2 in (xi, eta) (eta down).
* (Def 5.1, chord rule) every edge of every Farey contact triangle, being the chord of one parent's boundary between its
  contacts with the other two, lies along l^{1/2}(centre(G) - centre(parent)), G = inner Descartes circle of the triple:
  381 edges per family (seam P, seam Y including Lam_Y < 0 nodes, top wall), max angle error 4e-8 deg
  (`lps_check.py`). This is Theorem 2 seen from the packing side: T(r) depends on r only because the Ford triple's
  circle geometry does.
* (Thm 5.5 + Lemma 6.1, end tangents and splitting point) with the end tangent of parent i at its contact with j at
  angle arg(C_j - C_i)/2, the predicted contact of parent a with the gasket piece G of (a, m, b),
  centroid(z_ab, z_am, c_a), equals the true contact of one of the 3-4 roots of the tangency system for G, to
  <= 3e-9 relative, at 6 triples x 3 families (`lps_check3.py`). So the right gasket root is "the LPS root"; the
  others are off by >= 0.1 of the edge (consistent with L6's two-root observation, root matching the data).
* Lines as generalised circles explain sec. 2.3 and 3.1 (e): the seam line x = 0 seen from a P centre is at packing angle
  pi, so P_a's boundary is vertical at S(a); from a Y centre at angle 0, so Y_a's boundary is horizontal there; the wall
  line x = -2 from a top-wall centre is at angle pi: vertical at the wall touch. The left-wall family (line x = 2 at
  angle 0) is horizontal at its touch, i.e. perpendicular to the left wall, the mirror statement.
* Correction accepted: the acute-gap fill region is convex and bulges outward beyond its contact triangle; it lies in
  the hexagon conv{z_ab, c_a, z_am, c_m, z_mb, c_b} (c_i = intersection of the end tangents of parent i's arc), with
  right-angle corners at the contacts (automatic: the two tangents at z_am are at arg(C_m - C_a)/2 and
  arg(C_a - C_m)/2 = that + pi/2).

### 6.2 (G2) with the LPS regions  [num]

`lps_regions.py`, depth 12 on [-1, 0]: 4095 hexagons per family (seam P, seam Y, top wall): all convex, none smaller than
its contact triangle, **0 overlapping pairs, 0 meeting the seam (resp. the wall)**. diam(hexagon)/diam(contact triangle)
<= 1 + 2e-7 over depth 11, so the diameter/area bounds of secs. 2.4 and 3.2 stand with the same constants.
Proof at all depths: still [open] (sec. 5 reduction applies unchanged to hexagons, since c_i is also linear in (dX, dY)
for a fixed address on the P side and the tangent directions depend on r only).

### 6.3 Model patch outlines  (`patch_outline.py`, `patch_outlines_-1_0.json`)

From contacts + LPS recursion only (no fitting): for the seam gap [-1, 0], side P and side Y: the closed outline of the
P_{-1/2} (resp. Y_{-1/2}) patch (arc facing the fill of (-1, -1/2, 0), then the chain boundaries facing G(-1/2, 0) and
G(-1, -1/2), 12 chain steps each, closing at S(-1/2)); the boundaries of P_{-1}, P_0 facing G(-1, 0) down to S(-1),
S(0); the three arcs of the (-1, -1/2, 0) fill. Checks: outlines are simple polygons; P-side curves lie on or below the
seam, Y-side on or above, touching it only at seam points; P_{-1/2} patch spans xi in [0.2693, 0.4472],
eta in [0.2323, 0.3688]; P_{-1}'s boundary facing G(-1, 0) reaches xi = 0.358 (data, L6: P_-1 patch to xi 0.334,
window-limited). Sent to L6 for a cell-by-cell test against W = 7200.

### 6.4 P5: rectifiability  [proved, given the decomposition]

* Seam: a 1-Lipschitz graph over [0, 1/2] (Theorem 1), length <= sqrt2/2. (Rectifiability alone: S_xi monotone and
  |dS_eta| <= dS_xi give total variation of S_eta <= 1/2, so length <= 1/sqrt2 directly.)
* Every boundary arc of a fill region is an Apollonian curve: convex (LPS Thm 5.5), hence rectifiable, length <= the sum
  of the two sides of its outer triangle (x_j, c_i, x_k). The Ford patch boundaries are countable unions of such arcs
  plus their accumulation points (seam points / wall touches). The walls are segments. So N' lies in countably many
  rectifiable curves (P5), and L9's Eilenberg route gives Lemma R in any directions.

### 6.5 Corners: exact covariance, (C1), (C2), P1a  [proved for Ford and wall pieces; fills by LPS uniqueness]

**Proposition K.** Let R f(y) = lam^2 f(y/lam) - y1 y2 as in L9 6.1, and let u*[eps] denote the construction with the
X-mode amplitude X0 and Y-mode amplitude eps (X(c - n) = lam^n X(c), Y(c - n) = mu^n Y(c), Y(0) = eps). Then for every
n >= 0 the rescaled level-n picture lam^{-2n} u*(lam^n y) + n y1 y2 equals u*[eps_n], eps_n = Y0 (mu/lam)^n =
Y0 tau^{-2n} (orchestrator's identity lam = tau^2 mu), piece by piece, with the Hessian label c - n mapped to c.

Proof. Every coefficient of q_c, P_c, Y_c is a homogeneous polynomial in the mode data: linear parts are linear in
(I_X, I_Y, X, Y), constants are quadratic in them (int X^2, int Y^2, S_xi^2, S_eta^2), with no other dependence on the
level. Under c -> c - n the X data scale by lam^n, the Y data by mu^n (exact, sec. 1.1, and int_{-inf}^{c-n} X =
lam^n int_{-inf}^c X); the rescaling divides linear parts by lam^n and constants by lam^{2n}, and n y1 y2 restores the
Hessian label. So every X factor becomes 1 and every Y factor (mu/lam)^n: the Y amplitude is eps_n. Wall pieces: seeds
w_n, g_n are linear in the mode data, the recursion (Thm 3) is linear with coefficients depending only on the Farey
address: same conclusion. Fills: R is a dilation plus the c-shift, which maps the band packing to itself and preserves
tangency and C^1 contact; the fill of a gap is unique given its three contact points (elementary uniqueness of L9 PROOF
sec. 4.3, which supersedes the earlier citation of LPS Thm 6.3 / Cor 1.4), so the
fill of the image is the image of the fill. Numerically (`corner_cov.py`): coefficient differences <= 3.3e-16 at
n = 1, 3, 6 for q, P, Y pieces and wall pieces. []

Consequences:
* (C2): u_n = u*[eps_n] with eps_n -> 0 geometrically. The X-mode part is exactly invariant; the Y-mode enters linear
  parts with (mu/lam)^n and constants with (mu/lam)^n (XY cross terms in S_xi^2) and (mu/lam)^{2n} (Y^2 terms). So all
  coefficients of Ford and wall pieces on the annulus are bounded uniformly in n (they are continuous in eps on the
  compact [0, Y0]; for fills: each fill piece agrees to first order with its parents at contacts inside the annulus,
  with Hessians bounded, so |Du_n| is bounded on each fill region by |D parent| at a contact + M2 diam).
* (C1) Hessians: on the annulus only labels c in a fixed window occur (after the shift), so all Hessians lie in a
  bounded set: Ford H(c) + e e^T/k^2, wall (1/k^2, 2, c) and (2, 1/k^2, c), fill circles inside Ford gaps (bounded
  centres and radii <= 1). This includes the walls: wall-family Hessians are bounded up to the wall. C^{1,1} on the
  annulus: the same P2/P5 argument as everywhere else (conditional on (G2), (G4)).
* With L9 Prop. C: |D^2 u*(x)| <= M2 + ln(r0/r)/ln(1/lam) + 1, i.e. **C(1 + ln 1/r) with slope 1/ln(1/lam) = 1.529**
  (measured 1.5 ln(1/r), brief 3.6), |Du*| <= C r(1 + ln 1/r), |u*| <= C r^2 (1 + ln 1/r): P1a at the corners.

### 6.6 P1a on the walls: contacts are dense  [proved]

* Top wall: w is strictly increasing on the Farey points of each [n, n+1] (increments positive, contracting by
  max(sW, 1 - sW) < 2/3 per level, Thm 3), so consecutive depth-d touches are at most (2/3)^d (w_{n+1} - w_n) apart:
  dense in [w_n, w_{n+1}]. w_n = (tau X(n) - Y(n)/tau)/2 increases in n: w_{n+1} - w_n = (tau dX - dY/tau)/2 > 0 iff
  rho = dY/dX < tau^2 on [n, n+1], and rho_n = rho_0 (mu/lam)^n <= 0.774 < tau^2 = 2.94. w_n -> 0 as n -> -inf and
  w_0 = 1/2. So the touches are dense in (0, 1/2], and each touching piece has min 0 there (u* = 0 at every touch).
* Left wall: the same with P_n touches I_xi(n) = (tau X(n) + Y(n)/tau)/2, increasing, -> 0, = h at n = 0; below h the
  wall borders the band b, which vanishes on xi = 0. So u* -> 0 on a dense subset of the walls (P1a's second clause),
  and with sup |Du*| < inf (corners: 6.5; walls: wall Hessians bounded, 6.5 (C1)) L9's Lemma B1 gives continuity with
  zero boundary values.

### 6.7 Status after round 2

Proved outright: Theorems 1-3, exact moments, cusp/tangent structure, Proposition K, density of wall touches,
rectifiability of the seam. Proved given LPS [R, quotes now in hand] plus (G2)/(G4): P2, P4, P5, P1a, (C1)-(C2), area -> 0.
Numerical only: (G2) at depth 12 with the correct LPS regions; Lam_Y != 0. Open: (G2) and (G4) at all depths.

## 7. Round 3: Lam_Y != 0 (proved), the invariant Q, local structure, the topology lemma

Work split (orchestrator 18:13Z): L11 builds the containment polygons + interval arithmetic for (G2); L10 does
Lam_Y != 0, the topology (G4), and analytic structure for the Y side.

### 7.1 Theorem 4 (an exact invariant of the tree; Lam_Y never vanishes)  [proved]  (`lamY.py`, `lamY.log`)

Put Q := rho (r + tau)/(r tau + 1) on each Farey interval (rho = dY/dX, r = k_b/k_a). Then

    Q(left child) = Q/tau^2,      Q(right child) = tau^2 Q,

as identities in r, rho and t (sympy; they hold for every t, not only at tau). On the unit interval [-n-1, -n]:
r = 1, rho = rho_0 (mu/lam)^n = rho_0 tau^{-2n} (lam = tau^2 mu), so Q = rho_0 tau^{-2n}. Hence on every Farey interval

    Q = rho_0 tau^{2j},   j = (#right steps) - (#left steps) - n,   rho_0 = Y0(1 - mu)/(X0(1 - lam)) = 0.774246584668...

and Lam_Y/Lam_P = (1 - Q)/(1 + Q). Interval arithmetic: tau^{-2} < rho_0 < 1 (rho_0 in [0.7742465846680932,
0.7742465846681030], tau^{-2} = 0.340071...). So Q != 1 for every j: **Lam_Y != 0 at every node**, and uniformly
|Lam_Y|/Lam_P >= min((1 - rho_0)/(1 + rho_0), (rho_0 tau^2 - 1)/(rho_0 tau^2 + 1)) = 0.127239 (attained at j = 0;
the depth-12 numerical minimum was 0.127). The Y-side triangle orientation is sign(1 - Q): uniform (Lam_Y > 0) for
j <= 0, flipped for j >= 1. Numerical check: Q/(rho_0 tau^{2j}) = 1 to 3.5e-9 over depth 10 on [-3, 0].
Proof of the recursion: with sY/sX = (r tau + tau + 1)(r + tau)/((r tau + 1) tau^2 (r + tau + 1)) and
(1 - sY)/(1 - sX) = tau^2 (r tau + r + 1)(r + tau)/((r tau + 1)(r tau + r + tau)), the factors (1 + r + tau)/((1 + r) tau + 1)
and (r + tau + r tau)/(r tau + 1 + r) of Q at the children cancel everything except tau^{-2}, resp. tau^2.

### 7.2 Consequences for the Y-side cover (passed to L11)

* The normalised Y-side configuration at a node is a function of (r, Q) (rho = Q (r tau + 1)/(r + tau)), and Q only
  takes the discrete values rho_0 tau^{2j}. So the two-parameter (r, rho) cover becomes **countably many one-parameter
  families r -> config(r, j)**. Since rho is in (Q/tau, Q tau) for all r, |j| large means rho -> 0 (j -> -inf) or
  rho -> inf (j -> +inf), i.e. small perturbations of the pure X / pure Y modes, which are separable on their own
  (sec. 5: each pure mode alone has separating directions at every tested r). Hence: pure modes with a uniform margin,
  plus finitely many j in between, each a one-parameter cover in r. (r and j are not tied: L^k R^k returns to j = 0 with
  r -> 0, R^k L^k with r -> inf; so every j occurs with r ranging over a dense set.)
* Negative result: writing (dX, dY) as a nonnegative combination of mode A (pure X), mode B (Q = 1, rho = rho_1(r),
  the degenerate configuration) and mode C (pure Y) does not help: mode B alone is not separable (its triangle is a
  point surrounded by the children's hulls: no separating direction for T vs left child at r = 0.1, 1, 8). (`ymodes.py`)

### 7.3 Local structure at Ford-Ford contacts  [num, `local_check.py`]

At a parent-child contact z (parent c, child m), the two fill regions with a corner at z (fill(a, m, b) and the chain
fill on the other side) occupy two ADJACENT right-angle sectors of the cross formed by the two tangent lines
l_c, l_m (angles arg(C_m - C_c)/2 and that + pi/2). Two patterns:
* child-cusp (LPS Remark 5.9): both fills on the child's side of l_c, opposite sides of l_m; the parent's boundary is
  smooth through z, the child has a cusp along l_m. All P-side and wall contacts (254 + 254 at depth 7).
* parent-cusp: both fills on the same side of l_m, opposite sides of l_c; the child's boundary is smooth, the parent
  has a cusp. Occurs only on the Y side: 43 of 254 contacts, and **exactly** at the contacts whose two adjacent gaps have
  Q on opposite sides of 1 (254 of 254 agree), i.e. where the triangle orientation flips. Not a contradiction with LPS:
  Remark 5.9 is about pieces inside one triangulation; here the two fills are different triangulations sharing two
  outer pieces.
So (H-L'): "the two fill corners at a contact are adjacent sectors" holds everywhere; which piece is cusped is decided by
sign(1 - Q) on the two sides.

### 7.4 Lemma T (topology: (G2) => (G4))  [proof given here; uses (G2c), (H-L'), (G3), LPS Thm 5.5 / Def 5.6]

Hypotheses.
(G2c) (closed form of (G2), the statement L11 should certify): the closed fill regions of all Farey triples (one side,
one family) are pairwise disjoint except that two regions sharing a contact point meet exactly in that point; no fill
region meets the seam (resp. wall).
(A) each fill region is compact convex with boundary the union of three simple arcs (Apollonian curves) meeting only at
the three contacts [R: LPS Thm 5.5, Def 5.6 and the remark after it, Thm 7.1].
(G3) [proved] fills of the subtree of [a, b] lie within 6.51 (dX + dY) of S(a) (contacts within 2.17 (dX + dY); hexagons
within diam(T) of their z_ab, sec. 8.1-8.2; the earlier constant 2.17 applied to contacts only).
(H-L') adjacency of the two fill corners at each contact (sec. 7.3).

Definitions. For Farey neighbours x, y and the chain d_1 = y, d_{j+1} = x (+) d_j (-> x), let alpha_j be the arc of
fill(x, d_{j+1}, d_j) on x's side, from z_{x d_j} to z_{x d_{j+1}}. Put Gamma_x^{(y)} := closure of union_j alpha_j
(from z_xy to S(x)). For [a, b] with mediant m: J_ab := Gamma_a^{(b)} u Gamma_b^{(a)} u S([a, b]).

Claims.
(i) Gamma_x^{(y)} is a simple arc from z_xy to S(x), and Gamma_x^{(y)} = alpha_1 u Gamma_x^{(x (+) y)}.
    Proof: consecutive alpha_j share exactly z_{x d_{j+1}} (G2c + (A)); non-consecutive ones lie in fills with no
    common contact, hence are disjoint (G2c); alpha_j lies in a set of diameter <= 8.68 (dX_j + dY_j) -> 0 around
    S(x) (G3: the hexagon lies within diam(T) <= 4.34 (dX_j + dY_j) of its z_ab, 8.1; the diameter bound was misquoted as 4.34 before, referee 3a C3),
    and S(x) is on no fill (G2c). Concatenating parametrisations on [1 - 2^{1-j}, 1 - 2^{-j}] and sending
    1 to S(x) gives a continuous injective map of [0, 1]. The recursion is the definition with the first arc split off.
(ii) J_ab is a Jordan curve. The two Gammas share only the fill(a, m, b), whose a- and b-arcs meet only at z_ab (A); the
    other fills of the two chains have no common contacts (G2c). The Gammas meet the seam only at S(a), S(b) (G2c);
    S([a, b]) is a simple arc (Theorem 1).
(iii) The interior of J_ab is the disjoint union of int fill(a, m, b), int P_m-patch, int G(a, m), int G(m, b), and the
    three cut arcs A1 = Gamma_m^{(a)} (S(m) to z_am), A2 = Gamma_m^{(b)} (S(m) to z_mb), A3 = arc_m(fill(a, m, b))
    (z_am to z_mb), minus their endpoints on J_ab; the P_m patch is the Jordan domain bounded by A1 u A2 u A3.
    Proof: the cut arcs are simple ((i), (A)), have endpoints on J_ab (z_am is the end of alpha_1 of Gamma_a^{(b)},
    z_mb likewise, S(m) on the seam), and their relative interiors are disjoint from J_ab and from each other ((A) where
    two arcs belong to the same fill, e.g. A1's first arc and alpha_2(a) are two arcs of the chain fill (a, a (+) m, m) and
    meet only at z_am; (G2c) for arcs of different fills; A1, A2 meet only at S(m) by the argument of (ii)). Each open
    cut arc is connected and misses J_ab, so it lies wholly inside or wholly outside. A1 and A2 lie inside: near S(m)
    the curve J_ab is the seam alone (the Gammas stay at positive distance from S(m)), and A1, A2 leave S(m) along
    the vertical tangent on the P side (sec. 2.3), i.e. into the region below the seam, which near S(m) is the inside
    (J_ab's other parts lie below the seam arc and the inside of J_ab near the seam arc is the side facing them).
    The theta-curve theorem (a Jordan domain cut by an interior cross-cut is the union of two Jordan domains bounded
    by the cut and the two complementary boundary arcs) applied to A1, then A2, gives (placement of A2, referee 3a B2:
    after the cut by A1, int J_ab = int J_am u J' u (A1 minus endpoints). z_mb is not on J_am: it is not a seam point, and the
    only fill of the [a, m]-subtree sharing a Farey pair with fill(a, m, b) is the chain fill (a, a (+) m, m), which meets it
    only at z_am != z_mb (F, (II)). So a small ball around z_mb misses cl(int J_am), which lies in J_ab u int J_am. A2 starts at
    z_mb, lies in int J_ab, so it meets J'; being connected and disjoint from J_am and A1, it lies in J'.)
    int J_ab = int J_am u int J_mb u int D u (A1 u A2 minus endpoints), with D bounded by
    alpha_1(a) u A1 u A2 u alpha_1(b). A3 lies in D: the fill(a, m, b) is connected, its interior misses J_ab, A1, A2
    (G2c), and by (H-L') its corner at z_am is the sector between alpha_1(a) (on J_ab) and A3, adjacent to the sector
    of the chain fill, which lies in int J_am; so int fill(a, m, b) is not in int J_am, not in int J_mb (same argument at
    z_mb), and not outside J_ab (it borders alpha_1(a) from the side opposite to P_a's cusp-free side... see the
    caveat), hence in D. Cutting D by A3 gives fill(a, m, b) and the P_m patch.
(iv) Iterating (iii), the depth-d residual of G(a, b) (complement of the open fills, open Ford patches, and the
    depth-d seam gaps) is contained in the countable union of the arcs; intersecting over d with (G3) gives that every
    point of cl G(a, b) is in an open fill, an open patch, on an arc, or on the seam.

Caveat (honest): the step "int fill(a, m, b) lies in D and not outside J_ab" uses the side of alpha_1(a) on which the
fill lies, which is local data at z_am and z_ab given by (H-L') and the tangent directions; I have checked it
numerically as part of `local_check.py` (adjacent sectors) and `lps_regions.py` (fills off the seam), but a clean
statement needs one more explicit hypothesis that L11 can certify with its polygons: (S) each fill region lies on the
seam side of the arcs of its outer pieces' chain boundaries (equivalently: fill(a, m, b) is contained in the closed
region bounded by the polygon z_ab -> chain contacts of a -> S(a) -> seam -> S(b) -> chain contacts of b -> z_ab).
With (S), (iii) is complete. The Y side is the same with the parent-cusp pattern at the Q-flip contacts: the cut arcs
then leave S(m) horizontally into the Y side (Y_m's tangent there is horizontal and the patch lies above), and the
adjacency argument is unchanged.

## 8. Correction of (G1), (G2), (G2'): the fill region is the LPS hexagon Z, and Z is explicit  (`hexagon_area.py`)

Orchestrator 18:20Z, from the LPS text (Def 5.7, Thm 7.1, Sec. 7.2, Lemma 7.4): the closure of an acute-gap fill is the
convex hexagon Z = conv{x1, c3, x2, c1, x3, c2}, with c_i the intersection of outer piece i's end tangents. Z has right
angles at the contacts and bulges past every edge of the contact triangle. Sec. 2.4's (G1) ("the region lies in its
contact triangle") was wrong as stated. Corrected statements (these supersede secs. 2.4, 3.2, 4.2 where they differ):
* (G1) [R: LPS Def 5.7, Thm 7.1, Sec. 7.2] the fill of an acute gap lies in its hexagon Z, is C^{1,1} with Hessians on
  dGamma, and its boundary arcs are the outer pieces' patch boundaries.
* (G2) / (G2') [num; L11 to prove] the hexagons Z of all Farey triples (seam P side, seam Y side, each wall family) are
  pairwise interior-disjoint, meet only at shared contacts, and do not meet the seam (wall). Numerically:
  sec. 6.2 (depth 12, 4095 per family, 0 violations) already used these Z.
* (G3) holds with Z in place of the contacts, with a larger constant (below). Sec. 2.4's containment "G(a, b) lies in
  the convex hull of S([a, b]) and the subtree contacts" needs the apexes added. With them included it is
  G(a, b) in conv(S([a, b]) u subtree hexagons).

### 8.1 Theorem 5 (the hexagon in closed form)  [proved, given LPS's tangent rule]

With LPS's tangent rule (Thm 5.5: tangent of piece i at its contact with j at physical angle arg(C_j - C_i)/2; circle
centre (A - B, 2C)) and the half-angle direction of w = (p, q) being (|w| + p, q): for Ford neighbours the centre
difference is proportional to (x - 1/x, +-2) with x = k_i/k_j, so |w| is proportional to x + 1/x and **all tangent
directions are rational in r**. Normalising the P-side triple as in Theorem 2 (z_ab = 0, z_am = (-2, -(2r+1)),
z_mb = (2r, -(r+2))), sympy gives the apexes

    c_a = (-1, -r),   c_m = (r - 1, -2(r + 1)),   c_b = (r, -1),

so Z = z_ab + c Lam_P H(r), with H(r) = {(0,0), (-1,-r), (-2,-(2r+1)), (r-1,-2(r+1)), (2r,-(r+2)), (r,-1)}. Also:
* right angles at all three contacts (exact);
* **area(Z) = 3 (r^2 + r + 1) = (3/2) area(T)** exactly. The three outer triangles have areas 1, (r+1)^2 and r^2
  times area(T)/(4(r^2 + r + 1)), which sum to area(T)/2. (This is the orchestrator's 3/2 at 1e-12, now an identity.)
* Y side: Z = z_ab + c Lam_Y swap(H(r)) (coordinates swapped, point-reflected when Lam_Y < 0). Top wall:
  Z = z_ab + Dw/(3(1 + r)) H(r) (the wall centres differ from the P ones by a constant shift, so the tangents are the same,
  and the contact triangle is the same T(r)). Checked against the constructed hexagons over depth 8: relative error
  <= 7e-9 (all three families).
* Z lies in the disc of radius diam(T) about z_ab: the squared distances from z_ab to the five other vertices are
  r^2 + 1, 4r^2 + 4r + 5, 5r^2 + 6r + 5, 5r^2 + 4r + 4, r^2 + 1, all <= 5r^2 + 6r + 5 = |z_am - z_mb|^2.

For L11: every hexagon is an explicit rational polygon in r, scaled by the linear form Lam (P, Y) or Dw (wall) and
placed at z_ab. Hexagons of gaps that share a contact have straight sides along the same tangent line there, with zero
margin. They should be separated by that exact line.

### 8.2 Updated (G3) constant

Each subtree contact is within 2.17 (dX + dY) of S(a). Each subtree triangle has diam <= 4.34 (dX' + dY') <= 4.34 (dX + dY).
So each subtree hexagon lies within 2.17 + 4.34 = 6.51 times (dX + dY) of S(a), and G(a, b) lies in the disc of radius
6.51 (dX + dY) about S(a). The area bound of depth-d seam gaps becomes pi (6.51)^2 kappa^d (dX0 + dY0)^2 -> 0. Same
conclusion; only the constant changes. Wall: the subtree hexagons lie within 2 sqrt2 Dw = 2.83 Dw of (w_a, 0) by the same argument,
since the contacts are in the box [w_a, w_b] x (0, Dw] and the triangle diameters are <= sqrt2 Dw, and the contact z_ab itself is within sqrt2 Dw of (w_a, 0).

## 9. Lemma T without (S); local structure (H-L') proved  (round 4)

### 9.1 (H-L') from Theorem 5  [proved]

At the contact z_am (parent a, child m): fill(a, m, b) has its corner there, with rays toward c_a and c_m. In
Theorem 5's normalisation these are c_a - z_am = (1, r+1) (along l_a) and c_m - z_am = (r+1, -1) (along l_m). The chain fill
fill(a, a (+) m, m) is the triple (a', b') = (a, m) with r' = 1 + r and z_{a'b'} = z_am. By Theorem 5 it is
z_am + (positive) H(1 + r), and its rays at z_am point toward c_a' and c_b', i.e. along (-1, -(r+1)) (l_a, the opposite
ray) and (r+1, -1) (l_m, the same ray). So on the P side and the walls (positive scale factors):
* a's two arcs leave z_am in opposite directions along l_a (a smooth);
* m's two arcs leave along the same ray of l_m (m has a cusp);
* the two fills lie in adjacent sectors on the same side of l_a.
Same at z_mb: rays of fill(a, m, b) are (-(r+1), -r) (l_m) and (-r, r+1) (l_b); fill(m, m (+) b, b) has
r'' = r/(1+r), and its rays, after multiplying by (1+r), are (-(r+1), -r) (l_m, same ray) and (r, -(r+1)) (l_b, opposite).
Child cusp again. Y side: the same with swapped coordinates, each fill scaled by its own Lam_Y. If the two gaps' Lam_Y
have the same sign, the pattern is child-cusp; if opposite (Q on opposite sides of 1), one fill is point-reflected, which
turns it into the parent-cusp pattern. This explains sec. 7.3's 254/254 exactly. In every case the two fill corners
are adjacent right-angle sectors.

### 9.2 Lemma T, revised: (G2c-side) => (G4)  [proved, given LPS (A) and (G2c-side)]

The single input from L11 (wording corrected per orchestrator 18:29Z; adjacent hexagons may share a segment of the
common tangent ray at a shared contact, e.g. Z(-1,-1/2,0) and its P-side chain children share segments of length
0.037 and 0.065, as 9.1 predicts):
(G2c-side) (1a) hexagons Z of two Farey triples with no shared contact are disjoint (closed);
(1b) hexagons with a shared contact z have disjoint interiors, and their intersection lies on a tangent line through z
     (l_m in the child-cusp pattern, l_a in the parent-cusp pattern);
(2)  every P-side (Y-side) hexagon lies in the open P side {0 < xi < 1/2, eta > f(xi)} (resp. {eta < f(xi)}), with f the
     seam graph (Theorem 1). Walls: {eta > 0} (top), {xi > 0} (left).
Step from hexagons to closed fills [proved, given LPS Thm 5.5 (A)]: a fill F lies in its hexagon Z, and F meets the
line l through a contact z only at z. Reason: Z is convex with an edge on l (its corner at z has a side on l), so the only
points of Z on l form the edge [z, apex]. The arc of F tangent to l at z is an Apollonian curve, strictly convex
(tangent angle alpha/2 strictly monotone), so it touches l only at z. The other two arcs lie in their outer triangles
and the contact triangle. Those are spanned by vertices of Z that are not on l, plus z, so they meet l at most in z.
Hence by (1b) two closed fills sharing z meet exactly in {z}, and by (1a) closed fills without a shared contact are
disjoint. This is the 'closed fills meet only at shared contacts' statement (G2c) used in sec. 7.4. The Jordan curve J_ab
and the theta-curve cuts of sec. 7.4 / below use only closed fills (arcs lie in closed fills), never hexagons. Hexagons
enter only through (2), to place fills on their side of the seam, and through (G3) for diameters.

Changes to sec. 7.4, step (iii):
* A1, A2 inside J_ab. J_ab lies in the closed P side: the Gammas lie in hexagons, and the seam arc is on the graph. Take
  p just below a seam point S(c), c in (a, b), c != m, and q far above it. The vertical segment [p, q] meets J_ab only
  at the seam point x0 above p, because above the graph there are no P-side points. Near x0, J_ab is the graph alone
  (the Gammas are compact and disjoint from the seam). The two local sides of an arc of a Jordan curve lie in different
  complementary components. q is in the unbounded one, so p is inside. Hence the open region just below the seam arc
  lies in int J_ab. A1 and A2 leave S(m) into the P side (they lie in P-side hexagons), so they meet int J_ab. Being
  connected and disjoint from J_ab, they lie inside.
* fill(a, m, b) inside, not via (S). By 9.1, at z_am the curve J_ab is the union of a's two arcs, both tangent to l_a
  there (C^1 through z_am in the child-cusp case). A1's first arc leaves z_am along l_m on the side of l_a that contains
  the fill corner (same ray as the fill's m-side). A1 is inside J_ab, so that local side of J_ab at z_am is
  int J_ab. The fill's corner lies on that side, so int fill(a, m, b) meets int J_ab. Since int fill(a, m, b) is
  connected and misses J_ab, A1 and A2, it lies in the face D of sec. 7.4. Parent-cusp case: J_ab has a cusp at z_am
  (a's two arcs on one ray). A1 leaves along l_m, perpendicular to the cusp, into the complement of the thin cusp
  region, so that complement is the inside. The fill's corner is a right-angle sector in the same complement.
* Y side: the same with the vertical segment going downward.
Everything else in sec. 7.4 is unchanged. So **(G4) is a plain consequence of (G2c-side) + LPS (A)**. The extra
hypothesis (S) of sec. 7.4 is no longer needed.

### 9.3 For L8 (added to the hand-off list of sec. 4.3)

Theorem 4 is short exact algebra, Lean-ready:
* Q := rho (r + t)/(r t + 1). With sX, sY as in sec. 1.1, Q(1 + r, rho sY/sX) = Q(r, rho)/t^2 and
  Q(r/(1 + r), rho (1 - sY)/(1 - sX)) = t^2 Q(r, rho), as rational-function identities (any t > 0).
* rho_0 = Y0(1 - mu)/(X0(1 - lam)) with X0 = (t+1)/(t^2+1), Y0 = 1 - X0, mu = 1/(t^2+t+1), lam = t^2 mu. The bound
  t^{-2} < rho_0 < 1 at the root of 2t^3 - t^2 - 3t - 2 is a two-sided polynomial sign check on an interval enclosing
  tau, e.g. [1.714805916733985, 1.714805916733987], or nlinarith with the cubic.
* Then Q = rho_0 t^{2j} != 1 for every integer j: if j >= 0, Q >= rho_0 > t^{-2}... precisely: for j = 0, Q = rho_0 < 1;
  j >= 1, Q >= rho_0 t^2 > 1; j <= -1, Q <= rho_0 t^{-2} < 1.
Theorem 5 (apexes) and Theorem 3 (wall recursion) are also finite rational algebra.

### 9.4 Data check of the model patch outlines (L6, lines/L6/NOTES.md sec. 14 on claude/line-L6-bounds)  [num]

The outlines of sec. 6.3 (no fitted inputs) were tested by L6 against the verified W = 7200 identity, window-8 Hessian
labels:
* P_{-1/2}: 99.65% of 324319 matched cells lie inside the outline, the rest at most 2.8 cells outside; 93.6% of the interior
  is labelled (window erosion, cusp at S(m)). Predicted extent xi [0.2693, 0.4472], eta [0.2323, 0.3688]; data cells
  xi [0.2726, 0.4415], eta [0.2386, 0.3673].
* Y_{-1/2}: 99.98% of 30651 cells inside, at most 1 cell outside.
* Piece values minus u on the patches: -0.24..-0.18/L (P) and -0.25..-0.23/L (Y). This is the uniform finite-size offset.
* All 4041 curvature-12 gasket cells (4/3, 3/4, -1/2) lie inside the predicted fill region of (-1, -1/2, 0).

## 10. Two items for the LPS referee (docs/referee_C1.md)

### 10.1 Theorem 6 (LPS chord rule for every Farey contact triangle)  [proved]  (`chord_rule.py`)

For every Farey triple (a, m, b), in each family (P, Y, wall), every edge of the contact triangle is parallel to the
half-angle line l^{1/2}(c_G - c_i) of the parent i whose two contacts it joins. Here G is the inner Soddy circle of
the triple and c the packing centre (A - B, 2C). Proof: normalise k_a = 1, k_b = r, k_m = 1 + r, a = 0 (Farey triples are
similar up to this, and the shape identity of Theorem 2 is in these units). Then:
* G is rational: curvature 4(k_a^2 + k_a k_b + k_b^2), using the identity
  k_a^2 k_m^2 + k_m^2 k_b^2 + k_b^2 k_a^2 = (k_a^2 + k_a k_b + k_b^2)^2 for k_m = k_a + k_b. P side: centre
  (7/(4(r^2+r+1)), (2r+1)/(r^2+r+1)) and radius 1/(4(r^2+r+1)), tangent to all three circles (exact residual 0).
* |c_G - c_i| = rho_G + rho_i is rational, so the half-angle direction (|w| + p, q) of w = c_G - c_i is rational.
* The cross product of each edge of T(r) (Theorem 2; Y side: coordinate swap) with the corresponding half-angle
  direction is identically 0 in r (sympy).
* Walls: the centres are those of the P side shifted by (-2, 0), so the identity is the P one.
The scalar factors c Lam_P, c Lam_Y (either sign), Dw/(3(1+r)) do not affect parallelism. Together with Theorem 2 (which
is exact modulo the cubic), the chord rule is exact on our contacts. This makes sec. 6.1 (i) [proved]. The referee's
route (LPS Lemma 7.5 / Obs. 2.6 applied to the proved C^1 matching at non-collinear contacts) gives the same conclusion
independently.

### 10.2 Convexity of the filled region R = Z minus the outer degenerate triangles  [proved, given LPS Thm 5.5]

R is bounded by the three Apollonian arcs gamma_i (outer piece i's arc from x_j to x_k). By Thm 5.5 the tangent angle along
each gamma_i is monotone, and its end tangents are the hexagon sides x_j c_i and c_i x_k. So gamma_i lies in the outer
triangle (x_j, c_i, x_k), and traversed from x_j to x_k its tangent turns monotonically by pi - angle(c_i) in the same
rotational sense as the traversal of the hexagon. At each contact x_k the two arcs are tangent to the two perpendicular
hexagon sides (Theorem 5: right angles), so the corner of R there has interior angle pi/2 and exterior turn pi/2, in the
same sense. Total turning of ∂R = sum_i (pi - angle(c_i)) + 3 pi/2. The hexagon's angles sum to 4 pi = 3 (pi/2) +
sum_i angle(c_i), so sum_i angle(c_i) = 5 pi/2 and the total turning is 3 pi - 5 pi/2 + 3 pi/2 = 2 pi. So ∂R is a
simple closed curve (the three arcs meet only at the contacts, LPS Def. 5.6 remark) whose tangent direction turns
monotonically through exactly 2 pi, with all corner angles <= pi. Such a curve bounds a convex region. Hence R is convex.
(The same argument with the outer degenerate triangles added back gives the convexity of Z, LPS Thm 7.1.) Lemma T uses
only that R, i.e. the closed fill, is a compact set bounded by the three arcs, and that it is connected. Convexity is
used only in the 9.2 step "fill ∩ l = {z}", where R in Z is enough.

### 10.3 Shape of the P_m cusp at S(m): logarithmic, not power-law  [num + heuristic]

`l10core.SeamPath` computes any Farey point exactly by descending its Stern-Brocot path, so chains of depth 30+ are
cheap. `patch_outline.py` now uses it. `patch_outlines_-1_0.json` was regenerated with 30 chain steps per side.
Width of the model P_{-1/2} patch at depth delta below S(-1/2) (horizontal cut of the outline):

| delta | 1e-2 | 1e-3 | 1e-4 | 1e-5 | 1e-6 | 1e-7 |
|---|---|---|---|---|---|---|
| width/delta | 0.294 | 0.181 | 0.133 | 0.106 | 0.088 | 0.076 |
| (width/delta) ln(1/delta) | 1.35 | 1.25 | 1.22 | 1.217 | 1.216 | 1.218 |

So **width ~ 1.22 delta / ln(1/delta)**: the boundary is tangent to xi = S_xi(m) (a cusp in the sense of zero angle), but
it is only logarithmically thinner than a wedge. Heuristic: the chain contacts sit at heights v_j ~ C q^j with
horizontal offsets ~ v_j / r_j and r_j ~ j, so width ~ 2 ln(1/q) delta / ln(1/delta); q ~ lam gives 1.31.
Consequence for data (L6 sec. 16), corrected per orchestrator 18:42Z: the log cusp explains why the P_m patch looks
linear (a wedge) over a finite window, and it explains L6's W = 4800 slope. A least-squares line through
1.22 d/ln(1/d) over L6's continuum window [~2 cells, 0.02 L] has slope 0.322 at W = 4800 and 0.320 at W = 7200; the model is
the same in continuum units at every W. So the model does NOT explain the drop to 0.20 at W = 7200 (60% below the model).
That value is unexplained until L6's overlay of the regenerated outline is done.
Y_m: smooth horizontal boundary, no pinch
(confirmed by L6).

Update (L6 sec. 19, commit 8c91bc1 on claude/line-L6-bounds): the overlay is done. The outer span of the data P_{-1/2}
labels follows the model outline's horizontal cut within 4 cells on both sides, for delta from 3 cells to 0.03, at
W = 4800 and W = 7200, with no trend in delta (an O(1/W) offset). The 7200 slope of 0.20 was a measurement artefact. An
unlabelled strip of lattice width (8 cells at window 4) runs vertically through the patch at xi = S_xi(-1/2), on 251
of 267 rows. L6's earlier width measure counted only one side of it. So the data agree with the model cut (width/delta
0.22 -> 0.44 over delta 0.003 -> 0.03), consistent with the log law. A +-4-cell offset cannot separate it from a power law.
Remark on the strip: xi = S_xi(m) is exactly the line where P_m - q_m = (xi - S_xi(m))^2/2k^2 vanishes to second order
(the rank-one degeneracy of P_m against the seam family). A lattice phase defect of the P_m tiling along that line is
plausible. It has measure zero in the continuum and does not affect u*. [open, lattice level only]

## 11. Lemma G: global assembly of the quadrant (referee 2, issue 1), and the face fix (issue 4)

Notation. Q = [0, 1/2] x [0, 3/4] (top-left quadrant), h = I_xi(0), beta = S_eta(0). Families: seam-P, seam-Y (Ford pieces of
each unit interval [n, n+1], n <= -1), top wall (W_c, c in [n, n+1]), left wall (mirror). Y_n is a member of both the seam-Y and
top-wall families, and P_n of both seam-P and left-wall. Wall touches: w_n = I_eta(n) (top), v_n = I_xi(n) (left). Chains as
in sec. 7.4: Gamma^S_{Y_n}(n +- 1) (seam-Y family, from z^Y to S(n)), Gamma^W_{Y_n}(n +- 1) (top-wall family, from
z^Y_{n,n+-1} to (w_n, 0)); same for P_n with the left wall.

### 11.1 Exact facts used  [proved]

Code path for every number in sec. 11: `lemmaG_checks.py` (log `lemmaG_checks.log`): l10core.Seam (seam),
wall.build (top wall; left wall = wall.build on the xi <-> eta swapped P pieces), lps_regions.hexagon (hexagons; equal to the
Thm 5 closed form to 7e-9, hexagon_area.py), depth 9 per unit interval [-1,0], [-2,-1]. Rerun 2026-12-12: B1 margins >= 3.4e-6
(xi) and >= -7e-13 (eta, rounding) for both walls; B2 margins >= 4.7e-6 (xi), 0 (eta, attained at z_ab); eta(z^P) two-mode fit
residual 2e-16; left-wall box bound true for n = -1..-11 (relative margin ~8%); E3: S_eta in [6.8e-3, 0.2538] on [-6, 0].

(E1) w_0 = 1/2 for every tau. I_X(0) = X0 (lam + thX(1)(1 - lam))/(1 - lam) = tau X0 iff lam/(1 - lam) = tau^2/(tau + 1)
     iff lam K = tau^2, true by lam = tau^2/K. I_Y(0) = Y0 (mu + thY(1)(1 - mu))/(1 - mu) = Y0/tau iff mu K = 1. Then
     w_0 = I_eta(0) = (tau X0 - Y0/tau)/2 = ((tau^2 + tau) - (tau - 1))... = (tau^2 + 1)/(2(tau^2 + 1)) = 1/2 (sympy: 0
     residual for general t). These two lines also discharge referee issue 6 (Seam.lean's centre_closure hypotheses).
(E2) v_0 = I_xi(0) = h by definition. P_0 - b = (eta - h)^2/2 is the c = 0 wall law (sec. 2.0, residual 6e-17).
(E3) The seam lies strictly inside (0, h) in eta for xi in (0, 1/2]: S_eta = (X - Y)/2 > 0 (on [n, n+1], X >= X(n) =
     X0 lam^k > Y0 mu^{k-1} >= Y, for k = -n >= 1, since X0 lam > Y0 and lam > mu), and S_eta <= X/2 <= X0/2 = 0.344 < h.
     S(0) = (1/2, beta) is on the axis. The seam meets the top wall only at the corner (0, 0).
(B1) Top-wall hexagons of [c, c'] lie in (w_c, w_c') x [Dw/3, Dw], with Dw = w_c' - w_c. Proof: Z = z_ab + Dw/(3(1+r)) H(r).
     The xi-offsets of H(r) range over [-2, 2r], attained at z_am, z_mb, whose xi are weighted means of touches in
     (w_c, w_c'). The eta-offsets range over [-2(r+1), 0], so eta is in [Dw/3, Dw]. Left wall: the mirror,
     (0, Dv] x (v_c, v_c') in (xi, eta). With (E1), (E2): top-wall Z is in {0 < xi < 1/2, eta > 0} and left-wall Z in
     {xi > 0, eta < h}. Hexagons of different unit intervals lie in disjoint open strips.
(B2) Seam-P hexagons of [a, b] lie in the open strip S_xi(a) < xi < S_xi(b), with eta <= eta(z^P_ab). Proof: the xi-extremes
     of H(r) are at z_am, z_mb, whose xi are means of the strictly increasing S_xi over [a, m], [m, b]. The eta-offsets of H are
     <= 0 and Lam_P > 0. Every subtree contact has eta <= that of its parent's z_ab (same reason), so the whole subtree is
     below eta(z^P_{n,n+1}) = 0.448919 lam^k + 0.053368 mu^k (k = -n - 1; exact two-mode form, both coefficients > 0),
     at most 0.50229 < h. Consequences: seam-P Z is in {eta < h}; seam-P hexagons of different unit intervals are disjoint;
     and inside one interval the two child subtrees are separated by the line xi = S_xi(m).
(B4) Local structure at the integer contacts z^Y_{n,n+1}, z^P_{n,n+1}, all n <= -1  [proved]. The triple (n, n + 1/2, n + 1)
     has r = 1 in every family. Signs: Lam_P > 0 always; Lam_Y > 0 on every unit interval, since there Q = rho_0 tau^{-2k} < 1
     (Theorem 4, k = -n - 1 >= 0); Dw = w_{n+1} - w_n > 0 and Dv = v_{n+1} - v_n > 0 (6.6). So all four scale factors are
     positive for every n, and the sector picture is the same at every integer level (no case split). H(1) =
     {(0,0), c_a = (-1,-1), z_am = (-2,-3), c_m = (0,-4), z_mb = (2,-3), c_b = (1,-1)} (Theorem 5).
     * Y side. Seam-Y hexagon: z + c Lam_Y swap(H(1)). Its corner rays at z are swap(c_a) = (-1,-1) (along Y_n's tangent, Y_n
       being the 'a' piece) and swap(c_b) = (-1, 1) (Y_{n+1}'s tangent). Top-wall hexagon: z + (Dw/6) H(1), with rays
       c_a = (-1,-1) (W_n = Y_n) and c_b = (1,-1) (W_{n+1} = Y_{n+1}). Both families use the same circles for Y_n, Y_{n+1} (W_n = Y_n
       as quadratics), so the tangent lines are the same. The two corners are the cones {(-1,-1), (-1,1)} (left) and
       {(-1,-1), (1,-1)} (up), which are adjacent and share Y_n's ray (-1,-1). Y_n's two arcs leave z along the same ray (-1,-1):
       Y_n has a cusp. Y_{n+1}'s arcs leave along (-1,1) and (1,-1), opposite rays: Y_{n+1} is smooth through z, and its patch is
       the half-plane side containing (1,1).
     * P side. Seam-P hexagon: z + c Lam_P H(1), rays (-1,-1) (P_n) and (1,-1) (P_{n+1}). Left-wall hexagon: the xi <-> eta
       mirror of the wall form, z + (Dv/6) swap(H(1)), rays (-1,-1) (P_n) and (-1,1) (P_{n+1}). The corners are the up cone and the
       left cone, adjacent along P_n's ray (-1,-1). P_n has a cusp there and P_{n+1} is smooth, with its patch on the (1,1) side.
     * Numerical confirmation (n = -1, -2, lemmaG_checks / sec. 11 session log): seam-Y rays (-0.7071,-0.7071), (-0.7071,0.7071);
       wall rays (-0.7071,-0.7071), (0.7071,-0.7071), n = -1..-4 and both sides; the overlap is the segment from z to the nearer
       apex c_a on the shared ray, of length 0.0080 (n = -1) and 0.0136 (n = -2) on the Y side. (Earlier I quoted 0.016 for n = -1;
       that was the perimeter of the degenerate intersection polygon, i.e. twice the segment.)
     Consequence for Lemma G Step 2: at z_{n,n+1} the cuts leave as follows. Cut (a) (Y_n's seam chain) leaves along the
     shared ray (-1,-1)'s seam side, i.e. bounding the left cone. Cut (b) (Y_n's wall chain) bounds the up cone along the same
     ray. The boundary already present at that stage, Y_{n+1}'s chains, is the straight-through line (-1,1)/(1,-1). So both
     cuts enter the open region on the (-1,-1) side of Y_{n+1}'s line, which is the current region. The P side is the same
     with the cones swapped.

### 11.2 Inputs certified elsewhere (L11)

(G2c-side) for each of the four families, within each unit interval; (alpha_Y), (alpha_P), (beta3) as sent to the
orchestrator (closed hexagons of seam-Y vs top wall disjoint except the pair at z^Y_{n,n+1}, which meet on Y_n's ray; the same
for P vs the left wall; top-wall Z in the Y side, left-wall Z in the P side); and
(gamma_Y) seam-Y hexagons of DIFFERENT unit intervals are disjoint. Lemma G needs only this disjointness, not any strip.
  Correction (orchestrator / L11, 19:18Z): my earlier suggestion that each Y hexagon of a general Farey [a, b] lies in the
  diagonal strip X(a) < xi + eta < X(b) is FALSE (80 of 127 hexagons at depth 7 leave their own strip, e.g. (-2, -5/3, -3/2)
  reaches 0.31638 > X(b) = 0.30861); I had only checked whole unit intervals. The "child separation at once" claim is
  withdrawn. At the unit-interval level the strip holds numerically (lemmaG_checks.log: [-1,0] Y hexagons have xi + eta in
  [0.36187, 0.68873] inside (0.35822, 0.68894); [-2,-1] in [0.18816, 0.35822], which touches X(-1) to 5 digits because
  hexagons accumulate at S(-1)), so it is not a usable certificate with margin; L11's cone argument is the route.
By the 9.2 strict-convexity step, closed FILLS of the pair at z^Y_{n,n+1} meet only at z^Y_{n,n+1}.

### 11.3 Lemma G

Under 11.1 and 11.2, Q is the union of the closures of:
G^Y(n, n+1), G_W(n, n+1), G^P(n, n+1), G^L(n, n+1) (n <= -1); the integer patches Y_n, P_n (n <= -1); the patches Y_0, P_0;
the band B = [0, 1/2] x [h, 3/4]; and the corner point. Their interiors are pairwise disjoint. Each closed region is bounded by
a Jordan curve:
* Y_n (n <= -1): S(n) -Gamma^S_{Y_n}(n+1)-> z^Y_{n,n+1} -Gamma^W_{Y_n}(n+1)-> (w_n, 0) -Gamma^W_{Y_n}(n-1)-> z^Y_{n-1,n}
  -Gamma^S_{Y_n}(n-1)-> S(n).
* Y_0: S(0) -Gamma^S_{Y_0}(-1)-> z^Y_{-1,0} -Gamma^W_{Y_0}(-1)-> (1/2, 0) -axis-> S(0).
* P_n: the mirror, with left-wall touch (0, v_n). P_0: S(0) -Gamma^S_{P_0}(-1)-> z^P_{-1,0} -Gamma^L_{P_0}(-1)-> (0, h)
  -line eta = h-> (1/2, h) -axis-> S(0).
* G^Y(n, n+1): J of sec. 7.4. G_W(n, n+1): Gamma^W_{Y_n}(n+1), Gamma^W_{Y_{n+1}}(n), wall segment [w_n, w_{n+1}].
* Inside each gap, Lemma T (sec. 7.4/9.2) gives the tiling into fills, Ford patches and subgaps.

Proof (sequential cross-cuts).
Step 0 (cap / band). The line eta = h from (0, h) to (1/2, h) is a cross-cut of Q. Below it is B; above it is the cap
C = [0, 1/2] x [0, h]. Nothing else meets B: every piece region lies in {eta < h} ((B1), (B2), (E3), and seam-Y/top-wall
material is above the seam, (G2c-side)(2), (beta3)).
Step 1 (seam). By (E3) the seam is a simple arc from the corner (0, 0) to S(0) on the axis, with interior in int C. So it
is a cross-cut: C = C_Y u C_P, with C_Y bounded by the top wall, the axis segment [(1/2, 0), S(0)] and the seam, and C_P
bounded by the seam, the axis segment [S(0), (1/2, h)], the line eta = h and the left wall segment [(0, 0), (0, h)]. By
(G2c-side)(2) and (beta3), all seam-Y and top-wall material lies in C_Y and all seam-P and left-wall material in C_P.
Step 2 (Y side, induction downward from n = 0). Put R_0 = C_Y. Given R_{n+1}, bounded by the top wall [0, w_{n+1}], the chain
Gamma^W_{Y_{n+1}}(n) from (w_{n+1}, 0) to z_{n,n+1}, the chain Gamma^S_{Y_{n+1}}(n) from z_{n,n+1} to S(n+1), and the seam
from S(n+1) to the corner. (For n + 1 = 0 this is C_Y cut by the first cross-cut below.) Make three cuts:
  (a) Gamma^S_{Y_n}(n+1), from z_{n,n+1} (on the boundary) to S(n) (on the seam): it cuts off G^Y(n, n+1);
  (b) Gamma^W_{Y_n}(n+1), from z_{n,n+1} to (w_n, 0) (on the wall): it cuts off G_W(n, n+1);
  (c) Gamma^S_{Y_n}(n-1) u Gamma^W_{Y_n}(n-1), from S(n) through z_{n-1,n} to (w_n, 0): it cuts off the patch Y_n.
  What is left is R_n. Start (n + 1 = 0): first cut C_Y by Gamma^S_{Y_0}(-1) u Gamma^W_{Y_0}(-1) from S(0) to (1/2, 0),
  which cuts off Y_0 against the axis.
Each cut is a valid cross-cut, i.e. a simple arc with endpoints on the current boundary and relative interior in the
current open region:
* Simplicity: each chain is simple (Lemma T (i) for seam chains; the same proof for wall chains, using (G2c-side) of the
  wall family and the box bound (B1) for diameters, which go to 0 at the touch). The two chains of a cut meet only at their
  common point: z_{n-1,n} for (c) by (alpha_Y) + 11.2 (closed fills of different families meet only at z), and S(n) or
  (w_n, 0) otherwise, because the seam family stays off the wall and vice versa ((B1), (E3), (beta3)).
* Not meeting the current boundary except at the endpoints: the boundary consists of the top wall (wall chains touch it
  only at their touch points; seam material is above the seam, hence off the wall by (E3)), the seam (only S(n)), and the
  chains of Y_{n+1}. Material of different unit intervals is disjoint by (gamma_Y) and by (B1) for the walls. Seam vs wall
  material is disjoint except at z_{n,n+1} by (alpha_Y). Within one family and one unit interval, by (G2c-side)(1).
* Inside, not outside: each cut starts at a boundary point with a known one-sided direction into the region. (a) leaves
  S(n) along Y_n's horizontal tangent into the Y side (sec. 2.3; it lies in Y-side hexagons). (b) leaves (w_n, 0) along the
  vertical into eta > 0. At z_{n,n+1} both leave into the open sectors not occupied by Y_{n+1}'s smooth boundary (B4).
  A connected open arc missing the boundary and having points inside is inside.
  (Precise version, referee 3a 1.2: for (a), S(n) is a relative-interior point of the seam piece of the boundary of
  R_{n+1}; the side eta > f is outside C_Y, so the side eta < f is in R_{n+1}. For (b), (w_n, 0) is a relative-interior
  point of the wall segment and eta < 0 is outside Q. The tangent directions are not needed.)
  Cut (c), referee 3a B1 (the tangent method fails at (w_n, 0): W_n has a cusp there, so (b) and (c) leave along the same
  vertical ray). Fix, using only (B1): the wall part of (c) lies in fills of [n-1, n], hence in the open strip
  w_{n-1} < xi < w_n. G_W(n, n+1) is the Jordan domain of a curve in the closed strip w_n <= xi <= w_{n+1}, so it lies in
  that strip. Near (w_n, 0) the only faces of R_{n+1} after cuts (a), (b) are R'' and G_W(n, n+1): the closure of
  G^Y(n, n+1) misses (w_n, 0), and earlier faces meet the wall only in [w_{n+1}, 1/2]. Hence the wall chain of (c) enters R''.
  Its relative interior is connected and misses the boundary of R'', so all of cut (c) lies in R''.
* The theta-curve theorem gives each piece as a Jordan domain bounded by the arcs listed above.
Step 3 (corner). R_n lies in the disc of radius C lam^{-n} about the corner: its boundary is the wall segment [0, w_n] plus
chains of Y_n of size O(lam^{-n}) (G3 and B1 scale with the unit interval's increments, lam^{-n} X0 and mu^{-n} Y0). So
the intersection of all R_n is the corner point, and Q minus the corner is covered.
Step 4 (P side). The mirror, with v_n, the left wall, (B2) for {eta < h}, and P_0 cut off against the axis and the line
eta = h. For the analogue of cut (c), use the left-wall strips in eta: the wall part lies in v_{n-1} < eta < v_n and
G^L(n, n+1) in v_n <= eta <= v_{n+1} (B1 mirrored), exactly as above.
The inclusion of each family's chain material in the right region, used in Steps 1-2, is exactly (G2c-side)(2) + (beta3)
+ (B1) + (B2). []

Remark (NOT proved and NOT used; referee 3a C2): a two-sided corner localisation. P4 and L9 4.5 use only the outer bound
of Step 3 (level-n pieces lie within C lam^{|n|} of the corner). The sketch below rests on an unproved continuity in eps of
infinitely many fills and is kept only as a remark. By Step 3, level-n regions lie in R_{n-1} \ int R_{n+1}. R_{n+1} is in the
disc of radius C lam^{-(n+1)}. The complement of R_n contains the annulus between radii C' lam^{-n} and ..., because the
boundary chains of Y_n are the Proposition K images (scale lam^{-n}, Y amplitude eps_n in [0, Y0]) of a fixed level-0
picture. The distance of those chains from the corner is a continuous positive function of eps on the compact [0, Y0],
hence >= c lam^{-n} with c > 0. So level-n pieces sit at distance in [c lam^{-n}, C lam^{-n}] from the corner. As the
referee suggests, L9 NOTES 4.12 is an alternative route that needs only the outer bound.

### 11.4 Issue 4 (which face the fill lies in), all three families  [proved given 9.1 / 11.1]

At z = z_am (P side, child-cusp), three C^1 arcs leave z: alpha_1(a) = a's arc of fill(a, m, b), tangent ray rho_a;
alpha_2(a) = a's arc of the chain fill fill(a, a (+) m, m), ray -rho_a (a is smooth through z); A1 = m's chain arc, ray rho_m
(the same ray as m's arc of fill(a, m, b): m's cusp). The fill(a, m, b) corner is the sector (rho_a, rho_m), and the chain fill's
corner is the sector (rho_m, -rho_a). The chain fill lies in int J_am. This is 9.2's step "fill inside" applied at the node
[a, m] (it uses only that A1' is inside J_am, by the S(m') argument, and the local side of J_am at z_{a, a(+)m}); it is NOT
Lemma T (iii) at [a, m], which would regress (referee 3a B3). It also uses the elementary local fact: if three arcs leave a
vertex of a theta-curve with distinct tangent rays, the three faces near the vertex are the three sectors. So the sector
next to alpha_2(a) on the rho_m side belongs to int J_am, and the sector (rho_a, rho_m) is on the other side of A1, i.e. in
D (or in int J_mb, which is excluded at z_mb by the same argument). Hence int fill(a, m, b) is in D.
Top wall: identical with the wall family (positive scales, child-cusp at every contact, 9.1).
Y side: where Lam_Y has the same sign in the two gaps, the argument is the same with swapped coordinates. Where the
signs differ (Q crosses 1, parent-cusp, 9.1), a's arcs of both fills leave z along the same ray rho_a (a has a cusp).
Tangent rays alone do not fix their order. But each arc lies in its outer triangle, which has a side on l_a, and by strict
convexity it meets l_a only at z; so alpha_1(a) and alpha_2(a) lie in opposite open half-planes of l_a (checked numerically by
referee 3a, test E), which fixes the cyclic order below,
and m's arcs leave along rho_m (fill(a, m, b)) and -rho_m (chain fill), so m is smooth. A1 is m's chain arc, along -rho_m.
In cyclic order around z: ray rho_a, sector of fill(a, m, b), ray rho_m, the half-plane of m's patch, ray -rho_m (A1),
sector of the chain fill, back to rho_a. Near z, J_am consists of A1 (-rho_m) and a's chain arc (rho_a), and int J_am is
the sector between them that contains the chain fill. The sector of fill(a, m, b) is across the ray rho_a, hence not in
int J_am. It is also not in int J_mb (same argument at z_mb) and not outside J_ab (it borders alpha_1(a) from the side
that A1 enters). So it is in D.

### 11.5 Reduction of the fill-level input (orchestrator's proposal, checked)

Claim. "Closed fills of distinct triples meet only at shared contacts" (used by Lemmas T and G) follows from:
(I) hexagons Z of distinct triples have disjoint interiors, as certified: within each family (all unit intervals), and
    seam-Y vs top wall, seam-P vs left wall (alpha). NOT certified, and not needed: seam-P vs seam-Y and left wall vs
    seam-Y. For those pairs the fill-level statement follows from the side regions (2): seam-P and left-wall Z lie in
    {eta > f}, seam-Y fills in {eta < f} (referee 3a C1). Lemma G uses only this;
(II') contacts of different contact pairs are different points (injectivity);
(a) R ∩ ∂Z = {x1, x2, x3} for every fill R.
Proof: R ⊂ Z, and by (I) Z ∩ Z' ⊂ ∂Z ∩ ∂Z' (convex sets with disjoint interiors). So by (a), R ∩ R' is contained in
contacts(t) ∩ contacts(t'), which by (II') consists of shared contacts. []
(a) [proved, given LPS Thm 5.5]: each of the six sides x_j c_i, c_i x_k of Z is a side of exactly one outer triangle
(x_j, c_i, x_k). gamma_i lies in that triangle, is tangent to its two sides at x_j, x_k, and is strictly convex (tangent angle
alpha/2 strictly monotone), so it meets those sides only at x_j, x_k. The rest of R (the contact triangle and the regions between
chords and arcs) meets ∂Z only at the x_i.
(II') status:
* [proved] seam-P and both walls. Farey intervals are nested or interior-disjoint. Disjoint intervals: their contacts lie in
  disjoint open strips (xi in (S_xi(c), S_xi(d)) for seam-P, since the contact xi is the mean of the strictly increasing S_xi;
  (w_c, w_d) for the walls, by B1). Nested intervals: every child contact has strictly smaller eta than the parent's z_ab
  (seam-P: H eta-offsets -(2r+1), -(r+2) < 0 with Lam_P > 0; walls: heights Dw strictly decrease).
* seam-Y within the family: no monotone coordinate here; now [certified] by L11 via S1-S4 (sec. 12.5, ystrict_proof.py).
* cross-family (seam-Y vs top wall, seam-P vs left wall) away from z_{n,n+1}: now [certified] by L11 (NOTES 4.5,
  commits 0525507, f49074c).
With this, the tangent-ray clause of (1b) is no longer used anywhere: the one-sided directions at contacts (9.1, B4, 11.4)
come from the closed forms of Theorem 5.

## 12. Round for L11 (orchestrator 20:28Z): left-wall (beta3) proved; the S3 corner explained

### 12.1 (beta3) for the left wall, all n <= -1  [proved, interval arithmetic]  (`leftwall_beta3.py`)

Left-wall hexagons of [c, c'] inside [n, n+1] lie in [Dv/3, Dv] x (v_c, v_c'), with Dv <= Dv_n := v_{n+1} - v_n and
v_c >= v_n (B1 mirrored). For x <= S_xi(c1): f(x) = S_eta(c(x)) <= X(c(x))/2 <= X(c1)/2 (Y >= 0; X and S_xi increasing). So
it suffices that some c1 in [n, n+1] has (i) S_xi(c1) >= Dv_n and (ii) X(c1)/2 < v_n. Take c1 = n + 1 + d with d fixed in
[-1, 0], k = -n >= 1, and divide by lam^{k-1}. With X(c1) = lam^{k-1} X(d), Y(c1) = mu^{k-1} Y(d), v_n = (tau X(n) + Y(n)/tau)/2
(exact, 11.1 (E1)), and eps = (mu/lam)^{k-1} in (0, 1]:
  (i)  X(d) + eps Y(d) - tau X0 (1 - lam) - eps Y0 (1 - mu)/tau >= 0,      (ii) tau X0 lam + eps Y0 mu/tau - X(d) > 0.
Both are affine in eps, so it suffices to check eps = 0 and eps = 1. For d = -41/76 (X(d), Y(d) computed by the mediant path
in mpmath interval arithmetic, tau enclosed by a sign change of the cubic) all four are certified positive:
(i) 2.64e-2 (eps = 0), 8.0e-5 (eps = 1); (ii) 2.08e-2, 5.29e-2. Hence every left-wall hexagon lies strictly in
{eta > f(xi)}, for every n. (The eps = 0 window needs tau(1 - lam) <= X(d)/X0 < tau lam, possible since lam > 1/2.)

### 12.2 The S3 corner (L11 3.8): exact asymptotics; the bad point is NOT on the real parameter set  (`s3_corner.py`)

Setting: Y-side node [a, b], r = k_b/k_a -> 0. The grandchild contact g = z^Y_{m', b} (m = mediant, m' = m (+) b), in L11's
normalisation dX = 1 - q, dY = q. With R = r/(1 + 2r) and the increments (dx, dy) of [m', b], put
E = dx/(tau + R) - tau dy/(1 + R tau). Then exactly g - S(b) = (E/2 + O(r), -R E/2), and
    E(r = 0) = -(q (tau^6 + 1) - 1)/(tau K^2),     eta/|xi| = r + c2(q) r^2 + O(r^3),
    c2 = -(3q t^6 + q t^5 + q t + q - t - 1)/(q t^6 + q - 1)   (sympy).
So g approaches S(b) tangentially to the horizontal (first-order slope r, the same as the container edge B -> Z, whose
slope ratio is 2r/(r + 2) = r - r^2/2 + ...: the separation is second order, which is why every finite cover loses
its margin). The approach side is set by sign E(0):
* q > q* = 1/(tau^6 + 1) = 0.03784: from the LEFT and slightly below the horizontal (eta offset > 0);
* q < q*: from the RIGHT and slightly above;
* q = q*: the leading term vanishes and c2 blows up. This is the degenerate corner (s, w) = (0, w*).
In terms of the invariant: as r -> 0, Q -> rho tau and q -> rho/(1 + rho), so q = q* iff Q = tau^{-5} = 0.0674412.
The real set has Q = rho_0 tau^{2j}, and rho_0 tau^{2j} = tau^{-5} would need rho_0 = tau^{-5-2j}. The only odd power of
tau in (tau^{-2}, 1) is tau^{-1} = 0.58316, while rho_0 = 0.77425 (interval-certified: rho_0 > 1/tau). So **the corner
point is not real**. Near r = 0 the real Q values are rho_0 tau^{-4} = 0.08954 (j = -2) and rho_0 tau^{-6} = 0.03045
(j = -3), on opposite sides of tau^{-5}. L11's region "Q <= rho_0/tau^2" contains the non-real value tau^{-5}.
Recommendation: split it into the curves j = -1, -2 and the region Q <= rho_0 tau^{-6}; each stays a fixed distance from
tau^{-5}, so the leading coefficient E(0) has a certified sign on each piece. Real-node check [num, SeamPath]: L^6 R^3,
L^7 R^4, L^8 R^5, L^9 R^6 (Q = rho_0 tau^{-6}, q < q*): g is right of and above S(b), e.g. (+4.1e-6, -8.0e-7).
L^5 R^4, L^6 R^4, L^7 R^5 (Q = rho_0 tau^{-2}, rho_0 tau^{-4}, q > q*): left of and below, e.g. (-9.9e-6, +1.2e-6).
Mirror (band 18, left child's z_am, r -> inf): the same computation with the reversed interval puts the degenerate
point at Q = tau^{5} = 14.83 (horizontal offset proportional to tau dx - dy/tau; rho_LL ~ rho tau^{-4}; Q -> rho/tau).
That is also not real: rho_0 tau^4 = 6.69, rho_0 tau^6 = 19.69.
Whether g is strictly inside U_mu on each real piece then depends on L11's container edges at S(b) in that band. The
expansion above gives the exact first two orders to compare against. If on the q < q* piece the container does not
extend to the right of S(b), the strict S3 would be FALSE there. (II) would then need the alternative in 12.3.

### 12.3 An algebraic route to (II) (possible replacement for the strict point facts)

If two distinct contact pairs {a, b}, {c, d} (same family) had the same contact point z, all of Y_a, Y_b, Y_c, Y_d would
agree to first order at z. Hence every cross pair would have gap 0 with critical point z. Three distinct labels among
them would be three mutually Farey-adjacent fractions, i.e. a Farey triple, with all three contacts equal. That means
Lam_Y = 0, excluded by Theorem 4. With four labels, some cross pair (x, y) is not Farey-adjacent. So (II) follows from
(N) gap(Y_x, Y_y) != 0 (or: no critical point of Y_x - Y_y with value 0) for every non-adjacent pair x, y.
(N) is a statement about explicit quadratics (L7 Lemma 4's gap formula holds for any a < b, with the moments of
sec. 2.0). I have not proved it. Data: non-neighbour gaps are O(1e-4) (L7 sec. 5).

### 12.4 S3 at real nodes: strictly inside; leading-order certificate for the j <= -3 piece  (`s3_check.py`, `s3_asym.py`)

[num, s3_check.log] Using L11's octagon container formulas (copied from lines/L11/yside_hex_proof.py, cont_num; z_ab
from the formula equals the gap solve to 1e-13), g = z^Y_{m', b} is strictly inside U_mu at every real node tested.
* j <= -3 (q < q*, g right of and above S(b)): signed distance/|g - S(b)| = +0.173 (L^6R^3, r = 0.318), +0.087 (L^8R^5,
  r = 0.196), +0.043 (L^10R^6, r = 0.164), +0.028 (L^12R^8, r = 0.124), and similarly for j = -4, -5. The nearest edge is
  always c_b -> B, and in this piece B lies to the RIGHT of S(b) on the horizontal, which is what makes room.
* j = -1, -2 (g left of and below S(b)): margin 0.60-0.64, nearest edge S(b) -> Ap.
So the caveat of 12.2 does not materialise: strict S3 holds on the real set. The margin goes to 0 like r^2.

[proved, symbolic] With u = (r + 1, -r) the direction of the edge c_b -> B, in the normalisation dX = 1 - q, dY = q at fixed q:
  cross(u, g - B)    = a2(q) r^2 + a3(q) r^3 + O(r^4),
  a2(q) = -(5q t^7 - 2q t^6 - 13q t^5 - 15q t^4 - q t^3 + 12q t^2 + 12q t + 4q + 4t^6 + 4t^5 - 12t^3 - 19t^2 - 14t - 4)
          / (2t(3t + 2)K^2),
  cross(u, S(b) - B) = b2(q) r^2 + ...,  b2(q) = (q t^3 + 7q t^2 - 2q t - 4q - 4t^2 + 4t + 4)/(2t(3t + 2)).
The orders r^0 and r^1 vanish identically. a2 is affine in q, with a2(0) = -0.0213, a2(0.03) = -0.0174, a2(q*) < 0: negative on
[0, q*]. b2 is negative there too (-0.033 at q = 0.005, -0.0146 at 0.03). So g is on the same side of the edge line as
the adjacent vertex S(b), with separation of exact order r^2. Also g - S(b) has eta-component -R E/2 < 0 (E > 0 for q < q*),
so g is strictly above the edge B -> S(b) at order r.
For L11: factor the exact s^2 out of the certificate polynomial for the relation "g vs edge c_b B" (the orders 0 and 1
vanish identically, as above). The quotient at s = 0 equals -a2(q) (times positive normalisations), which is bounded away
from 0 on the real pieces Q <= rho_0 tau^{-6} (q <= 0.0174 at s = 0). So the 2D Bernstein certificate has a positive
edge coefficient at s = 0, with no corner degeneracy.
(N) route (12.3): no longer needed for this corner. Honestly, I do not see how to prove gap(Y_x, Y_y) != 0 for all
non-adjacent pairs with the tools at hand; the container route is the realistic one.

### 12.5 S1-S4, as now used (self-contained statement, for the final referee pass)

Objects. Y-side seam family. A node mu is a Farey interval [a, b], c <= 0, with mediant m, children L = [a, m] and
R = [m, b], and grandchildren LL, LR, RL, RR. Its contacts (critical points of Y_x - Y_y, L10 sec. 2.1) are
z = z_ab(mu), z_am, z_mb. Its grandchild contacts are g_LL = z_{a,a(+)m}, g_LR = z_{a(+)m,m} (the left child's z_am and
z_mb) and g_RL, g_RR likewise in R. U_nu is L11's octagon container of a node nu (lines/L11/yside_hex_proof.py, function
container / cont_num): CCW vertices S(a), A, c_a, z_ab, c_b, B, S(b), Ap, where
  Z = z_ab + c Lam_Y swap(H(r)) (L10 Thm 5), c_a and c_b are its apexes;
  A lies on the line through c_a with direction (r+1, 1), at eta = S_eta(a);
  B lies on the line through c_b with direction (r+1, -r), at eta = S_eta(b);
  Ap = apex of the 1-Lipschitz box over the seam chord (slope +1 through S(a), slope -1 through S(b)).
Normalisation: S(a) = 0, dX + dY = 1, q = dY in [0, 1], s = r/(1+r) in (0, 1). Every point is affine in q for fixed s.

Real parameter set (where the facts must hold). Q = rho (r + tau)/(r tau + 1) takes only the values rho_0 tau^{2j}, j in Z
(L10 Thm 4). It is covered by the curves Q = rho_0 tau^{2j} for j = -2, -1, 0, 1, 2, 3, and the regions
Q <= rho_0 tau^{-6} (j <= -3) and Q >= rho_0 tau^{8} (j >= 4), each with s in (0, 1). This covering avoids three points:
Q = 1, where Lam_Y = 0 and S1 fails (z_ab = z_am = z_mb), which needs j with rho_0 tau^{2j} = 1, impossible; and
(s, Q) = (0, tau^{-5}) and (1, tau^{5}), the S3 corner degeneracies of 12.2, which are not real either
(rho_0 != tau^{odd}).

The four strict point facts, required at every node mu with real parameters:
(S1) z_ab(mu) is not in U_L and not in U_R (closed containers);
(S2) z_am is not in U_R, and z_mb is not in U_L;
(S3) each of g_LL, g_LR, g_RL, g_RR lies in int U_mu;
(S4) g_LL and g_LR are not in U_R; g_RL and g_RR are not in U_L.

Consequence (II): contacts of distinct Farey pairs are distinct points. Every contact of the subtree of nu lies in U_nu
(L11 3.7, containment), and int U_L and int U_R are disjoint (L11 3.7). Take two distinct contacts.
* Ancestor and descendant: the descendant lies in U_L or U_R of the ancestor node, and S1 excludes it.
* Contacts h in the L-subtree and h' in the R-subtree of their lowest common node mu: h' is in U_R, so it suffices that
  h is not in U_R.
  - h = z_am (the root contact of L): S2.
  - h a grandchild contact of mu (g_LL, g_LR): S4.
  - h deeper: h is a grandchild contact of some node nu inside the L-subtree. By S3 at nu, h is in int U_nu, which lies in
    int U_L (U_nu is in U_L). And int U_L ∩ U_R is empty: int U_L ∩ int U_R is empty, and U_R is the closure of its
    interior, so a point of int U_L in U_R would have points of int U_R nearby inside int U_L.
Unit intervals are separated by L11 4.4 (135-degree cones).
Combined with interior-disjointness (L11 3.7) and 11.5 (a), this gives the fill-level statement used by Lemmas T and G.
It also gives Y-side (2) via L11 4.2 (i) ("contacts are not seam points" and deeper fills off the seam).

Status. 106 of 108 relations certified by L11 (ystrict_proof.py) on the old covering (regions j <= -1, j >= 2, curves
j = 0, 1). The 2 open ones (S3 for g_RR as s -> 0, and for g_LL as s -> 1) are explained in 12.2/12.4:
* at real nodes g_RR is strictly inside U_mu. The relevant edge is c_b -> B, with
  cross(u, g_RR - B) = a2(q) r^2 + O(r^3) and a2 < 0 on the real pieces (exact formula in 12.4). L11 measures 0.019 s^2.
* L11 is recertifying them on the new covering. The s^2 factor is exact, so the quotient has a positive s = 0 edge.
The mirror (g_LL, s -> 1) is the same with Q = tau^5 between j = 2 and j = 3.

### 12.6 Critical reading of L11 NOTES 4.2 ("(2) for the Y side")

Inputs used below (all certified by L11 on the real covering, for every node by the (s, q) family plus induction):
(N1) nesting: U_L, U_R and Z lie in U_mu (3.7 (ii));
(N2) interior-disjointness: Z, U_L, U_R pairwise, via separating lines; so any two of them meet only on their boundaries (3.7 (iii));
(N3) S1-S4 (sec. 12.5);
(N4) unit intervals: int U(I_n) misses U(I_m) for m != n (135-degree cone nesting, 3.6/3.7: U(I_n) lies in S(-n-1) + cl C, and
     U(I_m), m > n, lies in S(-n-1) + C^c, with C open; similarly at S(-n) for m < n); the root contacts of I_n lie in no other
     unit container (4.4);
(N5) (iv): every unit container lies in {eta > 0} and in {xi < 1/2}, except the vertex S(0) for n = -1;
(N6) (iii): the root contact z^Y(I_n) has eta < f(xi). L11 writes "strictly below the seam" meaning smaller eta (eta points
     down); this wording should be fixed.
Also L10 11.5 (a): R ∩ ∂Z = the three contacts. And U = closure of int U for every container (simple polygons).

(c) Seam points lie in containers [proved, from (N1)]. For a node [a, b], S(a) and S(b) are vertices of U_[a,b]. Every Farey
    c in [a, b] is an endpoint of some descendant node, hence S(c) is in U_desc, which lies in U_[a,b] by (N1). An irrational
    c in [a, b] is a limit of Farey points of [a, b], S is continuous (Thm 1) and U is closed, so S(c) is in U_[a,b] too.
    So S([a, b]) is in U_[a,b]. (L11 3.6 states this in one line; this is the full version.)

(b) R meets the child containers only at contacts [proved]: Z ∩ U_L lies in ∂Z ∩ ∂U_L by (N2). R is in Z and R ∩ ∂Z =
    contacts (11.5 (a)), so R ∩ U_L is contained in the contacts of mu; same for U_R. This holds at every node and depth:
    the certificate is over the whole (s, q) square, so every node is an instance.

(a) Contacts are not seam points [proved, from (N1)-(N4)]. Let h be a contact of a node nu, say h = z_ab(nu) (every contact
    is the root contact of exactly one node), and let c <= 0.
    * c in [a_nu, b_nu]: c lies in the closed interval of a child of nu, so S(c) is in U_L(nu) or U_R(nu) by (c). By S1,
      h is in neither, so h != S(c). This covers c = a_nu, b_nu, m_nu, and irrational c.
    * c in the same unit interval I_n but outside [a_nu, b_nu]: follow the chain from the root node of I_n down to nu. Let
      lambda be the last node on it whose closed interval contains c, kappa its child toward nu, and kappa' the other child.
      Then c is not in cl(kappa), c is in kappa', and S(c) is in U_kappa' by (c).
      - If nu = kappa, then h is z_am or z_mb of lambda: S2.
      - If nu is a child of kappa, then h is a grandchild contact of lambda: S4.
      - Otherwise h is a grandchild contact of some node nu' strictly inside kappa's subtree. By S3, h is in int U_nu', which
        lies in int U_kappa (N1). int U_kappa misses U_kappa', because the two have disjoint interiors (N2) and U_kappa' is the
        closure of its interior.
      In every case h is not in U_kappa', which contains S(c).
    * c in another unit interval I_m: S(c) is in U(I_m) by (c). If h is a root contact of I_n (z_ab, z_am, z_mb of the
      root), then (N4, 4.4) gives h not in U(I_m). Otherwise h is a grandchild contact of a node of I_n, so h is in
      int U(I_n) by S3 + (N1), which misses U(I_m) by (N4).
    * Integer c = -n (the junction): c is an endpoint of both I_{n-1} and I_n, so it falls under the first or second case for
      contacts of either interval, and under the third for all others. The corner c -> -inf is not a point of the domain.

(i) Fills avoid the seam [proved]. Let R be the fill of node nu and S(c) a seam point. By (a), R's contacts are not S(c).
    Other points of R lie in int Z, which is in int U_nu (N1).
    * If c is in [a_nu, b_nu], S(c) is in U_L ∪ U_R, and R meets these only at contacts (b).
    * If c is in the same unit interval but outside, then with lambda, kappa, kappa' as in (a): int U_nu is in int U_kappa,
      which misses U_kappa', and U_kappa' contains S(c).
    * If c is in another unit interval: int U(I_n) misses U(I_m) (N4).

(d) Component step [proved; the xi > 0 input is now certified, see the note after GAP]. R is convex, hence connected.
    * R is in {eta > 0} by (N5).
    * R is in {xi < 1/2}: points of R other than contacts are in int Z, which is in int U(I_n). That lies in {xi < 1/2}
      because U(I_n) is in {xi <= 1/2} and touches the line only at the vertex S(0). Contacts are in U and are not S(0) by
      (a), since S(0) is a seam point.
    * So S(0) causes no problem: no fill contains it.
    The seam is the graph of a continuous f on [0, 1/2] with f > 0 on (0, 1/2] (Thm 1 (d), 11.1 (E3)). So
    {0 < xi < 1/2, eta > 0} minus the graph has exactly the two components {0 < eta < f(xi)} and {eta > f(xi)}.
    * Each fill lies in one of them, by (i) and connectedness.
    * The fills of I_n form a connected union: a parent fill and its chain child fill both contain the shared contact.
    * The union contains the root contact, which is in {eta < f} (N6). So every fill of I_n is in {0 < eta < f(xi)}.
    GAP (small): the argument needs R to lie in {xi > 0}, so that it sits in the strip where f is the boundary. (N5) as
    stated gives eta > 0 and xi < 1/2 but not xi > 0. Numerically every container and hexagon vertex has
    xi >= 0.950 S_xi(a) of its own node (depth 7 on the first 7 unit intervals), but this is not certified. Fix: add
    "all octagon vertices of every unit container have xi > 0" to yside2_parts.py, the same affine-in-eps vertex check as
    (N5). Alternatively the left-hand container vertices could be bounded by S_xi(a) - (something) using the cone at
    S(-n-1), but the cone (0, 135 deg) allows xi to decrease, so it does not suffice alone.
Also: L11 4.2's status header still says "one input open (S3)"; with 12.4/12.5 recertified, only the xi > 0 vertex check
above remains.
    UPDATE: closed. L11 added the xi > 0 vertex check to yside2_parts.py (lines 67-68; log lines 3, 6, ...), so U(I_n) lies in
    {xi > 0, eta > 0, xi <= 1/2} (a polygon lies in the hull of its vertices). Referee 3a checked (d) as sound.
