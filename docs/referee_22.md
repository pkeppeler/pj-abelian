# Referee 22 (session R21): DT2(b) (L27 W2 10.16) and the (EF-4) tile part (L23 REPORT 11.21)

Brief: docs/lines.md, section R21. Scripts and logs: analysis/referee_22/.
Item 1 was read and judged before anything under lines/L32/ was opened.

## 1. L27 W2.md 10.16: DT2(b) as an identity table (commit 1f4e50b)

### 1.0 Verdict

| claim | verdict |
|---|---|
| C1. The face search is exhaustive (12 faces, all bijections, all "=" / "sub" choices) | PASS |
| C2. Every positive check is an identity of linear forms, with an exact lattice test | PASS |
| C3. "This face matches" implies "this face is the successor" | PASS WITH FIX (the stated reason is not sufficient; a sufficient one is below) |
| C4. The needed instance types are exactly those the chain uses | PASS WITH FIX (one wrong citation; harmless) |
| C5. The sign automaton (same sign / opposite sign) | PASS, but not gated by `dt2b_sym.py`; gated by my script |
| C6. Mirror Q | PASS. Cited in 10.16; I now prove it directly by the same identity search (1.6) |
| C7. One-unit-parent Q | PASS WITH FIX (cite 11.20, not 11.11(b)) |
| Rerun from clean copy | log byte-identical |

**What is then proved for all q.** DT2(b) (the label automaton of 10.14: T-only face to T5 face of the same sign,
overlap face to T5 face of the opposite sign, T5 face to itself) holds at every generic Q, Annals or mirror order,
at most one unit parent, given:
- P1/P2 (sources of junction faces are T4 with s odd, sources of T5 faces are T5 with s even on a cyclic pair; L23
  11.5, 11.11, 11.20);
- P4 (each face's rho is the unique common vertex of its source triple, and the rho's are distinct mod L_Q; 11.7,
  11.20);
- Lemma 7.3 T4/T5 at Q (the instance X, Y, Z has a unique common vertex): induction hypothesis;
- the placement forms of `annals_96sym.py` (Lemma 5.1), and for mirror Q the fact that those forms do not involve
  v23 (`annals_mirror_sym.py` docstring, VAL in `annals_76sym --mirror`).

Nothing in DT2(b) is [cert] any more. What stays cited, not re-derived here: P1/P2/P4 at mirror and unit-parent Q
(11.20, which R20 is refereeing), canonical (R2) for the chain steps themselves (11.18, R15), and the IH.

### 1.1 Rerun (clean copy)
`git archive HEAD | tar -x` into a scratch directory, then `python3 dt2b_sym.py` in `lines/L27`: exit 0, output
byte-identical to `lines/L27/dt2b_sym.log` (49 lines, RESULT PASS).

### 1.2 C1: exhaustiveness [PASS]
- `annals_rho.FACES` has 12 entries. They are the 12 faces of G listed in `annals_77graph.log` lines 7-18 (same
  labels, same sources), and P3 gives F = 12 (V = 6, E = 18, torus). So the face list is complete.
- For each face, the script tries all 3! bijections of source members to (X, Y, Z), and for each member every "="
  option and every "sub" option (Def. 9.3 pieces of a T_Q copy: T_i^+-; of a C1 tile: the six Q1 pieces), then
  demands one common lambda.
- All 36 instance types are enumerated: T4 (s, i) for s = 0..3, i = 1..3, and T5 (s, i, j) for all ordered i != j.
- The "sub" relation is narrower than "contained in" (no pieces of C2/C3 tiles, no depth 2). That makes "no match"
  lines uninformative, but no "no match" line is used in the argument. Only existence of a match matters (C3).

### 1.3 C2: identities, not spot checks [PASS]
- Vectors are pairs of Gaussian rationals (Fractions) in the basis (v21, v32). Equality of lambdas is exact tuple
  equality. A match therefore holds as an identity for every (v21, v32), hence at every generic Q.
- The lattice test solves lambda = A v01 + B v02 over Q(i) and demands A, B real integers. This is sufficient for
  lambda in L_Q = span(v01, v02) (11.7: v03 = -v01 - v02), for every Q.
- Independent re-derivation: `analysis/referee_22/r22_dt2b_indep.py` (log `r22_dt2b_indep.log`). It does not import
  L27's script. It solves the lattice coordinates by a real 4x4 exact elimination instead of Cramer, and re-checks
  each of the three identities member + lambda = target (or target piece) after the match. Its Annals table equals
  L27's on all 36 types (same faces, same patterns, same (A, B)).

### 1.4 C3: from "matches" to "is the successor" [PASS WITH FIX]
10.16 says: "By Proposition A the successor face is unique, so the match is the successor face." Uniqueness of the
successor does not by itself identify a nesting match with it: Proposition A selects f by its vertex
(x = rho(f) + lambda), and the search never computes rho(f). The missing step, which closes it:
1. Let f's source triple, translated by lambda, nest one to one in X, Y, Z. rho(f) is a common vertex of that source
   triple (P4). A vertex of a square of a sub-tile is a vertex of a square of the tile containing it. So
   rho(f) + lambda is a common vertex of X, Y and Z.
2. X, Y, Z is a T4/T5 instance of Q, hence a touching triple with exactly one common vertex x (Lemma 7.3 T4/T5 at Q,
   induction hypothesis; REPORT 5.1 for the meaning of "touching"). So rho(f) + lambda = x.
3. The rho's are distinct mod L_Q (P4, 11.7/11.20). So f is the face Proposition A attaches to x.

Inputs added by this step: P4 for f's source triple and T4/T5 at Q. Both are already inputs of canonical (R2), so the
footing does not change. **FIX:** replace the sentence by steps 1-3.

### 1.5 C4: the needed instance types [PASS WITH FIX]
- The chain uses: the source of a junction face (T4, s odd, by P2: T-only + gives s = 3, T-only - gives s = 1,
  overlap + gives s = 1, overlap - gives s = 3; confirmed in `annals_succ_unit_600.log`), and the source of a T5
  face (T5, s = 0 or 2, on the pair (C2, C3) of Q1, by P1).
- Slot labels. The table is indexed by slots of the instance's own quadruple. For Q1 = (C1; C4, C2, C3) with the
  `annals_76sym` vectors, u21 + u32 + u13 = v21 + v32 + v13 = 0, so the labelling (C4, C2, C3) carries the same cyclic
  orientation as Lemma 5.1(a). Renormalising to Q1's own Annals or mirror labels is then a cyclic shift, which maps
  cyclic pairs to cyclic pairs. So the T5 sources are cyclic pairs (i, i+1) in Q1's own labels, as the script's
  `need` filter assumes. s is intrinsic (it multiplies v_i0), so "T4, s odd" is label-free.
- **FIX (citation):** 10.16 says the reversed pairs (j = i - 1) "are not touching triples by dt1_z3 (Z1)". dt1_z3 is
  a Diamond-only check and says nothing at generic Q. The claim is not needed: P1/P2 fix which pairs occur (above).
  Delete it or cite P1 instead.
- Nit: "even-s T4 successors nest into C2/C3 tiles" is unsupported. In `annals_succ_unit_600.log` the even-s rows
  nest into the centre tile and into C1-tile pieces (for example `R10->R10sub T1-->T1-sub T2+->T2+=`). The search
  just does not see them (Y = T_Q + w with w not in L). The remark is not used; drop it or mark it as a guess.

### 1.6 C5, C6: signs and mirror Q [PASS]
- **Signs.** `dt2b_sym.py` only gates "unique match and it is one of the two T5 faces". The sign table in 10.16
  (s = 3 and T5 s = 0 go to the plus face, s = 1 and T5 s = 2 to the minus face) is in the log but not tested. My
  script tests it: 0 mismatches. The sign is not needed for the pole conclusion (any T5 face's source is T5 with s
  even), only for the "same / opposite sign" wording.
- **Mirror Q, proved directly.** In stored (intrinsically oriented) labels the mirror genealogy changes only
  v23 = -i v32 (`annals_mirror_sym.py`). The placements pl, the v_i0 and the instance forms do not involve v23, so
  they are the same linear forms. Face sources are renamed by `annals_succ.mren`. Running the same search with the
  renamed sources (faces with Q/S members left out, since their Q1 offsets under the mirror genealogy are not
  re-derived here; leaving faces out can only lose matches): all 12 needed types match the T5 face of the same
  sign as in Annals order. The mirror table differs from the Annals one only on odd-s T5 rows, which are not used.
  This replaces the citation of the kappa transfer for DT2(b) by a direct identity check.
- Agreement with data: `annals_succ_unit_600.log`, aggregated by (face, kind, parity of s, successor, mirror flag):
  T-only to T5 same sign, overlap to T5 opposite sign, T5 to itself, 146 + 146 / 352 + 352 rows per entry in each
  orientation of the successor quadruple, no exception.

### 1.7 C7: one unit parent [PASS WITH FIX]
The identities are linear forms with no curvature, so they hold verbatim with C3 a unit (T3+-, R3t unit squares).
The step in 1.4 needs P4 and T4/T5 at such Q: 11.20 "one unit parent" (proved there; R20 refereeing). **FIX:** cite
11.20, not 11.11(b) (11.11's heading still reads "[cert to 600]" for one unit parent).

### 1.8 Mutations (`r22_dt2b_mutate.sh`, log `r22_dt2b_mutate.log`; clean archive, bytecode cache off)

| mutation | dt2b_sym | R22 indep |
|---|---|---|
| baseline | PASS | PASS |
| M1: T4 Z at i^s (v - iv)/2 | **PASS** | PASS (unmutated) / FAIL when applied to it (12 sign mismatches) |
| M2: rotation by -i | **PASS** | FAIL when applied to it (12 sign mismatches) |
| M3: T5+ face source R31 -> R30 (annals_rho) | FAIL | FAIL |
| M4: lattice test demands even A, B | FAIL | FAIL when applied to it |
| M5: T5 Y at i^s (v - iv)/2 | FAIL | (not applied) |
| M6: R31 placement + v01 (annals_96sym) | FAIL | FAIL (Annals); mirror unaffected, R31 is not a mirror source |
| M7: Lemma 5.1(b) sign flipped | FAIL | FAIL |
| M8: v23 = -i v32 (mirror genealogy) | PASS, as it should | PASS, as it should |

M1 and M2 survive `dt2b_sym.py` for a real reason, not a bug in it: M1 is T4 (s+2) translated by i^s v_i0 (an L_Q
vector for odd s, as i v_i0 = v_0i) with X and Y swapped, and M2 is s -> -s. Both preserve the parity of s and swap the sign, and the gate
only checks parity. This confirms 1.6: the sign wording of 10.16 rests on my script, not on L27's gate. (A first pass
of the mutation runs reused stale bytecode and reported a false baseline FAIL; the committed script disables the
cache.)

### 1.9 Remaining remarks
- The 10.16 status paragraph ("No [cert] input remains on my side") is right for DT2(b) once 1.4 is written in.
- The chain argument still needs canonical (R2) at each non-terminal step and Lemma 7.3 at every smaller quadruple;
  those are cited, unchanged by this item.

## 2. L23 REPORT 11.21 (M58, 37c7f3d): the (EF-4) tile part

### 2.0 Verdict

| claim | verdict |
|---|---|
| (a) Ford Q, for all q (`annals_ef4_sym.py`) | **PASS WITH FIX**: proved for every Ford Q with r = q1/q2 > 1. The c = 4 Ford centre (q1 = q2 = 1, r = 1) is a real terminal centre that no cell covers: 288 of the 1,912 Ford-centre same-sign faces at c <= 600. I close it with a finite exact check (2.4). |
| (a) cells cover r > 1, each cell non-empty | PASS (2.2) |
| (a) "outcome constant on every cell" | PASS: proved by the form argument, not sampled (2.3) |
| (a) the 88 skips | PASS: non-touching triples, never a face source (2.5) |
| (b) the two c = 12 Diamonds (`annals_ef4_diam.py 1500`) | PASS WITH FIX: the by-hand argument needs one more sentence (2.6) |
| (b) the 24 + 24 skips | PASS (2.5) |
| (c) the c4 = 0 centre (`annals_ef4_c4z.py 600`) | PASS (2.7) |
| Inputs used only as stated | PASS WITH FIX (citation, 2.8) |
| Scope record (`annals_ef4_scope.py 600`) | PASS, as a record |
| Reruns from a clean copy | all four logs byte-identical |

**What is then proved for all q (with the fixes).** The tile part of (EF-4) (the partner S_i + r_i e_i is an actual
piece that owns s_i'):
- at every Ford centre Q: both partners. That is r > 1 by 11.21 (a), and the c = 4 Ford circle by
  `r22_ef4_c4ford.py` (finite, exact, real tiles);
- at the two c = 12 Diamond centres: both partners (finite, exact);
- at the c4 = 0 centre of every generic X: one partner per split child pair (the T2+- child), for all q1 > q2 >= 1.

The proof rests on:
- P1/P2, and P4's unique common vertex (face sources are touching T4/T5 instances);
- 11.14's Ford model, with R19's SEQ, RT and DD (proved, referee_20) and 11.16 FE/CL (R19 PASS WITH FIX);
- R19's referee_20 sec. 2.2 for how X is generated;
- the scope definition "terminal = Ford/Diamond centre, plus the c4 = 0 centres" (L21 JC 2.27/2.37).

Not proved, and not claimed by 11.21: the lattice part (r_i e_i in Lambda) and the slope part. Also not addressed by
11.21: the first clause of (EF-4), "at a terminal state U is Ford and x a same-sign seam end". That is (P)'s output,
and L21's. The census in 2.4 shows 1,136 Ford-centre terminal faces with U Ford and no split at x. (EF-4) as stated
holds there only because those faces are not terminal states of (P) traces. L21 should confirm this.

### 2.1 Reruns
From `git archive HEAD | tar -x`, all with `nice`:
- `annals_ef4_sym.py`, `annals_ef4_diam.py 1500`, `annals_ef4_c4z.py 600` and `annals_ef4_scope.py 600`: exit 0
  each;
- all four outputs byte-identical to the committed logs.

### 2.2 Cells: coverage and non-emptiness [PASS]
`analysis/referee_22/r22_ef4_cells.py 1500` (log `r22_ef4_cells_1500.log`) recomputes the breakpoints from each
script's own form set.
- (a): breakpoints 3/2, 2, 3, 4, 5. The 11 cells (5 points, 6 open intervals including r > 5) partition r > 1.
- (c): breakpoints 5/4, 4/3, 3/2, 5/3, 2, 5/2, 3, 4, 5, 6. The 21 cells partition r > 1.
- Every cell has an admissible witness (q1 > q2 >= 1 coprime) and a real quadruple in L23's enumeration up to 1500.
  The point cells r = 2, 3, 4, 5 (and 6 in (c)) are realised only with q2 = 1, i.e. one unit parent, and those
  circles exist: for example (2, 1) gives the Ford c = 9 and the c4 = 0 X with c = 28. Witness table in the log.
- The domain r > 1 is right for (c): r = 1 means C1 is the c = 4 circle and X = the c = 12 Diamond, which is not
  generic (L21 JC 2.41 also quantifies a != b). It is **not** right for (a): see 2.4.

### 2.3 Constancy on cells is proved [PASS]
For (a):
- Every coordinate is a homogeneous linear form in (q1, q2), and all 56 forms have integer coefficients (checked).
- Each test in `check` is then the sign of a difference of two forms. The "+1" in square ownership is harmless:
  for integer-valued forms, x - r0 >= 1 iff x - r0 > 0. The tests are max/min of rectangle sides, ownership of the
  four squares at x, rectangle equality of the partner with an owner or its piece, and the adjacency |dx| + |dy| = 1
  (a constant).
- Every pair of forms that is compared lies in the same axis set (xs or ys), and the partner rectangles are in
  those sets (`all_forms` adds o + side·e for every piece o and all four e). `cells` takes every root r > 1 of
  every pairwise difference as a breakpoint. So on each cell every test has a constant outcome, and one point per
  cell decides it.

For (c): the same structure, and its 56 forms also have integer coefficients. The x of (c) is (n, q1), integral for
all q (w' = (-(q1 + q2), q2 - q1)), so doubling the representative is unnecessary but harmless.

Caveat on the gates: the RESULT line of `annals_ef4_sym.py` does not certify the cell argument. Mutant S5 (no
breakpoints, one cell) still prints PASS, because the outcomes happen to agree across cells. The argument rests on
`all_forms` being complete, which I checked by reading the code (above), not on the gate.

### 2.4 Gap in (a): the c = 4 Ford centre (r = 1) [FIX, closed here]
11.14's Ford model, and so (a)'s cells, assume q1 > q2. The c = 4 circle (parents L, unit, unit) has q1 = q2 = 1:
- it is classified Ford, since it has a line parent;
- it is excluded from (b), whose filter needs a Ford parent;
- it does occur as a terminal centre (`annals_succ_unit_600.log`: "TERMINAL (Q = (4, (7, 4)) is Ford)").

Census `r22_ef4_terminal_census.py 600` (log `r22_ef4_terminal_census_600.log`), every Ford/Diamond-centre face to
600:

| centre | U Ford, same-sign split | opposite-sign split | no split |
|---|---|---|---|
| Ford, r > 1 | 1,624 | 0 | 1,136 |
| **Ford, c = 4 (r = 1)** | **288** | 144 | 0 |
| Diamond c = 12 | 72 | 40 | 0 |
| other Diamond centres | 0 (U is never Ford) | | |

1,624 + 288 = 1,912 is 11.19's Ford count, so 11.19's [cert] did include the c = 4 faces. 11.21 (a)'s "for all q"
does not.

**Closure** (`r22_ef4_c4ford.py 100`, log `r22_ef4_c4ford_100.log`).
- Method: as `annals_ef4_diam.py`, on the real tiles of the two c = 4 Ford circles (all c = 4 circles are in range),
  16 instance combinations each, 32 in all (s = 0..3, T4 per unit parent, T5 per ordered unit pair, line excluded).
- 8 are not touching. U is always a Q copy.
- 12 have an opposite-sign split, which is outside (EF-4).
- 12 have a same-sign split, and in all 12 both partners exist: 8 are one Q-copy piece and one unit tile itself, 4
  are two unit tiles themselves.
- As a cross-check, (a)'s canonical model evaluated at (1, 1) gives the same outcome classes.

**FIX:** add the c = 4 Ford centre to 11.21 (a) as a finite case (this script or an equivalent).

### 2.5 The skips [PASS]
- (a), 88 = 8 combinations x 11 cells. These are the non-rotation T5 pairs: (2, 1) in the vsign +1 frame, (1, 2) in
  the vsign -1 frame. In every cell the closed-rectangle triple intersection is not a single point. Rectangles have
  integer corners, so its lattice points are the common vertices, and the triple does not have exactly one. A face
  source has exactly one (P4: it is a touching T4/T5 instance by the IH). So none of the 88 is a face source.
- (b), 24 skips with no common vertex: same reason.
- (b), 24 combinations with U a Q copy: U is a Diamond tile, not Ford, so outside (EF-4).
- (b), 12 with an opposite-sign split, and (a), 132 with no split: outside (EF-4), which assumes a same-sign seam end.
  Mutant D2 shows the restriction matters: at the c = 12 Diamonds the partner identity fails on opposite-sign
  splits.
- Scope script: the 528 / 840 failures are at generic-centre faces. These are not terminal by L21's definition
  (JC 2.27/2.37), so (EF-4) does not claim them. This is a definition, cited, and it is what makes the generic
  failures harmless.

### 2.6 (b) "only the c = 12 Diamonds can carry a Ford U" [PASS WITH FIX]
The argument as written:
1. U is a member of a T4/T5 instance for Q, so it is a Q copy or a parent tile.
2. Q is Diamond, not Ford, so U is a parent tile.
3. It is C3, Ford, tangent to L and the two units.
4. Descartes gives c3 = 4, and then Q = 12.

Two steps are asserted, not argued:
- U is not a unit tile. That is immediate: a unit tile is one square, and U owns two.
- "the units are tangent to L too". Fill: c3 > 1 (C3's tile owns two squares). Every circle tangent to C3 is a
  parent of C3 or was born later in a gap bounded by C3, and then has curvature > c3. The units have curvature 1, so
  they are parents of C3. C3 is Ford, so its third parent is L. C3's parents are mutually tangent, so the units
  touch L.

With that, Descartes for (unit, unit, L) gives sqrt(c3) = 1 + 1, so c3 = 4. Q is the child of (unit, unit, C3) other
than L, so c = 6 + 2·3 = 12. Each c = 4 Ford circle gives one such Q. The enumeration finds two c = 4 Ford circles and
two c = 12 Diamond Q's with a Ford parent, consistent with the census (Diamond centres c = 24, 40, ..., 144 never
have a Ford U).

**FIX:** add the two sentences.

### 2.7 (c) the c4 = 0 centre [PASS]
- **w' derivation.** sympy identities in positive symbols over the 12 (FE class, placement) cases, with a built-in
  assertion that h^{-1} maps C1's real v_i0 to 11.14's V0. All 12 give w' = (-(q1 + q2), q2 - q1). This uses CL and
  R19 sec. 2.2 as stated.
- **Model.** The two C1-pieces of X are translates of T_{C1}, so one pullback h serves both. SEQ gives their signed
  PIECES, and DD gives the level-3 Q/S pieces of the larger parent (sizes q1 - q2 and q2, Farey).
- **What is checked.** In all 21 cells and all 12 cases, each copy owns 2 squares at x with a same-sign split, and
  the T2+- child's partner is a level-3 piece of the other copy. A found partner owns s_i' automatically: s_i lies on
  S_i's side facing e_i, so s_i + e_i is in S_i + r_i e_i.
- **Domain.** r > 1 covers every generic X with c4 = 0 (2.2).
- **VAL.** 108/108 real centres to 600.

Mutants C1 (sign of w'), C2 (level-3 pieces not searched) and C3 (Def. 7.1 sign) all FAIL, as they should.

### 2.8 Inputs [PASS WITH FIX]
- (a) says the source triple is a T4/T5 instance "by the matcher, 11.7/11.12; R16 PASS". The matcher is [cert] and
  not refereed as such (11.18's own input list), and 11.12 is the Claim 7.9 ordering. What is used, and proved, is
  P1/P2 (11.5; mirror and unit parent 11.20), with 11.12 for the overlap-face sources.
  **FIX:** cite P1/P2 (+ 11.12 for overlap faces), not the matcher.
- 11.14: the model F, PIECES, q_i-square parent tiles and the ratio-cell method are used as stated. The domain
  q1 > q2 is used silently; that is the 2.4 gap.
- 11.16 + R19 SEQ/RT: signed labels are stored-label signs in every class (SEQ), so "same-sign" is frame-invariant.
  T4/T5 placements map to `objects(vsign = det lin, ...)` (RT), and (a) enumerates every s' and both T5 orders, a
  superset. "WLOG eta = -1" is R19 referee_20 sec. 3.6 ("-1 is in D4, so every circle has an eta = -1 map").
- R19's DD: used in (c) only, as stated.

### 2.9 Mutations (`r22_ef4_mutate.sh`, log `r22_ef4_mutate.log`; clean archive, bytecode cache off)

| mutation | result |
|---|---|
| S1 sym: T4 Z at (v_i0 - v_0i)/2 | PASS. Benign: it is T4 (s+2) relabelled; per-combination outcomes equal the baseline's with s -> s+2 (16/16 checked) |
| S2 sym: partner at 2 r_i e_i | FAIL |
| S3 sym: PIECES T2+ moved | crashes (PIECES no longer partition U) |
| S4 sym: sign test removed | PASS. Benign: no opposite-sign split occurs at r > 1 |
| S5 sym: no breakpoints | PASS. The gate does not certify the cell argument (2.3) |
| C1 c4z: copy- at F + w' | FAIL |
| C2 c4z: level-3 pieces not searched | FAIL |
| C3 c4z: w = v32 + i v32 | FAIL |
| D1 diam: partner at 2 r_i e_i | FAIL |
| D2 diam: opposite-sign splits also checked | FAIL (the restriction matters) |
| baselines before and after | PASS |

## 3. Files (analysis/referee_22/)

| file | what |
|---|---|
| `r22_dt2b_indep.py`, `.log` | item 1: independent DT2(b) identity search, Annals and mirror genealogy, sign table |
| `r22_dt2b_mutate.sh`, `.log` | item 1 mutations |
| `r22_ef4_terminal_census.py`, `_600.log` | item 2: terminal faces by centre kind, U, split type |
| `r22_ef4_c4ford.py`, `_100.log` | item 2: (EF-4) tile part at the c = 4 Ford centre, finite exact |
| `r22_ef4_cells.py`, `_1500.log` | item 2: cell partition and witnesses for (a) and (c) |
| `r22_ef4_mutate.sh`, `.log` | item 2 mutations |

## 4. Addendum (after the orchestrator's notes of 22:16 and 22:24)

### 4.1 Item 1: mirror face offsets, and the shared inputs
- **Offsets.** `dt2b_sym.py` and my `r22_dt2b_indep.py` use a face label only as a name. The offsets written in a
  label ("@(1,1)") are never read. Matching is done on the face's source triple (names placed by `annals_96sym.pl`)
  and a lambda found by the search. In the mirror run, sources are renamed by `mren` (phi on tile names), and the
  label string is only an identifier for "the face whose source is mren(R10, R31, T2+)". So R20's finding (the
  mirror transfer is (phi, M), and "G_m = phi(G) with offsets kept" is false for 8/12 faces) does not touch 10.16 or
  sec. 1.6. Both need only two things: that the mren'd source triples are the face sources of G_m (P1m/P2m, 11.11,
  11.20), and P4's distinctness of the rho's mod L at mirror Q (11.20). Neither reads face offsets.
- **Shared inputs.** The C3 step (sec. 1.4) uses P4 (the face's rho is the unique common vertex of its source; the
  rho's are distinct mod L_Q) and Lemma 7.3 T4/T5 at Q (IH). The search uses Lemma 5.1 via `annals_96sym` (mutant M7,
  a flipped Lemma 5.1(b), is caught), P3's face list (12 = F, cross-checked against `annals_77graph.log`) and P1/P2
  for which types are needed. I did not re-derive P1-P4 or Lemma 5.1. They are cited, exactly as for L32's proof, so a
  false step there would hit both proofs. Prop. A's uniqueness is used only through P4's distinctness, which 11.20
  derives from 6.1-EDGE and (F2).

### 4.2 Item 2 against 11.21 as amended in M60
- Reruns from a clean archive of `origin/claude/sleepy-newton-ik980m` (686ab45): `annals_ef4_sym.py`,
  `annals_ef4_diam.py 1500` and `annals_ef4_c4z.py 600` all give exit 0 and byte-identical logs. The new cell
  gates PASS.
- The M60 gate's witnesses are "integer points with q1 > q2 >= 1". Several are not coprime ((4, 2), (6, 2), ...),
  so they are not admissible Ford parameters. That is harmless for the logic (the forms are homogeneous), but it is
  not a non-vacuity check in the admissible sense. `r22_ef4_cells_1500.log` gives coprime witnesses and real
  quadruples for all 32 cells.
- The findings of sec. 2 stand unchanged under M60:
  - **The c = 4 Ford centre (r = 1) is still outside (a)'s cells.** The gate checks coverage of (1, oo), not of
    r = 1. Closed by `r22_ef4_c4ford.py` (sec. 2.4); L23 should add it.
  - The Diamond by-hand sentence (sec. 2.6) is still missing.
  - The "matcher" citation (sec. 2.8) is still there.
- Not in scope here: the LAT/SLOPE additions of M62 (the e parallel to the line axis gate, LAT/SLOPE counters). I
  reran them only as part of the scripts; they pass.

## 5. L21 JC.md 2.49 (674ca66, merged a4545fa): 2.34's (R2) on even-s T4 rows

I read JC 2.26, 2.33-2.35 and 2.46-2.49, R20's referee_21 sec. 14, and W2 10.12 (sec. 1 above). I did not reread
LAP or the Ford base beyond what 11.21 already showed me.

### 5.0 Verdicts

| point | verdict |
|---|---|
| 1. Audit: third-member nesting is consumed by no JC step | **FAIL** as stated. It is consumed by (EF-4), through the step into the terminal, and the (T7-D) entry proof (W2 10.12) uses it as written (5.1) |
| 2. The step: Lemma C' face, tau' = S(f) + lambda a T4/T5 instance at x | PASS WITH FIX (sigma transport on K_sigma rows) |
| 3. (P4+) for the 8 Claim-7.5 faces | PASS WITH FIX (same fix). With it, 2.49 respects R20's caveat |
| 4. The [cert] input | PASS WITH FIX: not stated exactly as used, and not gated where it is certified. Re-certified here, gated and nesting-free: 3,400/3,400 |

**Net.** 2.34 in the narrow sense (tau' is a 2-1-1 T4/T5 triple with U or U's child as two-square member) is proved
on even-s T4 rows given Lemma C', P1/P2, Lemma 7.3 T4/T5 at level Q, P4, and the [cert] face-class input. That needs
the sigma transport written in (5.2).

The audit's wider claim, "JC never needs the third member nested", does not hold:
- (EF-4) needs the other members of the terminal triple to be actual pieces.
- That terminal triple is the successor of an even-s step in 1,372 of 3,400 even-s rows at 600, and 516 more lead
  into a Diamond terminal.

So either nesting (or some other proof that tau''s non-U members are actual hierarchy pieces) is still needed on
those steps, or L21 must show that no (P) trace takes an even-s step into a terminal.

### 5.1 Point 1, the audit [FAIL]
Checked against the uses in JC.md and the cited proofs, not against 2.49's summary.
- **(T7-g), (R1), (R1-base): PASS.** 2.31/2.35 use U, x_U and the two squares only. (R1) at U and (R1-base) on
  Omega(C) are statements in C's frame (2.35). The (Omega) closure is "the (R2)-type content" (2.35): it needs x_U to
  be the common vertex of a Lemma 7.3 T4/T5 triple with the C-tile owning two squares (2.25's characterisation). A
  figure-level instance tau' gives that, so its other members are used only as figure tiles. This agrees with R20's
  caveat (a).
- **(T7-D): PASS WITH FIX.** JC's (T7-D) entry is L27 W2_D, i.e. W2 10.12-10.14. The transfer lemma there, as
  written, uses the nesting of the two non-A members ("neither square of sq_A lies in the other two old members.
  Hence it lies in neither of the two new members nested in them"). On even-s rows this would have to be rerouted
  through (P4+) ("the two-square member of tau' is U or U's child", which gives A_{j+1} ⊆ A_j directly), or rest on
  L27 PCHAIN (even-s rows never occur in those chains; R24 is checking that). **FIX:** say which.
- **(EF-4): FAIL of the stated exception.** 2.49 says (EF-4) "is not an even-s T4 step: terminal rows have Q Ford".
  But JC 2.27's (EF-4) requires the partner to be an **actual** piece of C0's hierarchy. In 11.21 the partner is the
  owner of s_i' itself, or a piece of that owner, and the owner is a non-U member of the terminal triple. The
  terminal triple is tau' = S(f) + lambda of the step that entered it. Census
  (`analysis/referee_22/r22_evens_face.py 600`): of the 3,400 even-s T4 rows with generic centre, the successor
  triple has a **Ford** centre in 1,372, a Diamond centre in 516, and a generic one in 1,512. So on 1,372 rows
  (EF-4)'s owners are exactly the third members of an even-s successor. Their being actual pieces is what canonical
  nesting provides, and 2.49 drops it.
- Caveat on the census: it counts faces, not (P) trace states. Whether a (P) trace ever takes such a step is not
  checked here.
- **FIX:** either
  - prove that the non-U members of tau' are actual pieces on even-s steps into Ford terminals (nesting, or a direct
    argument);
  - or show that (P) traces never take an even-s step into a terminal, and record it as an input;
  - or restate (EF-4)'s actuality requirement in a form that needs only U.

### 5.2 Point 2, the step [PASS WITH FIX]
- On K rows: Lemma C' gives x = rho(f) + lambda with three K-cells owning 2-1-1. P1/P2 make S(f) an exact T4/T5
  instance at level Q, and Lemma 7.3 T4/T5 at Q (IH) makes it touching with unique common vertex rho(f) (P4). So
  tau' = S(f) + lambda has common vertex x. PASS.
- On K_sigma rows, f is a face of sigma(G(Q)), not of G(Q). Its "source" must be sigma(S(sigma^{-1} f)).
  - sigma (Lemma 9.5, central reflection about cent T_Q) maps T_i^+- to T_i^-+ and R_i^t to R_i^{t+2}. So it
    permutes the 18 figure tiles and maps T4/T5 instances to T4/T5 instances (s -> s + 2) and touching triples to
    touching triples.
  - The step then goes through, but 2.49 does not say so: it writes "a face f of the complex ... (K or K_sigma)" and
    then uses G(Q)'s P1 table.
  - **FIX:** add the sigma transport in one paragraph.

### 5.3 Point 3, (P4+) for the 8 Claim-7.5 faces [PASS WITH FIX]
- "No Claim-7.5 face has T1+ and T1- at the same offset": true by inspection of `annals_rho.FACES`. Only the two
  overlap faces (T1+@0, T1-@0, T2+-) have both at one offset. Four Claim-7.5 faces have both, at offsets 0 and (0,1)
  or (1,1).
- The argument is sound in K. Q4^- + mu lies in the T1- + mu cell. That cell is not among the three cells at x (the
  face's T1- cell has a different offset), so by (F2) it owns no square at x.
- In K_sigma the roles swap. The exceptional members are the T1- placements (T1-, R12, R13), whose Q4^- part lies in
  the full T1+ cell at the same offset, and the same argument works with sigma-labels. The offset property is
  sigma-invariant (offsets negated, signs swapped).
- **R20's caveat.** 2.49 respects it in substance, since it never needs a G(Q) label on a K_sigma row once the sigma
  transport is written. As written, it applies G(Q)'s P1 table and the T1+ exception to "K or K_sigma" alike, which
  is exactly what the caveat forbids. **FIX:** the sigma paragraph of 5.2, plus "on K_sigma rows the exceptional
  member is a T1- placement".

### 5.4 Point 4, scope and gating of the [cert] input [PASS WITH FIX]
- **As used.** The face f that Lemma C' returns (in W's frame, in K or K_sigma) is in the Claim-7.5 class.
- **As certified.**
  - `r2_bridge.py` "SUCC FACE SOURCE" identifies the successor as the unique G(Q) face whose source members **nest**
    in X, Y, Z (`S_ <= srcQ[n]`), in K labels only. That is the very nesting the audit says is not needed, and it is
    a different selection rule on K_sigma rows.
  - Not gated: no RESULT line tests the class. A P2 face would leave RESULT at PASS.
- **`p4plus.py`.** It certifies (P4+) on all 12 faces of every circle (gated on 2-1-1 failures, but no count gate;
  an empty run would PASS). It does not certify this input.
- **Re-certified here** (`r22_evens_face.py 600`, log `r22_evens_face_600.log`, RESULT PASS).
  - Same row selection; the face at x is found by the vertex criterion (x_W - rho(f) in L_Q; no nesting), in W's
    frame, in the K reading and in the sigma reading (vertex D_Q - rho(f)).
  - Gated: rows > 0; exactly one face in the K reading; any P2 face fails.
  - Result: 3,400 rows (two-square member X 1,164, Y 1,164, Z 1,072). Exactly one K face per row and one sigma face
    per row, and all of them are Claim-7.5 faces.
- **FIX:** restate the input as "the face of x in the W-centred complex Lemma C' uses is a Claim-7.5 face" and cite
  a gated, nesting-free certificate (this one or L21's equivalent). Add a count gate to `p4plus.py`.
- **Rerun.** `p4plus.py 600` from a clean archive (no --log): exit 0, byte-identical to `p4plus_600.log`.

## 6. L21 JC.md 2.50 (2222feb, merged 74c4fe4): consumer audit and reachability

Per the orchestrator's re-aim, 2.49's points 2-3 (Lemma C' step, (P4+)) and point 4 (the 8-face input) are now off
the critical path. Sec. 5's verdicts on them stand, as a ruling on a self-contained even-s result. My read here does
not use L27 PCHAIN.md.

### 6.0 Verdicts

| point | verdict |
|---|---|
| A. Consumer audit (rows 1-9) | PASS WITH FIX: correct in substance, row 7 understated, one hand-off to list (6.1) |
| B. Reduction to the successor-face name on the 6 reachable faces | PASS: exact, and the 6 transitions are proved by DT2(b) (sec. 1), so B is [proved], not [cert] (6.2) |
| B. `trace_rows.py` gating | PASS WITH FIX: data clean, but no gate at all (no RESULT, exit 0 always, unmatched steps end a chain silently) (6.3) |
| Rerun `trace_rows.py 300` (clean archive, no --log) | exit 0, byte-identical to `trace_rows_300.log` |

Effect on sec. 5. My point-1 objection there was that (EF-4) consumes the third members of even-s successors (1,372
faces at 600). It is resolved by B: those are faces, and no junction trace reaches an even-s row. So along traces,
every step that feeds (EF-4), (S-inst) or the transfer lemma is a T5 or odd-s T4 row. On those rows canonical (R2),
with full one-to-one nesting, is proved (11.18, R15).

### 6.1 A, the consumer audit [PASS WITH FIX]
Checked against the cited lines on the merged branch.
- **Rows 1-3** (JC 2.31 l.1209, 2.34 l.1311, 2.35 l.1331-1350): they read U', its position, and "x is a parent-level
  rho". This agrees with sec. 5.1. PASS.
- **Row 4** (2.33 l.1276): a definition, not a consumer. PASS.
- **Row 5** (LAP 10.3): reads (P)/(B) along A's tower only (consistent with 2.51 (a)). I did not reread LAP line by
  line. PASS on the cited reading.
- **Row 6** (LAP 14.4 route (b)): an open route, not a proof step. Correctly listed as not load-bearing.
- **Row 7** (W2 10.12 transfer lemma): **understated.** The table says "yes for A (the tracked member)". The proof
  (W2 l.516ff) places sq_A by excluding it from the two new members nested in the two *other* old members. So it
  consumes one-to-one nesting of **all three** members, not only A's. Harmless on T5/odd-s rows, where 11.18 proves
  all three nest. **FIX:** "yes, all three members (one-to-one nesting)".
- **Row 8** (11.21): yes. The partner is the owner of s_i' or its Def. 9.3 piece, and the owner is a non-U member;
  11.21 l.2982 says actuality comes from (R2)'s "=" / "sub" matching along the trace. PASS.
- **Row 9** (11.22 / (S-inst)): yes, all three members. PASS. Nit: the table cites L23 REPORT 11.22, while the
  verdict text says "L27's (S-inst)". 11.22 states it, and L27 owns the proof (M63). Say both.
- **Completeness.** I found no further consumer of the non-U identification in JC 2.2-2.35, W2 10.12-10.16, or L23
  11.18-11.22. One item should be listed for completeness:
  - The Diamond-to-Ford passage of g*D*F traces (L27 W2 10.11 / `dgg_chain`; L23 11.21 l.2863 and l.2972 hand it
    off).
  - There the face chain stops at a Diamond terminal, and the trace continues by L24 Lemma 10.4, not by (R2). The
    (EF-4) partners at the final Ford split must still be actual pieces, and they come from the Diamond-terminal
    triple's members.
  - It consumes the same identification as row 8, at the Diamond terminal, and is reached only through T5/odd-s rows
    (B). So it adds no even-s dependence, but it belongs in the list as row 10, owned by L27.
  - Which result proves (EF-4) at those post-Diamond splits is a separate question from this audit. 11.21 (b) covers
    only the c = 12 Diamond centres where U is the c = 4 tile.

### 6.2 B, the reduction [PASS; proved via DT2(b)]
The claim "junction traces use only T5 / odd-s T4 rows" reduces to four facts:
1. A trace's (R2) steps form the successor-face chain from a junction face. The level-1 junctions are exactly the rho
   of the four junction faces (W2 10.8, P4).
2. The row type is a function of (face name, orientation). This is structural: P2/P2m give T4 with s odd for the four
   junction faces, and P1/P1m give T5 with s even on a cyclic pair for the two T5 faces. I checked this in sec. 1.5
   and against `annals_succ_unit_600.log`.
3. The successor of a T4 odd-s or a T5 even-s cyclic instance at a generic Q is a T5 face. This is DT2(b): sec. 1,
   proved symbolically in Annals and in mirror labels, and for one unit parent via 11.20.
4. A non-terminal step's Q is generic (definition), so Annals or mirror order with at most one unit parent. That is
   exactly DT2(b)'s scope.

So the reachable set is the 4 junction faces plus the 2 T5 faces, and B is [proved] given DT2(b)'s inputs (P1/P2/P4,
the IH T4/T5, 11.20). 2.50's "[cert to 1500]" can be upgraded, as 2.51 (b) already says.

The c4 = 0 centre is not a face and takes no (R2) step. That agrees with 11.21 (c), where the partner is a level-3
piece of T0 itself.

### 6.3 `trace_rows.py`: gating [PASS WITH FIX]
- **Data.** Reruns from a clean archive of 74c4fe4: `trace_rows.py 300` (no --log) is byte-identical to the log. In
  all three committed logs (300, 600, 1500):
  - "FACEGRAPH type-by-name functional: True";
  - no UNMATCHED or NOINST step;
  - every chain ends "TERMINAL Ford" or "TERMINAL Diamond";
  - even-s steps 0.
- **No gate.** The script prints counts and always exits 0. There is no RESULT line, no check that start faces > 0
  (an empty run would print "EVEN-S ... 0"), and no failure on a non-functional face type.
- **Silent truncation.** In `step()`, an unmatched successor returns term = "UNMATCHED". The chain loop then
  records "TERMINAL UNMATCHED" and stops, so any even-s step after an unmatched one would be invisible. The 40-step
  cap is likewise silent.
- **FIX:** add
  - a RESULT line and exit code that fail on: start faces = 0; any even-s step; any UNMATCHED, NOINST or capped
    chain; a non-functional type; any reachable even-s face;
  - a count gate (start faces per A type > 0).

  With B proved via DT2(b), the script becomes corroboration, but it should still not be able to pass vacuously.
