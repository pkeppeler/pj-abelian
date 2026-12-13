# Referee 9: L21 P1, |X| <= 2 for single tiles (G5 for single-tile clusters)

Object: `lines/L21/P1_single_tiles.md` (commit 03c3436), certificates `lines/L21/p1_check.py`,
`lines/L21/p1_check_ref8.py` and their logs. Audited at b6645c0.

Annals = LPS, arXiv 1309.3267 v4, read from the arXiv LaTeX (`gamma.tex`), fetched into a scratch directory outside
the repo and not committed. Only short quotes below.

Scripts: `analysis/referee_9/r9_xcheck.py` (independent check; imports nothing from `lines/L21`, takes tiles from
`analysis/referee_8/ref8_tiles.py`), `analysis/referee_9/r9_mutation.py` (mutation tests of both certificates).
Logs: `r9_xcheck_1500.log`, `r9_mutation_300.log`.

## Verdicts

| part | verdict |
|---|---|
| 1. Fact 1, Fact 2, Lemma P1-core (incl. the winding argument) | **PASS** (two cosmetic gaps, listed below) |
| 2. Application to general circles; the five cited inputs; exhaustiveness of the case split | **PASS WITH FIXES** (citation precision only; no step fails) |
| 3. Ford and diamond shape lemmas | **PASS WITH FIXES**: one wrong lattice vector in the Ford proof (sign of v_13), statement unaffected; one unstated WLOG; the "other orientations" step leans on a vague Annals passage |
| 4. Side remark: vertex form of c.isolatetwin fails for Ford tiles, but Annals claims it only in the general case | **PASS**: correct. Annals does not claim it for Ford tiles. **No second error in the paper here.** |
| 5. Certificates | **PASS WITH FIXES**: both reproduce, test what the proof uses, and fail on wrong inputs. One sub-check of `p1_check.py` is vacuous (cosmetic). |
| 6. Independent check to c <= 1500 | **PASS**: 3752 overlapping single tiles, all with \|X\| = 2 and X = {x, ρx} |

**Bottom line.** Theorem P1 holds as stated, given the cited Annals inputs: X ⊂ {x, ρx} for every circle with
overlapping twins. With referee 8 sec. 6 this gives G5, and so G0-G5, for every single-tile cluster. None of the
errors below changes a statement.

## 1. Fact 1, Fact 2, Lemma P1-core (by hand)

I checked every line.

**Fact 1 (no pinch): correct.**
- Squares at v other than the four incident ones lie at distance >= 1 from v. So inside B(v, 1/2), I(T) meets only
  a and c.
- (a ∩ B) \ {v} and (c ∩ B) \ {v} are disjoint, relatively closed, and both meet every neighbourhood N of v. So no
  small N has N \ {v} connected, which a closed disc requires at every point.

**Fact 2: correct, with one implicit step (cosmetic).**
- With pinches excluded, every boundary vertex lies on exactly two boundary edges, so the boundary edges form
  vertex-disjoint cycles.
- "One cycle" needs one more sentence: the union of the boundary edges is the topological boundary of I(T), and that
  is a single circle. Annals sec. 6 states this ("enclosed by a simple cycle ∂T").

**Step 0: correct.**
- Brouwer gives p ∈ I(Q). The three cases (vertex, edge midpoint, square centre) are exhaustive because 2p ∈ Z^2:
  ρ maps lattice squares to lattice squares. That should be said (cosmetic).
- Vertex case: a diagonal pair plus Fact 1 forces all four squares into Q. Correct.

**Step 1: correct.** ρA = B follows from ρT^+ = T^- and ρQ = Q. So ρ swaps L^+ and L^-, and both are nonempty.

**Step 2 (the winding argument): correct.** Checked in detail:
- **π.** It is a simple arc. Its interior points are in open squares of A or at A-A edge midpoints, so they are off J.
  It enters the exterior of J because the open square s_1 is disjoint from I(Q). The case s_1 = s_3 (two Q-edges on
  one outside square) is fine: π is then two half-segments.
- **The two regions.** By Schoenflies and the θ-curve theorem, the complement of J ∪ π has three components, with
  boundaries J, π ∪ J_a and π ∪ J_b. The bounded exterior one, U, is the interior of the Jordan curve π ∪ J_a,
  because the other side contains the unbounded component.
- **z ∈ U.** The half-open segment from z to m_2 misses π and J. Since m_2 ∉ closure(V) = V ∪ π ∪ J_b, points of the
  exterior near m_2 are in U.
- **Winding.** w(π + σ) = w(π + J_a^{-1}) + w(J_a + σ) = ±1 + 0, since J_a + σ ⊂ I(Q) and z ∉ I(Q). But γ ⊂ I(T^+)
  and z ∉ I(T^+), whose complement is connected and unbounded. So w = 0, a contradiction.
- **Inputs used.** Only (a) for T^+, edge-connectedness of A, edge-connectedness of Q, and I(Q) being a disc.
  Edge-connectedness of a pinch-free connected union of squares is standard. It should get one line: two
  edge-components meeting at a vertex would form a pinch there.
- **Conclusion.** Exactly two change vertices. ρ swaps them because it fixes no vertex of J (Step 0).

**Step 3: correct.**
- y ∈ X is a vertex of J, because int Q ⊂ int T^+ is removed from W.
- If both J-edges at y carry the same label, the complementary arc has 1, 2 or 3 squares. In the 3-square case,
  m ∉ A would make the two squares of A at y a diagonal pair, a pinch of A. So y ∈ int T^+.
- X is ρ-invariant, so X = ∅ or {x, ρx}.

**On the remark after the proof ("Either works").** It is not quite right. Annals' version is (proof of c.applytop):
"T_1^+ \ Q_4^- cannot be simply connected". That does not follow:
- the enclosing curve runs through Q, so it shows that T_1^+ is not a disc, not that T_1^+ \ Q is not one;
- counterexample to the inference: a U-shaped disc A whose two arms end on two edges of a block Q, with s_2 in the
  pocket. A is simply connected, while A ∪ Q encloses s_2.

So this is a **fixable slip in Annals' proof** of c.applytop. The conclusion it needs is recovered exactly as L21
does, by contradicting T1 for T_1^+. It is not a false claim. L21 should drop "Either works" and say that its version
is the correct one.

## 2. Application to general circles (sec. 3.1)

### The cited inputs against the LaTeX

| write-up input | Annals text (LaTeX) | says what the write-up says? | hypotheses |
|---|---|---|---|
| (a) T_1^± tiles: Lemma 7.3 T1 for C_1 | T1: "$T_0$ is a tile ... $T_0\stm T_i^\pm$ is a tile" | yes | by induction. If C_1 is a diamond circle (possible in the general case: c_3 = c_4 = 1), Annals points to sec. 4, which constructs odometers on blocks and diamonds and never states T1 for tiles. L21's own shape lemmas cover this. **Fix F3.** |
| (b) Q = T_1^+ ∩ T_1^- = Q_4^- | c.doubledecomp: "$S_4^+=Q_4^-$"; c.applytop: "The tiles in $\tilde \ttt$ form a tiling" | yes: Q_4^- ⊂ T_1^+, S_4^+ ⊂ T_1^-, and T_1^+ \ Q_4^- and T_1^- share no square | general case |
| (b) Q_4^- a tile | T1 for C_4 | yes | C_4 may be a unit, Ford or diamond circle: same remark as (a) |
| (c) A = T_1^+ \ Q_4^- a tile | T1 for (C_1, C_4, C_2, C_3); Annals itself uses it this way in the setup of c.applytop ("which, by induction, is a tile by \eref{tarea}") | yes | T1 covers all three parent indices. For the overlapping index, Annals' proof of T1 gives T_0 \ (T_i^+ \ Q). T_0 \ T_i^+ then follows by 180° symmetry. No gap. |
| (d) (E) | c.isolatetwin: "If $s_x\notin T_1^-\cup T_1^+$, then $s_x\cap \foot(Q_4^-)=\varnothing$, unless $\abs{T_3^-}=\abs{T_2^+}=1$" | yes: s_x is the 4-vertex set (sec. 1, `s_x=\{x_1,x_1+1\}\times\{x_2,x_2+1\}`), so this is the vertex form, which implies (E) | stated inside the general case only. The exception needs c_2 = c_3 = 1, which the general-case normalisation (c_1 > c_2 >= 4) excludes, so it is **vacuous** there. The write-up's "exactly two unit parents, i.e. the diamond case" is loose. **Fix F4.** |
| (e) only T_1^± overlap | c.applytop (tiling) | yes | general case |
| ρ swaps T_1^±, ρT_0 = T_0 | Def. 7.1 plus "any circle in $\B$ has at most one prototile up to translation" and 180° symmetry | yes | needs uniqueness up to translation. State it. **Fix F3.** |

**Proof quality of the inputs.** I read the proofs of the inputs too, but did not line-check them: that is L23's
brief. One stands out. **c.isolatetwin's proof is thin.** Its key step is "$\sss$ is centrally symmetric about the
center of $S_4^+$ ... the squares of $\sss$ surround $T_4$. In particular, no square of $S_4^+$ can intersect any
square outside of $\sss$":
- a ρ-symmetric connected set has a loop around the centre (the winding number of γ ∪ ργ is odd);
- but "surround T_4" and "no square outside meets T_4" need more than that.

The statement holds on every case to 1500: vertex form in all 2808 overlapping general cases, and at the one-point
footprint in all 268 general cases with c_4 = 0 (my `r9_xcheck.py`). L23 should give it priority, because (E) is the
only input of P1 that is not essentially formal.

### Is the case split exhaustive?

Yes. The general case in Annals is defined by "no $C_i$ is a line, and at most one $C_i$ has curvature $c_i=1$". The
complement is:
- **a line parent.** Lines in B are vertical, so C is tangent to x = 2k: a Ford circle up to the sec. 5 symmetries
  (translations; x ↦ 2 - x);
- **two unit parents.** The two unit circles must be tangent. Two unit circles in different bands touch only on a
  line, so they are vertically adjacent in one band. The circles tangent to both form the two chains on either side,
  which are the diamond circles and their mirror images.

So the split is exhaustive, up to how tiles transform under the symmetries (sec. 3 below, F2). The overlap of the
cases (c = 4, the Ford q = 2 circle = diamond k = 1) has Q = ∅ and is harmless.

## 3. Ford and diamond shape lemmas (by hand)

### Ford shape lemma

The statement is **true**, but the proof uses a **wrong lattice vector**.
- The write-up says Prop. `p.fordlattice` "and the inductive computation in its proof give v_32 = -i q_2 and
  v_13 = -q_1".
- In fact v_13 = **+q_1**. Proof:
  - From the Prop.'s v_10 = q + q_1 i, v_30 = -q i and Lemma 5.1(a),(b): v_13 = -i v_10 - v_30 = q_1 and
    v_32 = v_30 + i v_13 = -i q_2, uniquely.
  - Check: v_21 = -q_1 + i q_2, then v_20 = v_21 - i v_32 = -q + q_2 i. ✓
  - With v_13 = -q_1 one gets v_10 = q_2 - q_1 - q_1 i ≠ q + q_1 i.
- The source of the error is a sign typo in Annals' own proof of the Prop.: "v_{30} = v_{32} - \I v_{13} =
  v_{32} + \I v_{13} = - \I q_2 - \I q_1". The middle equality is false. The end result v_30 = -iq is right, with
  v_13 = +q_1. This is a typo, not an error in a stated result.
- `r9_xcheck.py` solves this system for all 1 <= q_1, q_2 < 60.
- **Consequence.** cent(T_2^±) = ±(q_1/2)(1 - i), so T_2^+ is bottom-right and T_2^- top-left, not the reverse. The
  covering argument uses only the set {T_2^+, T_2^-}, so the lemma's statement and its use are unaffected.
  **Severity: minor. Fix F1.**

Two other points:
- **WLOG q_1 >= q_2 is not stated.** The covering step assumes a := q/2 - q_2 >= b := -q/2 + q_2, that is
  q_1 >= q_2. Annals labels the Ford parents by p_1 q - q_1 p = 1, not by size, so q_1 < q_2 occurs. The same
  argument works with the roles reflected, but it must be said. The "|X| = 2 for Ford" paragraph silently relabels
  so that T_1 is the larger parent, which is right for Theorem P1's convention (T_1 = youngest parent).
  **Cosmetic. F1.**
- **Other orientations.** The write-up cites Annals sec. 5.4 (symmetry reduction). That passage says only that the
  symmetries "can be extended to the vectors ... in the obvious way". It works out one example (the shift, for
  odometers) and never states how tiles transform under z ↦ -z or z ↦ z̄. **That citation is weak.**
  - For Ford there is a short self-contained replacement that needs no symmetry. Let C have parents C_a, C_b and a
    vertical line L, so w_L = ±1.
  - Lemma 5.1(d) gives v(C_a, L)^2 = ∓c_a, so v is real or purely imaginary with |v|^2 = c_a. Likewise for b.
  - |v(C_b, C_a)|^2 = c_a + c_b (tangency) and superbasis (a) give Re(v_{Lb} · conj(v_{aL})) = 0, so the two
    vectors are orthogonal and axis-parallel.
  - So the Def. 7.1 offsets of T_a^± and T_b^± lie on the two different diagonals, with lengths (q_b/√2) and
    (q_a/√2). With √c = √c_a + √c_b, the block covering argument goes through in every orientation.
  - For diamond circles I do not have an equally short argument. There the "other orientations" step stays
    [cited] + [cert to 1500].
  - **Severity: minor (fixable). F2.**

### Diamond shape lemma: correct

- From Prop. `p.diamondlattice` (v_10 = k+1+ki, v_30 = -2ki), Lemma 5.1(a),(b) give v_13 = k + (k-1)i, matching
  Annals' proof.
- Then v_32 = -(k-1) - ki and v_21 = -1 + i, as written.
- Offsets: unit subtiles at ∓(k - 1/2 + i/2) and ±(k - 1/2 - i/2); C_{k-1} subtiles at ±i. All match.
- (D_{k-1} + i) ∪ (D_{k-1} - i) = {|x| + ||y| - 1| <= k-1}. This misses exactly the four squares
  (±(k - 1/2), ±1/2) of D_k, which are the unit subtiles.

### |X| = 2 for Ford and for diamond: correct

- **Ford.** Interior conditions 1 <= a, b <= q_1 - 1 and q_2 + 1 <= a, b <= q - 1 leave exactly (q_1, q_2) and
  (q_2, q_1).
- **Diamond.** Q = D_{k-2}, since max(|y-1|, |y+1|) = |y| + 1.
  - For b >= 1 the maxima of |x| and |y - 1| over the four squares at v are attained independently, so
    v ∈ int T_1^+ iff |a| + b <= k - 1.
  - foot(Q) forces |a| + b <= k - 1.
  - For b = 0, X ⊂ {(±(k-2), 0)}, and both points lie in int D_k.
- I re-derived the (E) and full-isolated-twin claims for diamonds. Squares meeting foot(D_{k-2}) satisfy
  |x| + |y| <= k, and |x| <= k - 3/2 when |y| = 1/2.

## 4. The side remark on c.isolatetwin (precise)

L21 claims two things:
- the vertex form fails for every overlapping Ford tile;
- Annals claims it only in the general case.

**Both are correct.**
- **It fails for Ford.** At (q_2, q_1), the square [q_2 - 1, q_2] × [q_1, q_1 + 1] lies in neither T_1^± block (it is
  in the T_2 corner block) and touches foot(Q). It is in the corner block called T_2^-, not T_2^+, after the F1
  correction. Machine check: all 896 overlapping Ford tiles to 1500, in both certificates' runs and in mine.
- **Annals claims it only in the general case.**
  - The claim sits inside the proof of Claim `c.applytop`. That proof is part of the general-case proof of
    Lemma 7.3, whose opening restricts to quadruples where "no $C_i$ is a line". That excludes every Ford circle and
    every image of one, since the symmetries map lines to lines.
  - The claim is used nowhere else: its only uses are within the proof of c.applytop.
  - In the general case its exception clause is vacuous (sec. 2), so as stated it claims the vertex form for every
    general circle, including those with c_4 = 0 (degenerate Q_4^-, a one-point footprint). I checked that sub-case
    too: it holds in all 268 cases to 1500.
- **Verdict: no second error in Annals from c.isolatetwin.**

Two smaller Annals slips, both fixable, neither a false claim:
- **(i)** Proof of c.applytop, last paragraph: "T_1^+ \ Q_4^- cannot be simply connected" does not follow. The
  correct conclusion is that T_1^+ is not a disc (sec. 1 above).
- **(ii)** Proof of Prop. `p.fordlattice`: the sign typo above. Also, the note after Def. 7.1 writes
  foot(T_3^±) = cent(T_0) ± (1/2)(v_12 - i v_12). Def. 7.1 gives v_21 there (i = 3 gives (j, k) = (1, 2) and v_kj =
  v_21). With v_21 = -q_1 + i q_2 the point is ((q_2 - q_1)/2, q/2) relative to the centre, on the top edge, as
  intended. Typo.

## 5. Certificates

**Reproduction.** Both reproduce their logs exactly:
- `p1_check.py 1500`: PASS, 1 min 47 s; 2808 general, 896 Ford and 48 diamond overlap cases, all |X| = 2;
- `p1_check_ref8.py 1500`: PASS, 1 min 3 s; 3752 overlap and 272 non-overlap cases, all |X| = 2.

**Do they test what the proof uses?** Mostly yes.

| proof input / step | p1_check.py | p1_check_ref8.py |
|---|---|---|
| (a) T_1^± pinch-free discs | H0 | not separately (Q, A, B only) |
| (b) Q nonempty, pinch-free disc, = tile of C_4 | H1 | Q pinch-free disc, ρQ = Q |
| (c) A, B pinch-free discs | H3 | yes |
| (d) (E) | H4 | yes |
| only T_1^± overlap | H2 | yes |
| ρ T_1^+ = T_1^- | not checked directly | not checked directly |
| Step 2 (one arc, ρ-orbit) | S1, S2 | yes (change vertices defined differently: vertices of ∂Q touching both A and B) |
| Step 0 (centre in int Q) | S2 second half, **vacuous** (below) | not checked |
| Step 3 (X within change vertices) | S3 | yes |
| shape lemmas, all orientations | yes (skips the 2 Ford circles with c_1 = 1, which are trivial) | no |

**Vacuous sub-check.** The S2 test "centre 0 in int Q" is a disjunction whose third clause asks whether some pair
s, t ∈ Q has midpoint 0. Since ρQ = Q, the pair (s, -s) always qualifies, so the test can never fail.
`r9_mutation.py` shows it passing on a ρ-symmetric two-square Q whose closure does not contain the centre. Step 0 is
proved by hand, and referee 8's `ref8_tiles.py` separately certifies c_0 ∉ W, so nothing depends on it. **Cosmetic.
F5.**

**Mutation tests** (`r9_mutation.py 300`, log `r9_mutation_300.log`): every deliberately wrong input or check FAILS.
- `p1_check.py`:
  - W keeps the subtile interiors: S3 and |X| fail;
  - (E) against T_1^+ only: H4 fails;
  - ρ-orbit about the wrong centre: S2 fails;
  - T_1^- shifted one square: H2 fails.
- `p1_check_ref8.py`: the analogous four mutants plus "A := T_1^+" all fail.
- **One equivalent mutant.** "A := T_1^+" in `p1_check.py` still passes. On the true data, outside squares are never
  in Q, so the labels are unchanged, and H3 degrades to H0, which the data satisfy. That is not vacuity. I tested the
  H3 predicate itself (both implementations) on an annulus, a diagonal pair and an L-tromino; it answers correctly
  each time.
- **Fix F5.** Drop the dead clause, and assert ρT_1^+ = T_1^- directly (my script does).

## 6. Independent check (`analysis/referee_9/r9_xcheck.py`)

The script imports only `build()` from `analysis/referee_8/ref8_tiles.py` and writes every predicate itself. It
covers all 4024 circles with 1 < c <= 1500 (`r9_xcheck_1500.log`). Results:
- **youngest parent.** The T_1 parent has the largest curvature: all circles.
- **ρ.** ρT_1^+ = T_1^- (direct): all circles.
- **Q.** Q ≠ ∅ iff c_4 > 0 and c_1 > 1: all circles.
- **X.** |X| = 2, X = {x, ρx}, x ≠ ρx, in **all 3752 overlap cases** (2808 general, 896 Ford, 48 diamond).
- **X computed a second way.** X equals the set of ∂Q vertices whose two ∂Q-edges have outside squares in different
  halves A, B. This is the Step 2 characterisation, computed without a cycle walk: all 3752.
- **Shapes.**
  - Ford: T_0 and Q are blocks, and X consists of two opposite corners of Q.
  - Diamond: T_0 = D_k, Q = D_{k-2}, and X = {centre ± (k-2)u} with u ⊥ the T_1 offset.
  - All cases pass.
- **(E)** holds in all overlap cases. The **vertex-form isolated twin** holds in all general and diamond cases,
  fails in all 896 Ford cases, and holds at the degenerate point in all 268 general cases with c_4 = 0.
- **Ford lattice algebra:** v_13 = +q_1, v_32 = -i q_2 (F1).

Counts agree with `p1_check.py` category by category.

## Errors and fixes, by location

| # | location | issue | severity |
|---|---|---|---|
| F1 | sec. 3.2, Ford shape lemma proof | v_13 = +q_1, not -q_1 (Annals' proof of `p.fordlattice` has a sign typo); so T_2^+ is bottom-right. Also state WLOG q_1 >= q_2 (Annals' labelling does not order q_1, q_2). Statement unaffected | minor |
| F2 | secs. 3.2, 3.3, "other orientations" | Annals sec. 5.4 does not say how tiles transform under z ↦ -z, z̄. For Ford, replace the citation by the orthogonality argument from Lemma 5.1 (sec. 3 above). For diamond, keep [cited] + [cert] and say so | minor (fixable) |
| F3 | sec. 3.1 (a)-(c) | when C_1 or C_4 is a diamond, Ford or unit circle, T1 comes from L21's shape lemmas, not from Annals sec. 4 (which proves no tile statement). State that ρT_1^+ = T_1^- uses uniqueness of tiles up to translation | minor |
| F4 | sec. 3.1 (d) | the exception of c.isolatetwin is vacuous in the general case (c_2 >= 4), not "the diamond case" | cosmetic |
| F5 | `p1_check.py` S2 | "centre in int Q" test is vacuous; ρT_1^+ = T_1^- not asserted in either certificate | cosmetic |
| F6 | sec. 2, remark after Lemma P1-core | "Either works" is wrong: Annals' "T_1^+ \ Q_4^- not simply connected" does not follow; only L21's version is valid | cosmetic (in L21); fixable slip in Annals |
| F7 | sec. 1, Fact 2; sec. 2, Step 0 | one-line justifications missing: "one cycle" (boundary of a disc is one circle); 2p ∈ Z^2; A, Q edge-connected because pinch-free and connected | cosmetic |

No fatal error and no error affecting a statement. For L23, the Annals items found here are:
- c.applytop's last inference (F6);
- the `p.fordlattice` sign typo;
- v_12 for v_21 in the note after Def. 7.1;
- the thin proof of c.isolatetwin.

## Checked by hand vs by machine

- **By hand:**
  - Fact 1, Fact 2, Lemma P1-core (all steps, including the θ-curve and winding details);
  - the case split;
  - the Ford and diamond lattice algebra and shape lemmas;
  - both |X| = 2 computations;
  - the diamond (E) and isolated-twin claims;
  - the placement and scope of c.isolatetwin and its exception;
  - each cited input's wording against the LaTeX;
  - the corollary's use of referee 8 sec. 6.
- **By machine:**
  - both certificates re-run to 1500;
  - 11 code and data mutants plus 6 predicate unit tests;
  - my independent check to 1500;
  - the Ford vector algebra for q_1, q_2 < 60.

## What I could not verify

- **The Annals proofs of the cited inputs.** That covers c.doubledecomp, c.applytop via Lemma `l.topological`, and
  c.isolatetwin (whose proof I find thin, sec. 2). It also covers the T1 induction and the sec. 5.4 symmetry
  reduction. I checked only that their statements say what L21 uses, with the right hypotheses. Line-checking them is
  L23's brief.
- **Beyond c = 1500**, nothing is machine-checked. In particular (E) for general circles rests on c.isolatetwin.
- **Diamond circles in orientations other than Annals'** rest on the symmetry reduction [cited] plus [cert to 1500].
  I have no self-contained proof for them (F2).
- **Referee 8 sec. 6.** The corollary uses its G2-G4 proofs and the "d = 1 points are exactly X" analysis. I re-read
  that section and agree with the logic of the ρ-component argument. I did not re-audit the G4 arc analysis.
