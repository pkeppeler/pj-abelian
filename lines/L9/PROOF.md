# The switch ratio of the sandpile identity: integrated proof, with every dependency named

L9, first complete pass (2026-12-12). Each step states: what is used, where it is proved, what is cited, and its status.
Tags: **[Lean]** machine-checked (L8, `lake build` green, only the standard axioms); **[proved]** written proof with
every inequality, reviewed; **[cited]** a published statement we use verbatim (named); **[num]** numerical only;
**[OPEN]** not proved. Section 6 lists every open input. Nothing else is assumed.

---------------------------------------------------------------------------------------------------------------------

## 0. Statement

Grid G = {1..W} x {1..H}, sink = everything outside, e = the identity of the sandpile group of G. Let
tau = the real root of 2t^3 - t^2 - 3t - 2 (tau = 1.7148059167...), and

    h := (tau^2 + 2 tau - 1) / (2 (1 + tau^2)) = 0.6813970699...,      2h = 1.3627941...

**Main Theorem (conditional on the open inputs O1-O3 of sec. 6, and the cited results C1-C4).** Let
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
* Caveat [cited, C4]: `Burns` asks for *some* legal order in which every site topples exactly once. That this is
  equivalent to "the stabilisation of e + beta topples every site exactly once", and to recurrence in the Markov-chain
  sense, is Dhar's theorem plus the abelian property (Dhar, PRL 64 (1990); textbook treatment in Holroyd-Levine-Meszaros-Peres-Propp-Wilson
  2008; exact theorem numbers not checked here). These are not formalised. The Lean theorem is exactly the statement the burning
  algorithm checks.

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

| P | what is needed | status | where |
|---|---|---|---|
| P1 corners | sup \|Du*\| bounded near the corners | [proved] for Ford and wall pieces. Fills: by covariance (no uniqueness needed, 4.3). C^{1,1} on the fundamental annulus is conditional on O1-O3 | L10 6.5 (Prop. K: exact covariance u_n = u*[eps_n]), L9 NOTES 6.2 (Prop. C), 4.12 (Lemma B1) |
| P1 walls | u* -> 0 on a dense set of wall points; Hessians bounded up to the walls | [proved] | L10 6.6 (touches dense, each touching piece has min 0); L10 6.5 (C1) |
| P2 Farey contacts | gap = 0 at every contact | [proved] | L10 4.2 item 2a (L7 Lemma 4, exact moments; wall Thm 3) |
| P2 acute gaps | C^1 across the fill | [cited C1(e)] + acuteness [proved] | LPS Thm 7.2; L10 Thm 2, Thm 3(c) |
| P2 seam | Du* extends continuously to the seam | [proved given O1, O3, C1(d)] | L10 2.4 (oscillation O(dX + dY) via (G3) [proved]) |
| P2 walls | C^1 up to the walls | [proved given O2, O3, C1(d)] | L10 3.2 |
| P2-axis, eta = h | symmetric axis pieces; P0 - b = (eta - h)^2/2 | [proved] | L10 4.2 item 2e; L9 NOTES 4.13 |
| P3 Ford / wall pieces | Hessian = centre of a band-packing circle (Ford circles tangent to x = 0, -2, 2) | [proved] that they are such centres (radius 1/k^2, tangent at 2p/k, Farey denominators); on dGamma_3 by [cited C1(a)] | L9 NOTES 4.11; L6 7(a) (1e-9 check) |
| P3 integer pieces, band | elementary | [proved] (integer witnesses with a + b = 3; tr <= 3 lemma; diag(2,0) via T1 + T4) | L9 NOTES 4.6, 4.9, 4.5 (1a) |
| P3 gasket pieces | Hessians on dGamma inside fills | [cited C1(e)] | LPS Thm 7.2 |
| P4 | piece entries <= \|c\| + 3, and a compact K avoids levels below -N_K | [proved] | L10 4.2 item 4 |
| P5 | seam is a 1-Lipschitz graph; fill arcs are convex Apollonian curves; walls are segments | seam [proved] (L10 Thm 1); arcs [cited C1(b)]; that N' consists of exactly these is O3 | L10 6.4 |
| \|N'\| = 0 | unfilled area -> 0 | [proved given O1, O3] + LPS full measure inside fills [cited C1(f)] | L10 2.4, 3.2 |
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
  the tiling statement O3. They are not implied by the local data. (G2) with hexagons (O1, O2) gives the disjointness
  of the Z's, the prerequisite.
* Region: the fill lives in the hexagon Z, not in the contact triangle (orchestrator's correction, LPS Def. 5.7, Thm 7.1,
  Sec. 7.2). L10 6.2 [num]: hexagons convex and pairwise disjoint to depth 12; orchestrator's
  `analysis/check_lps_hexagons.py`: the chord rule holds exactly with L10's contacts, hexagons disjoint to depth 8.

---------------------------------------------------------------------------------------------------------------------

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

**Open (not proved by anyone in this project):**
* **O1 (G2), seam gaps, all depths.** The LPS gap regions (hexagons Z) of all Farey triples on the P side and on the
  Y side are pairwise interior-disjoint and do not meet the seam.
  * [num] depth 12 (L10 6.2), depth 8 (orchestrator).
  * P side: reduced to two one-parameter pure-mode families (L10 sec. 5); a common separating direction is [num] at
    9 values of r; proof [OPEN].
  * Y side: the pure-mode reduction fails (Lam_Y changes sign between modes). Strategy (L11): Q = rho_0 tau^{2j} is
    discrete (O4 entry), so the two-parameter cover becomes countably many one-parameter families (r, j), and large
    |j| are perturbations of the pure modes. [OPEN]
  * L11 is working on this.
* **O2 (G2'), wall gaps.** L11 Theorem W [proved, exact rational arithmetic] for the **contact triangles** (pentagon
  containment Pi(r)). [OPEN, probably small]: the same with the hexagons Z, since Z bulges beyond the contact triangle.
  Either check that Z(r) fits in Pi(r) after the recursion, or enlarge Pi.
* **O3 tiling, restated (orchestrator 18:24Z).** L10 Lemma T (L10 NOTES 7.4) proves (G4) from:
  * (G2c), the closed form of (G2): closed fill regions pairwise disjoint except at shared contacts, none meeting the
    seam or wall. This comes from O1/O2.
  * (A): each fill region is compact convex, bounded by three Apollonian arcs [cited C1(b), (d)].
  * (G3) [proved].
  * (H-L'), adjacency of the fill corners at each contact (L10 7.3).
  * a local side condition **(S)**: each fill region lies on the seam (wall) side of its outer pieces' chain
    boundaries. [num]; L10/L11 to certify.

  So O3 = **(S) + (H-L')**, with (G2c) supplied by O1/O2. (H-L') is [num] only (L10 7.3, `local_check.py`, depth 7).
  It is expected from L10 Theorem 5 (explicit rational hexagons H(r): the corner sectors at shared contacts are read
  off from H(r) and sign(1 - Q)). L10 has been asked to prove it.
* **O4 Lam_Y != 0: CLOSED** [proved, L10 Theorem 4, NOTES 7.1, `lamY.py`, commit 8fa99e6]. The quantity
  Q := rho (r + tau)/(r tau + 1) satisfies Q_L = Q/tau^2 and Q_R = tau^2 Q exactly. So Q = rho_0 tau^{2j} with
  rho_0 = 0.7742 in (tau^-2, 1), hence Q != 1, Lam_Y != 0, and |Lam_Y|/Lam_P >= 0.127239. The orchestrator verified the
  identity to 1e-60. Q being discrete also gives O1's Y side a strategy (countably many 1-D families (r, j); large |j|
  perturbs the pure modes; L11).

**Cited (published, used as stated; we have the orchestrator's reading of the PDFs, not our own):**
* **C1 Levine-Pegden-Smart, GAFA 2017 (arXiv 1208.4839):**
  * (a) Thm 1.2: cl Gamma = P-down, i.e. cl Gamma = {t <= 2 + m(z)}. Hence the Hessian at the centre of a packing
    circle is on dGamma (L9 NOTES 4.11, normalisation checked against four independent facts).
  * (b) Thm 5.5 / Lemma 6.1: Apollonian curves have monotone tangent angle (convex), with end tangents and splitting
    points as stated.
  * (c) Prop. 2.8: C^{1,1} + D^2 u in dGamma a.e. => viscosity sense. We also have our own proof.
  * (d) Def. 5.6-5.8, Thm 7.1: gap region = convex hexagon Z; outer pieces on degenerate Apollonian triangles.
  * (e) Thm 7.2: the fill is piecewise quadratic, C^{1,1}, Hessians on the packing, matching the outer pieces.
  * (f) Sec. 7.2: the fill has full measure (each child takes a fixed fraction, 4/21, of its gap).
  * Caveat noted by the orchestrator: the printed Lemma 7.4 is internally inconsistent about beta / tr B (we do not use
    Lemma 7.4).
* **C2 Crandall-Ishii-Lions 1992**, Lemma 3.1, Theorem 3.2, sec. 2 (jets); Lemma A.3 (Jensen), only if C1(c) is not used.
* **C3 Federer 2.10.25** (Eilenberg's inequality): for E with H^1(E) < inf, the number of points of E on a.e. line in a
  fixed direction is finite. Standard geometric measure theory.
* **C4 Dhar 1990, abelian property / burning test** (sec. 1 caveat). Standard. It links the Lean `Burns` to the textbook
  definition of recurrence.

**Numerical-only inputs remaining in the chain:** none besides O1, O2-hexagon and (S) in O3 (all numerically verified). All other [num] items in L6/L10 are cross-checks, not inputs.

**Not needed:** the seam laws as hypotheses (u* is defined by the construction; its h is the closed form by
`centre_closure`); a convergence rate; C^{1,alpha} up to the boundary; Cor. 1.4's uniqueness; Kaiser-type rigidity;
any statement about the pillar regime.
