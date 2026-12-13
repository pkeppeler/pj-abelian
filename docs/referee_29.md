# Referee 29 (session R28): L27 PCHAIN sec. 9, (EF-4) SLOPE at post-Diamond c = 4 splits

Target: `lines/L27/PCHAIN.md` sec. 9 at 344b6c5 (unchanged at branch head b038d35), with `lines/L27/postdiam_slope.py`
(part A) and `lines/L27/postdiam_chain.py` (part B). Brief: docs/lines.md "R28". Context read: README "Proof status",
`lines/L23/PROOFMAP.md` sec. 0, PCHAIN secs. 0-8, SINST secs. 0-2, docs/referee_23.md (SINST), docs/referee_25.md
(PCHAIN), docs/referee_26.md (L24 Lemma 10.4 and LAP 14.9; sec. 7.4), L24 LAP 14.9, 14.10 and Lemma 10.4, JC 2.27.
I did not read L23's work on the post-Diamond SLOPE.

Files (`analysis/referee_29/`):
- `r29_reruns.log`: the five committed logs of parts A and B, rerun from a clean `git archive HEAD` extract;
- `r29_slope.py` (logs `r29_slope_1500.log`, `r29_slope_3280.log`, and three mutant logs): my independent check, own
  code on L23's `annals_odo` model only. Part N: the identity computed numerically with no τ and no formal forest.
  Part L: Lemma T (T3) and the vi0 rule on the data. Part X: the all-k algebra in my own formal arithmetic;
- `r29_mutants.py` (log `r29_mutants_1500.log`): five mutants of my own, applied to copies of L27's two scripts;
- `r29_ef4lift_parent.py` (logs `r29_ef4lift_qcopy_1500.log`, `r29_ef4lift_parent_1500.log`): L24's `ef4lift.py`
  (LAP 14.10) run on a copy, with its role filter switched from "Q copy" to "Q's Diamond parent".

## 0. Verdicts

| item | verdict |
|---|---|
| 1. Claim vs consumers ((EF-4) in JC 2.27, PCHAIN sec. 8) | **PASS WITH FIX** (F4, F5): the statement is exactly JC 2.27's slope clause for a unit C, at both partners, both U roles. Sec. 8 and sec. 9 carry stale status lines |
| 2a. The formal forest is the construction; its gates | **PASS** (nit N1) |
| 2b. Instance enumeration: both U roles, every pattern | **PASS** (nits N2, N3, N6) |
| 2c. "F = e and τ(F) = A_C(e)" proves the slope identity | **PASS**, given SINST H_n and Lemma T, on L23's `annals_odo` model (the same footing as 11.21 (b) and LAP 14.9's finite enumeration) |
| 3a. F quadratic in k: N² = 0, rotation 0 at every step | **PASS WITH FIX** (F3): true for all k by a one-line induction that PCHAIN does not state; it cites a gate to k = 26 |
| 3b. What the all-k step needs from case constancy | **FAIL as written, PASS WITH FIX** (F1, F2). It cites "LAP 14.9's case constancy". The source is LAP 14.10, and 14.10 covers only the Q-copy role. 816 of the 1,760 chain splits (every T5 case) have U = D_{k-1}, and for those k > 26 has no source. I ran 14.10's z3 lift on that role: 12 / 12 patterns pass (sec. 3.3). So the fix exists, but it is not in L24 yet |
| 4. Inputs | see sec. 4 |
| 5. Scripts | see sec. 5 |

**Net status of the cell.**
- 2 <= k <= 26, both roles, both partners: **[proved]**. This is an exact finite computation on L23's `annals_odo`,
  given SINST (refereed) and Lemma T (refereed). It does not use LAP 14.9 or Lemma 10.4.
- k > 26, Q-copy role: **[proved given LAP 14.10 (C1, C2; R25 pending) and Lemma 10.4 DC2]**.
- k > 26, parent role: **[proved given 14.10's parent-role extension]**. That extension is run here (12 / 12), but it
  is not yet in L24 or refereed. It also needs Lemma 10.4 DC2.
- Lemma 10.4 is itself "proved given the cited Diamond piece model and LAP 8.5's FD-ID transfer" (R25). So the k > 26
  part also sits under FD-ID (R27).

## 1. The claim against its consumers: PASS WITH FIX

**What is consumed.**
- JC 2.27 (EF-4): at the split, the piece of circle C(S_i) at t_abs(S_i) + r_i e_i is an actual piece, it owns s_i', and
  it is "lattice-related to S_i (translation in Λ, slope difference A v)". This must hold for both i at a junction.
- For a unit S_i we have r_i = 1, v = e_i and Λ = Z². So the slope clause reads slope(P_i) - slope(S_i) = A_{C(S_i)} e_i,
  with "slope" the absolute piece slope S(C) + Σ al.
- PCHAIN sec. 8 needs this in the post-Diamond row (Diamond-centred terminal with A_n a Diamond; 1,760 at 1500).

**What sec. 9 claims.**
- The claim is that same identity, slope(P_i) - slope(S_i) = A_C(e_i) with C = C(S_i), for both i.
- U ranges over both roles, as part B's census shows: Q copy 944, D_{k-1} 816. Nothing weaker is claimed.
- The partner is the piece of C(S_i) owning s_i', at translation t(S_i) + e_i. Part A checks the numeric part of F
  equals e_i. My part N looks the partner up directly by circle and translation (t(S_i) + e_i), at depth <= 2 below
  any non-U member. It is unique in 1,176 / 1,176 cases and is a unit owning s_i'.
- Off-parity instances are not consumed. DT2(b) excludes them, and they split opposite-sign at a non-c = 4 tile (my
  control: 0 off-parity c = 4 same-sign splits).
- The k = 2 case with A_n the c = 4 Ford parent is a different row of sec. 8 (11.21 (b)), not this cell.

**Fixes.**
- **F4 (stale status lines).**
  - Sec. 8's Summary still says the slope part is "Open at post-Diamond c = 4 splits".
  - The post-Diamond tile-part cell still reads "[proved 2 <= k <= 26, cert k > 26] LAP 14.9". L24 now labels 14.9 /
    14.10 "[proved all k >= 2]" for the Q-copy role, pending R25.
  - Sec. 9's last paragraph says the cell "becomes ..." without the role split of F1.
  - Rewrite all three to the net status above. PROOFMAP sec. 0 row c ("open") and the README need the same update
    (orchestrator).
- **F5 (credit and scope of the "finding").**
  - Sec. 9's "A finding for L24 / R25" (parent role missing from 14.9's enumeration) is R25's E4 (docs/referee_26.md
    sec. 7.4), which R25 had already reported. Cite it.
  - Also say what part A adds: for 2 <= k <= 26 it supplies the parent-role tile identity itself (partner unique,
    F = e). So the k <= 26 SLOPE claim does not wait on L24 adopting E4.

## 2. Part A

### 2.1 The formal forest is the construction: PASS
- **Same traversal and rule.** The forest is `enumerate_quads`'s own traversal and successor rule
  nv = (b21 - i b32, b32, b13 + i b32), applied to triples (num, α, β). Here num is the numeric value and α V21 + β V32 is
  the formal value.
  - The root has num = (1, 0, -1), and V21, V32 are free symbols. Numerically V32 = 0: v32 is the pair vector between
    the two root lines. Formally τ(V32) = a32 = -1.
  - So the numeric part does not determine the formal part. That is the point: a position coincidence says nothing
    about slopes (SINST's proviso). F = e is the tile part. τ(F) is the slope.
- **Gates.**
  - The numeric part and P equal annals_odo on all 4,024 circles.
  - τ(formal v) = annals_odo's a on every Diamond and c = 4 quadruple. That is Lemma T (T2) on the data; it holds
    structurally because the a-rule has matrix conj(M).
  - I rebuilt the forest in my own code (part X) and get the same: P, numeric v, and τ(v) = a on every Diamond / c = 4
    quadruple to 3280.
- **Def. 9.3 offsets.** `children()` uses the slot map {1: v32, 2: v13, 3: v21} and the offset ±(w - i w). That is
  `annals_odo.build` (labels (1, ±) on P[0] with v32, (2, ±) on P[1] with v13, (3, ±) on P[2] with v21).
  - My part L checks every Def. 9.3 child of every Diamond and c = 4 tile to 1500 against the stored placement and
    slope shift: doubled-centroid offset ±(w - i w) and slope offset ±(a + i a)/2. 308 / 308.
  - It also checks that annals_odo's a_i0 is the conjugate rule (a10 = a13 + i a21, ...), so τ(fvi0) = a_i0. 52 / 52.
  - Part A checks the numeric child offsets only in aggregate, through F = e (nit N1).

### 2.2 Instance enumeration: both roles, every pattern: PASS
- **Instances.** Instances are placed at SINST sec. 0's offsets, doubled:
  - T4: Q copy at 0, Q copy at 2 i^s v_m0, P_m at i^s (v_m0 + i v_m0);
  - T5: P_m at i^s (v_m0 + i v_m0), P_n at i^s (v_n0 - i v_n0).

  This covers all s, all m and all ordered m ≠ n. U is any Diamond member owning two squares at x, so it is a Q copy
  (as X or Y) or Q's Diamond parent (as Z in T4, or as either T5 member). That covers both roles.
- **Coverage of the chain cases.** SINST H_n says the terminal source triple is an instance of exactly this table,
  translated. Relative positions and slopes are translation-invariant, so every chain split is one of these patterns.
  Part B confirms this on all 1,760 chain splits, independently.
- **Counts reproduced by my own enumeration** (`r29_slope_1500.log`, my key includes i and j):
  - in-scope splits: Q copy 200 T4 + 100 T5 (k = 2..26), parent 96 T4 + 192 T5 (k = 3..26);
  - 1,176 partner identities;
  - 24 patterns, 12 per role, each seen at >= 4 values of k.

  L27's pattern key omits i, but it has no collisions: I instrumented a copy, and it has 48 keys, 1,176 entries and 0
  overwrites.
- **Skips.** Part A drops instances without a unique common vertex, silently: 300 good-parity T5 instances at 1500,
  6 per Diamond. These are never Lemma 7.3 instances, so they cannot be chain terminals, and dropping them is harmless.
  But they should be counted (N2). "Descent ends without a two-piece split" is counted but not gated (N3; it occurs 0
  times).

### 2.3 Does "F = e and τ(F) = A_C(e)" prove the slope identity? PASS
- **The chain of equalities.**
  1. slope(P_i) - slope(S_i) = [slope(M) - slope(U)] + τ(child offset of P_i) - Σ τ(descent offsets). Here M is P_i's
     member. This is (T3) of Lemma T: each actual slope shift is τ of half the doubled position offset.
  2. slope(M) - slope(U) = τ(instance offset of M - instance offset of U), by SINST H_n at the terminal. These are
     identities in 𝓜(Q_n), and 𝓜(Q_n) ⊂ 𝓜(root) compatibly with τ by (T2).
  3. Hence slope(P_i) - slope(S_i) = τ(F). F is the formal sum that part A builds along the actual paths. This is the
     SINST Corollary, with F an identity of forms, not a numerical coincidence.
  4. τ(F) = A_C(e_i) is then checked exactly.
- **Independent confirmation.** My part N recomputes all 1,176 identities with no τ and no formal forest:
  - member slopes from SINST's table with annals_odo's a_i0;
  - descent and partner slopes from annals_odo's stored al;
  - partner looked up by translation.

  Result: 1,176 / 1,176. Part B does the same on the real chains: 3,520 / 3,520, rerun byte-identical.
- **Strength.** In 294 of the 1,176 cases A_C(e) = 0 (e in the kernel of a unit circle's A), so there the identity
  reads slope(P) = slope(S). A mutant that predicts 0 would survive in those cases. That is why `--mut-sign` leaves
  294. My mutants below kill all 1,176, or all depth-1 cases.

## 3. The all-k step

### 3.1 N² = 0 and rotation 0 at every step: PASS WITH FIX (F3)
- **N² = 0 is an algebraic identity.** M = step at rotation 0, N = M - I, and N(v21, v32, v13) = (-i v32, 0, i v32).
  Applying N again gives (-i·0, 0, i·0) = 0. No data is needed.
- **Rotation 0 at every step is structural.**
  - `enumerate_quads` stores a circle's quadruple as P = (generator, A1, A2). The generator is the circle it was
    reflected from.
  - D_m is generated from D_{m-1}, so P[0](D_m) = D_{m-1}.
  - D_{m+1} is the reflection of D_{m-1} in (D_m, u1, u2), that is, of P[0](D_m), which is rotation 0.
  - So D_m = D_2 + (m - 2)(D_3 - D_2) for all m. PCHAIN cites only the gate to k = 26. **F3:** state this induction;
    the gate is a check, not the proof.
  - My part X confirms the affine law on every Diamond to 3280 (k = 40).
- **A consequence that F2 uses.** The step keeps v32 (nv32 = b32), so formal v32 is constant along each chain (checked
  to k = 40). Hence the two D_{m-1} pieces of D_m sit at doubled offsets ±(v32 - i v32) from D_m's centroid, with the
  same vector at every m.

### 3.2 Is F quadratic in k? Yes, given a constant recipe: PASS
- Fix a pattern's recipe: the instance (kind, s, i, j), the U member, the descent label at the Diamond levels, the
  D_2 → c = 4 label, S_i's label, and the partner's member and its Def. 9.3 label (or none).
- Then F(k) has these parts:
  - instance offsets, linear in D_k's formal vectors, so affine;
  - Σ_{m=3}^{k} (or Σ_{m=3}^{k-1} in the parent role) of ±(w_m - i w_m), with w_m a fixed slot of D_m, so quadratic;
  - two constant offsets (D_2 → c = 4 and c = 4 → S_i);
  - the partner's child offset, a slot of D_k or D_{k-1}, so affine.
- So F is quadratic, and so is τ(F), coefficient by coefficient. A quadratic equal to the constant A_C(e) at 25 (or
  24) values of k is identically equal.
- Part A checks the quadratic fit at every k <= 26. My part X does more: it rebuilds F(k) from the recipe in my own
  formal arithmetic for every k up to 200 and checks num F = e and τ(F) = A_C(e):
  - 8,352 (pattern, partner, k > 26) cases with recipes read at 1500;
  - 7,680 with recipes read at 3280;
  - all pass.

  This tests the algebra of the step. It assumes the recipe is constant, which is the hypothesis of sec. 3.3.
- **Real data past k = 26.** `r29_slope_3280.log` (k <= 40): 924 in-scope splits, 1,848 / 1,848 identities, both
  roles. All 24 recipes are unchanged from k <= 26. This is a certificate, not a proof.

### 3.3 What the step needs from case constancy: FAIL as written, PASS WITH FIX (F1, F2)
PCHAIN sec. 9 says: "If for all k the descent label is constant (Lemma 10.4's pole-to-pole descent) and the partner's
member and label are constant (LAP 14.9's case constancy), then F is quadratic." Exactly this is needed, per pattern
and for all k > 26:

| need | what supplies it | covers |
|---|---|---|
| (a) the instance at that pattern has x(k) as its unique common vertex, and U owns the same two squares (the same pole of U) | LAP 14.10 (C1) + (C2), z3 for all k >= 3 | **Q-copy role only**: `ef4lift.py` keeps `M[two[0]][0] == Q.C` |
| (b) the Diamond-level descent label is the same at every level and every k | Lemma 10.4 DC2 (a pole of T_m goes to the pole of D_lo or D_hi) + the identification of D_lo / D_hi with a fixed Def. 9.3 label | DC2: all k (z3; frame transfer via LAP 8.5 / FD-ID). The label identification is asserted in 14.10 ("through the same-labelled D_{m−1} piece") but not proved there. It follows from sec. 3.1's v32 constancy: D_lo and D_hi sit at ∓(v32 - i v32)/2, a fixed vector |
| (c) the D_2 → c = 4 label, S_i's label, C(S_i) and e_i | fixed by (a) + (b): the same pole of the fixed D_2 and c = 4 tiles; annals_odo places pieces by translation only | all k, once (a), (b) hold |
| (d) the partner's member and label | no separate input. Once (a)-(c) fix the case, the recipe's partner is an actual piece (a member or its Def. 9.3 child) at an affine position, and "position = t(S_i) + e_i" is an equality of affine functions, true at >= 2 values of k (part X: num F = e for all k) | all k, given (a)-(c) |

- **F1 (the gap).** For the parent role (U = D_{k-1}: 816 / 1,760 chain splits, including all 640 T5 cases), (a) has
  no source for k > 26. LAP 14.9 enumerates Q copies only (R25's E4, not yet adopted by L24). LAP 14.10, the actual
  case-constancy lemma (0f950e6, which landed in parallel with 344b6c5), has the same filter. So "all k given L24's case
  constancy" is not supported for the parent role.
- **The fix exists.** `r29_ef4lift_parent.py` runs a copy of `ef4lift.py` (z3 5.5.0) with the filter switched to "U =
  Q's Diamond parent". At 1500 it gives:
  - 12 patterns, affine fits verified at every k;
  - discrete data constant;
  - (C1) and (C2) unsat-of-negation for all k >= 3 in **12 / 12**;
  - shape 52 / 52, non-vacuity, and the x-shift mutant detected in every pattern: RESULT PASS.

  With the unchanged filter it reproduces L24's committed `ef4lift_1500.log` exactly.
- **Required:** L24 adopts the extension in 14.10 (both roles, 24 patterns), and R25 referees it with the rest of
  14.10. Until then PCHAIN should label k > 26 as "Q-copy role given LAP 14.10; parent role given 14.10's extension
  (run by R28, not in L24)".
- **F2 (citations and the missing sentence).**
  - Replace "LAP 14.9's case constancy" by "LAP 14.10 (C1), (C2)".
  - Write out (b)'s label identification (v32 constant ⇒ D_lo has a fixed label), or cite where it is proved.
  - Say that (c) and (d) follow from (a), (b) and affinity, so 14.10's "partner constant, recorded over k = 3..26" is
    not an input.
  - Note that (b) inherits Lemma 10.4's footing: the cited Diamond piece model and LAP 8.5 FD-ID (R27).

## 4. Inputs, against source and referee status

| input | where sec. 9 uses it | source and status | check here |
|---|---|---|---|
| SINST H_n at Diamond-centred terminals | step 3: slope(M) - slope(U) = τ(instance offset) | SINST sec. 2, "Terminal" paragraph: the last step goes from generic Q_{n-1} to Ford or Diamond Q_n = C1(Q_{n-1}), so Diamond-centred terminals are covered. R22 (docs/referee_23.md sec. 2.3) PASS; overall PASS WITH FIX, all fixes CLOSED (referee_23 sec. 8, as R24 records in referee_25 sec. 7.3) | Matches. Part B's rerun shows the twin offsets hold at every FD terminal row (12,304 rows, "FD/other" 5,984 + 6,320). My part N uses the table as stated, with (-i)^s, and the identity holds 1,176 / 1,176 |
| Lemma T ((T1)-(T3)) and its Corollary | step 3 | SINST sec. 1; R22 PASS (referee_23 sec. 1), with the implicit pair-vector input written into (T2) | Matches. Part L: (T3) 308 / 308 children of Diamond and c = 4 tiles; the vi0 a-rule 52 / 52. Mutant SM5 (R22) shows (T3)'s conjugation is forced by annals_odo's gluing |
| L24 Lemma 10.4 (DC1-DC3) | all-k step only, item (b) of sec. 3.3. For k <= 26 part A descends on the model and does not use 10.4 | LAP sec. 10.4: "[proved given the cited Diamond piece model (Annals 4.5/4.6) and LAP 8.5's FD-ID + ρ/shift transfer]". R25 PASS WITH FIX (docs/referee_26.md); LAP says F1-F5 and G1 are applied (0f950e6); PROOFMAP sec. 0 row d still says "fixes pending" | Matches as cited, with one gap: DC2 is in the sec. 4 frame, and turning "D_lo" into a fixed Def. 9.3 label is the sentence F2 asks for. Sec. 9 says "Lemma 10.4 (proved, z3)" in its inputs; it should carry the "given the Diamond model and FD-ID" footing (F2) |
| L24 LAP 14.10 (case constancy) | all-k step, item (a) of sec. 3.3 | `ef4lift.py`: z3 (C1), (C2) for all k >= 3, 12 patterns, **Q-copy U only**. Unrefereed (R25 pending) | Reproduced (`r29_ef4lift_qcopy_1500.log` = the committed log). Missing the parent role (F1). The extension passes 12 / 12 (`r29_ef4lift_parent_1500.log`) |
| L24 LAP 14.9 (tile part) | sec. 9 "Inputs": "for all k, from L24's tile part (LAP 14.9)" | 14.9: [proved] for k <= 26 by enumeration, **Q-copy role only** (R25 E4 open in L24); all k via 14.10 | For k <= 26 part A re-derives the tile identity for both roles (unique partner, F = e), so 14.9 is not needed there. For k > 26, 14.9 contributes nothing beyond 14.10. Cite 14.10 |
| AFF (L23 10.12), Def. 7.1 / 9.3 placements | all-k step (affinity of the members and pieces) | AFF proved, R14 PASS; Def. 9.3 [cited]; along a Diamond chain the formal vectors are affine by sec. 3.1 | No gap |
| L23 `annals_odo` as the model of the construction | everything | the same implementation trust as 11.21 (b) and 14.9's enumeration (R25 sec. 7.3) | Not re-audited here |

## 5. Scripts

**Reruns** (`r29_reruns.log`). From a clean `git archive HEAD` extract, all five committed logs are byte-identical:
- `postdiam_slope_1500.log` and its mutant logs `_mutnoconj_1500`, `_mutsign_1500`;
- `postdiam_chain_1500.log` and `postdiam_chain_mutal_1500.log`.

Exit codes: 0 for both baselines, 1 for all three mutants. Run times: part A about 2 s, part B about 36 s.

**Gates.** Both scripts end with `sys.exit(1)` unless every gate is True, and the SLOPE and partner gates require
witnesses (> 0 True and 0 False). The counts in PCHAIN's text all match the logs:
- part A: 1,176 identities, 4,024 circles, 48 pattern keys;
- part B: 1,760 splits and 3,520 partners;
- mutants: 882 / 1,176 (noconj), 882 (sign) and 3,080 / 3,520 (al) fail.

Nits (no effect on the results; they make the gates harder to fool):
- **N1** (part A): gate per child that the numeric part of the formal Def. 9.3 offset equals the actual
  doubled-centroid offset (2 t + D(P) - D(parent)). It is now checked only in aggregate, through F = e.
- **N2** (part A): count the instances skipped for "no unique common vertex" (300 good-parity T5 at 1500). Gate that
  none of them has a Diamond member owning two squares at a would-be x.
- **N3** (part A): gate "descent ends without a two-piece split" at good parity (0 now).
- **N4** (part A): the N² gate and the "good-parity bottom splits are c = 4 same-sign" gate are True on empty input.
  Require a witness count for each.
- **N5** (part B): a Diamond-centred terminal with no Diamond two-square member is skipped by `if Us:`. Gate that the
  Diamond terminals split as 1,760 post-Diamond + 1,712 with U the c = 4 parent = 3,472.
- **N6** (part A): the docstring says "whose two-square member U is a Q copy". The code takes both roles; fix the
  docstring.

**My mutants** (`r29_mutants_1500.log`; each one is a patch on a copy of L27's script; all are KILLED, exit 1 with
RESULT FAIL):

| mutant | what is wrong | result |
|---|---|---|
| A-dropform | part A: the partner's Def. 9.3 child offset keeps its numeric part and loses its formal part. Positions stay right (F = e still holds) and the slope shift is forgotten | 584 / 1,176 fail (every depth-1 partner) |
| A-otherC | part A: compare with A of the *other* split piece's circle | 1,176 / 1,176 fail (S_1 and S_2 always have different unit circles) |
| A-halfstep | part A: formal part of every Def. 9.3 offset halved | 1,176 / 1,176 fail |
| B-dropchild | part B: the partner's slope without its own Def. 9.3 shift | 1,900 / 3,520 fail |
| B-otherC | part B: as A-otherC | 3,520 / 3,520 fail |

The mutants of my own script (`r29_slope_1500_mutR-*.log`) are all KILLED:
- otherC: 1,176 / 1,176;
- dropchild: 583 / 1,176;
- T3, the Def. 9.3 slope offset un-conjugated (±(a - i a)/2): 1,176 / 1,176.

A-dropform is the one that answers the brief's question. A wrong slope that leaves every position right is caught by
the τ check, so the τ check carries weight beyond the tile part.

**My independent check** (`r29_slope.py`, 1500: RESULT PASS, 23 s; 3280: RESULT PASS, 31 s). It shares only the
`annals_odo` model with L27, and its gates are:
- Lemma T on the data;
- partners unique and slope identity, witnessed;
- both roles in scope;
- off-parity control;
- per-pattern constancy;
- forest and affine law;
- k > 26 extrapolation, witnessed.

## 6. Fixes, in one list

| id | where | fix |
|---|---|---|
| F1 | sec. 9 "All k", label | The parent role (816 / 1,760) has no case-constancy source for k > 26. L24 should adopt the parent-role filter in `ef4lift.py` / LAP 14.10 (R28's run: 12 / 12 pass), for R25 to referee. Until then, label k > 26 as "Q-copy role given LAP 14.10; parent role given 14.10's extension (run by R28, not in L24)" |
| F2 | sec. 9 "All k", "Inputs" | Cite LAP 14.10 (C1), (C2), not "14.9's case constancy". Add the sentence: formal v32 is constant along the chain, so DC2's D_lo / D_hi has a fixed Def. 9.3 label. Say that (c) and (d) of sec. 3.3 follow by affinity, and carry Lemma 10.4's footing (Diamond model, LAP 8.5 FD-ID) into the k > 26 label |
| F3 | sec. 9 "All k" | Replace "rotation 0 at every step (gate)" with the induction: P[0](D_m) = D_{m-1} is the generator, and D_{m+1} reflects it. N² = 0 is algebraic (N v = (-i v32, 0, i v32)). Keep the gates as checks |
| F4 | sec. 8 Summary, the tile cell and the sec. 9 status paragraph; PROOFMAP sec. 0 row c; README | Update to the net status in sec. 0 |
| F5 | sec. 9 "A finding for L24 / R25" | Credit R25's E4 (referee_26 sec. 7.4). Say that part A supplies the parent-role tile identity for k <= 26 |
| N1-N6 | scripts | sec. 5 |

## 7. What I could not check

- **Whether `annals_odo` faithfully implements Annals Def. 9.3 and Lemma 5.1.** I took this as given, as R22 and R25
  did. Every "[proved]" here is on that model.
- **Lemma 10.4 itself.** I did not re-referee it (R25 did), nor whether R25 has confirmed that L24's F1-F5 fixes are
  closed. PROOFMAP sec. 0 still says "pending".
- **LAP 14.10 as a z3 encoding.** I did not referee it (R25's task). I only reran it, and its copy with the role filter
  changed. Its (C3) formula is built but never solved: the partner step rests on the affine-fit argument (my sec. 3.3
  (d)), which I think is enough.
- **FD-ID (R27)**, which Lemma 10.4's frame transfer rests on.
- **The L1-ball SHAPE for all m.** 14.10 gates it to 1,500 (52 / 52) and cites L23 9.7 / 10.12 for all m. Not
  re-derived.
- **L23's independent route** to the same cell. Not read, by instruction.

## 8. Addendum: after L24 5f646bf / 9f4d1da and R25 sec. 10 (checked on claude/sleepy-newton-ik980m at 03b1c0e and 3bee2af)

The orchestrator reported that the F1 gap had been closed upstream. I checked this against the primary sources:
- 5f646bf, 9f4d1da, fad36a2, 7518eda and 93635a7 are all ancestors of the main branch head.
- `ef4lift.py` there no longer has the Q-copy filter. Its committed `ef4lift_1500.log` shows 24 patterns, "Q copy" 12
  and "big Diamond parent D_{k-1}" 12, with C1, C2 and C3 unsat-of-negation for all k >= 3, and both mutants
  (x shift, partner shift) detected.
- R25's docs/referee_26.md sec. 10 reruns it byte-identical and passes it. It closes E4, A2 (C3 is now a real clause)
  and A3 (C(S_i) constant, given F4(ii) = LAP 8.5 G_{D_lo} + FD-ID).
- FD-ID is R27 PASS WITH FIX (docs/referee_28.md).

**(a) Same patterns.** `r29_ef4lift_compare.py` (log `r29_ef4lift_compare_1500.log`) reruns two scripts at 1500 and
dumps the pattern keys of each before the lift:
- the head's `ef4lift.py` (3bee2af; its filter admits U = Q or U ∈ Q.P Diamond);
- my filter-switched copy of the earlier script.

Each key is (chain, kind, U index, ownership bits at x, set of k).
- All 12 of my parent-class patterns are patterns of the head's 14.10, and all 12 carry the head's label "big Diamond
  parent D_{k-1}".
- The head's other 12 are the Q-copy class.
- RESULT PASS.

So L24's extension covers exactly the patterns of my run. `r29_ef4lift_parent.py` stays here as an independent
cross-check.

**Restated verdicts.**
- **3b becomes PASS WITH FIX, citation level.** Items (a), (c) and (d) of sec. 3.3 are now supplied for both classes
  by LAP 14.10 (C1-C3) and R25's A3 ruling. Item (b), the Diamond-level label, is covered by DC2 + F4(ii) as R25
  reads it. My v32-constancy remark (sec. 3.1) is an alternative, model-internal proof of the same point.
- **F1 is now a citation fix.** Sec. 9 should cite LAP 14.10 (both classes, 24 patterns; R25 PASS, referee_26 sec. 10)
  for case constancy, in place of "LAP 14.9's case constancy". The interim label in F1 is withdrawn.
- **F2 is reduced.** Keep "cite 14.10 (C1)-(C3)" and "carry 10.4's footing (F4(ii), FD-ID) into the k > 26 label". The
  label-identification sentence is optional, since R25 sec. 10 A3 covers it.
- F3, F4, F5 and N1-N6 are unchanged. F4 should now also cite R25 sec. 10 and R27.

**Net status of the cell, restated.**
- 2 <= k <= 26, both classes: **[proved]**, as before.
- k > 26, both classes: **[proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS after its fixes closed,
  referee_26 sec. 9, ede2ac6), with 10.4's F4(ii)
  resting on LAP 8.5 G_{D_lo} + FD-ID (R27 PASS WITH FIX)]**, plus the shared inputs SHAPE, AFF, 11.22 and DT1/DT2(b).
- With the citation fixes, sec. 9's claim **[proved for all k >= 2]** is justified, at the same footing as the tile part.
