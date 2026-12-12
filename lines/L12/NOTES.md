# L12: Apollonian curves as de Rham curves; link to the seam

Side line, outside the main proof (lines/L9/PROOF.md does not depend on anything here).
Branch `claude/line-L12-apollonian`. Labels: **[proved]** (argument written out; finite identities checked by the named
script), **[numerical]**, **[conjecture]**. Everything below is **derived here**; novelty is open and left to the
literature line (de Rham himself related his curves to ?, so parts of secs. 1-3 may well be classical).

Notation. T = de Rham trisection: an open polygon (V_0, ..., V_m) becomes the polygon whose vertices are
(2V_i + V_{i+1})/3, (V_i + 2V_{i+1})/3 for i = 0..m-1, in order. s(n) = Stern's diatomic sequence
(s(0)=0, s(1)=1, s(2n)=s(n), s(2n+1)=s(n)+s(n+1)). ? = Minkowski's function, normalised by ?(0)=0, ?(1)=1,
?(mediant(a,b)) = (?(a)+?(b))/2 for Farey neighbours a, b in [0,1].

## 1. Exact identification (task 1)  [known: de Rham 1947 secs. 1-2 (the centroid/parallel rule = trisection, verbatim); re-proved here; only the explicit level-n indexing is written out here]; script `t1_identity.py`, log `t1_identity.log`

LPS sec. 6 step on a triangle (p1, c, p2): s = (p1+c+p2)/3, c1 = (2p1+c)/3, c2 = (2p2+c)/3, children (p1, c1, s), (s, c2, p2).
Level-n LPS triangles = the 2^n triangles after n steps, ordered left to right.

**Theorem 1.** Let Q = (2p1 - c, c, 2p2 - c) and V = T^n(Q) = (V_0, ..., V_{2^n+1}). Then for every n >= 0 the level-n
LPS triangles are exactly, in order,

    ( mid(V_{i-1}, V_i),  V_i,  mid(V_i, V_{i+1}) ),   i = 1, ..., 2^n.

So the level-n LPS points p (shared endpoints) are exactly the 2^n + 1 edge midpoints of T^n(Q), and the LPS control
points c are exactly its interior vertices. No affine normalisation is needed (both constructions are affine-equivariant).

Proof. Induction on n; n = 0 is the definition of Q (p1, p2 are the midpoints of its two edges). For the step it suffices
to treat one triple (A, B, C) = (V_{i-1}, V_i, V_{i+1}), because T acts edge by edge: the two new vertices coming from edge
V_{i-1}V_i are shared by the images of the triples centred at V_{i-1} and V_i. Write p1 = (A+B)/2, c = B, p2 = (B+C)/2.
T produces from (A, B, C) the four consecutive vertices
  A' = (2A+B)/3, B' = (A+2B)/3, C' = (2B+C)/3, D' = (B+2C)/3.
Now B' = (2p1 + c)/3 = c1 and C' = (2p2 + c)/3 = c2 (since A = 2p1 - c, C = 2p2 - c); mid(A', B') = (A+B)/2 = p1;
mid(C', D') = (B+C)/2 = p2; mid(B', C') = (A + 4B + C)/6 = (p1 + c + p2)/3 = s. Hence the triples centred at B' and at C'
are (p1, c1, s) and (s, c2, p2), the two LPS children, in order. []

(Lean-sized: the step is four linear identities in R^2, plus bookkeeping that T is a concatenation over edges.)

**Limit.** Let L_n = max edge length of T^n(Q). An edge of T^n(Q) is either a middle third (length l/3) or joins
(V_{i-1}+2V_i)/3 to (2V_i+V_{i+1})/3 (length |V_{i+1}-V_{i-1}|/3 <= 2L/3), so L_n <= (2/3)^n L_0. An edge midpoint of
T^n(Q) stays an edge midpoint of T^{n+1}(Q) (the middle third keeps it), so the level-n points are nested. Put
gamma(k/2^n) = k-th edge midpoint of T^n(Q) (k = 0..2^n). Every later point gamma(t), t in [k/2^n, (k+1)/2^n], lies in
the level-n triangle i = k+1 (its LPS descendants lie in its convex hull), of diameter <= 2 L_n. So gamma extends to a
continuous curve on [0, 1], and T^n(Q) (cut to the part between its first and last edge midpoints) converges to it in
Hausdorff distance. **The LPS Apollonian curve with data (p1, c, p2) is the de Rham trisection curve of the polygon
(2p1 - c, c, 2p2 - c)**, with LPS's dyadic order as the de Rham parameter. Equivalently it is the attractor of the two
affine maps fixed by (p1, c, p2) -> (p1, c1, s) and (p1, c, p2) -> (s, c2, p2).

**Normal frame** c = 0, p1 = e1, p2 = e2 (every Apollonian curve is an affine image of this one):

    f0(x, y) = (2/3 + (x - y)/3, y/3),    f1(x, y) = (x/3, 2/3 + (y - x)/3),
    linear parts (1/3)[[1,-1],[0,1]] and (1/3)[[1,0],[-1,1]];  gamma(t/2) = f0(gamma(t)), gamma((1+t)/2) = f1(gamma(t)).

**Corollary 2 (exact points and tangents)** [known: de Rham 1947 sec. 5 (sides = (2/3^n) Stern-Brocot vectors), sec. 8 (Stern's sequence, m(h/2^n) = u_h/u_{2^n-h}), sec. 7 (Minkowski's ?); re-proved here. The partial-sum form y = 3^-n sum s(2j+1): known in substance from Baake-Coons, Acta Arith. 2018 (arXiv 1706.00187) Prop. 3.1 via Dumas 2013 (Stern's summatory function is governed by the trisection maps; y(t) = 2 f0(t) in their notation); that this function is the l1-arclength/coordinate of de Rham's curve is not stated there; `t1_identity.py` (B), (C) to n = 10 in exact arithmetic].
In the normal frame, with v_j = (-s(2^n - j), s(j)):

    gamma(k/2^n) = (1, 0) + 3^{-n} sum_{j=0}^{k-1} (v_j + v_{j+1}),   i.e.   y(k/2^n) = 3^{-n} sum_{j<k} s(2j+1),
    x(t) = y(1 - t)   (the swap x <-> y reverses the curve),
    tangent at gamma(k/2^n)  parallel to  (-s(2^n - k), s(k)),  so  u(t) := y'/(y' - x') = ?^{-1}(t)  at dyadic t.

Proof. Edge vectors of T^n(Q): a middle third is 1/3 of its parent edge; the new edge between two cut points is
1/3 of (sum of the two parent edges it joins). Initially the edges are 2(-1, 0), 2(0, 1). By induction the edges of T^n(Q)
are 2 * 3^{-n} w_j with w_j running through the depth-n Stern-Brocot row of vectors between (-1,0) and (0,1) (each new
vector is the sum of its neighbours): w_j = (-s(2^n - j), s(j)), using the standard facts that s(j)/s(2^n + j) is the
depth-n Farey row on [0,1] and s(2^n + j) = s(j) + s(2^n - j). The k-th edge midpoint is p1 plus half of edge 0, all of
edges 1..k-1, and half of edge k. The direction b/(a+b) of w = (-a, b) is the Farey fraction s(j)/s(2^n+j), which by the
mediant definition of ? equals ?^{-1}(j/2^n). The y-form uses s(j) + s(j+1) = s(2j+1). The edge through a midpoint is a
supporting line of the convex curve there, so it is the tangent (C^1 is shown in sec. 2). []

Remarks. (i) Consistency check of the y-formula across levels is the identity s(4j+1) + s(4j+3) = 3 s(2j+1).
(ii) The LPS height ratio 1/3 (sec. 2, (D) in the script) holds exactly at every level.

## 2. Regularity (task 2)  scripts `t2_regularity.py` (log), `t3_closed_form.py` [3]

Normal frame throughout; every statement below is affine-invariant (linear maps preserve C^1, strict convexity, the
classes "curvature 0 / infinite / finite nonzero", and change arclength and tangent angle bi-Lipschitzly).
Tangent variable u = b/(a+b) for tangent direction (-a, b), a, b >= 0 (a smooth monotone function of the angle).
Arc measure: sigma = l1 arclength (equivalent to Euclidean within sqrt2). Depth-n arc A_{n,j} = gamma([j/2^n, (j+1)/2^n]).

**Lemma 3 (the depth-n arcs)** [immediate from de Rham 1947 sec. 5(d), not stated; proved here; exact check `t3_closed_form.py` [3]]. The tangent of A_{n,j} runs over the
Farey interval I_{n,j} = [p/q, p'/q'] = [u_j, u_{j+1}] of the depth-n row, Lebesgue length 1/(q q') <= 1/(n+1), and

    sigma(A_{n,j}) = 3^{-n} (q + q'),      q = s(2^n + j), q' = s(2^n + j + 1).

Proof: the arc runs from the midpoint of edge j to the midpoint of edge j+1 of T^n(Q) along a convex curve tangent to
both edges (Cor. 2); both coordinates are monotone, so its l1 length is the l1 length of the path half-edge j + half-edge
j+1 = 3^{-n}(|w_j|_1 + |w_{j+1}|_1). Tangents stay in the cone of the two edges. qq' >= q + q' - 1 >= n + 1. []

So in the tangent variable the arclength measure nu is a Stern-Brocot "Gibbs" measure: nu(I) = (q + q') 3^{-depth(I)},
whereas Minkowski's measure is d?(I) = 2^{-depth(I)}.

**Theorem 4.**
(a) [known: de Rham 1947 sec. 4, LPS Thm 5.5, de Rham 1959 Thm I, Protasov 2004; re-proved here] C^1 and strictly convex (re-proof of LPS Thm 5.5 in this frame): each point lies in nested arcs whose tangent
    cones shrink (width <= 1/(n+1)) and whose lengths shrink (<= 2 F_{n+2} 3^-n by Lemma 3, as q, q' <= F_{n+2}), so the
    tangent exists and is continuous; every nondegenerate sub-arc contains some A_{n,j}, whose tangent interval has
    positive length, so there is no segment.
(b) [known: global exponent 0 in Protasov 2004 (local exponents in [0, 1.558]); upper bound de Rham 1947 sec. 5(l); sharpness at dyadic points heuristic in Paoletti App. C, implicit in de Rham 1947 sec. 4; the explicit 1/log modulus re-proved here] Modulus of the tangent angle as a function of arclength: omega(delta) is of exact order 1/log(1/delta).
    Lower: gamma(2^-n) = (1 - (n+1)/3^n, 3^-n) and u(2^-n) = 1/(n+1) (Cor. 2), so the arc from p1 of length (n+2)/3^n
    turns by u-amount 1/(n+1). Upper: every depth-n arc has sigma >= 2 * 3^-n (Lemma 3), so two points within
    sigma-distance 2 * 3^-n lie in one or two adjacent depth-n arcs and their u differ by <= 2/(n+1).
    **So the tangent is not Hoelder for any exponent > 0**; 1/log is the sharp global modulus. The same holds at
    every dyadic point gamma(k/2^n) (affine image of p1 from one side and of p2 from the other).
(c) [known: de Rham 1947 sec. 4 (radius of curvature 0 at every vertex); re-proved here] **Curvature is +infinite at every dyadic point** (from both sides): by (b), d theta/d sigma >= c 3^n / n^2
    on the arcs at p1, and affine images keep the ratio within constants. Dense set.
(d) [curvature 0 a.e.: known, de Rham 1959 Thm III (conjectured 1947 sec. 7); 'infinite for a.e. direction': immediate from 1959 Thm III, not stated; re-proved here] **nu is singular w.r.t. Lebesgue in the tangent variable.** For Lebesgue-a.e. u, with Farey intervals
    I_n(u) of depth n: if u has CF digits a_i and depth n lies in the (k+1)-st digit block, then q, q' <= q_{k+1} and
    n >= a_1 + ... + a_k; by Levy, log q_{k+1}/(k+1) -> pi^2/(12 ln 2) and by Birkhoff for the Gauss map (E a = inf)
    (a_1 + ... + a_k)/k -> inf, so log(qq')/n -> 0. Then nu(I_n)/|I_n| = (q+q') qq' 3^-n -> 0. Ratios along a generating
    nested partition converge a.e. to d nu_ac/du (martingale theorem), so nu_ac = 0.
    Consequences: radius of curvature d sigma/d theta = 0, i.e. **curvature = +infinite, for Lebesgue-a.e. tangent
    direction**; and since d theta is then singular w.r.t. d sigma, **curvature d theta/d sigma = 0 at sigma-a.e. point**.
(e) [known: de Rham 1959 Thm III; re-proved here] **No point has finite nonzero curvature**, even one-sided. Suppose at x, theta(sigma) = theta(sigma_0) +
    kappa (sigma - sigma_0) + o(|sigma - sigma_0|) with 0 < kappa < inf. Take the depth-n arcs A_n containing x (length
    l_n -> 0). On A_n, theta differs from the linear function by o(l_n) uniformly, so the arc differs from a circular arc
    of curvature kappa by o(l_n^2) in position and o(l_n) in tangent angle. For the circular arc, (height of the
    parallel-tangent point)/(height of the tangent intersection) over the chord -> 1/2; both heights are Theta(kappa l_n^2)
    and move by o(l_n^2) under the perturbation (the parallel-tangent point is the farthest point from the chord; the
    tangent-intersection height is a smooth function of the end angles, which move by o(l_n)). So the ratio -> 1/2. But
    for every LPS triangle the ratio is exactly 1/3 (s = (p1+c+p2)/3; `t1_identity.py` (D)). Contradiction.
    Hence at every point where the curvature exists it is 0 or +infinite; **no arc is C^2 with nonzero curvature, no arc
    is real-analytic, no arc is algebraic** (a strictly convex algebraic arc has finite nonzero curvature at all but
    finitely many points). This confirms the orchestrator's argument.
(f) [known: de Rham 1959 Thm IV (x(t), y(t) singular); re-proved here with an explicit certificate] **Arclength is singular w.r.t. LPS's parameter t** (equivalently w.r.t. Minkowski's measure in u). Along a
    Lebesgue-random binary path the Farey denominators (q, q') follow the random product of A = [[1,0],[1,1]],
    B = [[1,1],[0,1]]. Certificate: with z = q'/(q+q') and h(z) = -(z - 1/2)^2/3,
      G(z) = (1/2)[log((2-z)(1+z)) + h(1/(2-z)) + h(z/(1+z))] - h(z) <= 0.39646 < log(3/2) = 0.40547 on [0, 1]
    (`t2_regularity.py` [2]: grid of 2e5 points plus |G'| <= 5/3). So log(q+q') + h(z) - 0.39646 n is a supermartingale
    with bounded increments, hence limsup (1/n) log(q+q') <= 0.39646 a.s., and sigma(A_n)/2^-n = (2/3)^n (q+q') -> 0
    for a.e. t. So x(t), y(t) are strictly monotone singular functions of t (derivative 0 a.e.), like ? itself.
    (Without h the bound is exactly log(3/2), the borderline: the correction h is needed.)
(g) [numerical] Definitions. 't-typical' Lyapunov exponent: lambda_t = lim (1/n) log(q_n + q'_n) along a uniformly random
    binary path (Lebesgue in LPS's t = Minkowski measure in the tangent variable), i.e. of random products of
    A = [[1,0],[1,1]], B = [[1,1],[0,1]] with probability 1/2 each: lambda_t = 0.3964 (MC, sd 0.002, 200 paths of length
    4000; consistent with the known value for the Stern-Brocot/Minkowski walk). 'Arclength-typical': the same limit along
    nu-random paths (left-step probability (2q_a + q_b)/(3(q_a + q_b))): lambda_nu = 0.413 (derived from the exponent below
    via e = 2 lambda_nu/(log 3 - lambda_nu)). Local exponent of theta(sigma) at nu-typical points (log|I_n| / log nu(I_n)
    along nu-random paths): e = 1.206 +- 0.008 (> 1, matching curvature 0 sigma-a.e.; consistent with Protasov 2004's
    bound >= log2(9/4) = 1.170 at arclength-typical points and range [0, 1.558]). At
    Lebesgue-typical directions the exponent is 0 (by (d)).

Summary of the curvature picture: curvature exists and is 0 at sigma-almost every point; it is +infinite at every dyadic
point and at Lebesgue-almost every tangent direction; it is never finite and nonzero. Tangent modulus ~ 1/log(1/delta).

## 3. Closed form (task 3)  script `t3_closed_form.py`, log `t3_closed_form.log`

**Positive result [known in substance: de Rham 1947 secs. 5-8 (tangent via continued fractions/?, coordinates as explicit series, side vectors via Stern); the Stern partial-sum and measure forms below are immediate from it, not stated; re-proved here]:** in the frame c = 0, p1 = e1, p2 = e2, with t the LPS (dyadic) parameter,

    y(t) = lim_n 3^{-n} sum_{0 <= j < t 2^n} s(2j+1)   (exact at dyadic t, at a finite level),    x(t) = y(1 - t),
    tangent direction at gamma(t) = (-(1 - u), u)  with  u = ?^{-1}(t),
    d sigma on the Farey interval [p/q, p'/q'] of depth n (tangent variable) = (q + q') 3^{-n}.

Equivalently gamma(t) = e1 + int_0^t (-(1 - ?^{-1}(tau)), ?^{-1}(tau)) dm(tau), where m([j/2^n, (j+1)/2^n]) =
3^{-n}(s(2^n+j) + s(2^n+j+1)) (a Stern-diatomic measure). An arbitrary Apollonian curve is the image of this under the
affine map sending (e1, 0, e2) to (p1, c, p2). Check: at depth 22 the Stern formula agrees with the IFS evaluated in
mpmath (60 digits) at 2000 random dyadic t to 7.8e-62 (i.e. exactly, up to rounding).

**Negative results [known: de Rham 1947 sec. 4 (no analytic arc), 1959 Thms III-IV (singularity); re-proved here]:** y is not an absolutely continuous function of t (Thm 4(f)) nor of the tangent variable u
(Thm 4(d), since dy = u d sigma). So there is no representation y = phi(t) or y = phi(?^{-1}(t)) with phi absolutely
continuous (in particular none with phi piecewise C^1 / elementary); the singular measure m cannot be avoided. The
curve is not a piece of any algebraic or analytic curve (Thm 4(e)).
**Plain fits [numerical]:** y(t) differs from ?(t), ?^{-1}(t), t^2 by 0.23, 0.24, 0.11 in sup norm; the best curve
x^p + y^p = 1 tangent to both axes has p = 0.649 and residual 2e-2 (p = 1/2 is the parabola).

So: Apollonian curves have a closed form in classical terms, but not an elementary one: the tangent is Minkowski's
?^{-1} of the LPS parameter, and the position is the integral of that tangent against a Stern-diatomic singular
measure (equivalently, explicit finite Stern sums at dyadic parameters). Whether this measure/function is already
named in the literature (it is a de Rham curve, and normalised partial sums of Stern's sequence have been studied)
is for the literature line.

## 4. The L10 seam as projections of de Rham curves (task 4)  script `t4_seam.py`, log `t4_seam.log`

Setting: L10 NOTES sec. 1.1. On [-1, 0], Farey interval [a, b] with denominators (k_a, k_b), r = k_b/k_a; mediant split
X(m) = X(a) + sX(r) dX, Y(m) = Y(a) + sY(r) dY; children (k_a, k_a + k_b) (left), (k_a + k_b, k_b) (right).
alpha = tau^2/K = 0.519959, beta = 1/K = mu = 0.176823.

**Lemma 5 (telescoping)** [proved]. With g(k_a, k_b) = k_b + tau k_a and g'(k_a, k_b) = tau k_b + k_a:

    sX(r) = alpha g(left)/g(parent),  1 - sX(r) = beta g(right)/g(parent),
    sY(r) = beta g'(left)/g'(parent), 1 - sY(r) = alpha g'(right)/g'(parent).

Proof: divide by k_a. g(left)/g = (k_b + (tau+1) k_a)/(k_b + tau k_a) = (r + tau + 1)/(r + tau) and
g(right)/g = (r(tau+1) + tau)/(r + tau), matching L10's sX = tau^2 (r+tau+1)/((r+tau)K), 1 - sX = (rt + r + t)/((r+t)K);
the Y identities are the mirror (L10: sY(r) = 1 - sX(1/r)). []

**Theorem 6 (closed form of the seam in tau)** [proved; `t4_seam.py` [1]: all 16383 Farey points of depth <= 14
agree with L10's rule to 4.4e-16]. If [a, b] in [-n-1, -n] is reached from [-n-1, -n] by l left and r right
Stern-Brocot steps, then

    X(b) - X(a) = X0 lam^n (1 - lam) alpha^l beta^r (k_b + tau k_a)/(tau + 1),
    Y(b) - Y(a) = Y0 mu^n (1 - mu)  beta^l alpha^r (tau k_b + k_a)/(tau + 1).

(Telescope Lemma 5 down the path; at the root g = g' = tau + 1. The unit-interval factors are L10's corner law.)

**Theorem 7 (de Rham form)** [proved; `t4_seam.py` [2], 3e-16 at 16383 points]. Let U = [[1,1],[0,1]] and, for
alpha, beta > 0 with alpha + beta + sqrt(alpha beta) = 1, let D_{alpha,beta} be the de Rham curve from 0 to
pi = (sqrt alpha, sqrt beta) (up to scale) given by

    f0(x) = alpha U x,    f1(x) = beta U^T x + alpha U pi      ((alpha U + beta U^T) pi = pi; the condition on
                                                              alpha, beta says exactly that 1 is an eigenvalue).

Its increments are alpha^l beta^r U-words applied to pi, all in the positive quadrant with slopes ordered along the
curve, so D_{alpha,beta} is a convex arc tangent to e1 at 0 and to e2 at pi. Then:
* The LPS Apollonian curve is D_{1/3,1/3} (normal frame of sec. 1, conjugated by diag(1, -1): f0 = (1/3)U,
  f1 = (1/3)U^T up to translation; chord (1,1)).
* **Seam X coordinate**: for c in [-n-1, -n],
      X(c) = X0 lam^n [ lam + (1 - lam) |Phi_X(?(c + n + 1))|_1 / (tau + 1) ],
  where Phi_X is D_{alpha,beta} with alpha = tau^2/K, beta = 1/K, scaled so pi = (tau, 1), and |.|_1 = x + y.
  So X is (an affine function of) the l1 arclength of the convex de Rham curve D_{tau^2/K, 1/K}, read at the Minkowski
  parameter t = ?(c - floor c).
* **Seam Y coordinate**: the same with mu in place of lam, Y0 for X0, and the mirror curve D_{1/K, tau^2/K} with
  pi = (1, tau).
* Hence the seam S = ((X+Y)/2, (X-Y)/2) on each unit interval is a fixed linear image of the 4-dimensional de Rham curve
  Phi_X (+) Phi_Y (block-diagonal maps), at parameter ?(c - floor c); unit intervals are related by the corner law
  (diag(lam, mu) on (X, Y)). This is the closed-form characterisation in tau. The "looks like ?" observation is exactly
  this: the parameter of the de Rham curve is ?(c).

Check of the family condition: alpha + beta + sqrt(alpha beta) = (tau^2 + 1 + tau)/K = 1, for every t, not only tau.
So the de Rham form itself does not use the cubic for tau; tau enters only through alpha/beta = tau^2. (The cubic is what
makes L10's second moments additive and the contact shapes universal, L10 sec. 2.)

**Negative [proved for the address structure; numerical rank]:** the joint increment series (dX, dY) has Hankel rank 4
(`t4_seam.py` [3]; X alone 2, Y alone 2). So there are no 2x2 affine maps of the plane reproducing the seam's
Farey-indexed subdivision: the seam is not a planar two-map de Rham curve with this parametrisation; it is a planar
projection of a 4D one. (It does not exclude some other, unrelated self-affine description of the seam as a set.)

**Corollary 8 (L10 sec. 1.3 conjecture: f' = +-1 a.e.)** [proved]. Read dX, dY as probability measures on binary paths
(normalised on one unit interval). Under dX the conditional probability of a left step is sX(r) >= alpha = 0.51996 > 1/2
for every r (L10 Thm 1(a): sX decreasing, limit tau^2/K at r = inf); under dY it is sY(r) <= (tau+1)/K = 0.48004 < 1/2.
By the strong law for bounded martingale differences, liminf (#left/n) >= alpha dX-a.s. and limsup <= (tau+1)/K dY-a.s.;
these path sets are disjoint, so dX and dY are mutually singular (paths <-> c is a bijection off the countable Farey set,
and neither measure has atoms). With xi = (X+Y)/2, eta = (X-Y)/2: d eta/d xi = +1 on a set carrying dX and -1 on one
carrying dY, so the seam function f = eta o xi^{-1} (1-Lipschitz, L10 Thm 1(d)) has f' = +-1 at Lebesgue-a.e. xi.
MC check `t4_seam.py` [4]: left-step frequency 0.671 under dX, 0.328 under dY (20000 steps, 10 paths each).

## 5. Task 4 made strict (orchestrator follow-up); regularity of the seam curves
Scripts `t5_strict.py` (log), `t6_family_regularity.py` (log).

### 5.1 Exact statement, per unit interval and globally  [proved]

Fix the curves (alpha = tau^2/K, beta = 1/K, U = [[1,1],[0,1]]):
  Phi_X = attractor of f0(v) = alpha U v, f1(v) = beta U^T v + alpha U piX, piX = (tau, 1), Phi_X(0) = 0, Phi_X(1) = piX;
  Phi_Y = the same with alpha <-> beta and piY = (1, tau).
All points of both curves lie in the closed positive quadrant, so |v|_1 = v_1 + v_2 is a LINEAR functional there.
For n >= 0 and c in [-n-1, -n], with t = ?(c + n + 1) (Minkowski on [0,1]):

    X(c) = X0 lam^n [ lam + (1 - lam) (v_1 + v_2)/(tau + 1) ],  v = Phi_X(t),
    Y(c) = Y0 mu^n  [ mu  + (1 - mu)  (v_1 + v_2)/(tau + 1) ],  v = Phi_Y(t),
    S(c) = ((X + Y)/2, (X - Y)/2).

So "up to an affine change" means exactly this: on every unit interval the SAME two curves Phi_X, Phi_Y are used; X is
an affine function of the linear functional (1,1).Phi_X, with slope X0 lam^n (1 - lam)/(tau + 1) and offset X0 lam^{n+1};
Y likewise with mu. Going one unit interval down multiplies the slopes and offsets by lam (for X) and mu (for Y), i.e.
S on [-n-2, -n-1] is S on [-n-1, -n] shifted by -1 in c and transformed by diag(lam, mu) in (X, Y) coordinates (L10's
corner law; lam != mu, so this is not a similarity). Consistency at integers: t = 1 gives (1,1).piX = tau + 1, so
X(-n) = X0 lam^n from both sides. As c -> -inf, X, Y -> 0. Globally:
S|[-n-1,-n] = A_n o (Phi_X, Phi_Y) o ?(. + n + 1), with A_n: R^4 -> R^2 the affine map above.

**Without ?.** The tangent of Phi_X (indeed of every D_{alpha,beta}) at parameter t is (1 - u, u) with u = ?^{-1}(t);
at the node with Stern-Brocot mediant c the tangent is L_w (1,1), and u = c + 1 exactly (`t6` [4], all nodes of depth
<= 12, rational arithmetic). Hence, with sigma_X(u) = l1 arclength of Phi_X from 0 to its point of tangent (1-u, u):

    X(c) = X0 lam^n [ lam + (1 - lam) sigma_X(c - floor c)/(tau + 1) ]    (c - floor c in [0,1), endpoint c = -n as above)

**The seam coordinate X is the arclength of the convex de Rham curve D_{tau^2/K, 1/K} as a function of its tangent
slope parameter u = c - floor c.** Y is the same for the mirror curve D_{1/K, tau^2/K}. (Using |.|_1 = sum of coordinates
as arclength needs both coordinates monotone along the curve: true, all increments L_w pi are positive vectors.)

### 5.2 Checked against the actual seam, not only the derived rule  [numerical, high precision]
* `t5` [1]: L10's mediant rule (sX, sY as written in L10 NOTES 1.1, recomputed in mpmath at 50 digits, tau and lam
  from their cubics) vs the IFS formula above (mpmath matrices) at all 16380 Farey points of depth <= 12 in [-4, 0]
  (four unit intervals): max error 2.7e-51.
* `t5` [2a]: the project's code `l10core.Seam(D=14).at(c)` (S_xi, S_eta) vs the formula at 16388 Farey points in [-4, 0]:
  max error 1.7e-16 (float64 floor).
* `t7_derham_standalone.py`: Phi_X, Phi_Y built from the IFS maps only, read at t = ?(c - floor c) (from the CF of c),
  vs l10core S(c) at 3000 random Farey c in [-4, 0]: max error 2.2e-16.
* `t5` [2b]: L6 `ustar/seam.py` `seam_data` (a different code path: integer values from L3's solver, mediant ratios from
  `seam_solver.sigma`), seam_data(N=6, depth=6): 385 Farey points in [-6, 0], max error 1.1e-16 in (S_xi, S_eta).
  (So the solver's integer values agree with X0 lam^n, Y0 mu^n to float precision on six unit intervals.)

### 5.3 Forced or just observed?  [proved, except where marked]
1. **The 2D linear model is forced.** The X increment series w -> dX(w) has rank exactly 2 (it is realised in dimension 2
   by Lemma 5, and rank 1 would mean sX constant). By the uniqueness of minimal realisations of rational series
   (Schuetzenberger; classical), every 2-dimensional linear representation (functional, L0, L1, chord) of it is
   conjugate by a fixed GL2 change of basis to ((1,1), alpha U, beta U^T, piX). So any planar de Rham curve whose linear
   functional reproduces X with this address structure is a linear image of Phi_X. Numerically (`t5` [3]): a Ho-Kalman
   realisation built from the Hankel matrix of L10's raw sX products alone has (tr, det) of L0, L1, L0L1 equal to those of
   alpha U, beta U^T to 1e-8.
2. **U, U^T are forced** by the Farey-denominator recursion (k_a, k_b) -> (k_a, k_a + k_b), (k_a + k_b, k_b); the scalars
   alpha = tau^2/K, beta = 1/K are forced by Lemma 5 (they are sX(inf) and 1 - sX(0)).
3. **alpha + beta + sqrt(alpha beta) = 1 is forced, not observed.** A de Rham curve with linear parts alpha U, beta U^T
   needs a chord pi with (alpha U + beta U^T) pi = pi. The eigenvalues of [[alpha+beta, alpha],[beta, alpha+beta]] are
   alpha + beta +- sqrt(alpha beta), with eigenvectors (sqrt alpha, +-sqrt beta). The '-' vector is not in the positive
   quadrant, which would make increments change sign (X not monotone). So pi = (sqrt alpha, sqrt beta) up to scale and
   alpha + beta + sqrt(alpha beta) = 1. For the seam this reads (tau^2 + 1 + tau)/K = 1, i.e. it is the definition of K;
   it holds for any constant t in L10's formulas (with alpha/beta = t^2). The cubic for tau is NOT used: the family is
   one-parameter (rho = alpha/beta), with Apollonian rho = 1, seam X rho = tau^2, seam Y rho = tau^-2.

### 5.4 Regularity of D_{alpha,beta} and of the seam coordinates  (both curves)
Theorem 9 [proved] for D = Phi_X, Phi_Y (and the Apollonian D_{1/3,1/3}, sec. 2); u = tangent variable:
(a) C^1 and strictly convex; tangent at t is ?^{-1}(t) (independent of alpha, beta). Arc of address w: tangent cone =
    Farey interval of width 1/(q q') <= 1/(n+1); l1 length = alpha^l beta^r (k_b + tau k_a)(const) <= C (alpha phi)^n,
    alpha phi = 0.841 < 1.
(b) Tangent modulus of order exactly 1/log(1/delta): at the end 0 the f0^n-arc has l1 length alpha^n (tau + 1 + n)
    (`t6` [2]) and tangent span 1/(n+1); every depth-n arc has length >= c beta^n. Not Hoelder for any exponent.
(c) Curvature +inf at every dyadic point. Equivalently **X'(c) = 0 at every rational c** (both sides): X'(c) = d sigma/du
    is the radius of curvature.
(d) Arclength is singular w.r.t. Lebesgue in u: nu(I)/|I| = alpha^l beta^r g qq' <= alpha^n e^{o(n)} -> 0 for a.e. u
    (CF argument of Thm 4(d)). So **X and Y are singular functions of c (X' = Y' = 0 Lebesgue-a.e.)**; curvature of
    Phi_X is 0 at arclength-a.e. point, i.e. X'(c) = +inf dX-a.e.
(e) No point of finite nonzero curvature, i.e. **X'(c) is never finite and nonzero**. Generalised Lemma: at a point of
    finite nonzero curvature the affine-normalised small arcs (triangle (A, C, B) of chord ends and tangent
    intersection sent to a fixed triangle) converge to the quadratic Bezier with that control triangle, including
    tangent slopes (errors o(l^2) normal, o(l) tangential, normalised by 1/l^2 and 1/l). The depth-n arcs are exact affine
    images of the whole curve, whose point with tangent (1,1), M = f0(pi), is off the Bezier: y-gap
    alpha sqrt beta (1 - 1/(sqrt alpha + sqrt beta)^2) and (sqrt alpha + sqrt beta)^2 = 1 + sqrt(alpha beta) > 1 on the
    family (`t5` [4], sympy). Contradiction. (For alpha = beta = 1/3 this is the 1/3-vs-1/2 height argument.)
(f) Singular w.r.t. t too: (1/n) log(dX/2^-n) <= log 2 + (1/2) log(alpha beta) + 0.39646 = -0.104 < 0 a.s. (`t6` [1];
    same certificate as Thm 4(f); for the Apollonian curve the margin is -0.009).
(g) dX ⊥ dY (Cor. 8), and both ⊥ Lebesgue(c).

[numerical] Global Hoelder exponents, finite-depth minima over all depth-n intervals (`t6` [3], n = 8..20):
X(c), Y(c) in c: 0.646-0.652 (L10 Thm 1(b) proves 0.20); X, Y in t: 0.686 -> 0.717 (still rising with n); Apollonian
y(t) in t: 0.900 -> 0.895 (slowly falling). These are proxies; limits not determined.

## 6. Relation to the literature  (source: docs/literature_apollonian.md, literature line L12, 2026-12-12)

Full references and access levels are in that file; here only what it changes in these NOTES.
* **Known; cited, re-proved here only for self-containedness.**
  - G. de Rham, "Sur les courbes limites de polygones obtenus par trisection", Enseign. Math. (2) 5 (1959) 29-43.
    Thm I: C^1. Thm III: curvature 0 a.e., nowhere finite and nonzero (our Thm 4(d) first half, 4(e)). Thm IV: x(t), y(t)
    singular (our Thm 4(f)). Eq. (13): functional equations for the tangent slope m(t). In his frame p1 = (0,0),
    c = (1,0), p2 = (1,1) they give ?(m/(1+m)) = t (lit line's derivation), which is our "tangent = ?^{-1}(t)".
  - G. Paoletti, PhD thesis (Pisa 2012), App. C: the c = 1/3 "generalized quadratic Bezier" rule (= LPS's rule); Jordan
    block (1/3)[[1,1],[0,1]] (our f0 linear part up to sign); f ~ x/|ln x| at bisection points, i.e. the 1/log modulus
    and infinite curvature at dyadic points (heuristic there; our Thm 4(b),(c) prove it).
  - V. Yu. Protasov, Izv. Math. 68 (2004) 567-606: C^1 for omega <= 1/3 and the sharp arclength regularity exponent (not
    read; whether it gives exactly our 1/log modulus is unchecked).
  - LPS Thm 5.5: C^1 and strict convexity.
* **Known since de Rham 1947** ("Un peu de mathematiques a propos d'une courbe plane", Elem. Math. 2 (1947) 73-76,
  89-97; see the Addendum of docs/literature_apollonian.md): LPS's centroid rule verbatim (sec. 2) and its identity with
  trisection (sec. 1); C^1, radius of curvature 0 at all dyadic points, no analytic arc (sec. 4); side vectors
  (2/3^n) x Stern-Brocot vectors and the arctan(1/n) angle bound (sec. 5); tangent slope as a continued fraction of the
  binary run lengths, with explicit series for x(t), y(t) (sec. 6); Minkowski's ? (sec. 7); Stern's sequence (sec. 8).
  So **secs. 1-3 here are known in substance**, LPS Problem 2 was essentially answered in 1947, and what is added here is bookkeeping:
  the explicit level-n indexing of Thm 1 (de Rham 1947 sec. 2 has the rule itself), plus one-line corollaries (Stern
  partial-sum form, Lemma 3 length formula, Thm 4(d) second half, the Lyapunov certificate as a proof of Thm 4(f)).
* **Derived here; not found in the literature** (lit line round 2): the family alpha U, beta U^T with
  alpha + beta + sqrt(alpha beta) = 1 (sec. 4-5; not de Rham's two-ratio trisection; possibly inside de Rham 1957's
  general class, unread), and all seam results (Thms 6-7, Cor. 8, Thm 9). For mutual singularity (Cor. 8) a general
  ergodic-theory route exists (Feng; Walters Thm 6.10), but no statement for these curves was found.
* **Answer to LPS Problem 2 in context.** No published work on Problem 2 was found, but de Rham 1947 already gives the
  closed form (tangent through ?, position through explicit series / Stern vectors) and 1959 the regularity.
