# Referee 15: (SS), (LE), (DS), Fact 1', and L25's ledger (CHAINS.md secs. 0, 2.5, 2.6, 3, 4)

Fresh referee, brought in for independence from R14. R14's report (docs/referee_14.md) was read for context. None of
its verdicts are taken on trust here: every item below was re-derived or re-checked with my own code.

Objects, all at `claude/sleepy-newton-ik980m` 84ea6db:
1. (SS), L24 LAP.md sec. 9.1, `sssym.py`, `sscheck.py` (commit ef74c88);
2. (LE), LAP.md sec. 9, `lesym.py`, `lecheck.py` (784201a, 48405db);
3. (DS), LAP.md sec. 9.2, `dsz3.py` (0a5086d);
4. Fact 1', L27 CH.md sec. 7.2, `fact1_check.py` (badb16d);
5. L25 CHAINS.md secs. 0, 2.5, 2.6, 3, 4, including Lemma U in the invariant form of R14 sec. 14.

Labels:
- **[proved]**: every step checked by hand here, plus any machine step that is a proof (z3 unsat over all
  parameters, sympy identities);
- **[cert]**: machine-checked over a finite range only;
- **[cited]**: an Annals statement or another line's result, not re-proved here.

"Certified to c = N" is never read as "proved".

My scripts and logs are in `analysis/referee_15/`. None of them imports anything from `lines/`.
- The census scripts run on R14's from-LaTeX engine `analysis/referee_14/r14_96.py`: Def. 7.1 tiles,
  e.lattice.induct data, Def. 9.3 subtiles. It is referee code, independent of every line's builders.
- The symbolic scripts are self-contained.

Reruns: every script below was rerun from a clean `git archive HEAD` tree. Its log is compared with the committed
one after stripping timing lines.

## 0. Bottom line

| # | item | verdict | real status after this report |
|---|---|---|---|
| 1 | (SS) | **PASS WITH FIXES** (SS-1 to SS-4) | c > 4: [proved] in the sec. 4 frame, given cited inputs. c = 4: an exhaustive finite check (two circles), so proved by exhaustion given the cited vertical-shift symmetry. Transfer to the other orientations: [cited], and not written in 9.1 |
| 2 | (LE) | **PASS WITH FIXES** (LE-1 to LE-3) | [proved] for every Ford F, c = 4 included (lesym is symbolic in q_i >= 1), given (SS) and the same cited inputs. The conditional chain (SS) ⇒ (LE) ⇒ CJ-Lap is closed and not circular |
| 3 | (DS) | **PASS** (two NITs) | [proved] for all k >= 2 in the sec. 4 frame, given the cited Diamond model (Lemma 4.5, L23 9.7) and the transfer. JC 2.20's Diamond exclusion still needs (W2), which is [cert] |
| 4 | Fact 1' | **PASS** (two NITs) | [proved] from Lemma 4.1's layout (FD-ID, cited). The certificate reproduces exactly |
| 5 | L25 ledger | see sec. 5 | |

Citation checks against the Annals LaTeX: arxiv.org is blocked from my container, and I have asked the orchestrator
for the source. Until it arrives, the Annals inputs are checked only for internal consistency and against R14's
from-LaTeX engine (sec. 1.4). Sec. 6 records what was checked against the LaTeX itself.

## 1. (SS): every Ford corner configuration is at a same-sign seam end

### 1.1 The proof, line by line

Statement (LAP 9.1, intrinsic form):
- F is a Ford tile; h is one of the eight S-adjacent placements of F's Ford parents; x is a vertex where F owns
  exactly two squares.
- If x is a 9.6D-failure vertex of h, then x is (q1, 0) or (q2, q), the same-sign seam ends.

| step | check | verdict |
|---|---|---|
| Hypothesis "F owns exactly two squares" | Such an x is a non-corner point of ∂[0,q]^2, i.e. t ∈ [1, q-1] on a side; that is exactly `sssym`'s range. Two squares of a square tile at a vertex are edge-adjacent, so the square diagonal to an inside square is outside F; `Not(inF(s_b))` is implied, not an extra restriction | OK |
| Placements | cent0 + i^s (v_i0 + i v_i0)/2 and slope sig0 + (-i)^s (a_i0 - i a_i0)/2. These are L25 `lemma96.py`'s S-placements (v_0i = i v_i0, a_0i = -i a_i0), and L26 `cmp_df.placements` is the same code. Occupancy in `cmp_cc.py` is keyed by (circle, centroid, slope), so a partner P has exactly h's relations | OK |
| Blocks | T1+ = [0,q1]^2, T1- = [q2,q]^2, T2+ = [q1,q]×[0,q2], T2- = [0,q2]×[q1,q]. **I checked symbolically** that the Def. 9.3 centroids computed from the v-data equal these blocks' geometric centres (`r15_sssym.py`, G). Without that check, the relation table (computed from centroids) and the z3 geometry (computed from boxes) could describe different objects | OK |
| Step A (table) | The table under-approximates the relations: L only via the line or the other Ford parent, S, and no R or general L*. **Soundness needs only that every entry is a genuine relation; missing relations only make step B harder.** I re-derived the table from each circle's own Prop. 5.4 data, not from C0's solved v21: v(C2, C1) = v20(C1) = -q1 + q2 i when C2 is C1's smaller Farey parent, and v(C1, C2) = v10(C2) = q2 + q1 i in the other order. I also added R relations. **My table equals sssym's exactly, 20/20 entries** (S rotation indices differ by 2 in the q1 < q2 order, where sssym's (i v21, -i a21) is the negative of (v, a)(C1, C2); the ± absorbs this, as sssym says) | OK |
| Step B (z3) | 2 orders × 4 sides × 4 diagonals × 22 unrelated pairs = 704 queries, all unsat. My own encoding with my own table also gives 0 counterexamples. A failure needs *every* owner of s_a to be unrelated; the query asks for *any* unrelated owner, which is stronger | OK |
| Non-vacuity | Each of the 20 entries is load-bearing: deleting one makes B sat (20/20, both in sssym and in mine). Excluding the opposite-sign ends instead of the same-sign ones gives 8 sat cases, all at (q1, 0) or (q2, q). Witness: q1 = 2, q2 = 1, x = (1, 3), (H10, T2-) | OK |
| "Every actual corner configuration is such an x" | True **only with** the 9.6D-failure clause in the definition; see SS-1 | FIX |

**Mutations** (`r15_mutants.sh`, log `r15_mutants.log`, on sssym itself; `r15_sssym.py` M1-M5 on mine):

| mutation | sssym | mine |
|---|---|---|
| placements rotated the wrong way | FAIL, 20 counterexamples | 10 sat |
| line relation slope sign flipped | FAIL, 16 | 8 sat |
| a10 = p1 - p i | FAIL, 16 | |
| opposite-sign ends excluded instead | FAIL, 8 | 8 sat |
| printed a30 = -p i | **PASS: a30 is never read by sssym** (NIT SS-4) | Lemma 5.1(b) fails, and the table collapses to 0 entries |

### 1.2 Independent census

`r15_sscensus.py 1500` (log `r15_sscensus_1500.log`) runs on R14's engine: 898 Ford circles (896 with c > 4, 2 with c = 4), both lines, both line
slots, every vertex where F owns two squares, all eight placements. It tests failure with the **full** relation set:
L* with any lattice step and slope A_C λ, R, and S in both directions.

| | c > 4 | c = 4 |
|---|---|---|
| plain-side diagonal pairs, all related | 170,176 | 0 |
| opposite-sign-end pairs, all related | 3,584 | 8 |
| same-sign-end pairs, **all failures** | 3,584 | 8 |
| failures elsewhere | **0** | **0** |

This agrees exactly with `sscheck_1500.log` (129,408 + 40,768 = 170,176; 1,792 + 1,792; 3,584; 8 + 8), which uses
L25's builders. It is a different engine with the same numbers.

### 1.3 c = 4

Neither Ford parent is a parent of the other there (q1 = q2 = 1), so `sssym`'s L(other) row is empty and c = 4 is
a separate case.
- The z = 0 translation class has exactly **two** c = 4 Ford circles, (4, 7+4i) and (4, 1+4i), one per line slot.
  Both of my census and `sscheck` cover them (8 failures, all same-sign; 8 opposite-sign pairs, all L*).
- So the "finite cert" is in fact exhaustive, given the vertical-shift symmetry z ↦ z + i of the construction
  ([cited]: Annals sec. 5.3, LAP 8.5 transfer step 1; R14 sec. 14).
- That is a proof by exhaustion. 9.1 should say why the list is complete (SS-3).

### 1.4 Inputs and their status

All of these are **[cited]**:
- Prop. 5.4 with the erratum a30 = -p;
- e.lattice.induct (v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13; the a-version with +i). I checked that
  R14's engine encodes exactly these relations from the LaTeX;
- Lemma 5.1(b);
- Def. 9.3's offsets;
- Lemma 4.1 = FD-ID for Ford tiles (L23 9.6);
- the transfer to all orientations: LAP 8.5 steps 1-2, ρ and the shifts only.

**Consistency checks I ran:**
- Σ v_i0 = Σ a_i0 = 0;
- the three e.lattice.induct equations together are consistent with Lemma 5.1(b) only under the corrected a30;
- the geometric block centres (G);
- the census on an engine built directly from Def. 7.1/9.3, which covers every orientation the construction
  produces to c = 1500.

### 1.5 Fixes

- **SS-1 (definition).** LAP 9's "Statement" defines a corner configuration as (F, P, x) with P occupying one of the
  eight placements and x a vertex where F owns two squares and P owns one more. It **omits** "x is a 9.6D-failure
  vertex of that placement".
  - `cmp_cc.py` enforces the clause.
  - DF-N step 1 needs it: a bad point is one where DIAG's S-step fails.
  - Without it the claim "every corner configuration is same-sign" is false. Placements without any failure vertex
    are actually occupied (`cmp_cc_150.log`: "plain placement occupied by an actual piece 25760"), and at their
    plain-side vertices F owns 2 squares and P owns 1 more.
  - Add the clause in LAP 9's statement and in L26 DF.md sec. 5's definition.
- **SS-2 (transfer).** Sec. 9.1 proves (SS) in the sec. 4 frame (Ford circles tangent to Re z = 0, Farey labelling)
  but never states the transfer to the sec. 9-10 orientations. (LE)'s step 3 does state it.
  - Add: ρ and the shifts carry placements, Def. 9.3 blocks, 9.6D failures (L*, R, S are defined from (v, a) data,
    which transform covariantly; under a shift, A_C changes by a constant symmetric M and every slope by M·cent, so
    "dS = A λ" and the S slope offsets are preserved) and the ± labels (LAP 8.5 step 3).
  - The census above is the [cert] backing: both lines, both slots, to 1500.
- **SS-3 (c = 4 completeness).** State that the c = 4 Ford circles of the construction are the two above, up to
  the vertical shift [cited], so the 1500 census is exhaustive, not a sample.
- **SS-4 (NIT).**
  - sssym's header lists "Prop. 5.4 (+ erratum a30 = -p)" as an input, but a30 is dead code: the a-data come from
    a10, a20 and Σ A = 0. The erratum is therefore not exercised by sssym (lesym and my M3 do exercise it).
  - The docstring says the overlap is "T1+/T1- ... [q2,q1)^2 or [q1,q2)^2". For q1 < q2 the overlap is T2+/T2- on
    [q1,q2)^2.

## 2. (LE): one line step at every same-sign Ford seam end

### 2.1 What is proved

(LE): at an actual corner configuration (F, P, x), P is L* to E', the block of F owning the inside square
edge-adjacent to P's square.
- With (SS), x ∈ {(q1, 0), (q2, q)}.
- At each such end there are two outside squares, so there are four (placement, E') pairs per orientation.

`lesym.py`, read line by line:
- **S1.** The same-sign ends are (q1, 0) [T1+|T2+] and (q2, q) [T2-|T1-]. This matches FD-SG's E1|E3, E4|E2.
- **S2.** Each outside square, reduced mod iΛ, lands in one block of one right-lattice translate. The test
  substitutes q_i = 1 + s_i, so it is valid for all q1, q2 >= 1. This needs the right-lattice translates of F to
  tile Z^2. They do: iΛ contains (q, 0) and (-q1, q), with determinant q^2, and a q-square tiles by such a lattice.
- **S3.** dD = ±q_i i and dS = A_{C_i} dD, with A_{C_pq} = [[1/q^2, p/q], [p/q, 0]]. I checked A against Prop. 5.4
  by hand: A(0, -q) = (-p, 0) = a30, and A v10 = a10 is equivalent to p1 q2 - p2 q1 = 1.

**My checks** (`r15_le.py`, log `r15_le.log`), z3 over all q in both orders, plus the c = 4 instance
(q1 = q2 = 1, p = (1, 0)):
- (a) each outside square at each same-sign end lies in **exactly one** of the eight S-placements;
- (b) the edge-adjacent inside square lies in exactly one block E';
- (c) placement and E' have the same circle and are related by ONE Annals-L step along the line. I used C_i's own
  (v30, a30) = (-q_i i, -p_i), not lesym's A matrix. For a unit C_i this is L* with the unit Hessian.

| end | outside square | placement | E' | step |
|---|---|---|---|---|
| (q1, 0) | SW | H12 = lesym's R13 | T1+ | t = -1 |
| (q1, 0) | SE | H21 = R22 | T2+ | t = -1 |
| (q2, q) | NE | H10 = R11 | T1- | t = +1 |
| (q2, q) | NW | H23 = R20 | T2- | t = +1 |

The table is the same in both orders and at c = 4.

- **(d)** lesym's right-translate partners (T1- + v_02 etc.) are equal, centroid and slope, to the S-placements
  listed. With the wrong flip v_0i = -i v_i0, none matches.
- This label map agrees with R14's S-placement (C_i, s) = R_i^{(s+1) mod 4}.
- **Mutants caught:**
  - E' replaced by the diagonal block: 12/12 not L;
  - slope sign flipped: not L. At c = 4 this mutant is vacuous for C2 = 0/1, since p2 = 0, and it is not counted;
  - lesym's own mutants, by `sed` on lesym: v10 = q - q1 i, line step ±q_i instead of ±q_i i, and A's off-diagonal
    sign. All FAIL.

Census (`r15_sscensus_1500.log`): at every failure, the placement owns exactly one square at x. At all 3,592
failures, E' and the placement are one line step:
- 3,296 strict L via the line;
- 296 L* with a unit C_i, 8 of them at c = 4.

There are no other cases. Both line slots appear.

### 2.2 The conditional chain

- (SS) uses Prop. 5.4, e.lattice.induct / 5.1(b), Def. 9.3, the relation definitions and Lemma 4.1 geometry. It
  does not use (LE), CJ-Lap, FD-SG or any odometer value.
- (LE) uses (SS) (to put x at a same-sign end) and lesym's S1-S3 (same inputs, plus 5.1(c) for C0's Ford parents
  only).
- CJ-Lap uses FD-SG, Lemma 0 (whose L* hypothesis (LE) supplies), (LE) and (SS).

There is no back edge. The only data shared between the (SS) proof and the (LE) proof are the cited Annals formulas.
Neither uses a [cert] statement about the other. **Closed, not circular.**

### 2.3 Fixes

- **LE-1 (which proof is the proof).** LAP 9's assembly cites R14 sec. 12 for c > 4. R14's (A) is symbolic, but its
  owner identification (B) is [cert] only: c <= 300 and line slot 3 only. The engine route is validated "pair by
  pair on 448 slot-3 circles", also [cert].
  - So the assembly as written proves (LE) for all c only through lesym's S2, which identifies the owners
    symbolically for all q1, q2 and both orders.
  - lesym is labelled "Independent check ... not needed for the proof above". It **is** needed. Make it the proof
    of record and demote R14 (B) and the engine route to cross-checks.
- **LE-2 (c = 4 upgrade).** lesym's identities hold at q1 = q2 = 1 (its inequality test substitutes q_i = 1 + s_i,
  s_i >= 0, and my r15_le checks the instance). So (LE) at c = 4 is [proved], not only [cert] (`lecheck`
  44,576/44,576). What stays a finite check at c = 4 is (SS) (sec. 1.3).
- **LE-3.** The same definitional clause as SS-1. L26 DF.md's status block should say "(LE) [proved] all c, given
  (SS)" once LE-1 and LE-2 are written in.

## 3. (DS): Diamond seam ends are triple points, all k >= 2

`dsz3.py`, read line by line.
- The model is T_k (vertex form), pieces D_lo = T_{k-1}, D_hi = T_{k-1} + (0,2), the four unit squares, and
  L_k = <(0,-2k), (k+1,k)> with its six neighbours.
- D1 (every outside square is in a neighbour translate), D2 (never both in one), D3 (no outside square in two
  neighbour translates) are all unsat over the integers, k >= 2.
- "Exactly three world tiles" then follows from D1 + D2 together with the tiling T_k + L_k (Lemma 4.5, [cited]),
  which rules out non-neighbour translates. D3 is redundant given the tiling, but harmless.
- Non-vacuity: two of the four inside orientations are realised (the left and right tips). Dropping "no common
  owner" lets D2 hold. Dropping a neighbour vector breaks D1.

**My checks.**
- `r15_ds.py` (log `r15_ds_1500.log`) is my own z3 encoding: square-centre form of T_k, equal to dsz3's vertex form
  for k = 1..39, area 2k(k+1).
  - D1/D2: 0 counterexamples.
  - Pieces cover T_k and lie in it: proved.
  - **Completeness of the case split:** dsz3 enumerates only edge-adjacent inside pairs ("two T-squares at a
    boundary vertex are edge-adjacent"), but does not prove it. I proved it: T_k never owns exactly two diagonal
    squares at a vertex (both diagonals unsat, all k >= 2).
  - Mutants: without "no common owner", D2 sat. Lattice vector (k+2, k+1), D1/D2 sat. A unit square moved, the
    cover fails.
  - Caveat on sensitivity: replacing (k+1, k) by (k, k) does *not* break D1/D2. The z3 statement does not pin
    down L_k by itself. Correctness of L_k rests on the cited Lemma 4.5, which my validation V below checks.
- **V (model = construction).** For all 50 Diamond circles with c <= 1500 in R14's engine, a grid rotation plus
  translation carries model T_k onto the Def. 7.1 tile, the six model pieces onto the engine's Def. 9.3 subtiles
  (as square sets), and L_k onto Λ_C. 50/50. This is the [cert] backing of the cited FD-ID/transfer for Diamonds.
- `r15_dscensus.py 1500`: every split two-square boundary vertex of every engine Diamond tile is a triple point
  (100/100, exactly 2 per circle). Every one-owner two-square vertex is a two-tile point (100/100). This matches
  dsz3's numeric k = 2..40 (78/78).
- `sed` mutants of dsz3 itself: one neighbour vector changed, FAIL; split hypothesis negated, FAIL.

**Verdict: PASS.**
- NIT DS-1: assert the no-pinch-point fact in dsz3, since it is what makes the four orientations exhaustive.
- NIT DS-2: say that "exactly three" uses the tiling (Lemma 4.5) and that D3 is then redundant.

Status: (DS) [proved] for all k >= 2, given the cited model and transfer. In JC 2.20's Diamond exclusion this
replaces the (DS) certificate. (W2) is still [cert], so the exclusion as a whole is [proved given (W2)].

## 4. Fact 1' (L27 CH.md 7.2)

**Proof, line by line.**
- Base q = 1: a unit square has no side points. OK.
- Bottom side, children E1 = [0,q1]^2 and E3 = [q1,q]×[0,q2]. The overlaps E1∩E2 = [q2,q1]^2 (q1 > q2) and
  E3∩E4 = [q1,q2]^2 (q1 < q2) start at height >= 1, so every bottom square has one owner. OK.
- a < q1 (both squares in E1, x a non-corner bottom point) and a > q1 (both in E3, local coordinate a - q1): the
  induction applies because the child is again a Ford square, or a unit, in the **same** Lemma 4.1 layout. OK, see
  NIT F-1.
- a = q1: the left square is in E1 (x its bottom-right corner), the right square in E3 (x its bottom-left corner).
  This is the split. OK.
- Fact 1 (corners are anchored) closes the towers. I checked all four corner squares:
  - [b-1,b]×[0,1] is only in E3;
  - [0,1]^2 is only in E1;
  - the top-right square is only in E2;
  - the top-left square is only in E4.
  Each is anchored at the same corner. OK.
- Other sides. I checked single ownership on each:
  - left column: E1 for y < q1, E4 above;
  - top row: E4 for x < q2, E2 to its right;
  - right column: E3 for y < q2, E2 above.
  E2 and E3 never reach the left column, and E1 and E3 never reach the top row. OK.

**My check** (`r15_fact1.py`, logs at 300 and 600) runs on R14's engine:
- it descends the full Def. 9.3 hierarchy at every boundary vertex of every Ford tile;
- every piece is an axis-parallel square of side √c;
- each square has exactly one owner among the children;
- side → side / split / corner → anchored behave as stated;
- **every side point's towers contain exactly one split, every corner's none**;
- no children's overlap square touches ∂Q.

At c <= 300 my counts equal `fact1_check_300.log` exactly: 9,072 vertices; 27,648 side → side; 8,312 splits;
13,616 corner → anchored. At c <= 600: 358 Ford tiles, 21,880 side points, all with exactly one split. `sed` mutants
of fact1_check (split condition inverted; side → side condition inverted) both FAIL.

**Verdict: PASS.**
- NIT F-1: state the fact the induction uses. The Def. 9.3 children of a Ford piece in the sec. 4 frame are
  translates, without rotation, of the canonical Ford (or unit) tiles of its Farey parents, laid out by Lemma 4.1.
  This is FD-ID plus "subodometers are odometer translations" [cited].
- NIT F-2: "the other sides are the same after the half-turn and quarter turns of the layout". Quarter turns are not
  symmetries of the Lemma 4.1 layout: they exchange the q1 and q2 roles. The final bullet's explicit list is what
  proves the other sides. Drop the phrase or replace it by "by the same argument".

The "consequence for the c4 = 0 centre" is [proved given CT and Fact 1'], and CT is outside my brief. Its
certificate (52 centres, 208 towers) reproduces.

## 5. L25 ledger, CHAINS.md

*In progress.*

## 6. Reruns, mutation runs, citation status

Reruns from a clean `git archive HEAD` tree; every log is **IDENTICAL** to the committed one after stripping timing:
- L24: `sssym.py`, `lesym.py`, `dsz3.py`, `lecheck.py 150`, `sscheck.py 1500`;
- L27: `fact1_check.py 300`;
- L25: `bs_check.py 1500`, `k2proof.py 1500`, `u_check.py 1500`.

`mproof.py 1500` and `lemma96.py 1500` are reported in sec. 5. Copies of the item 1-2 rerun logs are in
`analysis/referee_15/reruns/`.

Mutation runs: `analysis/referee_15/r15_mutants.sh` with log `r15_mutants.log`, plus the in-script mutants of
`r15_sssym.py`, `r15_le.py` and `r15_ds.py`.

Citations, other lines (checked by file and section):

| citation | where checked |
|---|---|
| L26 DF.md secs. 2 and 5 | definitions, CJ-Lap, DF-N |
| L25 `lemma96.py` | S-placement formula, 9.6D S-step |
| L26 `cmp_df.placements`, `cmp_cc.py` | occupancy keyed by (circle, centroid, slope) |
| LAP 8.5 | FD-SG same-sign ends; transfer steps 1-3 |
| L21 JC.md 2.16 and 2.20 | how (LE) and (DS) are used |
| R14 secs. 10, 12, 14 | |

All match the uses made of them.

Annals citations: pending the LaTeX (sec. 0).
