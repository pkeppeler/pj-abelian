# Referee 13: audit of the new reduction steps for SE/SG (LAP secs. 8.4-8.5, COMPARE secs. 3, 5, SG.md sec. 3)

Objects, at f6314ab: `lines/L24/LAP.md` secs. 8.4-8.5, `lines/L26/COMPARE.md` secs. 3.1-3.3, 3.5, 5,
`lines/L21/SG.md` secs. 3-4. Background read: `docs/referee_12.md`, FINDINGS.md, `lines/L23/REPORT.md` sec. 9 and
`lines/L23/annals_fd.py` (the project's reading of Annals Lemmas 4.1 and 4.5; the paper source is not in the repo and
I did not fetch it, so every statement about Lemma 4.1/4.5 below is "as the project reads it").

Labels: **[proved]** = every step checked by hand here; **[cert]** = machine, script and log in
`analysis/referee_13/`; **[cited]** = taken from Annals or from a refereed project result.

Scripts (`analysis/referee_13/`, all exact integer arithmetic):
- `r13_fdsg.py QMAX KMAX`: Theorem FD-SG and the one-owner clause at Ford/Diamond tiles, from the closed forms of
  Lemmas 4.1/4.5 only. Written from scratch, imports nothing from the project. Log `r13_fdsg_300_150.log`.
- `r13_ustruct.py K [DMAX]`: structure of U (ownership at junctions and centres) and existence of a one-exit seam end
  at each point of U. Log `r13_ustruct_600.log`.
- `r13_tower.py K`: every branch of the tower of the one-exit piece at every point of U, step by step. Log
  `r13_tower_600.log`.
- The last two import L24's `l24common.py` for the Annals construction (tiles, subtiles, odometers) only. Piece trees,
  U, ownership, tuple search and tower walk are new code.
- `rerun_fordse_300.log`, `rerun_fdtable_400.log`: L24's `fordse.py 300` and `fdtable.py 400`, rerun from a scratch
  copy (`git archive HEAD lines analysis`). Both outputs are identical to the committed logs, timing lines aside.

## Verdicts

| Item | Verdict |
|---|---|
| 1. Theorem FD-SG (LAP 8.5), Ford and Diamond | **PASS WITH FIXES** (R13-1 to R13-4: transfer to rotated/shifted FD circles, k >= 2, "only seam ends" needs "with an exit", the unit-orientation input) |
| 2. Transport: SE-inh = SG one-owner, generic SE-cross = SG split (LAP 8.4) | **PASS WITH FIXES** (R13-5: the reduction "SG on generic tiles + FD cross table" omits SG's one-owner clause at FD tiles. Proved here for Ford; Diamond corners [cert]) |
| 3. Lemma F0, SE1, SG1, split-clause equivalence (COMPARE 3.1-3.3, 3.5) | **PASS WITH FIXES** (R13-6: SE1 off U + Λ is a proved reduction to [cert] values of P_{C0}, not [proved]) |
| 4. Tower lemma and SG-unit (SG.md sec. 3) | **PASS** (tower lemma). The SG-unit reformulation is **PASS WITH FIXES** (R13-5 again: it also needs FD one-owner steps) |
| 5. The chain for (LB) at U | **PASS: not circular.** But it is a chain of equivalences at U: the unit-level base at x is (LB) at x, restated (sec. 5) |
| 6. SG-unit vs L24's base vs L26's signs | Not the same statement. SG-unit and L26's (a)/(b) at SG configurations are two normal forms of SG; L24's base is SE-i, and at U it is (LB) (sec. 6) |

No FAIL. None of the fixes changes a conclusion. One finding goes beyond the brief: to c = 600, the towers at U use
**no** open clause of SG (sec. 5.3). So the only open analytic input to (LB) at U, beyond the background inputs, is
the unit-level base.

## 1. Theorem FD-SG (LAP sec. 8.5)

### 1.1 Ford: the four boundary formulas [proved]

Reading of Lemma 4.1 (`annals_fd.py`, L23 REPORT sec. 9.1): g = ⌈p x1 x2 / q⌉ on [0,q]^2 \ [2,q-2]^2; rules
g(x + v) = g(x) + a·x + b for (v, a, b) = ((0,-q), (-p,0), 0), ((q,q1), (p1,p), q1 p), ((-q,q2), (p2,-p), -q p2).
I re-derived each formula from these, branch by branch:
- B(t) = g(t,-1): rule (0,-q) at (t, q-1) gives g(t,q-1) - pt = pt - ⌊pt/q⌋ - pt. Valid for all 0 <= t <= q.
- L(t) = g(-1,t):
  - for t <= q2, the inverse of (q,q1) from (q-1, t+q1) gives p1 - ⌊(pt + p q1)/q⌋, and p q1 = p1 q - 1 turns it into
    -⌊(pt-1)/q⌋;
  - for t >= q2, rule (-q,q2) from (q-1, t-q2) gives the same expression after p q2 = p2 q + 1.
- U(t) = g(t,q+1) = g(t,1) + pt = pt + ⌈pt/q⌉.
- R(t) = g(q+1,t):
  - for t >= q1, rule (q,q1) from (1, t-q1): ⌈(pt - p1 q + 1)/q⌉ + p1 + pt = pt + ⌈(pt+1)/q⌉;
  - for t <= q1, the inverse of (-q,q2) from (1, t+q2) gives the same.
- Every source point lies in the outer two layers (rows/columns 1 and q-1), where the ceiling formula applies.
- For q = 1 (g = x1(x1-1)/2 + p x1 x2) the four formulas hold at t ∈ {0, 1}, which is all they are used for. Outside
  [0,q], B and U are off by x1(x1-1)/2. Harmless, but "hold for q = 1" should say "for 0 <= t <= 1".

### 1.2 Ford: the Bezout steps and the eight values [proved]
- ⌊p1 - 1/q⌋ = ⌊p1 - 2/q⌋ = p1 - 1 and ⌈p2 + 1/q⌉ = ⌈p2 + 2/q⌉ = p2 + 1. Each needs only 0 < 2/q <= 1, i.e.
  q >= 2. Hence q1, q2 >= 1, because q1 = 0 would force p1 q = 1.
- Parent values: B_{p1q1}(q1) = -p1, L_{p1q1}(q1) = 1 - p1, B_{p2q2}(0) = 0, L_{p2q2}(0) = 1,
  U_{p2q2}(q2) = p2 q2 + p2, U_{p1q1}(0) = 0, R_{p2q2}(q2) = p2 q2 + p2 + 1, R_{p1q1}(0) = 1. Each also holds when the
  parent has q_i = 1.
- With the placements E1 = [0,q1]^2 (g_{p1q1}), E2 = [q2,q]^2 (g_{p1q1}(x-(q2,q2)) + p2(x1+x2) - p2 q2 + 1),
  E3 = [q1,q]x[0,q2] (g_{p2q2}(x-(q1,0)) + p1 x2) and E4 = [0,q2]x[q1,q] (g_{p2q2}(x-(0,q1)) + p1 x1), all eight
  numbers in LAP's proof come out as printed. ε = 1 at E1|E3 and E4|E2; ε = 0 at E1|E4 and E3|E2.
- Placements of the G_{E_i}. G_{E_i} is the parent's global odometer, moved by the Lemma 4.1 translation and affine
  term. Its affine part is pinned by agreement with g on E_i ∩ (outer band), which contains three non-collinear points
  for each i. `r13_fdsg.py` checks G_{E_i} = g on every vertex of E_i in the band. So the placements are forced by
  the band formula, given that each E_i carries a parent odometer up to an affine term (Lemma 4.1 plus FD-ID for the
  parent).

### 1.3 Ford: completeness of the four seam ends [proved]
- On the bottom side, E1 owns the squares with x1 ∈ [0, q1] and E3 those with x1 ∈ [q1, q]. The left side is E1, E4;
  the top is E4, E2; the right is E3, E2. E2 and E4 do not reach the bottom (q2, q1 >= 1), and similarly on the other
  sides.
- The overlaps E1 ∩ E2 = [q2,q1]^2 (if q1 > q2) and E3 ∩ E4 = [q1,q2]^2 (if q2 > q1) lie in [1, q-1]^2, so every
  boundary square has exactly one owner.
- A side point has two squares; a corner has one square and cannot split.
- So the two-subtile points of ∂T are exactly (q1,0), (0,q1), (q2,q), (q,q2), each with one exit.
- [cert] `r13_fdsg.py`: "Ford split points" = 4 × (number of circles), and no boundary square has more than one owner.

### 1.4 Diamond [proved, with R13-2 to R13-4]
- **Piece list.** Squares of T_k (indexed by their outer corner (u, w) in a quadrant around (0, k)) satisfy
  u, w >= 1 and u + w <= k + 1.
  - The lower C_{k-1} piece (offset 0) contains exactly u + w <= k - 1 on the upper side.
  - The upper piece (offset (0,2)) contains every upper-side square with u <= k - 1, including the row w = 1.
  - So the only squares outside both diamonds are u = k, i.e. lower-left corners (k-1, k), (k-1, k-1), (-k, k),
    (-k, k-1), as LAP states.
  - [cert] the union of the six pieces is T_k and no unit lies in a diamond, all k <= 150.
- **Seam ends.**
  - The straight (two-square) boundary points of the staircase T_k are the four tip midpoints. All other boundary
    points are outer corners (one square, two exits) or inner corners (three squares, no exit).
  - The top and bottom tips are owned by one diamond each. The side tips (±k, k) are split between two units.
  - The four inner corners (±(k-1), k ± 1) are split between a diamond and a unit but have no outside neighbour (R13-3).
- **ε = 0.** I redid the computation:
  - g(k,k) = k(k-1)/2 and g(k-1,k) = (k-1)(k-2)/2, so G_U(k+1,k) = k(k-1) - (k-1)(k-2)/2 + 1, while the rule
    (k+1,k) from 0 gives g(k+1,k) = k(k+1)/2. Hence ε = 0.
  - Left tip: g(-k,k) = -k(k+1)/2, g(-k+1,k) = (2 - k - k^2)/2, G_U(-k-1,k) = -k(k+1)/2 = g(-k-1,k). Hence ε = 0.
- **The A_11 = 1 step is load-bearing.**
  - The unit parents are (1,1) and (1,1+2i), with Hessians [[1,β],[β,0]]. This orientation comes from Lemma 4.5
    and L23's identification (REPORT 9.6-9.7), not from the tile.
  - A mutation of `r13_fdsg.py` that gives the units the Hessian [[0,β],[β,1]] instead yields dev = -1 at the tips
    (ε = 1), and also breaks the corner values.
  - So R13-4 lists this as an explicit input.

### 1.5 Fixes for item 1
- **R13-1 (transfer).**
  - LAP proves FD-SG in the sec. 4 frame and says it is "transferred to g_C by FD-ID". But FD-ID as stated in LAP
    sec. 2 ("up to translation and affine terms") covers only the sec. 4 orientation.
  - Half of the FD circles in the tree are rotated, by L23's count: 448 of 898 Ford circles and 25 of 50 Diamond
    circles in the period. For example, Diamond (12, 17+12i) has its tips at (0, ±2) with vertical exits, where the
    relevant second difference is A_22 = 0, not A_11.
  - The transfer needs the sec. 5 symmetry reduction: the 90° rotation [proved, L23 9.1], the shift rule
    g_{C'} = g_C + h_w [proved, L23 9.1], and equivariance of the Def. 9.3 construction [cited, "obvious way"].
  - It also needs the fact that ε is invariant under these. For the rotation this is immediate.
  - For the shift, h_w has quadratic part A_{C'} - A_C, which is independent of c. So the parents shift by the same
    h_w, every G_S shifts by h_w plus an affine term, and agreement on T(S) kills that affine term.
  - [cert] `fdtable.py 400` runs on the sec. 9 construction, all orientations included: 254 Ford and 24 Diamond
    circles, 40 keys, no conflict. The rerun is identical.
- **R13-2.** The Diamond proof needs k >= 2: for k = 1 the "diamonds" are degenerate. T_1 is the Ford q = 2 tile, whose
  top and bottom are splits with ε = 1 in the Diamond frame. It is covered by the Ford case.
- **R13-3.** "The tips are the only two-subtile seam ends" should read "the only two-subtile points of ∂T_k with an
  outside neighbour". The four inner corners are two-subtile points with no exit, vacuous for SG and SE (an SE tuple
  needs y ∉ T(A)).
- **R13-4.** List "the unit parents of T_k are (1,1), (1,1+2i) in the sec. 4 frame" as an input of the Diamond case
  (Lemma 4.5 [cited]; L23 `annals_diamondid_sym.py` [proved]).
- Wording: "dev changes only at Ford crosses of same-sign type, by +1" means going up the tower. Going down,
  dev(A_j) = dev(A) - 1.

### 1.6 Machine
- `r13_fdsg.py 300 150` (log `r13_fdsg_300_150.log`) covers all 27,397 reduced p/q with 2 <= q <= 300 and the
  Diamonds 2 <= k <= 150. It checks:
  - rule consistency on the band, and a = A v on the generators;
  - the closed forms B, L, U, R for every 0 <= t <= q;
  - every placement;
  - every boundary point, every owner, every exit.
- Split values: as stated, for every circle.
- One-owner values: dev = 0 at every side point and every corner (sec. 2.2).
- Mutation tests (log `r13_fdsg_mutations.log`):
  - drop the +1 in E2's placement: placement failures;
  - change b on rule (q,q1): rule inconsistency;
  - rotate the unit Hessian: tip values change.
- Reruns: `fordse.py 300` (27,397 p/q, all eight values) and `fdtable.py 400` reproduce exactly.

## 2. Transport arguments (LAP sec. 8.4)

### 2.1 The transport is correct [proved]
Let A be a piece of circle C_A, with G_A(x) = g_{C_A}(x - t) + α·x + b and T(A) = T_{C_A} + t. Put
τF(x) := F(x - t) + α·x + b. Let S be a canonical subtile of T_{C_A}, G_S^can(z) = g_{C'}(z - t_S) + α_S·z + b_S, and
A' the corresponding subtile of A.
- τ(g_{C_A}) = G_A by definition.
- τ(G_S^can) = g_{C'}(x - t - t_S) + affine is an odometer translation of g_{C'} by t + t_S. On T(A') = T(S) + t it
  equals τ(g_{C_A}) = G_A = g.
- G_{A'} = g_{C'}(x - t') + affine with T(A') = T_{C'} + t', so t' = t + t_S (a finite set has one translation
  carrying it to a given translate).
- Two odometer translations of g_{C'} with the same t differ by an affine function. This one vanishes on T(A'),
  which contains the four corners of a square. So τ(G_S^can) = G_{A'}.
- Hidden hypothesis, stated: the subtiles of a piece are the τ-images of the canonical subtiles of its circle (Def. 9.3
  and Lemma 9.4 [cited]). That is how pieces are defined in LAP sec. 1 and built in `seamend.py`.
- τ is a translation on vertex and square sets, so x ∈ ∂T(A) ⟺ x - t ∈ ∂T_{C_A}, y ∉ T(A) ⟺ y - t ∉ T_{C_A}, and the
  ownership pattern at x is carried over.
- dev(A) - dev(A') = G_A(y) - G_{A'}(y) = g_{C_A}(y - t) - G_S^can(y - t): the affine terms cancel. So SG for C_A at
  (x - t, y - t, S) is literally dev(A') = dev(A).
- SE-inh's hypotheses hold: x ∈ ∂T(A) because B's and C's squares at x are not A's, and y ∉ T(A) by definition of a
  seam end.

### 2.2 The gap (R13-5)
- LAP 8.4 concludes "SE reduces to SG on generic tiles plus SE-cross at FD pieces". SE-inh at an FD piece A is SG's
  one-owner clause for a Ford or Diamond tile. That is neither "SG on generic tiles" nor FD-SG, which is the split
  clause only.
- One exit (A owns two squares at x): L26's SG1 [proved] covers every tile, FD included (W for FD circles from Lemmas
  4.2, 4.6 + FD-ID).
- Corner (A owns one square, two exits):
  - **Ford [proved here].** The corners are (0,0) ∈ E1, (q,0) ∈ E3, (0,q) ∈ E4, (q,q) ∈ E2. From sec. 1.1:
    g(0,-1) = 0 = B_{p1q1}(0); g(-1,0) = 1 = L_{p1q1}(0); g(q,-1) = -p = B_{p2q2}(q2) - p1;
    g(q+1,0) = 1 = R_{p2q2}(0); g(-1,q) = 1 - p = L_{p2q2}(q2) - p1; g(0,q+1) = 0 = U_{p2q2}(0);
    g(q,q+1) = pq + p = U_{p1q1}(q1) + p2(2q+1) - p2 q2 + 1 (using pq = p q1 + p2 q + 1);
    g(q+1,q) = pq + p + 1 = R_{p1q1}(q1) + p2(2q+1) - p2 q2 + 1.
  - **Diamond [cert].** k <= 150 in the sec. 4 frame (`r13_fdsg.py`: every outer corner, both exits, dev = 0).
    Sec. 9 frame, all orientations: L26 `cmp_sg_300.log`, 1,280 FD corner configurations, all (0, 0).
  - These are closed-form statements and could be proved symbolically by L23's signature method. Not written.
- The gap is live: in the towers at U, Ford corner one-owner steps occur 3,944 times to c = 600 (`r13_tower_600.log`).
- **Fix:** the reduction should read "SE ⟸ SG on generic tiles (both clauses) + FD-SG (split) + SG's one-owner clause
  at FD tiles (one exit: SG1; Ford corners: here; Diamond corners: [cert])".
- SG's one-owner corner clause at generic tiles is open (L26 sec. 3.3). LAP 8.4 treats "SG on generic tiles" as one
  input and does not separate it. It should, since only the split and corner clauses are open.

Verdict: **PASS WITH FIXES.**

## 3. Lemma F0 and corollaries (COMPARE secs. 3.1-3.3, 3.5)

### 3.1 F0 step 2, by kind of piece [proved]
- **Level-0 tiles T0 + λ** (the six neighbours included): G = g (Lemma 10.1), so u ≡ 0 and F0 reads Lap g(x) = 1 on
  ∂(T0 + λ). That is W(C0), which rests on (M) [cert]. This case is not used at U: junction pieces are subtiles.
- **Proper pieces, generic or FD**, c_P < c0: Lap G_P(x) = Lap g_{C_P}(x - t) = 1 by W(C_P). For FD circles, W comes
  from Lemmas 4.2/4.6 + FD-ID (R12 F4); for generic ones, from the W induction, which uses no (LB).
- **Unit pieces:** Lap of (1 + zr)(x1^2 - x1)/2 - zr(x2^2 - x2)/2 + zi x1 x2 is 1 everywhere.
- Degenerate subtiles are not pieces.
- Step 1 (a neighbour z ∉ T(P) forces a square at x outside P) puts x - t on ∂T_{C_P} in W's sense.
- Steps 3-4 are an identity. F0 is correct.

### 3.2 SE1 and SG1 [proved, with R13-6]
- **SE1.** n_out = 1 gives dev = u_A(y) = 1 - Lap g(x). Correct.
  - Off U + Λ, "SE-i ⟺ P_{C0}(x) ∈ {0,1}" and "SE-ii ⟺ P_{C0}(x) = 1" are [proved] equivalences. But
    P_{C0}(x) ∈ {0, 1} at those points is a combinatorial fact that is only [cert] (c <= 300). P can be -2 (Ford
    centres) and P is recursive, so this is not automatic.
  - **R13-6:** relabel the summary row "SE-i, SE-ii at one-exit seam ends: [proved]" as "[proved] reduction to [cert]
    values of P".
- **SG1.** S owns both of T's squares at a straight boundary point, so N(x) \ T(S) = {y}, and u_S(y) = 1 - Lap g_T(x)
  = 0 by W(C_T). Correct for every tile, FD included.
- **Split equivalence.** At a split x ∈ ∂T with S owning one square, the exits are y and z_in, and z_in ∈ T(S'), so
  g_T(z_in) = G_{S'}(z_in) and u_S(z_in) = G_S(z_in) - G_{S'}(z_in). F0 gives u_S(y) = -u_S(z_in). So SG-split for S
  ⟺ G_S(z_in) = G_{S'}(z_in). Correct.
  - Edge case: if z_in were also a vertex of S, through another square (S wrapping around a small S'), then
    n_out = 1 and SG1 applies directly.
  - The clause must be checked for both S and S', each with its own z_in.

Verdict: **PASS WITH FIXES** (R13-6, a label only).

## 4. Tower lemma and SG-unit (SG.md sec. 3)

- **Tower lemma [proved].** It is the transport of sec. 2.1 applied to the tile S^m, a generic piece of curvature
  < c, at (x, y): x ∈ ∂T(S^m) and y ∉ T(S^m) hold all the way down, since y ∉ T. Both clauses transport.
- **Induction is well founded.** Every tower piece is a proper iterated subtile of T, so c_{S^m} <= c_S < c_T. The
  induction is on curvature, a positive integer. The FD inputs are not inductive: they hold for all q and k.
- **SG-unit.** dev(S) = dev(U) + Σ_steps (change). Generic steps have change 0 (tower lemma), FD split steps -ε (FD-SG),
  FD one-owner steps 0. The last is **not** in L21's list of hypotheses ("given SG for smaller generic circles and
  L24's FD cross table"). L21's own statistics show 23,680 + 2,288 FD single-owner steps, so they occur.
  Fix: R13-5.
- Sign conventions agree: L21's change "-1 at FD splits" is L24's ε = +1.
- SG(T) ⟺ SG-unit at (x, y, S) holds for one, equivalently every, branch, given the hypotheses. Correct.

Verdict: tower lemma **PASS**; reformulation **PASS WITH FIXES** (R13-5).

## 5. The chain for (LB) at U

### 5.1 What each step uses
Chain: (LB) at x ⟸ dev(A) <= 1 at a one-exit piece A at x ⟸ [tower] dev(A) = dev(U_A) + N ⟸ SG(< c0), FD-SG,
FD one-owner ⟸ ... and **base**: dev(U_A) + N <= 1.
- (LB) ⟸ dev(A) <= 1: F0 for the piece A at x, Lap g(x) = 1 - u_A(y). Uses W(C_A) only (c_A < c0). It is an identity
  and assumes nothing about Lap g(x).
- **The seam-end framing is not needed for (LB).** Any piece A with x ∈ ∂T(A) and one exit y works; B and C play no
  role. What is needed is existence of such an A:
  - c4 = 0 junctions [proved]: four squares, three owners, each owning an arc (discs, no pinch), no fourth owner
    (Lemma 4T). So the pattern is 2-1-1 with the two adjacent.
  - c4 = 0 centre [proved]: k = 2 and the point reflection through x swaps T_i^+ and T_i^-. A 1 + 3 or diagonal 2 + 2
    split would force a shared square, impossible for c4 = 0. So each half owns two adjacent squares.
  - c4 >= 1 junctions: [cert] only. No junction carries an overlap square, and all are 2-1-1 (2,928 junctions,
    c <= 600, `r13_ustruct_600.log`). An overlap square at a junction would not kill (LB); one would need another
    one-exit piece.
- Tower: SG and FD inputs for circles of curvature <= c_A < c0, and the transport. These compare G_{A^m}(y) with
  G_{A^{m+1}}(y). No value or Laplacian of g_{C0} enters.
- Base: dev(U_A) = G_{U_A}(y) - g(y), and g(y) = G_{U'}(y) for any unit piece U' of T0's hierarchy containing y.
  So it is a comparison of two explicit integer quadratics at one point. It is syntactically free of Lap g.

### 5.2 Is it circular? No, but it is an equivalence chain [proved]
- No step computes or assumes Lap g_{C0} at a point of U + Λ. The only Laplacian at x is the one in F0, and that is
  the conclusion.
- But every proved step is an **equality**. Given them, base at x ⟺ dev(A) <= 1 ⟺ (LB) at x. With "∈ {0,1}"
  throughout, base at x ⟺ Lap g(x) ∈ {0,1}. So at U the base **is** (LB), in other coordinates. This sharpens L26
  sec. 5 ("at U + Λ, SE is (LB)"): the tower does not weaken the statement, it only moves it to the bottom.
- **What the base's proof must avoid** at x ∈ U + Λ for the circle C0 being proved:
  - (i) Lemma 1 / F0 at x for any piece containing x, at any level of the tower. For the bottom unit itself, Lemma 1
    gives Σ_{y'}(g - G_{U_A})(y') = 1 - Lap g(x). L21's "W relation" trick (SG.md sec. 4) is exactly this, and at x
    ∈ U it is circular.
  - (ii) Lemma 10.3, (LB), R3 or the K3 face for C0.
  - (iii) SE or SE-i at any seam end located at a point of U + Λ for C0. These are equivalent to (ii) there.
  - (iv) The (J) corollary, unless F at those pairs is proved without Lap g(x). F's covered-edge clause is about values
    and is fine in principle, but it is [cert] only.
  - (v) SG(C0), if SG(C0) is to be proved after Lemma 10.3(C0). It is not needed: the tower uses SG only below C0.
- **Allowed:**
  - the Def. 9.3 placements (slopes, translations, glue constants);
  - Lemma 10.1;
  - Lap g off U + Λ (W, K2, restriction, IH);
  - MT0 for C0 (it gives dev >= 0, the other direction);
  - the Mass-Lemma sum Σ_U (Lap g - P) = 0, combined with independent information at the other points of U.
- Order at each curvature: (LB)(C0), then Lemma 10.3(C0), then SG(C0) and SE(C0) for later steps. This is well
  founded, because (LB)(C0) needs SG only for c < c0.

### 5.3 New data: the towers at U use no open SG clause [cert]
`r13_tower.py 600` follows every branch of the one-exit piece's tower at every point of U: 840 generic circles, 3,576
tuples, 7,152 branches. Steps used:

| step | count | status of the clause |
|---|---|---|
| generic, one-owner, 1 exit | 2,432 | [proved] SG1 |
| Diamond, one-owner, 1 exit | 1,048 | [proved] SG1 |
| Ford, one-owner, 1 exit | 216 | [proved] SG1 |
| Ford, one-owner, 2 exits (corner) | 3,944 | [proved] sec. 2.2 |
| Ford, split | 7,152 (change -1 every time, i.e. ε = 1: same-sign ends by FD-SG) | [proved] FD-SG |
| generic split, generic corner, Diamond corner, Diamond split | **0** | (open / [cert]) |

- Every branch has exactly **one** same-sign Ford cross, and dev(U_A) = 0 at its bottom unit.
- F0 (dev(A) = 1 - Lap g(x)) holds at all tuples, and dev(A) = 1.
- So, to c = 600, (LB) at U needs from SG only the clauses proved above. The open SG clauses (generic split, generic
  corner) matter for SE elsewhere, not for (LB).
- Whether U-towers avoid those clauses for every c is itself unproved. It is an alternative to proving SG.

### 5.4 What remains open for (LB), as statements
Background inputs, unchanged: W via (M) [cert; (S2) open], FD-ID and the sec. 5 symmetry transfer (R13-1), FD base,
Lemma 4T, Mass Lemma. K2 is needed for the sec. 6.1 counting theorem, not for (LB).

- **(O1) Unit-level base at U.** For every generic C0, every x ∈ U, the one-exit piece A at x with exit y, and one
  branch A = A^0 ⊃ ... ⊃ U_A of A's tower at x with N same-sign Ford crosses:
  G_{U_A}(y) - g_{C0}(y) <= 1 - N. Equivalently, with U' a unit piece of T0 containing x and y:
  G_{U_A}(y) - G_{U'}(y) <= 1 - N.
  - [cert] c <= 600: N = 1 and G_{U_A}(y) = g(y) on every branch.
  - It must be proved under the restrictions of sec. 5.2.
- **(O2) Tower clauses.** Either:
  - (O2a) SG for generic circles c < c0, split clause (G_S(z_in) = G_{S'}(z_in)) and one-owner corner clause, plus
    the Diamond one-owner corner clause; or
  - (O2b) U-towers meet only one-exit one-owner steps, Ford corner steps and Ford split steps.
  Both are [cert] (O2a: c <= 300, L26/L21; O2b: c <= 600, here).
- **(O3) One-exit piece at c4 >= 1 junctions:** no overlap square at a junction (2-1-1). [cert] c <= 600.

## 6. SG-unit vs L24's unit-level base vs L26's residual signs (optional item)

They are not the same statement.
- **L21's SG-unit(T, x, y, S)** lives at SG configurations: x ∈ ∂T of a generic tile, y outside T. It is an exact
  value, G_U(y) - g_T(y) = -N. Given the tower hypotheses, it is equivalent to SG(T) at that configuration.
- **L26's (a) corner sign** at SG corners is equivalent to SG's corner clause (F0 gives u(y1) + u(y2) = 0). **(b)**
  G_S(z_in) <= G_{S'}(z_in) at split ends is equivalent to the split clause given MT0's half u_S(z_in) >= 0.
  - So {(a) at SG corners, (b)} and SG-unit are two normal forms of the same content, SG(T) at two-exit points.
  - L26's form is a sign at the top level (needs MT0 for (b)). L21's form is an exact value at the bottom (needs
    SG(< c), FD-SG, FD one-owner).
- L26's (a) at SE two-exit points is (LS), which belongs to SE, not SG.
- **L24's unit-level base** lives at SE configurations (seam end of a piece P, A across it). It allows two values,
  dev(U_A) + N ∈ {0, 1}, and is equivalent to SE-i given the tower.
  - At one-exit points off U + Λ it is implied by the known values of P.
  - At two-exit points it follows from (LS) plus those values.
  - At U it is (LB) together with R2 (sec. 5.2).
  - SG-unit does not imply it, nor conversely: different configurations, and an exact value vs a range.
- **For (LB)**, only L24's base at the one-exit tuples of U is needed (O1), together with the tower clauses (O2). To
  c = 600 the latter need none of the open SG content (sec. 5.3). So SG-unit and L26's signs are not on the critical
  path for (LB); they are on the path for SE and F.

## 7. Fix list

| id | where | fix |
|---|---|---|
| R13-1 | LAP 8.5 | FD-SG's transfer to the tree needs the sec. 5 symmetry reduction (rotation, shift, equivariance [cited]) and ε's invariance, not FD-ID alone; [cert] fdtable 400 covers all orientations |
| R13-2 | LAP 8.5 Diamond | require k >= 2 (k = 1 is Ford q = 2) |
| R13-3 | LAP 8.5 Diamond | "only two-subtile seam ends **with an outside neighbour**"; four inner corners are exit-free splits |
| R13-4 | LAP 8.5 Diamond | list the unit-parent orientation ((A_U)_11 = 1) as an input; it is load-bearing |
| R13-5 | LAP 8.4, 8.5 "What is left"; SG.md sec. 3 | add SG's one-owner clause at FD tiles to the hypotheses: one exit [proved, SG1]; Ford corners [proved, sec. 2.2]; Diamond corners [cert] |
| R13-6 | COMPARE sec. 0, 3.2 | SE1 off U + Λ: "[proved] reduction to [cert] values of P_{C0}", not "[proved]" |
| nit | LAP 8.5 | "four formulas also hold for q = 1": for 0 <= t <= 1 |
| nit | LAP 8.5 | direction of "+1" (up the tower) |

## 8. Addendum: scope updates (orchestrator messages of 18:04-18:20; repository at c47452d)

New objects: LAP.md secs. 6.2 (warning), 8.6 (UL), 8.7 (N <= 1, junction data), 8.8 ((A2) from (A1) + JC, induction
paragraph); COMPARE.md secs. 6 (LS-red), 8, 9 (Prop. SG-CH), 10, 11 (consolidated scheme).

Reruns from a scratch copy: `ulcheck.py 120 2`, `ulcheck.py 300 2`, `cmp_ls.py 300 3`, `cmp_ch2.py 300` and
`junit_tc.py 300`. All five outputs are identical to the committed logs (timing lines aside). Logs are
`analysis/referee_13/rerun_*.log`. New check: `r13_overlap.py 300` (log `r13_overlap_300.log`).

### 8.1 Verdicts on the new items

| Item | Verdict |
|---|---|
| (i) UL2 at U + Λ vs (LB) | Not independent. Given UL1, UL2 at x ⟺ Lap g(x) ∈ {0, 1}, and UL2' is (LB) with Δ_ff g(x) known. Harmless only if proved from piece data. Superseded by 8.8 |
| (ii) UL1 contains SG(c) | Yes. UL1 for the canonical tile telescopes to SG at every level, the top one included. Per circle, the new content was SG(c) two-exit + UL2 at U. Well founded |
| (iii) LS-red at U | Not circular for (LB): it gives the sign dev >= 0, i.e. the R2 side. MT0(C0) does not depend on (LB) anywhere I can find. But it uses SG(T0) and MT0(C0), and the main scheme does not use it |
| (v) LAP 8.8 | **PASS WITH FIXES** (R13-5 again: FD one-owner steps in the telescoping). Non-circular |
| (vi) Induction scheme (LAP 8.8, COMPARE 11) | **PASS WITH FIXES** (R13-5; R13-7: the Lemma 9.6 dependence through K2 includes Ford pieces, via the conjecture (DF)) |
| (vii) N <= 1 (LAP 8.7) | **PASS** |
| (viii) Prop. SG-CH | **PASS WITH FIXES** (R13-5 in step 5; R13-8: the overlap remark's justification is wrong in the mixed case, but the case never occurs) |

### 8.2 (i) and (ii): UL
- **(i)** At x ∈ U + Λ, with A the one-exit piece, UL1 gives dev(A) = dev(U) + N, and Lemma 1 for A gives
  Lap g(x) = 1 - dev(A). So UL2 at x ⟺ Lap g(x) ∈ {0, 1}.
  - Read syntactically, UL2 is a statement about explicit unit quadratics. But modulo proved identities it is
    equivalent to (LB) + R2 at x, so it is not logically independent.
  - UL2': Lap g(x) = Δ_ee g(x) + Δ_ff g(x), where f is the direction along A's two squares. Then x ± f ∈ T(A), so
    Δ_ff g(x) = Δ_ff G_A(x), which is known from the smaller circle.
  - So UL2' is (LB) with the Δ_ff half filled in. That is not harmful. A proof of it from piece data (Def. 9.3
    offsets, unit Hessians) would be a genuine proof of (LB); the restrictions of sec. 5.2 apply.
  - It is moot now: LAP 8.8 no longer uses UL2.
- **(ii)** UL1 at the canonical tile T of circle c: the telescope's top term is G_T - G_S at (x, y), i.e. SG(c)
  itself. So UL1(c) ⟺ SG at every level, SG(c) included (LAP 8.6 "Converse", COMPARE 8). The new content per circle
  was SG(c) at two-exit points plus UL2 at U.
  - Well founded, provided UL1(c) is used only at later stages. The 8.8/11 scheme uses only SG(< c).

### 8.3 (iii): LS-red at U
- Inputs: SG at the ancestors up to T0 (the top step is SG(T0), i.e. SG(C0)) and MT0 at the first ancestor
  containing the exit (at the top, MT0(C0)). The output is the sign u_P >= 0 at exits, which at a one-exit point of U
  is dev(A) >= 0, i.e. Lap g(x) <= 1. That is the R2 side, not (LB).
- **Does MT0(C0) depend on (LB)?**
  - MT0 is [cert] only. No proof exists, so nothing in a proof can depend on (LB).
  - The only proved piece is E-down / MT0-red (COMPARE 3.5). It uses Lap g on Y = int T0 \ U, K2, R(parents) and the
    connectivity of H. It explicitly avoids U, and needs MT0 at U only as values (g <= G_S), not Laplacians.
  - COMPARE 10.4 improves MT0 using Lemma 10.3(C0). That is fine after step 5, but then MT0(C0) cannot feed (LB)(C0).
- So LS-red is non-circular for (LB) because it bounds the other side. It is not used in the scheme (COMPARE 11.4).
  If it is ever used, it must come after SG(C0) (step 6) and after any MT0(C0) proof that uses Lemma 10.3(C0).

### 8.4 (v): LAP 8.8, line by line
- dev(P) = G_P(y) - g(y) = G_Q(y) - g(y) = 0, since Q is a piece of C0's tiling containing y and G_Q = g on T(Q).
  Correct.
- Telescoping from A to P: every level T^l has y ∉ T(A) ⊇ T(T^l) and x ∈ T(P) ⊆ T(T^l), so x ∈ ∂T^l, and T^{l+1} owns
  a square of T^l at x (a square of P). Each level is an SG configuration of a circle c_l <= c_A < c0. Correct.
- **R13-5 applies here.** At FD levels where T^{l+1} owns all of T^l's squares at x, the step needs SG's one-owner
  clause at an FD tile, not FD-SG (split only).
  - One exit: SG1 [proved].
  - Ford corners: proved here, sec. 2.2.
  - Diamond corners: [cert].
  - In the U-towers to 600 the only FD one-owner steps are Ford (one and two exits) and Diamond one-exit, all proved
    (sec. 5.3). Diamond corners are not excluded in general.
  - COMPARE 11.1 (I2) "C Ford/Diamond: the values of FD-SG" must be read to include the one-owner clause.
- N_{A→P} <= 1 (sec. 8.5 below), so dev(A) ∈ {0, 1}. Lemma 1 for A at x (one exit, W(C_A) by induction) gives
  Lap g(x) = 1 - dev(A) >= 0.
- **Non-circularity [proved].**
  - F0 / Lemma 1 for A uses W(C_A), proved at stage C_A from (M)(C_A) and W of smaller circles. No (LB) at any stage
    enters W.
  - Every SG instance is for c_l <= c_A < c0. No value of Lap g_{C0} is an input.
  - The depth-1 shortcut is not used: P is strictly below A, and dev(P) = 0 comes from JC, not from the conclusion.
- JC's hypothesis "no overlap square at x" holds at all junctions to c = 600 (`r13_ustruct_600.log`). For c4 = 0 it
  is proved (sec. 5.1).
- [cert] `junit_tc.py 300` rerun identical: 1,152 junction and 52 centre (x, y), all with a JC pair, dev(U) = 0, N = 1.

### 8.5 (vii): N <= 1 [proved]
- Below a Ford piece everything is Ford or a unit: the E_i of Lemma 4.1 are the Ford parents p_i/q_i (q_i = 1 gives a
  unit). Rotated Ford pieces have the rotated layout. So a tower meets at most one maximal Ford run. A Diamond's
  C_{k-1} can be Ford (k = 2, c = 4), which still gives one run.
- At a Ford level T^l with x ∈ ∂T^l, the squares at x split only at the four ends (sec. 1.3).
- Each end is a corner of both subtiles: (q1,0) is the lower-right corner of E1 and the lower-left of E3; (0,q1) is
  the upper-left of E1 and the lower-left of E4; (q2,q) is the upper-right of E4 and the upper-left of E2; (q,q2) is
  the upper-right of E3 and the lower-right of E2.
- Every corner of [0,q']^2 is a corner of the subtile owning its one square (E1 at (0,0), E3 at (q',0), E4 at (0,q'),
  E2 at (q',q')). So below a Ford split the point stays a one-square corner, and no further split occurs.
- Before the split, the Ford levels are one-owner (no count). So at most one Ford split, hence N <= 1. Correct. The
  only input is the Lemma 4.1 layout in the sec. 9 frame (FD-ID; Ford identification [proved], L23 9.6).

### 8.6 (viii): Prop. SG-CH, line by line
- Step 1: g(y) = G_{P2}(y) = G'(y) = G_{P1}(y). Correct: pieces of T0 and its neighbours carry g, and chain members
  share G'.
- Step 2: the telescope. Correct.
- Step 3: y ∉ T(Q_l); x ∈ T(P1) ⊆ T(Q_l) with an outside neighbour, so x ∈ ∂T(Q_l); Q_{l+1} owns a square of P1 at x.
  Correct.
- Step 4: the transport, sec. 2.1. Correct.
- Step 5:
  - "One-owner ... This holds at FD tiles too (FD-SG)" is **wrong as a citation**: FD-SG is the split clause. Fix:
    R13-5.
  - **The overlap remark (R13-8).** "When a square at x lies in both T_1^± of Q_l, each of them owns all the squares"
    holds only if every square of Q_l at x is in the overlap. In the mixed case (two squares at x, one in
    T_1^+ ∩ T_1^-, the other in T_1^- only), T_1^+ owns only part. That step is neither one-owner nor a clean
    two-subtile split.
  - It is still covered at generic levels: SG as carried in (I2) is stated for any subtile owning at least one of T's
    squares at x, and CH quantifies over all such S.
  - At FD levels it cannot occur: Ford overlaps E1 ∩ E2, E3 ∩ E4 lie in [1, q-1]^2, and the two C_{k-1} pieces of a
    Diamond overlap only off ∂T_k (sec. 1.4). So the conclusion stands with the corrected justification.
  - [cert] `r13_overlap.py 300`: across every tower of every SG configuration of every generic tile with c <= 300 (all
    levels, all branches), **no overlap square ever sits at x** (0 overlap steps, 0 mixed).
    `r13_overlap.py`'s detector does fire at interior points: 640 overlap steps to c = 60, 480 of them mixed with
    the child owning part. So the zero is not a detector failure.
  - Suggested fix: drop the remark, or replace it by "the overlap case does not arise at x ∈ ∂Q_l with an exit
    ([cert] c <= 300); in any case SG's clause for 'S owns >= 1 square' covers it at generic levels".
- Step 6. Correct.
- CH: `cmp_ch2.py 300` rerun identical (8,368 + 11,104 + 1,152, all with N = 0).

### 8.7 (vi): the induction scheme (LAP 8.8, COMPARE 11)
- Stage C uses SG, W and Lemma 10.3 only for circles c' < c. SG(C) is proved at step 6 from CH(C) and SG(< c); it does
  not use Lemma 10.3(C). The scheme is therefore well founded on curvature. I checked COMPARE 11.3's four bullets and
  agree.
- **W, (M), K2, Mass, NK4, JC, CH for circle C need neither SG(C) nor Lemma 10.3(C).**
  - W(C): (M)(C), Lemma 2, W(C') for chain circles (LAP sec. 2).
  - K2(C): Lemma 2 + W(C') given chain existence. Chain existence is combinatorial (L25 DIAG).
  - Mass, NK4, JC, CH: combinatorial or tile geometry.
  - The FD base: cited / proved, non-inductive.
- **R13-7 (Lemma 9.6 at Ford pieces).** COMPARE 11.4 says "the scheme's dependence on 9.6 is exactly at generic
  tiles, inside K2". That is not what L25 states.
  - L25's DIAG decomposes Ford pieces (about 70,000 times to 1500) and is [proved] only "when every decomposed piece
    is generic". At Ford pieces it rests on the conjecture **(DF)**: DIAG never reaches one of the four Ford corner
    configurations where 9.6 fails (CHAINS.md sec. 2.3; [cert]).
  - So K2, and (M) where proved by DIAG, depend on (DF) at Ford pieces, not only on 9.6 at generic tiles.
  - K2 and (M) are listed as open combinatorial inputs anyway, so no conclusion changes, but the classification
    should say so.
  - None of the other items audited here recurses through 9.6: FD-SG, N <= 1, the 8.8 telescoping, SG-CH, F0 and
    LS-red use no adjacency lemma. The old F route (LAP sec. 8) did, and it is no longer used.
- Order within a stage: steps 1-5 as in COMPARE 11.2. Step 6 is independent and may come anywhere. LS-red and MT0, if
  used at all, come after steps 5-6.

### 8.8 Bottom line: open statements for the analytic half, as of c47452d
With the scheme of LAP 8.8 / COMPARE 11, **no analytic statement is open**: (A1) is reduced to CH by Prop. SG-CH, and
(A2) to (A1) + JC by LAP 8.8. What remains, as statements:
1. **CH(C)** (COMPARE 9.1), combinatorial. [cert] 15,072 configurations, c <= 300, two independent searches.
2. **JC(C)** (LAP 8.8 / COMPARE 11.4), combinatorial. [cert] c <= 300 (600 in progress). Plus its hypothesis "no
   overlap square at a junction" for c4 >= 1: [cert] c <= 600 here.
3. **K2(C)** and **(M)(C)** in chain form, combinatorial. [cert]. Proved by L25 modulo cited Annals statements and the
   conjecture **(DF)** at Ford pieces (R13-7).
4. **SG's one-owner clause at Diamond tiles, corner case** (R13-5). An explicit-formula statement. [cert] k <= 150
   (sec. 4 frame) and c <= 300 (sec. 9 frame). Ford corners are proved; one-exit cases are proved by SG1.
5. **FD-ID**, including the sec. 5 symmetry transfer to rotated and shifted FD circles (R13-1). Ford identification
   proved; Diamond slopes [cert]; equivariance of the construction [cited].
6. Cited Annals statements (COMPARE 11.4 list). Lemma 9.6 enters only through K2/(M) (item 3).
- The overlap-convention levels are **not** an open item for this scheme. They never occur at x ∈ ∂Q_l with an exit
  (c <= 300). Where they could, SG's general form covers generic levels, and FD levels cannot have them.
- Not needed by the scheme: F, SE, |D| <= 1, UL2, MT0, LS-red, GR, R(C).

### 8.9 Fix list, continued

| id | where | fix |
|---|---|---|
| R13-5 | LAP 8.8 (telescoping); COMPARE 9.2 step 5 and 11.1 (I2) | FD one-owner clause is an input (one exit: SG1; Ford corners: sec. 2.2; Diamond corners: [cert]); FD-SG covers only splits |
| R13-7 | COMPARE 11.4 | 9.6 enters through K2/(M) also at Ford pieces, via L25's conjecture (DF) |
| R13-8 | COMPARE 9.2 step 5 | overlap remark false in the mixed case; replace by "does not occur at x ∈ ∂Q_l with an exit [cert c <= 300]; SG's 'owns >= 1 square' form covers generic levels; impossible at FD levels" |

## 9. Second pass: the JC route (LAP 8.8, L21 JC.md secs. 1-2.6, COMPARE 9-11, L27 CH.md), at 7fbd3c7

Pulled `claude/sleepy-newton-ik980m` up to 7fbd3c7, which includes 8e9ced6. Secs. 8.4-8.8 above already cover LAP
8.8, SG-CH and the scheme at c47452d. This pass adds JC.md, CH.md secs. 6-7 ((N0) proved), and a telescope that stops
at the split child.

New check: `r13_split.py 600` (log `r13_split_600.log`). It is `r13_tower.py` stopped at the first child that owns
only part of its parent's squares at x, i.e. at JC.md's split child P_i.

### 9.1 Verdicts

| Question | Verdict |
|---|---|
| (a) JC route supplies (O1) within the sec. 5.2 restrictions? Is G_{Q_i}(y) = g(y) legitimate? | **Yes / PASS.** It is a value identity (Def. 9.3 restriction, Lemma 9.4 [cited]). G_{P_i} = G_{Q_i} is Lemma 0 (Lemma 10.1 for c_{P_i} < c0). No Laplacian of g_{C0} is used |
| (b) SG clauses in the A → P_i telescope; well founded? | **PASS.** One-owner one-exit steps (SG1 [proved], W of circles < c) and exactly one split step at A'. To c = 600, A' is always a same-sign Ford split (FD-SG [proved]). No corner clause, no generic split. Well founded |
| (c) Is (O3) an input of JC's k = 3 configuration? | **Yes.** JC's statement presupposes A owning two adjacent squares and B, C one each, with no overlap square at x. Proved for c4 = 0; [cert] c <= 600 for c4 >= 1 |
| (d) Anything circular in IND(C)? | **No.** Checked against the sec. 5.2 checklist below. Fixes R13-5, R13-7 (sec. 8) and R13-9 (centre form of (E)) |
| L27 CH.md sec. 7, (N0) proved | **PASS** (read line by line; uses R13-4's unit orientation, as L27 notes) |

### 9.2 (a) The base without Lap g
- **dev(P_i) = 0.**
  - Q_i is an iterated subtile of T0 (or of a neighbour). By Def. 9.3 and Lemma 9.4 [cited], g restricted to T(Q_i)
    is Q_i's tile odometer, and G_{Q_i} is its extension. So G_{Q_i} = g on T(Q_i) ∋ y, a statement about values.
  - G_{P_i} = G_{Q_i} is Lemma 0 [proved, R12 F1]. P_i and Q_i are L*-related pieces of one circle c' < c0, and their
    footprints meet at x (x is a corner of s_i and of s_i + e). Lemma 0 uses Lemma 10.1 and the uniqueness sentence
    for c', and fixes the constant by agreement at x.
  - Neither step mentions Lap g_{C0}.
- **The base satisfies the sec. 5.2 restrictions.**
  - (i) Lemma 1 at x is used once, at the end, to turn dev(A) into Lap g(x). That is the conclusion, not an input.
    The base dev(P_i) = 0 is proved without Lemma 1 at any level.
  - (ii)-(v): no Lemma 10.3, (LB), SE, F, |D| <= 1, J or SG(C0) is used.
  - This is exactly what the unit-level base of sec. 5 lacked. There the bottom value had to be argued at x. Here it
    is imported from a chain partner across the seam, whose value at y is g(y) by restriction.
- **JC's content is combinatorial.** (E) asks that the Lemma 0 translate of P_i (placement t + λ, slope α + A_{C'}λ)
  is the hierarchy piece owning s_i + e. Placements and slopes are Def. 9.3 / Lemma 5.1 data. Glue constants are not
  needed, because Lemma 0 pins the constant at x. JC.md's certificate compares extension values, which is a check,
  not part of the statement. [cert] c <= 300 (JC.md sec. 1 and `junit_tc.py 300`, rerun identical).
- **R13-9.**
  - At the centre (c4 = 0) only one of the two split children is a witness (JC.md 2.1: 104/104), and some witnesses
    sit one level deeper. So the reduction "JC ⟸ (E)" of sec. 2.2, written for junctions, needs a centre form: "for
    some i".
  - (LB) needs only one witness, so this is a wording fix to (E), not a gap in the route.

### 9.3 (b) The A → P_i telescope [proved structure; cert data]
- Above the split, every level owns both of A's squares s_1, s_2 at x. These squares are adjacent, with common edge
  [x - e, x]. So x is a straight boundary point of the level, with the single exit y.
- Hence every step above the split is SG's **one-owner, one-exit** clause: SG1 [proved] at every tile, FD included,
  from W of the step's circle (< c0).
- **The split step at A'.**
  - A' is the deepest piece owning both squares, so no child owns both. The two children own one square each, with
    no overlap ambiguity.
  - If A' is generic, the split clause of SG(C_{A'}) applies, with c_{A'} < c0, from (I2) by induction.
  - If A' is Ford or Diamond, FD-SG applies [proved].
- So dev(A) = dev(P_i) + ε(A') = ε(A') ∈ {0, 1}. N <= 1 is automatic: there is exactly one split step.
- **No corner clause and no Diamond corner is used.** Corner (two-exit) steps occur only below the split. R13-5's
  Diamond-corner item is not an input of (LB) on this route. It remains an input of (I2) through SG-CH (sec. 9.5).
- [cert] `r13_split.py 600`: 3,576 tuples and 7,152 split-child branches. Steps used:
  - 2,432 generic, 1,048 Diamond and 216 Ford one-owner one-exit steps;
  - 7,152 split steps, **all at Ford A' with same sign** (ε = 1);
  - dev(P_i) = 0 on every branch.

  So, to c = 600, (LB) at U needs from (I2) nothing beyond SG1 and FD-SG, both proved. The generic split clause would
  be needed only if some A' were generic.
- A consistency remark, not used in the proof: given Lemma 10.3 (Lap g = 0 at junctions), dev(A) = 1, so A' is
  forced to be a same-sign Ford split. The data agree.
- **Well founded.** Every circle on the telescope is c_l <= c_A < c0. SG1 needs W(c_l), FD-SG is non-inductive, and
  the generic split clause, if needed, is (I2)(c_{A'}) with c_{A'} < c0.

### 9.4 (c) (O3) and JC's configuration
- JC (LAP 8.8; COMPARE 11.4) is stated for "x a junction (k = 3, no overlap square at x)", with A owning two squares,
  B and C one each.
- If a c4 >= 1 junction carried an overlap square, JC as stated would not speak about it, and (LB) there would have
  no route. So the 2-1-1 no-overlap pattern is a hypothesis of the (LB) step. It is not part of JC's truth, but it is
  an input of the scheme.
- For c4 = 0 it is proved (sec. 5.1: discs, NK4). For the centre it is proved (point reflection).
- For c4 >= 1 junctions it is [cert] c <= 600, 2,928 junctions (`r13_ustruct_600.log`). Assigning it to L24 is
  right.
- The adjacency of A's two squares follows from the disc property (no pinch) [cited]. y is then A's only exit, as
  Lemma 1 needs.

### 9.5 (d) IND(C) against the sec. 5.2 checklist
| step at stage C | inputs | Lap g_C at U + Λ? | SG(C) or Lemma 10.3(C)? |
|---|---|---|---|
| W(C) | (M)(C), Lemma 2, W(c' < c) | no | no |
| k = 2 values | K2(C), Lemma 2, W(c' < c) | no | no |
| interior-of-subtile values | Def. 9.3 restriction, (I1)(parents) | no | no |
| (LB) at U | (O3), JC/(E), Lemma 0, telescope (SG1, FD-SG, generic split (I2)(c' < c)), Lemma 1 for A with W(C_A) | only as the conclusion | no |
| (I1)(C) | Mass Lemma, NK4, period sum, counting | sums Lap over U, after (LB) | no |
| (I2)(C) | CH(C), Prop. SG-CH: telescope through S's tower, (I2)(c' < c) incl. FD one-owner (R13-5) | no | no (COMPARE 10: Lemma 10.3(C) does not even help) |

- CH (L27): (LS), (END), (PA) [cited Annals 8.1, 8.2, 9.7, 9.8, Thm 7.4]; (U') [open]; (N0) [proved, sec. 7].
  - None involves g_{C0}.
  - (N0)'s proof uses the explicit sec. 4 Ford odometer (rows of g_Q) and the unit Hessian H_11 = 1 (R13-4), for Ford
    tiles of smaller circles.
  - It uses no Lemma 9.6. CH.md sec. 6 gets the L* relations from 9.7 + (S3) + the identity a_0i = A_{C_i} v_0i,
    which I checked: v̄ v^2 = |v|^2 v with Lemma 5.1's |v|^2 = c0 + c_i and v^2 = w_i c0 - w0 c_i.
- **(N0) proof, line by line [PASS].**
  - Fact 1 (corner towers are squares anchored at the corner; E3 is anchored at (b, 0), E1 at (0, 0)): correct.
  - Fact 2: (b, 0) ∈ ⟨(0, b), (b, b1)⟩ forces b | b1, impossible for 1 <= b1 <= b - 1. Correct.
  - Fact 3: the rows x2 = 0 and x2 = q are affine. Correct.
  - r >= 2: the centroid shift (r, 0) ∉ Λ. Correct.
  - r = 1: the second difference of G' along the bottom row is H_11 = 1, while g_Q's is 0. Correct, with H_11 = 1 the
    R13-4 input.
  - The reduction 7.1 (T owns two squares; triple point impossible; unique nested chain through S, Q, E') is correct.
    It uses "overlaps are interior", which is (H) from the refereed Mass Lemma.
- **Nothing circular.** The only place Lap g_C at U enters is the final line of the (LB) step (Lemma 1 for A), as
  the conclusion, and then the counting in (I1), after (LB).

### 9.6 Open statements, as of 7fbd3c7 (replaces sec. 8.8)
1. **(E)** (L21 JC.md 2.2), at junctions; at the centre in the form "for some i" (R13-9). Combinatorial. [cert]
   c <= 300.
2. **(O3)** no overlap square at c4 >= 1 junctions. Combinatorial. [cert] c <= 600 (assigned to L24).
3. **(U')** (L25's unit staircase), the only open input of CH. [cert] c <= 1500.
4. **K2 and (M)** in chain form, via L25's DIAG, modulo **(DF)** at Ford pieces (R13-7).
5. **SG's one-owner clause at Diamond corners** (R13-5), needed by (I2) through SG-CH at Diamond levels, not by (LB).
   [cert] k <= 150 / c <= 300. Ford corners are proved (sec. 2.2).
6. **FD-ID** with the sec. 5 symmetry transfer (R13-1), and the unit-orientation input (R13-4), which is used by both
   FD-SG and (N0).
7. Cited Annals statements (COMPARE 11.4; CH.md sec. 0 list).

No analytic statement is open. (O1) of sec. 5.4 is discharged by JC + Lemma 0. (O2) is discharged: the A → P_i
telescope uses SG1 and FD-SG, plus at most the generic split clause at circles < c, which (I2) carries.
