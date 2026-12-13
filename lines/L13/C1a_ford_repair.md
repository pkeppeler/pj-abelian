# L13: interior rigidity for all Ford tiles, by chain induction

Task (orchestrator, 2026-12-13): write referee 5's repair of Annals Prop. 4.3 as a proper lemma, reconciled with
L13's round-1/2 data. **The idea (chain induction, Step A / Step B) is referee 5's** (`docs/referee_5.md` sec. 3,
commit ae5725f on `claude/sleepy-newton-ik980m`). This file writes out every case, proves the Lemma 4.2 values it needs
for all q, and plugs the result into the maximality argument.

**Result.** (IR_q) holds for every Ford tile, all q. With Annals Lemma 4.4 and the fixed reductions of Prop. 4.3, every
Ford odometer g_pq is maximal, so **(a2) holds for all Ford pieces (families 1-3, all q)**. Inputs from the Annals:
* Lemma 4.1 (complete proof);
* the first clause of Lemma 4.2 (periodicity of Lap g, and Lap g = 1 on dT; complete, explicit published proof);
* Lemma 4.4 (complete proof);
* the two reductions of Prop. 4.3 as fixed in `C1a_hessians.md` sec. 3.
Everything else (the "moreover" values of Lemma 4.2 that are used, Lap g <= 1, and interior rigidity) is proved here.
Refereed by referee 7 (`docs/referee_7.md`, ac3e9ee): correct, no gap. Its bookkeeping and cosmetic fixes F1-F5 are
applied.

Script: `repair/ford_repair_check.py` (log `repair/ford_repair_check.log`). It checks every written case for q <= 64,
exactly (sec. 6).

## 0. Reconciliation with L13's failing "Lemma I" (no conflict)

L13 round 1 (`C1a_repair.md` sec. 3) reported that "Lemma I" fails for e < d, n >= 2, smallest S(5, 3, 2) for 2/5.
Referee 5's Step A is the same kind of statement, and passes. **The failure was an artifact of my region, not a
counterexample to Step A.**
* Round 1 burned Iu = the interior of the *union* of the staircase copies. Referee 5's (S) burns
  Z = the union of the copies' *interiors*.
* For n >= 2, Iu \ Z is nonempty. It consists of crossing points of copy boundaries. For 2/5, n = 2:
  Iu \ Z = {(3, 5), (5, 3)}. Such a point is not interior to any copy. In a real tile it is a junction of the parent
  level, which is burnt before the copies are reached.
* Holding those two points unburnt blocks (3, 4), (4, 3), (4, 5), (5, 4): exactly the 4 unburnt points reported in
  round 1.
* On Z, everything passes: Lemma I, referee 5's Step A (all piece interiors frozen), S and H.

`repair/reconcile_stepA.py` (log `repair/reconcile_stepA.log`), all staircases with Ford q < 24, n = 1..4 (684 cases):

| test | on Iu (round 1) | on Z (correct region) |
|---|---|---|
| I: hold singles and the overlapping family, rest burns | 192 FAIL, first 2/5, n = 2 | PASS |
| Step A (referee 5): hold all piece interiors, rest burns | not run | PASS |
| S, H | PASS | PASS |
| N ("network first", hold points on <= 1 piece boundary) | FAIL | still FAIL (108), first 4/7, n = 2 |
| LL (Lap = 1, 0, -2 at points on 2, 3, 4 piece boundaries of the union) | FAIL | still FAIL (171), first 1/3, n = 2 |

N and LL are different, stronger statements. Step A does not use them: it uses the web of each copy separately and
shows that copies do not interfere (sec. 2.3). So the round-1/2 conclusion "Lemma I fails for e < d" is **withdrawn**.
`C1a_repair.md` now carries a pointer to this section.

## 1. Setting and statement

**Ford tiles.** For a reduced p/m (m >= 1), T = [0, m]^2 carries g = g_pm from Annals Lemma 4.1. For m >= 2 the
parents p_1/q_1 > p/m > p_2/q_2 satisfy p_1 m - q_1 p = 1, p_2 m - q_2 p = -1, q_1 + q_2 = m, 1 <= q_1, q_2 < m, and
p_1 q_2 - p_2 q_1 = 1. For m >= 3, q_1 != q_2. For m = 2, q_1 = q_2 = 1.

Lemma 4.1 (as used; `ford_odometer_cert.py` implements exactly these prescriptions and checks consistency):
* (B) g(x) = ceil(p x_1 x_2 / m) on the two outer layers [0, m]^2 \ [2, m-2]^2;
* (E_1) g(x) = g_1(x) on E_1 = [0, q_1]^2;
* (E_2) g(x) = g_1(x - (q_2, q_2)) + p_2 (x_1 + x_2) - p_2 q_2 + 1 on E_2 = (q_2, q_2) + [0, q_1]^2;
* (E_3) g(x) = g_2(x - (q_1, 0)) + p_1 x_2 on E_3 = (q_1, 0) + [0, q_2]^2;
* (E_4) g(x) = g_2(x - (0, q_1)) + p_1 x_1 on E_4 = (0, q_1) + [0, q_2]^2.

Here g_i = g_{p_i q_i}. For m = 1, Annals' base case is g_{p,1}(x) = x_1(x_1 - 1)/2 + p x_1 x_2; on [0, 1]^2 it equals
p x_1 x_2, and only [0, 1]^2 is used (so (B) holds there too). By induction g is symmetric
under (x_1, x_2) -> (x_2, x_1) on T: the prescriptions swap E_3 and E_4 and fix E_1, E_2 and (B). Each piece is a
placed copy of a parent tile: g restricted to E_i is the parent's g plus an affine function. So Lap g at a point of
int E_i is the parent's Laplacian there.

**Chains.** A *placed copy* of T is a translate T + o on which some ambient g equals g_pm(. - o) plus an affine function.
* A **diagonal chain** of length k >= 1: copies T_j = T + o + j (s, s), j = 0..k-1, with s = q_2(T).
* An **anti-diagonal chain**: T_j = T + o + j (-s, s), with s = q_1(T).
* For m = 1 the orientation is irrelevant (int T is empty). For k = 1 both coincide.
* Z = union of the open interiors int T_j (integer points with both coordinates strictly inside).

Dhar burning: an unburnt x burns when #(unburnt 4-neighbours) <= Lap g(x) + 2. The final unburnt set does not depend
on the order (it is the greatest set Y with Lap(g - 1_Y) <= 1 on Y; valid sets are closed under union).

> **(S)** For every chain in every ambient g: if every point outside Z is burnt, Dhar burning burns all of Z.

For k = 1, (S) is (IR_m): the greatest Y in [1, m-1]^2 with Lap(g - 1_Y) <= 1 on Y is empty.
(x burns iff #nbrs in Y <= Lap g + 2 iff Lap(g - 1_Y)(x) > 1.)

**Proof plan.** Induction on m. m = 1 is empty. m = 2 is sec. 3.1. For m >= 3:
* Step A freezes all piece interiors and shows the rest of Z (the web) burns;
* Step B shows the frozen set splits into separated chains of smaller tiles, which burn by induction.

Freezing only slows burning, so the unfrozen run burns at least the web. After that, what remains is the union of the
piece interiors, which Step B handles.

## 2. Step A: the web burns

### 2.1 Lemma 4.2 values used (proved for all q)

Write a = min(q_1, q_2), b = max(q_1, q_2), so m = a + b, a < b for m >= 3. Facts used, for any Ford tile r/n
(from (B) and (E_1), on its own tile [0, n]^2):
* g(t, n) = r t and g(n, t) = r t: ceil(r t n / n);
* g(t, n-1) = r t - floor(r t / n), and the transpose;
* g(t, 1) = ceil(r t / n), and the transpose.

**Arithmetic fact (*).** If gcd(r, n) = 1 and 0 < h < n, then r h / n is not an integer, so its distance to Z is at
least 1/n.

**Lemma L (Lap values).** For m >= 3, Lap g = 1 at every arm point and Lap g = 0 at both corners (arms and corners as
in sec. 2.2). For m = 2, Lap g(1, 1) = -2.

*Proof.* By the transposition symmetry it suffices to do one arm of each pair and one corner. The relation
p_1 q_2 - p_2 q_1 = 1 is used throughout.

**Case q_1 > q_2** (a = q_2, b = q_1; then p_1 a - p_2 b = 1, so p_1/b - p_2/a = 1/(ab)).

* **Arm (b, h), 0 < h < a.** This is Annals' printed case.
  * E_1 gives g(b, h + k) = p_1 (h + k) for k = -1, 0, 1, and g(b - 1, h) = p_1 h - floor(p_1 h / b).
  * E_3 gives g(b + 1, h) = g_2(1, h) + p_1 h = ceil(p_2 h / a) + p_1 h.
  * So Lap = ceil(p_2 h / a) - floor(p_1 h / b).
  * p_2 h / a = p_1 h / b - h/(ab). By (*), with h < b, p_1 h / b is at least 1/b > h/(ab) above its floor. So
    ceil(p_2 h / a) = floor(p_1 h / b) + 1, and **Lap = 1**.
* **Arm (b + h, a), 0 < h < a.** E_3 covers (b + h + k, a), k = -1, 0, 1, and (b + h, a - 1):
  * g(b + h', a) = p_2 h' + p_1 a is affine in h', so the horizontal second difference is 0;
  * g(b + h, a - 1) = p_2 h - floor(p_2 h / a) + p_1 (a - 1).
  * E_2 covers (b + h, a + 1). Since (b + h - a, 1) is in [0, b]^2,
    g(b + h, a + 1) = ceil(p_1 (b + h - a) / b) + p_2 (b + h + 1) + 1.
  * Summing, with p_1 a = 1 + p_2 b, gives Lap = -floor(p_2 h / a) + ceil(p_1 (h - a) / b) + p_2.
  * p_1 (h - a) / b = p_1 h / b - 1/b - p_2. So Lap = ceil(p_2 h / a - (a - h)/(ab)) - floor(p_2 h / a).
  * By (*) (h < a), the fractional part of p_2 h / a is at least 1/a = b/(ab) > (a - h)/(ab). So the ceil is
    floor(p_2 h / a) + 1, and **Lap = 1**.
* **Corner (b, a).**
  * E_1: g(b, a) = p_1 a, g(b, a - 1) = p_1 (a - 1), g(b - 1, a) = p_1 a - F with F = floor(p_1 a / b).
  * E_3: g(b + 1, a) = ceil(p_2 a / a) + p_1 a = p_2 + p_1 a.
  * E_2: g(b, a + 1) = ceil(p_1 (b - a) / b) + p_2 (b + 1) + 1 = p_1 - F + p_2 b + p_2 + 1.
  * Lap = -p_1 a - 2F + 2 p_2 + p_2 b + 1 = 2 (p_2 - F).
  * F = floor((1 + p_2 b) / b) = p_2, since b >= 2. **Lap = 0**.

**Case q_1 < q_2** (a = q_1, b = q_2; then p_1 b - p_2 a = 1, so p_1/a - p_2/b = 1/(ab)).

* **Arm (a, h), 0 < h < a.** The same computation as the first arm, with the parents' roles as printed:
  * Lap = ceil(p_2 h / b) - floor(p_1 h / a);
  * p_2 h / b = p_1 h / a - h/(ab), and by (*) the gap is at least 1/a > h/(ab). **Lap = 1**.
* **Arm (b + h, b), 0 < h < a.** E_3 covers (b + h + k, b) and (b + h, b - 1), as (b - a + h + k, b) and
  (b - a + h, b - 1) in g_2's tile:
  * g(b + h', b) = p_2 (b - a + h') + p_1 b is affine, so the horizontal second difference is 0;
  * g(b + h, b - 1) = p_2 (b - a + h) - floor(p_2 (b - a + h) / b) + p_1 (b - 1).
  * E_2 covers (b + h, b + 1): g = ceil(p_1 h / a) + p_2 (b + h + 1) + 1.
  * Summing, with p_1 b - p_2 a = 1, gives Lap = ceil(p_1 h / a) - floor(p_2 (h - a) / b) - p_1.
  * p_2 (h - a) / b = p_2 h / b + 1/b - p_1. So Lap = ceil(p_1 h / a) - floor(p_1 h / a + (a - h)/(ab)).
  * By (*), the fractional part of p_1 h / a is at most 1 - 1/a. And (a - h)/(ab) < 1/b < 1/a. So the floor is
    floor(p_1 h / a), and **Lap = 1**.
* **Corner (a, a).**
  * E_1: g(a, a) = p_1 a, g(a - 1, a) = g(a, a - 1) = p_1 (a - 1).
  * E_3 and E_4: g(a + 1, a) = g(a, a + 1) = ceil(p_2 a / b) + p_1 a.
  * Lap = 2 (ceil(p_2 a / b) - p_1). Since p_2 a / b = p_1 - 1/b and b >= 2, the ceil is p_1. **Lap = 0**.
* **Corner (b, b).**
  * E_2: g(b, b) = p_2 b + 1, and g(b + 1, b) = g(b, b + 1) = p_2 (b + 1) + 1.
  * E_4: g(b - 1, b) = ceil(p_2 (b - 1)(b - a) / b) + p_1 (b - 1) = p_2 (b - a) - floor(p_2 (b - a) / b) + p_1 (b - 1).
    Since p_2 (b - a) / b = p_2 - p_1 + 1/b, the floor is p_2 - p_1, so g(b - 1, b) = p_2 b + 1 - p_2.
  * The same holds for g(b, b - 1) by symmetry. **Lap = 2 (p_2 b + p_2 + 1) + 2 (p_2 b + 1 - p_2) - 4 (p_2 b + 1) = 0**.

**m = 2** (p odd). By (B), g(x) = ceil(p x_1 x_2 / 2) on [0, 2]^2. So g(1, 1) = (p + 1)/2, g(0, 1) = g(1, 0) = 0,
g(2, 1) = g(1, 2) = p. **Lap = 2p - 2(p + 1) = -2**.

Every point used lies in the piece named. Every parent-tile point used lies in that tile's outer two layers, where
(B) applies, or on its boundary. The degenerate cases (a = 1: no arm points; b = 2: m = 3) are covered: the corner
computations use only b >= 2, and the arm computations are vacuous for a = 1. []

This proves exactly the cases of Lemma 4.2's "moreover" clause that are used here (2 boundaries: arms; 3: corners;
4: m = 2). The Annals proof prints the first arm and says "similarly" for the rest.

### 2.2 The web of one copy (geometry)

Define web(T) = int T minus the union of the open piece interiors.

**Lemma W.** For m >= 3:
* **q_1 > q_2** (a = q_2, b = q_1):
  * arms {(b, t): 0 < t < a}, {(s, a): b < s < m}, {(a, t): b < t < m}, {(s, b): 0 < s < a};
  * corners (b, a) and (a, b).
* **q_1 < q_2** (a = q_1, b = q_2):
  * arms {(a, t): 0 < t < a}, {(s, a): 0 < s < a}, {(b, t): b < t < m}, {(s, b): b < s < m};
  * corners (a, a) and (b, b).
* For m = 2, web(T) = {(1, 1)}.

*Proof (q_1 > q_2).* The open interiors are int E_1 = (0, b)^2, int E_2 = (a, m)^2, int E_3 = (b, m) x (0, a) and
int E_4 = (0, a) x (b, m). Take x in (0, m)^2 outside int E_1. By symmetry assume x_1 >= b.
* If x_1 > b: x_2 < a puts x in int E_3; x_2 > a puts x in int E_2 (x_1 > b > a). So x_2 = a: the arm (s, a).
* If x_1 = b: x_2 < a is the arm (b, t); x_2 = a is the corner; x_2 > a puts x in int E_2.

*Proof (q_1 < q_2).* int E_1 = (0, a)^2, int E_2 = (b, m)^2, int E_3 = (a, m) x (0, b), int E_4 = (0, b) x (a, m).
x avoids int E_3 and int E_4 iff (x_1 <= a or x_2 >= b) and (x_1 >= b or x_2 <= a). Since a < b, this leaves:
* x_1, x_2 <= a: int E_1, or one of the arms (a, t), (s, a), or the corner (a, a);
* x_1, x_2 >= b: int E_2, or one of the arms (b, t), (s, b), or the corner (b, b). []

**Arm endpoints.** Each arm runs from a corner to a point of dT, its *endpoint*. In both layouts the endpoints are the
same four points:

    (q_1, 0), (0, q_1), (q_2, m), (m, q_2).

**Corner neighbours.** Each corner has two neighbours that are arm points or endpoints (the last point of each of its
two arms, or the endpoint itself when a = 1). Its other two neighbours lie in open piece interiors:
* q_1 > q_2: (b - 1, a) in int E_1 and (b, a + 1) in int E_2;
* q_1 < q_2, corner (a, a): (a + 1, a) in int E_3 and (a, a + 1) in int E_4;
* q_1 < q_2, corner (b, b): (b - 1, b) in int E_4 and (b, b - 1) in int E_3.

### 2.3 Copies in a chain do not interfere

Let T_j = T + j v (drop the common o). Here v = (s, s) with s = q_2 (diagonal), or v = (-s, s) with s = q_1
(anti-diagonal). Work in the coordinates of T_j, so T_i = T + t v with t = i - j != 0.

**Lemma E (endpoints are outside Z).** No endpoint e of T_j lies in int T_i, for i != j. Hence endpoints are burnt.

*Proof.* We need e - t v to be outside (0, m)^2 for every t != 0. Each endpoint has a coordinate in {0, m}. Making
that coordinate strictly inside forces the sign of t. Then the other coordinate leaves (0, m):

| chain | endpoint | t forced | other coordinate |
|---|---|---|---|
| diagonal, s = q_2 | (q_1, 0) | t < 0 (x_2 = -ts > 0) | x_1 = q_1 - ts >= q_1 + q_2 = m |
| diagonal | (0, q_1) | t < 0 | x_2 >= m (transpose) |
| diagonal | (m, q_2) | t > 0 (x_1 = m - ts < m) | x_2 = q_2 - ts <= 0 |
| diagonal | (q_2, m) | t > 0 | x_1 <= 0 (transpose) |
| anti-diagonal, s = q_1 | (q_1, 0) | t < 0 (x_2 = -ts > 0) | x_1 = q_1 + ts <= 0 |
| anti-diagonal | (0, q_1) | t > 0 (x_1 = ts > 0) | x_2 = q_1 - ts <= 0 |
| anti-diagonal | (m, q_2) | t < 0 (x_1 = m + ts < m) | x_2 = q_2 - ts >= q_2 + q_1 = m |
| anti-diagonal | (q_2, m) | t > 0 (x_2 = m - ts < m) | x_1 = q_2 + ts >= m |

(Here e - t v = (e_1 - ts, e_2 - ts) for diagonal chains and (e_1 + ts, e_2 - ts) for anti-diagonal ones.) []

**Lemma N (web points are not frozen by other copies).** web(T_j) and int T_i are disjoint for i != j.

*Proof.* In T_j's coordinates, int T_i is contained in:
* diagonal, t < 0: {x_1, x_2 <= q_1 - 1};
* diagonal, t > 0: {x_1, x_2 >= q_2 + 1};
* anti-diagonal, t < 0: {x_1 >= q_1 + 1, x_2 <= q_2 - 1};
* anti-diagonal, t > 0: {x_1 <= q_2 - 1, x_2 >= q_1 + 1}.

By Lemma W:
* **q_1 > q_2.** Every web point has a coordinate >= q_1, which excludes the first region. It has a coordinate <= q_2,
  which excludes the second. It has x_1 <= q_1 or x_2 >= q_2, which excludes the third. And it has x_1 >= q_2 or
  x_2 <= q_1, which excludes the fourth. (Read each off the list: (q_1, t) with t < q_2; (s, q_2) with s > q_1;
  (q_2, t) with t > q_1; (t, q_1) with t < q_2; corners (q_1, q_2), (q_2, q_1).)
* **q_1 < q_2.** Web points are of two kinds:
  * "low": both coordinates <= q_1, one equal to q_1;
  * "high": both coordinates >= q_2, one equal to q_2.
  Low points miss region 1 (a coordinate equals q_1), region 2 (x_1 <= q_1 < q_2 + 1), region 3 (x_1 <= q_1) and
  region 4 (x_2 <= q_1). High points miss region 1 (both coordinates >= q_2 > q_1 - 1), region 2 (a coordinate equals
  q_2), region 3 (x_2 >= q_2) and region 4 (x_1 >= q_2).
The script also checks this ("web point inside another copy"). []

Pieces of T_i lie in T_i, so a web point of T_j is in no frozen set of another copy. By Lemma W it is in no open
piece interior of its own copy. **So the web points of all copies are exactly Z minus the frozen set F (the union of
all open piece interiors).** Every point of int T_j is either in a piece interior of T_j or in web(T_j).

### 2.4 Step A, all four cases

Freeze F. In each copy T_j:
1. **Arms burn.** Each arm point has Lap = 1, so it burns as soon as one neighbour is burnt. The endpoint is burnt
   (Lemma E). Burn the arm point by point from the endpoint towards the corner.
2. **Corners burn.** Lap = 0 at a corner. After step 1 its two arm-side neighbours are burnt. So it has at most 2
   unburnt neighbours, <= Lap + 2, and it burns.
3. For m = 2: the centre has Lap = -2, and its four neighbours are on dT_j. An m = 2 copy's interior is its centre
   alone, and two centres differ by t v with both coordinates of v equal to ±1. So a neighbour of one centre (which
   differs from it in one coordinate only) is never another centre. All four neighbours are outside Z and burnt, so the
   centre has 0 unburnt neighbours and burns.

This covers all four (orientation, layout) cases. The orientation enters only through Lemmas E and N, and the layout
only through Lemmas W and L. **After Step A the unburnt set is exactly F.** This is the same if burning runs without
freezing, followed by Step B (monotonicity).

## 3. Step B: the frozen set splits into separated smaller chains

### 3.1 Base cases
* m = 1: Z is empty.
* m = 2: Step A already burns Z (sec. 2.4, item 3). The pieces are m = 1 tiles with empty interiors.

### 3.2 Cluster classification (m >= 3)

Write E_i^j for the piece E_i of T_j. Identical placed pieces count once (e.g. E_2^j = E_1^{j+1} below).

| chain | layout | groups | type of the big group |
|---|---|---|---|
| diagonal, s = q_2 | q_1 > q_2 | {E_1^0, ..., E_1^{k-1}, E_2^{k-1}}; singles E_3^j, E_4^j | diagonal chain of C_1, length k + 1, step q_2 = q_2(C_1) |
| diagonal, s = q_2 | q_1 < q_2 | pairs {E_3^j, E_4^j}; singles E_1^0, ..., E_1^{k-1}, E_2^{k-1} | each pair: anti-diagonal 2-chain of C_2, step q_1 = q_1(C_2) |
| anti-diagonal, s = q_1 | q_1 < q_2 | {E_3^0, ..., E_3^{k-1}, E_4^{k-1}}; singles E_1^j, E_2^j | anti-diagonal chain of C_2, length k + 1, step q_1 = q_1(C_2) |
| anti-diagonal, s = q_1 | q_1 > q_2 | pairs {E_1^j, E_2^j}; singles E_3^0, ..., E_3^{k-1}, E_4^{k-1} | each pair: diagonal 2-chain of C_1, step q_2 = q_2(C_1) |

**Why these are chains of the right type.**
* Diagonal: E_2^j sits at offset (j + 1)(q_2, q_2) = the offset of E_1^{j+1}. So the C_1-copies are at offsets
  j (q_2, q_2), j = 0..k.
* Anti-diagonal: E_4^j sits at j(-q_1, q_1) + (0, q_1) = (j + 1)(-q_1, q_1) + (q_1, 0), the offset of E_3^{j+1}.
* Pairs: E_4^j - E_3^j = (-q_1, q_1) and E_2^j - E_1^j = (q_2, q_2).
* **Steps match the sub-tile's parents.**
  * If q_1 > q_2: p_2/q_2 is a Ford parent of C_1 = p_1/q_1 and lies below it. It satisfies
    p_2 q_1 - q_2 p_1 = -1 with 0 < q_2 <= q_1, so it is C_1's second parent: q_2(C_1) = q_2.
  * If q_1 < q_2: p_1/q_1 is C_2's first parent: p_1 q_2 - q_1 p_2 = 1 with 0 <= q_1 < q_2. So q_1(C_2) = q_1.
  * The parents are unique in these ranges (the defining congruences), so the identification is exact.
* Each piece is a placed copy of its parent tile (sec. 1), so each group is a chain in the sense of (S), of a tile with
  m' = q_1 or q_2 < m. Singles are chains with k = 1.

**Lemma P (pieces of different groups have disjoint open interiors).**
* *Same copy.* By the layout, open piece interiors of one copy are pairwise disjoint, except E_1, E_2 when q_1 > q_2
  (overlap [q_2, q_1]^2) and E_3, E_4 when q_1 < q_2 (overlap [q_1, q_2]^2). Every row of the table puts the
  overlapping pair in one group.
* *Different copies T_i, T_j, i < j.* T_i ∩ T_j ⊂ T_{j-1} ∩ T_j and ⊂ T_i ∩ T_{i+1} (interval arithmetic, both
  orientations). In coordinates:
  * diagonal: T_{j-1} ∩ T_j = E_1^j = E_2^{j-1};
  * anti-diagonal: T_{j-1} ∩ T_j = E_3^j = E_4^{j-1}.
  So if piece P of T_j and piece P' of T_i have meeting open interiors, then:
  * *diagonal:* P meets int E_1^j, so P is E_1^j (or E_2^j, if q_1 > q_2). P' meets int E_2^i, so P' is E_2^i (or E_1^i,
    if q_1 > q_2). If q_1 > q_2, all of these are in the big group. If q_1 < q_2, P = E_1^j and P' = E_1^{i+1}: E_1
    copies are q_1-boxes at offsets spaced q_2 > q_1 apart. So they meet only if j = i + 1, and then they are the same
    piece.
  * *anti-diagonal:* likewise with E_3/E_4 in place of E_1/E_2 and q_1 <-> q_2.
  * E_3 or E_4 never meets int E_1 or int E_2 in open interior, in either layout.
  []

**Separation.** If two open boxes with integer corners are disjoint, then in some coordinate the integer interior points
differ by at least 2. So **no point of one group's Z is equal or 4-adjacent to a point of another group's Z.**

### 3.3 Conclusion of the induction

After Step A, the unburnt set is F = the union of the groups' Z. Every neighbour of a point of group G is in Z_G or
burnt (separation). So from then on, Z_G burns exactly as in (S) for the chain G, whose outside is burnt. By the
induction hypothesis (m' < m), Z_G burns. All groups burn, so Z burns. This proves (S), and hence (IR_m) for every
Ford tile. []

## 4. How it plugs in

**Lemma B (Lap g_pq <= 1 on Z^2).** By induction on m, Lap g <= 1 on [0, m]^2 (Lap at x in [0, m]^2 is computed from
the ambient g_pm):
* on dT = [0, m]^2 \ [1, m-1]^2: Lap g = 1 (Annals Lemma 4.2, first clause);
* at web points: Lap g = 1, 0 or -2 (Lemma L);
* every other point of int T lies in an open piece interior (Lemma W), where Lap g equals the parent's Lap at an
  interior point of the parent tile, which is <= 1 by induction (for m = 1, int T is empty).
Lap g is L_pq-periodic (Lemma 4.2, first clause), and the translates of [0, m]^2 by L_pq cover Z^2, so Lap g <= 1 on
Z^2. []

Lemma B and Lemma 4.2's boundary clause are what the reductions and Lemma 4.4 need besides (IR_q): reduction 1 uses
Lap g <= 1 off K, reduction 2 uses Lap g = 1 on dT and its translates, and Lemma 4.4 needs g superharmonic in its sense
(Lap g <= 1).

* **Annals Prop. 4.3.** The two reductions as fixed in `C1a_hessians.md` sec. 3 are:
  * X and X^C connected (the printed inequality is false pointwise, but the reduction is correct);
  * X^C inside one tile interior (complete).
  They reduce rigidity to exactly (IR_q): no nonempty Y in [1, q-1]^2 has Lap(g - 1_Y) <= 1 on Y. (S) with k = 1 is
  (IR_q). This replaces the false Claim (`C1a_followup.md` sec. 2), and needs no simple connectivity or
  boundary-meets-one-E_i hypothesis.
* **Annals Lemma 4.4** (complete proof; referee 5 sec. 4.1 rechecked it): rigidity gives maximality of g_pq.
* **(a2).** `C1a_hessians.md` sec. 2 turns maximality into (a2) for the Ford pieces (families 1-3). So **(a2) holds
  for all Ford circles, all q**, not only q <= 64.
* **Relation to L13's Route A.**
  * P2 (`C1a_repair.md` sec. 1) is Step A for k = 1 with q_1 > q_2. Step A extends it to chains and to q_1 < q_2.
  * P1 (least-solution form) and C1 (min representation) are not needed.
  * The round-2 reduction (Lemma I for e > d, L1 for e < d) is superseded. The Lemma I failure was the Iu vs Z
    artifact (sec. 0).
* **Not covered.** General (non-Ford) circles, i.e. Annals Lemma 10.5. Assigned to another line, not attempted here.
  Gasket circles of curvature <= 150 remain certified by `odometer_cert_general.py`.

## 5. Inputs and their status

| input | status |
|---|---|
| Annals Lemma 4.1 (recursive definition, closed form (B) on the outer two layers) | complete published proof; checked exactly for q <= 64 |
| Annals Lemma 4.2, first clause (Lap periodic; Lap = 1 on dT) | complete, explicit published proof (floor/ceil identities); used for Lemma B and reduction 2 |
| Lemma 4.2 values at arms, corners, m = 2 centre | **proved above, all q** (ceil identities + (*)) |
| Lap g_pq <= 1 on Z^2 (Lemma B) | **proved above, all q** (induction; used by reduction 1 and Lemma 4.4) |
| Lemmas W, E, N, P (geometry, intervals) | proved above |
| Dhar burning: order independence, monotonicity under freezing | standard (greatest valid set; valid sets closed under union) |
| Prop. 4.3 reductions; Lemma 4.4 | fixed / complete (`C1a_hessians.md` sec. 3; referee 4, referee 5, referee 7) |

## 6. Machine check (`repair/ford_repair_check.py 64`)

Exact integers. The tile comes from `ford_odometer_cert.py`'s Lemma 4.1 recursion (its log is preserved). The script
checks:
* **(L)** For all 1259 Ford tiles with 2 <= m <= 64:
  * the Farey relations;
  * Lap = 1 on every arm, 0 at both corners, -2 at the m = 2 centre (from the tile, via Lemma 4.1);
  * every neighbour value used in sec. 2.1, i.e. the piece formula with the parent's outer-layer closed form, agrees
    with the tile.
* **(W)**
  * The web, computed as int T minus the open piece interiors, equals Lemma W's list.
  * It also equals the set of points on >= 2 piece boundaries.
  * Points on exactly one piece boundary lie in another piece's interior.
* **(A)** Inside every Ford tile p/q <= 64, the induction is run literally. Every group arising at every level, 435,575
  chains in all, is checked for:
  * the chain step and single tile;
  * Lemma E (endpoints outside Z);
  * Lemma N (web points outside other copies);
  * Step A (burning Z with all piece interiors frozen leaves exactly F).
* **(B)**
  * The groups of sec. 3.2 cover all sub-pieces.
  * Different groups are separated (no overlap, no 4-adjacency).
* **(C)** Lemma 4.1 consistency asserted directly from the parents' tiles (all five prescriptions, every point of
  [0, m]^2, m <= 64), and Lap g <= 1 on int T (Lemma B).
* **Mutation controls.**
  * (i) Lowering Lap by 1 at one corner of each tile (3 <= q <= 12), with F frozen, makes Step A fail in 44/44 tiles.
    This is weak (referee 7, F2): a frozen corner can never burn at Lap -1, so it only confirms that the loop reads
    the Laplacian.
  * (ii) Referee 7's stronger control: no freezing, every chain with k >= 3 met in the recursion for q <= 40, Lap
    lowered by 1 at a corner of a middle copy. Z fails to burn in every such chain (count in the log).
* Result: PASS (`repair/ford_repair_check.log`, about 5.5 min).

Referee 5's `ford_chain.py` reports 689,687 clusters for q <= 64. The difference from my 435,575 is only the grouping:
* referee 5 groups sub-pieces by "interiors overlap or are 4-adjacent";
* I group by the classification of sec. 3.2. A classified group need not be adjacency-connected. For example, the pair
  E_3, E_4 with q_2 = q_1 + 1 has non-adjacent interiors, so it is one group for me and two clusters for referee 5.
  Both groupings are valid inputs to (S).

My script reimplements referee 5's grouping as a count-only recursion and gets **exactly 689,687**, which reconciles
the two numbers. Neither script imports the other.

## Note added by the orchestrator (2026-12-13): the last step can use Lemma BR'

(IR_q) is a statement about arbitrary subsets of [1, q-1]^2, so it plugs into Lemma BR'
(`analysis/recurrence/LEMMA_BR.md`, refereed by referee 8b, `docs/referee_8b.md` sec. 1(c)). (a2) for Ford circles then
needs only (IR_q), Annals Lemma 4.2's first clause, covering and web connectivity of the L_pq-translates of [0,q]^2
(elementary), and growth from the Lemma 4.1 translation rules. Annals Lemma 4.4, both Prop. 4.3 reductions and Lemma B
are no longer needed for (a2) (Lemma B stays an (a1) input).
