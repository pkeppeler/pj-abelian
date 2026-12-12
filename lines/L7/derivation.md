# L7: the switch ratio as a derivation, with the status of every input

Line L7, 2026-12-12. Branch `claude/line-L7-derivation`. Scripts: `algebra.py` (every algebraic step, sympy, 38 asserts,
log in `algebra.log`), `contacts.py` (data checks of the contact hypotheses, log `contacts.log`, table `contacts.json`),
`envelope_check.py` (envelope identity on the W = 7200 Ford fits).

Labels: **[D]** derived here (proof given, algebra checked in `algebra.py`), **[D|H]** derived from the named
hypotheses, **[M]** measured, **[N]** numerical evidence, not a proof, **[A]** assumed.

---

## 0. Summary

The closed form

    tau:   2 t^3 - t^2 - 3 t - 2 = 0                      tau    = 1.714805916733986
    lambda: 7 l^3 - 10 l^2 + 11 l - 4 = 0                 lambda = 0.519959225036775
    mu = 1/(tau^2 + tau + 1):  7 m^3 - 26 m^2 + 27 m - 4  mu     = 0.176823238819493
    beta = (1 + 2 tau - tau^2) / (2 (1 + tau^2)):  104 x^3 + 60 x^2 + 22 x - 7 = 0,   beta = 0.188939231200642
    h = (tau^2 + 2 tau - 1) / (2 (1 + tau^2)) = cap / W,  h^2 + beta^2 = 1/2
    switch ratio 2h:  13 x^3 + 23 x^2 - 21 x - 47 = 0,    2h = 1.362794139866048

follows from six hypotheses H0 to H5 (sec. 2) by the lemmas of secs. 3 to 5. Every algebraic step is re-derived in
`algebra.py`. The brief's seam system (sec. 3.6) has five ingredients. Here is where each one comes from:

| brief ingredient | status here | from |
|---|---|---|
| Ford piece formula P = q_c + (xi - S_xi)^2/2k^2, Y = q_c + (eta - S_eta)^2/2k^2 | **not an input**: equivalent to "P_c and Y_c touch" (gap 0) | Lemma 3 [D\|H2a] |
| q_c linear part -J int S, constant int S_xi S_eta | **not an input**: exact telescoping identity + localisation of contact points | Lemmas 5, 6 [D\|H2, H3] |
| Farey contact law per coordinate | gap(P_a, P_b) = 0 and gap(Y_a, Y_b) = 0, exactly | Lemma 4 [D\|H2b] |
| wall laws at integers | "P_n touches the side wall, Y_n the top wall" (circle tangent to x = +-2) | Lemma 7 [D\|H2c] |
| centre S_xi(0) = 1/2, int S_eta = 1/2 | reflection symmetry of the c = 0 pieces + envelope | Lemma 8 [D\|H0, H4] |
| corner self-similarity, lambda | **not an input**: forced by the walls and the interval laws | Lemma 11 [D\|H5] |
| "separation" of the X and Y laws | **not needed**: constant tau satisfies the exact (unseparated) laws | Lemma 10 [D]; selection is H5 |

What first principles give (sec. 3): minimality of U plus Levine-Pegden-Smart (LPS) imply that the limit u has **no
concave crease except along the coordinate axes, and then only between pieces with u_xixi = 2 (resp. u_etaeta = 2)**
(Lemma 1). So u is C^1 wherever Ford pieces meet. Any two patches whose closures meet then agree to first order at the
meeting point (gap = 0) (Lemma 2). This is the whole local content: it explains *why each contact is a gap = 0 equation*.
It does **not** explain *which* patches meet.

What is not derived:
* **H1 + H2 (inventory and contact graph)**: the Ford pieces occur, and patches meet exactly when their LPS circles are
  tangent (walls = the lines x = +-2, seam = the line x = 0). This is the real structural input. Data: tangent pairs have
  continuum gap <= 0.40/L at all 19 widths (lattice-exact in 13-72% of cases, depending on the pair type). Non-tangent controls converge to finite gaps
  (P_0/P_2: 0.0256 at every W from 1200 to 7200).
* **H3 (seam regularity, localisation)**: contact points of shrinking Farey intervals converge to the seam point. Data:
  interval means sit where the model puts them (on [-1, 0], theta_X = 0.6325 measured vs 0.6316 model at W = 7200). The
  w-derived integrals lie inside the Riemann brackets of the measured seam on all four tested intervals.
* **H0 (continuum limit is the Perron solution)**: standard type of statement, not proved for the identity here.
* **H5 (selection)**: the infinite Farey/wall system has the constant-tau solution as its unique admissible solution.
  Linearised uniqueness is exact (L3, L3c). Global uniqueness is numerical (grid contraction 0.20, L3c), not proved.
  This is where L3's separation question now lives: separation is not used, but uniqueness of the unseparated system is
  needed and is open.

Data vs prediction (from L3c, 1/L extrapolation over W = 600..7200): beta 0.18903 +/- 0.00026 vs 0.188939 (pull +0.35),
lambda 0.519987 +/- 0.00014 vs 0.519959 (+0.19), cap ratio 1.36285 +/- 0.00011 vs 1.362794 (+0.5).

---

## 1. Setting and notation

* L = W + 1, xi = x/L from the left wall, eta = y/L down from the top wall, u = lim U/L^2 (H0). Work in the top-left
  quadrant of the cap. Reflection M(xi, eta) = (1 - xi, eta).
* A piece is a quadratic 1/2 x.A.x + g.x + r. Hessian triple (a, b, c) = (u_xixi, u_etaeta, u_xieta).
  H(c) = [[1, c], [c, 1]], J = [[0, 1], [1, 0]], e1 = (1, 0), e2 = (0, 1).
* LPS picture: (a, b, c) -> centre p = (a - b, 2c), radius a + b - 2. Gamma-bar is the union of the downward light cones
  {s' <= s - |p' - p|} (s = a + b) over the circles of the Apollonian band packing in -2 <= a - b <= 2.
  In these coordinates tau.A.tau = s/2 + p.e(2 phi)/2 for tau = (cos phi, sin phi) (`algebra.py`, Lemma 11).
* Ford pieces at c = p/k <= 0: P_c with Hessian H(c) + e1 e1^T/k^2 (circle tangent to x = 0 at (0, 2c) from the right,
  radius 1/k^2), Y_c with H(c) + e2 e2^T/k^2 (mirror). k = 1: P_n = (2, 1, n), Y_n = (1, 2, n), unit circles.
* Seam quadratics q_c = 1/2 x.H(c).x + w(c).x + rho(c) (Hessian = the degenerate circle (0, 2c) on the line x = 0).
* gap(f, g) for two quadratics with indefinite Hessian difference = critical value of f - g. gap = 0 iff f - g is a
  product of two linear forms vanishing at a common point, i.e. f and g agree to first order there.
* Farey neighbours a < b, denominators k_a, k_b, D = b - a = 1/(k_a k_b), r = k_b/k_a.

## 2. Hypotheses

**H0 (continuum limit) [A].** U/L^2 -> u uniformly, and u is the Perron solution: the least continuous viscosity
supersolution of D^2 u in Gamma-bar on the rectangle with u >= 0 on the boundary. By uniqueness u is symmetric under M.
*Status:* the template is Pegden-Smart's convergence theorem with LPS's Gamma. Their theorem is stated for stabilising
bounded densities. The identity (Le Borgne-Rossin: stab of 2 plus end-row loads, equivalently the least integer U with
Lap U <= 3, U = 0 on the sink) has the same structure, but I have not checked the proof for this case. *Data:* U is exactly
symmetric. Every measured observable converges at O(1/L) (L3c table, 19 widths).

**H1 (inventory) [M].** In the top-left cap there is, for every rational c <= 0, an open patch where u = P_c and an
open patch where u = Y_c (the Ford pieces with exactly the Hessians of sec. 1). Other patches may exist; they are not used.
*Data:* P_n, Y_n patches are exact (U minus the quadratic is affine to 1e-6 on 100% of fitted cells, every level, all 19
widths, L3c). The Ford pieces are fitted to q = 12 at W = 7200: 52 points, 49 with >= 300 cells (legacy/agentA).

**H2 (contact graph = tangency graph) [M].** The closures of the following pairs of patches meet:
  (a) P_c and Y_c, for every rational c <= 0 (their circles touch at (0, 2c));
  (b) P_a and P_b, Y_a and Y_b, for Farey neighbours a < b <= 0 (Ford circles of Farey neighbours are tangent);
  (c) P_n and the left wall, Y_n and the top wall, for integers n <= 0 (circle P_n is tangent to the line x = 2 at
      (2, -2n). That point is the Hessian (2, 0, -n) of the sheared bands xi(xi - n eta + alpha), which all vanish
      on the wall).
In one sentence: **two pieces are in C^1 contact iff their LPS circles are tangent, with the walls as the lines x = +-2
and the seam as the line x = 0.** In all these cases det(A_1 - A_2) = -r_1 r_2 (`algebra.py`, Lemma 10). Only the
direction "tangent => contact" is used.

**H3 (seam regularity) [M].** (a) The contact point S(c) of H2a extends to a Hoelder-continuous curve on (-inf, 0].
(b) Localisation: for Farey neighbours a <= c <= b, the xi-coordinate of the P_a/P_b contact point and the eta-coordinate
of the Y_a/Y_b contact point tend to S(c) as b - a -> 0, uniformly in c on compacts. (c) At the corner, S(c) -> 0 and
c S(c) -> 0 as c -> -inf, and u is C^1 at the corner.

**H4 (centre) [M].** The c = 0 pieces each occupy one patch of the cap that meets the symmetry axis xi = 1/2, so P_0 and
Y_0 are M-invariant. *Data:* the fitted linear coefficients satisfy p_P0 = -L and p_Y0 = -L/2 to 1.4e-10 cells at all
19 widths, i.e. exact M-invariance.

**H5 (selection) [N].** The system of secs. 4 and 5 (Farey laws on every Farey interval of (-inf, 0], walls at every integer,
admissible profiles: normalised means in (0, 1), nonnegative variances) has the constant-tau solution as its only
admissible bounded solution.

## 3. What minimality and LPS give

**Lemma 1 (no oblique creases) [D|H0].** Let u be as in H0 and let x0 be a point where u = min(Q1, Q2) near x0 for two
quadratics with Q1(x0) = Q2(x0), grad Q1(x0) != grad Q2(x0) (a concave crease with tangent direction t at x0). Then t is
a coordinate direction. For t = e1 both pieces have a = 2, and for t = e2 both have b = 2. Convex creases (max) never
occur, and neither do cone points.

*Proof.* Supersolution: if phi touches u from below, D^2 phi(x0) in Gamma-bar. At a convex crease max(Q1, Q2) one can touch
from below with D^2 phi = A_theta + M n n^T for any M, and trace(A + M nn^T) > 3 >= sup trace(Gamma-bar). So convex
creases are impossible. Subsolution (the Perron property, standard bump argument: if phi touches from above with
D^2 phi(x0) in int Gamma-bar, then min(u, phi + kappa|x - x0|^2 - delta) is a smaller supersolution): at a concave crease,
phi = Q2 + theta (Q1 - Q2) + 1/2 (y.B.y), theta in [0, 1], touches from above whenever t.B.t > 0 (the normal part of B is
free, since |Q1 - Q2| grows linearly across the crease). Take B = eps t t^T - M n n^T. If some A' in Gamma-bar has
t.A'.t > t.A_theta.t + eps, then A_theta + B < A' for large M, so D^2 phi is in int Gamma-bar: contradiction. Now
sup over Gamma-bar of t.A.t = sup over circles of (2 + r + p.e(2 phi))/2. Because the packing is invariant under
c -> c + 1 (adding the integer-valued harmonic xy), this sup is +inf unless e(2 phi) = (+-1, 0), i.e. t = e1 or e2. For
t = e1 the sup is max a = (2 + r + x_centre)/2 = 2 (every circle lies in a - b <= 2). So a creased point needs
t.A_theta.t >= 2 for all theta. On a straight crease t is a null direction of A1 - A2, so t.A1.t = t.A2.t, and the
condition is a1 = a2 = 2. A cone point admits upper test functions with arbitrary Hessian. QED.

*Consequence.* Near the seam every Ford piece has a = 1 + 1/k^2 < 2 (k >= 2) or a = 1 (Y side), and b < 2 likewise.
So where finitely many Ford patches meet, u is C^1. Creases are possible only between pieces with u_xixi = 2 along
horizontal lines (P_n, P_m, sheared bands) or with u_etaeta = 2 along vertical lines. The data show none in the cap
(P_n/P_n+1 meet at a point, sec. 6).

**Lemma 2 (contact => first-order agreement) [D].** If u is C^1 near z and z lies in the closure of a Q1-patch and of a
Q2-patch, then Q1(z) = Q2(z) and grad Q1(z) = grad Q2(z). If A1 - A2 is indefinite, z is the critical point of Q1 - Q2
and gap(Q1, Q2) = 0. If A1 - A2 is rank one, Q1 - Q2 = k (l.x - l.z)^2 and the contact is along a whole line. *Proof:*
continuity of u and grad u. QED.

So, given H0, each contact in H2 is exactly one equation "gap = 0" (indefinite pairs) or "touch along a line" (rank-one
pairs: wall contacts). The next two sections turn these equations into the brief's system.

## 4. From contacts to the seam system

**Lemma 3 (the Ford piece formula is the P/Y contact) [D|H2a].** For fixed c = p/k, gap(P_c, Y_c) = 0 iff there is a
quadratic q_c with Hessian H(c) such that

    P_c = q_c + (xi - S_xi)^2 / 2k^2,     Y_c = q_c + (eta - S_eta)^2 / 2k^2,

where S(c) is the critical point of P_c - Y_c. Then q_c agrees with P_c, Y_c and u to first order at S(c).
*Proof.* P - Y has Hessian diag(1, -1)/k^2. With s its critical point, P - Y = [(xi - s_xi)^2 - (eta - s_eta)^2]/2k^2 + gap.
So P - (xi - s_xi)^2/2k^2 = Y - (eta - s_eta)^2/2k^2 + gap: the two candidates for q_c differ by the constant gap
(`algebra.py`, Lemma 1). QED.

So S(c) is *defined* as the P/Y contact point, and the brief's "Ford piece formula" carries no information beyond H2a.
Unknowns per rational c: S(c) (2 numbers) and q_c (w: 2, rho: 1).

**Lemma 4 (Farey law = neighbour contact, exact form) [D|H2b].** For any a < b define (from the q's alone)

    m := J (w_a - w_b) / D,     C := (rho_b - rho_a) / D - m_xi m_eta.

Then q_a - q_b = -D [(xi - m_xi)(eta - m_eta) + C] identically. The critical point of P_a - P_b has xi = m_xi, the
critical point of Y_a - Y_b has eta = m_eta, and

    gap(P_a, P_b) = -1/(2 k_a^2 k_b^2) [ k_b^2 (m_xi - S_xi(a))^2 - k_a^2 (m_xi - S_xi(b))^2 - 2 k_a^2 k_b^2 D C ],

and the same in eta for gap(Y_a, Y_b) (`algebra.py`, Lemma 2). For Farey neighbours, D = 1/(k_a k_b) turns the last
term into the brief's 2 k_a k_b C. So the brief's per-coordinate Farey law is *exactly* gap = 0 for the two neighbour
pairs, once m and C are identified with the mean of S and Cov(S_xi, S_eta) on [a, b] (Lemma 5).

**Lemma 5 (the envelope is a telescoping identity plus localisation) [D|H2, H3a, H3b].**
(i) *Exact, no hypothesis:* D m = J (w_a - w_b) and D (m_xi m_eta + C) = rho_b - rho_a are differences of a function of the
endpoint. So they are **additive** under any subdivision: for a Farey partition a = c_0 < ... < c_N = b,
J(w_a - w_b) = sum_i D_i m_i and rho_b - rho_a = sum_i D_i (m_i,xi m_i,eta + C_i), *exactly*, for every N.
(ii) By Lemma 4, m_i,xi is the xi-coordinate of the P contact and m_i,eta the eta-coordinate of the Y contact on
[c_{i-1}, c_i]. Under H3b these tags tend to S uniformly as the mesh -> 0, so the first sum is a Riemann sum:

    w_b - w_a = -J int_a^b S dc.

(iii) From gap(P) = 0 with D = 1/(k_a k_b): 2 D C = (m - S(a))_xi^2 / k_a^2 - (m - S(b))_xi^2 / k_b^2. Hence
D_i |C_i| <= osc_i^2 (1/k_a^2 + 1/k_b^2)/2. Over a Farey partition of order N, sum (1/k^2) = O(log N) and osc_i <= omega(1/N)
(Hoelder, H3a, plus H3b). So sum D_i |C_i| = O(omega(1/N)^2 log N) -> 0 and

    rho_b - rho_a = int_a^b S_xi S_eta dc.

So **the linear part and constant of q_c are -J int S and int S_xi S_eta**, with m and C the mean and covariance of S on
each interval. Equivalently (`algebra.py`, Lemma 8): d grad u(S(c)) = H(c) dS(c) <=> w' = -J S, and then value matching
gives rho' = S_xi S_eta. The brief's "envelope dv = H(c) dS" is this statement. It does not involve int S_xi^2 or
int S_eta^2 at all.

**Lemma 6 (integrals start at the corner) [D|H3c].** w(c) = grad u(S(c)) - H(c) S(c) and
rho(c) = u(S(c)) - 1/2 S.H(c).S - w.S. Both tend to 0 as c -> -inf, because u = 0 on both walls, u is C^1 at the corner
(so u, grad u -> 0) and S, c S -> 0. Hence w(c) = -J int_{-inf}^c S and rho(c) = int_{-inf}^c S_xi S_eta (the improper
integrals converge because w and rho have limits).

**Lemma 7 (wall laws = wall contacts) [D|H2c].** With q_n as in Lemma 5 to 6 (I = int_{-inf}^n S, R = int S_xi S_eta):
P_n restricted to xi = 0 is 1/2 eta^2 - I_xi eta + R + S_xi^2/2. The following are equivalent (`algebra.py`, Lemma 9):
  * the P_n patch closure meets the left wall (u = 0 there, u C^1 up to the wall, so P_n and d_eta P_n vanish at the
    contact point);
  * min over eta of P_n(0, eta) = 0;
  * P_n - xi(xi - n eta + alpha) = 1/2 (eta - I_xi)^2 for the right alpha: rank-one contact along a horizontal line with
    a sheared band (the circle P_n is tangent to the line x = 2);
  * **R = 1/2 (I_xi^2 - S_xi^2)** (P-wall law).
The Y_n/top-wall contact gives R = 1/2 (I_eta^2 - S_eta^2) in the same way. At n = 0 the P-wall law says
P_0 = xi(xi - 1) + 1/2 (eta - h)^2 with h = I_xi(0). So P_0 touches the band along eta = h, and **h is the cap height**.

**Lemma 8 (centre) [D|H0, H4, Lemma 5-6].** By H4, P_0 and Y_0 are M-invariant, hence so is P_0 - Y_0 and its critical
point: **S_xi(0) = 1/2**. q_0 = Y_0 - (eta - S_eta)^2/2 is M-invariant, so its xi-linear coefficient is -1/2:
w_xi(0) = -1/2. By Lemma 6, w_xi(0) = -int_{-inf}^0 S_eta, so **int S_eta = 1/2**. The two wall laws at c = 0 then give
I_xi^2 - 1/4 = 1/4 - S_eta^2, i.e. **h^2 + beta^2 = 1/2** with beta = S_eta(0).

## 5. Solving the system

**Lemma 9 (X/Y form) [D].** With X = xi + eta, Y = xi - eta and Cov = (Var X - Var Y)/4, the two per-coordinate laws are
equivalent to (`algebra.py`, Lemma 3)

    (cross) k_b^2 dX_a dY_a = k_a^2 dX_b dY_b,
    (sum)   k_b^2 (dX_a^2 + dY_a^2) - k_a^2 (dX_b^2 + dY_b^2) = 2 k_a k_b (Var X - Var Y),

with dZ_a = m_Z - Z(a). The additive quantities are E[X], E[Y] and E[X^2] - E[Y^2] = 4 E[S_xi S_eta] (Lemma 5).
E[X^2] and E[Y^2] are not separately constrained.

**Lemma 10 (constant tau) [D].** Normalise each coordinate on [a, b]: theta = normalised mean, v = normalised variance.
  * theta_X = t/(t + r), v_X = r(t^2 - 1)/(2(t + r)^2) solves the separated X law r theta^2 - (1 - theta)^2/r = +2v.
    theta_Y = 1/(1 + r t), v_Y = r(t^2 - 1)/(2(1 + r t)^2) solves the separated Y law with -2v.
    A shared t is exactly the cross law, and theta_Y(r) = 1 - theta_X(1/r) (`algebra.py`, Lemma 4).
  * Mediant split: children r_L = 1 + r (weight r/(1 + r)) and r_R = r/(1 + r) (weight 1/(1 + r)), sigma = normalised
    value at the mediant. With t constant on parent and children, additivity of the mean fixes
    sigma_X(r) = t^2 (r + t + 1)/((r + t)(t^2 + t + 1)), sigma_Y(r) = (r t + t + 1)/((r t + 1)(t^2 + t + 1)).
    The second-moment residual is then -r t (t + 1)(2t^3 - t^2 - 3t - 2)/(2 (r + t)^2 (t^2 + t + 1)^2) (X), and the same
    with (r t + 1)^2 (Y). So **one cubic, 2t^3 - t^2 - 3t - 2 = 0, makes every node consistent for every r**.
    tau = 1.71480591673398647 is its only real root (discriminant -431).
  * The solution satisfies E[X^2] and E[Y^2] additivity separately ("separation"). It therefore satisfies the exact
    system, which only needs the difference. Separation is a property of this solution, not an assumption of the
    derivation. Whether it is the only solution is H5.

**Lemma 11 (integer levels) [D].** On a unit interval [n - 1, n] (r = 1) let X(n - 1) = lambda X(n), Y(n - 1) = mu Y(n)
(geometric toward the corner). With the r = 1 profiles of Lemma 10:
  * symmetric wall J_X = (I_X^2 - X^2)/2 has numerator (T + lambda)(lambda - 1)[(2T - 1) lambda^2 - (7T + 3) lambda + (3T + 2)].
    At T = tau the real roots are -tau, 1, **lambda = 0.5199592250367745** and 5.6553652. Only lambda lies in (0, 1),
    i.e. decays toward the corner. The resultant with the tau cubic is
    (4l^3 - 27l^2 + 26l - 7)(7l^3 - 10l^2 + 11l - 4). The second factor carries lambda, the first the root 5.655.
  * at lambda: I_X/X = tau exactly;
  * cross wall I_X I_Y = X Y gives I_Y/Y = 1/tau, i.e. **mu = 1/(tau^2 + tau + 1) = 0.1768232388194927**, root of
    7m^3 - 26m^2 + 27m - 4;
  * both coordinate wall laws then hold for every pair of amplitudes (X_n, Y_n) (coefficients < 1e-31). The X-mode +
    Y-mode superposition is exact, not linearised. mu/lambda = 0.340071356 is the per-level decay of the P/Y asymmetry.
  * that the geometric modes are *the* solution, and not one of a family, is part of H5. L3c (`climb.py`) shows the upward
    wall recursion contracts any start onto the lambda mode by lambda/5.655 = 0.092 per level, and the Y recursion
    converges in one step. So the c = 0 data do not depend on the corner tail.

**Theorem (switch ratio) [D|H0-H5].** At c = 0: S_xi(0) = 1/2 gives X0 + Y0 = 1. int S_eta = 1/2 gives
(tau X0 - Y0/tau)/2 = 1/2. Hence X0 = (tau + 1)/(tau^2 + 1), Y0 = tau(tau - 1)/(tau^2 + 1),

    beta = S_eta(0) = (1 + 2 tau - tau^2) / (2 (1 + tau^2)) = 0.1889392312006416   (104 x^3 + 60 x^2 + 22 x - 7)
    h    = I_xi(0)  = (tau^2 + 2 tau - 1) / (2 (1 + tau^2)) = 0.6813970699330241,

and h^2 + beta^2 = 1/2 holds identically in tau. By Lemma 7, h is the cap height in units of W + 1, so the switch ratio is

    2h = 1.3627941398660481,   the real root of 13 x^3 + 23 x^2 - 21 x - 47.

(`algebra.py`, Lemma 7.) Note that the c = 0 wall law (h^2 + beta^2 = 1/2) is not an extra constraint once I_X = tau X
and I_Y = Y/tau. The number comes from tau and the two centre conditions alone.

## 6. Hypothesis by hypothesis: derivation status and data

Numbers from `contacts.log` unless noted. "gap x L" = continuum gap times L; a lattice effect gives O(1).

| | claim | derived? | data |
|---|---|---|---|
| H0 | u = Perron solution, symmetric | no (standard template; identity case unchecked) | exact lattice symmetry; O(1/L) convergence of all observables (L3c) |
| (L1) | no oblique creases, u C^1 at Ford contacts | **yes**, from H0 + LPS | no creases seen between Ford pieces; P_n/P_n+1 meet with gap x L <= 0.18 (a crease would not need gap 0) |
| H1 | Ford pieces exist | no | P_n, Y_n exact on 100% of fitted cells, 19 widths; Ford fits to q = 12 (W = 7200) |
| H2a | P_c ~ Y_c (=> Ford formula) | no (gap = 0 given contact: yes) | integer levels: gap x L <= 0.40 (lattice-exact 13%); Ford: median 1.8e-8, max 1.8e-5 (gap x L <= 0.13) |
| H2b | Farey-neighbour contacts | no (gap = 0 given contact: yes) | integer: P_n/P_n+1 gap x L <= 0.18, Y_n/Y_n+1 <= 0.13 (lattice-exact ~47%). Ford, W = 7200: neighbours median 6.0e-8, gap x L <= 0.13 (188 pairs); non-neighbours median 2.3e-4, gap x L median 1.6 (2164 pairs) |
| H2c | wall contacts at integers | no (law given contact: yes) | gap x L <= 0.18; lattice-exact 72% (P), 59% (Y); **one-sided**: never below the lattice value 1/8 cell^2 (0 negative of 85+85) |
| controls | non-tangent pairs do not touch | | P_0/P_2 = 0.0256, Y_0/Y_2 = 0.0064, P_1/P_3 = 0.0049 (continuum), constant from W = 1200 to 7200 |
| H3a,b | seam continuity, localisation | no | theta in (0, 1) on 84/94 neighbour intervals (failures: |dX| or |dY| < 0.01, i.e. noise); [-1,0]: theta_X 0.6325 / theta_Y 0.3680 vs model 0.6316 / 0.3684; envelope: J(w_a - w_b) inside the Riemann bracket on [-1,0], [-2,-1], [-1,-1/2], [-1/2,0] (all 8 coordinates inside; deviation from the trapezoid value <= 7e-4) |
| H3c | corner decay | consistent (the derived S decays like lambda^|c|) | lambda measured 0.519987 +/- 0.00014 (L3c) |
| H4 | P_0, Y_0 reflection-invariant | no (it is "one patch each") | p_P0 = -L, p_Y0 = -L/2 to 1.4e-10 cells, all 19 widths |
| H5 | uniqueness of the admissible solution | linear: **yes** (kappa = 0.0919 per child, exact, L3/L3c); global: no | grid contraction 0.2006 (L3c), leaf-closure insensitivity to 1e-10 (L3c); per-interval t from data 1.717-1.772 vs tau = 1.7148 (L3) |

The derivation is only as good as H1 + H2. The data support them at the level of lattice corrections: every tangent pair
in the tables has gap = O(1/L) and every tested non-tangent pair has an O(1) gap. Two observations matter for a proof:

* **Walls are one-sided.** The wall residual min_eta P_n(0, eta) is either the lattice value (-1/8 cell^2) or positive,
  never negative. So the P_n extension stays >= 0 = u on the wall. This is an inequality a proof could exploit; an
  obstacle-type touching condition would produce exactly this one-sided pattern.
* The legacy "scaled gap" anomaly at pairs [-1/q, 0] (scaled gap -1.26 at q = 7, W = 7200) is an artefact of the
  scaling D |dS|^2, which vanishes on short intervals near c = 0. In absolute terms these gaps are 1e-5 (gap x L <= 0.14),
  the same size as all other tangent pairs, and at W = 4800 they are 4e-8.

## 7. The three specific questions

**Why is the Farey contact law the condition that neighbouring Ford pieces touch?** By Lemma 4. Both Ford pieces of a
Farey pair are q_c plus a rank-one term. Their difference therefore has Hessian (1/k_a^2 - 1/k_b^2, 0, a - b), which is
indefinite with determinant -D^2 = -r_a r_b (tangent circles). Its critical point sits at xi = m_xi, and its critical
value is -1/(2 k_a^2 k_b^2) times [k_b^2 (m_xi - S_xi(a))^2 - k_a^2 (m_xi - S_xi(b))^2 - 2 k_a k_b C]. "Touch" means
gap = 0 (Lemma 2), and Lemma 2 applies because u is C^1 there (Lemma 1). The Farey determinant enters through
D k_a k_b = 1: for a non-neighbour pair the same contact would read 2 k_a^2 k_b^2 D C.

**Why are the linear part and constant of q_c given by -J int S and int S_xi S_eta?** By Lemmas 5 and 6. Exactly, and
without any envelope assumption, D m and D(m_xi m_eta + C) telescope (they are differences of w and rho), and m is the
pair (xi of the P contact, eta of the Y contact). If the contact points localise on the seam (H3b), these exact sums are
Riemann sums. Their limits are int S and int S_xi S_eta, where the C-term vanishes like omega(mesh)^2 log(1/mesh).
The constants of integration vanish at the corner because u and grad u vanish there and c S(c) -> 0. The "envelope"
is therefore a regularity statement about the seam, not an additional law. It is tested in `envelope_check.py`.

**What forces the wall law at integer c and the centre conditions?** The wall law is the statement that the P_n patch
reaches the side wall (Y_n: top wall). With u = 0 on the wall and u C^1 up to it, Lemma 7 turns this into
R = 1/2 (I^2 - S^2). In the LPS picture it is the tangency of the unit circle P_n with the line x = 2, whose points
(2, 2c) are the Hessians of quadratics xi(xi + 2c eta + alpha) vanishing on the wall. Only integer c have such
tangencies, which is why walls occur exactly at integers. The centre conditions are reflection symmetry. P_0 and Y_0
are each a single patch straddling the axis, so they are invariant. That forces the P/Y contact onto the axis
(S_xi(0) = 1/2) and forces the xi-linear coefficient of q_0 to be -1/2, which Lemma 6 converts into int S_eta = 1/2.
At c = 0 the P-wall law reads P_0 = band + 1/2 (eta - h)^2, so h is literally the cap height.

## 8. What would close the remaining gaps

1. **H2 from minimality.** The missing piece is a mechanism forcing tangent pieces to touch. Lemma 1 shows the local
   theory gives only "contact => gap = 0". Candidate route: LPS construct integer representatives for tangent triples of
   circles that can be glued. If the cap solution is built from such gluings, tangency => contact would follow from the
   construction plus uniqueness of the Perron solution. The one-sided wall data suggest formulating each contact as an
   obstacle-type inequality (piece >= neighbour, with touching).
2. **H3b (localisation)** would follow from a modulus of continuity for grad u along the seam. One possible route: u is
   C^{1,alpha} near the seam because the Hessians there stay bounded (|c| bounded away from the corner).
3. **H5 (global uniqueness)** is a finite-dimensional problem per node. Interval arithmetic on L3c's node map
   F(r; t_L, t_R) over r in (0, inf), t in [1, inf) would make it rigorous. L3 is building the unseparated solver;
   its result decides whether "separation" ever mattered.
4. **H0** for the identity: adapt Pegden-Smart to Lap U <= 3, U = 0 on the sink.
