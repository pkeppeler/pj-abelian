# The switch ratio of the sandpile identity: integrated proof, with every dependency named

L9, first complete pass (2026-12-12). Each step states: what is used, where it is proved, what is cited, and its status.
Tags: **[Lean]** machine-checked (L8, `lake build` green, only the standard axioms; L10 Thm 4-6 rows: L8 6e55bd5 +
38bd897, CI runs 49011007620 and 49011624403, merged a377f0b, 248 theorems); **[proved]** written proof with
every inequality, reviewed; **[cited]** a published statement we use verbatim (named); **[num]** numerical only;
**[OPEN]** not proved. Section 6 lists every open input. Nothing else is assumed.

---------------------------------------------------------------------------------------------------------------------

## 0. Statement

Grid G = {1..W} x {1..H}, sink = everything outside, e = the identity of the sandpile group of G. Let
tau = the real root of 2t^3 - t^2 - 3t - 2 (tau = 1.7148059167...), and

    h := (tau^2 + 2 tau - 1) / (2 (1 + tau^2)) = 0.6813970699...,      2h = 1.3627941...

**Main Theorem (conditional on the open inputs of sec. 6 -- (G2c-side), (alpha_Y),
(alpha_P), (beta3), (gamma_Y) assigned to L11; Lemma G is proved from these (L10 sec. 11) -- and the cited results C1-C3).** Let
H_switch(W) := min{H : e on the W x H grid has a full row of 2s lying in the band} (definition in sec. 1). Then

    H_switch(W) / W  ->  2h = (tau^2 + 2tau - 1)/(tau^2 + 1)      and      cap_rows(W) / W -> h      (W -> inf).

The chain is:
* A (discrete, exact, Lean): H_switch(W) = 2c(W) + 3, where c(W) is the cap of a half-strip problem.
* B (T1): rescaled potentials converge to the viscosity solution u.
* C (T3): c(W)/W -> h_inf := top of supp(u - b).
* D (identification): u = u* (L10's construction), and top of supp(u* - b) = h.

Algebra (h = closed form, 2h in (1.3627941, 1.3627942)): [Lean] L8 `Algebra.lean`: `tau_existsUnique`, `ratio_cubic`
(root of 13x^3 + 23x^2 - 21x - 47), `ratio_mem`, `ratio_eq_two_h`, `h_sq_add_beta_sq`.

---------------------------------------------------------------------------------------------------------------------

## 1. Step A: the switch is exactly 2c(W) + 3  [Lean, hypothesis-free]

**Definitions** (L8 `Grid.lean`): `Ustar W H` = the least integer U with U = 0 off G and Lap U <= 3 on G
(`exists_least`, `Ustar_isLeast`); B(x) = x(x - W - 1); `capC W` = c(W) = last nonzero row of v_inf, the least
integer v >= 0 on the half-strip {1..W} x {1, 2, ...} with Lap v <= 1, data x(W+1-x) on row 0 and 0 on the sides
(`Switch.lean`: `vinf_mem`, `vinf_le`, `cap_spec`).

**e = Lap Ustar is the identity** [Lean, `Burning.lean`, `sandpile_identity`]: e is stable (0 <= e <= 3), equivalent to 0
(`e_equiv_zero`: e = redLap Ustar over Z), passes Dhar's burning test (`identity_burns`), and is the unique stable
configuration of the form Lap V (V integer, 0 off G) that passes it.
* The burning test is the textbook one [Lean, L8 206e5e5]: `least_action` (every stabilisation has
  the same odometer) and `burns_iff_odometer_one` (for stable s: `Burns s` iff stabilising s + beta topples every site
  exactly once). The link to Markov-chain recurrence (Dhar 1990) is the standard definition of the identity and is
  not needed beyond this characterisation. (Former citation C4, now closed.)

**Le Borgne-Rossin** Ustar >= B [Lean, `Identity.lean`, `Ustar_ge_B`; written proof L9 NOTES 1.1].

**T4** [Lean, `Switch.lean` + `Burning.lean`; written proof L9 NOTES 1.2-1.4]:
* `switch_iff` (W, H >= 1): some row has Ustar = B iff H >= 2c + 2.
* `sum_formula` (H >= 2c + 2): Ustar = B + v_inf(y) + v_inf(H + 1 - y).
* `band_row_iff`: the rows with Ustar = B are exactly c + 1 .. H - c.
* `e_values`: e = 2 on rows c + 2 .. H - c - 1; row c + 1 has e = 2 + v_inf(x, c) in {2, 3}, with a 3.
* **`band_of_twos_iff`** (W, H >= 1): a row y with Ustar(., y) = B and e(., y) = 2 exists iff H >= 2c(W) + 3.
* `cap_lt_sqrt2`: c(W) < (W + 1)/sqrt2 + 1.

So H_switch(W) = 2c(W) + 3 exactly, the band appears monotonically in H, cap_rows = c + 1 for H >= 2c + 3, and
**switch ratio = 2 lim c(W)/W whenever the limit exists.** Numerical cross-checks: L9 NOTES 1.5, orchestrator's
independent code (`analysis/check_t4_switch.py`).

---------------------------------------------------------------------------------------------------------------------

## 2. Step B: convergence (T1)  [proved, modulo C2]

**Statement used** (L9 NOTES 2.6, Theorem T1). Omega = (0,1) x (0, rho), n = W + 1, H_n = ceil(rho n) - 1,
u_n(zeta) = n^-2 Ustar(round(n zeta)). Then u_n -> u uniformly on cl Omega, where u in C(cl Omega) is the unique viscosity
solution of D^2 u in dGamma_3 in Omega, u = 0 on dOmega. (Gamma_3 = {A : some w: Z^2 -> Z, Lap w <= 3,
w >= x.Ax/2 - o(|x|^2)}. Supersolution: phi touching from below has D^2 phi in cl Gamma_3. Subsolution: from above,
D^2 phi not in int Gamma_3.)

Proof components (all in L9 NOTES sec. 2):
* 2.1 (G1) downward closed; (G2) cl Gamma_3 - eps I inside int Gamma_3. [proved]
* 2.2 barriers max(2x(x - n), 2y(y - H - 1)) <= Ustar <= 0. [proved; Lean `phi_le` for the x part, same proof for y]
* 2.3 Lemma L: local integer witnesses on growing balls give a global witness (compactness through integrality). [proved]
* 2.4 u_* is a supersolution; 2.5 u^* is a subsolution (competitor min(U, witness + round(slope)); slope mismatch O(n)
  against an O(n^2) gain). [proved]
* 2.6 comparison for usc sub / lsc super with sub <= super on dOmega: strict-supersolution perturbation, doubling of
  variables. [proved, using C2]

**Cited (C2):** Crandall-Ishii-Lions, *User's guide to viscosity solutions*, Bull. AMS 27 (1992): Lemma 3.1
(penalisation: maximisers of the doubled function converge to maximisers, and |z - z'|^2/a -> 0) and Theorem 3.2
(theorem of sums: X <= Y with (p, X) in the closed superjet of ubar, (p, Y) in the closed subjet of u). Also the
textbook equivalence between test-function and semijet definitions (CIL sec. 2).

**Review:** independent referee subagent (no fatal error; the fixable gaps it found are fixed); the orchestrator read
2.1-2.7 line by line.

**Half-strip version** (L9 NOTES 2.7) [proved]: with rho = 3/2 and n >= 35, v_inf(x, y) = Ustar(x, y) - B(x) on rows
y <= H_n - c (Step A, `sum_formula`, `cap_lt_sqrt2`), so n^-2 v_inf -> vbar := u - xi(xi - 1) uniformly on
[0,1] x [0, 3/4].

---------------------------------------------------------------------------------------------------------------------

## 3. Step C: cap convergence (T3)  [proved, given Step B]

**Statement used** (L9 NOTES 3.0-3.2). c(W)/W -> h_inf := sup{eta : vbar(., eta) not identically 0} (rho = 3/2).
* Lemma 3.1 (barrier below any row) [proved]: if M = max_x v_inf(x, y0) and k(k+1)/2 >= M, then v_inf = 0 on rows
  >= y0 + k. (Min of v_inf with the LB-R parabola tri(y0 + k - y), then leastness.)
* liminf from uniform convergence at one positive point; limsup from Lemma 3.1 with M = o(n^2). [proved]
* Combined with Step A: **H_switch(W)/W -> 2 h_inf** and cap_rows/W -> h_inf. [proved given Step B]
* Measured: Lemma 3.1 is sharp to one row at W = 50..600 (L9 NOTES 3.3).

Also, u >= b (from Ustar >= B), so h_inf = top(u) := sup{eta <= 3/4 : u(., eta) > b somewhere}. (L9 NOTES 4.6)

---------------------------------------------------------------------------------------------------------------------

## 4. Step D: identification u = u*, and top(u* - b) = h

### 4.1 The criterion: Theorem I  [proved, modulo C1-C3]

**Statement used** (L9 NOTES 4.0). u* on the closed quadrant Q = [0, 1/2] x [0, 3/4], reflected to cl Omega, with a
decomposition Q cap Omega = (union of disjoint open D_j) union N', u* = F_j on D_j, satisfying P1-P6:
* P1 continuity on cl Omega with value 0 on dOmega. Either form: (P1a) sup |Du*| < inf plus u* -> 0 on a dense subset
  of the walls; or (P1b) the barrier sandwich.
* P2 u* in C^1(Q cap Omega), Du* continuous up to the axes. P2-axis: d_xi u* = 0 on xi = 1/2.
* P3 every Hessian on dGamma_3, with a named certificate, or D_j is an LPS-filled gap region.
* P4 Hessians bounded on compacts of Omega.
* P5 N' cap K contained in countably many rectifiable curves, for every compact K.
* P6 u* = b on h <= eta <= 3/4, and u* > b at points arbitrarily close to eta = h from above.

Then u* = u (Step B's limit), hence h_inf = h, and the Main Theorem follows.

Proof chain (L9 NOTES 4.0):
1. P5 + Eilenberg's inequality (Federer 2.10.25) [cited, standard]: a.e. line meets N' cap K countably.
2. Lemma R (L9 NOTES 4.3) [proved]: with P2, P4 this gives Du* locally Lipschitz.
3. Lemma S (4.13) [proved]: the reflections keep C^{1,1}. Witnesses w(x, y) -> w(-x, y) keep Hessians on dGamma_3. [proved]
4. P3: D^2 u* in dGamma_3 a.e.
5. Theorem V (4.1): C^{1,1}_loc + Hessian in dGamma_3 a.e. + continuity with zero boundary values => viscosity solution.
   Interior part [cited C1(c), LPS Prop. 2.8; also proved in NOTES via Jensen's lemma, CIL Lemma A.3].
6. Uniqueness: Step B.
7. P6 gives top(u* - b) = h.

### 4.2 Verification of P1-P6 for L10's construction

Construction: L10 NOTES secs. 1-3 and 6. Seam S(c) from the mediant rule with constant tau; Ford families P_c, Y_c;
wall families; LPS fills of acute gaps; P0, Y0; band. The parameter h of the construction equals the closed form
(centre closure: [Lean] `centre_closure`, `switch_ratio_of_seam`; L10 sec. 1.1 seeds X0, Y0).
Hypotheses of `centre_closure` for the construction (referee 2, issue 6) [proved, two lines]: by L10 2.0 the moments are
exact. On a unit interval (k_a = k_b = 1, r = 1) the mean of X is X(a) + (tau/(tau+1)) dX, and that of Y is
Y(a) + (1/(1+tau)) dY. With X(-n) = lam^n X0 and Y(-n) = mu^n Y0, summing the geometric series gives
    I_X(0) = X0 (lam/(1 - lam) + tau/(tau + 1)),   I_Y(0) = Y0 (mu/(1 - mu) + 1/(1 + tau)).
* I_X(0) = tau X0 iff lam/(1 - lam) = tau^2/(tau + 1) iff lam (tau^2 + tau + 1) = tau^2, i.e. lam K = tau^2.
* tau I_Y(0) = Y0 iff mu/(1 - mu) = 1/(tau(tau + 1)) iff mu (tau^2 + tau + 1) = 1, i.e. mu K = 1.
Both hold since mu = 1/K and lam = tau^2 mu (L10 1.1). mu K = 1 is [Lean] `mu_mul`. lam K = tau^2 is a polynomial identity
mod the cubic for Lean's lam = (6 tau^2 - 7 tau - 2)/7, but not yet a named theorem. Numerically both
ratios are 1 to 2e-16. (L8 asked to formalise these two lines.)

| P | what is needed | status | where |
|---|---|---|---|
| P1 corners | sup \|Du*\| bounded near the corners | [proved given Lemma G], route of sec. 4.5 (outer localisation, integrate along rays, Lemma B1). Alternative route via Prop. K + Prop. C is also conditional on the tiling | sec. 4.5; L9 NOTES 4.12; L10 6.5 |
| P1 walls | u* -> 0 on a dense set of wall points; Hessians bounded up to the walls | [proved given Lemma G] (density of touches [proved]; that the wall regions are where the construction says needs the global tiling) | L10 6.6 (touches dense, each touching piece has min 0); L10 6.5 (C1) |
| P2 Farey contacts | gap = 0 at every contact | [proved] | L10 4.2 item 2a (L7 Lemma 4, exact moments; wall Thm 3) |
| P2 acute gaps | C^1 across the fill, matching the outer pieces | [proved, sec. 4.4] from C1(e) + LPS Lemma 7.5 / Obs. 2.6 / (7.6)-(7.7) + C^1 matching at non-collinear contacts (L10 2a) | sec. 4.4; LPS Thm 7.2 |
| P2 seam | Du* extends continuously to the seam | [proved given (G2c-side), C1(d)] | L10 2.4 with the hexagon version of (G3) (L10 NOTES 8-9, Thm 5: diam Z = diam of contact triangle up to the outer triangles; contact angles exactly 90 deg [Lean: `Hexagon.lean` `right_angles`], so apex height <= (3/8) edge [not in Lean: the disc bound on Z is not formalised]) |
| P2 walls, u* -> 0 at walls | C^1 up to the walls | [proved given (G2c-side), C1(d)] | L10 3.2, hexagon version (L10 8-9) |
| P2-axis, eta = h | symmetric axis pieces; P0 - b = (eta - h)^2/2 | [proved] | L10 4.2 item 2e; L9 NOTES 4.13 |
| P3 Ford / wall pieces | Hessian = centre of a band-packing circle (Ford circles tangent to x = 0, -2, 2) | [proved] that they are such centres (radius 1/k^2, tangent at 2p/k, Farey denominators); on dGamma_3 by [cited C1(a)] | L9 NOTES 4.11; L6 7(a) (1e-9 check) |
| P3 integer pieces, band | elementary | [proved] (integer witnesses with a + b = 3; tr <= 3 lemma; diag(2,0) via T1 + T4) | L9 NOTES 4.6, 4.9, 4.5 (1a) |
| P3 gasket pieces | Hessians on dGamma inside fills | [cited C1(e)]: D^2 u = m(C), C in B, on each T_C; on dGamma by C1(a) | LPS Thm 7.2 |
| P4 | piece entries <= \|c\| + 3, and a compact K avoids levels below -N_K | entries [proved]; the localisation (level-n regions within O(lam^n) of the corner) [proved given Lemma G] | L10 4.2 item 4 |
| P5 | seam is a 1-Lipschitz graph; fill arcs are convex Apollonian curves; walls are segments | seam [proved] (L10 Thm 1); arcs [cited C1(b)]; that N' consists of exactly these is (G4) = Lemma T given (G2c-side) | L10 6.4 |
| \|N'\| = 0 | unfilled area -> 0 | [proved given (G2c-side)] + LPS full measure inside fills [cited C1(f)] | L10 2.4, 3.2 with hexagon areas (L10 8, `hexagon_area.py`) |
| P6 | band below h, P0 above | [proved] by construction | L10 4.2 item 8 |

### 4.3 The LPS statements we actually use, and the Cor. 1.4 question

Our route uses LPS's **construction** of fills, not Cor. 1.4.
* Cor. 1.4 ("if u_inf is quadratic on three regions U1, U2, U3 with pairwise tangent Hessians in P, meeting pairwise at
  single points of an acute triangle, then u_inf is piecewise quadratic in R ...") is a structure statement about a
  solution that is already known on U1, U2, U3. Theorem I needs only that our u* is C^{1,1} with Hessians on dGamma_3
  a.e. That comes from the fill theorem: given the three outer quadratics with pairwise tangent Hessians in the band
  packing, C^1-matched at the three contacts of an acute triangle, there is a piecewise-quadratic C^{1,1} function on
  the gap region Z (the convex hexagon of contacts and tangent apexes, right angles at the contacts) that matches the
  outer pieces to first order on dZ, with Hessians on the packing (Def. 5.7, Thm 7.1, Thm 7.2, Sec. 7.2 full measure).
  (That the fill matches OUR outer pieces is not literally Thm 7.2; it is sec. 4.4.)
* L10's Prop. K cited "fill uniqueness (LPS Thm 6.3 / Cor. 1.4)" for covariance. That is not needed: define the fill of
  the image gap as the image of the fill. R is a dilation composed with c -> c - 1, which maps the band packing to itself
  and preserves C^1 contact, so the image is a valid fill. (Agreed by the orchestrator 18:24Z and passed to L10.)

Checking the hypotheses of Cor. 1.4 (and of Thm 7.1/7.2) for our seam-side and wall-side acute gaps, as requested:
* Hessians in P, pairwise tangent: P_a, P_m, P_b (resp. Y, wall families) for a Farey triple are Ford circles of
  Farey-neighbour pairs, hence pairwise tangent. [proved: standard Ford-circle tangency, |p q' - p' q| = 1]
* C^1 matching at the three contacts: [proved] (gap = 0, L10 2a).
* Contact triangle acute: [proved] for every Farey triple (L10 Thm 2: universal shape c Lam T(r), angles 53-67 deg;
  Thm 3(c) for walls).
* U_i connected open sets whose closures meet pairwise in single points (the contacts) and which bound the convex gap
  region Z: **only through (G4)**. Our patches are defined as the regions between consecutive fill arcs and seam or
  wall points. That they are connected, that their closures meet only at contacts, and that each U_i contains the LPS
  outer region next to Z (the degenerate Apollonian triangle between its arc and the two end tangents, Sec. 7.1) are
  the tiling statement (G4). They are not implied by the local data; L10 Lemma T (NOTES 9.2) derives them from
  (G2c-side) + LPS (A).
* Region: the fill lives in the hexagon Z, not in the contact triangle (orchestrator's correction, confirmed by the referee: LPS
  contradict "gap inside its contact triangle", since the child vertices lie beyond it; LPS Def. 5.7, Thm 7.1,
  Sec. 7.2). L10 6.2 [num]: hexagons convex and pairwise disjoint to depth 12; orchestrator's
  `analysis/check_lps_hexagons.py`: the chord rule holds exactly with L10's contacts, hexagons disjoint to depth 8.

------------------------------------------------------------------------------------------------------### 4.4 Matching LPS's fill to our outer pieces (the step the referee found missing)  [proved, given C1]

Setting: an acute gap of our construction is bounded by three outer quadratics phi_a, phi_m, phi_b with Ford-triple
Hessians (pairwise tangent circles of B), C^1-matched at the three contacts z_am, z_mb, z_ab. These are
non-collinear: the contact triangle is c Lam T(r), nondegenerate by L10 Thm 2, Thm 3, and Lam_Y != 0 (L10 Thm 4).
LPS Thm 7.2 provides a fill u_LPS on its own hexagon S, matching its own outer pieces u_0 of (7.1). We need a fill
matching ours.
* (i) **The contact triangle is forced (up to translation and real scaling, point reflection included).** By LPS Lemma 7.5
  / Obs. 2.6, three quadratics C^1-matched at three non-collinear points p_1, p_2, p_3 have
  D^2 phi_i = B^- + alpha_i q_i-perp (x) q_i-perp, with q_i = p_j - p_k and B^- corresponding to a Soddy circle of the
  three Hessian circles. For a Ford triple the two Soddy "circles" are the inner circle G and the common tangent line.
  The line root corresponds to a collinear configuration, excluded here. So B^- = G, and each edge p_j p_k is parallel to
  l^{1/2}(c_G - c_i): this is LPS's chord rule, so our triangle is LPS's vertex triangle up to translation and real
  scaling. Independent direct proof: **L10 Theorem 6** (NOTES sec. 10, b0735cc) [proved; **Lean**: `SandpileL8/Hexagon2.lean` `chord_rule_P`, `chord_rule_Y`;
  walls via `wall_tangentDir`]. The inner Soddy circle is
  rational, and each edge of T(r) is exactly parallel to its half-angle line, for every Farey triple (P, Y, wall).
  Either route suffices. Cross-checks: referee `roots2.py` (exactly two shapes, LPS's and the collinear one),
  `chord.py`. This replaces L10 6.1's numerical chord-rule check as an input.
* (ii) **Uniqueness of the outer data.** Given the vertices and the three Hessians, C^1-matched quadratics are unique
  up to one common affine function (LPS (7.6)-(7.7)). So our (phi_a, phi_m, phi_b) = (u_0 pieces) + A for an affine A,
  after the similarity of (i). Real scaling by s (including s < 0) maps C^{1,1} fills to C^{1,1} fills with the same
  Hessians (D^2[s^2 u(x/s)] = D^2 u).
* (iii) Hence u_LPS + A (transported by the similarity) is a C^{1,1} fill of our gap with Hessians m(C), C in B, matching
  our outer pieces to first order on the boundary of R. That is P2 across acute gaps, and P3 for gasket pieces.

### 4.5 Corners: the localisation route (referee 2, issue 2)  [proved given Lemma G]

Route of L9 NOTES 4.12 (Lemma B1), written out:
1. **Outer localisation** [given Lemma G]: the pieces of level n (Hessian label c in [-n-1, -n]) and their fills lie
   within C0 lam^n of the corner (L10 4.2 item 4 and 6.5: level-n data scale by lam^n and mu^n <= lam^n). So a point x
   at distance r from the corner lies only in pieces with |c| <= N(r) := ln(C0/r)/ln(1/lam) + 1. Piece Hessian entries
   are <= |c| + 3 (L10 4.2 item 4), so **|D^2 u*(x)| <= C(1 + ln(1/r)) a.e.**
2. **Integrate along rays.** Du* is locally Lipschitz in Omega (Lemma R, given the decomposition). Fix x1 at distance r0
   from the corner, and x on the segment from x1 toward the corner at distance r. On a neighbourhood of the compact
   segment [x, x1] (away from the corner), Du* is Lipschitz and its a.e. derivative along the segment direction is
   D^2 u* e. Fubini on parallel segments, then continuity, gives
   |Du*(x) - Du*(x1)| <= int_r^{r0} C(1 + ln(1/s)) ds <= C(r0 + r0 ln(1/r0) + r0) < inf, uniformly in r, since ln is
   integrable at 0. So sup |Du*| < inf on the sector, and similarly near each corner.
3. **Lemma B1.** u* is Lipschitz on Q cap Omega, hence extends continuously to Q. It vanishes at the wall touches, which
   are dense in the walls (L10 6.6 [proved]), so the extension is 0 on the walls and at the corner (limit of wall values).
This route does not use Prop. C's uniform annulus bounds (C1)-(C2). Its only conditional steps are the localisation
in step 1 and the decomposition behind Lemma R, both supplied by Lemma G.

### 4.6 Where the "no Cantor part" property comes from (referee 2, issue 3)

Inside each acute-gap region, C^{1,1} of the fill (no singular part of D(Du*), the property that sec. 4.2 of L9 NOTES
shows is indispensable) is **taken from LPS Thm 7.2 as stated** (C1(e)). LPS's own proof of the C^{1,1} extension is one
sentence. We do not re-prove it, and it is a citation-level input in the same sense as C1(a). Outside the fills,
"no Cantor part" is Lemma R (sec. 4.1 step 2) applied to the decomposition, which is where Lemma G enters.

---------------

## 5. What is proved unconditionally along the way

* H_switch(W) = 2c(W) + 3 exactly, and cap_rows = c + 1 [Lean].
* LPS-free lower bound: **liminf c(W)/W >= h_L**, the K_L relaxation's continuum cap
  (L9 NOTES 5.1-5.3) [proved modulo C2]. h_L ~ 0.6708 [num]. A certified subsolution would make it a number
  (switch >= ~1.33); not done, method sketched (NOTES 5.4).
* limsup c(W)/W <= 1/sqrt2 [Lean, `cap_lt_sqrt2`].
* The limit h_inf exists (Steps B, C), whatever u is [proved modulo C2].
* Corollary U (NOTES 4.9): any finite min-type supersolution v >= 0 on the walls with v = b on the band strip from h'
  gives h_inf <= h'. This is L6's finite-depth upper-bound route, independent of Step D. [proved modulo C2]

---------------------------------------------------------------------------------------------------------------------

## 6. Open inputs and citations: the complete list

**Open inputs (referee 2: the earlier "exactly one input" was wrong; (G2c-side) plus Lemma T tiles one gap, and the
global assembly was unstated):**

* **(G2c-side), all depths, four families** (seam P side, seam Y side, top wall, left wall): closed LPS hexagons of
  distinct Farey triples meet only at shared contacts, and each hexagon lies strictly on its own side. L11 is
  certifying it. Exact form in 6.1.
  * Status [num]: depth 12 (L10 6.2), depth 8 (orchestrator).
  * Walls: L11 Theorem W covers the contact triangles (pentagons Pi(r), exact rational); the hexagon version is pending.
  * P side: reduced to pure modes (L10 sec. 5).
  * Y side: discrete invariant Q = rho_0 tau^{2j} (L10 Thm 4) gives countably many 1-D families.
  * Current status (orchestrator 19:12Z): walls and P side proved for the hexagons Z (L11; orchestrator reruns pass);
    Y side in progress.
* **Region and cross-family inputs, and Lemma G** (L10 NOTES sec. 11, version 04dd5f8; every number there comes from
  `lemmaG_checks.py`, and the orchestrator's rerun matches the committed log; these replace referee 2's
  (alpha)-(gamma), `docs/referee_2.md` issue 1):
  * [proved, L10 sec. 11.1; checked]:
    * (E1) w_0 = 1/2: I_X(0) = tau X0 iff lam K = tau^2, and I_Y(0) = Y0/tau iff mu K = 1. These are the same two lines
      as sec. 4.2, and they also discharge `centre_closure`'s hypotheses.
    * (E2) v_0 = h, and P_0 - b = (eta - h)^2/2.
    * (E3) the seam lies in 0 < eta < h for xi in (0, 1/2]. This uses X0 lam > Y0 and lam > mu; S_eta <= X0/2 = 0.344.
    * (B1) top-wall hexagons of [c, c'] lie in (w_c, w_c') x [Dw/3, Dw], and the left wall is the mirror. With E1, E2 this
      gives top wall in {0 < xi < 1/2, eta > 0}, left wall in {xi > 0, eta < h}, and (gamma) for the walls.
    * (B2) seam-P hexagons of [a, b] lie in the strip S_xi(a) < xi < S_xi(b) with eta <= eta(z^P_ab) <= 0.50229 < h.
      This gives (gamma) for P and child separation by xi = S_xi(m).
  * **(B4) [proved, L10 11.1 (87698b6, 473ece6), checked]**: at z^Y_{n,n+1} (and z^P_{n,n+1}) the seam and wall hexagons of
    (n, n+1/2, n+1) occupy adjacent sectors sharing Y_n's (P_n's) ray (-1,-1); Y_n (P_n) has a cusp and Y_{n+1} (P_{n+1})
    is smooth.
    * The triple has r = 1 in all four families, and all scale factors are positive: Lam_P > 0; Lam_Y > 0 since
      Q = rho_0 tau^{-2k} <= rho_0 < 1 (Theorem 4); Dw, Dv > 0. So the rays come from H(1) and swap(H(1)) (Theorem 5) with
      no case split.
    * The shared segment on the Y side has length 0.0080 (n = -1) and 0.0136 (n = -2).
    * Used in Lemma G Step 2.
  * [OPEN, assigned to L11; numerics: referee 2, depth 7, 0 cross-family overlaps]:
    * **(alpha_Y)** seam-Y vs top-wall closed hexagons are disjoint, except the pair at z^Y_{n,n+1}. Their intersection
      lies on Y_n's tangent ray at z, and it is a segment, not a point (L10 corrects referee 2). By the 6.1 strict-convexity
      step, the closed fills of that pair meet only at z.
    * **(alpha_P)** the same for seam-P vs left wall.
    * **(beta3)** top-wall Z in {eta < f(xi)}; left-wall Z in {eta > f(xi)}.
    * **(gamma_Y)** seam-Y hexagons of different unit intervals are disjoint. (No strip claim: the per-interval
      diagonal strip X(a) < xi + eta < X(b) is false for general [a, b]. Only the unit-interval version holds numerically,
      and L10 11.2 (04dd5f8) now states plain disjointness.)
  * **Lemma G (global assembly)** [proved given (G2c-side), (alpha_Y), (alpha_P), (beta3), (gamma_Y); L10 NOTES 11.3,
    checked]. Sequential cross-cuts:
    * Step 0: band vs cap along eta = h.
    * Step 1: the seam as a cross-cut (E3).
    * Step 2: on the Y side, downward induction cutting off G^Y(n, n+1), G_W(n, n+1) and the patch Y_n by three chains;
      validity checked for simplicity, boundary avoidance and inside-ness, using (B4) [proved] at z_{n,n+1}; the theta-curve theorem.
    * Step 3: R_n shrinks to the corner.
    * Step 4: the P side by mirror.
    Two-sided corner localisation: level-n pieces at distance in [c lam^{|n|}, C lam^{|n|}] from the corner (lower bound
    via Prop. K and compactness in eps). Sec. 4.5 needs only the outer bound. L10 11.4 also closes referee 2 issue 4
    (which face the fill lies in) for all three families [proved given 9.1 / 11.1].

**Closed since the first pass (for the record):**
* O4 Lam_Y != 0 [proved, L10 Theorem 4, NOTES 7.1; **Lean**: `SandpileL8/Lambda.lean` `Q_left`, `Q_right`, `Q_node`,
  `rho0_eq` (rho_0 = 2 + tau - tau^2 exactly), `rho0_mem`, `lamY_ne_zero`]: Q := rho(r + tau)/(r tau + 1) has Q_L = Q/tau^2, Q_R = tau^2 Q,
  so Q = rho_0 tau^{2j} with rho_0 = 0.7742 in (tau^-2, 1), Q != 1, |Lam_Y|/Lam_P >= 0.127239.
* (H-L') [proved, L10 NOTES 9.1, from Theorem 5's explicit rational hexagons].
* (S) eliminated [L10 NOTES 9.2]: Lemma T now gives (G4) from (G2c-side) + LPS (A) alone.
* C4 (burning test = stabilisation topples every site once) [Lean, L8 206e5e5].
* Convexity of R = Z minus the outer degenerate triangles [proved, L10 NOTES 10.2, given C1(b)]: total turning 2 pi,
  right-angle corners. (Was a pending small item.)

### 6.1 What L11 must deliver (the exact form L10 Lemma T, NOTES 9.2, consumes)

Notation:
* Farey triple (a, m, b): a < b Farey neighbours in [n, n+1], n <= -1 (seam: c <= 0), m the mediant.
* Z(a, m, b) := the closed convex hexagon conv{z_am, c_m', z_mb, c_b', z_ab, c_a'}, built from the three contacts
  z_am, z_mb, z_ab of the outer pieces and the apexes c_i (intersection of outer piece i's two end tangents).
  * Explicit form: L10 Theorem 5 and NOTES 8 [**Lean**: `SandpileL8/Hexagon.lean` `apex_a`, `apex_m`, `apex_b`,
    `right_angles`, `hexagon_area` (P side; walls verbatim via `Hexagon2.lean` `wall_tangentDir`); `Hexagon2.lean`
    `apexY_a`, `apexY_m`, `apexY_b` (Y side, any real scale, including Lam_Y < 0)], H(r) in Theorem 2's frame, apexes c_a = (-1, -r), c_m = (r-1, -2(r+1)),
    c_b = (r, -1), scaled and translated by the node's (dX, dY) data (Lam_P for P, Lam_Y for Y, Dw for walls).
* f: the seam graph (L10 Thm 1).

**Statement (G2c-side)** (corrected 18:29Z: closed hexagons of adjacent triples can share a boundary SEGMENT on the
common ray, e.g. Z(-1,-1/2,0) and its left chain child share 0.037 of edge at hexagon size 0.13; this is forced by the
adjacent right-angle sectors of L10 9.1). For each of the four families F in {seam-P, seam-Y, top wall, left wall}:
* (1a) if Farey triples t != t' of F share no contact point, then Z(t) and Z(t') are disjoint as closed sets (any unit
  intervals, any depths). The only sharing pairs are fill(a, m, b) with its parent (at z_ab), with (a, a (+) m, m)
  (at z_am) and with (m, m (+) b, b) (at z_mb).
* (1b) if t, t' share the contact z, then int Z(t) and int Z(t') are disjoint, and Z(t) cap Z(t') lies on the common
  tangent line L_z through z (the shared ray of L10 9.1).
* (2) every Z(t) lies in the open region of its family:
  * seam-P: {0 < xi < 1/2, eta > f(xi)} (below the seam, eta down);
  * seam-Y: {0 < xi < 1/2, 0 < eta < f(xi)};
  * top wall: {eta > 0};
  * left wall: {xi > 0}.

**From hexagons to fills (the form Lemma T uses: closed fill regions meet only at shared contacts)** [proved, given
(1a), (1b), C1(b), C1(d)]. Fills lie in their hexagons (C1(d)), so (1a) gives disjoint fills when there is no shared
contact. Shared contact z:
* Z(t) is convex with a corner at z, one of whose edges lies on L_z: L_z = l_m in the child-cusp case and l_a (the
  parent's line) in the parent-cusp case, and both corners at z have an edge on L_z [proved, L10 NOTES 9.1-9.2, 03cbfd8]. So Z(t), and hence fill(t), lies in a closed half-plane of L_z; likewise for t'. By (1b),
  fill(t) cap fill(t') lies in L_z.
* fill(t) cap L_z is a convex set (a segment) containing z. It lies in the boundary of fill(t), since fill(t) is on
  one side of L_z.
* If it contained a point p != z, the boundary of fill(t) would contain the straight segment [z, p], i.e. the
  boundary arc leaving z along L_z would contain a line segment. That arc is an Apollonian curve with strictly
  monotone tangent angle (C1(b), LPS Thm 5.5), so it meets its tangent line L_z only at z. Contradiction.
* So fill(t) cap L_z = {z}, and fill(t) cap fill(t') = {z}.

Checks when L11's statement arrives:
* it is about the hexagons Z, not the contact triangles;
* it covers all depths and all unit intervals [n, n+1] (cross-interval disjointness included, as in Theorem W's strip
  argument);
* both seam sides, with the Y side for all j in Q = rho_0 tau^{2j} (both signs of Lam_Y);
* the hexagon clauses are (1a) closed disjointness without a shared contact and (1b) disjoint interiors plus
  intersection on L_z with a shared contact. Do not ask for "meet only at the contact": that is false for hexagons. The
  fill-level statement follows by the strict-convexity step above;
* "strictly on its side" is open-region containment.

**Cited (published).** C1 has been **independently refereed** against the arXiv v2 text (fresh agent, `docs/referee_C1.md`,
scripts `analysis/referee/`). We use arXiv 1208.4839v2, not the published GAFA version; numbering may differ.
* **C1 Levine-Pegden-Smart, GAFA 2017 (arXiv 1208.4839v2), plus LPS Annals 2017 (arXiv 1309.3267) for (a):**
  * (a) cl Gamma = cl(P-down), i.e. cl Gamma = {t <= 2 + m(z)} with m(z) = sup over circles C of B of
    (r_C - |z - centre_C|). Stated as Thm 1.2 in GAFA and **proved in LPS Annals** (1309.3267). Hence the Hessian at the
    centre of a packing circle is on dGamma. Referee: OK. Normalisation is checked in L9 NOTES 4.11; the referee
    confirms M(a,b,c) and the Ford/wall circles in B.
  * (b) Thm 5.5: Apollonian curves have strictly monotone tangent angle (strictly convex). Lemma 6.1 is the
    medians/centroid statement; the splitting-point rule is the unnumbered paragraph after it. Referee: OK.
  * (c) Prop. 2.8 (U open, u in C^{1,1}(U), D^2 u in dGamma a.e. => viscosity sense). LPS write out only the
    supersolution half; we have our own proof of both (L9 NOTES 4.1). Referee: OK.
  * (d) Def. 5.6-5.8, Thm 7.1, Sec. 7.2: Z = cl S is the convex hexagon, including the three outer degenerate
    Apollonian triangles. The newly filled set is R = Z minus those triangles, bounded by three Apollonian arcs.
    Referee: OK. **Convexity of R** (used by L10 Lemma T) is not stated by LPS; proved in L10 NOTES 10.2 from Thm 5.5.
  * (e) Thm 7.2: existence of SOME C^{1,1} function on cl S with D^2 u = m(C) on each T_C. **Matching our outer pieces
    needs sec. 4.4** (referee: "missing step, claim true"; now written).
  * (f) Sec. 7.2: the unfilled set shrinks geometrically, mu(V) >= kappa mu(R) for a universal kappa > 0, so the fill has
    full measure. (The figure 4/21 is an unproved remark in LPS, and a fraction of the contact triangle; not used.)
  * LPS text defects, all avoided here:
    * printed Lemma 7.4 constants inconsistent (beta vs tr B; not used);
    * Sec. 2.2 "A^-" should read A - (tr A - 2) I;
    * the Ford formula in Sec. 4 is rotated (we use the referee's normalisation).
* **C2 Crandall-Ishii-Lions 1992**, Lemma 3.1, Theorem 3.2, sec. 2 (jets); Lemma A.3 (Jensen), only if C1(c) is not used.
* **C3 Federer 2.10.25** (Eilenberg's inequality): for E with H^1(E) < inf, the number of points of E on a.e. line in a
  fixed direction is finite. Standard geometric measure theory.
* (C4, Dhar / abelian property: now closed in Lean, see sec. 1.) Previously: it linked the Lean `Burns` to the textbook
  definition of recurrence.

**Numerical-only inputs remaining in the chain:** the Y side of (G2c-side), (alpha_Y), (alpha_P), (beta3), (gamma_Y) (numerically verified). All other [num] items in L6/L10 are cross-checks, not inputs.

**Not needed:** the seam laws as hypotheses (u* is defined by the construction; its h is the closed form by
`centre_closure`); a convergence rate; C^{1,alpha} up to the boundary; Cor. 1.4's uniqueness; Kaiser-type rigidity;
any statement about the pillar regime.
