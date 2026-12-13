# L27 M1 on (A2): does the string closed form give g on a tile's boundary layer, and dev at junctions?

**Status note (after L24 LAP.md sec. 8.8).** L24 proved (A2) from (A1) + FD-SG + N <= 1 + the junction chain statement
(JC), which L21 owns. (A2') below is a **backup route**.
- Proved: the identity dev(A) = G_{V'}(y) - G_V(y) (sec. 4), and the arc-end steps (sec. 1).
- [cert]: D = δ_y or (z - x)·e on s_B, and dev(A) = 1, at all 1,152 junctions to c = 300.
- Open: D(y) <= 1 via the two towers (B's tower against the tower of A's ghost neighbour N).
- Not covered: the c4 = 0 centre.

Task (orchestrator, after the L27 strings work). At a junction x ∈ U + Λ, with e = y - x:

    dev(U) = G_U(y) - G_V(y) = (A_U)_ee - Δ_ee g(x) <= 1 - N_{A→U}(x, y),

to be proved from piece data only, never from Lap g at U + Λ. Question: does STRINGS.md's closed form give a closed
form for g on the boundary layer of a general tile, and from it dev(U) as a floor/ceiling expression, generalising
L24's Ford computation (LAP.md sec. 8.5)?

Labels: [proved], [cert] (script, range, log), [open]. Script: `boundary_check.py K` (log `boundary_check_300.log`).
It reuses L24's `l24common.py` builders, which wrap L23's literal Def. 9.3 implementation.

## 0. Answer (milestone 1)

1. **Positions: yes. Values: no single floor formula. And (A2) doesn't need one.**
   - The closed form gives which parent tiles make up each boundary arc, in closed form, including the first and
     last steps at the arc ends (sec. 1) [proved].
   - Values of g on the arc are a translated parent odometer g_{C_i} evaluated on the boundary layer of the C_i
     tiles. That is a recursion over the whole Apollonian descent (sec. 2).
   - L24's Ford floors don't come from strings. They come from Lemma 4.1's explicit outer layer (a line parent).
     I found no generic analogue [open; no claim].
2. **The junction isn't a boundary-layer or corner phenomenon of A's tile** [cert, all 1,152 junctions to c = 300].
   - In A's own global tiling (the tiling of A's circle, transported by A's placement), x is an ordinary point of
     the arc between A's tile and exactly one neighbouring tile. It is never a triple point of that tiling.
   - Both squares s_B, s_C across the seam lie in that one neighbour tile.
   - So the corner data, where string closed forms are simplest, is not where junctions sit.
3. **A count-free reformulation (A2'), [proved] identity, [cert] values.** dev(A) = G_{V'}(y) - G_V(y), where:
   - V' is the unit piece of A's own global tiling containing s_B, which lies outside A;
   - V is the unit piece of the C0 tiling containing s_B.

   No Ford count N_{A→U} appears. Both quadratics come from piece data only: C0's Def. 9.3 recursion for V, and A's
   placement plus the tiling of A's circle (a smaller circle) for V'. On the four corners of s_B the difference
   D = G_{V'} - G_V is either δ_y (V, V' different unit circles: 1,124 per side) or the affine (z - x)·e (same unit
   circle: 28 per side). So dev(A) = 1 at every junction to c = 300. Proving D(y) <= 1 from the two towers is [open].

## 1. What the string closed form gives: the arc combinatorics [proved]

By Lemma 9.7 (L23, symbolic for i = 1, 2, 3) the C_i part of ∂T_C is covered by the C_i boundary string R_i^-, …,
R_i^+ of C_i tiles (iterated subtiles of T_C in the interior, by L23's "proper ancestors"). STRINGS.md (U) and its
Corollary give the string in closed form.
- In the C_i lattice, with the rotation normal form d = R_i^+ - R_i^- = (p, q), p > q >= 0, the tile centres are
  P_k = R_i^- + (k, ⌈qk/p⌉) for 0 <= k <= p.
- Equivalently, they are the lattice points with 0 <= cross(d, P - R_i^-) <= m - 1 and
  0 <= cross(P - R_i^-, e*) <= cross(d, e*).

**Arc ends [proved].** If q >= 1, the first step is P_1 - P_0 = e3 = (1,1) and the last step is P_p - P_{p-1} = e1 =
(1,0), because ⌈q/p⌉ = 1 and ⌈q(p-1)/p⌉ = q - ⌊q/p⌋ = q. Coordinate-free:
- the string leaves R_i^- along the edge vector immediately counterclockwise of d;
- it enters R_i^+ along the edge vector immediately clockwise of d.

If q = 0 every step is e1. So the tile neighbourhood of each arc end is fixed by the direction sector of d alone,
independently of the string's length.

These are tile-level (lattice Λ_{C_i}) facts. They say which C_i tiles border the arc, not what g is at the points
of Z^2 just outside it.

## 2. Why this does not become a floor formula for g [analysis; no theorem claimed]

- On the C_i arc away from its ends, the string tiles are C_i pieces, consecutive ones C_i-lattice neighbours. By
  Lemma 0 (LAP.md sec. 1) and (M) (Moreover clause of Lemma 9.8, with its N̄ hypothesis), g agrees near the arc with
  one chain extension G'_i(z) = g_{C_i}(z - t) + α·z + b.
- A point z just outside T_C on that arc lies on the boundary of a C_i tile of the neighbouring tile. So
  g(z) = g_{C_i}(z - t) + affine, with z - t in the boundary layer of a C_i tile.
- So "g on the boundary layer of T_C" is determined by "g_{C_i} on the boundary layers of the C_i tiles" for the
  three parents, plus Def. 9.3 affine offsets, plus the arc combinatorics of sec. 1. Unrolled, this is a sum over
  the descent tree.
- For Ford tiles one parent is a line. Then the recursion is the Euclidean algorithm on p/q, and Lemma 4.1 gives
  the sum in closed form (g = ⌈p x1 x2/q⌉ on the outer layers). That is the source of B, L, U, R in LAP.md sec. 8.5.
- For three genuine circle parents I see no reason for a single floor or ceiling expression. The string lengths
  vary along the descent, and each string tile contributes its own boundary layer.
- I did not prove that no closed form exists. Status [open]. But sec. 3 shows (A2) doesn't need it.

## 3. Where the junction sits in A's own tiling [cert]

`boundary_check.py 300` (log `boundary_check_300.log`, 25 s) covers every generic C0 with c <= 300 and every
top-level junction x of T0 (k = 3: subtiles A owning two squares at x, B and C one each, y = x + e across the B|C
seam): 1,152 junctions, the same count as L24's `k3pair_circ.py 300`. The script builds A's world: the canonical tile
of A's circle C_A, its six Lemma 10.1 neighbours and all their hierarchies, transported by A's placement
(t_A, α_A, b_A). Then G_{T_{C_A}} transported = G_A, and every A-world piece agrees with G_A on its footprint.

| statement | count |
|---|---|
| dev(A) = G_A(y) - g(y) = 1 | 1,152 of 1,152 |
| level-0 tiles of A's world owning the four squares at x: exactly 2 (A's tile owns A's two squares, one neighbour tile owns s_B and s_C) | 1,152 of 1,152 |
| A's two squares lie in one subtile of A, in A's world | 736 |
| A's two squares lie in two subtiles of A ({T_1^+, T_3^+} or {T_2^+, T_1^+}: 104 each; {T_1^-, T_2^-} or {T_1^-, T_3^-}: 68 each; {T_2^-, T_1^-} or {T_3^-, T_1^-}: 36 each) | 416 |
| depth-1 A-world piece owning s_B (a subtile of the neighbour tile) has the same circle as B, with G difference affine | 0 |

Readings.
- **x is not a corner of A's tiling.** In C0 the seam B|C ends at x on ∂A. In A's world there is no tile-level seam
  at x: s_B and s_C belong to the same neighbour tile N = T_{C_A} + λ. So dev(A) measures how C0's two subtiles B, C
  differ from A's ghost neighbour N at one point.
- **The mismatch is not visible at depth 1.** B and the A-world piece at s_B are never the same circle with an
  affine difference. They only become comparable at unit level (sec. 4).
- The 416 split cases are seam ends of A's own decomposition at x. They are the levels where L24's tower count
  N_{A→U} can increase.

## 4. (A2'): a reformulation with no Ford count

**Lemma (identity) [proved].** Let s_B be B's square on the edge xy. Let V' be any piece of A's world, and V any
piece of the C0 world, with s_B ⊆ T(V') and s_B ⊆ T(V). Then

    dev(A) = G_A(y) - g(y) = G_{V'}(y) - G_V(y).

*Proof.*
- y is a corner of s_B, so y ∈ T(V') ∩ T(V).
- Every piece of a circle's global tiling carries the restriction of that circle's global odometer (Def. 9.3 and
  Lemma 9.4 [cited], affinely transported). So G_{V'} = (transported g_{C_A}) = G_A on T(V').
- Likewise G_V = g on T(V). ∎

**Consequence.** Take V', V to be the unit pieces at s_B. Then (A2) at the top-level junctions is equivalent to

    (A2')  D(y) <= 1, where D = G_{V'} - G_V.

Here G_{V'} and G_V are integer quadratics with unit Hessians. G_V comes from C0's Def. 9.3 recursion along B's
tower. G_{V'} comes from A's placement, then the Lemma 10.1 placement of the neighbour N in the tiling of C_A, then
N's tower.
- Every input is piece data. The only odometer-level facts are about C_A, a smaller circle, which the induction
  H(c) may assume.
- Lap g at U + Λ for C0 is never used, so the non-circularity requirement of LAP.md sec. 8.6 is met.
- Unlike UL2 there is no N_{A→U} term: y lies in V', so no tower correction is needed.

**[cert] shape of D on s_B** (`boundary_check.py 300`, per side B and C). Corners x, x + f (on ∂A), y, y + f:

| V vs V' | D at (x, x+f, y, y+f) | count per side |
|---|---|---|
| different unit circles | (0, 0, 1, 0), i.e. D = δ_y | 1,124 |
| same unit circle | (0, 0, 1, 1), i.e. D = (z - x)·e, affine | 28 |

D(x) = D(x+f) = 0 is automatic: x and x + f lie in T(A). D(y + f) = 0 or 1 and D(y) = 1 are the content.

**[open]** Prove D(y) <= 1 for (A2') from the two towers. A natural route is to compare B's tower with N's tower.
They are towers of different circles, both bordering A along the same arc. Their meeting point is the chain of the
C_k string of A (sec. 2) at the level where it first separates s_B from A's squares. I have not done this.

**Not covered.** The c4 = 0 centre (also in U) is not in the script's junction loop. [open]

## 5. Status

| item | status |
|---|---|
| string closed form gives the arc tile positions, and the arc-end steps (CCW/CW neighbours of d) | [proved] |
| floor or ceiling closed form for g on a generic boundary layer | [open]; the recursion over parents is the obstruction; Ford is special via Lemma 4.1 |
| junctions are ordinary two-tile arc points in A's own tiling (never corners) | [cert] 1,152/1,152, c <= 300 |
| identity dev(A) = G_{V'}(y) - G_V(y) for pieces of the two worlds at s_B | [proved] |
| D = δ_y or (z - x)·e on s_B; dev(A) = 1 | [cert] c <= 300 |
| (A2') D(y) <= 1 from piece data | [open] |
| c4 = 0 centre | [open], not checked here |

## 6. Addendum after L24 sec. 8.7 (target now dev(U) = 0, i.e. G_U(y) = G_V(y)): two negative tests [cert]

Two mechanisms tested here would have explained cheaply why the long branches cancel. Neither is generally true.

1. **Unit extension across an edge is not generally exact.** `unitnb_check.py 150` (log `unitnb_check_150.log`)
   tests every unit square s of T0 and each of its four edge-neighbour squares s2. For a unit piece p owning s, it
   records G_p - g at the two far corners of s2. Both are 0 in only 12,488 of 46,912 cases. The pattern (0, 1) is the
   most common, at 18,352.
   - So G_U(y) = g(y) at junctions is not an instance of a local unit compatibility rule.
   - It is specific to the junction configuration.
2. **The parent-string chain holds only sometimes.** `chain_check.py 150` (log `chain_check_150.log`) asks, at each
   top-level junction and side X ∈ {B, C}, whether some piece of A of X's circle, adjacent to s_X at x, has the same
   global extension as X. If so, X continues A's boundary string as a chain (Lemma 0).
   - Yes: 84 of 352.
   - A piece of X's circle exists but its extension differs from X's: 132.
   - No piece of X's circle in A at x: 136.

   So in most cases g across the junction isn't one chain extension of a parent of A's circle. The boundary-string
   picture of sec. 2 doesn't extend across the seam end, which is consistent with sec. 3's finding that the
   mismatch first appears at unit level.

Together with L21's orientation finding (D is not a function of the label towers alone; adding the orientation
classes removes all conflicts), this points to a proof of dev(U) = 0 that tracks:
- the frame (orientation) along both branches;
- a local invariant of bounded size, such as L24's (z_U, z_V, c_U, c_V, e) key;

rather than the values of g on the boundary layer. That's the same shape as L23's mediant invariant for (CROSS):
a state carried down the Stern-Brocot descent that stays in a finite set. I did not construct it. [open]
