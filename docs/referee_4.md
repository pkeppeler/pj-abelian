# Referee 4: audit of `lines/L13/C11_extension.md` (Theorem F, the C^{1,1} fill of an acute gap)

Audited: branch `claude/line-L13-citations` at 138c105. Source checked against: LPS, arXiv 1208.4839**v2** (PDF read in
full for secs. 2.2, 4-7; sha256 in `analysis/referee4/rerun_l13.log`; not committed). Scripts and logs:
`analysis/referee4/`. Classes: **A** false, or a gap with no evident fix; **B** real gap with a fix; **C** presentation
or minor.

## Verdict

**No A findings.** Theorem F (F1)-(F4) holds as stated for our gaps. The proof is sound apart from **one B**: the
right-angle/convexity step at the corners in T1. A three-line fix is given below, and I checked it numerically at 50
digits. There are seven C items. After the B fix, L13 does what it claims: it replaces C1(d), C1(e) and C1(f) for
PROOF.md's use. The inputs it still uses are LPS Lemma 4.3 (complete proof in LPS, and re-verified here in both
orientations), the de Rham curve facts (classical), the Lean level-0 data and C1(a).

| # | class | where | finding |
|---|---|---|---|
| B1 | B | sec. 4 T1 (corners); also used in sec. 5 M1 | "by (ii)" does not imply that the corner angle through T is pi/2 rather than 3pi/2. The fix is below. |
| C1 | C | sec. 0, A5, sec. 9 | LPS numbering: "Prop. 4.4" should be Prop. 4.5 (1); "Obs. 6.4" does not exist in v2. The defects themselves are real. |
| C2 | C | sec. 0 statement | The proof reduces to a transported K(omega), which needs the chord rule (B = m(C_0)^-). The setting supplies it only implicitly: through "Ford triple" plus PROOF 4.4 (i), or through sec. 7's Lean chord rule. State it as a hypothesis. |
| C3 | C | sec. 7 "Arcs" vs sec. 9 | Say that our arcs are *defined* as D(x_t, c_s, x_u) with tangent-rule apexes. Otherwise the identification uses LPS Thm 5.5 and sec. 6, contrary to sec. 9. |
| C4 | C | 1.4 (D1)-(D3), sec. 9 item 1 | D1 rests on L12 (unrefereed). Cite de Rham 1947/1959 or LPS Thm 5.5. "D null because rectifiable" can be replaced by "a convex arc is null". |
| C5 | C | scripts | The "right angle" checks in `anchor_exact.py` and `omega_scan.py` test perpendicularity only, not the orientation in B1. `fill_c11_check.py` computes the level-0 apexes from the tangent rule, not from L10's hexagons. |
| C6 | C | A4 / LPS Lemma 7.4 | The matching system has other roots. A4 constructs the right one explicitly and claims no uniqueness: no issue. Note it if "unique" is ever quoted from LPS. |
| C7 | C | sec. 0, LPS defects list | One more LPS misprint of the same kind: in the Claim's setup, "B_i - B_0 = v_i (x) v_i" should be B_i - B_0^-. |

## 1. Statement versus use in PROOF.md

* **sec. 4.4 (iii), rows P2g and P3** need a C^{1,1} fill of R that matches our outer quadratics to first order on dR,
  with Hessians m(C) in dGamma a.e. (F1) gives the matching on every gamma_s. (F2) gives C^{1,1} on cl R with an explicit
  L. (F4) gives D^2 ubar = m(C) a.e. with no singular part, and m(C) in dGamma by C1(a). The circles of
  A^-(C_a, C_m, C_b) are descendants of Ford circles, so they belong to the band packing to which C1(a) applies.
  **Matches.**
* **sec. 4.6 ("no Cantor part")**: (F2) makes D ubar Lipschitz, which gives (F4). **Matches.** This was the one-sentence
  step in LPS.
* **row N0 / C1(f)**: (F3) gives |N| = 0 with an explicit rate (13/15)^k. **Matches.**
* **L10 Lemma T input (A)** (compact convex fill region bounded by three simple arcs that meet only at the contacts):
  T1. **Matches** after B1.
* **Hypotheses against our gaps (sec. 7).** Ford/wall triples are mutually externally tangent proper circles. I checked
  this for the P anchor in every script. The successor is the inner Soddy circle G. The contact triangle is the
  chord-rule triangle up to translation and real scaling, point reflection included (Lean `chord_rule_P/Y`,
  `wall_tangentDir`). A2's B depends only on the Hessians and the points, so our B equals m(G)^-. A3 then gives our
  phi_s = transported standard quadratics + one common affine function. This argument is correct and does replace PROOF
  4.4 (ii) and the transport in 4.4 (iii). Cross-check: the standard configuration for Ford triples gives
  sum_s k_s/k_0 = 1/2 (a line is the other Soddy circle, so k_0 = 2(k_1 + k_2 + k_3)). Hence area(Z) = (3/2) area(T),
  as in L10 Thm 5, and kappa = 8/51 at level 0 for every Farey triple. My anchor value matches: 0.156862745 = 8/51.
* **C2.** Sec. 0's setting restricts to Ford triples, so the statement is right for our use. But the proof works only
  for a *transported K(omega)*, i.e. B = m(C_0)^- (chord rule). The listed hypotheses ("C^1-matched at three
  non-collinear contacts", "LPS arcs") give this only through PROOF 4.4 (i) (the other root of Sol is the line,
  excluded as collinear) or through sec. 7's Lean chord rule. For general mutually tangent triples the reduction fails.
  When the outer Soddy circle K is proper and externally tangent (e.g. curvatures (1, 1, 100)), A1/A3 give a
  C^1-matched non-collinear configuration with B = m(K)^- and a different triangle. Fix: list the chord rule (edge of
  piece s perpendicular to (o_s - o_0)^{1/2}) among Theorem F's hypotheses, with sec. 7 as the place it is verified.

## 2. The proof, step by step

**Sec. 1-2 (algebra).** I checked all of it by hand.
* 1.1: ||M(a, b, c)|| = (|c| + |(a, b)|)/2, and m(C) - m(C)^- = r I. The LPS factor 2 in A^- is a misprint, as stated
  (a reflection across the trace-2 plane needs the factor 1).
* A1: the line-in-quadric argument is correct; with drho = 1 it forces -dz to be the unit vector towards all three
  o_s.
* A2: equivalent to LPS's proof of Lemma 7.5.
* A3: correct.
* A4: correct, including K = -lambda^2/2. My script checks the closed form against the raw 9-equation matching system at
  50 digits (`indep_identities.py`).
* A5: the flip argument is correct, and the bound sin^2 > 1/2 follows from Descartes.

**Sec. 3 (connectedness).**
* K1 (a)-(c): each case reduces to "o_0 lies strictly inside the triangle of centres". Correct.
* K2: Omega = (R_{>0})^3 is convex. Every object depends continuously on omega, including a continuous choice of outward
  normals on a simply connected parameter set (the other choice is a point reflection, under which (ii) and (E) are
  invariant). I also checked invariance of (E) under similarities of the circle plane: translation shifts every
  m(.), m(.)^- and B by the same M(w, 0); scaling acts as m -> I + lambda (m - I) on all of them.
  * (ii): sign constancy from K1(b). Correct.
  * Openness: B'_u is continuous with values in a two-point set Sol = {m(C'_u)^-, m(C_u)^-} whose two elements are
    continuous and never equal, so each equality set is relatively clopen. Correct.
  * **Closedness (the point flagged in sec. 9 (i))**: A2 at omega_n gives (y_s - x_u) perpendicular to
    (o_s - o')^{1/2}, and so on. These conditions are closed. At omega*, the three vectors a, b and a - b lie on three
    pairwise non-parallel lines (o' strictly inside the triangle o_s o_t o_0). So either all three vanish or the points
    are non-collinear, and y_s != x_u because d_s(y_s) > 0. Then B'_u is continuous near omega* and the limit is
    m(C'_u)^-. **Correct, no issue.**
  * Anchor: an exact sympy computation in Q(sqrt 13). I read it line by line. Signs are decided on manifestly signed
    radicals, the equalities are structural zeros, and Lemma 7.5 is solved with a uniqueness assertion. Mutations of
    the anchor script are caught (sec. 4).
* K3: the use of (Med) with C = C_s, C_1 = C_t, C_2 = C_0 and Soddy pair (C_u, C'_u), at both corners u and t, is
  correct. (Med) is needed with S, S' in *either* order. I tested both orientations on 38,882 random configurations
  (`med_check.py`, max error 7e-12; the mutation is caught). The symmetry is also clear from LPS's proof, which only
  chooses which Soddy circle to send to the line.
* Prop. K: steps 1-3 are correct. The apex identities (2x_u + c_s)/3 and X_0 are re-derived independently in my
  `fill_lipschitz.py`, from the tangent rule at every gap to depth 6 (relative error < 1e-7).

**Sec. 4 (topology).**
* **B1.** T1 claims: "By (ii) ... the rays x_u -> x_s and x_u -> x_t lie strictly inside the right angle between the rays
  x_u -> c_t and x_u -> c_s." (ii) places c_s in the wedge {d_s > 0, d_t < 0} at x_u and c_t in {d_t > 0, d_s < 0}.
  Both wedges have opening pi - A_u. The angle swept from ray c_t through T to ray c_s is therefore gamma + A_u + beta,
  with gamma, beta in (0, pi - A_u). Perpendicularity only says this sum is pi/2 **or 3pi/2**, and (ii) alone does not
  exclude 3pi/2 (e.g. A_u = 80 deg, gamma = beta = 95 deg). In that case K_g would be reflex at x_u, and
  Tietze-Nakajima would fail. The perpendicularity checks in the scripts do not see the difference (C5). M1's "beta <
  pi/2 by the right angle of T1" inherits the gap.
  * **Fix** (same style as A5). By Q2, beta is phi/2 or pi - phi/2, with phi = angle o_t o_s o_0. Likewise gamma is
    psi/2 or pi - psi/2, with psi = angle o_s o_t o_0. By A5, A_u = theta_u/2, and phi + psi + theta_u = pi (angles of
    the triangle o_s o_t o_0).
    * Unflipped: the sum is pi/2.
    * One flipped: 3pi/2 - phi or 3pi/2 - psi, which is in {pi/2, 3pi/2} only if phi or psi is 0 or pi. Impossible.
    * Both flipped: 3pi/2 + theta_u. Impossible.
  * Hence beta = phi/2, gamma = psi/2, and the corner angle is pi/2. Verified at 50 digits on 60 triples, with radius
    ratios up to 10^12 and random similarities and reflections of the circle plane (`indep_identities.py`; the
    "orientation" mutation is caught).
* The rest of T1 is correct:
  * T n cap_s = e_s; cap_s n cap_t = {x_u}, separated by ell_t;
  * local convexity at edge points and arc points;
  * the corner picture {y >= f(x), x >= g(y)} once B1 is fixed;
  * Tietze-Nakajima, and dK_g = the Jordan curve.
* T2 is correct:
  * X_0 = sum mu_s y_s with mu_s proportional to |e_s|/t_s > 0;
  * sigma_u lies in Y_u, so sigma_u and sigma_v meet only at y_w;
  * Y minus its vertices lies in g, by the supporting-line argument and strict convexity;
  * the sequential theta-curve cuts are valid (sigma_v's free endpoint y_u lies in the interior of the complementary
    boundary arc, on gamma_u).
* T3 is a correct induction.

**Sec. 5 (areas, kappa).** I re-derived M1-M4 by hand: M2 via R_T = 3 lambda P/(2 k_0); M1 via the law of sines in
Delta_s with sin(phi/2) = k_s/sqrt((k_s + k_t)(k_s + k_0)); M3 via D3 (3/7, same series as LPS Lemma 6.4); M4 by
division. I verified them numerically and independently of D3. area(V_0) and area(cl g) are computed from de Rham
polygons of depth 13 and agree with 4/21 area(T) and (1 + (3/7) S/k_0) area(T) to 1e-7, on 60 triples, at 50 digits.
kappa ranges over [0.133368, 0.158876]. The upper end is equal radii, 0.158876. kappa > 2/15, with infimum 2/15 as one
radius goes to 0. **LPS's remark mu(V) = (4/21) A(triangle) is proved** (M2 + D3), with LPS's triangle = our contact
triangle T. The recursion U_{k+1} <= (13/15) U_k is correct.

**Sec. 6 (the C^{1,1} extension).** Correct, and this is the real content.
* Lemma H: from T1.
* Lemma B: every circle of A^- lies in the closed interstice of the roots, which lies in the disc |z| <= rho. The norms
  ||m(C)|| and ||m(C)^-|| are both <= 1 + rho/2. This covers the filler Hessians B_g = m(successor)^-.
* Fillers: f_g = phi_s on all of Delta_s n {d_t, d_u <= 0}, not only on gamma_s, and on cl g at most one d_i^+ is
  active. So the a.e. Hessian of f_g along any segment in cl g is B_g or m(C_i).
* Theorem E Step 2: a segment meets finitely many strictly convex arcs finitely often, the subintervals each lie in one
  W, and the bounds telescope by continuity at the junctions. This gives the uniform Lipschitz bound **without**
  needing u_k on the non-convex S_k. That is the step LPS skip.
* Step 3 (S*) and Step 4 (dense extension; the second inequality gives differentiability on cl R) are correct.
* Step 5: Lipschitz implies W^{1,infinity}; the interiors int V_C have full measure; so there is no jump or Cantor
  part. **(F4) holds.**

Independent numerical test (`fill_lipschitz.py`, my own implementation of the whole recursion):
* B by least squares at every gap, checked equal to m(C_0)^-;
* y_s as critical points of phi_0 - phi_s;
* apexes from the tangent rule;
* level-0 quadratics transported by a random x -> sigma x + tau with sigma < 0 allowed, plus a random common affine
  function.

Depth 6, for P and Y (-1, -1/2, 0), P (-2/3, -3/5, -1/2) and a generic triple at a random position: both C^{1,1}
inequalities hold along random chords of cl R, and along probe chords in caps aligned with the top eigenvector. The
bound is attained (ratio 1.000000) where m(C_root) is active. Four mutations each make it fail: filler without the
positive part, L -> 0.97 L, a gradient jump of 1e-3 and a value jump of 1e-4. Logs: `fill_lipschitz.log` and
`fill_lipschitz_mutations.log`.

## 3. Claims about LPS (v2), with quotes

* **One-sentence C^{1,1} extension**: real. Sec. 7.1: "Letting U denote the topological closure of S, we can extend the
  limit ū : S → R of the u_k to a C^{1,1} function u : U → R". No uniform bound across pieces is given. Classification
  "gap in the proof, claim true": agreed.
* **Lemma 7.4 misprint**: real. Printed: "ϕ0(x) := ½ xᵗB⁻x + ½ tr(B)|x − X0|²". Its Hessian is B⁻ + tr(B) I, which is
  not B under either reading of A⁻. The proof also writes "tr(Ai) = ai − b", which is inconsistent.
  * C7: the Claim's setup says "vi is the vector for which Bi − B0 = vi ⊗ vi". Only Bi − B0⁻ is rank one.
* **Topology of Thm 7.1 asserted**: real. "Noting that the three Apollonian curves given by the claim bound an
  Apollonian triangle ..."; in sec. 7.2, "Yt is a disjoint union of some open sets Rℓ bordered by three pairwise
  intersecting Apollonian triangles". No argument is given.
* **Selection uses an unproved proposition**: real, but **misnumbered (C1)**. LPS write "part 1 of Proposition 4.5
  implies that △pi pj pk is acute". Prop. 4.5 is introduced with "whose proofs are rather straightforward" and has no
  proof. In v2, 4.4 is a *Remark* (the involution), not a proposition.
* **Sec. 7.2 inputs**: LPS cite "Observations 6.5, 6.6, and 7.6", and use "∠xs xt xu > π/4" with no reference. Obs.
  6.5 is "easily deduced from part 4 of Proposition 4.5" (unproved). **There is no Obs. 6.4 in v2**: 6.4 is the *Lemma*
  (area 4/7), which has a proof. So L13's "Prop. 4.4 and Obs. 6.4, 6.5" should read "Prop. 4.5, Obs. 6.5, 6.6 (and
  Prop. 7.6)". A5's "LPS's uniform acuteness, Obs. 6.4" should read "the unreferenced bound ∠ > π/4 in sec. 7.2". (C1)
* **4/21 unproved**: real. "(It can in fact be shown that µ(Vℓ) = 4/21 A(△0) exactly, but a lower bound suffices for
  our purposes.)" No kappa value is given.
* A^- factor 2: real. "A− = A − 2(tr(A) − 2)I for the reflection of A across the trace-2 plane".

## 4. Scripts

* **Clean rerun** (git archive 138c105, committed logs deleted first): `anchor_exact.py` (2 s), `omega_scan.py` (1 s)
  and `fill_c11_check.py 6` (38 s) all exit 0 with logs **byte-identical** to the committed ones
  (`rerun_l13.log`). The anchor needs sympy, which is not listed as a requirement (trivial).
* **They test what the text says**, with two caveats (C5):
  * the right-angle checks are |cos| = 0 only (see B1);
  * `fill_c11_check.py` builds the level-0 apexes from the tangent rule, not from L10 Thm 5. The level-0 normal form,
    common Q and C^1 contacts *are* checked on L10's actual quadratics. Its Lipschitz test uses L = max Hessian norm
    used, which equals 1 + rho/2 in all 10 cases (a root circle attains it).
* **Mutation tests on L13's own scripts** (`mutate_l13.sh`, log `mutate_l13.log`): 10 out of 10 caught. The mutations
  are:
  * M1 -> k_s/(k_0 + k_s);
  * M2 1/3 -> 1/4;
  * (E) target -> wrong root;
  * apex tangents swapped;
  * kappa formula 3S -> 2S;
  * 2/15 -> 0.134;
  * A5 theta/2 -> theta/2.01;
  * filler without the positive part;
  * L -> 0.97 L;
  * level-0 B -> wrong circle.
* **Independent checks** (written from scratch, no import from `lines/`):
  * `indep_identities.py` (mpmath, 50 digits; 60 triples: our anchor at its actual coordinates, 6 extremes, and random
    radii 10^-6..10^6 with random similarity/reflection). It checks (ii); the corner orientation (B1); A5 and the 45
    deg bound; the normal form; A4 against the raw matching system; [Y]; (E); M1; M2; 4/21 and M3 by polygons; the
    kappa formula; kappa > 2/15; and Lemma B over three recursion levels. **PASS.** All 8 mutations (M1, M2, V0 4/20,
    kappa, selection, apex rotated 0.02 rad, orientation, L -> 0.99 max root norm) **FAIL** as required
    (`indep_mutations.log`).
  * `med_check.py`: (Med) in both orientations. **PASS**; the mutation fails.
  * `fill_lipschitz.py`: see sec. 2. **PASS** at depth 6; 4 out of 4 mutations fail.

## 5. Cited inputs left (sec. 9)

1. **De Rham facts (D1)-(D4)**: correctly stated. D2 and D4 are immediate, and D3's computation is re-done in the text
   and confirmed numerically. D1 (simple, C^1, strictly convex) is cited to L12 Thm 4(a), an unrefereed side line whose
   proof is a sketch. The facts are classical: de Rham 1947 sec. 4, de Rham 1959 Thm I, and LPS Thm 5.5. Containment in
   the control triangle is proved in L13 itself. **C4**: cite the published sources as primary. Zero area of D needs
   only that a convex arc is null, not L12 Lemma 3.
2. **(Med), LPS Lemma 4.3**: correctly stated, symmetric in (S, S') as claimed, with a complete proof in LPS (I checked
   it against the v2 text). Sufficient.
3. **Anchor**: exact and reproducible. Sufficient.
4. **Classical** (Descartes plus the successor's position, Jordan/theta-curve, Tietze-Nakajima, Rademacher):
   correctly stated. Add Q1/Q2 (elementary, verified) and the pasting lemma. Sufficient.
5. **Level-0 identification**: sufficient for our gaps (Lean chord rule, Lean hexagons, P2a). **C3**: sec. 7 should
   state that the construction's fill arcs are *defined* as the de Rham curves with tangent-rule apexes. Then
   "no input rests on LPS Def. 5.1 / Thm 5.5" is true for Theorem F. C1(b) stays cited elsewhere in the ledger (P5,
   Fa, R), so nothing changes there.
6. **C1(a)**: needed and correctly placed.

Nothing missing beyond the B1 fix and C2's explicit hypothesis.

## 6. Recommended edits to L13 (none blocks adoption)

1. T1: replace "By (ii) ..." with the B1 argument. M1's "beta < pi/2" then cites it.
2. Sec. 0: add the chord-rule hypothesis to Theorem F (C2).
3. Fix the LPS numbering (C1), add the Claim misprint (C7), and state the arc definition in sec. 7 (C3).
4. Optionally strengthen the scripts' corner check to the oriented angle (C5).

---

# Addendum (orchestrator's follow-up): `C1f_full_measure.md` and `C1a_hessians.md` at fd397f2

Audited at fd397f2, the commit named by the orchestrator. Scope: the later `C1a_followup.md` (ad774f6) and its
scripts are out of scope (referee 5 audits them) and are not assessed here. The Claim counterexample below is my own
check of the Annals text, which `C1a_hessians.md` sec. 3 discusses. The example Y is the one first written down in
ad774f6; I used it only as a test input. Annals source: arXiv 1309.3267, current version (p. 1
dated May 22, 2014; sha256 in `analysis/referee4/rerun_l13.log`; not committed). Its numbering is Lemma 4.1, Lemma 4.2,
Prop. 4.3 and Lemma 4.4 in sec. 4.2, and Lemma 10.5. This matches the md.

## Summary

| # | class | where | finding |
|---|---|---|---|
| A-cit | **A (cited input, not an L13 error)** | Annals Prop. 4.3 Claim, and Lemma 10.5 through its Case 1 | The Claim is **false as stated**. I re-verified the q = 3 counterexample mechanically, including every hypothesis. Lemma 10.5 (all circles) uses the same scheme with the Ford/Diamond Claims as base case. So the published proof of maximality, i.e. of (a2), has a gap with no evident fix. In PROOF.md this affects (a2) only, hence only the **lower bound** h_inf >= h, for circles not covered by certificates. |
| B-a | B | `C1a_hessians.md` sec. 3 (fd397f2) | It calls Cases 2-3 a "presentation gap". That understates it (see A-cit). Update the fd397f2 text. |
| C-a1 | C | `C1f_full_measure.md`, table rows 7, 9, 10 | LPS v2 numbering is off by one throughout: Obs. 6.4 -> 6.5, Obs. 6.5 -> 6.6, Prop. 4.4 -> 4.5, Lemma 6.3 -> 6.4. Same as C1 above. |
| C-a2 | C | `C1f_full_measure.md` row 10 | "the apex of the three sides is X_0 rather than the centroid" is misleading. **X_0 is the centroid of (y_1, y_2, y_3)**: mu_s is proportional to \|e_s\|/t_s = 2R_T/(lambda P), the same for every s. This agrees with LPS Lemma 6.1. Checked numerically to 1e-15 (float error grows only at extreme radius ratios). |
| C-b1 | C | `C1a_hessians.md` sec. 2 | "Gamma_3 = Gamma_Annals + I": only the inclusion "contains" is shown. The other direction (one-sided versus two-sided witnesses) is not argued. It is not needed, because (a2) is argued directly with one-sided witnesses. Say "contains" or prove equality. |
| C-b2 | C | `ford_odometer_cert.py` docstring | It cites "Lemma 4.3", "Lemma 4.4" and "Prop. 4.5" for what the arXiv text numbers Lemma 4.1, Lemma 4.2 and Prop. 4.3. The md is right. |
| C-b3 | C | Annals Prop. 4.3 Case 3 | "at least two neighbors not in Y and thus Delta 1_Y(x) < -2" should be "<= -2", which is enough. The "at least two" is not justified either (the same diagonal issue as Case 2). |

## (a) `C1f_full_measure.md`

* **LPS sec. 7.2 line by line**: I checked each row against the v2 text.
  * Row 1 (Prop. 7.6) OK.
  * Row 2 (convex boundary of Z, asserted) OK.
  * Row 3 ("Yt = B \ St", B undefined) confirmed.
  * Row 4 (finite-level structure asserted) confirmed: "Yt is a disjoint union of some open sets Rℓ bordered by three
    pairwise intersecting Apollonian triangles".
  * Rows 5, 6 OK.
  * Row 7: LPS write "Observations 6.5, 6.6, and 7.6 now imply that area of each △i is universally bounded relative to
    the area of △0". Obs. 6.5 rests on "part 4 of Proposition 4.5" and Obs. 6.6 on Prop. 4.5 (1). Prop. 4.5 has no
    proof ("whose proofs are rather straightforward"). The point that Obs. 6.5 concerns the vertex triangle of one
    Apollonian triangle, not the contact triangle △0, is fair: LPS need the separately asserted "∠xs xt xu > π/4" for
    △0.
  * Row 8 confirmed (no argument given).
  * Row 11: the 4/21 remark is confirmed unproved.
  * Row 12: "µ(Yt) = (1 − κ)^{t−1} µ(Y1)" is confirmed as a typo for "<=".
* **Classification "structure right, claim true; unproved inputs bypassed by exact identities"**: agreed.
* **Identities**: area(Delta_s)/area(T) = k_s/k_0, area(V)/area(T) = 4/21 and kappa = 4k_0/(3(7k_0 + 3 sum k)) > 2/15.
  All verified by hand and at 50 digits, area(V) and area(gap) directly from de Rham polygons (sec. 2 above,
  `indep_identities.py`).
* **Ford-root value**: k_0 = 4(q_a^2 + q_a q_b + q_b^2) = 2(k_1 + k_2 + k_3), so kappa_root = 8/51. Correct; my anchor
  gives 0.156862745 = 8/51.

**Verdict (a): sound. No A or B; C-a1 and C-a2 only.**

## (b) `C1a_hessians.md` and `ford_odometer_cert.py`

**Normalisation.**
* Annals (1.3): A_C = (1/2)[[r + x1, x2], [x2, r − x1]] = M(x1, x2, r). So m(C) = M(x1, x2, r + 2) = A_C + I, with the
  same circle. Confirmed by hand, and exactly in `annals_ford_check.py` for all 490 Ford circles.
* e(x) = x1(x1 − 1)/2 + x2(x2 − 1)/2 is integer-valued, has Lap e = 2 and Hessian I.
* (a1): g_C + e is a two-sided Gamma_3 witness. Correct.
* (a2) from maximality with one-sided witnesses: I checked every step.
  * g_C − q_{A_C} is linear plus L_C-periodic. Use the cocycle with x in L: it is additive on L.
  * So w − e − g_C >= (eps/2)|x|^2 − o(|x|^2) − O(|x|), which is bounded below and unbounded.
  * Adding an integer constant then contradicts maximality.
* **Correct.** See C-b1 on the set-equality wording.

**Claimed Annals defects.**
* **Prop. 4.3 reduction.** The printed line is "If X̃ is the complement of any connected component of X^C, then
  ∆1_X̃ ≤ ∆1_X".
  * It is **false pointwise**. At a point of X next to a removed component, the left side is larger. Example in the
    script: q = 8, X^C = {(3,3), (5,5)}, z = (5,4): ∆1_X̃(z) = 0 > −1 = ∆1_X(z).
  * L13's repair is correct. On K, the neighbours of K lie in K or X, so ∆1_K = ∆1_{X^C} there. Off K,
    ∆(g − 1_K) <= ∆g <= 1. X̃ is still infinite and connected, because every component of X^C borders X.
  * I checked the repaired implication on all 1 + 2 point configurations in a 6 x 6 window of g_{3,8}.
  * **Misstatement, claim true: agreed (C for Annals).**
* **The Claim, Cases 2-3.**
  * The "presentation gap" is real. ∂Y uses |x − y| < 2, so a point whose only outside neighbour is diagonal has
    ∆1_Y(x) = 0, and Case 2's "∆(g − 1_Y)(x) > 1" fails. C-b3 is the off-by-one in Case 3.
  * But the defect is worse. **The Claim is false as stated.** Take p/q = 1/3 and Y = {(2,2), (3,2), (3,3), (2,3)}.
    The script checks every hypothesis mechanically: subset of [0,3]^2, simply connected, meets [1,2]^2, part outside
    [1,2]^2 connected, meets only E_2. Yet ∆g(2,2) − ∆1_Y(2,2) = −2 − (−2) = 0, which is not > 1.
  * Lemma 10.5, for all circles, says "by the proofs of Proposition 4.3 and Proposition 4.7, we may assume that C is
    neither a Ford nor a Diamond circle". Its Case 1 then appeals to "the corresponding results for Ford and Diamond
    circles in Proposition 4.3 and Proposition 4.7", and its Case 2 has the same ∂Y issue.
  * So the published maximality proof is incomplete for every circle. The statement actually used (finite rigidity
    for Y inside the tile interior) is not refuted, and is certified where checked.
  * **A, against the cited input (A-cit), and B against fd397f2's wording (B-a).**

**Certificate (`ford_odometer_cert.py 40`, 490 Ford circles).**
* Rerun from `git archive fd397f2` with the log deleted first: exit 0 in 118 s, log **byte-identical**.
* I read the script. It builds the tile from Lemma 4.1's five prescriptions and asserts consistency. It extends by the
  cocycle with g|_L = q_A + lambda.v. The fundamental domain [0, q−1]^2 of L = <(0,q), (q,q1)> is correct.
* Lap g <= 1 is checked on [−1, q]^2, which suffices because Lap g is L-periodic. Lap = 1 is checked on the tile
  boundary.
* Rigidity is computed as the greatest valid Y in [1, q−1]^2 by peeling violators. This is valid because valid sets
  are closed under union. It covers **all** subsets of the interior, which is what the moreover clause needs.
  * The web of translated tile boundaries is connected and carries Lap = 1, so X^C avoids it.
  * Each component of X^C then lies in one translated interior.
  * Annals Lemma 4.4 (rigidity implies maximality): I read its proof, and it is complete.
* Witnesses: P_c = A_pq + I and top wall = A_pq + diag(0, 2), with Lap <= 3 checked on a period. Y_c and the left wall
  are coordinate swaps, and integer shifts p -> p + q add x1 x2. All correct.
* **Independent reimplementation** (`annals_ford_check.py`, written from the Annals text). It extends the tile by BFS
  with Lemma 4.1's three translation rules rather than a cocycle formula, and checks the cocycle exactly on lattice
  vectors. It also verifies Lemma 4.2's "moreover" clause (Lap = 1, 0, −2 on 2, 3, 4 of the ∂E_i) at every interior
  point. **490 out of 490 PASS.**
* Mutations:
  * peeling with Lap g − 1 leaves a nonempty set for 45 of the 46 circles with q <= 12 (the exception is q = 1, whose
    interior is empty), so the check fails as required;
  * the same mutation in L13's script also fails (`mutate_l13.log`).

**Verdict (b).**
* The normalisation, the (a2)-from-maximality argument, the reduction repair and the q <= 40 certificate are sound.
* The C1(a) status in PROOF.md must reflect A-cit: (a2) for Ford circles with q > 40 and for all
  uncertified gasket circles rests on a published proof that is invalid as written.
* That conditions the **lower bound** of the Main Theorem only. The upper bound needs only (a1).
