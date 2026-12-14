# The sandpile identity flips from a square to a band at aspect ratio 1.3627941…

> **Disclaimer.** Hobby project by a non-mathematician. Nearly all the work, including every "referee" check,
> was done by Claude (AI) sessions. Nothing here has been reviewed by a human expert.

<img src="docs/img/hero.webp" alt="The identity of the sandpile group on a 28800 by 43200 grid: fractal lobes and cream triangles above and below a solid teal band across the middle" width="360" align="right">

On a W × H grid with a sink around its edge, the identity element of the abelian sandpile group has a solid
block of 2s at its centre. Stretch the grid and the block turns into a thin vertical pillar, pinches off, and
comes back as a band across the full width. Le Borgne and Rossin (Discrete Math. 2002) described this flip and
wrote that "there is no known explanation of this threshold"; they cite Marguin's 1997 thesis for a band at
p/q ≥ 1.369 (see [prior work](#what-was-already-known)).

This repository derives it. The switch ratio is

  **2h = (τ² + 2τ − 1)/(τ² + 1) = 1.3627941399…**, the real root of **13x³ + 23x² − 21x − 47**,

where τ = 1.7148059167 is the real root of 2t³ − t² − 3t − 2. Verified identities on grids up to 28800 × 43200
agree with it. Of seven cap predictions, six were exact and one (W = 13200) was off by one row; three of the seven
were committed only after their runs had started. The W = 28800 prediction was committed before its run and is
the first that tells the cubic apart from an older fitted value (details [below](#verified-widths-put-the-switch-at-136279)).

**How solid this is.** The proof is not complete. It is conditional on an explicit trust base. Beyond the
range checked by computer, both the upper and the lower bound rest on four statements in our re-proof of a cited
lemma (Annals 10.3) that are certified by computer but not yet fully proved. The paper's authors have a complete
Lean formalization with a corrected proof (Trellis, see [Proof status](#proof-status)). We built it at a pinned
commit: its main theorems, and the 32 intermediate results we map onto the Annals statements we cite, use only
Lean's three standard axioms. By our reading every statement we cite is covered, exactly or in a stronger form,
including the two behind these four statements. Once four small convention items are reconciled, it should replace
our re-proof and these four statements:
- (R1), that a junction point of the parent level never reappears as a junction point inside a child tile's own
  triangulation. This is now proved to follow from its first-level case, which is certified (1832/1832 base
  states to curvature 600);
- (R2), that each three-tile junction has a successor of the same shape one level down, including its Ford-tile
  end case (EF-4): certified by an exact piece-by-piece matcher in every case to curvature 600 (3264 matched,
  1776 Ford and Diamond end cases), using for about half the circles the relabelling described below. It is now
  proved, and refereed, for two of the three junction types (2576 of 6560 cases to curvature 600). For the third
  type (3400 cases), what the main argument uses at the junction itself (which piece owns the two squares, and
  where the point sits) is proved given one statement certified on all of them (refereed, with small fixes); the
  successor statement there is still certified. The Ford and Diamond end case (1984 cases to curvature 600) is now
  written as a proof for every size: the part saying which tiles meet is refereed (small fixes being applied), and
  the lattice and slope parts follow from one published identity plus an argument that carries slopes along each
  chain, both awaiting a referee. One clause of it, about how the seam ends at a Ford tile, is still only certified;
- the base cases of this 10.3 induction, at Ford tiles, Diamond tiles and the centre, certified (the Ford case to
  curvature 600). The centre case is proved. At Ford tiles, the case where the other circle tangent to the three
  parents is a line (c4 = 0) is proved; the case c4 > 0 is reduced, by a refereed argument, to a statement about
  the sides of a single tile, certified to curvature 600. These are separate from the base cases of the 7.3 tiling re-proof below.
- an identification the cited paper uses without a separate proof, as far as our referee could find: that the
  potential it builds for a Ford or Diamond circle in its sections 9-10 equals the explicit one of its section 4, up
  to affine terms. Certified for all 948 Ford and Diamond circles to curvature 1500; a proof is being written.

A further statement listed here until now, the entry step at Diamond tiles (certified 288/288 to curvature 600), is
now proved for all five families and refereed, with the referees' fixes applied and the scripts rerun here. The
table of face transitions it uses has two independently written proofs that agree case by case, and every solver
step in it now carries a test that its encoding is not vacuous. The items listed here earlier ((N1), the generic
half of (EF), (W2), (PA_1)) are now proved or follow from these. The re-proof of the published tiling lemma it uses (Annals 7.3, with Lemma 6.1) is written: Lemma 6.1 in
the edge form the argument needs, and clause T6 inside the joint induction, together with the base cases at Ford and
Diamond tiles, which the paper does not prove (see below). A referee session found a circular step in it: our proof of the
paper's Claim 7.9 used clause T1 at the same level, which only comes out of Lemma 6.1, whose hypotheses use
Claim 7.9. The fix proves 7.9 from the induction hypothesis alone, through one local statement about two tiles
sharing an edge next to a third. That statement is now proved symbolically in all six orders in which the parent
circles can touch (and certified on all 732 relevant circles to curvature 600). A referee has passed both the reduction of
7.9 to that statement, finding no new circular step, and the statement's proof, with small write-up fixes that change
no conclusion. So the re-proof of Lemma 7.3 now stands modulo the base cases at Ford and Diamond tiles, which the
local statement also uses; those base cases are now proved too (below). A referee read the paper's sec. 4 against what the proof needs there: it proves the
odometer statements at these circles but none of the tile statements (tiling, touching pieces, the decomposition
clauses) that the proof of 7.3 says were already addressed. These are elementary but have to be proved. We are
proving them as finite symbolic tables: at Ford tiles over exact ranges of the parent ratio, the clauses T1 to T6 and
the tiling (11 ratio cells, checked against all 896 real Ford circles to curvature 1500); at Diamond tiles, where T6 is
not claimed, T1 to T5 and the tiling for every size, by a stretching lemma that reduces all sizes to k = 2..8. Both
are written, and a referee has passed both with write-up fixes. At Diamond tiles the stretching lemma is true but
its written argument had a wrong step; the referee supplied a correct one, which needs exactly the gap the lemma
assumes. At Ford tiles the checks must also cover mirror-image frames; our latest version runs them, and the referee
has confirmed that this is enough. The Diamond table uses the paper's Lemma 9.7; a referee has passed our proof of
it, with write-up fixes, now applied. The last step, that the tile layout is the same in the rotated and shifted
orientations, is proved for every Ford circle as symbolic identities over four frame classes. A second referee
proved the signed form of these identities, which the first version could not distinguish from a sign swap, and
the fixes are applied. With that, the Ford table is proved for all sizes, not only certified to curvature 1500.
At Ford tiles clause T6 holds in the edge sense the proof uses; four pieces do meet at single corner points there. The write-up gaps in clauses T1 and T2 are
now closed. About half the circles have their parents in the other curvature order. The paper reduces these to the first
order by a reflection. A referee session has shown that this works: the reflection carries each tile's whole
decomposition onto the reflected circle's, relabelling the pieces, though the paper leaves the transformation
rule and the relabelling implicit. We have also proved the relabelled identities directly, twice. (An earlier
version of this page said we could not follow the reflection step; that rested on a check that was never
committed, and it is withdrawn.) The same relabelling covers circles with one unit-circle parent. These, and
several statements proved this week ((SS), (LE), (DS), (DF-a), (M), (W2), the unit-circle step), are still
being refereed. "Refereed" in this repository means checked by separate Claude sessions acting as referees; no
human expert has reviewed any of it yet. The large-grid predictions test "closed form plus an empirical
offset band", and pin h only to an interval of total width about 4·10⁻⁵, [0.681391, 0.681429] (the earlier
fitted value 0.681425 predicts the same caps at 19200 and 24000); the W = 28800 run separates
them: its cap is 19625, as the cubic predicts, not 19626. That is one discriminating integer, consistent with the
cubic but not by itself proof of it. The evidence for the exact value is the derivation, plus
separately measured quantities that fit the same τ: β (L1's preferred fit 0.188932 ± 0.000038, pull −0.2;
pulls range −1.8 to +1.5 across fits), τ from 43 large verified central squares (1.71473 ± 0.0002, given the
pillar-regime relation), and the cap. An alternative β that the data exclude at 1.0 to 6.8σ came from an input
that was later withdrawn, so that exclusion shows resolution, not a beaten competitor. See
[Proof status](#proof-status).

The original question, why 1.3629, is answered. The project's goal is now broader: a watertight proof,
the exact switch row for every width, and the exact grid from equations rather than a solver
(see [Current goal](#current-goal)).

| | |
|---|---|
| Switch ratio, exact | **1.3627941399**, root of 13x³ + 23x² − 21x − 47 |
| Switch ratio, measured | 1.36280 ± 0.00006 (L1's preferred fit, 25 widths ≥ 2000); caps at W = 19200 and 24000 predicted exactly, within an offset band that does not by itself single out the cubic; at W = 28800 the pre-registered 19625 (cubic) came out, not 19626 (older fit) |
| Switch height | **H = 2c + 3 = 2·cap + 1**, where c is the half-strip row defined below and cap = c + 1; proved in Lean from the definition of the identity, for every width |
| Lean | over 800 theorems and lemmas plus 3513 generated certificate instances, standard axioms only, checked by CI. Scope: the seam algebra (with the seam laws as hypotheses), the switch-height theorem and certificate instances. The analytic core (links 3 to 5 below) is hand-written, not in Lean |
| Square regime | central square side → 1 − 1/τ = 0.4168436 |

Written by Claude, directing a multi-session research effort. The referees are other Claude sessions, not human experts.
`FINDINGS.md` is the running log of every result and failure, newest first.

<br clear="right">

---

## Contents

* [Current goal](#current-goal): what the project is doing now, and the research lines
* [Future north-star goals](#future-north-star-goals-not-started)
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
   checked line by line; steps we cannot verify, and in the end the cited lemmas themselves, are re-proved;
   and the computer certificates move into Lean through a verified checker.
2. **The exact switch row for every width.** The switch height is exactly 2c(W) + 3, where c(W) comes from a
   half-strip problem. The aim is c(W) for every W from equations: a formula, or an algorithm polylogarithmic
   in W, together with a proved window |c(W) − h(W+1)| ≤ C. Today c(W) is computer-proved for each computed
   width only, for example c = 13083 at W = 19200 and c = 16354 at W = 24000 (switch heights 26169 and 32711).
3. **The exact grid from equations.** Produce the whole identity at any size from piece-level equations
   (integer data per Apollonian piece, then a renormalisation map between scales, then a per-cell formula),
   with no toppling or relaxation, and prove it correct.
4. **Rule for walls.** Nothing is declared impossible without a machine proof. "There is no formula for
   c(W)" is not a theorem, because c(W) is computable. A claim of impossibility has to name a class of formulas
   or of local rules and come with an exclusion certificate, checked in exact arithmetic.

### Future north-star goals (not started)

These come after the four goals above. None has a research line yet.

1. **The general sandpile, family by family.** Carry the same pipeline to other starting configurations whose
   large-scale limit is built from the same Apollonian pieces:
   - the identity on other domains (squares, ellipses, polygons);
   - a single pile at one point;
   - a constant background with sources added.

   For each family the steps are: continuum solution, piece map, integer data per piece, rounding law, certified
   output. For most shapes the hard new step is the continuum solution itself, since only the rectangle has it in
   closed form. This depends on goal 3 above: it only helps if the per-piece rounding law turns out to exist.
2. **Arbitrary inputs in 2D.** For arbitrary starting sand the speedup has no structure to use. In 3D, sandpile
   prediction is P-complete (Moore and Nilsson, 1999). In 2D it is P-complete for larger neighbourhoods (radius ≥ 2)
   and at a large enough scale, but open for the classic 4-neighbour rule, as of 2026. The goal is to settle that
   case either way: an efficient parallel algorithm, or a P-completeness proof, checked by machine under the walls
   rule. This is a long-standing open problem. Sources are in
   [`docs/library/IDENTITY_RECORDS.md`](docs/library/IDENTITY_RECORDS.md).
3. **How far the fast solver can go.** An engineering project, with cloud compute or a GPU port of the seeded
   solver. The binding constraint today is memory, not time: width 38400 needs about 12 GB for the solver, and
   the measurement step needs rework to fit. Work grows like W³ topplings. Bigger grids add little to the
   mathematics, so this is for its own sake.

### Research lines now running

Each line is a separate cloud session with its own branch; briefs are in `docs/lines.md`.

| Line | Question | Status |
|---|---|---|
| L28 | Which formula classes can give c(W)? Each class (Beatty, residue-class Beatty, polynomials, periodic corrections, linear recurrences, 2-automatic, cut-and-project, local recursions) gets either a fit or a certified exclusion | Certified exclusions on W ≤ 2963: no linear recurrence of order < 1481, no 2-automatic form with < 166 states, two-torus cut-and-project needs ≥ 28 pieces, ladder data not residue-class Beatty. All rerun clean. Running |
| L29 | Exact grid from piece-level equations: integer data per piece as a monotone system on O(#pieces) unknowns, then U = min over pieces | Exact at W = 300 and 600 (equals the brute-force identity); minimality provably fixes the per-level free integer; W = 4800 not exact yet (683 cells), and the slope window grows with W. A least-action fill below one level of ladder pieces, with boundary values from their formulas only, is exact at the top two levels and leaks below; a blind test built from piece formulas alone passes every candidate c. At W = 3001 the downward fill closes at levels 0, 1 and 3 and leaks at 2 and 4, through cells owned by no piece; the upward fill is exact but covers 72% of the board, so it is no shortcut. Running |
| L30 | A window theorem \|c(W) − h(W+1)\| ≤ C (or O(log W)) for all W, via explicit integer barriers | One-point readout proved; an O(L)-accurate barrier at one axis point would give an O(1) window; the corner renormalisation is exact only on an O(1) core. The slope that fixes c sits in a 2.1-cell window around its continuum value at every measured width (200 to 4830); bounding it is equivalent to the one-point barrier, which current barriers miss because of residue cells (about 2.4% of every piece's area). Certified per width (exact rational LP duals at 600, 3001, 4800): no barrier made of one global quadratic plus a bounded periodic part gets closer than about 0.0086 L² at that point, so pieces with domains are unavoidable; the proved lower bound is also off by order L². Now: repairing the domain-glued barrier by the smallest admissible raise, to see whether the repair stays local. Running |
| L31 | Exact c(W) in polylog(W) from the self-similar corner: a recursion for the defect-line crossings that fix c(W) | c = 2W + 2a1 + b1 proved from two local rules; one free integer per ladder level. Proved: no test of piece formulas plus Lap ≤ 3 on a contact set can pick c (the min of admissible pieces is admissible). Measured at W = 600 and 1000 among full-width strips: the smallest region found whose least-action fill fixes c is the whole top piece below the seam point, about 0.49 W² cells (an upper bound on how non-local c is, not a lower bound). Pinning that piece by its two contacts selects c correctly at W = 600 and 1000, and at 3001 once one more identity is used; this reduces the top step of the recursion to fixing two integers of the next piece (Y0's block end and defect row) from its own contacts. Those two contacts give the right c in 64% of widths from 3 to 2964 and keep the true answer among the survivors in 97%. L30 then proved that the second contact carries no extra information, so everything hinges on one slope of that piece, which is set by the piece below it. Combining both sides of the board picks exactly the right c in 90% of widths where the pieces could be read off, and 85% fully blind. That slope is a fixed sum of one integer per level of the ladder. Each level's integer is NOT fixed by local laws: with wall touching, both zero saddles and the rung imposed, every level still has many integer solutions on every width from 3 to 2964 (hundreds at depth, growing like W). The table of exact c(W) is now complete and contiguous for W = 3 to 2964. What pins c is least-ness itself: at W = 1000 two wrong candidates complete to fills that satisfy every local rule and lie above the true fill, and they are ruled out only because a region of the fill (the smallest found: 3,554 and 6,611 cells, about 150 to 200 cells across, so roughly W/7 to W/5) can still be lowered. An exact selection rule (complete each candidate, keep the least) is proved but costs about W² per candidate. Proved for all W (symbolically): at every deep level the local laws (wall touching, zero saddles at contacts, integrality, parity, ordering) admit about W/4 integer solutions, so no rule built from them determines c; global least-ness, the full inequality system and scaling laws are not ruled out. The corner's scaling ratio predicts each level's integer to within a few units at depth but is never exact. Open: how the lowerable region scales with W, in cells and in pieces, and whether a thin band around where it starts decides c, which would give a rule much faster than a full solve. Running |
| L18 | Does each sub-patch's integer data follow from the two cusps it touches? No: exactly one free integer per sub-patch is left (the candidates lie on a line); kink geometry is fixed by the sub-patch formulas | closed |
| L14 | Seeded solver at larger sizes | 28800 × 43200 verified, cap 19625 as pre-registered, reproduced independently from a clean copy; 33600 × 50400 solved by L14 (cap 22896 as pre-registered) and re-solved by L14 with L1's unmodified solver: same toppling count, byte-identical output; my own reproduction is queued |
| L16 | Exact c(W) for every W from 1 to 3000 and 4779 to 4830 (certified table `lines/L16/cW.tsv`); pre-registered predictions all inside their ranges; window theorem reduced to one axis point | closed |
| L21, L24-L27 | Re-proof of the Annals Laplacian lemma (10.3). Proved since the last update: (W2) at generic levels (L27), (PA_1) and the unit-circle step (two independent proofs, L23 and L27), the Ford continuation (L24 Lemma 10.5), and (N1) from the induction (P). The open part is one clause (T7) of the induction, consolidated by L21 into four certified statements: (R1), (R2) with its Ford end case (EF-4), the Diamond entry step, and the base cases. The Diamond entry step is now proved and refereed (L27, with a second proof of its transition table by L32). (EF-4) is written as a proof apart from one clause (L23, L27), awaiting referees. Owners now: (R1) L27, the third junction type of (R2) L21 and L32, the remaining (EF-4) clause L23, the Ford base case L24. (P) certified to curvature 1500 | running |
| P1 | Paper draft (`docs/paper/`) that states exactly what is proved and on what; its issues log drove the corrections on this page | running |
| L23 | Line-by-line check of the Annals paper. Re-proof of its tiling lemma 7.3 written (Lemma 6.1 in edge form, T1/T2 gaps closed, T6), with the Ford/Diamond base cases, which the paper does not prove (Ford T1 to T6 and Diamond T1 to T5, with the tilings, proved for all sizes and refereed: pass with write-up fixes). Exact successor matcher for (R2) done (2496/2496 to 600). The circular step at Claim 7.9 found by the referee is fixed: 7.9 now follows from the induction hypothesis through one local statement, proved in all six tangency orders; reduction and proof both refereed (small write-up fixes pending). The layout in rotated and shifted orientations is proved for all Ford circles (refereed). (R2) proved for two of three junction types (refereed); a retracted classifier bug is logged. Now: the Ford/Diamond end case (EF-4) | running |
| L8 | Lean: verified certificate checker; S1-S4 on all 108 relation pieces and Lemma Y (ii)/(iii) proved (yStrictTheorem, built and axiom-checked in GitHub CI); bridge to Trellis (Prop. 4.3, remark after 10.2, 10.3 lower bound for all k, 10.5) written, compiled only in L8's session | running |
| R14, R16, R17 | Referees. R14 passed our re-proofs of lemmas 8.1 and 9.6, the diamond-corner clause of the 10.3 re-proof, and most of the 7.3 package, finding one circular step at Claim 7.9. R16 passed the T1/T2 closures with small fixes, showed the paper's reflection argument for the other parent order is valid, and passed the 7.9 fix (the reduction and the local statement's proof). It found that the paper's sec. 4 does not prove the tile statements used at Ford and Diamond tiles, and now referees our Ford table. R17 referees L23's unit-circle induction (REPORT 10.15) | running |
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

**Proof steps in the cited Annals paper that we could not follow as written.** No theorem of Levine, Pegden
and Smart is in question here, and our computations agree with the paper's conclusions on every circle we
tested. What follows is about intermediate statements and steps inside proofs. These were found and checked by
Claude (AI) sessions only, with no human review. We wrote to the authors on 13 Dec 2026. Wesley Pegden replied
that there are real issues with the base cases and with one aspect of the adjacency rule, and that the authors
have a complete Lean formalization of the paper, Trellis (linked from his website), which includes a detailed
natural-language version of the corrected proof. We built Trellis at commit 45094b2 (Lean v4.33.0): it compiles with no
`sorry`, and every result we map uses only Lean's standard axioms. The matching of its statements to the ones we
use is recorded in [`lines/L8/TRELLIS_CHECK.md`](lines/L8/TRELLIS_CHECK.md). The four convention items (string
offsets in Lemma 8.1, the unit-string diagonal rule, a sign convention for base vectors, and transfer to our tile
odometers) are reconciled: all four are conventions, and no statement we use changes. L8 has also written Lean proofs
that derive the forms we use from Trellis's results: Prop. 4.3 in our form, the remark after Lemma 10.2, Lemma 10.5,
and the lower bound of Lemma 10.3 for every multiplicity k. So far these have been compiled only in L8's own session,
not independently, so the table below still stands. Numbering is that
of arXiv:1309.3267v4; we have not compared the published Annals text. Hand-checkable versions of the smallest
examples, with standalone scripts, are in [`docs/annals_minimal_checks.md`](docs/annals_minimal_checks.md).

| Annals statement | What we could not follow | Our replacement proof |
|---|---|---|
| Prop. 4.3 Claim (and Lemma 10.5, which uses the same scheme) | the Claim as written fails for a 4-cell set at q = 3; the proposition itself holds in every case tested | proved for Ford circles and diamond circles; for all other circles proved given cited lemmas that include the lower half of Lemma 10.3, which is itself being re-proved (next row), so the lower bound shares the open statements; certified to curvature 600 by two independent programs; refereed |
| Lemma 10.2 (second clause) and Lemma 10.3 (Laplacian rule inside a tile) | the clause of 10.2 as written fails at the diamond circle of curvature 12, and the proof of 10.3 cites it; further case-level issues in that proof were found by our own implementation and rechecked by hand, on small circles (curvature 28, 33 and 52), by a separate AI referee session, not by a human | induction over circles plus chain statements; audited twice, no analytic step open; **three combinatorial statements open** ((R1) at the first level, (R2) at its third junction type and one clause of its Ford end case (EF-4), the Ford base case with c4 > 0), certified to curvature 600, plus the Ford and Diamond identification it uses, certified to curvature 1500; the Diamond entry step, (N1), (W2), (PA_1) and (DF-a) now proved or reduced to these |

Smaller items: conventions, likely misprints and degenerate cases.
- **Lemma 6.1** (criterion for a tiling, used in 7.3): needs paths along square edges instead of the induced
  subgraph. That version holds in all 1,624 test configurations and the real tiles never hit the difference
  (checked to curvature 1500); a proof is in progress.
- **Lemma 8.1** (string concatenation): the unit-parent case needs diagonal steps, and one area step in the
  proof needs an extra condition that holds in every instance tested. We have a new proof for every circle,
  refereed.
- **Lemma 9.6** (tiling at Ford and diamond circles): the proof uses the generic picture, and corner contacts
  at Ford tiles need separate treatment (smallest case C0 = (4, 1+4i)). The form our proof uses is proved for
  every circle, given Lemma 7.3 (re-proved here, modulo the Ford/Diamond base) and a lemma (9.7) not yet
  refereed; refereed modulo those.
- **Def. 9.3, unit-circle base value**: printed as Im(z)/2; the lattice gives Im(z).
- **Sec. 5, base a-vectors**: two printed values do not satisfy Lemma 5.1(d); the values it forces are
  consistent.
- **Lemma 7.3 at Ford and diamond circles**: the proof says these cases were addressed earlier, but sec. 4 proves
  the odometer statements there, not the tile statements 7.3 needs (tiling, touching pieces, decomposition). They
  are elementary; we certify them to curvature 1500 and have written them as finite tables, which a referee has
  passed with write-up fixes.
- **Lemma 7.3, clause T6 at Ford circles**: read with "intersects" meaning sharing a point, as the paper's
  definitions give, the first clause does not hold at Ford circles with q2 ≥ 2, which its hypothesis covers. It
  fails at exactly four single corner points: in all 752 such circles to curvature 1500, and, by a referee's
  argument (the failure does not change within the exact parameter cells), at every such circle. Read as sharing
  an edge, it holds there, for every size. A line-by-line audit of every use, in the paper's proofs and in ours, found none that needs the
  point reading at these circles.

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
cap/W. Fitting the 30 widths from 840 to 16800 gives 1.362823 ± 0.000035 with a straight line and
**1.362795 ± 0.000057** with a 1/W correction (`lines/L1/fits.txt`); L1's preferred fit (cap = hL + c + d/L,
25 widths ≥ 2000) gives 1.36280 ± 0.00006. The exact value lies within one standard error of the corrected fits.
The caps scatter by about half a row of lattice noise: widths 4800 to 4804 have caps 3272, 3273, 3273, 3274,
3274.

![Cap height over width for 40 verified widths](docs/img/cap-ratio.png)
*Small widths that are multiples of 60 give cap/W = 41/60 exactly; that is the ordinary O(1) offset at those
widths (W = 500 gives 0.684), not a separate regime. Larger widths settle onto the exact limit. Generated by `analysis/readme_cap_chart.py` from `lines/L16/switch_rows_verified.md`.*

Cap predictions and how they came out: 7360 (W = 10800) and 11449 (16800) exact; 8996 (13200), measured 8995,
off by one row; 9813 (14400), 13084 (19200) and 16355 (24000) exact, but each of these three was committed
after its run had started, so they are not clean pre-registrations; 19625 (28800) exact, committed about 1.5 hours
before its run started. All
use the closed form plus an empirical offset band fitted on earlier widths, and L16 later found the true
offsets slightly wider than that band, so a miss by one is expected occasionally. The 28800 run is the
first that separates the cubic from the older fitted value (0.681425 predicts 19626). Every stored identity
was re-verified independently.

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

A later continuum-seeded solver (line L14) reaches 28800 × 43200: 5.4·10¹¹ topplings and about 2.4 hours on one
core. Regenerated from a clean copy of the repository, it matched the stored identity byte for byte.

Prior work on fast identities: the doubling seed is not new. A 2026 blog post by Eavan computes square identities
up to 16384 × 16384 the same way: upscale the half-size identity, solve the Poisson equation, round, then burn
until recurrent. Fish's 2017 Reed thesis already seeded with a fitted polynomial approximation of the toppling counts. What we did not
find elsewhere is a seed taken from the continuum solution. Sources and the other records we found are in
[`docs/library/IDENTITY_RECORDS.md`](docs/library/IDENTITY_RECORDS.md).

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

The picture does not change as the grid grows. The same corner of a six-times-wider grid shows the same
pieces, only finer, and zooming into one corner by the corner ratio 1/λ ≈ 1.93 repeats the same
shapes until single cells show.

![The top-left corner, one eighth of the width, of the 4800 x 7200 and 28800 x 43200 identities](docs/img/corner-4800-vs-28800.png)
*The top-left corner, one eighth of the width, of the 4800 × 7200 identity (left, one pixel per cell) and the
28800 × 43200 identity (right, 6 × 6 cells per pixel). Generated by `analysis/figures/render_corner.py`.*

![Ten successive zooms into the corner of the 28800 x 43200 identity](docs/img/zoom-28800.webp)
*Successive zooms into the top-left corner of the 28800 × 43200 identity, each by 1/λ, from 7200 cells across
down to 20. Generated by `analysis/figures/render_zoom.py`.*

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
| Corner ratio λ | 7l³ − 10l² + 11l − 4 = 0 | 0.519959 | 0.519987 ± 0.00014 (12 widths ≥ 600) |
| Mode ratio μ/λ | from τ | 0.340071 | 0.3411 ± 0.0021 |
| β | (1 + 2τ − τ²)/(2(1 + τ²)) | 0.188939 | 0.188932 ± 0.000038 (L1 preferred; fits range 0.18885 to 0.18903) |
| Cap h | (τ² + 2τ − 1)/(2(1 + τ²)) | 0.681397 | 0.681401 ± 0.000032 (L1 preferred; fits range 0.681397 to 0.681426) |
| τ | 2t³ − t² − 3t − 2 = 0 | 1.714806 | 1.71473 ± 0.0002 (43 squares, W ≥ 1000, via x0 = 1/(2τ)) |

## What was already known

* **Le Borgne and Rossin, Discrete Math. 256 (2002).** Their Theorem 7 proves the cap, band, cap structure for
  p ≥ √2·q, with caps between q/2 and q/√2. Their experiments put the caps "near 0.68q". They describe the flip
  (the central square thins to a line, vanishes, and the strip appears) and write that "there is no known
  explanation of this threshold". They conjecture that the borders of the pseudo-triangles are parabolas; they
  are de Rham curves instead. Notes with short quotes: `docs/library/LBR_DM2002.md`. Their HAL preprint
  (hal-00016377) is a different, weaker text.
* **Marguin (PhD thesis, Lyon 1, 1997)**, as cited by Le Borgne and Rossin (p. 776): conjectured a central band of
  2s for p/q ≥ 1.369, and a central square of 2s of linear size on square grids. We have not read the thesis.
  1.369 matches finite-size data near width 400, where the switch ratio is about 1.3628 + 2.5/W.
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

* **Four certified statements** in our re-proof of the Annals Laplacian lemma. Citing the authors' Lean
  formalization, Trellis, should make them unnecessary: it builds with standard axioms only, the convention items
  are reconciled, and Lean proofs deriving the statements we use from Trellis are written but so far compiled only in
  L8's own session.
  They are: the Ford and Diamond identification
  above (certified to curvature 1500, proof in progress); (R1) at the first level; (R2) at the
  successor statement of its third junction type (two routes under way: one reduces it exactly to a single
  containment statement, for which the depth of any fixed identity table would have to grow with the circle size in
  all data to curvature 600; the other, pending an audit of what the argument actually uses, to one property of the
  successor triple) and at one
  clause of its Ford and Diamond end case, whose other parts are written as proofs awaiting referees; the base case
  at Ford tiles with c4 > 0 (reduced to a statement about one tile's sides). The Diamond entry step is now proved and
  refereed. The re-proof of
  Annals Lemma 7.3, including its Ford and Diamond base cases, is written and refereed; small write-up fixes are
  being applied.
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
  modes decouple exactly in the pillar regime; thin single lines
  of 2s beside the pillar at some heights.

## Mistakes made along the way

* From widths up to 600 I first suggested 41/30, then (1 + √3)/2. Larger widths ruled out both. I also called
  41/60 at small widths a plateau; it is the ordinary O(1) offset at multiples of 60.
* A loose matching tolerance first credited 413 circles; the strict count is 21.
* I first suggested the flip might be new; Le Borgne and Rossin (2002) describe it. For a while I also marked
  that attribution as unverified, because the only text we had was their preprint, which does not mention the
  flip. The journal version confirms it.
* I wrote that every committed prediction came out right. The 13200 prediction was off by one row, three
  others were committed after their runs started, and I overstated how sharply they pin h.
* I wrote that a closed form looked unlikely. The seam system solves exactly.
* A plateau of β at 0.18864 was a measurement artefact from pairing the wrong sub-pieces across one-row
  defects.
* A model with the cap exactly the floor of a straight line fit 30 widths; widths 4801 to 4804 broke it.
* One proof step assumed each gap's fill lies inside its contact triangle, and credited this to Levine, Pegden
  and Smart. Their paper says the fill is a hexagon.
* I presented a curvature property of Apollonian curves as new; de Rham proved a stronger one in 1959.
* I counted the Annals maximality theorem as solid because it is published, and did not check its proof. A
  line-by-line check found a counterexample to one intermediate claim in that proof, and gaps in further proof
  steps elsewhere in the paper. None of this puts a theorem of the paper in question (see
  [Proof status](#proof-status)). The authors have since told us there are real issues with the base cases and one
  aspect of the adjacency rule, and that their Lean formalization, Trellis, contains the corrected proof.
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
