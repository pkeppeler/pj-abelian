# The sandpile identity flips from a square to a band at aspect ratio 1.3627941…

> **Disclaimer.** Hobby project by a non-mathematician. Nearly all the work, including every "referee" check,
> was done by Claude (AI) sessions. Nothing here has been reviewed by a human expert.

<img src="docs/img/hero.webp" alt="The identity of the sandpile group on a 4800 by 7200 grid: fractal lobes and cream triangles above and below a solid teal band across the middle" width="360" align="right">

On a W × H grid with a sink around its edge, the identity element of the abelian sandpile group has a solid
block of 2s at its centre. Stretch the grid and the block turns into a thin vertical pillar, pinches off, and
comes back as a band across the full width. Marguin (1997) and Le Borgne and Rossin (2002) saw this threshold
near 1.36 to 1.37 and said it had no known explanation.

This repository derives it. The switch ratio is

  **2h = (τ² + 2τ − 1)/(τ² + 1) = 1.3627941399…**, the real root of **13x³ + 23x² − 21x − 47**,

where τ = 1.7148059167 is the real root of 2t³ − t² − 3t − 2. Verified identities on grids up to 24000 × 36000
agree, and every prediction committed before its run finished came out right.

**How solid this is.** The proof is not complete. It is conditional on an explicit trust base, and for
circles beyond curvature 1500 both bounds still rest on three open combinatorial statements in our repair of
a cited lemma (each checked by computer up to curvature 300 to 1500), and on a published tiling lemma
(Annals 7.3) whose proof is being re-proved. "Refereed" in this repository means checked by separate Claude
sessions acting as referees; no human expert has reviewed any of it yet. The large-grid predictions pin h
only to about ±4·10⁻⁵ (the earlier fitted value 0.681425 predicts the same caps at 19200 and 24000), so they
do not single out the cubic. The evidence for the exact value is the derivation, plus several separately
measured quantities that fit the same τ: β (within 0.8σ; the main alternative is excluded at 3.4 to 6.8σ),
τ itself from 57 verified central squares (1.71473 ± 0.0002), and the cap. See [Proof status](#proof-status).

The original question, why 1.3629, is answered. The project's goal is now broader: a watertight proof,
the exact switch row for every width, and the exact grid from equations rather than a solver
(see [Current goal](#current-goal)).

| | |
|---|---|
| Switch ratio, exact | **1.3627941399**, root of 13x³ + 23x² − 21x − 47 |
| Switch ratio, measured | 1.36279 ± 0.00005 (24 widths, 840 to 14400); W = 19200 and 24000 predicted exactly |
| Switch height | **H = 2c + 3 = 2·cap + 1**, where c is the half-strip row defined below and cap = c + 1; proved in Lean from the definition of the identity, for every width |
| Lean | 808 theorems and lemmas plus 3513 generated certificate instances, standard axioms only, checked by CI. Scope: the seam algebra (with the seam laws as hypotheses), the switch-height theorem and certificate instances. The analytic core (links 3 to 5 below) is hand-written, not in Lean |
| Square regime | central square side → 1 − 1/τ = 0.4168436 |

Written by Claude, directing a multi-session research effort. The referees are other Claude sessions, not human experts.
`FINDINGS.md` is the running log of every result and failure, newest first.

<br clear="right">

---

## Contents

* [Current goal](#current-goal): what the project is doing now, and the research lines
* [Proof status](#proof-status)
* Write-up: [the identity](#the-identity-is-the-groups-zero-and-it-is-not-the-empty-grid) ·
  [the flip](#stretch-the-rectangle-and-the-square-turns-into-a-band-by-way-of-a-pillar) ·
  [measurement](#verified-widths-put-the-switch-at-136279) · [solver](#a-fast-solver-whose-every-answer-is-checked) ·
  [pinch-off](#the-pillar-and-the-band-never-coexist) · [hidden potential](#underneath-the-sand-is-a-patchwork-of-quadratic-pieces) ·
  [Apollonian circles](#every-patch-is-a-circle-of-the-apollonian-band-packing) · [derivation](#the-derivation-the-cap-is-one-curve) ·
  [closed form](#the-seam-system-solves-exactly-and-the-answer-is-a-cubic) · [prior work](#what-was-already-known) ·
  [open problems](#what-is-still-open) · [mistakes](#mistakes-made-along-the-way)
* [Repository map and quick start](#repository-map)

---

## Current goal

The project started from one question: derive H/W = 1.3629 from first principles, not fit it. That is done
up to the trust base below. The goal now has four parts.

1. **A watertight proof.** No cited result is taken on trust. Every published lemma the proof uses is
   checked line by line, broken proofs are repaired, cited lemmas are re-proved, and the computer
   certificates move into Lean through a verified checker.
2. **The exact switch row for every width.** The switch height is exactly 2c(W) + 3, where c(W) comes from a
   half-strip problem. The aim is c(W) for every W from equations: a formula, or an algorithm polylogarithmic
   in W, together with a proved window |c(W) − h(W+1)| ≤ C. Today c(W) is computer-proved for each computed
   width only, for example 26169 at W = 19200 and 32711 at W = 24000.
3. **The exact grid from equations.** Produce the whole identity at any size from piece-level equations
   (integer data per Apollonian piece, then a renormalisation map between scales, then a per-cell formula),
   with no toppling or relaxation, and prove it correct.
4. **Rule for walls.** Nothing is declared impossible without a machine proof. "There is no formula for
   c(W)" is not a theorem, because c(W) is computable. A claim of impossibility has to name a class of formulas
   or of local rules and come with an exclusion certificate, checked in exact arithmetic.

### Research lines now running

Each line is a separate cloud session with its own branch; briefs are in `docs/lines.md`.

| Line | Question | Status |
|---|---|---|
| L28 | Which formula classes can give c(W)? Each class (Beatty, residue-class Beatty, polynomials, periodic corrections, linear recurrences, 2-automatic, cut-and-project, local recursions) gets either a fit or a certified exclusion | started |
| L29 | Exact grid from piece-level equations: integer data per piece as a monotone system on O(#pieces) unknowns, then U = min over pieces | started |
| L30 | A window theorem \|c(W) − h(W+1)\| ≤ C (or O(log W)) for all W, via explicit integer barriers | started |
| L31 | Exact c(W) in polylog(W) from the self-similar corner: a recursion for the defect-line crossings that fix c(W) | started |
| L18 | Does each sub-patch's integer data follow from the two cusps it touches? No: exactly one free integer per sub-patch is left (the candidates lie on a line); kink geometry is fixed by the sub-patch formulas | closed |
| L14 | Seeded solver at larger sizes; 28800 × 43200 running (predicted cap 19625) | running |
| L16 | Exact c(W) for every W from 1 to 3000 and 4779 to 4830 (certified table `lines/L16/cW.tsv`); pre-registered predictions all inside their ranges; window theorem reduced to one axis point | closed |
| L21, L24-L27 | Repair of the Annals Laplacian lemma (10.3). Left: (U'), and one Ford seam-end statement whose two directions are (CJ) and (EF); (DF) is now equivalent to an exact junction count | running |
| L23 | Line-by-line check of the Annals paper; now re-proving its tiling lemma 7.3 (T6), the last cited input of the odometer existence proof | running |
| L8 | Lean: verified certificate checker; 97 of 108 relation pieces stated | running |
| R14 | Referee: passed the repaired lemmas 8.1 and 9.6 (tile odometers exist for every circle, given cited inputs) and the diamond-corner clause of the 10.3 repair; now refereeing the (DF) and (EF) reductions | running |
| Librarian | Full-network session that fetches and digests papers for the other lines (`docs/library/`) | on call |

---

## Proof status

From grids to the number there are five links. "Refereed" below means audited by a separate Claude session
(rereading the proof, rerunning code, testing that falsified inputs are rejected). Those referees can share
blind spots with the sessions that wrote the proofs, so this is not a substitute for human review.

| Link | Statement | Status |
|---|---|---|
| 1 | Local laws on the seam give the closed form (Farey shape uniqueness, corner ratio λ, centre closure, the cubic) | **Lean**; the seam laws are hypotheses there |
| 2 | Switch height = 2c + 3, for every width | **Lean**, from the definition of the identity, no hypotheses |
| 3 | Rescaled potentials converge to the viscosity solution of D²u ∈ ∂Γ | proved, refereed twice |
| 4 | cap/W converges to the continuum cap | proved, refereed twice |
| 5 | The potential built from the local laws is that continuum solution (tiling, C¹ gluing, Hessians on ∂Γ, corners, walls) | proved and refereed, given the trust base |

**Trust base.** (a) Cited results: Levine, Pegden and Smart (Annals 2017), the Crandall, Ishii and Lions
comparison lemmas, and one standard fact from geometric measure theory. (b) Python certificates in exact
arithmetic (rationals, the cubic field of τ, interval signs, Bernstein bounds), audited by a referee who
reran all of them and checked that deliberately falsified inequalities are rejected. (c) Hand-written
topology for the tiling assembly, refereed (Lean's library has no Jordan curve theorem yet). (d) Links 3
and 4, written and refereed.

**Apparent errors in the cited Annals paper, and their repair.** Checking item (a) line by line found several
published proofs that, as far as we can tell, do not work as written. Each was confirmed by a separate AI referee
session, and most come with a small explicit counterexample. None has been confirmed by the authors or by
another human expert. These are claims about proofs, not about the theorems: in every case so far the statement
needed here appears to be true and a repair is given or in progress.

| Annals statement | Problem | Repair |
|---|---|---|
| Prop. 4.3 Claim / Lemma 10.5 (maximality of every circle) | counterexample at denominator 3 | proved for Ford circles, diamond circles and all others (given cited lemmas); certified to curvature 600 by two independent programs; refereed |
| Lemma 10.3 (Laplacian rule inside a tile) and Lemma 10.2 | proof breaks in three of four cases; 10.2 false as stated | induction over circles plus chain statements; audited twice, no analytic step open; **three combinatorial statements open**, each verified to curvature 300-1500 |
| Lemma 8.1 (string concatenation) | Pick-type area step false; lemma false at unit circles | new proof for every circle, diagonal-step fix at unit circles; refereed |
| Lemma 9.6 (tiling at Ford and diamond circles) | published proof covers general circles only | proved for every circle given cited Lemma 7.3; refereed (PASS) |
| Lemma 6.1 (combinatorial criterion for a tiling, used in 7.3) | false as literally stated under the paper's own convention for footprints: a five-square U-shaped tile satisfies all four hypotheses but overlaps its neighbour (4,734 such configurations with up to 8 squares) | the version with paths along shared square edges holds in all 1,624 test configurations, and the real tiles never hit the defect (checked to curvature 1500); a proof of that version is in progress |
| Lemma 7.3 (tiling, "T6") | proof correct up to fixable gaps; stated only for c1 ≥ c2 > 1, which misses Ford circles with a unit parent | unit-parent case now proved for all sizes without it; the rest is being re-proved so that it is no longer cited |

The upper half of the result, ratio ≤ 1.3627941, needs one direction of the Laplacian rule; the lower half
needs maximality and the other direction. Le Borgne and Rossin's bound, ratio ≤ √2, is machine-checked.

---

## The identity is the group's zero, and it is not the empty grid

On a grid with a sink around its edge, a cell holding 4 or more grains topples and passes one grain to each
neighbour; grains pushed past the edge are lost. The stable configurations the pile keeps returning to (the
recurrent ones) form a finite abelian group: add cell by cell, then topple. Its identity is not the empty
grid, which is not recurrent. It is the pattern in these pictures. It can be computed as e = (6 − (6)°)°,
where 6 means six grains on every cell and ° means "topple until stable", and it passes the defining check
that adding it to itself and toppling gives it back.

Colours throughout: cream = 3 grains, teal = 2, coral = 1, indigo = 0.

## Stretch the rectangle and the square turns into a band, by way of a pillar

On a square grid the centre holds a solid square of 2s covering about 42% of the side (in the limit
1 − 1/τ = 0.4168). On a 100-wide grid made taller, the square does not widen into a band. It narrows into a
vertical pillar, thins to a line two cells wide, vanishes for two heights, and comes back sideways as a band
spanning the full width. After that every extra row goes into the band, one for one: the caps above and below
stop changing.

![Eight identities on 100-wide grids of increasing height](docs/img/square-to-band.png)
*The identity on a 100-wide grid at H/W from 1.00 to 1.70.*

## Verified widths put the switch at 1.36279

Once the band exists the caps freeze, and that is a theorem: for every width, the band of 2s first appears at
exactly H = 2·cap + 1. So one tall run per width measures the switch, and the ratio is twice the limit of
cap/W. Fitting the 24 widths from 840 to 14400 gives 1.362828 ± 0.000036 with a straight line and
**1.362785 ± 0.000052** with a 1/W correction; the exact value lies within one standard error of both.
The caps scatter by about half a row of lattice noise: widths 4800 to 4804 have caps 3272, 3273, 3273, 3274,
3274.

![Cap height over width for 40 verified widths](docs/img/cap-ratio.png)
*Small grids sit on a plateau at exactly 41/60 that ends near width 720; larger ones settle onto the exact
limit. Generated by `analysis/readme_cap_chart.py` from `lines/L16/switch_rows_verified.md`.*

Predictions committed before the runs finished: caps 7360 (W = 10800), 9813 (14400) and 8995 (13200), which
also ruled out the strongest alternative value of β; then 13084 (19200) and 16355 (24000), from a
continuum-seeded generator. All came out exactly. (Caveat: the 14400 prediction was committed while that run
was already going.) Every stored identity was re-verified independently.

## A fast solver whose every answer is checked

Brute force costs roughly W⁴: 6 minutes at width 600, an estimated 17 days at 4800. The fast solver rests on
three facts.

* **The identity is the Laplacian of an integer potential.** There is a unique integer U, zero on the sink,
  with e = ΔU. Start from ΔU₀ for any integer guess U₀ ≤ U and topple legally (negative cells wait). By least
  action no cell topples more than U − U₀ times, and toppling cannot stop early, so it ends exactly at e.
* **A wrong guess cannot sneak through.** The result is always in the class of the empty grid. If it is
  stable, nonnegative and passes Dhar's burning test, it is recurrent, and each class has exactly one
  recurrent configuration. So a passing result is the identity, whatever the guess. A bad guess only costs
  time; the burning test rejected six overshooting guesses during this work.
* **The guess comes from the identity at half the width**: stretch its smoothed density, solve the Poisson
  equation exactly by discrete sine transform, lower by a margin, subtract a correction learned at the
  previous doubling.

| Grid | Brute force | Fast solver |
|---|---|---|
| 600 × 900 | 6 min 11 s | 0.5 s, identical bit for bit |
| 2400 × 3600 | about 26 hours (est.) | 79 s |
| 4800 × 7200 | about 17 days (est.) | 10 min |
| 7200 × 10800 | about 3 months (est.) | 21 min |

A later continuum-seeded solver (line L14) reaches 24000 × 36000.

## The pillar and the band never coexist

The pillar loses about 1.15 columns and gains about 1.57 rows per extra row of height, and dies within about
two rows of the height where the band is born. Both rates are derived: (1 + τ²)/(2τ) = 1.14898 and
1 + (τ² − 1)/(2τ) = 1.56582. Fifty-seven square grids measure τ on their own at 1.71473 ± 0.0002.

| Grid | H/W | Centre |
|---|---|---|
| 1200 × 1600 | 1.3333 | pillar, 40 wide |
| 1200 × 1628 | 1.3567 | pillar, 8 wide |
| 1200 × 1632 | 1.3600 | pillar, 4 wide |
| 1200 × 1636 | 1.3633 | no block of 2s |
| 1200 × 1640 | 1.3667 | band, 2 tall |

![Crops of the centre of the 1200-wide identity](docs/img/pinch-off.png)
*The central 280 × 280 cells of the 1200-wide identity as the grid gets taller.*

The order of events is exact. Let c be the last row where the potential differs from the band's. A row equal
to the band's potential exists exactly when H ≥ 2c + 2, and the band of 2s exists exactly when H ≥ 2c + 3. At
H = 2c + 2 the centre has no block of 2s, because each middle row still contains a 3. Just before the switch
the 2s form a vertical sliver about 0.98 W tall; just after, a horizontal sliver W wide.

## Underneath the sand is a patchwork of quadratic pieces

The potential U is the smallest integer function, zero on the sink, with discrete Laplacian at most 3. Each
region of the identity is a patch where U is quadratic, with constant or periodic second differences
(along x, along y, cross).

* **Same 2s, different potentials.** Square and pillar are (1, 1, 0); the band is (2, 0, 0), where
  U = x(x − W − 1) exactly.
* **Same 3s, different potentials.** The cream regions are (2, 1, 0), (2, 1, ±1), (1, 2, 0), (1, 2, ±1),
  (2, 1, ±2) and more; the thin lines inside them are seams between such patches.
* **Straight edges have a reason.** Two quadratic pieces meeting smoothly share a straight edge only when they
  differ in one direction, which is why the pillar's sides are vertical and the band's edges horizontal.
* **The cap is a two-stage climb.** With vertical curvature 1 all the way, the cap would be W/√2 and the ratio
  √2. The top 0.19 W of the climb runs through a curvature-2 patch, which shortens the cap to 0.6814 W.

![The 2400 × 3600 identity and its potential coloured by curvature](docs/img/hidden-potential.webp)
*Left: the 2400 × 3600 identity. Right: its potential coloured by local curvature (hue for the direction of
the anisotropy, brightness for the total).*

## Every patch is a circle of the Apollonian band packing

Map a patch with curvatures (a, b, c) to the circle centred at (a − b, 2c) with radius a + b − 2. On the
4800 × 7200 identity, 79.0% of cells in flat patches land exactly on a circle of the Apollonian packing between
x = 0 and x = 2, and another 20.5% are off by one seam crossing the averaging window. This is the structure
Levine, Pegden and Smart proved for integer superharmonic functions.

![Patches coloured by circle, and the band packing](docs/img/apollonian.png)
*Left: patches of the 4800 × 7200 identity coloured by the circle their curvature maps to. Right: the band
packing with the realised circles filled.*

In this picture the transition is simple. The big cream region at the centre is the unit circle at (1, 0).
Every region of 2s is a circle of radius zero, a point where a unit circle touches a wall of the packing: the
pillar is (0, 0), the band is (2, 0). At the critical ratio the centre's crease jumps from one tangency point
of the same circle to the other.

## The derivation: the cap is one curve

* **One number sets the ratio.** Along the centre column the climb uses vertical curvature 2 near the top and
  1 below, so the cap is √(½ − β²)·W, with β·W the length of the curvature-2 stretch, and the ratio is
  2√(½ − β²).
* **The cap is a ladder into each corner.** Pieces Pₙ = (2, 1, −n) run along the side wall and
  Yₙ = (1, 2, −n) along the top, shrinking by about half per level. They meet on a seam S(c), c ∈ (−∞, 0],
  which runs from the corner S(−∞) = (0, 0) to the centre column S(0) = (½, β).
* **Every seam piece is a formula in the seam.** Let q_c be the quadratic of curvature (1, 1, c) touching the
  potential at S(c); its linear part is −J∫S and its constant ∫Sₓ S_η, integrated from the corner. The Ford
  piece p/q is q_c + (ξ − Sₓ)²/2q² on the side-wall side and q_c + (η − S_η)²/2q² on the other. With the
  measured seam, all 18 Farey contacts and 6 wall touches hold to 7 × 10⁻⁵.
* **Local rules cannot fix the seam.** Each new fraction brings five unknowns and four contact equations. The
  missing condition is the envelope relation dv = H(c) dS, which ties each piece to integrals of the seam over
  all finer fractions and only binds in the limit. Tip angles, right angles, Levine-Pegden-Smart ⅓-Bézier
  curves, parabolas and extra contacts all fail on the data.
* **The exact law.** For Farey neighbours a < b with denominators k_a, k_b:
  k_b²(m − S(a))² − k_a²(m − S(b))² = 2 k_a k_b Cov in each coordinate (m the mean of S on [a, b], Cov the
  covariance of its coordinates). Wall touches at each integer: ∫SₓS_η = ½((∫Sₓ)² − Sₓ²) = ½((∫S_η)² − S_η²);
  at c = 0 this is h² + β² = ½.
* **The corner is self-similar.** u ↦ λ⁻²u(λx) − ξη maps corner solutions to corner solutions. Measured
  λ = 0.519 ± 0.003 on all four piece families; cross-curvature grows like 1.5 ln(1/r) toward the corner.
* **The seam is parametrised like Minkowski's question-mark function**: it lingers near simple fractions and
  moves quickly through complicated ones, and it is nowhere differentiable.

## The seam system solves exactly, and the answer is a cubic

* **Rotate, and the modes separate.** In X = Sₓ + S_η and Y = Sₓ − S_η the Farey laws become one law per
  mode. On each unit interval the X profile has one shape number t = (∫X)/(X at the endpoint), and a parent's
  shape is t = F(t_L, t_R) with F(a, b) = (5ab + 2a + 2b + 2)/(2ab + 2a + 2b + 1).
* **One number survives.** F is a contraction, so every infinite tree has the same constant shape, the fixed
  point τ of F(τ, τ) = τ: **2τ³ − τ² − 3τ − 2 = 0**, τ = 1.7148059167
  = (1 + ∛(136 + 3√1293) + ∛(136 − 3√1293))/6.
* **The corner ratio follows.** The wall law gives the Möbius contraction ψ(l) = (3τ + 2)/(7τ + 3 − (2τ − 1)l),
  with fixed point λ = τ²/(τ² + τ + 1) = 0.5199592, the root of 7l³ − 10l² + 11l − 4. The antisymmetric mode
  decays by μ = 1/(τ² + τ + 1) = 0.1768232 per level.
* **The centre closes it.** Sₓ(0) = ½, ∫S_η = ½, ∫X = τX(0), τ∫Y = Y(0) give
  β = (1 + 2τ − τ²)/(2(1 + τ²)) = 0.1889392312, h = (τ² + 2τ − 1)/(2(1 + τ²)) = 0.6813970699, and the switch ratio
  **2h = 1.3627941399**, the real root of 13x³ + 23x² − 21x − 47.
* **The full coupled system agrees**: 24 Farey trees with different depths, closures and starting guesses give
  β = 0.18893923, matching to 10⁻⁸.
* **The seam itself has a closed form.** For a Farey interval in [−n−1, −n] reached by l left and r right steps,
  dX = X₀λⁿ(1 − λ)·λˡμʳ·(k_b + τk_a)/(τ + 1), and dY is the mirror image with λ and μ swapped (checked on 24573
  intervals to 43 digits). Each seam coordinate is the arclength of a convex de Rham curve. Levine, Pegden and
  Smart's Apollonian curves appear to be the symmetric member of the same family: we checked that their
  recursive construction is de Rham's corner-cutting scheme (1947). De Rham's framework gives these curves an
  explicit parametrisation. Whether that counts as the closed form Levine, Pegden and Smart asked for is
  their call, not ours.
* **The same τ runs the square regime**: square side 1 − 1/τ, the pillar rates, and the pillar's death at
  1.3627941.

| Quantity | Closed form | Value | Measured |
|---|---|---|---|
| Corner ratio λ | 7l³ − 10l² + 11l − 4 = 0 | 0.519959 | 0.519987 ± 0.00014 (19 widths) |
| Mode ratio μ/λ | from τ | 0.340071 | 0.3411 ± 0.0021 |
| β | (1 + 2τ − τ²)/(2(1 + τ²)) | 0.188939 | 0.188957 ± 0.000048 |
| Cap h | (τ² + 2τ − 1)/(2(1 + τ²)) | 0.681397 | 0.681394 ± 0.000023 |
| τ | 2t³ − t² − 3t − 2 = 0 | 1.714806 | 1.71473 ± 0.0002 (57 squares) |

## What was already known

* **Le Borgne and Rossin (2002)** proved the cap, band, cap structure for p ≥ √2·q with caps between q/2 and
  q/√2, estimated the caps at about 0.68q, described the flip, and wrote that the threshold had no known
  explanation. They cite Marguin's 1997 thesis (band for p/q > 1.369) and conjectured that the borders of the
  pseudo-triangles are parabolas; they are de Rham curves instead.
* **Dartois and Magnien (2003)** and **Caracciolo, Paoletti and Sportiello (2008)** describe the central square
  on square grids. Paoletti's thesis gives an exact recursive formula only for a directed variant.
* **Levine, Pegden and Smart** (Annals 2017; GAFA 2016) proved the Apollonian structure of integer
  superharmonic matrices and linked it to sandpile scaling limits. **Pegden and Smart (2017)** mention an
  ansatz of Sportiello for the identity on the square, which was never published as far as we found.
* **Kaiser (2026)** proved that even square grids have a central square of 2s of positive relative size and
  left the limit open. With the convergence step proved here, the limit exists, and it equals 1 − 1/τ
  conditional on maximality.
* **Melchionna (2020)** treated the identity on ellipses with the same setup.

A search through the 54 arXiv papers citing Levine, Pegden and Smart found no earlier statement of the switch
ratio, its cubic or the cap constant. Paper digests are in `docs/library/` and `docs/literature*.md`.

## What is still open

* **The three combinatorial statements** in the repair of the Annals Laplacian lemma (one of them now reduced
  to an explicit statement about Ford tiles), and the re-proof of Annals Lemma 7.3.
* **Moving the rest into Lean.** The seam-side certificates need a verified polynomial checker inside Lean
  (line L8). The topological assembly needs a Jordan curve theorem.
* **Exact finite-size structure** (lines L28-L31, L14, L16, L18): c(W) for every W, a window theorem, the exact
  grid from equations. What is known: c(W) is a monotone function of one integer on the centre column, set by
  where two one-row defect lines cross it. Those come from about two free integers per patch, about 1850
  patches at width 16800, sitting 1 to 4 cells from the continuum positions and not predicted by any rounding
  of the continuum. The window theorem reduces to an O(W) pointwise error at one axis point plus O(1) defect
  rows. The one quantitative rate in the literature (Pegden and Smart 2017, Thm. 22) does not apply: its
  approximation hypothesis fails here, and even if it held, its window of order n^(15/16) is about 12,800 rows
  at width 24,000, most of the cap.
* Whether de Rham's 1957 paper on two-map curves already contains the seam's curve family; why the two corner
  modes decouple exactly in the pillar regime; the plateau at exactly 41/60 below width 720; thin single lines
  of 2s beside the pillar at some heights.

## Mistakes made along the way

* From widths up to 600 I first suggested 41/30, then (1 + √3)/2. Small grids sit on a plateau at 41/60;
  larger ones ruled out both.
* A loose matching tolerance first credited 413 circles; the strict count is 21.
* Before reading Le Borgne and Rossin in full I suggested the flip might be new. It is not.
* I wrote that a closed form looked unlikely. The seam system solves exactly.
* A plateau of β at 0.18864 was a measurement artefact from pairing the wrong sub-pieces across one-row
  defects.
* A model with the cap exactly the floor of a straight line fit 30 widths; widths 4801 to 4804 broke it.
* One proof step assumed each gap's fill lies inside its contact triangle, and credited this to Levine, Pegden
  and Smart. Their paper says the fill is a hexagon.
* I presented a curvature property of Apollonian curves as new; de Rham proved a stronger one in 1959.
* I counted the Annals maximality theorem as solid because it is published. A line-by-line check found a
  counterexample to a step of its proof, and later errors in three more of its proofs.
* I said the proof rested on a single open input; a referee showed that fitting the gap families together
  needed further conditions and a global topological lemma. I also once described a restatement of the
  junction bound as a reduction of it. Both claims were withdrawn.

---

## Repository map

* `FINDINGS.md`: running log of results, including failures, newest first.
* `docs/lines.md`: every research line, its brief, branch and status. `docs/brief.md`: the original brief.
* `docs/referee_*.md`: independent referee reports. `docs/library/`: literature digests.
* `lines/LNN/`: each line's notes, code and logs. Lean development in `lines/L8` (CI: `.github/workflows/`).
* `solver/`: C tools (fast verified identity from a potential guess; brute force; burning test).
* `sandpile/`: Python numerics (DST Poisson, exact potential, loaders, measurements).
* `analysis/`: scripts behind the numbers in FINDINGS.md, including clean-copy reruns of line scripts.
* `data/`: verified identities (2-bit packed) and summaries. `legacy/`: code and data from the first
  exploratory chat, kept verbatim; the write-up figures other than the cap chart were made with
  `legacy/code/render.py` and `legacy/code/circles_fig.py`.

## Quick start

```
pip install numpy scipy matplotlib
make -C solver
python -m sandpile.identity brute 100 150 /tmp/e.raw                 # reference identity
python analysis/verify_identities.py data/identities                # re-verify stored identities
python lines/L16/check_caps.py                                      # exact switch rows from stored identities
```

An identity counts as verified only if it is stable, nonnegative, passes Dhar's burning test and is the
Laplacian of an integer function (the class of 0). Each class has exactly one recurrent configuration, so a
pass proves the result whatever produced the guess.

The earlier HTML write-up (https://claude.ai/artifact/7EdDiF875e535HvoG7egS5) is superseded by this README.
