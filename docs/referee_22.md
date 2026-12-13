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
