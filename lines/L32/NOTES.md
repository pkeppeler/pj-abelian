# L32: DT2(b), the label automaton of the (R2) successor

Brief: docs/lines.md sec. "L32". Consumer: L27 W2.md 10.12 (DT2) and 10.14 step 5.
Branch `claude/line-L32-dt2b`.

**Naming.** `dt2b_sym.py` below means `lines/L32/dt2b_sym.py`. L27 has a file with the same name,
`lines/L27/dt2b_sym.py` (W2.md 10.16). Whenever L27's file is meant, it is cited with its full path.

**Status.** DT2(b) extended is **[proved] for every generic circle**, given the cited inputs in sec. 4. Before this
line it was [cert to 600].
- The proof is two finite tables of exact identities. `dt2b_sym.py` checks them: `# RESULT PASS`, 73/73.
- The mutation test catches 8/8 mutants (`dt2b_mut.py`).
- VAL holds on every row to 600, on all 12,304 L27 chains to 1500, and on L23's log (sec. 5).

## 1. The claim, exactly

**Scope.**
- q is a generic circle: two parents > 1 or exactly one unit parent (c0 > 4); no line parent.
- q's stored slots are in Annals order (c(P1) > c(P2) > c(P3)) or in mirror order (c(P1) > c(P3) > c(P2)).
- At a mirror circle every label is the φ-transported one (L23 11.11, referee_17 (G3)). These are the labels in
  which `annals_succ.faces` and the logs name the faces.

**The six faces of G(q).**

| name | face | source triple (P4, `annals_rho.FACES`) |
|---|---|---|
| T-only+ | (T1+, T2+, T3-) | (Q2+, T2+, T3-) |
| T-only- | (T1-, T2-, T3+) | (S2-, T2-, T3+) |
| overlap(T2+) | (T1+, T1-, T2+) | (Q2+, S3-, T2+) |
| overlap(T2-) | (T1+, T1-, T2-) | (Q3+, S2-, T2-) |
| T5+ | (T1+@0, T2+@(1,1), T3+@(0,1)) | (R10, R31, T2+) |
| T5- | (T1-@0, T2-@(-1,-1), T3-@(0,-1)) | (R12, R33, T2-) |

At a mirror q the source triples are the `mren` images.

**DT2(b) extended.** Let F be one of the six faces. Let Q be the centre quadruple of F's source instance, and suppose
Q is generic (a non-terminal step). Then the canonical successor face f of G(Q) is as follows, in Q's transported
labels:
- T-only± -> T5±;
- overlap(T2±) -> T5∓;
- T5± -> T5±.

**Corollary: chain shape, all generic circles.** The six faces are closed under succession. So the chain from any of
the four level-1 junction faces is

    junction face -> (T5 face)^r -> terminal,

with r >= 0. The T5 face has the sign of the junction face for a T-only face and the opposite sign for an overlap
face. As a consequence:
- every non-terminal step of such a chain is a T5 or an odd-s T4 row;
- even-s T4 rows never occur. W2 10.11/10.14 had this as [cert].

By sec. 2 (L), a T5± face's source instance has s = 0 resp. 2. So the terminal instance is either:
- the junction face's own T4 instance, with s odd (r = 0; DT2(a)); or
- a T5 instance with s even (r >= 1).

This is the input that W2 10.12 (DT2) "Consequence" feeds into DT1.

## 2. Proof

The proof is in three parts:
- (S) is a lemma about one level Q, in Q's own stored labels;
- (L) reads off each source triple's instance type at q;
- (C) composes them.

There is one deviation from the route suggested in the brief, "ρ(f) ≡ x - t_X mod L_Q with ρ as a linear form".
The proof never uses a vertex position. It uses only which Q-cells lie inside which member, and the face is identified
through Proposition A. Every quantity used is a Def. 7.1 / input-(a) placement or an L_Q-offset. These are exact
linear forms in (v21, v32), and they become integers in the basis (v01, v02).

### (S) Level-Q lemma

**Setting.** Q is generic, in Annals or mirror order, with at most one unit parent. Its labels are stored (clockwise
from the largest parent). (X, Y, Z) is a T4/T5 instance at Q, read in Q's frame. That frame is the translation by
-t_X, with no rotation (L23 11.7 M32), so X = T_Q.

**Lemma (S).**
- (i) Suppose the instance is T4 with s odd (Y = X + i^s v_i0, Z = parent P_i at i^s (v_i0 + v_0i)/2), or T5 on a
  rotation pair (i, i+1) of the stored slots (Y = P_i at i^s (v_i0 + v_0i)/2, Z = P_{i+1} at
  i^s (v_{i+1,0} - v_{0,i+1})/2). Then its successor face f is determined by (kind, s) alone:

| instance | successor face f |
|---|---|
| T4, s = 3 | T5+ |
| T5, s = 0 | T5+ |
| T4, s = 1 | T5- |
| T5, s = 2 | T5- |

  This holds for every slot i and for both orientations of Q. The two T5 faces are fixed by φ, so the label is the
  same in G and in G_m.
- (ii) T5 with s odd, on a rotation pair, gives faces that do depend on i. This is not needed here, since no chain in
  scope meets such a row (sec. 5), and it is recorded only.
- (iii) T5 on a reversed pair (i, i-1) admits no face. This is consistent with Lemma 7.3 T5 being stated only for
  rotation pairs (referee_17 sec. 7.2).

*Proof.*
1. **Proposition A (local form) applies.** This is L23 11.18 M55, with its hypothesis supplied by input (a) and
   Lemma B. Both are proved for every T5 and odd-s T4 row (11.18 "Coverage"). So the three Q-cells at the common
   vertex x lie one in each of X, Y, Z, and they form f + λ for a face f of G(Q) (G_m = φ(G) for mirror Q) and some
   λ ∈ L_Q. Uniqueness of f comes from P4: the ρ are distinct (11.7; mirror and unit-parent Q in 11.20).
2. **The cells inside each member, exactly.** The Q-cells (tilde tiles) tile the plane: 6.1-EDGE at level Q, plus
   (F2).
   - X = T_Q is the union of its six Def. 7.1 pieces at L-offset 0, using Q4^- ⊆ T1^-. Here T1+ denotes the tilde
     cell T1+ \ Q4^-.
   - T4, s odd: i^s v_i0 = ±v_0i. As an identity this has L-coordinates (A, B) with integer constants, so it lies in
     L_Q. Then Y = X + (A, B) is the union of the six pieces at (A, B).
     - For s even the identity has no solution. Y is then not an L-translate, and the row lies outside (S): this is
       11.18's even-s family.
   - A parent placement at i^s (v_i0 ± v_0i)/2 is exactly one cell T_i^σ + A v01 + B v02. This is input (a), with σ
     and (A, B) unique; the identities are re-derived in the script.
     - If that cell is T1+, the part of the placement that is not in the cell is Q4^- + μ, inside the cell T1^- + μ.
       Lemma B says x is not on it, so the cell at x is T~1+ + μ.
3. **So the three cells at x are one entry from each list:** 6 x 6 x 1 candidates for T4, 6 x 1 x 1 for T5.
   - Normalise each candidate triple modulo L_Q and compare it with the 12 faces of G, resp. of G_m.
   - φ acts on L-coordinates by (a, b) -> (b - a, b), and on slots by 2 <-> 3. This is checked against `mren` on all
     18 figure placements.
   - The script finds exactly one face for each type in (i), and it is the face in the table. ∎

### (L) Source instances

For each of the six faces and both orientations of q, `dt2b_sym.py` enumerates EVERY reading of the source triple as a
T4/T5 instance:
- all orderings;
- every centre circle whose parent vectors are known in q's basis: Q1 = (C1; C2, C3, C4), and Q2 = (C2; C3), resp.
  (stored 3; stored 2) at mirror q;
- every parent and every s.

Each reading is checked as an exact identity of linear forms in q's (v21, v32). The placements are L23's:
- `annals_96sym.pl` for T and R;
- `annals_76sym.pc` for the Q/S pieces (P2);
- the mirror genealogy installed by importing `annals_mirror_sym`, exactly as L23's P1m/P2m run.

Each triple has a UNIQUE reading:

| face | Annals q | mirror q |
|---|---|---|
| T-only+ | T4 for Q2, X = T2+, s = 3 | T4, X = Q3+, s = 3 |
| T-only- | T4 for Q2, X = T2-, s = 1 | T4, X = S3-, s = 1 |
| overlap(T2+) | T4 for Q2, X = Q2+, s = 1 | T4, X = T3+, s = 1 |
| overlap(T2-) | T4 for Q2, X = S2-, s = 3 | T4, X = T3-, s = 3 |
| T5+ | T5 for Q1, X = R10, parents (stored 2, stored 3), s = 0 | same slots, X = R11, s = 0 |
| T5- | T5 for Q1, X = R12, parents (2, 3), s = 2 | X = R13, s = 2 |

The T5 readings are on the pair (stored 2, stored 3). This pair is consecutive in Q1's stored clockwise order
(C4, stored 2, stored 3), in both orientations:
- P2's inverse forest step (u21 = v(2,4), u32 = v(3,2), u13 = v(4,3)) is written in stored labels;
- it is VAL'd against the real Def. 9.3 placements in both orientations (11.5 P2, 11.11(a), 2,384/2,384 each);
- referee_17 sec. 7.2 derives the order from the successor rule (Annals l.847).

At a mirror q this pair is Annals (C3, C2). That is still a clockwise rotation pair, which is what Lemma 7.3 T5 needs.
P1's own appeal to the IH T5 needs the same fact, so it is not a new hypothesis.

### (C) Composition

**s is label-free.**
- s is defined by Y - X = i^s v(P, Q), etc., where v(P, Q) is Lemma 5.1's vector of the ordered pair of circles.
- The change of frame from q to Q is a pure translation (11.7 M32).
- So the s of (L), computed in q's basis, is the s of the instance in Q's own stored labels.
- VAL: L23's log computes s in Q's labels (`annals_succ.instance`), and it equals (L)'s s on all 2,576 matched rows of
  the six faces at c <= 600.

Then (L) followed by (S) gives the claim:
- T-only±: s = 3 / 1, so T5±;
- overlap(T2±): s = 1 / 3, so T5∓;
- T5±: T5 with s = 0 / 2, so T5±.

These are checked in `dt2b_sym.py` for all 6 faces x {Annals, mirror} q x {Annals, mirror} Q = 24 cases.

**Q's labelling.** Q's slot order is the one non-linear datum: which parent of Q has the largest curvature, and whether
Q is in mirror order. It drops out entirely:
- (S) does not depend on the slot i;
- the two Q orientations give the same face.

So no case split on curvatures is needed.

## 3. Mutation test (`dt2b_mut.py`, log `dt2b_mut.log`): 10/10 caught

| mutant | what changes | failing checks |
|---|---|---|
| S_parent_shift | input (a): T5 Z placement + v01 | 24 |
| S_T4_sign | T4: Y at -i^s v_i0 | 32 |
| S_T5_sign | T5: Z at (v_j0 + v_0j)/2 | 24 |
| S_w_sign | Def. 7.1: w_2 negated | 12 |
| L_Q2plus_shift | P2: Q2+ + v21 | 9 |
| L_S2minus_sign | P2: S2- placed at S2+ | 9 |
| L_R31_shift | P1: R31 + v32 | 3 |
| C_claim_sign | the claim itself: overlap -> same sign | 8 |
| C_claim_even | the claim itself: T-only+ -> the even-s face (T1+, T1-@(0,1), T3-@0) | 4 |
| L_parity | every source reading's s shifted by 1 (junction faces read as even-s T4) | 24 |

**For L21 JC 2.50.** Junction chains never reach an even-s T4 row. JC 2.50 needs the six-face successor graph with
its orientation, and that graph is exactly DT2(b) extended plus the closure corollary of sec. 1:
- the 4 all-@0 junction faces (odd-s T4) go to the T5 face of the stated sign;
- each T5 face goes to itself.

Status:
- [proved] given the sec. 4 inputs, for generic Q in Annals and mirror order, one-unit-parent Q, and both orientations
  of q;
- vacuous at terminal Q (Ford, Diamond, ROOT4);
- not yet refereed independently; L27's independent proof agrees 36/36 (sec. 6).

Witnesses: all 6 transitions occur (sec. 5), and 0 even-s steps in 12,304 chains to 1500. The two mutants above send a
junction face to an even-s successor, or read it at even s, and both FAIL.

## 4. Inputs and their status

| input | where | status |
|---|---|---|
| Proposition A, local form | L23 REPORT 11.18 (M55) | proved; R15 PASS (referee_15 secs. 10-11.5) |
| Lemma B (x not on Q4^- of a T1+-placed member) | 11.18 (M53) | proved; R15 PASS |
| input (a) (parent placement = one L-cell) | 11.18 (M48), `annals_r2_sym.py` | proved (identity); re-derived in `dt2b_sym.py` |
| P1 / P2 (source triples are exact T4/T5 instances) | 11.5 | proved; R14 PASS (referee_16) |
| P1m / P2m, φ, G_m = φ(G) | 11.11(a), 11.20; referee_17 secs. 1.2, 2.1 | proved; 11.20 refereed by R20: PASS WITH FIX (docs/referee_21.md). R20's corrected mirror transfer is (φ, M) with M(a, b) = (b − a, b) on L-coordinates. That is exactly the map derived and used here, so the mirror half of (S) is consistent with the corrected statement |
| P3/P4 (G, the 12 faces, distinct ρ) | 11.7 (R14 PASS WITH FIX, FIX applied); 11.20 for mirror / unit-parent Q | proved; 11.20 R20 PASS WITH FIX; distinct ρ is a conclusion of (F2), per R20 sec. 3 |
| 6.1-EDGE at level Q | 11.8-11.9 | proved; R14 PASS / R16 FIX applied |
| (F2) "no vertex in 4 cells" | referee_17 sec. 1.1 (R16) | proved; independently checked by R15 (docs/referee_15.md sec. 10, PASS, two NITs) |
| Q1's clockwise order (C4, 2, 3), stored labels | 11.5 P2 (derivation + VAL), referee_17 7.2 (proof from l.847) | proved (R16); also needed by P1 itself |
| Lemma 5.1(b)/(c) forms of v_i0, v_0i in stored labels, both orientations | 11.11(a) (only v23 changes; unused) | proved; VAL 2,384/2,384 |
| frame change q -> Q is a translation | 11.7 M32 | asserted on every row by `annals_succ` (X = T_Q); this is how the successor is defined |

The induction hypothesis (Lemma 7.3 T2/T4/T5 at the smaller quadruples) enters only through these inputs, as in
11.18/11.20.

**What stays [cert] or open.**
- Nothing in DT2(b) itself. The script is a complete check of finitely many identities, and the proof above covers
  every generic circle.
- (F2): R15 has now checked it independently (referee_15 sec. 10, PASS). It is no longer an open input.
- 11.20: R20 gave PASS WITH FIX. Its lattice FIX is M(a, b) = (b − a, b), and (S) already uses this map.
- **ROOT4** (R20 sec. 2.4: Q2 is the c0 = 4 root (C2; U, U', L) when c2 = 4). Neither (S) nor (L) assumes that Q2 is
  not a root.
  - (L) uses only identities in q's (v21, v32). These do not see Q2's type, and P2's T4 readings hold verbatim.
  - That the triple is touching at a root Q2 is the IH base, which R21's `r21_root4.py` now closes.
  - (S) applies only to generic Q. The root has a line parent, so a step with Q = root is TERMINAL and lies outside
    DT2(b). `annals_succ` and `dt2b_val.py` classify it with the Ford terminals, since their test is "some parent has
    curvature 0".
  - For the consumers: W2 10.12's terminal "Ford" class therefore includes the c0 = 4 root. Whether the Ford-terminal
    argument (EF-4) covers c = 4 is outside this line's scope.

- DT2(b) says nothing about the terminal step. Termination, and Ford vs Diamond, are W2 10.12. DT1 is L27's.
- Lemma (S)(ii) (T5 with s odd) is recorded, not used.

## 5. VAL (`dt2b_val.py`)

| run | log | result |
|---|---|---|
| `log` against L23 `annals_succ_unit_600.log` | `dt2b_val_log600.log` | 292 / 292 per T-only and overlap face and 704 / 704 per T5 face: successor = claim, logged (kind, s) = (L) on every row (the remaining rows are terminal: 548 per junction face, 136 per T5 face) |
| `rows 600`: direct recompute, all 12 faces, 840 circles | `dt2b_val_rows600.log` | 10,080 rows = 5,976 matched + 4,104 terminal (identical to L23). All 2,576 T5 / odd-s T4 matched rows are predicted by (S) from the actual (Q orientation, kind, slot i, s); 3,400 even-s T4 rows are outside (S); every T5 reading, terminal rows included, is on a rotation pair j = i + 1 (1,680) |
| `chains 1500`: L27 ydeep's universe | `dt2b_val_chains1500.log` | 12,304 chains, 24,816 steps (identical to `ydeep_1500.log`); every chain is junction -> (T5 of the predicted sign)^r -> terminal, r = 0..6 (1,496 / 612 / 544 / 316 / 76 / 16 / 16 per junction face); every non-terminal step predicted by (S); 12,512 T5 readings, all on rotation pairs |

A data remark at c <= 600: the 2,576 rows covered by (S) are exactly the rows of the six faces (4 x 292 + 2 x 704).
The other six faces all have even-s T4 sources.

## 6. Comparison with L27's independent proof (`lines/L27/dt2b_sym.py`, W2.md 10.16)

The orchestrator asked for this section. I read L27's script and 10.16 only after my own table and VAL were committed
(d9d920a, 14f7552). The comparison is mechanical: `dt2b_cmp.py`, log `dt2b_cmp.log`, `# RESULT PASS`. It imports L27's
file read-only, git blob 8584cd40 from the orchestrator branch at e96942c.

**Agreement, case by case: 36 / 36 instance types agree. 0 disagreements.** The types are T4 and T5, s = 0..3, every
slot and both pair orders, at Annals Q. Both tables give the same face set in every case, including the cases neither
proof needs:
- T4 with s = 1 or 3 -> the T5 face of the matching sign, for every slot i;
- T5 on rotation pairs with s = 0 or 2 -> the T5 face of the matching sign;
- T5 on rotation pairs with s = 1 or 3 -> the same slot-dependent faces in both tables;
- even-s T4 and reversed-pair T5 -> no face in either table.

The translations λ differ by one constant per face, from (±1, ±1), (0, 1) and (−1, 0) (log). The two proofs place
different objects:
- L27 translates f's source triple;
- L32 translates f's cells (the face's tile orbits).

They agree exactly up to that fixed offset.

**The (L) side agrees.** L27 cites the same s values from P1/P2: T-only + / − : 3 / 1, overlap + / − : 1 / 3, and
T5 + / − : s = 0 / 2 on the cyclic pair (2, 3).

**Where the two proofs differ.**

| point | L27 (10.16) | L32 (this file) |
|---|---|---|
| what is matched | f's SOURCE triple nested one to one in X, Y, Z ("=" or Def. 9.3 piece). This is canonical (R2) directly, and it uses Q's own Q/S pieces via Q1's inverse-step u-forms | f's CELLS, one in each member, as in Proposition A's conclusion. It uses no Q/S pieces |
| why the match is the successor | a symbolic match makes ρ(f) + λ a common vertex of X, Y, Z; the touching triple has a unique common vertex, and Proposition A + P4 give a unique face | Proposition A puts x's three cells one per member; the cell lists per member are complete (6.1-EDGE tiling, Def. 7.1 decomposition, input (a), Lemma B), so the enumeration contains the successor, and it finds exactly one face |
| input (a), Lemma B | not used explicitly (Z is matched as "=" to a source member) | used. input (a) is re-derived; Lemma B handles the T1+ tilde cell |
| mirror-order Q | cited: L23's κ transfer (11.11, referee_17 sec. 2), "preserves the parity of s" | derived: the same stored-label linear forms (11.11(a)), and G_m = φ(G) with φ on L-coordinates (a, b) -> (b − a, b), checked against `mren`. The exact s (not only its parity) is the same, and VAL'd per row |
| unit-parent Q | cited (11.11(b)) | the identities do not involve curvatures; cited on the same footing; VAL'd |
| (L) source instances | cites P1/P2's s values, Annals q | re-derives every reading, with uniqueness, for Annals q AND mirror q (P1m/P2m genealogy) |
| exclusion of reversed T5 pairs | dt1_z3 (Z1): they are not touching triples | Lemma 7.3 T5 is stated only for rotation pairs (referee_17 sec. 7.2), and the T5 face's parents are a clockwise pair of Q1 (11.5 P2 / referee_17 7.2) |
| VAL on real tiles | the 600 counts | 600 log, a full recompute at 600 with the actual slot i, and the 12,304 L27 chains to 1500 |
| mutation test | none reported | 8 / 8 |

The two proofs share P1/P2, P3/P4 (the face list), Proposition A's uniqueness, and Lemma 5.1. A false step in any of
these would hit both. Everything else is independent:
- the matching criterion;
- the mirror route;
- the use of input (a) and Lemma B versus Q/S pieces;
- the exclusion argument for reversed pairs.

## 7. Even-s T4 rows (L23 11.18's open family; L21 JC 2.34): the nesting lemma, and a conditional table

### 7.1 Statement of what remains

**NL(i, s).** Take a T4 instance at a generic Q (either orientation, stored labels) with s even. Then
Y = T_Q + i^s v_i0 = T_Q ± v_i0, which is not an L-translate. Write m = i - 1 and k = i + 1 (cyclic). Then the Q-cell
at x holding Y's squares is the figure tile

    c(i, 0) = R_m^2 = T_m^- - v_0k,      c(i, 2) = R_m^0 = T_m^+ + v_0k,

and it lies inside Y.
- This is the same cell for every circle and for BOTH orientations, in stored labels.
- It agrees with L23 M49's table: T3∓ ∓ v02, T1∓ ± (v01 + v02), T2∓ ∓ v01 for i = 1, 2, 3.

### 7.2 Conditional successor table [proved given NL] (`even_cond.py`)

**Given NL(i, s), the successor face is the unique face with:**
- a cell of X (its six pieces at 0);
- the cell c(i, s);
- Z's cell, which is exactly one cell by input (a), for every s.

This is an identity computation, in the same style as (S). Proposition A applies: its local hypothesis at Y is NL, at X
it is Def. 7.1, and at Z it is input (a) with Lemma B. X and Z alone leave 2 or 3 candidate faces; NL selects one.

`even_cond.py sym` (log `even_cond_sym.log`): PASS, exactly one face per type.

| Q | i | s = 0 | s = 2 |
|---|---|---|---|
| Annals | 1 | (T1+, T1-@(0,1), T3-@0) | (T1+, T1-@(0,1), T3+@(0,1)) |
| Annals | 2 | (T1+, T1-@(1,1), T2+@(1,1)) | (T1+, T1-@(1,1), T2-@0) |
| Annals | 3 | (T2+, T2-@(-1,0), T3+@(-1,0)) | (T2+, T2-@(-1,0), T3-@0) |
| mirror | 1 | (T1+, T1-@(1,1), T2-@0) | (T1+, T1-@(1,1), T2+@(1,1)) |
| mirror | 2 | (T1+, T1-@(0,1), T3+@(0,1)) | (T1+, T1-@(0,1), T3-@0) |
| mirror | 3 | (T2+, T2-@(-1,0), T3-@0) | (T2+, T2-@(-1,0), T3+@(-1,0)) |

Mirror faces are named as in `annals_succ.faces`: the Annals name of the φ-image.

**VAL, `even_cond.py val 600` (log `even_cond_val600.log`): PASS, all 3,400 even-s rows.** The checks are gated for
non-vacuity: all 12 (orientation, i, s) types occur, with 206 to 334 rows each.
- (V1) Y's squares at x lie in c(i, s): 3,400 / 3,400.
- (V2) NL, c(i, s) ⊆ Y: 3,400 / 3,400.
- (V3) The conditional face equals the matched canonical successor: 3,400 / 3,400.

Mutant (`--mutate`, the NL cell using v_0(i+2)): V1, V2 and V3 each fail 960 / 960 at c <= 300
(log `even_cond_mut300.log`).

**What this pins down.**
- For even-s rows, the face identity of the successor reduces EXACTLY to NL. Everything else is identities.
- L21's JC 2.34 additionally needs CANONICAL nesting of f's source triple into Def. 9.3 pieces of Y. The face alone does
  not give that.

### 7.3 Time-boxed attack on NL by depth-2 identities: does NOT close (`nest_depth.py`, log `nest_depth_600.log`)

**What would have counted as closing it.** A labelled matching, FIXED per type, that realises c(i, s) as a union of
pieces of Y's Def. 9.3 tree. Each piece of c would have to equal a Y-piece at a fixed label path.
- Equality of same-circle placements is the only containment that is a linear identity.
- Containment of an L-cell in a non-L-translate is not a linear-identity question.
- Depth 1 already fails (L23 M49, `annals_r2_nest.log`).

**Finding (real tiles, c <= 600).**
- **The C3 / C2 cells (i = 1 at Annals Q; i = 3 at mirror Q).** In most rows c EQUALS a single piece of Y's tree, but at
  depth 3 to 10, along a path that varies with the circle:
  - 60 distinct label paths for one Annals type, and 116 for one mirror type;
  - the path always descends through rank-1 pieces (into the largest-curvature parent) T1±, with a circle-dependent
    ± sequence, and ends at the P3 (resp. P2) tile.
- **The depth grows with c0.**
  - Y-depth max: 6 for c0 < 150, 8 for c0 < 300, 10 for c0 < 600.
  - c-depth up to 6 for the C2 cell.
  - For the straddling C1 cell (i = 2), the c-side depth runs from 2 to 9 and grows with c0 in the same way (scratch
    run).
- **Obstruction, precisely.** All rows of one type have the same linear data: every identity of (S)/(L) is the same.
  Yet the piece-level realisation of c ⊆ Y differs between them, with depth unbounded in c0. Two examples from one type
  (Annals, i = 1, s = 0): the label paths `T1+ T1- T1+` (depth 3) and `T1+ T1+ T1+ T1- T1+` (depth 5). Both are
  rank-1 descents, and both end at the same cell.

  So NO finite table of linear identities at any fixed depth proves NL. The orchestrator suggested looking for a pair
  of parameter points with the same linear data but different containment. There is none here: containment holds in
  every row (3,400 / 3,400), and only its realisation varies.

**What a proof would need instead.** An induction along the rank-1 descent: the chain of largest-parent pieces, which
is the run of ancestors tangent to P3. Its state would be the "relative offset type" of (current Y-piece, c). Each step
would be a P2-type identity, via the inverse forest step in the current circle's own parameters.
- That is a finite automaton only if the relative offset stays in a finite set of linear forms. I did not test this; it
  needs a symbolic genealogy along the descent.
- Estimate: 1 to 2 days to set up and test. The outcome is uncertain.
- Even if it succeeds, it proves NL (the face), not canonical source nesting (JC 2.34).

### 7.4 Data probe: is the rank-1-descent induction viable? (`nl_descent.py`, logs `nl_descent_300.log`, `nl_descent_600.log`)

**Verdict: FINITE on the generic part, NOT closed at the exits.** This is a probe, not a proof.

**Scope.** The probe covers 4 of the 12 even-s types: (Annals, i = 1) and (mirror, i = 3), each with s = 0, 2. These are
the types where c usually EQUALS a single Y-piece. The other 8 (the C2 cell at Annals i = 3 / mirror i = 1, and the
straddling C1 cell at i = 2) were not probed. For them, c must first be decomposed (sec. 7.3).

**State and steps.** The state is d = cent(c) − cent(A), as an exact linear form a·V21 + b·V32 in the current tile
A's stored parameters.
- The initial state comes from Def. 7.1 / e.leftdecomp.
- A step into A's T1^σ piece is three operations:
  - subtract σ·w_1;
  - apply L23 P2's inverse forest step, v21 = U21 − i·U32, v32 = U32;
  - cyclically rotate to the new circle's stored labels, by r ∈ {0, 1, 2}, read from the circles.
- **Every step is validated**: the form evaluated at the real circle equals the real offset. This holds on 1,180 / 1,180
  steps at 300 and 4,736 / 4,736 at 600.

**Numbers.**

| | c0 <= 300 | c0 <= 600 |
|---|---|---|
| rows (4 types) | 296 | 1,032 |
| distinct states | 6 | **6** |
| distinct (state, σ, r) transitions, including terminal moves | 20 | **20** |
| next state a function of (state, σ, r) | yes | yes |
| σ (the piece entered) a function of the state | yes, no state uses both signs | yes |
| a step into a non-rank-1 piece before the end | 0 | 0 |
| descents ending with c EQUAL to a piece | 236 | 712 |
| descents leaving the single-piece regime (c straddles A's pieces) | 60 | 320 |

- **The six states**, in closed form: d = ±((1+i)/2)·v, with v ∈ {v21, v32, v13} of the current circle. That is,
  ± (1+i)/2 times one of its three parent-pair vectors. The count does not grow from 300 to 600, while descent lengths
  grow from 2-6 to 2-9 rank-1 steps.

**The terminals are NOT generic identities.**
- All 712 equality terminals occur at the c0 = 4 root (4; U, U', L), with c a unit square:
  - 356 at the root (4, (7, 4)) and 356 at (4, (1, 4));
  - the final piece is slot 1 in 356 rows, slot 2 in 174, slot 3 in 182.
- At the root, d − σ·w_j is a NONZERO form that vanishes at the root's own degenerate parameters (the line parent).
  So the base case is a finite evaluation at the two root quadruples, the same ROOT4 R20 closed. It is not an identity.

**What would grow / stay open.**
- The 320 straddle exits. The descent reaches a tile A in which c lies but crosses A's pieces. At 600 these A are:
  - Ford: 232 rows, with c of curvature 4 or > 4;
  - Diamond: 68 rows;
  - generic with one unit parent: 20 rows. These appear at 600 and not at 300, so they are inside the generic regime.
- Only 2 automaton states occur at straddle points. But continuing needs c's OWN decomposition against A's pieces, at
  Ford/Diamond A (11.14/11.15 base families: Ford by q, Diamond by k) and at those 20 generic A. That second phase was
  not probed, so its finiteness is unclear.

**If built, the induction would need:**
- (a) the 6-state / 20-transition table. Each transition is a composition of Def. 7.1 offsets, P2's inverse forest step
  and a cyclic relabelling, so about 20 P2-type identities. They are computed symbolically in the probe already.
- (b) a finite root check: 2 quadruples x the reachable (state, j, σ).
- (c) the straddle exits: a containment argument for c inside a Ford / Diamond / unit-parent tile A, uniform in the
  family parameter. This is not an identity table, and it is the real remaining work.
- (d) the 8 unprobed types (C2 / C1 cells), where c is not a single Y-piece.
- Even when complete, this gives NL (face identity), not the canonical source nesting JC 2.34 needs.

## 7.5 L21 JC 2.49's [cert] input: on even-s T4 rows the successor face is a Claim-7.5 face [proved] (`p4face.py`)

**The input as L21 uses it** (JC 2.49, after Lemma C' of 2.47; `lines/L21/p4plus.py`).
- W is the two-square T_Q-translate: Y, or X; W = X if Z owns two squares.
- In W's frame, Lemma C' gives:
  - x = ρ(f) + λ for a face f of the complex centred on W. That complex is K, or K_σ = σ(K) when Z is a full T1+.
  - Exactly three cells at x, one per source member.
  - The W-cell is one of W's pieces at L-offset 0, and the Z-cell is Z itself.
- **Input:** f is one of the 8 Claim-7.5 faces of G (resp. G_m, or their σ-images). It is never one of the 4 P2 faces:
  T-only± (T1±, T2±, T3∓), or overlap± (T1+, T1-, T2±).
- This must hold in the X-centred and the Y-centred readings.

**Proof** (no NL, no third-member nesting, no vertex positions).
- **(F) Combinatorial.** The 4 P2 faces are exactly the faces of G whose three cells sit at ONE common L-offset (all
  "@0"). Every Claim-7.5 face uses two different offsets.
  - φ acts on offsets by the linear map M, and σ by negation. Both fix 0, so the property transfers to G_m and to the
    σ-images. Checked on all 4 complexes: {G, G_m} x {K, K_σ}.
- **(Z) Identities.** Z's L-offset μ in W's frame is NONZERO for every even-s type (i = 1, 2, 3; s = 0, 2):
  - X-centred: Z − X = i^s (v_i0 + v_0i)/2;
  - Y-centred: Z − Y = i^(s+2) (v_i0 − v_0i)/2.
  - By input (a), re-derived here as exact identities, Z = T_i^σ' + μ with μ an integer L-vector, and in all 12 cases
    μ ∈ {±(0,1), ±(1,1), ±(1,0)}.
- **Conclusion.** f + λ contains a cell at offset 0 (W's) and a cell at offset μ ≠ 0 (Z's). So f is not a common-offset
  face, i.e. not a P2 face. ∎

**Scope.**
- Annals and mirror q and Q, and one-unit-parent Q: the identities do not see curvatures.
- Terminal rows (Q Ford, Diamond, or the c0 = 4 root, ROOT4) have no successor face, so the statement is vacuous there.
  There are 1,640 such even-s rows at 600 and 4,256 at 1500.
- Inputs: input (a) (L23 11.18 M48, re-derived) and the face list (P3/P4). Lemma C' itself is L21's.

**Gates.**
- `p4face.py sym` (log `p4face_sym.log`): PASS.
  - (F) holds on all 4 complexes.
  - (Z) holds on all 12 (reading, i, s) types.
  - The faces through a W-cell at 0 and Z's cell are all Claim-7.5 in every (complex, reading, type), with a
    non-empty candidate set each time.
- Mutant `--mutate`, which forces μ = 0: P2 faces become admissible, and 60 checks FAIL (log `p4face_mut.log`).

**VAL on real tiles** (`p4face.py val 600 / 1500`, logs `p4face_val600.log`, `p4face_val1500.log`): PASS.
- The three Q-cells at x are read directly, in the X- and Y-centred K and K_σ.
  - The face is Claim-7.5 on 3,400 / 3,400 rows at 600 and 14,200 / 14,200 at 1500, in all four readings.
  - All 12 (orientation, i, s) types occur in every reading.
  - Witnessed classes: the six faces (T1+, T1-@(0,1), T3±), (T1+, T1-@(1,1), T2±) and (T2+, T2-@(-1,0), T3±). The two
    T5 faces are Claim-7.5 faces too, but they do not occur at even s.
- The X-centred K face equals annals_succ's matched canonical successor on every row.
- **Against L21's p4plus.** I recomputed (P4+) on every (circle, face) row, with the logic copied from
  `lines/L21/p4plus.py`.
  - The totals match L21's logs: 10,080 at 600 and 36,912 at 1500, all 2-1-1.
  - Each even-s successor (Q, f) was linked to its p4plus row: 3,400 / 3,400 and 14,200 / 14,200 are 2-1-1 with a
    FULL-piece two-square source. These are the rows where JC 2.49's (P4+) argument for the 8 faces applies.
  - L21's logs are aggregated, so "row by row" means against the recomputed rows. The aggregates are identical.

**Consequence for JC 2.49.** Its one [cert] input is now proved. So 2.34 on even-s T4 rows holds given:
- Lemma C' (L21; 6.1-EDGE, (F2), annals_r2_sym, Lemma 9.5, H4);
- P1/P2;
- Lemma 7.3 T4/T5 at level Q;
- the inputs above.

This rests on L21's audit that 2.34's consumers never read the third member as an actual piece.

## 9. Non-circle Hessians of L29's catalogue: tangency points and "other" (pre-registered: `PREREG_noncircle.md`, 5751bd9)

Script `noncircle.py` (logs `noncircle_4800.log`, `noncircle_3001.log`); controls `noncircle_control.py` (log
`noncircle_control.log`). Data: L29's committed true-patch records w4800 / w3001 (exact integer functions; owner maps),
read-only. Packing circles: annals_odo, K = 400, both sides, plus the unit circles. Everything exact.

**Data scope.**
- The 7801 catalogue is a summary only (`gen_catalog_7801.txt`), and re-segmenting 7801 here is too slow. I have asked
  L29 for a dump; when it arrives the tests rerun unchanged.
- The "non-unique patterns at 6 Hessians" do not occur in the w4800 / w3001 data: every tangency Hessian has exactly
  one record. They are therefore not addressed yet; this also awaits L29's list.

| W | tangency Hessians (cells, share of patch cells) | other Hessians (cells, share) |
|---|---|---|
| 4800 | 38 (57,734; 0.852%) | 15 (14,337; 0.212%) |
| 3001 | 19 | 19 |

### 9.1 Tangency points: the pre-registered rank-1-limit hypothesis is FALSE

**T2 hypothesis:** F_t = F_C∘τ − φ(v·x) + affine, for a packing circle C through t, where A_C − A_t = κ v vᵀ.
- **Result: FAIL on 38 / 38 (4800) and 19 / 19 (3001).** No (C, τ) passes, for any circle whose pattern is available.
  - At 4800, 37 circle checks had no pattern available: curvature 49 to 153, not in that catalogue.
  - Every tangency Hessian has at least one testable circle.
- **Gates.**
  - G1 (a circle NOT through t): 0 passes.
  - G2 (v -> w mutant): 0 passes.
  - Positive control: F' := F_C − ⌊(v·x)²/2⌋ is found at τ = 0 only, for 12 / 12 (circle, v) pairs, and its v -> w
    mutant fails (`noncircle_control.py`). So the test is sound and not vacuous.
- **Verdict.** A tangency pattern is NOT "a neighbour circle's pattern minus a one-dimensional function". The
  pre-registered T criterion fails. The diagnostic min-form test was not run: with φ free it is not an exact identity
  test without further input.

**T1, with one deviation.** The circles through t number 2 in 32 cases and 1 in 6 cases (4800).
- The 6 one-circle cases are tangency points with a band LINE (x = 0, ±2). Lines were not in the pre-registered
  object list.
- At t on x = 0, the "two" circles found are one circle and its mirror image across the line x = 0. The tangent
  objects are that circle and the line.

**Exploratory finding (not pre-registered): exact, 38 / 38 and 19 / 19.** The two tangent objects (circle or line) at t
have curvatures c1, c2, with a line counting 0. In every case:
- **det Λ_t = c1 + c2**;
- (c1 + c2)·t is integral.

So t behaves as a degenerate circle in LPS's own parametrisation: curvature c1 + c2, w = w1 + w2, radius 0. Examples:
33 + 88 = 121; 9 + 153 = 162; 4 + 76 = 80; a circle of curvature 64 tangent to the line x = −2 gives 64.

This points to the construction: build the odometer of the degenerate data (c1 + c2, w1 + w2) directly, e.g. as the
limit of the chain of circles tangent to both C1 and C2, whose curvatures grow quadratically toward t. I did not do
this. It is the natural next test.

### 9.2 "Other" Hessians: classification as pre-registered, plus a structural identification

**Pre-registered classes (first rule wins).**

| class | 4800: Hessians (cells) | 3001: Hessians (cells) |
|---|---|---|
| O1 rank-1 relative of a packing circle | 0 (0) | 0 (0) |
| O2 wall-touching | 8 (8,003) | 8 (5,664) |
| O3 band-adjacent | 0 (0) | 0 (0) |
| O4 genuinely new | 7 (6,334) | 11 (10,006) |

**Exploratory, exact.** 33 of the 34 "other" Hessians (14 / 15 at 4800, 19 / 19 at 3001) are **negative-radius twins
of packing circles**: A = A_C − r_C·I for a packing circle C. Equivalently, they have C's centre and radius −r_C.
- Every such C is in annals_odo's enumeration.
- det Λ = c0(C) in every case.
- The O2 twins are twins of Ford-type circles touching the band lines: c0 = 81, 100, 121, 144.
- The twin's pattern is NOT C's pattern under translation, the 8 square symmetries, or complement e -> 3 − e. Checked
  where C's pattern is available. The lattices differ, with equal determinant.

So, under the walls rule, the "genuinely new" O4 Hessians are one structured family: negative-radius twins of packing
circles. Their patterns still come from data. A construction (an odometer for the twin data (c0, w, radius −1/c0)) is
the open item.

**The one unexplained Hessian:** (1/19, 113/57, −24/19) at 4800, with r = 2/57 and 709 cells. Its O1 test against the
internally tangent circle c0 = 16 is VOID (all 16 τ pass), so it is classified O4. It is not a twin.

### 9.2a W = 7801 (L29's dump, 529a417): same results (`noncircle_7801.log`)

Tangency points: 96 Hessians, 170,018 cells (0.956%).
- The pre-registered T2 fails on 96 / 96.
- G1: 0 passes. G2: 0 / 133.
- 49 circle checks had no pattern available.
- Exploratory: det Λ_t = c1 + c2 on 96 / 96. There are 19 line cases.

Other: 18 Hessians, 19,564 cells (0.110%).
- Pre-registered classes: O2 8 (5,593 cells), O4 10 (13,971 cells).
- 17 / 18 are negative-radius twins of packing circles.
- The exception is (20/19, 56/57, −24/19), r = 2/57, 904 cells. It is internally tangent to the packing circle
  c0 = 16, and its T2 test is VOID. It is the mirror counterpart of 4800's unexplained (1/19, 113/57, −24/19). Both
  belong to the family of sec. 9.4: circles inside a packing disk.

### 9.4 Circle Hessians missing from annals_odo (pre-registered: addendum A, 6075d27) (`missing_circles.py`, log `missing_circles.log`)

Run from `lines/L32` on a clean checkout: `python3 missing_circles.py ../L29/data ../L23` (gencat is read from
`../L29/results/gencat_7801.txt`; optional 3rd argument overrides it). Log reproduced byte-identically this way.

L29's `gencat_7801.txt` lists 6 (not 9): curvatures 36, 48, 50, 60, 78, 102, with 708 to 1,183 cells each, 5,645 cells
in total.

**Pre-registered result: PASS, membership decided for all 6.**
- (M1a) None is in annals_odo's enumeration at K = 2000, both sides, all vertical images.
- (M1b) Each lies INSIDE a packing circle C, internally tangent to it. Packing circles have disjoint interiors, so this
  is a proof that M is not a packing circle.

| M | curvature | inside C (curvature) |
|---|---|---|
| (1/51, 203/102, −22/51) | 102 | 49 |
| (33/26, 29/39, −19/13) | 78 | 33 |
| (2/3, 27/20, −1/2) | 60 | 24 |
| (1, 51/50, −12/5) | 50 | 25 |
| (1, 49/48, −7/4) | 48 | 16 |
| (1, 37/36, −1/3) | 36 | 9 |

So the cause is "another object", not the vertical-period reduction and not a missing generator. Each is a circle
inside a packing disk; its Hessian is a rank-1 relative of a packing circle, A_C − A_M = κ v vᵀ.

**(M2) The rank-1 identity F_M = F_C∘τ − φ(v·x) + affine: FAIL 5, VOID 1.** The same negative result as for the
tangency points.

**Exploratory structure.**
- Each M touches C at a point where C is tangent to another packing object: circle c0 = 4 or 12, or the line x = 0.
- The curvature rule c_M = 2 c_C + c′ holds in 4 / 6: 102 = 2·49 + 4, 78 = 2·33 + 12, 60 = 2·24 + 12,
  50 = 2·25 + line. It fails for 48 (C = 16) and 36 (C = 9). Not resolved.

### 9.5 Non-unique patterns (`nonunique_xw.py`, log `nonunique_xw.log`)

The "6 Hessians with non-unique patterns" are L15's (NOTES milestone 1: 6 patches; final: 27 patches over 19 widths,
all at tangency points).
- L15 never logged which ones: `patterns.py` only prints NONUNIQUE.
- L29 finds 0 within 7801.

What I can test is the three dumps at hand. Across W = 3001, 4800 and 7801, all 50 non-circle Hessian classes with
several patches carry the SAME Laplacian pattern up to translation.
- Control: 63 / 63 pairs of inequivalent Hessians with equal period box compare as different.
- 39 pairs were excluded as equivalent by construction. Integer harmonic quadratics, (X(X−1) − Y(Y−1))/2 and XY,
  shift A by diag(1, −1) resp. c by 1 without changing the Laplacian. The rest are c -> −c, with a reflection-symmetric
  pattern.
- Caveat: this equivalence may also explain some of L15's "non-unique" counts. If L15 keyed patterns by exact A, two
  equivalent Hessians would compare as two catalogue entries and would not count as non-unique. So their 27 are not
  that. Pinning them down needs L15's segmentation at the widths where they occur (4800-4804, 6000, ...).

### 9.3 Status

- **Tangency points.** The pre-registered "rank-1 limit" hypothesis is refuted, gated and controlled. Exact structure:
  degenerate circles (c1 + c2, w1 + w2). Their patterns are not yet constructed.
- **Other.** 33 / 34 are identified as negative-radius twins of packing circles (exact data, det = c0). Their patterns
  are not constructed. 1 is unexplained.
- **Both remain walls** (data-sourced patterns) until an odometer construction for degenerate and twin data exists. The
  structural identification says exactly WHAT has to be constructed.

## 10. Obstacle construction of tangency points, twins and the internally-tangent family (pre-registered: `PREREG_construct.md`, 168e292)

Construction (`construct.py`): for A, u_{beta,gamma} = least integer u with Lap u <= 3 and u >= q_A + beta.x + gamma,
solved on the torus Z^2/Lambda_A by Kleene iteration (L29 Thm 4). P(A) = set of Laplacian patterns over all phases
(beta classes mod Z^2 + A Z^2, gamma over the thresholds {frac(-Q_0)}). Success = the data Laplacian equals a member of
P(A) under translation and the 8 symmetries, on every patch of the class.

### 10.1 Deviation from the pre-registration: the divergence cap

- **Stated as reported to the orchestrator:** the divergence cap was lowered from 10^6 to 20*det + 100, for speed. The
  max w over all converged solutions was 23/8 (3001: 22/9, 4800: 23/8; at 7801 it is 28/9).
- **Why it cannot change any outcome.** (i) Every tested phase of every tangency / twin / other / missing-circle Hessian
  at 3001, 4800 and 7801 converged (`diverge=0` on every row of `construct_*.log`, `construct_missing.log`). The Kleene
  iteration is deterministic and monotone (w only increases), so a converged run never came near the cap (max w <= 28/9
  vs cap >= 20*det + 100 >= 120), and any cap >= max w, 10^6 included, yields the identical w and hence the identical
  pattern. No phase was cut off, so no member of P(A) is hidden; this covers the 11 |P| = 2 Hessians at 3001. (ii) Mutant runs
  (Lap <= 2) cannot be affected either. For the 5 control circles (r > 0, tr A > 2) they diverge under any cap: over a
  period sum Lap w = 0, but a solution needs Lap w <= 2 - tr A < 0 everywhere. For the per-Hessian mutant (M') on
  tangency points (2 - tr A = 0) and twins (2 - tr A > 0) divergence is not guaranteed, and does not matter: any mutant
  pattern has Lap u <= 2 everywhere, and every tested data pattern contains the value 3 (checked: 211/211 records), so (M') can never match under any
  cap.

### 10.2 Results (pre-registered tests T and W)

| | 3001 | 4800 | 7801 |
|---|---|---|---|
| (C) control, circle Hessians | 10/10, all \|P\| = 1 | 20/20, all \|P\| = 1 | 10/10, all \|P\| = 1 |
| (M) mutant Lap <= 2 | 0/5 | 0/5 | 0/5 |
| **T tangency** (every patch) | **19/19 PASS**, 19,180 cells (0.750%) | **38/38 PASS**, 57,734 (0.852%) | **100/102 FAIL**: 165,187 / 170,018 cells (0.929% of 0.956%) |
| **W twins** (every patch) | **19/19 PASS**, 15,670 (0.613%) | **14/14 PASS**, 13,628 (0.201%) | **17/17 PASS**, 18,660 (0.105%) |
| other | - | (1/19, 113/57, -24/19): in P(A), 709 cells | (20/19, 56/57, -24/19): in P(A), 904 cells |

- `construct.py` tested only the largest patch per Hessian; that does not meet "every patch", so
  `construct_allpatches.py` reruns every record. At 3001 / 4800 every Hessian has one patch; at 7801 ten more tangency
  patches (of multi-patch Hessians) are tested and all ten match. Cell totals now equal the pre-registered ones.
- **T fails at 7801 on 2 Hessians**, ids 936 A = (25/24, 23/24, -19/24) (det 288, 3000 cells) and 916 A = (35/26,
  17/26, -27/52) (det 208, 1831 cells). Reported as FAIL; the pre-registered claim "every tangency Hessian's data pattern
  is in P(A_t)" is false at 7801.
- **Exploratory diagnosis of the 2 failures** (`construct_fail7801.py`, post hoc, not a rescue of the verdict):
  - These are the only 2 of 1,192 Hessians (219 + 370 + 603 at 3001 / 4800 / 7801) whose fitted F has a periodic
    Laplacian outside [0, 3] (values -1 and 4). L29's fit is exact on owned cells, so the extension off the patch is
    unconstrained there.
  - On owned cells whose 4 neighbours are owned (Laplacian is true data), values are in 0..3 and cover 285/288 resp.
    200/208 residues. The best phase and alignment still differ on 6 resp. 28 such cells, all at taxicab distance 2-3
    from an unowned cell; every cell at distance >= 4 matches. So the disagreement is a boundary layer of the patch,
    not the deep interior. Whether those patches are non-least near their boundary (environment-forced) or segmentation
    assigned transitional cells to them is not determined.
- Coverage of the pre-registered classes: tangency 0.750% / 0.852% / 0.929% (of 0.956%), twins 0.613% / 0.201% / 0.105%
  of owned cells at 3001 / 4800 / 7801.

### 10.3 Gates (V) and (M') (`construct_gate.py`)

- (V): for each tested Hessian, up to 6 other catalogue Hessians of equal det that are not equivalent (harmonic shift
  a -> a + n, c -> c + m with a + b fixed, plus reflection c -> -c and transposition a <-> b) are constructed; the data
  pattern must be in none of their P. (M'): the per-Hessian mutant (RHS_CAP = 2) must not construct the data pattern.
- First version missed reflection / transposition in the equivalence and showed false V hits for mirror pairs such as
  (2, 0, -5/12) vs (2, 0, -7/12); fixed (7b7dbf6) and rerun.
- Result: `# GATES PASS` at 3001, 4800, 7801. V hits 0 and M' 0 in every class. (V) had at least one equal-det
  comparator for 16/19 tangency and 13/19 twins at 3001, 32/38 and 14/14 at 4800, 83/96 and 17/17 at 7801, 1/1 other at
  7801; the rest have no equal-det non-equivalent Hessian in the catalogue, so (V) is vacuous for them (stated, not
  hidden).

### 10.4 Phase selection when |P(A)| = 2 (`twin_phases.py`)

- Every |P| = 2 case among tangency / twin / other is a twin: 11 at 3001, 13 at 4800, 15 at 7801. Tangency points and the
  two "other" Hessians have |P| = 1 everywhere.
- **beta class:** always exactly 1 class mod Z^2 + A Z^2. It cannot distinguish the matching phase.
- **gamma threshold:** the two patterns split the gamma thresholds unevenly (e.g. 31 : 1, 8 : 48). Rule read off 3001
  (11/11): the data pattern is the majority gamma-class. **Held out:** 13/13 at 4800, 15/15 at 7801. Tested, but with no
  mechanism; ties never occurred.
- **Data's own phase:** with beta_data and gamma* = gamma_data + min p (the obstacle touching the data), the least
  solution equals the data pattern in 39/39 cases. Consistent with the data being the least solution of its own obstacle,
  which is what the construction assumes; it does not say why that phase is the majority one.
- **Position relative to the neighbouring circles:** see 10.8 (does not select).
- Two missing circles at 7801, (1, 49/48, -7/4) and (1, 37/36, -1/3), also have |P| = 2 (both constructed). They are not
  in the held-out set; the majority rule is untested on them.

### 10.5 Internally-tangent family: the 6 missing circles and the 57/2 Hessian (`construct_missing.py`)

Run from `lines/L32`: `python3 construct_missing.py ../L29/data` (gencat from `../L29/results/gencat_7801.txt`;
optional 2nd argument overrides it). Log reproduced byte-identically from a clean layout.

- 6/6 missing circles at 7801 are in P(A) (single patch each): (1, 49/48, -7/4) |P| = 2, (1, 37/36, -1/3) |P| = 2,
  (1, 51/50, -12/5), (1/51, 203/102, -22/51), (33/26, 29/39, -19/13), (2/3, 27/20, -1/2), each |P| = 1.
- 57/2 Hessian: (1/19, 113/57, -24/19) at 4800 (709 cells) and (20/19, 56/57, -24/19) at 7801 (904 cells) are in P(A),
  |P| = 1. **Reported as unexplained, as pre-registered:** the construction reproduces the pattern from A, but why this A
  occurs (it is not a packing circle, twin or tangency point) is not explained.
- (V) / (M') were not run on the 6 missing circles separately (they are circles and outside the gate script's classes).

### 10.7 The 2 failures at 7801 decided: a real boundary layer (pre-registered: `PREREG_local.md`, 142ef00; `local_fail7801.py`)

- Classification: both are tangency points of two packing circles (L32 sec. 9 / L29 catalogue): id 936
  (25/24, 23/24, -19/24) = tangency of circles 84 and 204, id 916 (35/26, 17/26, -27/52) = tangency of 24 and 184;
  det = c1 + c2 in both. Distance to the nearest packing circle: 0 (the point lies on both tangent circles).
- Local least solve on Omega = owned cells, with U* (L29 `common29.load_identity(7801)`, read-only) as the Dirichlet
  environment: L_U* = U* on every cell of Omega for both patches, including the 6 + 28 mismatch cells -> **O1**. As
  pre-stated, this was forced by theory (U* globally least; min of two Lap <= 3 functions is Lap <= 3), so it is a
  consistency check.
- Discriminating parts:
  - (R) the torus residues of the mismatch cells (2 resp. 7) occur at no deep cell (distance >= 4); deep cells see only
    266/288 resp. 164/208 residues. The patches are too thin to contain every residue in their interior.
  - (P) with the transported best-phase periodic least solution u'' as environment (exact harmonic/affine fit on 1753
    resp. 712 deep cells), the same local solve returns u'' exactly.
  - U* - u'' = +1 on 3 resp. 16 cells of Omega, all at distance 1-2 from an unowned cell; 0 elsewhere.
- Gates: (C) 3/3 passing tangency patches reproduced; (M) Lap <= 2 changes 2995 resp. 1822 cells; (N) L_U* and L_u''
  differ on 3 resp. 16 cells. `# GATES PASS`.
- **Verdict:** the disagreeing cells are genuinely in the patch (the patch formula holds there, and they are least for
  their true local problem). The surroundings raise them by 1 relative to the periodic least solution. The periodic
  construction is what is wrong on these cells; T as stated fails for these 2 patches. Not a segmentation artefact.

### 10.8 |P| = 2 phase choice vs position (pre-registered: `PREREG_side.md`, 63be871; `twin_side.py`)

- Parent circles are not a usable reference (descriptive): parent patches lie hundreds to thousands of cells from the
  twin, and at 3001 most twins have no parent patch. Twins do come in mirror pairs (A, reflection A') placed on either
  side of a line; side S = sign of the displacement from the partner.
- 3001: 5 of 11 in pairs; both sides take the majority class -> rule H_maj (H_pos refuted at 3001).
- Held out: 4800 (4 of 13 paired) and 7801 (8 of 15 paired): both sides present (N1), no ties (N2), equal threshold
  splits within each pair (N3, the reflection maps phases to phases), data = majority on both sides -> **PASS for
  H_maj**. All unpaired twins are majority too.
- Caveat: equivalence under the harmonic shift lets a few Hessians pair with two partners (e.g. (0, 199/100, -3/10) at
  3001 sits on side +1 in one pair and -1 in another). Irrelevant to the verdict, since every member is majority.
- Process note: the side test's results came 41 s after its prereg commit (63be871). It is a cheap test, but the
  short interval is stated here.
- **Verdict:** position (side of the mirror line) does not select the phase; the majority class is chosen on both
  sides. Why the majority gamma class is the realized one remains unexplained. (It is consistent with the data being
  the least solution of its own phase, 39/39, sec. 10.4; the own phase simply always falls in the majority class.)

### 10.9 H_least: is the realized phase the lower one? (pre-registered: `PREREG_last.md` (1), d81be0e; `excess_cmp.py`)

- N1 (excess over the obstacle, e_gamma = u - Q): every majority-minority pair is **incomparable** pointwise, at all
  widths (1830 / 2124 / 2044 pairs; 11 / 13 / 15 Hessians). Rule read off 3001: incomparable; held out 4800, 7801:
  incomparable.
- N2 (gamma + w_gamma, same affine part): every pair is comparable, but only because least solutions are monotone in
  gamma (gate (C): 1384/1384 consecutive pairs). The N2 order is the gamma order and carries no further information.
  Both directions occur within almost every Hessian, so per Hessian it is incomparable; 2 Hessians at 4800 and 1 at 7801
  are "reverse" (every minority gamma below every majority gamma). Verdict: incomparable at every width.
- **H_least is not supported**: the realized phase is not the pointwise-lower one in either normalization.
- Pre-registered secondary statistic: the majority class has the LARGER mean excess in 39/39 Hessians (e.g. 1.094 vs
  0.762). Reported, not used for a verdict; it points the opposite way to H_least. The majority mechanism remains open.

### 10.10 Boundary-layer scope (pre-registered: `PREREG_last.md` (2), d81be0e; `boundary_scope.py`)

| | tangency patches | constructible | U* - u'' != 0 | identical | too thin (no deep cell) |
|---|---|---|---|---|---|
| 4800 | 38 | 38 | 0 | 38 | 0 |
| 7801 | 102 | 101 | 2 (ids 936, 916) | 99 | 1 (id 577, 0 deep cells; Lap matches on all interior cells) |
| circles, 10 largest per width | 20 | 20 | 0 | 20 | 0 |

- **Outcome S "special"** at both widths (0/38, 2/102, far below half). The only patches with any U* - u'' != 0 are
  exactly the 2 T-failures; no passing patch has a hidden layer (a difference invisible to the Laplacian test).
- **Gates: `# GATES FAIL`, stated plainly.** (M) passed 10/10 (a (1,0)-shifted phase never fits the deep cells).
  (C) as written failed: it required nonzero U* - u'' at dist >= 2 for both known failures, but id 936's 3 differing
  cells are at dist 1 (916 has 4 at dist 2). The gate was mis-specified: a value difference at dist 1 produces the
  Laplacian mismatch at its dist-2 neighbour, so "T-visible" means a Laplacian mismatch at dist >= 2, not a value
  difference there. The positive control's intent (the analysis detects the known failures) is met: both show
  nonzero U* - u'' (3, 16 cells) and Laplacian mismatches at dist >= 2 (6, 28). Because the pre-registered gate failed,
  the S verdict is reported as conditional on this post-hoc corrected control. The same mis-specification affects the
  "only at dist 1 / at dist >= 2" split in the log (936 counted as dist-1-only although it is T-visible).

### 10.6 Not done

- L15's 27 non-unique patches (priority 4): patterns.json.gz stores one canonical pattern per Hessian, so the competing
  patterns are not available without resegmentation, which was ruled out. Not cheap; not done.
- Neighbour-circle position for phase selection: done in 10.8 (side of the mirror line; position does not select).

## 8. Files

- `dt2b_sym.py`, `dt2b_sym.log`: the identity tables (S), (L), (C). `# RESULT PASS`, 73 checks. It runs in about 1.5 s
  and needs sympy.
- `dt2b_mut.py`, `dt2b_mut.log`: the mutation test, 8/8.
- `dt2b_cmp.py`, `dt2b_cmp.log`: the comparison with `lines/L27/dt2b_sym.py`. It takes the file's path as an argument and defaults to `../L27/dt2b_sym.py`.
- `even_cond.py` (logs `even_cond_sym.log`, `even_cond_val600.log`, `even_cond_mut300.log`): the conditional even-s table and its VAL. `nest_depth.py` (log `nest_depth_600.log`): the negative depth measurement for NL.
- `nl_descent.py` (logs `nl_descent_300.log`, `nl_descent_600.log`): the rank-1-descent probe (sec. 7.4).
- `p4face.py` (logs `p4face_sym.log`, `p4face_mut.log`, `p4face_val600.log`, `p4face_val1500.log`): JC 2.49's input proved (sec. 7.5).
- `PREREG_noncircle.md`, `noncircle.py`, `noncircle_control.py` (logs `noncircle_4800.log`, `noncircle_3001.log`, `noncircle_control.log`): non-circle Hessians (sec. 9).
- `missing_circles.py` (log `missing_circles.log`), `nonunique_xw.py` (log `nonunique_xw.log`), `noncircle_7801.log`: sec. 9.2a-9.5.
- `dt2b_val.py`: the VAL, modes `log`, `rows K`, `chains K`. Logs `dt2b_val_log600.log`, `dt2b_val_rows600.log`,
  `dt2b_val_chains1500.log`. It reads L23 `annals_succ` / `annals_odo` read-only, and its matcher is copied from L27
  `ydeep.py`.
- A bug fixed during the VAL: `annals_succ` reads `--unit` at import, and dt2b_sym imports it first, so the flag is
  now set explicitly. Without this, one-unit-parent Q were wrongly reported as out of scope. The logs are from the
  fixed version.
- `PREREG_construct.md`, `construct.py` (logs `construct_3001.log`, `construct_4800.log`, `construct_7801.log`), `construct_allpatches.py` (log `construct_allpatches.log`), `construct_gate.py` (logs `construct_gate_{3001,4800,7801}.log`), `construct_missing.py` (log `construct_missing.log`), `twin_phases.py` (logs `twin_phases_{3001,4800,7801}.log`), `construct_fail7801.py` (log `construct_fail7801.log`): sec. 10.
- `PREREG_local.md`, `local_fail7801.py` (log `local_fail7801.log`): sec. 10.7. `PREREG_side.md`, `twin_side.py` (log `twin_side.log`): sec. 10.8.
- `PREREG_last.md`, `excess_cmp.py` (log `excess_cmp.log`): sec. 10.9. `boundary_scope.py` (log `boundary_scope.log`): sec. 10.10.
