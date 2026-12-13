
# The sandpile identity on a rectangle switches from a pillar to a band at aspect ratio $1.3627941399\ldots$

> **Disclaimer.** Hobby project by a non-mathematician. Nearly all the work, including every 'referee' check, was done by Claude (AI) sessions. Nothing here has been reviewed by a human expert.

*Draft. Written by a Claude session from the repository's notes. Every status label below is taken from the
repository's line notes and referee reports; where those disagree, the weaker claim is used and the conflict is
logged in `docs/paper/ISSUES.md`. No human expert has checked any part of this work.*

## Abstract

On a $W\times H$ rectangle of $\mathbb{Z}^2$ with a sink around its boundary, the identity element of the abelian sandpile group has a
block of 2s at its centre. As the rectangle is made taller, the block narrows into a vertical pillar, vanishes, and
reappears as a full-width band. We give a closed form for the aspect ratio at which the band first appears:

$$2h=\frac{\tau^2+2\tau-1}{\tau^2+1}=1.3627941399\ldots,$$

the real root of $13x^3+23x^2-21x-47$, where $\tau=1.7148059167\ldots$ is the real root of $2t^3-t^2-3t-2$.
We prove in Lean, with no hypotheses, that for every width the band first appears at height exactly $2c(W)+3$, where
$c(W)$ is the last nonzero row of an explicit half-strip problem. We prove (with a written proof that cites the
Crandall-Ishii-Lions comparison lemmas) that $c(W)/W$ converges, so the switch ratio exists. We prove that it equals $2h$
conditionally on the two halves of Levine, Pegden and Smart's theorem that the maximal integer superharmonic Hessians
are the circles of the Apollonian band packing. As far as we can tell, several of the published proofs behind that
theorem do not work as written. We give small counterexamples and repairs; the repairs are complete except for four
combinatorial statements that are checked by computer (to curvature 600) but not yet proved, the base cases of a
re-proved tiling lemma (finite tables, checked to curvature 1500), and referee audits of some recent proofs. The constant comes from a self-similar corner: a seam between two Ford families
of Apollonian pieces obeys exact local laws on the Farey tree, one shape number survives as the fixed point of an
explicit contraction, and a centre closure gives $h$. Verified identities up to $24000\times36000$ agree with the closed form,
but we show that the large-grid data pin $h$ only to an interval of width about $4\times10^{-5}$.

**Contents.** 1 Introduction. 2 Setting and main theorem (with status table). 3 Derivation of the closed form.
4 The proof: switch height, scaling limit, identification. 5 Evidence. 6 Open problems. Appendix A: cited proofs that
do not seem to work as written. Appendix B: how this work was produced. References.

---

## 1. Introduction

### 1.1 The question

Let $G$ be the $W\times H$ rectangle in $\mathbb{Z}^2$, with every lattice point outside $G$ collapsed to a sink. A configuration of sand
on $G$ is unstable at a cell holding 4 or more grains; such a cell topples, sending one grain to each neighbour, and
grains sent outside $G$ are lost. The recurrent stable configurations form a finite abelian group under cell-wise
addition followed by stabilisation, the sandpile group of $G$ [Dhar]. Its identity element $e$ is a stable configuration
with values in $\{0,1,2,3\}$. It is not the empty configuration, and on large rectangles it shows a striking fractal
pattern.

On a square, $e$ has a solid block of 2s at its centre, about 42% of the side. If the rectangle is made taller, the
block does not widen into a band. It narrows into a vertical pillar, thins to two cells, disappears for two heights,
and then reappears as a horizontal band of 2s spanning the full width. After that, every extra row of height goes
into the band and the two caps above and below it are frozen. This paper is about the aspect ratio at which the band
first appears.

### 1.2 What was known

- Le Borgne and Rossin [LBR02] proved the cap-band-cap structure for tall rectangles. In their notation (a
  $p\times q$ grid with $p$ the long side), Theorem 7 (p. 783) states that for $p\ge q\sqrt2$ the identity has three
  parts, the two extremal ones of size $k\times q$ with $q/2<k<q/\sqrt2$, the central one filled with 2s. In their
  conclusion they report experiments suggesting caps "near $0.68q$" (p. 788), conjecture that the borders of the
  pseudo-triangles are parabolas, and describe the flip from the central square to the strip, writing that "there is
  no known explanation of this threshold" (p. 789). They cite Marguin's 1997 thesis [Mar97, p. 48] for the conjecture
  that rectangles with $p/q\ge1.369$ have a central zone of 2s (p. 776; paraphrased as $p\ge1.36q$ in their sec. 4).
  We have not read Marguin's thesis; 1.369 is quoted via [LBR02]. It is consistent with finite-size data: the switch
  ratio at width $W$ is about $1.3628+2.5/W$, about 1.369 near $W=400$. (An earlier open version of the paper,
  [LBR-HAL], is a different and weaker text; ISSUES D1.)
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
constant. Since [Mar97] was not available to us, the claim is only that we did not find it in what we read.

### 1.3 Results

Let $\tau=1.7148059167\ldots$ be the real root of $2t^3-t^2-3t-2$, and

$$h=\frac{\tau^2+2\tau-1}{2(1+\tau^2)}=0.6813970699\ldots,\qquad 2h=1.3627941399\ldots,$$

so $2h$ is the real root of $13x^3+23x^2-21x-47$. Our results, with their status (Section 2 has the precise
statements):

1. **Exact switch height** [Lean, no hypotheses]. For every width $W$, the band of 2s first appears at height exactly
   $H=2c(W)+3$, where $c(W)$ is the last nonzero row of a half-strip problem. The caps then have $c(W)+1$ rows each.
2. **Existence of the switch ratio** [proved, citing only Crandall-Ishii-Lions]. $c(W)/W$ converges, so the switch
   ratio $\lim H_{\mathrm{switch}}(W)/W$ exists.
3. **Its value** [conditional]. If every circle of the Apollonian band packing satisfies the existence half (A1) of
   [LPS-Ann, Thm 1.2], the switch ratio is at most $2h$. If in addition every circle satisfies the maximality half (A2),
   it equals $2h$. The status of (A1) and (A2) is the subject of Section 2.4 and Appendix A: both are published
   theorems, but as far as we can tell several of the published proofs do not work as written, and our repairs leave
   four combinatorial statements open (Section 2.4, rows 28-31; each computer-certified to curvature 600) and the
   base cases of our re-proof of a cited tiling lemma (finite tables, certified to curvature 1500; row 32). Several
   of the newest repair proofs are not yet refereed.
4. **The derivation** (Section 3). The constant comes from a self-similar corner. The seam between two Ford families
   of Apollonian pieces satisfies a system of exact local laws indexed by the Farey tree; in rotated coordinates one
   shape number survives, the fixed point $\tau$ of an explicit contraction; the corner ratio is
   $\lambda=\tau^2/(\tau^2+\tau+1)$; a centre closure gives $h$.
5. **Evidence** (Section 5). Verified identities up to $24000\times36000$ agree with the closed form. Of the cap
   predictions written down before the corresponding results were known, all but one were exact and that one was off
   by one row; several were committed after the run had started. We are explicit about what this evidence can and
   cannot distinguish: the large-grid caps pin $h$ only to an interval of width about $4\times10^{-5}$.

### 1.4 What this paper does not claim

- It does not claim an unconditional proof of the value $2h$. Hypotheses (A1) and (A2) are cited published results
  whose proofs, as far as we can tell, need repair; the repair is not finished.
- It does not claim human review. "Refereed" in this paper means checked by a separate Claude session acting as a
  referee (Appendix B). Those sessions can share blind spots with the sessions that wrote the proofs.
- It does not claim that the numerics single out the cubic. They are consistent with it, and they exclude the main
  alternative value of one measured parameter, but values of $h$ within about $4\times10^{-5}$ predict the same large-grid caps.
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

Let $G=\{1,\ldots,W\}\times\{1,\ldots,H\}$. For $f:\mathbb{Z}^2\to\mathbb{Z}$ write $\Delta f(p)$ = sum over the four neighbours $q$ of $p$ of
$(f(q)-f(p))$. Let

$$U^*=\text{the least integer function with } U^*=0 \text{ off } G \text{ and } \Delta U^*\le 3 \text{ on } G.$$

It exists because the admissible set is nonempty (the zero function), bounded below, and closed under pointwise
minimum. Then $e=\Delta U^*$ restricted to $G$ is the identity of the sandpile group of $G$ (Theorem 4.1 below; Lean
`sandpile_identity`). Put $B(x)=x(x-W-1)$, the potential of the full band of 2s: $\Delta B=2$ on $G$ away from the top
and bottom rows.

**The half-strip problem.** Let $v_\infty$ be the least integer function $v\ge0$ on $\{1,\ldots,W\}\times\{1,2,\ldots\}$ with
$\Delta v\le1$ there, with $v(x,0)=x(W+1-x)$ on row 0 and $v=0$ on the columns $x=0$ and $x=W+1$. Let

$$c(W)=\text{the index of the last nonzero row of } v_\infty.$$

(Lean `capC`, `vinf`, `HalfAdm` in `lines/L8/SandpileL8/Switch.lean`.) The caps of the identity have $c(W)+1$ rows
once the band exists (Theorem 4.1).

**The switch height.** $H_{\mathrm{switch}}(W)$ is the least $H$ such that some row $y$ of the $W\times H$ identity has $U^*(\cdot,y)=B$ and
$e(\cdot,y)=2$ identically. Two thresholds should be kept apart (ISSUES B1): the first $H$ with a row where $U^*=B$ is
$2c(W)+2$, but at that height those rows still contain a 3, and the band of 2s first appears at $2c(W)+3$.

### 2.2 The continuum objects

Let $\Gamma_3$ be the set of real symmetric $2\times2$ matrices $A$ for which there is an integer function $w$ on $\mathbb{Z}^2$ with
$\Delta w\le3$ and $w(x)\ge x\cdot Ax/2-o(|x|^2)$. For a symmetric matrix $A$ we use the triple $(a,b,c)=(A_{11},A_{22},A_{12})$
and map it to the circle with centre $(a-b,2c)$ and radius $a+b-2$.

The **Apollonian band packing** is the packing of the strip between the lines $x=-2$ and $x=2$ generated by the unit
circles centred at $(\pm1,2n)$ together with those lines. For a circle $C$ of the packing, $m(C)$ denotes the corresponding
matrix (the apex of the downward cone over $C$).

**(A1) Existence.** For every circle $C$ of the band packing, $m(C)$ is in $\Gamma_3$.

**(A2) Maximality.** For every circle $C$ of the band packing, $m(C)$ is not in the interior of $\Gamma_3$.

Together, (A1) and (A2) are the two halves of [LPS-Ann, Thm 1.2] (stated as Thm 1.2 of [LPS-GAFA], proved in
[LPS-Ann]): the closure of $\Gamma_3$ is the union of the downward cones over the circles of the band packing.

Let $\tau=1.7148059167\ldots$ be the real root of $2t^3-t^2-3t-2$ and

$$\beta=\frac{1+2\tau-\tau^2}{2(1+\tau^2)}=0.1889392312\ldots,\qquad h=\frac{\tau^2+2\tau-1}{2(1+\tau^2)}=0.6813970699\ldots$$

Then $h^2+\beta^2=1/2$, and $2h=1.3627941399\ldots$ is the real root of $13x^3+23x^2-21x-47$ (Lean `ratio_cubic`,
`h_sq_add_beta_sq`).

### 2.3 Main theorem

**Theorem 1 (switch height; Lean, no hypotheses).** For all $W,H\ge1$, the $W\times H$ identity has a row $y$ with
$U^*(\cdot,y)=B$ and $e(\cdot,y)=2$ if and only if $H\ge2c(W)+3$. Hence $H_{\mathrm{switch}}(W)=2c(W)+3$, the band of 2s appears
monotonically in $H$, and for $H\ge H_{\mathrm{switch}}(W)$ each cap has exactly $c(W)+1$ rows. Moreover $c(W)<(W+1)/\sqrt2+1$.

**Theorem 2 (the switch ratio exists; proved, citing [CIL92]).** The limit $h_\infty=\lim c(W)/W$ exists. Consequently
$H_{\mathrm{switch}}(W)/W\to2h_\infty$. Moreover $2h_\infty\le\sqrt2$ (from Theorem 1), and $h_\infty\ge h_L$, where $h_L$ is the cap of an
integrality relaxation that uses no Apollonian input (numerically $h_L$ is about 0.6708; this value is measured, not
certified).

**Theorem 3 (the value; conditional).** Assume the cited results C1(b)-(f) of [LPS-GAFA], C2 of [CIL92] and C3
(Eilenberg's inequality, [Fed69, 2.10.25]), the exact-arithmetic certificates of Section 4.4, and the hand-written
topological assembly of Section 4.4 (Lemma G). Then:

1. (A1) implies $h_\infty\le h$, that is, $\lim H_{\mathrm{switch}}(W)/W\le2h$.
2. (A1) and (A2) together imply $h_\infty=h$, that is,

$$\lim_{W\to\infty}\frac{H_{\mathrm{switch}}(W)}{W}=2h=1.3627941399\ldots,\qquad \lim_{W\to\infty}\frac{c(W)}{W}=h.$$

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
- (A1) and the lower half of Lemma 10.3 for every circle, given four statements that are computer-certified but not
  yet proved: (R1) at the first level, (R2) with its Ford end case, the entry step at Diamond tiles (three of its
  five families proved), and the base cases (rows 28-31); and given the re-proof of [LPS-Ann, Lemma 7.3], which
  stands modulo its base cases at Ford and Diamond tiles (finite tables, refereed with write-up fixes; row 32).
  Several recent proofs used here are still under referee audit (row 27).

Both (A1) and the needed half of Lemma 10.3 are computer-certified for every circle of curvature at most 1500 by
three independent implementations; (A2) is certified for every circle of curvature at most 600 by two independent
programs. So both inequalities of Theorem 3 rest, beyond the trust base, on the same unfinished repair.

**Corollary (square regime; derived, not proved).** Under the derivation of Section 3.10, on square grids the central
block of 2s has side $(1-1/\tau)W+o(W)=0.4168436\,W+o(W)$. This answers the limit Kaiser [Kai26] left open,
conditionally on the structural hypotheses of that section; we do not claim it as a theorem.

### 2.4 Status of every ingredient

Labels: **[Lean]** machine-checked in Lean 4 with Mathlib, standard axioms only, checked by CI;
**[proved here]** hand-written proof in the repository; **[proved here, given cited X]**;
**[computer-certified: script, range]** exact-arithmetic certificate (rationals, the cubic field $\mathbb{Q}(\tau)$, interval
signs, Bernstein bounds), rerun from a clean copy with identical log; **[cited]** a published result we use without
re-proving; **[open]**; **[measured]** numerical only. "Ref." names the Claude referee sessions that audited the item
(Appendix B); they are not human referees.

| # | Ingredient | Status | Where / Ref. |
|---|---|---|---|
| 1 | $e=\Delta U^*$ is the sandpile identity; burning-test characterisation | [Lean] `sandpile_identity`, `burns_iff_odometer_one` (recurrence via Dhar's test; the equivalence with Markov-chain recurrence is not formalised) | `lines/L8/SandpileL8/Burning.lean` |
| 2 | $U^*\ge B$ (Le Borgne-Rossin) | [Lean] `Ustar_ge_B` | `Identity.lean` |
| 3 | Theorem 1: band of 2s iff $H\ge2c(W)+3$; caps frozen; $c(W)<(W+1)/\sqrt2+1$ | [Lean] `band_of_twos_iff`, `switch_iff`, `sum_formula`, `e_values`, `cap_lt_sqrt2` | `Switch.lean`; hand proof `lines/L9/NOTES.md` sec. 1 |
| 4 | Step B: $U^*/L^2$ converges to the viscosity solution of $D^2u\in\partial\Gamma_3$ (T1) | [proved here, given cited CIL92 Lemma 3.1, Thm 3.2]; ref. twice | `lines/L9/NOTES.md` sec. 2 |
| 5 | Step C: $c(W)/W\to h_\infty$ (T3) | [proved here]; ref. twice | `lines/L9/NOTES.md` sec. 3 |
| 6 | LPS-free bound $\liminf c(W)/W\ge h_L$ | [proved here, given cited CIL92]; value $h_L\approx0.6708$ [measured] | `lines/L9/NOTES.md` sec. 5 |
| 7 | Seam algebra: Farey law (`farey_gap`), node map $F$ and $\tau$-uniqueness, wall map $\psi$ and $\lambda$, $\mu$, centre closure, cubic | [Lean], with the seam laws and S5 as explicit hypotheses | `Seam.lean`, `Algebra.lean`; `lines/L8/STATUS.md` Phase C |
| 8 | Seam laws from the structural hypotheses S0-S4 | derived; S1-S4 [measured], S5 [measured]; **not used by the proof** | `lines/L7/derivation.md` |
| 9 | The construction $u^*$ has cap $h$ (centre closure for the constructed seam) | [Lean] `switch_ratio_of_construction` (unit-interval moments are the construction's definitions) | `lines/L8/STATUS.md` |
| 10 | Seam regularity: strictly 1-Lipschitz graph, Holder parametrisation | [proved here] | `lines/L10/NOTES.md` Thm 1 |
| 11 | Farey contact triangles: universal shape, acute; wall families explicit | [proved here] | `lines/L10/NOTES.md` Thms 2, 3 |
| 12 | $\Lambda_Y\ne0$; explicit hexagons; LPS chord rule for every Farey triangle | [Lean] `Lambda.lean`, `Hexagon.lean`, `Hexagon2.lean` | `lines/L10/NOTES.md` Thms 4-6 |
| 13 | $C^1$ at every Farey and wall contact; corners; P6 | [proved here] | `lines/L9/PROOF.md` 4.2, 4.5 |
| 14 | Matching LPS's gap fill to the constructed outer pieces | [proved here, given cited LPS-GAFA Lemma 7.5, Thm 7.2] | `lines/L9/PROOF.md` 4.4 |
| 15 | $C^{1,1}$ of each gap fill; fill has full measure | [cited] LPS-GAFA Thm 7.2 (one-sentence proof there), Sec. 7.2 | |
| 16 | Disjointness of wall, seam-P and seam-Y hexagons; contact injectivity; side conditions (ledger rows FI-*, FII-*, S-*, G-a*, G-b3*, G-gY) | [computer-certified: `lines/L11/*_proof.py`, `lines/L10/leftwall_beta3.py` etc., all depths by tree self-similarity]; FI-W also [Lean] `lemma_WZ`; ref. R3b | `lines/L9/PROOF.md` 4.2 |
| 17 | Lemma G (tiling of the quadrant), Lemma T, fill reduction F | [proved here] (hand-written topology, no Jordan curve theorem in Mathlib); ref. R3a | `lines/L10/NOTES.md` 7.4, 9.2, 11.3-11.5 |
| 18 | Identification criterion (Theorem I): P1-P6 imply $u^*=u$ | [proved here, given cited CIL92, LPS-GAFA Prop. 2.8, Fed69 2.10.25]; ref. R2 | `lines/L9/NOTES.md` 4.0-4.13 |
| 19 | Eilenberg's inequality | [cited]; not checked against Federer's text | ISSUES D4 |
| 20 | Monotone-limit form of the lower bound | [proved here, given LPS geometry] | `lines/L9/lower_bound_finitary.md` |
| 21 | (A2) for Ford circles, all $q$ | [proved here, given cited LPS-Ann Lemma 4.1, boundary clause of 4.2]; ref. R7 | `lines/L13/C1a_ford_repair.md` |
| 22 | (A2) for diamond circles, all $k$ | [proved here]; ref. R7 part D | `analysis/diamond_orch/DIAMOND.md` |
| 23 | (A2) for all other circles | [proved here, given cited LPS-Ann Def. 7.1, Lemmas 7.2, 7.3, Thm 7.4, sec. 9 restriction, Lemma 10.1, existence of $g_C$, **lower half of Lemma 10.3**, $\Delta\ge1$ on the web]; ref. R8, R9, R11; Lemma 4.4 replaced by Lemma BR' (ref. R8b) | `lines/L20/general_repair.md`, `lines/L21/P1-P3` |
| 24 | (A2) for every circle of curvature $\le600$ | [computer-certified: L20 `crosscheck.py` and referee 8's independent code, $c\le600$]; to $c\le1500$ given the 10.3 pattern | ISSUES F10 |
| 25 | Tile odometers exist for every circle (repaired Annals Lemmas 8.1, 9.6) | [proved here, given the Lemma 7.3 re-proof (row 32; T6 in the edge sense the proof uses is proved within the Ford base table) and L23 9.7]; ref. R14 | `lines/L27/STRINGS.md`, `lines/L23/REPORT.md` 10.6-10.13 |
| 26 | Lemma 10.3 pattern (both halves) for every circle: re-proof by induction over circles | [proved here, given rows 28-31, the Lemma 7.3 re-proof (row 32) and cited Annals statements]; no analytic step open (R13); ref. R12, R13, R14 | `lines/L24/LAP.md`, `lines/L25/CHAINS.md`, `lines/L26`, `lines/L21/JC.md`, `lines/L27` |
| 27 | Earlier chain statements: (U'), (M), K2, (DF) with (DF-a), (N1), the generic half of (EF), (W2), (PA_1), (SS), (LE), (DS) | [proved here] or follow from rows 28-31; (SS), (LE), (DS), (DF-a), (M), (W2) and the unit-circle step are **still under referee audit** | README 8ba3aea, `lines/L21`, `lines/L24`-`L27` |
| 28 | (R1): a junction point of the parent level never reappears as a junction point inside a child tile's own triangulation | general (R1) [proved here, given its first-level case]; first-level case **[open]**, [computer-certified: 1832/1832 base states, $c\le600$]; owner L24 | `lines/L24` |
| 29 | (R2): each three-tile junction has a successor of the same shape one level down, including the Ford-tile end case (EF-4) | **[open]**; [computer-certified: exact piece-by-piece matcher, 3264 matched and 1776 Ford and Diamond end cases, $c\le600$], using for about half the circles the reflection relabelling of row 32; partly proved, **volatile** (changed several times on 2026-12-13; L23 M53, refereed by R15 round 2: PASS for (F2), Proposition A and Lemma B, with fix L23-A pending, which restates Proposition A in local form because 348 of the rows use it locally): at $c\le600$, the 2576 rows of types T5 and odd-$s$ T4 satisfy the canonical (R2), [proved here] for circles with no unit parent in the Annals orientation, and [proved here, given P4, computer-certified to 600] for circles with one unit parent and in the mirror orientation (`lines/L23/REPORT.md` 11.11, 11.18); inputs: the induction hypothesis, Lemma 6.1 in edge form, (F2), RING, input (a), Lemma B; the 3400 even-$s$ T4 rows: canonical form [computer-certified], weak form [proved here] for 3092 of them, the bridge from weak to canonical failed (L21 JC 2.45), and a local corner lemma (L21) or a nesting lemma $c\subseteq Y$ (L23 11.18) are the candidate routes; the Ford/Diamond end case (EF-4) [open]; owner L23 | `lines/L23` |
| 30 | The entry step at Diamond tiles | **[open]** in general; [computer-certified: 288/288, $c\le600$]; of its five families, DDU and DFU [proved here], DUg [proved here, given a certified witness table, 384/384 to $c\le1500$], DDg and Dgg [open]; owner L27 | `lines/L27` |
| 31 | Base cases at Ford tiles, Diamond tiles and the centre | **[open]**; [computer-certified] (the Ford case to $c\le600$); the Ford case is reduced to one direction statement; owner L21 | `lines/L21` |
| 32 | LPS-Ann Lemma 7.3 (with T6), re-proved | [proved here] (written), with Lemma 6.1 in the edge form and T6 inside a joint induction, **modulo the base cases at Ford and Diamond tiles**. The circular step found in the proof of Claim 7.9 is fixed through a local statement about two tiles sharing an edge next to a third, [proved here] symbolically in all six tangency orders ([computer-certified] on all 732 relevant circles, $c\le600$); reduction and proof refereed PASS. Base cases (not proved in [LPS-Ann], whose sec. 4 proves the odometer statements there, not the tile statements): finite symbolic tables, Ford (11 ratio cells, checked against all 896 Ford circles to $c\le1500$) and Diamond (every size via a stretching lemma reducing to $k=2,\dots,8$; the referee replaced a wrong step in its written proof), both refereed PASS WITH FIX; still with a referee (R18): Annals Lemma 9.7 (cited by the Diamond table) and the layout in rotated and shifted orientations (L23 REPORT 11.16). Coverage of mirror-image Ford frames is refereed PASS (referee 17 sec. 12). T6, in the edge sense the proof uses, is proved within the Ford base table. The reflection reduction to the first curvature order is refereed as valid (relabelling implicit in [LPS-Ann]), and the relabelled identities are proved directly | `lines/L23/REPORT.md` 11, README 8ba3aea |
| 33 | LPS-Ann Lemma 6.1 (used in 7.3) | false as literally stated (Appendix A.7); the edge form the argument needs is [proved here] within the Lemma 7.3 re-proof (row 32) | `lines/L23/REPORT.md` 11.6 |
| 34 | (A1) and the Lemma 10.3 statement for every circle of curvature $\le1500$ | [computer-certified: three implementations, L20 `gtiles.py`, referee 8/10 torus toppling, L23 literal construction] | `lines/L9/PROOF.md` header |
| 35 | Closed forms of $\lambda$, $\mu$, $\beta$, $h$ and the cubic | [Lean] (algebra) | `Algebra.lean`, `Seam.lean` |
| 36 | Square-regime constants (square side $1-1/\tau$, pillar slopes) | derived from measured structure; algebra [proved here]; not a theorem | `lines/L7/derivation.md` sec. 7 |

What would make Theorem 3.2 unconditional, given the trust base: proofs of rows 28-31 for all curvatures, completion of the referee audits in rows 27 and 32, and then (A1), (A2) follow from rows 21-26 and 32.
of rows 32-33, and then (A1), (A2) follow from rows 21-26.

---

## 3. Derivation of the closed form

This section explains where the number comes from. It is a derivation under explicit structural hypotheses, which
are suggested by the data and are **not proved**. The proof in Section 4 does not use them: it defines a candidate
potential by the closed form and verifies directly that it is the scaling limit. We keep the derivation because it is
how the constant was found, and because every algebraic step of it is machine-checked.

Throughout, $L=W+1$, coordinates are $\xi=x/L$ from the left wall and $\eta=y/L$ down from the top wall, and $u$ is the
scaling limit of $U^*/L^2$ (Section 4.2). We work in the top-left quadrant of the upper cap. A *piece* is a quadratic
$\tfrac12\,z\cdot Az+g\cdot z+r$ on an open patch; its Hessian triple is $(a,b,c)=(u_{\xi\xi},u_{\eta\eta},u_{\xi\eta})$. We write
$H(c)=\begin{pmatrix}1&c\\c&1\end{pmatrix}$ and $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$.

### 3.1 The potential and its patches

On the finite grid, $U^*$ is piecewise "quadratic" in the sense that on large regions its second differences are
constant or periodic. Two patches with the same sand can have different potentials: the central square and the pillar
are $(1,1,0)$, the band is $(2,0,0)$, where $U^*=B(x)=x(x-W-1)$ exactly. The 3-regions carry $(2,1,n)$,
$(1,2,n)$ for integers $n$, and many more. [measured]

### 3.2 Apollonian patches

Map $(a,b,c)$ to the circle with centre $(a-b,2c)$ and radius $a+b-2$. The theorem of Levine, Pegden and Smart
[LPS-GAFA, Thm 1.2; proved in LPS-Ann] states that the maximal integer-superharmonic Hessians are exactly the circles
of the Apollonian band packing between the lines $x=-2$ and $x=2$, so that the closure of the set $\Gamma$ of admissible
Hessians is the union of the downward cones below those circles. (Its two halves are (A1) and (A2) of Section 2.2;
Appendix A discusses their proofs.) In the identity, the patches land on circles of this packing: on the
$4800\times7200$ identity, 79.0% of cells in flat patches land exactly on a packing circle, and another 20.5% are off by
one seam crossing the averaging window [measured]. The regions of 2s are radius-zero circles, points where a unit
circle meets a wall of the packing: the pillar is $(0,0)$, the band is $(2,0)$. At the switch, the centre's crease jumps
from one tangency point of the unit circle at $(1,0)$ to the other.

The relevant pieces near the top-left corner are two Ford families. For a rational $c=p/k\le0$,

$$D^2P_c=H(c)+\frac{e_1e_1^{T}}{k^2},\qquad D^2Y_c=H(c)+\frac{e_2e_2^{T}}{k^2},$$

the Ford circles tangent to the line $x=0$ at $(0,2c)$ from the right and from the left. For $k=1$ these are the unit
pieces $P_n=(2,1,n)$ along the side wall and $Y_n=(1,2,n)$ along the top wall. The lines $x=0$, $x=2$ and $x=-2$
of the packing correspond to the seam, the left wall and the top wall.

**Lemma 3.1 (no oblique creases) [proved given the scaling limit and LPS; `lines/L7/derivation.md` Lemma 1].**
If $u=\min(Q_1,Q_2)$ near a point with distinct gradients, the crease direction is a coordinate direction and both pieces
have $a=2$ (crease along $e_1$) or $b=2$ (along $e_2$). Convex creases and cone points do not occur. Hence Ford pieces with
$k\ge2$ meet in a $C^1$ way, and contact implies agreement to first order (Lemma 2 there).

### 3.3 Hypotheses of the derivation

`lines/L7/derivation.md` secs. 2-3 isolates five statements. We list them with their status.

- **S0 (scaling limit).** $U^*/L^2$ converges uniformly to the viscosity solution of $D^2u\in\partial\Gamma$, $u=0$ on the
  boundary. Now **proved** (Section 4.2), modulo CIL.
- **S1 (pieces).** For every rational $c\le0$ there are open patches with $u=P_c$ and $u=Y_c$. [measured: exact on all
  fitted cells for unit pieces, 19 widths; Ford pieces fitted to $q=12$ at $W=7200$]
- **S2 (contact graph = tangency graph).** Patches meet exactly when their circles are tangent: $P_c$ with $Y_c$; $P_a$ with
  $P_b$ and $Y_a$ with $Y_b$ for Farey neighbours; $P_n$ with the left wall and $Y_n$ with the top wall. [measured; not proved.
  The nearest theorem is LPS's Corollary 1.4 in the interior of an acute triangle; here one side is degenerate.]
- **S3 (seam regularity and localisation).** [measured; 8 thin Farey intervals at $W=7200$ are off, believed fit noise]
- **S4 (centre).** The $c=0$ pieces form one symmetric patch each. [measured to $10^{-10}$]
- **S5 (branch selection).** Each Farey interval satisfies the $X$ law and the mirrored $Y$ law separately. [numerical:
  without it the coupled system has second roots at 145 of 8191 nodes, which move $\lambda$ by $4.7\times10^{-9}$]

### 3.4 The seam and the Ford formula

Define the seam $S(c)$ as the critical point of $P_c-Y_c$.

**Lemma 3.2 [proved given S2(a); `lines/L7/derivation.md` Lemma 3].** $P_c$ and $Y_c$ agree to first order somewhere iff
there is a quadratic $q_c$ with Hessian $H(c)$ such that

$$P_c=q_c+\frac{(\xi-S_\xi(c))^2}{2k^2},\qquad Y_c=q_c+\frac{(\eta-S_\eta(c))^2}{2k^2}.$$

So every Ford piece is determined by the seam point $S(c)$ and one quadratic $q_c$ touching $u$ to first order at $S(c)$.

### 3.5 Farey laws and the envelope

Write $q_c=\tfrac12\,z\cdot H(c)z+w(c)\cdot z+\rho(c)$. For Farey neighbours $a<b$ with denominators $k_a$, $k_b$ put
$D=b-a=1/(k_ak_b)$, $m=J(w_a-w_b)/D$ and $C=(\rho_b-\rho_a)/D-m_\xi m_\eta$.

**Lemma 3.3 (Farey law) [proved given S2(b); Lean `farey_gap`].** The first-order gap between $P_a$ and $P_b$ vanishes iff

$$k_b^2\,(m_\xi-S_\xi(a))^2-k_a^2\,(m_\xi-S_\xi(b))^2=2k_ak_b\,C,$$

and likewise in $\eta$ for $Y_a$, $Y_b$. (An earlier hand version had the opposite overall sign; it was found by the Lean
formalisation and is immaterial, since only $\text{gap}=0$ is used.)

**Lemma 3.4 (envelope) [derived given S2, S3].** Under localisation, the additive quantities $D\,m$ and
$D(m_\xi m_\eta+C)$ become Riemann sums, and in the limit

$$w(c)=-J\int_{-\infty}^{c}S,\qquad \rho(c)=\int_{-\infty}^{c}S_\xi\,S_\eta,$$

that is, $d\,\nabla u(S)=H(c)\,dS$ along the seam. Only $\int S$ and $\int S_\xi S_\eta$ enter.

**Lemma 3.5 (wall law) [derived given S2(c)].** $P_n$ reaches the left wall with $u=0$ and $C^1$ contact iff

$$\int_{-\infty}^{n}S_\xi S_\eta=\tfrac12\Big(\Big(\int_{-\infty}^{n}S_\xi\Big)^2-S_\xi(n)^2\Big),$$

and the same with $\eta$ for $Y_n$ and the top wall. At $c=0$, $P_0=\xi(\xi-1)+\tfrac12(\eta-h)^2$ with $h=\int_{-\infty}^{0}S_\xi$,
so $h$ is the cap height, and the wall law at 0 reads $h^2+\beta^2=1/2$ with $\beta=S_\eta(0)$.

**Lemma 3.6 (centre) [derived given S4].** Mirror symmetry of $P_0$ and $Y_0$ gives $S_\xi(0)=1/2$ and $\int_{-\infty}^{0}S_\eta=1/2$.

### 3.6 The modes separate, and one number survives

Rotate: $X=S_\xi+S_\eta$, $Y=S_\xi-S_\eta$. The two per-coordinate Farey laws are equivalent to a cross law
$k_b^2\,dX_a\,dY_a=k_a^2\,dX_b\,dY_b$ and a sum law (`lines/L7/derivation.md` Lemma 9). Under S5 each mode obeys its own
law. On a Farey interval with $r=k_b/k_a$, the $X$ profile is fixed by one shape number $t\ge1$ (the ratio of the mean of
$X$ to its endpoint increment, normalised); the normalised family is $\theta_X=t/(t+r)$,
$v_X=r(t^2-1)/(2(t+r)^2)$.

**Proposition 3.7 (node map) [proved given the laws; Lean `node_equation`, `tree_unique`; contraction constant
0.1998 in `lines/L3c/prove_unique.py`, 3/8 per variable in Lean].** If both children of a Farey interval carry shapes
$t_L$, $t_R$ and the parent law holds, then the parent's shape is

$$t=F(t_L,t_R),\qquad F(a,b)=\frac{5ab+2a+2b+2}{2ab+2a+2b+1},$$

independent of $r$. $F$ is a contraction on $[1,\infty)^2$, so every infinite Farey tree has the same constant shape, the
fixed point of $F(t,t)=t$:

$$2\tau^3-\tau^2-3\tau-2=0,\qquad \tau=1.714805916733986\ldots$$

With constant $\tau$, mediant additivity fixes the split ratio
$\sigma_X(r)=\tau^2(r+\tau+1)/((r+\tau)(\tau^2+\tau+1))$, and the second-moment residual is proportional to
$2\tau^3-\tau^2-3\tau-2$ for every $r$, so it vanishes exactly.

### 3.7 The corner ratio

**Proposition 3.8 [proved given the laws; Lean `wall_recursion`, `wall_unique`, `levels_eq_lam`].** Subtracting
consecutive wall laws gives the level recursion $\ell_{n-1}=\psi(\ell_n)$ with

$$\psi(l)=\frac{3\tau+2}{7\tau+3-(2\tau-1)\,l},$$

a Mobius contraction of $[0,1]$. Its fixed point is

$$\lambda=\frac{\tau^2}{\tau^2+\tau+1}=0.5199592250\ldots,\quad\text{the real root of } 7l^3-10l^2+11l-4,$$

so $X(c-1)=\lambda X(c)$ at every level, and $\int_{-\infty}^{n}X=\tau X(n)$ at every integer $n$. The cross wall law then gives
$\tau\int_{-\infty}^{n}Y=Y(n)$, so the antisymmetric mode decays by $\mu=1/(\tau^2+\tau+1)=0.1768232388$ per level (under S5;
Lean `mu_of_cross`). The corner is self-similar: $u\mapsto\lambda^{-2}u(\lambda z)-\xi\eta$ maps corner solutions to corner
solutions.

### 3.8 Centre closure and the cubic

**Theorem 3.9 (centre closure) [Lean `centre_closure`, `switch_ratio_of_walls`, `switch_ratio_of_seam`].**
The centre conditions $S_\xi(0)=1/2$ and $\int_{-\infty}^{0}S_\eta=1/2$, together with $\int_{-\infty}^{0}X=\tau X(0)$ and $\tau\int_{-\infty}^{0}Y=Y(0)$, give
$X(0)+Y(0)=1$ and $(\tau X(0)-Y(0)/\tau)/2=1/2$, hence

$$\beta=\frac{1+2\tau-\tau^2}{2(1+\tau^2)}=0.1889392312\ldots\ \ (\text{root of } 104x^3+60x^2+22x-7),\qquad h=\frac{\tau^2+2\tau-1}{2(1+\tau^2)}=0.6813970699\ldots,$$

$h^2+\beta^2=1/2$ identically in $\tau$, and $2h=1.3627941399$ is the real root of $13x^3+23x^2-21x-47$.
$X(0)=(\tau+1)/(\tau^2+1)$.

### 3.9 The seam in closed form

On a Farey interval inside $[-n-1,-n]$ reached from the unit interval by $l$ left and $r$ right Stern-Brocot steps,

$$dX=X(0)\,\lambda^n(1-\lambda)\,\lambda^{l}\mu^{r}\,\frac{k_b+\tau k_a}{\tau+1},$$

and $dY$ is the mirror image with $\lambda$ and $\mu$ exchanged [checked on 24,573 intervals to 43 digits]. Each coordinate
of the seam is the arclength of a convex de Rham curve (line L12, `FINDINGS.md` 2026-12-12 21:46Z). LPS's Apollonian curves appear to be the symmetric
member of the same family: we checked that their recursive construction is de Rham's trisection (corner-cutting)
scheme [deR47], which comes with an explicit parametrisation through Stern's sequence and Minkowski's question-mark
function. If so, the explicit description that [LPS-GAFA] asked for is essentially in [deR47], and the contribution
here is only the identification; whether it counts as the closed form they asked for is for them to judge. The
regularity facts we use about such curves (for instance curvature zero almost everywhere) are de Rham's [deR59].

### 3.10 The square regime

The same $\tau$ governs the square and pillar regime (`lines/L7/derivation.md` sec. 7; derived, not a theorem). If the
pillar is the piece $(1,1,0)$ with neighbours pinned at the wall midpoints, the same seam family with the centre
condition replaced by fixed integrals gives, for aspect ratio $\rho\le2h$:

- central square side ($\rho=1$): $(1-1/\tau)W=0.4168436\,W$;
- pillar width slope $-(1+\tau^2)/(2\tau)=-1.1489811$, height slope $1+(\tau^2-1)/(2\tau)=+1.5658248$;
- the pillar dies at $\rho=(\tau^2+2\tau-1)/(\tau^2+1)=2h$, for every $\tau$, because
  $2(1+\tau^2)^2=(1+2\tau-\tau^2)^2+(\tau^2+2\tau-1)^2$.

So the pillar dies exactly where the band is born, and the transition is continuous in the continuum.

---

## 4. From grids to the number: the proof

The proof has four steps (A-D). Step A is exact and discrete; Steps B and C pass to the limit; Step D identifies the
limit. Section 3's hypotheses S1-S5 are not used: the candidate potential $u^*$ is *defined* from the closed form, and
Step D checks directly that it solves the limit problem.

### 4.1 Step A: the switch height is $2c(W)+3$ [Lean]

**Theorem 4.1 [Lean: `band_of_twos_iff`, `switch_iff`, `sum_formula`, `band_row_iff`, `e_values`, `cap_lt_sqrt2`,
files `Switch.lean`, `Burning.lean`, `Identity.lean` in `lines/L8/SandpileL8/`].** For all $W,H\ge1$:

1. some row has $U^*=B$ iff $H\ge2c(W)+2$;
2. if $H\ge2c(W)+2$ then $U^*(x,y)=B(x)+v_\infty(x,y)+v_\infty(x,H+1-y)$, so the rows with $U^*=B$ are exactly
   $c+1,\ldots,H-c$ and the caps do not depend on $H$;
3. in that case $e=2$ on rows $c+2,\ldots,H-c-1$, while row $c+1$ has $e=2+v_\infty(x,c)\in\{2,3\}$, with at least
   one 3;
4. a row $y$ with $U^*(\cdot,y)=B$ and $e(\cdot,y)=2$ exists iff $H\ge2c(W)+3$;
5. $c(W)<(W+1)/\sqrt2+1$.

The Lean development also proves that $e=\Delta U^*$ is the identity (`sandpile_identity`: stable, equivalent to 0,
passes Dhar's burning test, and is the unique such configuration of the form $\Delta V$), the burning-test
characterisation from least action (`least_action`, `burns_iff_odometer_one`), and Le Borgne and Rossin's bound
$U^*\ge B$ (`Ustar_ge_B`). There are no hypotheses. The hand proof is in `lines/L9/NOTES.md` sec. 1.

The key fact behind (2) is an exact decoupling: once a row of $U^*$ equals $B$, the two caps are independent half-strip
problems. Item (3) says that at $H=2c+2$ the middle rows equal $B$ but still contain a 3, which is why the band of 2s
needs one more row.

**Corollary 4.2.** $H_{\mathrm{switch}}(W)=2c(W)+3$ for every $W$, the band appears monotonically in $H$, and the switch ratio
equals $2\lim c(W)/W$ whenever that limit exists.

Two remarks on scope. The theorem characterises rows that equal the band potential and consist of 2s; at tiny
widths ($W=2,4$) an all-2 row can also occur inside a cap, which is why the band is defined through $U^*=B$. That no
such stray rows occur at larger $W$ is checked (all $W\le60$ and eight larger widths), not proved. And the Lean notion of
recurrence is Dhar's burning test; its equivalence with Markov-chain recurrence is textbook but not formalised.

So the switch, a property of a two-parameter family of grids, is read off from one number per width. This is what
makes exact large-$W$ data possible (Section 5).

### 4.2 Step B: convergence [proved here, given CIL; refereed twice]

Let $\Omega=(0,1)\times(0,\rho)$, $n=W+1$, and $u_n(z)=n^{-2}U^*(\operatorname{round}(nz))$. Let $\Gamma_3$ be the set of symmetric
matrices $A$ for which some integer function $w$ on $\mathbb{Z}^2$ has $\Delta w\le3$ and $w\ge x\cdot Ax/2-o(\lvert x\rvert^2)$.

**Theorem 4.3 (T1; `lines/L9/NOTES.md` 2.1-2.6).** $u_n$ converges uniformly on the closure of $\Omega$ to the unique
viscosity solution $u$ of $D^2u\in\partial\Gamma_3$ in $\Omega$, $u=0$ on $\partial\Omega$.

The proof uses half-relaxed limits. The supersolution property of the lower limit uses a compactness-through-
integrality lemma (local integer witnesses on growing balls give a global witness). The subsolution property of the
upper limit uses the competitor $\min(U,\ \text{witness}+\text{rounded slope})$, where the slope mismatch costs $O(n)$ against an
$O(n^2)$ gain. Comparison is by a strict-supersolution perturbation and doubling of variables, citing CIL Lemma 3.1 and
Theorem 3.2 [cited]. Status: written, refereed by a referee session and by referee 2; the orchestrator read it line
by line.

We note that Pegden and Smart [PS13] prove convergence for the related problem with cutoff 2 and zero data; the
identity has cutoff 3 and needs its own argument, which is Theorem 4.3.

### 4.3 Step C: cap convergence [proved here, given Step B]

**Theorem 4.4 (T3; `lines/L9/NOTES.md` 3.0-3.2).** With $\rho=3/2$, $c(W)/W\to h_\infty:=\sup\{\eta:\bar v(\cdot,\eta)\text{ is not
identically }0\}$, where $\bar v=u-\xi(\xi-1)$ on the half strip. Combined with Corollary 4.2, $H_{\mathrm{switch}}(W)/W\to2h_\infty$.

The limsup half uses a barrier lemma: if $\max_x v_\infty(x,y_0)\le k(k+1)/2$ then $v_\infty$ vanishes on rows $y_0+k$ and
below. This is sharp to one row at $W=50,\ldots,600$ [measured].

Steps B and C say the switch ratio exists. They do not say what it is.

### 4.4 Step D: identification

**The candidate.** L10 (`lines/L10/NOTES.md` secs. 1-3, 6) defines $u^*$ on the quadrant $[0,1/2]\times[0,3/4]$ from the
closed form: the seam $S(c)$ is defined by the mediant rule with constant $\tau$ and the split ratios $s_X$, $s_Y$ of
Section 3.6, seeded at the integers by $X(-n)=X(0)\lambda^n$, $Y(-n)=Y(0)\mu^n$; the Ford families $P_c$, $Y_c$ are
defined from $S$ by the formulas of Lemma 3.2 and the envelope; the wall families are explicit and linear
(`lines/L10/NOTES.md` Thm 3); the acute gaps between Farey triples are filled by LPS's construction; and $P_0$, $Y_0$ and
the band complete the picture. By construction the cap height of $u^*$ is the closed form $h$ (Lean:
`switch_ratio_of_construction`, `IX0_eq`, `IY0_eq`; the unit-interval moments are taken as the construction's
definitions, see ISSUES A3).

**Seam regularity [proved here; `lines/L10/NOTES.md` Thm 1].** For the constructed seam, $X$ and $Y$ extend from Farey
points to continuous strictly increasing functions, Holder with exponent at least 0.20, and the seam is the graph
$\eta=f(\xi)$ of a strictly 1-Lipschitz function on $[0,1/2]$ with $f(0)=0$, $f(1/2)=\beta$. The constant 1 is sharp.

**Theorem 4.5 (identification criterion, Theorem I; `lines/L9/PROOF.md` sec. 4.1) [proved, modulo C1-C3].** Suppose
$u^*$, reflected to the rectangle, has a decomposition into disjoint open pieces $D_j$ on which it is quadratic, plus a
null set $N'$, with:

- P1: continuity on the closed rectangle, with value 0 on the boundary;
- P2: $u^*\in C^1$ of the open quadrant, with $\partial_\xi u^*=0$ on $\xi=1/2$;
- P3: every Hessian on $\partial\Gamma_3$ (or $D_j$ is an LPS-filled gap region);
- P4: Hessians bounded on compact subsets;
- P5: $N'$ meets each compact set inside countably many rectifiable curves;
- P6: $u^*=b$ on $h\le\eta\le3/4$ and $u^*>b$ at points arbitrarily close to $\eta=h$ from above.

Then $u^*=u$, hence $h_\infty=h$.

The chain is: P5 and Eilenberg's inequality [C3] give that almost every line meets $N'$ countably often; with P2 and P4
this makes $Du^*$ locally Lipschitz (Lemma R); reflections keep $C^{1,1}$ (Lemma S); with P3, $u^*$ is $C^{1,1}$ with Hessian in
$\partial\Gamma_3$ almost everywhere, hence a viscosity solution (Theorem V, using LPS Prop. 2.8 [C1(c)] or a direct proof via
Jensen's lemma); uniqueness is Step B.

**Verification of P1-P6.** `lines/L9/PROOF.md` sec. 4.2 is a ledger of about 40 rows. In summary:

| Ingredient | Status |
|---|---|
| Centre closure D0: $h$ of the construction is the closed form | [Lean] |
| $C^1$ at every Farey contact and wall contact (gap $=0$) | [proved here] (exact algebra) |
| Acute Farey contact triangles: universal shape, angles 53-67 degrees | [proved here] (`lines/L10/NOTES.md` Thm 2, 3) |
| $\Lambda_Y\ne0$ (an exact invariant of the Farey tree) | [Lean] (`Lambda.lean`) |
| Explicit hexagons $H(r)$, right angles, apexes; LPS chord rule for every Farey triangle | [Lean] (`Hexagon.lean`, `Hexagon2.lean`) |
| Matching LPS's gap fill to our outer pieces | [proved here, given cited C1(d),(e)] (`lines/L9/PROOF.md` 4.4) |
| $C^{1,1}$ of each gap fill | [cited] LPS-GAFA Thm 7.2, whose proof there is one sentence |
| Fill has full measure | [cited] LPS-GAFA sec. 7.2 |
| Disjointness of wall, seam-P and seam-Y hexagons, contact injectivity (rows FI-*, FII-*, S-*, G-a*, G-b3*, G-gY) | [computer-certified] exact rationals, $\mathbb{Q}(\tau)$, interval and Bernstein bounds; scripts in `lines/L11/`, `lines/L10/`; all depths via tree self-similarity; one row (FI-W) also [Lean] |
| Lemma G (global tiling of the quadrant by gaps, patches, $P_0$, $Y_0$, band and corner), Lemma T, fill reduction F | [proved here] hand-written topology, refereed (R3a); not formalisable without a Jordan curve theorem |
| Corners: $Du^*$ bounded, $u^*\to0$ | [proved here] (Hessian growth $C(1+\ln 1/r)$, integrated along rays) |
| P3 for packing circles: Hessian in $\overline{\Gamma}_3$ | (A1) below |
| P3 for packing circles: Hessian not in $\operatorname{int}\Gamma_3$ | (A2) below |

**Which half uses what.** The inequality $u\le u^*$ needs only that $u^*$ is a supersolution, i.e. Hessians in $\overline{\Gamma}_3$,
which for the packing pieces is (A1). The inequality $u\ge u^*$ needs the subsolution property, i.e. Hessians not in
$\operatorname{int}\Gamma_3$, which for every non-integer Ford, wall-Ford and gasket piece is (A2). So (A1) alone gives $h_\infty\le h$, and
(A1) + (A2) give $h_\infty=h$.

A monotone-limit form helps with (A2) [proved given LPS geometry; `lines/L9/lower_bound_finitary.md` sec. 2]: if
(A2) holds on each set of an increasing family of circle sets exhausting the band packing, then $h_\infty\ge h$. No
finite certified set suffices (sec. 3 there).

### 4.5 Unconditional bounds along the way

- $\limsup c(W)/W\le1/\sqrt2$ [Lean, `cap_lt_sqrt2`]. This is the Le Borgne-Rossin-type bound, switch ratio $\le\sqrt2$.
- The limit $h_\infty$ exists [proved, given CIL].
- $\liminf c(W)/W\ge h_L$, where $h_L$ is the cap of an integrality relaxation $K_L$ that uses no LPS input
  [proved, given CIL; `lines/L9/NOTES.md` sec. 5]. Numerically $h_L$ is about 0.6708 (switch ratio $\ge$ about 1.342); this
  value is [measured], not certified.
- Corollary U: any finite min-type supersolution with the right boundary behaviour and band from height $h'$ gives
  $h_\infty\le h'$ [proved, given CIL].

---

## 5. Evidence

The theorem is conditional, so the numerical evidence matters. This section says what was measured, how, and what the
measurements can and cannot distinguish. Fit errors below are ordinary least-squares standard errors from residual
scatter, with lattice quantisation treated as noise; they are not rigorous bounds.

### 5.1 Exact identities and exact $c(W)$

**Verified identities.** An identity is accepted only if it is stable and nonnegative, passes Dhar's burning test,
and is $\Delta$ of an integer function vanishing on the sink. Each equivalence class of the sandpile group has exactly one
recurrent configuration, so a configuration passing these checks is the identity, however it was produced. This lets
a fast heuristic solver be used safely: it starts from an integer guess $U_0\le U^*$ built from a smoothed, rescaled
solution at half the width, and topples legally. By least action no cell topples more than $U^*-U_0$ times, so the
process ends exactly at $e$; an overshooting guess is caught by the burning test (it rejected six during this work).
Identities have been verified this way on grids up to $24000\times36000$. Brute force at $4800\times7200$ would take an
estimated 17 days; the seeded solver takes 10 minutes.

**Exact $c(W)$.** By Theorem 1 the switch at width $W$ is determined by $c(W)$, which is a half-strip problem with no $H$ in
it. Line L16 computes $c(W)$ with a solver that certifies its own output: $v$ is least iff every cell burns under Dhar's
test with the zero set pre-burnt (Lemma P), the box result extends to the half-strip if its last row is zero
(Lemma T), and a monotone seed gives $c$ nondecreasing (Lemma M) (`lines/L16/NOTES.md` secs. 2-3). The resulting table
`lines/L16/cW.tsv` covers $W=1,\dots,3000$ and $4779,\dots,4830$ [computer-certified: `lines/L16/hs.c`, with the certificate
check inside the solver, not in Lean]. It agrees cell for cell with an independent computation of $v_\infty$ for
$W\le120$, with the caps of 36 verified full identities, and with an independent rerun of 2078 widths by line L28.

For example $c(4800)=3271$, so $H_{\mathrm{switch}}(4800)=6545$; $c(19200)=13083$ and $c(24000)=16354$ (from verified full
identities via Theorem 1).

### 5.2 The measured switch ratio

Since $c(W)+1$ is the cap, one tall run per width measures the switch. Fitting $\text{cap}=hL+\text{const}$ on the widths
$W\ge840$ gives (30 widths from 840 to 16800, `lines/L1/fits.txt`)

$$2h_{\mathrm{fit}}=1.362823\pm0.000035\ \text{(straight line)},\qquad 1.362795\pm0.000057\ \text{(with a } 1/W \text{ term)},$$

against the closed form 1.3627941. Line L1's preferred fit ($\text{cap}=hL+c+d/L$, $W\ge2000$, 25 widths) gives
$1.36280\pm0.00006$. The residual $c(W)-h(W+1)$ stays in $[-1.28,0.09]$ for every certified $W\ge200$ and has no visible
trend, but its distribution is not a simple rounding: widths 4800 to 4804 have caps 3272, 3273, 3273, 3274, 3274,
spanning 1.04 cells of offset. At $W=300$, 360, 420, 600 and 720 the cap is exactly $41/60$ of $W$; this is the same $O(1)$
offset at multiples of 60, not a separate regime ($W=500$ does not follow it).

### 5.3 Predictions, and how much they resolve

The following caps were written down before the result was known. "Clean" means the commit preceded the start of the
run.

| $W$ | predicted cap | observed | timing |
|---|---|---|---|
| 7801, 8400, 9001, 12000 | 5317, 5725, 6134, 8178 | all exact | before runs finished |
| 10800 | 7360 | 7360 | clean |
| 13200 | 8996 (L1's registered value) | **8995** (off by one) | before run finished |
| 14400 | 9813 | 9813 | committed while the run was already going |
| 16800 | 11449 | 11449 | before run finished |
| 19200 | 13084 | 13084 | committed 33 minutes after the solver started |
| 24000 | 16355 | 16355 | committed 13 s after the run was launched; result 85 minutes later |
| 28800 | 19625 | pending | |

The large-width predictions (L14) use the rule "the unique integer in $h(W+1)+[-0.12,0.93]$", where the band is
the empirical cap offset range over L1's 34 widths. They therefore test the closed form plus an empirical $O(1)$ offset,
not a proved bound. L16's certified table later showed offsets as low as $-0.28$, so the band rule can fail by one.

**Resolution.** The same rule applied to other values of $h$ gives the same predictions over a whole interval. The cap
13084 at $W=19200$ is predicted for $h\in[0.681374,0.681429]$, and 16355 at $W=24000$ for $h\in[0.681391,0.681435]$.
Both together allow

$$h\in[0.681391,\ 0.681429],\qquad\text{total width } 3.8\times10^{-5},$$

which contains the closed form $h=0.6813971$ and also, for example, $h=0.681425$, the slope of a straight-line fit to
the ten caps at $W=840,\dots,7200$ that was used before the closed form was known. (Computation: `analysis/h_interval.py`, exact
rationals; log `analysis/h_interval.log`.) The pending 28800 run separates these two
values under the same rule: 19625 for the closed form, 19626 for 0.681425.

So the large-grid caps confirm $h$ to about 6 significant digits. They do not single out the cubic among nearby
algebraic numbers. The evidence specific to the closed form is the derivation itself, and the separately measured
quantities in Section 5.4, which test other consequences of the same $\tau$.

### 5.4 Other measured constants

All are fitted on exact Ford pieces of verified identities (pieces are exactly quadratic plus a periodic function,
with fit residual about $10^{-8}$), and extrapolated in $1/L$.

| Quantity | Closed form | Measured | Data | Source |
|---|---|---|---|---|
| $\beta=S_\eta(0)$ | 0.1889392 | $0.188932\pm0.000038$ (pull $-0.2$) | $W\ge2000$, 22 widths, exact contacts only | `lines/L1/NOTES.md`, `pulls.py` |
| corner ratio $\lambda$ | 0.5199592 | $0.519987\pm0.00014$ | 12 widths, $W\ge600$ | `lines/L3c/NOTES.md` |
| mode ratio $\mu/\lambda$ | 0.3400714 | $0.3411\pm0.0021$ | same | same |
| $\tau$ from square grids, as $1/(2x_0)$ | 1.7148059 | $1.71473\pm0.0002$ ($x_0=0.291591\pm0.000031$) | 43 squares, $W=1000,\dots,8000$ | `lines/L5/NOTES.md` |
| pillar width slope | $-1.1489811$ | $-1.150$, $-1.149$ | $W=600$, 1200 | `lines/L7/derivation.md` sec. 8 |
| pillar height slope | $+1.5658248$ | $+1.570$, $+1.566$ | same | same |

Caveats:

- The $\beta$ pull depends on the fit. Across the 16 fits in `lines/L1/pulls.md` (minimum-width cut, all contacts or
  touch-only, with or without a $c/L^2$ term) the model's pull ranges from $-1.8$ to $+1.5\,\sigma$. The README value
  $0.188957\pm0.000048$ (pull $+0.4$ to $+0.8$) is one of these.
- The measurement of $\tau$ from squares goes through the derived relation $x_0=1/(2\tau)$ for the square's corner
  (Section 3.10), so it tests $\tau$ only together with that derivation. Statistical errors only; a drift below 0.3 cell
  is not excluded.
- A seam point must come from a pair of sub-pieces that touch exactly; with several candidate pairs 1-5 cells apart,
  the resolution is about $10^{-4}$ to $7\times10^{-4}$ for small denominators at $W=7200$. An earlier $\beta$ plateau at 0.18864 was an
  artefact of pairing the wrong sub-pieces and was withdrawn.

**The excluded alternative.** Before the closed form was derived, a second candidate was in play: $\beta=0.188671$,
$h=0.681472$, ratio 1.362943. Across L1's $\beta$ fits without a $c/L^2$ term, that value is excluded at 3.4 to $6.8\,\sigma$;
the three fits with a $c/L^2$ term give 3.3, 1.2 and $1.0\,\sigma$. A fit-free check points the same way: the $\beta$ offset
$(\beta_{\mathrm{model}}-\beta)(W+1)$ stays in $[-0.3,1.8]$ cells from $W=500$ to 16800 with no growth, while against the
alternative it grows roughly in proportion to $W$ (to $-3.6$ cells at 16800). Two caveats matter. First, the alternative
was obtained by plugging a measured shape number $\tau_X=1.722$ into the moment equations, and that measurement was
later withdrawn as a sub-piece pairing artefact; so the exclusion shows that the data resolve $\beta$ at the $3\times10^{-4}$
level, not that a live competitor was ruled out. Second, at $W=13200$ the alternative predicted a cap one row higher
than the closed form, and the observed 8995 agrees with the closed form there; but L1's own registered prediction for
that width was 8996, the value it marked as neutral.

### 5.5 Structure at the cell level

The continuum derivation describes the data down to the lattice scale in several exact ways [measured]: the four
pillar neighbours are pinned at the wall midpoints to $1.4\times10^{-10}$ cells; the unit pieces $P_n$, $Y_n$ are exact on every
fitted cell at all 19 widths; Ford pieces fitted to denominator 12 at $W=7200$ have Farey contact gaps with median
$6\times10^{-8}$ for neighbours and $2.3\times10^{-4}$ for non-neighbours; the 18 Farey contacts and 6 wall touches hold to $7\times10^{-5}$ with the
measured seam. The model seam matches the measured seam points in $[-2,0]$ with rms $6.2\times10^{-4}$ at $W=7200$ and $1.02\times10^{-3}$ at
$W=4800$. A full-quadrant reconstruction from the model alone matches the verified identity at $W=4800$ and 7200 up
to $O(1)$-cell defects (line L6).

---

## 6. Open problems

1. **Finish the re-proof of [LPS-Ann, Lemma 10.3].** Prove the four certified statements of rows 28-31: (R1) at
   the first level (owner L24), (R2) with its Ford end case (EF-4) (L23), the Diamond entry step, where the families
   DDg and Dgg remain (L27), and the base cases, where the Ford case is reduced to one direction statement (L21).
   Finish the referee audits of row 27.
2. **Finish the re-proof of [LPS-Ann, Lemma 7.3].** It stands modulo the base cases at Ford and Diamond tiles; the
   tables are refereed with write-up fixes, and Annals Lemma 9.7 and the rotated and shifted layout are still with
   a referee (row 32).
3. **Derive the structural hypotheses.** The derivation in Section 3 rests on S1-S5. The proof avoids them by
   construction, but a direct proof that the tangency graph of the packing is the contact graph of the patches
   (S2) would explain why the construction is the right one. The needed statement is an extension of
   [LPS-GAFA, Cor. 1.4] to curvilinear triangles with one side on a line of the packing.
4. **Formalisation.** Moving the seam-side certificates into Lean needs a verified polynomial checker (in progress);
   the topological assembly needs a Jordan curve theorem in Mathlib; the analytic core (Steps B-D) is not formalised.
5. **The exact switch row for every width.** $c(W)$ is certified for each computed width only. Is there a formula, or
   an algorithm polylogarithmic in $W$? Is $\lvert c(W)-h(W+1)\rvert$ bounded? The data say $c(W)-h(W+1)$ is in $[-1.28,0.09]$
   for every certified $W\ge200$. The only quantitative rate in the literature we know of, [PS20, Thm 22], does not
   apply: its approximation hypothesis fails here, and its window would be of order $n^{15/16}$, most of the cap at
   the widths computed. Simple formula classes (Beatty sequences, low-degree polynomials, linear recurrences of
   bounded order and others) have been excluded by certificate on $W\le2963$; this is work in progress elsewhere in the
   project and not part of this paper's claims.
6. **The square regime as a theorem.** The pillar-regime constants (Section 3.10) are derived from measured structure.
   A proof would give the limit of the central square, open in [Kai26].
7. **De Rham.** Whether de Rham's 1957 paper on two-map curves already contains the seam's curve family; we have not
   been able to read it.

---

## Appendix A. Cited proofs that do not seem to work as written

The proof of Theorem 3 cites [LPS-Ann]. Line-by-line checks of the parts we use found the problems below. We state
them as carefully as we can. As far as we can tell the published proofs do not work as written at these points; we
may be wrong, and **none of these findings has been confirmed by the authors or by any other human expert**. In every
case the statement we need appears to be true, and a repair is given or in progress. These are claims about proofs,
not about the truth of the main theorems of [LPS-Ann].

Numbering follows arXiv 1309.3267v4; the published numbering may differ. "Confirmed" means a separate Claude referee
session re-derived the counterexample, usually with independent code.

### A.1 Prop. 4.3, Claim (and the base case of Lemma 10.5): maximality

*What the proof does.* The Claim is the induction step in the maximality proof for Ford circles. Its Case 4 applies
the induction hypothesis to $Y\cap E_2$ without checking that the hypotheses hold there. Lemma 10.5, which proves
maximality for general circles, uses the Ford and diamond Claims as its base case and recurses into $T_1^+$ and $T_1^-$ in the same
way.

*Counterexample.* $p/q=1/3$, $g(x)=\lceil x_1x_2/3\rceil$, $Y=\{(2,2),(3,2),(3,3),(2,3)\}$. At $(2,2)$,
$\Delta g=-2$ and $\Delta 1_Y=-2$, so the difference is 0 and not $>1$ as the Claim requires. There are 859 such
configurations with $q<22$ (`lines/L13/C1a_followup.md`).

*Confirmed.* Referee 4 (rederived mechanically with hypotheses, `docs/referee_4.md`); referee 5 ("a genuine
counterexample"; no erratum in arXiv v1-v4, `docs/referee_5.md`). Referee 8b found that arXiv v1 Prop. 2.3 also fails,
at $p/q=1/4$ with $X=\{(2,1),(2,2),(3,2)\}$.

*Repair.* Ford circles, all $q$: a chain induction (referee 5's idea, written out in `lines/L13/C1a_ford_repair.md`)
[proved, given Annals Lemma 4.1 and the boundary clause of 4.2; PASS by referee 7]. Diamond circles, all $k$: a direct
extremal argument [proved; PASS by referee 7 part D]. Other circles: Lemma A and Theorem R (`lines/L20`) plus the
chain lemmas P1-P3 (`lines/L21`) [proved given cited Annals inputs, including the lower half of Lemma 10.3; referees
8, 9, 11, PASS or PASS WITH FIXES]. A finite-set reduction after Bou-Rabee (Lemma BR') removes Annals Lemma 4.4 from
the argument [referee 8b, PASS WITH FIX]. Certified for every circle with $c\le600$ by two independent programs.

### A.2 Lemma 10.2 (false as stated) and the proof of Lemma 10.3 (Laplacian rule inside a tile)

*What fails.* Lemma 10.2 says $\Delta h(x)=0$ when a square at $x$ is uncovered; the induction step claims a certain
condition is "unchanged". The proof of Lemma 10.3 fails in three of its four cases: at $k=3$ there is no
subtile-lattice-adjacent covering pair; at same-sign $k=2$ the pair is called adjacent "by Def. 9.3 and T6", which is
not so; at $k=2$ on the common boundary of $T_1^+$ and $T_1^-$ the covering pair misses a square.

*Counterexamples.* Lemma 10.2: the diamond circle $c=12$, $w=17+12i$, at $x=(-1,-1)$ with the pair
$h^1=T_1^+$ (a $2\times2$ block), $h^2=T_3^-=\{(-1,-2)\}$: the lemma predicts 0, the true value is 1; an interior example
is $c=28$, $w=49+20i$, $x=(1,2)$; 127,440 failures up to curvature 1500, 46,688 of them interior. Proof of 10.3:
$c=28$, $w=49+20i$, $x=(0,0)$; $c=52$, $w=97+28i$, $x=(0,4)$; $c=33$, $w=49+36i$, $x=(0,-2)$
(`lines/L23/REPORT.md` secs. 3-4).

*Confirmed.* Referee 10: all items CONFIRMED (`docs/referee_10.md`).

*Repair.* An induction over circles with chain statements (`lines/L24/LAP.md`, `lines/L25/CHAINS.md`,
`lines/L26/DF.md`, `lines/L21/JC.md`, `lines/L27/CH.md`). Referee 12: no FAIL; referee 13: PASS WITH FIXES and no
analytic statement open; referee 14: several components PASS. **Open:** four computer-certified statements, (R1) at the
first level, (R2) with its Ford end case, the Diamond entry step (three of five families proved) and the base cases
(status table rows 28-31); the earlier chain statements are proved or follow from these, several still under referee
audit. The statement of Lemma 10.3 itself is certified for every circle with
$c\le1500$ by three independent implementations.

### A.3 The clause "$\Delta=1$ on the web" (via the "Moreover" clause (M) of Lemma 9.8)

*What fails.* The one-sentence justification ("$c_i>1$ implies no vertex lies in four tiles") does not prove (M), and
(M) as stated is false at seam ends.

*Counterexamples.* (M) false: diamond $c=12$, $w=17+12i$, $x=(2,-1)$ (12,504 such points to curvature 1500).
Justification insufficient: $c=28$, $w=49+20i$, $x=(-1,-2)$ (`lines/L23/REPORT.md` sec. 3).

*Confirmed.* Not separately confirmed by a referee; referee 12 treats (M) with the added hypothesis as a certified
input.

*Repair.* (M) in chain form is [proved, given cited Annals statements] at every web point, with no open input
(`lines/L25/CHAINS.md`, L25 ledger 6ecf45f). An earlier version rested on (U') and (DF) in the unit-parent direction.

### A.4 A sentence in the proof of Lemma 10.2 at unit parents

*What fails.* The sentence saying that $x$ and its neighbours lie in four cyclically left-lattice-adjacent unit
odometers fails at 3-1 points with $c_i=1$: 4,904 cases up to curvature 600 (`lines/L25/CHAINS.md`). The repository
gives no single minimal configuration.

*Confirmed.* Not separately confirmed.

*Repair.* Replaced by (U'), which now has two proofs under referee audit (status table row 27); certified to
curvature 1500.

### A.5 Lemma 8.1 (string concatenation)

*What fails.* The Pick-type area step ("fails only if the triangle contains another centre") is false. At unit
circles ($c_i=1$) the touching graph is the square grid and no string exists, so the lemma is false there. A
non-adjacency hypothesis is missing.

*Counterexamples.* Pick step: $A=(0,0)$, $B=(-1,1)$, $M=(0,-1)$ (2,172 of 2,534 instances fail). Unit circles:
$C_0=(4,1+4i)$, $C_i=(1,1)$, $A=0$, $M=(0,1)$, $B=(1,2)$ (1,432 instances to curvature 1500)
(`lines/L23/REPORT.md` 10.6-10.7).

*Confirmed.* Referee 14 found the unit-circle case independently; the smallest case reached from a general circle is
at $C_i=(28,7+36i)$.

*Repair.* New proof for $c_i>1$ and a diagonal-step fix at unit circles (`lines/L27/STRINGS.md`) [proved; PASS by
referee 14, after one replaced step].

### A.6 Lemma 9.6 (adjacency in the induction)

*What fails.* The statement has no exclusion of Ford and diamond circles, but the proof uses the generic structure of
Lemma 7.3, and the statement is false at Ford tiles.

*Counterexample.* $C_0=(4,1+4i)$, $T_0=[-1,1]\times[0,2]$: the unit subodometer $(1,-)$ of the right neighbour meets
$T_0$ at the single vertex $(1,2)$ and matches none of the allowed rotations. Up to curvature 1500 there are 3,592 and
3,800 failures of the two forms (`lines/L23/REPORT.md` 10.8, `lines/L25/CHAINS.md`).

*Confirmed.* Referee 14 sec. 10 passes the repair; the counterexample is consistent with its checks.

*Repair.* Lemma 9.6 in the form the existence proof uses: proved at diamond circles, at Ford circles with $c>4$ given
the T6 pair-list completeness [cited; certified], and at Ford circles with a unit parent without T6 [proved; PASS by
referee 14, modulo the cited completeness and L23's Lemma 9.7, which that referee did not check]. Referee 14
(sec. 14) later found that the base case of the repair's own step L23 10.8 is false as stated; the induction (M10) now
starts one level down. The $1-i$ slope step of L23 10.11 is certified only.

### A.7 Lemma 6.1 (combinatorial criterion for a tiling, used in Lemma 7.3)

*What fails.* Under the paper's own convention that footprint intersections are induced subgraphs, a phantom square
inside a notch satisfies the hypotheses.

*Counterexample.* The U-pentomino $T=\{(0,0),(0,1),(1,0),(2,0),(2,1)\}$ with lattice generated by $(-1,-2)$ and
$(-2,1)$: all four hypotheses hold, because the induced footprint closes the notch, but $T$ and $T+(2,-1)$ share the
square $(2,0)$. An exhaustive search finds 4,734 such configurations with at most 8 squares (`lines/L23/REPORT.md`
11.6, `lemma61_harness`).

*Confirmed.* Not by a referee; the search was rerun from a clean copy with identical output.

*Repair.* The version with paths along shared square edges (EDGE) holds in all 1,624 test configurations, and the
real tiles of the packing never meet the defect (certified to curvature 1500). A proof of an EDGE form with an added
simplicity hypothesis is sketched, not written [open].

### A.8 Lemma 7.3 (the tiling lemma, "T6") and Claim 7.6

*What fails.* T6 is stated only for $c_1\ge c_2>1$, which misses Ford circles with a unit parent (144 of them up to
curvature 1500). Claim 7.6 (double decomposition) is ill-posed in its triple part when $C_4$ is the youngest parent of
$C_1$ (816 triples, smallest curvature 96); it holds for triples with no overlapping pair, which covers every use in the
proof of Lemma 7.3. Otherwise the proof is correct with fixable gaps (`lines/L23/REPORT.md` secs. 5, 11).

*Confirmed.* The scope point is not separately confirmed; referee 14 passes T6 "as cited".

*Repair.* A self-contained re-proof of Lemma 7.3 (with Lemma 6.1 in edge form and T6 inside a joint induction) is
written and stands modulo the base cases at Ford and Diamond tiles. Those base cases are not proved in [LPS-Ann],
whose sec. 4 proves the odometer statements there rather than the tile statements; they are now finite symbolic
tables, refereed with write-up fixes. A circular step found by a referee in the re-proof of Claim 7.9 is fixed and
the fix is refereed. Details and what is still with a referee: status table row 32.

### A.9 Minor misprints

Base a-vectors (correct values $a_{32}=-1$, $a_{21}=1+z+i$, $a_{13}=-z-i$); the base value in Def. 9.3 should be
$\operatorname{Im}(z)$, not $\operatorname{Im}(z)/2$ (both confirmed by referee 10). In [LPS-GAFA]: printed constants of Lemma 7.4 are inconsistent; in
Sec. 2.2, $A^-$ should read $A-(\operatorname{tr}A-2)I$; the Ford formula in Sec. 4 is rotated. None of these affects our use.

---

## Appendix B. How this work was produced

- **Authors.** The research was done by Claude (Anthropic's language model) in many separate sessions, coordinated by
  one orchestrating session, at the request of one human user who set the question and forwarded outside feedback.
  Each research line (L1-L31) was a separate session working on its own git branch, with a written brief
  (`docs/lines.md`). This paper was drafted by another session (line P1) from the repository's notes.
- **Referees.** "Referee" means a separate Claude session given the files and the primary sources, and asked to find
  errors: to reread proofs, rerun code, and check that deliberately falsified inputs are rejected. Fourteen such
  reports are in `docs/referee_*.md`. Referees can share blind spots with the sessions whose work they check, and
  sometimes did miss things later found by others (for example, the referee who checked the LPS citations did not
  line-check the Annals maximality proof, and its gap was found later by another line). They are not a substitute for human review.
- **No human review.** No human expert has checked any proof, certificate or counterexample in this paper.
- **Certificates.** Every computer certificate uses exact arithmetic: rationals, exact arithmetic in $\mathbb{Q}(\tau)$, interval
  arithmetic with verified signs, and Bernstein-basis positivity. Each certificate in the Step D ledger was rerun from
  a clean copy by the orchestrator with an identical log, and audited by referee 3b, who also checked that
  mutated (false) inequalities are rejected. The $c(W)$ table and the Annals checks are certificates of the same kind
  but not in Lean; their checks run inside the producing programs.
- **Lean.** Lean 4 with Mathlib (pinned toolchain v4.21.0): over 800 theorems and lemmas in the default target (808
  according to `lines/L8/STATUS.md`, which is being regenerated; the current axiom-check file lists 814) plus 3513 generated certificate
  instances, with only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`), no `sorry`, no
  `native_decide`, checked by CI. Scope: the switch-height theorem and the identity characterisation (no
  hypotheses); the seam algebra (with the seam laws as hypotheses); the centre closure for the construction; the
  hexagon, chord-rule and $\Lambda_Y$ lemmas; one certificate (Lemma WZ) and test instances of others. Not in Lean: the
  analytic core (Steps B-D), the topology, most certificates, and the Annals repair.
- **Numerics.** Identities are verified by a checker independent of how they were computed (Section 5.1). Fits are
  plain least squares; pre-registration timings are in Section 5.3.
- **Mistakes on record.** The repository's log (`FINDINGS.md`) keeps every withdrawn claim, including two wrong
  early guesses for the ratio ($41/30$ and $(1+\sqrt{3})/2$), a measurement artefact in $\beta$, a credited LPS statement that
  LPS do not make (fills lie in hexagons, not contact triangles), and an overstatement of how few inputs remained
  open.

---

## References

Only works whose text the project read (in full or the relevant sections) are cited as sources of statements.
Second-hand attributions are marked.

- [CIL92] M. G. Crandall, H. Ishii, P.-L. Lions, User's guide to viscosity solutions of second order partial
  differential equations, Bull. Amer. Math. Soc. 27 (1992) 1-67. arXiv:math/9207212. (Read: Lemma 3.1, Thm 3.2,
  Lemma A.3.)
- [CPS08] S. Caracciolo, G. Paoletti, A. Sportiello, Explicit characterization of the identity configuration in an
  Abelian sandpile model, J. Phys. A 41 (2008) 495003. arXiv:0809.3416.
- [deR47] G. de Rham, Un peu de mathématiques à propos d'une courbe plane, Elem. Math. 2 (1947) 73-76, 89-97.
- [deR59] G. de Rham, Sur les courbes limites de polygones obtenus par trisection, Enseign. Math. (2) 5 (1959) 29-43.
- [DM03] A. Dartois, C. Magnien, Results and conjectures on the sandpile identity on a lattice, Discrete Math. Theor.
  Comput. Sci. Proc. AB (2003) 89-102.
- [Dhar] D. Dhar, Self-organized critical state of sandpile automaton models, Phys. Rev. Lett. 64 (1990). (Cited for
  the definition of the model only; not read, and not needed: the burning-test characterisation is proved in Lean.)
- [Fed69] H. Federer, Geometric Measure Theory, Springer, 1969, 2.10.25. (Not read; used through secondary sources.)
- [Kai26] R. Kaiser, On the central square of constant height of the identity sandpile in square boxes with wired
  boundary conditions, arXiv:2612.11003 (2026). Preprint.
- [LBR-HAL] Y. Le Borgne, D. Rossin, Identité du groupe du tas de sable sur des grilles rectangulaires, HAL
  hal-00016377, version 1 (2006). (Read in full.)
- [LBR02] Y. Le Borgne, D. Rossin, On the identity of the sandpile group, Discrete Math. 256 (2002) 775-790. (Read
  in the published version; notes in `docs/library/LBR_DM2002.md`.)
- [LPS-Ann] L. Levine, W. Pegden, C. K. Smart, The Apollonian structure of integer superharmonic matrices, Ann. of
  Math. 186 (2017). arXiv:1309.3267 (v1-v4 read).
- [LPS-GAFA] L. Levine, W. Pegden, C. K. Smart, Apollonian structure in the Abelian sandpile, Geom. Funct. Anal. 26
  (2016) 306-336. arXiv:1208.4839 (v2 read).
- [Mar97] O. Marguin, PhD thesis, Université Claude Bernard Lyon 1, 1997. (Not obtained; cited via [LBR02].)
- [Mel22] A. Melchionna, The sandpile identity element on an ellipse, Discrete Contin. Dyn. Syst. 42 (2022)
  3709-3732. arXiv:2007.05792.
- [Pao12] G. Paoletti, Deterministic Abelian Sandpile Models and Patterns, PhD thesis, Univ. Pisa, 2012 (Springer
  Theses, 2014).
- [PS13] W. Pegden, C. K. Smart, Convergence of the Abelian sandpile, Duke Math. J. 162 (2013) 627-642.
  arXiv:1105.0111.
- [PS20] W. Pegden, C. K. Smart, Stability of patterns in the Abelian sandpile, Ann. Henri Poincaré 21 (2020).
  arXiv:1708.09432.
- [BR24] A. Bou-Rabee, Integer superharmonic matrices on the F-lattice, Adv. Math. 436 (2024). arXiv:2110.07556. (Sections 1-2 read; source of the finite-set reduction
  idea behind Lemma BR'.)

