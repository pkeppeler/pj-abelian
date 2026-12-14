# The sandpile identity flips from a square to a band at aspect ratio 1.3627941…

> **Disclaimer.** Hobby project by a non-mathematician. Nearly all the work, including every "referee" check,
> was done by Claude (AI) sessions. Nothing here has been reviewed by a human expert.

<img src="docs/img/hero.webp" alt="The identity of the sandpile group on a 33600 by 50400 grid: fractal lobes and cream triangles above and below a solid teal band across the middle" width="360" align="right">

On a W × H grid with a sink around its edge, the identity element of the abelian sandpile group has a solid
block of 2s at its centre. Stretch the grid and the block turns into a thin vertical pillar, pinches off, and
comes back as a band across the full width. Le Borgne and Rossin (Discrete Math. 2002) described this flip and
wrote that "there is no known explanation of this threshold"; they cite Marguin's 1997 thesis for a band at
p/q ≥ 1.369 (see [prior work](#what-was-already-known)).

This repository derives it. The switch ratio is

  **2h = (τ² + 2τ − 1)/(τ² + 1) = 1.3627941399…**, the real root of **13x³ + 23x² − 21x − 47**,

where τ = 1.7148059167 is the real root of 2t³ − t² − 3t − 2. **The cubic is not new.** With d = 1/τ it is
d(d + ½)(d + 1) = 1, which Sportiello announced in 2015 for the central square of the square grid, and which
Kalinin proved for the square in a paper posted on 10 December 2026 (see [prior work](#what-was-already-known)).
What we have not found stated elsewhere is the cubic's role in rectangles: the cap, the switch ratio and the seam.
(Sportiello's value combined with an exact relation from the rooikappie project, November 2026, also gives the cap;
we have not found that combination written down.) Verified identities on grids up to 33600 × 50400
agree with it. Of eight cap predictions, seven were exact and one (W = 13200) was off by one row; three of the eight
were committed only after their runs had started. The W = 28800 and 33600 predictions were committed before their
runs, and 28800 is the first that tells the cubic apart from an older fitted value (details
[below](#verified-widths-put-the-switch-at-136279)).

**How solid this is.** The proof is not complete, and no human expert has reviewed any of it. Its parts rest on
five kinds of support (details in [Proof status](#proof-status)):
- **Machine-checked in Lean:**
  - the switch-height theorem;
  - the seam algebra, with the seam laws as hypotheses. These are uniqueness statements: if the laws hold, the
    closed form follows. Lean also checks that the closed form satisfies every law (L8, `SeamWitness.lean`), with
    one caveat. There, the closed form's unit-interval moments are definitions; that they are integrals of an
    actual limit curve (input E1) is not yet in Lean. That the sandpile's own seam obeys the laws is part of the
    hand proof (link 5). L8's non-vacuity table
    (`lines/L8/STATUS.md`) says, theorem by theorem, how each hypothesis list is known to be satisfiable;
  - the seam certificate instances and the cross-family contact checks;
  - the proofs of the cited results of Levine, Pegden and Smart's Annals paper, as they are stated in the authors'
    own Lean formalization (Trellis), plus 42 bridge theorems that derive from them the forms we use. A weekly GitHub
    workflow builds all of it from scratch and checks that only Lean's three standard axioms are used. Its first run
    passed on 14 Dec 2026. Per Trellis's own metadata, only its five main statements were fixed and approved by a
    human before the proofs. Its intermediate definitions, and the match between its statements and ours, were
    checked by reading (see "Checked by reading" below).
- **Certified by computer in exact arithmetic (Python):** the remaining seam inequalities.
- **Written by hand and checked only by AI referee sessions:** the analytic core (the rescaled potentials converge
  to the continuum solution, and that solution is the one we build), and the geometric facts the tiling assembly
  rests on.
- **Topology of the tiling assembly, in Lean:** Lemmas T and G, the steps that assemble the pieces into the whole
  quadrant, are proved in Lean (line L33), building on the TauCeti library's Jordan curve and crosscut theorems.
  This covers the theta-curve and sector lemmas (including the parent-cusp case), the placement steps of Lemmas T
  and G, the corner sector of 11.4, the fill-placement step (both cusp patterns), the depth radius of Lemma T (iv), and the statement that patch closures meet only where their
  boundary curves meet. What enters as named hypotheses is listed in `lines/L33/STATUS.md` ("Hypothesis-only
  items"):
  - facts cited from the Annals paper: the arcs are C¹ (LPS Thm 5.5) and the fills lie in their hexagons (Thm 7.1);
  - our own geometric facts: the tangent-ray data, the cusp separation, the inputs to the (G3) diameter bounds (the
    bounds themselves are now in Lean, see below), and that the relevant curves are graphs near the placement points;
  - our certified combinatorics: which arcs meet where, including that patch boundary curves meet only at contacts.

  The (G3) diameter bounds are now proved in Lean as well, for the P and Y sides of the seam, the top wall and the
  corner balls of Lemma G, from named inputs (the scaling bounds, the structural description of each step, and that
  chains lie in their hexagons). R30 checked these inputs against the hand proof and against the real configuration (for the wall
  chains, numerically to depth 40 of the wall tree).
  The left-wall copies follow by mirror symmetry and are in Lean too, as is the wall strip bound (B1) of the hand
  proof, which was an input before.

  A referee session (R30, `docs/referee_31.md`) checked each statement against the hand proof. Three steps take a
  different route from the hand proof, and R30 judged all three valid. R30 also found an explicit instance satisfying
  the hypotheses of every theorem, so none is vacuous in that way (checked in exact arithmetic and rerun, or in
  Lean). One early cusp theorem had contradictory hypotheses; it was found this way and restated.
- **Checked by reading:** that each Lean statement, including the Trellis definitions it uses, says what our
  written proof uses it for (`lines/L8/TRELLIS_CHECK.md`, audited by a referee session).
- **Cited textbook results:** the Crandall, Ishii and Lions comparison lemmas, and one fact from geometric measure
  theory, which also has an elementary replacement.

Before we knew of Trellis we re-proved the cited Annals lemmas ourselves. That re-proof is no longer needed. It is
kept as an independent second route, and its state is recorded [under Proof status](#our-own-re-proof-of-the-annals-lemmas).

**Evidence beyond the proof.** The large-grid predictions test "closed form plus an empirical offset band". Read
through that band, the caps at the seven widths predicted correctly pin h to [0.681392, 0.681404], an interval of
width about 1.2·10⁻⁵ that contains the cubic's h = 0.6813971 (`analysis/predictions/h_interval.py`). The band is
empirical, and the miss at W = 13200 shows it is slightly too narrow. The W = 28800 run more than halves the
interval. Before it, the earlier fitted value 0.681425 predicted the same caps at 19200 and 24000. At 28800 it
predicts 19626, and the cap is 19625, as the cubic predicts. At 33600 it predicts 22897, and the cap is 22896, again
as the cubic predicts, though given 28800 this adds no new constraint. These are discriminating integers,
consistent with the cubic but not by themselves proof of it. The rest of
the evidence is the derivation, plus separately measured quantities that fit the same τ:
- β: L1's preferred fit is 0.188932 ± 0.000038, a pull of −0.2; pulls range from −1.8 to +1.5 across fits;
- τ from 43 large verified central squares: 1.71473 ± 0.0002, given the pillar-regime relation;
- the cap.

The data also exclude an alternative β at 1.0 to 6.8σ. That β came from an input that was later withdrawn, so this
shows resolution, not a beaten competitor.

The original question, why 1.3629, is answered. The project's goal is now broader: a watertight proof,
the exact switch row for every width, and the exact grid from equations rather than a solver
(see [Current goal](#current-goal)).

| | |
|---|---|
| Switch ratio, exact | **1.3627941399**, root of 13x³ + 23x² − 21x − 47 |
| Switch ratio, measured | 1.36280 ± 0.00006 (L1's preferred fit, 25 widths ≥ 2000); caps at W = 19200 and 24000 predicted exactly, within an offset band that does not by itself single out the cubic; at W = 28800 and 33600 the pre-registered 19625 and 22896 (cubic) came out, not 19626 and 22897 (older fit) |
| Switch height | **H = 2c + 3 = 2·cap + 1**, where c is the half-strip row defined below and cap = c + 1; proved in Lean from the definition of the identity, for every width |
| Lean | about 1,450 hand-written theorems and lemmas plus 3,785 generated certificate instances, standard axioms only, checked by CI on every change; a weekly CI job also builds the authors' Trellis formalization with our 42 bridge theorems. Scope: the switch-height theorem, the seam algebra (with the seam laws as hypotheses), the seam certificates, the cited Annals results via Trellis, and the topology of the tiling assembly (Lemmas T and G, with the geometric facts as hypotheses, on the TauCeti library). The analytic core and those geometric facts are hand-written, not in Lean |
| Square regime | central square side → 1 − 1/τ = 0.4168436 (announced by Sportiello in 2015; proof for the square posted by Kalinin in Dec 2026) |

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

1. **A watertight proof.** No cited result is taken on trust. Every published lemma the proof uses is either
   covered by a machine-checked formalization (the Annals paper, by its authors' Trellis) or checked line by line
   and re-proved. The computer certificates move into Lean through a verified checker, and so, where Lean's library
   allows, do the hand-written parts.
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
   mathematics. The one class of formula for c(W) that line L28 could not test (self-similarity under the unit
   ε ≈ 470.9 of Q(τ)) would need about 1,000 to 2,000 consecutive widths near 471 times a base width, at least
   100,000 core-hours; it is shelved. Line L34 runs this project (`lines/L34/NOTES.md`). It plans verified identities
   at 47,000, 67,200 and about 94,200 on CPU, each checked by an independently written verifier, and no GPU port:
   L34 measured 22 to 280 cell updates per toppling for parallel sweeps, against about 1 for the serial solver. The original brief is
   [`docs/SOLVER_SCALING.md`](docs/SOLVER_SCALING.md).

### Research lines now running

Each line is a separate cloud session with its own branch; briefs are in `docs/lines.md`.

| Line | Question | Status |
|---|---|---|
| L8 | Lean: the verified certificate checker, and the bridge to Trellis | Proved in Lean: the seam certificates S1 to S4 on all 108 relation pieces, Lemma Y (ii)/(iii), and the cross-family contact checks at every level. The Y-side contacts are now derived from L8's own Y tree; the wall-side hypotheses are not yet. A verified polynomial-sign checker (Bernstein bounds over Z[τ]) runs inside the Lean kernel and checks the real certificates end to end in CI: 3,513 strict-inequality instances, the 1,210 Lemma Y relations and the cross-family checks. It does not compute the identity at any concrete grid size; the grid-side identity theorems are proved for every W × H. The 42 bridge theorems to Trellis are built and axiom-checked weekly in GitHub CI. Now: the wall-side hypotheses. Running |
| L29 | Exact grid from piece-level equations: integer data per piece, then U = min over pieces | Paused (`lines/L29/PIECES.md` sec. 6). Exact at W = 300 and 600 (equal to the brute-force identity). At W = 4800 the equations leave 42,358 wrong cells (0.49% of the quarter), fixed only by a final relaxation step; at W = 7801 they leave 694,135 (3.0%). The error grows faster than W. A pre-registered explanation (tangency-point patches, which finite grids have and the continuum lacks) held at 4800 but failed at 7801: only 33.5% of error sources lie near such patches, against 80% predicted. The missing input is the finite-size piece geometry (which patch versions exist and where their domains stop), and there is no candidate law for it. Both results reproduced from a clean copy |
| L30 | A window theorem \|c(W) − h(W+1)\| ≤ C (or O(log W)) for all W, via explicit integer barriers | Paused (`lines/L30/WINDOW.md` sec. 13). Proved: one-point readout lemmas, and an upper bound on c from any pointwise potential error that needs no extra hypothesis. Certified dead ends: barriers without domains (exact LP duals at 600, 3001, 4800); the explicit fallback filler plus least-action repair (off by order L² at the axis, W = 600); corner renormalisation (mismatch grows like L^1.6); the level-by-level ladder sum (an exact telescoping identity, nothing to contract). Every route reduces to one integer per corner level that only global minimality fixes; L31 proved that no local law does. Key results reproduced from a clean copy |
| L14 | Seeded solver at larger sizes | 28800 × 43200 (cap 19625) and 33600 × 50400 (cap 22896), both as pre-registered, both reproduced independently from a clean copy, byte for byte. The 33600 file is stored in two parts (`lines/L14/data/README.md`) |
| L33 | Lean: the topology of the tiling assembly (Lemmas T and G) on the TauCeti library | Proved in Lean from named hypotheses: the theta-curve and sector lemmas, Lemma T (i)-(iv), Lemma G, the placement steps, the 11.4 corner sector, the fill-placement step (both cusp patterns), patch closures, and the (G3) diameter bounds (seam P and Y sides, top wall, corner balls). 164 top theorems, standard axioms, CI-checked. Referee R30: faithful (three steps by alternative routes, judged valid), every theorem has satisfiable hypotheses. Hand inputs and a discharge plan in its STATUS |
| L35 | Lean: links 3 and 4 (our convergence and cap-convergence proof, with the two Crandall-Ishii-Lions results it cites) | Started 2026-12-14 |
| L36 | Lean: link 5's analytic part (the built potential is the viscosity solution; top of the cap = h) | Started 2026-12-14 |
| L37 | Lean: the Levine-Pegden-Smart results we cite (Apollonian curves, fills, the C^{1,1} extension; Annals maximality as one named hypothesis matched to Trellis's main theorem) | Started 2026-12-14 |
| P1 | Paper draft (`docs/paper/`) that states exactly what is proved and on what | Running |
| Librarian | Full-network session that finds and digests papers, code and formalizations (`docs/library/`) | Found the Lean formalizations now used: Trellis (the Annals results) and TauCeti (Jordan curve, crosscuts). For the analytic core, an outside Lean library covers viscosity-solution basics (semijets, Ishii's lemma, Jensen's lemma), but nothing formalizes the LPS Apollonian paper or Pegden-Smart convergence (`docs/library/FORMALIZATIONS.md`) |
| L21, L23, L24 to L27 | Our own re-proof of the Annals lemmas 7.3 and 10.3 | No longer needed now that Trellis is cited. Being wound down with their current work committed; see [our own re-proof](#our-own-re-proof-of-the-annals-lemmas) |

Closed lines with lasting results:
- **L16:** exact c(W) for every W from 1 to 3000 and 4779 to 4830, certified (`lines/L16/cW.tsv`). Every pre-registered prediction fell inside its range.
- **L28:** certified exclusions of formula classes for c(W) on W ≤ 2963:
  - no linear recurrence of order below 1481;
  - no 2-automatic form with fewer than 166 states;
  - a two-torus cut-and-project form needs at least 28 pieces;
  - the ladder data are not residue-class Beatty.
- **L31:** c = 2W + 2a₁ + b₁ is proved from two local rules, with one free integer per ladder level. The local laws provably leave about W/4 integer solutions at each deep level, so no rule built from them alone decides c. A rule from level-1 data picks c in 1675 of 1851 widths, with 0 wrong. A pre-registered test (W = 600 and 1000) found that wrong candidates are never ruled out by removing whole pieces: every refutation cuts through pieces and uses leftover crease cells. So a piece-by-piece algorithm for c(W), in that form, does not exist at those widths.
- **L18:** each sub-patch's integer data are fixed by the two cusps it touches, up to exactly one free integer.

Referees R4 to R29 were separate Claude sessions; their reports are in `docs/referee_*.md`.

---

## Proof status

From grids to the number there are five links. "Refereed" below means audited by a separate Claude session
(rereading the proof, rerunning code, testing that falsified inputs are rejected). Those referees can share
blind spots with the sessions that wrote the proofs, so this is not a substitute for human review.

| Link | Statement | Status |
|---|---|---|
| 1 | Local laws on the seam give the closed form (Farey shape uniqueness, corner ratio λ, centre closure, the cubic) | **Lean**; the seam laws are hypotheses there (a uniqueness statement). Lean also shows the closed form satisfies them all (`SeamWitness.lean`), with its unit-interval moments as definitions (E1 open) |
| 2 | Switch height = 2c + 3, for every width | **Lean**, from the definition of the identity, no hypotheses |
| 3 | Rescaled potentials converge to the viscosity solution of D²u ∈ ∂Γ | proved, refereed twice |
| 4 | cap/W converges to the continuum cap | proved, refereed twice |
| 5 | The potential built from the local laws is that continuum solution (tiling, C¹ gluing, Hessians on ∂Γ, corners, walls) | proved and refereed, given the trust base |

**Trust base.**
- **(a) Cited results.**
  - Levine, Pegden and Smart (Annals 2017): covered by the authors' Lean formalization, Trellis, through 42 bridge
    theorems. Both are built and axiom-checked weekly in GitHub CI (below). That each Lean statement matches the one
    we use is checked by reading, in [`lines/L8/TRELLIS_CHECK.md`](lines/L8/TRELLIS_CHECK.md), and was audited by a
    referee session. One link is by reading only: that the band circles we use are exactly Trellis's band circles
    (referee R32, finding B2). A Lean proof of that identification is in progress (lines L37 and L8).
  - Levine, Pegden and Smart (GAFA 2016): every statement we used from it is re-proved here or replaced (line L13,
    [`docs/citations_hardening.md`](docs/citations_hardening.md)), by hand, and refereed.
  - The Crandall, Ishii and Lions comparison lemmas.
  - One standard fact from geometric measure theory, Federer 2.10.25, which also has an elementary replacement.
- **(b) Python certificates in exact arithmetic:** rationals, the cubic field of τ, interval signs and Bernstein
  bounds. A referee reran all of them and checked that deliberately falsified inequalities are rejected. A growing
  part of them is also proved in Lean (line L8).
- **(c) Topology for the tiling assembly**, hand-written and refereed. Lemmas T and G are now also proved in Lean
  (line L33, `lines/L33/`, CI workflow `lean-l33.yml`) from the geometric facts they use, stated as named
  hypotheses, with a ledger mapping each hypothesis to its hand proof (`lines/L33/STATUS.md`). Mathlib has no
  Jordan curve theorem; L33 builds on TauCeti, which proves it and the crosscut decomposition. The geometric
  facts themselves remain hand-proved.
- **(d) Links 3 and 4**, written and refereed.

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
odometers) are reconciled: all four are conventions, and no statement we use changes. L8 has also written 42 Lean theorems that derive
the forms we use from Trellis's results: Prop. 4.3 in our form, the remark after Lemma 10.2, Lemma 10.5, and the lower
bound of Lemma 10.3 for every multiplicity k. A weekly GitHub workflow,
[`lean-trellis.yml`](.github/workflows/lean-trellis.yml), builds all of Trellis at the audited commit and then these
bridge theorems, from scratch. It also checks that the pinned versions are exact, scans both code bases for
proof-skipping shortcuts, and checks the axioms. Its first run passed on 14 Dec 2026: all 1,232 Trellis files built,
and Trellis's 5 main theorems and all 42 bridge theorems use only Lean's standard axioms. So we now cite Trellis
for these statements. The table below records what we could not follow in the paper and our own replacement proofs,
which are no longer needed. Numbering is that
of arXiv:1309.3267v4; we have not compared the published Annals text. Hand-checkable versions of the smallest
examples, with standalone scripts, are in [`docs/annals_minimal_checks.md`](docs/annals_minimal_checks.md).

| Annals statement | What we could not follow | Our replacement proof |
|---|---|---|
| Prop. 4.3 Claim (and Lemma 10.5, which uses the same scheme) | the Claim as written fails for a 4-cell set at q = 3; the proposition itself holds in every case tested | proved for Ford circles and diamond circles; for all other circles proved given cited lemmas that include the lower half of Lemma 10.3 (next row); certified to curvature 600 by two independent programs; refereed. Now covered by Trellis |
| Lemma 10.2 (second clause) and Lemma 10.3 (Laplacian rule inside a tile) | the clause of 10.2 as written fails at the diamond circle of curvature 12, and the proof of 10.3 cites it; further case-level issues in that proof were found by our own implementation and rechecked by hand, on small circles (curvature 28, 33 and 52), by a separate AI referee session, not by a human | induction over circles plus chain statements; audited twice, no analytic step open; **three combinatorial statements open** ((R1) at the first level, (R2) at its third junction type and one clause of its Ford end case (EF-4), the Ford base case with c4 > 0), certified to curvature 600, plus the Ford and Diamond identification it uses, certified to curvature 1500; the Diamond entry step, (N1), (W2), (PA_1) and (DF-a) now proved or reduced to these. Now covered by Trellis |

Smaller items: conventions, likely misprints and degenerate cases.
- **Lemma 6.1** (criterion for a tiling, used in 7.3): needs paths along square edges instead of the induced
  subgraph. That version holds in all 1,624 test configurations, and the real tiles never hit the difference
  (checked to curvature 1500). Our proof of the edge version is written and refereed as part of the 7.3 re-proof.
  Trellis makes the same correction.
- **Lemma 8.1** (string concatenation): the unit-parent case needs diagonal steps, and one area step in the
  proof needs an extra condition that holds in every instance tested. We have a new proof for every circle,
  refereed.
- **Lemma 9.6** (tiling at Ford and diamond circles): the proof uses the generic picture, and corner contacts
  at Ford tiles need separate treatment (smallest case C0 = (4, 1+4i)). The form our proof uses is proved for
  every circle, given Lemma 7.3 (re-proved here, with its Ford and Diamond base cases) and Lemma 9.7, whose proof a
  referee has passed with write-up fixes, now applied. Trellis handles the corner contacts too.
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

### Our own re-proof of the Annals lemmas

Before we knew of Trellis, we re-proved the Annals lemmas our argument uses (lines L13 and L20 to L27, with
referees R4 to R29). Citing Trellis makes this unnecessary, so those lines are being wound down with their work
committed. The re-proof is still an independent second route, so its state is recorded here. Details are in
`FINDINGS.md` and in `lines/L21/`, `lines/L23/` and `lines/L24/` to `lines/L27/`.
- **Lemma 7.3 (tiling), with Lemma 6.1 in the edge form:** written and refereed. It includes:
  - the base cases at Ford and Diamond tiles, which the paper does not prove: Ford T1 to T6 and Diamond T1 to T5,
    with the tilings, proved for all sizes as finite symbolic tables and refereed with write-up fixes;
  - a fix for a circular step at Claim 7.9 that a referee found;
  - the reduction of the other parent order by reflection, which a referee showed is valid, and which we also proved
    directly.
- **Lemmas 8.1 and 9.6:** new proofs for every circle, refereed.
- **Maximality (Prop. 4.3 and Lemma 10.5):** proved for Ford and Diamond circles. For all other circles it is proved
  given the lower half of Lemma 10.3.
- **Lemma 10.3 (the Laplacian rule inside a tile):** proved apart from four statements, each certified by computer
  but not fully proved:
  - (R1): a junction point of the parent level never reappears as a junction point inside a child tile's own
    triangulation. It is proved to follow from its first-level case, which is certified (1832 of 1832 base states to
    curvature 600).
  - (R2): each three-tile junction has a successor of the same shape one level down, including its Ford and Diamond
    end case (EF-4). It is certified in every case to curvature 600 and proved and refereed for two of the three
    junction types. The end case is written as a proof apart from one clause.
  - The base case at Ford tiles where the fourth tangent circle is a true circle (c4 > 0). It is reduced to a
    statement about one tile's sides, certified to curvature 600. The centre case and the case c4 = 0 are proved.
  - That the potential the paper builds in its sections 9 and 10 for a Ford or Diamond circle equals the explicit
    one of its section 4, up to affine terms. The paper uses this without a separate proof, as far as our referee
    could find. It is certified for all 948 such circles to curvature 1500.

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
before its run started; 22896 (33600) exact, committed 12 seconds before its run started. All
use the closed form plus an empirical offset band fitted on earlier widths, and L16 later found the true
offsets slightly wider than that band, so a miss by one is expected occasionally. The 28800 run is the
first that separates the cubic from the older fitted value (0.681425 predicts 19626); 33600 agrees (it predicts 22897). Every stored identity
was re-verified independently.

## A fast solver whose every answer is checked

Brute force costs roughly W⁴: 6 minutes at width 600, an estimated 17 days at 4800. The fast solver rests on
three facts.

* **The identity is the Laplacian of an integer potential.** There is a unique integer U, zero on the sink,
  with e = ΔU. Start from ΔU₀ for any integer guess U₀ ≤ U and topple legally (negative cells wait). By least
  action no cell topples more than U − U₀ times, and toppling cannot stop early, so it ends exactly at e.
* **A wrong guess cannot sneak through.** The result is in the class of the empty grid by construction: it is
  ΔU₀ minus legal topplings. If it is stable, nonnegative and passes Dhar's burning test, it is recurrent, and
  each class has exactly one recurrent configuration. So a passing result is the identity, whatever the guess. A
  bad guess only costs time; the burning test rejected six overshooting guesses during this work. One caveat: the
  burning test checks recurrence, not the class. A bug in the toppling loop that lost chips could still pass it.
  Line L34's solver closes this with a direct check that the result equals Δ(U₀ + odometer) (not yet rerun by
  the orchestrator).
* **The guess comes from the identity at half the width**: stretch its smoothed density, solve the Poisson
  equation exactly by discrete sine transform, lower by a margin, subtract a correction learned at the
  previous doubling.

| Grid | Brute force | Doubling seed (L1) | Continuum seed (L14) |
|---|---|---|---|
| 600 × 900 | 6 min 11 s (measured) | 0.5 s, identical bit for bit | |
| 2400 × 3600 | about 26 hours | 79 s | |
| 4800 × 7200 | about 17 days | 10 min | 2.0× fewer topplings than doubling |
| 7200 × 10800 | about 3 months | 21 min | |
| 16800 × 25200 | about 7 years | | 2.9× fewer topplings than doubling, 2.3× faster on the clock |
| 28800 × 43200 | about 60 years | | 2.4 h, 5.4·10¹¹ topplings |
| 33600 × 50400 | about 115 years | | 4.7 h, 1.06·10¹² topplings, 9.4 GB peak memory; reproduced independently, byte for byte |

All times are on one CPU core. Brute-force times beyond 600 × 900 are extrapolated from that run as W⁴. The
continuum-seed times include building the seed. A blank cell means not run.

The continuum seed (line L14) evaluates our continuum solution on every cell. That guess has never been above the
true potential at any width tested. The 28800 × 43200 identity, regenerated from a clean copy of the repository,
matched the stored one byte for byte, and so did an independent rerun at 33600 × 50400 (same toppling count). The
remaining work still grows like W³. The guess is off by a lattice-rounding
term of order W per cell, and nobody can yet predict that term piece by piece. Predicting it is the same problem as
computing the grid from equations (goal 3 above). The practical limit is memory, not time: about 9.4 GB at width
33600.

Prior work on fast identities: the doubling seed is not new. A 2026 blog post by Eavan computes square identities
up to 16384 × 16384 the same way: upscale the half-size identity, solve the Poisson equation, round, then burn
until recurrent. Fish's 2017 Reed thesis already seeded with a fitted polynomial approximation of the toppling counts. The
rooikappie project (below, November 2026) uses the same kind of warm start (bilinear upscaling of the smaller
potential, then two-sided relaxation and the burning test, with an independent full-grid re-check) and certified
square identities up to 32768 × 32768 (1.07·10⁹ cells). That is the largest side we know of. Our two largest grids
have more cells (1.24·10⁹ and 1.69·10⁹) but a shorter side. What we did not find elsewhere is a seed taken from the
continuum solution. Sources and the other records we found are in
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

The cubic below is Sportiello's (2015), reached here by a different route: the shape map of the seam's Farey tree
on rectangles. Kalinin's 2026 proof for the square uses affine symmetries of the band packing instead.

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
  ansatz of Sportiello for the identity on the square.
* **Sportiello (2015), ICERM workshop abstract "The limit shape of the Abelian Sandpile identity".** The central
  square of the square grid sits at distance d = 0.58315637… from the boundary, the only real root of
  d(d + ½)(d + 1) = 1, and all limit coordinates of the patch vertices lie in that cubic field. With d = 1/τ this
  is our cubic: 2d³ + 3d² + d − 2 = 0 becomes 2τ³ − τ² − 3τ − 2 = 0, and 1 − d = 1 − 1/τ is the square's side. A
  full write-up was never published as far as we found. (The abstract gives the field discriminant as −413; the
  cubic's discriminant is −431, so that is probably a typo.) Read by the librarian; we could not reach the ICERM
  site ourselves, and Kalinin quotes the same value.
* **Kalinin, "The limiting central square of the sandpile identity" (posted 10 December 2026 on his website,
  [kilin-math/kilin-math.github.io](https://github.com/kilin-math/kilin-math.github.io) at 23c2561, file
  assets/sandpile_central_square_simplified.pdf).** Proves that the side of the central square divided by the
  side of the grid tends to 1 − d = 0.4168436263, confirming Sportiello, using affine symmetries of the band packing,
  the Levine-Pegden-Smart Apollonian triangulation and Kaiser's rigidity estimate. Developed with ChatGPT and
  OpenAI Codex, per the paper; his blog says arXiv's moderators rejected it; not peer-reviewed. Square only: it
  does not treat rectangles, the cap or the switch.
* **Kaiser (2026)** proved that even square grids have a central square of 2s of positive relative size and
  left the limit open. With the convergence step proved here, the limit exists, and it equals 1 − 1/τ given the
  same trust base as the main result (`lines/L19/THEOREM.md`, Theorem K2 via Theorem R1). The maximality input it
  needed is now cited through Trellis. Kalinin's paper (above) claims a proof of the same limit by another route.
* **Melchionna (2020)** treated the identity on ellipses with the same setup.
* **The rooikappie project (23 to 29 November 2026,
  [rooikappie/abelian-sandpile-identity](https://github.com/rooikappie/abelian-sandpile-identity), teams of Claude
  agents, maintainer Dirk Lucas, not peer-reviewed).** We found it on 14 December 2026; this repository was started on
  12 December. It measured three of our constants numerically before us:
  - the square side, slope 0.416842 over 135 certified sizes up to n = 32768;
  - the corner ratio λ = 0.5200 ± 0.0001, with a computer-verified patch model that has solutions for λ in
    [0.51993, 0.519996] and none at 13/25;
  - the "half-strip end zone" x* = 0.68142 ± 0.0001 on 551 rectangles. This is our cap: their end-zone widths
    equal our caps on all 548 widths the two datasets share.

  It also derived exact relations among them: s = 1 − k with k = (3λ − 1)/(2(1 − λ)),
  x* = (2 − s²)/(2(2 − 2s + s²)), and x*² + X² = ½, which is our h² + β² = ½. It lists the exact value of λ as open,
  and it states no cubic and no switch ratio. Our closed forms satisfy all three relations: the first holds exactly
  when τ solves our cubic, and the second holds for every τ. Their 135 square sides fit 1 − 1/τ with no drift: the
  best free slope differs from it by 1.2·10⁻⁶. Script: `analysis/prior_art/rooikappie_check.py`.
* **errata-sandpile (October to November 2026,
  [ikorfale/errata-sandpile](https://github.com/ikorfale/errata-sandpile), also by a Claude agent).** Exact square
  identities for every N up to 320 and some larger sizes, a central square of side about 0.417N, and patch Hessians
  that lie on the band packing.

A search through the 54 arXiv papers citing Levine, Pegden and Smart found no earlier statement of the switch
ratio. It also found no statement of the cubic, but only because it searched for the forms we had (τ, h, 2h), not
for d = 1/τ: Sportiello's 2015 abstract has it. The cap constant was known numerically: about 0.68 from Le Borgne and Rossin, and to four
digits from the rooikappie project, which our first literature searches missed.

Every outside effort we have found (other agent projects, solvers, papers, Lean formalizations) is indexed in
[`docs/RELATED_EFFORTS.md`](docs/RELATED_EFFORTS.md), together with a contact list and a proposed division of work. Paper digests are in `docs/library/` and `docs/literature*.md`.

## What is still open

* **Human review.** No human expert has read any of this. The paper draft (`docs/paper/`) is meant to make that
  possible.
* **The hand-written parts in Lean.**
  - The tiling topology is in Lean as a deduction from named geometric hypotheses (L33), checked as faithful by
    a referee session (R30). Still hand-proved: the geometric facts listed in `lines/L33/STATUS.md`, including
    that patch boundary curves meet only at contacts. The (G3) diameter bounds are in Lean from named inputs;
    a plan for turning the remaining inputs into theorems is in `lines/L33/STATUS.md` ("Discharge plan").
  - The analytic core (links 3 to 5) needs viscosity-solution theory. Mathlib lacks it; an outside Lean library
    covers the basics (`docs/library/FORMALIZATIONS.md` sec. 2). The LPS Apollonian results have no formalization
    anywhere we found. This is the larger gap. Links 3 and 4 rest on our own convergence proof, which cites only
    two results of Crandall, Ishii and Lions, not on Pegden and Smart's paper. Three lines started on 2026-12-14
    to put all of it in Lean: L35 (links 3 and 4), L36 (link 5's analytic part) and L37 (the LPS results we cite).
  - The seam certificates keep moving into Lean through L8's verified checker.
* **Exact finite-size structure** (lines L28-L31, L14, L16, L18): c(W) for every W, a window theorem, the exact
  grid from equations. What is known: c(W) is a monotone function of one integer on the centre column, set by
  where two one-row defect lines cross it. Those come from about two free integers per patch, about 1850
  patches at width 16800, sitting 1 to 4 cells from the continuum positions and not predicted by any rounding
  of the continuum. The window theorem reduces to an O(W) pointwise error at one axis point plus O(1) defect
  rows. The one quantitative rate in the literature (Pegden and Smart 2017, Thm. 22) does not apply: its
  approximation hypothesis fails here, and even if it held, its window of order n^(15/16) is about 12,800 rows
  at width 24,000, most of the cap. For the exact grid, the piece-level equations leave 42,358 wrong cells at width
  4800. They come from point-sized tangency patches that the continuum lacks (L29), so a finite-size law for those
  patches is needed.
* **Our own re-proof of Annals Lemma 10.3** (no longer needed now that Trellis is cited): four statements remain
  certified but not proved; see [our own re-proof](#our-own-re-proof-of-the-annals-lemmas).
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
* I presented the cubic as new. Sportiello announced it in 2015, as d(d + ½)(d + 1) = 1 with d = 1/τ, and Kalinin
  posted a proof for the square on 10 December 2026. Our searches looked only for the forms we had, not for
  reciprocals or rescalings of them.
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
* Our literature sweeps searched papers and the papers citing them, but not code repositories or the authors'
  own pages. They missed Trellis, the authors' complete Lean formalization of the Annals paper. We learned of it
  only when the authors replied to an email, by which time several lines had spent a day re-proving lemmas that
  Trellis proves. The search protocol ([`docs/library/PROTOCOL.md`](docs/library/PROTOCOL.md)) now also covers
  code, formalization libraries and author pages, and asks of every cited result whether it has been formalized.
* I suggested the doubling seed of our solver might be new. A 2026 blog post had already published it.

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
