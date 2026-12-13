# Referee 14: Annals Lemma 8.1 (string concatenation), repaired by L27 STRINGS.md + L23 REPORT 10.6-10.7

Objects:
- `lines/L27/STRINGS.md`, the planar half;
- `lines/L23/REPORT.md` sec. 10.6 step 2 and sec. 10.7 (M10), the Apollonian half;
- `lines/L23/USES.md` row 15.

All at `origin/claude/sleepy-newton-ik980m` 0141a77.

Addendum (sec. 8, at fdf7d54): L23 REPORT 10.8 (M11, c_i = 1) and 10.9 (M12, the l.stringpair step). L23 found the
c_i = 1 defect independently and gives the same fix as my R14-1. 10.9 settles R14-6. Sec. 6 is updated to match.

Source: Levine-Pegden-Smart, arXiv 1309.3267 ("Annals"), current e-print, `gamma.tex`, fetched into a scratch directory
outside the repo. Only labels, line numbers of `gamma.tex` and short phrases are quoted here.

Labels:
- **[proved]**: every step checked by hand here;
- **[cert]**: machine-checked, with script and log;
- **[cited]**: an Annals statement, checked against the LaTeX but not re-proved.

Numbering: one counter per section, as in USES.md. So l.boundarystring = 8.1, l.stringpair = 8.2,
l.induct-adjacency = 9.6, l.odomboundarystring = 9.7, l.otile = 9.8, l.otileR = 9.9, l.hasodom = 9.10.

Script: `analysis/referee_14/r14_strings.py`, new code that imports nothing from `lines/`. Logs: `r14_strings_600.log`
and `r14_strings_1500.log`.

## 0. Bottom line

1. **For c_i > 1 the repair is complete. Lemma 8.1's concatenation is [proved].**
   - The chain is: M10 (sector invariant) ⇒ an edge direction strictly inside the angle AMB ⇒ (Pick wedge) (CROSS)
     ⇒ L27 (F) puts T_i^- on the string ⇒ L27 (S81c) gives the concatenation.
   - Three one-line gaps need writing down (FIX R14-2, R14-3, R14-4 below). None is substantive.
   - Inputs: Thm 7.4 (the touching graph is the lattice graph, USES row 10), Lemma 5.1 and the forest structure of
     sec. 5.
2. **NEW: Annals Lemma 8.1 is false as stated at c_i = 1, and the c_i = 1 case is used. It is not finitely many
   configurations.**
   - Lemma 8.1 assumes c_i > 0, and Lemma 9.7 is stated "for each i with c_i > 0". For c_i = 1 the C_i tiling is the
     tiling by unit squares.
   - Annals' "touch" (sec. 7: the boundaries meet in a simple path with at least two vertices) makes its touching
     graph the 4-neighbour square grid. The lattice vector 1+i is only a corner contact.
   - In that graph no string from R_i^- to R_i^+ exists, in any of the 1,432 instances with c_i = 1 to c = 1500 [cert].
     1,184 of these are general circles, neither Ford nor diamond.
   - The case is reached: Annals' own 9.6 reduction produces touching left-lattice pairs along a curvature-1 parent in
     general circles (3,088 to c = 1500 [cert]). The smallest is C_i = (28, 7+36i) inside C_0 = (57, 17+72i).
   - **Fix (R14-1):** read "touch" in the string definition as lattice adjacency, i.e. edges ±v(P, C) for the parents
     P of C. For c > 1 this is literally Annals' touching (Thm 7.4). For c = 1 it adds the diagonal ±(1+i).
   - Under this reading, Lemma 8.1 at c_i = 1 is [proved] by the same chain, with BASE taken at the semi-proper
     quadruple. It is [cert] on all 1,432 instances, and so is the downstream geometry that 9.8 uses.
   - Two small items remained outside 8.1 proper (sec. 4). L23 10.9 has since closed one (R14-6); R14-5 is still open (sec. 6, sec. 8).
3. L27 STRINGS.md: **every item PASSES**. Its only limitation is scope: it is a theorem about the triangular graph G,
   and it transfers to an Annals tiling only where the touching graph is G.

## 1. STRINGS.md (L27), line by line

| Item | Verdict | Notes |
|---|---|---|
| Sec. 1 definitions | PASS | The string definition matches Annals l.1705-1714. "Strictly right" is Annals' "outside the closed half-plane"; Im((P-A)/(B-A)) >= 0 is D(P) >= 0. "Simple" is necessary: (A, P_1, A, P_1, ..., B) is a non-simple string, since A itself is admissible (D(A) = 0, A - e2 strictly right). So Annals' "unique" (l.1714) is true only for simple strings. |
| Lemma R | PASS | I re-did the 6-cycle, det = 1, R^3 = -I and the cone images C_1, ..., C_5, and the case split for the partition. |
| Transport | PASS | |
| Lemma O | PASS | The heights and m = p are checked. A, B are in Omega. |
| Lemma C | PASS | The interval has length (p-1)/p and contains ceil(qk/p). |
| Lemma P | PASS | (1) by the ceiling step. (2): \|cross(d,e)\| <= p - 1 kills ±e2; the rest move x by ±1. |
| Lemma Z | PASS | Both cases (first back-step at i >= 1, or at i = 0) are checked. |
| (U) | PASS | Existence and uniqueness of simple strings, all A != B. |
| Closed form | PASS | For q = 0 both maximisers e2, e3 give x on Omega. Transport preserves cross(P - A, e*). |
| (F) | PASS | Both inclusions are checked, including k = tp - s e_x with e_x in {-1, 0, 1}. |
| (S81c) | PASS | The basis (d, M); Step 1 (alpha_j <= 0, alpha(N_j) >= 1); Step 2 (D'' = alpha + beta - 1; s_j >= 1, s' <= 0). Every inequality is re-derived. |
| Exact criterion | PASS | q >= 1 forces e* = e2 unique; D(M) = 1 <= p - 1 puts M in Omega. |
| ADJ | PASS | The nits on L23's ADJ remark are correct (e.g. d = e1, M = (5,1)). |
| Counterexample A = (0,0), B = (-1,1), M = (0,-1) | PASS | Heights, e* = -e3, window coordinates, string(M, B) = (M, (-1,-1), (-1,0), B), and D(-1,-1) = 2 > m - 1. Reproduced by my DFS (self-test in the log). I did not re-check the claim "only failure with coordinates in {-1,0,1}". |
| Sec. 8 reduction to G | **FIX (R14-1, scope)** | Correct for c > 1 via Thm 7.4. For c = 1 the touching graph is the square grid, not G (sec. 4). L23 REPORT 9.8 makes the same reduction with the same gap. |

My own check reproduces the planar content independently. It uses the touching sets taken from the tiles, not from G,
and brute DFS, not the closed form (sec. 5).

## 2. REPORT 10.6 step 2 and 10.7 (M10)

Sign conventions, checked against the LaTeX:
- Def. 7.1 (e.tdecompconst, l.1354): cent(T_i^±) - cent(T_0) = ±(v_kj - i v_kj)/2.
- Boundary string (l.1717): cent(R_i^±) = cent(T_0) + (v_i0 ± v_0i)/2.
- e.lattice.flip: v_0i = i v_i0.
- e.lattice.induct, rotated: v_i0 = v_ik - i v_ji.

By hand, with v_kj = -v_ik - v_ji:
- cent(T_i^-) - cent(R_i^-) = -(1-i)(v_kj + v_i0)/2 = (1-i)(1+i) v_ji / 2 = **+v_ji**. Annals prints -v_ji
  (e.rioffset, l.1740, and e.string-tiles, l.1949). This confirms L23 9.4's typo.
- cent(R_i^+) - cent(T_i^-) = ((1+i) v_i0 + (1-i) v_kj)/2 = **i v_ik**. Annals' v_ki means this vector, which is ±v_ki
  depending on which of C_i, C_k is the parent.

L23's `alpha_beta` and its `enumerate_quads` successor rule (b21 - i b32, b32, b13 + i b32) match e.latticeinductdefin.
My script derives all of this independently. Both offsets hold on all 11,174 instances [cert].

| Item | Verdict | Notes |
|---|---|---|
| 10.6 step 2 (Pick wedge) | PASS | Let N = M + u with u strictly inside the angle AMB. The ray meets the open segment AB at M + s u. If s >= 1, N lies in the closed triangle and is not a vertex (u is not along MA or MB), which a unimodular lattice triangle forbids. So s < 1: N is strictly right and MN crosses the open segment AB. The "conversely" half is not needed. |
| ALPHA | PASS | alpha = A - M = -v_ji and beta = B - M = i v_ik give (-v21, i v13), (-v32, i v21), (-v13, i v32). Nit: v_ji is a C_i-lattice vector by e.lattice/l.biglatticevectors, but it is a parent vector of C_i only when C_j is a parent of C_i. |
| MOVE, algebra | PASS | Hand check, slot 1. Replacing C2 gives new vectors (v32 - i v13, v13, v21 + i v13), C_1 in slot 3, (alpha', beta') = (alpha - beta, beta). Replacing C3 gives (v13 - i v21, v21, v32 + i v21), C_1 in slot 2, (alpha, beta - alpha). In (a, b) = (alpha, -beta) these are the mediants (a+b, b) and (a, a+b). |
| MOVE, forest path | PASS | Proof: q is the successor of q' = (Y; X1, X2, X3), so q's parents are Y, X2, X3. If Y != C_i, then C_i is in {X2, X3}, so C_i is a parent of Y and q' keeps C_i. c_Y < c_q and C_i stays a parent, so the up-chain ends at Q_i. For c_i = 1 the chain can pass through the semi-proper quadruple of the big circle below C_i, which is the child of Q_i that replaces the upper big circle. The step is the same successor formula. Uses only Annals' "each node has exactly one parent" [cited, sec. 5]. |
| BASE | PASS | For k = 0: new v21 = u21 - i u32 and new v13 = u13 + i u32, so a = -e_1 and b = e_2. -e_{k+1} = e_k + e_{k+2} with e_k, e_{k+2} a basis of Lambda_{C_i}. The six directions in cyclic order are p, p+r, r, -p, -p-r, -r (p = e_k, r = e_{k+2}), so (p+r, r) are consecutive. Holds verbatim for the semi-proper Q_i of a big circle: e = (-1-i, 1, i). |
| Invariant | PASS | Closed cones are closed under +. det(a+b, b) = det(a, a+b) = det(a, b) = det(e_k, e_{k+2}) != 0. **FIX (R14-2):** "recovers step 1 without Lemma 5.1(e)" holds only for \|det\|. The sign (M strictly left of AB) is cross(B-A, M-A) = -det(a, b) = det(e_{k+2}, e_k) = det(e_1, e_2) of Q_i, all three cyclic determinants being equal. Its positivity is e.lattice.determinant for Q_i, and for the semi-proper Q_i it is det(-1-i, 1) = 1. [cert]: cross(B-A, M-A) = c_i (doubled: 4 c_i) on all 11,174 instances. |
| CONE | PASS | Checked by hand: X a - Y b with X = (m1+m2)/D and Y = (l1+l2)/D has p-coefficient 1 and r-coefficient -1. Positivity needs a, b != 0, which det != 0 gives. Nit: for BASE's sector cone(-e_{k+1}, e_{k+2}), p - r = e_k. L23's worked line uses a different labelling (cone(e_k, -e_{k+1})). Either way p - r is an edge direction. |
| Conclusion | **PASS WITH FIX (R14-3, R14-4)** | (CROSS) follows. 10.7 stops at (CROSS) and should spell out the rest: (CROSS) ⇒ M in F (L27 (F), with D(M) > 0 by R14-2) ⇒ M an interior point of string(A, B) ⇒ (S81c), with cross = det Lambda, i.e. 1 in normal form ⇒ concatenation. **R14-4:** (S81c) needs A, B non-adjacent. This follows from (CROSS): if B - A were an edge, normal form gives A = 0, B = e1, M at height 1, and no edge from M reaches height < 0. That is ADJ's mechanism. [cert] 0 adjacent instances. |

Rank table of 10.6 step 3: a corollary, as L23 says. Not used.

## 3. The interface: every invocation of Lemma 8.1 in the LaTeX

| # | Where (`gamma.tex`) | What is used | Covered by the repaired statement? |
|---|---|---|---|
| 1 | l.1746, remark after 8.1 | e.rioffset ⇒ T_i^-, R_i^+ in the tiling R_i^- + Lambda_{C_i} (with l.biglatticevectors) | Yes. Offsets [proved] (sign corrected). The sign is irrelevant for lattice membership. |
| 2 | l.1748, remark ("strengthen 8.1 ... the interior tiles of a boundary string for T_0 lie in T_0"), deferred to 9.7 | the decomposition of the halves into boundary strings of subtiles; interior string tiles in T_0 | Yes, given 8.1. L23 9.4 [proved] the decomposition (DEC) and "string tiles are proper ancestors". [cert] here: interior squares of rrr lie in T_0, and of sss in T_0 + v_i0, on all 11,174 instances. |
| 3 | l.1947, proof of 9.7 (e.string-tiles) | offsets. For i = 1 also "R_1^-, T_1^-, R_1^+ consecutively touching ... they form a string" | Yes. Offsets ±v_ji, i v_ik: both are edges at i = 1, and the sign typo doesn't change that. "They form a string" is (CROSS) at rank 1 + (F), or L23's rhombus. e.string-slopes must be read with the same corrected sign (L23 9.4: slopes match). |
| 4 | l.1972, proof of 9.7, case i = 3 ("by 8.1, the C_3-string for T_0 is the concatenation of sss and sss'"); case i = 2 "similar" | the concatenation at T_i^- | Yes, exactly: string(R^-, R^+) = string(R^-, T^-) + string(T^-, R^+), as simple strings. For i = 2 one half is a 2-tile string, (U) with adjacent endpoints. Holds for c_i > 1, and for c_i = 1 under R14-1. |
| (indirect) | l.1999-2001, proof of 9.8 | 9.7 (respects the strings; interiors in T_0, T_0^i), and 8.2 + "T_0 ∩ T_0^i equals the intersection of the interiors" (L23's S1) | 8.1 part: covered. S1 is not 8.1: [cited] (Annals' argument via 8.2, read as correct in outline by L23 3.3) and [cert] here, 11,174/11,174. |
| (indirect) | 9.9 (l.otileR), 9.10 (l.hasodom, l.2029-2066) | 9.8 via 9.6 | Via 9.8. |

Not invoked: sec. 10 and `app.tex` contain no use of strings. Lemma 10.2's (M) uses 9.8's Moreover clause, not 8.1.

Aside, not in scope: in the proof of 9.6 (l.1900) the display "R_i^3 = T_i^- - v_{0j}" contradicts e.leftdecomp
(l.1423, "+v_{02}" for i = 1) and the centroid table in the same proof ("+v_{0j}"). It is a typo; my 9.6 trace uses
e.leftdecomp.

## 4. The c_i <= 1 scope gap (item 4)

- **c_i = 0 (lines).** Lemma 8.1 and 9.7 assume c_i > 0, and 9.8 dismisses c_i = 0 ("C_0 is a Ford circle ... easy
  from sec. 4"). Not used here. That dismissal belongs to the FD base (USES row 16), not to row 15. There are 898
  such slots to 1500.
- **c_i = 1 (big circles (1, 1+2z)). Used, infinitely often, and Annals' statement fails there.**
  - *Used.* 8.1 assumes c_i > 0, 9.7 is stated for every i with c_i > 0, and 9.8 removes only c_i = 0.
    - In l.hasodom's general case (c_1 >= c_2 > 1) the oldest parent may have c_3 = 1. For example C_0 = 33 has
      parents of curvatures 12, 4 and 1.
    - 9.6's reduction (the touching pairs (T_s^±, R_s^t) of e.leftdecomp) produces left-lattice pairs of C_s-tiles
      along a curvature-1 parent of C_s, for general C_s. There are 3,088 to c = 1500 [cert], the first being
      C_s = (28, 7+36i) in C_0 = (57, 17+72i). Each such pair needs 9.8 at a c_i = 1 slot, hence 9.7, hence 8.1.
  - *Not finitely many.* Every circle tangent to a big circle gives one. To c = 1500 there are 1,432 instances:
    1,184 general, 148 Ford and 100 diamond.
  - *Annals' statement fails.*
    - For c = 1 the tile is one square s_x and the tiling is Z^2 by squares, a "regular tiling" in Annals' sense
      (l.267). Two squares "touch" iff they share an edge, since a corner is a 1-vertex path. Thm 7.4 itself says
      "except when C has radius 1" (4 neighbours, not 6).
    - The lattice graph of a big circle has parent vectors e = (-1-i, 1, i), so ±(1+i) is a lattice edge but not a
      touching.
    - In the square grid, every strip point of a non-axis-parallel direction d has its column neighbour at a diagonal
      step. So no 4-connected string exists unless d is axis-parallel or diagonal, and the diagonal case also fails.
    - [cert]: in all 1,432 instances there is no string R_i^- → R_i^+ under literal touching (`c_i=1[*]/LIT: NO string
      AB`). The first is C_0 = (4, 1+4i), slot 1, |v_0i|^2 = 5. So Lemma 8.1, and the conclusion "respects the C_i
      boundary string" of 9.7, are vacuous or false there.
- **Fix R14-1 (definitional).** In the string definition (l.1705-1714), replace "T^i touches T^{i+1}" and "T^i
  touches some S^i" by lattice adjacency in the tiling T_C + Lambda_C: tiles differing by ±v(P, C) for P a parent of
  C (semi-proper parents for c = 1).
  - For c > 1 this is a theorem-level identity (Thm 7.4 / T3; [cert] here: the geometric touching set equals ±v(P, C)
    for all 4,025 circles with c > 1 to 1500). So nothing changes there.
  - For c = 1 it adds the corner contacts along ±(1+i).
  - Under R14-1:
    - L27 applies, since the lattice graph is G after an orientation-preserving map.
    - M10 applies with BASE at the semi-proper Q_i (sec. 2: BASE, MOVE path, sign det = 1 all checked).
    - So **Lemma 8.1 at c_i = 1 is [proved]**, and [cert] concatenation on 1,432/1,432.
    - The downstream geometry 9.8 uses also holds at c_i = 1 [cert, 1,432/1,432]: M10's sector invariant, the interiors
      of rrr in T_0 and of sss in T_0 + v_i0, and seam = meet of the interiors (S1).
- **Remaining at c_i = 1 (outside 8.1 proper, needed by 9.7/9.8 "as used"):**
  - (R14-5) "left-lattice adjacent" (l.1855) is defined only for a circle with a proper quadruple. It must be extended
    to c = 1 odometers via the semi-proper data (v, a of the base, sec. 5). For unit tiles meeting only at a corner,
    compatibility is trivial (one common vertex).
  - (R14-6) Lemma 8.2 at c_0 = 1 ("easy to verify directly", l.1767) is unwritten. Under R14-1 the c = 1 lattice graph
    is a triangulation, so the c > 1 face argument applies verbatim. S1 at c_i = 1 is [cert] only.

## 5. Independent machine check (item 5)

`r14_strings.py K` imports nothing from `lines/`. Exact integer arithmetic, positions doubled.
- **Quadruples:** Annals' base (v32, v21, v13) = (0, 1, -1), the successor rule e.latticeinductdefin and parent
  rotations. These are the descendants of the z = 0 base; v-data are independent of z. 4,024 circles with c <= 1500,
  each generated once.
- **Tiles:** built literally from Def. 7.1: each prototile is the union of six shifted parent tiles, with a parity check
  that every shift is integral, area = c, and the centroid check. 0 defects.
- **Touching:** read off the tile geometry, i.e. edge-sharing squares of T and T + lambda, with lambda found by
  residue classes mod Lambda_C. Each tile is also checked to be a complete residue system, which is the tiling
  property. The results:
  - for every c > 1 circle the touching set is exactly ±v(P, C) (4,025/4,025);
  - for c = 1 it is {±1, ±i}.
- **Strings:** brute DFS over all simple paths whose interior points satisfy Annals' definition (D >= 0, a touching
  neighbour with D < 0), in a window of 3 max|n| + 2|d| beyond both ends. No closed form or L27 lemma is used.
  Up to 3 strings are recorded, to detect non-uniqueness. 0 search overflows.

Counts, to c = 1500 (`r14_strings_1500.log`, 36 s; the 600 run is in `r14_strings_600.log`):

| Class | Instances | Unique string A→B, A→M, M→B | T_i^- on string(A,B) | Concatenation | Max length |
|---|---|---|---|---|---|
| c_i > 1 (geometric touching) | 9,742 | all | 9,742 | **9,742** | 21 |
| c_i = 1, lattice reading (R14-1) | 1,432 (1,184 general, 148 Ford, 100 diamond) | all | 1,432 | **1,432** | 54 |
| c_i = 1, literal touching | 1,432 | **no string A→B in any**; A→M and M→B also missing in 1,358 | n/a | n/a | n/a |
| c_i = 0 | 898 slots | not applicable (8.1 assumes c_i > 0) | | | |

Further checks, all on 11,174/11,174 instances:
- offsets +v_ji and i v_ik;
- cross(B-A, M-A) = c_i;
- M10 invariant UNI;
- int(rrr) in T_0;
- int(sss) in T_0 + v_i0;
- seam T_0 ∩ (T_0 + v_i0) = meet of the vertex sets of the two interiors.

Self-test: the counterexample A=(0,0), B=(-1,1), M=(0,-1) is reproduced. RESULT PASS.

The 9,742 count equals L23's `annals_s81_inst.py` and `annals_crit3.py` count. 1,432 + 898 = 2,330, twice which is
L23's 4,660 "skip_ci<=1" directions.

## 6. Status of USES row 15 as I see it (updated after the addendum, sec. 8)

The package is L27 STRINGS.md together with L23 REPORT 10.6 step 2 and 10.7-10.9.

**Proved:**
- Lemma 8.1 offsets (sign typo, L23 9.4; re-derived here).
- Lemma 8.1 concatenation for every c_i > 1, by L27 (U), (F), (S81c) and M10 with the Pick wedge, once R14-2 to
  R14-4 are written in. Inputs:
  - Thm 7.4 (row 10: the touching graph of T_C + Lambda_C has exactly the neighbours ±v(P, C));
  - Lemma 5.1 (e.lattice, Annals' proof);
  - the forest structure of semi-proper quadruples (Annals sec. 5).
  Annals' Pick argument is no longer used anywhere.
- Lemma 8.1 at c_i = 1, under the corrected definition: G1 strings (= R14-1, L23 10.8).
- The 9.8 step "T_0 ∩ T_0^i equals the intersection of the interiors" (S1):
  - at c_i = 1: L23 10.9, PASS with FIX R14-7;
  - at c_i > 1: the same argument with two substitutions (sec. 8.2).
- From L23: 9.6 (symbolic), 9.7 all i given 8.1, DEC and "string tiles are proper ancestors" given 8.1, the 9.10 gaps.

**Cert only:**
- The facts behind R14-7 (P is an induced simple path), [cert] in L23's SP check. My S1 check (seam = meet of the
  interiors) holds on all 11,174 instances to 1500.
- The existence conclusion itself: [cert] 1500 (annals_odo E96, L101).

**Cited:**
- Thm 7.4 / Lemma 6.1 / Lemma 7.3 T4 (row 10, proof correct with fixable gaps). This includes "the seam is a simple
  path between the two triple points".
- Lemma 5.1;
- forest uniqueness;
- the FD dismissals (c_i = 0 in 9.8; Ford and diamond circles in 9.10, row 16).

**Open (definitional, small): R14-5.** "Left-lattice adjacent" (l.1855) is defined only for circles with a proper
quadruple. 9.8's slope argument at c_i = 1 needs it for unit-circle odometers, i.e. the semi-proper base data
v = (1, i, -1-i) and the corresponding a-vectors. Neither 10.8 nor 10.9 writes this.

**Verdict:** as a package, row 15 is **OK WITH FIXES** for every circle. The fixes are R14-2, R14-3, R14-4, R14-5 and
R14-7, all write-ups of a sentence or a definition. No mathematical step remains open. The c_i = 1 case is a genuine
Annals defect (8.1 and 9.7 are false as written there, and the case is used), now repaired by G1 strings.

Suggested row 15 text: "OK with fixes. 8.1: [proved] for c_i > 1 (L27 + M10) and for c_i = 1 with G1 strings
(REPORT 10.8); the l.stringpair/S1 step [proved] (10.9; c_i > 1 by the same argument); pending write-ups R14-2/3/4/5/7;
[cert] 1500 (R14: 11,174 instances)".

## 7. Proposed fixes, collected (for the owners; I edit no line files)

- **R14-1 (L23/L27, Annals sec. 8).** Define strings by lattice adjacency (±v(P, C)), not "touch". State in L27 sec. 8
  and L23 9.8/10.3 that the reduction to G holds for c > 1 by Thm 7.4, and for c = 1 only under this reading.
- **R14-2 (L23 10.7).** The sign of cross(B-A, M-A) is det(e_1, e_2)(Q_i) > 0, by e.lattice.determinant (or = 1 for
  the semi-proper Q_i). Change "without Lemma 5.1(e)" to "|det| without 5.1(e)".
- **R14-3 (L23 10.7).** Add the closing chain: (CROSS) ⇒ L27 (F) ⇒ M interior point ⇒ L27 (S81c), with det = 1 in
  normal form ⇒ Lemma 8.1.
- **R14-4 (L23 10.7).** Non-adjacency of R_i^± follows from (CROSS) (sec. 2). It upgrades `annals_s81.py`'s [cert] to
  [proved].
- **R14-5 (L23, sec. 9).** Extend "left-lattice adjacent" to c = 1 tile odometers, using semi-proper data.
- **R14-6 (L23, 8.2).** Write the c = 1 case of 8.2 under R14-1. **Done by L23 10.9** (sec. 8.2).
- **R14-7 (L23 10.9 step 5).** State and justify that P = foot(T_0) ∩ foot(T_0^i) is an *induced* path: no grid
  edge joins two non-consecutive P-vertices. A walk between the endpoints covers V(P) only then. Thm 7.4 gives "simple
  path", not induced. It is [cert] (SP) and implied by my S1 check, but needs a sentence: a chord uv together with the
  P-arc from u to v would enclose squares. Since T_0 and T_0^i are disks with disjoint interiors, those squares are in
  neither tile while their boundary lies in the seam, which is impossible.
- **R14-8 (L23 10.8, wording).**
  - "Lemma 9.10's base case ... four unit-circle tiles" is Lemma 10.2 (l.web, l.2135), not 9.10 (l.hasodom).
  - "The child replacing (1, 1+2i) ... is not in the forest": it is in the semi-proper forest. It is just not a
    proper instance. Its descendants are covered by the second base case (by translation).
  - Say that G1 (diagonal +(1+i)), not G1' (diagonal +(1-i)), is forced. 9.8's slope argument needs every string
    step to be ±v(C_i, C_i^n), and 1-i is not a parent vector of a unit circle. G1' passing the planar cert does not
    make it a valid alternative.
- **Extend M10's scope line** from "c_i > 1" to "c_i >= 1 (semi-proper Q_i for c_i = 1)". The BASE algebra is generic.
- Nits:
  - Annals l.1900 R_i^3 sign typo (aside, sec. 3).
  - ALPHA's wording "vectors of the other two parents in the C_i lattice": lattice vectors, not necessarily parent
    vectors.
  - Annals' uniqueness claim (l.1714) needs "simple".

## 8. Addendum: L23 REPORT 10.8 (M11) and 10.9 (M12)

### 8.1 10.8: Lemma 8.1 at c_i = 1

| Claim | Verdict | Notes |
|---|---|---|
| 8.1, 9.7 and 9.8 are invoked at c_i = 1, infinitely often | PASS | This is my sec. 4, found independently. Same count (1,432 to 1500). My 9.6 trace adds that the case is reached from general circles (C_i = (28, 7+36i)). Citation slip: the "four unit tiles" base case is Lemma 10.2 (l.web, l.2135), not 9.10 (R14-8). |
| Annals' touching graph at c = 1 is the 4-grid | PASS | Checked against the LaTeX: the touch definition at the start of sec. 7 ("simple path of Z^2 with at least two vertices"); Thm 7.4 "except when C has radius 1, each tile borders exactly 6"; l.stringpair proof l.1767 "triangular ... unless c_0 = 1"; and "regular tiling" (l.267) includes the square tiling. My tiles give {±1, ±i} geometrically. |
| Hand counterexample C0 = (4, 1+4i), C_i = (1,1), A = 0, M = (0,1), B = (1,2) | PASS | By hand, h(P) = y - 2x. A's only admissible neighbour is (0,1) (h = 1, witness (1,1) with h = -1). (-1,0) has h = 2 and no 4-neighbour with h < 0. From (0,1): (0,2) has h = 2 and no witness, and (-1,1) has h = 3. B - (0,1) = 1+i is not a 4-step. cr(d, M) = 1. It is the first LIT failure of my script. |
| King-graph strings are not unique | unverified | Not needed. |
| Fix: G1 strings, edges ±1, ±i, ±(1+i) | PASS | Equals my R14-1 (±v(P, C) with e = vi0(base) = (-1-i, 1, i)), i.e. my "LAT" reading. |
| "That is all 9.8's slope argument uses" | **PASS WITH FIX** | The argument needs (a) consecutive string tiles to differ by ±v(C_i, C_i^n), and (b) the touching cross pairs (R^l, S^m) (edge-sharing, hence 4-grid ⊂ G1). G1 gives (a) exactly. It also needs "respects" (left-lattice adjacency) for unit-circle odometers, which Annals does not define (R14-5). G1' (diagonal 1-i) would break (a) (R14-8). |
| L27 + Pick wedge apply verbatim | PASS | G1 is the standard normal form E. |
| Base case C_i = (1,1), centre of the base quadruple | PASS | BASE is generic, e = (-1-i, 1, i), det(e_1, e_2) = 1 > 0 (gives the sign, R14-2). |
| Base case C_i = (1, 1+2i), slot 0 of the base quadruple: (a, b) = (-1, i) | PASS | By hand: alpha = -v21 = -1, beta = i v13 = -i, so (a, b) = (-1, i). In G1's cyclic order 1, 1+i, i, -1, -1-i, -i, the vectors i and -1 are consecutive. This equals BASE's value (-e_1, e_2) for the semi-proper child of Q_(1,1+2i) replacing its upper parent, which is my MOVE-path argument (sec. 2). Wording nit on "not in the forest" (R14-8). |
| Cert | PASS (independent) | My check: G1 strings unique, concatenation, UNI on 1,432/1,432 (`c_i=1[*]/LAT`, `9.8geom c_i=1/LAT`). I did not rerun `annals_s81_c1.py`; the orchestrator reports an identical rerun. |

### 8.2 10.9: the l.stringpair / S1 step of Lemma 9.8

| Step | Verdict | Notes |
|---|---|---|
| 1. Reflection | PASS | D_{B,A}(sigma x) = cross(A-B, A-x) = D_{A,B}(x). So sigma maps strings A→B to strings B→A, and (U) gives S = sigma(R). T_0 = 2 cent T_0 - T_0 gives sigma(T_0) = T_0 + v_i0. |
| 2. IN, hence W ⊆ P | PASS | Given 9.7's induction with G1 strings (DEC is generic, L23 9.4). [cert] here: int(rrr) ⊆ T_0 and int(sss) ⊆ T_0 + v_i0 on 11,174/11,174. |
| 3. Face walk | PASS | Checked by hand: d primitive, faces {s_x, s_{x+1}, s_{x+1+i}} and {s_x, s_{x+i}, s_{x+1+i}} share exactly the vertex x+1+i, and for each pair in a face the shared edge or corner contains rho. The ends of a crossed edge are interior tiles of R and S by (F) applied to (A, B) and to (B, A), since D_{B,A} = -D_{A,B}. |
| 4. a, b are P's endpoints | PASS | Collinear case: the four squares at a would all be in T_0 ∪ T_0^i, but R^- ∉. Perpendicular case: a pinch at a, impossible in a closed disk. a ≠ b since \|d\|^2 = c_0 + 1 >= 5. Shorter alternative: a = rho(F^0) is a common vertex of R^-, T_0 and T_0^i. If the seam is a path between the two triple points (Annals l.1999, from Lemma 7.3), then a is that endpoint by "touching triple = exactly one common boundary vertex". |
| 5. Covering | **PASS WITH FIX (R14-7)** | Needs P *induced*, which Thm 7.4 ("simple path") does not literally give. [cert]; one-sentence proof proposed in sec. 7. |

**Does 10.9 cover c_i > 1 verbatim?** No, but it does after two substitutions. Both are available in Annals.
- Step 3: rho(F^j) and rho(F^{j+1}) lie on ∂U ∩ ∂U', a simple path (touching) inside foot(U) ∩ foot(U') ⊆ W, rather
  than on one grid edge. This is exactly Annals' l.stringpair argument.
- Step 4, a ≠ b: if a = b, then R^-, R^+, U and U' would be four distinct C_i tiles at one vertex. That is excluded
  for c_i > 1 (T3 / "no vertex in 4 tiles", Annals l.1999). The pinch argument is unchanged (R^- touches T_0 and
  T_0^i: T4 / l.1999).

Steps 1, 2 and 5 are unchanged. So I agree with L23's remark. Annals' sentence "so T_0 ∩ T_0^i equals the
intersection of the interiors" (l.1999) silently uses the endpoint identification (step 4) and the induced-path
covering (step 5) for every c_i. My S1 cert covers c_i > 1 directly: 9,742/9,742 seams equal the meet of the
interiors.

### 8.3 Effect

- R14-6 is closed by 10.9.
- R14-1 is adopted by L23 as G1 strings.
- Still pending as write-ups: R14-2, R14-3, R14-4 (10.7), R14-5 (unit-odometer left-lattice adjacency), R14-7
  (induced seam) and R14-8 (wording).

## 9. Final follow-up: L23 REPORT 10.7-10.11 as written (M13, M14), at c804a41

| Item | Verdict | Notes |
|---|---|---|
| R14-2 (10.7, sign) | PASS | Matches my intent: cross(B-A, M-A) = det(e_1, e_2)(Q_i) > 0 by e.lattice.determinant, and = 1 for the semi-proper Q_i. The text now says 10.7 recovers only \|det\| without Lemma 5.1. |
| R14-3 (10.7, the chain to 8.1) | PASS | The four steps (CROSS) → M strictly left → (F) → (S81c) with cross = 1 are as intended. |
| R14-4 (10.7, non-adjacency) | PASS | [proved], the ADJ mechanism. |
| R14-8 (10.8, wording) | PASS | The l.web citation is corrected, the semi-proper forest wording fixed, and "G1 is forced" stated. One NIT remains from sec. 2: CONE's worked line still uses cone(e_k, -e_{k+1}), not BASE's cone(-e_{k+1}, e_{k+2}). Harmless. |
| R14-5 (10.11, unit-odometer left-lattice adjacency) | PASS | Definition: e in ±{-1-i, 1, i}, slope offset A_C e. `annals_unitL.py` rerun here: IDENTICAL to `annals_unitL.log`, PASS. Hand check for e = 1: on the shared edge {t+1, t+1+i}, h' - h equals (A e)·(t+1) and (A e)·(t+1+i) - y. These agree iff (A_C)_12 = Im w / 2 = y, which holds. It uses the corrected base value Im z, not Annals' printed Im(z)/2 (USES row 4/11). e = 1+i is a corner, so it is trivial. |
| R14-7 (10.11): my one-line inducedness proof | **FAIL, conceded** | L23's counterexample is correct. A width-1 column of T0 is wrapped on three sides by a U-shaped T0^i. Both are disks with disjoint interiors, and the seam is simple. The grid edge (0,0)-(1,0) is a chord, and the square it encloses with the seam arc, s_(0,0), lies in T0, not in "neither tile". My claim was false. |
| R14-7 replacement (walk only on seam edges) | PASS | Every face-walk step runs along foot(U) ∩ foot(U') with U in T0 and U' in T0^i. For c_i = 1 that is one edge (or no step, for a diagonal pair). For c_i > 1 it is the touching path ∂U ∩ ∂U'. Each such edge has a U-square on one side and a U'-square on the other, since non-overlapping tiles can't both own the same side. So it separates a T0 square from a T0^i square and is an edge of the seam path. A walk along the edges of a simple path between its endpoints covers it, so no inducedness is needed. Step 4's "P-edges" are the same separating edges, so the endpoint argument is consistent. Side remark, checked at l.1083: Annals does define footprint intersections as induced subgraphs, so Thm 7.4 gives inducedness by convention as well. |
| 10.9 extended to c_i > 1 (10.11) | PASS | These are exactly my two substitutions (sec. 8.2). My S1 cert covers it (9,742/9,742). |
| 10.10: corner-only 9.6 failures are harmless for otileR | PASS | Checked. P = T(h) ∩ T(h0) is a simple path with >= 2 vertices, so every vertex lies on a P-edge. The square on h's side of that edge lies in a subodometer, and that subodometer has edge contact containing the edge. Subodometers are restrictions of h, so two edge-contact ones covering consecutive P-edges agree with h at the shared vertex, and their offset constants agree. The constant is therefore global on P. A corner-only subodometer meets P in one already-covered vertex, and Def. 9.1 is vacuous on a point. Proviso: "the partners touch" at FD circles uses sec. 4's tiles together with T3/T4; L23 cites this and I did not re-check it. |
| 10.10: the 208 unit-unit edge pairs are the only remaining gap | PASS, with one qualification | These are the only pairs where 9.6's conclusion fails with edge contact, so they are the only ones the induction can't reach. Cross-check: my c_i = 1 [DIAM] count, 100 slots, is 50 diamonds × 2 unit parents, matching L23's 50 Diamonds. The qualification: 10.10 also lists completeness of the 9.6 pair list (Lemma 7.3 T6) for generic circles. That is a cited input of the same standing as the rest of Lemma 7.3 (USES rows 1/10: proof-read, [cert] 1500), not a new gap. It should be listed as cited, not as open. |

**Row 15, one line:** Lemma 8.1 and Lemma 9.8's string steps are now PROVED for every c_i >= 1, with all R14 fixes
written and checked. Row 15 stays BLOCKING only on L23 10.10's 208 Diamond/Ford unit-unit edge pairs ([cert] 1500;
symbolic proof in progress at L23), with Lemma 7.3 T6 as a cited input.

## 10. Lemma 9.6 at every circle: L23 REPORT 9.3, 10.10, 10.12, 10.13 (at daa76fa)

**Reruns.** From a scratch copy of `lines/L23/*.py` (plus `fig_tile4_adjacency.txt`): `annals_96sym.py`,
`annals_96fd.py 1500`, `annals_96diamond.py 1500` and `annals_96ford.py 1500` are all **IDENTICAL** to the committed
logs, and all report PASS. `annals_96ford.py` reads `annals_96sym.log` as input; I fed it my own rerun of that log.

**Independent check.** `analysis/referee_14/r14_96.py K`, log `r14_96_1500.log` (about 1 min). It imports nothing
from `lines/`.
- Tiles and contacts come from my own Def. 7.1 tiles.
- The v-data come from my own enumeration. The a-data are new code, from the corrected base (1+i, -1, -i), which I
  re-derived from e.lattice.matrix (asserted in the script).
- A_C is solved from Lemma 5.2 and checked on the third vector.
- Every 9.6 pair is classified:
  - R-part: the subodometers of the 6 right-lattice neighbours meeting T0;
  - S-part: the subodometers of h0 meeting one of the 12 S-placements;
  - each pair as REL/noREL × edge/corner.
- Compatibility of every failing unit-unit pair is computed from the explicit unit odometers (base value Im z, slope).
- Also checked: sign consistency of (v, a) across quadruples, AFF numerically, and every Ford edge-pair pattern as a
  sympy identity (below).

| Item | Verdict | Notes |
|---|---|---|
| **9.3** `annals_96sym.py` identities | **PASS** | Logic read: basis {v21, v32} and {a21, a32}, flips v(child, parent) = i v(parent, child) under C3 ∈ par(C2), C2 ∈ par(C1), v(4,1) = -(v21 + v31), and the e.leftdecomp placements. One identity checked by hand: cent R_1^0 = (v32 - i v32)/2 + v_03 = (1+i)v32/2 + v13 = i^3 (v10 + v01)/2, so s = 3 as the log says. The script has its own mutation test. Independently, all 92,280 generic pairs to 1500 satisfy the conclusion in my numeric classification. The identity v(4,1) = -(v21 + v31) needs C1's own quadruple to carry the same signs as q. That holds by construction: q is the successor of (C1; C4, C2, C3), and the successor formulas equal C1's v20 and v30 up to the flip. [cert] here: "same" in all 11,972 comparisons to 1500 (sign table in the log). |
| **10.10** classification of 9.6 pairs | **PASS (exact)** | My classifier reproduces every number. Total 117,232. Generic: R 36,912 and S 55,368, all REL. Ford corner noREL: R 3,592 and S 3,592 (including c = 4: 8 + 8). Ford c = 4 edge noREL: 8. Diamond edge noREL: 200 (4 per circle × 50). All edge failures are unit-unit pairs of the two different unit circles, and all are compatible by my explicit unit-odometer computation. Corner failures meet in exactly one vertex. Remark: L23's "L*" (any λ ∈ Λ, slope Aλ) is strictly weaker than Annals' L. It is needed beyond strict L only for 104 unit same-circle **corner** pairs along ±(1-i) (100 Diamond, 4 at c = 4). Every edge-contact REL pair satisfies Annals' own L or S. |
| **10.12** AFF | **PASS** | The induction is valid. Data(2) = formula(2), and step(formula(k)) = formula(k+1) symbolically. The chain step is always "replace P1 = D_{k-1}" with (P2, P3) = the two units fixed, which is structural (the successor puts C0 in slot 1). [cert] here: second differences of (v, a) vanish along both chains, k = 2..26. |
| 10.12 PAT | **PASS** | Relative data are linear in (v, a), and cent(T0) and the slope cancel. The 108 candidate label pairs per chain (36 R + 72 S) are enumerated without any meeting condition, so the list is k-independent and complete by construction. No T6 is needed. |
| 10.12 REL pigeonhole | **PASS, with a NIT** | The targets are ±v(P,C) with matching a (≤ 6) and the 4 S-rotations in the one admissible direction. That is at most 16 targets, each affine in k, because the parent vectors of D_k and D_{k-1} are affine by AFF. With 25 > 16 values, some target matches twice, so the affine difference vanishes. The unit L* targets (slope = A_C λ with A_C constant and λ affine) are affine equations, which hold identically from 2 values. NIT: the docstring's "(>= 2T + 1 values)" is wrong: 2T + 1 = 33 > 25. The correct (and coded) bound is T + 1. |
| 10.12 NOREL | **PASS** | 4 patterns per chain, unit-unit with constant offset and slope difference. Contact type and compatibility depend only on that relative data, so one computation covers all k. [cert] independently on all 200. |
| 10.12 SEP + SHAPE | **PASS, with a NIT** | Meeting needs two squares at L∞ ≤ 1 (doubled L1 ≤ 4), which gives the necessary condition \|Δ\|_1 ≤ 2(m1 + m2) + 4. The affine margin with stable coordinate signs beyond k = 26 is correctly tested. The 12 borderline cases (margin ≡ 4, axis offset u ≤ 1 constant) are a configuration of two facing L1-ball tips, whose local shape is k-independent, so "no meeting in range" persists. The 4 PROJ cases are all Diamond-Diamond (R-part, radii k-1 and k) with an index gap ≡ 2, which I recomputed. NIT: the PROJ branch for a unit partner places the partner at 1 but the piece at Δ instead of 1 + Δ. It is never used, but it is wrong if reached. SHAPE: sec. 4's T_k (`gamma.tex` l.771) is the odd-L1 ball, and the identification Def. 9.3 = sec. 4 is L23 9.7 [proved, symbolic in k]. I have not refereed 9.7 itself; cited. |
| 10.12/M16 reachability | **PASS** | i^3 (v + iv)/2 = (v - iv)/2, so (P2, s=3) is R_i^- and (P3, s=0) is R_i^+. 9.8's "inductive application of otileR to the sublattice adjacency of h_{R±} to h0" (l.2001) is exactly the S-part of 9.6 at those placements, when C0 is a Diamond and C_i a unit. Remark (optional route): at Ford/Diamond C0, 9.8 also follows directly from sec. 4. h0 and h0' are both restrictions of the periodic global g_C (g(x + v_i0) = g(x) + a_i0·x + const), hence compatible. This uses the sec. 4 = Def. 9.3 identification. |
| **10.13** 4 layout signatures | **PASS** | Line in slot 2 or 3, second parent Ford or unit. My data agree: at every Ford circle with 4 < c ≤ 1500 the edge-pair pattern set is the same 18 per line slot (8 R + 10 S), each present at all 448 circles of that slot. |
| 10.13 reduction to 96sym | **PASS** | With the line in slot 3: C1 youngest, C2 ∈ par(C1) (Farey parent), C3 = line ∈ par(C2). Lemma 5.1(a)-(c) hold with a line, since they are definitional (Annals: "the inductive construction gives (a)-(c) immediately"). The sign consistency needed for v(4,1) holds by construction (see the 9.3 row). |
| 10.13 slot-2 mirror | **PASS WITH FIX (upgrade available)** | L23's mirror is verified numerically pair by pair on 448 circles. The all-c justification ("sec. 5 conjugation") is heuristic: conjugation reverses "clockwise", so the image quadruple is not proper. **This step is not needed.** I checked every Ford edge-pair pattern of **both** slots as a sympy identity in its *own* parent normalisation. For slot 2 that is L ∈ par(C1), L ∈ par(C3), C3 ∈ par(C1), with flips accordingly and v(4,1) = -(v(L,1) + v(3,1)). All **36/36** patterns (18 per slot) are identities. Mutation: flipping the subodometer sign or shifting its slot makes 0/36 identities. Suggested fix: replace the mirror argument in 10.13 by this direct check, or add a 96sym variant for the slot-2 normalisation. |
| 10.13 COMP (= T6 for Ford) | **PASS as cited** | It is [cert] to 1500 in `annals_96ford.py`. My classifier finds the same uniform pair list at every Ford circle (all candidates enumerated geometrically). For all c it rests on Lemma 7.3 T6's Ford case (sec. 4 tiles), cited like generic T6. |

**Verdict on Lemma 9.6 as otileR uses it:** **PASS for every circle**, modulo two cited inputs:
1. the T6 pair-list completeness for generic and Ford circles (Lemma 7.3, proof-read + [cert] 1500);
2. the Diamond SHAPE / sec. 4 = Def. 9.3 identification (L23 9.7, [proved], not refereed by me).

Everything else is proved: the generic and Ford identities (96sym, plus my two-normalisation sympy check), the
Diamond family for all k (AFF/PAT/REL/NOREL/SEP), the c = 4 cases (finite), and the corner harmlessness (10.10).

**Row 15, one line:** **OK.** Existence of the integer tile odometers (8.1, 9.6-9.10) is proved for every circle.
It rests on cited inputs only: Lemma 7.3 (T6 layout incl. Ford) / Thm 7.4 / Lemma 6.1, Lemma 5.1, forest structure,
and the L23 9.7 diamond identification. It is [cert] to 1500 throughout, and no open mathematical step remains.
Pending is the editorial fix to 10.13 (cite the direct slot-2 symbolic check), plus the NITs above.

## 11. L24 LAP sec. 8.5: SG one-owner clause at Diamond corners, and the R13-1 transfer (at 6a6691f; L24 a228b86, 9bdc8bf)

Checked against `gamma.tex`: Lemma 4.5 (l.diamondodo, l.760-771), i.e. the three translation rules, the closed form
on T_k and T_k itself. `diamondsg.py`'s `rules(k)`, `gT` and `inT` match it exactly. Rerun of `diamondsg.py 80` from
a scratch copy: IDENTICAL to `diamondsg_80.log`.

**Independent scripts** (nothing imported from `lines/`):
- `analysis/referee_14/r14_diamondsg.py KMAX`, log `r14_diamondsg_160.log`. It recomputes g_k off T_k by **greedy
  multi-step reduction** in the Lemma 4.5 lattice, so L24's "one rule suffices" premise is tested rather than
  assumed. It fits each piece's affine part on a different triple of points than L24, then checks it on the whole
  piece. It recomputes corners, exits and dev, and re-implements L24's key. New in this check is the **POLY** test:
  within each key and parity class, the *values* G_S(y), g_k(y) and the owner's affine data are each fitted by ONE
  polynomial of total degree <= 2 in (x1, k) over all of the key's points. That is the structural premise behind
  "dev is a polynomial on the key", tested on the values rather than on dev = 0.
- `analysis/referee_14/r14_diamond_pieces.py K`: L24's sec. 4 piece list of T_k against my own Def. 7.1 subtiles
  (`r14_96.py`), up to grid symmetry and translation.

Results:
- **k = 2..160:** 103,032 corner checks, dev = 0 in all. 280 keys; the last new key first appears at **k = 11**, and none
  is new in 12..160. Multi-step reductions needed: **0**. POLY: **all 280 keys are one polynomial** (160 keys with
  >= 3 values of k, and 120 early keys).
- **Pieces:** all 50 Diamond circles to c = 1500 (k = 2..26, both chains). My Def. 7.1 subtiles equal L24's pieces:
  - the chain through (12, 7+12i) under the identity / 180° rotation;
  - the chain through (12, 17+12i) under the 90° rotations;
  - in neither case under a reflection alone.

| Item | Verdict | Notes |
|---|---|---|
| (a) Piece list and global extensions | **PASS** | Pieces D_lo = T_{k-1}, D_hi = T_{k-1} + (0,2), and four units. The overlap is exactly the twin T_{k-2} + (0,2), which is interior, so every corner has one owner. The unit Hessians [[1, β], [β, 0]] equal L23's A_C for (1,1) (β = 0) and (1,1+2i) (β = 1). [cert] by both scripts. The Def. 7.1 match is independent. |
| (a) Single-rule evaluation off the tile | **PASS** | No exit point needs more than one rule step to 160 (greedy multi-step reduction finds none). Within a key the rule index is fixed, and membership of z in T_k is a conjunction of affine inequalities in (x1, k), so this persists wherever the key persists. |
| (a) "dev is a polynomial of degree <= 2 on a key" | **PASS WITH FIX** | Correct for the g_k side: fixed signs and parities make the closed forms polynomial, and the rule terms have degree <= 2. **FIX:** the text omits that the owner's fitted affine part (al(k), b(k)) is polynomial in k on the key. It is: the fit points are fixed corners of the piece, affine in k, and their closed-form evaluations have fixed sign and parity per k-parity. [cert] POLY on all 280 keys. One sentence should be added; "G_S = g on S" for all k is the FD-ID / L23 9.7 identification. |
| (a) Interpolation (3×3 grid for 2-D keys, 3 values of n for 1-D keys) | **PASS** | A degree-<= 2 polynomial vanishing on a 3×3 grid vanishes: row by row in m, then the coefficients in n. 1-D keys have x1 affine in k by the key's end flags. Early keys (last seen at k <= 7) are checked directly. |
| (a) Key-list completeness (the only [cert] step) | **[cert]; cannot fail for structural reasons, proof pending at L24** | Every key component is the sign of an affine form in (j, k) along one of the boundary runs (position j), or a parity of j or k: sides, r, end flags within 3 of k, the exit, which rule's preimage lies in T_k (affine inequalities, tried in a fixed order), the sign of z1 and the parity of z1 - z2. So the set of keys at level k is determined by which cells of a finite line arrangement the slice k = const meets with given parities. It is constant (period 2) beyond the arrangement's largest critical k: the intersections of non-parallel lines, plus the bounded-width strips between parallel lines, whose integer content is periodic in k. The observed stabilisation at k = 11, unchanged through 300 (L24) and through 160 (here), is consistent with a critical k around 10. **So "no new key after 11" can only fail if that arrangement bound exceeds 300, which the bounded coefficients make implausible, but I have not computed it.** L24's explicit k0 will settle it, and I'll referee it when it lands. |
| (b) R13-1 step 3 (ε and dev invariant under Φ) | **PASS** | Correct. Two transports of the same function differ by an affine function vanishing on a unit square, hence by 0. So G_{S'} = Φ(G_S) - ℓ, and h and ℓ cancel in G - g. Grid symmetries preserve corners, exits, one-owner points and seam ends. The ± labels are preserved because T_i^- is the 180° image of T_i^+ about the centre, which commutes with R. |
| (b) Steps 1-2 (orbit, equivariance, FD-ID), cited | **PASS WITH FIX (scope)** | Correctly marked [cited] + [cert]. **FIX:** step 1 lists all four generators, including z ↦ z̄, whose equivariance is the one L23 10.4 says is *not* written: it reverses clockwise, so the image quadruple is not proper. **For Diamonds, conjugation is not needed.** The two chains are related by z ↦ -z followed by a shift: k = 2, -(17+12i) + 24 + 24i = 7 + 12i. My piece match uses rotations only, and L23's SYM cert ("identity or a 90° rotation", all FD circles to 1500) agrees. So the Diamond transfer needs only the rotation ρ (equivariance sketched [proved] in L23 10.4) and the shifts (h_w, [proved] from sec. 5.3). Step 1 should say so and drop conjugation from the load. For Ford circles, L23's SYM cert suggests the same, to 1500. |
| (b) R13-4 orientation input ((A_U)_11 = 1 for both unit parents) | **PASS** | It holds in the sec. 4 normalisation. In the rotated chain the A_U rotate too, and that is absorbed by step 3's invariance (h_ρ = 0, R = 90° rotation). |

**Verdict on 8.5 (Diamond corners):** **PASS WITH FIXES.** The one-owner clause at Diamond corners is proved for
all k >= 2, given FD-ID/equivariance (cited) and key-list completeness ([cert]; structurally guaranteed once L24's
explicit k0 lands). The fixes are a sentence on the polynomiality of the fitted affine part, and narrowing the cited
orbit generators to {ρ, shifts} for Diamonds.

### 11a. Addendum: L24's z3 proof of key completeness (`diamondz3.py`, `diamondz3_mut.py`; L24 15719bc, merged 9dc17a5)

**Reruns** (scratch copy, z3 4.x installed): `diamondz3.py 40` and `diamondz3_mut.py 40` are IDENTICAL to the committed
logs. 292 obligations, all unsat. Non-vacuity PASS.

**Own probes** (`analysis/referee_14/r14_z3probe.py`, my own z3 encoding, nothing imported; log `r14_z3probe.log`), all
k >= 2 symbolic:
- **E1:** no exit y of a corner lies in T_k (unsat, all 4 directions). So `diamondsg`'s closed-form branch (rule index
  -1) never applies to g_k(y), and z3's `ruleinfo`, which never yields -1, has the same semantics.
- **E3':** for diamond owners, "y - t in T_{k-1} and also some rule lands" is unsat. So the -1 branch for f_S is
  unambiguous.
- **E2/E3: two different rules can both land (sat) for vertical exits.** Adjacent translates of T_k share boundary
  points. So the rule index in the key is *order-dependent*, not canonical. This is harmless here: `diamondz3`'s
  reversed If-chain picks the first true candidate in exactly `diamondsg`'s order (y - v_i, then y + v_i, for
  i = 0, 1, 2), and every rule gives the same value of g_k. It does mean an independent re-implementation must use the
  same order. My first-pass greedy key did not; I switched it.

**Key-set cross-check.** `r14_diamondsg.py 160 41 <L24 list>` uses first-in-order rules. The keys realised by my own
enumeration at k = 41..160 are **exactly** L24's 160 non-early keys (set equality, 0 missing, 0 extra). Still 280
keys in all, last new at k = 11, dev = 0 in 103,032 checks, POLY one polynomial on all 280 keys.

| Item | Verdict | Notes |
|---|---|---|
| (1) Encoding = `diamondsg` key semantics | **PASS** | Checked component by component: sign via `zsgn` = Python (x>0)-(x<0); parity via z3's Euclidean `%` (non-negative for modulus 2) = Python `%`; r = a1 + a2 - k; end flags If(a >= k-3, a - k, 99) with "gen" ↔ 99 (a - k >= -3 never equals 99); exit = not a vertex of a T_k square; corner = exactly one T_k square; owner via that square; rule order identical (above); the diamond-owner -1 branch identical; unit owners (0,0,0). The key is fine enough: owner, the signs of x1 and x2 - k, and r fix x2 affinely, and the rule index, sign and parity fix both closed-form evaluations, so one formula holds per key. That is the soundness direction. Not too fine to be useful: non-vacuity, plus my exact set match at k = 41..160. |
| (2) P1-P7 + k = 2 suffice | **PASS** | The chain is: P4 (every corner/exit/owner key is in the list) → P5 (early keys only at k <= 7, all computed exactly) or non-early. Non-early keys are either 2-D (diamond-owned, dev of degree <= 2, 3×3 grid of zeros) or 1-D (P6: x1 affine in k; >= 4 zeros, degree <= 3). In both cases dev ≡ 0 on the key. P1/P3 give the one-owner setting for k >= 3, and the k = 2 computation covers k = 2. P2/P2' give the single-rule formulas. The global extensions G_{D_lo} = g_{k-1} and G_{D_hi} = g_{k-1}(x - (0,2)) + x1 - x2 + 1 I checked by hand: ⌊(d+2)^2/4⌋ = ⌊d^2/4⌋ + d + 1, and the closed form does not depend on k. This also closes my sec. 11 FIX for diamond owners: their affine terms are constants. It remains conditional on steps 1-2 of the transfer (cited; for Diamonds only ρ and the shifts, sec. 11 (b)). |
| (3a) Degree <= 3 for unit owners | **PASS (conservative)** | The bound is valid and the >= 4 values are checked in the script. In fact dev has degree <= 2 there too: the fitted slope is a difference of g_k values at adjacent corners, which is linear in k, times y, which is affine, giving degree 2. That matches my POLY test, where every unit-owned key's values fit degree <= 2. Using 4 points is harmless. |
| (3b) Unit-parent lemma (R13-4) | **PASS** | P7: mixed differences 1, 0, 0, 1 on the four unit squares for all k >= 2 (z3; fixed signs and parities make it a polynomial identity). The parent odometer (1+zr)(x1²-x1)/2 - zr(x2²-x2)/2 + zi x1 x2 has Hessian [[1+zr, zi], [zi, -zr]] = L23's A_C, and mixed difference zi. So the mixed difference forces zi = β per square. zr = 0 (hence (A_U)_11 = 1) comes from the parent pair being (1,1), (1,1+2i), which is Annals' p.diamondlattice (cited, l.1022). The lemma is a correct reduction of R13-4 to P7 + p.diamondlattice. |

**Verdict on 8.5 after the addendum:** **PASS.** The Diamond-corner one-owner clause is proved for all k >= 2 with no
range check left. It is conditional only on the cited transfer (FD-ID and equivariance, which for Diamonds need only
ρ and the shifts). My sec. 11 FIX on the polynomiality of the fitted affine part is resolved: constants for diamond
owners, linear-in-k slopes for unit owners (degree <= 2, with <= 3 used). The scope FIX on step 1 (drop conjugation
for Diamonds) stands.

### 11b. L24's fixes for sec. 11 (06bda08, c68f66e; merged on claude/sleepy-newton-ik980m)

| Item | Verdict | Notes |
|---|---|---|
| Degree bookkeeping block (06bda08) | **PASS (NIT)** | Positions affine, closed form degree 2 at fixed sign and parity, rule terms degree 2. Diamond owners: affine constants (0,0,0) and (1,-1,1), so dev has degree <= 2; I checked D_hi by hand (sec. 11a). Unit owners: the bound "dev <= 3" is valid. NIT: the stated intermediate degrees are loose. al_S is a difference of g_k - f_U at adjacent vertices of the unit square, which is **linear** in k (the |x1| term gives k - 1, the floor term is constant at fixed x1 - x2, and β x1 x2 is linear). So b_S has degree <= 2 and al_S·y degree 2. My POLY test fits every unit-owned key at degree 2. As upper bounds the block is correct, and it uses >= 4 points where 3 would do. Harmless. |
| Diamond transfer: ρ and shifts only (06bda08) | **PASS** | It matches my sec. 11 (b) finding (the two chains are related by ρ + shift by 2c(1+i); my piece match uses rotations only). The remaining cited item is L23 10.4's equivariance sketch under ρ, with its one unwritten point (forest of B_{-1} = image of B_0's). |
| Ford transfer: ρ and shifts only (c68f66e) | **PASS** | Checked. In curvature coordinates C_pq = (q², 1 + 2pqi), and C_{p+q,q} has second coordinate 1 + 2pqi + 2q²i = (C_pq + 2ci)'s, so the vertical shift reduces p mod q, to 0 <= p < q (p = 0 for q = 1). w ↦ 2c - w (ρ then the shift +2c) is the point reflection z ↦ 2 - z, which swaps Re z = 0 and Re z = 2 and maps B to itself. The real shifts give the other bands. So conjugation is unused throughout. FD-ID for the base circles C_pq (identity orientation) stays cited, with L23's SYM cert ("identity or a 90° rotation") to 1500. |

**Sec. 11 final verdict:** LAP 8.5 **PASS**. All my sec. 11 fixes are resolved. The Diamond-corner one-owner clause
and FD-SG are proved for all q and k, conditional only on the cited transfer: FD-ID for the base circles, plus
equivariance under ρ and the shifts (L23 10.4 sketch; shifts proved in sec. 5.3).

## 12. Lemma 10.3 reductions: L26 DF.md sec. 5 (CJ-Lap, DF-N) and L21 JC.md 2.16 (at b7ef331; L21 c47c8d7 read from claude/line-L21-chains)

**Reruns.** `lines/L26/cmp_cj.py 150` from a clean `git archive` of `lines/L23-L26`: IDENTICAL to `cmp_cj_150.log`
apart from timing (28 s). At all 58,464 corner configurations: Lap g = 1 - delta, delta = 1, with the split
1 (FD-SG term) + 0 (P L* E').

**Own script** `analysis/referee_14/r14_ef.py K` (log `r14_ef_300.log`), nothing from `lines/`. Uses my `r14_96.py`
tiles, data and two-normalisation sympy engine (sec. 10).

### 12.1 L26 DF.md sec. 5

| Item | Verdict | Notes |
|---|---|---|
| R0, L-loc, (CC') ⇒ (DF), (CJ) ⇒ (CC') (secs. 1, context) | PASS (read) | L-loc: an interior point of a piece Q is interior to its level-0 tile, which contradicts x ∈ ∂T for web points. For K2 points only T_1^± overlap, so k <= 1. Correct. |
| CJ-Lap step 1 (one exit y; y ∈ T(P)) | PASS | Two adjacent squares on one side of x leave exactly one neighbour outside F, and it is a vertex of P's square. |
| CJ-Lap step 2 (LAP Lemma 1 + W(C_F)) | PASS | Lemma 1 with P = F: Lap g(x) = Lap G_F(x) + (g - G_F)(y), and Lap G_F(x) = Lap g_{C_F}(x - t) = 1 by W(C_F), with x - t ∈ ∂T_{C_F} and c_F < c0. g(y) = G_P(y) since y ∈ T(P). |
| CJ-Lap step 3 (Lemma 0 term) | PASS given (LE) | Lemma 0 (LAP sec. 1) needs E' and P of one circle, L* (c > 1: L; c' = 1: slope = A·Δ), and meeting. They share x. |
| CJ-Lap step 3 (FD-SG term) | **FIX** | FD-SG gives G_{E'}(y) - G_F(y) = -1 only at a **same-sign** seam end; at an opposite-sign end ε = 0 and Lap g(x) = 1. "Every corner configuration is same-sign" is only [cert] (sec. 0 table, 58,464/58,464; also implied by `cmp_cj`'s delta = 1). The Proposition's header lists FD-SG, Lemma 0 and (LE) but **not this input**. Add it as a hypothesis (corner ⇒ same sign, [cert]) or prove it. It is load-bearing for DF-N too: an opposite-sign corner configuration at a K2/web point would have Lap g = 1, so (CC') fails without changing (N1), and the equivalence breaks. |
| (LE) | [cert]; **upgrade available** | P sits in an S-placement (C_i, s) of F's circle, and E' is F's sub-block owning the inside square edge-adjacent to P's square. So (P, E') is an edge-contact 9.6 pair at a Ford piece. In sec. 10, all 36 such patterns at Ford circles c > 4, both line slots, are sympy identities; same-circle ones are L. Here (A) confirms the four E2/E4 ones directly: L via the line parent C3. So (LE) is **[proved] for Ford F with c > 4** once the same-sign end is fixed (it selects the four E2/E4 patterns). c = 4 Ford F is a finite case ([cert]). I suggest L26 cite this rather than leave (LE) open. |
| DF-N (period count) | **PASS WITH FIX** | The bookkeeping is correct. Every point is interior-to-subtile, a junction/centre, or a K2/web point (NK4 + L-loc). Lap g - P is 0, 1 - N ∈ {0, 1}, and 0 (good) or -1 (bad) respectively. Σ_period(Lap g - P) = 0 (Lemma 10.1 (1.3) and the Mass Lemma), so #bad = Σ_U (1 - N) and #bad = 0 ⟺ N ≡ 1. That is an equivalence, not just an implication. FIX: the same-sign hypothesis above (via CJ-Lap at bad points). Step 1 ("good points: DIAG never meets a 9.6D failure") cites L25's "9.6D fails only at corner configurations"; that should carry L25's label ([cert] to 1500 as far as I can see). |
| Non-circularity | **PASS (NIT)** | CJ-Lap uses W only for C_F < c0. The period sum uses Lemma 10.1 for g_{C0} (from existence, row 15, and Annals 10.1; not W(C0)), the Mass Lemma, IH, NK4 and LAP 8.8's telescoping (SG < c0, FD-SG). NIT: step 1 *does* run K2's and (M)'s proofs at C0, pointwise at good points, using their non-(DF) inputs. "Never K2(C0)" is true of the *conclusion*, not of the proof machinery, and the text should say so. |

### 12.2 L21 JC.md 2.16 (`ef_sym.py`)

| Item | Verdict | Notes |
|---|---|---|
| Engine evaluation | **PASS** | `ef_sym.py` only calls `annals_96sym.relations` on (R_i^t, T_i^±), and 96sym is refereed PASS in sec. 10. Independent check (A), with my own engine in the line-slot-3 normalisation (L ∈ par(C1), L ∈ par(C2), C2 ∈ par(C1); flips and v(4,1) set accordingly): (R11, T1-), (R20, T2-), (R22, T2+), (R13, T1+) are **L via P = C3 (the line)**, as identities (signs +, +, -, -). |
| Faithfulness: are JC's partners these R_i^t? | **PASS (upgrade of L21's own caveat)** | L21 says the match "is by the step direction ... not a separate per-witness label check". I did that label check geometrically (B). At every Ford circle 4 < c <= 300 with the line in slot 3 (94 circles), at the same-sign seam end with T1-/T2- inside (E2), the outside square next to T1- is owned by S-placement (C1, s=0) = R11 and the one next to T2- by (C2, s=3) = R20. At E4 (T1+/T2+), the one next to T1+ is owned by (C1, s=2) = R13 and the one next to T2+ by (C2, s=1) = R22. That is 94/94 per row (map S-placement (C_i, s) = R_i^{(s+1) mod 4}, as in 96ford). This matches JC's table exactly. |
| Caveat "Lemma 5.1 with a line in slot 3" | **resolved** | It holds: (a)-(c) are definitional, and the sign consistency of C1's own quadruple holds by construction (sec. 10, 9.3 row). Also my own slot-3 engine, which is not 96sym's generic normalisation, gives the same four L relations. The Def. 9.3 = sec. 4 identification for Ford tiles remains cited (FD-ID), as in L23 9.6. |
| Scope | NIT | 2.16 is about the S-*placements*; whether they are **actual** pieces is (EF)'s content (2.14), [cert], not touched here. The Ford c = 4 case (q1 = q2 = 1, E1..E4 degenerate) is outside both (A) and (B). |

**Verdict.**
- L26 sec. 5: **PASS WITH FIX.** CJ-Lap and DF-N are correct given an unlisted [cert] input, corner configurations
  are same-sign; it should be stated or proved. (LE) can be upgraded to [proved] for c > 4 from the sec. 10
  identities.
- L21 2.16: **PASS.** The engine evaluation is faithful, and the R_i^t identification is now checked label by label
  (94/94 per row). Its caveat is resolved, apart from the cited FD-ID.

## 13. L30 WINDOW.md: the [proved] claims (at 604fd1e, merged)

Setup read from L16 NOTES secs. 2 and 4: v = v_inf(W), the least integer v >= 0 on {1..W} × {1,2,...} with Lap v <= 1,
v(x,0) = g(x) = x(L-x), and v = 0 on columns 0 and W+1. Lemma P (peeling) and Lemma C (comparison) are as there.

**Own check** `analysis/referee_14/r14_window.py WMIN WMAX` (log `r14_window_160.log`), nothing from `lines/`. It is a
least-fixed-point (Kleene) solver for v from 0, and checks every lemma below at every width W = 3..160. My c(W)
equals L16's certified `cW.tsv` at all 158 widths. Results: **0 problems**. Checked:
- L1: all fold inequalities, every admissible a;
- C5: m nonincreasing, min m = c + 1, v(xc, c) = 1, v(xc, y) >= T(c - y) + 1;
- L4: v <= F_{m(y1)} on rows >= y1, for every y1 <= c;
- the baseline barriers: o <= v on rows 1..Y, c >= Y, Y <= 2s/3 - 1, and c < L/√2 + 1.

**Rerun** of L30's `n2_check.py` (no args, W = 3..300) from a clean `git archive`: 0 failures, y_top/L <= 0.1846, as
reported.

| Claim | Verdict | Notes (hand check) |
|---|---|---|
| (i) Lemma 1, fold: rows increase toward the centre | **PASS** | w = min(v, ṽ). Row 0: g(x') - g(x) = (x' - x)(L - 2a - 1) >= 0. Column 0: min(0, v(2a+1, y)) = 0. Column W+1: ṽ = v. Lap of a minimum is <= the Lap of the minimiser at p. For x < a all neighbours stay on the reflected side, and at y = 1 the reflected row-0 value is g(x') = v(x', 0), so Lap ṽ(x,y) = Lap v(x',y) <= 1. At x = a: Lap ṽ(a,y) - Lap v(a+1,y) = v(a+1,y) - v(a,y), which is < 0 exactly when ṽ is the strict minimiser. On ties take v. So w is admissible and v <= ṽ. The centre-column consequences (row maximum at xc, dxx v(xc, y) <= 0) follow with the x ↦ L - x symmetry, for both parities of W. |
| Lemma 2 (restriction), Lemma 3 (monotone, shift by integer d) | **PASS** | Standard. The minimum with the extension by v is admissible; constants have Lap 0. Read "d" as an integer. |
| (ii) Lemma 4: downward propagation | **PASS** | F_m has Lap = 1 for y <= m (including y = m: 1 + 0 - 0), 0 below, and F >= 0. On row y1, v <= v(xc, y1) <= F_m(y1) by Lemma 1, so v is the minimiser. Where F_m is the strict minimiser (rows >= y1 + 1), all neighbours are in rows >= y1. The sides and row 0 are unchanged. |
| (ii) Cor. 5: m nonincreasing, c + 1 = min m, half of (N2), (N2') equivalence | **PASS** | 1-2: v(xc, c) = 1 because Lap v(x, c+1) = v(x, c) <= 1 and the centre is the maximum. 3: k(v) >= c + 1 - y ⟺ v > T(c - y). 4: v(xc, y1) <= T(c+1-y1) ⟺ k <= c+1-y1 ⟺ m(y1) = c + 1, and it propagates down by monotonicity. (N2) ⇒ (N2') by summation by parts, v(xc, y1) = Σ_{j > y1} (j - y1) ∂yy v(xc, j); it uses only n_j <= 1, so zero rows and negative n_j are harmless. |
| (ii) Theorem 6 (window from one axis point) | **PASS** | Upper: k(V) <= ⌈√(2V)⌉ <= √(2V) + 1 and √(a² + 2E) <= a + E/a. Lower: T(k) <= (k + ½)²/2, and √(a² - 2E) >= a - 2E/a ⟺ E <= a²/2 (the stated hypothesis). c >= y1 holds because v(xc, y1) > 0. Combined, |c - hL| <= 2 + 2E/a. With a = (h - 0.45)L ≈ 0.231 L this is 2 + 8.7 C0. |
| (iii) Generalised Lemma C (max of pieces) | **PASS** | With M = max_Y(o - v) > max_dY(o - v) and A the argmax: integrality gives o - v <= M - 1 off A, including on dY. o_{i(p)}(q) <= o(q) and o_{i(p)}(p) = o(p) give s^(p) <= s_v(p) - 4 + deg_A(p) <= deg_A(p) - 1, so A is forbidden for s^. The pieces must be integer-valued (they are). "Lap >= 1 pieces are trivially fine" holds: a finite A cannot have deg_A = 4 everywhere. |
| (iii) Min-of-pieces (upper barriers) | **PASS** | Lap w(p) <= Lap f_{i(p)}(p) needs only f_{i(p)}(p) = w(p) and w <= f_{i(p)} at the four neighbours, which holds because they lie in D_{i(p)}. "Values never propagate" is a correct reading of the calculus: the conclusion v <= w is pointwise. |
| (iv) Window 0.408 L - O(√L) <= c < L/√2 + 1 | **PASS** | Upper: F_m with T(m) >= g(xc) is admissible ([Lean] cap_lt_sqrt2, cited). Lower: Lap(g - sy + 3T(y)) = -2 + 3 = 1, so o is trivially recurrent. On row 0, o = g. On the walls o = y(3(y+1)/2 - s) <= 0 for y <= 2s/3 - 1. On row Y+1, o(x, ·) <= o(xc, ·) <= 0. Lemma C gives o <= v on rows 1..Y, and o(xc, Y) > 0 gives c >= Y. Y ≈ ((s - 3/2) - √D)/3 with D = (s - 3/2)² - 6g(xc) = O(s) for the least s, so Y = s/3 - O(√L) and s = √(3/2) L + O(1). Hence 0.408 L. [cert] here: Y <= 2s/3 - 1 and o <= v at every W <= 160. |
| (v) Two-piece obstruction at S(0) | **PASS WITH FIX** | The min half is correct: on the axis above b, min(Y0, P0) = P0 < v = Y0, so it is not an upper barrier. **FIX:** the reason given for max(Y0, P0) ("a convex crease off-axis with Lap > 1") only excludes it as an *upper* barrier. Under the doc's own calculus (iii), a max is a *lower*-barrier candidate, and Lap > 1 there is harmless (trivial pieces). The valid reason is the tangency: on the axis below b, v = P0 and Y0 - P0 = (y - b)²/2 + O(y - b) > 0 once \|y - b\| exceeds an O(1) constant, so max(Y0, P0) > v and it is not a lower barrier. The conclusion stands. The piece formulas Y0, P0 near (xc, b) are cited from L16/brief; I did not re-derive them. The localisation to S(0) is correctly labelled an argument, not a theorem. |

**Verdict:** all [proved] claims of L30 WINDOW.md pass, except one misattributed reason in (v), which is a FIX with
the conclusion unchanged. The window theorem itself (O(1) or O(log L)) is not claimed and is not proved: the
document says so, and (N1) and (N2') remain [measured] / open.

## 14. Unit-circle diagonal, and L27 (U') (UPRIME.md, b3b4bc8; at 0ff29fa)

This section corrects my own R14-1 (sec. 4) and bears on L23 REPORT 10.8 and 10.11.

**Own check** `analysis/referee_14/r14_unitdiag.py K` (log `r14_unitdiag_300.log`), nothing from `lines/`. For every
generic C0 <= 300 with a unit parent C_i, both directions (360 instances, = L27's count), and both diagonals δ = 1±i,
it computes:
- the string R^- → R^+ in Z² with edges ±1, ±i, ±δ (brute DFS);
- whether every interior tile is an actual **unit piece of C_i** in T0's Def. 9.3 hierarchy (recursive subtiles down
  to unit squares);
- 8.1's concatenation;
- M10's sector invariant UNI.

| C_i | δ | interior tiles all unit pieces of C_i | concatenation | UNI |
|---|---|---|---|---|
| (1,1) | 1+i | **180/180** | 180/180 | 180/180 |
| (1,1) | 1-i | 0/180 | 180/180 | 180/180 |
| (1,1+2i) | 1+i | 0/180 | 180/180 | 180/180 |
| (1,1+2i) | 1-i | **180/180** | 180/180 | 180/180 |

**Finding 1: L27's correction is right, and my R14-1 was incomplete [cert, conceded].**
- R14-1 prescribed edges ±v(P, C_i) for the parents P of C_i's semi-proper quadruple. That is ±(1+i) for *every*
  unit circle, i.e. L23's G1.
- Concatenation (8.1) holds with either diagonal. But Lemma 9.7 needs more: "h0 respects the string", i.e. the string
  tiles are actual C_i pieces whose restrictions are C_i tile odometers. That **fails for the upper unit circle** with
  1+i, in all its instances.
- My sec. 4 / 8 certificates ("interior squares lie in T0", S1) did not see this: those squares are in T0, but they
  are pieces of the *other* unit circle.

**Finding 2: L27's rule is stated non-invariantly. FIX.**
- `corner_tower.unit_diag` keys the diagonal on the parity of Im z: (1,1) → 1+i, (1,1+2i) → 1-i, (1,1+4i) → 1+i, ....
- The vertical shift z ↦ z + i (centre + 2i) is an exact symmetry of B and of the whole Def. 7.1/9.3 construction. It
  maps the gap above (1,1) onto the gap above (1,1+2i). In that second gap (1,1+2i) plays the *lower* role, so it
  needs 1+i, while the parity rule gives 1-i. The same holds for its upper neighbour.
- The rule is correct only in the z = 0 translation class, which is the only class every project script enumerates.
- **Translation-invariant form:** δ = ±v(U, C_i), where U is the other unit circle bounding C0's gap (the other big
  circle tangent to C_i among C0's ancestors).
  - For the lower circle, U is its semi-proper parent: v((1,1+2i), (1,1)) = v10(base) = -1-i, giving ±(1+i).
  - For the upper circle, U is its child below: v((1,1), (1,1+2i)) = i·(-1-i) = 1-i, giving ±(1-i).
  - [cert] This rule picks the correct diagonal in 360/360 instances.
- So the right R14-1 is: lattice adjacency by ±v(P, C_i) over the three circles tangent to C_i that bound C0's region
  (the two lines and U). That set is not C_i's semi-proper parent set when C_i is the upper circle.

**Finding 3: consequences for L23 10.8 / M10 at the upper circle.**
- With δ = 1-i, 10.8's base case "(1,1+2i), slot 0 of the base quadruple: (a, b) = (-1, i), consecutive" is **false**.
  In the 1-i hexagon (1, i, -1+i, -1, -i, 1-i), the vectors i and -1 are separated by -1+i.
- The base quadruple is not an instance, and its two C_i-keeping children are consecutive pairs:
  - (a+b, b) = (-1+i, i);
  - (a, a+b) = (-1, -1+i).
  So the invariant starts one level down and MOVE/CONE go through unchanged. [cert] UNI 180/180 with 1-i.
- FIX for L23 10.8: replace the slot-0 base case by the two level-1 children for the upper circle.
- Similarly, L23 10.11's R14-5 unit L-adjacency lists e ∈ ±{-1-i, 1, i}. The upper circle's 1-i step needs the L*
  form (slope A_{C_i}λ for λ = ±(1-i)). This is a corner contact, so compatibility is trivial, and L* is what 9.8's
  telescoping uses. But "consecutive actual unit string tiles are L* with λ = ±(1-i)" is [cert] (UPRIME 360/360), not
  derived from R14-5's base data. It should be derived (Def. 9.3 data of the child pair (1,1) ⊂ (1,1+2i)) or cited
  as [cert].

**(U') given (PA_1): PASS WITH FIX.**
- (G) is correct: for δ = 1+i, the squares s, s+1, s+1+i share s+(1,1), and the reflection handles 1-i.
- The walk-along-π-edges argument is the same as L23 10.11's R14-7 replacement, which I passed. Its endpoint step
  cites L25 C2.
- The L* closure is correct: L* is an equivalence (translations add, slope linear in λ).
- FIXes:
  - the invariant statement of the diagonal (Finding 2);
  - the consecutive-tile slope relation for the 1-i step, which is [cert], not R14-5 (Finding 3).
- **(PA_1) itself** must be re-read by L23 with the role-correct diagonal, as L27 flags.

**"Nothing else uses the old single diagonal":**
- My own R14-1 / sec. 4 / sec. 8 statements used it. Their concatenation, UNI, interiors-in-T0 and S1 certificates
  are true for both diagonals and stand. The statement of R14-1 is corrected here.
- L23 10.8 (G1 "forced"), 10.9's G1 face walk (fine for either δ by (G)), 10.11's R14-5 list, and M10's c_i = 1 base
  case need the update above.
- I have not grepped the L24/L25/L26 scripts for hard-coded (1,1) diagonals. That is worth a pass.

## 15. L24 (SS) and (LE) (LAP sec. 9 and 9.1; ef74c88, 784201a, 48405db; at 0ff29fa)

**Reruns** from a clean `git archive` of `lines/L23-L26`:
- `sssym.py`: IDENTICAL (704 z3 queries, 0 counterexamples; non-vacuity 8 and 20/20);
- `sscheck.py 1500 <lines>`: IDENTICAL;
- `lesym.py`: IDENTICAL, built-in mutants fail as expected;
- `lecheck.py 150 <lines>`: IDENTICAL apart from timing.

### 15.1 (SS): every Ford corner configuration is at a same-sign seam end

| Item | Verdict | Notes |
|---|---|---|
| Step A tables (sympy) | **PASS, independently confirmed** | The two 10-entry tables of related (placement, block) pairs agree entry by entry with my sec. 10 Ford edge-pair patterns. That data is geometric (my own Def. 7.1 tiles) with my own symbolic engine. q1 > q2 is my line-slot-3 set. q1 < q2 is my line-slot-2 set after the clockwise relabelling (my C3, C1) → (L24's C1, C2), e.g. my (S, C1 s=0, T1-) = L24's (H20, T2-) "L(other)". |
| Step B (z3, positions) | **PASS** | Correct encoding: non-corner side vertices (1 <= t <= q - 1, exactly two F squares), diagonal pairs (0,2) and (1,3) of the square list, block and placement membership linear in (q1, q2). It requires *every* owner of s_a to be related, which is stronger than 9.6D's "some owner" and so sufficient. **My mutations:** a wrong slope sign in L(line) → 16 counterexamples; a flipped S slope rotation → 8; H10 moved onto H12's position → 4; H11 shifted one row → 1. Two geometric mutations still pass: H10 shifted away from F by 1 or by q2 columns. That is consistent, not a defect: moving a placement off ∂F only removes contacts. Step B certifies "no unrelated contact"; it does not (and need not) pin placement positions, which come exactly from Prop. 5.4 data. |
| Ends = FD-SG's ε = 1 ends | **PASS** | (q1, 0) [E1\|E3] and (q2, q) [E4\|E2] are exactly LAP 8.5's same-sign ends. |
| From the intrinsic statement to actual corner configurations | **PASS** | `cmp_cc` builds corner configurations only at placements' 9.6D-failure vertices, with P occupying h. |
| c = 4 | PASS as [cert, finite] | `sscheck`: 8 failures, all same-sign; opposite-sign ends 8, all L*. |
| Cited inputs | — | Prop. 5.4 with the a30 erratum, L23 9.6 blocks (FD-ID), and the transfer by ρ and shifts (sec. 11b). |

**(SS): PASS.** My sec. 12 FIX (the hidden same-sign input to CJ-Lap and DF-N) is resolved.

### 15.2 (LE)

| Item | Verdict | Notes |
|---|---|---|
| Assembly, c > 4 (my secs. 10/12 + L23 10.13 + label check) | **PASS** | As I stated it in sec. 12, now with (SS) supplying the same-sign end. Unit Ford parents (q_i = 1) enter only through the line step ±i, never a unit diagonal, so sec. 14's diagonal issue does not touch (LE). |
| `lesym.py` (independent, all q incl. c = 4) | **PASS** | dD = ±i q_i = ±v(line, C_i). dS = ±p2 resp. ±(p2 q1 + 1)/q2 = ±p1 (by p1 q2 - p2 q1 = 1), i.e. A_{C_i} dD. Only the flips between C0 and its Ford parents are used, so no line flip. Mutants (opposite pairing, printed a30, wrong flip) all fail. |
| c = 4 | PASS ([cert, finite] + `lesym` symbolic) | `lecheck`: all 58,464 configurations are one line step. |

**(LE): PASS** (c > 4 proved; c = 4 proved by `lesym` and certified by `lecheck`). CJ-Lap is now proved given FD-SG,
Lemma 0, (LE) and (SS), modulo the cited Annals/FD-ID inputs.

## 16. L27 Fact 1' (CH.md 7.2, badb16d) and L24 (DS) (LAP 9.2, 0a5086d; at 0ff29fa)

**Reruns** from a clean `git archive` of `lines/`: `fact1_check.py 300` is IDENTICAL (apart from timing): 52 centres,
208 towers. `dsz3.py` is IDENTICAL: D1/D2/D3 all unsat; numeric cross-check k = 2..40 gives 78 split vertices, all
triple points.

| Item | Verdict | Notes |
|---|---|---|
| Fact 1' (side points split once, then follow Fact 1) | **PASS** | Induction checked by hand. Along the bottom, E1 = [0,q1]² owns x-range [0, q1) and E3 = [q1, q] × [0, q2] owns [q1, q). E2 and E4 have y >= min(q1, q2) >= 1, and the only overlaps (E1∩E2, E3∩E4, whichever order) lie in [1, q-1]². So each bottom square has one owner. a < q1 or a > q1 recurses into a Ford square of side q1 or q2, a translate in the same layout (Lemma 4.1 places the parents' tiles by translation), and a = q1 is the split. The other sides: left splits at (0, q1) E1\|E4, top at (q2, q) E4\|E2, right at (q, q2) E3\|E2. q = 1 has no side points; unit children are consistent (a < 1 is impossible). The ends agree with FD-SG's. Frame-freeness is via FD-ID and grid symmetries (cited). |
| Fact 1' consequence at the c4 = 0 centre | PASS as [proved given CT and Fact 1'; cert 52/52] | |
| (DS) z3 encoding | **PASS (NIT)** | D1 is a positive statement (each outside square lies in one of the six neighbour translates), so translates further away need not be considered. Together with the tiling T_k + L_k (Annals Lemma 4.5, cited), D3 gives exactly three world tiles. L_k: (-k-1, k) = (0, 2k) - (k+1, k) ∈ L_k. **NIT:** the script only enumerates *edge-adjacent* pairs of inside squares. The missing case, T_k owning two *diagonal* squares at a vertex (a pinch), is impossible, which I checked: z3 unsat for all k >= 2. A line saying so should be added. **My mutation:** replacing (k+1, k) by (k+1, k+1) in the neighbour set makes D1 satisfiable (FAIL), alongside the script's own drop-a-vector and drop-the-split mutants. |
| (DS) seam ends = tips (±k, k) | **PASS** | Consistent with FD-SG's Diamond case and sec. 11. |
| (DS) transfer | PASS (cited) | ρ and the shifts only (sec. 11b); triple points are invariant. |

**Verdicts:** Fact 1' **PASS**; (DS) **PASS** (one NIT).
