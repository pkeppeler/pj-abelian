# Referee 20 (written by R19): Ford frame equivariance (L23 REPORT 11.16) and the double decomposition (REPORT 11.14)

Scope (docs/lines.md, "## R19"): two items, each with a verdict.
- Item 1: REPORT 11.16 (M44, 93a6d88), LAYOUT (i): the four frame classes, the class law CL, EQ, VAL; and L21's use of
  it in `lines/L21/c4z_derive.py` (JC.md 2.42).
- Item 2: the double-decomposition step of the Ford base table (REPORT 11.14, M41/M45) and the T6 checks that use it.

Tags: **[proved]** = a hand proof here or a sympy identity in positive symbols (all q); **[cert to K]** = checked on
real data to curvature K; **[cited]** = taken from Annals or from another line without re-proof.

Literature: arXiv was not reachable from this container (the host is not on the network allowlist), so I could not
read Annals 1309.3267v4 myself. Def. 7.1, Lemma 7.3 and Thm 7.4 are used **as L23 states them** (REPORT 5.5, 11.1,
11.14): cent(T_i^±) = cent(T0) ± (v_kj - i v_kj)/2 with (i, j, k) a rotation of (1, 2, 3), T_i^± a translate of the
parent tile T_{C_i}; Λ = span(v_i0). This is the same reading R16 used (referee_17 sec. 10.3).

## 0. Bottom line

| Item | Verdict |
|---|---|
| 1. FE (11.16), with L21's use | **PASS WITH FIX**. CL is proved for all q; the class law is right in all four classes, the reflection classes included. Two gaps in the write-up, both now closed here: (a) CL's premise ("the larger Ford parent is in slot 1") is asserted, not proved; proof in sec. 2.2. (b) EQ compares piece centres as *unsigned* multisets, so it cannot see the T^+/T^- labels, which 11.14 uses (R tiles, T6 (b)/(c), Q/S). A mutant that swaps every T^+ with T^- passes EQ. The signed statement, and the R/T4/T5 placements in both frame types, are proved here for all q (sec. 2.3). L21's copies are faithful and L21 stays inside the premise. |
| 2. Double decomposition (11.14) | **PASS WITH FIX**. The Q/S formula is right, with its labels, for all q and in all four classes: proved here symbolically from Def. 7.1 at C1 plus FE (sec. 3.2). It was [cert to 1500] only. The overlap claim is right (hand proof, sec. 3.3). The T6 checks are sound, but the cell argument (INV) as written does not cover the vertex-set inclusions (b), (c); both have two-line hand proofs for all q (sec. 3.5). Write-up fixes: stale form count, a VAL counter that does not count what 11.14 says, and a dead, buggy ε = +1 branch in VAL (harmless, sec. 3.6). |

No conclusion of 11.14 or 11.16 changes. After the fixes below, the Ford base's LAYOUT, LATTICE, v_i0 identification,
signed piece labels, R/T4/T5 placements and double decomposition are all [proved] for all q, given Def. 7.1 / Lemma
5.1 as stated [cited], the forest's successor rule as implemented in `annals_odo.enumerate_quads` [cited, Annals sec.
5.3; read line by line here], and one exact finite base (the four q = 3 circles).

## 1. Reruns (clean copy: `git archive d61c7b2 | tar -x` into a scratch dir)

`analysis/referee_20/r20_reruns.log`:
- `annals_fordframe.py 1500`: IDENTICAL to `annals_fordframe_1500.log` (2 s). The script and log are unchanged since
  93a6d88.
- `annals_fordbase.py 1500`: IDENTICAL to `annals_fordbase_1500.log` (15 s).
- `lines/L21/c4z_derive.py` (no arguments; it has no `--log` path): IDENTICAL to `c4z_derive.log`.
- sympy was missing in this container; I installed sympy 1.14.0. Nothing else changed.

## 2. Item 1: frame equivariance (REPORT 11.16)

### 2.1 What is proved for all q, and what is finite

| Claim | Status | Why |
|---|---|---|
| Four classes, "exactly one" | [proved] | The class is a function of (L, whether the Annals labels are in stored clockwise order). Definitional. |
| CL, the inductive step (24 cases) | [proved] | sympy identities in positive symbols q1, q2. I read `CL()` against `annals_odo.enumerate_quads` line by line: rotations, replaced slot A[0] = r, child's stored parents (C0, A[1], A[2]), nv = (b21 - i b32, b32, b13 + i b32), vi0 rule. All match. I re-derived CL independently (own successor rule and own class assignment) inside `r20_fe_signed.py` DD: 24/24. |
| CL's premise (slot 1 = larger Ford parent) | **asserted in 11.16; proved here (sec. 2.2)** | [cert to 1500]: 896/896 (`fordbase` VAL assumes it; also L21's "P1 den = max" 568/568). |
| CL's base, the four q = 3 circles | exact finite computation | VAL prints one per class. Integer data, so this is a proof by computation, not a sample. |
| CL for all Ford circles with c > 4 | [proved], given the three rows above | Induction on q, sec. 2.2. |
| EQ (12 cases) | [proved] **unsigned only** | sympy identities, but compared as multisets of (centre, size). T_i^+ and T_i^- of one parent have the same size and opposite offsets, so the sign labels are invisible (mutant in sec. 2.6). |
| Signed EQ, R tiles, T4/T5 placements | **[proved] here** (`r20_fe_signed.py` SEQ, RT) | Previously only [cert to 1500] (11.14 VAL, 448 + 448). |
| VAL (896, 224 per class) | [cert to 1500] | Rerun IDENTICAL. Corroboration once the rows above are proved. |

### 2.2 CL's premise, and what covers q <= 3

Claim. Every Ford circle C with c = q² > 4 is generated in `enumerate_quads` from the quadruple of its larger Ford
parent C1, which therefore sits in C's stored slot 1 (index 0), and C replaced a Ford parent of C1 and kept the line.

Proof [proved].
- A generated circle N gets stored parents (C0, A[1], A[2]), where (C0; A[0], A[1], A[2]) is the quadruple being
  expanded. So C0 is a parent of N, and N's other two parents A[1], A[2] are parents of C0.
- C0 is never a line: lines occur only as parents. The circles that are ever C0 are the root unit circle (1,(1,0))
  and generated circles, which have curvature > 1 (`N[0] <= 1` is skipped).
- C's parents are C1 (size q1), C2 (size q2), L, with q = q1 + q2, q1 > q2 >= 1 (Descartes with a line: square roots
  of curvatures add; checked 896/896 to 1500, and it is what CL's `csz` encodes).
- If C0 = C2, then C1 is a parent of C2. A Ford circle's Ford parents are strictly smaller than it (their sizes add
  up to its size), and a unit circle's parents are the other unit circle and the lines. Either way no parent of C2
  has size q1 > q2. Contradiction. So C0 = C1.
- C1 has q1 > q/2. For q >= 4 that gives q1 >= 3, so c(C1) > 4 and C1 is in FE's scope (the induction hypothesis
  applies). C2 and L are parents of C1, so C replaced C1's third parent, a Ford or unit circle of size q1 - q2. This
  is exactly the situation CL's two "child replacing a Ford parent" cases cover.
- q = 3: the same argument gives C0 = C1 = the c = 4 circle (it cannot be the root unit circle, whose parents are a
  unit circle and the two lines). So the premise holds at q = 3 too; the data agree (4/4). FE's law at q = 3 is the
  finite base. q = 2 (c = 4, q1 = q2 = 1) and q = 1 (units) are outside FE (c > 4), as 11.16 says.

So the induction "law at C1 => law at C" covers every Ford circle with c > 4, from the four q = 3 circles.
Where it was missing: 11.16 states the premise ("Every Ford circle with q >= 4 is a child of the quadruple of its
larger Ford parent") without proof, and L21 JC.md 2.42 cites it as "proved there". **FIX 1**: add the argument above
to 11.16.

### 2.3 The reflection classes: signs, R labels, T4/T5

R18's r19_rho_step and r19_ford96 N5r cover only the ρ transport v' = -i v. For FE, the relevant question is
whether, in each class, the *labelled* Def. 7.1 decomposition computed in C's stored labels lands on the canonical
labelled table of 11.14. `analysis/referee_20/r20_fe_signed.py` (log `r20_fe_signed.log`, RESULT PASS) proves this for
all sizes, from the stored vectors that CL gives:

- **SEQ (12 cases) [proved].** For each class and role placement, there is exactly one D4 map lin with
  lin(v_m0) = V0[role m] (V0 = i·p54, 11.14's ε = -1 frame). It is z or -iz for the rotation classes and conj or
  i·conj for the reflection classes (det -1 exactly for the mirror placements). The six Def. 7.1 pieces, with their
  signs, map onto PIECES["T<role><sign>"]: centre, size, and the line points (0, q2), (q, q1). So **the T signs are
  stored-label signs, unchanged, in every class**, and the T index is the Annals role.
- **RT (12 cases) [proved].** The real R tiles (e.leftdecomp from the stored rotations, v_0m = i v_m0 in stored
  labels) and the T4/T5 placements, mapped by lin, equal `objects(vsign = det lin, rots = ROT or ROT_MIRROR)` of
  `annals_fordbase.py`, named by role. This upgrades 11.14's "VAL of the v_0i-derived objects" (448 + 448) from
  [cert to 1500] to [proved].
- How the labels transform under conjugation, in short: lin(i v) = det(lin)·i·lin(v), so in a mirror frame every
  v_0i-derived object lands at the conjugate position (vsign = -1), and the stored rotations read in roles are
  (1,3,2), (3,2,1), (2,1,3). The T signs do not change. R16's φ (R index (1,0,3,2), or (3,2,1,0) = σ∘φ) enters only
  when T6 is *read in Annals' normalised labels* at a mirror circle; 11.14 applies it there (`transport`), and checks
  both φ and σ∘φ readings. That is consistent with referee_17 sec. 2.1 (S2)-(S4) and needs nothing from FE beyond
  SEQ/RT.
- A structural remark that explains why this works: SEQ and RT are frame-relative. They pass for any D4 image of p54
  of the right orientation (the mutant that swaps the two reflection maps still passes SEQ/RT; it is caught only by
  CL). What matters for the table is that g_C is a reflection exactly for the mirror placements; the specific class
  only selects lin.

**FIX 2**: EQ in 11.16 should be stated and checked with signs (SEQ), and 11.14's R/T4/T5 VAL can then be cited as
corroboration of RT. As written, "T_C is g_C of 9.6's decomposition piece for piece" is true but EQ does not prove the
"labelled" half of it.

### 2.4 L21's `c4z_derive.py`

- **Copies faithful.** AST comparison against `git show 93a6d88:lines/L23/annals_fordframe.py`, docstrings stripped:
  p54, CLASSES, ROTS, eq, stored_from_vi0, class_of are IDENTICAL. L21's own `child()` equals enumerate_quads'
  successor rule, and its `pieces()` is Def. 7.1 as above (same slot map v32 / v13 / v21).
- **Within CL's premise.** L21 restricts C and every Ford block B to the placements with label 1 in slot 1
  (`perm[0] != 1: continue`), i.e. exactly the premise of sec. 2.2. It uses FE's law only for c > 4 blocks with
  symbolic sizes r1 > r2, and lists the size-2 blocks (c = 4) and the q = 3 base as separate finite inputs. That
  scope is right. With FIX 1, its "STORED for q >= 4 [cited, proved there]" becomes true; q = 3 is also covered by
  the same argument, not only by data.
- Mutants (sec. 2.6): reflection maps swapped in the copy, class_of inverted, successor sign: all caught. Dropping
  the premise makes the script crash (KeyError): it does not run outside the premise, which is what it claims.
- A wording nit: L2's docstring says "a Ford parent of C with ANY stored role placement"; the code (correctly) uses
  only the two premise placements. Say "either stored placement" as JC.md 2.42 does.

### 2.5 Smaller points on 11.16

- "Base [cert]" for q = 3: four exact integer circles; it can be called a finite exact check rather than a sample.
- "For q1 = 2, Q1 has a unit parent and the pieces are unit squares": vacuous for T6, whose scope q2 >= 2 forces
  q1 >= 3.
- "LATTICE and the v_i0 identification ... [proved] from CL": correct. SEQ also confirms lin(v_m0) = V0 for every
  class, so Λ = span(V0) = <(q,0), (q2,q)> in the canonical frame, as 11.14 uses.

### 2.6 Mutants (`r20_mutants.py`, log `r20_mutants_600.log`; VAL to 600)

`annals_fordframe.py`, in-memory text mutations:

| Mutant | Caught by |
|---|---|
| successor sign nv21 = b21 + i b32 | CL |
| the two reflection maps swapped | CL |
| (1,0) mirror: -i conj -> +i conj | CL |
| (-1,0) cw: -z -> z | CL |
| class_of inverted | CL, EQ, VAL |
| child roles: kept circle and line swapped | CL |
| child sizes (q1', q2') reversed | CL |
| p54: v30 = +q i | raises (stored_from_vi0 assertion) |
| Def. 7.1 offset (v + i v)/2 | EQ |
| Def. 7.1 slot map rotated | EQ |
| E3 size q1 | EQ |
| VAL reflection laws swapped | VAL |
| **every T^+ swapped with T^-** | **MISSED** (EQ is unsigned) |

The miss is FIX 2. My SEQ catches it (`swaplabels`), and my own mutants (`succsign`, `mirrorrot`, `cwrefl`,
`def71sign`, `swap42`, `dropQ4m`) are all caught; `swapmirror` passes SEQ/RT by design (sec. 2.3) and is caught by my
independent CL' inside DD.

### 2.7 Verdict, item 1: **PASS WITH FIX**

CL is a correct proof for all q, once its premise is written (FIX 1). The four classes and their laws are right,
including the two reflection classes. EQ needs to carry signs (FIX 2); the signed version and the R/T4/T5 placements
are proved here. L21's use is faithful and inside the premise.

## 3. Item 2: the double decomposition (REPORT 11.14, M41/M45)

### 3.1 The pieces against Def. 7.1

Q_i^± and S_i^± are the Def. 7.1 pieces of C1's own decomposition, placed in T_1^+ and T_1^- (Annals: C1's quadruple
Q1 = (C1; C4, C2, C3); REPORT 11.5). Names: 4 = the circle C replaced (size q1 - q2), 2 = the circle C kept (size q2),
3 = the line. Signs: C1's stored-label Def. 7.1 signs; prefix Q or S from the sign of C's T_1 piece. In C's canonical
frame, 11.14's table is:

    Q2+ = [q1,q) x [q1-q2,q1)   Q2- = [q2,2q2) x [0,q2)    Q4+ = [2q2,q) x [0,q1-q2)   Q4- = S4+ = [q2,q1)²
    S2+ = [q1-q2,q1) x [q1,q)   S2- = [0,q2) x [q2,2q2)    S4- = [0,q1-q2) x [2q2,q)
    Q3+ = (q2,q2)   Q3- = (q,q1-q2)   S3+ = (0,2q2)   S3- = (q1,q1)

Inside T_1^+ = [q2,q) x [0,q1), shifted to C1's own frame [0,q1)², the q2-squares sit at the lower-left and
upper-right corners and the (q1-q2)-squares at the lower-right and upper-left. That is 11.14's canonical layout when
q1 - q2 > q2, and the same layout turned by 90 degrees when q1 - q2 < q2. Both are corner-anchored squares, which is
why one formula covers both cases.

### 3.2 Proof for all q and all classes [proved]

`r20_fe_signed.py` DD (24 cases): every class and role placement of C1 (Ford parent sizes x > y, symbolic), and both
Ford children C of C1 (replacing C1's larger parent gives q1 > 2q2; replacing the smaller gives q1 < 2q2; both cases
occur). For each:
- C's stored vectors by the successor rule; C's class law re-derived (CL', independent of `annals_fordframe.py`);
- C's canonical map lin as in SEQ;
- C1's six Def. 7.1 pieces (stored labels of C1), translated onto C's T_1^+ (Q) and T_1^- (S), mapped by lin;
- they equal `annals_fordbase.QS[name]`: centre, size, and the four line points. 24/24 PASS.

So the double decomposition is the formula of 11.14, with its labels, for every Ford circle with q1 >= 3, in all four
classes. 11.16's remark "the double decomposition is 9.6 applied to C1 together with FE for C1" is right in
substance, but it was not a computation anywhere; it rested on VAL [cert to 1500]. **FIX 3**: cite this as the
proof (or add the equivalent to L23's script), and change 11.14's status line ("All of those are [cited] and [cert
to 1500] by VAL") and 11.17's row "Double decomposition ... Not refereed".

Mutants: Q4- dropped (`dropQ4m`), names 4 and 2 swapped (`swap42`): caught by DD.

### 3.3 The overlap claim [proved, by hand]

- Q4+ ∩ Q4- = ([2q2, q) ∩ [q2, q1)) x ([0, q1-q2) ∩ [q2, q1)) = [2q2, q1) x [q2, q1-q2). Both factors are non-empty
  iff q1 > 2q2. So Q4± overlap exactly when q1 > 2q2, in [2q2, q1) x [q2, q1-q2) (R16's statement, referee_17
  sec. 11.3 (b)).
- Likewise Q2+ ∩ Q2- = [q1, 2q2) x [q1-q2, q2), non-empty iff q1 < 2q2. At q1 = 2q2 neither pair overlaps (they
  are adjacent).
- Q4- = S4+ is literally the same rectangle in the table; in the real tiles it is REPORT 5.2's identity, and DD
  proves both names land on [q2, q1)².

### 3.4 Forms and breakpoints

From `annals_fordbase.objects()` at HEAD (both frame types give the same form sets):
- 56 x-forms and 16 y-forms. Without the 12 Q/S objects: 56 and 14. So the double decomposition adds exactly two
  y-forms, 2q2 and q1 - q2, and no x-form.
- The breakpoints are {3/2, 2, 3, 4, 5} with or without Q/S. Breakpoint 2 comes from the x-forms 2q2 and q1, which
  are already present without Q/S (from other objects); with Q/S, the y-forms also give 2 and 3. The cell set does
  not change.
- REPORT 11.14 still says "(56 x-forms, 12 y-forms)"; the log prints 16. R16's "12 -> 16" was measured against the
  01dc02d objects. **FIX 4 (text)**: say 16 at HEAD (14 without Q/S).

### 3.5 The T6 checks that use Q/S: sound, with one hand step to add

- The first clause (EDGE/square sense) uses only T and R tiles (`fig_from_txt` gives the 18 figure tiles R10..R33,
  T1±, T2±, T3±). Q/S enter only through (b) and (c).
- **Gap in the cell argument.** INV lists disc, EDGE-touching, unique triple point and vertex-disjointness. Those are
  properties of the real arrangement of closed integer-cornered rectangles, hence order-type invariant (R16, sec.
  10.2 (a)). But (b) and (c) are inclusions of *lattice-vertex* sets, and lattice-point inclusion is not in general
  an order-type invariant: a segment [0,2] x {0} whose endpoints lie in Z has the lattice point (1,0) outside Z, while
  the stretched-down segment [0,1] x {0} has none. So "checked in every cell" does not by itself prove (b), (c) for
  all q. They are true for all q by hand:
  - **(b) [proved].** Closed T_1^+ = [q2,q] x [0,q1] and T_2^+ = [q1,q]². Their intersection is the segment
    [q1,q] x {q1}, the top edge of Q2+ = [q1,q] x [q1-q2,q1] and part of T_2^+. So foot(T1+) ∩ foot(T2+) ⊆
    foot(Q2+) ∩ foot(T2+).
  - **(c) [proved].** T_1^+ ∩ T_1^- = ([q2,q] ∩ [0,q1]) x ([0,q1] ∩ [q2,q]) = [q2,q1]² = closed Q4-. So
    foot(T1+) ∩ foot(T1-) = foot(Q4-), and (c) holds with its other two terms unused at Ford.
  - In σ labels both statements are the σ-images. In the mirror frame type the T, Q, S objects are the same canonical
    sets (φ moves only R indices), so the same proof applies.
  - **FIX 5**: add these two lines to 11.14, and say that INV is not what proves (b), (c).
- The mutants confirm the checks have teeth for the pieces they use: dropping Q4-, Q4- := Q4+, swapping Q2±, swapping
  Q2+ with S2+, the identity R transport, and Q4- replaced by Q4+ in (c)'s right side are all caught by the cell
  table (22 or 44 failing checks). Mutants of pieces T6 does not use (Q3+ moved, Q3+/S3- swapped, Q4+/S4- swapped,
  Q4+'s 2q2 form) pass the cell table and are caught only by VAL. They are now pinned for all q by DD.

### 3.6 VAL: what the counter counts, and a dead ε = +1 branch

`r20_val_eps.py` (log `r20_val_eps_1500.log`) instruments `val()` in memory:
- The log line "double decomposition piece matched 13536" is not 752 circles x 12 pieces. It is 9,024 matches under
  the accepted maps plus 4,512 matches under maps that were later rejected. REPORT 11.14's "9,024/9,024" is the right
  number, but the log does not show it.
- The rejected maps are 448 ε = +1 maps, one each for 448 of the 896 circles (q2 = 1 included). They pass F, the
  labelled T pieces, v_i0 and the double decomposition, then fail the R/T4/T5 check, and VAL moves on to -g, which is
  an ε = -1 map. Every circle ends with ε = -1 (896/896).
- Cause: in the ε = +1 branch, `canpiece()` flips the T sign and also applies σ, so it flips twice and builds the
  wrong "real" R tiles. With the σ removed from `canpiece` only, 448 circles match at ε = +1 and 448 at ε = -1, the DD
  counter is exactly 9,024 = 12 x 752, and there are 0 rejections.
- Soundness: unaffected. VAL is an existence check over D4 and the bug only rejects. But there is no "ε = +1 class" of
  circles: -1 is in D4, so every circle has an ε = -1 map. 11.14's "This is the ε = -1 class. The other class
  (ε = +1) is its image under σ" describes a frame choice, not a class of circles; the σ-label T6 checks are an
  extra reading, harmless. Also, 11.14's ε (the sign of the VAL map) is not referee_17's ε (the VEC lineage sign in
  (S2)-(S4)); the shared letter invites confusion.
- **FIX 6 (code/text, optional for the proof)**: fix or drop the ε = +1 branch of `canpiece`, count DD matches only
  under the accepted map, and rename 11.14's ε.

### 3.7 Verdict, item 2: **PASS WITH FIX**

The piece definitions agree with Def. 7.1 (as L23 states it) for all q, with labels, in all four classes (DD,
[proved]). The overlap claim is right for all q (hand). The T6 checks that use the double decomposition are sound,
once (b) and (c) are argued by hand rather than by the cell argument (FIX 5). The remaining items are text and
bookkeeping (FIX 3, 4, 6).

## 4. FIX list for L23 (and one nit for L21)

1. 11.16 CL: write the proof of the premise (sec. 2.2), including q = 3.
2. 11.16 EQ: compare signed pieces (SEQ); cite RT for R/T4/T5 placements in both frame types [proved].
3. 11.14 / 11.16 / 11.17: the double decomposition is [proved] for all q (DD, sec. 3.2), not "[cited] and [cert to
   1500]"; update the status lines and the 11.17 row.
4. 11.14: "56 x-forms, 16 y-forms" (14 without Q/S); Q/S add 2q2 and q1 - q2 in y and no x-form.
5. 11.14: hand proofs of T6 (b), (c) at Ford (sec. 3.5); INV does not cover vertex-set inclusions.
6. `annals_fordbase.py` VAL: the ε = +1 branch of `canpiece` double-flips; the DD counter counts rejected maps
   (13536 vs 9,024). Harmless; fix or relabel, and do not call ε = +1 a class of circles.
- L21 nit: c4z_derive's L2 docstring says "ANY stored role placement"; the code uses the two premise placements.

## 5. Files (analysis/referee_20/)

| File | What |
|---|---|
| `r20_reruns.log` | reruns of the three cited scripts from a clean archive; copy-faithfulness check for L21 |
| `r20_fe_signed.py`, `r20_fe_signed.log` | SEQ (12), RT (12), DD with CL' (24): sympy identities, all q. Takes the path to lines/L23 and an optional mutant flag. Imports `annals_fordbase` only to read PIECES, QS and objects() |
| `r20_mutants.py`, `r20_mutants_600.log` | in-memory text mutants of annals_fordframe.py (14), annals_fordbase.py (12), c4z_derive.py (5), and my own script (9) |
| `r20_val_eps.py`, `r20_val_eps_1500.log` | what VAL's DD counter counts; the ε = +1 branch diagnosis |

Usage: `python3 r20_fe_signed.py <repo>/lines/L23`, `python3 r20_mutants.py <repo> 600`,
`python3 r20_val_eps.py <repo>/lines/L23 1500`, with `<repo>` a clean archive. Nothing in lines/ is written.

## 6. Follow-up: can referee_16 sec. 6's flag on T6 at Ford be lifted? (after L23 M57, ef0bcec / 2c451fa)

Rerun: `annals_fordbase.py 1500` from a clean archive of 2c451fa is IDENTICAL to its log (eta = -1: 448,
eta = +1: 448, DD 9024 under the accepted map only).

**Answer: yes, in the EDGE sense, for Ford circles with q2 >= 2 (T6's scope), no clause rests on [cert].**
- First clause (a T piece shares a unit edge or a square only with figure-adjacent tiles). "Shares a unit edge" is
  the same as "the closed intersection contains a segment of positive length", and "shares a square" the same as
  "the interiors meet", because all corners are integers. Both are properties of the real arrangement, hence
  order-type invariant, so INV and the exact cell enumeration do prove this clause for all q. The objects it uses are
  the T pieces (SEQ) and the R tiles (RT), both [proved]; Q/S do not enter.
- (b) and (c): by hand (sec. 3.5), with Q2+ and Q4- placed by DD [proved].
- Mirror circles: the clauses are read through φ or σ∘φ. That transport is R16's (S2)-(S4) [proved], and RT shows
  the mirror-type R tiles are the vsign = -1, ROT_MIRROR objects for all q.
- Inputs that remain [cited]: the adjacency set E of Fig. f.righttile (parsed from the Annals figure; it is part of
  T6's statement, not of its proof), Def. 7.1 / Lemma 5.1, and the successor rule. The q = 3 FE base is an exact
  finite check.
- Caveat, unchanged: in the VERTEX (footprint) sense the first clause fails at exactly the 4 single-vertex corners
  (T1+/R22, T1-/R20, T2+/R13, T2-/R11). That negative is itself order-type invariant ("non-empty intersection" and
  "a single point" are real-arrangement properties), so it holds for all q2 >= 2, not only to 1500.
