# L27: the generic-level side of Ω(C): joint sets of boundary strings, and the (W2) condition

Assignment (orchestrator, L21 split; L21 owns clause (T7) of the Lemma 7.3 induction):
- (a) the **joint set** of a C_i string on ∂T in closed form: the boundary vertices between consecutive string tiles;
- (b) the unique-direction (W2) condition at generic levels, as `ct_predict` needs it.

Labels: [proved], [cited], [cert]. Script `joints.py K` (logs `joints_300.log`, `joints_600.log`), reusing
`corner_tower.py`'s `ct_string`, `ct_edges`, `ct_tile_at`.

## 1. Setting
T is the canonical tile of a generic circle C. Fix u ∈ {±v_i0}, a neighbour direction with parent C_i (c_i >= 1),
T' = T + u, and π = T ∩ T' (vertex set). Doubled centroids D_± = D_T + u ± iu are those of the string end tiles R^∓
(Lemma 9.7 / e.rioffset). Let:
- ℛ = P_0, …, P_p be the string D_- → D_+ (T's side), and 𝒮 the string D_+ → D_- (T''s side), both in the
  lattice-adjacency graph of Λ_{C_i} (edges ±vi0(C_i); for units ±1, ±i, ±δ with the invariant unit_diag);
- the crossed faces be the triangles of that graph met by the open segment (D_-, D_+).

## 2. (a) The joint set [proved; cert]

**Faces in closed form.**
- Rotate to STRINGS.md's normal form: d = (p, q), p > q >= 0, P_k = P_0 + (k, ⌈qk/p⌉).
- The crossed face on the right of the ℛ-edge (P_k, P_{k+1}) is:

      F_k = {P_k, P_{k+1}, P_k - e2}   if P_{k+1} - P_k = e1  (⌈q(k+1)/p⌉ = ⌈qk/p⌉),
      F_k = {P_k, P_{k+1}, P_k + e1}   if P_{k+1} - P_k = e3.

  These are the two triangles of G below the edge. The third vertex is strictly right:
  - D(P_k - e2) = D(P_k) - p < 0;
  - in the e3 case D(P_k) <= q - 1, so D(P_k + e1) = D(P_k) - q < 0.

  So it is a tile of 𝒮 or an end tile.
- The faces on the left of 𝒮-edges are the images of these under the half-turn about the segment's midpoint, which
  exchanges the two strings.

**ρ in closed form.** For a face F = {X, X + a, X + b}, the three tiles of the C_i tiling meet in exactly one vertex
ρ(F):
- for c_i > 1 by Thm 7.4 / T3 [cited]: no vertex lies in four tiles, and touching triples have one common vertex;
- for units by UPRIME.md (G).

By translation invariance of the tiling, ρ(F) = cent(X) + κ_{C_i}(a, b), with κ depending only on the circle and the
face type (a, b). So:

    J_u := { ρ(F) : F crossed } = { cent(P_k) + κ(step_k, across_k) : 0 <= k < p } ∪ (the 𝒮-side faces, by the half-turn),

with step_k ∈ {e1, e3} read off ⌈q(k+1)/p⌉ - ⌈qk/p⌉. Mapped back by the rotation R^j, κ is the canonical C_i tile's
corner offset for that face type.

**Theorem (joint set) [proved given the inputs of L25 Lemma S (c_i > 1), UPRIME.md (c_i = 1), and (PA)].** J_u is
exactly the set of vertices of π at which the owner of T's square, or of T''s square, among the C_i string tiles
changes, together with the two endpoints of π.

*Proof.*
- The face walk ω (Lemma S's proof; UPRIME.md sec. 1; L23 10.11 R14-7) runs along π from ρ(F^0) to ρ(F^last) and
  covers π.
- Between two consecutive ρ's it runs along R^l ∩ S^m for one crossed pair. So on that stretch the owners on both
  sides are fixed: no owner change at interior vertices of R^l ∩ S^m. Lemma C2 says only R^l and S^m own squares
  there.
- At ρ(F) three tiles meet, two from one string. So the owner on that side changes there, or ρ(F) is an endpoint of
  π: F^0 and F^last contain R^∓, which own no square of T ∪ T'. ∎

**[cert]** `joints.py` (logs `joints_300.log`, `joints_600.log`), all generic C <= 600, all six directions:

| check | to 600 |
|---|---|
| J1: for every crossed face the three footprints share exactly one vertex, and it lies on π | 59,744 / 59,744 |
| J2: J_u = owner-change vertices of π plus its two endpoints | 5,040 / 5,040 directions |
| J3: κ depends only on (circle, face type) | 2,492 face types, no conflict |

## 3. (b) The (W2) condition at generic levels [proved given the same inputs; cert]

**Theorem.** A vertex x ∈ ∂T is a triple point of T's world iff x is an **arc end**, i.e. an endpoint of some π_u.
These are ρ(F^0) and ρ(F^last) of the six directions. In closed form, with the arc-end steps (BOUNDARY.md sec. 1):
- ρ(F^0) = cent(R^-) + κ(e3, e1);
- ρ(F^last) = cent(P_{p-1}) + κ(e1, -e2), in normal form with q >= 1. For q = 0 every step is e1, and both ends use
  κ(e1, -e2).

So the (W2) condition that `ct_predict` needs at a generic level, "exactly one neighbour translate owns the other
squares at x", is

    (W2_g)  x ∉ { ρ(F^0_u), ρ(F^last_u) : u one of T's six neighbour directions }.

*Proof.*
- If x ∈ ∂T is not an endpoint of any π_u, it is an interior vertex of the touching path T ∩ T' for each neighbour T'
  it lies on. By Lemma C2 only T and that T' own squares there: a two-tile point.
- Conversely, an endpoint of π_u is the common vertex of the touching triple (R^∓, T, T') (L25 Lemma S's proof; T4),
  so three level-0 tiles meet there. ∎

**[cert]** B1 (`joints.py 600`): at every boundary vertex of every generic tile, "triple point ⟺ arc end",
79,072 / 79,072.

## 4. Use
- **For L21's (T7).** The joint sets J_u, and in particular the arc ends, are explicit: closed-form string positions
  plus per-type κ. (T7) is the statement that T4/T5 common vertices avoid them at the relevant levels. With L23's P4
  table (ρ per face), κ can be read from the table instead of from footprints.
- **For ct_predict.** (W2_g) is the precondition at each generic level, and it is now a membership test in an
  explicit finite set.
- **For (P)-D-entry.** The Diamond-slot case of (T7): a junction of T0 is never a split tip of a Diamond subtile.
  It uses the same objects, with the Diamond tips of W2.md sec. 7 in place of J_u. When L23's P4 table lands I will
  use its ρ's for the junction positions in the child's frame.

## 5. Dependency ledger (status and commit of every input cited above)

| input | statement | status | where / commit |
|---|---|---|---|
| L25 Lemma S | at a two-tile point of T0 \| T0' (c_i > 1), every C_i tile owning a square is an interior string tile, one L\*-class; the face walk covers π | [proved mod cited Annals 8.1, 8.2, 9.7, 9.8, Thm 7.4] | lines/L25/CHAINS.md sec. 4.2; latest revision 44db0ce |
| L25 Lemma C2 | interior vertices of a touching path are owned by the two tiles only | [proved] | CHAINS.md sec. 1; 44db0ce |
| UPRIME (G) | faces of the unit graph with diagonal δ have a unique common vertex ρ | [proved] | lines/L27/UPRIME.md sec. 1; b3b4bc8 (invariant δ: fbdb4ee) |
| (PA) | interior string tiles are iterated subtiles (c_i > 1) | [proved given 8.1 concatenation] | L23 REPORT 9.4 (05a6de8); 8.1 concatenation by L23 10.7 + L27 STRINGS.md |
| (PA_1) | the same at c_i = 1, with the invariant δ | [proved under δ; cert 600] | L23 REPORT 10.15(4) (82c66b7) |
| 9.7 / DEC slopes | string offsets and slopes | [proved, symbolic] | L23 REPORT 9.4 (05a6de8) |
| 1 - i slope step | consecutive unit string tiles are L\* | [proved], two proofs | L27 UPRIME.md sec. 5 (c7562d4); L23 REPORT 10.15(1) (82c66b7) |
| Thm 7.4 / T3 / T4 | touching graph triangular; no vertex in four tiles (c > 1); touching triples | [cited, Annals] | L23 REPORT secs. 5, 7 |
| STRINGS (U), (F), Corollary | string closed form | [proved; refereed R14 PASS] | lines/L27/STRINGS.md (dd04697 ff.) |
