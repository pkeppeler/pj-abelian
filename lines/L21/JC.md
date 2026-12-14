# (JC) junction chain: L21 independent certificate and structure

**STATUS (2026-12-14): line paused.** The authors' Lean formalization (Trellis), with L8's 42 bridge theorems, now
covers every Annals statement the proof uses (README fd7de31). This re-proof is kept as an independent second route
and can be resumed if one is wanted. Where L21's items stand:
- **(JC) [N20]: [proved] given its input table** (secs. 2.52, 2.54, 2.55). Referee R26 PASS (referee_27 sec. 9).
  One item is only [cert]: unambiguous ownership at junctions (R26's `r27_junction_scope.py`).
- **c4 = 0 base clauses** (BF, JUN, CEN; secs. 2.41, 2.42, 2.53): [proved] given L23 11.16 FE. JUN also needs the
  trivial size-2 base. CEN: R22 PASS WITH FIX, applied. L1-L3: R16/R19 checks, applied.
- **σ mirror relabelling** (sec. 2.38): [proved], R16 PASS.
- **Off the critical path** (not used by (JC)):
  - (R1) / (R1-base): [cert to 600] (2.32, 2.35);
  - (B-F, c4 > 0): open as proof, [cert 808/808 to 600] (2.44);
  - even-s T4 (R2): Lemma C' [proved], the JC successor [cert to 1500] (2.46-2.49);
  - reachability (2.50 B): [proved], R21 PASS. It is why those rows are off the path.
- **Open referee items on L21's sections: none.** The last open item on an input is R27 sec. 11's closing note on
  L23 11.27, which is L23's.
- **Work in progress: none.** All scripts are gated and their logs are current, and no background jobs are running.

Statement (L24 LAP.md sec. 8.8). At a junction x (k = 3 point of W of T0), and at the centre when c4 = 0,
let A be the level-1 subtile owning two squares at x (at the centre: each of T1+ and T1-), y a neighbour
of x outside T(A), e = y - x. Then some piece P strictly below A on A's tower at x, with x - e in T(P) and
y not in T(P), lies in one chain with a piece Q containing x and y (identical global extensions).

## 1. Certificate to c <= 300 [cert]

Script `jc_check.py`, log `jc_check_300.log` (18 s). Own code: ref8 tiles, referee-10 odometer, own piece
hierarchy (T0 plus its six neighbours, down to units), own L/R/S adjacency test copied from `k3_pairs.py`.
No L23/L24/L25 code used. "Same chain" is tested directly: same circle, shifts congruent mod the lattice
of that circle (R8.lattice_of), global extensions equal at three points (so equal as affine-corrected
odometers on Z^2, since the difference is affine).

Scope: generic circles only (all three quad curvatures nonzero and not two units), same filter as
`ul_check.py`. Depth of P below A: 1 = a subtile of A.

| case | (x, y) pairs | JC holds | min depth of P below A | witness Q | (P, Q) relation |
|---|---|---|---|---|---|
| centre (c4 = 0) | 104 | 104 | 1: 104 | under B or C: 104 | one L step: 104 (c>1: 48, unit: 56) |
| junction (k = 3) | 1152 | 1152 | 1: 416, 2: 536, 3: 144, 4: 32, 5: 16, 6: 8 | under B or C: 1152 | one L step: 1152 (c>1: 248, unit: 904) |

RESULT: PASS. At c <= 100: 32/32 centre, 208/208 junction, same pattern.

Findings.
1. The witness never needs a neighbour tile and never lies under A: Q always sits under B or C, the
   level-1 subtiles owning the other two squares at x.
2. The chain needed is always of length 2: the shallowest witness (P, Q) is a single left-lattice
   (Lemma 0) step, P and Q pieces of the same circle with Q = P shifted by +-v_i, slope +-a_i.
   So JC at these points is "a Lemma 0 neighbour of a piece below A crosses the junction".
3. The depth of P is unbounded in the data (up to 6 at c <= 300), so a proof cannot stop at a fixed
   level below A. It has to locate the circle of P by a descent along A's tower.
4. Most witnesses are units (unit pairs: 960 of 1256).

Caveat: the relation column describes the shallowest witness only (ties broken by depth of Q).
Non-generic circles (a zero or two unit quad curvatures) are not covered.

## 2. Structural reason

Scripts: `jc_struct.py` (log `jc_struct_300.log`, PASS), plus the negative tests `jc_gcoh.py`, `jc_seam.py`,
`jc_bse.py` (logs `jc_gcoh_150.log`, `jc_seam_200.log`, `jc_bse_150.log`; their FAIL is the finding).

### 2.1 The witness is the split child [cert c <= 300]

At a junction x let s_1, s_2 be A's two squares at x (both have corner x - e, since y = x + e is outside T(A)).
Let A' be the deepest piece on A's tower at x that still owns both, and P_1 (owning s_1) and P_2 (owning s_2)
its children through x. Then, at all 1152 junction pairs (x, y) to c <= 300:
- both split children are witnesses, and every witness P is one of them (so the witness depth is unique: the
  split level; depths 1..6 in sec. 1 are just where A' sits);
- the partner Q_i of P_i owns s_i + e, the reflection of s_i across A's boundary edge. It is one L step
  (Lemma 0) from P_i. Since B and C each own one of the two squares on the y side, Q_1 and Q_2 sit one under
  B and one under C (2304/2304).

At the centre (c4 = 0) exactly one of the two split children is a witness (104/104), and witnesses also occur
one level deeper. The partner again owns s_i + e.

### 2.2 Reduction [proved, given Lemma 0 of P3_chains.md]

(JC) at a junction follows from

**(E)** the Lemma 0 translate of P_i that owns s_i + e is a piece of the hierarchy (on the tower of s_i + e).

Proof. Write Q_i for that piece. Lemma 0 gives Q_i and P_i identical global extensions. x and y are corners of
s_i + e, so x, y lie in T(Q_i). x - e is a corner of s_i, so it lies in T(P_i). T(P_i) is contained in T(A)
(owned squares are nested), so y lies outside T(P_i). P_i is strictly below A. []

So the whole content of (JC) at junctions is the existence statement (E). Data: (E) holds at every split
child at every junction to c <= 300.

### 2.3 (E) is local to junctions: the general versions fail [cert, negative]

- **Coherence by circle** (`jc_gcoh.py`, c <= 150). Two pieces of one circle whose feet touch are often
  not in one chain: 33,184 of 53,152 touching pairs. This includes 2,456 overlapping pairs with c > 1. Every
  L-step pair is in one chain (17,024/17,024), as Lemma 0 says. So "same circle and adjacent" proves nothing.
  (E) needs the translate to be an L step **and** to be a piece.
- **Seam crossing** (`jc_seam.py`, c <= 200). Of the 8,192 edges between two level-1 subtiles of T0, 1,800
  have no chain pair at all between the towers of their two squares.
- **Boundary seam ends at any level** (`jc_bse.py`, c <= 150). Take any piece A', a seam end of its children
  on the boundary of A', and the analogue of (E) there. It fails at 15,568 of 25,664 such points, including
  176 of 352 at T0's own seam ends with its neighbour tiles.

So (E) is true only because of what is special at a k = 3 junction: three level-1 subtiles meet, A owns two
squares, and B and C own one each. Any proof has to use that configuration, not a general adjacency principle.

### 2.4 Descent shape [cert c <= 300]

Take the lowest pair (ancestor of P_i, ancestor of Q_i) that is related (L/R/S, or the same piece):

| first related pair | junction witnesses |
|---|---|
| (A', parent Q_i) R-adjacent (same circle) | 736 |
| (A', parent Q_i) S-adjacent | 640 |
| (higher ancestor of A', parent Q_i) S-adjacent | 200 |
| only the common ancestor (T0), e.g. Q_i = B or C | 728 |

So a clean "facing pieces stay R/S-adjacent down to the split, then turn into an L pair" descent covers 60%
of cases (1376/2304). The rest enter from higher up, with Q_i often a level-1 subtile itself.

This is the mechanism of K2's DG/DIAG (facing pieces across a seam; adjacency descends; ends in a chain).
Relation to K2: no code is reused, but the mechanism is shared. A descent through R/S adjacency at Ford pieces is
exactly where Annals Lemma 9.6 would enter. It is not used here, and must not be used.

**Status.** (JC) at junctions is reduced to (E) [proved]. (E) is certified to c <= 300 and open.
The general analogues of (E) are false, so a proof must be junction-specific.

### 2.5 Relation to L27's (CC) and to the proposed stopping rule [cert]

Scripts: `jc_ccshape.py` (log `jc_ccshape_300.log`, PASS) and `jc_bse_tri.py` (log `jc_bse_tri_150.log`,
negative).

**JC is CC seen from B, one level down.** At a junction, B (and likewise C) owns exactly one square at x, namely
s_i + e. So x is a convex corner of B. The outside squares lie in A (two of them) and C (one). This is the
triple-point corner of L27's CORNER.md, with B in the role of T and T0's actual hierarchy (A's pieces) in the
role of B's world of Lemma 10.1 neighbour tiles. The roles match:
- JC's Q corresponds to CC's R: it owns the corner square, and x and y lie in T(Q).
- JC's P corresponds to CC's P: it lies across the corner and contains the exit x - e.

In both, the chain is one left-lattice step.

| check (c <= 300) | count |
|---|---|
| junction pairs with a witness of CC shape (Q strictly below B/C; circle a parent of B/C's circle, or a unit) | 1032 / 1152 |
| junction pairs whose only witnesses have Q = B or C itself (R = T, which CC's statement excludes) | 120 / 1152 |
| centre pairs with a CC-shape witness | 104 / 104 |

Two differences from CC:
- CC's depth is on the R side (under S). JC's depth is on the across side (P under A, down to 6 levels).
- The 120 cases need R = T.

**Stopping rule.** The descent along A's tower stops at the first piece that owns only one of A's two squares
at x (sec. 2.1). Reading the orchestrator's "boundary-string tile of a parent circle facing B or C" with
"parent" taken relative to A' (the split piece), it is exactly this rule. Every child's circle is a parent of
its parent's circle, so the circle condition holds automatically. Reading "parent" relative to A's own circle
does not work:
- P's circle is a parent of A's circle in only 1800 of 2304 witnesses;
- tower pieces above the split are often parent circles of A too.

So the operative condition is the square split, not the circle.

**A single adjacency lemma needs an anchor.** "A boundary piece and the piece across are left-lattice adjacent"
is false as a statement about arbitrary boundary points (sec. 2.3). It stays false at triple points at the level of A'
level: the split child has no chain partner at 4,816 of 7,520 such points (c <= 150). Both JC and CC hold at
triple points of the **top** tile: T0's k = 3 point for JC, and the corner of T against its world for CC. Each
descends along one side only.

Candidate unified statement (UA) [open, cert only via JC and CC data]:
- Setting: let x be a triple point of the top-level tiling (T0's level-1 subtiles, or T and its neighbour
  tiles). Let U be the piece owning one square s0 at x, and V the piece owning the two squares on the side of
  the exit.
- Claim: the tower of V at x reaches, at its split level, a piece that is left-lattice adjacent to a piece of
  U's tower owning s0.

JC is (UA) with U = B or C and V = A. CC at triple-point corners is (UA) with U = T and V a neighbour tile. CC
at arc corners (all three outside squares in one neighbour tile) is a different configuration.

### 2.6 Bridge test: is Q_i the image of an A-world piece? No, and it cannot be [proved given dev(A) = 1; cert]

This is the orchestrator's test of L27 CH.md sec. 4. Script `jc_world.py` (log `jc_world_300.log`, PASS).

**Construction.** A's world is built by transporting A by its own lattice. The ghost neighbour is
N = A + λ (λ = ±v_j(C_A)) owning s_i + e, together with N's hierarchy. Every A-world piece carries the restriction
of G_A (Def. 9.3 / Lemma 9.4 [cited]).

**Sanity check.** The real split child P_i is reproduced exactly as an A-world piece (same set, same extension):
752/752 at c <= 150. Every junction has exactly one ghost N owning s_i + e.

| c <= 300, split-child witnesses | count |
|---|---|
| Q_i equals an A-world piece (set and extension) | 0 / 2408 |
| Q_i is in one chain with an A-world piece owning s_i + e | 0 / 2408 |
| Q_i equals an A-world piece as a set only | 56 / 2408 |
| (A-world piece owning s_i + e)(y) - G_{Q_i}(y) | always exactly 1 |
| dev(A) = G_A(y) - g(y) | 1, all 2408 (centre included) |
| G_{P_i}(y) - g(y) | 0, all 2408 |

The 2408 rows are the 2304 junction witnesses plus 104 centre witnesses. The failure is the same in the local
(1376) and non-local (928 + 104) descent classes. The 40% split is irrelevant here.

**Why it must fail [proved, given dev(A) = 1, which is cert: L27 boundary_check 300 and this log].**
- Any A-world piece W containing y has G_W(y) = G_A(y) = g(y) + 1. This is L27's identity lemma, BOUNDARY.md sec. 4.
- Any C0-world piece Q containing y has G_Q(y) = g(y).
- So no A-world piece containing y has the global extension of Q_i. In particular, no member of the A-world
  Lemma S chain that reaches y does.
- JC's chain {P_i, Q_i} is a genuinely C0-world chain. Its value at y is g(y), whereas the A-world chain has
  g(y) + 1 there. P_i is an A-world piece, but G_{P_i}(y) = g(y) = G_A(y) - 1, so P_i is **not** in the A-world
  chain through y. The tower from A down to P_i is exactly
  where the ghost value at y drops by one.

**Consequence.** (E) does not reduce to "Lemma S in A's world plus an identification of worlds". The worlds differ
at y by exactly dev(A) = 1 (L27's D = δ_y, or affine in the 28 + 28 same-unit-circle cases; here the 56 same-set
cases). Any world comparison has to carry that correction. That is (A2'), whose open content is D(y) <= 1, i.e.
the same gap. Following the orchestrator's fallback, the route for (E) is the R/S descent at the split, without
Lemma 9.6.

### 2.7 The local step of the descent: a slot rule [cert c <= 300]

Script `jc_descent.py` (log `jc_descent_300.log`). Write A' = parent of P_i, Q' = parent of Q_i, and look at the
1376 local junction witnesses, where (A', Q') is R- or S-adjacent (sec. 2.4). Let T_j^s denote the subtile slot
(Def. 7.1 index j, sign s) holding P_i in A', and likewise for Q_i in Q'.

| (A', Q') | slots of (P_i, Q_i) | count |
|---|---|---|
| R-adjacent (same circle) | same j, **opposite sign** (T_j^s, T_j^-s): j = 1: 432, j = 2: 152, j = 3: 152 | 736 |
| S-adjacent | different j, opposite sign | 548 |
| S-adjacent | same j (2 or 3), opposite sign | 92 |

**Rule [cert].** In every local case the two children sit in slots of opposite sign. In the R case they sit in
the same slot index j. The child offset is never the parent offset (0/1376), so this is not "the same child
translated". The parents' R step (by ±i v_k(C')) turns into the children's L step in C_j's lattice, with a sign
flip of the slot.

Candidate lemma (R→L) [open]:
- Hypothesis: X and Y = X + (right-lattice step of C') are R-adjacent pieces of circle C'.
- Conclusion: for the appropriate j (fixed by the direction k), X.T_j^s and Y.T_j^-s are left-lattice adjacent
  pieces of C_j.

This is a finite symbolic identity in the Def. 7.1 offsets. Its slope half should be L27's endpoint identity
(E_L27) a_0i(C) = A_{C_i} v_0i(C) (Lemma 5.1, CH.md sec. 6), which converts an R pair of C into an L-type pair of
C_i. An analogous (S→L) table is needed for the S case.

These two cover 60% of junction witnesses. The other 40% are non-local (sec. 2.4): they need either iterating the
rule through R/S chains of ancestors, or the case Q_i = B or C.

### 2.8 (UA) at L27's (CC) triple-point corners [cert c <= 300]

Script `cc_split.py` (log `cc_split_300.log`, PASS). It uses L27's builders read-only (`lines/L27/boundary_check.py`:
`full_world`, `Gp`, via L24's `l24common`) and re-implements the lattice test of `corner_check.py`.

**Setting.**
- T is the canonical tile of a generic C, and x a convex corner of T (T owns s0) that is a triple point: N_a owns
  two outside squares sa1, sa2, and N_b owns one.
- Exits: y1 lies between sa1 and sa2 (the JC-type exit) and y2 lies between N_a's and N_b's squares.
- A split child of N_a is a piece of N_a's hierarchy that owns exactly one of sa1, sa2 while its parent owns both.
- A chain pair is (R, P): R on S's tower owning s0, P in T's world with y ∈ T(P), the two footprints sharing a
  vertex, P = R + v with v in the lattice and slope A v.

| exit y1, 1152 configurations | count |
|---|---|
| some split child of N_a is a chain partner | **1152 / 1152** |
| exactly one split child is a partner, and it owns the square edge-adjacent to s0 | 1152 |
| R for that pair lies strictly below S: depth 1..8 below S (1: 160, 2: 288, 3: 296, 4: 200, 5: 112, 6: 64, 7: 24, 8: 8) | 1152 |
| the split partner is a unit piece | 1152 |
| other partners also exist, owning both sa1, sa2 (c > 1: CH's (END) cross pair {U, V}) | 792 |
| the split child is the only partner | 360 |
| the shallowest-R pair (CC's choice) uses the split child | 360 |
| R = T works (T and N_a are Lemma 10.1 neighbours) | 1152 (trivial) |

At y2 the partners lie in N_b (all 1152), and in 208 cases also in N_a, at depths 1..7. y2 is not a (UA)
configuration.

**Answers to the orchestrator.**
1. *Is CC's across-piece always the split child?*
   - Not CC's chosen one: that is the split child in only 360/1152.
   - But a split-child partner always exists, with R strictly below S. So (UA) holds at every triple-point
     y1 exit to c = 300.
   - In 792 configurations CH's c > 1 cross pair {U, V} (V owning both of N_a's squares) is a second,
     different chain.
   - In JC such "owns both" partners never occur (every JC witness is a split child, sec. 2.1). That is
     consistent with sec. 2.6: in C0's world a piece of A owning both of A's squares at x is not in the chain
     through y.
2. **(UA), common statement** [cert for JC to 300 and for CC triple-point y1 exits to 300; open as a theorem]:

   > Let x be a triple point of a top-level configuration: U owns one square s0 at x, V owns two squares at x, and
   > the third piece owns the fourth. Let z be the exit between V's two squares, and P the split child of V's
   > tower at x owning the square edge-adjacent to s0. Then some piece R on U's tower owning s0 is left-lattice
   > adjacent to P (one Lemma 0 step).

   - JC: U = B (or C), V = A, top level = T0's level-1 subtiles.
   - CC triple points: U = T, V = N_a, top level = T and its Lemma 10.1 neighbours.
3. *CH coverage.* (UA) covers exactly CH.md 2.3's case "T owns 1 square s0, N_a owns 2, N_b owns 1", at exit y1:
   - When (T, N_a) has c > 1, CH already has the (END) pair. (UA) gives a second, unit chain.
   - In the 360 configurations where the split child is the only partner, (UA)'s pair is a unit pair. This is the
     count of CH's "(T, N_a) with c = 1" exits, which CH covers by (U'), one of its two open inputs. I matched
     counts, not the sets. If the sets agree, proving (UA) discharges (U') at that exit.
   - (UA) says nothing about y2, the case "T owns 2", or two-tile points (CH 2.1, 2.2).
4. *The 120 JC pairs whose only witness is Q = B/C.* (UA) as stated covers them, because U's tower includes U
   itself.
   - In CC the analogous clause R = T is trivial and useless for SG (T and N_a are world neighbours), and
     (UA) holds there with R strictly below S anyway.
   - In JC, R = U = B is not trivial: A and B are not world neighbours (sec. 2.6).
   - If a single statement must also serve SG, it needs "R strictly below the top piece" for CC, and must
     allow R = U for JC. So it needs a top-tile clause, R = U allowed, which carries content only in the
     C0-subtile setting.

### 2.9 Slope half of the local R step vs (E_L27) [cert c <= 300]

Scripts `eid_check.py` (log `eid_check_300.log`) and `jc_slope.py` (log `jc_slope_300.log`).

**Setting.** Take the 736 local R cases of sec. 2.7: the parents (A', Q') are R-adjacent pieces of circle C'.
Write the parents' step as (e v_0k(C'), e a_0k(C')). The children (P_i, Q_i) are C_j pieces one L step
apart. Child L-adjacency needs Δslope = A_{C_j} Δcent. Split the defect into:
- D1 = e (a_0k(C') - A_{C_j} v_0k(C')), the parent term;
- D2 = (slot slope offset difference) - A_{C_j} (slot centroid offset difference), the Def. 7.1 slot term of
  (T_j^s, T_j^-s).

| statement | count |
|---|---|
| a_0k(C) = A_{C_j} v_0k(C) over all tile circles C <= 300 and index pairs: holds iff k = j | 1304/1304 (k = j), 0/2608 (k ≠ j) |
| local R cases with k = j | 0 / 736 |
| D1 = 0 | 0 / 736 |
| D2 = 0 | 0 / 736 |
| D1 + D2 = 0 (child L step) | 736 / 736 |
| slot offset difference is ±v_m0 or ±v_0m of C' | 0 / 736 |

**Reading.**
- The R direction of the parents is never the slot index of the children (k ≠ j always).
- So the parent term is not killed by (E_L27), which is the k = j identity. It is cancelled by the Def. 7.1
  slot offsets.
- In the basis (v_j0, v_0j) of C', the slot offset difference has rational coefficients depending on the
  quadruple (e.g. (∓3/5, ∓1/5), (∓5/13, ∓1/13), ...). It is not a single lattice vector.

**Needed identity (R→L slope) [open].** It is a relative of (E_L27):

    e (a_0k(C') - A_{C_j} v_0k(C')) + [σ(T_j^-s) - σ(T_j^s)] - A_{C_j} [o(T_j^-s) - o(T_j^s)] = 0,

where o and σ are the centroid and slope offsets of the Def. 7.1 slots of C''s canonical tile. Proving it needs
the slot offsets in symbolic form (L23's `annals_strings_sym.py` setting), then a Lemma 5.1 computation like the
proof of (E_L27). It does not reduce to (E_L27) alone.

### 2.10 SET CHECK: (UA) carries CH's (U') load [cert c <= 300]

Scripts `cc_split.py` (log `cc_split_300.log`) and `ua_twotile.py` (log `ua_twotile_300.log`). Both use L27's
builders read-only.

**Triple points, exit y1** (CH.md 2.3, "T owns 1, N_a owns 2, N_b owns 1"). Set against set, configuration by
configuration:

| split child is the only partner | (T, N_a) has c = 1 | count |
|---|---|---|
| yes | yes | 360 |
| no | no | 792 |
| yes | no | 0 |
| no | yes | 0 |

So the 360 configurations are **exactly** CH's "(T, N_a) with c = 1" exits, the ones CH covers by (U'). There,
(UA)'s pair is the unit split child of N_a owning the square edge-adjacent to s0, paired with a unit on S's tower.
(UA) at these 360 is the (U') instance CH uses.

**Two-tile unit-direction points** (CH.md 2.2). (UA) as stated needs a triple point, so these are not (UA)
configurations. The split-child form still holds there:
- **1-3** (T owns s0, T' three squares): for each square of T' edge-adjacent to s0, the split child of T''s tower
  owning it is a unit and a chain partner of a piece of T's hierarchy owning s0 (on S's tower by (H)): 2912/2912.
  That is CH's count of 1-3 (configuration, exit) pairs. Each exit y is a corner of that edge-adjacent square.
- **2-2**: for every subtile S of T at x, some split child of T' is a chain partner of a piece on S's tower
  owning a square at x: 2344/2344, CH's 2-2 count (1624 with S owning both of T's squares, 720 with S owning one).
  Of T''s two split children, only the unit one works. The non-unit one has no partner (1984 vs 1984, each side).
  So "every split child is a partner" is false at 2-2, and "some split child" is true.

**Reading.**
- At every configuration where CH uses (U') (to c = 300), the needed unit pair is a split-child pair: the first
  piece of the across tile's tower at x owning a single one of its squares, which is already a unit, together
  with a piece on S's tower.
- So (U')'s load in CH moves onto one split-child statement. (UA) covers the triple-point case, and its
  two-tile analogue (UA2), with "some split child" at 2-2, covers 2.2.
- Caveat: at these points the split child is a unit, so (UA)/(UA2) there say the same as (U') at those pairs.
  The gain is one uniform statement (descent to the split), not a weaker hypothesis. It helps only if (UA) gets a
  proof that does not go through (U').

### 2.11 Centre form of (E) (R13-9)

At the c4 = 0 centre, only one of the two split children of A' is a witness (104/104, sec. 2.1). So the reduction
of sec. 2.2 uses:

**(E-centre)** for at least one i ∈ {1, 2}, the Lemma 0 translate of the split child P_i owning s_i + e is a piece of
the hierarchy.

JC at the centre needs only one witness per (x, y), so JC(centre) ⟸ (E-centre) by the proof of sec. 2.2, unchanged.
[cert c <= 300: (E-centre) holds at all 104 centre pairs, with exactly one i working.] Which i works is not yet
characterised [open].

### 2.12 The split is always a same-sign Ford seam end; (E) becomes a Ford statement [cert c <= 300]; symbolic (R→L) [proved, generic]

Scripts:
- `jc_ford.py` (log `jc_ford_300.log`): type of A', seam-end sign, shape of the step;
- `jc_rtype.py` (log `jc_rtype_300.log`): local R steps by quad type and parent roles;
- `rl_sym.py` (log `rl_sym.log`): symbolic, importing L23's `annals_96sym.py` read-only.

**1. The split piece is Ford, and x is a same-sign seam end** [cert]:

| statement | junction witnesses | centre witnesses |
|---|---|---|
| A' (the piece where A's two squares at x split) is a **Ford** tile (a line among its parents) | 2304 / 2304 | 104 / 104 |
| the two split children carry the **same** sign (a same-sign Ford seam end, in L24/L27's terms) | 2304 / 2304 | 104 / 104 |
| A' = A itself | 832 | 104 |
| child circle c = q^2 is a perfect square (a Ford circle p/q) | 2304 | 104 |
| Q_i - P_i is parallel to e, points out of A, and has length q_i = sqrt(c(P_i)) | 2304 | 104 |

So at every JC split:
- x is a same-sign seam end of a Ford piece A' on ∂A. These are exactly L27's N0-Ford configurations (CH.md
  7.2), where no L\* pair exists between the two halves of A'. It is also where the ghost value drops by one
  (sec. 2.6; the FD split with ε = -1 of SG.md sec. 3).
- The JC partner is the child square pushed straight across A''s side by its own side length.

In the FD-ID normal form (L23 9.6, CH.md 7.2): A' = [0, q]^2 with x = (q1, 0), exit e = (0, -1), split children
E1 = [0, q1]^2 (circle p1/q1) and E3 = [q1, q] × [0, q2] (circle p2/q2). Then
- Q_1 = E1 - (0, q1);
- Q_2 = E3 - (0, q2);

each with the Ford lattice rule ((0, -q), (-p, 0), 0), which is a Lemma 0 step.

**(E) restated (EF)** [cert c <= 300: 2304/2304, centre 104/104 for the working i]:

> At a same-sign Ford seam end x ∈ ∂A of the split piece A', each split child, a Ford square E of side r, has its
> translate E + r e (the square directly across A''s side, with the Ford rule's slope) as a piece of the C0
> hierarchy, lying in B or C.

At the centre this holds for exactly one of the two children (E-centre).

**2. The local R steps are all at Ford parents** [cert]. All 736 local R cases of sec. 2.7 have a Ford parent
circle C'. Total over local R, local S and non-local: 2304/2304 at Ford A'.

**3. Symbolic (R→L) for generic C'** [proved, as identities in L23's {v21, v32} basis; `rl_sym.log`]. For a generic
proper quadruple (C0; C1, C2, C3), with C3 a parent of C2 a parent of C1 (L23's normalisation):
- T1^± of X and T1^∓ of X + (∓v_02, ∓a_02) are L-adjacent C1 pieces, by ±(v(C3,C1), a(C3,C1));
- T1^± of X and T1^∓ of X + (±v_03, ±a_03) are L-adjacent, by ±(v(C2,C1), a(C2,C1));
- T2^± of X and T2^∓ of X + (∓v_01, ∓a_01) are L-adjacent C2 pieces, by ±(v(C3,C2), a(C3,C2)).

The rule: the R direction k ≠ j, and the child L step uses the third parent C_m. That agrees with the data's
k ≠ j and with sec. 2.9's D1 + D2 = 0. Slot T3, and T2 with k = 3, would need parents of C3 (resp. C1 as a parent of
C2), which are not in the configuration. No identity is claimed there.

**Consequence.** The generic (R→L) identities are proved, but JC never uses them: A' is never generic. JC's
descent ends at a same-sign Ford seam end every time. So the right target for (E) is the explicit Ford statement
(EF), in FD-ID coordinates. Lemma 9.6 is not needed and must not be used there (it is false at Ford pieces). The
remaining question is what the C0 hierarchy looks like just across A''s side at x, from B's and C's side.

### 2.13 (EF) in normal form: what it asks of B's and C's corner towers [cert c <= 300; open]

Script `jc_across.py` (log `jc_across_300.log`).

**Normal form.** FD-ID frame of the split piece: A' = [0, q]^2 of the Ford circle p/q, x = (q1, 0) the same-sign
seam end, e = (0, -1), split children E1 = [0, q1]^2 (p1/q1) and E3 = [q1, q] × [0, q2] (p2/q2), with q = q1 + q2.
Then (EF) reads:
- B's tower at x contains the square Q_1 = [0, q1] × [-q1, 0] as a piece of circle p1/q1, with the Ford-rule slope;
- C's tower at x contains Q_2 = [q1, q] × [-q2, 0] as a piece of circle p2/q2, likewise.

Equivalently, Q_1 and Q_2 are the mirror images of A''s two split children across A''s side. The B|C seam leaves x
in direction e, so the left mirror lies in B and the right one in C.

**What the data say about that side** [cert]:
- At x, Q_i and every piece above it in B's (C's) tower own exactly one square: x is a convex corner of B (C) and
  of every piece of its corner tower down to Q_i. That is 2304/2304, except where Q_i = B or C itself (360
  witnesses with Q_i = B a unit, and 144 with Q_i = B a Ford tile, both directly under T0).
- The tower from B down to Q_i is of mixed type. Writing U unit, F Ford, D Diamond, g generic, the paths from B to
  Q_i include U, F, FU, FF, FFF, DU, DDU, gU, gF, gFU, gFF, gDU, ggU, ggF, ggDU.
- So B's side is not uniformly Ford. (EF) is a statement about **B's corner tower at a convex corner**: its
  corner pieces must include the Ford square of the Farey parent p1/q1 of A''s circle, at size q1.

**Proposed route [open].**
- L27's CORNER.md analyses exactly B's corner tower at a convex corner. There R is the C_i boundary-string tile
  owning s0, at a string end (BOUNDARY.md sec. 1, arc ends).
- (EF) would follow from: "at a junction corner x of B, B's corner tower passes through a piece of circle p1/q1
  placed as the mirror of E1".
- That needs the circle p1/q1 to be a string circle of B at that arc end. In 1296/2304 witnesses P_i's circle is
  a parent of B's circle (sec. 2.5), and otherwise a deeper ancestor (string tiles as proper ancestors).

A note on a discarded test: tangency of circles via |c2 w1 - c1 w2| = c1 + c2 is vacuous when one circle is a line
(c = 0 gives c1^2 = c1^2). So no line-tangency claims are made here.

### 2.14 (EF) in L23's REPORT 10.14 frame, and its relation to L26's (CJ)

**Frame (L23 10.14).** The Ford circle of the split piece A' has Farey parents of sizes q1 > q2, q = q1 + q2. The
line is in slot 3, and F = A' = [0, q)^2 in local squares (named by lower-left corner). The owners are:
- T2- if a, b < q2;
- T1+ if a >= q2 and b < q1;
- T1- if a < q1 and b >= q2;
- T2+ if a, b >= q1.

The seam ends are E1 = (q2, 0), E2 = (0, q2), E3 = (q1, q), E4 = (q, q1).

**Which ends.** The JC split children have the same sign (sec. 2.12), so x is **E2** (inside NE T1-, SE T2-) or
**E4** (inside NW T2+, SW T1+). E1 and E3 have mixed signs (T1+/T2-, T1-/T2+) and never occur. [cert 2304/2304,
104/104]

**Map from my earlier normal form.** In sec. 2.12/2.13 I used the CH.md 7.2 frame, with the same-sign end on the
bottom side at (q1, 0) and exit e = (0, -1). The vertex map (a, b) -> (b, q - a) sends it to L23's E2 = (0, q2), the
q1-block to T1-, the q2-block to T2-, and e to (-1, 0). E4 is the image of E2 under the frame's half-turn.

**(EF) restated.** At E2 = (0, q2), the exit is to the left. The split children are P = T1- = [0, q1) × [q2, q)
(owning NE = (0, q2)) and P' = T2- = [0, q2)^2 (owning SE = (0, q2 - 1)). The partners are:
- Q = T1- - (q1, 0) = [-q1, 0) × [q2, q), owning NW = (-1, q2);
- Q' = T2- - (q2, 0) = [-q2, 0) × [0, q2), owning SW = (-1, q2 - 1).

In L23's RIGHT-tiling column these are exactly the S-partner subtiles:
- Q = T1+ of F + (-q, q2) (local [q2, q) × [0, q1) moves to [-q1, 0) × [q2, q));
- Q' = T2+ of F + (-q, q2 - q) (local [q1, q)^2 moves to [-q2, 0) × [0, q2)).

E4 is the mirror case: Q = T2+ of F + (q, q1), and Q' = T1+ + (q1, 0) = T1- of F + (q, -q2).

> **(EF), L23 frame.** Let A' be the Ford piece at which A's tower at a JC point x (a k = 3 junction of T0, or the
> c4 = 0 centre) first separates A's two squares. Then x is a same-sign seam end E2 or E4 of A'. The S-partner
> subtiles of A' owning the two outside squares (E2: NW = T1+ of F + (-q, q2), SW = T2+ of F + (-q, q2 - q); E4:
> NE = T2- of F + (q, q1), SE = T1- of F + (q, -q2)) are **actual** pieces of the C0 hierarchy (under B and C). At the
> centre this holds for at least one of the two.

Each such partner is one Lemma 0 step from the inside piece owning the **edge-adjacent** square: NW–NE is
T1+ vs T1- and SW–SE is T2+ vs T2- at E2. This is the "adjacent" pair, not L23's "opposite" pair, which has no
relation. [cert 2304/2304. Correction, see sec. 2.16: these pairs ARE among L23's figure pairs. They are four of the six LEFT
pairs, and the L step is an identity in L23's engine.]

[cert, `jc_spartner.py 300`]:
- Q_i is S-related to A' in 2304/2304 junction and 104/104 centre witnesses.
- Q_i's actual parent is:
  - the right-lattice translate F + iλ itself (same circle as A', R-adjacent) in 736 junction witnesses (the local
    R class of sec. 2.4);
  - a different-circle S-partner of A' in 640 (the local S class);
  - unrelated to A' in the rest.

  So the translate F + iλ need not be an actual piece, but its subtile Q_i always is.

**Relation to L26's (CJ)** (DF.md). (CJ) says: an actual Ford corner configuration (a same-sign end E2/E4 whose
outside square is owned by an actual S-partner) sits at an interior junction or centre of some piece. (EF) is the
converse at the JC points: at a junction or centre where A's tower splits at a Ford piece, the S-partners owning
the outside squares are actual. Together they would be one "seam-side orientation" lemma:

> At a same-sign Ford seam end x (E2/E4) of an actual Ford piece F, the outside squares are owned by actual
> S-partner subtiles of F (the T1+/T2+ at E2, the T2-/T1- at E4) **iff** x is an interior junction or centre of
> some piece.

[cert directions: (CJ) ⇒ to c = 150 (L26); (EF) ⇐ at T0's own junctions and centre to c = 300 (here). The ⇐
direction at junctions of deeper pieces is untested.]

### 2.15 Frame check (orchestrator / L26): x is at E2/E4, not E1 [cert c <= 300]

Script `jc_frame.py` (log `jc_frame_300.log`).

**(1) Sign convention.** The "same sign" in secs. 2.12-2.14 is the subtile **slot** sign of the hierarchy builder
(`kids()`: sign "+-"[j % 2] over the Def. 7.1 slot order of ref8's `subs`). It is not the FD-SG/ghost orientation.
I did not separately certify that ref8's slot order matches L23's T_i^± labels. That is why (2) below uses a
label-free test.

**(2) Which end, label-free.** L23's 10.14 relation column distinguishes the ends without labels. Take the RIGHT-tiling
(S-partner) owner of an outside square and the inside piece owning the diagonally **opposite** square:
- E1: one pair is L and the other S;
- E3: one pair is S and the other L;
- E2/E4: **none** for both.

In my witnesses Q_i is that S-partner owner (sec. 2.14), and its relation to the inside piece owning the opposite
square is:

| c(A') | witnesses | relation of Q_i to the opposite inside piece |
|---|---|---|
| > 4 (in L23's 10.14 range) | 1280 junction + 104 centre | **none**, all of them, so the E2/E4 pattern |
| = 4 (q = 2, q1 = q2 = 1; outside 10.14's range c > 4, where E1..E4 degenerate) | 1024 junction | none |

So x is a same-sign end, **E2 or E4**, by a test that does not use labels. JC does not sit at E1/E3.

**Where "x = (q1, 0) on the bottom" came from.** That was CH.md 7.2's frame, which is NOT L23's frame with q1 and q2
renamed:
- in CH 7.2 the bottom-left block is the q1-square E1 = [0, q1]^2, and the bottom-right block is the q2-square
  E3 = [q1, q] × [0, q2];
- in L23 10.14 the bottom-left block is the q2-square T2-.

The two frames differ by the rotation (a, b) -> (b, q - a) on vertices. It sends CH's (q1, 0) to (0, q2) = **E2**,
CH's q1-block to T1-, and CH's q2-block to T2- (sec. 2.14). Reading CH's (q1, 0) in L23's frame with only q1 and q2
swapped puts it at E1. That reading is wrong.

**(3) Mirror squares at all levels or only the first** (orchestrator's tabulation). Let P_i's corner tower at x be
P_i and its descendants owning s_i. These are anchored squares at the corner x (Fact 1 of CH.md 7.2). For each level
D, I asked whether D + r(D) e (the mirror square, same circle, one Lemma 0 step) is an actual piece of the C0
hierarchy:

| tower levels | pattern (level 0 = P_i) | junction | centre |
|---|---|---|---|
| 1 | Y | 1584 | 56 |
| 2 | Y . | 640 | 40 |
| 3 | Y . . | 80 | 8 |

**Only at the first level.** The mirror of P_i is actual, and the mirror of every deeper corner square is not. So
B's corner tower is not a mirror image of A''s below the split. (EF) is a one-level statement about the split
children only.

### 2.16 The two Lemma 0 steps of (EF) are L23 figure identities [proved in L23's engine; Ford instance: see caveat]

Script `ef_sym.py` (log `ef_sym.log`). It imports `lines/L23/annals_96sym.py` read-only and evaluates
`relations(R_i^t, T_i^±)` for all same-circle pairs.

At E2 the partners are T1+ and T2+ of right-lattice translates of F. In L23's notation (e.leftdecomp) these are the
R_i^t. The step Q_i - P_i runs along e, by the child's own size, which is the line-parent direction (sec. 2.12), so the
L step must be via the line parent C3. The engine gives:

| end | pair (partner, inside piece) | engine relation |
|---|---|---|
| E2, NW-NE | (R11 = T1+ - v_02, T1-) | **L (P = C3)** |
| E2, SW-SE | (R20 = T2+ + v_01, T2-) | **L (P = C3)** |
| E4, NE-NW | (R22 = T2- - v_01, T2+) | **L (P = C3)** |
| E4, SE-SW | (R13 = T1- + v_02, T1+) | **L (P = C3)** |

The other L pairs of the same subtiles go via C2: (R10, T1-) and (R12, T1+). All other (R_i^t, T_i^±) pairs have no
relation. These six are exactly L23's list of LEFT figure pairs (REPORT 10.10).

**Status.**
- The four (EF) steps are identities in L23's engine, i.e. consequences of Lemma 5.1 (a)-(c) and the Def. 7.1 /
  e.leftdecomp placements, for a proper quadruple in L23's normalisation (C3 a parent of C2, C2 a parent of C1).
- For the Ford A' of JC, C3 is the line (10.14: "line in slot 3, Annals' normalisation C1 = q1-circle, C2 = q2-circle").
- **Caveat.** I have not checked myself that the engine's Lemma 5.1 rules and placements hold verbatim with a line
  in slot 3. L23 REPORT 9.6 identifies the Ford tile with its Def. 9.3 subtiles symbolically, and that is the citation
  this needs.
- So: [proved] for generic quadruples; at Ford A', [proved given L23 9.6's identification] and [cert 2304/2304].
- The matching of each JC partner to the specific R_i^t is by the step direction (along e = the line direction) and
  the C3 relation. It is not a separate per-witness label check.

### 2.17 (EF) at junctions of deeper pieces [cert c <= 150, depth <= 2]

Script `jc_deep.py` (log `jc_deep_150.log`). Every piece X of T0's hierarchy down to depth 2 is treated as a top tile.
Its own junctions (k >= 3 points of its subtile web) and its centre (when c4(X) = 0) are taken in the C0 world:
partners are searched among all actual pieces of C0's hierarchy.

| X | junctions | centres |
|---|---|---|
| generic, depth 0 (T0) | JC 352/352. Split piece Ford, same-sign; every split child a witness and every witness a split child | JC 48/48; Ford same-sign split; 1 of 2 split children a witness |
| generic, depth 1 | JC 416/416. Same split structure (2/2 or 4/4 split children are witnesses, all witnesses split children) | JC 80/80; same as T0 |
| generic, depth 2 | JC 256/256. Same | JC 64/64; same |
| Ford, depth 1 / 2 | JC 272/544 and 576/1152; split piece Ford same-sign wherever a split exists, but only some splits have partners | **0/640, 0/2944** |
| Diamond, depth 1 / 2 | (k > 3 points: 128, 256) | **0/80, 0/192** |

(Counts like 4/4 and 6/6 occur where several branches of A's tower each split. They are summed over branches.)

**Reading.**
- At every generic piece, at every depth tested, the junction and centre picture is identical to T0's.
- The descent along the two-square subtile's tower ends at a same-sign Ford seam end.
- The split children are the witnesses, and their S-partner subtiles across the side are actual pieces of the C0
  hierarchy.
- So (EF) is **level-independent for generic X**, which supports one induction on depth.
- At Ford and Diamond X it fails, exactly as SG fails at FD tiles (sginherit). The generic hypothesis is used at the
  top piece only.

**(EF) stated on its own (the ⟸ direction).** *Superseded wording:* an earlier version of this section proposed an
iff (SO) with L26's (CJ). **That iff is false.** L26 (DF.md sec. 5.1, eed3c0e) found that the "generic X" form of the
(CJ) direction fails at 22,848 of 58,464 configurations (c <= 150). Every failure is at a k = 3 junction of a
**Ford** X, with F on the tower of X's subtile that owns exactly F's two squares at x. The consistent pair of
statements is:
- (CJ), L26's: actual S-partner at E2/E4 ⇒ x is a junction or centre of some generic **or Ford** piece X [cert];
- (EF), mine, as a stand-alone statement:

> **(EF)** Let X be a **generic** piece, x a k = 3 junction of X (or its centre when c4(X) = 0), A the subtile owning
> two squares at x, and F the first piece on A's tower at x that separates them. Then F is Ford and x is a same-sign
> seam end E2/E4 of F. The S-partner subtiles of F owning the two outside squares are actual pieces of the C0
> hierarchy (for the centre: at least one of them).

[cert: T0 junctions to c = 300, and junctions of generic pieces to depth 2 to c = 150.] Below, "(SO)(⇐)" in secs.
2.19-2.23 means this (EF).

### 2.18 L27's recursive corner-tower rule on the JC witnesses [cert c <= 300, circle sequence only]

Script `jc_cornerrec.py` (log `jc_cornerrec_300.log`). Starting at Y = B (the level-1 subtile owning s_i + e):
1. Classify x in Y's **own** tiling. The lattice translates of Y owning the other squares at x decide two-tile vs
   triple.
2. Take the direction circle(s) C_i of those translates with c_i > 1 (else any).
3. Step to the first actual piece of circle C_i on B's tower owning s_i + e.
4. Repeat until Q_i is reached.

| case | steps (classification at each level) | reaches Q_i |
|---|---|---|
| junction, Q_i = B (no step) | - | 504 |
| junction | two-tile | 744 |
| junction | triple | 472 |
| junction | two-tile / two-tile | 200 |
| junction | two-tile / triple | 184 |
| junction | triple / triple | 184 |
| junction | two-tile ×3 | 16 |
| **total junction** | | **2304 / 2304** |
| centre | two-tile, then stuck | **0 / 104** |

**Junctions.**
- L27's rule, with the direction chosen in each piece's own frame, reproduces B's corner tower down to the JC
  partner Q_i at every witness. That takes at most 3 levels.
- Only the circle sequence is tested here. That each step lands on the right square (L27's P_k / arc-end formula) is
  implied by the actual piece owning s_i + e, but the closed-form positions were not compared.

**Centre.** After one step the tower piece Y is a Ford tile (e.g. c = 9) owning **two** squares at x, and its only
neighbour direction at x is the **line**, which has no tiles. So x is not a convex corner of Y, and the rule has
nothing to step to. The centre needs the Ford layout (L23 10.14 / CH.md 7.2 Fact 1) at that step instead of the
string rule.

### 2.19 Proof sketch of (SO)(⇐) for generic X, with status per step

Setting: X a generic piece, x a junction of X (or its centre when c4(X) = 0), A the subtile of X owning two squares
s1, s2 at x, y = x + e the exit. Claim (SO)(⇐): A's tower at x first separates s1, s2 at a same-sign Ford seam end
(E2/E4) of a Ford piece A', and the S-partner subtiles of A' owning s1 + e and s2 + e are actual pieces.

**Step 1 [proved; nesting of pieces + Def. 7.1].** Every piece Y on A's tower at x owns s1 or s2, contains x in its
footprint, and does not contain y (y ∉ T(A)). As long as Y owns both, x is a boundary vertex of Y where Y owns
exactly two squares. The first split happens at the first Y whose decomposition seam ends at x on ∂Y.

**Step 2 [cert; open as a proof]. The first split is at an FD piece, never at a generic one.**
- Data: 2304/2304 at T0's junctions (c <= 300), and all generic X to depth 2 (c <= 150, sec. 2.17).
- **The obvious reason is false.** "Generic tiles split only at triple points of their world" fails:
  `gs_check.py 300` (log `gs_check_300.log`) finds 576 seam ends of generic tiles at two-tile points.
  - For comparison, Ford tiles split **only** at two-tile points (752: the four ends E1..E4, each with one outside
    tile), and Diamond tiles only at triple points (40).
  - So the type of x in Y's world does not separate generic from Ford splits. The reason must use where x sits
    relative to A's position inside X.
- **An explanation that is not admissible as a proof.** Write dev(Y) = G_Y(y) - g(y).
  - The tower lemma (SG.md sec. 3) keeps dev constant at generic steps. That is [proved given SG for smaller
    generic circles and the FD one-owner clause, R13-5].
  - L24's FD cross table changes dev only at same-sign Ford splits, by -1 [cert / FD-SG].
  - dev(A) = 1 [cert] and dev(P_i) = 0 [⟸ JC] would then force exactly one same-sign Ford split.
  - But dev(A) = 1 at x is (LB)-type content for C0, on R13 sec. 5.2's forbidden list, and dev(P_i) = 0 is what JC
    is used to prove. So this is circular. It explains the data and proves nothing.

**Step 3 [cert; open]. The FD split is Ford and same-sign (E2/E4), never Diamond and never E1/E3.**
- Data: 2304/2304 Ford; same-sign by slot labels and by L23's label-free relation test (sec. 2.15).
- Diamond tiles split only at triple points of their world (above). If one could show that x is a two-tile point
  in the world of the first FD piece on A's tower, Diamond would be excluded [open]. E1 vs E2 needs an orientation
  argument [open].

**Step 4 [open; this is (EF)].** The two S-partner subtiles across A''s side are actual pieces of the C0 hierarchy
(under B and C). B's side of this is L27's string recursion (sec. 2.18, [cert] at all junctions).

**Step 5 [proved, given L23 REPORT 9.6 for the line in slot 3; the slot-3 check is with L24].** Each S-partner
subtile is one Lemma 0 step from the split child owning the edge-adjacent square. These are the figure identities
(R11, T1-), (R20, T2-), (R13, T1+), (R22, T2+), sec. 2.16. Then JC follows by sec. 2.2.

**Induction on depth?** Steps 1 and 5 are uniform in X. Steps 2-4 are where an induction would act. Since generic
pieces on A's tower never split at x (step 2), the descent passes through generic Y with x a two-square boundary
vertex of Y. There SG(Y) (a smaller generic circle, admissible) applies in its split-free one-owner form only. SG
gives values at y; it does not give the location of the split or the existence of partners. So I see no way for SG
alone to carry steps 2-4. They need a positional statement about where A's two-square vertex x sits in the Ford
pieces of A's tower, of the same kind as L26's (CJ) and L27's string positions.
**Status: (SO)(⇐) is reduced to steps 2-4, all [cert], none proved.**

### 2.20 Step 3, Diamond exclusion: reduced to (W2) [cert], with (DS) [proved, L24]

Script `jc_firstfd.py` (log `jc_firstfd_300.log`).

| tower from A down to the split piece A' (g generic, D Diamond, F Ford) | junction witnesses |
|---|---|
| F (A' = A) | 832 |
| gF | 736 |
| FF | 208 |
| ggF | 128 |
| DF | 128 |
| gDF | 96 |
| DDF | 64 |
| gDDF, DDDF, DDDDF | 32 each |
| DDDDDF | 16 |
| centre: F | 104 |

[cert] For **every** piece Y on the tower from A down to A', x is a **two-tile** point of Y's own world: exactly one
lattice translate of Y owns the other squares at x (2304/2304 junction, 104/104 centre).

- Diamond pieces do occur above the split (in 400 junction witnesses), always as one-owner steps, never splitting.
- Ford pieces can too (FF: the first Ford piece does not split, the second does).

**Diamond exclusion** [proved given (W2)]:
- (W2) x is a two-tile point of the world of every tower piece above the split [cert, above; L27 is asked to prove
  it from the layouts];
- (DS) a Diamond tile's decomposition seam meets its boundary only at triple points of its world. **[proved]** by L24
  for all Diamond k (z3, 0a5086d, `lines/L24/dsz3.py`). Consistent with `gs_check.py 300`: 40/40.

Given (W2), no Diamond piece on A's tower can split at x.

**Generic exclusion stays open.** Generic tiles do have seam ends at two-tile points (576, sec. 2.19), so (W2) does
not exclude a generic split. Why the generic pieces on A's tower (the g's above) never have their seam end at x is the
remaining positional question of step 2.

### 2.21 L27's Lemma CT, position by position, at the JC partners [cert c <= 300]

Script `jc_ct.py` (log `jc_ct_300.log`). It runs entirely in L27's framework: `boundary_check.py` builders, read-only.
The `string()` / `tile_at()` / level step of `lines/L27/corner_tower.py` are nested in its `main()`, so I copied them
verbatim, with the one change that the level step returns its predicted (circle, translation). At each T0 junction
and each of B, C (square s0):
- P = A's split child at the square edge-adjacent to s0;
- Q = the piece of B's hierarchy owning s0 that is lattice-related to P (the JC partner);
- the CT chain of B = the level step iterated from B's canonical frame, with translations accumulated, until a unit
  or Ford/Diamond circle.

| case | count | result |
|---|---|---|
| Q = B (no step) | 504 | - |
| B is Ford (576) or Diamond (232): CT does not apply | 808 | Q is a square anchored at x (CH 7.2 Fact 1 shape), 808/808 |
| B generic: every CT-predicted piece is an actual piece of B owning s0 (CT2) | 992 | **992/992** |
| of these, Q **is** the CT chain's terminal piece (chain length 1: 520; length 2: 48) | 568 | positions match exactly |
| of these, the chain ends at a unit/FD piece and Q lies below it, anchored at x (CT4 + Fact 1) | 424 | 424/424 |

So on B's side, L27's closed form plus Fact 1 locates the JC partner exactly at every junction:
- Q is either the terminal piece of the CT string recursion, or an anchored corner square below its Ford/Diamond
  terminal.
- Whenever Q is on the CT chain at all, it is the terminal piece.

**Division of labour (orchestrator).** L27 takes B's side (the terminal circle). I take A's side (the descent to the
same-sign Ford split). (EF) is then the statement that the two meet:
- the circle of Q, namely the CT terminal or an anchored square below it, equals the circle of A''s split child
  (one of the two Farey parents of A''s Ford circle);
- Q sits at the mirror square.

### 2.22 Step 2, generic exclusion: reduced to a positional statement (F1)

Scripts `gs2_check.py` (log `gs2_check_300.log`, all generic tiles) and `jc_gx.py` (log `jc_gx_300.log`, the JC
towers).

**Setting.** x is a boundary vertex of a generic tile Y where Y owns two squares and x is a two-tile point of Y's
world (one translate Y + v_j owns the other two; this is (W2) for the JC towers). Let C_i be the parent circle of
direction j, so that Y's boundary at x is covered by Y's C_i boundary string (Lemma 9.7).

**Lemma (one-piece ⇒ no split) [proved].** If a single piece Z ≠ Y of Y's hierarchy owns both of Y's squares at x,
then x is not a seam end of Y.

*Proof.* Z's level-1 ancestor in Y's hierarchy is a subtile of Y owning both squares. []

**Dichotomy over all generic tiles** [cert c <= 300, `gs2_check.py`]:

| | one C_i piece owns both | two different C_i pieces |
|---|---|---|
| no split | 5944 (all c_i > 1) | 1848 (c_i = 1: 1624; c_i > 1: 224) |
| split (seam end) | **0** | 576 (c_i = 1: 360; c_i > 1: 216) |

So every seam end of a generic tile at a two-tile point lies **between two consecutive C_i string tiles** (or between
two unit pieces in a unit direction). The converse fails: 1848 such points do not split.

**At the JC towers** [cert, `jc_gx.py 300`]: at every generic piece Y on A's tower above the split (1120 instances),
the direction circle has c_i > 1, exactly one C_i piece Z of Y's hierarchy touches A's squares, Z owns **both**, and
Z lies on A's tower below Y.

So **generic exclusion ⟸ (F1)**:

> (F1) At a JC point x, for every generic piece Y on A's tower that still owns both of A's squares, x is a two-tile
> point of Y's world in a direction i with c_i > 1, and x lies inside a single C_i boundary-string tile of Y: one
> C_i piece owns both squares.

(F1) also drives the descent. The C_i piece Z is the next generic-or-FD piece on the tower whose circle is a parent of
Y's, and the question repeats at Z until the circle is Ford or Diamond. In STRINGS terms: x is never at a joint
between consecutive tiles of the C_i string, and never on a unit-direction arc.

**What (F1) needs [open].** A reason why x is interior to a string tile. Candidate: in the STRINGS closed form
P_k = R^- + (k, ⌈qk/p⌉), the boundary vertices of ∂Y at joints between P_k and P_{k+1} form an explicit set. One would
show that x, as the image of a junction of the generic top piece X under the placements along A's tower, never lands
on that set. The top step (Y = A, x a k = 3 junction of X) is the base case. L27's corner analysis is the B-side
analogue (CT1: exactly one interior string tile contains s0).

### 2.23 (F1) at the base case Y = A, located by L27's closed form [cert c <= 300]

Script `jc_base.py` (log `jc_base_300.log`). It uses L27's `ct_predict` (lines/L27/corner_tower.py) read-only, in A's
canonical frame. k is the neighbour index of A's world owning the other two squares at x; (W2) says it is unique. For
each of A's two squares s, `ct_predict(q_A, k, s)` returns the C_i string tile P_j containing s.

| junctions (one A each) | count |
|---|---|
| A Ford/Diamond (F1 not applicable at Y = A) | 656 |
| A generic: **the same string tile P_j owns both squares** (c_i > 1) | **496 / 496** |
| of these, P_j is an end interior tile (j = 1 or n - 1) | 472 |
| of these, P_j is a middle tile (2 <= j <= n - 2) | 24 (n = 4, j = 2: 8; n = 5, j = 2, 3: 16) |

String lengths n run from 2 to 7.

**Reading.**
- (F1) holds at the base case by L27's closed form [cert]: x lies inside one interior tile of A's C_i string,
  never at a joint.
- Unlike CT3 (a triple-point corner sits in the 2nd or 2nd-to-last tile), the index is **not** pinned to the ends.
  24 base cases sit in middle tiles. So a proof cannot be "x is an arc end". It has to show directly that x is not a
  joint vertex of the string on ∂A.

**What a proof of (F1) at the base must show [open].**
- In A's world, x is a two-tile point between A and one neighbour N = A + v (W2). The joint vertices of A's C_i
  string on ∂A are the boundary vertices where consecutive P_k, P_{k+1} meet. They are an explicit set from the
  closed form P_k = R^- + (k, ⌈qk/p⌉) and the canonical C_i tile's corners.
- (F1) at the base says the k = 3 junctions of X on ∂A avoid that set.
- The natural link: x is where the B|C seam of X meets ∂A. A joint of A's string at x would make x a seam end of A's
  own world at the same vertex. Whether the two seam systems (X's level-1 seams and A's string joints) can share a
  boundary vertex is the precise positional question.

**Addendum (same script): the neighbour's side** [cert c <= 300]. In A's world let N = A + u be the tile owning B's and
C's squares at x (W2). Using `ct_predict` in direction -u, N's two squares at x also lie in **one** string tile of N:
496/496, at every base case where A's two squares lie in one tile of A.

So at the base, the C_i-level tiling of A's world has exactly **two** tiles at x: U ⊂ A owning A's two squares, and
V ⊂ N owning the other two. x lies in the relative interior of the edge U|V, not at a vertex of the C_i tiling.
(F1) at the base is therefore equivalent to:

> (F1-base) A k = 3 junction x of a generic X, with A generic, is not a vertex of the parent-level (C_i) tiling of
> A's world. It is interior to an edge of that tiling.

The descent then repeats inside U, whose own world is the C_i tiling, where x is again a two-tile point (U vs V).
At every generic level the same "edge-interior, not vertex" property is what keeps the two squares together
(sec. 2.22). At the Ford level the edge-interior point is a same-sign seam end E2/E4 of the Ford tile, and the split
happens there.

**Open.** Why a k = 3 junction of X (where the B|C seam meets ∂A) never lands on a vertex of A's world's C_i tiling.
Note that x **is** a vertex of X's own level-1 tiling (three subtiles meet there). So the claim is that the B|C seam
end does not continue into A's world as a C_i-tiling vertex. The B|C split is invisible in A's world, consistent with
BOUNDARY.md sec. 3 (s_B and s_C belong to one neighbour tile N there).

### 2.24 (F1) as an induction over circles: the position sets Ω(C) [cert c <= 300]

Script `f1_omega.py` (log `f1_omega_300.log`). It uses L27's `ct_predict` read-only.

**Ω(C)** = the canonical positions (x in the frame of the canonical tile T_C, with the neighbour index k of T_C's world
at x) at which a JC point occurs with A of circle C. Data: T0 junctions, generic C0 <= 300, A generic.

| statement | count |
|---|---|
| base cases | 496 |
| distinct (C, x, k) | 336, over 116 circles |
| points per circle | 2 (64 circles) or 4 (52 circles); always in pairs symmetric under x - c_T ↦ -(x - c_T), u ↦ -u |
| x is exactly the midpoint of cent(A) and cent(N) | 24 of 336 only. Ω has no simple centroid formula |

**Closure under the descent.** For each base case let U = (C_i, t) be the string tile owning both of A's squares, and
x_U = x - t:

| U | count | result |
|---|---|---|
| generic | 32 | x_U is a two-square two-tile boundary vertex of T_U, and **(C_i, x_U, k_U) ∈ Ω(C_i)**: 32/32 |
| Ford | 408 | x_U is a seam end of U (the split), 408/408 |
| Diamond | 56 | x_U is not a seam end (a one-owner Diamond step, as (DS) requires), 56/56 |

**Reading: (F1) becomes a statement about canonical tiles only.** A JC position in a generic circle C maps, after
one string step, to a JC position of the string circle C_i: the same kind of point, intrinsic to C_i, with no
reference to X. This suggests the induction:

> (P) For every generic C and every (x, k) ∈ Ω(C): (i) one C_i string tile U of T_C owns both squares at x; (ii)
> if C_i is generic, (x_U, k_U) ∈ Ω(C_i); if C_i is Ford, x_U is a same-sign seam end of U; if C_i is Diamond,
> x_U is a one-owner point and the descent continues.

(P) for all C implies (F1) at every level, hence generic exclusion, given a base case from Def. 7.1. [cert c <= 300 as
tabulated; Diamond continuation not traced further here.]

**What is still needed [open].**
- An intrinsic description of Ω(C) that does not go through X, so that (P) can be proved per circle.
- Ω(C) is small (2 or 4 points) and centrally symmetric. Natural candidate: the images under the canonical
  placements of the k = 3 points of C's children's level-1 webs, i.e. a fixed finite set of vertices of T_C
  determined by Def. 7.1 at C's child slots. Writing it down needs Def. 7.1 at vertex level, not just centroids. That
  is where the symbolic engines (centroid/slope level) stop.

### 2.25 Option (b), the vertex-level description of Ω(C): where it stands

Same script, `f1_omega.py` (log `f1_omega_300.log`, rerun with the two tests below).

**1. No local marker of x in A's own world** [cert, 496/496]. Let N = A + u be A's world neighbour at x. B's and C's
squares at x lie in **one** level-1 subtile of N, so x is not a seam end of N. Combined with sec. 2.23, at x the
world of A shows two tiles at every level considered, with no seam ending there. So Ω(C) has no description purely in
terms of T_C's own tiling (seam ends, string joints, centroid midpoints all fail). It is characterized through X.

**2. What x is in X: the common vertex of a Lemma 7.3 touching triple** [cert, 496/496]. (A, B, C) is a triple of
pairwise touching subtiles of X, and x is their unique common boundary vertex. By circle relations:
- 256: two members share a circle and the third is a parent circle (T4 type: (T0, T0 + v, T_i));
- 240: three distinct, mutually parent-related circles (T5 type: (T0, T_i, T_j)).

This matches L23 REPORT 11.5 (P1/P2): every triple of X's subtiles is an exact T4/T5 instance for a smaller quadruple.
So:

> Ω(C) = { common vertex of a T4/T5 touching triple of Lemma 7.3 in which the C-tile owns two squares at that
> vertex }, read in T_C's frame.

**3. Consequence for a proof of (P).**
- Lemma 7.3 asserts that the common vertex of a touching triple exists and is unique. It does **not** give its
  position in closed form: positions are vertex-level, and Annals obtains them only through Lemma 6.1 and the
  induction of Thm 7.4. The centroid/slope engines (96sym, strings) cannot express them.
- The closure of sec. 2.24 then says: the C_i string tile U of the two-square member owns both squares, and in U's
  frame x is again such a common vertex (32/32 generic; Ford: the split, 408/408; Diamond: one-owner, 56/56).

So (P) is naturally an **extra clause of Lemma 7.3's own induction**:

> (T7, proposed) At the common vertex x of a T4/T5 touching triple, the member owning two squares at x has both
> inside a single parent-string tile U. In U's frame, x is again the common vertex of a touching triple (or, if U is
> Ford, a same-sign seam end; if Diamond, a one-owner point).

A per-circle proof of (P) would be carried by the same induction (Lemma 6.1 with edge-graph footprints, Claims 7.5-7.7)
that L23 is setting up for T6 (REPORT sec. 11, M20-M23). I do not see a route that avoids it. **Status: (b) reduced to
(T7) inside the Lemma 7.3 induction [open]; data support (T7) at all 496 base cases and the 32 generic descent steps to
c = 300.**

### 2.26 (P), complete: Diamond continuation, Ford at the base, centres [cert c <= 300; 600 below]

Script `f1_omega2.py` (log `f1_omega2_300.log`; `f1_omega2_600.log`). This is the engine for L26's c = 1500 run. It
uses L27's builders and `ct_predict` read-only.

**Base states.** Take every generic C0 <= K, and every k = 3 junction of T0 and the c4 = 0 centre (x = D/2 when
integral). A ranges over the level-1 subtiles owning **exactly two** of the four squares at x. A base state is
(C_A, x, {s1, s2}) in T_{C_A}'s canonical frame. Ω(C) = the set of base positions with C_A = C, for all circle
types.

**(P) [cert c <= 300: 1152 junction + 104 centre base states, 0 failures].** From every base state, the descent
(each step to the next piece owning both squares) satisfies:
- **(G) generic level C:** x is a two-tile point of T_C's world (unique direction k). Both squares lie in the same
  C_i string tile U = ct_predict(q_C, k, ·), with c_i > 1. Next state = U.
- **(D) Diamond level:** one level-1 subtile owns both squares (one-owner). Next state = that subtile. Diamond never
  splits.
- **(F) Ford level:** the two squares lie in two level-1 subtiles with the **same sign label**, a same-sign seam end
  and the terminal split. **Exception, base level only:** a Ford A may be one-owner, and the next level is then a
  Ford split. A Ford one-owner step below the base level never occurs.
- **(Ω) closure:** every intermediate state whose circle occurs in Ω is in Ω. Checked: D 208, F 736, g 32, all
  in Ω. At c <= 300 no intermediate circle falls outside Ω's range.
- No unit level is ever reached.

**Words** (piece types along the descent, from A to the split):

| base | words (count) |
|---|---|
| junction (1152) | F 416, gF 408, FF 104, DF 64, gDF 48, DDF 32, ggF 32, DDDF 16, DDDDF 16, DDDDDF 8, gDDF 8 |
| centre (104) | F 104 (A is Ford and splits at once) |

**c <= 600** (`f1_omega2_600.log`): 3360 junction + 216 centre base states, all ending in a same-sign Ford
split. Closure holds at all intermediate states (D 728, F 2336, g 456, all in Ω). Words: F 1024, gF 1256, ggF 280,
FF 216, gDF 136, DF 120, DDF 64, gggF 56, gDDF 48, DDDF 40, DDDDF 24, gDDDF 24, DDDDDF 16, DDDDDDF 16, ggDF 16,
ggggF 16, DDDDDDDF 8. Centres: F 216, matching L24's 216 centre towers to 600. No failures.

So the words lie in **g* D* F ∪ FF** (first F = A). There are no transitions D → g, F → g or F → D, and only the
base Ford can be one-owner.

**Centres** are part of the base: A at the c4 = 0 centre is always a Ford tile and x is its same-sign seam end. The
centre's base case is therefore "Def. 7.1 at a c4 = 0 tile puts a Ford subtile with a same-sign seam end at the
centre". It is a separate base case, but a trivial word.

**What (P) gives (cf. L24 LAP sec. 10).**
- (NG-a): no generic level splits, by (G).
- (NG-b): the first split is a same-sign Ford seam end. L24's fordiface.py identifies this with "along the line".
- No Diamond split, by (D), **without (W2)**.

Hence (FS) and (N1), by L24's (N1) ⟺ (FS). The two-tile property (W2) appears only inside (G), as the hypothesis
that the world direction k is unique at a generic level, where ct_predict needs it. It is no longer needed at
Diamond or Ford levels.

### 2.27 (EF-4): the partner clause, stated for certification [cert c <= 300; 600 below]

(P) locates the split. JC also needs the partners, because LAP 8.8 and DF-N use dev(P) = 0, which comes only from
an actual partner Q with y ∈ T(Q). So JC ⟸ (P) + (B) + **(EF-4)** + Lemma 0 + the L identities of sec. 2.16.

> **(EF-4)** At the terminal state of every (P) trace, U is a Ford piece and x a same-sign seam end, with split
> children S_1, S_2 owning s_1, s_2. Let s_i' be the outside square at x edge-adjacent to s_i, e_i = s_i' - s_i, and
> r_i the side of S_i (√c for a Ford circle, 1 for a unit). Then the piece of circle C(S_i) at translation
> t_abs(S_i) + r_i e_i is an **actual** piece of C0's hierarchy (T0 and its six neighbours, down to units), it owns
> s_i', and it is lattice-related to S_i (translation in Λ, slope difference A v). This holds for both i at a junction
> and for at least one i at the c4 = 0 centre.

Engine `f1_ef4.py K --log`. It is `f1_omega2.py` plus absolute placement tracking (log `f1_ef4_300.log`).
[cert c <= 300]:
- junctions 1152/1152, both partners;
- centres 104/104, exactly one partner, split 52/52 between the two children.

[cert c <= 600] (`f1_ef4_600.log`):
- junctions 3360/3360, both partners;
- centres 216/216, exactly one partner, split 108/108.

In L23's 10.14 frame these partners are the S-partner subtiles T1+/T2+ (E2) or T2-/T1- (E4) of sec. 2.14, and the L
step is the figure identity of sec. 2.16.

### 2.28 (T7): the clause inside Lemma 7.3's induction (draft, with what is proved)

**Objects.**
- A **2-1-1 triple** is a pairwise touching triple τ = (U, V, W) of placed tiles: no common square, and each pair's
  boundaries meet in a path of >= 2 vertices. Its unique common boundary vertex is v, U owns two of the four squares
  at v, and V and W own one each.
- **Types** (Lemma 7.3): T4 = (T0, T0 + v_i0, T_i); T5 = (T0, T_i, T_j); T3 = three tiles of one circle.

**Base (B)** [L23 P1/P2: X's subtile triples are exact T4/T5 instances; L24/R13 (O3): every junction is 2-1-1].
- At every k = 3 junction x of a generic X, the subtile triple (A, B, C) is a 2-1-1 T4/T5 triple with v = x and
  two-square member A [cert 496/496 generic-A base cases by type, sec. 2.25].
- *Superseded for the main line by 2.52/2.54 (PCHAIN + CEN + LAP Thm 10.1 step 1; LAP 10.4 status note): LAP Theorem
  10.3 and its base clause (B) below are no longer on JC's path (R25 referee_26 sec. 6; R26 referee_27 F9).*
- By type of A (L24 LAP Thm 10.3, base clause (B) as corrected in 28bcd18):
  - A generic: (x, k) ∈ Ω(C_A), with k the unique world direction;
  - A Diamond: x is not a tip;
  - **A Ford: x is a non-corner vertex of a line-facing side of A, i.e. a two-tile point along v(line, A).** The
    earlier wording "x is a same-sign seam end of A" was false in the 216 Ford-Ford towers to c = 600 (word FF),
    where the split comes one level down. The continuation from such a vertex to the same-sign split is L24 Lemma
    10.5 (fcz3.py, z3, all q1, q2) [proved].
- At the c4 = 0 centre, each of T1+ and T1- is Ford, owns two squares, and has x as a same-sign seam end. [Proved: CEN,
  2.41-2.42; R22.] The split is at T1± itself:
  104/104 at 300, 216/216 at 600, and L24 and L26 agree. This is a separate base case, word F.

**(T7)** For every 2-1-1 triple τ = (U, V, W) at v arising from (B) by the steps below:
- **(T7-g)** U generic. Then:
  - v is a two-tile point of U's world, in a direction with c_i > 1;
  - both of U's squares at v lie in one tile U' of U's C_i boundary string (L27's closed form; the one-piece lemma
    of sec. 2.22 then gives no split);
  - and there are pieces V' on V's corner tower and W' on W's corner tower at v such that τ' = (U', V', W') is again
    a 2-1-1 triple of T4/T5 type at v.
- **(T7-D)** U Diamond. One subtile U' of U owns both squares (v is a pole, not a tip). The continuation is L24 Lemma
  10.4 [proved]: a pole descends to a same-sign c = 4 Ford split. L27 owns the generic → Diamond entry (W2_D).
- **(T7-F)** U Ford. v is a non-corner vertex of a line-facing side of U. Then by L24 Lemma 10.5 [proved] the descent
  reaches a same-sign seam end (E2/E4) at U or one level down. Data: the one-level-down case (word FF) occurs only
  at the base, U = A. Reached from a generic step, U always splits at once (sec. 2.26). With L24's fordiface,
  same-sign ⟺ line neighbour.

**What is certified** (`jc_t7.py 300`, log `jc_t7_300.log`, and secs. 2.22-2.26):
- (T7-g)'s first two parts hold at all 1120 generic levels (sec. 2.22, F1).
- The triple step τ → τ' **exists at every generic level**: U' of type g 128, D 128, F 864. That is, a pairwise
  touching (U', V', W') with V', W' on B's and C's corner towers and T4/T5-type circle relations (same circle or
  parent).
- So A's string descent (this line) and B's and C's corner recursions (L27's CT) move **together** as one touching
  triple, level by level. The closure Ω(C_i) of sec. 2.24 is this statement read in U''s frame.
- (T7-F): 1152/1152 at 300, 3360/3360 at 600, via (P). The base Ford case is covered by L24 10.5.

**What is proved.**
1. One-piece ⇒ no split (sec. 2.22). So the split clause of (T7-g) follows from its string clause.
2. (T7-D) continuation, by L24 Lemma 10.4; the Ford continuation from a line-facing non-corner vertex, by L24 Lemma
   10.5.
3. The L steps at the end, by the sec. 2.16 identities. The JC partners are then (EF-4).

**What is open, and where it must come from.**
- (T7-g)'s string clause and triple step are vertex-level. They need the common vertex of a T4/T5 triple to avoid the
  joints of the two-square member's string, and the next-level triple to be T4/T5 again.
- In Annals both facts live in the Lemma 7.3 / Thm 7.4 induction. The touching triples of the next level are
  produced by Claims 7.5-7.7 from the parent triples, which is exactly L23's P1/P2 reduction.
- So the natural proof of (T7-g) is:

> **Proposed lemma (T7-g via P1/P2).** If τ = (U, V, W) is a 2-1-1 T4/T5 triple at v, then the triple of their
> pieces at v at the parent level (U's C_i string tile, V's and W's corner-tower pieces) is one of the T4/T5 triples
> that P1/P2 produce for the smaller quadruple, and its two-square member is U's string tile.

- If L23's P1/P2 tables list, for each figure triple, the sub-triple at the common vertex, then (T7-g) becomes a
  finite check against those tables. That is the compatibility question for L23.

### 2.29 (T7)'s recursion map against L23's figure tables [cert c <= 300]

Script `jc_t7map.py` (log `jc_t7map_300.log`).
- X's parent circles are renamed by role, in L23's normalisation: C1 = the parent whose own parents contain the other
  two; C3 = the parent of both others.
- A child piece is named by its circle's role, with C4 = a circle that is not a parent of X.
- Signs are ref8 slot signs.

**The junction triangles are exactly the figure's T-only triangles.** As sets, the junction triples (A, B, C) of all
generic X <= 300 are {T1+, T1-, T2+}, {T1+, T1-, T2-}, {T1+, T2+, T3-}, {T1-, T2-, T3+}. These are precisely the 4
T-only triangles of L23's Fig. f.righttile adjacency (of its 22 triangles; the other 18 contain an R tile). This
also confirms that ref8's slot signs agree with the figure's labels once C2/C3 are put in role order.

**Recursion map** (first next-level triple found; B, C = means the same piece):

| junction triple, A first | count | next triple (U', B', C') | L23 |
|---|---|---|---|
| (T1+, T2+, T3-) | 208 | (T1+.C2+, T2+, T3-) | = (Q2+, T2+, T3-), a P2 triple (annals_76sym) |
| (T1-, T2-, T3+) | 208 | (T1-.C2-, T2-, T3+) | = (S2-, T2-, T3+), a P2 triple |
| (T1+, T1-, T2+) | 168 | (T1+.C2+, T1-, T2+) | overlap face. P2 lists (Q2+, S3-, T2+), with T1- refined to S3-. Check against P4 |
| (T1-, T1+, T2-) | 168 | (T1-.C2-, T1+, T2-) | same, mirrored |
| (T1+, T1-, T2-) | 56 | (T1+.C3+, T1-, T2-) | overlap face (C3 child). P4 |
| (T1-, T1+, T2+) | 56 | (T1-.C3-, T1+, T2+) | same, mirrored |
| (T2+, T1+, T3-) | 32 | (T2+.C4+, T1+, T3-) | A = T2: child of a non-X circle (a parent of C2: C3, C5 or C6). P4 |
| (T2-, T1-, T3+) | 32 | (T2-.C4-, T1-, T3+) | same, mirrored |
| (T2+, T1+, T1-) | 32 | (T2+.C4-, T1+.C2+, T1-.C3-) | all three refine |
| (T2-, T1+, T1-) | 32 | (T2-.C4+, T1+.C3+, T1-.C2-) | all three refine |

(Q_i^± and S_i^± are read as the C_i subtiles of T1+ and T1-, as in L23 REPORT 11.5.)

**Reading.**
- The two non-overlap junction faces step exactly into L23's P2 triples, which are the T4 instances for
  Q2 = (C2; C3, C5, C6). That is (T7-g)'s triple step in the figure's own terms.
- The overlap faces (T1+, T1-, T2±) go, per L23, through P2 plus the Q4/S4 faces and the L+ argument. My first-found
  triple keeps T1∓ unrefined. Whether the canonical choice is the refined (Q2+, S3-, T2+) is a P4 question.
- The A = T2 faces need C2's own subtiles (circles C3, C5, C6). They are outside the P1/P2 tables as I have them.

**Next.** When L23's machine-readable P4 lands (face, rho triple, Q1/Q2, pattern, s, ordering), compare row by row:
each junction face's rho = x, and its successor face should be the triple above. The first-found choice will be
replaced by matching the P4 successor exactly.

### 2.30 Cross-checks against L23's P4 (annals_77graph) and RHO (annals_rho_600) [cert]

**Positions.** Script `rho_cross.py` (log `rho_cross_300.log`). It reads `lines/L23/annals_rho_600.log` as data. On
every generic circle <= 300 present in L23's RHO log, every k = 3 junction x of T0 (my computation, L27/L24 builders,
faces named by parent role) appears among L23's T-only RHO faces with the **same face label set and the same 2x - D0**:
216/216, 0 mismatches. The other 234 generic circles <= 300 are not in the RHO log (L23's scope: 210 generic circles
to 600), so they are not compared.

**Successor faces.** L23's P4 sources for the four T-only faces (annals_77graph.log):

| face | P4 successor | my first-found next triple (sec. 2.29) |
|---|---|---|
| (T1+, T2+, T3-) | (Q2+, T2+, T3-), T4 for Q2 | identical (A = T1+) |
| (T1-, T2-, T3+) | (S2-, T2-, T3+), T4 for Q2 | identical (A = T1-) |
| (T1+, T1-, T2+) | (Q2+, S3-, T2+) + L+ | A = T1+: (Q2+, T1-, T2+); A = T1-: (S3-, T1+, T2+). Each is P4's with one member unrefined |
| (T1+, T1-, T2-) | (Q3+, S2-, T2-) + L+ | A = T1-: (S2-, T1+, T2-); A = T1+: (Q3+, T1-, T2-). Same |

So where my step refines the two-square member, it agrees with P4's successor, which also refines the other T1 member.
The A = T2 cases (A = T2± at faces (T1+, T2+, T3-) and (T1-, T2-, T3+), 32 each) refine T2 first in my step, while P4
refines T1 to Q2+/S2- and keeps T2. Both are touching T4/T5 triples at the same x. The precise successor and its
two-square member is what L23's `annals_rho.py --down` will tabulate.

**Answer on (EF-4): vertex-level, not a lattice-placement consequence.**
- The partner Q_i is a subtile of a right-lattice translate F + iλ of the Ford split piece (secs. 2.14, 2.16). But that
  translate is itself an actual piece in only 736 of 2304 witnesses (sec. 2.14). Lemma 4.1/4.5 placement of U alone
  therefore cannot produce Q_i. Its existence needs B's and C's actual towers.
- In figure terms the partners are R_s^t tiles (R11/R20 at E2, R13/R22 at E4). So (EF-4) is the terminal (Ford) case
  of (T7)'s triple step: the successor face at the split contains the R-tile partners. That is a Claim 7.5 triangle
  sourced in P4 (e.g. ('R11', 'T1-', 'T3+'), ('R20', 'T2-', 'T3+')).
- So (EF-4) should come out of the same (T7) step plus P4. It is not separate content. The data are [cert] (3360/3360
  junctions, 216/216 centres with one partner, to 600).

### 2.31 (T7-g) restated with L27's sets (JOINTS.md, a749e2b), and what remains vertex-level

**L27's objects** (generic T = T_C, neighbour direction u with parent C_i, π_u = T ∩ (T + u)):
- the **arc-end set** 𝒜(C) = {ρ(F^0_u), ρ(F^last_u) : the six directions u}, twelve points in closed form,
  cent(R^-) + κ(e3, e1) and cent(P_{p-1}) + κ(e1, -e2);
- the **joint set** J_u(C) = {ρ(F) : F a face crossed by (D_-, D_+)} = {cent(P_k) + κ_{C_i}(step_k, across_k)} ∪ (its
  half-turn image).

L27 proves, given L25 Lemma S / UPRIME (G) / (PA):
- (a) J_u = the owner-change vertices of π_u (on either side) plus π_u's two endpoints;
- (b) x ∈ ∂T is a triple point of T's world ⟺ x ∈ 𝒜(C).

**(T7-g), string clause, restated.** Let τ be a 2-1-1 T4/T5 triple at v with generic two-square member U of circle C,
and v_U = v read in T_C's frame. Then:

> **(T7-g-str)** v_U ∉ 𝒜(C), and v_U ∉ J_u(C) for the (then unique) direction u at v_U.

**Consequences [proved, given L27 (a), (b) and the one-piece lemma of sec. 2.22].**
- v_U ∉ 𝒜(C) ⟹ v_U is a two-tile point (W2_g), so u is unique and ct_predict applies.
- v_U ∉ J_u ⟹ v_U is interior to a stretch R^l ∩ S^m of π_u with fixed owners on both sides, so one string tile R^l
  owns both of U's squares, and S^m owns both of the neighbour's (sec. 2.23's edge-interior form). Then no split at
  U, and the next state is R^l.

The data are [cert]: the 1120 generic levels of the JC towers and the 456 generic intermediate states of (P) to 600.
By (a)/(b) these are exactly the cases v_U ∉ 𝒜 ∪ J_u.

**What remains vertex-level.**
- **(R1) Avoidance.** v is itself a ρ, namely the common vertex of a face of the **X-level** triangulation: L23's
  P4 / RHO, ρ_X(face) = cent + κ_X(face type), with κ not a linear form. 𝒜(C) and J_u(C) are ρ's of the
  **C_i-level** triangulation of U's world, cent(P_k) + κ_{C_i}(·). (T7-g-str) says that a ρ of the parent-level
  triangulation, at a two-square vertex of a member's boundary, never coincides with a ρ of that member's
  string-level triangulation. Both sides are explicit tables per circle (L23's RHO; L27's κ), so this is a
  comparison of two κ systems. It is finite per circle, but there is no symbolic form, because κ is not linear.
- **(R2) Successor triple.** The next state R^l, with the corresponding pieces of V and W at v, is again a 2-1-1 T4/T5
  triple. That is P4's successor face, which L23's `annals_rho.py --down` will tabulate.

So after L27's sets, (T7-g) is (R1) + (R2). Both are statements about ρ's of two consecutive levels of Claim 7.7's
triangulations: (R1) the two ρ systems are disjoint at two-square vertices; (R2) consecutive faces nest. A proof would
come from the Lemma 7.3 / Thm 7.4 induction that produces both triangulations (L23's 6.1*/T6 track).

### 2.32 (R1) certified by L27's ρ construction; the proof idea tested; depth of U (for L23's --down)

**(R1) [cert].** Script `r1_check.py` (logs `r1_check_300.log`, `r1_check_600.log`). For every generic state on a (P)
trace, the base A and every intermediate generic level, the arc-end set 𝒜(C) and the joint sets J_u(C) are built from
L27's string/face construction (`joints.py` logic, copied read-only: crossed faces of the C_i string along π_u, ρ =
the common vertex of the three footprints). They are **not** built from the owners of the actual squares.

| c <= | generic states | x ∈ 𝒜(C) | x ∈ J_u(C), own direction | x ∈ J_u'(C), any direction |
|---|---|---|---|---|
| 300 | 528 | 0 | 0 | 0 |
| 600 | 2288 | 0 | 0 | 0 |

So the JC point avoids every ρ of the member's six string triangulations, not only the one in its own direction.

**The proof idea "two squares at the parent level ⟹ not a ρ at the child level" is false in general [cert].**
`gs2_check.py 300` (sec. 2.22): at boundary vertices of generic tiles where the tile owns two squares and x is a
two-tile point, **2424** have the two squares in two different C_i string tiles. By L27 (a) these are points of J_u,
i.e. child-level ρ's, and 576 of them are actual seam ends. So two-squareness alone gives nothing. What the JC points
have in addition is that v is itself a ρ of the **parent** triangulation (the common vertex of the X-level face
(A, B, C)). (R1) is therefore genuinely the statement:

> a parent-level ρ that is a two-square vertex of a member is not a ρ of that member's string triangulation,

and it stays [cert] for L23's 7.3/7.4 induction.

**Depth of U, for L23's --down** (script `ustring_depth.py`, log `ustring_depth_300.log`, with 10 sample rows at
c <= 100).
- (R1) and (F1) never assumed a one-level U. In (P), U is the string tile returned by `ct_predict(q_Y, k, s)`:
  (C_i, j, n, t) = (circle, string index, string length, translation in T_Y's canonical frame).
- U is located as the unique piece of T_Y's Def. 9.3 hierarchy with circle C_i and translation t. It owns both
  squares.
- Its depth below Y over the 528 generic states to c = 300:
  - depth 1 (a Def. 9.3 subtile of Y): 480;
  - depth 2: 48, with the skipped level Diamond (16) or generic (32).

  This is (PA): string tiles are proper ancestors at variable depth. (Whether the skipped level's own string step
  would land on the same U is not checked.)
- The sample rows give Y, x in T_Y's frame, the two squares, k, U's circle, j/n, t, depth and label path Y.(slot)...
  (labels = L24/L27 `lab`, (index, sign)).

**V' and W'** (successor triple, `jc_t7.py`'s construction, which takes U as the next piece of A's tower, i.e. the
Def. 9.3 child): V' is B itself (depth 0) in 1056 of 1120 generic levels and a depth-1 piece of B in 64; W'
likewise. So in most cases the successor face keeps B and C and refines only the two-square member, matching L23's
P4 successors for the two non-overlap faces (sec. 2.30). A version of jc_t7 with U = the ct string tile (depth 2 in
48 cases) has not been run.

### 2.33 (R2) aligned with L23 M29's canonical successors; definition of U, V', W'

**Correction to sec. 2.29.** My "first-found" successors for the overlap faces, (Q2+, T1-, T2+) and (S2-, T1+, T2-),
are **not** T4/T5 instances: L23 M29, `annals_succ.py`, 0/210, because they mix a C1 tile with C2 pieces. My test in
`jc_t7.py` checked only circle relations (same circle or parent) and was too weak to detect that. The canonical
successor (Annals l.1662, L23 P2, T4 for Q2, 210/210) refines **both** T1 members: (Q2+, S3-, T2+) and
(Q3+, S2-, T2-).

[cert, `jc_t7canon.py 300`, log `jc_t7canon_300.log`] At every overlap junction level (512), a pairwise touching
successor triple exists with **no** C1-circle member: A refined to its child, and the other T1 member refined to its
own child. That is the shape of the canonical successor. So (R2) is to be read with L23's canonical successor, and the
data support it. The non-overlap faces were already canonical (sec. 2.30). The A = T2 faces are, per M29, T4 instances
for Q2 with T2± as centre tile, handled by the same tables with Q2 as the new quadruple.

**Definition of U, V', W' (for L23's --down).** At each step the successor triple (U, V', W') is the P1/P2 successor
of the current face at x, read as tiles of the **active quadruple's figure**: U is the two-square member's Def. 9.3
subtile at x, and V', W' are the other members, refined to their Def. 9.3 subtiles exactly when the canonical successor
refines them (both T1 members at overlap faces; B and C unchanged at the two non-overlap faces). So every member is at
depth 0 or 1 relative to the current face, and the depth relative to the original junction comes from the recursion
over q, with no separate definition.

The string tile `ct_predict` returns (sec. 2.32: depth 2 below Y in 48/528 cases, skipping one generic or Diamond
level) is the member reached after one or two such recursion steps. It is the same object, reached by the string
closed form instead of step by step.

### 2.34 Coverage of the depth-2 cases, and (T7) consolidated (statuses for the open list)

**Depth-2 string tiles** (`jc_t7all.py 300`, log `jc_t7all_300.log`). The 48 cases where `ct_predict`'s string tile
lies two levels below Y skip one generic level (32) or one Diamond level (16). Both steps are checked level by level:
- generic → anything: the triple step exists at every generic level, 1120/1120 (this includes the 32 skipped generic
  levels and the generic → Diamond entries, U' type D: 128).
- Diamond → next: a touching T4/T5-shaped next triple is found at only 432 of 720 Diamond levels. So the triple step
  is **not** the mechanism at Diamond levels. There the continuation is L24 Lemma 10.4 (layout-based, proved), and
  (T7-D) below does not use (R2).
- Ford one-owner A (word FF) → Ford: triple step 208/208.

---

**(T7), consolidated.** Notation: a *2-1-1 triple* τ = (U, V, W) at v is pairwise touching, has unique common vertex
v, U owns two of the four squares at v and V, W one each. "Successor" = L23's canonical P1/P2 successor (sec. 2.33).
The Annals induction (Lemma 7.3 with T1-T6) supplies the triangulations, and (T7) is the extra clause carried along.

| clause | statement | status |
|---|---|---|
| **(B) base, junctions** | At a k = 3 junction x of a generic X, (A, B, C) is a 2-1-1 triple of T4/T5 type, with A the two-square member | [cited] L23 P1/P2 (subtile triples are exact T4/T5 instances) + [proved] L24 (O3) 2-1-1; [cert] 496/496 typed (2.25) |
| (B) by type of A | generic: (x, k) ∈ Ω(C_A). Diamond: x not a tip. Ford: x a non-corner vertex of a line-facing side (L24 28bcd18) | generic: definitional. Diamond: [cert] (L27 W2_D, 200/200). Ford: [cert to 600], then L24 10.5 |
| **(B) base, centres** | At the c4 = 0 centre each of T1+ and T1- is Ford and owns two squares, and x is a same-sign seam end of each | **[proved]** given L23 11.16 FE: CEN, secs. 2.41-2.42 (c4z3, c4z_derive); R22 PASS WITH FIX (referee_23 sec. 10). Data: 104/104 (300), 216/216 (600) |
| **(T7-g)** U generic: (W2_g) + string clause | v_U ∉ 𝒜(C) and v_U ∉ J_u(C), so u is unique, one C_i string tile U' owns both squares, and there is no split | [proved] given L27 JOINTS (a), (b) (on L25 Lemma S / UPRIME / PA) and the one-piece lemma (2.22), **modulo (R1)** |
| (R1) avoidance | a parent-level ρ at a member's two-square vertex is never a ρ of that member's string triangulation | **[cert to 600]** 2288/2288 (2.32); open as proof; general version false (2424 counterexamples without the parent-ρ hypothesis) |
| (R2) successor | the successor of τ at v is again a 2-1-1 T4/T5 triple, with U's child (or string tile) as two-square member | **[cert to 300]** existence of a touching T4/T5-shaped successor at 1120/1120 generic levels; canonical overlap successor 512/512. **Pending L23's matcher** (exact P4 successor per face, self-tested on 208/208). Open as proof |
| **(T7-D)** U Diamond | entry: v is a pole, not a tip; continuation: a pole descends to a same-sign c = 4 Ford split | entry: [cert] L27 W2_D (200/200), (P)-D 728 states to 600. Continuation: **[proved]** L24 Lemma 10.4 (z3) |
| **(T7-F)** U Ford | v a non-corner vertex of a line-facing side ⟹ same-sign seam end (E2/E4) at U or one level down; same-sign ⟺ line neighbour | **[proved]** L24 Lemma 10.5 (fcz3) and fordiface (z3). [cert] reached from a generic step, U always splits at once (3360/3360 to 600) |
| **(T7-F) terminal = (EF-4)** | at the split, the S-partner subtiles (R-tiles R11/R20 at E2, R13/R22 at E4) across A''s side are actual pieces, one Lemma 0 step from the split children (both at junctions, at least one at centres) | **[cert to 600]** 3360/3360 + 216/216 (2.27); L26 to 1500 running; pending L23's matcher (Ford-terminal successor). Open as proof (it is the Ford case of (R2)) |
| L steps | (R11, T1-), (R20, T2-), (R13, T1+), (R22, T2+) are L via C3 | **[proved]** 2.16 (L23 engine; slot-3 via L23 10.13 / R14 sec. 10) |

**Consequences.** *Superseded for the main line by 2.52/2.54: (FS) and N = 1 at every JC point are Corollary 2.54.1
(PCHAIN + CEN + LAP Thm 10.1 step 1), not LAP Theorem 10.3 (R25 referee_26 sec. 6; R26 referee_27 F9).*
- (P) [cert to 600; L26 running to 1500] ⟸ (B) + (T7-g) + (T7-D) + (T7-F).
- (P) + (B) ⟹ (FS) ⟹ (N1) [proved, L24 Thm 10.3].
- JC ⟸ (P) + (B) + (EF-4) + Lemma 0 + the L steps [proved, secs. 2.2 and 2.27].

**Open items, for the README.**
1. **(R1)**, a proof. Comparison of consecutive ρ systems. [cert to 600]
2. **(R2)**, a proof, including its Ford-terminal case (EF-4). [cert to 300/600; awaiting L23's exact-successor matcher
   for a canonical certificate]
3. **(T7-D) entry**, a proof (L27, W2_D). [cert]
4. **(B)** Ford and Diamond base clauses and the centre base, proofs from Def. 7.1 at the top level. [cert]

Everything else in (T7) is proved, given the cited Annals inputs and L23/L24/L27's proved lemmas.

### 2.35 (R1): reduction to its base case, and where the parent-ρ hypothesis enters

Script `r1_base.py` (logs `r1_base_300.log`, `r1_base_600.log`).

**Reduction [proved, given the (Ω) closure].** 𝒜(C) and J_u(C) depend only on the circle C and the position in T_C's
canonical frame (L27 JOINTS: closed-form strings plus per-type κ). The (Ω) closure (secs. 2.24, 2.26) says every
intermediate generic state (C_i, x_U, {s1', s2'}) of a (P) trace is a **base** position: (x_U, squares) ∈ Ω(C_i),
i.e. the position of a k = 3 junction of some other generic X' with two-square subtile of circle C_i. Hence:

> (R1) at every level ⟸ **(R1-base)** + (Ω)-closure, where
> **(R1-base)**: for every generic C and every (x, {s1, s2}) ∈ Ω(C), x ∉ 𝒜(C) ∪ J_u(C) (u the world direction at x).
> Equivalently, Ω(C) ∩ (𝒜(C) ∪ J(C)) = ∅.

*Proof.* Apply (R1-base) to the configuration X' that realises the intermediate position. []

(The closure is the (R2)-type content, [cert to 600]. So (R1) proper reduces to a statement about **level-1 junctions
only**: Def. 7.1 placement of three subtiles of a generic X, against the string geometry of the two-square subtile's
own circle.)

**Certificates.**

| c <= | base states with x ∉ 𝒜 ∪ J_u | intermediate (via closure) |
|---|---|---|
| 300 | 496/496 | 32/32 |
| 600 | 1832/1832 | 456/456 |

**Where the hypothesis enters, on the test set.** The test set is every boundary vertex x of every generic T_C, for C
in Ω's range (116 circles to 300), where T_C owns exactly two squares and x is a two-tile point. These are the
candidates.

| | in J_u (general-version counterexample) | not in J_u |
|---|---|---|
| in Ω(C) (a JC position) | **0** | 336 |
| not in Ω(C) | 920 | 1120 |

At c <= 600 (Ω built from all generic C0 <= 600): in Ω and in J_u, **0**; in Ω and not in J_u, 1080; not in Ω and in
J_u, 4088; not in Ω and not in J_u, 6192.

So the step of a proof that uses the parent-ρ hypothesis is exactly **"x ∈ Ω(C)"**: every one of the 920 counterexamples
in range fails it. (The 2424 of sec. 2.22 are over all generic tiles to 300 in ref8's frame; restricted to Ω's 116
circles there are 920.) Ω picks 336 of the 1456 non-joint candidates, and none of the 920 joints. So (R1-base) is a
genuine positional statement about where level-1 junctions sit on a subtile's boundary. It is not implied by
two-squareness and two-tileness.

**What a proof of (R1-base) needs [open].**
- A description of Ω(C), the positions of X's level-1 junctions in the two-square subtile's frame, that can be
  compared with J(C).
- Ω(C) has 2 or 4 points per circle in centrally symmetric pairs (2.24), all at the common vertex of a T4/T5 instance
  for Q1/Q2 (2.25, L23 P1/P2). But the instance's roles do not match A's own world: in the T4/T5 instance A often
  plays "T0" while its partner of the same circle is a Def. 7.1 sibling (e.g. T1±), not A's lattice translate. So A's
  arc ends and joints are not the instance's distinguished points, and no symbolic shortcut is visible.
- I see no route other than L23's vertex-level induction. I recommend (R1-base) be carried with (R2) as one
  [cert] item for L23's 7.3/7.4 track, with this reduction recorded.

### 2.36 (R2): L23's canonical successor certificate, and the unit-parent rows

**(R2) [cert to 600, canonical, except unit-parent Q]**, from L23 `annals_succ.py` (b81cf1a + 2e7695e, log
`annals_succ_600.log`, REPORT 11.7, "Matcher, third pass").
- Frame map: translation by -t_X, no rotation. ρ uniqueness per face (P4) fixes the face and the lattice shift.
- Members are matched one-to-one, each "=" or a Def. 9.3 "sub".
- K = 600, 5040 rows:
  - 2496 matched uniquely: 0 ambiguous, 0 without a match, 0 not one-to-one;
  - 1776 Ford/Diamond terminal, with the R-partners recorded (the (EF-4) case);
  - 768 with a unit-parent Q, outside P4's scope.
- The member pattern is as in sec. 2.33: a T5 step refines the centre member only, and a T4 step refines it and its
  same-circle neighbour. So the depth per step is 0 or 1.
- Half the generic circles are in mirror order and use L23's relabelling (slots 2 ↔ 3, R index (1,0,3,2)). That
  relabelling is [cert].

Together with my existence data (secs. 2.28-2.34), (R2) is [cert to 600] canonically wherever Q has no unit parent.

**The 768 unit-parent rows: not covered canonically by anything in my (T7) table.**
- In my JC towers, 928 of the 1120 generic levels (c <= 300) have a circle with a unit parent (`jc_t7all.py 300`,
  log updated).
- At all 928 a pairwise touching successor with T4/T5-shaped circle relations exists. But that is my **loose** test
  (circle relations only), which sec. 2.33 showed is too weak to identify the canonical successor at overlap faces.
- The (T7-g) **string clause** does hold there: `ct_predict` and L27's J/𝒜 treat unit-parent circles (L27 via
  UPRIME), and (R1) is certified at those levels too.
- What is missing for unit-parent Q is the **canonical** successor: P4 does not tabulate quadruples with a unit
  parent.

So the unit-parent rows are a **fifth open item**: "(R2) canonical successor at unit-parent quadruples: extend P4,
or certify the successor directly". It is not [proved] or [cert-canonical] anywhere I know of. My loose existence
certificate (928/928 at 300) is the only data, and it is weaker.

### 2.37 Fifth open item: the canonical successor at unit-parent quadruples [cert]

Scripts:
- `up_rho.py` (logs `up_rho_300.log`, `up_rho_600.log`), importing L23's annals_rho / annals_succ read-only;
- `up_succ.py` (logs `up_succ_300.log`, `up_succ_600.log`), a **copy** of L23's annals_succ.py with the changes marked
  "L21". L23's file is untouched.

**(a) P4 at unit-parent quadruples: ρ's stay unique.** Consider every circle q with exactly one unit parent (and no
line). The unit, being the smallest parent, always sits in Annals' slot 3 once the order is normalised:
- if c(P0) > c(P1) > c(P2), the unit is slot 2 in 0-based storage, and the Annals face order gives **12/12** faces
  with a unique common vertex; the mirror order gives only 6;
- if c(P0) > c(P2) > c(P1), the unit is slot 1, and L23's mirror relabelling (slots 2 ↔ 3, R index (1,0,3,2)) gives
  **12/12**; the Annals order gives 6.

[cert] c <= 300: 90 + 90 circles, and c <= 600: 210 + 210 circles, every one 12/12 in its matching order. So P4 does
**not** fail at unit-parent Q. The only reason L23's matcher skipped them is that its order tests `generic()` /
`mirror()` reject any unit parent.

**(b) The matcher on the unit-parent rows.** `up_succ.py` lets Q have one unit parent, using the order from (a), and
leaves the source circles exactly as in L23's run. c <= 300, 1296 (circle, face) rows:

| outcome | count |
|---|---|
| matched, Q without a unit parent (Annals 144, mirror 144) | 288 |
| terminal (Ford/Diamond Q), as in L23 | 264 |
| **unit-parent Q, matched uniquely** (Annals order 204, mirror 204) | **408** |
| unit-parent Q, terminal (the Diamond Q with two unit parents) | 336 |
| ambiguous / unmatched / not one-to-one / out of scope | **0** |

L23's self-test (junction faces → P2 triples) passes on all 216 rows.

c <= 600, 5040 rows:
- matched without a unit parent, 1728 (864 + 864);
- **unit-parent matched, 1536 (768 + 768)**;
- terminal, 1032 + 744 (Diamond Q) = 1776, identical to L23's 1776;
- 0 ambiguous, 0 unmatched, 0 out of scope.

The self-test passes 840/840.

**Reconciliation with L23's 768.** 1728 + 1536 = 3264 = L23's 2496 matched + 768 unit-parent rows.
- L23's run had already matched the unit-parent Q with the unit in slot 2 (Annals order, 768 rows), counting them as
  "matched (mirror Q)" because its `generic(Q)` is false there.
- The 768 rows it put out of scope are exactly the Q with the unit in slot 1. Those need the mirror relabelling,
  which its `mirror()` refused for unit parents. They now match uniquely.

So the fifth item is closed **at the [cert] level**: the canonical successor exists, is unique and is one-to-one at
every unit-parent quadruple, by the same P4 tables with the unit in slot 3. The order choice per circle is the same
kind of [cert] relabelling as L23's mirror case.

### 2.38 The mirror relabelling σ, proved symbolically (R14 ruling, docs/referee_16.md sec. 9, items 1-5)

Script `mirror_sym.py` (log `mirror_sym_600.log`). It is built on copies of L23's engines: it uses annals_96sym's
Gaussian-linear-form helpers, the figure facts and annals_odo, read-only; nothing in lines/L23 is modified.

**Item 1: the mirror engine [proved: construction].**
- Data are stored-slot data of the annals_odo forest, q = (C0; C1, C2, C3), with basis v21 = v(C2,C1), v32 = v(C3,C2)
  and v13 = -(v21 + v32) (Lemma 5.1(a)), the same for a.
- Mirror normalisation (L23's transposed order c(P0) > c(P2) > c(P1)): C1 youngest, par(C1) = {C2, C3, C4}, and
  **C2 ∈ par(C3)**.
- Flips (Lemma 5.1(c)) are taken with this parenthood: v(1,2) = i v21 and v(3,1) = -i v13 (as in Annals), but
  **v(2,3) = -i v32** (Annals: +i v32).
- The children (Lemma 5.1(b)) and v(4,1) = -(v(2,1) + v(3,1)) are slot formulas, identical in both normalisations.
- The placements T_i^±, R_i^t, and Q/S (via the inverse forest step u21 = v21 + i v32, u32 = v32, u13 = v13 - i v32)
  are the stored-slot formulas of annals_odo / 96sym / 76sym. They do not depend on the normalisation.
- The middle smaller quadruple is **Q2' = (C3; C2, C5, C6)** (Annals: Q2 = (C2; C3, C5, C6)). Q1 = (C1; C4, C2, C3)
  is unchanged.

**Item 2: P1 under σ [proved, as identities of linear forms in (v21, v32)].** Each σ-image of the 18 R-triangles of
Fig. f.righttile is an exact T3/T4/T5 instance for Q1 or Q2': **18/18**. The full list is in the log. For example,
σ(R10, R23, T1-) = (R11, R32, T1-) is T4 for Q1 at s = 0, and σ(R20, R33, T2-) = (R31, R22, T3-) is T4 for Q2' at
s = 0.

**Item 3: P2 under σ [proved, identities].**
- S_4^+ = Q_4^- as an identity.
- The σ-images of the 6 C2/C3 triples of annals_76sym are exact T4 instances for Q2': **6/6**. For example,
  σ(Q2+, T2+, T3-) = (Q3+, T3+, T2-) is T4 for Q2' at s = 3.

**Mutation tests.** With the Annals flip v(2,3) = +i v32 kept under σ, or with the mirror flips but no σ, P1 drops to
14/18 and P2 to 0/6. The four Q2-type triangles and all P2 triples are exactly where the normalisation matters.

**VAL (corroboration) [cert].** Every T, R, Q, S offset of the engine, evaluated at the circle's actual (v21, v32),
equals the real Def. 9.3 placement. This covers all generic circles to 600, in both orders, with and without a unit
parent:

| circles | count |
|---|---|
| mirror order, no unit | 210 |
| mirror order, unit parent (slot 1) | 210 |
| Annals order, no unit | 210 |
| Annals order, unit parent (slot 2) | 210 |
| offsets compared | 24,768, 0 mismatches |

**Items 4-5: G and P4's face sources [proved modulo (R), given items 2-3 and Lemma 7.3 for the smaller quadruples].**
(Reworded after R16, docs/referee_17.md sec. 6, to the non-circular reading R16 checked.)
- Define E := σ(E_fig) combinatorially, as Annals does: the labelled tiles of the mirror circle, with the σ-images of
  the figure's edges and faces. Nothing is assumed about the real touching graph yet.
- Check Lemma 6.1-EDGE's hypotheses for this E on the mirror circle:
  - P.graph and P.periodic hold via the graph isomorphism σ (σ(G_fig) is a triangulated torus, P3);
  - P.ints and P.threes hold because, by items 2-3, every σ-image of an Annals face is an exact T3/T4/T5 instance
    for Q1 or Q2'. By Lemma 7.3 for those quadruples (induction), it is a touching triple with a unique common
    vertex.

  Lemma 6.1-EDGE is orientation-free (R14 ruling).
- 6.1's conclusion, "every intersecting pair is in E", then *gives* G(mirror) = σ(G): the real touching graph equals
  the combinatorial one. That equality is 6.1's output, not an input.
- "Modulo (R)": P.ints/P.threes at the T~1± pieces go through the same (R) inputs as the rest of JC (secs. 2.34-2.37).
- P4's source triples are the σ-images of the Annals sources, and ρ = their unique common vertex (touching triple).
  This gives L23's 2520/2520 [cert] its proof.

**Does the unit-in-slot-1 case need anything beyond 1-5? No.**
- With one unit parent the unit is the oldest parent. It is C2 in mirror order (slot 1) or C3 in Annals order (slot
  2), so its parenthood is exactly the normalisation's, and Lemma 5.1(a)-(c) hold with a unit (definitional, as R14
  ruled for a line).
- Items 2-3 are identities in (v21, v32), so they cover these circles verbatim.
- VAL shows the Def. 9.3 data of unit-parent circles fit the same slot formulas (210 + 210 circles to 600, 0
  mismatches). In particular, the unit's canonical one-square tile does not change any offset.
- The only extra input is Lemma 7.3 (T4) for Q2' when Q2' has the unit as a parent. That is within Annals' 7.3
  scope ("at most one unit parent", L23 REPORT 11.1), so it comes from the same induction.

**Status.** σ is [proved] for mirror circles, both with and without a unit parent, as R14's items 1-5, given L23's
Lemma 7.3 induction; items 4-5 modulo (R). R16 PASS (docs/referee_17.md sec. 6). Item 6 (L+/overlap faces and Claim 7.9 in σ labels) stays with L23.

### 2.39 σ: agreement with L23's independent proof, and of the per-circle order choice

- L23 did the same proof independently (553cedb, REPORT 11.11, `annals_mirror_sym.py`): the same single flip
  v23 = -i v32, 18/18 relabelled P1 triangles, 6/6 P2 triples, 4/18 failing without the relabelling, and VAL
  2384/2384. My sec. 2.38 (`mirror_sym.py`) is therefore a second, independent implementation of R14's items 1-5, and
  it agrees. (My mutation control without σ also gives 14/18 matching, i.e. 4/18 failing.)
- **Per-circle order choice** (`order_cmp.py 600`, log `order_cmp_600.log`). Compared on every circle with no line
  and at most one unit parent, c <= 600: my `up_succ.py` choice (Annals order vs σ-relabelling) against L23's
  `annals_succ.py --unit`. It **agrees on 840/840** (no unit: 210 Annals + 210 mirror; unit parent: 210 + 210), with 0
  disagreements.

### 2.40 Item 4: the (B) base clauses for Ford A and for the c4 = 0 centre (reduction, partial proof, pattern table)

Script `ford_base.py` (log `ford_base_600.log`; L27/L24 builders read-only).

**Reduction of the Ford clause [proved].** A Ford tile is a q × q block of squares (CH.md 7.2 Fact 1). So a boundary
vertex where A owns exactly two squares is never a corner of A, and "x is a non-corner vertex of a line-facing side"
is equivalent to:

> **(B-F)** the world direction at x (the unique translate A + u owning the other two squares) is the line direction,
> u = ±v(L, C_A).

[cert c <= 600] (B-F) holds at every Ford-A junction (1,240; no exception). The unique-direction part, (W2) at
level 0, holds there too.

**Lemma (slot-1 Ford A forces c4 = 0) [proved].** Suppose A = T1± is Ford (C1 has a line parent L). C1's parents are
{C2, C3, C4}, and C2, C3 are parents of the generic X, so they are not lines. Hence L = C4 and c4(X) = 0. Data
(c <= 600): slot-1 Ford A occurs 216 times, all with c4 = 0 (X's parents FFF 136, FFU 80). Slot 2/3 Ford A occurs both
with c4 = 0 (216) and with c4 > 0 (808; X's parents FFg, FUg, Fgg, DFg, DFU).

**Where x sits on A** (A's block corner = 0, side q; A's Farey parents q1 > q2):

| case | split at A? | x - corner(A) |
|---|---|---|
| centre (c4 = 0), 216 | split, same-sign, at A | (0 or q, q1 or q2) or (q1 or q2, 0 or q): a side point at offset q1 or q2, i.e. the E2/E4 positions of L23 10.14, 27 per position |
| slot 2/3 Ford A, c4 = 0 (216) and c4 > 0 (808) | split, same-sign, at A | the same eight seam-end positions only |
| slot 1 Ford A (c4 = 0 only), 216 | one-owner at A (word FF); split one level down (L24 10.5) | a line-facing side point at another offset (208), or at q1/q2 (8) |

So the centre clause and the slot 2/3 Ford clause say: **x is a same-sign seam end of A**, at one of the eight
explicit positions. The slot-1 clause is the weaker "line-facing side point" of L24's corrected (B), with L24 Lemma
10.5 [proved] doing the rest.

**Proof route [open], and the finite-pattern question.**
- **c4 = 0 family** (the centre, the slot-1 case, and part of slots 2/3): X's three parents are Ford circles of one
  line, or two Ford circles plus a unit. They are a Farey triple. Every level-1 subtile of X is then an **explicit
  square** (Ford q × q blocks and unit squares), placed by Def. 7.1 offsets that are explicit in (q1, q2) and the
  Farey numerators. The junction/centre positions and the claims above become statements about an explicit
  configuration of squares in two parameters. That is the same kind of statement as L24's fcz3 (z3, all q1, q2). So
  for c4 = 0 the clauses reduce to a **finite symbolic pattern table**, the one above, provable by the fcz3 route.
  Not yet done.
- **c4 > 0 Ford A (slots 2/3, 808 cases)**: B or C is generic (X's parents FFg, FUg, Fgg, DFg, DFU), so the
  configuration is not explicit. I see no AFF/unipotence family here: X ranges over a multi-parameter set. This part
  stays [cert to 600] and would need the vertex-level 7.3 induction, like (R1-base).

**Status of item 4 (Ford and centre).**
- Reduction to (B-F) [proved].
- Slot-1 ⟹ c4 = 0 [proved].
- Pattern table [cert to 600].
- c4 = 0 family: reducible to an fcz3-style z3 proof over (q1, q2) [open, recommended next].
- c4 > 0 slots 2/3: [cert only].

### 2.41 Item 4, c4 = 0 family by z3 [proved, given a cert layout]; the c4 > 0 part and the AFF question

**Inputs [cert to 600, `c4z_layout.py 600`, log `c4z_layout_600.log`, RESULT PASS].**
- (L1) Canonical layout: for every generic X with c4(X) = 0 (108 at 600) the six level-1 blocks are, after one D4 map
  of the tile, the boxes T1+ = [-n,0)×[-a,n-a), T1- = [0,n)×[-b,n-b), T2+ = [0,a)×[-n,a-n), T2- = [-a,0)×[b,n),
  T3+ = [0,b)×[a,n), T3- = [-b,0)×[-n,b-n), with n = a + b. 108/108.
- (L2) Own-slot orientation rule: in that frame every Ford block's level-2 subtiles, with their signs, are fcz3's
  layout (q1 = max, q2 = min of its nonzero parents) mapped about the block centre by the transpose if the block's
  line parent is in its own slot 2, and by the quarter turn (x, y) -> (-y, x) if it is in slot 3. 216 T1 + 352 T2/T3
  blocks, 0 violations. (My earlier "coset A = identity" for T1 was wrong; the identity matches the unlabelled
  squares but not the signs. Fixed.)
- (L3) Which slot: T1±: slot 3 iff a > b (216/216). T2/T3 of denominator m, partner o (o = b for T2, a for T3), m > o:
  slot 3 iff o < m - o (T2) or o > m - o (T3) (208/208). For m = 2 and o = 1 the layout is D4-symmetric, so this
  doesn't matter. For m < o the slot really is free in the data (both values occur), and the proof quantifies it.
- [proved] For m > o, A's parents are {o, m - o}: o is a Farey neighbour of m with a smaller denominator, so it is a
  Farey parent of m. For m < o they are free: c + d = m.
- [proved] All line axes are horizontal in the frame (sec. 2.40, Lemma 5.1), so the line-facing sides are left/right.

**Theorem (item 4 on c4 = 0) [proved by z3 for all a, b >= 1 with a ≠ b, given L1-L3].** `c4z3.py`, log `c4z3.log`,
RESULT PASS. L24's fcz3 layout is copied, not imported.
- **BF**: at every k = 3 junction of X's level-1 web, the two-square block's squares are vertically stacked. So x is
  on a line-facing side and is not a corner. 240 cases, all UNSAT. This gives (B-F) on c4 = 0.
- **JUN**: at those junctions with A Ford:
  - A = T1± gives one-owner (word FF);
  - A = T2±/T3± gives a same-sign split ({E1,E3} or {E4,E2}).

  240 cases, all UNSAT, with A's parents and slot quantified where free.
- **CEN**: at the centre, T1+ and T1- each own a vertical pair, and each pair is a same-sign split. 4 checks UNSAT.

**Non-vacuity, all as expected.**
- (i) The BF hypothesis is SAT.
- (ii) Dropping the 3-owner hypothesis gives a horizontal pair (SAT).
- (iii) The negated CEN clause (an opposite-sign pair) is SAT at the nearby non-junction seam ends on T1±'s
  horizontal sides. This is the control the orchestrator asked for.
- (iv) CEN with the other orientation is violated (SAT).
- (v) The JUN hypothesis is SAT.
- (vi) JUN with L3 flipped fails in 4 cases. So L3 is really used.

Together with sec. 2.40 this closes item 4 for c4 = 0: the centre, slot 1, and slots 2/3 with c4 = 0. That holds
modulo L1-L3, which are [cert], not proved. Proving them would mean deriving Def. 7.1 offsets and the level-2 labels
symbolically for a Farey triple; that looks routine but is not done.

**c4 > 0 (slots 2/3, 808 junctions at 600): the AFF route.** Data from `c4p_series.py`, logs
`c4p_series_300.log` and `c4p_series_600.log` [cert].
- **Series.** X has parents {A, Y, pred}, where Y is the older of the two non-A parents. The one-parameter series with
  A fixed is the Apollonian chain on {A, Y}. Walk back X <- pred while pred's parents contain A and Y; the walk
  length is the index k.
- **Positions are constant along each series.** The x-position in A's frame (one of the eight seam ends) is the same
  at every k: 376/376 (series, A label) at 600, 168/168 at 300. This is vacuous on the 100 singleton series; it is a
  real check only on the 88 multi-circle series (176 (series, label) pairs) at 600 (R16). So along a fixed series
  the claim at A is literally the same statement, and AFF in k is not even needed for it. What AFF would be needed for is to show the junction
  stays at that position for all k.
- **Not finitely many series [proved].** Every Ford circle A with q >= 2 is the slot-2/3 parent of some generic X
  with c4 > 0, for example a child of (A, Y, pred) with Y not the line. Each such A gives its own series, so no
  finite family of per-series statements covers all A. The data show the growth:

  | K | series (A, Y, base) | distinct A | distinct (A, Y) |
  |---|---|---|---|
  | 300 | 84 | 22 | 50 |
  | 600 | 188 | 42 | 118 |

  Chains are short (k <= 8), and 100 of the 188 series at 600 are singletons. A is any Ford circle of any
  denominator (2..8 at 600), and Y is F/U/D/g. So per-series AFF + z3 (L27 10.2 style) cannot close c4 > 0: it would
  give infinitely many families.
- **Finite owner pattern** (what a proof could use instead). The other two owners at x are always one of:
  - (Y-block, pred's T1 block): the triple point of X's three parent blocks, 424;
  - (pred T1+, pred T1-): the seam of X's newest parent hitting A's line-facing side, 384.

  In both, x is the point where blocks of X's own parents meet A's line-facing side. So the needed lemma is a
  compatibility statement: such a meeting point on a Ford block's line-facing side lies at offset q1 or q2 of A.
  That is the c4 = 0 picture (offset b at T2+, sec. above) generalised to a generic Y. It would follow from
  Def. 7.1 offsets for the triple (A, Y, pred) with A Ford, with A's two parameters plus Y's v-vector. I have not
  found a finite reduction of Y. This part stays [cert to 600].

**Status of item 4.**
- (B-F) reduction [proved].
- Slot 1 ⟹ c4 = 0 [proved].
- c4 = 0 [proved by z3, given L1-L3; L1-L3 derived in sec. 2.42, so proved given L23 11.16 FE plus the size-2 base].
- c4 > 0 [cert only]; AFF per series does not close it (unbounded series count); the open lemma is stated above.

### 2.42 L1-L3 derived from L23's Ford frame equivariance: c4 = 0 proved outright (orchestrator suggestion 1)

`c4z_derive.py` (log `c4z_derive.log`, RESULT PASS) is a sympy script. It copies five helpers from L23's
`annals_fordframe.py` at 93a6d88 and marks them in the file; nothing in lines/L23 is modified.

**Setting [proved by construction].**
- A c4 = 0 circle X is the child of a Ford circle C (size n = q1 + q2, q1 > q2 >= 1, line L) that replaces C's line
  slot.
- My stored slots are annals_odo's `enumerate_quads` slots, because L24's build_all calls it. A child of rotation r
  has parents (C, A[1], A[2]) and vectors (b21 - i b32, b32, b13 + i b32).

**STORED [proved by construction, every q >= 3].** A Ford circle's stored slot 1 holds its larger Ford parent.
`enumerate_quads` gives every child stored parents (C0, A[1], A[2]), where C0 is the parent node's circle, and a
proper quadruple has c0 greater than its parents (Annals l.840). So stored slot 1 is the child's largest parent
(R16, referee_17 sec. 14). Data: "P1 den = max" holds for 568/568 blocks, as corroboration. So only two role
placements occur: line in slot 2 (FE class "mirror") or line in slot 3 ("cw").

**Checks.** Each one runs for L = (±1, 0) and both placements. C's vectors come from FE: g_C(p54(q1, q2)).
- **(L1) [proved, 4 cases].** X's six Def. 7.1 pieces are placed at s (v_kj - i v_kj)/2. Under one D4 map g_X they
  equal the canonical boxes of c4z3.py, with a = X's slot-2 size and b = X's slot-3 size.
  - g_X = z for L = (1,0) and g_X = -iz for L = (-1,0). These are exactly the two D4 classes the data showed (0 and
    3).
  - The six squares fill the tile: total area 2(n² + a² + b²) = c(X) by Descartes with c4 = 0 [proved].
- **(L2) [proved, 12 cases].** Take any Ford block B with the same line, own sizes r1 > r2, and either stored
  placement. Apply g_X to B's signed level-2 pieces. The result is fcz3's layout mapped by the transpose (line in
  B's slot 2) or by z -> iz (line in slot 3), with {E1, E3} one sign. This includes B = C (T1).
- **(L3) [proved, combinatorial, 8 cases].**
  - T1: C's line is in slot 3 iff a > b.
  - T2/T3 with m > o: B is the parent of C's quadruple, and C replaced B's (m - o)-parent. B's line is in slot 3 iff
    o < m - o (B in X's slot 2), or iff o > m - o (B in slot 3). Checked for both placements of B and both orders of
    o and m - o.
- **Not covered by FE.** Ford blocks of size 2, which have c = 4 (FE needs c > 4), remain a trivial base: their
  layout is four unit squares, D4-symmetric, so c4z3 quantifies their orientation (c4z_layout: all four D4 matches).
- **One map per σ-pair (R16, referee_17 sec. 13.1).** z3 encodes one map per orientation class, h5 or h1. The
  layouts match under both members of a σ-related pair ({h5, h7} or {h1, h3}), and every claim is σ-invariant: σ
  about the block centre swaps E1 ↔ E2 and E3 ↔ E4, which preserves the same-sign partition, and a one-owner pair
  stays one-owner. So encoding one map per pair is sound.

**Status: item 4 on c4 = 0 (sec. 2.41: BF, JUN, CEN) is [proved given L23 11.16 FE (PASS WITH FIX by R19, referee_20; CL premise proved there sec. 2.2) plus the
trivial size-2 base].** Through FE it also rests on Def. 7.1 / Lemma 5.1. The scripts now exit with status 1 on FAIL.

c4z_layout.py stays as corroboration, and its rules agree with the derivation. The c4z3.py header now records the
fcz3 provenance: L24 28bcd18.

### 2.43 c4 > 0: what L23's Ford tools give, and what they don't (assessment, no new claims)

- **annals_fordbase.py (11.14)** is Lemma 7.3 for a Ford tile F in its own frame. It covers F's level-1 pieces, F's
  lattice neighbours F + v_i0, and the T3-T5 triples built from F's parent tiles. In that frame A's line-facing seam
  ends are explicit: left side at y = q2, right side at y = q1 (11.14's eps = -1 frame).
- **annals_r2_sym.py** places a generic quadruple's PARENT tiles as ±w_i + A v01 + B v02. That is a statement about
  X's own pieces.
- **The c4 > 0 lemma needs a link between the two.** The two other owners at x are X's level-1 pieces of Y and pred,
  or pred±. Both are generic tiles, so their corners on A's side are not explicit polygons. Neither tool says where
  a generic sibling's corner falls on A's side. The c4 = 0 proof worked only because there every block is a
  square.
- **The data points to the world-compatibility form.** At every junction, the two other squares lie, in A's world,
  in the line-direction neighbour F + v30 (sec. 2.40: (B-F) holds at 1,240/1,240). In A's world, A's right side
  meets that neighbour's left side, whose seam end is at height q2, while A's own seam end is at q1.
- **Candidate lemma.** A level-1 junction of X on A's line-facing side is a seam end of A or of A's line-direction
  world neighbour. Seen from A, both are among the eight positions.
- **What proving it needs.** It needs X's odometer near x to agree with A's world odometer. That is LAP 10.4-type
  input (L24), not a new symbolic engine. I have not proved it. c4 > 0 stays [cert to 600].

### 2.44 The c4 > 0 lemma, stated precisely: only (B-F) is needed, and it is the Ford instance of (R1-base) [open]

**What is needed [proved, from L24 LAP.md 10.3/10.5, read-only].** LAP's Theorem 10.3 consumes, for a Ford A, only
(B) clause 2: x is a non-corner vertex of a line-facing side of A. Lemma 10.5 (fcz3, proved) then produces the
same-sign Ford split, at A or further down. So the "x is a seam end of A" form (sec. 2.40, 2.43) is stronger than
what the program uses. Sec. 2.40's reduction says the same: (B) at Ford A ⟸ (B-F). For c4 = 0, (B-F) is BF of
c4z3.py, now [proved] (sec. 2.42). For c4 > 0, (B-F) is what remains.

**Lemma (B-F, c4 > 0) [open; cert 808/808 to 600, sec. 2.40].**
- *Hypotheses.* X is generic with c4(X) > 0. x is a vertex of T_X whose four squares lie in T_X and are owned by
  three distinct level-1 pieces of X. A is the piece owning two of them, and A is Ford (then A is in slot 2 or 3,
  sec. 2.40).
- *Conclusion.* x lies on a line-facing side of A, i.e. the two outside squares lie across a side whose outward
  normal is ±v(L, A).
- *Equivalent world form.* In L23 11.14's frame for A, F = [0,q)², with
  - the line neighbours F ± v30 = F ± (q, 0) on the left and right;
  - F + v10 = F + (-q1, q) and F - v20 = F + (q2, q) above;
  - F - v10 and F + v20 below.

  A's only two-square boundary vertices that are not two-tile points of A's world are its world triple points
  (q2, q) on the top side and (q1, 0) on the bottom side. Non-corner two-square vertices on the top/bottom sides
  other than these are excluded too, since they would have both outside squares in one non-line neighbour, contrary
  to (B-F). So (B-F) says: **x is not on A's top or bottom side**. In particular X's level-1 junction positions avoid
  A's world triple points, which are ρ's of A's world triangulation, the common vertices of (F, F + v10, F - v20)
  and of its central image.
- *So this is (R1-base) for Ford C.* (R1-base) (sec. 2.35) says that for generic C, Ω(C) avoids 𝒜(C) ∪ J(C), the
  ρ's of C's string/world triangulation. (B-F, c4 > 0) is the same statement with C Ford: Ω_Ford(C) avoids C's world
  triple points on its non-line-facing sides. The two sides of it are:
  - the X-level ρ: a level-1 junction placed by Def. 7.1 offsets of X's generic quadruple;
  - the C-level ρ: explicit in (q1, q2) by 11.14 and FE.

**Is the needed input proved anywhere? No.**
- LAP 10.4 (Diamond continuation, dcz3) and 10.5 (Ford continuation, fcz3) are statements about A's own tile and
  world. They take (B) as input and do not produce it.
- referee_19 sec. 6 proves the ρ data transport v' = e v, a' = e(a - (1+i) conj v), and the tile layout, for
  right-line Ford circles. That transports A's own frame between line classes; FE (L23 11.16) already gives A's frame
  in every class. Neither places X's other level-1 pieces relative to A.
- What is missing is the X-side placement: where X's Y- and pred-pieces meet A's boundary, for generic Y. It is
  exactly the missing ingredient of (R1-base): a Def. 7.1-level junction of a generic quadruple compared with the
  member's own triangulation. Here the member's triangulation is explicit (Ford), so it is the easiest instance of
  (R1-base).
- **Proposed owner: L24, as the Ford case of (R1-base),** with the same method, whatever it is for generic C. The
  generic κ-comparison is replaced by the explicit Ford world from 11.14/FE. If (R1-base)'s proof goes through
  L23's vertex-level 7.3 induction, the Ford base of that induction (L23 11.14) is where this case lives.

**Heuristic, for whoever takes it (not checked).** Lemma 5.1 gives v(L, A)² = w_L c_A. The tile directions are
"square roots" of packing directions, so A's line-facing normal corresponds to the tangency direction toward L, and
the top/bottom normals to the far side of A (between its two Ford parents). The c4 > 0 circles X with A as slot-2/3
parent sit in the gaps of A adjacent to L, between L and a Ford parent. The far gap is where the c4 = 0 circle and
its descendants live; at c4 = 0, BF holds anyway by c4z3. A proof might bound the argument of cent(T_Y) - cent(T_A)
from Def. 7.1 by the gap's angular range. I have not tested this.

### 2.45 The weak-(R2) bridge, as a cert: the squares at x agree, the circles do not [cert to 600]

`r2_bridge.py` (logs `r2_bridge_300.log` and `r2_bridge_600.log`). It copies L23's `annals_r2_rot.py` (6a02799):
the row selection, and the rotated tilde complex K' of Q. It imports annals_succ and annals_odo read-only. It runs on
every even-s T4 row with Q generic and at most one unit parent.
- **Rows.** 3,400 at 600, matching L23. 3,092 have r2_rot's status "3 K'-cells at x, X, Y, Z unions of K'-cells".
  The other 308 have 3 cells but some member is not a union. At 300 there are 960 rows (888 + 72).
- **Canonical successor.** It is unique on every row: annals_succ's G(Q) face f + λ nesting in X, Y, Z (sec. 2.33).

| check | result at 600 |
|---|---|
| (S1) the partition of the 4 squares at x by K'-cell equals the partition by canonical member | **3400/3400** |
| (S2) the corresponding K'-cell has the canonical member's circle: two-square member | 2236 equal, **1164 differ** (on the 3092 rows: 2030 / **1062**) |
| (S2) the same, one-square members | 4564 equal, 2236 differ |
| (N) the largest box (2r × 2r about x) on which all three pairs agree as square sets | r = 1: 1400, 2: 876, 3: 564, 4: 408, 5: 108, 6: 28, 7: 16 |

**The bridge as proposed fails.** "Each K'-cell of the weak triple owns the same squares at x as the canonical piece
of the same circle and label" is false.
- The squares at x always agree.
- The circles differ in a **fixed** way: there are exactly 8 label tables, canonical -> K', one per face family and
  s ∈ {0, 2}. For example:
  - (R10, T1-, T2+) -> (T3+, T1+, T2+): 644 rows; here R10 (circle C1) corresponds to a rotated T3+ cell (circle C3);
  - (R11, T1-, T3+) -> (T1-, T1-, T3-): 412 rows.

  So a K'-cell is a rotated piece of a *different* circle whose corner coincides with the canonical piece's corner at
  x. The agreement is local only: radius 1 (just the 2 × 2 box) in 1400 rows, never beyond 7.
- First failure, on an r2_rot-OK row:
  - circle (57, 97+42i), face T1+@0 T1-@(0,1) T3+@(0,1), source (R10, T1-, T2+), s = 0, Q = (28, 49+20i);
  - canonical -> K': T1- -> T1+, T2+ -> T2+, R10 -> T3+.

  The two-square member is first different on the row with source (R11, T1-, T3+), s = 2, of the same circle.

**What this means for JC.**
- JC's consumers (sec. 2.31/2.34 recursion, 2.35 closure, EF-4; my 21:37 answer) need the two-square member U as a
  Def. 9.3 piece of its own circle C_U. 𝒜(C_U) and J(C_U) depend on C_U and its frame.
- The weak triple gets U's circle wrong in 1062 of the 3092 rows. So the weak form, even with (S1), does not supply
  U.
- **What would bridge it (a local fact; not proved):**
  - (S1) plus the fixed label table hold on all rows.
  - Proposed **local corner lemma**: at a face's triple vertex ρ_f, the 2 × 2 ownership pattern depends only on the
    face type, and the same holds for the rotated figure.
  - Then the canonical members own the K' partition's squares at x. With the weak triple's touching, that gives the
    canonical successor at x.
  - This is a statement about L23's RHO/P4 tables: ρ = cent + κ(face type), together with the 2 × 2 pattern at ρ per
    face type. It is not a statement about global tile shapes. Whether L23's P4 already proves the pattern
    per face type, I have not checked.
- **Status.** (R2) canonical stays [cert to 600]. The weak-to-canonical bridge needs that local corner lemma.

### 2.46 Even-s T4 rows: no corner lemma needed. An (F2) count proves (S1), and the JC successor is centred on the two-square T_Q-translate

**P4 does not contain the 2 × 2 pattern.** L23 REPORT 11.7 / M26 and `annals_rho.py` give, per face, the source triple
(proved) and the unique common vertex ρ_f ([cert to 600]). They say nothing about who owns which square at ρ_f, and
nothing about the K'-figure. I did not prove the corner lemma of sec. 2.45, because a simpler argument makes it
unnecessary.

**Setting.** An even-s T4 row has source (X, Y, Z) for the quadruple Q:
- X = T_Q, the centre;
- Y = T_Q + w with w = i^s v_i0 ∈ Λ \ L;
- Z = the parent tile at i^s (v_i0 + v_0i)/2.

The L-complex is Q's tilde tiling translated by L = L_Q (Claim 7.7). Its inputs:
- it is a tiling by 6.1-EDGE at level Q (induction hypothesis);
- (F2): no lattice vertex lies in 4 cells (R16, referee_17 sec. 1.1; REPORT 11.18 marks it as not independently
  checked).

**Lemma C [proved, given 6.1-EDGE at level Q, (F2), L23's input (a) = annals_r2_sym, H_Z and H4].** Let W ∈ {X, Y}
and read everything in W's frame (translation by -t_W, so W = T_Q). Use **the L-complex centred on W**: Q's tilde
cells placed at W, translated by L. For W = Y, in X's frame this is the L-complex translated by w ∉ L (R16 FIX 1).
Hypotheses:
- H_Z: Z's squares at x lie in Z's tilde part. Removed in sec. 2.47.
- **H4 (R16 FIX 2):** all four squares at x lie in X ∪ Y ∪ Z, with one member owning two of them. This does not
  follow from touching alone. It is the (T7) hypothesis that the current state at x is a 2-1-1 triple (sec. 2.34
  notation), inherited along the trace. On these rows it holds 3,400/3,400 at 600 and 14,200/14,200 at 1500
  (`r2_bridge.py`: every row has a two-square member).

Then:
- exactly three cells of the L-complex meet x;
- one of them owns W's squares at x, one owns Z's, and one owns the third member's;
- the W-cell and the Z-cell lie inside W and Z.

*Proof.*
1. W = T_Q is the union of its six tilde cells, so it is a union of L-cells.
2. In either frame, Z's offset from W is i^s (v_i0 + v_0i)/2 (from X), or i^{s+2} (v_i0 - v_0i)/2 (from Y, since
   Z - Y = i^s (v_0i - v_i0)). Both are rows of annals_r2_sym (all s, both signs, proved). So Z = T_j^σ + μ with
   μ ∈ L, a full piece. By H_Z its squares at x lie in the tilde cell T~_j^σ + μ ⊆ Z.
3. A cell owning a square of the third member at x is distinct from every W-cell, since those lie inside W and the
   square does not. It is also distinct from Z's cell at x, which lies inside Z while the square does not. (Only
   distinctness is used. The cell may well meet Z elsewhere: for Z = T1+ + μ, the T1- cell covering Q4^- + μ meets
   Z; R16.)
4. Hence at least 3 distinct cells meet x: one for W, one for Z, at least one for the third member. By (F2) at most
   3 do. So there are exactly 3, one per member. By H4 the four squares are the members' squares, so each cell owns
   exactly that member's squares at x. ∎

*Consequences.*
- **(S1) is proved**, with the L-complex in place of K'. The partition of the 4 squares at x by cells equals the
  partition by X, Y, Z. Three cells at a vertex form a face of the dual triangulation, so x = ρ_Q(f) + λ for one
  face f and λ ∈ L (ρ's distinct, P4).
- If W is the two-square member, its cell U is a Def. 9.3 piece of W, or T~1+ ⊆ T1+. The hierarchy piece owning both
  squares is then U, or T1+ ⊇ U. If Z is the two-square member, U = Z (depth 0), and x is a face vertex in W = X's
  frame, where U = Z is a cell (R16 FIX 3).
- **What Lemma C does not give:** that the third member's cell (the member that is not a union of cells in that
  frame) lies inside it. That is L23's nesting lemma (11.18), and JC does not need it for U.

**The JC successor [cert to 1500, `r2_bridge.py`, logs 300/600/1500].** Centre on the two-square T_Q-translate.
- W = X when the two-square member is X or Z. This is annals_succ's canonical successor, unchanged.
- W = Y when it is Y. This is the **Y-centred successor**: annals_succ's matcher run in Y's frame, where Y's pieces
  are exactly Q's pieces.

| rows at 600 | 3,400 (3,092 r2_rot-OK + 308) |
|---|---|
| two-square member X | 1,164: canonical; U is X's Def. 9.3 piece |
| two-square member Y | 1,164: Y-centred match unique; U is Y's Def. 9.3 piece and owns both squares |
| two-square member Z | 1,072: canonical; U = Z |
| H_Z | 3,400/3,400 |
| failures | 0 |

At 300: 960 rows, 0 failures. At 1500: 14,200 rows (12,832 r2_rot-OK + 1,368), two-square X 4,900 / Y 4,900 / Z 4,400,
H_Z 14,200/14,200, 0 failures; (S1) 14,200/14,200; the two-square circle mismatch is again exactly the 4,900 Y rows.

**This explains sec. 2.45's mismatch.** The two-square member's K'-circle differs from the canonical member's in
exactly 1,164 rows, exactly the Y-two-square rows. In those rows the X-centred canonical member inside Y is an L-cell
that is not in Y's hierarchy: it is never a Def. 9.3 piece of Y, and in some rows not inside any single piece. It is
also not U. Data: the Y-member is "inside one subtile (deeper)" or "NOT inside any single subtile" in every Y row.

**Correction to sec. 2.33.** "U = the two-square member's Def. 9.3 subtile at x", read against annals_succ's
X-centred canonical successor, is false on the even-s T4 rows whose two-square member is Y (1,164 at 600). The fix is
the Y-centred reading above. Secs. 2.36-2.37 certified annals_succ's match, which is "nested", not "is U". The match
is right; the identification with U holds only after this recentring.

**Status for JC's consumers** (secs. 2.31/2.34 recursion, 2.35 closure; see sec. 2.45). **Scope (R16):** Lemma C
supplies 2.31's (R1) premise (x is a level-Q face vertex with U as two-square cell) and 2.35's base position. It does
**not** supply 2.34's (R2): "the successor source triple is a 2-1-1 T4/T5 triple with U or U's child as two-square
member". On even-s T4 rows that stays the matcher [cert] (r2_bridge JC successor, 14,200/14,200 to 1500). It is held
pending L32's nesting-lemma attempt.
- On even-s T4 rows, what the next step uses is proved by Lemma C, given (F2), 6.1-EDGE at level Q, annals_r2_sym
  and H_Z:
  - U is the hierarchy piece of the two-square member;
  - x = ρ_Q(f) + λ is a face vertex of Q's triangulation in U's own frame, with U as its two-square cell.
- H_Z is [cert] (3,400/3,400 at 600; 14,200/14,200 at 1500). The full-T1+ placement with x on Q4^- never occurs on these rows.
- The nesting of the third member, and L23's weak/rotated route, are not needed for this.
- Still open:
  - H_Z as a proof;
  - the other (R2) families (T5, odd-s T4, overlap-adjacent): Proposition A covers them modulo the 348 overlap rows,
    which are L23's;
  - (EF-4).

### 2.47 H_Z is unnecessary: Lemma C with the σ-tilde complex [proved]

The full-T1 placement was the only place Lemma C (sec. 2.46) needed H_Z. Choosing which of the two T1 pieces is
tilded removes the hypothesis.

**Two tilde complexes.**
- K is Claim 7.7's complex: cells T~1+ = T1+ \ Q4^-, T1-, T2±, T3±, translated by L = L_Q.
- K_σ = σ(K), where σ is the central symmetry about cent T_Q.
  - By Lemma 9.5 [cited; used in L27 W2 10.1] σ maps T_Q to itself and T_i^+ to T_i^-.
  - The overlap T1+ ∩ T1- = Q4^- (Def. 7.1's prescribed overlap; L23 11.7 P.periodic) is mapped to itself.
  - So σ(T~1+) = T1- \ Q4^- = T~1-. With σ(c + λ) = σ(c) - λ and -L = L, K_σ has cells T1+, T~1-, T2±, T3±,
    translated by L.
  - σ is an isometry of the square grid, since T_Q is σ-invariant. So K_σ is again a tiling satisfying (F2), and
    T_Q is a union of its cells at λ = 0.

**Lemma C' [proved, given 6.1-EDGE at level Q, (F2), annals_r2_sym, and Lemma 9.5].** This is Lemma C (sec. 2.46),
with H_Z dropped.
- In W's frame, Z = T_j^σ' + μ is a full piece with μ ∈ L (annals_r2_sym, all s and both signs).
- If (j, σ') ≠ (1, +), use K. Z is then a cell of K: T1- and T2±, T3± are never tilded in K.
- If (j, σ') = (1, +), use K_σ. There T1+ is a full cell, so Z is a cell of K_σ.
- In both cases, W = T_Q is a union of cells and Z is a single cell. The count argument of Lemma C then goes through
  verbatim:
  - exactly three cells meet x, one per member;
  - x = ρ(f) + λ for a face f of the dual triangulation of that complex;
  - the W-cell and the Z-cell are nested in W and Z. ∎
- In the K_σ case the face is a face of σ(G(Q)). Its ρ is σ of a P4 vertex of Q, and its cells are σ-images of
  Q's cells. The two-square member's cell is still a Def. 9.3 piece of W or Z, or a tilde subset of one. So U, the
  hierarchy piece owning both squares, is unaffected.

**Consequence (corrected after R20, referee_21 sec. 14: caveat PASS WITH FIX).** On K_σ rows (Z a full T1+ placement
with offset in L_Q and Q4^- present: 308 rows at 600, R20's count with the L_Q test, now also r2_bridge's), only
**(U, x_U, the squares at x)** is passed on: U is the hierarchy piece owning both squares, and its position. "x is a
face vertex of G(Q)" on those rows still needs H_Z ([cert]: 308/308 at 600). So 2.34's (R2), the annals_succ match
and any Ω-closure via face labels stay [cert] there. On all other even-s rows (K-rows) Lemma C' gives the G(Q)-face
directly. Earlier wording, superseded: 2.31's (R1) premise and 2.35's base position are proved; 2.34's (R2) successor
triple is not; it stays [cert], see the scope note in 2.46:
- U is the hierarchy piece of the two-square member, with x a vertex of a face of Q's triangulation (or of its
  σ-image) in U's frame.
- The proof is Lemma C' with the Y-centred recentring (sec. 2.46), given 6.1-EDGE at level Q, (F2), annals_r2_sym and
  Lemma 9.5.
- The data corroborate it: `r2_bridge.py` JC successor, 3,400/3,400 at 600 and 14,200/14,200 at 1500. The former
  H_Z rows (H_Z held on all of them) are now only corroboration.
- **Caveat for the referee.** In the K_σ-case rows, Lemma C' places x at a face vertex of σ(G(Q)), not necessarily of
  G(Q). JC's next step uses the face only through:
  - U (frame data, unaffected);
  - (R1) at U, whose base (R1-base) is stated on actual junction positions Ω (sec. 2.35), not on K's labels.
  (H4 is needed here as in Lemma C.)

  So I believe the σ-reading suffices. The referee should check this point. The data show x is also a K-face vertex
  on every such row (H_Z held 3,400/3,400 and 14,200/14,200), so annals_succ's K-labelled match exists there too.

**Remaining (R2) item for JC: (EF-4) only (L23).** Per the orchestrator:
- the 348 overlap rows were a classifier bug (L23 M51);
- T5 and odd-s T4 are proved (Prop. A local form + Lemma B, M53).

### 2.48 R20's mirror offsets (φ, M): no JC script reads a mirror face's offset

R20 (docs/referee_21.md) finds that "G_m = φ(G)" with face offsets kept literally is false for 8 of 12 faces. A
mirror "@(a,b)" must be read through M(a,b) = (b - a, b) on (v01, v02). Here is what JC and my scripts use.
- `up_succ.py` and `r2_bridge.py` (copies of / imports from annals_succ):
  - a mirror face is used only by NAME, as a dictionary key;
  - its members are the σ-renamed source tiles (`mren`), placed by `config` from the real vectors;
  - its vertex comes from `rho_table` on the real tiles.

  No "@(a,b)" string is parsed.
- `rho_cross.py` parses face strings, but only from `annals_rho_600.log`. That log holds Annals-order circles (no
  --mirror), and the script keeps only faces whose members are all at offset 0.
- `mirror_sym.py` (sec. 2.38) checks σ-images of R-triangles and P2 triples as identities of linear forms in the
  mirror engine. Positions are computed from vectors, never from face offsets.
- `grep` finds no other "@(" parser in lines/L21.
- JC text, sec. 2.38: "E := σ(E_fig)" is taken on tiles, i.e. on placements computed by the mirror engine. Read with
  face offsets, it must go through M, as R20 says. As placements it is what mirror_sym verified, so no claim changes.

So no JC claim or script depends on reading a mirror face's offset literally.

### 2.49 2.34's (R2) on even-s T4 rows: Lemma C' plus (P4+) (off the critical path, see 2.50 B / 2.51)

**Dependency, as it now stands (replaces the first version's audit, which R21 ruled FAIL; referee_22 sec. 5.1).**
(R2) asks that the successor τ' be a *2-1-1 triple* in the sense of sec. 2.34: pairwise touching, unique common
vertex x, U' owning two of the four squares and the other two members one each, of T4/T5 type, with U' = U's child.
- (T7-g), (R1), (R1-base) and the Ω-closure use only U, x_U, the squares and figure tiles (R21: PASS).
- Third-member actuality IS consumed by:
  - W2 10.12's transfer lemma ((T7-D)), which uses one-to-one nesting of all three members;
  - (EF-4) and (S-inst), where the owner of s_i' is a non-U member of the terminal triple, namely τ' of the step that
    entered it.

  R21's r22_evens_face finds, among the 3,400 even-s rows, τ' with a Ford centre in 1,372 and a Diamond centre in 516.
- On a trace, these consume actuality only on the rows the trace takes. By 2.50 B ([proved], refereed R21) those
  rows are never even-s T4.
- So this section's result, which gives only (U, x, the squares, figure-tile τ'), is not needed by JC, and it would
  not suffice for (EF-4) or the transfer lemma on an even-s row. It stands as a self-contained result about even-s
  rows.

**The step.** Let W be the two-square T_Q-translate, or X if Z is the two-square member (sec. 2.46). Lemma C' (sec.
2.47) gives:
- x = ρ(f) + λ for a face f of the complex centred on W (K or K_σ);
- exactly three cells at x, one per source member, owning 2-1-1;
- the W-cell and the Z-cell nested.

Take τ' = S(f) + λ, the source triple of f translated. It is an exact T4/T5 instance at level Q (P1/P2, proved),
touching with common vertex x (Lemma 7.3 T4/T5 at level Q; P4).
- **K_σ rows (R21 FIX, referee_22 sec. 5.2).** There f is a face of σ(G(Q)), and the source is
  σ(S(σ^{-1} f)) + λ. σ permutes the 18 figure tiles (T_i^± -> T_i^∓, R_i^t -> R_i^{t+2}, Q ↔ S). It maps a T4/T5
  instance with rotation s to one with rotation s + 2, so the source is again an exact T4/T5 instance. Read in
  annals_succ's G(Q) labels, the step needs H_Z (sec. 2.47 Consequence). It remains to show (P4+): τ' owns all four squares
at x, 2-1-1, and its two-square member is U or U's child.

**(P4+) for the 8 Claim-7.5 faces [proved, given Lemma C'].** For these faces, P1 (L23 11.7) makes the source
triangle's tiles exactly the face's tiles, as full figure pieces (T_i^± or R-tiles, i.e. T_i^± + L vectors).
- Each source member s contains its face cell c(s): s = c(s) except s = T1+ + μ, where s = T~1+ + μ ∪ (Q4^- + μ).
- The extra part Q4^- + μ lies in the T1- cell at the same offset μ. None of the 8 faces contains T1+ and T1- at the
  same offset; only the two overlap faces do. So that cell is not one of the three cells at x, and s owns no extra
  square at x.
- On K_σ rows apply the same argument to σ's figure. The exceptional member, the one with an extra overlap part, is
  then a T1- placement: σ(T1+ + μ) = T1- - μ, whose extra part σ(Q4^-) - μ = Q4^- - μ lies in the T1+ cell at the
  same offset (R21 FIX).
- By Lemma C' the three cells at x own 2-1-1. So the three source members own exactly the four squares, 2-1-1.
- The two-square source member is the full piece of the two-square cell. In W's frame that cell is W's piece at
  offset 0, so the member is U. If Z is the two-square member, the cell is Z, so the member is Z. ∎

**Which faces occur.** On even-s T4 rows the successor face is always one of the 8 Claim-7.5 faces [cert, 600]. The
source sets are (R10,R23,T1-), (R10,T1-,T2+), (R11,R32,T1-), (R11,T1-,T3+), (R20,R33,T2-), (R20,T2-,T3+),
(R22,R31,T3-), (R31,T2+,T3-), in both the X-centred and the Y-centred readings (`r2_bridge.py` "SUCC FACE SOURCE").
No T-only or overlap face, i.e. no Q/S source, ever occurs. This is consistent with L32's 12-entry successor-face
function.

**(P4+) in general [cert, `p4plus.py`].** On every circle and all 12 faces, the source triple at ρ_f is 2-1-1 and
covers the four squares: 10,080/10,080 at 600 and 36,912/36,912 at 1500.
- For the 4 P2 faces the two-square source is a Q/S sub-piece. There (P4+) is a "one sub-piece of T1± owns both
  squares" statement, which is not proved here.
- Those faces do not occur as even-s successors, so this does not affect the result.

**K_σ rows (after R20).** On the 308 K_σ rows at 600 the face f in the step above is a face of σ(G(Q)), and
S(f) + λ, P1/P2 and the (P4+) argument are stated for G(Q)'s faces. So on those rows this section relies on H_Z
(x is a G(Q)-face vertex), which is [cert] 308/308. The [proved] status below is for the K-rows only.

**Status of 2.34 on even-s T4 rows: [proved] on K-rows, [cert] (H_Z) on the 308 K_σ rows**, given:
- Lemma C' (6.1-EDGE at level Q, (F2), annals_r2_sym, Lemma 9.5, and H4 = the current state is 2-1-1, inherited along
  the trace);
- P1/P2;
- Lemma 7.3 T4/T5 at level Q;
- the input that the successor face is a Claim-7.5 face (8 of the 12): **[proved, L32 NOTES 7.5]** (`p4face.py`,
  e2e1a4d: P2 faces are exactly the single-offset faces, and Z's offset μ is nonzero for every even-s type). R21
  re-certified it gated and nesting-free (3,400/3,400).

With L32's proof the step is fully proved (on K-rows in G(Q)'s labels, and on K_σ rows in σ's labels). The
K'-bridge is not used.

### 2.50 Audit of every consumer of 2.34's (R2), and the reachability fact: no junction chain ever uses an even-s T4 row

This is for R21. Line references are to `claude/sleepy-newton-ik980m` (JC.md: this branch).

**A. Consumers of (R2) / (T7) outputs, and what each reads.**

| # | consumer | where | reads from (R2) | needs the non-U members as actual pieces? |
|---|---|---|---|---|
| 1 | (T7-g) restated: (R1) + (R2) | JC.md 2.31, l.1176-1215 (the (R2) bullet at l.1209) | the next state is a 2-1-1 T4/T5 triple at v; its two-square member U' | no: (R1) reads only U' and "v is a parent-level ρ" |
| 2 | (T7) consolidated, the (R2) row | JC.md 2.34, l.1311 | as 1 | no |
| 3 | (R1) ⟸ (R1-base) + (Ω)-closure | JC.md 2.35, l.1331-1350 (closure, l.1346) | the intermediate state (C_U, x_U, squares) is a base position | no: U's position only |
| 4 | Definition of U, V', W' | JC.md 2.33, l.1276 | V', W' refined "exactly when the canonical successor refines them" | defines them as figure tiles; consumed only by 1-3, 7, 8 |
| 5 | LAP Theorem 10.3, (P) ⟹ (N1) (superseded on the main line: LAP 10.4 status note; Corollary 2.54.1) | L24 LAP.md 10.4, l.1191-1250 (theorem at l.1232) | (P) and (B) only, along A's tower | no: it reads A's tower, not (R2) members |
| 6 | (B-F, c4 > 0) route (b), the (R2) traces | L24 LAP.md 14.4, l.1921-1925 and (iii) l.1976-2000 | successor faces from the Y-generic Ford-A junctions | open route, not a proof; its chains use only T5 and odd-s T4 (its own data) |
| 7 | Dgg chains: transfer lemma | L27 W2.md 10.11 (l.472) and 10.12 (l.504, lemma at l.516) | canonical (R2) at each step: A_{j+1} = A_j or a Def. 9.3 piece of A_j | **yes, all three members** (R21 FIX): it places sq_A by excluding it from the members nested in the two other old members, so it needs one-to-one nesting of all three; harmless on T5 / odd-s rows (l.497) |
| 8 | (EF-4) tile part (owners: L23 11.21/11.22 and L27) | L23 REPORT 11.21, l.2875ff (status at ~l.2953) | (R2)'s instance identification: each member is "=" or "sub" of a source member | **yes**: partners must be actual pieces at the terminal |
| 9 | (S-inst) / (S-trace), the slope clause (owners: L23 11.22 statement, L27 proof) | L23 REPORT 11.22, l.2965ff (l.2972: "Along a (P) trace the members are ACTUAL pieces") | the same identification, for all three members | **yes** |
| 10 | the g*D*F Diamond-to-Ford passage (R21 addition) | L27 W2.md 10.11 / dgg_chain | its (EF-4) partners at the post-Diamond split come from the Diamond-terminal triple | yes, at the Diamond terminal; no even-s dependence. Which result proves (EF-4) there is open (L24 has it) |

**Verdict.**
- JC's own clauses (rows 1-5) consume only U, its position, and the fact that x is a face vertex at the next level.
- Rows 7-9 (L27's transfer lemma, L23's (EF-4) tile part, L27's (S-inst)) do consume the canonical identification
  of the non-U members along the trace.
- So the 2.49 route (Lemma C' + (P4+), no third-member nesting) suffices for rows 1-5 but **not** for rows 7-9.

**B. Reachability: [proved, refereed R21 (referee_22 sec. 6)]**; the data are a cross-check [cert to 1500]. `trace_rows.py`, logs `trace_rows_{300,600,1500}.log`.
It is a copy of L24's c4r2trace.py (itself a copy of L27's dgg_chain.py with the M51 inL fix). The only changes are
the start set and the tallies.
- **Start set:** every level-1 junction face, meaning the four all-@0 faces of every generic or mirror circle, with
  any type of two-square member.
- **Chains:** each successor-face chain is followed to its terminal.

| K | start faces (two-square A: generic / Ford / Diamond) | even-s T4 steps on any chain |
|---|---|---|
| 300 | 1,152 (128 / 832 / 192) | 0 |
| 600 | 3,360 (848 / 2,048 / 464) | 0 |
| 1500 | 12,304 (4,784 / 6,208 / 1,312) | 0 |

**The face graph.** Over every face of every generic or mirror circle, the row type (T5 / odd-s T4 / even-s T4) is a
function of (face name, orientation). This is checked, and it is also structural: P1/P2 fix each named source
triple's instance kind and s symbolically. The successor relation (canonical matcher) is:
- the four junction faces T1±@0 T1∓@0 T2±@0 and T1±@0 T2±@0 T3∓@0 (T4, odd s) go to the two T5 faces
  T1+@0 T2+@(1,1) T3+@(0,1) and T1-@0 T2-@(-1,-1) T3-@(0,-1);
- the two T5 faces go to themselves (or to a terminal).

So the reachable set is these 6 faces, in both orientations. The 6 even-s T4 face names (both orientations) are
**never reached** from a junction. Their successors stay among themselves.

**Consequence.**
- On every (P) trace that starts at a junction, every (R2) step is a T5 or odd-s T4 row. L23 proves canonical (R2)
  for these rows (Prop. A local form + input (a) + Lemma B; R15 PASS), with the full identification that rows 7-9
  need.
- **So JC, and (EF-4)/(S-inst) along traces, never consume (R2) on even-s T4 rows.** The even-s results (2.46-2.49)
  stand as a self-contained result about those rows, but are off the critical path.
- **Proof (R21, referee_22 sec. 6).** Junctions are the ρ's of the 4 junction faces. The row type is a function of
  (face, orientation) by P1/P1m and P2/P2m. Every transition needed goes to a T5 face, by DT2(b) (L27 W2.md 10.16,
  l.825; table row l.17). R21 proved DT2(b) in referee_22 sec. 1 for every generic Q, Annals or mirror order, with
  at most one unit parent (sec. 1.0, "What is then proved for all q"; mirror 1.6, unit parent 1.7). Given P1/P2/P4
  (L23 11.5, 11.7, 11.11, 11.20), Lemma 7.3 T4/T5 at Q (IH) and the annals_96sym placement forms, nothing in it is
  [cert]. ROOT4 and Ford/Diamond Q are terminals, so no successor is needed there.
- What was listed as needed before R21's proof:
  - the junction faces' successor is a T5 face;
  - the T5 faces' successor is a T5 face.

  Prop. A gives existence and uniqueness of the successor face; which name it gets is the content. L32 reports that
  its (S) + (L) machinery covers exactly the six non-even-s faces, so this is likely already proved there or nearly
  so. I have not checked L32's text. Until then: [cert to 1500], with a finite-graph certificate.
- The c4 = 0 centre is not a face (T1+ and T1- own two squares each). Its trace is (B)-centre (proved, 2.41/2.42)
  followed by (T7-F) directly, so no (R2) step is involved there.
- **Gap check: (R2) consumers at non-junction base states (orchestrator).** JC's base states are exactly:
  - the level-1 junctions, which are ρ's of the 4 junction faces (P4; JC 2.2 / LAP 10.3 (B));
  - the c4 = 0 centre.

  Neither has any other source of (R2) steps.
  - Ford or Diamond A at the base: their junctions are among the start faces (trace_rows starts include A Ford
    6,208 and A Diamond 1,312 at 1500), so they are covered by the 6-face closure.
  - Diamond exits (E1)/(E2) (W2 10.14): (E1) is a strict chain step, a T5 or odd-s T4 row. (E2) is a terminal.
  - Below a Diamond terminal the descent is L24 Lemma 10.4 (z3, no (R2)). The post-Diamond split's partners are row
    10, which has no even-s dependence.
  - Below a Ford terminal: none.

  So every (R2) step consumed anywhere in JC lies on a junction chain, hence among the 6 faces.

### 2.51 L27's (P-chain) (PCHAIN.md, 4026dd4): what (P) uses from (T7-g), and what consumes even-s 2.34

**(a) Does (P) use anything from (T7-g) beyond "no split at a generic level; next state = the piece holding both
squares"? No, at junction base states.**
- LAP 10.3 (l.1232ff) uses (P)(i) only as "no level from Y down to U splits, and U holds both squares". This is
  through the one-piece lemma (JC 2.22).
- It uses (P)(ii) generic, "(x_U, k_U) ∈ Ω(C_i)", only to iterate (P)(i) at the next generic level. If the chain
  gives (G') at every generic tower level directly, (ii)-generic is unnecessary.
- (P)(ii)'s Ford and Diamond clauses are what (F') and (D') supply.
- JC (2.2/2.27: JC ⟸ (P) + (B) + (EF-4) + Lemma 0 + L steps) reads the tower only through:
  - its first split being a same-sign Ford seam end;
  - the (EF-4) partners there;
  - the Lemma 0 steps on the actual tower pieces at x.

  None of these uses string-ness of the holding piece (the "C_i string tile", ct_predict's closed form), (W2_g), or
  the Ω-closure.
- I agree with PCHAIN sec. 0's audit for junctions. The c4 = 0 centre is separate: it is not a chain. Its base (CEN,
  c4z3 / c4z_derive, 2.41-2.42) and its terminal (L23 11.21 (c)) are unchanged.
- One caution for R24, outside JC proper. 2.32's statistic "U at depth 2 below Y in 48/528" means the string tile can
  skip a level. (G') replaces this with a one-level-per-strict-step tower walk. That is consistent: the one-piece
  lemma covers skipped levels in both readings.

**(b) Which steps of the 10.3 re-proof still consume 2.34 on even-s T4 rows, once (P-chain) holds? None.**
- Every chain step is a T4 row with odd s or a T5 row with even s, by PCHAIN step 2 (DT2(b), proved).
- This agrees with my independent reachability certificate (2.50, `trace_rows.py`): 0 even-s T4 steps on 12,304
  junction chains to 1500. The face graph closes on the 4 junction faces and the 2 T5 faces.
- DT2(b) is the proof of that face-graph closure, so 2.50's "[cert]" becomes [proved via DT2(b)]. Exact scope,
  answering the orchestrator: DT2(b) as stated in L27 W2.md 10.16 (l.825ff) is the label automaton for **every face
  transition of the chain**, not only at Diamond Q: "T-only face -> T5 face of the same sign, overlap face -> T5
  face of the opposite sign, T5 face -> itself". It is searched over all 12 faces of G(Q) for every Lemma 7.3
  instance type of a generic quadruple Q. R21 (referee_22 sec. 1.0) proved it "at every generic Q, Annals or mirror
  order, at most one unit parent". So it gives the successor-face name for all 6 faces (4 junction -> 2 T5, T5 -> T5)
  at generic, mirror and one-unit-parent Q. ROOT4, Ford and Diamond Q are terminals and need no successor face.
- Hence 2.46-2.49 (Lemma C', Y-centring, (P4+), and the even-s 2.34) are **off the critical path**. They stand as a
  self-contained result about even-s rows.
- The [cert] input of 2.49 (the successor face is a Claim-7.5 face) concerns even-s rows only, so it is not needed
  for JC either.

### 2.52 (JC) [N20], consolidated: statement, proof, inputs with status and referee

*R26 (referee_27) refereed this section: every part PASS WITH FIX. The fixes are in 2.54, which supersedes this
section's step (1), step (3), input table and status where they differ.*

This section stands alone (L23 PROOFMAP open question 5). Earlier sections are cited only for details.

**Statement (JC)** (L24 LAP.md 8.8).
- *Setting.* C0 is a generic circle: all three parents have nonzero curvature, and at most one is a unit. Both
  stored orders are included. T0 is its tile.
- *Points.* A **junction** is a vertex x of T0 whose four squares lie in T0 and are owned by three distinct level-1
  subtiles. Equivalently, x = ρ of one of the four junction faces of G(C0) (P4). The **centre** is cent T0 when
  c4(C0) = 0.
- *Data.*
  - A is the level-1 subtile owning two squares at x. At the centre, A is each of T1± in turn.
  - y is a lattice neighbour of x with y ∉ T(A), and e = y - x.
- *Claim.* Some piece P strictly below A on A's tower at x, with x - e ∈ T(P) and y ∉ T(P), lies in one chain with a
  piece Q containing x and y, i.e. they have identical global extensions.

**Proof.**
1. **Reduction to (E)** (sec. 2.2, [proved given Lemma 0]).
   - Let A' be the deepest piece on A's tower at x owning both of A's squares s_1, s_2, and let P_1, P_2 be its
     children through x.
   - (E): the Lemma 0 translate Q_i of P_i that owns s_i + e is an actual piece.
   - Given (E): Q_i and P_i have one global extension (Lemma 0). x and y are corners of s_i + e, so they lie in
     T(Q_i). x - e is a corner of s_i ∈ T(P_i). y ∉ T(P_i) ⊆ T(A). So P = P_i and Q = Q_i witness (JC).
   - At a junction this holds for both i, at the centre for one i.
2. **The split A' is a same-sign Ford seam end.**
   - *Junctions: L27 PCHAIN Theorem (P-chain)*, sec. 1 as corrected in sec. 6 (A1-A4) and sec. 7 (F3, F4). Follow
     the canonical successor chain from x's junction face:
     - (G'): no generic piece on A's tower splits;
     - (D'): a Diamond piece is entered at a pole and descends to a same-sign c = 4 Ford split (L24 Lemma 10.4);
     - (F'): at a Ford-centred terminal (any c), and at a Diamond-centred terminal whose two-square member is the
       c = 4 Ford parent, A_n splits same-sign at x.

     Every chain step is a T4 row with odd s or a T5 row with even s (DT2(b); also JC 2.50 B). This is where the
     chain's canonical (R2) is proved.
   - *Centre: base (B), CEN* (secs. 2.41-2.42). A = T1± is Ford, and both T1± split same-sign at x at A itself.
3. **(E) from (EF-4) and the L steps** (secs. 2.16, 2.27).
   - At the split, the S-partner of each split child S_i (one at the centre) is an actual piece owning s_i'. It is
     lattice-related to S_i, with translation in Λ and slope difference A_C v. That is (EF-4).
   - The four L steps (R11, T1-), (R20, T2-), (R13, T1+), (R22, T2+) are left-lattice via the line parent (2.16).
   - Together these make the partner exactly the Lemma 0 translate of S_i owning s_i + e. That is (E). ∎

**Inputs, status and referee** (L23 PROOFMAP node ids).

| input | where | status | referee |
|---|---|---|---|
| Lemma 0 [N25] | LAP 1 | [proved], given Lemma 10.1 and 9.5 uniqueness [cited] | R12 PASS WITH FIXES |
| (P) at junctions [N21] | L27 PCHAIN 1, 6, 7 | [proved given the inputs below] | R24 PASS WITH FIX (fixes applied, sec. 7) |
| ├ canonical (R2) on T5 / odd-s T4 rows | L23 11.18, M51-M56 (Prop. A + input (a) + Lemma B + 6.1-EDGE + (F2)) | [proved] | R15 PASS; (F2): R16, not independently checked |
| ├ DT2(b), the label automaton (junction face to T5, T5 to T5) | L27 W2 10.16 | [proved] at every generic Q, Annals or mirror order, at most one unit parent | R21 (referee_22 sec. 1) |
| ├ no even-s T4 step on any junction chain | JC 2.50 B; PCHAIN step 2 | [proved] (DT2(b) + P1/P2) | R21 (referee_22 sec. 6) |
| ├ transfer lemma | L27 W2 10.12 | [proved given canonical (R2) on the step's row] | R20 PASS WITH FIX |
| ├ DT1 (pole at a good-parity Diamond terminal) | L27 W2 10.15 | [proved] | R20 PASS |
| ├ CLAIM P and the parity dichotomy at Ford Q | L23 11.21 (a) (c > 4), (d) (c = 4), (b) (c = 12 Diamond Q) | [proved] | R21 PASS WITH FIX (applied) |
| ├ Diamond pole descent | L24 Lemma 10.4 (dcz3, z3) | [proved, machine] | **R25 refereeing** |
| ├ P1/P2/P4 at Annals, mirror and one-unit-parent Q | L23 11.5, 11.7, 11.11, 11.20 | [proved] | 11.20: R20 refereeing |
| └ Lemma 7.3 T4/T5, 6.1-EDGE at level Q | Annals induction | induction hypothesis | — |
| base (B), centre: CEN [N22] | JC 2.41-2.42, 2.53 (c4z3, c4z_derive) | [proved given L23 11.16 FE and L27 CH Fact 1] (the size-2 base is not an input of CEN) | FE: R19 PASS WITH FIX; CEN: R22 PASS WITH FIX (referee_23 sec. 10), fixes applied (2.53) |
| (EF-4) [N23]: tile part | L23 11.21 (a)-(d) | [proved] | R21 PASS WITH FIX (applied) |
| (EF-4): lattice and slope | L23 11.24; slopes along the trace L27 SINST | LAT [proved]; SLOPE [proved] at the centre, [proved given SINST] at Ford, Diamond and ROOT4 terminals | R20 (referee_21 sec. 15); SINST: R22 PASS WITH FIX |
| (EF-4) at post-Diamond c = 4 splits (below a Diamond pole, not a chain terminal) | PCHAIN 6 A4; L24 76452fd | tile part: claimed [proved] for all k >= 2 by L24 (76452fd), **under R25**; slope part: L27's, open. [cert] to 600 via `f1_ef4.py` (DF words, both partners) | tile: R25 refereeing |
| L steps [N24] | JC 2.16 (L23 annals_96sym engine) | [proved] generic; at Ford A' given L23 9.6 | 9.6: R18 PASS WITH FIX |

**Status of (JC).** [proved] given the table, except for **one open input**: (EF-4) at post-Diamond c = 4 splits.
Its tile part is claimed by L24 (76452fd, all k >= 2, under R25); its slope part is L27's and open. Unrefereed inputs:
- L24 Lemma 10.4 (R25 refereeing);
- L23 11.20 (R20 refereeing);
- (JC) as a whole: this section, for the fresh referee.

**Data.**
- `jc_check.py` 300: 1152/1152 junction pairs, 104/104 centre pairs.
- `f1_ef4.py`: 3360/3360 + 216/216 at 600, and 1152/1152 + 104/104 at 300.
- `trace_rows.py`: 12,304 junction chains to 1500, gated PASS.
- L27 `pchain_check.py` 1500: gated PASS.

**Not used (off the critical path).**
- (R1), (R1-base), the (Ω) closure, (W2_g), ct_predict;
- (B-F, c4 > 0) (2.44);
- even-s T4 (R2) (2.46-2.49).

All of these stay true and [cert] or partially proved as recorded in their sections, but nothing above depends on
them (PCHAIN sec. 2; R24 item 3).

### 2.53 R22's ruling on CEN (referee_23 sec. 10: PASS WITH FIX), fixes applied

- **Status.** CEN is [proved] for all q, given L23 11.16 FE and L27 CH.md Fact 1 (a Ford piece is a q × q square).
  The 2.34 (T7) table row "(B) base, centres" now reads [proved], citing 2.41-2.42.
- **Wording.** At the centre both T1+ and T1- own two squares (k(cent) = 2), and CEN proves the clause for each.
  (EF-centre) needs only one of the two partners. "The two-square subtile A" is now "each of T1+ and T1-" (header
  statement, 2.28, 2.34).
- **Encoding gap closed in c4z3.** Ford blocks have the T1+/T1- overlap E1 ∩ E2 = [q2, q1)².
  - CEN and JUN now require each square to lie in **exactly one** E-block before the same-sign (or one-owner) test.
    This is R22's strengthened clause; compare its independent `analysis/referee_23/r23_cen_check.py`.
  - New non-vacuity control (vii): E1 ∩ E2 is nonempty (SAT), so the uniqueness is a real condition.
  - c4z3: RESULT PASS, exit 0, log regenerated.
  - Mutants CM1 (coset swapped) and CM2 (T1- box shifted) still FAIL. CM3b, CM4 and CM5 act on c4z_derive, which is
    unchanged. CM3 is an equivalent mutant (a global rotation absorbed by g_X).
- **Inputs aligned.**
  - The size-2 base is **not** an input of CEN. CEN uses only T1 (size n = q1 + q2 >= 3, c >= 9 > 4), which FE covers.
    Size-2 Ford blocks enter only BF/JUN for T2/T3 blocks, where c4z3 quantifies their orientation.
  - STORED is [proved by construction, every q >= 3] in all three places: c4z3 header, c4z_derive header, JC 2.42.
    c4z3's old "stored-slot base q = 3 [cert]" is removed.
  - For PROOFMAP N22, the centre should read: CEN [proved given FE (11.16) and CH Fact 1].

### 2.54 (JC) after R26 (referee_27, all parts PASS WITH FIX): fixes F1-F9 applied

This section supersedes 2.52 where they differ. Together with 2.52's statement and step (2), it is the current
consolidated (JC).

**Statement additions (F2).**
- *Junctions.* "x is a junction" (a vertex of T0 whose four squares lie in T0, owned by three distinct level-1 subtiles,
  i.e. LAP's k = 3 point) is equivalent to "x = ρ of one of the four junction faces of G(C0)". By P2 (L23 11.7, 11.20)
  the junction faces' source triples are the level-1 subtile triples. By P4 each ρ is their unique common vertex,
  and the four ρ's are distinct.
- *Ownership.* Ownership there is unambiguous: no square at a junction lies in an overlap of two level-1 subtiles.
  This is [cert]: R26's `r27_junction_scope.py` finds exactly 4 junctions per circle, none ambiguous, equal to LAP's
  k = 3 points, with all four (order, unit-parent) classes witnessed. The ρ side is P2/P4 as above. A proof of the
  ownership clause would come from P4's touching source triples, but I do not claim one here.
- *y and e.* A owns two edge-adjacent squares at x, so the three neighbours of x other than y are corners of A's
  squares. Hence y is unique, and both squares have x - e as a corner.

**Step (1), reworded (F3).**
- Let A' be the deepest piece in the nested chain at x owning both of A's squares s_1, s_2. A' is Ford, by step (2).
  Each s_i lies in exactly one child of A', and P_1 ≠ P_2:
  - at a junction, x ∈ ∂A' (y ∉ T(A) ⊇ T(A')), and a Ford tile's overlap squares E1 ∩ E2, E3 ∩ E4 lie in
    [1, q-1]² (LAP 8.7), so no overlap square has x as a corner;
  - at the centre this is CEN's uniqueness clause (2.53).
- *The Lemma 0 translate of P_i* is the piece of circle C(P_i) whose centroid and slope differ from P_i's by
  ±(v_{L0}(C), a_{L0}(C)), same sign, if c > 1, or by (v, A_C v) for a unit C. Step (3) supplies this piece, and that
  it is actual.
- P = P_i is **below A in the nested chain at x**. It is a child of A' and owns only s_i, so it is not on A's tower in
  LAP 10's sense, which is pieces owning both squares. LAP 8.8's telescope needs only the nested chain
  A ⊃ ... ⊃ A' ⊃ P_i.

**Corollary 2.54.1 ((FS) and N = 1 at every JC point; F1).** At every junction, and at the c4 = 0 centre for each of
T1+ and T1-:
- the deepest piece A' on A's tower owning both of A's squares is Ford, and x is a same-sign seam end of A';
- hence N_{A→P} = 1 for P a split child (LAP Thm 10.1 step 1, its "above Y_m" half, which is immediate from A''s
  definition);
- for P a unit below the split, N = 1 too, by the "below Y_m" half: LAP 8.7 (ii)-(iii), with no overlap square at
  x ∈ ∂T^l (R26 sec. 8.2, F10 on LAP's side).

*Proof.* Step (2) of 2.52: PCHAIN (G'), (D'), (F') at junctions, with PCHAIN secs. 6-7, and CEN at the centre. ∎

PROOFMAP N14 can cite this corollary in place of LAP Theorem 10.3. Theorem 10.3's base (B) junction clauses, including
(B-F, c4 > 0), then drop out of the tree.

**Step (3), rewritten (F5).** At the split A' with children S_i = P_i:
- the (EF-4) **tile part** gives an actual piece Q_i of circle C(S_i) owning s_i' = s_i + e, at centroid
  S_i + r_i e (s_i's other edge-neighbour at x is A's other square, so e_i = e);
- **LAT** gives r_i e ∈ Λ_C: it is ±v_{L0}(C) for Ford C, and any integer vector for a unit C;
- **SLOPE** gives slope difference ±a_{L0}(C) = A_C r_i e, same sign. For non-unit C this uses Lemma 5.2 [cited;
  cert L101];
- x ∈ T(S_i) ∩ T(Q_i).

These are exactly Lemma 0's hypotheses (c > 1: left-lattice adjacency via the line slot; c = 1: R12's unit clause).
So G_{S_i} = G_{Q_i}, which is (E). ∎

*Remark (not an input).* The partner is L23's figure piece R_i^t, an L step via the line: (R11, T1-), (R20, T2-),
(R13, T1+), (R22, T2+) (JC 2.16, `ef_sym.py`, now gated). These identities are corroboration. They carry no
hierarchy slope (L23 11.22), so they neither replace SLOPE nor are needed given it.

**Input table (replaces 2.52's).**

| input | where | status | referee |
|---|---|---|---|
| Lemma 0 [N25] | LAP 1 | [proved], given Lemma 10.1 and 9.5 uniqueness [cited] | R12 PASS WITH FIXES |
| (P) at junctions [N21] | L27 PCHAIN 1, 6, 7 | [proved given the inputs below] | R24 final PASS (referee_25 sec. 8) |
| ├ canonical (R2) on T5 / odd-s T4 rows | L23 11.18, M51-M56 (Prop. A + input (a) + Lemma B + 6.1-EDGE + (F2)) | [proved] | R15 PASS; (F2): R15 sec. 10 PASS |
| ├ DT2(b) | L27 W2 10.16 | [proved] at every generic Q, Annals or mirror, at most one unit parent | R21 (referee_22 sec. 1) PASS WITH FIX, applied |
| ├ no even-s T4 step on any junction chain | JC 2.50 B; PCHAIN step 2 | [proved] (DT2(b) + P1/P2) | R21 (referee_22 sec. 6) |
| ├ transfer lemma | L27 W2 10.12 | [proved given canonical (R2) on the step's row] | R20 PASS WITH FIX |
| ├ DT1 | L27 W2 10.15 | [proved for k >= 3 given AFF (L23 10.12), SHAPE (9.7), SPLIT (L24 10.4)] | R20 PASS (referee_21 sec. 12a) |
| ├ CLAIM P / parity | L23 11.21 (a) (c > 4), (d) (c = 4), (b) (c = 12 Diamond Q) | [proved] | R21 PASS WITH FIX (applied) |
| ├ Diamond pole descent | L24 Lemma 10.4 (dcz3) | [proved given Annals 4.5/4.6, LAP 8.5's transfer and FD-ID (L23 11.26)] | R25 PASS WITH FIX (referee_26), fixes applied (0f950e6), spot-check PASS (sec. 9) |
| ├ P1/P2/P4 at Annals, mirror, one-unit-parent Q | L23 11.5, 11.7, 11.11, 11.20 | [proved] | 11.20: R20 PASS WITH FIX (referee_21), applied M63 |
| └ Lemma 7.3 T4/T5, 6.1-EDGE at level Q | N30 (Thm 7.4 joint induction on c0) | [proved given N31-N33] | as in PROOFMAP N30 |
| base (B), centre: CEN [N22] | JC 2.41-2.42, 2.53 (c4z3, c4z_derive) | [proved given L23 11.16 FE and L27 CH Fact 1] | R22 PASS WITH FIX (referee_23 sec. 10), applied (2.53) |
| (EF-4) tile part [N23] | L23 11.21 (a)-(d) | [proved] | R21 PASS WITH FIX (applied) |
| (EF-4) LAT, SLOPE | L23 11.24 (with Lemma 5.2 [cited]); slopes along the trace: L27 SINST | LAT [proved]; SLOPE [proved] at the centre, [proved given SINST] at Ford, Diamond and ROOT4 terminals | R20 (referee_21 sec. 15) PASS with FIX 1, applied; SINST: R22 PASS WITH FIX, closed |
| (EF-4) tile part at post-Diamond c = 4 splits, both member classes (A_n a Q copy: 944; A_n = D_{k-1}: 816; of 1,760 at 1500) | LAP 14.9-14.10 (5f646bf) | [proved, all k >= 2] given SHAPE, AFF, 11.22, DT1/DT2(b), Lemma 10.4 (FD-ID) | R25 PASS (referee_26 secs. 8, 10); C1 log fix |
| LAT there | LAP 14.9 | [proved] (units, Λ = Z²) | trivial |
| SLOPE there, both classes | L27 PCHAIN sec. 9 (344b6c5); L23 REPORT 11.27 (M73, M75) | PCHAIN 9: [proved k <= 26; all k given L24's case constancy (ef4lift, R25 PASS)]; 11.27: [proved given FD-ID] | PCHAIN 9: R28 refereeing; 11.27: none yet |
| Lemma 5.2 (input of SLOPE, non-unit C) | Annals | [cited] | cert L101 |

(L steps [N24] are moved to the remark above. They are not an input.)

**Status of (JC).** [proved] given the table, with **no unproved input**. Unrefereed inputs:
- post-Diamond SLOPE (PCHAIN sec. 9: R28 refereeing; L23 11.27: none yet);
- FD-ID (L23 11.26, N8: R27 refereeing), used by Lemma 10.4's nesting step and by 11.27;
- LAP Thm 10.1 step 1's "below Y_m" half, refereed by R26 (referee_27 sec. 8.2: PASS, with F10 on LAP's side).

(JC) as a whole has now been refereed by R26 (referee_27).

**Certificates and gates (F8).** All logs were regenerated by stdout redirect, not --log.
- `jc_check.py 300`: new gate, non-vacuity (junction pairs 1152 > 0 and centre pairs 104 > 0). RESULT PASS, exit 0.
- `f1_ef4.py 300` / `600`: now returns exit 1 on RESULT FAIL. New gates:
  - junction states with both partners > 0;
  - centre states with exactly one partner > 0;
  - post-Diamond splits witnessed (tower word contains D) > 0. There are 192 such splits at 300 and 512 at 600, all
    PASS. At 600: 3360 junction states, 216 centre states, RESULT PASS, exit 0.
- `ef_sym.py`: now has a verdict. The four (EF) pairs must be L via C3, (R10, T1-) and (R12, T1+) L via C2, and all
  other same-circle pairs must have no relation, with a gate that all 6 LEFT pairs were checked. RESULT PASS, exit 0.
- R26's mutants (`analysis/referee_27/r27_mutants.py`), run on a copy of this tree: all exit 1 with RESULT FAIL.
  - MJ1, MJ2, MJ3 (vacuity) on jc_check 300;
  - ME1, ME2, ME3, ME4 (vacuity) on f1_ef4 300;
  - MS1 on ef_sym;
  - MC1 on c4z3, MD1 on c4z_derive.
- Caveat (R26): `f1_ef4.py` runs on the old Ω/ct_predict engine. It certifies the partners against the real C0
  hierarchy, but it is not a check of PCHAIN's route. `pchain_check.py` and L24's `ef4chain.py` are.

**F9.** Pointers added in 2.26 (B), at 2.34 "Consequences" and at 2.50 A row 5: LAP Theorem 10.3 is superseded on
the main line by Corollary 2.54.1.

### 2.55 Closing status of (JC) after R26's closing check (referee_27 sec. 9); wording only, no new math

R26 closed F1-F9. Corollary 2.54.1 PASS, all 10 reruns byte-identical, every R26 mutant FAILs. **(JC) [N20] is
[proved] given its table; ownership at junctions stays [cert].**

1. **Corollary 2.54.1, the "below Y_m" half.** It uses all of LAP 8.7 (i)-(iv), not only (ii)-(iii):
   - (i): below a Ford split every piece is Ford or a unit (Ford, unit or line parents);
   - (ii)-(iii): no overlap square has x ∈ ∂T^l as a corner;
   - (iv): the corner fact, i.e. at a seam end x is a corner of both subtiles, so every deeper level owns one square
     at x.
2. **Inputs of 2.54's table, current verdicts.** This replaces 2.54's unrefereed list.

   | input | verdict |
   |---|---|
   | FD-ID (L23 11.26, N8) | R27 PASS, FIX 1-7 applied (referee_28 sec. 10) |
   | L23 11.27 (post-Diamond SLOPE, given FD-ID) | R27 PASS WITH FIX, fixes applied (0e837fd); R27 sec. 11 pending |
   | L27 PCHAIN sec. 9 (post-Diamond SLOPE) | R28: [proved for all k >= 2] (referee_29) |
   | post-Diamond tile part, LAP 14.9-14.10 | R25 PASS |
   | L24 Lemma 10.4 | R25 PASS |
   | LAP Thm 10.1 step 1 + 8.7 | R26 PASS |
   | (JC) itself | R26 PASS (referee_27 sec. 9) |

   **Unrefereed inputs: none.** The one remaining open sub-item is R27 sec. 11's closing note on 11.27. PCHAIN sec. 9
   independently proves the same post-Diamond SLOPE (R28). **[cert] items:** unambiguous ownership at junctions
   (R26's `r27_junction_scope.py`).
3. **`f1_ef4.py`, an optional gate added.** Both centre partner patterns must occur. At 300: 52 + 52; at 600: 108 + 108. RESULT PASS,
   exit 0 at both. Logs by stdout redirect.
