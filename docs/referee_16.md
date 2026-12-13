# Referee 16 (written by R14): L23 REPORT secs. 11.5-11.10, Lemma 7.3 T6 via Lemma 6.1-EDGE; and REPORT 10.15

Objects:
- `lines/L23/REPORT.md` secs. 11.5-11.10, at e432b7c (read at b7b3a70);
- REPORT 10.15, L23's re-read of (PA_1) and of the 10.8 base case under the invariant diagonal (my last open item
  from `docs/referee_14.md` sec. 14);
- USES row 15.

Source: `gamma.tex` of arXiv 1309.3267, as in referee_14. Labels as there: [proved] = checked by hand here; [cert] =
machine, script and log; [cited].

Scripts (`analysis/referee_16/`, nothing imported from `lines/` except where stated as a rerun or mutation harness):
- `r16_p3.py`: an independent check of P3 on the L-periodic lift;
- mutants run against L23's scripts in a scratch copy (recorded below).

## 0. Bottom line

1. **Main finding: a circularity at Claim 7.9 [FIX required before "T6 [proved]" can stand].**
   - Claim 7.7's hypotheses for the *tilde* tiling (P.ints, and P.threes after passing from T to T̃) are derived in
     Annals from Claim 7.9 (l.1666-1672: "Claim c.isolatetwin implies that foot(T̃(u)) ∩ foot(T̃(v)) = foot(T(u)) ∩
     foot(T(v))", and the ρ's and paths "remain in" the tilde footprints).
   - L23's proof of Claim 7.9 (REPORT 5.4, fix of step (iii)(b)) uses **T1 for C0 itself**: "γ lies in the interior
     of the disc I(T_0)", and "T_0 \ T_j^± is an annulus, contradicting T1".
   - In the joint induction of 11.3/11.10, T1 for C0 is a *conclusion* drawn from 6.1-EDGE applied to Claim 7.7 at
     this level. So, as written: 6.1's hypotheses ⇐ Claim 7.9 ⇐ T1(C0) ⇐ 6.1's conclusion.
   - 11.10 lists "7.9 (5.4)" among the proved inputs without addressing this order, and 11.7's P3/P4 never treat
     P.ints at all.
   - Annals' own proof of 7.9 uses only the induction hypothesis (T1 for Q1, Claim 7.6), but it has the gap (iii)(b)
     that L23's fix closes with T1(C0).
   - What is fine without 7.9: the overlap-face P.threes path, and "L+ is a path" (sec. 3, item P4).
   - What still needs it: P.ints and path containment for pairs at T̃1^±.
   - Repair options: (i) prove 7.9 (iii)(b) from the induction hypothesis only; or (ii) show directly that every
     source contact used for an E-pair at T̃1^± avoids the squares of Q4^- (a finite symbolic/figure statement, like
     P1/P2); or (iii) restructure, applying 6.1 to an un-tilded configuration first. I have not done any of these.
2. Everything else in the package PASSes, some items with FIXes:
   - P1, P2, P3 (with my added lift checks), P4;
   - 6.1-EDGE steps (1a), (1b), (3), (4);
   - (2), with a FIX: the maximality must range over all intersecting pairs, not only E-pairs;
   - the U-pentomino counterexample to Annals' literal (IND) Lemma 6.1.
3. **Answer to (c):** (1a)'s proof stands alone (planar topology plus the block-cut tree). The <= 7-tile exhaustive
   check is corroboration, not a needed input.
4. **10.15 (my open item):** PASS. The invariant diagonal, the level-1 base case for the upper circle, and (PA_1)
   under δ are as I proposed in referee_14 sec. 14.
5. **USES row 15:** consistent with the above, provided row 15 records T6 as "[proved] modulo the 7.9 ordering FIX"
   rather than unconditionally.

## 1. Reruns (clean `git archive` of `lines/`, scratch directory)

| script | result |
|---|---|
| `annals_75sym.py` | IDENTICAL |
| `annals_76sym.py 600` | IDENTICAL |
| `annals_77graph.py` | IDENTICAL |
| `annals_rho.py 600` | IDENTICAL |
| `lemma61_cutvertex.py 7` | IDENTICAL (2 min 20 s), including its annulus mutant |
| `lemma61_harness.py 8` | IDENTICAL (25 s): the U-pentomino and 4,734 IND counterexamples |
| `lemma61k_harness.py 7 2` | IDENTICAL (1 min 10 s): 552 + 1,844 configurations, 0 counterexamples under EDGE |

## 2. 11.5: P1 (Claim 7.5) and P2 (Claim 7.6 restricted)

| Item | Verdict | Notes |
|---|---|---|
| P1: the 18 R-triangles of Fig. f.righttile are exact T4/T5 instances for Q1 or Q2 | **PASS** | The patterns follow Annals' T4/T5 statements, with rotations i^s from T2 (90° symmetry of the smaller tiles, an induction hypothesis). Q1's third parent vector v(C4,C1) = -(v21 + v31) is consistent with C1's own quadruple by construction (referee_14 sec. 10). **My mutants** (in a scratch copy, monkey-patching the engine's flip table): v(4,1) negated → 3 triples unmatched; v(3,1) sign flipped → 8; v(2,3) sign flipped → 3. The script's own mutant (R10 shifted) → 3. Linear forms in (v21, v32), so identities. |
| P2: Claim 7.6, the restricted form | **PASS** | VAL ties the inverse-step offsets to the real Def. 9.3 placements (2,384 pieces to 600). The 6 C2/C3 triples are T4 for Q2 using only v(C3,C2). C4 triples are excluded and not used: correct, given 5.2's ill-posedness. |
| Induction hypothesis at Ford/Diamond Q1/Q2 | cited | Sec. 4 ([cert] to 1500). See (d) in sec. 7. |

## 3. 11.7: P3 and P4

| Item | Verdict | Notes |
|---|---|---|
| P3: P.graph | **PASS WITH FIX** | `annals_77graph.py` checks the quotient (links are cycles, each edge in 2 triangles, χ = 0). That does not by itself make the L-periodic lift a planar triangulation: a χ = 0 quotient could be a Klein bottle, and a disconnected or non-simplicial lift would also fail. **My `r16_p3.py`**, run on the 12 logged face orbits, adds: (i) the lift is connected (T1+ reaches offsets (1,0) and (0,1)); (ii) a coherent orientation of the 12 face orbits exists (a torus, not a Klein bottle); (iii) the lift is simplicial: no loops, 18 distinct edge orbits, so no multi-edges. Then the lift is the universal cover of a torus, i.e. a simplicial triangulation of the plane, hence 3-connected. A connected regular Z²-cover of a closed χ = 0 surface is the plane, since the Klein bottle has no Z² quotient of π1. A mutant offset in one face orbit is rejected (20 edge orbits). FIX: put (i)-(iii) into the P3 statement and script. |
| P3: P.periodic | **PASS** | The Descartes area identity plus \|det iΛ\| = c0 (e.lattice.determinant); \|T̃1^±\| = c1 - c4 by T1 for Q1 (IH). |
| P4: the ρ table (12 face sources) | **PASS** | Matches Annals l.1666ff: the Claim 7.5 triangles' unique common vertex, and the P2 triples for the T-only and overlap faces. `annals_rho.py 600`: a unique common vertex in all 2,520 (circle, face). For P.threes on T-faces I checked against the logged sources that the two faces at each edge use the *same* touching pair of whole tiles, or P2 sub-pieces of those tiles. So ρ(F), ρ(F') lie on that pair's touching path, a simple path, as Annals says. |
| P4: the overlap faces (L+) | **PASS, and independent of 7.9** | P.threes for {T̃1^+, T1^-}: the path (S3- ∩ Q2+) ∪ V(L+) ∪ (Q3+ ∩ S2-) lies in foot(T̃1^+) ∩ foot(T1^-) by the definition of L+. "L+ is a path" follows from the induction hypothesis alone. If e1, e3 ∈ L+ were separated by e2, e4 ∉ L+, a square path in T1^+ \ Q4^- from e1 to e3, together with Q4^-, would enclose a square outside T1^+, contradicting T1 for Q1 (T1^+ is a disk). This needs only e2, e4 ∉ L+, not Annals' "L+ ∪ L- = ∂Q4^-" (which is where Annals invokes 7.9). The two triple points (Q2+, S3-, S4+) and (Q3+, S2-, S4+) are endpoints of L+ edges, because Q2+ and Q3+ touch Q4^- inside T1^+ (IH). |
| **P.ints, and passing ρ's/paths to the tilde tiles** | **FIX (circularity, sec. 0)** | Not addressed in 11.7. Annals derives it from Claim 7.9; L23's 7.9 proof uses T1(C0). |

## 4. 11.6 and 11.8-11.9: Lemma 6.1 and 6.1-EDGE

| Item | Verdict | Notes |
|---|---|---|
| U-pentomino counterexample to Lemma 6.1 under IND (l.1083's induced footprints) | **PASS** | Checked by hand: T = {(0,0),(0,1),(1,0),(2,0),(2,1)}, L = <(-1,-2),(-2,1)> (det -5 = -\|T\|), notch at (1,1). The common vertices of T and T + e1 include (0,0), (1,0), (2,0). IND adds the induced edge (0,0)-(1,0), which borders the phantom notch of T + e1. T and T + (2,-1) share the square (2,0), so this is not a tiling. Under EDGE, P.threes fails for it. Lemma 6.1 as literally stated is false, and EDGE is necessary. |
| (1a) contraction step (cut-vertex) | **PASS; stands alone** | The two supplied facts are right: H (cells meeting ∂D) is connected via consecutive boundary cells, and a cell meeting ∂D in k >= 2 arcs separates D and is therefore a cut vertex of G[H]. A finite connected graph with >= 2 vertices has a non-cut vertex (an end block of the block-cut tree), which meets ∂D in one arc; removing it leaves a disk. The edge case where H is a single cell (it would then contain all of ∂D, making it an annulus) is impossible because dual cells are disks. **Answer to (c):** the exhaustive check over 93,601 disk sets on G is corroboration only; the argument is general planar topology. |
| (1b) winding needs EDGE | **PASS** | l(C'') runs along T's square edges, so it lies in I(T), and its winding about s is 0 unless s ∈ T. Annals' "contradicting minimality" should read "so s ∈ T"; correctly noted. |
| (2) E-pair intersections are paths | **PASS WITH FIX** | The Jordan steps are sound. For two closed disks with disjoint interiors, the components of ∂T1 ∩ ∂T2 occur in opposite cyclic orders on the two boundaries, so "consecutive" is well defined on both. That should be stated; it is the non-crossing property of disjoint disks. The rest checks: S is a nonempty union of open squares, at most one outside square at each endpoint, P.ints, and 3-connectivity forcing T3. **FIX:** the contradiction uses the pair {T2, T3}, but T3 is only known to *meet* T2 (at both endpoints); it is not known to be an E-pair (that is conclusion (4)). So the maximum must be taken over **all intersecting pairs whose intersection is disconnected**, not over E-pairs. The argument then closes unchanged. Bounded tile size (P.periodic) keeps the maximum finite. |
| (3) ρ's are the endpoints (pinch) | **PASS** | Same argument I passed in referee_14 sec. 8.2. |
| (4) non-E pairs do not meet (open stars) | **PASS** | The drawing is planar: each G-edge runs through the open union of two squares sharing a unit edge, distinct G-edges at T use distinct boundary edges of the disk I(T), and inside a disk a star to distinct boundary points can be drawn disjointly. By Whitney (3-connected planar) its faces are G's triangles. C_T avoids I(T), because its curves lie in open neighbour squares and open shared edges. So I(T) ⊆ the open star of v_T, and open stars of non-adjacent vertices are disjoint. Common edges for each E-pair exist by P.threes/(2). |

## 5. 11.10: T6 from 6.1-EDGE

| Item | Verdict | Notes |
|---|---|---|
| First clause | PASS given 6.1-EDGE and 7.9 | |
| Second clause (∩ with T2^+ ⊆ Q2^+ ∩ T2^+) | **PASS** | A sub-path between the two endpoints of a simple path is the whole path; the endpoints are ρ's of P4. |
| Third clause (T1^+ ∩ T1^-) | **PASS** | Via the overlap-face path. |
| Inputs | **FIX** | "7.9 (5.4)" must be re-proved from the IH (sec. 0). Its use *here*, in T6 after 6.1, is fine, since T1(C0) is available by then. The problem is only its earlier use in 6.1's hypotheses. |

## 6. USES consistency (bd4d750)

- bd4d750 marks T6 **[proved]** inside the joint induction in USES' input list. Row 15's own text still says "Lemma
  7.3's T6 layout ... [cited, proof-read; cert to 1500]". The file is internally inconsistent.
- Given sec. 0, the correct entry is: **T6 [proved] modulo the Claim 7.9 ordering FIX** (plus the Ford/Diamond base and
  REPORT 5.3, as listed). Until the fix lands, row 15 should keep T6 at [cited + cert].
- Row 15 is also stale in two places:
  - "9.6 parts not yet refereed": they were refereed in referee_14 sec. 10, PASS, with the 10.13 mirror replaced by
    the direct 36/36 check;
  - "c_i = 1: fixed with G1 strings": since REPORT 10.15 it is the per-circle δ (referee_14 sec. 14; this file sec. 8).

## 7. Answers to the four focus questions

- **(a) Hypotheses and circularity.**
  - P.graph: PASS, with my added lift checks.
  - P.periodic: PASS.
  - P.threes: PASS for whole tiles. The overlap faces are independent of 7.9.
  - P.ints, and the passage to tilde footprints: circular through Claim 7.9 as currently proved (sec. 0). **Not
    established without the fix.**
- **(b) Jordan / planar-drawing steps.**
  - (2) is sound once two things are added: the opposite-cyclic-order fact, and maximality over all intersecting
    pairs.
  - (4) is sound (Whitney uniqueness and open-star disjointness).
- **(c)** (1a) stands alone. The exhaustive check is corroboration.
- **(d) Residual inputs.** Ford/Diamond base of the induction: [cited] sec. 4 + [cert] `annals_tiles73.py`. T1/T2
  write-up gaps of REPORT 5.3: unchanged, cited as there. **Add Claim 7.9's ordering** to the residual list.

## 8. REPORT 10.15 (L23's re-read under the invariant diagonal)

**PASS.** It matches referee_14 sec. 14:
- δ = ±v(U, C_i);
- the upper circle's base case starts at level 1, (-1+i, i) and (-1, -1+i);
- (PA_1) holds under δ and fails for the other diagonal (286/286 each way);
- 10.9 is unchanged.

The new item (1), the slope relation along unit strings including the 1-i step, is argued as follows:
- every consecutive pair lies in a base 3-tile string of a c0 = 4 circle, because concatenation creates no new
  consecutive pairs;
- an exact check of the 8 base pairs;
- translation covariance A_C → A_C + J with Jz = i·conj(z), carried through the successor rules.

I checked the J-intertwining J(v21 - i v32) = Jv21 + iJv32 by hand: J(iz) = i·conj(iz) = i·(-i)·conj(z) = conj(z),
and iJz = i·i·conj(z) = -conj(z). So J(-iz) = -conj(z) = iJz. PASS. (I did not rerun `annals_unitstep.py`;
L23 reports a [cert] of 33,380 steps to 1500.)

## 9. Scope ruling: mirror-order circles (L23 M32, a7f2d16; REPORT 11.7 "Matcher, third pass")

Finding (L23): 54/108 non-unit generic circles (c <= 300) have transposed parent order. No reflection maps their Def. 9.3
decomposition to an Annals-order one. One relabelling σ works: slots 2 ↔ 3, R index t → (1,0,3,2), no ± swap. Under
σ, P4 holds on all mirror circles [cert 2520/2520 to 600], and P3 transfers as a graph isomorphism.

**Ruling.**
- Lemma 6.1-EDGE is an abstract statement (no orientation, no labels). Its proof (11.8-11.9) is unaffected, and it
  applies to mirror circles as soon as its hypotheses are established there.
- T6 (11.10) and its inputs P1, P2, P4 (and the definition of G from the figure) are proved **only for Annals-order
  circles**. Annals' "WLOG c1 >= c2 >= c3 by the symmetries" (l.1520) is not available: the symmetry that would swap
  the orders is conjugation, which reverses "clockwise", and L23 shows no reflection maps the decompositions. So the
  mirror half is **[cert] only** until the following is proved.
- **What must be proved (finite, symbolic, the same kind as P1/P2):**
  1. A symbolic engine in the **mirror normalisation**: C1 the youngest, with the other parenthood among C2, C3
     reversed relative to Annals (C2 ∈ par(C3), C3 ∈ par(C1)), flips set accordingly, and v(C4, C1) = -(sum of C1's
     other two parent vectors). This is exactly what I did for Ford's line-slot-2 case in referee_14 sec. 10, where
     the 36/36 patterns were identities in their own normalisation.
  2. **P1 under σ:** each σ-image of the 18 R-triangles is an exact T4/T5 instance for the mirror Q1, Q2, as an
     identity in (v21, v32).
  3. **P2 under σ:**
     - the inverse-step offsets of the Q/S pieces in mirror order;
     - S4^+ = Q4^- as an identity;
     - the 6 C2/C3 triples as T4 instances.
     VAL on mirror circles is not run yet and should be, as corroboration.
  4. **G for mirror circles is σ(figure):** this follows from 2-3, since the edges and faces of G are exactly the
     touching pairs and triples those identities produce. P3 is then the already-checked graph isomorphism.
  5. **P4's face sources under σ** then follow from 2-3. Uniqueness of ρ is a consequence of touching triples.
  6. **The L+ / overlap faces** and **Claim 7.9** (still subject to sec. 0's ordering FIX) re-read in mirror labels.
     They are label-free arguments, so they need only the σ-relabelled piece names.
- σ itself needs no separate proof as a "map"; items 2-5 *are* its proof. It is a combinatorial relabelling, verified
  as identities, not a geometric symmetry.
- **Status to record:** T6 [proved, given the inputs and the 7.9 FIX] on Annals-order circles; [cert] on mirror
  circles (σ, 2520/2520 to 600), pending items 1-6.
