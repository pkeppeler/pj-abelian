# L21 R2: the upper bound Lap g_P <= 1, by local domination

Task (orchestrator, after referee 10, `docs/referee_10.md`): for every circle P of the band packing and every
x ∈ int T_P, Lap g_P(x) <= 1. The published route (Annals Lemma 10.3 via Lemma 10.2) is broken at k = 3, at
same-sign k = 2 and at k = 2 on ∂T_1^±. L24 owns the lower bound (R3); this file is the upper bound (R2) only.

Labels: [proved], [cited], [cert] as in `P1_single_tiles.md`. Status: **milestone 2.** Route A (secs. 2-3): reduction
to a domination property (D), [cert] but not proved. Route B (sec. 4): R3 + web lower bound + Mass Lemma ⟹ exact
pattern ⟹ R2; the Mass Lemma is proved here.

## 0. Summary

- The approach does not compute Lap g_P at all. It shows that near every vertex, g_P is the **minimum** of the
  "extended subodometers" of the pieces meeting there. A minimum of functions with Lap <= 1 has Lap <= 1 where the
  minimum is attained, so Lap g_P(x) <= 1 follows by induction on curvature.
- **Reduction (Theorem R2-red) [proved, given cited sec. 9/10 inputs]:** Lap g_C <= 1 on all of Z^2, for every
  C ∈ B, follows from the *domination property* (D) for every circle with c > 4, plus the base cases c = 1 and
  c = 4. This handles interior points and the web together, and it settles k <= 1 outright.
- **(D) is [cert] to c <= 1500 (all 4024 circles, 726,748 non-trivial points; `r2_dom_1500.log`).**
  Interior points satisfy the strongest form: every piece through x dominates. That also holds at the tile level:
  each subtile's extension is >= g_C on the whole footprint of T_C ([cert] c <= 200, all 1512 subtiles).
- **(D) is not proved.** The plan for it is in sec. 3.
- The argument gives only an upper bound, not the exact value, so it does not give R3.

## 1. Setting and cited inputs

- g_C: Annals' integer odometer for C (secs. 8-10, existence: Lemma 9.10 and sec. 10) [cited]. Lap g_C is
  Λ_C-periodic (Lemma 10.1) [cited; line-checked by L23].
- **Pieces.** The level-1 pieces are the non-degenerate subtiles S of the tiles T_C + λ, λ ∈ Λ_C. They cover the
  plane: every square lies in one of them, because T_C + Λ is a tiling (Thm 7.4) and each T_C is the union of its
  subtiles (Def. 7.1) [cited].
- **Restriction (sec. 9) [cited: Def. 9.3 (subodometers); proved in L23 REPORT sec. 3.2, row 1'; does not use (M)].** For a piece S of
  circle P placed by t (S = T_P + t), g_C on foot(S) equals g_P(· - t) plus an affine function with integer gradient.
  For P a unit circle (1, 1+2z), the tile odometer on one square extends to
  g_U(x) = (1+r) x_1(x_1-1)/2 - r x_2(x_2-1)/2 + m x_1x_2 (r = Re z, m = Im z), which has Lap g_U ≡ 1. Its twist m
  is the Def. 9.3 value (referee 10 erratum: Im z, not Im z / 2).
  [cert]: the affine fit exists for every piece used below (`r2_dom.py`, c <= 1500), and referee 10 checked
  19,484 subodometer translations and 2,864 unit twists to 1500 independently.
- **Extension.** For a piece S, g~_S := g_P(· - t) + (that affine function). It is defined on all of Z^2, agrees
  with g_C on foot(S), and Lap g~_S(x) = Lap g_P(x - t).

## 2. The reduction

**Domination property (D) for a circle C.** For every vertex x that lies in the interior of no piece, some piece S
with x ∈ foot(S) satisfies g_C(y) <= g~_S(y) for the four neighbours y of x.

**Theorem R2-red [proved, given sec. 1].** Suppose (D) holds for every circle with c > 4. Then Lap g_C <= 1 on all of
Z^2 for every C ∈ B with c >= 1. In particular R2 holds: Lap g_P(x) <= 1 for x ∈ int T_P.

*Proof.* Induction on c. Lines carry no squares and play no role (every square lies in a non-degenerate piece).
- **c = 1.** The pattern is Z^2-periodic with period sum c·tr(A_C) = 1, so Lap g_C ≡ 1. Equivalently, g_C = g_U up
  to affine terms. [proved]
- **c = 4.** The Ford/diamond circle with q = 2. Its odometer and Laplacian are explicit (Annals Lemmas 4.1
  `l.fordodo` and 4.2 `l.fordlap`) [cited]. One period has four vertex classes: the centre of the 2 x 2 tile, with
  Lap = -2, and three web classes with Lap = 1 (period sum 1 = c·tr A_C). So Lap g_4 <= 1. [cited] + [cert]
  (`r2_dom.py`, every vertex of foot(T_4)).
  (D) genuinely fails at four web points of this circle, where four unit pieces meet and none dominates. Lap = 1
  there anyway.
- **c > 4.** By periodicity, take x ∈ foot(T_C).
  - If x ∈ int S for a piece S (circle P, shift t), then N̄(x) ⊂ foot(S). So Lap g_C(x) = Lap g~_S(x) =
    Lap g_P(x - t) <= 1 by induction, since c_P < c. This covers every point with k <= 1.
  - Otherwise (D) gives a piece S with x ∈ foot(S), hence g_C(x) = g~_S(x), and g_C <= g~_S at the four
    neighbours. So
    Lap g_C(x) = Σ_y (g_C(y) - g_C(x)) <= Σ_y (g~_S(y) - g~_S(x)) = Lap g_P(x - t) <= 1.

  Here x - t can lie on the web of P, which is why the induction carries the statement on all of Z^2 and not only on
  tile interiors. ∎

So R2, and with it (a1) at every point (web included), reduces to (D). Annals Lemmas 10.2 and 10.3 are not used.

**Already closed:**
- every point interior to a level-1 piece (all k <= 1 points), given the sec. 9 restriction and induction;
- the base cases c = 1 and c = 4.

## 3. Evidence for (D), and the plan to prove it

### 3.1 Certificates (`r2_dom.py`; odometer from referee 10's toppling code, tiles from ref8)

`r2_dom.py 300` (`r2_dom_300.log`): PASS, 498 circles.

| points of foot(T_C), c <= 300 | count | (D) |
|---|---|---|
| interior to a piece (trivial) | 63,746 | - |
| interior, not in any piece interior (k >= 2) | 7,812 | every piece through x dominates ("D-all") at all 7,812 |
| web | 29,008 | D-all at 28,252, D-some at 752 more, fails at 4 (all c = 4, base case) |

Lap g_C <= 1 at every point checked.

`r2_dom.py 1500` (`r2_dom_1500.log`, 17 min): PASS, all 4024 circles.
- interior points that are not interior to a piece: 169,084, with D-all at every one;
- web points: 557,664, with D-all at 554,076 and D-some at the other 3,584. The only failures are the 4 base-case
  points at c = 4;
- points interior to a piece (trivial): 2,981,488.

Tile-level form [cert c <= 200, scratch test, to be committed as a script]: for every subtile S of T_C,
g~_S >= g_C on all of foot(T_C). That is, on foot(T_C), g_C = min over the six subtiles S of g~_S. It fails
globally (g~_S - g_C is an indefinite quadratic at large distance), so (D) is a genuinely local statement.

### 3.2 What (D) says, and the plan

(D) at x is a statement about the two or three pieces meeting at x. For pieces S ∋ x and S' with y ∈ foot(S') a
neighbour of x outside foot(S), it says

    g~_S(y) - g~_S(x) >= g_C(y) - g_C(x).

The left side is a difference of P's own odometer just outside the tile T_P + t, i.e. across the web of P's tiling,
where the neighbour is a translate of T_P. The right side is the same difference for the neighbouring piece S' that
actually sits there in C's decomposition. So (D) compares "the virtual neighbour of S in P's own tiling" with "the
actual neighbour of S in C's decomposition", one edge at a time.

Plan, in order:
1. Certify the **tile-level form** (TD): g~_S >= g_C on foot(T_C), for every subtile S, to c <= 1500. Do it with a
   second implementation as well (gtiles plus the L13/L20 least-action odometer `certodo.py`). If (TD) holds, it is
   the natural induction statement, since it is about whole tiles and is stable under the recursion.
2. Reduce (TD) to **pairwise** statements: for two subtiles S_a, S_b of T_C, g~_{S_a} >= g_C on foot(S_b). The
   relative positions of (S_a, S_b) are the six Def. 7.1/9.3 placements, i.e. the same and opposite subtile pairs.
   Each is a pair of tile odometers of tangent (or equal) parents at a fixed offset and slope difference.
3. Prove the pairwise statements by induction, decomposing S_b into its own subtiles (the double decomposition).
   Then g~_{S_a} >= g_C on foot(S_b) becomes statements about S_a's extension against the pieces of S_b, which are
   again pairwise statements one level down, for smaller circles. The base is unit pieces, where g_U is explicit.
   The cases where the Annals proof broke (k = 3, same-sign k = 2, k = 2 on ∂T_1^±) are exactly where several
   pieces meet. (D) only needs ONE dominating piece and makes no claim about the exact value, so those cases carry
   no extra difficulty here.
4. If step 3 stalls, fall back to a finite-type argument. (D) at x depends only on g restricted to N̄(x) and on the
   extensions, i.e. on boundary data of two or three tile odometers near a common vertex. Annals sec. 8's boundary
   strings encode exactly that data, which might make (D) a statement about finitely many string configurations.

Risk: step 3 is the substance and I do not have it yet. Expect it to be about as hard as Annals' own sec. 9
compatibility lemmas. It has one advantage over Lemma 10.2: the claim is an inequality that only needs one good
piece, not an exact value.

## 4. Route B: the lower bound forces the exact pattern (R3 + web lower bound ⟹ R2)

This route is independent of (D). It shows that the lower bound L24 is working on, together with the web lower bound,
already gives the exact Lemma 10.3 pattern, and hence R2. The new ingredient is a combinatorial **mass identity** for
the pattern, proved below by Euler's formula.

### 4.1 The pattern P_C

For C ∈ B with c > 1, P_C is the function on foot(T_C) given by:
- P_C = 1 on ∂T_C;
- at x ∈ int T_C with k(x) >= 2: P_C(x) = 3 - k(x) - 1[x = cent T_C];
- at the other interior points, x is interior to a non-degenerate subtile S (circle C_S, S = T_{C_S} + t), and
  P_C(x) = P_{C_S}(x - t).

Here k(x) is the number of non-degenerate subtiles whose footprint contains x. P_C is extended Λ_C-periodically.
Base: P ≡ 1 for unit circles.

Well defined [proved]:
- A point interior to a subtile S lies in the footprint of no other subtile, except its T_1 partner when T_1^± overlap.
  In that case it lies in int Q (Q = T_1^+ ∩ T_1^-), and both subtiles give P_{C_4} there, because Q is the same
  C_4-piece of both (K1, `P2_stepB.md`).
- So x interior to a subtile has k(x) <= 1, and the three clauses do not conflict.

P_C <= 1 everywhere, by induction (3 - k - 1[cent] <= 1 for k >= 2). This is the pattern of `gtiles.lap_pattern` and
`ref8_tiles.lap_pattern`.

### 4.2 Mass Lemma [proved, given the cited inputs listed in the proof]

**Mass Lemma.** For every C ∈ B with c >= 1: Σ_{x ∈ int T_C} (1 - P_C(x)) = c - 1. Equivalently, the sum of P_C over
one period of Λ_C is 1.

*Equivalence.* Λ_C has index c, so a period has c vertex classes. Interior vertices of T_C are pairwise inequivalent
(a translate of an interior vertex is interior to a different tile), and every other class meets ∂T_C, where P = 1.
So Σ_period P_C = c - Σ_{int T_C} (1 - P_C).

*Proof.* Induction on c. For c = 1, int T is empty.

For c > 1, let n be the number of non-degenerate subtiles, [Q] = 1 if T_1^± overlap (else 0),
W = int T_0 \ ∪_S int S, and c_0 = cent(T_0).
- Interior points of subtiles. The only vertices interior to two subtiles are those of int Q, where the values agree
  (4.1). By induction, applied to each subtile and to Q (a tile of C_4):
  Σ_{x ∈ ∪ int S} (1 - P) = Σ_S (c_S - 1) - [Q](c_4 - 1) = c - n + [Q].
  This uses |T_0| = Σ_S |S| - [Q]|Q|, since the only overlap is Q (K1), and |T_0| = c (Lemma 7.3 T1) [cited].
- Points of W. Here 1 - P = k - 2 + 1[x = c_0].
- So the claim is equivalent to
  (J)  Σ_{x ∈ W} (k(x) - 2) + 1[c_0 ∈ W] = n - 1 - [Q].
- The centre.
  - With overlap, c_0 ∈ int I(Q) (`P1_single_tiles.md`, Lemma P1-core Step 0; for c_4 = 1, Q is one square and c_0
    is its centre, not a vertex), so c_0 ∉ W.
  - Without overlap, c_0 is a vertex and lies in W. T_0 is 90°-symmetric (T2) [cited], so c_0 is a vertex or a
    square centre. A square centred at c_0 would be ρ-invariant and lie in a single subtile (no overlap). That subtile
    S would satisfy ρS ∩ S ≠ ∅, but ρS is S's partner, which S does not overlap. So c_0 is a vertex. It is interior to
    no subtile by the same argument, hence c_0 ∈ W.
  - So (J) is equivalent, in both cases, to the **junction count**
    (J')  Σ_{x ∈ W} (k(x) - 2) = n - 2.

*Proof of (J').* Regions:
- with overlap: A = T_1^+ \ Q, B = T_1^- \ Q, Q, and the other subtiles, so r = n + 1 regions;
- without overlap: the n subtiles.

The regions partition T_0 into pinch-free discs (P1 inputs (a)-(c), Fact 1). Let H be the plane graph of the lattice
edges whose two squares lie in different regions, or one in T_0 and one outside.

1. *Faces.* Each region's interior is an open disc containing no edge or vertex of H. A vertex all of whose four
   squares lie in one region has no H-edge. So the faces of H are the r region interiors and the outer face.
2. *H is connected.* Every region other than Q touches ∂T_0 (step 4), and ∂Q meets ∂A. So Euler gives
   V_H - E_H + r + 1 = 2, i.e. Σ_{v ∈ V_H} (deg_H v - 2) = 2r - 2.
3. *Degrees.*
   - For x ∈ W off foot(Q): the squares at x lie in k(x) regions, each forming one arc (pinch-free), so
     deg_H x = k(x).
   - For x ∈ W ∩ foot(Q), there are exactly two such points, the change vertices of P1 (P1 Lemma P1-core, and
     step 4 below puts them in int T_0). Around x the regions are Q, A, (possibly one other subtile), B, while
     the subtiles through x are T_1^+, T_1^- and that other subtile. So deg_H x = k(x) + 1.
   - At the other vertices of ∂Q (interior to T_1^+ or T_1^-, P1 Step 3): deg_H = 2.
   - There are no other H-vertices in int T_0. A vertex of int T_0 on H not in W is interior to some subtile, hence
     interior to T_1^± and on ∂Q.
   - Summing: Σ_W (k - 2) + 2[Q] + D = 2r - 2, where D = Σ_{v ∈ ∂T_0} (deg_H v - 2).
4. *Boundary.*
   - (i) foot(Q) ⊂ int T_0: in the general case by Claim `c.isolatetwin` (vertex form, its exception being vacuous,
     referee 9 F4) [cited]; for Ford and diamond by the shape lemmas [proved].
   - (ii) Every region R ≠ Q has a square with a vertex on ∂T_0: G3 for single tiles (referee 8 sec. 6, from T1), plus
     (i) for R = A, B.
   - (iii) Each such R occupies exactly one run of the cyclic sequence of T_0-squares met when walking around ∂T_0.
     Suppose R occupies two runs, separated on both sides by squares u_1, u_2 ∉ R. An edge path in R between squares of
     the two runs, closed off by half-segments to boundary vertices v_1, v_2 of those squares, is a crosscut of the disc
     I(T_0). It separates u_1 from u_2. Its interior points are centres of R-squares or midpoints of R-R edges, which no
     edge path in T_0 \ R passes through. So T_0 \ R is not edge-connected. But T_0 \ R is a tile: Lemma 7.3 T1 for
     R = T_i^± [cited]; for R = A, B the overlapping-index version T_0 \ (T_1^+ \ Q_4^-), which Annals' proof of T1
     gives (referee 9 sec. 2) [cited]; for Ford and diamond by the shape lemmas. Contradiction.
   - deg_H v - 2 at a boundary vertex is the number of region changes among the T_0-squares at v. Hence D = the number
     of runs = the number of regions other than Q = n.
5. So Σ_W (k - 2) = 2r - 2 - 2[Q] - n = 2(n + [Q]) - 2 - 2[Q] - n = n - 2. ∎

[cert] (`mass_check.py`, both backends, all circles with c <= 1500): the identity itself (M0), the junction count
(M1), the degree facts (E1), foot(Q) ⊂ int T_0 (E2), D = n (E3), and the Euler count (E4).
Logs `mass_check_gtiles_1500.log`, `mass_check_ref8_1500.log`: PASS for all 4024 circles in both backends
(n = 4: 898 circles, n = 6: 3126; overlap in 3752).

### 4.3 Theorem R2-B

**Theorem R2-B [proved, given the hypotheses].** Suppose that, for every C ∈ B with c > 1:
- (LB1) Lap g_C(x) >= 3 - k(x) - 1[x = cent T_C] at every x ∈ int T_C with k(x) >= 2. This is L24's R3, the lower
  half of Lemma 10.3.
- (LB2) Lap g_C >= 1 on ∂T_C. This is the web lower bound, input (W1) of the Lemma BR' reduction (`P3_chains.md`
  sec. 4, item 6).

Suppose also the cited inputs:
- the sec. 9 restriction (g_C on foot(S) is g_{C_S}(· - t) plus affine, for every subtile S);
- the quasi-periodicity g_C(x + λ) = g_C(x) + x·A_C λ + g_C(λ) for λ ∈ Λ_C (Annals (1.5) / Lemma 10.1; L23
  line-checked 10.1);
- Thm 7.4, Lemma 7.3, and the inputs of the Mass Lemma.

Then Lap g_C = P_C on all of Z^2, for every C ∈ B. In particular Lap g_C <= 1 everywhere (R2 and (a1)), and the
statement of Lemma 10.3 holds.

*Proof.* Induction on c. For c = 1, Lap g_C ≡ 1 = P_C, by quasi-periodicity with Λ = Z^2 and c·tr A_C = 1. Let c > 1.
- **Lap g_C >= P_C pointwise.** On ∂T_C, by (LB2). At k >= 2 points, by (LB1). At an x interior to a subtile S (shift
  t): N̄(x) ⊂ foot(S), so Lap g_C(x) = Lap g_{C_S}(x - t) by the restriction, = P_{C_S}(x - t) by induction (exact),
  = P_C(x) by definition. Both sides are Λ_C-periodic (Lemma 10.1), so the inequality holds everywhere.
- **Equal sums.** Put h = g_C - q_{A_C}, with q_A(x) = x^t A x / 2 and Lap q_A ≡ tr A_C = 1/c. Quasi-periodicity gives
  h(x + λ) - h(x) = g_C(λ) - q_A(λ), independent of x and additive in λ. So h is a Λ-periodic function plus a linear
  function, and Σ_period Lap h = 0. Hence Σ_period Lap g_C = c·tr A_C = 1. By the Mass Lemma, Σ_period P_C = 1.
- A nonnegative periodic function with zero sum over a period vanishes, so Lap g_C = P_C. Since P_C <= 1, R2
  follows. ∎

**Consequences.**
- R2 is a corollary of R3 together with the web lower bound (LB2). LB2 is already an input of (a2).
- With route B, the lower and upper halves of the main theorem need the same two Laplacian inputs, (LB1) and (LB2),
  plus the exact restriction at k <= 1 points.
- If L24 proves (LB1) and (LB2), the full Lemma 10.3 statement follows for every circle. Route A (sec. 2-3,
  domination) then becomes a cross-check rather than a necessity.
