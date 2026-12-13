# L13 Route A: toward a correct proof of interior finite rigidity (Ford circles)

Task (orchestrator, 2026-12-13, about 3 hours): prove the statement the maximality argument actually needs.

> **(IR_q)** For the Ford odometer g = g_pq, every Y inside the tile interior I = [1, q-1]^2 with
> Lap(g - 1_Y) <= 1 on Y is empty.

First for Ford circles, all q; then for the general circles of Annals Lemma 10.5.

> **Superseded (2026-12-13, later):** Ford circles are closed for all q by referee 5's chain induction, written out in
> `C1a_ford_repair.md`. **The "Lemma I fails for e < d, n >= 2" result below is withdrawn.** It was an artifact: the
> staircase tests burned Iu (interior of the union of the copies), which contains copy-boundary crossing points that are
> not interior to any copy. On Z (union of the copies' interiors) Lemma I and Step A pass in all 684 cases
> (`repair/reconcile_stepA.py`; `C1a_ford_repair.md` sec. 0). The N and LL failures persist on Z, but neither is used.

**Outcome (at the time): not closed.**
* I prove a reformulation and a partial reduction.
* I found a structural fact and an inductive family ("Ford staircases") for which the needed burning statement holds in
  every exhaustive test.
* One sub-lemma of the natural induction fails, with a smallest counterexample listed below. I did not find a
  replacement within the time box.
* The general circles were not reached.

Script: `repair/repair_checks.py` (log `repair/repair_checks.log`). It is exact, covers all Ford tiles with q < 24 and
staircases with n <= 3, and prints PASS or the smallest counterexample for each candidate. Supporting exploration
(chains with n <= 4, q < 22: 417 cases, all pass) is described below.

Notation:
* Dhar burning: repeatedly delete from Y every x with Lap g(x) - (#neighbours of x in Y - 4) > 1. (IR_q) says that
  burning started from Y = I deletes everything.
* (E_1, ..., E_4) and the parents (p1/q1, p2/q2) are as in Annals Lemma 4.1.
* "Valid" means satisfying the inequality of (IR_q).

## 1. Proved (all q)

**P1 (least-solution form).** (IR_q) holds iff g restricted to I is the *least* integer function h with Lap h <= 1 on I
and h = g off I.
* If Y is valid, then g - 1_Y is a smaller solution.
* Conversely, solutions are closed under min (at a point where min(u, v) = u, the neighbours' min is <= u's
  neighbours, so Lap min <= Lap u). Solutions are bounded below on the finite set I (minimum principle for
  Lap(h - u_P) <= 0, u_P the discrete Poisson solution), so a least solution h* <= g exists. If h* != g, let
  M = max(g - h*) >= 1 and Y = {g - h* = M}. At x in Y every neighbour y has
  (g - h*)(y) - M <= -(1 - 1_Y(y)), so Lap(g - 1_Y)(x) <= Lap h*(x) <= 1: Y is valid. []
* Consequence (comparison principle): if (IR) holds for a parent tile, then any h with Lap h <= 1 on a copy of the
  parent's interior and h >= g on its outer boundary satisfies h >= g there (apply minimality to min(h, g)).

**P2 (outer arms and corner subtiles, case q1 > q2).** Put a = q2, b = q1. These sets carry Lap g = 1, since they lie on
two subtile boundaries (Annals Lemma 4.2):
* the four arms {(b, t): 0 < t < a}, {(s, a): b < s < q}, {(a, t): b < t < q}, {(s, b): 0 < s < a}.
So no valid Y contains them: by induction along each arm from the tile boundary, a point with Lap = 1 in Y needs all
four neighbours in Y.
* The junctions (b, a) and (a, b) (Lap = 0, two arm neighbours) are excluded too.
* Hence the interiors of E_3 and E_4 are enclosed by excluded points, and a valid Y meets them only in a valid set for
  parent 2. By (IR_{q2}) it does not meet them.
What remains is the coupled region int E_1 u int E_2, two overlapping copies of parent 1. The q = 3 counterexample to the
Annals Claim lives there (`C1a_followup.md` sec. 2).

## 2. A structural fact (verified, not proved)

**C1 (min representation).** On [0, q]^2, g_pq = min(F_1, F_2, F_3, F_4), where F_i is the translated, affinely
adjusted parent odometer prescribed on E_i by Lemma 4.1, extended periodically to the whole plane.
* Exact check: all 269 Ford tiles with q < 30 (and the 171 with q < 24 in the log).
* Iterating, g_pq on its tile is a "tropical polynomial": a minimum of translated integer quadratics
  x_1(x_1 - 1)/2 + p' x_1 x_2 + affine, each with Laplacian exactly 1.
* Caveat: a minimum *lowers* the Laplacian at switching points, so C1 by itself works against rigidity. It explains
  Lap g <= 1, not rigidity.

## 3. The inductive family: Ford staircases (verified)

Let e < Q and d < Q be the denominators of the p1-type and p2-type parents of P/Q (Q = e + d). The **staircase**
S(Q, d, n) is n copies of the tile P/Q along the diagonal, offset by (d, d) and glued by Lemma 4.1's E_2 rule:

    F_{i+1}(x) = F_i(x - (d, d)) + (p_d, p_d).x - p_d d + 1,

with G = min F_i on the union U of the boxes. The child tile with q1 > q2 is S(q1, q2, 2) plus two single q2-tiles.

Decomposing every copy into its four Lemma 4.1 pieces gives:
* the e-pieces, which form a diagonal chain of n + 1 e-tiles with the same offset d (copy i's E'_2 is copy (i+1)'s
  E'_1). This chain is **overlapping iff e > d**, and then it is S(e, d, n + 1) of the same type, since d is the
  p2-type parent of e;
* the d-pieces (E'_3, E'_4 of each copy), which are anti-diagonal pairs, **overlapping iff d > e**; then each pair is a
  reflected staircase.
Exactly one of the two families overlaps; the other consists of disjoint "single" tiles.

| candidate (q < 24, n = 1, 2, 3; 513 staircases) | result |
|---|---|
| S0: consecutive copies agree on overlaps | **PASS** |
| **S: every staircase S(Q, d, n) burns from its boundary** | **PASS** (also 417 chains with n <= 4, q < 22) |
| **H: with the interiors of the single pieces held unburnt, everything else burns** | **PASS** |
| I: with the singles *and* the interior of the overlapping family held, all interface points burn | **FAIL** for e < d, n >= 2 (128 cases); smallest **S(5, 3, 2) for 2/5** (4 points unburnt). Passes for e > d (all n) and for n = 1. **Withdrawn: artifact of the region Iu; passes on Z (`C1a_ford_repair.md` sec. 0)** |
| N: "network first" (points on >= 2 piece boundaries burn with the rest held) | FAIL; smallest **4/7, n = 2** (n = 1 passes) |
| LL: Lap = 1, 0, -2 at points on 2, 3, 4 piece boundaries | FAIL for n >= 2; smallest **1/3, n = 2** at (2, 2) (n = 1 passes: this is Annals Lemma 4.2) |

**The induction this suggests.** Prove "S(Q, d, n) burns" by induction on Q:
* (a) Lemma I: interfaces burn from the outer boundary;
* (b) the single pieces then have burnt boundaries and burn by tile rigidity (smaller size);
* (c) the overlapping family is a smaller staircase (S(e, d, n + 1), or a reflected pair) whose boundary is now burnt,
  so it burns by induction.

Steps (b) and (c) are sound: they are the comparison principle of P1 plus the consistency check S0. Step (a) is
true for e > d and for n = 1, but **false for e < d, n >= 2**. There the reflected d-pairs and the interfaces must burn
in an interleaved order. Lemma H (holding only the singles) still works, but it is not inductive as stated: the
overlapping family then burns without its boundary burnt first. Since the recursion S(Q, d, n) -> S(e, d, n + 1) makes
n grow without bound, the n >= 2 case cannot be avoided.

**Failed candidates, smallest counterexamples** (all in the log):
* **F1** (Annals Prop. 4.3 Claim, boundary points allowed): q = 3 (1/3).
* **F2** (corner-L held; the repair Case 4 would need): fails already at q = 2. Burning survives only if at most the
  corner point is held.
* **F3** (stage A by subtile: hold int E_2 and its boundary L, burn the rest): q = 2.
* **I, N, LL**: as in the table.

## 4. General circles (Annals Lemma 10.5)

Not reached. Two remarks:
* The tile-free certificate (`odometer_cert_general.py`) certifies any single circle, and was run for every gasket
  circle of curvature <= 150. That replaces the Annals induction circle by circle, not in general.
* The Ford structure used above (square tiles, Lemma 4.1's closed form, C1) has an analogue in Annals' general
  decomposition: a tile of C_0 is 2 copies each of the parents' tiles, the two largest-parent copies overlapping in a
  Soddy-precursor tile (Annals Fig. "dec"). So the same staircase scheme is the natural candidate, with the same
  obstruction expected at step (a).

## 5. What would close it, and status

* **Wanted:** a correct inductive burning statement for staircases that handles e < d, n >= 2. Candidates for the
  next attempt:
  * process the staircase copy by copy along the chain (each copy's pair burns before the next copy's single);
  * state the induction for the union "staircase + attached singles" with a prescribed burning order on the web of
    Lap = 1 lines. The q = 13 burning-time table shows burning runs along full-length lines of Lap in {1, 0}, which
    cross several pieces.
* **Status of (a2) for Ford circles with q > 64:** unchanged. It is unproved in the literature (`C1a_followup.md`), and
  (IR_q) is verified exactly for q <= 64.
* **Risk rating:** unchanged (moderate-high) for the uncertified circles.

Nothing here weakens the certificates: (IR_q) for q <= 64 and the gasket circles up to curvature 150 stand as exact
computations.

----------------------------------------------------------------------------------------------------------------------

## 6. Round 2 (orchestrator, 2026-12-13): copy-by-copy orders, web lines, locality

(Superseded by `C1a_ford_repair.md`. The reduction below was built around the Lemma I failure, which was an artifact of
the region Iu; see the note at the top.)

Script `repair/ra2_checks.py` (log `repair/ra2_checks.log`): exact, Ford tiles q < 24, staircases with n = 2, 3, and the
lookahead test with q < 19, n = 5. `repair/ra2_lib.py` reuses `repair_checks.py`'s machinery.

| candidate | result (smallest counterexample) |
|---|---|
| (a) A1: copy 0 of S(Q,d,n) burns with the later copies' exclusive parts held | e < d: 171/172 pass, fails at **1/2, n = 3**; e > d: fails in 149/170 cases, first at **1/3, n = 3** |
| (a) A2: copy 0's exclusive part burns with all later copies held | fails almost always; first at **2/3, n = 2** (e < d) and **3/5, n = 2** (e > d) |
| (a) A3: the same from the other end | same as A2 |
| (b) W1: the four full level-1 lines x, y in {q1, q2} burn first (everything else held) | fails in 128/171 tiles; first at **2/5** |
| (c) lookahead m: copy 0 of S(Q,d,5) burns with copies > m held | **e < d: PASS for m = 1, 2, 3 (51/51)**; e > d: fails for m = 1, 2, 3 (first 1/3, 1/4, 6/11), with fewer failures as m grows |

**What this says.**
* Pure copy-by-copy orders (a) and "web lines first" (b) are false. The waves seen in the burning-time tables cross
  copies and pieces, and need help from both sides.
* **Locality depends on the orientation.**
  * For e < d, burning is local: copy 0 burns once its neighbour copy is present, whatever lies further along the chain.
  * For e > d there is no fixed lookahead: information travels along the whole chain. But e > d is exactly the case
    where Lemma I holds (sec. 3), so it does not need locality.
* **The two observations combine into a reduction scheme** (by induction on Q, and on n within Q):
  * n = 1 (the tile): arms and junctions (P2, proved for q1 > q2; the q1 < q2 analogue verified as Lemma I at n = 1),
    then the overlapping 2-staircase of a smaller tile and the singles.
  * n >= 2, e > d: Lemma I, then S(e, d, n + 1) (smaller tile size e) and the d-singles.
  * n >= 2, e < d: lookahead-1 locality (call it L1) burns copy 0; what remains is S(Q, d, n - 1) with its whole boundary
    burnt, so n drops by one.
  * Every step is either proved (P1, P2, S0, comparison) or one of two verified lemmas: **Lemma I for e > d (all n)** and
    **L1 for e < d (all n)**. This replaces the failed "Lemma I for all orientations" of round 1.
* **The finite-state question.** Along the recursion, n grows only during runs of e > d steps (one per step), so it is
  bounded by the Farey run lengths (continued-fraction partial quotients). It is reset to 2 by L1 in e < d steps.
  However, the two remaining lemmas are still statements about arbitrary tile sizes Q. The objects at an interface are
  whole tiles of unbounded size, not finitely many local patterns. I found no finite set of interface types: every
  "partial boundary" condition on a single tile tested so far fails (F2, F3, A2), so the state a burning front carries
  across an interface cannot be summarised by the burnt part of one piece's boundary.
  **A finite-state, computer-assisted proof does not look available with these objects.**

**Status after round 2:** not closed. The gap is now localised to two precisely stated burning lemmas. Both are
exhaustively verified on the tested ranges (Lemma I, e > d: 513 cases with n <= 3, q < 24; L1, e < d: q < 19 with
n = 5, and A1 holds at n = 2, 3 except the single case 1/2, n = 3, which has e < d and needs lookahead 1).
