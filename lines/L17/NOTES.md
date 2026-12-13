# L17: the square and pillar regime (1 <= rho < rho*) from first principles, and every aspect ratio

Branch `claude/line-L17-square`. Status words as in lines/L9/PROOF.md: **proved** (written argument with every step,
algebra checked by the named sympy script), **cert** (exact-arithmetic certificate), **num** (floating point, stated
precision), **measured** (verified identities), **open**. Nothing here has been refereed.

Notation as in L10: tau = real root of 2t^3 - t^2 - 3t - 2, K = tau^2 + tau + 1, lam = tau^2/K, mu = 1/K,
X = S_xi + S_eta, Y = S_xi - S_eta. rho = H1/W1 >= 1 (W1 = W + 1, H1 = H + 1). Top-left quadrant
Q_rho = [0, 1/2] x [0, rho/2], xi from the left wall, eta down from the top wall, units of W1.
rho* = (tau^2 + 2 tau - 1)/(tau^2 + 1) = 1.3627941, beta = (tau + 1)/(tau^2 + 1) - 1/2 = 0.1889392, h = rho*/2.

## SUMMARY (one page)

**1. Construction [proved, algebra; `decouple_proof.py`, `l17core.py`].** For 1 <= rho <= rho*, u*_rho is L10's
construction with the two seam amplitudes changed, plus a different centre:
* seam X(-n) = X0 lam^n, Y(-n) = Y0 mu^n, mediant rule sX, sY on every Farey interval (L10 1.1), with
  **X0 = (rho + 1)/(2 tau), Y0 = tau (rho - 1)/2** (band: X0 = (tau+1)/(tau^2+1), Y0 = 1 - X0);
* Ford families P_c, Y_c (c < 0), both wall families (L10 Thm 3, seeded by P_n, Y_n), LPS fills of acute gaps: unchanged;
* centre: the **pillar** Pi = [xiL, 1/2] x [etaT, rho/2] carries q_0 = (xi - 1/2)^2/2 + (eta - rho/2)^2/2 - 1/8 - xiL^2/2
  (Hessian I); P_0 = q_0 + (xi - xiL)^2/2 to its left, Y_0 = q_0 + (eta - etaT)^2/2 above it; reflections in xi = 1/2
  and eta = rho/2. The pillar corner is the seam point S(0) = (xiL, etaT),
  **xiL = [(1 + rho)/tau + tau (rho - 1)]/4, etaT = [(1 + rho)/tau - tau (rho - 1)]/4.**
* The amplitudes are forced by the centre conditions I_xi(0) = rho/2 (P_0 pinned at the left-wall midpoint, symmetric
  about eta = rho/2) and I_eta(0) = 1/2 (Y_0 pinned at the top-wall midpoint), via I_X = tau X, I_Y = Y/tau.
  The pillar is q_0 itself, the degenerate seam piece at c = 0, which in the band regime lives only on one point.
  Everything L5 measured about the centre (Q0, P0, Y0, pins, tangencies, the 45-degree crease, k0, the c = 0 wall law)
  is an identity of this construction.

**2. The modes decouple exactly, and the corner constant is the same tau [proved; `decouple_proof.py` Parts 1-2].**
* For a Farey pair with independent X data and Y data (closed-form moments), gap(P_a, P_b) and gap(Y_a, Y_b) vanish
  identically (for every t, all symbols free). The XY cross term vanishes by the one-line identity
  k_b^2 thX thY = k_a^2 (1 - thX)(1 - thY) (thX = tau/(tau + r), thY = 1/(1 + r tau)); a mutation of thX produces a
  cross term, so the check is not vacuous. The moments are exact per mode (L10 2.0 is amplitude-free).
* Integer wall laws hold per mode: 2 I_X2 = (tau^2 - 1) X^2, 2 I_Y2 = (1 - 1/tau^2) Y^2, I_X I_Y = X Y.
* So the two-mode superposition satisfies every contact and wall condition for EVERY (X0, Y0); there is no coupling
  to find. I_X/X = tau at every integer for every amplitude (homogeneity; Lean `IX0_eq` scales). L5's coupling bound
  kappa is exactly 0 for u*_rho. Whether the true limit u equals u*_rho is the identification question (item 6).

**3. Rates, pinch [proved, given item 1; checked against L5 data, `compare_L5.py`].**
* width 1 - 2 xiL, rate (1 + tau^2)/(2 tau) = 1.1489811; height rho - 2 etaT, rate 1 + (tau^2 - 1)/(2 tau) = 1.5658248;
  side at rho = 1: 1 - 1/tau = 0.4168436; x0 = (xiL + etaT)/(1 + rho) = 1/(2 tau) = 0.2915782 for every rho;
  wall law xiL^2 - etaT^2 = (rho^2 - 1)/4.
* Death (xiL = 1/2) at rho = (tau^2 + 2tau - 1)/(tau^2 + 1) = rho*; at death (X0, Y0) = the band amplitudes
  identically in t, so etaT = beta and u*_{rho*} IS the band construction with a band of zero height: **death = birth,
  top = beta, and the family u*_rho is continuous through rho*.**
* Data (no fit): 95 verified pillar corners W = 250..8000: |meas - pred| <= 1.62 cells everywhere; at W = 4800 the
  sweep rho in [1, 1.35] drifts < 1 cell. 43 squares W >= 1000: slope of the residual vs W1 = +1.3e-5 +- 3.1e-5
  (pull +0.40), i.e. x0 = 1/(2 tau) within error. Seam at c = -1, -2, -3 (S and int S, 16 identities, W = 2400, 4800):
  all within 3.1 cells. Two L5 entries (2400 x 2448, 2400 x 2496) disagreed by 220-290 cells: failed centre fits
  (a defect line crosses the pillar); regenerated 2400 x 2448: XL off by -1.15 cells, YT by 0.00.

**4. New structure in the pillar regime [proved algebra + num].** The Y-side invariant of L10 Thm 4 is
rho_0(rho) = tau^3 (rho - 1)/(rho + 1), which sweeps [0, 0.7742] continuously (band: the single value 0.7742). At the
special ratios **rho_m = (tau^m + 1)/(tau^m - 1), m >= 4** (1.261544, 1.144637, 1.081878, 1.046946, ... -> 1):
odd m: Q = 1 is real, Lam_Y = 0 at infinitely many nodes (e.g. [-1/2, 0] at rho_5: z_ab = z_am = z_mb to 1e-15);
even m: the S3 corner Q = tau^(+-5) of L10 12.2 is real. Neither occurs at rho >= rho*. Also a new containment
condition (Pi-Y: Y-side material stays off the pillar quadrant) holds numerically with margin -> 0 at S(0).

**5. Other aspect ratios.** rho > rho*: u_rho = b(xi) + vbar(xi, eta) + vbar(xi, rho - eta) with the frozen cap vbar of
the rho = 3/2 theorem: **proved with no new input** (Lean `sum_formula` + PROOF.md's Main Theorem + L9 NOTES 2.7).
rho = rho*: the band proof's own ingredients (sec. 5.2, written). rho < 1: transpose, u_rho(xi, eta) =
rho^2 u_{1/rho}(eta/rho, xi/rho) [proved, exact symmetry of the identity].

**7. rho = 1 first (sec. 9).** At rho = 1, Y0 = 0 and u*_1 is symmetric under xi <-> eta: the entire Y side is the
mirror of the P side, so none of the hard Y-side certificates is needed. u_1 = u*_1 then needs only a written Lemma G
variant on top of PROOF.md's trust base. Turning that into Kaiser's discrete L_m/2m -> 1 - 1/tau = 0.4168436 needs a
further, genuinely new step (cell-level rigidity of the Hessian-I patch, sec. 9.3).

**6. Status of the square regime.** u*_rho is constructed and all its local identities are proved. **u = u*_rho for
1 <= rho < rho* is NOT a theorem.** Of PROOF.md's ledger, the Lean/written rows that are amplitude-generic transfer;
what is missing (sec. 7): (a) the strict Y-side certificates (S1-S4 and strict fans) over the continuous (s, Q) square
instead of the band's discrete set, with separate arguments at Q = 1 (rho_m, m odd: S1 genuinely fails) and at the S3
corners (rho_m, m even); (b) the unit-interval certificates over the full amplitude range eps in (tau^-2, 1);
(c) a new centre certificate Pi-Y, including an r -> 0 asymptotic analysis at S(0); (d) Lemma G's Steps 0-1 rewritten
for the pillar (written, short). Everything else is the band proof verbatim. Done here toward (b): the top-wall beta3 (with the pillar top as boundary), alpha_P, crosscontacts (P half) and the Y-side unit parts (iv)/(iii) are certified on the full range eps in [0, 1]; alpha_Y only on eps in [0, 9/16] (rest incomplete; at eps = 1/tau, rho = 1.196693, a container vertex coincidence becomes real; sec. 7b). Status of the rates: they are theorems
about u*_rho (proved), and statements about the sandpile limit only conditionally on (a)-(d) (measured: agree).

---

## 1. The construction of u*_rho, 1 <= rho <= rho*

### 1.1 Seam and corner families  [proved; definitions]

Exactly L10 secs. 1-3 (and `lines/L10/l10core.py`, `wall.py`) with the integer-level data
X(-n) = X0 lam^n, Y(-n) = Y0 mu^n for arbitrary X0 > 0, Y0 >= 0. `l17core.py` is a copy of l10core with (X0, Y0) as
parameters; at the band amplitudes it reproduces l10core's pieces to 2.2e-16 (`construct_check.log`, A).
Every object of L10 is either linear in (X, Y, I_X, I_Y) (seam points, linear parts of pieces, contacts, hexagons,
wall touches w_c, g_c) or, for the constants R = (I_X2 - I_Y2)/4, a sum of a pure-X and a pure-Y quadratic. So the
construction at amplitudes (X0, Y0) is the band construction with the X-mode scaled by X0/X0_band and the Y-mode by
Y0/Y0_band. This is the precise content of L5's "two decoupled modes".

### 1.2 Centre  [proved; `decouple_proof.py` Part 3]

Centre conditions. In the band regime they are S_xi(0) = 1/2 (seam ends on the axis) and I_eta(0) = 1/2. In the pillar
regime: **I_xi(0) = rho/2 and I_eta(0) = 1/2**. Reason: P_0 = q_0 + (xi - S_xi(0))^2/2 has its minimum on the left wall at
eta = I_xi(0) (L10 Thm 3 with k = 1) and its eta-gradient there is eta - I_xi(0); reflection invariance about eta = rho/2
of the single P_0 patch (the argument L7 uses for the band's centre conditions) forces I_xi(0) = rho/2. Same for Y_0 and the axis xi = 1/2. With I_X(0) = tau X0
and I_Y(0) = Y0/tau (Part 2):

    tau X0 + Y0/tau = rho,   tau X0 - Y0/tau = 1   =>   X0 = (rho + 1)/(2 tau),  Y0 = tau (rho - 1)/2   (unique).

Pieces (all identities in `decouple_proof.log`, Part 3):
* q_0 = (1, 1, 0; -I_eta(0), -I_xi(0), R(0)) = (xi - 1/2)^2/2 + (eta - rho/2)^2/2 + k0, k0 = -1/8 - xiL^2/2
  = -(etaT^2 + rho^2/4)/2. This is L5's pillar piece Q0 with L5's k0.
* P_0 = q_0 + (xi - xiL)^2/2, Y_0 = q_0 + (eta - etaT)^2/2: L5's tangencies; P_0(0, rho/2) = 0 with zero eta-derivative
  (pin), Y_0(1/2, 0) = 0 (pin); P_0 - Y_0 = (xi - xiL)^2/2 - (eta - etaT)^2/2 vanishes on the two 45-degree lines
  through S(0) (L5's crease; by L10 2.3 the seam leaves S(0) tangent to one of them).
* C^1 everywhere on the centre: P_0 | Q0 along xi = xiL, Y_0 | Q0 along eta = etaT (rank-one differences); d_xi = 0 on
  xi = 1/2 for Q0 and Y_0; d_eta = 0 on eta = rho/2 for Q0 and P_0. So the reflected function is C^1 across both axes.
* Hessian of Q0 is I: trace 2, traceless part z = 0, which is the tangency point of the circles of P_0 and Y_0
  (centres (+-1/2, 0), radius 1/2). So m(0) = 0 and I is on dGamma_3 by C1(a) (cl Gamma = {t <= 2 + m(z)}), exactly
  like the band Hessian diag(2, 0) (z = (1, 0), on P_0's circle). Integer witness for the supersolution side:
  w = x(x-1)/2 + y(y-1)/2, Lap w = 2.

Regions (top-left quadrant; reflect for the rest):
* Pi = [xiL, 1/2] x [etaT, rho/2] (q_0);
* P_0: Jordan domain S(0) -Gamma^S_{P_0}(-1)-> z^P_{-1,0} -Gamma^L_{P_0}(-1)-> (0, rho/2) -[eta = rho/2]-> (xiL, rho/2)
  -[xi = xiL]-> S(0);
* Y_0: S(0) -Gamma^S_{Y_0}(-1)-> z^Y_{-1,0} -Gamma^W_{Y_0}(-1)-> (1/2, 0) -[xi = 1/2]-> (1/2, etaT) -[eta = etaT]-> S(0);
* everything else: L10 Lemma G's corner families (levels n <= -1 and the gaps of [-1, 0]).
Compare the band: Pi is replaced by the band strip, P_0 is bounded by eta = h instead of eta = rho/2, and S(0) is on
the axis xi = 1/2.

### 1.3 At rho = 1 and at rho = rho*

* rho = 1: Y0 = 0, the seam is the diagonal segment (dY = 0 everywhere; Theorem 1 holds with "<=" in (c)), Q = 0 at
  every node, Lam_Y = Lam_P, and the Y side is the transpose of the P side. The corner is the pure symmetric mode,
  whose seam laws L3c proved to have the unique solution tau (given L3c's (H1)-(H2)).
* rho = rho*: X0, Y0 equal the band amplitudes identically in t (Part 4), xiL = 1/2, etaT = beta: the pillar is the
  segment {1/2} x [beta, h] and u*_{rho*} coincides with the band construction for a band of height 0.

## 2. Exactness of the mode decoupling

### 2.1 Contact conditions  [proved; `decouple_proof.py` Part 1]

Symbols: Farey neighbours a < b = a + 1/(k_a k_b), r = k_b/k_a, data at a: X_a, Y_a, I_X(a), I_Y(a), I_X2(a), I_Y2(a)
(all free), increments dX, dY (free), with the X-data multiplied by e_X and the Y-data by e_Y. Data at b from the
closed-form moments (mean X(a) + thX dX, variance vX dX^2; mirror for Y). Pieces P_c, Y_c as in l10core. The critical
value of P_a - P_b (its Hessian difference is nonsingular since a != b) is computed exactly: its numerator is
identically 0, in all symbols including t. Same for Y_a - Y_b.
* Why the cross term vanishes: by L7 Lemma 4 the gap is a quadratic form in the node data; in X/Y coordinates its only
  possible XY term is (1/2)[k_b^2 (mX - X_a)(mY - Y_a) - k_a^2 (mX - X_b)(mY - Y_b)] (up to sign), which is
  (dX dY/2)[k_b^2 thX thY - k_a^2 (1 - thX)(1 - thY)] = 0 since thX thY = tau/((tau + r)(1 + r tau)) and
  (1 - thX)(1 - thY) = r^2 tau/((tau + r)(1 + r tau)). Products xi * eta only produce X^2 - Y^2.
* Mutation test: thX -> thX + 1/7 gives a numerator with monomials e_X e_Y and e_X^2 (logged).
* The cubic enters only through L10 2.0 (the closed-form moments are additive under the mediant split iff t = tau),
  which is per mode, hence amplitude-free.

### 2.2 Walls  [proved; Part 2]

At c = 0: I_X = tau X0, tau I_Y = Y0, 2 I_X2 = (tau^2 - 1) X0^2, 2 I_Y2 = (1 - 1/tau^2) Y0^2 (each mod the cubic, for
free X0, Y0). With R = (I_X2 - I_Y2)/4 the minima of P_0 on xi = 0 and of Y_0 on eta = 0 are both 0. Level -n scales
X-quantities by lam^n (lam^2n for I_X2) and Y by mu^n, so every integer level holds. The wall families between integers
are then L10 Thm 3 (tau-free, seeded by the touches).

### 2.3 Consequences

* The constructed u*_rho has two exactly decoupled modes; x0 = 1/(2 tau) exactly for every rho; every linear part is
  affine in rho (L5's observation that all fitted linear parts are affine in rho, sec. 2 of L5 NOTES).
* The corner constant is the same tau: I_X/X = tau at every integer level and every amplitude.
* There is no "coupling" to find inside this construction. If the sandpile limit u differed from u*_rho, the
  difference would have to be a different solution of the local laws (L3c's branch question, sec. 8.2 there) or a
  failure of the global geometry, not a mode coupling at the level of contact conditions.

### 2.4 Numerical checks  [num; `construct_check.py`, `construct_check.log`]

Depth 9 on [-1, 0] and [-2, -1], ten values of rho in [1, rho*] including rho_4, rho_5:
* Farey gaps P, Y, top wall, left wall: max 5.3e-16; wall seeds touch to 3.9e-16; centre conditions to 6e-16;
* (E3') seam in 0 < xi < xiL (margin -> 0 only at S(0)), eta <= 0.43 < rho/2;
* (Pi-P) P-side and left-wall hexagons in xi < xiL, eta < rho/2 (the eta margin -> 0 only at the touch (0, rho/2),
  covered by L10 B1); eta(z^P_{-1,0}) = 0.380 (rho = 1) .. 0.502 (rho*) < rho/2, linear in rho (the analogue of L10 B2);
* (Pi-Y) every seam-Y and top-wall hexagon misses the closed pillar quadrant [xiL, 1/2] x [etaT, rho/2]
  (shapely distances > 0; sec. 3.3).

## 3. What is new in the pillar regime (not present in the band proof)

### 3.1 The invariant Q and the special aspect ratios  [proved algebra + num]

L10 Thm 4 (Q(left child) = Q/tau^2, Q(right child) = tau^2 Q; amplitude-free) with rho_0 = Y0(1 - mu)/(X0(1 - lam))
gives **rho_0(rho) = tau^3 (rho - 1)/(rho + 1)** (sympy: tau^2 (1 - mu)/(1 - lam) = tau^3), so x := (rho-1)/(rho+1)
in [0, x*], x* = (rho* - 1)/(rho* + 1) = (tau - 1)/(tau^2 + tau) = 0.153537 = tau^-3.47, and Q = tau^(3 + 2j) x at a node with index j.
* Q = 1 is real iff x = tau^-(2j+3) for some j >= 1, i.e. x = tau^-5, tau^-7, ... (x <= x* = tau^-3.47).
* The S3 corner Q = tau^-5 (s -> 0) is real iff x = tau^-(8+2j), j >= -2; its mirror Q = tau^5 (s -> 1) iff
  x = tau^(2-2j), j >= 3: in both cases x = tau^-4, tau^-6, ...
* So the exceptional set is x = tau^-m, m >= 4: **rho_m = (tau^m + 1)/(tau^m - 1)**: 1.261544 (m = 4), 1.144637 (5),
  1.081878 (6), 1.046946 (7), 1.027112 (8), ... -> 1. The band value x* is not a power of tau (L10 12.2 shows
  rho_0(band) is not), so none of this happens at rho >= rho*.
* Checked [num]: at rho_5 the node [-1/2, 0] (j = 1) and 48 others at depth <= 8 have |Q - 1| < 1e-9 and their three
  Y contacts coincide to 1e-15; at rho_7, 20 nodes (j = 2), e.g. [-3/8, -1/3].
* Meaning. At Lam_Y = 0 the Y-side acute gap degenerates to a point: three Y patches meet at one point, no fill is
  needed, u* is still C^1 there (all three pieces agree to first order). L11's closed Theorem Y holds there (L11 3.1),
  but the strict point fact S1 genuinely fails (L11 3.8), so the fill-level reduction F of L10 11.5 needs a separate
  case. At the S3 corners the band's strict S3 certificate loses its leading order (L10 12.2). Whether the geometry
  is fine there (it is, numerically: grandchild contacts stay inside) needs the next order.
* min |Lam_Y|/Lam_P over depth 9 is 0.03-0.26 away from these ratios (0.127 in the band), 1.0 at rho = 1.

### 3.2 Amplitude ratio of the unit intervals

The unit-interval certificates of L11 (alpha_Y, alpha_P, crosscontacts, yside2_parts, topwall_beta3) normalise level k
by lam^k and write the Y amplitude as eps * Y0_band. Band: eps = tau^(-2k), so the real set is {1} U (0, tau^-2].
Pillar: eps_k = (x/x*) tau^(-2k), so level k = 0 sweeps the whole interval [0, 1] as rho runs over [1, rho*]. The
certificates that are affine or Bernstein in eps on [0, 1] (leftwall_beta3) or in q on (0, q_0] (yunit_contacts,
the cone part of yside_hex_proof) cover the pillar as they stand; the others need eps in (tau^-2, 1) added (sec. 7).

### 3.3 Pi-Y: Y-side material must stay off the pillar  [num; new condition]

In the band, Y_0 meets the axis xi = 1/2 above S(0) and the Y side only has to stay in xi < 1/2 (L11 4.2 (iv)). In the
pillar regime the boundary of the Y region is the seam plus the pillar's top edge [S(0), (1/2, etaT)], and Y-side
material does extend to the right of xiL: at rho = 1, z^Y_{-1,0} = (0.380, 0.240) with xiL = etaT = 0.2916; 1349
hexagon vertices of depth <= 9 have xi > xiL. Needed: every seam-Y and top-wall hexagon misses
{xi >= xiL, eta >= etaT}.
* [num] true for all hexagons to depth 9 at ten rho and depth 7 at 41 rho in [1, rho*] (`construct_check.log`).
* The margin goes to 0 only along the chain [-1/k, 0] -> S(0). Mechanism (the same expansion as L10 12.2, now at
  b = 0 with r = 1/k -> 0): for small local q the hexagons approach S(0) from the right and slightly above
  (eta - etaT ~ -0.085 (xi - xiL) at k = 10, rho = 1: second order), for larger q from the left and slightly below
  (xi < xiL). Both are on the correct side. For rho > 1 the chain has Q = rho_0 tau^(2(k-1)) -> infinity (pure Y
  locally), so the approach is eventually from the left. At rho = 1 the statement is exact by symmetry: the Y side
  is the transpose of the P side, and P-side material lies in xi < S_xi(0) (L10 B2), so Y-side material lies in
  eta < etaT.
* The top-wall part is easy: with the seam graph f extended by f = etaT on [xiL, 1/2] (still 1-Lipschitz), the
  Lipschitz-cone argument of L11 topwall_beta3 proves "below f" and therefore Pi-Y for top-wall hexagons; it only
  needs the eps range of sec. 3.2.

## 4. Rates, x0, death, pinch

### 4.1 Exact formulas  [proved given sec. 1; `decouple_proof.py` Part 4]

| quantity | closed form | value |
|---|---|---|
| pillar corner | xiL = [(1+rho)/tau + tau(rho-1)]/4, etaT = [(1+rho)/tau - tau(rho-1)]/4 | |
| x0 = (xiL + etaT)/(1 + rho) | 1/(2 tau), every rho | 0.2915782 |
| (xiL - etaT)/(rho - 1) | tau/2 = 1/(4 x0) | 0.8574030 |
| width 1 - 2 xiL, rate | (1 + tau^2)/(2 tau) | 1.1489811 |
| height rho - 2 etaT, rate | 1 + (tau^2 - 1)/(2 tau) | 1.5658248 |
| side at rho = 1 | 1 - 1/tau | 0.4168436 |
| death xiL = 1/2 | rho* = (tau^2 + 2tau - 1)/(tau^2 + 1) | 1.3627941 |
| top at death | beta = (tau + 1)/(tau^2 + 1) - 1/2 | 0.1889392 |
| pillar length at death | rho* - 2 beta = 2(h - beta) | 0.9849157 |

These are L5's sec. 5b formulas, now derived from the construction (no ansatz). The death ratio equals the band's switch
ratio because at rho* the pillar amplitudes ARE the band amplitudes (identity in t, Part 4).

### 4.2 Against the data  [measured; `compare_L5.py`, `compare_L5.log`, `fresh_check.log`]

Closed form, no fitted parameter:
* 95 verified pillar corners (L5 corner*.json, W = 250..8000, rho in [1, 1.362]): max |XL - xiL W1|, |YT - etaT W1|
  = 1.62 cells; W >= 1000 likewise. Per-W sweeps (W = 300, 600, 1200, 2400, 4800; 6-12 rho values each): mean offsets
  between -0.8 and +0.15 cells, sd <= 0.44, slope vs rho <= 2.8 cells per unit rho (the sweeps span 0.36 in rho, so
  < 1 cell end to end).
* Rates at W = 4800 (from the corners, as L5): 1.15000 / 1.56659 vs 1.14898 / 1.56582. The difference is a 1-1.7 cell
  drift across the sweep, inside the cell-level scatter above.
* Squares W >= 1000 (n = 43): residual = s W1 + b_parity with s = +1.3e-5 +- 3.1e-5 (pull +0.40); b_even = -0.31,
  b_odd = -0.98 cells, rms 0.30. Equivalently x0 = 0.291591 +- 0.000031 vs 1/(2tau) = 0.2915782 (L5's number).
* Seam data (int S and S at c = -1, -2, -3, W = 2400 and 4800, 16 identities, rho in [1, 1.36]): all residuals within
  3.1 cells, typically 0.3-1.5, with S systematically ~1 cell low (a lattice offset, as in L3c's band fits).
* Two L5 corner entries (2400 x 2448 and 2400 x 2496, rho = 1.02, 1.04) were off by 220-290 cells. L5's own wall-law
  residual flags them (198 and 252 cells): failed centre-piece fits. Regenerated here (brute 300 x 306, then
  from-coarse 600 x 612, 1200 x 1224, 2400 x 2448, all verified): the centre component of 2s has XL = 726.5,
  YT = 686.5 vs 727.65, 686.50; it contains 2148 non-2 cells (a defect line crossing the pillar), which is what broke
  the fit. Not an anomaly of the pillar law.
* Pinch (L5 sec. 6, 10): at W = 2400 death and birth coincide at H = 3272; at W = 4800 death in (1.36242, 1.36284],
  birth >= 1.36326. Consistent with death = birth = rho* in the limit, which is now an identity of the construction.

## 5. The other aspect ratios

### 5.1 rho > rho*: band with a frozen cap  [proved, no new input]

Step A (Lean, `sum_formula`, `band_row_iff`): for H >= 2c(W) + 2, Ustar = B + v_inf(y) + v_inf(H + 1 - y) exactly,
with v_inf the half-strip solution, which does not depend on H. L9 NOTES 2.7 (uniform convergence n^-2 v_inf -> vbar
on [0, 1] x [0, 3/4]) and PROOF.md's Main Theorem (vbar = u* - b on the cap, supported in eta <= h) give, for every
fixed rho > rho*: H_n = ceil(rho n) - 1 >= 2c(W) + 2 for all large n (because c(W)/n -> h = rho*/2 < rho/2), hence

    u_rho(xi, eta) = b(xi) + vbar(xi, eta) + vbar(xi, rho - eta),   b = xi(xi - 1),

uniformly on cl Omega_rho (v_inf vanishes on rows > c(W), and both terms converge uniformly). So the band
construction is valid for every rho > rho*, with the same cap (frozen, rho-independent), and the trust base is exactly
PROOF.md's. At finite W the cap is frozen exactly (Lean) as soon as H >= 2c(W) + 2.

### 5.2 rho = rho*  [written, short; same trust base]

The function v = (cap) U (zero band) U (mirrored cap) on Omega_{rho*} is locally, away from eta = h, the band proof's
u* or its mirror. Near eta = h it is P_0 on both sides (P_0 is symmetric about eta = I_xi(0) = h; in the band proof
P_0 - b = (eta - h)^2/2). Theorem I's hypotheses P1-P5 are local, and the band proof verifies them on these pieces;
Lemma G's Step 0 holds with a band of height 0 (the cross-cut eta = h is the common boundary of the two P_0 patches).
So v is the viscosity solution on Omega_{rho*}. It equals u*_{rho*} of sec. 1.3. (Monotonicity also gives one side
for free: Ustar_{H+1} <= Ustar_H on G_H, because Ustar_H extended by 0 is admissible for G_{H+1}.)

### 5.3 rho < 1  [proved: exact symmetry]

The identity of the H x W grid is the transpose of that of W x H (the defining minimisation is symmetric). In the
continuum, with lengths in units of W1 and rho = H1/W1 < 1: u_rho(xi, eta) = rho^2 u_{1/rho}(eta/rho, xi/rho).
So for rho in (1/rho*, 1) the pillar is horizontal and for rho < 1/rho* the band is vertical. In units of the short
side and with r = long/short >= 1, every formula of sec. 4 holds with rho -> r: pillar short side 1 - 2 xiL(r), long
side r - 2 etaT(r).

### 5.4 The whole picture (r = long side / short side, lengths in units of the short side)

| r | centre | u* |
|---|---|---|
| r = 1 | square of 2s, side 1 - 1/tau = 0.41684 | pure symmetric corner mode (Y0 = 0), seam = diagonal |
| 1 < r < rho* | pillar (1 - 2xiL) x (r - 2 etaT), both linear in r | two modes, amplitudes (r+1)/(2tau), tau(r-1)/2 |
| r = rho* | pillar = segment of length 2(h - beta) | = band construction with band height 0 |
| r > rho* | full band of 2s between eta = h and r - h | frozen cap (amplitudes of the band), proved |

Special ratios inside (1, rho*): rho_m = (tau^m + 1)/(tau^m - 1), m >= 4 (sec. 3.1), where the Y-side gap tree has
degenerate (zero-area) gaps (odd m) or the S3 corner (even m). They change nothing in the rates.

## 6. Ledger: PROOF.md's Step D for 1 <= rho < rho*

For each row of PROOF.md sec. 4.2: does it transfer? "generic" = the statement and its proof do not use the amplitudes
(or use them homogeneously); "eps" = certified on the band's amplitude set only; "new" = no band counterpart.

| row | status for the pillar | reason / what is needed |
|---|---|---|
| D0 centre closure | **proved** (new algebra) | Part 3: I_xi(0) = rho/2, I_eta(0) = 1/2; Lean `IX0_eq`, `IY0_eq` are homogeneous in X0, Y0 |
| P1c, P1w, P4, P5, N0 | generic (written) | use only lam, mu, kappa = 1 - mu, Hessian bounds; Theorem 1 with Y0 >= 0 |
| P2a contacts | **proved for all amplitudes** | sec. 2.1 (new: the cross term) |
| P2g, P2s, P2w | generic (written + C1) | Thm 2, 5, 6 are for general dX, dY |
| P2x axes | **proved** (new) | sec. 1.2: C^1 across xi = 1/2 and eta = rho/2 |
| P3 Hessians | generic + Q0 = I on dGamma | sec. 1.2 (C1(a), m(0) = 0) |
| P6 (band) | replaced | no band; the observable is the pillar Pi, given by sec. 4.1 |
| FI-W walls | generic (Lean) | normalised by (w_a, Dw), depends on r only |
| FI-P | generic (cert) | Minkowski sum of the X and Y mode containers, any dX, dY >= 0 |
| FI-Y closed | generic (cert, whole (s, q) square) | yside_hex_proof Lemma Y on all bands |
| FI-Y strict fans | **eps / missing** | ystrict_proof: only Q in {rho_0 tau^2j} of the band; needs all Q, with heptagons on every band boundary |
| FII-Y (S1-S4) | **missing** | real set is now continuous; S1 fails at Q = 1 (rho_m, m odd); S3 corner at rho_m, m even |
| FII-S3 | **missing** at even m | the corner Q = tau^(+-5) is real at rho_m, m even: next-order expansion needed |
| FII-U | generic (cert) | 1D in q on (0, q_0]; pillar q_0(rho) <= band q_0 |
| FII-X | **eps** | crosscontacts: eps in {1} U (0, tau^-2]; add (tau^-2, 1) |
| S-W, G-B1 | generic | B1 is amplitude-free; touches v_0 = rho/2, w_0 = 1/2 |
| S-P, G-B2 | **checked** [num], easy | eta(z^P_{-1,0}) linear in rho, 0.380..0.502 < rho/2; FI-P part generic |
| S-Y | (iv), (iii) **cert** for the pillar (sec. 7b); **new** part open | the connectivity/component argument is generic; Pi-Y for seam-Y near S(0) open (sec. 3.3) |
| G-E | E1 generic, E2/E3 new [num] | E3': seam in (0, xiL) x (0, rho/2): S_eta <= X0/2 = (rho+1)/(4 tau) < rho/2 |
| G-B4 | generic | Lam_Y > 0 on unit intervals: Q = rho_0 tau^-2k < 1 since rho_0 <= 0.7742 |
| G-aP, G-b3T | **cert** for the pillar (sec. 7b) | eps in [0, 1]; beta3 top with f extended by etaT also gives the top-wall part of Pi-Y |
| G-aY | **cert on eps in [0, 9/16] only** (sec. 7b) | rest of the fan-separation run not finished; the cell around eps = 1/tau (c_b = B, heptagon) needs a split |
| G-b3L | generic (cert) | affine in eps on [0, 1] (L10 12.1) |
| G-gY | generic (cert) | cone nesting on [0, q_0] |
| G Lemma G | **rewrite Steps 0-1** | cross-cut = seam + pillar boundary instead of eta = h; uses Pi-Y |
| L Lam_Y != 0 | **false at rho_m, m odd** | needs the degenerate-gap case in Lemma T / F (three patches meet at a point) |
| H, T, F, Fa, R | generic, except F at Lam_Y = 0 | |
| Steps A-C | A, B generic (any rho) | C (cap) is not used in the pillar regime |

## 7. What would make the square regime a theorem like the switch

In order of effort (my estimate):
1. **Unit-interval certificates over eps in [0, 1]** (alpha_Y, alpha_P, crosscontacts, yside2_parts, topwall_beta3 with
   f extended by etaT): add one 1D Bernstein case per relation; the band scripts already treat eps symbolically.
2. **Lemma G Steps 0-1 for the pillar** (written): the cross-cut is the seam from the corner to S(0) followed by the
   pillar boundary; C_Y is bounded by the top wall, the axis segment [(1/2, 0), (1/2, etaT)], the pillar top edge and
   the seam; C_P by the seam, the pillar left edge, the axis segment eta = rho/2 and the left wall. Inputs: E3', B2',
   Pi-Y, (2) for both sides.
3. **Pi-Y certificate**: containers of [-1, 0] against the pillar quadrant, plus an r -> 0 expansion along the chain
   [-1/k, 0] (the L10 12.2/12.4 technique at b = 0, uniform in rho); at rho = 1 the symmetry argument of sec. 3.3.
4. **Strict Y-side certificates on the whole (s, Q) square** (ystrict_proof): all 16 band boundaries become real and
   need the heptagon treatment that the band needed on j = -3, -2, -1; exclude neighbourhoods of Q = 1 and of the S3
   corners and treat those separately.
5. **Degenerate gaps (rho_m, m odd)**: replace S1 at Lam_Y = 0 nodes by "the three contacts coincide and no other
   contact equals them"; extend Lemma T / F to a zero-area gap (three patches meeting at a point).
6. **S3 corners (rho_m, m even)**: next-order term of L10 12.2's expansion at q = q*.
Alternative to 4-6 for a weaker but cleaner statement: prove the identification for rho outside small neighbourhoods
of the rho_m, then use monotonicity of Ustar in H (sec. 5.2) and continuity of the rates to fill in. This gives the
rates for all rho but u = u*_rho only off the exceptional set.

## 7b. Certificates extended to the pillar range (this line)  [cert; `certs/`]

The band certificates of the unit interval [-1, 0] were run at eps = 1 only. Copies with the eps range changed to
[0, 1] (the pillar's level k = 0; levels k >= 1 have eps <= tau^-2 and are covered by L11's runs as they stand). Same
engine (`lines/L11/certify.py`: exact reduction mod the cubic, 1D Bernstein, arb), imported read-only.
* `certs/topwall_beta3_eps.py` (G-b3T and the top-wall part of Pi-Y): every top-wall hexagon of [-1, 0] lies strictly
  below the seam graph extended by f = etaT on [xiL, 1/2]. The band's single-cone test fails for e in [0, 1/2]
  (9 of 16 roof pieces); with the flat cone of S(0) (eta < etaT and eta < etaT - (xiL - xi), a valid lower bound of
  the extended f) and adaptive splitting of [0, 1]: **all 16 roof pieces certified** (`topwall_beta3_eps.log`).
* `certs/alphaP_pillar.py` (G-aP; also the P-side half of Pi-P): (A), (B), (C) for m = -1 on all of e in [0, 1]:
  **all certified** (`alphaP_pillar.log`). (B) says every P-container vertex has eta <= v_0 = rho/2.
* `certs/yside2_pillar.py` (S-Y parts (iv), (iii)): Y container of [-1, 0] in eta > 0, xi > 0, xi < axis (S(0) on or
  left of the axis); root contact z^Y_{-1,0} strictly below the extended seam graph (flat cone on [0, 1/2], seam-point
  cones on [1/2, 1]): **all certified** (`yside2_pillar.log`).
* `certs/alpha_pillar.py` (G-aY): (A1), (A2), (B) certified on [0, 1]; the separating line (C) through the shared
  contact holds for e in [0, 9/16] and no line through z separates the vertex sets beyond e ~ 0.6 [num], so for
  e in [9/16, 1] the band's fan-piece separation (D) is done per e-cell of width 1/16 (split once more where no fan
  centre works on a whole cell). **Result: incomplete.** Certified: (A1), (A2), (B) on [0, 1]; (C) on [0, 9/16]; on
  [9/16, 37/64] a valid fan (centre B) and 3 of its 6 pieces separated; then the run was stopped (about 3 min per piece
  with this naive candidate search, so roughly 3 h for the rest). The cells [37/64, 1] are not certified. A faster
  implementation (precomputed candidate lines per piece, as L11 does at e = 1) should finish it; the cell containing
  e = 1/tau needs the heptagon split described next.
* Found on the way: at **e = 1/tau exactly** (exact identity mod the cubic; x = x*/tau, rho_0 = rho_0(band)/tau,
  **rho = 1.196693**) the root Y container of [-1, 0] has c_b = B (c_b at height S_eta(b)): one of L11's 15 container
  band boundaries becomes real. The octagon is a heptagon there and the reflex vertex moves from B to c_b; no single
  fan centre is valid on a cell containing 1/tau. This is the same situation L11 met on the band's real curves
  j = -3, -2, -1 and solved with heptagon pieces; in the pillar regime it happens at a continuum of nodes (every node
  whose (s, Q) crosses a band boundary), which is why item 4 of sec. 7 is the largest.
* `certs/crosscontacts_P_pillar.py` (FII-X, P half: left wall vs seam-P) on e in [0, 1]: **all certified**.
Not attempted here: the Y half of crosscontacts at m = -1, and everything 2D (sec. 7 items 3-6).

## 9. rho = 1 (square boards) as the first theorem; Kaiser's question

### 9.1 What is different at rho = 1  [proved: exact symmetry of the construction]

Y0 = 0, so Y(c) = 0 at every Farey point (the mediant rule is linear and homogeneous in Y), I_Y = I_Y2 = 0,
S_xi = S_eta = X/2, I_xi = I_eta. From the piece formulas (l10core / l17core), Y_c(xi, eta) = P_c(eta, xi) for every c,
and the top-wall family is the transpose of the left-wall family (seeds Y_n = P_n transposed). The seam is the diagonal
segment from (0, 0) to S(0) = (1/(2tau), 1/(2tau)). So **u*_1 is symmetric under xi <-> eta, and the whole Y side is the
mirror image of the P side.** Consequences:
* Q = 0 at every node: Lam_Y = Lam_P > 0, no special ratio, no S3 corner, no Pi-Y problem (Pi-Y is the mirror of the
  P-side strip bound xi < S_xi(0), L10 B2).
* Every Y-side certificate (FI-Y strict fans, FII-Y S1-S4, FII-S3, FII-U, Y half of FII-X, alpha_Y, S-Y, beta3 top,
  gamma_Y) is replaced by its P-side or left-wall counterpart.

### 9.2 Ledger at rho = 1

| input | status at rho = 1 |
|---|---|
| construction, centre, contacts, walls, axes (D0, P2a, P2x) | proved (secs. 1-2; sympy) |
| P1c, P1w, P2g, P2s, P2w, P3, P4, P5, N0 | written, generic (band text applies; seam is a 1-Lipschitz graph, here a segment) |
| Q0 = I on dGamma_3 | C1(a), as the band Hessian diag(2, 0) |
| FI-W walls | Lean (amplitude-free) |
| FI-P, S-P | cert (Minkowski containers, any dX, dY >= 0; dY = 0 included) |
| FII-PW (II') | written, generic |
| FII-X, P half | cert: L11 case 2 covers e = 0, and `certs/crosscontacts_P_pillar.py` covers e in [0, 1] |
| alpha_P | cert: L11 case 2 at e = 0; `certs/alphaP_pillar.py` on [0, 1] |
| beta3 left | cert (affine in eps on [0, 1]) |
| B2' (P material in eta < rho/2 = 1/2) | exact: eta(z^P_{-1,0}) = 0.380 at rho = 1 (two-mode form, Y = 0), < 1/2 |
| Lam_Y != 0, all Y-side rows | not needed (transpose of the P side) |
| Lemma T, F, R | written, generic (P side only) |
| Lemma G | **to write**: Q = [0,1/2]^2 is cut by the diagonal seam into two mirror halves; in the lower half the cross-cuts are those of the band proof's P side, with P_0 bounded by the pillar edge xi = xiL and the axis eta = 1/2 instead of eta = h |
| Steps A-B | Step B (convergence) holds for every rho; Step A not needed |

So the continuum statement at rho = 1, **u_1 = u*_1 (hence: the limit Hessian is I exactly on the central square of
side 1 - 1/tau and on no larger set)**, needs only the written Lemma G variant above on top of PROOF.md's trust base.
No new certificate. This is the cheapest theorem in the pillar regime by far.

### 9.3 From the continuum to the discrete central square (Kaiser's L_m)  [open; the real remaining step]

Kaiser (arXiv 2612.11003, via docs/library/SWEEP.md) proves a lower bound on the central square of 2s of even squares
and asks for lim L_m/2m. Our value is **1 - 1/tau = 0.4168436** (side in units of W + 1 = 2m + 1, so the same limit per
2m). Kaiser's definitions (quoted by the orchestrator): grid Q_m = {-m, ..., m-1}^2 with wired boundary (= our W = H = 2m,
sink outside); L_m = side length of the largest CONCENTRIC square on which e_m is constant 2; Thm 1.1: there are c in
(0, 1) and m_0 with e_m = 2 on Q_floor(cm) for m >= m_0, so liminf L_m/(2m) >= c, with c not explicit. No upper bound,
no numerics. Our value: **lim L_m/(2m) = 1 - 1/tau = 0.4168436** (conditional: u_1 = u*_1 plus sec. 9.3 (a), (b)).
It is consistent with his theorem (any c < 0.4168 is compatible; he gives no number to compare).
Direct measurement of L_m (`kaiser_Lm.py`, `kaiser_Lm.log`, fresh verified identities): L = 126, 250, 500, 1002 at
2m = 300, 600, 1200, 2400 vs (2m + 1)(1 - 1/tau) = 125.47, 250.52, 500.63, 1000.84 (within 1.2 cells); at 2400 x 2400
L equals L5's pillar side W1 - 2 XL = 1002 although the 2-component around it is larger (1008 x 1008 with 12028
non-2 cells: defect lines cross it outside the pillar). L5's squares: 2002 at 4800 (0.41708). Odd sides: at W = 301
the centre cell is not 2 (the centre defect cross; L5 saw odd W with integer XL, about 0.7 cell lower), so Kaiser's
concentric L is 0 there, while the pillar (the 2-square minus the cross) still has side ~ (W + 1)(1 - 1/tau): the
limit statement for odd sides has to be about the pillar, not about a concentric all-2 square.
Caveat: u_1 = u*_1 does NOT by itself give L_m/2m -> 1 - 1/tau. Uniform convergence of W^-2 U to u says nothing
cell by cell, and a region whose limit Hessian is I could in principle carry a pattern of 1s and 3s with mean 2. One
needs the analogue of Step C for the pillar: (a) a lower bound: e = 2 on every cell at distance >= o(W) inside
W * Pi (an interior regularity / "pattern rigidity" statement for the Hessian-I patch; the band case got this for free
from Lean Step A's exact row structure, which has no square analogue); (b) an upper bound: some cell with e != 2 within
o(W) of each pillar edge (from u != q_0 just outside Pi, by a barrier argument like Lemma 3.1 of L9). (b) looks routine;
(a) is genuinely new and is where a rigorous answer to Kaiser's question would need work. Possible routes: the
quadratic-growth rigidity of integer superharmonic patterns (Pegden-Smart style), or a direct comparison of U with
the explicit integer pattern W1^2 q_0 + (x(x-1) + y(y-1))/2-type witness on the pillar with boundary control.

## 10. Files

* `l17core.py`: the construction with free amplitudes (float64).
* `decouple_proof.py` / `.log`: sympy proofs of secs. 1.2, 2.1, 2.2, 4.1, and rho_0(rho).
* `construct_check.py` / `.log`: numerical checks of secs. 2.4, 3.1, 3.3.
* `compare_L5.py` / `.log`: the construction against L5's verified-identity data.
* `fresh_check.py` / `.log`: pillar box on freshly generated identities (300 x 306 .. 2400 x 2448; files not committed).
* `kaiser_Lm.py` / `.log`: Kaiser's L_m on fresh verified squares (300, 301, 600, 1200, 2400; files not committed).
* `certs/`: pillar-range copies of five L11 certificates (top-wall beta3, alpha_P, alpha_Y, yside2 parts, crosscontacts P half), with logs (sec. 7b).
