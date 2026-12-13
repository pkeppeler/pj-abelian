# Referee 23 (R22): L27 SINST.md secs. 0-2, (S-inst) and Lemma T (commit a809d25)

Brief: docs/lines.md sec. "R22". Object: `lines/L27/SINST.md` secs. 0-2, `lines/L27/sinst_check.py` and its logs.
Scripts and logs of this report: `analysis/referee_23/`.

## 0. Verdict

| claim | verdict |
|---|---|
| 1. Lemma T (tau respects Lemma 5.1, the forest step, Def. 9.3), formula by formula | PASS (one unused bullet, one implicit input to state) |
| 2a. Induction base H_0 | PASS WITH FIX (text covers Annals-order q only; mirror q has a different centre and pair vector) |
| 2b. Induction step H_j => H_{j+1} | PASS WITH FIX (import R21's match => successor argument; fix the member identity by the identity, not by squares) |
| 2c. Terminal | PASS |
| 3. Only identities of linear forms are used | PASS (one implicit input: pair vectors are intrinsic, which is itself a linear identity of the step rule) |
| 4. (-i)^s correction to 11.22's i^s | PASS, and now proved formally at the base, not only on data |
| 5. Citations carry what is used | PASS WITH FIX (stale R21 status, L32 for mirror Q replaceable by refereed-side checks, 11.23 not credited, two inputs unlisted) |
| Certificate `sinst_check.py` | PASS WITH FIX (reruns byte-identical; two reported claims are not gated, shown by mutants) |

Overall: **PASS WITH FIX.** No false step found. Every fix is wording, citation or gating; none changes a statement.

**What is proved for all q** (Annals or mirror order of q and of each Q, at most one unit parent), given the cited
inputs below: (S-inst) along every junction trace, i.e. at every level the actual members' slope differences are the
tau-images of the instance position offsets, with rotation (-i)^s. The two finite pieces of the induction (base at the
4 junction faces, step at the 12 needed instance types) are identities of linear forms; I re-derived both with an
independent a-calculus (sec. 2.4), in both orders.

**Cited, not re-derived here:** P1/P2 (11.5; 11.11(a)/P2m and 11.20 at mirror and unit-parent q); canonical (R2)
(11.18 Prop. A, Lemma B, input (a), 6.1-EDGE, (F2); R15); P4 and Lemma 7.3 T4/T5 at Q (induction hypothesis of the
outer recursion); that `annals_odo.py` implements Annals Lemma 5.1 and Def. 9.3 as the repo states them (corrected
base data, L23 sec. 5/9).

**Certified only:** the 24,816 levels to 1500 of `sinst_check.py`.

## 1. Lemma T, formula by formula [PASS]

Checked against `lines/L23/annals_odo.py` (the code the certificate runs) and `annals_96sym.py`.

| item | v-rule (code) | a-rule (code) | conjugate? |
|---|---|---|---|
| (T1) sum | v21 + v32 + v13 = 0 (base (1, 0, -1); preserved by the step) | a21 + a32 + a13 = 0 (base (1+i, -1, -i)) | real coefficients, yes |
| (T1) child vectors | `vi0`: v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13 (l. 91-95) | a10 = a13 + i a21, etc. | yes |
| (T1) flip | v(child, parent) = i v(parent, child) (`annals_96sym` (c)) | a(child, parent) = -i a(parent, child) | yes |
| (T2) step | nv = (b21 - i b32, b32, b13 + i b32) after a cyclic relabelling (l. 76-84) | na = (c21 + i c32, c32, c13 - i c32) | M = [[1,-i,0],[0,1,0],[0,i,1]] vs conj(M); relabelling is a real permutation; det M = 1, so the inverse is Gaussian too |
| (T3) Def. 9.3 children | doubled centroid D0 +- (v - i v) (l. 154) | slope sigma +- (a + i a)/2 (l. 163-164) | tau((v - i v)/2) = (a + i a)/2, yes |
| (T3) canonical tile | D0 = D(P1) + (v32 - i v32) (l. 146) | S = S(P1) + (a32 + i a32)/2 (l. 148-149) | yes |

Remarks.
- **The a-flip bullet is never used for an a-quantity.** SINST compares actual slopes only through Def. 9.3 offsets and
  through Q's `vi0` a-vectors. The flip appears on the v-side as the definition v_0i = i v_i0 in the R placements,
  and tau of that form is computed, never compared with a stored a_0i. Harmless; could be dropped.
- **Implicit input (state it in (T2)).** Lemma T is used with pair vectors as functions of the ordered pair of circles:
  the base needs "a_i0(Q2) for P_i = C3 equals q's a32". In the code this holds because the step maps the parent B's
  child vectors to the child's pair vectors: nv21 = v20(B), nv32 = v32(B), nv13 = i v30(B), and na21 = a20(B),
  na32 = a32(B), na13 = -i a30(B) (checked by hand from l. 83-84 and `vi0`). These are again conjugate pairs, so the
  fact is part of Lemma T, but it reaches Q2 through a q-dependent number of inverse steps. One sentence in (T2)
  closes it.
- An un-conjugated Def. 9.3 slope offset is not a free choice in the code: mutant SM5 (sec. 4) makes `annals_odo`'s own
  E96 gluing check fail at c = 4. So (T3)'s conjugation is forced by the odometer, not only by convention.

## 2. The induction along the trace

### 2.1 Base H_0 [PASS WITH FIX]
SINST: "each junction face's source triple is a T4 instance for Q2 = (C2; C3, C5, C6), using only v(C3, C2) = v32",
slope column "with a(C3, C2) = a32".
- Correct for Annals-order q.
- **At mirror q it is a different instance.** C2 is then the parent of C3, the centre is stored C3's quadruple, and
  the parent vector is v(C2, C3) = -i v32 (mirror genealogy, `annals_mirror_sym`), with slope a(C2, C3) = +i a32.
  This is still tau-consistent (tau(-i v32) = i a32), so the conclusion stands. Data, `r23_base_centre.py 600`:
  Annals q, centre = stored P2, 1,680/1,680; mirror q, centre = stored P3, 1,680/1,680.
- Formal check (`r23_formal_step.py`, BASE rows): for the 4 junction faces in both orders, with hierarchy slopes
  (T pieces from Def. 9.3 of q, Q/S pieces from Def. 9.3 of Q1 with Q1's a-vectors from the inverted a-rule), the
  triple is a T4 instance (s = 1 or 3) and the slope differences equal the (-i)^s table: 8/8.

**FIX:** add the mirror case to the base paragraph (centre C3, pair v(C2, C3) = -i v32, slope i a32; cite P2m,
11.11(a), 11.20).

### 2.2 Step H_j => H_{j+1} [PASS WITH FIX]
The displayed chain of equalities is right, given that the successor members are fixed by identities:
`member + lambda = target (+ Def. 9.3 child of a T_Q copy)`, and that positions of the successor triple are a P1
instance for Q_{j+1} = C1(Q_j).
- Q_{j+1} = C1(Q_j) holds formally (P1: a T5 face's source is a T5 instance for Q1 = (C1; C4, C2, C3)), and on data:
  `r23_sinst_probe.py` 1,696/1,696 at 600 and 12,512/12,512 at 1500.
- "sub" only into a T_Q copy: formally, every needed row of `dt2b_sym.log` nests by "Xsub" or, for T4, "Ysub" (Y is
  a T_Q copy); my re-derivation agrees.
- lambda cancels in differences: correct, it is a common translate.

Two gaps in the write-up:
1. **Match => successor.** SINST takes dt2b_sym's matches as the successor nestings. R21 (docs/referee_22.md 1.4)
   showed that "a match exists" does not by itself give "this is the successor", and supplied steps 1-3 (rho(f) +
   lambda is a common vertex of X, Y, Z; T4/T5 at Q gives exactly one; P4 makes rho distinct mod L_Q). SINST must
   import that argument. It adds P4 and Lemma 7.3 T4/T5 at Q to the input list (both already inputs of canonical
   (R2)).
2. **Which actual piece is the member.** SINST defines the successor members through canonical (R2), which selects
   them by squares; `sinst_check` gates that the square match is unique. For all q, the slope argument should instead
   take the member to be the piece named by the identity (target k, child label), which has the same circle and the
   same centroid, hence the same squares. Then the slope is defined by the chain of Def. 9.3 children and no
   uniqueness of square containment is needed. **FIX:** one sentence in sec. 2.

### 2.3 Terminal [PASS]
The last step goes from generic Q_{n-1} to Ford/Diamond Q_n = C1(Q_{n-1}). The nestings are at Q_{n-1} (generic, so
covered) and the instance is P1 for Q_n's quadruple, whose a-vectors are tau-images by (T2). Data: all 12,304 chains
end at a terminal (probe; no chain hits the `range(40)` cap; maximum depth 6 at 1500). The remark on 11.21's partner
is outside (S-inst) and correctly handed to (S-id).

### 2.4 Independent re-derivation of base and step (`r23_formal_step.py`, log `r23_formal_step.log`)
- Positions in the basis (v21, v32), slopes in a separate basis (a21, a32). The a-rules are coded directly from
  `annals_odo` (child vectors, Def. 9.3 slope offsets, and Q1's a-vectors by inverting `na` by hand:
  w21 = a21 - i a32, w32 = a32, w13 = a13 + i a32). tau is never applied.
- Imports only the face table `annals_rho.FACES` (data); its own lattice test and instance finder.
- STEP: for each of the 36 instance types at Q, with the claimed slope table at the targets as hypothesis, every
  nesting match of every face is enumerated; successor members get position and slope from target + child; the
  successor triple's instance for Q1 is found from positions; its slope differences are tested against the table
  with Q1's own a-vectors.
- Result, both orders of Q: every needed type (T4 odd s, T5 even s on a cyclic pair) has a unique face, the successor
  is a T5 instance for Q1 with s = 0 or 2, and the slope table holds: 12/12 Annals, 12/12 mirror. Base 8/8.
  `RESULT PASS`.
- Not needed rows (odd-s T5, reversed pairs) are printed for information only. Some of them nest into faces whose
  source is not centred at C1, which is why they are excluded, as in dt2b_sym.
- Own mutants: `--mut-inv` (Q1's a-vectors by the un-conjugated v-rule) and `--mut-child` (Def. 9.3 slope offset
  (a - i a)/2) both FAIL on every base and every needed step row (32 failures each; logs
  `r23_formal_step_mut-inv.log`, `r23_formal_step_mut-child.log`).

This check covers the mirror Q nestings with all 12 faces, so the step for mirror Q no longer depends on L32 alone
(see sec. 5).

## 3. "Only identities of linear forms" [PASS]
I looked for every place where the argument could be reading a number instead of a form.
- Instance identification (kind, s, slots), Y/Z roles, nesting targets and child labels: numerical in the
  certificate, formal in the proof (P1/P2, dt2b_sym, L32 (L)/(S)). Case selection by curvature order (Annals or
  mirror, which parent is largest) chooses a case; within a case every relation is an identity.
- The base needs the pair-vector identification of sec. 1 (formal, via the step rule).
- No use of Lemma 5.1(d) (2 v_ij a_ij = w_i + w_j) or of a_i0 = A_C v_i0 (Lemma 5.2), which are the numerical links
  between a and v. Good: those would not survive tau. They enter only in (S-id), outside this object.
- Degenerate coincidences: the only way two Def. 9.3 children of one piece share a centroid is v_kj = 0 (T_i^+ =
  T_i^- in position, with slopes differing by a_kj + i a_kj). In `enumerate_quads` that needs two line parents, which
  forces curvature 1, and such children are skipped (N <= 1). So it never occurs in scope; with fix 2.2(2) it would
  not matter anyway.

## 4. The (-i)^s correction [PASS]
- 11.22 does write "T4: Y - X slope = i^s a_i0" (REPORT l. 2940). `annals_96sym`'s S relation uses (-i)^s, R uses
  a(C, P) with a(C, P) = -i a(P, C), as SINST says.
- The forms agree at even s. Odd s occurs only at level 0 (probe: every T4 row is level 0, every later level is T5
  with s = 0 or 2). So the correction matters only for H_0, and the NEG control bites only at level 0.
- Formally, not only on data: at all 4 junction faces in both orders the i^s form is false as an identity (BASE rows,
  NEG fails 8/8). On data, NEG fails at every odd-s row (12,304/12,304 at 1500, rerun).
- Credit: 11.23 (M61) already states and certifies the twin rule (i^s -> (-i)^s, a_0i = -i a_i0) at terminal faces
  with figure slopes. SINST should cite it next to 11.22.

## 5. Citations [PASS WITH FIX]
- **dt2b_sym:** "R21 refereeing" is stale. R21: PASS WITH FIX (docs/referee_22.md sec. 1). The fix that matters here
  is 1.4 (sec. 2.2 above). R21's C7 fix (cite 11.20 for one unit parent) applies to SINST's unit-parent scope too.
- **L32 for mirror Q:** L32 (S) does carry member-level identities (each cell is a Def. 7.1 piece of X or Y at an
  integer L-offset, or exactly one parent cell), in both Q orientations. It is unrefereed, and it works with the tilde
  cell T~1+ = T1+ \ Q4^-, while SINST's member is the full piece. Two refereed-side checks now cover the same ground:
  R21 1.6 (direct mirror search, Q/S faces left out, which is harmless because successor faces are T5 faces without
  Q/S members) and `r23_formal_step.py` (all 12 faces, with slopes). **FIX:** cite those; keep L32 as independent.
- **P2:** 11.5 is P1/P2 (M22), correct for Annals q. For mirror q cite P2m (11.11(a), `annals_mirror_sym.py`) and
  11.20.
- **Theorem's input list:** add P4 and Lemma 7.3 T4/T5 at Q (needed by the match => successor step). Both are
  inputs of canonical (R2) already, so the footing is unchanged.
- **11.22 / 11.23:** quoted correctly; add 11.23 (sec. 4).
- **L21 Lemma 0 as the s = 0, 2 case:** consistent with the table (for even s the two forms coincide); not checked
  against JC.md beyond that.

## 6. Certificate: rerun and mutants

### 6.1 Rerun from a clean copy
`git archive HEAD | tar -x` into a scratch directory, `PYTHONDONTWRITEBYTECODE=1`, `ulimit -v 4000000`, nice.

| K | exit | time | diff vs committed log |
|---|---|---|---|
| 300 | 0 | 1 s | byte-identical |
| 600 | 0 | 5 s | byte-identical |
| 1500 | 0 | 54 s | byte-identical |

SINST sec. 3's table matches the logs (e.g. 1500: T4 5,984 + 3,160 + 3,160 = 12,304; T5 6,320 + 3,096 + 3,096 =
12,512; terminals 3,472 + 8,832 = 12,304).

### 6.2 Probe (`r23_sinst_probe.py`, checks unchanged, counters added; logs 600 and 1500)
- 4 junction faces x 3,076 circles = 12,304 chains at 1500; the other 8 faces are skipped by the `@0` filter, as
  intended (the trace starts at junction faces).
- Every chain ends at a terminal; none ends unmatched, by a failed nesting, or at the depth cap.
- Q_{j+1} = C1(Q_j): 12,512/12,512.
- Levels at 1500: level 0 T4 s = 1, 3 (6,152 each); levels 1-6 T5 s = 0, 2 only (3,160 / 1,936 / 848 / 216 / 64 / 32
  each). The certificate exercises the step at most 6 times in a row; the induction is what covers depth.

### 6.3 Mutants (`r23_mutate.sh 300`, log `r23_mutate_300.log`; clean archive, bytecode cache off)

| mutant | what | expected | result |
|---|---|---|---|
| baseline | | PASS | PASS |
| SM1 | T4 Z twin prediction with (a + i a)/2 | FAIL | FAIL (all 1,152 T4 rows; T5 rows untouched) |
| SM1b | T5 Y/Z twin predictions with the inner factor un-conjugated | FAIL | FAIL (all 192 T5 rows) |
| SM2 | Def. 9.3 slope shift not accumulated for children | FAIL | FAIL |
| SM3 | no nesting target classified as a T_Q copy | should FAIL if the claim were gated | **PASS** |
| SM4 | chains cut after level 0 (`range(1)`) | should FAIL if termination were gated | **PASS** |
| SM5 | `annals_odo` Def. 9.3 slope offset (a - i a)/2 | | `annals_odo` E96 fails at c = 4 before any SI check |

Negative control: confirmed. With i^s in place of (-i)^s the check fails at every odd-s row and holds at every even-s
row (rerun logs, 300/600/1500).

**FIX (gating):** SM3 and SM4 show two claims of SINST sec. 3 that RESULT does not enforce: "every sub nesting is into a
T_Q copy" (the "OTHER parent tile" and "Q's C1 tile" counters are not in `bad`), and "every chain reaches a terminal"
(a chain that runs out of `range(40)` is dropped silently). Both hold on the committed data (probe), so no number
changes. Add to `bad`: any "nest sub: target is" key other than "a T_Q copy", and chains started != terminals.

## 7. List of fixes
1. Sec. 2 base: add mirror q (centre C3, v(C2, C3) = -i v32, slope i a32; P2m, 11.11(a), 11.20).
2. Sec. 2 step: import R21 1.4 (match => successor); add P4 and Lemma 7.3 T4/T5 at Q to the inputs.
3. Sec. 2 step: define the successor member by the identity (target, child label), not by square containment.
4. Lemma T (T2): state that the step carries child vectors to pair vectors (nv13 = i v30(B), na13 = -i a30(B), etc.),
   which is what lets the base use a32 for Q2's a_i0. Optionally drop the unused a-flip bullet.
5. Citations: R21 status; mirror Q via R21 1.6 and `r23_formal_step.py` (L32 independent); credit 11.23; cite 11.20
   for one unit parent.
6. `sinst_check.py`: gate the T_Q-copy claim and chain termination.

## 8. Fix check: L27 87185d1 (logs dcc5492, merged at f7c553e)

Method: I read the SINST.md and sinst_check.py diffs against a809d25. I ran `r23_fixcheck.sh` (log
`r23_fixcheck_300.log`) on a clean archive of f7c553e, with the bytecode cache off. It runs sinst_check at 300, the
built-in `--mutant-SM3/SM4` flags, and two sed mutants of the same gates written independently of L27's flags.

| fix (sec. 7) | status | reason |
|---|---|---|
| 1. Mirror base | CLOSED | Sec. 2 base now splits Annals q (C2's quadruple, v32, a32) and mirror q (stored C3's quadruple, v(C2, C3) = -i v32, slope +i a32 = tau(-i v32); P2m, 11.11(a), 11.20). This matches `r23_base_centre` and `r23_formal_step`. |
| 2. Match => successor, inputs | CLOSED | R21 1.4 steps 1-3 are written into the step. P4 and Lemma 7.3 T4/T5 at Q (IH) are in the theorem's input list. |
| 3. Member defined by the identity | CLOSED | The step defines each successor member as the piece named by "member + lambda = target (or its Def. 9.3 child with that label)", and states that no uniqueness of square containment is used. |
| 4. Pair vectors in (T2) | CLOSED | Added to Lemma T with the six relations as I gave them. The unused a-flip bullet is kept and marked as such, which is fine. |
| 5. Citations | CLOSED | dt2b_sym now reads R21 PASS WITH FIX; mirror Q cites R21 1.6 and `r23_formal_step`, with L32 independent; 11.20 for one unit parent; 11.23 credited. Nit: "(F2)" dropped from the canonical (R2) input list. L32 lists it as an input of Prop. A, so restore it unless the drop is deliberate. |
| 6. Gates | CLOSED | RESULT now requires chains terminal = chains started (> 0), and sub nestings into a T_Q copy > 0 with 0 elsewhere. |

Reruns (clean f7c553e, K = 300):
- baseline: RESULT PASS, log byte-identical to the committed one; gates 1,152 / 1,152 terminal, 384 T_Q-copy subs,
  0 other.
- built-in `--mutant-SM3` and `--mutant-SM4`: RESULT FAIL, logs byte-identical to the committed ones (SM3: 0 T_Q-copy,
  384 other; SM4: 960 / 1,152 terminal).
- independent sed mutants of the same two sites: RESULT FAIL, same counts. So the gates do not depend on L27's flags.

Not covered by this check: the new sec. 4 (S-trace, Lemma F) and the `--mutant-R` control. They were added after my
review and are outside these fixes. One remark on a first read: Lemma F's R-tile bullet uses the a-side flip
(a_0k = -i a_k0). Since 11.23 *defines* the R figure slope with that a_0k, this is consistent, but it is the first place
where that bullet of (T1) is used for an a-quantity. My sec. 1 remark ("never used") applies to secs. 0-2 only.

**Verdict on the fixes: all six CLOSED.** SINST secs. 0-2 now stand at PASS, with one nit ((F2) in the input list).

## 9. SINST sec. 4, (S-trace) (be17f61, ee3e881, with the 87185d1 edits; checked at 18c11ca)

### 9.0 Verdict

| item | verdict |
|---|---|
| Statement | PASS |
| Derivation from Lemma F and H_j | PASS (one wording nit on Lemma F's R bullet) |
| Scope: Annals and mirror Q, one unit parent, ROOT4 | PASS |
| Certificate gated | PASS WITH FIX (stale mutant logs; level-0 T rows are tautological, which the text should say) |

Overall **PASS WITH FIX**. Both fixes are nits; neither touches the theorem.

### 9.1 Statement [PASS]
"slope_act(n) = figslope_{q_j}(n) + c_j for the three source members of F_j" is equivalent to REPORT M63's (S-trace),
"slope(M_m) - slope(M_m') = fslope(N_m) - fslope(N_m')". The figure slopes are 11.23's (T: Def. 9.3; R_i^t: T piece
+- a_0k / a_0j with a_0m = -i a_m0; Q/S: Def. 9.3 inside T1+-). The code (`figslopes`) builds R tiles with the same
loop and names as `annals_succ.config`, so mirror names agree.

### 9.2 Derivation [PASS]
- Lemma F, T and Q/S bullets: (T3), with (T2) for Q1. Correct.
- Lemma F, R bullet: correct, but **true by definition**. 11.23 assigns R_i^t the slope (T piece) +- a_0k with
  a_0k := -i a_k0, and the configuration places it at (T piece) +- v_0k with v_0k := i v_k0. Then tau(i v_k0) =
  -i a_k0 is the whole proof. Lemma 9.6 (R_s^t is sla to h0) is not used. It is the reason 11.23's assignment is
  Annals', a separate cited fact. **Nit:** say "by 11.23's definition" and keep 9.6 as context. Likewise "the check
  has teeth exactly where Lemma 9.6 enters" should read "where 11.23's R assignment enters".
- Theorem: H_j gives slope differences = tau(instance offsets). P1/P2 (P1m/P2m at mirror q) give instance offsets =
  figure position differences as forms in M(q_j). Lemma F turns those into figure slope differences. That is three
  lines and correct. It inherits all of sec. 2's inputs and adds none.
- "The same holds for Def. 9.3 subtiles of members": correct by (T3), applied to the actual piece and to the figure
  piece alike.

### 9.3 Scope [PASS]
- Annals and mirror Q: Lemma F is in stored labels and involves no v23. The face sources at mirror q are the `mren`
  images, and `figslopes` names R tiles as `config` does.
- One unit parent: the identities have no curvature. A unit T piece has a figure slope from `unit_quad`. Q1 is never a
  unit (generic needs c(P1) > 4).
- ROOT4: the terminal centre can be the c = 4 root only as Q2 of the base (`r23_root4_probe.py 600`: 288 ROOT4
  terminals, all at level 0, 144 per order). (S-trace) uses G(q) of the last generic q, and ROOT4 enters only through
  its a-vectors in H_0, which P2 covers. Consistent with R20's case split (Q1 is never ROOT4).

### 9.4 Certificate [PASS WITH FIX]
Clean archive of 18c11ca (`r23_strace_check.sh 18c11ca 600`, log `r23_strace_check_600.log`):
- baseline 600: RESULT PASS, byte-identical to the committed log; (S-trace) 5,056 / 5,056 ({Q,S,T} 1,680, {Q,T} 840,
  {S,T} 840, {R,T} 1,696).
- `--mutant-R`: fails at all 1,696 R levels, RESULT FAIL. Gating is real: an "S-trace" key with False is in `bad`.
- My mutants: ST1 (R_i0 with a_0j for a_0k) fails at 848 R levels; ST2 (Q/S figure slope without T1+-'s shift)
  fails at 2,520 level-0 rows; ST3 (R offsets perturbed in the comparison) fails at 1,696. All give RESULT FAIL.

Fixes (both nits):
1. **Stale mutant logs.** The committed `sinst_check_mutR_600.log` and `sinst_check_mutR_300.log` predate 87185d1's
   gates: no "chains started/terminal" lines, no GATE lines. Counts and RESULT are unchanged; regenerate them.
2. **Say which rows carry the test.** At level 0 the members are T0's own pieces. Their figure slopes are their
   hierarchy slopes by the same Def. 9.3 shifts, so the {T,...} part there is a tautology (only the Q/S part has
   content: ST2 bites there). The substantive rows are the {R,T} levels: 1,696 at 600, 12,512 at 1500. SINST should
   quote those as the test count, next to 24,816.

## 10. CEN: the base case at the c4 = 0 centre (L21 JC 2.40-2.42, `c4z3.py`, `c4z_derive.py`; L23 11.21(c)); checked at fc3d413

PROOFMAP open question 7. R19 checked only L21's copies of FE. This section rules on CEN itself.

### 10.0 Verdict

| item | verdict |
|---|---|
| 1. Statement as JC consumes it | PASS WITH FIX (stale status row, singular wording, an encoding gap now closed) |
| 2. Derivation and inputs | PASS |
| 3. Certificate (z3 / sympy), mutants, non-vacuity | PASS |
| 4. Scope (Annals and mirror q, one unit parent) | PASS |

**Proved for all q** (c4(X) = 0, X generic, Annals or mirror order, at most one unit parent), given FE (L23 11.16) and
Annals Lemma 4.1 via L27 CH Fact 1: at x = cent(T0), T1+ and T1- each own exactly a vertical pair of the four squares.
For each of them, the two squares lie in two different level-2 sub-blocks, each square in exactly one, and these form a
same-sign pair ({E1, E3} or {E2, E4}). So A = T1+- is Ford, x is a same-sign seam end of A, and the split is at A
itself (word F).

### 10.1 Statement [PASS WITH FIX]
JC consumes CEN as "(B) base, centres: at the c4 = 0 centre the two-square subtile A is Ford, and x is its same-sign seam
end" (JC 2.26 table, 2.27, EF in 2.13 "Then x is a same-sign seam end E2 or E4 of A'"), with the split at A itself.
c4z3's CEN clause gives exactly that:
- A = T1+- is Ford: c4 = 0 means C1's other parent C4 is a line.
- x owns-two at T1+- and is not a corner (vertical pair).
- The two squares are in two different same-sign sub-blocks, so x is the end of the seam between them on A's
  boundary.

Fixes:
1. **Stale status.** The JC 2.26 (T7) table row "(B) base, centres" still reads "[cert] 104/104 (300), 216/216 (600)".
   It is [proved given FE] by 2.41/2.42. Update the row.
2. **Wording.** "The two-square subtile A" is singular, but at the centre both T1+ and T1- are two-square (N5:
   k(cent) = 2), and CEN proves the clause for both. (EF-centre) then needs only one of the two partners. Say "each of
   T1+-".
3. **Encoding gap, now closed.** c4z3's CEN asks only that *some* same-sign reading exists ("m0[p] and m1[r]"). Ford
   blocks have the T1+/T1- overlap E1 ∩ E2 = [q2, q1)^2, so a square in the overlap would admit both a same-sign and an
   opposite-sign reading. At the centre this never happens. My strengthened check (each centre square in exactly one
   E-block, then same-sign) is UNSAT-negated for all a != b (sec. 10.3). Add it to c4z3, or cite `r23_cen_check.py`.
4. **Inputs listed for CEN.** PROOFMAP N22 lists "FE + size-2 base" for the centre. The size-2 base (c = 4 Ford blocks,
   outside FE) is used only by BF/JUN for T2/T3 blocks. CEN uses T1 = C1 of size n = q1 + q2 >= 3 (c >= 9 > 4), so FE
   covers it. Separately, c4z3's header calls "the stored-slot base q = 3" [cert], while c4z_derive and JC 2.42 call
   STORED [proved by construction, every q >= 3]. Align the header.

### 10.2 Derivation and inputs [PASS]
| step | content | status |
|---|---|---|
| Setting | c4(X) = 0 iff X is the child of Ford C = C1 (size n = q1 + q2, q1 > q2 >= 1) replacing C's line slot | proved (enumerate_quads structure; R19 referee_20 sec. 2.2, cited by 11.21(c)) |
| STORED | stored slot 1 = largest parent, so only line-in-slot-2 / slot-3 placements occur | proved by construction (R16, referee_17 sec. 14) |
| FE | C's stored v_i0 = g_C(p54(q1, q2)), four classes | L23 11.16, proved; R19 PASS WITH FIX |
| Def. 7.1 / Lemma 5.1 | X's vectors by the successor rule, pieces at s (v_kj - i v_kj)/2 | Annals as the repo reads it (annals_odo) |
| Ford piece = q x q square | centres plus sizes determine boxes | L27 CH.md Fact 1 [proved from Annals Lemma 4.1]; units are 1 x 1 |
| L1 | X's six pieces = c4z3's canonical boxes under one D4 map g_X; area 2(n^2 + a^2 + b^2) = c(X) | sympy identities, 4 cases, proved |
| L2 (T1 block) | g_X(C's signed level-2 pieces) = fcz3's E-layout by transpose (line in slot 2) / quarter turn (slot 3), {E1, E3} one sign | sympy, proved (and for any Ford block with the same line, 12 cases) |
| L3 (T1) | C's line in slot 3 iff a > b | proved (4 cases) |
| CEN | the clause above, in the canonical frame | z3, all a, b >= 1, a != b; proved |

fcz3's E-boxes are only names here. For T1, L2 derives the layout and signs from C's own Def. 7.1 pieces, so L24's
fcz3 is not a logical input of CEN.

**Independent corroboration.** L23 11.21(c) reaches the same split by a separate model: 11.14's canonical Ford frame,
all 12 (FE class x placement) cases, ratio cells with a non-vacuity gate. It finds each copy owns two squares at x with
a same-sign split (E4 of copy+, E2 of copy-). The E-labels differ from c4z3's by the frame; the sign partition
agrees. VAL 216/216 at 600.

### 10.3 Certificate [PASS]
Clean archive of fc3d413, bytecode off, nice, 4 GB cap; z3 5.5.0 and sympy 1.14.0 installed for this. Neither script
has a `--log` option; both ran plain.
- `c4z3.py`: exit 0, 2 s, output byte-identical to `c4z3.log`.
- `c4z_derive.py`: exit 0, 3 s, byte-identical to `c4z_derive.log`.
- Non-vacuity in c4z3: (iii) opposite-sign ends exist on T1+-'s horizontal sides (SAT), and (iv) the wrong
  orientation violates CEN (SAT). Both are folded into RESULT (`ok &=`).

Mutants (`r23_cen_mutate.sh`, log `r23_cen_mutate.log`):

| mutant | script | result |
|---|---|---|
| CM1 orientation coset swapped (a < b <-> a > b) | c4z3 | FAIL (all 4 CEN checks SAT) |
| CM2 T1- box shifted one row | c4z3 | FAIL (T1- no longer owns a vertical pair) |
| CM3 Def. 7.1 offset (v + i v)/2 at every level | c4z_derive | **PASS**: an equivalent mutant. It multiplies every offset by i, a global rotation that the free D4 map g_X absorbs; CEN is D4-invariant |
| CM3b the same rotation on the level-2 pieces only | c4z_derive | FAIL |
| CM4 successor rule un-conjugated | c4z_derive | FAIL |
| CM5 slot-2 / slot-3 maps swapped | c4z_derive | FAIL |

Independent check (`r23_cen_check.py`, log `r23_cen_check.log`; imports neither script):
- (a) explicit enumeration a, b <= 40: 3,120 (circle, T1+-) cases, 0 failures; the wrong orientation fails in all 3,120.
- (b) z3, all a != b: the strengthened clause (unique E-block per square, then same-sign) holds for T1+ and T1- in
  both orientations. Gate: hypotheses SAT. Control: wrong orientation SAT.

### 10.4 Scope [PASS]
- Annals q corresponds to C's line in stored slot 3 (X's slots (n, q1, q2), a > b), mirror q to slot 2 (a < b). L1/L2
  run both placements and both lines; CEN runs both cosets.
- One unit parent: q2 = 1 makes b (or a) = 1, inside a, b >= 1; the unit block is 1 x 1.
- a = b cannot occur (q1 > q2 strictly).
- Data: 216/216 split states at 600 (JC 2.26; L23 VAL).

## 11. ROOT4 base: Lemma 7.3 T3-T5 at the two c0 = 4 roots (R20's closure, docs/referee_21.md sec. 2.4; ISSUES I10)

**Verdict: PASS.** R20 both closed and refereed this item, so it had no independent check. I re-derived it from the
definitions (`r23_root4.py`, log `r23_root4.log`). I wrote it before reading `analysis/referee_21/r21_root4.py` and
compared afterwards.

**What I checked.**
- **Quadruples.** `annals_odo.enumerate_quads` gives exactly two c0 = 4 quadruples per period: (4, 1+4i) with
  parents (unit, line, unit) and (4, 7+4i) with parents (unit, unit, line). T3-T5 are translation invariant, so two
  explicit quadruples cover every ROOT4 occurrence. This is a finite proof, given annals_odo's Def. 7.1 tiles at
  c = 4 (whose own E96/SLOPE/L72 checks pass there).
- **EDGE touch**, from annals_tiles73's definitions and REPORT 6.1 EDGE: no common square; the shared unit edges form
  one simple path with at least 1 edge, and its vertex set equals foot(A) ∩ foot(B). A line parent is a point p, which
  touches B iff p is a boundary vertex of B. A triple is pairwise touching with exactly one vertex common to all three
  feet.
- **Instances**, all s = 0..3, placed directly (not via T2):
  - T3 (T0, T0 + i^s v_i0, T0 - i^s v_j0);
  - T4 (T0, T0 + i^s v_i0, T_i at i^s (v_i0 + i v_i0)/2);
  - T5 (T0, T_i at i^s (v_i0 + i v_i0)/2, T_j at i^s (v_j0 - i v_j0)/2) on the stored rotation pairs.

**Results.**

| check | result |
|---|---|
| T3, rotation pairs | 24 / 24 |
| T4 | 24 / 24 |
| T5, rotation pairs | 24 / 24 |
| control: T5 on reversed pairs | fails 24 / 24 |
| control: T4 with Z shifted by one square | fails 22 / 24 |
| info: T3 on reversed pairs | holds 24 / 24 (T3 is symmetric in i, j up to s -> s + 2) |
| info: T4 with Z at i^s (v_i0 - i v_i0)/2 | holds 24 / 24 |

`RESULT PASS`. The second info row means a sign slip in T4's Z placement would go unseen at the roots, because the
tiles are only 2 x 2 and 1 x 1. The statement as used (with +) holds, so this costs nothing here.

**Comparison with R20, after my run.** R20's test is equivalent to mine:
- touch: common boundary edges forming one simple path (exactly two ends), plus vertex-set equality;
- the line is a point on a boundary edge;
- a triple has exactly one common vertex;
- the counts are the same (24/24/24, and reversed T5 fails 24/24).

R20 checks T3 only on rotation pairs and has no second control; neither changes the verdict. Both checks take the
tiles from annals_odo, so neither is independent of L23's construction of the c = 4 tile and its unit parents. That
is the intended reading: ROOT4 is a base case of the same construction.

**For ISSUES I10:** the ROOT4 base (T3-T5 at the two c0 = 4 roots, every rotation, EDGE sense) is now independently
confirmed. T1/T2 at c = 4 (the 2 x 2 tile is a disc and 90-degree symmetric) are trivial and were not part of the
question.

## 12. ROOT4 centres: L23 11.21(d), the (EF-4) tile part at the c0 = 4 roots, and the base it rests on

**Verdict: PASS** for the tile part and for the base. The slope part (LAT/SLOPE given (S-inst)) was not re-derived
here.

**The base it rests on.** T3-T5 at the two roots is sec. 11 (independent, 24/24/24, controls bite). T1/T2 at c = 4
(the 2 x 2 tile is a disc, 90-degree symmetric) are immediate.

**Independent check of 11.21(d)** (`r23_root4_ef4.py`, logs `r23_root4_ef4.log` and `r23_root4_ef4_mut.log`). I
wrote it before reading `annals_ef4_root4.py`; it reads only annals_odo's tiles, v_i0 and Def. 9.3 children.
- Instances from the real tiles at both roots: T4 (s, i) and T5 (s, i, j) for all ordered i != j and s = 0..3. As
  in 11.21, the line is excluded as a member.
- x is the unique vertex common to the three members, the pattern at x must be 2-1-1, and U is the two-square member.
- A split means U's two squares at x lie in two different Def. 9.3 children of U; same-sign means equal signs.
- Partner (my operational reading of 11.21's "the owner itself or one of its Def. 9.3 pieces"): a piece with the split
  child's circle, among the other two members and their Def. 9.3 children, owning an outside square at x that is
  edge-adjacent to the child's square.

| outcome | count | L23 11.21(d) log |
|---|---|---|
| line member, excluded | 40 | (not counted) |
| no unique common vertex (out of scope) | 8 | 8 |
| U is a Q copy | 24 / 24 (never a parent tile) | 24 |
| opposite-sign split | 12 | 12 |
| same-sign split | 12 | 12 |
| partners at the 12 same-sign splits | 24 / 24 exist: 16 the unit member itself, 8 a Def. 9.3 piece of the other Q copy | 16 unit itself, 8 piece of the Q copy |

- Gate: 2 roots found, touching instances present, and at least one same-sign split examined. PASS.
- Mutant `--mut-orient` (U's Def. 9.3 children reflected across the diagonal through T_Q's centre, a wrong
  orientation of the c = 4 base): 16 of 24 partners go missing at 12 combinations, RESULT FAIL. A wrong base is caught.
- After my run I read L23's script: its partner notion is the same ("owner itself or one of its Def. 9.3 pieces"),
  and every count agrees. R21's `r22_ef4_c4ford.py` is a third, data-side check (288 c = 4 faces at 600).

**Remarks.**
- "Other translates by J-invariance (10.15(1))" is the only step outside the finite check. It is the same translation
  invariance used for T3-T5 in sec. 11.
- The orchestrator's message named `analysis/referee_22/`, which is R21's directory. I kept to this report's
  directory, `analysis/referee_23/`, per the brief.
