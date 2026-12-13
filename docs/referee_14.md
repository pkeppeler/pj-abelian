# Referee 14: Annals Lemma 8.1 (string concatenation), repaired by L27 STRINGS.md + L23 REPORT 10.6-10.7

Objects:
- `lines/L27/STRINGS.md`, the planar half;
- `lines/L23/REPORT.md` sec. 10.6 step 2 and sec. 10.7 (M10), the Apollonian half;
- `lines/L23/USES.md` row 15.

All at `origin/claude/sleepy-newton-ik980m` 0141a77.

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
   - Two small definitional items remain outside 8.1 proper (sec. 4).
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

## 6. Status of USES row 15 as I see it

**Proved:**
- Lemma 8.1 offsets (sign typo, L23 9.4; re-derived here).
- Lemma 8.1 concatenation for every c_i > 1, by L27 (U), (F), (S81c) and M10 with the Pick wedge, once R14-2 to
  R14-4 are written in. Inputs:
  - Thm 7.4 (row 10: the touching graph of T_C + Lambda_C has exactly the neighbours ±v(P, C));
  - Lemma 5.1 (e.lattice, Annals' proof);
  - the forest structure of semi-proper quadruples (Annals sec. 5).
  Annals' Pick argument is no longer used anywhere.
- Lemma 8.1 at c_i = 1, **under the corrected definition R14-1**.
- From L23: 9.6 (symbolic), 9.7 all i given 8.1, DEC and "string tiles are proper ancestors" given 8.1, the 9.10 gaps.

**Cert only:**
- S1 (seam = meet of the string interiors) in 9.8's main part: Annals' 8.2 argument, outline-correct for c > 1,
  plus [cert] here on 11,174 instances to 1500.
- At c_i = 1: S1 and Lemma 8.2 (R14-6) [cert] only.
- The existence conclusion itself: [cert] 1500 (annals_odo E96, L101).

**Cited:**
- Thm 7.4 / Lemma 6.1 (row 10, proof correct with fixable gaps);
- Lemma 5.1;
- forest uniqueness;
- the FD dismissals (c_i = 0 in 9.8; Ford and diamond circles in 9.10, row 16).

**Verdict:** row 15 is no longer blocked by Lemma 8.1 for c_i > 1. It is **not yet OK for every circle**. The c_i = 1
case is a genuine defect in Annals: its definition makes 8.1 and 9.7 false there, and the case is used. Closing it
needs:
- R14-1 (definition);
- R14-5 (left-lattice adjacency for unit odometers);
- R14-6 (8.2 at c = 1).
All three are routine, and all are [cert] to 1500.

Suggested row 15 text: "8.1 [proved] for c_i > 1 (L27 + M10); c_i = 1 needs the lattice-adjacency reading of
strings (R14-1) plus R14-5/6, [cert] 1500; S1 [cert]".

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
- **R14-6 (L23, 8.2).** Write the c = 1 case of 8.2 under R14-1.
- **Extend M10's scope line** from "c_i > 1" to "c_i >= 1 (semi-proper Q_i for c_i = 1)". The BASE algebra is generic.
- Nits:
  - Annals l.1900 R_i^3 sign typo (aside, sec. 3).
  - ALPHA's wording "vectors of the other two parents in the C_i lattice": lattice vectors, not necessarily parent
    vectors.
  - Annals' uniqueness claim (l.1714) needs "simple".
