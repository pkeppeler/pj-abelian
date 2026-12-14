# The switch ratio of the sandpile identity: integrated proof, with every dependency named

L9, first complete pass (2026-12-12). Each step states: what is used, where it is proved, what is cited, and its status.
Status words: **Lean** machine-checked (L8, `lake build` green, only the standard axioms; L10 Thm 4-6: L8 6e55bd5 +
38bd897, CI runs 49011007620 and 49011624403, merged a377f0b); **cert** exact-arithmetic Python certificate, rerun
independently by the orchestrator with an identical log (not Lean); **written** a hand-written argument (reviewed by the
named lines, listed for the referee in sec. 7); **cited** a published statement (C1-C3). Older tags [proved] in secs. 1-3
mean "written, with every inequality, and refereed" (referee 1 on NOTES secs. 1-3, referee 2 on this file).

**Status of the whole (revised 2026-12-13, after referee 11): both bounds are complete on the trust base, and every
step we wrote is refereed (referee 11's fixes applied in df9ffb3). One cited input, Annals Lemma 10.3, has a published proof that is invalid in three of its
four cases (L23, confirmed by referee 10; repair by L24). The lower bound uses only its lower half (Lap >= 3 - k - 1[cent]). The upper
bound uses Lap <= 1. Both halves are [cert] to c <= 1500.** Written steps refereed by referee 3a
(`docs/referee_3a.md`), certificates audited by referee 3b (`docs/referee_3b.md`); all their findings closed. This is
conditional on the trust base of sec. 0.1, not "proved" unconditionally.
* Upper bound h_inf <= h (switch ratio <= 2h): every input is Lean, cert, written or cited. It uses C1(a) only through
  (a1).
  **Caveat (2026-12-13, confirmed by referee 10, `docs/referee_10.md`):** Annals Lemma 10.2 is false as stated, and
  the published proof of Lemma 10.3 (the interior Laplacian rule) fails at k = 3, at same-sign k = 2, and at k = 2 on
  the boundary of T_1^±.
  - For general circles, (a1)'s "Lap g_C <= 1" has no valid published proof: the paper's only route is Lemma 10.3.
  - The statement of Lemma 10.3, and so (a1), is [cert] for every circle with c <= 1500, by three independent
    implementations: L20 gtiles with the c <= 600 odometer, referee 8/10's torus toppling, and L23's literal secs. 9-10
    construction.
  - L24 is repairing it: R2 for (a1) and R3 for (a2).
  - Until then, the upper bound is complete except for (a1) at c > 1500.
* [Orchestrator note, 2026-12-14: the trust-base status of (a2) has changed since this was written. (a2) for every
  band circle is now cited from the authors' Lean formalization of the Annals paper (Trellis), through the bridge in
  `lines/L8/TRELLIS_CHECK.md` (A2.lean) and L37's `C1a2`. See the README trust base. The hand route below is kept as
  an independent second route. Open link: that our band circles are exactly Trellis's (docs/referee_32.md, B2).]
* Lower bound h_inf >= h: additionally needs C1(a)(a2) (maximality) for **every** circle of the band packing. The
  published proof of (a2) (LPS Annals Prop. 4.3 Claim, Lemma 10.5) has a gap: L13 `C1a_followup.md` (ad774f6),
  confirmed by referees 4 and 5. Status of the repair (orchestrator update, 2026-12-13):
  * **Ford circles, all q: proved.** Referee 5's chain induction, written out in `lines/L13/C1a_ford_repair.md`, and
    audited PASS by referee 7 (`docs/referee_7.md`, ac3e9ee). Inputs: Annals Lemma 4.1 (growth), the boundary
    clause of Lemma 4.2, and elementary covering and web connectivity. Annals Lemma 4.4 and the two Prop. 4.3
    reductions are no longer needed, by Lemma BR' (below).
  * **Diamond circles, all k: proved and refereed** (`analysis/diamond_orch/DIAMOND.md`; referee 7 part D, 29b20dd).
    A direct extremal argument on the explicit interior Laplacian, as Annals Prop. 4.7 indicates; referee 7 proved
    the Lemma 4.5/4.6 inputs for all k. With Lemma BR' (below) nothing else from the Annals is used for (a2).
  * **All other circles (update 2026-12-13, refereed): L21 closes the reduction.**
    - The proof:
      - P1 (`lines/L21/P1_single_tiles.md`): |X| <= 2, so G5 holds for single tiles.
      - P2 (`P2_stepB.md`): every cluster is a chain with the interval property. This follows from the cited
        single-tile statement (K1).
      - P3 (`P3_chains.md`): Lemma L, chains localize to their copies, so Lemma A's conclusion for chains follows
        from single tiles.
      - With Theorem R (run on Lemma A's conclusion) and Lemma BR', (a2) holds for **every** circle of the band
        packing.
    - Refereed:
      - Referee 9 passed P1 (`docs/referee_9.md`); its fixes are applied in 4c808f4.
      - Referee 11 passed P2 and P3 with fixes (`docs/referee_11.md`). It found no fatal error, and its independent
        recursion (`analysis/referee_11/ref11_chains.py`) checks every step to c <= 1500. Its fixes, mostly wording,
        are applied (df9ffb3).
      - L22 proved the same localization conclusion by a different route, as a cross-check. Its two non-overlap
        conditions are certified to c <= 1500 but not proved for all c.
    - Cited Annals inputs (referee 11 sec. 3):
      1. Def. 7.1, Lemma 7.2, Lemma 7.3 T1.
      2. The proof claims c.doubledecomp, c.applytop and the edge part of c.isolatetwin; p.fordlattice;
         p.diamondlattice with the sec. 5 symmetry reduction.
      3. Thm 7.4.
      4. The sec. 9 subodometer restriction.
      5. The **lower bound only** of the Lemma 10.3 pattern: Lap >= 3 - k - 1[cent].
      6. Lap >= 1 on the web.
      7. Lemma 10.1.
      8. Existence of g_C with growth <= q_{A_C} + o(|x|^2).
    - Not needed for (a2): Lap g_C <= 1, the equality case of Lemma 10.3, Lemma 4.4, and the infinite-X reductions.
    - Status of the cited inputs (L23 line-check, unrefereed):
      - Lemma 10.1 is correct.
      - Lap = 1 on the web: the published proof rests on the "Moreover" clause of Lemma 9.8 [l.otile].
        - That clause is false as stated at seam ends, and true with the hypothesis N(x) in T0 u T0' ([cert] 1500).
        - The published one-sentence justification does not prove it; the missing step is a "diagonal lemma"
          (S2), `lines/L23/REPORT.md` sec. 3.3.
        - L24's Theorem W re-proves the web statement given (M).
      - Lemma 9.6's adjacency claims are certified to c <= 1500.
      - Lemma 7.3 and Thm 7.4 (L23 f16e823): statements [cert] for all 4024 circles to c <= 1500, including T1-T6,
        Claims 7.5-7.7 and 7.9, and Lemma 6.1's side conditions. The proofs are correct with fixable gaps (a v_0i/v_i0 slip in
        Thm 7.4, T2 sketched, the symmetric tilde collection for T1 at i = 1).
        - c.isolatetwin: published proof has a gap, closed by L23 for both the edge and vertex forms [proved, sketch,
          REPORT 5.4 revised]; Annals claims it only outside Ford/Diamond.
        - c.doubledecomp: Q4- = S4+ [proved]. Its triple part is ill-posed when C4 is C1's youngest parent (816
          triples, smallest c = 96). It holds for triples with no overlapping pair, which covers every use in Lemma
          7.3's proof. None of our files uses the triple part (L23 USES.md).
      - Use-by-use audit (`lines/L23/USES.md`, 20 rows): only two cited inputs block general c, both [cert] to 1500 and
        both being repaired by L24/L21: the lower bound of Lemma 10.3 (row 12) and the web value via (M), whose proof
        needs (S2) (row 13). Existence of g_C (row 15) is [cert] 1500 with fixable proof gaps (low-moderate risk). Sec. 4
        (Lemmas 4.1, 4.2, 4.6) was outside L23's scope (row 16).
    - **Referee 12 (310b925):** the repair chain W + K2 + (LB) + Mass Lemma => Lap g_C = P_C on Z^2 is correct and
      well founded (no FAIL, statement fixes F1-F12). The open inputs are exactly three, all [cert]: K2 chain
      existence, (LB) at k >= 3 points, and (M) in chain form. They are faces of one seam-end lemma (L24 SE, LAP 8.1).
    - **The weak point:** the published proof of item 5 is reported invalid (L23; referee 10 auditing). L24 is
      repairing exactly that bound (its R3). Its statement is certified to c <= 1500.
    - All certificates were reproduced by the orchestrator to c <= 1500.
  * **All other circles (before L21): open, reduced and refereed.** L20 (`lines/L20/general_repair.md`) proves a general Step A
    (Lemma A) and Theorem R: (a2) follows from layout properties G1-G5 of the clusters of Annals tiles that the
    recursion produces. Referee 8 (`docs/referee_8.md`, 8edcb93) found no fatal error (Lemma A PASS; Theorem R and the
    Annals inputs PASS WITH FIXES). It proved G2-G4 for single tiles and reduced their G5 to one counting statement
    (|X| = 2), which its independent code certifies for all 129,912 overlapping single-tile clusters with c <= 1500
    (`analysis/referee_8/ref8_tiles_1500.log`, af66543). Still open in general: |X| = 2; the classification of clusters as chains; G2, G3, G5 and the overlap half
    of G4 for chains; and a line-check of the cited Annals inputs (Lemma 7.3, Thm 7.4, secs. 8-9, Lemmas 10.1-10.3).
    Lines L21 (topological route), L22 (finite-type route) and L23 (Annals line-check) work on these. (a2) itself is
    certified for every circle with c <= 600 by two independent integer-odometer checks (L20 crosscheck, referee 8),
    and G1-G5 for c <= 1500 given the Lemma 10.3 pattern.
  * **Lemma BR' (2026-12-13, refereed by referee 8b, `docs/referee_8b.md`).** `analysis/recurrence/LEMMA_BR.md`, after
    Bou-Rabee (Adv. Math. 2024, sec. 1.2): if g_C <= q_{A_C} + o(|x|^2) and no nonempty FINITE set is stable for
    Lap g_C, then m(C) is not in int Gamma_3. A finite stable set cannot touch the web (Lap = 1 there, web connected and
    infinite), so it reduces to (R_T) in tile interiors. Annals Lemma 4.4, the infinite-X reductions and Lap g_C <= 1
    leave the trust base of (a2) for every circle. The open part, (R_T) for general circles, is unchanged.
  See sec. 0 and sec. 6, C1(a).

---------------------------------------------------------------------------------------------------------------------

## 0. Statement

Grid G = {1..W} x {1..H}, sink = everything outside, e = the identity of the sandpile group of G. Let
tau = the real root of 2t^3 - t^2 - 3t - 2 (tau = 1.7148059167...), and

    h := (tau^2 + 2 tau - 1) / (2 (1 + tau^2)) = 0.6813970699...,      2h = 1.3627941...

Let H_switch(W) := min{H : e on the W x H grid has a full row of 2s lying in the band} (definition in sec. 1). By
Steps A-C (sec. 5), the limits

    H_switch(W) / W  ->  2 h_inf      and      cap_rows(W) / W -> h_inf      (W -> inf)

exist, with h_inf := top of supp(u - b) [proved modulo C2]. The Main Theorem is stated in two halves.

**Main Theorem, upper half (complete on the trust base of sec. 0.1; written steps refereed by referee 3a, certificates
audited by referee 3b, all findings closed).** h_inf <= h, i.e.

    limsup H_switch(W) / W <= 2h = (tau^2 + 2tau - 1)/(tau^2 + 1)      and      limsup cap_rows(W) / W <= h.

Inputs: C1-C3, the certificates and the written arguments of the ledger in sec. 4.2. From C1(a) only (a1): every
packing-circle Hessian m(C) lies in Gamma (Annals Thm 1.2, existence part). It does not use (a2).

**Main Theorem, lower half (conditional).** If C1(a)(a2) holds for every circle C of the band packing, i.e. m(C) is not
in int Gamma, then h_inf >= h. Hence H_switch(W)/W -> 2h and cap_rows(W)/W -> h.
* Status of (a2). The published proof (LPS Annals Prop. 4.3 Claim, used as the base case of Lemma 10.5) has a gap. The
  Claim is false as stated at q = 3: L13 `lines/L13/C1a_followup.md` (ad774f6), re-verified mechanically, hypotheses
  included, by referee 4 (`docs/referee_4.md` addendum, 293d115 / 9ef9116) and referee 5 (no erratum in v1-v4).
  Repaired since: Ford circles all q and diamond circles all k (both refereed, R7); the remaining circles are
  open (L20). See the status list at the top of this file.
* What is certified. L13's exact certificates (ad774f6) cover (a2) for Ford circles with q <= 64 (1260 circles) and
  gasket circles of curvature <= 150 (51 up to symmetry). Referee 5 audits these scripts; referee 4 did not. By
  lower_bound_finitary.md sec. 3, no finite certified set gives h_inf >= h.
* Monotone-limit form [proved, given LPS geometry; lower_bound_finitary.md sec. 2]. Suppose C_1 ⊂ C_2 ⊂ ... are sets of
  circles exhausting the band packing, and (a2) holds on each C_K. Then h_inf >= h. Proof sketch: (a2) on C gives
  Gamma ⊂ Gamma^C, so u >= u^C (the Gamma^C-solution). Gamma^{C_K} decreases to Gamma_LPS = {t <= 2 + m(z)}, whose
  solution is u* without (a2). So u^{C_K} increases to u* uniformly, and top(u^{C_K}) -> h by P6. Any certificate of
  (a2) that is uniform along an exhausting family (e.g. inductive over the Descartes / Farey tree) closes the lower
  half; nothing else in this file changes.
* LPS-free fallback [unconditional modulo C2]: h_inf >= h_L ~ 0.6708, i.e. liminf H_switch(W)/W >= 2 h_L ~ 1.342
  (K_L relaxation, sec. 5). The inequality is rigorous; the value of h_L is numerical.

The chain is:
* A (discrete, exact, Lean): H_switch(W) = 2c(W) + 3, where c(W) is the cap of a half-strip problem.
* B (T1): rescaled potentials converge to the viscosity solution u.
* C (T3): c(W)/W -> h_inf := top of supp(u - b).
* D (identification): u = u* (L10's construction), and top of supp(u* - b) = h. u <= u* needs (a1) only (upper half); u >= u* needs (a2) for all circles (lower half, conditional).

Algebra (h = closed form, 2h in (1.3627941, 1.3627942)): [Lean] L8 `Algebra.lean`: `tau_existsUnique`, `ratio_cubic`
(root of 13x^3 + 23x^2 - 21x - 47), `ratio_mem`, `ratio_eq_two_h`, `h_sq_add_beta_sq`.

------------------------------------------------------------------------------------------------------

### 0.1 Trust base

**Lean (L8, CI green, standard axioms only):**
* Step A (sec. 1);
* the algebra of tau, h and the ratio;
* the centre closure D0 (f3de583);
* Lam_Y != 0 (ledger L), the explicit hexagons (ledger H), the chord rule;
* the wall hexagon lemma FI-W (`CertPilot.lean` `lemma_WZ`, 27a84db / 4b4d904, CI 49030818351).

**Beyond Lean, the result rests on:**
* (a) **Cited results C1-C3** (sec. 6): LPS (GAFA arXiv v2 and Annals), Crandall-Ishii-Lions, Federer. Flag: the C^{1,1}
  extension in LPS Thm 7.2 has a one-sentence proof in LPS (sec. 4.6).
  * C1(a) splits into (a1) m(C) in Gamma (existence) and (a2) m(C) not in int Gamma (maximality). The trust base of the
    **upper half** contains (a1) only.
  * (a2) is **not** in the trust base for general circles. Its published proof has a gap (L13 ad774f6; referees 4
    and 5). Repaired: Ford circles, all q (L13 `C1a_ford_repair.md`, refereed by R7); diamond circles, all k
    (`analysis/diamond_orch/DIAMOND.md`, refereed by R7 part D). Certified for every circle with c <= 600, and for c <= 1500 given the Annals Lemma 10.3 pattern
    (L20, e9561f1; refereed by R8, 8edcb93, no fatal error, two independent odometer checks to c <= 600; earlier L13 certificate: c <= 150). The **lower
    half** is stated conditionally on (a2) for every circle (sec. 0).
* (b) **Exact-arithmetic Python certificates**: every cert row of the ledger except FI-W, which is now Lean (its Python
  certificate is kept as a cross-check). These are rationals, Q(tau) exact, arb intervals and Bernstein, audited by
  referee 3b (`docs/referee_3b.md`, with follow-up at 411fd6e) including mutation tests. The orchestrator has rerun all
  of them cleanly, with identical logs.
  * **Valid fan** (used by the Y-side certificates and the star-polygon lemma "valid fan => simple star polygon"): the
    three-arc test plus strictly positive fan-triangle and exterior-wedge orientations on each real piece (L11 NOTES 3.7,
    251745f). Fan triangles are read as convex hulls conv{v, V_i, V_(i+1)}. This point was raised by L8's Lean
    definition (`YSide.lean`, 7b0c992): with only ">= 0", a degenerate "triangle" is a whole line or plane.
* (c) **Hand-written topology**, refereed by referee 3a (`docs/referee_3a.md`; fixes L10 d2f1c69, 2b7c47d): Lemma G,
  Lemma T, the fill reduction F, Y-side (2), and the derivation of (II) from S1-S4. Mathlib has no Jordan curve
  theorem (`docs/literature_apollonian.md` Q4), so these steps are not formalisable at present without new library work.
* (d) **Steps B and C** (convergence and cap convergence): written, refereed twice (referee subagent on NOTES secs. 1-3;
  referee 2 on this file).

**Novelty.** The literature search (`docs/literature_apollonian.md` Q3) found no prior statement of the switch ratio
(tau^2 + 2tau - 1)/(tau^2 + 1), of the cubic 2t^3 - t^2 - 3t - 2 or 13x^3 + 23x^2 - 21x - 47, or of the cap constant
h = 0.68139....

---------------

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

**Which half uses what.** u <= u* needs only that u* is a supersolution (Hessians in cl Gamma): (a1) for packing
circles, elementary for band and integer pieces. u >= u* needs the subsolution half (Hessians not in int Gamma), and
for every non-integer Ford, wall-Ford and gasket piece that is (a2). So "u = u*" and the lower half are conditional on
(a2) for all circles (sec. 0). Without (a2), u* is still the solution of the Gamma_LPS problem
(lower_bound_finitary.md sec. 2).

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
Hypotheses of `centre_closure` for the construction (referee 2, issue 6) [**Lean**: L8 f3de583, CI 49026868299: `lam_mul_K`,
`lam_ratio_eq`, `mu_ratio_eq`, `IX0_eq`, `IY0_eq`, `mu_mul`; written version kept below]: by L10 2.0 the moments are
exact. On a unit interval (k_a = k_b = 1, r = 1) the mean of X is X(a) + (tau/(tau+1)) dX, and that of Y is
Y(a) + (1/(1+tau)) dY. With X(-n) = lam^n X0 and Y(-n) = mu^n Y0, summing the geometric series gives
    I_X(0) = X0 (lam/(1 - lam) + tau/(tau + 1)),   I_Y(0) = Y0 (mu/(1 - mu) + 1/(1 + tau)).
* I_X(0) = tau X0 iff lam/(1 - lam) = tau^2/(tau + 1) iff lam (tau^2 + tau + 1) = tau^2, i.e. lam K = tau^2.
* tau I_Y(0) = Y0 iff mu/(1 - mu) = 1/(tau(tau + 1)) iff mu (tau^2 + tau + 1) = 1, i.e. mu K = 1.
Both hold since mu = 1/K and lam = tau^2 mu (L10 1.1). Both identities, and the resulting I_X(0) = tau X0,
tau I_Y(0) = Y0, are now Lean theorems (list above).

**Step D ledger** (state at orchestrator ee845ee). Status words:
* **Lean**: L8, CI green.
* **cert**: exact-arithmetic Python certificate (rationals, Q(tau) exact, arb intervals, Bernstein), rerun independently
  by the orchestrator with a log identical to the committed one. Not Lean.
* **written**: hand-written argument. These are listed in sec. 7 for the referee; none is upgraded to "proved" here.
* **cited**: C1-C3 of sec. 6.

Paths: "L10" = `lines/L10/NOTES.md`, "L11" = `lines/L11/NOTES.md`, on branch claude/sleepy-newton-ik980m.

| # | input (one line) | status | where | script / log | commit |
|---|---|---|---|---|---|
| D0 | h of the construction = closed form (centre closure; I_X(0) = tau X0, tau I_Y(0) = Y0) | Lean (`centre_closure`, `switch_ratio_of_seam`, `lam_mul_K`, `lam_ratio_eq`, `mu_ratio_eq`, `IX0_eq`, `IY0_eq`, `mu_mul`; L8 f3de583, CI 49026868299) | this sec. above; L10 11.1 (E1) | `lemmaG_checks.py` | 473ece6 |
| P1c | u* -> 0 and sup \|Du*\| < inf at the corners | written (outer localisation from G, \|D^2 u*\| <= C(1 + ln 1/r), integrate along rays, Lemma B1) | sec. 4.5; L9 NOTES 4.12 | - | 71ae069 |
| P1w | u* = 0 on the walls: wall touches dense, each touching piece has min 0; Hessians bounded up to the walls | written | L10 6.6, 6.5 (C1) | - | 6adc4ae |
| P2a | C^1 at every Farey contact (gap = 0), seam and wall families | written (exact algebra) | L10 4.2 item 2a, 2.0, 3.1 (Thm 3); L7 Lemma 4 | `l10core.py` (cross-check 7e-16) | 6adc4ae |
| P2g | C^1 across each acute gap, fill matching our outer pieces; gasket Hessians on dGamma | written (sec. 4.4) + cited C1(e); chord rule Lean (`Hexagon2.lean` `chord_rule_P`, `chord_rule_Y`, `wall_tangentDir`) | sec. 4.4; L10 10.1 (Thm 6) | `chord_rule.py` | b0735cc |
| P2s | Du* continuous across the seam (oscillation O(dX + dY) over a seam gap) | written, using the hexagon diameter bound (G3) with constant 6.51 (Thm 5, 8.2; referee 2 noted the old 2.17) and Lemma G | L10 2.4, 8.2 | `hexagon_area.py` | 1892e5f |
| P2w | C^1 up to the walls | written (hexagon version) | L10 3.2, 8 | - | 1892e5f |
| P2x | d_xi u* = 0 on xi = 1/2; P0 - b = (eta - h)^2/2 on eta = h | written (exact) | L10 4.2 item 2e, 11.1 (E2); L9 NOTES 4.13 | `lemmaG_checks.py` | 473ece6 |
| P3 | every Hessian on dGamma_3: Ford/wall pieces are packing-circle centres; integer pieces; band; gaskets | written + cited C1(a)(a1), C1(e); **(a2) conditional** | L9 NOTES 4.5 (1a), 4.6, 4.9, 4.11; referee `docs/referee_C1.md`. In cl Gamma: (a1). Not in int Gamma: (a2), needed for every non-integer Ford, wall and gasket piece; published proof has a gap (L13 ad774f6, referee 4 addendum 293d115 / 9ef9116; referee 5 pending); certified for Ford q <= 64, gasket curvature <= 150 only. Lower half only (sec. 0) | - | - |
| P4 | Hessian entries <= \|c\| + 3; compacts meet only levels >= -N_K | written; outer localisation from Lemma G (the two-sided version is unproved and unused; referee 3a C2) | L10 4.2 item 4, 11.3 (corner) | - | 04dd5f8 |
| P5 | N' in countably many rectifiable curves: seam (1-Lipschitz graph), Apollonian arcs, walls, eta = h | written (seam: L10 Thm 1); arcs cited C1(b); decomposition from Lemma G | L10 1.2, 6.4 | `seam_curve.py` | - |
| N0 | \|N'\| = 0 (unfilled area -> 0) | written + cited C1(f) | L10 2.4, 3.2, 8 | `hexagon_area.py` | 1892e5f |
| P6 | u* = b on h <= eta <= 3/4; P0 > b just above | written (exact) | L10 4.2 item 8 | - | - |
| T | Lemma T: inside one gap, the arcs are simple and tile the gap as stated (G4) | written; refereed by referee 3a (`docs/referee_3a.md`, abc801e), fixes in L10 d2f1c69 | L10 7.4, 9.2 | - | 8fa99e6, 60176f1, d2f1c69 |
| F | fill-level input of T and G: closed fills of distinct triples meet only at shared contacts. Reduction: (I) + (II') + (a) | written | L10 11.5 | - | ce3eb89 |
| Fa | (a) R cap dZ = the three contacts | written, given C1(b) | L10 11.5 (a) | - | ce3eb89 |
| FI-W | (I) wall hexagons: closed (1a)/(1b) and in {eta >= Dw/3}, all depths, all r | **Lean** (`CertPilot.lean` `lemma_WZ`, CI 49030818351); Python cert kept as cross-check (referee 3b) | L11 1.5 (Lemma WZ) | `wall_hex_proof.py` / `.log` | 57ff7e0; Lean 27a84db / 4b4d904 |
| FI-P | (I) seam-P hexagons: (1a)/(1b), and Z in {S_xi(a) < xi < S_xi(b), eta > f(xi)} | cert + written (Minkowski-sum step); audited by referee 3b | L11 2.5 | `pside_hex_proof.py` / `.log` | db4e56d |
| FI-Y | (I) seam-Y hexagons: disjoint interiors at all depths and all j; no seam point inside any Z; unit intervals by the 135-degree cones | cert; audited by referee 3b (incl. degenerate-fan follow-up, B closed) | real parameter set: Lemma Y (ii)/(iii) re-certified in `ystrict_proof.py` on all 9 real pieces with strictly non-degenerate fans (1210 relations); cone nesting and unit-interval parts (fan-independent): `yside_hex_proof.py` Part 4; L11 3.7 | `ystrict_proof.py` / `.log`; `yside_hex_proof.py` / `.log` | 251745f (fix), 0853b6f (audit `docs/referee_3b_degenerate.md`); 665017c; L11 ea39733 |
| FII-PW | (II') contacts injective, seam-P and walls (disjoint intervals: open strips; nested: strictly decreasing eta) | written | L10 11.5 (II') | `lemmaG_checks.py` | ce3eb89 |
| FII-Y | (II) seam-Y within a unit interval: S1-S4 at every real node (108 strict relations: 12 on each of the 9 real pieces: regions j < -3 and j >= 4, curves j = -3..3, heptagons on j = -3, -2, -1); fans certified strictly non-degenerate; derivation of (II) from S1-S4 | cert (S1-S4) + written (derivation); audited by referee 3b (degenerate-fan audit: no issue) | statement and derivation L10 12.5; certificate L11 3.8 | `ystrict_proof.py` / `.log`, `bern2.py` | 251745f; 18ddd60; L10 cfd7cff; L11 ea39733 (three-arc test, heptagon pieces); 0853b6f |
| FII-S3 | S3 corner: exact r^2 asymptotics; the degenerate points Q = tau^-5, tau^5 are not real | cert (supporting; absorbed into FII-Y); audited by referee 3b | L10 12.2, 12.4 | `s3_asym.py`, `s3_check.py`, `s3_corner.py` | a82d813, 2625b25 |
| FII-U | (II) seam-Y across unit intervals: root contacts of I_n strictly inside / outside the 135-degree cones | cert; audited by referee 3b | L11 4.4 | `yunit_contacts.py` / `.log` | 8299b02 |
| FII-X | cross-family contact distinctness: seam and wall contacts coincide only at z_(n,n+1) | cert; audited by referee 3b | L11 4.5 | `crosscontacts.py` / `.log` | 0525507, log f49074c |
| S-W | (2) walls: top-wall Z in {0 < xi < 1/2, eta > 0}, left wall in {xi > 0, eta < h} | written + check (B1 with E1, E2) | L10 11.1 (B1); L11 1.5 | `lemmaG_checks.py` | 473ece6 |
| S-P | (2) seam-P: Z in {eta > f(xi)} and {eta < h} | cert (FI-P) + written (B2); audited by referee 3b | L11 2.5; L10 11.1 (B2) | `pside_hex_proof.py`, `lemmaG_checks.py` | db4e56d, 473ece6 |
| S-Y | (2) seam-Y: every fill in {0 < eta < f(xi)}: (i) fills avoid the seam, (ii) connectivity, (iii) root contact below the seam, (iv) unit containers in eta > 0, 0 < xi < 1/2 | cert ((iii), (iv)) + written ((i), (ii), component step); audited by referee 3b | L11 4.2; critical reading L10 12.6 (items (a)-(d)) | `yside2_parts.py` / `.log` | e1e4449; L10 7d862c5 |
| G-E | (E1) w_0 = 1/2, (E2) v_0 = h, (E3) seam in 0 < eta < h | written + check | L10 11.1 | `lemmaG_checks.py` | 473ece6 |
| G-B | (B1) wall boxes, (B2) seam-P strip and eta <= 0.50229 < h | written + check | L10 11.1 | `lemmaG_checks.py` | 473ece6 |
| G-B4 | (B4) sectors at z_(n,n+1) from H(1), all n (Lam_Y > 0 there) | written (Lean: `Hexagon.lean`, `Hexagon2.lean` give the apexes) | L10 11.1 (B4) | - | 87698b6, 473ece6 |
| G-aY | (alpha_Y) seam-Y vs top-wall containers: disjoint interiors, all unit-interval pairs | cert; audited by referee 3b | L11 4.3 | `alpha_proof.py` / `.log` | 1bbc107, ecbe4f5 |
| G-aP | (alpha_P) seam-P vs left-wall containers: disjoint interiors | cert; audited by referee 3b | L11 4.3 | `alphaP_proof.py` / `.log` | ecbe4f5 |
| G-b3T | (beta3) top-wall Z strictly below the seam graph, all n | cert; audited by referee 3b | L11 4.1 | `topwall_beta3.py` / `.log` | 52a7fab |
| G-b3L | (beta3) left-wall Z on the P side, all n | cert (interval arithmetic); audited by referee 3b | L10 12.1 | `leftwall_beta3.py` | 2625b25, 611f26e |
| G-gY | (gamma_Y) seam-Y hexagons of different unit intervals disjoint | cert (cone nesting in FI-Y, contacts in FII-U); audited by referee 3b | L11 3.7, 4.4 | `yside_hex_proof.py`, `yunit_contacts.py` | 665017c, 8299b02 |
| G | Lemma G: Q is tiled by gaps, integer patches, P0, Y0, band and corner (sequential cross-cuts, theta-curve theorem); outer corner localisation; face fix | written; refereed by referee 3a (`docs/referee_3a.md`, abc801e), fixes in L10 d2f1c69 | L10 11.3, 11.4 | `lemmaG_checks.py` (numbers only) | 709684b, 04dd5f8, d2f1c69 |
| L | Lam_Y != 0 (Q = rho_0 tau^{2j} != 1) | Lean (`Lambda.lean`: `Q_left`, `Q_right`, `Q_node`, `rho0_eq`, `rho0_mem`, `lamY_ne_zero`) | L10 7.1 (Thm 4) | `lamY.py` | 8fa99e6 |
| H | explicit hexagons H(r), right angles, apexes (P, Y, walls) | Lean (`Hexagon.lean`, `Hexagon2.lean`) | L10 Thm 5, sec. 8 | `hexagon_area.py` | 1892e5f |
| R | convexity of R = Z minus the outer degenerate triangles | written, given C1(b) | L10 10.2 | - | - |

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
  wall points. That they are connected and that their closures meet only at contacts are the tiling statement (G4).
  (Step D does not need "each U_i contains the LPS outer region next to Z": first-order matching on the arcs comes from
  u_LPS = u_0 on the closed outer triangles and sec. 4.4 (ii)-(iii). Referee 3a, C5.) They are not implied by the local data; L10 Lemma T (NOTES 9.2) derives them from the
  fill-level statement F, the side regions (2) and LPS (A); globally, Lemma G (ledger rows T, F, S-*, G-*).
* Region: the fill lives in the hexagon Z, not in the contact triangle (orchestrator's correction, confirmed by the referee: LPS
  contradict "gap inside its contact triangle", since the child vertices lie beyond it; LPS Def. 5.7, Thm 7.1,
  Sec. 7.2). Disjointness of the hexagons is now certified (ledger FI-W, FI-P, FI-Y).

### 4.4 Matching LPS's fill to our outer pieces (the step the referee found missing)  [proved, given C1]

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

### 4.5 Corners: the localisation route (referee 2, issue 2)  [written; uses Lemma G]

Route of L9 NOTES 4.12 (Lemma B1), written out:
1. **Outer localisation** (from Lemma G, ledger G/P4): the pieces of level n (Hessian label c in [-n-1, -n]) and their fills lie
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
This route does not use Prop. C's uniform annulus bounds (C1)-(C2). The localisation in step 1 and the decomposition
behind Lemma R both come from Lemma G (ledger row G).

### 4.6 Where the "no Cantor part" property comes from (referee 2, issue 3)

Inside each acute-gap region, C^{1,1} of the fill (no singular part of D(Du*), the property that sec. 4.2 of L9 NOTES
shows is indispensable) is **taken from LPS Thm 7.2 as stated** (C1(e)). LPS's own proof of the C^{1,1} extension is one
sentence. We do not re-prove it, and it is a citation-level input in the same sense as C1(a). Outside the fills,
"no Cantor part" is Lemma R (sec. 4.1 step 2) applied to the decomposition, which is where Lemma G enters.

---------------

## 5. What is proved unconditionally along the way

* H_switch(W) = 2c(W) + 3 exactly, and cap_rows = c + 1 [Lean].
* LPS-free lower bound (the fallback for the lower half while (a2) is open): **liminf c(W)/W >= h_L**, the K_L relaxation's continuum cap
  (L9 NOTES 5.1-5.3) [proved modulo C2]. h_L ~ 0.6708 [num]. A certified subsolution would make it a number
  (switch >= ~1.33); not done, method sketched (NOTES 5.4).
* limsup c(W)/W <= 1/sqrt2 [Lean, `cap_lt_sqrt2`].
* The limit h_inf exists (Steps B, C), whatever u is [proved modulo C2].
* Corollary U (NOTES 4.9): any finite min-type supersolution v >= 0 on the walls with v = b on the band strip from h'
  gives h_inf <= h'. This is L6's finite-depth upper-bound route, independent of Step D. [proved modulo C2]

---------------------------------------------------------------------------------------------------------------------

## 6. Citations, and how the open-input list was closed

**Open input: C1(a)(a2) for all circles of the band packing (lower half only; see sec. 0 and C1(a) below).** Every
other former open input was closed as follows (details in the ledger, sec. 4.2):
* (G2c-side) per family: walls FI-W; P side FI-P; Y side FI-Y + FII-Y + FII-U + S-Y (with "valid fan" as in sec. 0.1 (b):
  three-arc test plus strictly positive orientations on the real pieces; fan triangles read as convex hulls). The hexagon-level (1a)/(1b) route of the
  earlier sec. 6.1 is superseded for the Y side by L10 11.5: interiors (I) + contact injectivity (II') + (a) give the
  fill-level statement F directly. The strict-convexity step of the earlier 6.1 is now 11.5 (a).
* Referee 2's (alpha)-(gamma) and the Lemma G list: E1-E3, B1, B2, B4 (written + checks), (alpha_Y), (alpha_P), cross-family
  contacts, (beta3) both walls, (gamma_Y) (all cert), Lemma G itself (written).
* Earlier closures: Lam_Y != 0 (Lean); (H-L') (written, L10 9.1); (S) eliminated (L10 9.2); C4 burning test (Lean, L8
  206e5e5); convexity of R (written, L10 10.2).

**Cited (published).** C1 has been **independently refereed** against the arXiv v2 text (fresh agent, `docs/referee_C1.md`,
scripts `analysis/referee/`). That referee did not line-check the Annals maximality proof; referee 4 later found its gap
(C1(a) below). We use arXiv 1208.4839v2, not the published GAFA version; numbering may differ.
* **C1 Levine-Pegden-Smart, GAFA 2017 (arXiv 1208.4839v2), plus LPS Annals 2017 (arXiv 1309.3267) for (a):**
  * (a) cl Gamma = cl(P-down), i.e. cl Gamma = {t <= 2 + m(z)} with m(z) = sup over circles C of B of
    (r_C - |z - centre_C|). Stated as Thm 1.2 in GAFA; its proof is in LPS Annals (1309.3267). Normalisation is checked
    in L9 NOTES 4.11; the C1 referee confirms M(a,b,c) and the Ford/wall circles in B. It has two halves, used
    differently:
    * (a1) m(C) in Gamma for every circle (odometer existence, Annals secs. 5-9, 10.1-10.4; not line-checked, but no
      defect found; L13 certifies it exactly for Ford q <= 64 and gasket curvature <= 150). Used by the **upper half**.
    * (a2) m(C) not in int Gamma for every circle (maximality). Used only by the **lower half**. **The published proof
      has a gap:** the Prop. 4.3 Claim is false as stated (q = 3 counterexample, L13 `C1a_followup.md`, ad774f6), and
      Lemma 10.5 uses the Ford/Diamond Claims as its base case. Referee 4 re-verified the counterexample mechanically,
      hypotheses included, and classifies it as A against this cited input (`docs/referee_4.md` addendum, 293d115 /
      9ef9116). Referee 5 (versions, errata, possible repair; audit of L13's certificate scripts): **pending**.
      Certified (L13 ad774f6, exact, tile-based and tile-free): Ford q <= 64 (1260 circles), gasket curvature <= 150
      (51 up to symmetry). The statement is believed true and agrees with every certified case, but it is not proved
      for the remaining circles. A finite certified set does not give h (lower_bound_finitary.md sec. 3). An
      exhausting family does (monotone-limit form, sec. 0).
    * Without (a2): Gamma_LPS := {t <= 2 + m(z)} is contained in cl Gamma by (a1), and u* is the Gamma_LPS-solution
      (lower_bound_finitary.md sec. 2).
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

**Numerical-only inputs remaining in the chain:** none. Every [num] item in L6/L10/L11 is a cross-check, not an input.

**Not needed:** the seam laws as hypotheses (u* is defined by the construction; its h is the closed form by
`centre_closure`); a convergence rate; C^{1,alpha} up to the boundary; Cor. 1.4's uniqueness; Kaiser-type rigidity;
any statement about the pillar regime.

---------------------------------------------------------------------------------------------------------------------

## 7. What a referee must check (hand-written steps, highest risk first) -- status: items 1-6 refereed

The certificates (cert) were rerun independently and audited by referee 3b; the written glue (items 1, 3-6) was refereed by
referee 3a. All findings are closed. The list stays as the reading order for any further referee.

1. **Lemma G** (L10 11.3, 11.4). [Refereed: referee 3a, `docs/referee_3a.md`; fixes L10 d2f1c69, 2b7c47d.]
   * Sequential cross-cuts of Q; per cut: simplicity, boundary avoidance and "inside not outside".
   * The theta-curve step; the corner step (R_n shrinks to the corner); the face fix for all three families.
   * Topological, many cases, and new. It consumes exactly the ledger rows S-*, G-*, F and FII-X.
2. **Script-to-object interface of the certificates.** [Refereed: referee 3b, `docs/referee_3b.md` and follow-up 411fd6e; all
   11 cert rows sound; B1, B2 fixed by L11 f2197dd, bb31091, ea39733. Degenerate-fan follow-up (from the Lean
   formalisation): one B, closed by a certified run (`docs/referee_3b_degenerate.md`, 0853b6f; fix L11 251745f).] For each cert row, check that:
   * the script's normalised object (the octagon / pentagon / Minkowski containers, H(r), the eps or (s, q)
     parametrisation) is exactly L10's definition;
   * the real nodes are covered by the parameter set certified. For the Y side: Q = rho_0 tau^{2j} only (L10 Thm 4,
     Lean), with the covering j <= -3, j = -2..3, j >= 4 avoiding Q = 1 and Q = tau^(+-5) (L10 12.5);
   * the Bernstein criteria are sound: `bern2.py` Cert2.positive with exact zero coefficients only, and
     `certify.py`;
   * "every node is an instance" (induction over the tree) is valid.

   This is the most likely place for a silent mismatch.
3. **Y-side (2)** (L11 4.2 with L10 12.6 (a)-(d)) [Refereed: referee 3a; fixes L10 d2f1c69]: fills avoid the seam; connectivity; the component step (needs every
   fill in {xi > 0}, now certified).
4. **Derivation of (II) from S1-S4** (L10 12.5) [Refereed: referee 3a; fixes L10 d2f1c69]: case split by tree position (ancestor, depth 1, depth 2, deeper); the
   step "U_R is the closure of its interior"; the unit-interval separation.
5. **Fill-level reduction F** (L10 11.5) [Refereed: referee 3a; fixes L10 d2f1c69]: (I) + (II') + (a) => closed fills meet only at shared contacts. This includes (a)
   from LPS strict convexity, and the written (II') for seam-P and walls (strips plus strictly decreasing eta).
6. **Lemma T** (L10 7.4, 9.2) [Refereed: referee 3a; fixes L10 d2f1c69]: the arcs Gamma are simple, J_ab is a Jordan curve, and the faces are as stated.
7. **Sec. 4.4 fill matching** (LPS Lemma 7.5 route or L10 Thm 6, plus uniqueness up to a common affine function) and
   **sec. 4.5 corner route** (the Fubini step for Lipschitz Du* along rays).
8. **Theorem I / V, Lemma R, Lemma S** (L9 NOTES 4.0-4.13). Read by referee 2; the verdict was "holds up".
9. **Steps A-C**:
   * A is Lean.
   * B: T1, convergence via half-relaxed limits and comparison. Refereed twice.
   * C: T3, the barrier lemma. Refereed twice.

   Referee 2 raised no open item in A-C.

Cited, and to be accepted or checked against the sources: C1 LPS (refereed once, `docs/referee_C1.md`; in particular the
C^{1,1} extension in Thm 7.2, whose proof in LPS is one sentence, sec. 4.6), C2 CIL, C3 Federer. C1(a)(a2) is not
accepted: its published proof has a gap (referee 4), and the lower half is conditional on it (referee 5 pending).
