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
  - v(child, parent) = i v(parent, child) versus a(child, parent) = -i a(parent, child).
  - The mirror genealogy has the same form (L23 M34).
- **(T2) Successor (forest) rule.**
  - v: nv = (b21 - i b32, b32, b13 + i b32); a: na = (c21 + i c32, c32, c13 - i c32) (annals_odo.enumerate_quads).
  - The v-rule is complex-linear with Gaussian coefficient matrix M. The a-rule has matrix conj(M). So τ commutes
    with the forest step and with its inverse.
  - Hence for every circle's quadruple reached from Q by forest steps, its v-vectors are 𝓜-forms in Q's symbols and
    its a-vectors are their τ-images.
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
- By P2 (L23 11.5, an identity of linear forms in (v21, v32)), each junction face's source triple is a T4 instance
  for Q2 = (C2; C3, C5, C6), using only v(C3, C2) = v32.
- The Corollary applied to the pairs (X, Y) and (X, Z) gives the slope column with a(C3, C2) = a32 = τ(v32).

**Step H_j => H_{j+1}.** By canonical (R2) the successor members are:
- the level-j members themselves ("="), or
- their actual Def. 9.3 children ("sub"), and then only of a T_Q-copy: dt2b_sym.py's symbolic nestings for the needed
  instance types; [cert] 18,832 / 18,832 in sec. 3. L32 covers mirror Q.

The successor face's source triple is the next instance. Its centre circle Q_{j+1} is Q_j's C1, whose quadruple is
the inverse forest step of Q_j, so 𝓜(Q_{j+1}) ⊆ 𝓜(Q_j) compatibly with τ by (T2). Then:

    slope(Y_{j+1}) - slope(X_{j+1})
      = [slope(target_Y) - slope(target_X)] + τ(child offset_Y) - τ(child offset_X)    ((T3); offset 0 for "=")
      = τ( [instance offset at level j] + child offset_Y - child offset_X )            (H_j)
      = τ( position(Y_{j+1}) - position(X_{j+1}) )
      = τ( instance offset at level j+1 ),

and the same for Z. The third and fourth equalities are the nesting identities and P1/P2 at level j+1, all
identities of linear forms:
- dt2b_sym.py (W2.md 10.16) for Annals-order Q, with λ ∈ L_Q an integer combination;
- for mirror Q: R21's direct identity search (docs/referee_22.md sec. 1.6; the placements do not involve v23) and L32's
  proof (lines/L32/NOTES.md, awaiting a referee);
- P1 for the T5 faces' instances.

λ enters both targets in the same way, so it cancels in the differences.

**Terminal.** The terminal instance (Ford or Diamond Q_n) is the source triple of the last face. It is again a P1/P2
identity at level q_n, so H_n holds by the same step. Beyond that, 11.21's partner is the owner or the owner's Def.
9.3 subtile, and its slope is τ of its offset by (T3). That is (S-id)'s input, which is L23's half.

**Theorem (S-inst) [proved, given]:**
- P1/P2 (L23, refereed);
- canonical (R2) (Prop. A + input (a) + Lemma B + 6.1-EDGE + (F2), R15 PASS);
- the nesting identity tables (dt2b_sym for Annals Q, R21 refereeing; L32 for mirror Q, awaiting a referee);
- Lemma T (read off Lemma 5.1, the forest rule and Def. 9.3).

## 3. Certificate [cert]

`sinst_check.py K` follows every junction-face chain of every generic C0 (Annals and mirror order, at most one unit
parent), tracking all three members as actual pieces: circle, translation, and slope = S(C) + Σ al.
- Every actual member equals the configuration member's squares at every level.
- Every "sub" nesting finds a unique actual Def. 9.3 child.
- At every level the slope offsets equal the (-i)^s twin offsets: (SI).
- NEG control: with i^s in place of (-i)^s, the check fails at every odd-s row and holds at every even-s row.
  RESULT requires the control to bite.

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
