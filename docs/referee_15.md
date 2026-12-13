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

My scripts and logs are in `analysis/referee_15/`. None of my checking scripts imports anything from `lines/`
(`r15_mutants.sh` runs the lines' own scripts, edited by one `sed` line each).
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
| 5 | L25 ledger | sec. 0 PASS WITH FIXES; 2.5 PASS; 2.6 PASS; 3 PASS WITH NITS; 4 PASS WITH FIXES; Lemma U PASS WITH FIXES (sec. 5.5) | K2 [proved mod cited + (DF-b)]; (M) [proved mod cited] for c_i > 1 directions and triple points, plus L23 10.15 (unrefereed) for c_i = 1 directions |
| 6 | L26 DFA.md (added to the queue) | **PASS, with an upgrade** (sec. 9) | (DF-a) [proved] at c > 4 without the cited completeness of the pattern list, via sssym; c = 4 by exhaustion |

Citation checks against the Annals LaTeX: done from verbatim gamma.tex excerpts (arXiv 1309.3267v4) that the
orchestrator forwarded from the librarian; sec. 6 has the list with line numbers. arxiv.org is blocked here, and no
text was committed. Secs. 7-9 were added after the first commit (55f92ee):
- sec. 7: confirmation of the fixes as applied;
- sec. 8: comparison with R14 secs. 15-16, read only after my item 1-4 verdicts were committed;
- sec. 9: L26 DFA.md.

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

Two versions are refereed:
- the merged text at 84ea6db, which is what the orchestrator named;
- the line's newer commit **44db0ce**. It rewrites Lemma U with the invariant diagonal, replaces 9.8's cross-pair
  step by telescoping through R^-, and adds `unit_cross.py`. It was unmerged when I started, and is merged at head
  fa774a2.

Rerun from clean trees, both IDENTICAL to the committed logs:
- 84ea6db: `k2proof.py 1500`, `mproof.py 1500`, `u_check.py 1500`, `bs_check.py 1500`, `lemma96.py 1500`;
- 44db0ce: `unit_cross.py 1500`.

### 5.1 Sec. 2.5, the DIAG' step lemma: PASS

Read line by line.
- **(T0).** S- and R-adjacent tiles touch (T3/T4 [cited]). x lies on the simple path ∂D ∩ ∂P, so the path has an
  edge at x. That edge separates a D-square from a P-square, because the two tiles do not overlap. If D and P owned
  only the opposite pair sA, sB, no edge at x would do that.
  - In an R-step the decomposed member owns at most as many squares as P, and the two together own at least 3
    squares. So P owns 2.
  - Correct.
- **E1.** t is adjacent to sB, hence to sA. The edge sA|t has both endpoints in T(k) ∩ T(P), and k and P do not
  overlap, so this is an edge contact. P is exactly an R-neighbour or an S-placement of D (that is what "admissible,
  not L*" means), so (k, P) is a Lemma 9.6 pair. The NOREL Diamond patterns are unit-unit, and P owns 2 squares, so
  it is not a unit. Correct.
- **E2.** D owns {sA, t}, so k ⊇ {sA, t} and the edge t|sB is an edge contact. Correct.
- **SPLIT.**
  - Generic: T6 + Claim 7.5 [cited]. None occur to 1500 (k2proof statistics).
  - Diamond: L23 10.12's table has no meeting condition. Two unit tiles owning opposite squares at x share no edge,
    so they are not NOREL. Correct.
  - Ford: (DF).
- **Termination.** c(A) + c(B) drops at each step. An admissible unit pair is L*. Correct.

**Upgrade available for (DF-a) (sec. 0.3).**
- A Ford SPLIT S-step has D owning exactly two squares at x, so x is a non-corner boundary vertex of D. P sits in one
  of D's eight S-placements, and k owns sA, the square diagonal to P's square.
- L24's `sssym.py` step B, which I refereed in sec. 1, shows that at every such vertex other than the two same-sign
  ends, **every** (block owning sA, placement owning sB) pair is in its table of genuine L/S relations. Those
  relations are sympy identities, re-derived independently in `r15_sssym.py`.
- So (DF-a) is [proved] for c > 4 in the sec. 4 frame (with the transfer of SS-2), and by exhaustion at c = 4.
- (DF) is then exactly (DF-b): DIAG never reaches a same-sign-end failure vertex, i.e. (CC') ⟺ (N1) by L26 DF-N.
- Ledger 0.3 still says (DF-a) is "not done symbolically". FIX L25-5.

### 5.2 Sec. 2.6, Diamond DIAG steps superseded by L23 10.12: PASS

- Every DIAG pair at a Diamond meets at x, so it is REL or NOREL (SEP pairs never meet).
- NOREL is edge-contact unit-unit, which is impossible for a diagonal pair at x.
- So all three cases (E1, E2, SPLIT) are REL for all k >= 2, given L23 10.12. R14 sec. 10 passed 10.12. Its SHAPE
  input, the L23 9.7 Diamond identification, is cited.
- My item-3 validation V (the sec. 4 Diamond model matches the Def. 7.1/9.3 engine at all 50 Diamond circles to
  1500) is additional [cert] support for that identification.

### 5.3 Sec. 3, K2: PASS WITH NITS; status [proved mod cited + (DF-b)]

- The four squares lie in A ∪ B, and (ONE) is Lemma C1. Correct.
- 2-2 with no shared square. Correct.
- **Case split by T6.** The proof lists S (T_i^s, T_j^-s), P (T_1^s, T_m^s) and O (T_1^+, T_1^-). The same-sign
  pair (T_2^s, T_3^s) and the same-index pairs (T_2^+, T_2^-) and (T_3^+, T_3^-) are not mentioned. They are
  excluded only by T6 [cited]. `k2proof.py` would not notice them, since its "P" branch accepts any same-sign pair
  and its "O" branch any same-index pair.
  - I instrumented a scratch copy (K = 600). The label pairs met are exactly (1±, 1∓) for O, (1s, 2s) and (1s, 3s)
    for P, and the six S pairs. (T_2^s, T_3^s) and the same-index 2/3 pairs never occur.
  - NIT L25-1: state the exclusion and its source (T6) explicitly.
- **(O).** The other endpoint of τ in foot(Q) is "[cited, implicit]" from the proof of Claim 7.7. That is an
  implicit Annals step, honestly labelled and [cert] by O4 (8,312/8,312 at 1500). It is the weakest cited link in
  K2. NIT L25-2: list it in the ledger as [cited, implicit], not merely [cited]. Row K2-O already does this; sec. 5's
  summary list does not.
- DIAG at all three cases: sec. 5.1.

Status: K2 is [proved mod cited inputs and (DF)]. With 5.1, (DF) reduces to (DF-b) ⟺ (N1) (L26 DF-N). That is open
and [cert] to 300.

### 5.4 Sec. 4, (M) and Lemma U

**Lemma W0, Lemma S/U at c_i > 1, Lemma T: PASS (read line by line).**
- W0: crossed edges avoid R^±, because L meets an edge incident to R^- only at cent(R^-), by (L8.1). The c_i = 1
  footprint argument (an edge pair shares a side; a δ pair shares no side) is correct.
- 2-2 and 3-1 opposite-square arguments: correct.
- Lemma T picks the non-unit direction, which is possible because a generic C0 has at most one unit parent. It uses
  only c_i > 1 inputs. Correct.

**Lemma U (c_i = 1) in the invariant form δ = ±v(U, C_i).** Three findings.

1. **The L*-closure is correct in the invariant form, and 44db0ce's telescoping is the right proof.**
   - Endpoint identity (E), checked by hand:
     - from T0, R^- is the S-placement s = 3: centroid (v - iv)/2, slope i(a - ia)/2 = (a + ia)/2;
     - from T0' = T0 + v (slope + a), it is the S-placement s = 2: centroid v - (v + iv)/2 = (v - iv)/2, slope
       a - (a - ia)/2 = (a + ia)/2.
     - These are equal, so both strings start or end at the same placement.
   - T0''s string toward T0 runs R^+ → R^- by Lemma 9.5's central symmetry. With L* an equivalence relation, ℛ ∪ 𝒮
     is one class, and 9.8's cross-pair step is not needed.
   - This holds with either reading of δ; δ enters only through the inputs below.
2. **Lemma U avoids the *statement* (PA_1), but not its proof.** This refines UPRIME.md sec. 4 and the
   orchestrator's "(PA_1) is not needed for (U')".
   - Annals 9.7 (gamma.tex 1923-1973) says only that h0 ∪ h_{R^+} ∪ h_{R^-} *respects* the string: the restrictions
     of h0 to consecutive tiles are C_i tile odometers that are consecutively left-lattice adjacent (proof, gamma.tex 1923-1973).
     9.8 adds that the interiors lie in T0 and T0 + v_i0 (proof, gamma.tex 1985-2020).
   - Nothing in 9.7/9.8 says "pieces of T0's hierarchy". Lemma U needs only "respects": C0 and LAP Lemmas 0/2 need
     tile odometers, not hierarchy membership. So, read correctly, Lemma U does not cite (PA_1).
   - **But CHAINS.md's own input (L9.7) is worded as (PA_1)**: "the interior tiles of ℛ (𝒮) are pieces of T0 (T0')".
     This is still the case at head fa774a2. FIX L25-3: reword (L9.7) to Annals' "respects" plus "interiors in
     T0 (T0')".
   - At c_i = 1, "respects" is not weaker in practice. A unit tile odometer for C_i = (1, 1+2z) has mixed second
     difference Im(z)/2 (Def. 9.3, gamma.tex 1814-1840), which differs between the two unit circles of a gap. 9.7's proof for
     i = 2, 3 (gamma.tex 1923-1973) is the same DEC + 8.1-concatenation induction that L23 uses for (PA_1) (REPORT 9.4).
   - **Witness** (`r15_unitU.py`, class 1). With the parity diagonal in the translated class, the string R^- → R^+
     contains tiles that are unit pieces of the OTHER unit circle, in every instance (144/144 at c <= 150). The
     restriction of h0 there is not a C_i tile odometer, so "respects" fails exactly where (PA_1) fails.
   - So Lemma U and UPRIME share their load-bearing c_i = 1 input, the 9.7 induction at c_i = 1 under δ. It has
     three parts:
     - (a) the slope relation for every step, the 1-i step included;
     - (b) 8.1's concatenation at c_i = 1 under δ, whose base case R14 sec. 14 found false for the upper circle;
     - (c) the C_i-odometer (or piece) property of interior tiles.
   - They differ only in how ℛ and 𝒮 are joined: (E) + telescoping, or 9.8 cross pairs, or the face walk (G).
   - L23 REPORT 10.15 (82c66b7, merged in fa774a2) claims (a), (b) and (c) as [proved] under δ. **Nobody has refereed
     it yet**, me included (outside this brief). Until then, (a)-(c) are [cert]: R14 360/360 to 300; L23 33,380 steps
     to 1500; my two-class run below.
3. **The 84ea6db text is not invariant, and its "holds with either diagonal" is wrong.**
   - It keys δ on the circle's name: ±(1+i) for (1,1), ±(1-i) for (1,1+2i). It says the proof "holds with either
     diagonal". As finding 2 shows, the input (L9.7) holds only with the correct δ.
   - 44db0ce states δ = v(U, C_i) invariantly. It should also drop the remaining sentence "The proof below uses
     only G is a triangulation ...", or say that δ matters through (L9.7)/(PA_1).
   - At 84ea6db Lemma S/U also uses (L9.8)'s cross pairs at c_i = 1, whose δ-steps need the same [cert] slope step.
     44db0ce removes that use.
   - FIX L25-4: in 44db0ce (merged at fa774a2), also drop the sentence "The proof below uses only 'G is a
     triangulation ...'", or say that δ matters through (L9.7).

**My test in two translation classes** (`r15_unitU.py`, log `r15_unitU_1500.log`).
- Every project script, R14's sec. 14 check and `unit_cross.py` enumerate only the z = 0 translation class. There
  the parity rule and the invariant rule coincide, so none of them can see R14's Finding 2.
- I ran R14's engine a second time, translated by z ↦ z + i (base data shifted by J v, as e.lattice.matrix
  requires; the engine's own asserts pass). In each class, for every generic C0 <= 1500 with a unit parent and both
  directions, I tested which diagonal makes every interior string tile an actual unit piece of C_i, and Lemma U's
  conclusions under the invariant δ.

Results at c <= 1500 (log `r15_unitU_1500.log`, 66 min; 2,368 instances per class: generic C0, unit parent, both
directions). Every row below reads 2,368/2,368, except "old parity rule, class 1", which is **0/2,368**. The table
shows the c <= 600 run (`r15_unitU_600.log`, 840 per class), which has the identical pattern:

| | class 0 (z = 0) | class 1 (shifted by i) |
|---|---|---|
| exactly one diagonal makes all string tiles unit pieces of C_i | 840/840: 1+i if C_i is below C0, 1-i if above | 840/840: same |
| invariant rule δ = v(U, C_i) picks it | **840/840** | **840/840** |
| old parity rule picks it | 840/840 | **0/840** |
| (W0) bordering squares are interior string tiles | 840/840 | 840/840 |
| (PA1) interior tiles are unit pieces of C_i | 840/840 | 840/840 |
| (L*) consecutive tiles, endpoints included, with λ = the step | 840/840 | 840/840 |
| (E) endpoint identity | 840/840 | 840/840 |
| all bordering pieces in one L*-class | 840/840 | 840/840 |

So R14's Finding 2 is confirmed outside the z = 0 class. The parity rule is wrong in every class-1 instance, and the
invariant rule is right in both classes. Lemma U's conclusions hold with the invariant δ. This is [cert] backing for
the translation step of L23 10.15(1) (its J-equivariance argument), which I did not referee.

Mutants: the old parity rule (the class-1 rows above); and `unit_cross.py` with U taken on the wrong side of C_i,
which FAILs (`r15_mutants.log`). In that mutant the z = 0 lattice-vector table has no entry v(U, C_i) for the
cross-gap pair, so the mutant dies at the lookup rather than at a geometric test.

**Ledger, sec. 0: PASS WITH FIXES.**
- **L25-6 (overstatement).** 0.1 says "(U') ... open inputs: none (was open)" and "(M) ... no open input". At
  84ea6db, (U') and hence (M) at unit-parent directions rest on (PA_1) under δ and the δ slope step:
  - R14 sec. 14 left both as [cert] (360/360) and asked L23 to re-read (PA_1).
  - L23's M24 (82c66b7, REPORT 10.15) claims proofs of both. It was unmerged at 84ea6db and is merged at fa774a2.
    It is not refereed, and I did not referee it (outside this brief).
  - The honest status of (M) is therefore [proved mod cited inputs and L23 10.15 (unrefereed), else cert to 1500].
  - Row U's inputs also cite R14-1 in its uncorrected form. R14 sec. 14 supersedes it.
- **L25-7 (stale lines).**
  - Sec. 2.4's last bullet still says Lemma S inherits a [cert] dependency on S81c "T_i^- lies on the string". Row S
    and R14 say the 8.1/9.7 string steps are proved for c_i > 1.
  - 0.3 says "(SS) ... now L24's task" and "(LE) [proved] for c > 4; c = 4 finite". After secs. 1-2 here, (SS) is
    proved (c = 4 by exhaustion) and (LE) is proved for all c.
- **L25-5** (from 5.1): (DF-a) is proved by L24's sssym; only (DF-b) remains.
- Rows A, C0, C1, C2, D, D-F, K2-S/P/O, S, T, M: inputs listed correctly. Row D's "Ford c = 4 finite [cert = proof,
  2 circles]" is right: there are exactly two c = 4 Ford circles up to the vertical shift (sec. 1.3).

### 5.5 Verdicts for item 5

| part | verdict |
|---|---|
| sec. 0, ledger | PASS WITH FIXES (L25-5, L25-6, L25-7) |
| sec. 2.5, DIAG' step lemma | PASS |
| sec. 2.6, Diamond superseded by L23 10.12 | PASS |
| sec. 3, K2 | PASS WITH NITS (L25-1, L25-2); proved mod cited + (DF); (DF) = (DF-b) after L25-5 |
| sec. 4, (M) | PASS WITH FIXES: proved mod cited for c_i > 1 directions and triple points; at c_i = 1 directions it additionally needs (PA_1) under δ and the δ slope step (both [cert]; L23 10.15 claims proofs, unrefereed) |
| Lemma U, invariant form (44db0ce = head) | **PASS WITH FIXES.** (E) is correct and the telescoping is valid (L* is an equivalence relation); this is Annals 9.8's own argument (gamma.tex 1985-2020, R^0 = S^t) with (E) made explicit. The claim "(PA_1) not needed" holds only for the *statement* of (PA_1): the c_i = 1 input is the 9.7 induction under δ (L23 10.15 (a)-(c), unrefereed), not just the 1-i slope step. FIX L25-3, L25-4 |

### 5.6 The orchestrator's three questions on the revised Lemma U (44db0ce)

1. **Is the endpoint identity (E) correct as written? Yes.**
   - From T0, R^- is the S-placement s = 3: centroid i^3 (v + iv)/2 = (v - iv)/2, slope (-i)^3 (a - ia)/2 = (a + ia)/2.
   - From T0' = T0 + v (slope + a), it is the S-placement s = 2: centroid v - (v + iv)/2 = (v - iv)/2, slope
     a - (a - ia)/2 = (a + ia)/2.
   - This agrees with 9.7's endpoint slope (a_i0 - a_0i)/2 once the printed v-for-a typo in 9.7's statement
     (gamma.tex 1923-1973) is corrected.
   - Checked numerically at every unit seam in both translation classes (sec. 5.4).
2. **Is the telescoping valid? Yes.**
   - L* (same circle, λ ∈ Λ_{C_i}, slope difference A λ) is reflexive, symmetric and transitive: λ's add, and A is
     linear.
   - ℛ's tiles, endpoints included, are consecutively L (9.7 for T0). 𝒮's tiles are consecutively L (9.7 for T0' in
     direction -v_i0, via Lemma 9.5, l.osym). The two share the R^- placement by (E). So ℛ ∪ 𝒮 is one class.
   - This is exactly Annals 9.8's own slope-sum argument through R_i^0 = S_i^t (gamma.tex 1985-2020). There it is used only
     for c_i > 1 (the "Moreover" clause is stated for c_i > 1, gamma.tex 1985-2020), and the common h_{R_i^-} of f_0 and f_1 is
     taken for granted. (E) proves it.
3. **Is the 1-i step the only uncovered point? No.**
   - The uncovered input is 9.7's "respects" at c_i = 1 under δ, which is the whole 9.7 induction at c_i = 1:
     - (a) the slope relation for every step;
     - (b) 8.1's concatenation at c_i = 1, whose base case R14 found false for the upper circle;
     - (c) the C_i-tile-odometer property of each interior restriction.
     All three fail with the wrong diagonal (sec. 5.4, finding 2).
   - L23 10.15 claims all three, but is unrefereed. So "(PA_1) is not needed for (U')" is true of the statement
     only. Lemma U and UPRIME rest on the same induction.
   - The same node carries L27 JOINTS.md (a749e2b, the (W2) proof the orchestrator pointed to). Its input table
     lists (PA_1) "[proved under δ; cert 600]" from L23 10.15(4), and the 1-i step from 10.15(1) and UPRIME sec. 5
     (c7562d4). So refereeing L23 REPORT 10.15, which nobody has done, would unblock (U'), (M) at unit directions and
     (W2) at the same time. I recommend it as the next referee item. I did not referee UPRIME sec. 5 or JOINTS.md
     here.

## 6. Reruns, mutation runs, citation status

Reruns from a clean `git archive HEAD` tree; every log is **IDENTICAL** to the committed one after stripping timing:
- L24: `sssym.py`, `lesym.py`, `dsz3.py`, `lecheck.py 150`, `sscheck.py 1500`;
- L27: `fact1_check.py 300`;
- L25: `bs_check.py 1500`, `k2proof.py 1500`, `u_check.py 1500`.

Also IDENTICAL: `mproof.py 1500` and `lemma96.py 1500` (84ea6db); `unit_cross.py 1500` (44db0ce); and at fa774a2, `dfa_check.py 600`, `cmp_split.py 300`, `dsz3.py` and `sssym.py`. Copies of the rerun logs are in `analysis/referee_15/reruns/`.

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

Annals citations, checked against the verbatim gamma.tex v4 excerpts (line ranges are the gamma.tex ranges of the excerpts):

| citation | lines | check |
|---|---|---|
| Prop. 5.4 [p.fordlattice] | 994-1019 | v_i0 = (q + q1 i, -q + q2 i, -q i) and a10, a20 as used. **Printed a30 = -p i**: the erratum is genuine. Lemma 4.1's own rule g(x + (0,-q)) = g(x) + (-p, 0)·x (gamma.tex 451-534) forces a30 = -p, and so does superbasis (Σ a = 0). The parent convention p1 q - q1 p = 1 equals LAP's p1 q2 - p2 q1 = 1 |
| Lemma 5.1 [l.lattice] | 897-916 | superbasis, e.lattice.induct (v10 = v13 - i v21, a10 = a13 + i a21, l.904), flip (v01 = i v10, a01 = -i a10). Exactly what sssym, lesym and my r15_sssym use |
| e.latticeinductdefin | 883-896 | matches R14's engine `children()` |
| Def. 9.3 [d.O0] | 1814-1840 | subtile offsets ±(v_kj - i v_kj)/2 and ±(a_kj + i a_kj)/2 for rotations (i,j,k) of (1,2,3), i.e. kj = 32, 13, 21. The unit tile odometer has h(1+i) = Im(z)/2 (used in sec. 5.4) |
| Lemma 4.1 [l.fordodo] | 451-534 | E1 = [0,q1]^2 and E2 = [q2,q]^2 from g_{p1 q1}; E3 = [q1,q]×[0,q2] and E4 = [0,q2]×[q1,q] from g_{p2 q2}. This is the layout of sssym, lesym and CH.md 7.2 |
| Lemma 4.5 [l.diamondodo] | 721-785 | T_k = {max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k} and L_k = <(0,-2k), (k+1,k)>, exactly as in dsz3; c = 2k(k+1) |
| Sec. 9.1 adjacency | 1787-1873 | left ±(v_i0, a_i0); right ±(v_0i, a_0i); subtile-lattice i^s (v_i0 + v_0i)/2 and (-i)^s (a_i0 + a_0i)/2. This is L25 lemma96's / L26's placement formula |
| Lemma 9.6 [l.induct-adjacency] | 1889-1911 | statement as used by L25 2.5. **New (harmless) typo:** the domain list has R_i^3 = T_i^- - v_0j, while the odometer list has cent(h_i^3) = cent(h_i^-) + v_0j. Central symmetry (R_i^1 = T_i^+ - v_0j) gives R_i^3 = T_i^- + v_0j, so the domain line is the typo. lesym's R13 = T1- + v_02 follows the correct line, and my r15_le (d) confirms it equals the S-placement H12 |
| Lemma 9.7 [l.odomboundarystring] | 1923-1973 | "respects" means consecutive left-lattice adjacency (proof, gamma.tex 1923-1973). The statement's endpoint slope is printed with v's (typo, L23 9.4). Proof for i = 2, 3 by induction plus 8.1's concatenation (gamma.tex 1923-1973) |
| Lemma 9.8 [l.otile] | 1985-2020 | "Moreover" only for c_i > 1 (gamma.tex 1985-2020). Interiors of the strings lie in T0 and T0 + v (proof, gamma.tex 1985-2020). The slope sum telescopes through R_i^0 = S_i^t (gamma.tex 1985-2020) |
| Lemma 9.5 [l.osym] | (sec. 9.1 block) | central symmetry, as 44db0ce uses it |

Every Annals use in items 1-5 matches its source. The only new defect found is the R_i^3 domain-line sign typo.

## 7. Fixes as applied (L24 deda22e, L26 20b1cf8; both in head fa774a2)

Reruns at fa774a2: `dsz3.py` and `sssym.py` are IDENTICAL to their new logs. dsz3 now prints D0 unsat for both
diagonals.

| fix | applied | note |
|---|---|---|
| SS-1 | yes | LAP 9's statement carries the 9.6D-failure clause, cites 25,760; L26 DF sec. 5 likewise (20b1cf8) |
| SS-2 | yes | 9.1 transfer paragraph (ρ, shifts; covariance of L*, R, S; the slope shift M·cent) |
| SS-3 | yes, NIT | c = 4 "[proved by exhaustion]" of (4, 7+4i), (4, 1+4i). NIT: the shift is written "z ↦ z + 2ci". In centre coordinates it is z ↦ z + 2i, i.e. w ↦ w + 2ci (Annals sec. 4.1, C_{p+q,q} = C_pq + 2ci) |
| SS-4 | yes | sssym docstring: a30 not read; overlap T2+ ∩ T2- on [q1,q2)^2 for q1 < q2 |
| LE-1 | yes | lesym is the proof of record; R14 (B), the L23 engine and lecheck are cross-checks |
| LE-2 | yes | "(LE) [proved] for every Ford F, c = 4 included" |
| LE-3 | yes | the definition clause, via SS-1 |
| DS-1 | yes | D0 asserted in dsz3 |
| DS-2 | yes | Lemma 4.5 cited; D3 marked redundant |

Leftover NIT: 9.1's closing "Consequence" still reads "except the cited Annals inputs and the c = 4 finite
certificates". It should say "c = 4 by exhaustion".

Items 1-4 are closed: (SS), (LE), (DS) and Fact 1' **PASS** as now written, with the NITs above.

## 8. Comparison with R14 secs. 15-16 (read after my item 1-4 verdicts were committed in 55f92ee)

**Verdicts agree on all four items:** (SS) PASS, (LE) PASS, Fact 1' PASS, (DS) PASS. Both reports found the same
pinch-point gap in dsz3, independently.

Differences:
- **SS-1.** R14 sec. 15.1 passes "from the intrinsic statement to actual corner configurations" by reading
  `cmp_cc.py`, which builds configurations only at 9.6D-failure vertices. That is right about the code. R14 did not
  note that LAP 9's *text* omitted the clause, which makes the written statement false (SS-1). That was a defect in
  the document, not in the mathematics.
- **SS-2.** R14 passes the transfer as cited (sec. 11b). I asked for it to be written in 9.1 (now done). This is a
  difference of standard, not of substance.
- **c = 4.** R14 grades c = 4 [cert, finite]. I grade it proof by exhaustion, given the cited shift, because the two
  circles are all of them. This is a terminology difference only.
- **(LE).** R14 passes the assembly "as I stated it in sec. 12", and lesym separately. I noted (LE-1) that the
  assembly's owner identification was [cert] to c = 300 / slot 3, so lesym is what proves it for all c. R14's table
  itself records (B) as [cert], so we agree on the facts.
- **Mutations.** R14 found that moving a placement *off* ∂F still passes step B, and judged this consistent. I agree:
  step B only certifies the absence of unrelated contacts. My mutants are different ones (rotation, slope sign, a10,
  opposite-end exclusion) and are all caught.

There is no mathematical disagreement.

## 9. L26 DFA.md, (DF-a) (ea84765, 94f93e9; added to the queue)

**Claim.** The corner-only Ford S-patterns at c > 4 are exactly 8, 4 per line slot. All 8 are noREL, i.e. (DF-b)
corner configurations. So (DF-a) is vacuous at c > 4, and c = 4 is a finite table. This is proved modulo the cited
completeness of the corner-pattern list (T6 Ford case / L23 10.13 COMP).

**Reruns** at fa774a2:
- `dfa_check.py 600`: IDENTICAL. 8 patterns, REL 0, noREL 8, 4 per slot, 0 disagreements; at c = 4, 4 REL and
  4 noREL per circle.
- `cmp_split.py 300`: IDENTICAL. SPLIT steps occur only at Diamond pieces (74) and at c = 4 Ford pieces (220), all
  admissible, and none at a Ford piece with c > 4.

**Mutant** (`r15_dfa_mutant.log`): every corner pair forced REL gives 8 disagreements and FAIL.

**Proof read.**
- The three-way split for a SPLIT S-step (edge contact; corner-only at c = 4; corner-only at c > 4) is exhaustive.
- The c > 4 corner-only case rests on the completeness of the pattern list. dfa_check enumerates the patterns only
  for c <= 600. The completeness for all c is cited.
- "None is a symbolic identity" does not by itself show noREL at every circle. But noREL is not what the theorem
  needs: it needs that these are (DF-b) configurations, i.e. 9.6D failures. That follows once the pattern is known
  to sit at a same-sign end.

**Upgrade (removes the cited completeness).**
- L24's `sssym.py` step B, refereed in sec. 1 and re-derived in `r15_sssym.py`, enumerates *every* (block,
  placement) diagonal pair at *every* non-corner boundary vertex of a Ford tile where the tile owns two squares. It
  is symbolic in q1, q2 for both orders, with no pattern list assumed.
- Every such pair is in the table of genuine L/S relations, except the 4 per order at the same-sign ends (r15_sssym
  M2 lists them: (H10, T2-), (H12, T2+), (H21, T1+), (H23, T1-)). These are DFA's 8 noREL patterns.
- A SPLIT step has D owning exactly two squares at x, so x is such a vertex.
- Hence at c > 4 every Ford SPLIT pair (k, P) is admissible or is a same-sign-end failure ((DF-b)). This holds for
  all c, in the sec. 4 frame, with the SS-2 transfer.
- So DFA's theorem holds **without** the completeness citation. This is my L25-5 observation (sec. 5.1).

**Verdict: PASS.** Suggested text change: cite sssym step B in place of the T6/COMP completeness. Then (DF-a) is
[proved] at c > 4 and by exhaustion at c = 4, and (DF) = (DF-b) ⟺ (N1).

# Round 2 (orchestrator's second assignment, at head 208f885)

Independence: I wrote none of the three objects below. I had not read R16's (F2) or L23 11.18 before this round.
My earlier report does cite L27's JOINTS/W2 chain (sec. 5.6), but only as a dependency; I had not read W2.md sec. 10.
Scripts and logs for this round are in `analysis/referee_15/round2/`.

## 10. R16's (F2): "no lattice vertex lies in 4 tiles" (docs/referee_17.md sec. 1.1; L23 REPORT 5.3 step 2)

**The proof, line by line** (setting: the tilde tiling of Claim 7.7, with 6.1-EDGE (1)-(4) of REPORT 11.8-11.9).
1. "If x lies in 4 tiles A, B, C, D in cyclic order, then A and C meet at x."
   - Four distinct tiles at x own the four squares at x, one each. The opposite pair A, C contains x. Correct.
2. "Under EDGE no edge at x is in both footprints, so A ∩ C = {x} (a path, hence connected)."
   - The four lattice edges at x each border two consecutive squares: A|B, B|C, C|D, D|A. None borders both an
     A-square and a C-square.
   - So no edge at x lies in both EDGE footprints, nor in I(A) ∩ I(C). (An edge lies in a closed disc of squares
     iff one of its two squares is in it, and A, C have disjoint interiors.)
   - Step (2) of 6.1-EDGE (11.9) says I(A) ∩ I(C) is connected and is an arc along common square edges. That
     intersection is a union of lattice vertices and edges containing x, with no edge at x. So it is {x}. Correct.
   - Note: 11.9 proves (2) by maximality over **all** pairs with disconnected intersection, not only E-pairs, so (2)
     applies to {A, C} even before (4) is used.
3. "But {A, C} ∈ E by (4), and P.ints needs >= 2 common vertices. Contradiction."
   - (4) is "non-E pairs do not meet", so meeting at x makes {A, C} an E-pair. P.ints (11.7, P3/P4) gives >= 2
     common vertices. Correct.

**Circularity.** Steps (1)-(4) of 6.1-EDGE as written in 11.8-11.9 never use "no vertex in 4 tiles":
- (2) uses at most one square outside C, T1, T2 at each endpoint;
- (4) uses the open-star argument;
- (3) uses the pinch argument.
So (F2) is downstream of (1)-(4), as R16 says. **Not circular.**

**The consequences R16 draws** (dual cell complex; a G-connected set with no finite complementary component is a
closed disc; "touching" by χ(A ∩ B) = 1) are standard once only three cells meet at any vertex and any two of them
share an edge. The last point holds because, with 3 cells at x and 4 squares, one cell owns two adjacent squares and
each pair is separated by an edge at x.

**Verdict: PASS.**
- NIT F2-1: cite 6.1-EDGE step (2) (11.9) explicitly for "A ∩ C is a path", and say that it is proved for all
  meeting pairs.
- NIT F2-2: say "EDGE footprint" or "I(A) ∩ I(C)", not "footprints", in step 2. Under Annals' literal IND footprints
  the vertex sets could share a vertex adjacent to x (11.6's phantom-square issue).
- The certificate C77 (`annals_tiles73.py`) remains the [cert] cross-check.

## 11. L23 Proposition A and its inputs (REPORT 11.18; adef250, 48080e5)

**Reruns** from a clean copy of 208f885: `annals_r2_sym.py` and `annals_r2.py 600` are both IDENTICAL to the
committed logs (`round2/annals_r2_sym.log`, `round2/annals_r2_600.log`).

### 11.1 Proposition A: PASS

The proof, read line by line:
- 6.1-EDGE at level Q gives a tiling dual to G(Q), and (F2) (sec. 10, PASS) gives at most 3 cells per vertex.
- X, Y, Z own squares at x and have disjoint interiors. If each is a union of cells, the cell holding X's square at
  x lies in X (likewise for Y and Z), so three distinct cells meet at x, and by (F2) exactly three.
- Three cells at a vertex of the dual complex are a face, by 6.1-EDGE (3): the 3-tile points are the ρ's.
- Uniqueness by P4: the ρ(f) + λ are distinct.

All correct.

**Observation (scope).**
- The proof uses the "unions of cells" hypothesis only locally at x: each member's squares at x lie in cells
  contained in that member.
- Stated in that local form, Proposition A has the same proof and a wider reach. See 11.3.

### 11.2 Input (a), `annals_r2_sym.py`: PASS

- Each of the 24 placements i^s (v_i0 ± v_0i)/2 equals ±w_i + A v_01 + B v_02 with integer constants A, B, as an
  exact identity of linear forms in generic (v21, v32) (v13 = -v21 - v32).
- Same circle and same centroid means the same tile, so each parent tile is the piece T_i^σ translated by an
  L_Q = span(v_01, v_02) vector.
- The inputs match Lemma 5.1 (e.lattice.induct, flip; gamma.tex 897-916, line 904), Def. 9.3's w_i = (v_kj - i v_kj)/2
  (gamma.tex 1814-1840), and Annals' subtile-lattice offset (sec. 9.1).

**Mutants** (`round2/r2sym_mutants.log`):

| mutant | result | comment |
|---|---|---|
| m1: flip v_0i = -i v_i0 | still PASS | equivalent mutant: it negates L_Q's generators (same lattice) and swaps the two offset families, both enumerated |
| m2: sign of w_1 | FAIL, 8 cases | |
| m3: one offset perturbed by v_10 ∉ L_Q | FAIL, 2 cases | |

Changing i^s to (-i)^s alone is also equivalent: the same four rotations.

### 11.3 The 348 overlap rows: correctly excluded, and conservatively

- `annals_r2.py` flags a row when x ∈ verts(Q4^- + μ) for a T1+-placed C1 tile. That is a **vertex-level** test.
- Proposition A fails only if a *square* of the tile at x lies in Q4^- + μ, i.e. in the T1^- + μ cell. Such a square
  makes x a vertex of the Q4^- part, so every row where the hypothesis can fail is flagged.
- The exclusion is therefore **sound**: it may over-exclude, but never under-excludes.
- Counts: 80 (T4, s = 1) + 268 (T5, s = 2) = 348. Coverage (1,408 - 268) + (1,168 - 80) = 2,228 of 6,560. Confirmed.

**My direct test** (`round2/r15_r2local.py`, a patched copy of `annals_r2.py`; log `round2/r15_r2local_600.log`).
For every row and every member (X, Y, Z), each of its squares at x is located in a tilde L-cell (Q's pieces, T1+
minus Q4^-, translated by L_Q), and I check that the cell lies inside the member:

| family | rows | local hypothesis holds | cells at x |
|---|---|---|---|
| T5, unflagged | 1,140 | 1,140 | 3 |
| T4 odd s, unflagged | 1,088 | 1,088 | 3 |
| T5, overlap-flagged | 268 | **268** | 3 |
| T4 odd s, overlap-flagged | 80 | **80** | 3 |
| T4 even s | 3,400 | **3,400** | 3 |

So:
- the vertex-level flag over-excludes. At all 348 flagged rows the squares at x avoid the Q4^- part, and the local
  form of Proposition A applies [cert];
- the 3,400 even-s rows satisfy the same local hypothesis. This is L23's open "nesting lemma", seen through the same
  test.

**Suggestion (not a fix).** State Proposition A in the local form: "each member's squares at x lie in cells contained
in it". Then the 348 rows need only a proof that their squares at x avoid Q4^- + μ, a local position statement like
input (a), and may not need the L+ route at all. The even-s family needs the nesting lemma in the same local form.

**Verdict, item 2: PASS.**
- Proposition A is correct, input (a) is proved, and the 348-row exclusion is sound.
- [proved] coverage: 2,228 rows at c <= 600 as claimed. More precisely, Proposition A + input (a) cover T5 and
  odd-s T4 rows away from the flag, for all circles, not only to 600.
- The 2,228 count is the c <= 600 census of those rows.

### 11.4 Addendum: L23 M51 (2361ec0) and the K' complex (6a02799), at head 1f0339a

**(a) The L_Q offset condition: matches the definition. PASS.**
- The write-up defines a T1+-placed tile as the full piece T1+ translated by μ ∈ L_Q (input (a)).
- `annals_r2.py` at 2361ec0 now requires `inL(off)` before treating a C1 tile as T1+-placed.
- Without it, a tile equal to T1^- + λ (λ ∈ L) also matched T1+'s shape at a non-lattice offset, because T1± are
  translates of one C1 tile, so the Q4^- part was computed in the wrong frame.
- The classification is unambiguous. By input (a), each placement equals exactly one of T1+ + L or T1- + L, so
  2 w_1 ∉ L: `annals_r2_sym.log` lists a single piece per case.
- M51's retraction of the 348 rows agrees with my independent local test (11.3), which had found the local
  hypothesis true at all 348.

**(b) The 2,576 count: correct, but only with Proposition A in its LOCAL form. PASS WITH FIX.**
- A T1+-placed Z = (T~1+ + μ) ∪ (Q4^- + μ) is **never** a union of tilde cells: Q4^- + μ belongs to the T1^- + μ cell.
  So Proposition A *as stated* (X, Y, Z unions of cells) does not apply to any row whose Z is T1+-placed, whatever x
  is.
- The new log has 656 such rows: 268 (T5, s = 0), 80 (T4, s = 3) and 308 (T4, s = 0, even, not in the 2,576).
- Inside the 2,576, the 348 rows (268 + 80) follow only from the **local** form: "each member's squares at x lie in
  cells contained in that member". Its proof is the same.
- The local hypothesis at those 348 rows is [cert]. `annals_r2.py` records "tilde cell of Z's squares at x: T~1+ + μ
  (inside Z)" (the exact local condition) and "x not on the Q4^- part" (a stronger vertex-level condition).
- So:
  - 2,228 rows follow from Proposition A as stated plus input (a);
  - 348 rows follow from the local form plus the [cert] hypothesis "Z's squares at x lie in T~1+ + μ".
  - Total 2,576 = 1,408 + 1,168. The count is right.
- **FIX L23-A:** restate Proposition A locally and attach the [cert] hypothesis to exactly those 348 rows (it is
  currently phrased as "applies verbatim unless ...", i.e. a local use of a globally stated proposition).

**K' (6a02799, `annals_r2_rot.py`): the four claims PASS; the 308-row exclusion is sound. One NIT.**
- *X = T_Q is a union of K'-cells.* T_Q is 90-degree symmetric (T2) and is the union of the six tilde cells at λ = 0,
  so ρ(T_Q) = T_Q is the union of their images. Correct.
- *Even-s Y is a union of K'-cells.* ρ(cell + λ) = ρ(cell) + iλ and iL = i·iΛ = Λ, so K' is Λ-periodic. Y = T_Q + u
  with u = ±v_i0 ∈ Λ is therefore a union of K'-cells. Correct.
- *Z is a K'-cell.* Rotating the s-placement back gives the (s - 1)-placement, which is a piece T_i^σ + L-vector by
  input (a). The parents' tiles are 90-degree symmetric (T2 at the parents), so ρ of that piece is the C_i tile at
  Z's centroid. Correct, **except** when the (s - 1) piece is the full T1+: then Z = ρ(T~1+ + λ) ∪ ρ(Q4^- + λ) is not
  a single K'-cell.
- *(F2) in K'.* K' is a rotated copy of a dual complex. The rotation acts on squares (the T2 / Brouwer step of
  referee_17 sec. 1.2), so (F2) transfers (sec. 10). Correct.
- *The 308 excluded rows.* The script's test is exact and global: every square of each member is covered, and every
  covering cell is ⊆ the member. A row is kept only if all three members pass. So the 3,092 kept rows (1,392 s = 0,
  1,700 s = 2) satisfy Proposition A's hypotheses as stated, and the 308 "NOT a union" rows are those with a failing
  member. **Sound** (possibly conservative, by the same local remark as in (b)). The count 3,092 + 308 = 3,400 is
  right.
  - The script does not label the failing member as "the rotated Q4^- part". The label is L23's reading, consistent
    with the Z clause above, and not separately checked by the script.
- **NIT L23-K1.** `annals_r2_rot.py`'s docstring says the construction is "the same for ±90 degrees, since the
  L-complex is invariant under the central symmetry". That is false at the overlap. σ fixes Q4^- = T1+ ∩ T1-
  (REPORT 5.3) but maps the tilde convention (T1+ trimmed, T1- full) to the opposite one. The script fixes +90
  degrees, so nothing depends on it. Delete the remark.
- What K' proves is the **weak** (R2) (nested pieces are rotated Q-pieces, not Def. 9.3 subtiles), as L23 says.
  `annals_r2_nest.log` records that the canonical nesting fails for these cells (6 FAILs), consistent with "weak".

### 11.5 Lemma B (L23 M53, 49cbf39, at head ce6ab22): PASS, with a scope note

**Statement.** x is never on the Q4^- part of a T1+-placed Z. More precisely: no square of Z at x lies in Q4^- + μ.

**Proof, line by line.**
- *μ ∈ {(0,-1), (-1,-1)}.* From `annals_r2_sym.log`, the T1+ placements have (A, B) = (0,-1) or (-1,-1) in
  (v_01, v_02) coordinates. `annals_77graph.place` gives R10 = T1+ + v_03 = (-1,-1) (v_03 = -v_01 - v_02),
  R11 = T1+ - v_02 = (0,-1), R12 = T1- - v_03 = (1,1) and R13 = T1- + v_02 = (0,1). So a T1+-placed Z *is* R10 or
  R11, and the coordinates agree. Correct.
- *If a square of Z at x lies in Q4^- + μ ⊆ T1^- + μ, the tilde cell T1^- + μ contains x.* T1^- is untrimmed in the
  tilde convention, so T1^- + μ is a cell. x is a vertex of X = T_Q, the union of the cluster cells at offset 0, so
  some cluster cell contains x. Correct.
- *By 6.1-EDGE (4), T1^- + μ is an E-neighbour of that cluster cell.*
  - **(a) The sense of "meet".** (4) as written (REPORT 11.9) concludes I(T) ∩ I(T') = ∅ for non-E pairs, "and they
    share no vertex", so it is in the **vertex** sense, as Lemma B needs.
  - Its proof uses only the tiling (1), (2), P.ints and the planar drawing; it does not use T6. The Ford failure of
    T6 in the point sense (4 corners at Ford q2 >= 2) concerns T6 at Ford circles and does not enter. In these rows Q
    is generic (`annals_r2.py` skips Ford/Diamond Q).
  - **Scope note.** 6.1-EDGE at level Q needs P1-P4 for Q.
    - For Q with no unit parent in Annals' orientation, P3/P4 are proved (11.7).
    - For **one-unit-parent** Q and for **mirror** Q, P4's face table is [cert to 600] (11.11 (a), (b)). The rows in
      `annals_r2.py` include one-unit-parent Q (it skips only Ford Q and Q with >= 2 unit parents).
    - So Lemma B, and Proposition A itself, are [proved] at Annals-orientation, no-unit-parent Q. At one-unit-parent
      and mirror Q they are [proved modulo P4, cert to 600].
    - This is the existing 11.11 caveat, but 11.18's coverage line should name it.
- *By RING, the nonzero-offset E-neighbours of the cluster are exactly the 12 R placements. The T1^- ones are R12 at
  (1,1) and R13 at (0,1).*
  - **(b) Same sense.** RING compares the cluster's neighbours in G, whose vertices are the tilde-tile orbits and
    whose edges are E, with the R placements, by (label, offset). R16 passed it (referee_17 sec. 1.2).
  - T1^- + μ is a tilde cell with label T1- and offset μ, so the comparison is like for like. (0,-1) and (-1,-1) are
    not (1,1) or (0,1). Contradiction. Correct, and no genericity is needed: the offsets are integer vectors.
- **(c) Mirror.** φ relabels slots 2 <-> 3 (which does not touch i = 1) and R index t -> (1,0,3,2) with signs kept
  (REPORT 11.11 l. on φ, referee_17 sec. 2). So R10 <-> R11 and R12 <-> R13, and the two sets are preserved. Correct.

**Consistency.**
- My local test (11.3), run before M51, already found the local hypothesis true at every row.
- The M51 log has 0 rows with x on the Q4^- part.

**Verdict: PASS.** With Lemma B, the 348 T1+-placed rows inside the 2,576 no longer need a [cert] hypothesis.
- FIX L23-A (11.4) becomes: state Proposition A in its local form. That is still needed, since a T1+-placed Z is
  never globally a union of cells. Cite Lemma B for its local hypothesis at those rows.
- Add the scope note above to the coverage line.
- (R2) canonical for the 2,576 rows: [proved] at Annals-orientation, no-unit-parent Q; [proved modulo P4, cert to
  600] at one-unit-parent and mirror Q.

## 12. L27 W2.md sec. 10: Diamond-entry proofs for DDU, DFU, DUg (at 208f885)

**Reruns** (clean copy): `ddu_z3.py 1500`, `dug_z3.py 1500`, `dug_local.py 600 3` and `dug_explore.py 600` are all
IDENTICAL to the committed logs (`round2/`).

### 12.1 DDU (all k >= 3): PASS WITH FIX

**The encoding against the real tiles.**
- (SHAPE) Every Diamond subtile's footprint equals the odd L1 ball of its radius about its centroid vertex, and every
  unit subtile is one square. Checked against the actual tiles, 264/264 at c <= 1500. Lemma 4.5's T_k (gamma.tex
  721-785) is exactly this ball.
- (AFF)/(D71): every subtile centroid and radius is exactly affine in k, with kind and split axis constant. 24/24
  series.
- The extension to all k rests on L23 10.12 (AFF, refereed PASS by R14) and Def. 7.1. A fit from two values of k
  determines an affine function, and the fit is verified at every k in range.

**The overlap question.**
- The encoding forces each square at x into *exactly one* subtile (`PbEq(..., 1)`), i.e. it excludes vertices
  touching the T1± overlap. In DDU, T1± are Diamonds and can be A.
- I reran with `PbGe(..., 1)`, so overlap squares are allowed (`round2/r15_ddu_overlap.py`, log at 600). Still
  UNSAT 16/16, pole SAT 16/16. So the restriction is harmless.

**Mutants.**

| mutant | result | log |
|---|---|---|
| split tips and poles both allowed | sat 16/16, FAIL (caught) | `round2/r15_ddu_m1.log` |
| model's Diamond radius m -> m + 1 (one term) | UNSAT survives, but the non-vacuity line turns **False 16/16**, and the script still prints **RESULT PASS** | `round2/r15_ddu_m2.log` |

- **FIX L27-W1.** Neither `ddu_z3.py` nor `dug_z3.py` (`round2/r15_dug_m1.log`) adds a non-vacuity failure to
  `fails`. Both record "pole version SAT" but never enforce it. A model that encodes no junction at all would pass.
  Make non-vacuity part of RESULT.
- The committed logs show non-vacuity True 16/16 in both scripts, so the *results* stand. The gate is just missing.

**DFU.** `ddu_z3.py` only lists the four DFU circles; its docstring's "direct check on the actual tiles" is not in
that script. The check is `dentry_triple.py` (log `dentry_triple_600.log`): 8 DFU junctions, none at a split tip, all
four circles (c = 33). This is a finite, exhaustive check. NIT: point the docstring at `dentry_triple.py`.

### 12.2 DUg: PASS, as [proved given cited/cert inputs]

**What DUg takes as cited.**
- **(W)**, the depth-2 witnesses: at each level-1 junction, B's and C's squares at x are owned by Diamond/unit pieces
  B', C' of depth <= 2. This is "[cited: Claim 7.6 / L23 11.7 source triples]" but is **[cert] only** (384/384 to
  1500). No argument derives depth <= 2 for all n and k from Claim 7.6.
  - Dgg shows it can fail (10.7: C0 = (465, 625+444i)). So for DUg it is a genuine certified input, not a formality.
- **AFF** (L23 10.12): proved and refereed.
- **SHAPE** (L23 9.7) and **SPLIT** (Lemma 4.5 / L24 10.4): cited.

**(POS).** Offsets are bilinear in (k, n). v_n = v_1 + (n - 1) N v_1, with N linear in the kept pair's vector, which
is affine in k. Constancy in n at two or more values of k kills the n and kn coefficients; the remainder a + bk is
fitted and verified. The argument is correct given bilinearity.

**(Z) z3.**
- The encoding (A = ball of radius k at the origin, B', C' at the POS offsets, "A owns exactly two squares and B', C'
  own the other two") matches the real tiles cell for cell, 384/384.
- Split-tip UNSAT 16/16; pole SAT 16/16.
- Mutant: split and pole swapped gives FAIL (caught).
- **NIT L27-W2.** The vertex-parity constraint is disabled (`(X + kk) % 2 == 0 if False else True`). UNSAT over the
  superset is still valid, but the pole SAT may then be met at a non-lattice point. Re-enable it, or check the SAT
  model's parity.

**Verdict, item 3.**
- DDU: PASS WITH FIX (L27-W1). Proved for all k >= 3 given AFF, D71, SHAPE, SPLIT.
- DFU: PASS (finite, exhaustive).
- DUg: PASS as "[proved given (W) (cert 384/384), AFF, SHAPE, SPLIT]". The write-up's "[proved given W, cited]"
  should say that (W) is [cert], not a consequence of Claim 7.6.

## 13. Addendum: L23 M55 fixes (43b755d) and 11.20 (M56, 723ff41 / 9899660), at head 2f6f8c0

**M55 fixes, as applied.**
- L23-A: done. Proposition A is stated in local form; the 348 rows use it, with Lemma B.
- Scope line: done. It is now superseded by 11.20 (below).
- (F2) cites 6.1-EDGE (2) and (4): done. Two NITs remain:
  - (F2)'s status line still reads "[proved by referee R16, not independently checked]". Sec. 10 here is that
    independent check (PASS); please update.
  - The new sentence "no vertex lies in the EDGE footprints I(A) ∩ I(C) of two non-adjacent cells" states (4), not
    (F2). (F2) is "no vertex lies in 4 cells".
- `annals_r2_rot.py`: the ±90 remark is removed. Done.

**11.20 (P1-P4 at mirror and one-unit-parent Q): PASS, on a first read.**
- *P4 without the face-table certificate.*
  - Each face's ρ is the common vertex of its source triple, which is a T4/T5 instance by P1m/P2m (mirror) or by the
    curvature-free identities (unit). T4/T5 of the IH make it a touching triple with one common vertex.
  - Distinctness of the ρ's is taken from 6.1-EDGE's conclusion. That is **not circular**: P.threes (REPORT 11.6)
    asks only for *some* choice of ρ(F) in the triple intersection joined by EDGE paths, not for distinctness.
- *Claim 7.5's all-unit exception is vacuous.* A finite table inspection (`annals_unit_vac.py`). I did not rerun it.
- *IH at Q1, Q2 with a unit parent.* This goes to the generic, Diamond-base (11.15) or Ford-base (11.14/11.16)
  cases. The Ford base's T6 vertex-sense failure (M54: the E2/E4 4-cell corners) does not matter, because P1/P2 use
  only T1-T5. That matches the note that Lemma B uses (4) only at generic Q.
- *Caveats.*
  - 11.20 inherits R16's κ (mirror) and L23 11.15/11.16, which I have not refereed.
  - The canonical (R2) claim for the 2,576 rows is therefore "[proved at every generic Q, given 11.20's cited bases]".
- I did not rerun `annals_unit_vac.py` or the mirror scripts in this round. A full referee of 11.20 should do both.

**13.1 The orchestrator's three questions on 11.20** (at 73f945d; `annals_unit_vac.py` rerun by the orchestrator,
IDENTICAL; not rerun by me).
- (a) *Mirror P3 and P4.*
  - φ: G_m -> G is an isomorphism: it is a relabelling that preserves the figure's adjacency (referee_17 sec. 2,
    proved; sec. 1.2 for the FIX that it is not an automorphism of G). So P3's torus and lift checks transfer.
  - ρ-distinctness uses 6.1-EDGE in the **EDGE / closed-region sense**: conclusion (3) (the 3-cell points are the
    endpoints of E-pair arcs) plus (F2). A vertex lies in exactly 3 cells, and those 3 cells determine the face, so two
    faces cannot share a ρ. This does not use P.threes beyond its existence clause, so it is not circular (sec. 13).
- (b) *IH case split at one unit parent: exhaustive.* Q1 = (C1; C4, C2, C3) and Q2 = (C2; C3, C5, C6) both contain
  the unit C3. A quadruple's kind is fixed by its parents:
  - a line among them gives a Ford circle (the Ford base 11.14/11.16, including Ford with a unit parent, 11.4 P7, and
    c = 4);
  - a second unit parent gives a Diamond (11.15);
  - otherwise it is generic with exactly one unit parent (lower c0, same induction).
  There is no fourth kind. The only residual inputs are the bases themselves (not refereed by me) and 9.7 for the
  Diamond base (R18 PASS WITH FIX).
- (c) *Vacuity universe.* Claim 7.5 quantifies over the touching triples of the figure. L23 11.5 (P1) identifies
  these with the 18 symbolic triangles, and the faces of G are the 12 orbits of 11.7 (P3/P4). The vacuity check
  covers both lists. I accept this as consistent with 11.5/11.7, but I did not re-enumerate the figure's triples
  myself.
