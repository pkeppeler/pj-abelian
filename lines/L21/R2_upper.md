# L21 R2: the upper bound Lap g_P <= 1, by local domination

Task (orchestrator, after referee 10, `docs/referee_10.md`): for every circle P of the band packing and every
x ∈ int T_P, Lap g_P(x) <= 1. The published route (Annals Lemma 10.3 via Lemma 10.2) is broken at k = 3, at
same-sign k = 2 and at k = 2 on ∂T_1^±. L24 owns the lower bound (R3); this file is the upper bound (R2) only.

Labels: [proved], [cited], [cert] as in `P1_single_tiles.md`. Status: **milestone 1, plan and reduction.**

## 0. Summary

- The approach does not compute Lap g_P at all. It shows that near every vertex, g_P is the **minimum** of the
  "extended subodometers" of the pieces meeting there. A minimum of functions with Lap <= 1 has Lap <= 1 where the
  minimum is attained, so Lap g_P(x) <= 1 follows by induction on curvature.
- **Reduction (Theorem R2-red) [proved, given cited sec. 9/10 inputs]:** Lap g_C <= 1 on all of Z^2, for every
  C ∈ B, follows from the *domination property* (D) for every circle with c > 4, plus the base cases c = 1 and
  c = 4. This handles interior points and the web together, and it settles k <= 1 outright.
- **(D) is [cert] to c <= 300 (all 498 circles, 36,820 non-trivial points). The c <= 1500 run is in progress.**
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
- **Restriction (sec. 9) [cited; L23: Lemma 9.5's "Moreover" holds with one added hypothesis].** For a piece S of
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

Lap g_C <= 1 at every point checked. The `r2_dom.py 1500` run is in progress; its log will be committed.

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
