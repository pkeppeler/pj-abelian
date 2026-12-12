# L7: the switch ratio as a derivation, with the status of every input

Line L7, 2026-12-12, branch `claude/line-L7-derivation`. Self-contained. Scripts in this folder:

* `algebra.py`: every algebraic step, sympy, 44 asserts. Log in `algebra.log`.
* `contacts.py`: data checks of the contact hypotheses. Log `contacts.log`, table `contacts.json`.
* `envelope_check.py`: envelope identity and localisation on the W = 7200 Ford fits. Log `envelope_check.log`.

The uniqueness proofs are L3c's (`lines/L3c/prove_unique.py`, `prove_wall.py`, merged). The pillar regime is from L5
plus the orchestrator.

Labels:
* **[P]** proved (symbolic identity or elementary inequality, script named).
* **[D|H]** derived from the named hypotheses (argument given here).
* **[C]** cited.
* **[M]** measured.
* **[N]** numerical evidence, not a proof.
* **[A]** assumed.

Structure: scaling limit (sec. 2) -> structural hypotheses and the derivation of the seam laws from them (secs. 3-5) ->
proved algebra (sec. 6) -> both regimes (sec. 7) -> predictions with pulls (sec. 8) -> status table and the remaining gap
(secs. 9-10).

---

## 0. Result in one paragraph

Let tau be the real root of 2t^3 - t^2 - 3t - 2 (tau = 1.714805916733986). Under hypotheses S0 to S5 below:
* the identity on a W x H grid has a full-width band for H/W > rho*, and a central pillar for H/W < rho*;
* rho* = (tau^2 + 2tau - 1)/(tau^2 + 1) = 1.3627941398660 (root of 13x^3 + 23x^2 - 21x - 47);
* the cap height is (rho*/2)(W + 1) + O(1);
* on the square the central square has side (1 - 1/tau) W = 0.41684 W.

With tau = tan(theta): rho* = sin 2theta - cos 2theta.

The brief's seam laws are not hypotheses here. Each is a consequence of one statement: Ford pieces touch (C^1) exactly
when their LPS circles are tangent, with walls and seam included as lines of the packing (S2). Add a regularity
statement (S3), symmetry (S4) and a branch selection (S5).

What is still assumed:
* **S2, the contact graph.** This is the key remaining gap. The closest theorem is LPS's Apollonian-triangulation
  corollary, which covers the analogous statement in the interior of an acute triangle, not at a degenerate side.
* **S3, localisation.**
* **S0, the scaling limit.** Cited framework; not checked for cutoff 3.

All predictions agree with the data within 0.6 sigma.

---

## 1. Notation

* L = W + 1. Coordinates: xi = x/L from the left wall, eta = y/L down from the top wall. u = lim U/L^2.
* Work in the top-left quadrant of the cap. M(xi, eta) = (1 - xi, eta) is the left-right reflection.
* A piece is a quadratic 1/2 x.A.x + g.x + r. Hessian triple (a, b, c) = (u_xixi, u_etaeta, u_xieta).
  H(c) = [[1, c], [c, 1]], J = [[0, 1], [1, 0]].
* LPS picture: (a, b, c) maps to the circle with centre p = (a - b, 2c) and radius a + b - 2. Gamma-bar is the union of
  the downward light cones {s' <= s - |p' - p|}, s = a + b, over the circles of the Apollonian band packing between
  a - b = -2 and a - b = 2. Identity: t.A.t = s/2 + p.e(2 phi)/2 for t = (cos phi, sin phi).
* Lines of the packing:
  * x = 0 (points (1, 1, c)): the seam family.
  * x = 2 (points (2, 0, c)): Hessians of xi(xi + 2c eta + alpha). These vanish on the left wall.
  * x = -2: the same for the top wall.
* Ford pieces at c = p/k <= 0:
  * P_c: Hessian H(c) + e1 e1^T/k^2, the circle tangent to x = 0 at (0, 2c) from the right.
  * Y_c: Hessian H(c) + e2 e2^T/k^2, the mirror circle.
  * k = 1 gives the unit circles P_n = (2, 1, n), Y_n = (1, 2, n).
* q_c = 1/2 x.H(c).x + w(c).x + rho(c).
* gap(f, g) = critical value of f - g, defined when the Hessian difference is indefinite. gap = 0 iff f and g agree to
  first order at the critical point.
* Farey neighbours a < b: denominators k_a, k_b, D = b - a = 1/(k_a k_b), r = k_b/k_a.
* Seam: S(c). X = S_xi + S_eta, Y = S_xi - S_eta, I = int_{-inf}^c S.

## 2. The scaling limit (S0) [C, A]

**S0.** U/L^2 -> u uniformly on the rectangle R = [0,1] x [0, rho]. Here u is the unique viscosity solution of
D^2 u in d(Gamma-bar), u = 0 on dR. Equivalently it is the least continuous viscosity supersolution of D^2 u in Gamma-bar
with u >= 0 on dR (Perron). By uniqueness, u is M-symmetric.

*Source.* Pegden-Smart, "Stability of patterns in the Abelian sandpile" (arXiv:1708.09432), problem (1): the least
integer u_n with Lap u_n <= 2 in n Omega, u_n >= 0 outside. This is our problem with cutoff 2 instead of 3. They state
that by [Pegden-Smart, Convergence of the Abelian sandpile, arXiv:1105.0111] u_n/n^2 converges uniformly to the solution
of D^2 u in d(Gamma) in Omega, u = 0 outside, for bounded Omega with the exterior ball condition, by "relatively soft"
arguments. Their Sec. 2.5 says cutoffs 2 and 3 differ by adding multiples of x1(x1 + 1)/2, and that cutoff 3 is the
identity; they did not prove the cutoff-3 square case (Sportiello's ansatz). A rectangle satisfies the exterior ball
condition.

*Status:* cited framework; the cutoff-3 / identity case is not checked here.

*Data:* U is exactly M-symmetric, and every observable converges at O(1/L) (L3c, 19 widths).

**Lemma 1 (no oblique creases) [D|S0].** Let u = min(Q1, Q2) near x0, with grad Q1(x0) != grad Q2(x0) (a concave
crease with tangent t). Then t is a coordinate direction, and both pieces have a = 2 (t = e1) or b = 2 (t = e2).
Convex creases and cone points do not occur.

*Proof.*
* Convex creases. Lower test functions at a convex crease can have D^2 phi = A + M n n^T for any M. Then
  trace > 3 >= sup trace over Gamma-bar, so the supersolution property fails.
* Concave creases, subsolution test. phi = Q2 + theta(Q1 - Q2) + y.B.y/2, theta in [0, 1], touches from above whenever
  t.B.t > 0, since |Q1 - Q2| grows linearly across the crease.
* Take B = eps t t^T - M n n^T. If some A' in Gamma-bar has t.A'.t > t.A_theta.t + eps, then A_theta + B < A' for
  large M. So D^2 phi lies in int Gamma-bar, which contradicts the subsolution property. That property is the Perron
  bump argument: min(u, phi + kappa|x - x0|^2 - delta) would be a smaller supersolution.
* sup over Gamma-bar of t.A.t: the packing is invariant under c -> c + 1 (adding the integer-valued harmonic xy), so
  this sup is +inf unless e(2 phi) = (+-1, 0). For t = e1 it equals max a = 2, because every circle has
  x_centre + r <= 2.
* On a straight crease, t is a null direction of A1 - A2, so t.A1.t = t.A2.t = 2.
* Cone points admit upper test functions with any Hessian.

QED (`algebra.py`, Lemma 11).

*Consequence.* Ford pieces with k >= 2 have a, b < 2. Where finitely many of them meet, u is C^1.

**Lemma 2 (contact => first-order agreement) [D].** Suppose u is C^1 near z, and z lies in the closures of a Q1-patch
and a Q2-patch. Then Q1 and Q2 agree in value and gradient at z.
* If A1 - A2 is indefinite: z is the critical point of Q1 - Q2 and gap = 0.
* If A1 - A2 has rank one: Q1 - Q2 = k(l.(x - z))^2, so the contact is along a line.

## 3. Structural hypotheses

**S1 (pieces) [M].** In the top-left cap, for every rational c <= 0 there are open patches on which u = P_c and u = Y_c.
Other patches may exist; they are not used.
* Data: P_n, Y_n are exact on 100% of fitted cells, for all levels and all 19 widths (L3c).
* Ford pieces: fitted to q = 12 at W = 7200, 49 of 52 with >= 300 cells.

**S2 (contact graph = tangency graph) [M].** The patch closures of the following pairs meet:
* (a) P_c and Y_c, for every rational c <= 0. The circles touch at (0, 2c).
* (b) P_a and P_b, and Y_a and Y_b, for Farey neighbours. These Ford circles are tangent.
* (c) P_n and the left wall, Y_n and the top wall, for integers n <= 0. The circle P_n touches the line x = 2 at
  (2, -2n).

Equivalently: tangent LPS circles touch in the domain, with walls = x = +-2 and seam = x = 0. For every pair used,
det(A1 - A2) = -r1 r2 (`algebra.py`, Lemma 10).

**S3 (seam regularity) [M].**
* (a) S extends to a Hoelder-continuous curve on (-inf, 0]; X and Y increase in c (L3c's H2).
* (b) Localisation: for Farey neighbours a <= c <= b, the xi of the P_a/P_b contact and the eta of the Y_a/Y_b
  contact tend to S(c) as b - a -> 0.
* (c) S, cS -> 0 at the corner; u is C^1 at the corner.

**S4 (centre) [M].** The c = 0 pieces each form one patch meeting the axis xi = 1/2.
* Band regime: P_0 and Y_0 are M-invariant.
* Pillar regime (L5): the four pillar neighbours are pinned at the wall midpoints; see sec. 7.
* Data: p_P0 = -L and p_Y0 = -L/2 to 1.4e-10 cells at all 19 widths.

**S5 (branch selection) [N].** Each Farey interval satisfies the X law and the mirrored Y law separately
("separation").
* L3c: without S5 the per-coordinate laws have extra exact solutions (second roots at 145 of 8191 nodes to depth 12,
  near-degenerate nodes with rho ~ 1).
* Switching all of them moves lambda by 4.7e-9 and the ratio by < 1e-8. So S5 selects among solutions that are
  numerically identical at the precision of any measurement.

## 4. Deriving the seam laws from S0-S4

**Lemma 3 (Ford piece formula = P/Y contact) [D|S2a; `algebra.py` L1].** gap(P_c, Y_c) = 0 iff there is a q_c with
Hessian H(c) such that

    P_c = q_c + (xi - S_xi)^2/2k^2,    Y_c = q_c + (eta - S_eta)^2/2k^2,    S(c) = critical point of P_c - Y_c.

*Proof.* P - Y = [(xi - s_xi)^2 - (eta - s_eta)^2]/2k^2 + gap. The two candidates for q_c differ by the constant gap.

So S(c) is defined as the P/Y contact point, and q_c touches u to first order at S(c).

**Lemma 4 (Farey law = neighbour contact, exact) [D|S2b; `algebra.py` L2].** For any a < b put

    m := J(w_a - w_b)/D,    C := (rho_b - rho_a)/D - m_xi m_eta.

Then:
* q_a - q_b = -D[(xi - m_xi)(eta - m_eta) + C].
* The critical point of P_a - P_b has xi = m_xi; that of Y_a - Y_b has eta = m_eta.
* The gap is

      gap(P_a, P_b) = +1/(2k_a^2 k_b^2) [k_b^2 (m_xi - S_xi(a))^2 - k_a^2 (m_xi - S_xi(b))^2 - 2k_a^2 k_b^2 D C],

  and similarly in eta for Y. (Sign corrected 2026-12-12: an earlier version had -1/(2k_a^2 k_b^2); found by L8,
  proved in Lean as `farey_gap`. Only gap = 0 <=> law = 0 is used, so nothing downstream changes.)

For Farey neighbours, D k_a k_b = 1, which gives the brief's right side 2 k_a k_b C.

**Lemma 5 (envelope = telescoping + localisation) [D|S2, S3a,b].**
1. Exact, with no hypothesis: D m = J(w_a - w_b) and D(m_xi m_eta + C) = rho_b - rho_a are additive over any
   subdivision.
2. Under S3b the sums over a Farey partition are Riemann sums, so w_b - w_a = -J int_a^b S.
3. Using gap(P) = 0: 2 D C = (m - S_a)_xi^2/k_a^2 - (m - S_b)_xi^2/k_b^2. Over a Farey partition of order N,
   sum D_i |C_i| = O(omega(1/N)^2 log N) -> 0. Hence rho_b - rho_a = int_a^b S_xi S_eta.
4. Equivalently: d grad u(S) = H dS <=> w' = -JS, and then rho' = S_xi S_eta (`algebra.py` L8).

Only int S and int S_xi S_eta enter. int S_xi^2 and int S_eta^2 never appear.

**Lemma 6 (corner normalisation) [D|S3c].** w = grad u(S) - H S and rho = u(S) - S.H.S/2 - w.S both tend to 0 at the
corner. Hence I = int_{-inf}^c S.

**Lemma 7 (wall law = wall contact) [D|S2c; `algebra.py` L9].** P_n restricted to xi = 0 is
1/2 eta^2 - I_xi eta + R + S_xi^2/2, with R = int S_xi S_eta. The following are equivalent:
* the P_n patch reaches the wall (u = 0, C^1 up to the wall);
* the minimum of P_n on the wall is 0;
* P_n - xi(xi - n eta + alpha) = 1/2 (eta - I_xi)^2: rank-one contact with a sheared band;
* R = 1/2 (I_xi^2 - S_xi^2).

The same holds for Y_n and the top wall. At c = 0: P_0 = xi(xi - 1) + 1/2 (eta - h)^2 with h = I_xi(0), so h is the
cap height.

**Lemma 8 (centre) [D|S0, S4].**
* M-invariance of P_0 and Y_0 puts their contact on the axis: S_xi(0) = 1/2.
* It also makes q_0's xi-coefficient -1/2. By Lemma 6 that coefficient is -int S_eta, so int S_eta = 1/2.

**Lemma 9 (X/Y form) [P; `algebra.py` L3].** The two per-coordinate laws are equivalent to:

    (cross)  k_b^2 dX_a dY_a = k_a^2 dX_b dY_b,
    (sum)    Q_X + Q_Y = 2 k_a k_b (Var X - Var Y).

So the additive quantities are E[X], E[Y] and E[X^2] - E[Y^2].

Lemmas 3-8 are the brief's whole sec. 3.6 system: Ford formula, envelope, Farey laws, walls and centre. **The seam laws
are therefore derived from S0-S4.**

## 5. Data for the contact hypotheses (`contacts.log`, `envelope_check.log`)

"gap x L" is the continuum gap times L; a lattice effect gives O(1).

| pair type | where | result |
|---|---|---|
| P_n/Y_n (S2a) | 19 widths, n <= 4 | gap x L <= 0.40; lattice-exact 13% |
| P_n/P_n+1, Y_n/Y_n+1 (S2b) | 19 widths | gap x L <= 0.18 / 0.13; lattice-exact 49% / 45% |
| walls (S2c) | 19 widths | gap x L <= 0.18 / 0.15; lattice-exact 72% / 59%; **never negative** (0 of 170): one-sided |
| Ford P/Y (S2a) | W = 7200, 49 points | median 1.8e-8, gap x L <= 0.13 |
| Ford neighbours (S2b) | W = 7200, 188 pairs | median 6.0e-8, gap x L <= 0.13 |
| Ford non-neighbours | W = 7200, 2164 pairs | median 2.3e-4, gap x L median 1.6 |
| controls P_0/P_2, Y_0/Y_2, P_1/P_3 | W = 1200 .. 7200 | 0.0256, 0.0064, 0.0049 (continuum), constant in W |
| localisation (S3b), big intervals | W = 7200 | [-1, 0]: theta_X 0.6325 vs model 0.6316, theta_Y 0.3680 vs 0.3684 |
| localisation, all neighbour intervals | W = 7200, 188 (X and Y) | theta in [0, 1] for 145; of the 43 outside, 35 have spans < 20 cells (noise); 8 with spans 20-85 cells are off by up to 0.36 (e.g. [-1/3,-2/7]: theta_Y -0.07 vs 0.20) |
| envelope (Lemma 5) | [-1,0], [-2,-1], [-1,-1/2], [-1/2,0] | J(w_a - w_b) inside the Riemann bracket in all 8 coordinates; deviation from the trapezoid value <= 7e-4 |

Remarks:
* The legacy "scaled gap" anomaly at pairs [-1/q, 0] is a normalisation artefact. The absolute gaps are ~1e-5
  (gap x L <= 0.14).
* Per-coordinate betweenness (xi of the P contact between S_xi(a) and S_xi(b)) is false even in the model. On [-1, 0]
  the model gives theta_eta = 1.53 because S_eta is not monotone. So S3b must be stated as a limit, or as betweenness in
  X and Y.

## 6. Proved algebra (given the seam laws)

**Lemma 10 (interval laws) [P; L3c `prove_unique.py`, `algebra.py` L4-5].**
* Normalised families: theta_X = t/(t + r), v_X = r(t^2 - 1)/(2(t + r)^2) and the mirror Y family. They solve the
  separated laws; a shared t is the cross law.
* With constant t, mediant additivity fixes sigma_X(r) = t^2(r + t + 1)/((r + t)(t^2 + t + 1)). The second-moment
  residual is -r t (t + 1)(2t^3 - t^2 - 3t - 2)/(2(r + t)^2(t^2 + t + 1)^2) for every r.
* L3c proved uniqueness. The node map t = (5 t_L t_R + 2 t_L + 2 t_R + 2)/(2 t_L t_R + 2 t_L + 2 t_R + 1) is
  r-independent and contracts (F_L + F_R <= 48/49 on [1, inf)^2, arb-certified on its range). So t = tau on every
  interval.

**Lemma 11 (integer levels) [P; L3c `prove_wall.py`, `algebra.py` L6].**
* Subtracting consecutive walls gives ell_{n-1} = psi(ell_n), with psi(l) = (3tau + 2)/(7tau + 3 - (2tau - 1) l). This
  is a Moebius contraction of [0, 1] (psi' <= 0.1098).
* So lambda = 0.5199592250 (root of 7l^3 - 10l^2 + 11l - 4) at every level, and I_X/X = tau.
* The cross wall gives I_Y/Y = 1/tau, so mu = 1/(tau^2 + tau + 1) = 0.1768232388. With S5, the X + Y superposition
  satisfies both walls for any amplitudes.

**Theorem A (band side) [P given the laws; `algebra.py` L7].** The centre conditions give X0 + Y0 = 1 and
(tau X0 - Y0/tau)/2 = 1/2. Hence

    beta = (1 + 2tau - tau^2)/(2(1 + tau^2)) = 0.1889392312   (104x^3 + 60x^2 + 22x - 7)
    h    = (tau^2 + 2tau - 1)/(2(1 + tau^2)) = 0.6813970699,

and h^2 + beta^2 = 1/2 holds identically in tau. The switch ratio is 2h = 1.3627941399 (13x^3 + 23x^2 - 21x - 47).

## 7. Both regimes

**Pillar regime (rho < rho*) [D|L5 structure; `algebra.py` L12].** L5's exact fits establish:
* the pillar is the piece Q0 = (1, 1, 0) = q_0;
* its neighbours are pinned at the wall midpoints;
* they have rank-one contact with Q0;
* hence S(0) = pillar corner (XL, YT), int S(0) = (rho/2, 1/2), and the c = 0 wall law.

So the pillar is the same seam family as the band. Only the centre condition changes: the integrals are fixed instead
of S_xi(0). With I_X/X = tau and I_Y/Y = 1/tau at c = 0:

    XL + YT = (1 + rho)/(2tau),    XL - YT = tau(rho - 1)/2.

The c = 0 wall law then holds identically. Consequences:
* square (rho = 1): central square side 1 - 1/tau = 0.4168436 W, corner x0 = 1/(2tau) = 0.2915782;
* pillar width 1 - 1/tau - ((1 + tau^2)/(2tau))(rho - 1): slope -1.1489811;
* pillar height 1 - 1/tau + (1 + (tau^2 - 1)/(2tau))(rho - 1): slope +1.5658248;
* pillar death at rho* = (tau^2 + 2tau - 1)/(tau^2 + 1), equal to the band side's 2h for every tau, because
  2(1 + tau^2)^2 = (1 + 2tau - tau^2)^2 + (tau^2 + 2tau - 1)^2.

So the pillar dies exactly where the band is born. The transition is continuous in the continuum.

## 8. Predictions vs measurement

Pulls = (measured - predicted)/sigma. Sources: L3c (1/L-extrapolated, W >= 600), L5, FINDINGS.

| quantity | prediction | measured | pull / difference |
|---|---|---|---|
| switch ratio (cap slope, W >= 840) | 1.3627941 | 1.36285 +/- 0.00011 | +0.5 |
| beta = S_eta(0) | 0.1889392 | 0.18903 +/- 0.00026 | +0.35 |
| lambda (level ratio) | 0.5199592 | 0.519987 +/- 0.00014 | +0.19 |
| I_X/X at c = 0 (= tau) | 1.7148059 | 1.71443 +/- 0.00083 | -0.45 |
| mu/lambda (asymmetry decay) | 0.3400714 | 0.3411 +/- 0.0021 | +0.50 |
| cap residual cap - h(W + 1) | O(1), no trend | -0.10 .. +0.64 rows, W = 840..7200 | no trend |
| square side / W | 0.4168436 | 0.4170, 0.4176 (intercepts, W = 1200, 600) | +2e-4, +8e-4 |
| square corner x0 | 0.2915782 | 0.29155 +/- 0.0001 (13 squares) | -0.3 |
| pillar width slope | -1.1489811 | -1.150, -1.149 | -1e-3, 0 |
| pillar height slope | +1.5658248 | +1.570, +1.566 | +4e-3, 0 |
| seam points inside [-2, 0] | model curve | rms 6.2e-4 (7200), 1.02e-3 (4800) | shrinking with W |

No measured quantity deviates from the prediction by more than 0.6 sigma (or by more than its finite-size scatter where
no sigma is quoted).

## 9. Status of every input

| | statement | derived from first principles? | data |
|---|---|---|---|
| S0 | scaling limit, Perron, symmetric | cited (Pegden-Smart framework); cutoff 3 unchecked | O(1/L) convergence; exact symmetry |
| L1 | no oblique creases; C^1 at Ford contacts | **yes**, from S0 + LPS | no creases seen |
| S1 | Ford pieces exist | no | exact / fitted, sec. 3 |
| S2 | tangency <=> contact | no; LPS analogue in the interior (sec. 10) | sec. 5: tangent pairs gap x L <= 0.4, controls O(1) |
| Ford formula, envelope, Farey laws, walls, centre | | **yes, from S0-S4** (Lemmas 3-8) | |
| S3 | localisation, monotone X and Y | no | large intervals 1e-3; 8 thin intervals off by up to 0.36 in theta (open) |
| S4 | single symmetric c = 0 patches | no ("one patch" is geometric) | exact to 1e-10 |
| corner self-similarity, tau, lambda, mu, beta | | **proved given the laws** (L3c) | pulls <= 0.5 |
| S5 | separation | no; affects the ratio by < 1e-8 | |

## 10. The remaining gap: deriving S2 (and S3)

Lemmas 1-2 give the local content of minimality: if two patches meet, they meet with gap 0. They do not say which
patches meet. Notes toward closing this:

1. **Closest theorem: LPS (GAFA), Corollary 1.4 / Theorem 7.2.** Suppose u is quadratic on three regions with pairwise
   tangent Hessians in the packing, meeting pairwise at single points of an acute triangle. Then u is piecewise
   quadratic inside, and the pieces form the Apollonian triangulation. In it, every pair of tangent circles touches at
   a point. That is exactly "tangent => contact", proved in the interior of a triangle.
2. **Our case is the degenerate side.** The Ford circles between P_a, P_b and the line x = 0 fill a curvilinear triangle
   with one side on a line of the packing. In the domain, this side is the seam curve: the degenerate piece q_c has no
   open patch, only the point S(c). The walls are the same with the lines x = +-2.
3. **Needed extension.** Corollary 1.4 for triangles with one side a line of the packing, seeded by P_a, P_b
   (contact z_ab) and the seam arc S([a, b]). The seam lemma (LPS Lemma 7.5) applies to every Farey triple
   (P_a, P_m, P_b). The new ingredient is the boundary condition along the seam arc. This would give S2b recursively
   from S2a and the integer-level structure. S2c is the same statement with the band line x = 2.
4. **One-sided walls.** The wall residual is never below the lattice value. So each wall contact behaves like an
   obstacle condition (P_n >= 0 on the wall, with touching). An obstacle formulation of each contact (piece >=
   neighbour along the common boundary, with equality somewhere) would make S2 a variational statement. If the
   tangency rule is a free-boundary condition, this is the natural form in which to prove it.
5. **S3b.** Localisation is implied by betweenness in X and Y plus continuity of S. Betweenness holds on all large
   intervals but not on 8 thin ones at W = 7200 (sec. 5). Whether that is fit noise (small patches) or a real feature
   is open; a refit of those Ford pieces at W = 7200 with exact-patch masks would decide it.
