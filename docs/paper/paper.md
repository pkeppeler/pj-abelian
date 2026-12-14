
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
This cubic is not new: with $d=1/\tau$ it is $d(d+\tfrac12)(d+1)=1$, which Sportiello announced in 2015 for the central
square of the square grid and Kalinin proved for the square in 2026. Our contribution is its role in rectangles (the
cap, the switch ratio and the seam), the proof route, the Lean switch-height theorem, and the solver and data.
We prove in Lean, with no hypotheses, that for every width the band first appears at height exactly $2c(W)+3$, where
$c(W)$ is the last nonzero row of an explicit half-strip problem. We prove (with a written proof that cites the
Crandall-Ishii-Lions comparison lemmas) that $c(W)/W$ converges, so the switch ratio exists. We prove that it equals $2h$,
using Levine, Pegden and Smart's characterisation of integer superharmonic matrices by the Apollonian band packing,
which we cite through the authors' own Lean formalization (Trellis) and 42 bridge theorems of ours, built and
axiom-checked by a weekly CI job; that each Lean statement says what our proof uses is checked by reading. The rest
of the identification rests on exact-arithmetic certificates and on a hand-written analytic core and topological
assembly checked only by AI referee sessions. We could not follow some intermediate steps of the published proofs
as written (no theorem of that paper is in question); our own replacement proofs are kept as an independent second
route. The constant comes from a self-similar corner: a seam between two Ford families
of Apollonian pieces obeys exact local laws on the Farey tree, one shape number survives as the fixed point of an
explicit contraction, and a centre closure gives $h$. Verified identities up to $33600\times50400$ agree with the closed form;
read through an empirical offset band, the large-grid caps pin $h$ only to an interval of width about $1.2\times10^{-5}$,
and the pre-registered $W=28800$ cap separates the closed form from an older fitted value by one integer.

**Contents.** 1 Introduction. 2 Setting and main theorem (with status table). 3 Derivation of the closed form.
4 The proof: switch height, scaling limit, identification. 5 Evidence. 6 Open problems. Appendix A: proof steps in the cited
Annals paper that we could not follow as written. Appendix B: how this work was produced. References.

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
  [PS13] proved convergence of the sandpile with cutoff 2 and mention [PS20] an unpublished ansatz of Sportiello (see [Spo15] below) for
  the identity on the square.
- Sportiello [Spo15], in a 2015 ICERM workshop abstract, announced that the central square of the square grid sits at
  distance $d=0.58315637\ldots$ from the boundary, the only real root of $d(d+\tfrac12)(d+1)=1$, and that all limit
  coordinates of the patch vertices lie in that cubic field. With $d=1/\tau$ this is our cubic
  ($2d^3+3d^2+d-2=0$ becomes $2\tau^3-\tau^2-3\tau-2=0$), and $1-d=1-1/\tau$ is the square's side. No full write-up was
  published as far as we found. (The abstract gives the field discriminant as $-413$; the cubic's discriminant is
  $-431$, so that is probably a typo.)
- Kalinin [Kal26], in a paper posted on 10 December 2026 on his website (not on arXiv, not peer-reviewed, developed
  with ChatGPT and OpenAI Codex per the paper), proves that the side of the central square divided by the side of
  the grid tends to $1-d=0.4168436263$, confirming Sportiello, using affine symmetries of the band packing, the
  Apollonian triangulation of [LPS-GAFA] and Kaiser's rigidity estimate. It treats the square only: no rectangles,
  cap or switch.
- Kaiser [Kai26] proved that even square grids have a central square of 2s of positive relative size, and left the
  limit open.
- Melchionna [Mel22] treated the identity on ellipses in the same framework.
- The rooikappie project [Rooi26] (23 to 29 November 2026, teams of Claude agents, not peer-reviewed), which predates
  this work, measured three of our constants numerically: the square side, slope 0.416842 over 135 certified sizes up
  to $n=32768$; the corner ratio $\lambda=0.5200\pm0.0001$, with a computer-verified patch model admitting
  $\lambda\in[0.51993,0.519996]$; and a "half-strip end zone" $x^*=0.68142\pm0.0001$ on 551 rectangles, which is our cap
  (their end-zone widths equal our caps on all 548 widths the two datasets share). It derived exact relations among
  them, $s=1-k$ with $k=(3\lambda-1)/(2(1-\lambda))$, $x^*=(2-s^2)/(2(2-2s+s^2))$ and $x^{*2}+X^2=\tfrac12$ (our
  $h^2+\beta^2=\tfrac12$), and lists the exact value of $\lambda$ as open; it states no cubic and no switch ratio. Our
  closed forms satisfy all three relations: the first holds exactly when $\tau$ solves our cubic, the second for every
  $\tau$ (`analysis/prior_art/rooikappie_check.py`). It also certified square identities up to $32768\times32768$
  with a warm start of the same kind as ours.
- The errata-sandpile project [Errata26] (October to November 2026, also by a Claude agent) computed exact square
  identities for every $N\le320$ and some larger sizes, found a central square of side about $0.417N$, and observed
  patch Hessians on the band packing.

So the cubic was known (Sportiello, Kalinin), and the numerical values of the cap ($h\approx0.6814$), the corner ratio
and the square side were known (Le Borgne-Rossin, rooikappie) before this work. Sportiello's value combined with
rooikappie's exact relation $x^*=(2-s^2)/(2(2-2s+s^2))$ already gives the cap in closed form, though we have not found
that combination written anywhere. What we have not found stated elsewhere is the cubic's role in rectangles (the
cap, the switch ratio and the seam), the proof of the switch ratio, and the seed taken from the continuum solution. A
search of the 54 arXiv papers citing [LPS-Ann] found no statement of the switch ratio; it also found no statement of
the cubic, but only because it searched for the forms we had ($\tau$, $h$, $2h$), not for $d=1/\tau$. Since [Mar97]
was not available to us, the claim is only that we did not find these in what we read.

### 1.3 Results

Let $\tau=1.7148059167\ldots$ be the real root of $2t^3-t^2-3t-2$, and

$$h=\frac{\tau^2+2\tau-1}{2(1+\tau^2)}=0.6813970699\ldots,\qquad 2h=1.3627941399\ldots,$$

so $2h$ is the real root of $13x^3+23x^2-21x-47$. The cubic for $\tau$ is Sportiello's [Spo15]; we reach it by a different
route, as the fixed point of the shape map of the seam's Farey tree on rectangles. Our results, with their status (Section 2 has the precise
statements):

1. **Exact switch height** [Lean, no hypotheses]. For every width $W$, the band of 2s first appears at height exactly
   $H=2c(W)+3$, where $c(W)$ is the last nonzero row of a half-strip problem. The caps then have $c(W)+1$ rows each.
2. **Existence of the switch ratio** [proved, citing only Crandall-Ishii-Lions]. $c(W)/W$ converges, so the switch
   ratio $\lim H_{\mathrm{switch}}(W)/W$ exists.
3. **Its value** [given the trust base]. The switch ratio equals $2h$. The proof uses the two halves (A1), (A2) of
   [LPS-Ann, Thm 1.2], which we cite through the authors' Lean formalization Trellis plus 42 bridge theorems (Lean,
   checked weekly in CI; statement matching by reading). The rest rests on the trust base of Section 2.3: exact-arithmetic
   certificates, a hand-written topological assembly, and the hand-written analytic core. We could not follow some
   intermediate steps of the published proofs of [LPS-Ann] as written (Appendix A); our own replacement proofs are
   kept as an independent second route, with a few statements still only computer-certified.
4. **The derivation** (Section 3). The constant comes from a self-similar corner. The seam between two Ford families
   of Apollonian pieces satisfies a system of exact local laws indexed by the Farey tree; in rotated coordinates one
   shape number survives, the fixed point $\tau$ of an explicit contraction; the corner ratio is
   $\lambda=\tau^2/(\tau^2+\tau+1)$; a centre closure gives $h$.
5. **Evidence** (Section 5). Verified identities up to $33600\times50400$ agree with the closed form. Of the cap
   predictions written down before the corresponding results were known, all but one were exact and that one was off
   by one row; several were committed after the run had started. We are explicit about what this evidence can and
   cannot distinguish: the correctly predicted caps pin $h$ only to an interval of width about $1.2\times10^{-5}$ (about
   $4\times10^{-5}$ from the caps at $W=19200$ and 24000 alone); the pre-registered $W=28800$ cap separates the closed
   form from an older fitted value by one integer.

### 1.4 What this paper does not claim

- It does not claim an unconditional proof of the value $2h$. The proof rests on the trust base of Section 2.3:
  in particular the hand-written analytic core and topology have been checked only by AI referee sessions, and the
  match between the Lean statements of Trellis and the statements we use is checked by reading, not by machine.
- It does not claim human review. "Refereed" in this paper means checked by a separate Claude session acting as a
  referee (Appendix B). Those sessions can share blind spots with the sessions that wrote the proofs.
- It does not claim that the numerics single out the cubic. They are consistent with it, and they exclude the main
  alternative value of one measured parameter, but values of $h$ within an interval of width about $1.2\times10^{-5}$ predict the same large-grid caps.
- It makes no claim about the theorems of [LPS-Ann]: the items in Appendix A are about intermediate steps of proofs.
  We wrote to the authors on 13 Dec 2026; Wesley Pegden replied that there are real issues with the base cases and
  with one aspect of the adjacency rule, and that the authors have a complete Lean formalization of the paper,
  Trellis, which includes a detailed natural-language version of the corrected proof. No human expert has checked
  these items.

### 1.5 Organisation

Section 2 sets up notation and states the main theorem with a status table for every ingredient. Section 3 gives the
derivation of the closed form. Section 4 is the proof architecture: the Lean switch-height theorem, the scaling limit,
and the identification of the limit. Section 5 is the evidence. Section 6 lists open problems. Appendix A lists the proof
steps in the cited Annals paper that we could not follow as written; Appendix B describes how the work was produced.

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

The **Apollonian band packing** is the packing of the strip between the lines $x=-2$ and $x=2$ generated by the three
lines $x=-2$, $x=0$, $x=2$ and the unit circles centred at $(\pm1,2n)$, $n\in\mathbb{Z}$. Equivalently, it is the
Apollonian packing of the half-strip $0\le x\le2$ generated by its two boundary lines and the unit circles centred at
$(1,2n)$, together with its mirror image in $x=0$. (The line $x=0$ must be included: circles tangent to it, such as
the one labelled $(4,1+4i)$ in Appendix A, are not generated otherwise.) For a circle $C$ of the packing, $m(C)$ denotes the corresponding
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

**Trust base.** (a) Cited results: [LPS-Ann], covered by the authors' Lean formalization Trellis (built at commit
45094b2, Lean v4.33.0) through 42 bridge theorems of ours, both built and axiom-checked from scratch by a weekly CI
workflow (`.github/workflows/lean-trellis.yml`, first run 49285120764 passed on 14 Dec 2026), with the statement
matching checked by reading in `lines/L8/TRELLIS_CHECK.md` and audited by a referee session (R29); [LPS-GAFA], every
statement of which we used is re-proved here or replaced (line L13, `docs/citations_hardening.md`), by hand, and
refereed; the Crandall-Ishii-Lions comparison lemmas [CIL92]; and one fact from geometric measure theory, [Fed69,
2.10.25], which also has an elementary replacement. (b) Exact-arithmetic Python certificates (Section 4.4), a part of
them also in Lean. (c) The hand-written topology of the tiling assembly (Lemma G, Section 4.4), refereed; Lean's library
has no Jordan curve theorem, which it needs, and a search for an existing formalization is under way. (d) Steps B and
C (links 3 and 4), written and refereed.

**Theorem 3 (the value; given the trust base).** Assume (a)-(d). Then:

1. (A1) implies $h_\infty\le h$, that is, $\lim H_{\mathrm{switch}}(W)/W\le2h$.
2. (A1) and (A2) together imply $h_\infty=h$.
3. (A1) and (A2) hold for every circle of the band packing (Trellis, through the bridge; status table row 20a). Hence

$$\lim_{W\to\infty}\frac{H_{\mathrm{switch}}(W)}{W}=2h=1.3627941399\ldots,\qquad \lim_{W\to\infty}\frac{c(W)}{W}=h.$$

What this is conditional on, exactly: the trust base (a)-(d). In (a), the part about [LPS-Ann] is machine-checked
except for the statement matching, which is by reading. Parts 1 and 2 are proved here given (b)-(d) and the cited
results other than [LPS-Ann]; part 3 is the citation.

**Status of (A1) and (A2) (details in Section 2.4 and Appendix A).** Both are published [LPS-Ann] and now cited through
Trellis. We could not follow some intermediate steps of the published proofs as written: the published route to (A1)
goes through [LPS-Ann, Lemma 10.3], whose proof cites a clause of Lemma 10.2 that, as written, fails at the diamond
circle of curvature 12; and the Claim in Prop. 4.3, the base of the published proof of (A2), as written fails for a
4-cell set at denominator 3 (Appendix A). Before we knew of Trellis we wrote our own replacement proofs. They are no
longer on the critical path and are kept as an independent second route (status table rows 21-34). On that route:
(A2) is proved for every Ford and diamond circle, and for every other circle given the lower half of Lemma 10.3;
Lemma 10.3 is proved apart from four statements that are computer-certified but not fully proved ((R1) at the first
level, (R2) for its third junction type and one clause of its end case, the Ford base case with $c_4>0$, and FD-ID, the
identification of the sec. 9-10 odometers of Ford and diamond circles with those of sec. 4); and the re-proof of
Lemma 7.3 is written and refereed. Independently of both routes, (A1) and the needed half of Lemma 10.3 are
computer-certified for every circle of curvature at most 1500 by three implementations, and (A2) to curvature 600 by
two.

**Square regime.** On square grids the central block of 2s has side $(1-1/\tau)W+o(W)=0.4168436\,W+o(W)$. This value
was announced by Sportiello [Spo15], and Kalinin [Kal26] has posted a proof (not refereed) by another route.
Here, with the convergence step of Section 4.2 the limit exists, and it equals $1-1/\tau$ given the same trust base as
the main result (`lines/L19/THEOREM.md`, Theorem K2 via Theorem R1); the maximality input it needed is now cited
through Trellis; the pillar-regime constants of Section 3.10 are derived from measured structure,
not proved.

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
| 14 | Matching LPS's gap fill to the constructed outer pieces | [proved here], using [LPS-GAFA] Lemma 7.5 and Thm 7.2, both re-proved or replaced (L13, `docs/citations_hardening.md`) | `lines/L9/PROOF.md` 4.4 |
| 15 | $C^{1,1}$ of each gap fill; fill has full measure | [proved here] (L13 Theorem F, `lines/L13/C11_extension.md`, ref. R4; full measure with exact constants, `lines/L13/C1f_full_measure.md`); [LPS-GAFA] Thm 7.2 and sec. 7.2 are no longer cited | `docs/citations_hardening.md` |
| 16 | Disjointness of wall, seam-P and seam-Y hexagons; contact injectivity; side conditions (ledger rows FI-*, FII-*, S-*, G-a*, G-b3*, G-gY) | [computer-certified: `lines/L11/*_proof.py`, `lines/L10/leftwall_beta3.py` etc., all depths by tree self-similarity]; FI-W also [Lean] `lemma_WZ`; ref. R3b | `lines/L9/PROOF.md` 4.2 |
| 17 | Lemma G (tiling of the quadrant), Lemma T, fill reduction F | [proved here] (hand-written topology, no Jordan curve theorem in Mathlib); ref. R3a | `lines/L10/NOTES.md` 7.4, 9.2, 11.3-11.5 |
| 18 | Identification criterion (Theorem I): P1-P6 imply $u^*=u$ | [proved here, given cited CIL92 and Fed69 2.10.25] (LPS-GAFA Prop. 2.8 replaced by a proof via Jensen's lemma); ref. R2 | `lines/L9/NOTES.md` 4.0-4.13 |
| 19 | Eilenberg's inequality | [cited] [Fed69, 2.10.25], not checked against Federer's text; an elementary replacement (Banach indicatrix) is given in `lines/L13/C1bd_C2_C3.md` | ISSUES D4 |
| 20 | Monotone-limit form of the lower bound | [proved here, given LPS geometry] | `lines/L9/lower_bound_finitary.md` |
| 20a | **(A1) and (A2) for every circle of the band packing** ([LPS-Ann] Thms 1.1, 1.2) | [Lean, cited]: Trellis `IntegerSuperharmonicCharacterization` and `BandOdometerTheorem` at commit 45094b2, plus 42 bridge theorems (L8) for the forms we use (Prop. 4.3, the remark after Lemma 10.2, Lemma 10.5, the lower bound of Lemma 10.3 for every $k$); weekly CI `lean-trellis.yml`, first run 49285120764 passed on 14 Dec 2026, standard axioms only; statement matching **by reading** (`lines/L8/TRELLIS_CHECK.md`), audited by R29 | `lines/L8/TRELLIS_CHECK.md` |
| | ***Second route: our own re-proof of the [LPS-Ann] lemmas (rows 21-34). Not needed for Theorem 3.*** | | |
| 21 | (A2) for Ford circles, all $q$ | [proved here, given cited LPS-Ann Lemma 4.1, boundary clause of 4.2]; ref. R7 | `lines/L13/C1a_ford_repair.md` |
| 22 | (A2) for diamond circles, all $k$ | [proved here]; ref. R7 part D | `analysis/diamond_orch/DIAMOND.md` |
| 23 | (A2) for all other circles | [proved here, given cited LPS-Ann Def. 7.1, Lemmas 7.2, 7.3, Thm 7.4, sec. 9 restriction, Lemma 10.1, existence of $g_C$, **lower half of Lemma 10.3**, $\Delta\ge1$ on the web]; ref. R8, R9, R11; Lemma 4.4 replaced by Lemma BR' (ref. R8b) | `lines/L20/general_repair.md`, `lines/L21/P1-P3` |
| 24 | (A2) for every circle of curvature $\le600$ | [computer-certified: L20 `crosscheck.py` and referee 8's independent code, $c\le600$]; to $c\le1500$ given the 10.3 pattern | ISSUES F10 |
| 25 | Tile odometers exist for every circle (our proofs in place of Annals Lemmas 8.1, 9.6) | [proved here, given the Lemma 7.3 re-proof (row 32; T6 in the edge sense the proof uses is proved within the Ford base table) and L23 9.7]; ref. R14 | `lines/L27/STRINGS.md`, `lines/L23/REPORT.md` 10.6-10.13 |
| 26 | Lemma 10.3 pattern (both halves) for every circle: re-proof by induction over circles | [proved here, given rows 28, 29, 31, FD-ID (the sec. 9-10 odometer of a Ford or diamond circle equals the sec. 4 one up to affine terms; used without separate proof in [LPS-Ann]; [computer-certified: all 948 such circles, $c\le1500$]), the Lemma 7.3 re-proof (row 32) and cited Annals statements]; no analytic step open (R13); ref. R12, R13, R14 | `lines/L24/LAP.md`, `lines/L25/CHAINS.md`, `lines/L26`, `lines/L21/JC.md`, `lines/L27` |
| 27 | Earlier chain statements: (U'), (M), K2, (DF) with (DF-a), (N1), the generic half of (EF), (W2), (PA_1), (SS), (LE), (DS) | [proved here] or follow from rows 28-31; (SS), (LE), (DS), (DF-a), (M), (W2) and the unit-circle step are **still under referee audit** | README 8ba3aea, `lines/L21`, `lines/L24`-`L27` |
| 28 | (R1): a junction point of the parent level never reappears as a junction point inside a child tile's own triangulation | general (R1) [proved here, given its first-level case]; first-level case **[open]**, [computer-certified: 1832/1832 base states, $c\le600$]; owner L24 | `lines/L24` |
| 29 | (R2): each three-tile junction has a successor of the same shape one level down, including the Ford/Diamond end case (EF-4) | **[open]**, **volatile**; [computer-certified: exact piece-by-piece matcher, 3264 matched and 1776 end cases, $c\le600$]. Two of three junction types (2576 of 6560 cases to $c\le600$): [proved here], refereed (R15). Third type (3400 cases): what the argument uses at the junction is [proved here, given one certified statement] (refereed with small fixes); the successor statement is [computer-certified] only, two routes under way. End case (EF-4) (1984 cases to $c\le600$): written as a proof for every size; the tile part refereed (R21, PASS WITH FIX), the lattice/slope parts await referees (R20, R22); its first clause (how the seam ends at a Ford tile) is [computer-certified] only. Owner L23 | `lines/L23/REPORT.md` 11.11-11.24, `lines/L27/SINST.md`, README d1cf4d6 |
| 30 | The entry step at Diamond tiles | [proved here] for all five families, refereed (R15, R20, R21; fixes applied, scripts rerun); the face-transition table it uses has two independently written proofs that agree case by case (L27, L32; 36/36). Earlier [computer-certified: 288/288, $c\le600$] | `lines/L27/W2.md` |
| 31 | Base cases of the 10.3 induction: Ford tiles, Diamond tiles, centre | centre [proved here]; Ford with $c_4=0$ [proved here]; Ford with $c_4>0$ **[open]**, reduced by a refereed argument to a statement about the sides of a single tile, [computer-certified: $c\le600$]; owner L21. (Separate from the 7.3 base cases of row 32.) | `lines/L21` |
| 32 | LPS-Ann Lemma 7.3 (with T6), re-proved | [proved here], refereed, small write-up fixes being applied: Lemma 6.1 in edge form and T6 (edge sense) inside a joint induction. The circular step found in the proof of Claim 7.9 is fixed through a local statement about two tiles sharing an edge next to a third, [proved here] symbolically in all six tangency orders; reduction and proof refereed PASS. Base cases (not proved in [LPS-Ann], whose sec. 4 proves the odometer statements there, not the tile statements), now [proved here]: Ford tiles by finite symbolic tables over 11 ratio cells plus symbolic identities for the rotated and shifted orientations over four frame classes (signed form proved by a second referee), so for all sizes; Diamond tiles for every size by a stretching lemma reducing to $k=2,\dots,8$ (written argument corrected by the referee), using our refereed proof of Annals Lemma 9.7. Mirror-image Ford frames covered (refereed). The reflection reduction to the first curvature order is refereed as valid, and the relabelled identities are proved directly | `lines/L23/REPORT.md` 11, README d1cf4d6 |
| 33 | LPS-Ann Lemma 6.1 (used in 7.3) | as written, needs paths along square edges instead of the induced subgraph (Appendix A.3); the edge form the argument needs is [proved here] within the Lemma 7.3 re-proof (row 32) | `lines/L23/REPORT.md` 11.6 |
| 34 | (A1) and the Lemma 10.3 statement for every circle of curvature $\le1500$ | [computer-certified: three implementations, L20 `gtiles.py`, referee 8/10 torus toppling, L23 literal construction] | `lines/L9/PROOF.md` header |
| 35 | Closed forms of $\lambda$, $\mu$, $\beta$, $h$ and the cubic | [Lean] (algebra) | `Algebra.lean`, `Seam.lean` |
| 36 | Square-regime constants (square side $1-1/\tau$, pillar slopes) | square side: announced [Spo15], proof posted [Kal26] (not refereed, by another route); here given the same trust base as Theorem 3 (`lines/L19/THEOREM.md`, Theorem K2 via R1). Pillar slopes: derived from measured structure; algebra [proved here]; not a theorem | `lines/L7/derivation.md` sec. 7 |

Rows 21-34 are the second route (our own re-proof of the [LPS-Ann] lemmas). Theorem 3 does not depend on them; they would matter only if the citation of Trellis (row 20a) were withdrawn. On that route the remaining items are the certified parts of rows 26 (FD-ID), 28, 29 and 31, and the referee audits in rows 27, 29 and 32.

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

The square's side $1-1/\tau$ and the cubic itself are Sportiello's [Spo15]; Kalinin [Kal26] has posted a proof for the
square. What follows is our route to them from the seam family, extended to the pillar.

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
| $C^{1,1}$ of each gap fill | [proved here] (L13 Theorem F, refereed by R4 after one fix); [LPS-GAFA] Thm 7.2 no longer cited |
| Fill has full measure | [proved here] with exact constants (L13); [LPS-GAFA] sec. 7.2 no longer cited |
| Disjointness of wall, seam-P and seam-Y hexagons, contact injectivity (rows FI-*, FII-*, S-*, G-a*, G-b3*, G-gY) | [computer-certified] exact rationals, $\mathbb{Q}(\tau)$, interval and Bernstein bounds; scripts in `lines/L11/`, `lines/L10/`; all depths via tree self-similarity; one row (FI-W) also [Lean] |
| Lemma G (global tiling of the quadrant by gaps, patches, $P_0$, $Y_0$, band and corner), Lemma T, fill reduction F | [proved here] hand-written topology, refereed (R3a); not formalisable without a Jordan curve theorem |
| Corners: $Du^*$ bounded, $u^*\to0$ | [proved here] (Hessian growth $C(1+\ln 1/r)$, integrated along rays) |
| P3 for packing circles: Hessian in $\overline{\Gamma}_3$ | (A1); [Lean, cited] via Trellis (status table row 20a) |
| P3 for packing circles: Hessian not in $\operatorname{int}\Gamma_3$ | (A2); [Lean, cited] via Trellis (status table row 20a) |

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

The proof rests on a trust base that no human has reviewed, so the numerical evidence matters. This section says what was measured, how, and what the
measurements can and cannot distinguish. Fit errors below are ordinary least-squares standard errors from residual
scatter, with lattice quantisation treated as noise; they are not rigorous bounds.

### 5.1 Exact identities and exact $c(W)$

**Verified identities.** An identity is accepted only if it is stable and nonnegative, passes Dhar's burning test,
and is $\Delta$ of an integer function vanishing on the sink. Each equivalence class of the sandpile group has exactly one
recurrent configuration, so a configuration passing these checks is the identity, however it was produced. This lets
a fast heuristic solver be used safely: it starts from an integer guess $U_0\le U^*$ built from a smoothed, rescaled
solution at half the width, and topples legally. By least action no cell topples more than $U^*-U_0$ times, so the
process ends exactly at $e$; an overshooting guess is caught by the burning test (it rejected six during this work).
Identities have been verified this way on grids up to $33600\times50400$. These have more cells than any other we know
of ($1.24\times10^9$ and $1.69\times10^9$) but a shorter side than the $32768\times32768$ squares of [Rooi26].
Seeding from a half-size identity is not new (it is used in [Rooi26] and elsewhere); what we have not found elsewhere
is a seed taken from the continuum solution. Brute force at $4800\times7200$ would take an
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
| 28800 | 19625 | 19625 | clean: committed about 1.5 hours before the run started |
| 33600 | 22896 | 22896 | clean: committed 12 s before the run started |

The large-width predictions (L14) use the rule "the unique integer in $h(W+1)+[-0.12,0.93]$", where the band is
the empirical cap offset range over L1's 34 widths. They therefore test the closed form plus an empirical $O(1)$ offset,
not a proved bound. L16's certified table later showed offsets as low as $-0.28$, so the band rule can fail by one.

**Resolution.** The same rule applied to other values of $h$ gives the same predictions over a whole interval. The cap
13084 at $W=19200$ is predicted for $h\in[0.681374,0.681429]$, and 16355 at $W=24000$ for $h\in[0.681391,0.681435]$.
Both together allow

$$h\in[0.681391,\ 0.681429],\qquad\text{total width } 3.8\times10^{-5},$$

which contains the closed form $h=0.6813971$ and also, for example, $h=0.681425$, the slope of a straight-line fit to
the ten caps at $W=840,\dots,7200$ that was used before the closed form was known. (Computation: `analysis/h_interval.py`, exact
rationals.) Using all seven correctly predicted widths from 10800 up, the same rule allows $h\in[0.6813922,0.6814193]$
up to $W=24000$ (width $2.7\times10^{-5}$), and $h\in[0.6813922,0.6814041]$ (width $1.2\times10^{-5}$) once 28800 is
added; 33600 adds no further constraint (`analysis/predictions/h_interval.py`). The 28800 run separates the closed
form from 0.681425 under this rule (19625 versus 19626); its cap is 19625, and at 33600 the cap is 22896, again as the
closed form predicts (0.681425 gives 22897). These are discriminating integers, consistent with the cubic but not by
themselves a proof of it. The band is empirical, and the miss at 13200 shows it is slightly too narrow.

So the large-grid caps confirm $h$ to about 6 significant digits, and the 28800 cap excludes the older fit 0.681425
under the band rule. They do not single out the cubic among nearby
algebraic numbers. The evidence specific to the closed form is the derivation itself, and the separately measured
quantities in Section 5.4, which test other consequences of the same $\tau$.

### 5.4 Other measured constants

All are fitted on exact Ford pieces of verified identities (pieces are exactly quadratic plus a periodic function,
with fit residual about $10^{-8}$), and extrapolated in $1/L$.

| Quantity | Closed form | Measured | Data | Source |
|---|---|---|---|---|
| $\beta=S_\eta(0)$ | 0.1889392 | $0.188932\pm0.000038$ (pull $-0.2$) | $W\ge2000$, 22 widths, exact contacts only | `lines/L1/NOTES.md`, `pulls.py` |
| corner ratio $\lambda$ | 0.5199592 | $0.519987\pm0.00014$ | 12 widths, $W\ge600$ | `lines/L3c/NOTES.md` |
| corner ratio $\lambda$, **their data** | 0.5199592 | $0.5200\pm0.0001$; model window $[0.51993,0.519996]$ | [Rooi26] | [Rooi26] |
| square side slope $1-1/\tau$, **their data, out of sample for us** | 0.4168436 | free slope 0.4168424 (differs by $1.2\times10^{-6}$); with the slope fixed, residual trend $-1.2\times10^{-6}$ per unit $n$ | 135 certified squares, $n=1000,\dots,32768$ [Rooi26] | `analysis/prior_art/rooikappie_check.txt` |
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

1. **Statement matching for Trellis by machine.** The [LPS-Ann] results are cited through Trellis and 42 bridge
   theorems, machine-checked; that their statements mean what our written proof uses is checked by reading
   (`lines/L8/TRELLIS_CHECK.md`). Closing this gap needs the analytic core in Lean.
2. **The second route (optional).** Our own re-proof of the [LPS-Ann] lemmas is no longer needed. Finishing it would
   give an independent check: the certified parts of rows 26 (FD-ID), 28, 29 and 31, and the referee audits of rows
   27, 29 and 32.
3. **Derive the structural hypotheses.** The derivation in Section 3 rests on S1-S5. The proof avoids them by
   construction, but a direct proof that the tangency graph of the packing is the contact graph of the patches
   (S2) would explain why the construction is the right one. The needed statement is an extension of
   [LPS-GAFA, Cor. 1.4] to curvilinear triangles with one side on a line of the packing.
4. **Formalisation.** Moving the remaining seam-side certificates into Lean needs a verified polynomial checker (in
   progress); the topological assembly needs a Jordan curve theorem, which Mathlib does not have (a search for an
   existing formalization is under way); the analytic core (Steps B-D) is not formalised.
5. **The exact switch row for every width.** $c(W)$ is certified for each computed width only. Is there a formula, or
   an algorithm polylogarithmic in $W$? Is $\lvert c(W)-h(W+1)\rvert$ bounded? The data say $c(W)-h(W+1)$ is in $[-1.28,0.09]$
   for every certified $W\ge200$. The only quantitative rate in the literature we know of, [PS20, Thm 22], does not
   apply: its approximation hypothesis fails here, and its window would be of order $n^{15/16}$, most of the cap at
   the widths computed. Simple formula classes (Beatty sequences, low-degree polynomials, linear recurrences of
   bounded order and others) have been excluded by certificate on $W\le2963$; this is work in progress elsewhere in the
   project and not part of this paper's claims.
6. **The pillar regime as a theorem.** The pillar-regime constants (Section 3.10) are derived from measured structure.
   The square's limit $1-1/\tau$ itself was announced by Sportiello [Spo15] and has a posted proof by Kalinin [Kal26];
   the pillar slopes and the pillar's death at $2h$ have no proof.
7. **De Rham.** Whether de Rham's 1957 paper on two-map curves already contains the seam's curve family; we have not
   been able to read it.

---

## Appendix A. Proof steps in the cited Annals paper that we could not follow as written

No theorem of Levine, Pegden and Smart [LPS-Ann] is in question here, and our computations agree with the paper's
conclusions on every circle we tested. What follows is about intermediate statements and steps inside proofs. These
items were found and checked by Claude (AI) sessions only, with no human review. We wrote to the authors on 13 Dec
2026. Wesley Pegden replied that there are real issues with the base cases and with one aspect of the adjacency rule,
and that the authors have a complete Lean formalization of the paper, Trellis (linked from his website), which
includes a detailed natural-language version of the corrected proof. We built Trellis at commit 45094b2 (Lean
v4.33.0): it compiles with no `sorry`, and every result we map uses only Lean's standard axioms. The matching of its
statements to the ones we use is recorded in `lines/L8/TRELLIS_CHECK.md`. Four convention items (string offsets in
Lemma 8.1, the unit-string diagonal rule, a sign convention for base vectors, and the transfer to our tile odometers)
are reconciled: all four are conventions, and no statement we use changes. We also wrote 42 Lean theorems that derive
the forms we use from Trellis's results: Prop. 4.3 in our form, the remark after Lemma 10.2, Lemma 10.5, and the lower
bound of Lemma 10.3 for every multiplicity $k$. A weekly CI workflow builds Trellis at the audited commit and then
these bridge theorems, from scratch, and checks the axioms; its first run passed on 14 Dec 2026. So we now cite
Trellis for these statements. The items below record what we could not follow in the paper and our own replacement
proofs, which are no longer needed. Numbering is that of arXiv:1309.3267v4; we have not compared the published Annals
text. Hand-checkable versions of the smallest examples, with standalone scripts, are in `docs/annals_minimal_checks.md`.

### A.1 Prop. 4.3, Claim (and Lemma 10.5, which uses the same scheme)

*What we could not follow.* The Claim is the induction step in the maximality proof for Ford circles; its Case 4
applies the induction hypothesis to $Y\cap E_2$. As written, the Claim fails for a 4-cell set at $q=3$: with
$p/q=1/3$, $g(x)=\lceil x_1x_2/3\rceil$ and $Y=\{(2,2),(3,2),(3,3),(2,3)\}$, at $(2,2)$ we have $\Delta g=-2$ and
$\Delta 1_Y=-2$, so the difference is 0 rather than $>1$ (`lines/L13/C1a_followup.md`). The proposition itself holds
in every case tested. Lemma 10.5, for general circles, uses the same scheme. (Re-derived by referees 4 and 5.)

*Our replacement proof.* Proved for Ford circles (`lines/L13/C1a_ford_repair.md`, refereed) and diamond circles
(refereed); for all other circles proved given cited lemmas that include the lower half of Lemma 10.3, which is itself
re-proved (A.2). Certified to curvature 600 by two independent programs. Now covered by Trellis.

### A.2 Lemma 10.2 (second clause) and Lemma 10.3 (Laplacian rule inside a tile)

*What we could not follow.* As written, the second clause of Lemma 10.2 fails at the diamond circle of curvature 12
($w=17+12i$, at $x=(-1,-1)$, with the pair $h^1=T_1^+$, a $2\times2$ block, and $h^2=T_3^-=\{(-1,-2)\}$: the clause
predicts 0, the value is 1; `lines/L23/REPORT.md` sec. 4), and the proof of Lemma 10.3 cites it. Further case-level
issues in that proof were found by our own implementation and rechecked by hand, on small circles (curvature 28, 33
and 52), by a separate AI referee session, not by a human (`docs/referee_10.md`).

*Our replacement proof.* An induction over circles plus chain statements; audited twice, no analytic step open. Three
combinatorial statements are open, (R1) at the first level, (R2) at its third junction type and one clause of its
Ford end case (EF-4), and the Ford base case with $c_4>0$, certified to curvature 600, plus the Ford and diamond
identification it uses (FD-ID), certified to curvature 1500 (status table rows 26, 28, 29, 31). Now covered by
Trellis.

### A.3 Smaller items: conventions, likely misprints and degenerate cases

- **Lemma 6.1** (criterion for a tiling, used in 7.3): needs paths along square edges instead of the induced
  subgraph. That version holds in all 1,624 test configurations, and the real tiles never meet the difference
  (checked to curvature 1500). Our proof of the edge version is written and refereed as part of the 7.3 re-proof.
  Trellis makes the same correction.
- **Lemma 8.1** (string concatenation): the unit-parent case needs diagonal steps, and one area step in the proof
  needs an extra condition that holds in every instance tested. We have a new proof for every circle, refereed.
- **Lemma 9.6** (tiling at Ford and diamond circles): the proof uses the generic picture, and corner contacts at Ford
  tiles need separate treatment (smallest case $C_0=(4,1+4i)$). The form our proof uses is proved for every circle,
  given Lemma 7.3 (re-proved here, with its Ford and diamond base cases) and Lemma 9.7, whose proof a referee has
  passed with write-up fixes, now applied. Trellis handles the corner contacts too.
- **Def. 9.3, unit-circle base value**: printed as $\operatorname{Im}(z)/2$; the lattice gives $\operatorname{Im}(z)$.
- **Sec. 5, base a-vectors**: two printed values do not satisfy Lemma 5.1(d); the values it forces are consistent.
- **Lemma 7.3 at Ford and diamond circles**: the proof says these cases were addressed earlier, but sec. 4 proves the
  odometer statements there, not the tile statements 7.3 needs (tiling, touching pieces, decomposition). They are
  elementary; we have written them as finite tables (status table row 32).
- **Lemma 7.3, clause T6 at Ford circles**: read with "intersects" meaning sharing a point, as the paper's
  definitions give, the first clause does not hold at Ford circles with $q_2\ge2$, which its hypothesis covers; it
  fails at exactly four single corner points (in all 752 such circles to curvature 1500, and, by a referee's
  argument, at every such circle). Read as sharing an edge, it holds there for every size. A line-by-line audit of
  every use, in the paper's proofs and in ours, found none that needs the point reading at these circles.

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
  line-check the Annals maximality proof, and the step we could not follow there was found later by another line). They are not a substitute for human review.
- **No human review.** No human expert has checked any proof, certificate or counterexample in this paper.
- **Certificates.** Every computer certificate uses exact arithmetic: rationals, exact arithmetic in $\mathbb{Q}(\tau)$, interval
  arithmetic with verified signs, and Bernstein-basis positivity. Each certificate in the Step D ledger was rerun from
  a clean copy by the orchestrator with an identical log, and audited by referee 3b, who also checked that
  mutated (false) inequalities are rejected. The $c(W)$ table and the Annals checks are certificates of the same kind
  but not in Lean; their checks run inside the producing programs.
- **Lean.** Lean 4 with Mathlib: about 1,230 hand-written theorems and lemmas plus 3,785 generated certificate
  instances, with only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`), no `sorry`, no
  `native_decide`, checked by CI on every change. A separate weekly CI job builds the authors' Trellis formalization
  of [LPS-Ann] from scratch at a pinned commit, with our 42 bridge theorems, scans both code bases for proof-skipping
  shortcuts and checks the axioms; its first run passed on 14 Dec 2026. Scope: the switch-height theorem and the
  identity characterisation (no hypotheses); the seam algebra (with the seam laws as hypotheses); the seam
  certificates and the cross-family contact checks; the hexagon, chord-rule and $\Lambda_Y$ lemmas; and the cited
  [LPS-Ann] results via Trellis. Not in Lean: the analytic core (Steps B-D), the topology, the remaining certificates,
  the statement matching to Trellis (by reading), and our own re-proof of the cited Annals lemmas.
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
- [Kal26] Kalinin, The limiting central square of the sandpile identity, posted 10 December 2026 on the author's
  website (GitHub kilin-math/kilin-math.github.io at 23c2561, assets/sandpile_central_square_simplified.pdf). Not
  peer-reviewed. (Read by the project's librarian.)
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
- [Errata26] ikorfale/errata-sandpile, GitHub repository (October to November 2026), by a Claude agent. Not
  peer-reviewed.
- [Pao12] G. Paoletti, Deterministic Abelian Sandpile Models and Patterns, PhD thesis, Univ. Pisa, 2012 (Springer
  Theses, 2014).
- [Rooi26] rooikappie/abelian-sandpile-identity, GitHub repository (23 to 29 November 2026), teams of Claude agents,
  maintainer Dirk Lucas; MIT / CC-BY. Not peer-reviewed.
- [PS13] W. Pegden, C. K. Smart, Convergence of the Abelian sandpile, Duke Math. J. 162 (2013) 627-642.
  arXiv:1105.0111.
- [Spo15] A. Sportiello, The limit shape of the Abelian Sandpile identity, workshop abstract, ICERM, 2015. (Abstract
  read by the project's librarian; Kalinin quotes the same value.)
- [PS20] W. Pegden, C. K. Smart, Stability of patterns in the Abelian sandpile, Ann. Henri Poincaré 21 (2020).
  arXiv:1708.09432.
- [BR24] A. Bou-Rabee, Integer superharmonic matrices on the F-lattice, Adv. Math. 436 (2024). arXiv:2110.07556. (Sections 1-2 read; source of the finite-set reduction
  idea behind Lemma BR'.)

