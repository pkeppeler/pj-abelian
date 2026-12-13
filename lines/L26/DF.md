# L26: the Ford gap (DF) of DIAG (K2's residual)

Assignment (orchestrator, after aba8dbc): (DF) of `lines/L25/CHAINS.md` sec. 2.3. DIAG, started from the pairs of
CHAINS.md secs. 3-4, never reaches a **Ford corner configuration**:
- a Ford piece F owns 2 squares at x, split between two of its corner sub-blocks (x is where F's own seam meets ∂F);
- its S-adjacent partner P (a piece of a parent circle, placed in one of the four corner placements of F's circle,
  L25 `lemma96.py`) owns the third square;
- the fourth square lies outside F ∪ P;
- **x is a 9.6D-failure vertex** of that placement (L25 `lemma96.py`: no subtile of F owning F's diagonal square at x
  is admissible with P), i.e. x = E2 or E4 in L23's frame (R15 SS-1). Without this clause the definition also
  catches plain placements, which are occupied too (25,760 to c = 150) but are harmless.

Census scope: `cmp_cc.py` builds configurations only at the 9.6D-failure vertices of the corner placements (`fail`
sets from `lemma96`'s logic). Plain placements enter only its occupancy count. So the 58,464 (c <= 150) and
1,275,456 (c <= 300) figures count corner configurations in this sense, failure vertex included.

There Lemma 9.6's S-step fails (L25: Lemma 9.6 is false for Ford tiles). Lemma 9.6 is not used at Ford pieces
anywhere below.

Labels: **[proved]**, **[cert]** (script, range, log), **[cited]**, **[open]**.

## Status block (2026-12-13, after L24 ef74c88 / 784201a / 48405db; supersedes any status elsewhere in this file)

| statement | status now |
|---|---|
| (SS) corner configurations are same-sign | [proved] c > 4 (L24 ef74c88); c = 4 finite cert; R14 refereeing |
| (LE) P L* E' | [proved] c > 4 (L24 784201a / 48405db; R14 sec. 10); c = 4 finite cert; R14 refereeing |
| **CJ-Lap**: Lap g_{C0} = 0 at every corner configuration | **[proved]** from FD-SG, Lemma 0, (SS), (LE); [cert] c <= 300 |
| **DF-N**: (CC') ⟺ (N1) | **[proved given** CJ-Lap and the inputs of K2 / (M) other than (DF), and JC (for dev(A) = N_{A→P}, LAP 8.8)**]** |
| what DF-N uses of JC (P1 ISSUES H3) | **only the statement of JC**, in LAP 8.8's telescoping dev(A) = N_{A→P} (P = JC's witness). N_{A→P} and (N1) are defined through JC's P. DF-N uses nothing from inside L21's proof attempts of JC. But JC is itself open ([cert] c <= 300), and L21's route to it runs through (SO)(⟸): (EF), generic exclusion via (F1) / (F1-base), and Diamond exclusion via (W2). So all of these are open inputs of this route through JC |
| (CC') no corner configuration at web / K2 points | [cert] c <= 300 directly (`cmp_cc_300.log`: 0 of 1,275,456); ⟺ (N1) by DF-N |
| (N1) N_{A→P} = 1 at junctions and the c4 = 0 centre | [cert] c <= 300 (L24 8.7); **[open]**; L24 working on a symbolic proof |
| (DF-a) corner-only Ford patterns used by SPLIT steps satisfy their identity (L25 ledger) | **[proved]**, modulo the cited completeness of the Ford corner-pattern list (as for R14's edge patterns): at c > 4 no REL corner-only pattern exists (all 8 are noREL = (DF-b)); c = 4 finite. See `DFA.md` |
| (DF) = (DF-a) + (DF-b) | [proved given (CC')] (R0 + DFA.md); hence [proved given (N1)] |
| (CJ) every corner configuration is at an interior junction / centre of some piece | [cert] c <= 300 (1,275,456 / 1,275,456; the "X generic or Ford" form checked to c <= 150 on all 58,464); [open] |

**Load-bearing for Lemma 10.3.**
- (DF) is needed: K2 and (M) run DIAG through Ford pieces (R13-7).
- (DF) ⟸ (CC') ⟺ (N1) (DF-N), with (DF-a) closed (DFA.md: vacuous at c > 4, finite at c = 4). So the open inputs on
  this route are **(N1), and JC** (L21's route to JC: (EF), including its step 4 partners, and (W2)). JC is
  load-bearing: LAP 8.8 uses it for (LB) at the junctions and centres, and DF-N uses it in step 4. CJ-Lap is proved. JC is an input of Lemma 10.3 anyway (scheme step 4), so
  DF-N adds no new input, but it is not "(N1) only".
- L25's remark that DF-N does not cover (DF-a) is right about scope. But (DF-a) has no content at c > 4: every Ford
  corner-only S-pattern there is noREL, i.e. a (DF-b) configuration.
- **(CJ) is NOT needed.** (CJ) ⟹ (CC') is an alternative route to the same (CC'). Once (N1) is proved, (CJ) is a side
  statement. Equivalently, DF-N shows (CC') and (N1) are the same fact, so proving either closes (DF).
- I therefore stop work on (CJ). If (N1) resists, (CJ) in its "X generic or Ford" form (sec. 5.1) is the fallback
  route to (CC').

## 0. Summary

| item | statement | status |
|---|---|---|
| R0 | DIAG at x touches only actual pieces owning squares at x, and x never changes | [proved] (definition of DIAG) |
| L-loc | web points of the level-0 tiling and K2 points of T0 are not an interior junction or centre of any piece | [proved] |
| **(CC')** | at web points and K2 points of a generic T0, no two actual pieces form a Ford corner configuration | [cert] c <= 150 (`cmp_cc.py`; 300 running) |
| (CC') ⟹ (DF) | static form implies the dynamic one | **[proved]** from R0 |
| (CJ) | every actual Ford corner configuration sits at an interior junction or centre of some piece | [cert] c <= 150 (300 running); [open] |
| (CJ) ⟹ (CC') | | [proved] from L-loc |
| **CJ-Lap** | at every corner configuration Lap g_{C0}(x) = 0 | **[proved]** from FD-SG, Lemma 0 and (LE) [cert] (sec. 5) |
| **DF-N** | (CC') ⟺ (N1): N_{A→P} = 1 at every junction and the c4 = 0 centre (L24's count is exact) | **[proved]** by counting (sec. 5); (N1) [cert] (L24 8.7, c <= 300) |
| Route (i) as stated | "the S-partner in a corner configuration is never a piece at that position" | **FALSE** (sec. 3) |
| Route (ii) | "{P, adjacent sub-block} + one piece outside closes the chain" | **fails**: P is always L* to the adjacent sub-block, but no third member exists (sec. 3) |
| corner ⟹ same sign | at every actual corner configuration, F's two sub-blocks at x have the same sign | [cert] c <= 150 |
| (SSJ) | "every same-sign Ford seam end is at a junction" | **FALSE**: same-sign seam ends occur at web and K2 points (sec. 4), so the partner condition is essential |

**Bottom line.**
- (DF) is not a property of DIAG's dynamics. It follows from a static statement about where corner configurations of
  actual pieces can sit, (CC'), which holds to c = 150 (the c <= 300 run is in progress).
- Corner configurations are plentiful: 58,464 to c = 150. Every one of them is at a point that is an interior
  junction or centre of some piece, and none is at a web point or a K2 point, the only points where DIAG runs.
- So the robust form of (DF) is (CJ). It is [cert] and open. Route (i) as literally stated is false, and route (ii)
  does not close.
- **Sec. 5:** at every corner configuration Lap g = 0 (proved from FD-SG, Lemma 0 and one [cert] L*-relation).
  Counting over a period then shows (CC') ⟺ (N1), i.e. L24's junction count N_{A→P} = 1 is exact. So (DF) is the
  same fact as the exactness of the junction count.

## 1. The static reduction

**R0 [proved].** In K2 and (M) (CHAINS.md secs. 3-4), DIAG is started at a K2 point of T0 or a web point x, with two
actual pieces owning opposite squares at x. Each step replaces one member by a subtile owning the same square at x
(CHAINS.md sec. 2). So every pair DIAG handles consists of actual pieces of the hierarchies of T0 and its neighbours,
both owning squares at the original x. In particular, if DIAG reaches a corner configuration (F, P) at x, then
(F, P, x) is a corner configuration of actual pieces at a K2 or web point.

**Lemma L-loc [proved].** Let x be (a) a web point (x ∈ ∂T for a level-0 tile T), or (b) a K2 point of T0 (x ∈ int T0,
k(x) = 2, x ≠ cent T0). Then no piece Q has x ∈ int Q with k_Q(x) >= 3, or with x = cent Q and k_Q(x) >= 2.
*Proof.*
- If x ∈ int Q, all four squares at x lie in Q, hence in the level-0 tile T'' containing Q. So x ∈ int T''.
- (a) x ∈ ∂T means some square at x is outside T. Since x ∈ int T'', all four squares lie in T'', so T'' ≠ T. But
  T ∩ T'' then contains x and T owns a square at x, so tiles of the level-0 tiling overlap (impossible).
- (b) T'' = T0, because tiles do not overlap.
  - Q = T0 is excluded by k = 2, x ≠ cent.
  - Otherwise Q lies in a subtile S of T0 and x ∈ int S. Then S owns all four squares at x. Any other subtile whose
    footprint contains x owns a square at x, which S also owns. That can only be T_1^∓ with S = T_1^± (the only
    overlapping pair). So at most one subtile has x on its boundary: k(x) <= 1. Contradiction. ∎

**Theorem [proved].** (CC') ⟹ (DF). Moreover (CJ) ⟹ (CC').
*Proof.*
- By R0, a corner configuration reached by DIAG is an actual one at a K2 or web point. (CC') excludes it.
- (CJ) puts every actual corner configuration at an interior junction or centre of some piece, and L-loc says K2 and
  web points are never such points. ∎

(CJ) is also natural from the other side: points that are not an interior junction or centre of any piece are exactly
the web points and the K2 points of the smallest piece containing them in its interior. That is where all the
chains of K2 and (M) live.

## 2. Certificates

`cmp_cc.py K` (needs L25's `l25common.py`; log `cmp_cc_150.log`, `cmp_cc_300.log`).
- For every actual Ford piece F in the hierarchies of T0 and its six neighbours (generic C0 <= K, all depths), it
  looks up every actual piece P sitting exactly in one of the eight S-adjacent placements of F's circle (parent i,
  rotation s; L25 `lemma96.py`).
- For the placements with a 9.6D-failure vertex x, it checks the full corner configuration: P disjoint from F, F
  owns 2 squares at x, P owns one more.
- For each actual corner configuration it records the type of x, (CJ), route (ii), and the signs.

| c <= 150 | count |
|---|---|
| Ford pieces | 20,440 |
| corner placements checked / occupied by an actual piece | 81,760 / 36,736 |
| actual full corner configurations (F, P, x) | **58,464** |
| x a web point / a K2 point of T0 | **0 / 0** |
| x a junction or centre of a level-0 tile | 5,264 |
| x interior to a level-1 subtile | 53,200 |
| (CJ): x an interior junction or centre of some piece | **58,464 / 58,464** |
| F's two sub-blocks at x of the same sign | 58,464 / 58,464 |

c <= 300 (`cmp_cc_300.log`, 54 min): 183,848 Ford pieces; 340,256 of 735,392 corner placements occupied;
1,275,456 actual corner configurations, **none at a web or K2 point** (16,856 at junctions/centres of level-0 tiles,
1,258,600 interior to a level-1 subtile); (CJ) and same label sign at all 1,275,456; route (ii)'s third member at none.

`cmp_df.py K` wraps L25's own DIAG and runs L25's `k2proof.py` and `mproof.py` unchanged (log `cmp_df_200.log`):
- every Ford S-step's partner matches one of the canonical placements;
- DIAG does step at placements that have corner vertices (392 times to c = 200), but always at other vertices;
- it never reaches a 9.6D-failure vertex. This agrees with L25's (DF) certificate to 1500.

## 3. L25's two routes

- **Route (i), "the S-partner in a corner configuration is never a piece of the hierarchy at that position": FALSE as
  stated.** 36,736 of the 81,760 corner placements are occupied by actual pieces, giving 58,464 actual corner
  configurations to c = 150. Smallest: C0 = (28, 49+20i), F = (9, 17+6i) at doubled centroid (-3, 3), partner the
  unit piece (1, 1) in placement (parent 2, rotation 2), x = (0, 1). The true statement is positional: the
  configurations exist, but only at junctions/centres, never at the K2 and web points DIAG visits.
- **Route (ii), local fallback.**
  - Its first half holds: P is L*-related to F's sub-block next to P's square at all 58,464 actual configurations
    [cert].
  - Its second half fails: no actual piece of P's L*-class owns the fourth square or F's square opposite P's
    (0 / 58,464). So {P, sub-block} never closes into a chain covering N̄(x).
  - In fact no covering chain exists at any corner configuration: Lap g(x) = 0 there (sec. 5), and a chain would
    force Lap g(x) = 1 (LAP Lemma 2). An earlier version of this file reported "no chain at 30,632, some chain at
    27,832". That count was a script error: the piece Q_4^- = S_4^+ is listed once under each of T_1^±, and the test
    paired it with itself. Corrected in `cmp_cc.py`.
  - So route (ii) cannot make (DF) unnecessary.

## 4. Relation to L27's (N0)

- Every actual corner configuration is a **same-sign** Ford seam end (58,464 / 58,464). (N0) (L27 CH.md sec. 3)
  says Ford levels split at x on CH's towers are always **opposite-sign**. So both are statements of the form "the
  relevant x is never a same-sign Ford seam end of a certain kind".
- The obvious common lemma is false. **(SSJ)** "every same-sign seam end of an actual Ford piece on its boundary is an
  interior junction or centre of some piece" fails: `cmp_ssj.py 150` (log `cmp_ssj_150.log`) finds same-sign seam
  ends at 1,808 web points and 320 K2 points. Smallest: C0 = (28, 49+20i), F = (9, 17+6i), x = (-3, 2) on ∂T0. This
  is the family of sec. 4.2 of COMPARE.md, where FD-SG gives -1.
- So same-sign Ford seam ends DO occur at web and K2 points. What never occurs there is such a seam end **together
  with an S-adjacent partner in a corner placement** (DF), or **on the tower that CH's chain telescopes along** (N0).
  The extra hypothesis differs between the two, and I found no single lemma that gives both.
- The shared ingredient is the orientation of the S-partner (or of the chain arriving from the parents) relative to
  the same-sign sides of F. L27's seam-side orientation analysis is the right place for that.

## 5. The corner configurations carry Lap g = 0; (CC') is equivalent to an exact junction count

**Proposition CJ-Lap [proved, given FD-SG (L24 LAP 8.5, proved), LAP Lemma 0, (LE) and (SS) below].** At every corner
configuration (F, P, x), Lap g(x) = 0, for g = g_{C0}.

**(SS) [cert c <= 300 directly (`cmp_cc.py`: 1,275,456 / 1,275,456 same label sign); also indirectly (`cmp_cj.py`: the FD-SG term is 1 at all 1,275,456, which FD-SG gives only at same-sign ends); L24 assigned to prove it] (R14 sec. 12 FIX).**
Every corner configuration is a SAME-sign seam end of F: F's two sub-blocks at x carry the same label sign. This is
load-bearing. FD-SG's term is -1 only at same-sign ends. At an opposite-sign end ε = 0 and Lap g = 1. In L23's frame
it says the corner configurations are at E2/E4, not E1/E3.

**(LE) [proved for c > 4: (P, E') is an edge-contact 9.6 pair; R14 sec. 10 sympy identities, L via the line
(`r14_ef.py` (A)); assembly in LAP sec. 9 (L24). c = 4 is a finite cert. Also cert c <= 300: 1,275,456 / 1,275,456
(`cmp_cj.py`)].** P is L*-related to E', the sub-block of F
owning the square at x next to P's square. This is L23's relation table (REPORT 10.14) read against the ADJACENT
inside square rather than the opposite one. A symbolic proof is of the same kind as the 8 pairs L23 offered.

*Proof.*
1. F owns two adjacent squares at x, all on one side of x. So exactly one neighbour y of x is not in T(F): the one
   between P's square and the fourth square. y is a vertex of P's square, so y ∈ T(P) and g(y) = G_P(y).
2. x ∈ ∂F. LAP Lemma 1 with W(C_F) gives Lap g(x) = 1 + (g - G_F)(y) = 1 - (G_F - G_P)(y).
3. Split (G_F - G_P)(y) = (G_F - G_E')(y) + (G_E' - G_P)(y).
   - E' and P are L* (LE) and share the vertex x, so G_E' = G_P by Lemma 0. The second term is 0.
   - E' is a subtile of F owning one of F's two squares at the seam end x, which is same-sign by (SS), and
     y ∈ N(x) \ T(F). FD-SG
     (same-sign Ford seam end) gives G_E'(y) - G_F(y) = -1, so the first term is 1.
4. So Lap g(x) = 1 - 1 = 0. ∎

[cert] `cmp_cj.py 150` and `cmp_cj.py 300` (logs `cmp_cj_150.log`, `cmp_cj_300.log`): at all 58,464 (c <= 150) and all
1,275,456 (c <= 300) configurations, delta = (G_F - G_P)(y) = 1 and
Lap g(x) = 0. The split is (1 by FD-SG) + (0 by Lemma 0), and LAP Lemma 1's identity holds.

**Theorem DF-N [proved].** Given the inputs of K2 and (M) other than (DF), JC (for LAP 8.8), CJ-Lap and (SS): (CC') holds ⟺ the
junction count is exact,

    (N1) N_{A→P}(x, y) = 1 at every junction and at the c4 = 0 centre,

with A, y and JC's piece P as in LAP 8.8. By LAP 8.7, N <= 1, so (N1) is N >= 1.

*Proof.* Count over one period of Λ_{C0}. Call a K2 point or web point **bad** if some actual corner configuration
sits at it, and **good** otherwise.
1. **Good points: Lap g = 1 = P.** By R0, DIAG at a good point meets no corner configuration. Its Ford S-steps then
   succeed. L25 CHAINS.md sec. 2.3 / `lemma96.py`, "RESULT 9.6D Ford": the 9.6D S-step fails only at the 4 Ford
   corner configurations per Ford circle. So K2's and (M)'s proofs produce a chain.
2. **Bad points: Lap g = 0 = P - 1**, by CJ-Lap.
3. **Points interior to a subtile:** Lap g = P (restriction + IH).
4. **Junctions and the c4 = 0 centre:** Lap g(x) = 1 - dev(A) = 1 - N_{A→P} and P(x) = 0 (LAP 8.8 telescoping:
   dev(A) = N_{A→P}). So Lap g - P = 1 - N ∈ {0, 1}.
5. **There are no other points** (NK4).
6. Σ_period Lap g = 1 (Lemma 10.1, (1.3)) and Σ_period P = 1 (Mass Lemma), so
   0 = Σ_U (1 - N) - #bad (per period).
   Both terms are >= 0. So #bad = 0 ⟺ N = 1 at every point of U. And #bad = 0 is (CC') (mod Λ). ∎

**Consequences.**
- **(DF) ⟸ (CC') ⟺ (N1).** The positional statement about Ford corner configurations at web/K2 points is equivalent
  to the exactness of L24's junction count: every junction's A-tower passes exactly one same-sign Ford split.
- (N1) is [cert]: L24 8.7, N = 1 at all 4,608 junction and 208 centre cases to c = 300.
- So (DF) and L24's "N = 1" data are one fact seen from two sides. A proof of either gives the other, given
  CJ-Lap ((LE) + FD-SG).
- This is the "one lemma" asked for in the (N0) cross-link, but for (N1) rather than (N0). (N0) says no same-sign
  split on CH's towers. (N1) says exactly one on JC's towers at junctions. Both are the seam-side orientation
  question for Ford pieces.

**Non-circularity.**
- CJ-Lap uses Lap only through LAP Lemma 1 at x with W(C_F) (C_F < c0), plus FD-SG and Lemma 0.
- The counting uses the period sum, the Mass Lemma, IH, NK4 and LAP 8.8's telescoping (SG at circles < c0, FD-SG).
- None of them uses K2(C0), W(C0) or (DF) as a statement.
- NIT (R14): step 1 runs K2's and (M)'s PROOFS at C0, pointwise at the good points. So "never uses K2(C0)" holds for
  their conclusions only. The proofs are run, the conclusions are not assumed.

### 5.1 L21's (SO) refinement: tested

L21 proposes (SO): at a same-sign Ford seam end x of an actual Ford piece F, the outside squares are owned by actual
S-partner subtiles of F ⟺ x is a junction or centre of some **generic** piece X whose two-square subtile's tower
splits at F. (EF) is ⟸, and (CJ) would be ⟹.

[cert] `cmp_cc.py 150`, (SO) line. The "generic X" form of (CJ) **fails** at 22,848 of the 58,464 configurations.
- At every failure, x is a k = 3 junction of a **Ford** piece X, and F lies on the tower of X's subtile owning
  exactly F's two squares at x.
- Allowing X generic **or Ford** covers all 58,464 (35,616 generic + 22,848 Ford).
- So (CJ)'s direction needs Ford X, while L21 finds (EF)'s direction fails at FD X. The iff (SO) does not hold as
  stated.
- The common statement would be: ⟹ with X generic or Ford (cert); ⟸ with X generic only (L21).
- Diamond X never occurs in (CJ)'s direction.

## 6. Status and what a proof of (CJ) needs

- **(DF) is reduced to (CC') [proved].** (CC') is the static statement that at K2 and web points of T0 no actual Ford
  piece has an actual S-adjacent partner in a corner placement. [cert c <= 150]
- **(CJ) is the natural general form [cert c <= 150; open].** A proof would show: if a Ford piece F's same-sign seam
  end x on ∂F has an actual S-partner in a corner placement, then the pieces owning the four squares at x come from
  three different subtiles of their lowest common ancestor Q (or x is Q's centre).
  - Data (lca analysis in `cmp_cc.py`, c <= 150): the lowest common ancestor of F and P has x as a k = 3 junction
    in 27,664 cases, often with F or P a subtile of it, and as its centre (k = 2) in 1,792.
  - The remaining cases have k_Q(x) <= 1 at the lca because of the T_1^± overlap (F and P in different overlapping
    subtiles), with x a junction or centre one level down.
  - Not proved. It is a statement about the explicit Ford block layout (L21 P1 sec. 3.2) together with where an
    S-partner of a parent circle can sit next to it inside a larger tile.

Scripts: `cmp_df.py`, `cmp_cc.py`, `cmp_ssj.py` (all need `lines/L25` and `lines/L23` next to `lines/L26`; run from
the merged branch). Lemma 9.6 is used nowhere at Ford pieces. DIAG itself is L25's, unchanged.
