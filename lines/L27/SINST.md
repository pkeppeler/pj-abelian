# L27: (S-inst), the slope-carrying (R2) along the (P) trace (L23 REPORT 11.22)

Labels: [proved], [cited], [cert]. Script: `sinst_check.py K` (logs `sinst_check_300.log`, `sinst_check_600.log`,
`sinst_check_1500.log`).

## 0. Statement (against L23 11.22's text)

**(S-inst).** Along a (P) trace the members are actual pieces of C0's hierarchy (L23 11.21 / 11.22):
- the base triple consists of level-1 subtiles of T0 and Def. 9.3 children of T1± (the P2 source triples);
- each later member is a source member ("=") or its Def. 9.3 child ("sub").

At every level the source triple (X centre, Y, Z) is a Lemma 7.3 instance for its centre quadruple Q. Write s for the
rotation and v_i0, a_i0 for Q's vectors. Then the actual slopes satisfy:

| instance | position offset from X | slope offset from X |
|---|---|---|
| T4 (s, i), Y | i^s v_i0 | (-i)^s a_i0 |
| T4 (s, i), Z | i^s (v_i0 + i v_i0)/2 | (-i)^s (a_i0 - i a_i0)/2 |
| T5 (s, i, j), Y | i^s (v_i0 + i v_i0)/2 | (-i)^s (a_i0 - i a_i0)/2 |
| T5 (s, i, j), Z | i^s (v_j0 - i v_j0)/2 | (-i)^s (a_j0 + i a_j0)/2 |

The slope column is the image of the position column under the twin map τ of sec. 1.

**Correction to 11.22's wording.** 11.22 writes "T4: Y - X slope = i^s a_i0". The correct rotation is (-i)^s.
- The two forms agree at even s.
- At odd s the i^s form is false on the data: the NEG control of `sinst_check.py` fails at every odd-s row.
- The (-i)^s form is the one in L23's own `annals_96sym.py` relations:
  - R: offset ±v(C,P), slope ±a(C,P), with a(C,P) = -i a(P,C);
  - S: offset i^s (v(P,C) + v(C,P))/2, slope (-i)^s (a(P,C) + a(C,P))/2.
- L21's Lemma 0 ("Q = P shifted by ±v_i, slope ±a_i") is the s = 0, 2 case.

## 1. The twin map [proved]

Let 𝓜 be the free Q(i)-module on symbols v21, v32 of a quadruple, with all other v-symbols defined from them by the
genealogy rules. Let 𝓜' be the same module on a21, a32.

**Definition.** τ: 𝓜 -> 𝓜' is the conjugate-linear map with τ(v_xy) = a_xy and τ(c m) = conj(c) τ(m).

**Lemma T.** τ is well defined and maps every rule used by the construction to its a-counterpart:
- **(T1) Lemma 5.1.**
  - v21 + v32 + v13 = 0 has real coefficients, and the same relation holds for the a's.
  - v10 = v13 - i v21 versus a10 = a13 + i a21.
  - v(child, parent) = i v(parent, child) versus a(child, parent) = -i a(parent, child). (R22: the a-side of this
    bullet is never compared with a stored a-vector; it is kept for completeness.)
  - The mirror genealogy has the same form (L23 M34).
- **(T2) Successor (forest) rule.**
  - v: nv = (b21 - i b32, b32, b13 + i b32); a: na = (c21 + i c32, c32, c13 - i c32) (annals_odo.enumerate_quads).
  - The v-rule is complex-linear with Gaussian coefficient matrix M. The a-rule has matrix conj(M). So τ commutes
    with the forest step and with its inverse.
  - Hence for every circle's quadruple reached from Q by forest steps, its v-vectors are 𝓜-forms in Q's symbols and
    its a-vectors are their τ-images.
  - Pair vectors are intrinsic to the ordered pair of circles (R22, referee_23 sec. 1). The step maps the parent B's
    child vectors to the child's pair vectors:
    - nv21 = v20(B), nv32 = v32(B), nv13 = i v30(B);
    - na21 = a20(B), na32 = a32(B), na13 = -i a30(B).

    These are again conjugate pairs, so "a(P_i, Q) = τ(v(P_i, Q))" holds for whichever quadruple the pair appears in,
    however many steps away.
- **(T3) Def. 9.3 placement** (annals_odo.build, Annals Def. 9.3).
  - The piece T_i^± sits at doubled-centroid offset ±(v - i v) with slope offset ±(a + i a)/2.
  - The canonical tile sits at D0 = D(P1) + (v32 - i v32) with slope S = S(P1) + (a32 + i a32)/2.
  - In every case the slope offset is τ of half the doubled position offset.

*Proof.* Each item is read off the stated formula. A conjugate-linear map respects a linear relation exactly when the
relation's twin has conjugated coefficients, which is what (T1)-(T3) say. ∎

**Corollary (actual pieces).** Let P and P' be actual pieces of C0's hierarchy, each reached from T0 by a chain of
Def. 9.3 children. Write their position difference as a formal sum of Def. 9.3 offsets. If that sum equals a form
F ∈ 𝓜 by identities in 𝓜 alone, then slope(P') - slope(P) = τ(F) evaluated at Q's a-vectors.

*Proof.* Both slopes are canonical slopes plus sums of Def. 9.3 slope offsets (annals_odo: slope = S(C) + Σ al). By
(T3) each summand is τ of the matching position summand, and τ is additive on 𝓜. ∎

The proviso is essential. A numerical coincidence of positions that is not an identity in 𝓜 would say nothing about
slopes. So everything below is arranged so that every position relation used is an identity of linear forms.

## 2. (S-inst) by induction along the trace [proved, given the cited identity tables]

**Hypothesis H_j** at level j: the actual members X_j, Y_j, Z_j satisfy the table of sec. 0 for Q_j. In other
words, their position differences are the instance offsets as identities in 𝓜(Q_j), and their slope differences are
the τ-images.

**Base H_0.**
- The members are T-pieces of T0 and Q/S pieces (Def. 9.3 children of T1±). Their positions relative to cent(T0) are
  𝓜(q)-forms: Def. 9.3 for q, and for Q/S via Q1 = (C1; C4, C2, C3) with u = inverse step (L23 annals_76sym, VAL).
- **Annals-order q.** By P2 (L23 11.5, an identity of linear forms in (v21, v32)), each junction face's source triple
  is a T4 instance for Q2 = (C2; C3, C5, C6), using only v(C3, C2) = v32. The Corollary applied to the pairs (X, Y)
  and (X, Z) gives the slope column with a(C3, C2) = a32 = τ(v32).
- **Mirror-order q** (fix after R22, referee_23 sec. 2.1). C2 is then the parent of C3, so the centre is stored C3's
  quadruple and the pair vector is v(C2, C3) = -i v32 (mirror genealogy; P2m, L23 11.11(a), 11.20). The slope is
  a(C2, C3) = +i a32 = τ(-i v32). The table holds with these vectors.
  - R22's `r23_base_centre.py 600`: centre = stored P2 at Annals q (1,680 / 1,680), stored P3 at mirror q
    (1,680 / 1,680).
  - R22's `r23_formal_step.py` checks both orders as identities, 8 / 8 base rows.

**Step H_j => H_{j+1}.** Which face is the successor (fix after R22 sec. 2.2, importing R21's referee_22 sec. 1.4):
1. a nesting match of face f, translated by λ, puts ρ(f) + λ at a common vertex of X, Y and Z (P4);
2. Lemma 7.3 T4/T5 at Q (induction hypothesis) gives exactly one common vertex, x;
3. the ρ's are distinct mod L_Q (P4).

So the matched face is the successor. **The members are defined by the identity, not by squares:** each successor
member is the actual piece named by the identity "member + λ = target" (target "=") or "member + λ = the target's Def.
9.3 child with that label" ("sub"). It has the same circle and centroid as the configuration member, hence the same
squares, and its slope is defined through the chain of Def. 9.3 children. No uniqueness of square containment is
used. The successor members are:
- the level-j members themselves ("="), or
- their actual Def. 9.3 children ("sub"), and then only of a T_Q-copy. This is formal: every needed row of
  dt2b_sym.log nests by "Xsub" or, for T4, "Ysub", and R22 re-derived it. It is also [cert] and now gated (sec. 3).

The successor face's source triple is the next instance. Its centre circle Q_{j+1} is Q_j's C1, whose quadruple is
the inverse forest step of Q_j, so 𝓜(Q_{j+1}) ⊆ 𝓜(Q_j) compatibly with τ by (T2). Then:

    slope(Y_{j+1}) - slope(X_{j+1})
      = [slope(target_Y) - slope(target_X)] + τ(child offset_Y) - τ(child offset_X)    ((T3); offset 0 for "=")
      = τ( [instance offset at level j] + child offset_Y - child offset_X )            (H_j)
      = τ( position(Y_{j+1}) - position(X_{j+1}) )
      = τ( instance offset at level j+1 ),

and the same for Z. The third and fourth equalities are the nesting identities and P1/P2 at level j+1, all
identities of linear forms:
- dt2b_sym.py (W2.md 10.16; R21 PASS WITH FIX, fixes applied) for Annals-order Q, with λ ∈ L_Q an integer
  combination;
- for mirror Q: R21's direct identity search (docs/referee_22.md sec. 1.6; the placements do not involve v23) and R22's
  `r23_formal_step.py` (all 12 faces, with slopes, 12/12 per order). L32's proof (lines/L32/NOTES.md) is kept as an
  independent, unrefereed source;
- one unit parent: L23 11.20;
- P1 for the T5 faces' instances.

λ enters both targets in the same way, so it cancels in the differences.

**Terminal.** The terminal instance (Ford or Diamond Q_n) is the source triple of the last face. It is again a P1/P2
identity at level q_n, so H_n holds by the same step. Beyond that, 11.21's partner is the owner or the owner's Def.
9.3 subtile, and its slope is τ of its offset by (T3). That is (S-id)'s input, which is L23's half.

**Theorem (S-inst) [proved, given]:**
- P1/P2 (L23 11.5; P2m 11.11(a) and 11.20 at mirror and unit-parent q);
- canonical (R2) (Prop. A + input (a) + Lemma B + 6.1-EDGE + (F2), R15 PASS; (F2) independently checked by R15 sec. 10).
  Restored after R22's nit: the drop was not deliberate. Prop. A uses (F2): x lies in exactly three cells;
- P4 (ρ distinct mod L_Q) and Lemma 7.3 T4/T5 at Q (induction hypothesis), for the match => successor step;
- the nesting identity tables: dt2b_sym for Annals Q (R21 PASS WITH FIX); R21 1.6 (with P4 at mirror Q, L23 11.11 / 11.20: the search omits the Q/S faces, which is safe because ρ's are distinct mod L_Q) and R22's r23_formal_step for mirror
  Q;
- Lemma T, read off Lemma 5.1, the forest rule and Def. 9.3 as annals_odo implements them (L23 secs. 5, 9).

**Credit.** L23 11.23 (M61) states and certifies the twin rule (i^s -> (-i)^s, a_0i = -i a_i0) at terminal faces with
figure slopes, alongside 11.22's statement. R22 (referee_23) refereed secs. 0-2: PASS WITH FIX, fixes applied here.

## 3. Certificate [cert]

`sinst_check.py K` follows every junction-face chain of every generic C0 (Annals and mirror order, at most one unit
parent), tracking all three members as actual pieces: circle, translation, and slope = S(C) + Σ al.
- Every actual member equals the configuration member's squares at every level.
- Every "sub" nesting finds a unique actual Def. 9.3 child.
- At every level the slope offsets equal the (-i)^s twin offsets: (SI).
- NEG control: with i^s in place of (-i)^s, the check fails at every odd-s row and holds at every even-s row.
  RESULT requires the control to bite.
- **Gates (added after R22 sec. 6.3).**
  - Every chain reaches a terminal (chains terminal = chains started).
  - Every "sub" nesting targets a T_Q copy, and such nestings occur.
  - R22's mutants now FAIL: `--mutant-SM3` (no target classified as a T_Q copy) and `--mutant-SM4` (chains cut after
    level 0). Logs `sinst_check_mutSM3_300.log`, `sinst_check_mutSM4_300.log`.

| K | levels checked | SI | NEG control at odd s |
|---|---|---|---|
| 300 | 1,344 (T4 odd s 1,152, T5 s even 192) | 1,344 / 1,344 | fails 1,152 / 1,152 |
| 600 | 5,056 (T4 odd s 3,360, T5 s even 1,696) | 5,056 / 5,056 | fails 3,360 / 3,360 |
| 1500 | 24,816 (T4 odd s 12,304, T5 s even 12,512) | 24,816 / 24,816 | fails 12,304 / 12,304 |

- Rows by centre quadruple, to 1500:
  - Annals-order Q: T4 3,160, T5 3,096;
  - mirror Q: T4 3,160, T5 3,096;
  - Ford/Diamond terminals: 12,304 (T4 5,984, T5 6,320).
- **Every "sub" nesting is into a T_Q copy** (the centre X, or Y of a T4): 18,832 / 18,832 to 1500. None goes into a
  parent tile. So the step in sec. 2 only ever uses Def. 9.3 offsets of Q_j itself. This matches dt2b_sym's
  symbolic nestings for the needed types.

## 4. (S-trace): actual members carry the figure slopes (L23 REPORT 11.23) [proved, given sec. 2]

**Referee:** R22 (referee_23 sec. 9): PASS WITH FIX. The fixes are applied at the end of this section: the {R, T} count
is quoted as the substantive one, and the mutant logs are regenerated.

**Statement (11.23).** L23 certifies (S-inst), LAT and SLOPE at the terminal faces with Annals' **figure** slopes of
G(q):
- T_i^±: Def. 9.3, ±(a_kj + i a_kj)/2;
- R_i^t: the T piece's slope ± a_0k (or a_0j), with a_0m = -i a_m0;
- Q/S pieces and subtiles of members: Def. 9.3 inside the piece.

(S-trace) is the missing link: along the trace, each level's actual members carry these figure slopes, up to one
additive constant per level. That is, there is c_j with

    slope_actual(n) = figslope_{q_j}(n) + c_j   for the three source members n of F_j.

**Lemma F (figure slopes are twins) [proved].** For every piece n of G(q)'s figure,

    figslope(n) - slope(h0) = τ(figpos(n) - cent(T0))

as forms in 𝓜(q):
- T pieces: (T3).
- R tiles: the translation ±v_0k carries slope ±a_0k, and τ(v_0k) = τ(i v_k0) = -i a_k0 = a_0k by (T1). This is Lemma
  9.6's first statement (R_s^t is subtile-lattice adjacent to h0; L23 REPORT 9.3 [proved] for the 12 placements),
  read through τ.
- Q/S: (T3) inside T1±, with Q1's vectors from (T2).

**Theorem (S-trace).**
- By sec. 2 (H_j), the actual differences are slope_act(n) - slope_act(X) = τ(instance offset of n).
- By P1/P2, the same instance offset equals figpos(n) - figpos(X), as an identity of forms.
- So by Lemma F, slope_act(n) - slope_act(X) = figslope(n) - figslope(X) for all three members.
- Put c_j = slope_act(X) - figslope(X). ∎

The same holds for Def. 9.3 subtiles of members, such as the terminal partner "owner's subtile", since (T3) applies
to actual and figure pieces alike.

**Consequence.** With (S-trace), L23's figure-slope certificates (11.23: (S-inst) at 8,920 terminal faces, and
LAT/SLOPE at 10,816 split children) apply to the actual pieces of C0's hierarchy. Within the trace, sec. 2 already
proves (S-inst) for actual slopes directly. The (EF-4) slope clause still needs (S-id), L23's half.

**Certificate** (`sinst_check.py`, now with an (S-trace) check).
- At every level, slope_act(n) - figslope(n) is the same for the three members. Figure slopes are computed exactly
  as 11.23 assigns them.
- Member types along the chains: {T, Q, S}, {T, Q}, {T, S}, and {T, R} (the T5-face levels, with R tiles).
- Mutant `--mutant-R` (R-tile figure slope with a_0k = +i a_k0): (S-trace) fails at every R level (192 / 192 at 300),
  RESULT FAIL. The check has teeth exactly where Lemma 9.6 enters.
- Counts: 300: 1,344 / 1,344; 600: 5,056 / 5,056; 1500: 24,816 / 24,816 (R levels 12,512). Mutant at 600: fails at
  all 1,696 R levels, RESULT FAIL.

**(S-trace) count, after R22 (referee_23 sec. 9: PASS WITH FIX).**
- The substantive test count is the {R, T} levels: 12,512 at 1500, and 1,696 at 600.
- At level 0 the members are T and Q/S pieces of T0 itself. There, "actual = figure + const" is the definition of the
  figure slopes (Def. 9.3), so it is tautological.
- At the {R, T} levels the figure assigns an R tile the slope of a T piece ± a_0k, and the trace reaches it as an actual
  piece through a different chain of Def. 9.3 children. That is where Lemma 9.6 / Lemma F is tested, and where the
  mutant bites.
- The mutant logs `sinst_check_mutR_300.log` and `sinst_check_mutR_600.log` are regenerated with the current gates.
  Both give RESULT FAIL with exit 1, at 192 / 192 and 1,696 / 1,696 R levels.
- `sinst_check.py` exits 1 on any failed gate.
