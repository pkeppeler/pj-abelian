# Referee 21 (written by R20): L23 REPORT 11.20 (P1-P4 at mirror and one-unit-parent Q)

Objects:
- `lines/L23/REPORT.md` 11.20 (M56, 723ff41 / 9899660), read at 343c5c4, with 11.11, 11.18 (Proposition A, Lemma B),
  11.5, 11.7-11.10, 11.12 for context.
- R16's constructions used by 11.20 as proof inputs: κ (docs/referee_17.md sec. 2.1) and φ as an isomorphism G_m -> G
  (referee_17 sec. 1.2).
- `lines/L23/annals_unit_vac.py` and its log.
- Item 2 of the brief (L27 W2.md 10.12) is **not started**: it waits for L27's inL(off) fix and the orchestrator's hash.

Source caveat: arXiv is not reachable from this container (proxy 403), so I did not re-read Annals. Claim 7.5's
wording is taken from L23's paraphrase (REPORT 5.2: "every triple of the 18 tiles {T_i^±, R_i^t} that pairwise share a
portion of boundary, not all T's and not all unit squares, is a touching triple"). Lemma 6.1's hypotheses are taken
from REPORT 11.6 (M23b).

Scripts and logs: `analysis/referee_21/`. Everything was run from a clean copy (`git archive 343c5c4 | tar -x` into a
scratch dir) under `python3 -I`; L23's scripts through `run_iso.py`, which only puts the script's own directory on
sys.path. No L21 script was run.

| script | log | what |
|---|---|---|
| `rerun_identical.txt` | | sha256 of 11 fresh reruns vs the committed logs |
| `r21_unit_vac.py` | `r21_unit_vac.log` | vacuity, recomputed from the figure file without L23 code; 3 mutants of the committed script |
| `r21_p1sym.py` | `r21_p1sym.log` | P1 in both orientations, my own sympy matcher, T5 only on rotation pairs; 5 mutants |
| `r21_kappa_t45.py` | `r21_kappa_t45.log` | κ maps T3/T4/T5 instances to T3/T4/T5 instances (how, exactly); mutant |
| `r21_conj_unit.py` | `r21_conj_unit_600.log`, `..._mutant.log` | R16's `r17_conj.py` with one change: one-unit-parent circles admitted |
| `r21_faces.py 600` | `r21_faces_600.log`, `r21_faces_300_mutM.log` | the 12 faces read off the real tilde tiling at all 840 generic circles; the lattice map M |
| `r21_split.py 600` | `r21_split_600.log` | what Q1, Q2 are at one-unit-parent Q (exhaustiveness of the IH split) |
| `r21_root4.py` | `r21_root4.log` | T3-T5 at the two c0 = 4 roots, every rotation, EDGE sense, my own touching test |

## 0. Bottom line

**11.20: PASS WITH FIX.** The mathematics holds. One case of the induction split is missing (sec. 2.4) and is now
closed by a finite check. One statement about φ is false at the level of lattice offsets and needs its lattice
component (sec. 1.3). The rest are wording fixes.

| claim | verdict |
|---|---|
| Mirror P1/P2 via P1m/P2m | **PASS** (NIT: T5 pair order, sec. 1.1) |
| Mirror P1/P2 via κ | **PASS** |
| κ as stated (referee_17 sec. 2.1) | **PASS** (NIT: the T4 centre swap is unstated, sec. 1.2) |
| P3 via φ, "G_m = φ(G)", "φ an isomorphism G_m -> G" | **PASS WITH FIX**: the isomorphism must carry the lattice map M(a, b) = (b - a, b); with offsets kept, 8 of 12 faces are wrong (sec. 1.3) |
| P4: unique common vertex by IH | **PASS** |
| P4: ρ's distinct, from 6.1-EDGE | **PASS WITH FIX (wording)**: it is a conclusion of 6.1-EDGE + (F2) at Q, not a hypothesis; not circular (sec. 3) |
| P4: P.ints / P.threes paths at mirror and unit Q | **PASS WITH FIX (completeness)**: 11.20 discusses only ρ; the path hypotheses need a citation (sec. 3) |
| Unit Q: P1/P2 curvature-free | **PASS** |
| Unit Q: Claim 7.5's all-unit exception vacuous | **PASS**; script universe checked (sec. 2.2) |
| Unit Q: P3 | **PASS** |
| Unit Q: IH split (generic one-unit / Diamond 11.15 / Ford 11.14+11.16) exhaustive? | **FIX (gap, now closed)**: **no**. Q2 can be the c0 = 4 root (two units and a line), in 72 of 420 circles at c <= 600. Neither 11.14 (4 < c) nor 11.15 (k >= 2) covers it. T3-T5 there are a finite check on two quadruples, done here (sec. 2.4) |
| Dependence on T6 in the vertex sense at Ford q2 >= 2 | **none** (sec. 4) |
| Consequence: canonical (R2) on the 2,576 rows at every generic Q | **PASS** once the c0 = 4 case is named and cited; inputs listed in sec. 6 |

## 1. Mirror Q

### 1.1 P1/P2 via P1m/P2m: **PASS**

- Reruns IDENTICAL: `annals_mirror_sym.py` (P1m 18/18, P1x control 4/18 fail, P2m 6/6), `annals_75sym.py`,
  `annals_76sym.py 600 --mirror --unit` (VAL 9,648 placements, including 2,440 + 2,440 one-unit).
- Independent check, `r21_p1sym.py`. I wrote the 18 placements, the Q1/Q2 vectors and the T4/T5 patterns from the
  formulas only (referee_17 sec. 1.2, REPORT 11.5/11.11), in sympy, without L23's matcher. ANNALS 18/18 and MIRROR
  18/18 (12 T4 + 6 T5). Mutants: no φ relabelling, 14/18; T5 on reversed pairs, 12/18 in both orientations; Q2's
  vector replaced by v21, 14/18.
- **NIT (T5 pair order).** Annals' T5 holds only for (i, j) a rotation pair of the centre quadruple's clockwise
  order. R16 made this FIX for (R) (referee_17 sec. 7.2), and at the c0 = 4 roots the reversed-pair T5 fails 24/24
  (`r21_root4.py`). `annals_75sym.match` accepts any ordered pair Dj != Di. No result changes: all 12 T5 hits (6 per
  orientation) use (Di, Dj) = (C2, C3) of Q1. Q1's stored order is (C4, C2, C3) in both orientations, because the
  successor rule builds q from Q1 as (C1, A1, A2) with A0 = C4. So (C2, C3) is a rotation pair. My matcher enforces
  this and still gets 18/18. Suggest tightening `match` as was done in `annals_79.py`.
- **NIT (what the mirror genealogy changes).** 11.11 says v23 = -i v32 is "the only change". True, but P1m does not
  see it: T4 at all rotations i^s is invariant under v -> i^m v, so Q2's vector is only fixed up to a unit. Mutant
  MUT-v23 (the Annals sign) also gives 18/18. P1m depends on the orientation through Q2's centre (stored slot 3) and
  T5's pair order, not through the sign of v23.

### 1.2 κ (referee_17 sec. 2.1) as a proof input: **PASS**

Checked as stated:
- (S1) VEC inheritance. Rerun IDENTICAL. I checked by hand that the script's child rule
  (b21 - i b32, b32, b13 + i b32) and rotation order are those of `annals_odo.enumerate_quads`. The slot
  correspondence (child of q at slot s <-> child of r at slot SW[s+1]-1) gives the child's stored labels with slots
  2 <-> 3, so VEC is checked in the right labelling.
- Base: VEC on the first generation, a finite set, [cert] in `r17_conj.py` (ALL 1,226/1,226). The c0 = 4 roots are
  self-conjugate with transposition (1 3); the induction starts at their children (c0 = 9 and 12), which ALL covers.
- (S2) Def. 7.1 offsets and (G2) "T_C̄ = κ(T_C) + τ piece for piece". The induction is sound: pieces are placed by
  centroid, κ maps centroids to centroids and unit squares to unit squares, so the per-circle τ's do not matter.
- (S3), (S4): rerun IDENTICAL; the identity R-index mutant is rejected.
- **NIT.** "So T3-T5's neighbour sets map onto each other: the statements are κ-invariant" is true but not immediate.
  κ sends (v_i0 + v_0i)/2 to ε(v'_i'0 - v'_0i')/2. So the κ-image of a T4 instance is a T4 instance only after moving
  the centre to the other T0-translate. A T5 instance (i, j) maps to (j', i'), again a rotation pair of r's order.
  `r21_kappa_t45.py` checks all 24 T3, 12 T4 and 12 T5 instances per ε, exactly. Mutant (no centre swap): 12/12 T4
  images fail. Worth one line in referee_17.
- Cert scope: `r17_conj.py`'s LABEL check excludes unit-parent circles. `r21_conj_unit.py` (R16's script, one line
  changed) admits them: 420 + 420 circles, all 30 (26) labelled tiles map, and the label map is mren^-1 (ε = +1) or
  σ∘mren^-1 (ε = -1) on 210 + 210. Mutant: 420/420 NEITHER.
- Cited, not re-proved: the conjugation symmetry of the packing (Annals sec. lattice-sym), and Def. 7.1 as the
  definition T0 = ∪ T_i^±.

### 1.3 P3 via φ: **PASS WITH FIX**

- 11.11 and 11.20 say "G_m = φ(G)", with φ relabelling slots 2 <-> 3 and the R index t -> (1,0,3,2), signs kept.
  referee_17 sec. 1.2 says "φ maps a mirror circle's own graph G_m onto G".
- **What is true.** On the 18 labelled figure tiles, φ is right: an R name carries its offset through its placement
  formula. On the quotient graph with offsets in the stored basis (v01, v02), the induced map is (φ on orbits,
  M on offsets) with **M(a, b) = (b - a, b)**. That is the map κ induces on L: κ(v_0i) = -ε v'_0i' plus slots 2 <-> 3
  give a v01 + b v02 -> -ε((a - b) v'01 - b v'02), and for ε = -1 the extra σ negates. det M = -1, so (φ, M) is an
  isomorphism of periodic graphs and P.graph (V - E + F = 0, links, the lift's planarity and 3-connectivity) and
  P.periodic transfer. So P3 at mirror Q holds.
- **What is false.** Read with offsets kept (relabel the names in `annals_rho.FACES`' face strings, keep "@(a,b)"),
  8 of the 12 faces are not faces of the mirror tiling. Example: "T1+@0 T1-@(0,1) T3+@(0,1)" becomes
  {T1+@0, T1-@(1,1), T2+@(1,1)}, not {T1+@0, T1-@(0,1), T2+@(0,1)}.
- **Check, `r21_faces.py 600`** (real tilde tiling, T~1+ = T1+ minus Q4^-; all 840 generic circles: 210 per
  orientation x {no unit, one unit}). At the source triple's common vertex I list *all* tilde cells with a square there:
  - always exactly 3 cells (10,080/10,080, so no 4-cell point; (F2) corroborated);
  - the 12 ρ's are distinct on 840/840 circles;
  - the 3 cells are FACES' face (Annals order, 5,040/5,040), and the (φ, M)-image (mirror, 5,040/5,040);
  - "offsets kept" is right on only 1,680 of the 5,040 mirror rows (the 4 faces that M fixes).
  - Mutant: M(a, b) = (a, b - a) gives 1,152 failures at c <= 300.
- Consumers. `annals_rho.py` and `annals_succ.py` use the mirror face strings only as labels: positions come from the
  relabelled source triple. So no committed result is affected. **FIX:** 11.11(a) and 11.20 should define
  G_m = (φ, M)(G), or say that φ acts on the figure's labelled tiles and the offsets follow from the R placements. Any
  consumer that reads "@(a,b)" in a mirror row as an offset (L21's (T7), L27) must apply M. Same FIX for referee_17
  sec. 1.2's sentence.

### 1.4 P4 at mirror Q: **PASS** (unique vertex); distinctness, sec. 3

- The 12 face source triples are φ-images of the Annals ones. 8 are among the 18 P1m triangles and 4 among the 6 P2m
  triples, all T4/T5 instances (log: no T3 hits, so "T4/T5" in 11.20 is accurate). IH T4/T5 at Q1, Q2 gives a touching
  triple with exactly one common vertex. Touching includes that clause (REPORT 5.1), and the Ford table checks
  "unique triple point" (11.14).
- Rerun `annals_rho.py 600 --mirror --unit` IDENTICAL: 10,080/10,080 unique.

## 2. One unit parent

### 2.1 P1/P2 curvature-free: **PASS**

- The identities are linear forms in (v21, v32). In `r21_p1sym.py` no curvature appears anywhere, so the same 18/18 is
  the unit case. The Def. 7.1 placement formula is uniform in Annals (a unit tile is placed by its square's centre).
  VAL `--unit` (2,440 + 2,440) is corroboration.
- Genealogy that 11.20 assumes (C3 a parent of C1 and of C2, C2 a parent of C1): 420/420 at c <= 600
  (`r21_split.py`). In general it is Annals' normalisation (l.1520), which only needs c1 > c2 > c3.

### 2.2 Claim 7.5's exception: **PASS**

- Rerun `annals_unit_vac.py` IDENTICAL. Recomputed from `fig_tile4_adjacency.txt` with no L23 code: 18 tiles,
  39 edges, 22 triangles, 18 with an R tile, 0 all-circle-3.
- **Stronger fact.** No Claim 7.5 triangle lies in a single circle (0 for each of {1}, {2}, {3}). So the exception
  is vacuous whenever at most one of C1, C2, C3 is a unit, whichever it is. With two unit circles it would bite:
  4 triangles each for {1,2}, {1,3} and {2,3}. That is the Diamond case, outside 11.20.
- **Universe.** The 18 "figure triangles containing an R tile" are exactly Claim 7.5's scope: "not all T's" removes
  the 4 T-only triangles. That holds under the figure reading of "drawn adjacently" (G is defined from the figure),
  and per L23's paraphrase. The 12 face orbits are *not* part of Claim 7.5's universe. They are P4's sources: 8 Claim
  7.5 triangles plus 4 Claim 7.6 (P2) triples. Checking them is extra and harmless.
- NIT. "The only unit tiles are the C3 pieces (T3±, R3t)" is true among the 18. In the P2 / FACES universe, Q3± and
  S3± are also unit, and so are Q4/S4 when c4 = 1 (Q1 Diamond, 28/420). With unit set {3, 4} no face source is all
  unit. All 6 P2 triples contain a C2 piece.
- Independent of the table: three unit squares cannot pairwise share an edge (the square-adjacency graph of Z² is
  bipartite). So under any reading of "share a portion of boundary", no all-unit triple is in scope.
- Mutants of the committed script, run unchanged under monkeypatching, all print FAIL / exit 1:
  - M1: circle of R10, R23, T1- set to 3;
  - M2: an extra all-circle-3 triangle T3+, R30, R31 in the figure;
  - M3: a face source replaced by (Q3+, S3-, T3+).

### 2.3 P3 at unit Q: **PASS**

G is defined from the figure, with the same labels. `r21_faces.py` corroborates on the real tiling at the 420
one-unit circles: every face as in FACES (Annals) or its (φ, M)-image (mirror), 3 cells at each ρ, 12 distinct ρ.

### 2.4 The IH split: **not exhaustive as written. FIX (closed here by a finite check)**

`r21_split.py 600`, all 420 one-unit-parent generic Q (both orientations):

| | GEN1 (one unit, no line) | DIAM (two units, k >= 2) | FORD (line, c > 4) | ROOT4 (c = 4: units, units, line) |
|---|---|---|---|---|
| Q1 | 352 | 28 | 40 | 0 |
| Q2 | 100 | 96 | 152 | **72** |

- ROOT4 occurs exactly when c2 = 4, e.g. Q = (28; 9, 4, 1). Then Q2 is the c0 = 4 root (C2; U, U', L).
- 11.20 files this under "Ford (if C4 or C5/C6 is a line)", but 11.14/11.16 are stated for 4 < c = q² (q1 > q2).
  11.15 is stated for k >= 2. So neither base covers it.
- Status in the repo: REPORT 11.17 does not list the roots as a base. referee_17 sec. 9.4 recommends "the c0 = 4
  roots by enumeration". `annals_tiles73.py` checks every c > 1, so c = 4 is [cert] there.
- **Closed here.** `r21_root4.py` checks T3, T4 and T5 at both c0 = 4 quadruples of the period. It checks every
  parent or rotation pair and every rotation s = 0..3 directly (not via T2), in the EDGE sense, with its own
  touching test: 24 + 24 + 24 PASS. Mutant: T5 on reversed pairs fails 24/24. Two explicit quadruples mod
  translation, so this is a proof, not only a cert.
- **Exhaustive for all q** (not only to 600), given c1 > c2 >= 4 and c3 = 1:
  - Q1's parents are C2 (c >= 4), C3 (unit) and C4 (line, unit or c >= 4). So Q1 is FORD (c1 > 4), DIAM (c4 = 1;
    c1 = 2k(k+1) > 4, so k >= 2) or GEN1.
  - Q2's parents are C3 (unit), C5 and C6. With a line, Q2 is ROOT4 (c2 = 4) or FORD (c2 > 4); two lines would force
    c2 = 1. With two units and no line, Q2 is DIAM with k >= 2. Otherwise it is GEN1.
  - In GEN1 the two non-unit parents have different curvatures: parents (x, x, 1) would need x² + 2x to be a perfect
    square (Descartes), which fails for x >= 1.
  - So with ROOT4 added the split is exhaustive. Each GEN1 case has a smaller c0 (c1, c2 < c0), in either
    orientation.
- Same gap elsewhere (not 11.20's text, but its P.threes input): 11.12's (R) needs T5 at the youngest Y of
  C2, C3, C4, which is the c0 = 4 root when c2 = 4 is youngest. Its "Ford/Diamond base" should also name ROOT4.
- **FIX text for 11.20:** add "(iv) Q2 the c0 = 4 root (c2 = 4): T1-T5 by direct check at the two root quadruples
  (`annals_tiles73.py`, c = 4; R21 `r21_root4.py`)", and drop the "C5/C6 a line" reading of Ford for c2 = 4.
- **Addendum (after the orchestrator forwarded R15's referee_15 sec. 13.1(b)).** R15 calls the split exhaustive
  because "a line among [the parents] gives a Ford circle (the Ford base 11.14/11.16, including ... c = 4)". At head
  56f8f37 the Ford base does not include c = 4:
  - 11.14 states q1 > q2 >= 1, so q = 2 (q1 = q2 = 1) is excluded;
  - VAL runs on 4 < c only, and `annals_fordbase.py` skips `q.C[0] <= 4` (l.290);
  - 11.16 FE is stated for 4 < c;
  - L23 itself lists "c0 = 4 and the roots" as a separate finite base (REPORT l.2241, l.2504 at 56f8f37).

  R15's sec. 1.3 c = 4 exhaustion concerns 9.1's (SS), not Lemma 7.3 T1-T5. So the FIX above stands. It is a
  citation gap, and `r21_root4.py` closes it.

## 3. P4: distinctness, and circularity with P.threes

- **Not circular: PASS.** Lemma 6.1's P.threes (REPORT 11.6) asks only for *some* ρ(F) in the triple footprint
  intersection, with EDGE paths between ρ(F) and ρ(F') inside foot(T1) ∩ foot(T2). It does not ask for distinct
  ρ's. R15 said the same (referee_15 sec. 13); I confirm it from the statement.
- **Where distinctness comes from.** ρ(F) = ρ(F') with F != F' (on the lift) would put a vertex in the cells of
  F ∪ F'. Two distinct faces of a simplicial triangulation share at most 2 vertices, so that is >= 4 cells.
  This contradicts (F2), which comes from 6.1-EDGE (2), (4) and P.ints at Q. So the order at level Q is:
  P1-P4 hypotheses, then Claim 7.7, then 6.1-EDGE, then (F2), then distinct ρ's. Only Proposition A at the *parent*
  level uses distinctness.
  - **FIX (wording):** 11.20 lists distinctness under "P4" as if it were a hypothesis. It should say "conclusion
    of 6.1-EDGE + (F2) at Q".
- **Completeness FIX.** 11.20's P4 bullets cover only ρ. P4 as planned (11.3) also contains P.ints and P.threes:
  - For T-faces: the two faces at an edge use the same touching pair, or its P2 sub-pieces (R14, referee_16). This is
    a label-level fact, so it holds verbatim at unit Q and via φ / κ at mirror Q.
  - For the overlap faces: the L+ path needs Claim 7.9 at Q. That is 11.12's (R), proved in all six tangency orders,
    both orientations, at most one unit parent, including the c3 = c4 = 1 tie.
  - Cite these in 11.20 (with the ROOT4 note of sec. 2.4).

## 4. Senses of "meet", and the Ford vertex-sense T6 failure

| step | sense |
|---|---|
| P1/P2 "touching triple" (IH T4/T5) | EDGE: common square edges form a path with >= 2 vertices; plus exactly one common **vertex** |
| P3, G's edges | figure adjacency (shared edge, EDGE reading) |
| P4 ρ(F) | a common **vertex** of the three footprints; P.ints (>= 2 common vertices) and P.threes paths in the EDGE reading |
| distinct ρ / (F2) "no vertex in 4 cells" | **vertex** sense, at generic Q, from 6.1-EDGE (2) (EDGE) and (4) (non-E pairs share no **vertex**) |
| Prop. A, Lemma B (11.18) | **vertex** sense, via 6.1-EDGE (4) and (F2), at generic Q only |

- T6's first clause in the vertex sense fails at Ford circles with q2 >= 2 (4 corner points; referee_17 sec. 12.3).
  **No step of 11.20 uses it.**
  - At Ford Q1/Q2, 11.20 uses only T2, T4, T5 (and through 11.12, T1, T2, T5). The Ford table proves these with the
    unique triple point.
  - (F2), 6.1-EDGE (4), Proposition A and Lemma B are only applied at generic Q. A Ford Q is terminal (EF-4), and the
    Ford tiling's 4-cell corners are never fed into a vertex-sense step.
  - T6 itself is not used at any IH quadruple.

## 5. Reruns and mutants

- Reruns from a clean copy, all **IDENTICAL** to the committed logs (`rerun_identical.txt`): `annals_unit_vac`,
  `annals_mirror_sym`, `annals_75sym`, `annals_77graph`, `annals_t12`, `annals_r2_sym`,
  `annals_76sym 600 --mirror --unit`, `annals_rho 600 --mirror --unit`, `r17_conj_sym`, `r17_conj 600`,
  `r17_conj 600 --mutant`.
- Note: `annals_unit_vac.py` fails under a bare `python3 -I` (ModuleNotFoundError), because -I drops the script's
  directory from sys.path. That is not a defect; `run_iso.py` restores just that directory.
- Mutants, all rejected:

| mutant | result |
|---|---|
| unit_vac M1, M2, M3 | exit 1 |
| p1sym: no φ | 14/18 |
| p1sym: reversed T5 pairs (Annals, mirror) | 12/18, 12/18 |
| p1sym: Q2 vector v21 | 14/18 |
| p1sym: v23 sign | 18/18. Recorded as **not** a valid mutant: T4 is rotation-invariant (sec. 1.1) |
| kappa_t45: no centre swap | 12/12 T4 fail |
| conj_unit: identity R map | 420/420 NEITHER |
| faces: wrong M | 1,152 fail |
| root4: reversed T5 | 24/24 fail |

## 6. What is proved for all q, what is cited, what is certified

- **Proved for all q (checked here):**
  - P1m/P2m and the unit P1/P2 (exact linear identities; T5 on rotation pairs by the successor rule);
  - κ: VEC inheritance (S1), equivariance (S2)-(S4) and T3-T5 invariance, given the finite base;
  - P3 transfer via (φ, M);
  - P4's unique vertex from the IH, and distinctness as a post-6.1 conclusion (not circular);
  - vacuity of Claim 7.5's exception;
  - exhaustiveness of the split with ROOT4 added.
- **Proved by finite computation:**
  - T3-T5 at the two c0 = 4 roots (`r21_root4.py`; also `annals_tiles73.py`);
  - κ's base (VEC on the first generation; `r17_conj.py` ALL).
- **Cited (refereed elsewhere, not re-checked here):**
  - Ford base 11.14 (R16 PASS WITH FIX) and 11.16 (R19 PASS WITH FIX);
  - Diamond base 11.15 (R16 PASS WITH FIX), given 9.7 (R18 PASS WITH FIX);
  - 6.1-EDGE (R14 / R16); (F2) (R16; independent check referee_15 sec. 10);
  - Proposition A, Lemma B and input (a) (R15; `annals_r2_sym` rerun IDENTICAL);
  - Claim 7.9 / (R) (11.12, R16);
  - Annals sec. lattice-sym (the packing is conjugation-symmetric).
- **Certified only (c <= 600), corroboration:**
  - the real mirror and unit layouts (`r21_faces`: 10,080 faces, exactly 3 cells per ρ, 12 distinct ρ on 840 circles);
  - `annals_rho --mirror --unit` (10,080 unique);
  - VAL `--unit` and `--mirror`;
  - κ's LABEL map on 840 circles including one-unit.

## 7. FIX list for L23

1. 11.20 unit paragraph, IH split: add the c0 = 4 root case (c2 = 4), with its finite check (sec. 2.4). Make the same
   note in 11.12's base list for (R).
2. 11.11(a) / 11.20 P3: G_m = (φ, M)(G), M(a, b) = (b - a, b) on (v01, v02). Warn that mirror rows' face strings are
   labels, not offsets (sec. 1.3). Same sentence in referee_17 sec. 1.2 (R16's text; I do not edit it).
3. 11.20 P4: distinctness is a conclusion of 6.1-EDGE + (F2) at Q. Cite P.ints / P.threes (R14's label argument,
   11.12 for the overlap faces) for mirror and unit Q (sec. 3).
4. NITs:
   - `annals_75sym.match`: restrict T5 to rotation pairs;
   - "the only unit tiles are the C3 pieces" holds among the 18 only;
   - "v23 is the only change" is invisible to P1m (sec. 1.1).

---

# Item 2: L27 W2.md 10.11-10.15 (scope extended by the orchestrator; DT2(b) treated as a cited input)

Read at `claude/sleepy-newton-ik980m` head 56f8f37, which contains the inL(off) fix (0cc9301 via f6c19df), 1f61d13
(10.13, 10.14) and e4eae06 (10.15). Clean copy: `git archive 56f8f37`. L27's scripts add `../L23` to sys.path
themselves, so they run directly under `python3 -I`. 10.15 is refereed at head 7e0e903, which has the gated
`dt1_z3.py` (L27 6bd7dc6, merged at 3cfd305).

## 8. Reruns (item 2)

All IDENTICAL to the committed logs at 56f8f37:
- `dgg_chain.py 600`, `dgg_chain.py 1500`;
- `dgg_inv.py 1500`, `dgg_inv.py 1500 --all`;
- `diamond_term.py 1500`;
- `ydeep.py 600`, `ydeep.py 1500`.

`dgg_chain_1500.log` is IDENTICAL to L23's `annals_r2_dggchain_fixed_1500.log` once L23's 3-line provenance header
is removed. Logs are in the scratch dir; the committed ones are the reference.

## 9. 10.11 (Dgg chains, row types): **PASS**

- The fix. The overlap-adjacent test now requires the T1+ offset `off` to be in L_Q (`_inLo`), as in L23's
  `annals_r2.py` after M51. The same test is in `dgg_inv.py` (l.91-94) and `ydeep.py` (l.105-108).
- **Mutant** (only `and _inLo` dropped, `dgg_chain_1500_mut_noinL.log`): 248 overlap-adjacent rows come back,
  128 T5 + 120 odd-s T4, including the retracted example C0 = (265, 385+244i). That is exactly the retracted first
  version. So the L_Q condition is the whole difference, and the corrected count (0 overlap-adjacent, 0 even-s,
  672/672 on T5 / odd-s T4 rows, all Diamond terminals) is what the fixed test reports.
- Note on my item-1 finding (sec. 1.3). The scripts pick the four junction faces as the face strings with every
  member "@0". M fixes (0, 0), so this selection is also right at mirror circles, even though the mirror face
  strings are labels, not offsets.
- Status: [cert to 1500] as labelled.

## 10. 10.12 (invariant, transfer, exit, DT1/DT2 inputs): **PASS WITH FIX**

**Transfer lemma: PASS WITH FIX (justification of N3).**
- The proof says the new members "are cells of Q_j's L-cell complex at x", and uses (F2) to get "one owner per
  square". The new members are F_{j+1}'s *source* triple, e.g. Q2+ ⊆ T1+, not cells. The step is still true, for
  this reason: canonical (R2) makes them a touching triple (P1/P2 + IH at Q_j's smaller quadruples) with x as its
  unique common vertex.
  - Each touching pair's common path contains x, so it has an edge at x. That edge separates a square of one member
    from a square of the other.
  - Three members, four squares around x, every pair separated by an edge at x: this forces all four squares to be
    owned, one member owning two adjacent squares and the others one each.
  - That is N3. The rest of the proof (sq_A avoids the other two old members, hence the two new members nested in
    them) is right.
- Replace "cells ... (F2)" by this touching-triple argument. (F2) is not needed here.

**Base (I_0) and the scope of A: FIX (scope).**
- 10.12 defines A as *the level-1 subtile owning two squares at x*. The scripts pick A among the Diamond *T-members of
  the source triple*. These differ.
- My census, `r21_junction_A.py 1500` (independent; real tiles; all generic C0 with a Diamond parent; all four
  junction faces), finds **752** junctions with a Diamond two-square A, not 656. The extra 96 (DDU 88, DFU 8) have
  **A = T1±**: C1 is the Diamond D_k in DDU/DFU, and T1± is never a member of a junction source (Q/S pieces are).
- So "A_0 = A, A is a member of F_0's source triple" is false for them. They are a strict step at level 0. In 96/96,
  one source member holds both A-squares, and it is a Def. 9.3 piece of A (Q2+/Q3+ for T1+, S-pieces for T1-). So (E1)
  holds and x is not a split tip (10.1).
- In general this is the transfer argument applied to the face -> source passage: source members nest in the face's
  T-pieces. 10.14 step 1 says exactly this, and `ydeep.py` counts these rows ("Y_D = A: E1 96"). Mathematically,
  nothing is missing.
- But 10.12's "(E1) never occurs (0/656 rows, all families)" is an artefact of the selection. Fix: state 10.12 for
  A ∈ {T2±, T3±} (or take A_0 = the source member holding sq_A), and point to 10.14 for A = T1±.

**Exit (E1)/(E2): PASS.**
- (E2) "the terminal is Diamond, not Ford".
  - Members of a Q-instance are T_Q and placements of Q's parents.
  - A circle tangent to a line has that line as a parent, because lines are roots. So a Ford Q's parents other than
    the line are tangent to it, and so is Q.
  - D_m (m >= 2) has parents D_{m-1}, U, U', so it is tangent to no line.
  - The c = 4 root (units and a line) cannot be the terminal either, since D_m (m >= 2) is none of its members.
- In (E2), A_n owns exactly two squares at x, by the two-owner pattern above, which is DT1's hypothesis.

**DT1 and DT2 as used.**
- DT1: sec. 12a (PASS).
- DT2(a): the junction sources are T4 with odd s. This follows from P2/P2m (rerun IDENTICAL, sec. 1.1).
- DT2(b) is cited, per the brief (10.16 / L32).

**Theorem (T7-D via chains): PASS** given (i) canonical (R2) on T5 / odd-s T4 rows (cited; my item 1 makes it
[proved] at every generic Q once the c0 = 4 case is named), (ii) DT1, (iii) DT2(b).
- Wording FIX: the "(F2) [proved by R16, not independently checked]" line is stale. referee_15 sec. 10 is the
  independent check.

## 11. 10.13 (second proof on DDU, DUg, DDg via DT1 + DT2(a)): **PASS WITH FIX (scope)**

- The claim "Q_0 is a Diamond" has a short proof for all q, which 10.13 leaves unwritten.
  - The four junction sources are P2 triples. Each is a T4 instance for Q2 = the quadruple of the Annals-role C2
    (stored slot 3 at mirror circles, P2m). So Q_0 = Q2.
  - In DDU, DUg and DDg, C2 is the Diamond.
    - DDU: (C1, C2, C3) = (D_k, D_{k-1}, U).
    - DUg and DDg: a Diamond cannot be C1. C1's parents C2, C3 would lie in {D_{k-1}, U, U'}, contradicting a
      generic parent. So C1 = g and C2 = D.
  - Hence Q_0 is a Diamond and the first instance is terminal.
- **FIX 1.** "In DDU and DDg, C3 is Diamond as well" is wrong for DDU: there C3 = U and C1 = D_k.
- **FIX 2 (scope).** "A is a member of it" holds only for A ∈ {T2±, T3±}. In DDU, A = T1± occurs in 88 rows
  (sec. 10). It is not a member, so the second proof does not cover it. Those rows are covered by 10.14 (level-0
  E1) and by 10.2's z3 proof, which ranges over every Diamond subtile, T1± included. With A = T2±/T3± the
  conclusion (T4, s odd, so DT1 gives a pole) is right.

## 12. 10.14 (Y_D at every depth): **PASS**, given the cited inputs

Step by step:
- 1 (the chain walks down the tower): transfer lemma, with the N3 justification of sec. 10. The face -> source
  passage is a step of the same kind.
- 2 (above Y_D the tower is generic).
  - A Ford tile's Def. 9.3 pieces are the tiles of its parents: a line point, and circles tangent to that line,
    which are Ford, unit or the c = 4 block.
  - By induction, no Diamond lies below a Ford piece. The c = 4 block's pieces are units.
  - Pieces above Y_D are not Diamond (by the choice of Y_D), not Ford (else nothing Diamond below), and not unit
    (they own two squares). So they are generic.
- 3 (no terminal while A_j is generic): members of Ford/Diamond/root instances are never generic. Termination: c
  strictly decreases along the chain.
- 4 (exit at Y_D): as (E1)/(E2) in sec. 10.
- 5 (terminal parity): DT2(b) extended, cited (10.16; L32 is proving it).
- Data: rerun IDENTICAL. It agrees with my census: "Y_D = A" 752 = my 752, and "E1 96" = my 96 T1± rows.

## 12a. 10.15 (DT1 for all k, `dt1_z3.py` with gates, at 7e0e903): **PASS**

The gated version is 6bd7dc6, merged at 3cfd305. The 10.15 text is unchanged since e4eae06; only the script changed.

**Rerun and mutant.**
- `dt1_z3.py 1500` rerun (clean archive 7e0e903): IDENTICAL to the committed (regenerated) log. 72/72 keys AFF, SHAPE
  5,400/5,400, Z1 48 + 24, Z2 48 tip identities plus 48 non-tip UNSATs, DT1 rule 48/48. All gates SAT: 216 + 48 +
  48 + 48.
- `--mutant` (Diamond radius m -> m+1 inside z3): RESULT FAIL, through Z1 on all 48 touching keys.

**Is every UNSAT non-vacuous?**
- **Z1 on touching keys (two UNSATs).** Gated by "p(k) is a common vertex" (SAT) and "some common vertex" (SAT).
  Adequate.
- **Z1 on the 24 non-touching keys.** L27's only gate is "each member has a vertex", which is weak. My copy
  `r21_dt1_gates.py` (gates added, nothing else changed) adds G1:
  - pairs (T0, Y) and (T0, Z) share a vertex for some k: SAT 24/24;
  - pair (Y, Z): UNSAT 24/24.
  So the triple's "no common vertex" has a concrete cause (the two parent placements of a reversed pair never meet),
  and the encoding is live.
  - NIT: add G1 to dt1_z3.
- **Z2 non-tip (48 UNSATs).** Gated by "M owns a square at p" (SAT). My G2, "M owns exactly two squares at some free
  vertex", is SAT 48/48, so the cnt == 2 encoding is live.
- **Mutant teeth.** L27's mutant exercises only Z1-touching. The non-touching and non-tip UNSATs survive both m+1
  and my m+2 (`r21_dt1_gates_1500_mutant2.log`), because enlarging the Diamonds does not make them meet a reversed
  placement or put p at their tip. So for those two UNSAT families the gates, not the mutants, carry the
  non-vacuity argument.

**Independent check on the real tiles**, `r21_dt1_real.py 1500`. It uses no z3 model. Every Diamond Q, k = 2
included, both chains, s = 0..3, all T4 and all ordered-pair T5; my own EDGE touching test.
- T4 touching 600/600. T5 touching on the **rotation pairs** 600/600 and on the **reversed pairs** 0/600. So
  dt1_z3's 24 non-touching keys are exactly the reversed pairs, which are not Lemma 7.3 instances. DT1's "every T4/T5
  instance" therefore means the 48 touching keys.
- DT1 classified from the Diamond member's own Def. 9.3 pieces: split = the two squares lie in two different unit
  pieces; pole = both in one piece, at a tip. 1,176/1,176 follow "pole iff T4 s odd or T5 s even" (k = 2: 24;
  k >= 3: 1,152). This matches diamond_term's 1,176 and covers the k = 2 finite case that 10.15 delegates.

**Footing (checked as argued).**
- Positions. The model's affine forms are fitted from data, so their validity for all k rests on AFF (L23 10.12,
  refereed). An affine function is fixed by two values, and the script verifies the fit at every k in range.
  Radii k, k-1, 0.
- Parity. D_Q's parity is constant for all k: it is affine with integer coefficients and constant at consecutive k
  in range, so its slope is even.
- SHAPE: cited (9.7 / 10.12), and checked 5,400/5,400.
- SPLIT: cited (L24 10.4), and checked in range. The pole/split verdict compares the tip axis (an identity of
  affine forms) with the split axis, so it holds for all k given SPLIT.
- Z1 proves the unique common vertex, not EDGE-touching. That the terminal instance is a touching triple comes from
  11.15, as 10.12 says.

**Verdict: PASS.** DT1 is [proved for all k >= 3 given AFF, SHAPE, SPLIT], and the k = 2 case is a finite check (two
c = 12 quadruples mod the period; diamond_term and r21_dt1_real). NIT: add G1.

## 12b. Changes at head 7e0e903 (L27 6bd7dc6) to 10.12-10.13, and the M question

- **10.13 rewritten by L27.**
  - The genealogy step now matches my sec. 11 argument, with DDU = (Y_0, M_0, O_0) = (D_k, D_{k-1}, U). FIX 1 is
    applied.
  - A = T1± is now treated as "[proved given DT1 + N3 (cert)]". **Upgrade:** N3 at level 0 is proved, not only
    [cert]. The level-0 source is a P2 triple: touching by IH T4 at the Diamond Q2 (11.15), with x its unique common
    vertex (P4). By the touching-triple argument of sec. 10, the four squares at x have one owner each. Applied to
    T1± ⊇ P, both A-squares lie in P.
- **10.12** still says "(E1) never occurs (0 / 656 rows, all families)" and (l.619) "10.1 is needed only for (E1),
  which never occurs". The sec. 10 scope FIX stands: (E1) occurs in the 96 A = T1± rows at level 0.
- **Mirror offsets (orchestrator's question).** No step of 10.11-10.15 reads a mirror face's "@(a,b)" as an offset.
  - The scripts use face strings only (a) to select the four junction faces by "@0", which M fixes, and (b) as
    labels in FACE PATH output.
  - `dgg_inv.py` l.65 and `ydeep.py` l.80 parse "@" only inside a dead `if False` branch.
  - Chain steps take positions from the relabelled source triples and the matcher's ρ, as in `annals_succ`.
  - DT2(b)'s face table (`dt2b_sym.py` T5_FACES, 10.16) is in Annals labels. It is out of my scope (R21), but any
    mirror use of it must read labels, not offsets.

## 12c. 10.17 (L27's mirror-offset consumer check, 4015a40, at head a994d09): **PASS**

- `mirror_face_check.py 1500` rerun (clean archive a994d09): IDENTICAL.
  - Annals order: 6,152/6,152 filtered faces have ρ at a T0 junction, and each circle has exactly 4 junctions, each
    hit once (1,538/1,538).
  - Mirror order: the same counts.
- Mutant: filter weakened to "the first face tile is at @0" (`mirror_face_check_600_mutant.log`). RESULT FAIL, with
  3,360 filtered faces off-junction per orientation at c <= 600.
- The argument is right. M is injective and fixes (0,0), so the all-@0 faces are the same set under either reading.
  This agrees with my sec. 12b inspection and with `r21_faces.py`: the real mirror faces are the (φ, M)-images.
- L27's remark on 10.16 is also right: the two T5 faces are fixed by (φ, M). (T1+, T2+@(1,1), T3+@(0,1)) goes to
  (T1+, T3+@(0,1), T2+@(1,1)), the same face; the minus face likewise. So DT2(b)'s labels survive at mirror Q. That
  is consistent with r21_faces, where face = (φ, M)-image 5,040/5,040.
- Withdrawing the "labels kept" citation in favour of L32 is a choice for L27 and R21. It is outside my scope.

---

# Item 3 (optional): L32's closure corollary (lines/L32/NOTES.md sec. 1, at ef38f6e)

The claim: "The six faces are closed under succession. So the chain from any of the four level-1 junction faces is
junction -> (T5 face)^r -> terminal; every non-terminal step is a T5 or odd-s T4 row; even-s T4 never occurs; the
terminal instance is the junction's own T4 (s odd) or a T5 instance with s even."

DT2(b) itself, i.e. (S)(i) composed with (L), is R21's and is not redone here. I checked the corollary, and the parts
of (S)/(L)/(C) it uses beyond DT2(b).

## 13. Verdict: **PASS**

**The composition.** Given DT2(b) for all six faces (T-only± -> T5±, overlap(T2±) -> T5∓, T5± -> T5±), induction on
the step count shows that a chain starting at a junction face only ever visits the six faces. The row type of a step
is the instance type of the current face's source triple, which is (L)'s table. Junction faces are T4 with s odd and
T5 faces are T5 with s even, so no step is even-s T4. The last instance, at a non-generic Q, is again a source
instance of one of the six faces, so it is T4 odd (r = 0) or T5 even (r >= 1). Correct.

**What the composition silently needs, checked.**
- **Each source triple has exactly one reading.** Otherwise "the" instance, and its s, would be ambiguous.
  - L32 enumerates readings for centres Q1 and Q2 only. That is exhaustive. A T5 reading needs three distinct
    circles with the centre's parents among them: only C1 (parents C4, C2, C3) qualifies, since C2, C3 are not
    parents of C1's children. A T4 reading needs two members of the centre's circle: C2 (stored 3 at mirror q) with
    parent C3 (stored 2).
  - Independent re-derivation, `r21_L32_readings.py`: my own sympy pieces, including Q/S from the inverse successor
    step. Every ordering, both centres, every parent, s = 0..3, and T5 on both pair orders. All 12 (face,
    orientation) cases give **exactly one** instance reading, with L32's centre tile and s, and no reversed-pair
    match.
  - **Mutant:** the mirror Q2 vector off by a factor i (v(2,3) = v32 instead of -i v32) flips s's parity on all 4
    mirror junction faces (MISMATCH 4/12). So s's parity, the quantity DT1 reads, depends on Lemma 5.1(c)'s
    genealogy, not only on the vector up to a unit.
  - This sharpens my item-1 NIT (sec. 1.1): the *existence* of P1m matches is insensitive to v23, but the *parity*
    of s is not. L32's VAL pins it to the real vectors: s from L23's per-row `annals_succ.instance` equals (L)'s s on
    all 2,576 matched rows.
- **(C) s is label-free.**
  - The q -> Q frame change is a pure translation (11.7 M32), and s is defined from Lemma 5.1's vector of the ordered
    pair (P, Q). So (L)'s s, computed in q's basis, is Q's s.
  - Q's own slot order drops out, because (S)(i) does not depend on the slot i or on Q's orientation. Correct.
- **Termination and the terminal set.**
  - Each step strictly lowers c0.
  - A centre quadruple Q is generic (no line, at most one unit parent) or terminal: Ford, Diamond (k >= 2), or the
    c0 = 4 root (units and a line).
  - Generic Q is always in Annals or mirror order: P2 and P3 are a tangent parent/child pair with neither a unit nor
    a line, so the child's curvature is strictly larger (Annals l.840).
  - So (L) and (S) apply at every non-terminal step. L32 sec. 4 treats ROOT4 as terminal, consistent with my
    sec. 2.4.
- **Mirror labels.** The T5 faces are fixed by (φ, M) (sec. 12c, r21_faces), so "T5±" names the same face in G and
  G_m. L32's (S) uses M on L-coordinates explicitly, consistent with my FIX of sec. 1.3.
- **Inputs (cited):**
  - canonical (R2) on T5 / odd-s T4 rows: Proposition A local form + input (a) + Lemma B + 6.1-EDGE + (F2), and P4
    distinctness at mirror/unit Q. This is L23 11.18 / 11.20, with my ROOT4 FIX;
  - DT2(b) itself (R21).

**Reruns** (clean archive ef38f6e, `python3 -I`), all IDENTICAL to the committed logs:
- `dt2b_sym.py` (73/73);
- `dt2b_mut.py` (8/8 caught);
- `dt2b_val.py log`;
- `dt2b_val.py rows 600`: 2,576 rows predicted, 3,400 even-s rows outside (S), all T5 readings on rotation pairs;
- `dt2b_val.py chains 1500`: 12,304 chains, every one of the corollary's shape.

**Status.** The corollary is [proved for every generic circle] given DT2(b) (R21) and the cited (R2) inputs. W2
10.11/10.14's "[cert] no even-s T4 rows" is thereby upgraded. No FIX.

---

# Item 4: L21 JC.md 2.47, Lemma C' (σ-tilde complex; a133e63, read at ea8669b)

## 14. Verdict: **PASS**, the caveat **PASS WITH FIX (scope)**, one NIT on `r2_bridge.py`

**The construction K_σ = σ(K): PASS.**
- Lemma 9.5 (cited) gives σ(T_Q) = T_Q and σ(T_i^+) = T_i^-. So σ maps Q4^- = T1+ ∩ T1- to itself, and σ(c + λ) =
  σ(c) - λ with -L = L. K_σ has cells T1+, T1- \ Q4^-, T2±, T3±, translated by L.
- A simpler way to see it: **K_σ is K with each Q4^- + λ moved from the cell T1^- + λ to the cell T1^+ + λ.** It is
  a partition at once. (F2), disc cells and the 6.1-EDGE conclusions (with dual graph σ(G(Q))) transfer through the
  isometry σ: cent T_Q ∈ ½Z², so σ preserves the grid. T_Q is a union of K_σ-cells at λ = 0.

**Lemma C' proof: PASS.**
- Input (a) makes Z = T_j^σ' + μ a full piece with μ ∈ L. In the (1, +) case it is a K_σ-cell; otherwise a K-cell.
- The count argument of Lemma C then runs verbatim in the chosen complex: >= 3 distinct cells at x, (F2), and H4
  (still needed, as stated).
- H_Z is no longer used.

**The caveat (checked hardest).**
- (a) **What is complex-independent.** The two-square member's cell at x in K or K_σ owns exactly that member's
  squares at x and lies in one full Def. 9.3 piece of W, or is Z itself. So U (the hierarchy piece owning both
  squares), x read in U's frame, and the two squares are the same objects whichever complex is used.
  - 2.35's base position and (R1-base) are statements about these alone: Ω(C), 𝒜(C), J(C) in C's frame.
  - **So the σ-reading suffices for them: PASS.**
- (b) **What is not.** "x is a face vertex of G(Q)" is not proved on K_σ rows without H_Z.
  - By K's own (F2), Z's squares at x cannot be split between Q4^- + μ and the tilde part. Nor can W's. That would
    put 4 K-cells at x; note μ ≠ 0, since Z is not inside W.
  - So if H_Z fails, *all* of Z's squares at x lie in Q4^- + μ, whose K-cell T1^- + μ is not inside Z. Then either
    x is a K-face vertex whose Z-side cell is not nested in Z, or T1^- + μ also owns the third member's square and x
    is not a K triple point at all.
  - Hence anything that needs x = ρ_Q(f) + λ for a face f of **G(Q)**, or annals_succ's K-labelled match, still
    needs H_Z or another argument. In JC that is 2.34's (R2) successor, which 2.46/2.47 already keep at [cert].
  - Also, σ-faces carry σ-labels (T_i^± <-> T_i^∓, offsets negated), so G(Q)'s face table does not apply to them
    directly. This is the same kind of point as (φ, M) for mirror circles.
- **FIX (scope):** 2.47's Consequence bullet "x a vertex of a face of Q's triangulation (or of its σ-image)" should
  say that only (U, x_U, squares) is passed on. No proof of the (Ω) closure or of (R2) may use G(Q)'s face labels on
  K_σ rows unless H_Z is supplied. With that, L21's belief ("the σ-reading suffices") is right for (R1)/(R1-base).

**Data.**
- `r2_bridge.py 600` (no --log), clean archive ea8669b: IDENTICAL; H_Z holds on every row.
- **NIT:** its H_Z classifier matches Z to a piece by *shape* only, with no μ ∈ L_Q test, which is L23's M51
  pitfall: T_i^+ and T_i^- have the same shape, so it always reports "+". With the L_Q test added
  (`r21_r2_bridge_inL.py`, one change, log `r21_r2_bridge_inL_600.log`):
  - the genuine full-T1+ (K_σ-case) placements are **308** rows at 600, not 616;
  - the T2/T3 placements split evenly between ±;
  - H_Z still holds on all 308.

  So the corroboration stands, but the per-label counts in the log are inflated. Add the test.

---

# Item 5: L23 REPORT 11.22-11.24 (M59 b71a3e1, M61 c48201c, M62 0cb6f93; read at 247918a)

11.21's tile part (R21) and L27's SINST (R22) are cited, not refereed here.

## 15. Verdicts

**Reruns** (clean archive 247918a, `python3 -I` via run_iso), all IDENTICAL to the committed logs:
- `annals_ef4_slope.py 600`;
- `annals_ef4_slope2.py 1500`, and its two mutants `--mut` and `--mutA` at 600, both FAIL as designed;
- `annals_ef4_sym.py`;
- `annals_ef4_c4z.py 600`;
- `annals_ef4_sid.py 1500`.

**11.22 (the level-q figure carries no slopes): PASS.**
- R tiles are T_i^± + w with w ∈ L = iΛ_q. At level 1 only T_i^± + Λ_q carries circle C_i's hierarchy, so a
  right-lattice translate is not a hierarchy piece and has no hierarchy slope. The 10,080/10,080 "none a
  Λ_q-translate" is the cert; the reason is structural.
- The (S-inst)/(S-trace) statements are precise, including the (-i)^s correction (a(C,P) = -i a(P,C)).

**11.23 ((S-inst), LAT, SLOPE with figure slopes, [cert to 1500]): PASS as [cert].**
- The two mutants give teeth exactly where 11.23 says:
  - a_0k = +i a_k0 breaks (S-inst) and T5 SLOPE, but not T4 SLOPE (correctly disclosed);
  - A_C + off-diagonal 1 breaks SLOPE everywhere, T4 included.

**11.24 ((S-id)): PASS, with two wording FIXes.**
- TWIN: matches annals_odo's rules (v/a pairs under Lemma 5.1 (b), (c), the successor rule and Def. 9.3). PASS.
- LINE: sympy on the four FE classes, plus the c <= 4 base. Rerun PASS.
- PAIR: Annals' definition plus Lemma 5.1(c), [cert] 1,648 v and a. PASS as labelled.
- EDIR: the check sits in `annals_ef4_sym.py` (6) and `annals_ef4_c4z.py`, not in `annals_ef4_sid.py` as its
  docstring suggests.
  - Δcent = r e by the partner definition.
  - r is the piece's side, i.e. q_C as a form.
  - e is a discrete datum, constant per cell. The sign-constancy method of 11.14 evaluates it at one integer point
    per cell, which is valid.
  - So Δcent = ±q_C·(axis) is an identity of forms on each cell, not a sampled value. PASS.
- **INDEP, checked hardest.**
  - The algebra is right. v21 and v32 are R-linear in (q1, q2), so c1 v21 + c2 v32 ≡ 0 iff (c1, c2) is in the
    kernel of the 2x2 coefficient matrix. det = ±i in all 12 cases (rerun), so they are C-independent.
  - **The risk is the domain, not the algebra.** Several ratio cells are rays (r = 3/2, 2, 3, 4, 5 in 11.21 (a); 10
    breakpoint rays at c4 = 0). On a ray two different combinations can agree: `r21_indep_ray.py` shows
    v21 = -(i r + 1) v32 on every ray r = 3/2..5, while the formal combinations differ.
  - So "an identity valid on the cone holds coefficientwise" applies only if each identity used also holds on an
    open cell. It does here:
    - Δcent's and v(L, C)'s formal combinations are fixed by the labels (piece, partner, PAIR slot);
    - the per-combination outcome is the same on every cell, ray cells included (`annals_ef4_sym.log`: "union over
      cells" is a single entry for every combination; `annals_ef4_c4z_600.log`: "cells agree: True" in all 12
      cases);
    - so every identity used holds on a 2-dimensional open cell, and INDEP applies.
  - **FIX 1:** state this step in 11.24. At present INDEP's premise ("valid on the cone") is asserted, not derived,
    and on a ray cell alone it would be false.
  - **FIX 2 (NIT):** Def. 9.3 offsets carry halves, so the combinations are over Q(i), not Z[i]. INDEP is over C,
    so nothing breaks.
- Conclusion step. Twin of PAIR's -i v_CL is +i a_CL, matching PAIR's twin cert, and the sign ± is carried by
  conj(±1) = ±1. This avoids 11.23's worry that A_C is not i-equivariant: the combination is literally the pair
  vector. PASS, given Lemma 5.2 [cited, cert L101] and (S-inst) (SINST, R22).
- c4 = 0 centre.
  - The T1± child's partner is "none modelled". That is by design: (EF-4) at the centre needs at least one partner
    per split, and the T2± side supplies it.
  - SLOPE there with no hypothesis is right: all pieces are T0's own Def. 9.3 pieces, so they are twins by
    construction. VAL 216/216.
- ROOT4 is now 11.21 (d) (M63), taking up my item-1 FIX: finite, LAT/SLOPE 24/24 given (S-inst).

**Status claim checked.**
- LAT [proved] at Ford Q, Diamond Q, ROOT4 and the c4 = 0 centre. Diamond and ROOT4 are finite with unit C,
  Λ = Z²; Ford uses EDIR + LINE + PAIR.
- SLOPE [proved] at the c4 = 0 centre with no hypothesis, and [proved given (S-inst)] at the other three.

Both agree with my reading, with FIX 1 added.
