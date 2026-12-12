# L12: Apollonian curves as de Rham curves; link to the seam

Side line, outside the main proof (lines/L9/PROOF.md does not depend on anything here).
Branch `claude/line-L12-apollonian`. Labels: **[proved]** (argument written out; finite identities checked by the named
script), **[numerical]**, **[conjecture]**. No novelty is claimed: de Rham, Stern's sequence and Minkowski's ? are classical,
and the literature line decides what is known.

Notation. T = de Rham trisection: an open polygon (V_0, ..., V_m) becomes the polygon whose vertices are
(2V_i + V_{i+1})/3, (V_i + 2V_{i+1})/3 for i = 0..m-1, in order. s(n) = Stern's diatomic sequence
(s(0)=0, s(1)=1, s(2n)=s(n), s(2n+1)=s(n)+s(n+1)). ? = Minkowski's function, normalised by ?(0)=0, ?(1)=1,
?(mediant(a,b)) = (?(a)+?(b))/2 for Farey neighbours a, b in [0,1].

## 1. Exact identification (task 1)  [proved]; script `t1_identity.py`, log `t1_identity.log`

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

**Corollary 2 (exact points and tangents)** [proved; `t1_identity.py` (B), (C) to n = 10 in exact arithmetic].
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

**Lemma 3 (the depth-n arcs)** [proved; exact check `t3_closed_form.py` [3]]. The tangent of A_{n,j} runs over the
Farey interval I_{n,j} = [p/q, p'/q'] = [u_j, u_{j+1}] of the depth-n row, Lebesgue length 1/(q q') <= 1/(n+1), and

    sigma(A_{n,j}) = 3^{-n} (q + q'),      q = s(2^n + j), q' = s(2^n + j + 1).

Proof: the arc runs from the midpoint of edge j to the midpoint of edge j+1 of T^n(Q) along a convex curve tangent to
both edges (Cor. 2); both coordinates are monotone, so its l1 length is the l1 length of the path half-edge j + half-edge
j+1 = 3^{-n}(|w_j|_1 + |w_{j+1}|_1). Tangents stay in the cone of the two edges. qq' >= q + q' - 1 >= n + 1. []

So in the tangent variable the arclength measure nu is a Stern-Brocot "Gibbs" measure: nu(I) = (q + q') 3^{-depth(I)},
whereas Minkowski's measure is d?(I) = 2^{-depth(I)}.

**Theorem 4.**
(a) [proved] C^1 and strictly convex (re-proof of LPS Thm 5.5 in this frame): each point lies in nested arcs whose tangent
    cones shrink (width <= 1/(n+1)) and whose lengths shrink (<= 2 (2/3)^n... by Lemma 3 with q + q' <= 2 F_{n+2}), so the
    tangent exists and is continuous; every nondegenerate sub-arc contains some A_{n,j}, whose tangent interval has
    positive length, so there is no segment.
(b) [proved] Modulus of the tangent angle as a function of arclength: omega(delta) is of exact order 1/log(1/delta).
    Lower: gamma(2^-n) = (1 - (n+1)/3^n, 3^-n) and u(2^-n) = 1/(n+1) (Cor. 2), so the arc from p1 of length (n+2)/3^n
    turns by u-amount 1/(n+1). Upper: every depth-n arc has sigma >= 2 * 3^-n (Lemma 3), so two points within
    sigma-distance 2 * 3^-n lie in one or two adjacent depth-n arcs and their u differ by <= 2/(n+1).
    **So the tangent is not Hoelder for any exponent > 0**; 1/log is the sharp global modulus. The same holds at
    every dyadic point gamma(k/2^n) (affine image of p1 from one side and of p2 from the other).
(c) [proved] **Curvature is +infinite at every dyadic point** (from both sides): by (b), d theta/d sigma >= c 3^n / n^2
    on the arcs at p1, and affine images keep the ratio within constants. Dense set.
(d) [proved] **nu is singular w.r.t. Lebesgue in the tangent variable.** For Lebesgue-a.e. u, with Farey intervals
    I_n(u) of depth n: if u has CF digits a_i and depth n lies in the (k+1)-st digit block, then q, q' <= q_{k+1} and
    n >= a_1 + ... + a_k; by Levy, log q_{k+1}/(k+1) -> pi^2/(12 ln 2) and by Birkhoff for the Gauss map (E a = inf)
    (a_1 + ... + a_k)/k -> inf, so log(qq')/n -> 0. Then nu(I_n)/|I_n| = (q+q') qq' 3^-n -> 0. Ratios along a generating
    nested partition converge a.e. to d nu_ac/du (martingale theorem), so nu_ac = 0.
    Consequences: radius of curvature d sigma/d theta = 0, i.e. **curvature = +infinite, for Lebesgue-a.e. tangent
    direction**; and since d theta is then singular w.r.t. d sigma, **curvature d theta/d sigma = 0 at sigma-a.e. point**.
(e) [proved] **No point has finite nonzero curvature**, even one-sided. Suppose at x, theta(sigma) = theta(sigma_0) +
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
(f) [proved] **Arclength is singular w.r.t. LPS's parameter t** (equivalently w.r.t. Minkowski's measure in u). Along a
    Lebesgue-random binary path the Farey denominators (q, q') follow the random product of A = [[1,0],[1,1]],
    B = [[1,1],[0,1]]. Certificate: with z = q'/(q+q') and h(z) = -(z - 1/2)^2/3,
      G(z) = (1/2)[log((2-z)(1+z)) + h(1/(2-z)) + h(z/(1+z))] - h(z) <= 0.39646 < log(3/2) = 0.40547 on [0, 1]
    (`t2_regularity.py` [2]: grid of 2e5 points plus |G'| <= 5/3). So log(q+q') + h(z) - 0.39646 n is a supermartingale
    with bounded increments, hence limsup (1/n) log(q+q') <= 0.39646 a.s., and sigma(A_n)/2^-n = (2/3)^n (q+q') -> 0
    for a.e. t. So x(t), y(t) are strictly monotone singular functions of t (derivative 0 a.e.), like ? itself.
    (Without h the bound is exactly log(3/2), the borderline: the correction h is needed.)
(g) [numerical] Lyapunov exponent of that walk 0.3964 (MC, sd 0.002 over 200 paths of length 4000; consistent with
    the known value for the Stern-Brocot/Minkowski walk). Local exponent of theta(sigma) at nu-typical points
    (log|I_n| / log nu(I_n) along nu-random paths): 1.206 +- 0.008 (> 1, matching curvature 0 sigma-a.e.). At
    Lebesgue-typical directions the exponent is 0 (by (d)).

Summary of the curvature picture: curvature exists and is 0 at sigma-almost every point; it is +infinite at every dyadic
point and at Lebesgue-almost every tangent direction; it is never finite and nonzero. Tangent modulus ~ 1/log(1/delta).

## 3. Closed form (task 3)  script `t3_closed_form.py`, log `t3_closed_form.log`

**Positive result [proved, sec. 1-2]:** in the frame c = 0, p1 = e1, p2 = e2, with t the LPS (dyadic) parameter,

    y(t) = lim_n 3^{-n} sum_{0 <= j < t 2^n} s(2j+1)   (exact at dyadic t, at a finite level),    x(t) = y(1 - t),
    tangent direction at gamma(t) = (-(1 - u), u)  with  u = ?^{-1}(t),
    d sigma on the Farey interval [p/q, p'/q'] of depth n (tangent variable) = (q + q') 3^{-n}.

Equivalently gamma(t) = e1 + int_0^t (-(1 - ?^{-1}(tau)), ?^{-1}(tau)) dm(tau), where m([j/2^n, (j+1)/2^n]) =
3^{-n}(s(2^n+j) + s(2^n+j+1)) (a Stern-diatomic measure). An arbitrary Apollonian curve is the image of this under the
affine map sending (e1, 0, e2) to (p1, c, p2). Check: at depth 22 the Stern formula agrees with the IFS evaluated in
mpmath (60 digits) at 2000 random dyadic t to 7.8e-62 (i.e. exactly, up to rounding).

**Negative results [proved]:** y is not an absolutely continuous function of t (Thm 4(f)) nor of the tangent variable u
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
