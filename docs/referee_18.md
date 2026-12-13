# Referee 18 (session R17): L23 REPORT 10.15, the 9.7 induction at unit circles under the invariant diagonal

Object: `lines/L23/REPORT.md` sec. 10.15 (M24, commit 82c66b7), at `claude/sleepy-newton-ik980m` 1f40ded, and
everything it cites, as used by:
- (U'): L27 `UPRIME.md` (b3b4bc8, sec. 5 at c7562d4) and L25 Lemma U (`CHAINS.md` sec. 4, 44db0ce);
- (M) at unit directions (L25 `CHAINS.md` sec. 4);
- (W2): L27 `JOINTS.md` (a749e2b, ledger f400eca).

Brief: R15 (`docs/referee_15.md` secs. 5.4, 5.6) split the node into (a) slopes for every induction step, the 1-i step
included; (b) Lemma 8.1's concatenation at c_i = 1 with R14's corrected base case; (c) interior string tiles carry
C_i unit odometers, in Annals' "respects" sense.

Labels: **[proved]** = every step checked by hand here; **[cert]** = machine, finite range, script and log;
**[cited]**. Verdicts: PASS / PASS WITH FIX / FAIL.

Independence:
- My scripts are in `analysis/referee_18/`. None imports anything from `lines/`. They run on R14's from-LaTeX engine
  `analysis/referee_14/r14_96.py` (Def. 7.1 tiles, sec. 5 data, Def. 9.3 placements) and R14's brute-force string DFS
  `r14_strings.strings`, exec'd per translation class as R15 did.
- Annals: read from the arXiv source of 1309.3267v4 (gamma.tex), downloaded to scratch, not committed. Line numbers
  below are gamma.tex lines.
- R16 sec. 8 (R14's PASS of 10.15) was read only after my findings in sec. 2 were made; sec. 7 compares.

## 0. Bottom line

| part of 10.15 | content | verdict | status after this report |
|---|---|---|---|
| (1) slope relation, 1-i step | J-equivariance; exact base; **reduction** | **PASS WITH FIX (R18-1)**. The J argument and the base are right. The reduction "every consecutive pair lies in a base 3-tile string of a c0 = 4 quadruple" is **false**. About 40% of the pairs (2,652 of 6,676, generic C0 <= 600) are created at quadruples with c0 > 4, and every generic unit string has such pairs (sec. 2.3). The conclusion is still true, and the fix uses only inputs 10.15 already cites | [proved] given DEC (L23 9.4) and the cited Lemma 5.1, after R18-1. L27 UPRIME sec. 5 (c7562d4) is a correct second proof and states the reduction correctly |
| (2) invariant diagonal δ = ±v(U, C_i) | | PASS | [proved]. δ read from the stored pair data in 4 translation classes |
| (3) 8.1 concatenation at c_i = 1, corrected base | upper circle starts one level down | PASS, one NIT (R18-3) | [proved] given 10.7 (CROSS) and L27 (S81c)/(F) [refereed R14]. My rebuild equals the δ-string in every instance, 4 classes |
| (4) (PA_1) under δ | interior string tiles are unit pieces of C_i | PASS WITH NITS (R18-2, R18-4) | [proved] given (3) and DEC; "respects" follows by Def. 9.3 + Lemma 9.4 (l.Oancestor) |
| (5) 10.9 and 10.11 under δ | face types, per-circle unit L | PASS | 10.9 under δ [proved]; cert rerun identical |
| users | UPRIME, Lemma U, JOINTS | **consistent: none uses a stronger form**; one shared unstated step (T0' side, R18-4); stale status lines (sec. 6) | (U'), (M) at unit directions, (W2): the 10.15 node is closed after R18-1 |

New machine evidence (sec. 8): `r18_dec.py` rebuilds every unit boundary string by the 9.7 induction itself, in
translation classes m = -1, 0, 1, 2, and compares it with the δ-graph string. `r18_unitU_more.py` runs R15's
Lemma U check in classes -1 and 2. Every relied-on script was rerun from a clean `git archive HEAD`, and all logs are
identical. Mutants: 4/4 killed.

## 1. What "respects" means at c_i = 1 (Annals text, checked)

- gamma.tex 1921: a partial odometer respects a string if its domain contains the string's tiles and "its restrictions
  to those tiles are tile odometers which are consecutively left-lattice adjacent".
- Left-lattice adjacency (after l.Oancestor) is defined for C_0 in a **proper** quadruple: offsets ±v_i0, slopes
  ±a_i0. A unit circle is never the child of a proper quadruple (its own quadruple is semi-proper). So at c_i = 1
  "consecutively left-lattice adjacent" has no literal meaning. The project's replacement is L\*: same circle,
  λ ∈ Λ_{C_i} = Z², slope difference A_{C_i} λ.
  - L\* contains Annals' relation whenever both are defined, because a_i0 = A_C v_i0 (e.ai0vi0).
  - L\* is what 9.8's slope sum and LAP Lemma 0 consume.
  - 10.15(1) states its claim as L\*. That is the right reading.
- Def. 9.3's unit odometer is 0, 0, 0, m on 0, 1, i, 1+i. The paper prints m = Im(z)/2. The project's erratum
  (L23 sec. 2, R10 D2) is m = Im z, forced by (A_C)_12 = Im z, and R14's engine uses it.
  - NIT (on R15, not 10.15): R15 sec. 5.4 and its sec. 6 table quote "h(1+i) = Im(z)/2" as the content. The
    corrected value is Im z, which still differs by 1 between the two unit circles of a gap, so R15's point stands.
- Because the base value depends on the circle, "the restriction is a C_i tile odometer" is a real condition at
  c_i = 1. A square of the other unit circle U has mixed difference m(U) = m(C_i) ± 1. My PIECE check (sec. 8) tests
  the actual piece on each square, centroid **and** slope, so it sees this.

## 2. 10.15(1): the slope relation, including the 1-i step

### 2.1 J-equivariance [proved, checked by hand]

The translation z ↦ z + i moves every centre by 2i, so (c, w) ↦ (c, w + 2ci).
- **A_C.** By e.ai0vi0, A_C v = (1/2) c⁻¹ v + (1/2) z_C v̄, with z_C the centre. Moving the centre by 2i adds
  i v̄ = J v, independent of c. So A_C ↦ A_C + J for every circle. Units included: (A_C)_12 = Im z rises by 1.
- **v-data** are untouched: the sec. 5 base v-vectors do not depend on z, and the successor rules are z-free. Hence
  Def. 7.1 tiles, strings and δ = v(U, C_i) are all invariant.
- **a-data.** At the base, e.lattice.matrix (2va = w + w') forces a ↦ a + Jv: a21 += i, a32 unchanged, a13 -= i.
  This is the shift R15 and I feed to the engine, and the engine's own asserts pass; mutants M2/M3 show both the
  unshifted and the -Jv variants fire the assertion.
  - Induction: J is antilinear, J(iz) = -iJz. So J(v21 - i v32) = Jv21 + iJv32, which is the a-rule's shape
    (a21 + i a32). The same holds for v13 + i v32 ↔ a13 - i a32 and for e.lattice.induct. I checked all three.
- **Def. 9.3 and Lemma 9.7 offsets.** J((v - iv)/2) = (Jv + iJv)/2. So each subtile's slope offset shifts by J of
  its centroid offset. The same holds for the R^± placements: R^- has centroid offset (v - iv)/2 and slope offset
  (a + ia)/2, R^+ has (v + iv)/2 and (a - ia)/2, and J((v ± iv)/2) = (Jv ∓ iJv)/2.
- So the shifted hierarchy is h0 + xy up to an affine term, with the same tiles and the circle labels shifted. The
  unit base value goes m ↦ m + 1, which is xy's mixed difference, consistent with the erratum value Im z (it would not
  be with Im(z)/2).
- Hence slope(Y) - slope(X) - A_C(cent Y - cent X) is invariant. Labels shift consistently, so "is a piece of C_i"
  is invariant too.
- This is also the explanation of R15's class-1 table: the whole picture is translated, the parity rule is not.

### 2.2 The exact base [cert = proof, rerun identical]

`annals_unitstep.py` BASE: 8 pairs at the two c0 = 4 circles of one period, exact. These 8 steps contain, for each
unit circle, a step to each of its three gap neighbours: both lines (±1, ±i) and U (±(1+i) for (1, 1), ±(1-i) for
(1, 1+2i)). This matters for the fix below.

### 2.3 The reduction is false as written. FIX R18-1

10.15(1) says: "Every consecutive pair therefore lies in a base 3-tile string (R^-, T_i^-, R^+) of a quadruple whose
youngest parent is C_i ... that quadruple is a c0 = 4 circle".

This misses the 2-tile halves of DEC (L23 9.4, `annals_strings_sym.py` DEC):
- C_i youngest: both halves are 2-tile pieces.
- C_i middle: R_i^- → T_i^- is a 2-tile piece (step v(C_oldest, C_i)). Only the other half is a sub-boundary-string.
- C_i oldest: both halves are sub-boundary-strings.

A unit C_i is the middle parent at every quadruple (big, unit, line), i.e. at Ford circles such as c0 = 9. It is
also the middle parent at (big, lower, upper), such as c0 = 12. Those quadruples occur in the descent of generic C0.
The pair created there is a consecutive pair of T0's string, and it is not in any c0 = 4 base string.

**Witness [cert, `r18_dec.py`].** Generic C0 = (28, 49+20i), with parents (9, 4, 1). For C_i = (1, 1), pair 4 (0-based) of
the string is created at the Ford quadruple (9, 17+6i) as its 2-tile half R^- → T^-. It is not equal, as a pair of
placed odometers (centroid and slope), to any pair of any c0 = 4 base string in T0's hierarchy. I checked this
against all c0 = 4 tiles of the hierarchy, so the reduction is not true by coincidence either.

Census (every consecutive pair of every unit string, labelled by the quadruple at which DEC creates it):

| range, C0 kind | unit strings | pairs | created at c0 = 4 | created at c0 > 4 | strings with a c0 > 4 pair | c0 > 4 pairs equal to some c0 = 4 base pair |
|---|---|---|---|---|---|---|
| c0 <= 600, generic | 420 | 6,676 | 4,024 | **2,652** | **420/420** | 0/2,652 |
| c0 <= 400, generic | 260 | 3,448 | 2,136 | 1,312 | 260/260 | 0/1,312 |
| c0 <= 400, Ford | 76 | 836 | 152 | 684 | 72/76 | 0/684 |
| c0 <= 400, two unit parents | 48 | 408 | 96 | 312 | 48/48 | 0/312 |

The counts are identical in each of the classes m = -1, 0, 1, 2, as 2.1 predicts. **Every** generic unit string, which
is the case the three users need, contains pairs that the reduction does not cover.

**The conclusion still holds**, and the fix needs nothing new.
- **R18-1 (replace the Reduction paragraph):** "By DEC (L23 9.4) and induction, every consecutive pair of T0's C_i
  string is a 2-tile half (R^-, T_i^-) or (T_i^-, R^+) of some proper quadruple Q in the descent having C_i as a
  parent. By 9.4's offsets (O81, symbolic for any proper Q), its (Δcent, Δslope) is ±(v(P, C_i), a(P, C_i)), where
  P is a parent of Q with c_P ≤ c_i. For a unit C_i, P is one of the two lines or U. So L\* for the pair is the
  identity a(P, C_i) = A_{C_i} v(P, C_i), a property of the ordered pair (P, C_i) alone. The 8 BASE pairs contain
  each of the three P for each unit circle, and the identity is J-invariant (A + J against a + Jv). Hence it holds
  for every pair."
  - Equivalently cite L27 UPRIME sec. 5 (c7562d4): its step 1 is exactly this reduction, and its step 2 proves
    (E') a_ji = A_{C_i} v_ji symbolically from Lemma 5.1 (a), (b), (d).
  - I checked (E')'s algebra: v(v + w_i v̄) = v² + w_i |v|² = (c_i w_j - c_j w_i) + w_i (c_i + c_j). It is
    orientation-consistent: v(Y, X)² = -v(X, Y)² under the flip, and 2va is flip-invariant.
- Also fix 10.15(4)'s "base = the 3-tile strings of (1)" and "the diagonal enters only through the base strings".
  The diagonal enters through every 2-tile half with P = U (these occur at c0 > 4, e.g. (12; 4, 1, 1)) and through
  8.1's concatenation in G_δ (sec. 3). This is wording only: (PA_1)'s proof does not depend on it (sec. 4).

[cert] LSTAR: every consecutive pair (endpoints included) of every unit string is L\*, with A_C taken from the circle's
own w (independent of the a-data). STEP: every pair is ±(v, a)(P, C_i) with P ∈ {lines, U}. Ranges: classes -1, 0,
1, 2, all C0 to 400 and generic C0 to 600.

NIT: 10.15(1)'s note "1/2 off the edge differences for the upper circle" holds in the z = 0 class only. Invariantly,
it is 1/2 off when Im z is odd.

### 2.4 Verdict on (a)
**PASS WITH FIX R18-1.** The J-equivariance and the base are correct. The reduction step was wrong, and nobody caught
it, including R16 (sec. 7). After R18-1, (a) is [proved] given DEC (L23 9.4, symbolic) and Lemma 5.1 [cited, base
a-vectors corrected]. Cross-checks: L27's independent proof, and my class -1..2 census.

## 3. 10.15(3): Lemma 8.1 at c_i = 1 under δ, corrected base [PASS; NIT R18-3]

Checked by hand against 10.7:
- Lower role (C0 in the gap above C_i, δ = 1+i): BASE at C_i's own quadruple, e = (-1-i, 1, i). The children
  replacing the lines give (a, b) = (-e3, e1) = (-i, -1-i) and (-e1, e2) = (1+i, 1). Both are consecutive in the
  hexagon (1, 1+i, i, -1, -1-i, -i).
- Upper role (C0 in the gap below, δ = 1-i): instances descend from C_i's quadruple through the child replacing its
  unit parent. That child is the lower circle's semi-proper quadruple, with C_i in slot 0. There ALPHA gives
  (a, b) = (-v21, -i v13) = (-1, i), which is not consecutive in the 1-i hexagon (1, i, -1+i, -1, -i, 1-i), as R14
  found. Its two children replacing the lines get, by MOVE, (-1+i, i) and (-1, -1+i). Both are consecutive.
- From there MOVE/CONE apply unchanged: a closed cone is +-closed, and det is preserved. The sign is
  -det(-1, i) = 1 > 0.
- I matched these against the base strings: (4, 1+4i) has R^- → T^- step (1, -1) for (1, 1+2i), so α = (-1, 1)
  and b = (0, 1), giving (a, b) = (-1+i, i) ✓. (4, 7+4i) gives (-1, -1+i) ✓.
- **NIT R18-3.** 10.15(3) says "Lower circle" / "Upper circle". Each unit circle plays both roles, for the gap above
  it and the gap below it, and only the z = 0 class makes the names coincide with roles. The base case for the lower
  role must be restricted to descendants through the two line-replacing children. The third child leads to upper-role
  instances, where BASE in the 1+i hexagon would be the wrong invariant. FIX: say "lower role / upper role (C0 above
  / below C_i)" and name the children.
- [cert, rerun identical] `annals_s81_c1.py 1500`: unique strings, concatenation, UNI 1,432/1,432 (z = 0 class).
- [cert, new] `r18_dec.py` STR: in classes -1, 0, 1, 2 (all C0 to 400, generic C0 to 600), the sequence rebuilt by
  DEC + concatenation equals
  the unique Annals string R^- → R^+ in Z² + {±1, ±i, ±δ}, in every instance. With the other diagonal it is never
  that graph's string (MUT, mutant killed in every instance).

## 4. 10.15(4): (PA_1) under δ [PASS; NITs R18-2, R18-4]

**Proof as I read it [proved, given (3) and DEC].**
- By DEC, T0's C_i string is the concatenation (8.1 in G_δ, item (3)) of 2-tile halves and of C_i boundary strings
  of non-unit subtiles having C_i as a parent.
- Its interior tiles are the junction tiles. Each is some T_i^- of a tile in the descent, i.e. a subtile of a piece,
  hence a unit piece of C_i of T0.
- "Respects": by Def. 9.3 (third clause) the subodometer on T_i^- is a C_i tile odometer, and by Lemma 9.4
  (l.Oancestor) so is h0's restriction. With the corrected base value Im z, a C_i tile odometer exists at all
  (Lemma 9.10, L23 3.4). Consecutive L\* is (1).
- δ is load-bearing exactly here. A 2-tile half with step ±v(U, C_i) is a string only if that step is an edge, and
  8.1's concatenation in the graph needs (3).
- R18-2 (wording, from R18-1): drop "base = the 3-tile strings of (1)" and "enters only through the base strings".
- **R18-4 (the T0' side).** 10.15(4) states (PA_1) for T0's string ℛ. All three users also need it for 𝒮, the
  string from R^+ to R^- on the T0' side (UPRIME sec. 1: "R^l ⊆ T0 from S^m ⊆ T0'"; Lemma U: "pieces of T0 (T0')";
  JOINTS via UPRIME's walk). The step is one line: σ, the point reflection in cent T0 + v_i0/2, maps T0 to T0', and
  maps the δ-graph to itself and ℛ to 𝒮 (10.9 step 1). By l.osym and the ± symmetry of Def. 9.3's offsets (T_i^± ↦
  T_i^∓, by induction), σ maps T0's hierarchy onto T0''s with the same labels. L\* is σ-invariant: λ and slope
  differences both change sign. FIX: add this sentence to 10.15(4), or have the users cite 10.9 step 1-2 plus
  l.osym.
- [cert, rerun identical] `annals_pa1_c1.py 600`: with δ, 286/286 per circle; each single diagonal fails one circle
  286/286.
- [cert, new] PIECE: every interior tile of the rebuilt sequence is the unique unit piece of T0's hierarchy on its
  square, of circle C_i, with matching centroid and slope, in the same ranges. R15's check in classes -1
  and 2 also gives (PA1) and (W0) for both strings.

## 5. 10.15(2) and (5) [PASS]

- (2) δ = ±v(U, C_i). My script reads v(U, C_i) from the stored rotation pairs of the enumerated quadruples (no
  curvature or parity rule). It gets ±(1+i) when C_i is below C0 and ±(1-i) when above, in all four classes.
  δ² = w_U - w_i checked: 2i = (1+i)² and -2i = (1-i)². The "Correction to 10.8" is right.
- (5) 10.9 under δ. The 1-i triangles {s_x, s_{x+1}, s_{x+1-i}} and {s_x, s_{x-i}, s_{x+1-i}} both have the unique
  common vertex x+1. For an edge-sharing pair the common vertex lies on the shared edge, and σ preserves G_δ. So
  10.9's steps 1-5 go through unchanged [proved]. `annals_stringpair_c1.py 1500` rerun is identical: RS, IN, SP,
  ENDP, SUB 1,432/1,432. 10.11's per-circle lists ±(-1-i, 1, i) and ±(1, i, 1-i) are right, with the slope part from
  (1).
- NIT: `annals_unitstep.py`, `annals_s81_c1.py` and `annals_stringpair_c1.py` key the diagonal on the parity of Im z
  (comment "M24 (correction, from L27)"). The parity rule agrees with δ in the z = 0 class they enumerate, so the logs
  are valid. But the code contradicts 10.15(2)'s own invariant statement. Replace it with v(U, C_i) when next touched.

## 6. The users: do they use 10.15 exactly as proved?

| user | what it takes from the node | 10.15 item | match |
|---|---|---|---|
| L27 UPRIME (U') | (PA_1): interior tiles of ℛ, 𝒮 are unit pieces of C_i of T0, resp. T0'; consecutive L\* ("9.7 ... Lemma 10.1 slope"); δ invariant | (4), (1) or its own sec. 5, (2) | **yes**, plus the T0' step (R18-4). Its sec. 0 "(PA_1) [cert 360/360]" and sec. 2 "flag to L23" are stale: (PA_1) is now [proved] by 10.15(4) |
| L25 Lemma U, (M) at unit directions | (L9.7): interior tiles are pieces of T0 (T0'), consecutive L (unit L per R14-5); (L9.8) π = int ℛ ∩ int 𝒮 at c_i = 1; (T) with δ | (4), (1) + (5)'s per-circle list, (5) for 10.9, (2) | **yes**, and weaker in status: CHAINS still marks the δ-step "[cert] (R14 sec. 14)". R15's L25-3/L25-4/L25-6 are still unapplied at 1f40ded. L25-3 is now accuracy only, since (L9.7)'s (PA_1) wording is proved by 10.15(4). L25-4 and L25-6: update to cite 10.15 + R18-1 |
| L27 JOINTS (W2) | (PA_1) "the same at c_i = 1, with the invariant δ" (L23 10.15(4)); UPRIME (G) and the face walk; 1-i step listed | (4), (2); (1) listed but not used by the (a)/(b) proofs (no slope enters) | **yes**. It needs only "interior tiles lie in T0 / T0'", weaker than (4). Ledger row "1 - i slope step ... two proofs": cite 10.15(1) only with R18-1 |

No user needs a stronger statement than 10.15 proves (after R18-1). The scope matches: all three need generic C0. The
induction inside passes through Ford and two-unit-parent quadruples, and those are covered: my census includes
them, and DEC/O81 hold at every proper Q.

## 7. Comparison with R16 sec. 8 (read after secs. 2-6 were written)

R16 (by R14) gave 10.15 PASS. It checked the J-intertwining by hand (I agree) and the invariant diagonal and level-1
base (I agree). It **accepted the reduction sentence** ("every consecutive pair lies in a base 3-tile string of a
c0 = 4 circle") without test, and did not rerun `annals_unitstep.py`. Sec. 2.3 shows that sentence is false.
- The error is in the proof, not the result. The CERT part of `annals_unitstep.py` checks all actual pairs and was
  always green, which is why it went unnoticed.
- R16's PASS should be read as PASS WITH FIX R18-1.

## 8. Scripts, reruns, mutants

**New scripts** (`analysis/referee_18/`):
- `r18_dec.py K m... [--generic]`: DEC-rebuild of every unit string, checks DELTA, STR, MUT, PIECE, LSTAR, STEP, and
  the origin census. Logs: `r18_dec_400_m{-1,0,1,2}.log` (all C0 with a unit parent) and
  `r18_dec_600g_m{-1,0,1,2}.log` (generic C0), one process per class.
- `r18_unitU_more.py K m...`: R15's `r15_unitU.py` exec'd with its class loop replaced. Log
  `r18_unitU_more_600.log` (classes -1, 2).
- `r18_mutants.sh ROOT`: mutants on a clean tree. Log `r18_mutants.log`.

Results of `r18_dec.py`. The counts are identical in each class m = -1, 0, 1, 2 (the logs differ only in the class
label and the circle names):

| check | c0 <= 400, all C0 with a unit parent (384 strings: 260 generic, 76 Ford, 48 two-unit) | c0 <= 600, generic (420 strings) |
|---|---|---|
| DELTA: stored v(U, C_i) = ±(1+i) if C_i below C0, ±(1-i) if above | 192 + 192 | 210 + 210 |
| STR: DEC rebuild = unique δ-graph string | 384/384 | 420/420 |
| MUT: wrong diagonal, rebuild is not that graph's string | 384/384 killed | 420/420 killed |
| PIECE: interior tiles are the unique unit pieces on their squares, circle C_i, centroid and slope | 384/384 | 420/420 |
| LSTAR: consecutive pairs, endpoints included | 384/384 (4,692 pairs) | 420/420 (6,676 pairs) |
| STEP: each pair is ±(v, a)(P, C_i), P ∈ {lines, U} | 384/384 | 420/420 |
| violations | 0 | 0 |

Ford C0 near c = 500 make the all-kinds run slow (about 30 min per class), so all kinds are run to 400 and generic C0
to 600. A generic run to 1500 ran out of memory with four classes in parallel and was dropped. It is not needed for any
verdict.

R15's check, classes -1 and 2 (840 instances each, generic C0 ≤ 600, unit parent, both directions):

| | class -1 | class 2 |
|---|---|---|
| exactly one diagonal makes all string tiles pieces | 840/840 (1+i below, 1-i above) | 840/840 (same) |
| invariant δ = v(U, C_i) picks it | **840/840** | **840/840** |
| parity rule picks it | **0/840** | 840/840 |
| (W0), (PA1), (L\*), (E), one L\*-class | 840/840 each | 840/840 each |

So the parity rule fails in every odd class and the invariant rule holds in all four classes tested, as 2.1 predicts.

**Reruns from a clean `git archive HEAD` (1f40ded); logs compared after stripping timing lines:**

| script | committed log | result |
|---|---|---|
| `lines/L23/annals_unitstep.py 1500` | `annals_unitstep_1500.log` | IDENTICAL, PASS |
| `lines/L23/annals_s81_c1.py 1500` | `annals_s81_c1_1500.log` | IDENTICAL, PASS |
| `lines/L23/annals_pa1_c1.py 600` | `annals_pa1_c1_600.log` | IDENTICAL |
| `lines/L23/annals_stringpair_c1.py 1500` | `annals_stringpair_c1_1500.log` | IDENTICAL, PASS |
| `lines/L27/slope_step_check.py 1500` | `slope_step_check_1500.log` | IDENTICAL, PASS |
| `analysis/referee_15/r15_unitU.py 600` | `r15_unitU_600.log` | IDENTICAL, PASS |

**Mutants** (`r18_mutants.sh`; each one sed line on a scratch copy; each must fail):

| mutant | result |
|---|---|
| M1 `annals_unitstep.py 300` with the two unit diagonals swapped | FAIL (2,464 CERT pairs not L\*): killed |
| M2 class 1 without the base shift a → a + Jv | engine assertion "base a21": killed |
| M3 class 1 with a → a - Jv | engine assertion "base a21": killed |
| M4 `r18_dec.py 150 0` with R^-'s slope offset sign flipped | DEC slope mismatch + LSTAR failure: killed |
| (built in) MUT: wrong diagonal in every instance | never the string: killed in every instance |

## 9. Fixes, in one list

- **R18-1 (L23, REPORT 10.15(1), required).** Replace the Reduction paragraph as in sec. 2.3, or cite L27 UPRIME
  sec. 5 for it. Until then, 10.15(1)'s written proof has a false step. The statement is true ([proved] via UPRIME
  sec. 5; [cert] here in 4 classes).
- **R18-2 (L23, 10.15(4), wording).** Drop "base = the 3-tile strings of (1)" and "enters only through the base
  strings" (sec. 4).
- **R18-3 (L23, 10.15(3), wording).** Say lower/upper *role* (C0 above/below C_i), and restrict the lower-role base to
  the two line-replacing children (sec. 3).
- **R18-4 (L23 10.15(4) or the users).** State (PA_1) for 𝒮 on the T0' side via σ and l.osym (sec. 4).
- NITs: the parity-keyed diagonal in three L23 scripts (sec. 5); the "1/2 off for the upper circle" note (sec. 2.3);
  R15's Im(z)/2 quote (sec. 1); stale status lines in UPRIME secs. 0, 2 and in CHAINS row U / (L9.7) (sec. 6).

**Status.** With R18-1 applied (or UPRIME sec. 5 cited for (1)), the node under (U'), (M) at unit directions and (W2)
is [proved], given these [cited] inputs: DEC/O81 (L23 9.4, symbolic); 10.7 (CROSS) with L27 (S81c)/(F) [R14 PASS];
Lemma 5.1 with the corrected base a-vectors; Def. 9.3 with base value Im z and Lemma 9.10 (existence); l.osym.
