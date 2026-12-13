---
title: "The sandpile identity on a rectangle switches from a pillar to a band at aspect ratio 1.3627941399..."
status: "DRAFT (line P1). Not submitted, not posted, not reviewed by any human. See Appendix B."
date: 2026-12-13
---

# The sandpile identity on a rectangle switches from a pillar to a band at aspect ratio 1.3627941399...

*Draft. Written by a Claude session from the repository's notes. Every status label below is taken from the
repository's line notes and referee reports; where those disagree, the weaker claim is used and the conflict is
logged in `docs/paper/ISSUES.md`. No human expert has checked any part of this work.*

## Abstract

On a W x H rectangle of Z^2 with a sink around its boundary, the identity element of the abelian sandpile group has a
block of 2s at its centre. As the rectangle is made taller, the block narrows into a vertical pillar, vanishes, and
reappears as a full-width band. We give a closed form for the aspect ratio at which the band first appears:

    2h = (tau^2 + 2 tau - 1)/(tau^2 + 1) = 1.3627941399...,

the real root of 13x^3 + 23x^2 - 21x - 47, where tau = 1.7148059167... is the real root of 2t^3 - t^2 - 3t - 2.
We prove in Lean, with no hypotheses, that for every width the band first appears at height exactly 2c(W) + 3, where
c(W) is the last nonzero row of an explicit half-strip problem. We prove (with a written proof that cites the
Crandall-Ishii-Lions comparison lemmas) that c(W)/W converges, so the switch ratio exists. We prove that it equals 2h
conditionally on the two halves of Levine, Pegden and Smart's theorem that the maximal integer superharmonic Hessians
are the circles of the Apollonian band packing. As far as we can tell, several of the published proofs behind that
theorem do not work as written. We give small counterexamples and repairs; the repairs are complete except for three
combinatorial statements and some certificate-only hypotheses, each checked by computer up to curvature 150 to 1500,
and a re-proof of a cited tiling lemma. The constant comes from a self-similar corner: a seam between two Ford families
of Apollonian pieces obeys exact local laws on the Farey tree, one shape number survives as the fixed point of an
explicit contraction, and a centre closure gives h. Verified identities up to 24000 x 36000 agree with the closed form,
but we show that the large-grid data pin h only to an interval of width about 4 x 10^-5.

**Contents.** 1 Introduction. 2 Setting and main theorem (with status table). 3 Derivation of the closed form.
4 The proof: switch height, scaling limit, identification. 5 Evidence. 6 Open problems. Appendix A: cited proofs that
do not seem to work as written. Appendix B: how this work was produced. References.

---

## 1. Introduction

### 1.1 The question

Let G be the W x H rectangle in Z^2, with every lattice point outside G collapsed to a sink. A configuration of sand
on G is unstable at a cell holding 4 or more grains; such a cell topples, sending one grain to each neighbour, and
grains sent outside G are lost. The recurrent stable configurations form a finite abelian group under cell-wise
addition followed by stabilisation, the sandpile group of G [Dhar]. Its identity element e is a stable configuration
with values in {0, 1, 2, 3}. It is not the empty configuration, and on large rectangles it shows a striking fractal
pattern.

On a square, e has a solid block of 2s at its centre, about 42% of the side. If the rectangle is made taller, the
block does not widen into a band. It narrows into a vertical pillar, thins to two cells, disappears for two heights,
and then reappears as a horizontal band of 2s spanning the full width. After that, every extra row of height goes
into the band and the two caps above and below it are frozen. This paper is about the aspect ratio at which the band
first appears.

### 1.2 What was known

- The cap-band-cap structure for tall rectangles goes back to Le Borgne and Rossin. In the open (HAL) version of
  their paper that we have read [LBR-HAL], they prove a three-part structure for long side >= (2 + 3 sqrt 2)/2 times
  the short side (about 3.12), with caps of length at most about 1.56 times the short side; the proof uses a stated
  conjecture. The project's original brief attributes to the published version [LBR02] a sharper statement (ratio
  sqrt 2, caps between q/2 and q/sqrt 2, an estimate of about 0.68 q, and a remark that the threshold is unexplained),
  and attributes to Marguin's 1997 thesis [Mar97] the observation of a band for ratio above 1.369. **We have not been
  able to read either source** and report these attributions as second-hand (ISSUES D1).
- Dartois and Magnien [DM03] and Caracciolo, Paoletti and Sportiello [CPS08] study the identity on squares;
  exact recursive formulas are known only for a directed variant [Pao12, CPS08].
- Levine, Pegden and Smart [LPS-GAFA, LPS-Ann] proved that the maximal integer superharmonic matrices are indexed by
  the circles of the Apollonian band packing and related sandpile scaling limits to this structure. Pegden and Smart
  [PS13] proved convergence of the sandpile with cutoff 2 and mention [PS20] an unpublished ansatz of Sportiello for
  the identity on the square.
- Kaiser [Kai26] proved that even square grids have a central square of 2s of positive relative size, and left the
  limit open.
- Melchionna [Mel22] treated the identity on ellipses in the same framework.

A search of the 54 arXiv papers citing [LPS-Ann] found no statement of the switch ratio, its cubic, or the cap
constant.

### 1.3 Results

Let tau = 1.7148059167... be the real root of 2t^3 - t^2 - 3t - 2, and

    h = (tau^2 + 2 tau - 1)/(2(1 + tau^2)) = 0.6813970699...,    2h = 1.3627941399...,

so 2h is the real root of 13x^3 + 23x^2 - 21x - 47. Our results, with their status (Section 2 has the precise
statements):

1. **Exact switch height** [Lean, no hypotheses]. For every width W, the band of 2s first appears at height exactly
   H = 2c(W) + 3, where c(W) is the last nonzero row of a half-strip problem. The caps then have c(W) + 1 rows each.
2. **Existence of the switch ratio** [proved, citing only Crandall-Ishii-Lions]. c(W)/W converges, so the switch
   ratio lim H_switch(W)/W exists.
3. **Its value** [conditional]. If every circle of the Apollonian band packing satisfies the existence half (A1) of
   [LPS-Ann, Thm 1.2], the switch ratio is at most 2h. If in addition every circle satisfies the maximality half (A2),
   it equals 2h. The status of (A1) and (A2) is the subject of Section 2.4 and Appendix A: both are published
   theorems, but as far as we can tell several of the published proofs do not work as written, and our repairs leave
   three combinatorial statements open (computer-certified to curvature 150 to 1500, depending on the statement),
   some certificate-only hypotheses, and a re-proof of a cited tiling lemma.
4. **The derivation** (Section 3). The constant comes from a self-similar corner. The seam between two Ford families
   of Apollonian pieces satisfies a system of exact local laws indexed by the Farey tree; in rotated coordinates one
   shape number survives, the fixed point tau of an explicit contraction; the corner ratio is
   lambda = tau^2/(tau^2 + tau + 1); a centre closure gives h.
5. **Evidence** (Section 5). Verified identities up to 24000 x 36000 agree with the closed form. Of the cap
   predictions written down before the corresponding results were known, all but one were exact and that one was off
   by one row; several were committed after the run had started. We are explicit about what this evidence can and
   cannot distinguish: the large-grid caps pin h only to an interval of width about 4 x 10^-5.

### 1.4 What this paper does not claim

- It does not claim an unconditional proof of the value 2h. Hypotheses (A1) and (A2) are cited published results
  whose proofs, as far as we can tell, need repair; the repair is not finished.
- It does not claim human review. "Refereed" in this paper means checked by a separate Claude session acting as a
  referee (Appendix B). Those sessions can share blind spots with the sessions that wrote the proofs.
- It does not claim that the numerics single out the cubic. They are consistent with it, and they exclude the main
  alternative value of one measured parameter, but values of h within about 4 x 10^-5 predict the same large-grid caps.
- It makes no claim about the authors of [LPS-Ann]: the problems reported in Appendix A are about proofs, not about
  the truth of the theorems, and none has been confirmed by the authors or any other human expert.

### 1.5 Organisation

Section 2 sets up notation and states the main theorem with a status table for every ingredient. Section 3 gives the
derivation of the closed form. Section 4 is the proof architecture: the Lean switch-height theorem, the scaling limit,
and the identification of the limit. Section 5 is the evidence. Section 6 lists open problems. Appendix A records the
cited proofs that do not seem to work as written; Appendix B describes how the work was produced.

---

## 2. Setting and main theorem

### 2.1 The finite problem

Let G = {1, ..., W} x {1, ..., H}. For f : Z^2 -> Z write Lap f(p) = sum over the four neighbours q of p of
(f(q) - f(p)). Let

    U* = the least integer function with U* = 0 off G and Lap U* <= 3 on G.

It exists because the admissible set is nonempty (the zero function), bounded below, and closed under pointwise
minimum. Then e = Lap U* restricted to G is the identity of the sandpile group of G (Theorem 4.1 below; Lean
`sandpile_identity`). Put B(x) = x(x - W - 1), the potential of the full band of 2s: Lap B = 2 on G away from the top
and bottom rows.

**The half-strip problem.** Let v_inf be the least integer function v >= 0 on {1, ..., W} x {1, 2, ...} with
Lap v <= 1 there, with v(x, 0) = x(W + 1 - x) on row 0 and v = 0 on the columns x = 0 and x = W + 1. Let

    c(W) = the index of the last nonzero row of v_inf.

(Lean `capC`, `vinf`, `HalfAdm` in `lines/L8/SandpileL8/Switch.lean`.) The caps of the identity have c(W) + 1 rows
once the band exists (Theorem 4.1).

**The switch height.** H_switch(W) is the least H such that some row y of the W x H identity has U*(., y) = B and
e(., y) = 2 identically. Two thresholds should be kept apart (ISSUES B1): the first H with a row where U* = B is
2c(W) + 2, but at that height those rows still contain a 3, and the band of 2s first appears at 2c(W) + 3.

### 2.2 The continuum objects

Let Gamma_3 be the set of real symmetric 2 x 2 matrices A for which there is an integer function w on Z^2 with
Lap w <= 3 and w(x) >= x.Ax/2 - o(|x|^2). For a symmetric matrix A we use the triple (a, b, c) = (A_11, A_22, A_12)
and map it to the circle with centre (a - b, 2c) and radius a + b - 2.

The **Apollonian band packing** is the packing of the strip between the lines x = -2 and x = 2 generated by the unit
circles centred at (+-1, 2n) together with those lines. For a circle C of the packing, m(C) denotes the corresponding
matrix (the apex of the downward cone over C).

**(A1) Existence.** For every circle C of the band packing, m(C) is in Gamma_3.

**(A2) Maximality.** For every circle C of the band packing, m(C) is not in the interior of Gamma_3.

Together, (A1) and (A2) are the two halves of [LPS-Ann, Thm 1.2] (stated as Thm 1.2 of [LPS-GAFA], proved in
[LPS-Ann]): the closure of Gamma_3 is the union of the downward cones over the circles of the band packing.

Let tau = 1.7148059167... be the real root of 2t^3 - t^2 - 3t - 2 and

    beta = (1 + 2 tau - tau^2)/(2(1 + tau^2)) = 0.1889392312...,
    h    = (tau^2 + 2 tau - 1)/(2(1 + tau^2)) = 0.6813970699....

Then h^2 + beta^2 = 1/2, and 2h = 1.3627941399... is the real root of 13x^3 + 23x^2 - 21x - 47 (Lean `ratio_cubic`,
`h_sq_add_beta_sq`).

### 2.3 Main theorem

**Theorem 1 (switch height; Lean, no hypotheses).** For all W, H >= 1, the W x H identity has a row y with
U*(., y) = B and e(., y) = 2 if and only if H >= 2c(W) + 3. Hence H_switch(W) = 2c(W) + 3, the band of 2s appears
monotonically in H, and for H >= H_switch(W) each cap has exactly c(W) + 1 rows. Moreover c(W) < (W + 1)/sqrt 2 + 1.

**Theorem 2 (the switch ratio exists; proved, citing [CIL92]).** The limit h_inf = lim c(W)/W exists. Consequently
H_switch(W)/W -> 2 h_inf. Moreover 2 h_inf <= sqrt 2 (from Theorem 1), and h_inf >= h_L, where h_L is the cap of an
integrality relaxation that uses no Apollonian input (numerically h_L is about 0.6708; this value is measured, not
certified).

**Theorem 3 (the value; conditional).** Assume the cited results C1(b)-(f) of [LPS-GAFA], C2 of [CIL92] and C3
(Eilenberg's inequality, [Fed69, 2.10.25]), the exact-arithmetic certificates of Section 4.4, and the hand-written
topological assembly of Section 4.4 (Lemma G). Then:

1. (A1) implies h_inf <= h, that is, lim H_switch(W)/W <= 2h.
2. (A1) and (A2) together imply h_inf = h, that is,

        lim_{W -> inf} H_switch(W)/W = 2h = 1.3627941399...,      lim c(W)/W = h.

Theorem 3.2 is the statement that the switch happens at the closed form. Everything that is not unconditional in it is
named: the trust base (cited results, certificates, topology) and the hypotheses (A1), (A2).

**Status of (A1) and (A2) (details in Section 2.4 and Appendix A).** Both are published [LPS-Ann]. As far as we can
tell, the published route to (A1) goes through [LPS-Ann, Lemma 10.3], whose proof fails in three of its four cases,
and the published proof of (A2) has a gap at its base case ([LPS-Ann, Prop. 4.3 Claim], false as stated at
denominator 3). Our repairs prove:

- (A2) for every Ford circle and every diamond circle, using only the growth Lemma 4.1 and the boundary clause of
  Lemma 4.2 of [LPS-Ann] [proved here, given cited X; refereed];
- (A2) for every other circle, given cited [LPS-Ann] inputs that include the lower half of the Lemma 10.3 pattern
  [proved here, given cited X; refereed];
- (A1) and the lower half of Lemma 10.3 for every circle, given three open combinatorial statements (U'), (CJ),
  (EF), several certificate-only hypotheses, and the cited tiling lemma [LPS-Ann, Lemma 7.3], which is being
  re-proved.

Both (A1) and the needed half of Lemma 10.3 are computer-certified for every circle of curvature at most 1500 by
three independent implementations; (A2) is certified for every circle of curvature at most 600 by two independent
programs. So both inequalities of Theorem 3 rest, beyond the trust base, on the same unfinished repair.

**Corollary (square regime; derived, not proved).** Under the derivation of Section 3.10, on square grids the central
block of 2s has side (1 - 1/tau) W + o(W) = 0.4168436 W + o(W). This answers the limit Kaiser [Kai26] left open,
conditionally on the structural hypotheses of that section; we do not claim it as a theorem.

### 2.4 Status of every ingredient

Labels: **[Lean]** machine-checked in Lean 4 with Mathlib, standard axioms only, checked by CI;
**[proved here]** hand-written proof in the repository; **[proved here, given cited X]**;
**[computer-certified: script, range]** exact-arithmetic certificate (rationals, the cubic field Q(tau), interval
signs, Bernstein bounds), rerun from a clean copy with identical log; **[cited]** a published result we use without
re-proving; **[open]**; **[measured]** numerical only. "Ref." names the Claude referee sessions that audited the item
(Appendix B); they are not human referees.

| # | Ingredient | Status | Where / Ref. |
|---|---|---|---|
| 1 | e = Lap U* is the sandpile identity; burning-test characterisation | [Lean] `sandpile_identity`, `burns_iff_odometer_one` (recurrence via Dhar's test; the equivalence with Markov-chain recurrence is not formalised) | `lines/L8/SandpileL8/Burning.lean` |
| 2 | U* >= B (Le Borgne-Rossin) | [Lean] `Ustar_ge_B` | `Identity.lean` |
| 3 | Theorem 1: band of 2s iff H >= 2c(W) + 3; caps frozen; c(W) < (W+1)/sqrt2 + 1 | [Lean] `band_of_twos_iff`, `switch_iff`, `sum_formula`, `e_values`, `cap_lt_sqrt2` | `Switch.lean`; hand proof `lines/L9/NOTES.md` sec. 1 |
| 4 | Step B: U*/L^2 converges to the viscosity solution of D^2u in dGamma_3 (T1) | [proved here, given cited CIL92 Lemma 3.1, Thm 3.2]; ref. twice | `lines/L9/NOTES.md` sec. 2 |
| 5 | Step C: c(W)/W -> h_inf (T3) | [proved here]; ref. twice | `lines/L9/NOTES.md` sec. 3 |
| 6 | LPS-free bound liminf c(W)/W >= h_L | [proved here, given cited CIL92]; value h_L ~ 0.6708 [measured] | `lines/L9/NOTES.md` sec. 5 |
| 7 | Seam algebra: Farey law (`farey_gap`), node map F and tau-uniqueness, wall map psi and lambda, mu, centre closure, cubic | [Lean], with the seam laws and S5 as explicit hypotheses | `Seam.lean`, `Algebra.lean`; `lines/L8/STATUS.md` Phase C |
| 8 | Seam laws from the structural hypotheses S0-S4 | derived; S1-S4 [measured], S5 [measured]; **not used by the proof** | `lines/L7/derivation.md` |
| 9 | The construction u* has cap h (centre closure for the constructed seam) | [Lean] `switch_ratio_of_construction` (unit-interval moments are the construction's definitions) | `lines/L8/STATUS.md` |
| 10 | Seam regularity: strictly 1-Lipschitz graph, Holder parametrisation | [proved here] | `lines/L10/NOTES.md` Thm 1 |
| 11 | Farey contact triangles: universal shape, acute; wall families explicit | [proved here] | `lines/L10/NOTES.md` Thms 2, 3 |
| 12 | Lambda_Y != 0; explicit hexagons; LPS chord rule for every Farey triangle | [Lean] `Lambda.lean`, `Hexagon.lean`, `Hexagon2.lean` | `lines/L10/NOTES.md` Thms 4-6 |
| 13 | C^1 at every Farey and wall contact; corners; P6 | [proved here] | `lines/L9/PROOF.md` 4.2, 4.5 |
| 14 | Matching LPS's gap fill to the constructed outer pieces | [proved here, given cited LPS-GAFA Lemma 7.5, Thm 7.2] | `lines/L9/PROOF.md` 4.4 |
| 15 | C^{1,1} of each gap fill; fill has full measure | [cited] LPS-GAFA Thm 7.2 (one-sentence proof there), Sec. 7.2 | |
| 16 | Disjointness of wall, seam-P and seam-Y hexagons; contact injectivity; side conditions (ledger rows FI-*, FII-*, S-*, G-a*, G-b3*, G-gY) | [computer-certified: `lines/L11/*_proof.py`, `lines/L10/leftwall_beta3.py` etc., all depths by tree self-similarity]; FI-W also [Lean] `lemma_WZ`; ref. R3b | `lines/L9/PROOF.md` 4.2 |
| 17 | Lemma G (tiling of the quadrant), Lemma T, fill reduction F | [proved here] (hand-written topology, no Jordan curve theorem in Mathlib); ref. R3a | `lines/L10/NOTES.md` 7.4, 9.2, 11.3-11.5 |
| 18 | Identification criterion (Theorem I): P1-P6 imply u* = u | [proved here, given cited CIL92, LPS-GAFA Prop. 2.8, Fed69 2.10.25]; ref. R2 | `lines/L9/NOTES.md` 4.0-4.13 |
| 19 | Eilenberg's inequality | [cited]; not checked against Federer's text | ISSUES D4 |
| 20 | Monotone-limit form of the lower bound | [proved here, given LPS geometry] | `lines/L9/lower_bound_finitary.md` |
| 21 | (A2) for Ford circles, all q | [proved here, given cited LPS-Ann Lemma 4.1, boundary clause of 4.2]; ref. R7 | `lines/L13/C1a_ford_repair.md` |
| 22 | (A2) for diamond circles, all k | [proved here]; ref. R7 part D | `analysis/diamond_orch/DIAMOND.md` |
| 23 | (A2) for all other circles | [proved here, given cited LPS-Ann Def. 7.1, Lemmas 7.2, 7.3, Thm 7.4, sec. 9 restriction, Lemma 10.1, existence of g_C, **lower half of Lemma 10.3**, Lap >= 1 on the web]; ref. R8, R9, R11; Lemma 4.4 replaced by Lemma BR' (ref. R8b) | `lines/L20/general_repair.md`, `lines/L21/P1-P3` |
| 24 | (A2) for every circle of curvature <= 600 | [computer-certified: L20 `crosscheck.py` and referee 8's independent code, c <= 600]; to c <= 1500 given the 10.3 pattern | ISSUES F10 |
| 25 | Tile odometers exist for every circle (repaired Annals Lemmas 8.1, 9.6) | [proved here, given cited LPS-Ann Lemma 7.3 (T6) pair-list completeness and L23 9.7]; ref. R14 | `lines/L27/STRINGS.md`, `lines/L23/REPORT.md` 10.6-10.13 |
| 26 | Lemma 10.3 pattern (both halves) for every circle: repair by induction over circles | [proved here, given 27-31 and cited Annals statements]; no analytic step open (R13); ref. R12, R13, R14 | `lines/L24/LAP.md`, `lines/L25/CHAINS.md`, `lines/L26/DF.md`, `lines/L21/JC.md`, `lines/L27/CH.md` |
| 27 | (U') unit squares along a unit-parent seam form one chain | [open]; [computer-certified: `lines/L25/u_check.py`, c <= 1500] | `lines/L25/CHAINS.md` |
| 28 | (CJ) every Ford corner configuration is at an interior junction or centre | [open]; [computer-certified: `lines/L26/cmp_cj.py`, c <= 150] | `lines/L26/DF.md` |
| 29 | (EF) the S-partner subtiles at a JC point are actual pieces | [open]; [computer-certified: c <= 300 at junctions, c <= 150 at depth <= 2] | `lines/L21/JC.md` |
| 30 | (SS) every Ford corner configuration is same-sign; (LE) | (SS) [computer-certified: 58,464/58,464, c <= 150], load-bearing; (LE) [proved for c > 4 given (SS)], c = 4 certified | `lines/L26/DF.md`, R14 sec. 12 |
| 31 | (W2), (DS), (N1), Diamond DIAG steps, Lemma 6.1 (EDGE form) on real tiles | [computer-certified] to c <= 300 (W2), 40/40 (DS), c <= 300 (N1), c <= 1500 (DIAG, 6.1) | ISSUES F6 |
| 32 | LPS-Ann Lemma 7.3 (T6) | [cited]; proof checked line by line, correct with fixable gaps; scope misses Ford circles with a unit parent, now [proved here] for those; full re-proof [open, in progress] | `lines/L23/REPORT.md` 11 |
| 33 | LPS-Ann Lemma 6.1 (used in 7.3) | false as literally stated (Appendix A.7); EDGE version [open, proof in progress] | `lines/L23/REPORT.md` 11.6 |
| 34 | (A1) and the Lemma 10.3 statement for every circle of curvature <= 1500 | [computer-certified: three implementations, L20 `gtiles.py`, referee 8/10 torus toppling, L23 literal construction] | `lines/L9/PROOF.md` header |
| 35 | Closed forms of lambda, mu, beta, h and the cubic | [Lean] (algebra) | `Algebra.lean`, `Seam.lean` |
| 36 | Square-regime constants (square side 1 - 1/tau, pillar slopes) | derived from measured structure; algebra [proved here]; not a theorem | `lines/L7/derivation.md` sec. 7 |

What would make Theorem 3.2 unconditional, given the trust base: proofs of rows 27-31 for all curvatures, the re-proof
of rows 32-33, and then (A1), (A2) follow from rows 21-26.

SECTIONS_PLACEHOLDER
