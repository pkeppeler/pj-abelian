# L20: maximality for general circles (toward a repair of Annals Lemma 10.5)

Brief: `docs/lines.md`, section L20. Background:
- `docs/referee_5.md`: the Prop. 4.3 Claim is false; referee 5 repairs the Ford case by chain induction (sec. 3);
- `lines/L13/C1a_*.md`.

Source: LPS, *The Apollonian structure of integer superharmonic matrices*, Ann. of Math. 186 (2017), arXiv 1309.3267
v4 ("Annals"), read from the arXiv LaTeX. Numbering, counted from the source's \section commands (theorem counters
are shared within a section):
- sec. 4: Ford circles (Prop. 4.3, Lemma 4.4);
- sec. 5: lattice vectors (Lemma 5.1, the lattice rules; Lemma 5.2, Λ ⊂ L);
- sec. 6: the topological Lemma 6.1;
- sec. 7: tiles (Def. 7.1; Lemma 7.2, prototiles; Lemma 7.3, tile topology; Thm 7.4);
- sec. 8: boundary strings;
- sec. 9: tile odometers;
- sec. 10: global odometers (Lemma 10.1, periodic; Lemma 10.2, web; Lemma 10.3, interior Laplacian; Remark 10.4;
  Lemma 10.5, maximality; Thm 10.6, L_C = Λ_C).

This agrees with the brief.
Labels:
- [proved]: proof written here, complete;
- [cert]: exact computation, script named;
- [conj]: conjectured;
- [cited]: taken from Annals without line-checking.

## 0. Summary

1. **Tiles work** [cert]. `gtiles.py` reimplements, independently:
   - Annals sec. 5 (the Descartes forest and the vectors v(C, C'));
   - Def. 7.1 (T_0 = the union of the six T_i^±);
   - the Lemma 10.3 recursion for Lap g_C on the tile interior.

   For **all 1228 circles of B with 1 < c <= 600 in one vertical period** (358 Ford, 870 non-Ford), all of the
   following hold (`crosscheck.py 600`):
   - the tile is a 90°-symmetric disc of area c, and T_C + Λ_C is a tiling (`build_all`, all 4024 circles to
     c = 1500);
   - Λ_C = L_C;
   - the Laplacian pattern equals, up to translation, the Laplacian of the independent integer odometer of
     `lines/L13/odometer_cert_general.py`.

   This covers all 435 L13 gasket circles with c <= 600.
2. **Referee 5's chain induction, run literally on general tiles, passes** [cert]: `chain.py 1500`, all 4024 circles
   with c <= 1500, 945,852 clusters, chains up to 36 copies. chain.py groups sub-pieces by "interiors overlap or are
   4-adjacent", as in referee 5's ford_chain.py. Its clusters are therefore not those of Theorem R, which groups by
   shared squares (`stepA.py`: 678,144 clusters).
3. **The Ford proof of Step A does not transfer** [cert, counterexample]. Referee 5's argument (arms burn from anchored
   endpoints, then corners, in one round) fails already for the single Diamond tile c = 12 (sec. 3.1).
4. **A general Step A lemma (Lemma A) is proved** [proved]. It replaces "arms and corners" by a planar forest argument
   and needs six hypotheses G0-G5 on each cluster. Step B (the induction over clusters) then follows with no further
   input (Theorem R, sec. 2).
5. **G0-G5 hold on every cluster of every circle with c <= 1500** [cert]: `stepA.py 1500`, 4024 circles (898 Ford,
   3126 non-Ford), 678,144 clusters. The Step B classification of clusters into chains holds there too (sec. 4).
   - G1 [proved].
   - G4 is reduced to a local overlap statement.
   - **G2, G3, G5 are not proved in general.** They are statements about the layout of chains of tiles. They are the
     remaining gap, and sec. 5 gives the next candidate.
6. **Consequence now:** (a2) holds for every circle of B with c <= 600 by a tile-based certificate (sec. 6.2)
   [cert] (`crosscheck.py 600`: PASS, 1228 circles). Previously this was c <= 150.
   For general c, (a2) still rests on the Annals proof, which has the gap.

**Verdict.** The chain induction is the right scheme for general circles: it passes every test. Its Step A has a
clean general proof *given* three topological properties of chains (G2, G3, G5), which hold in every case computed.
The general proof of those properties is not done. What remains is no longer a burning question; it is a question
about how copies of Annals tiles sit in a chain, the same kind of statement Annals Lemma 7.3 proves for a single tile.

## 1. Implementation (step 2)

* **Descartes forest** (Annals sec. 5). Start from ((1,1); (1,1+2i), (0,1), (0,-1)) with v(C3,C2) = 0,
  v(C2,C1) = 1, v(C1,C3) = -1. The successor rule is v(C2,C0) = v(C2,C1) - i v(C3,C2),
  v(C0,C3) = v(C1,C3) + i v(C3,C2). The child's vectors are v_{i0} from Lemma 5.1(b). Each circle with c > 1 between
  the unit circles centred 1 and 1+2i appears exactly once (asserted), with its youngest parent in position 1.
* **Tiles** (Def. 7.1). T_0 is the union of T_i^±, translates of the parents' tiles with centroids
  ±(v_kj - i v_kj)/2. Lines give empty tiles; unit circles give one square. Coordinates are doubled, so all centroids
  are integers.
  - Checked for each circle: |T| = c; T is a disc; rot90(T) = T; the squares lie on one grid; Λ ⊂ L_C and
    |det Λ| = c; squares of T pairwise distinct mod Λ (so T + Λ is a tiling).
  - This is Lemma 7.2 / Thm 7.4 for these circles [cert].
* **Laplacian** (Lemma 10.3 recursion).
  - At a point of int T_0 on k >= 2 subtile boundaries: Lap = 3 - k - 1[centre].
  - Otherwise (k <= 1) the point is interior to a subtile, and Lap is that subtile's value (asserted unique where
    T_1^± overlap). This rule is not Lemma 10.3, which covers only k >= 2. It comes from the sec. 9 decomposition: each
    subtile carries a restriction of g_C up to an affine term, so Lap g_C equals the subtile odometer's Laplacian at
    the subtile's interior points.
  - Convention: k counts only non-degenerate subtiles. Degenerate subtiles (empty tiles of lines, footprint one point)
    are ignored. With this convention the pattern matches the integer odometer for every circle with c <= 600
    (cross-check below).
  - On ∂T_0: Lap = 1 (Lemma 10.2).
* **Cross-check** (`crosscheck.py`, log `crosscheck.log`). For every circle, the pattern is well defined on
  Z^2/Λ_C. That gives Λ_C = L_C, since the stabilised odometer lives on Z^2/L_C and every L_C-class is hit consistently.
  - The period sum is 1 = c·tr(A_C).
  - Some translate equals Lap of the stabilised odometer g (L13's least-action construction, copied in `certodo.py`):
    g = ⌈q_A + b·x⌉ + ψ with ψ periodic, Lap g <= 1 and the exact cocycle.
  - So for these circles the Lemma 10.3 pattern **is** the Laplacian of an integer superharmonic representative of
    A_C [cert]. This independently confirms Annals secs. 7-10 (existence part) for c <= 600.

## 2. Lemma A and Theorem R (the general chain induction) [proved]

**Clusters.**
* A *cluster* is a finite list of placed copies (translates) of Annals tiles, all iterated subtiles of T_C.
* Its *sub-pieces* are the non-degenerate subtiles T_i^± of its copies, deduplicated.
* Z := the union of the copies' interiors (vertices with all 4 squares in the copy).
* F := the union of the sub-pieces' interiors.
* W := Z \ F.
* An edge of Z^2 is *separating* if no sub-piece contains both squares along it. s(y) := the number of separating
  edges at y.
* Lap := Lap g_C. At y ∈ int(copy) this equals the copy's own pattern; `stepA.py` asserts this at every vertex used.
* d(y) := 3 - s(y) - Lap(y), the *deficit*.
* Σ := the graph on W whose edges are the separating edges with both ends in W.
* The *groups* (next-level clusters) are the classes of sub-pieces under "share a square".

**Hypotheses on a cluster:**
* G0: every sub-piece is edge-connected (its squares are connected through shared edges). This holds because
  sub-pieces are Annals tiles, which are discs (Lemma 7.3 (T1)); [cert] to c <= 1500 (`gtiles.build_all` asserts
  every tile is a disc).
* G1: the sub-pieces cover the copies, and F ⊂ Z.
* G2: Z^c = Z^2 \ Z has no finite component.
* G3: every sub-piece has a footprint vertex in Z^c.
* G4: d(y) <= 1 for all y ∈ W.
* G5: every component of Σ contains at most one y with d(y) = 1.

Y ⊂ Z is *stable* if every y ∈ Y has at least Lap(y) + 3 neighbours in Y; equivalently, Lap(g - 1_Y) <= 1 on Y.
Dhar burning of Z (with Z^c burnt) leaves exactly the largest stable subset.

**Lemma A.** Under G0-G5, every stable Y ⊂ Z lies in F.

*Proof.*
1. **Setup.** Let Y' = Y ∩ W. Every y ∈ Y' has at least Lap(y) + 3 neighbours in Y ⊂ Y' ∪ F.
2. **Separating neighbours.**
   - A separating neighbour y* of y is not in F. If y* ∈ int A for a sub-piece A, then A contains all four squares
     at y*, including both squares along the edge yy*.
   - At most 4 - s(y) neighbours are non-separating. So y has at least Lap(y) + 3 - (4 - s(y)) = 2 - d(y) neighbours
     in Y' along separating edges.
3. **Σ is a forest.**
   - Let γ be a cycle of Σ, a simple closed lattice curve. Some square q inside γ is incident to an edge of γ. The
     ends of that edge are in W, so q lies in a sub-piece A (G1).
   - A's squares are edge-connected (G0). Edges between two squares of A are not separating, so no such
     edge is on γ. Hence A lies entirely inside γ.
   - By G3, A has a vertex v ∈ Z^c. Since γ ⊂ W ⊂ Z, v is strictly inside γ. By G2, v is joined to infinity by a
     lattice path in Z^c. That path meets γ in a vertex, which would lie in Z^c ∩ Z. Contradiction.
4. **Conclusion.**
   - Suppose Y' ≠ ∅, and take a component Y_0 of Σ[Y'], a tree. Each vertex has degree >= 2 - d >= 1 (by 2 and G4).
   - So Y_0 is not a single vertex (that would need d >= 2), and it has >= 2 leaves.
   - A leaf has degree 1, so d = 1. Two such points in one component of Σ contradict G5. Hence Y' = ∅. ∎

**Step B, automatic.** Let x ∈ int A and y* ∈ F a neighbour of x, with y* ∈ int B. Then B contains the two squares
along xy*, which lie in A. So A and B are in the same group. Hence F is the disjoint union of the sets
F_𝒢 = ∪_{A∈𝒢} int A, no two of them adjacent. For a stable Y ⊂ F, each Y ∩ F_𝒢 is stable inside Z(𝒢) = F_𝒢.

**Theorem R.** Let C ∈ B with c > 1. Define clusters recursively: start with 𝒦_0 = {T_C}; the children of 𝒦 are its
groups 𝒢 with nonempty F_𝒢 (groups whose pieces all have empty interior, e.g. unit squares, need nothing).
If G0-G5 hold for every cluster in this recursion, then:
- (R_T) holds for T_C: no nonempty Y ⊂ int T_C has Lap(g_C - 1_Y) <= 1 on Y;
- hence g_C is maximal, and m(C) is not in int Γ_3, i.e. (a2) holds.

*Proof.*
1. **(R_T) by induction.** The induction is on the largest curvature in the cluster, since the pieces of a group are
   subtiles and so have smaller curvature.
   - For a cluster: Lemma A gives Y ⊂ F. Step B splits Y into stable sets of the children, which are empty by the
     induction hypothesis.
   - Base case: unit tiles have empty interior. Then (R_T) is the statement for 𝒦_0.
2. **Reduction to one tile.** Let X be infinite and connected, X ≠ Z^2, with Lap(g + 1_X) <= 1, and Y = Z^2 \ X
   (L13's reduction lemma; C1a_hessians sec. 3).
   - The union of the boundaries of the tiling T_C + Λ is connected. This follows from Thm 7.4 (T_C + Λ is a tiling
     by discs), [cert] to c <= 1500; it does not follow from Lemma 10.2.
   - Lap g = 1 on that union: Lemma 10.2, [cert] to c <= 600.
   - X meets it: otherwise X would lie in one finite tile interior.
   - If Y met it too, two adjacent points of the web would lie in Y and X. The one in Y would have
     Lap(g + 1_X) >= 1 + 1.
   - So Y lies in the union of the tile interiors. Its part in each tile is stable, hence empty by (R_T).
3. **Maximality.** Annals Lemma 4.4 (rigidity implies maximality; complete, referee 5 sec. 4.1) gives maximality, and
   C1a_hessians sec. 2 turns maximality into (a2). ∎

So **(a2) for every circle of B reduces to G0-G5 for every cluster.** Annals Lemma 10.5's Claim is not used.

**G1 [proved].** Every copy is the union of its sub-pieces (Def. 7.1), and int(sub-piece) ⊂ int(copy).

**G4: partly proved.** Write k(y) for the number of subtile boundaries of the copy containing y in its interior.
Lemma 10.3 gives Lap = 3 - k - 1[centre], so d = k - s + 1[centre].
- If no square at y lies in two sub-pieces, the sub-pieces at y form k cyclic arcs (pinch-free discs), so s = k and
  d = 1[centre] <= 1 [proved].
- With an overlap at y, G4 needs s >= k - 1 and no centre there [cert].
- `stepA.py` finds exactly four kinds of d = 1 points, each lying in the interior of exactly one copy:

  | kind | k | s | Lap |
  |---|---|---|---|
  | centre, k = 4 (Ford, Diamond) | 4 | 4 | -2 |
  | centre, k = 2 (only when c_4 = 0) | 2 | 2 | 0 |
  | corner (three pieces, two of them overlapping) | 3 | 2 | 0 |
  | seam tip (end of ∂T_1^+ ∩ ∂T_1^- at the overlap Q_4) | 2 | 1 | 1 |

  Counts to c = 200: 6054, 720, 9568 and 1208.

## 3. Candidates that fail (with smallest counterexamples)

Reproduce with `failed_candidates.py 100` (log `failed_candidates.log`). Clusters as in sec. 2.

### 3.1 F1: the Ford-style Step A

Referee 5 sec. 3.2's mechanism: Lap = 1 arms burn from anchored endpoints, then every junction burns in one round.
It **fails** whenever a junction's arm ends at another junction.
- Smallest: the single tile of the Diamond circle c = 12, w = 7 + 12i, which needs 2 rounds.
- Up to c = 200, junction chains of depth 3 occur (single tiles and chains alike).
- Burning still succeeds in every case, so this is a failure of the proof mechanism, not of the statement.
- That is why Lemma A argues by cycles and leaves instead of by an explicit burning order.

### 3.2 F2, F3: the "S*" form (D = union of the copies, faces = merged groups)

First attempt:
* Z* = int(∪ copies), including the seam points between consecutive copies.
* Faces: the group regions R(G).
* H3: every R(G) touches ∂D.
* H5: at most one deficit point per component of the group-interface forest.

**Both fail.**
- Smallest case: c = 24, w = 17+24i, the 2-chain of two 12-tiles at doubled offsets (0, ±2).
- Their shared sub-piece's 4-tile child is enclosed by the two copies. This is Annals' Claim "Q_4^- is surrounded
  by T_1^+ ∪ T_1^-" (proof of Lemma 7.3, the claim isolating the Soddy twin).
- It happens in every chain whose shared piece is not part of an overlapping chain.

The cure is referee 5's own choice, Z = ∪ int(copies). The seam endpoints ∂T^j ∩ ∂T^{j+1} then lie in Z^c and cut
every cycle around the shared piece. That gives G2/G3 in Lemma A.

### 3.3 Other checks that failed on the way (all explained)

* **"Non-consecutive copies are disjoint": false.** Ford staircases with step < size/2 overlap at distance 2. This
  matches referee 5's chains. Lemma A does not need it.
* **"A k-chain sharing T_1 always grows to a (k+1)-chain": false when c_4 = 0 or c_1 = 1.** T_1^± then only touch.
  The correct rule is sec. 4.

## 4. Step B: what the groups are [cert]

For every cluster to c = 1500 (`stepA.py`):
- every multi-piece group is a chain: one circle, arithmetic offsets;
- consecutive copies overlap in **exactly** one shared sub-piece (as square sets).

With P the copied circle, P_1 its youngest parent and c_4 = 2(c_1 + c_2 + c_3) - c its Soddy precursor's curvature:

| cluster | multi-piece groups among the sub-pieces |
|---|---|
| single tile T_P | one 2-chain T_1^± of P_1, if c_4 > 0 and c_1 > 1; else none |
| k-chain sharing T_1 | one (k+1)-chain of P_1 (the T_1^± of all copies merge), same condition; else none |
| k-chain sharing T_2 or T_3 | k separate 2-chains (each copy's T_1^±), same condition; else none |

All other sub-pieces are single tiles.
- A (k+1)-chain of P_1 shares P_1's sub-piece of type C_4 (the precursor of P). Whether that is P_1's own T_1 depends
  on whether C_4 is P_1's youngest parent, i.e. on the relative order of the curvatures (Annals Fig.
  "six decompositions").
- So chains grow along runs of the Apollonian tree in which each new circle's precursor is its youngest parent's
  youngest parent. Otherwise they break into 2-chains.

This is the general form of referee 5's sec. 3.3 table. The Ford case is the special case C_3 = line.

## 5. What is open, and the next candidate

**Open:**
- G2, G3 and G5, and the overlap half of G4, for a k-chain of copies of a general tile;
- the Step B classification (sec. 4): that the recursion of Theorem R only produces chains (one circle, arithmetic
  offsets, consecutive copies overlapping in exactly one shared sub-piece). This is only [cert] (c <= 1500). A proof of
  G2-G5 for chains is useful only together with it.

**Single tiles (k = 1): referee 8's proofs** (docs/referee_8.md sec. 6; run log
analysis/referee_8/ref8_tiles_1500.log, on claude/sleepy-newton-ik980m).

Inputs:
- Lemma 7.3 (T1): tiles are discs, and T_0 \ T_i^± is a tile.
- T6 and its proof: the subtiles overlap only in T_1^+ ∩ T_1^- =: Q, which is a tile (Q_4^- = S_4^+) or empty.
- Lemma 10.3.
- Def. 7.1: ρ, the rotation by 180° about c_0 = cent(T_0), swaps T_i^+ and T_i^-.

Results:
- **G2 [proved].** Z^c is the vertex set of the closure of the complement of I(T_0), which is connected.
- **G3 [proved].** A subtile with all footprint vertices interior to T_0 would make T_0 \ T_i^± an annulus,
  contradicting T1.
- **G4 [proved].** By a local arc analysis at y (no pinch vertices in disc tiles):
  - without overlap at y: s = k, so d = 1[y = c_0];
  - with overlap: the only d = 1 points are seam tips (k = 2, s = 1) and corners (k = 2 + j, s = 1 + j);
  - c_0 is not in W in the overlap case (Brouwer: c_0 ∈ I(Q)).

  So without overlap the only possible d = 1 point is c_0. With overlap, the d = 1 set is exactly
  X = W ∩ foot(Q).
- **G5.**
  - Without overlap: [proved], since there is at most one d = 1 point in all of W.
  - With overlap: reduced to |X| = 2. ρ preserves Σ, and a ρ-invariant tree component would need a ρ-fixed vertex
    or a reversed edge at c_0, both excluded. So y and ρy always lie in different components, and |X| = 2 (one
    ρ-orbit) gives G5.
  - The referee could not derive "exactly two" from the quoted Annals statements. It needs the double-decomposition
    picture.
- **[cert]** The referee's own implementation (`ref8_tiles.py`, sharing no code with this line) checks every step for
  all 378,980 single-copy clusters with c <= 1500:
  - for all **129,912 overlapping single-tile clusters, |X| = 2** (one ρ-orbit), and c_0 is neither in W nor the
    midpoint of a Σ-edge;
  - for the 249,068 without overlap, the d = 1 set lies in {c_0}.

So for k = 1, G1-G4 are proved and G5 is proved up to |X| = 2, which is [cert] to c <= 1500. My "four internal
faces" sketch below is not needed for this route.

The referee also reproduced this line's certificates independently (referee 8 sec. 5):
- `ref8_tiles.py` 600: all 1,228 circles, odometer match 1,228/1,228;
- the c <= 1500 cluster counts equal `stepA.log` exactly.

For chains the ρ-argument does not transfer directly: a k-chain has one 180° symmetry but up to k centres and
2(k-1) seam tips or corners. The referee agrees that (L1)-(L3) are the right statements and that the gap is not proved.

**Single tile (k = 1): my earlier sketch (superseded by the proofs above).**
- G2: I(T_0) is a disc.
- G3: Lemma 7.3 (T1) says T_0 \ T_i^± is a tile. A subtile disjoint from ∂T_0 would leave a hole.
- G5: by the proof of Lemma 7.3 (the touching triples), the tiling of T_0 by T_1^+ \ Q_4, T_1^-, T_2^±, T_3^± has
  exactly four internal faces: {T_1^±, T_2^±, T_3^∓} and {T_1^+, T_1^-, T_2^±}.
  - The Σ-paths from the two seam tips reach ∂T_0 through separate faces, so the tips lie in different components.
  - This is consistent with the computed webs (G5 holds in every case), but it is not written out for all six
    tangency orders and no script checks the face count directly.

**Chains: next candidate, a "chain layout lemma".** For a chain T^0..T^{k-1} at step w = u - iu, sharing B_j:
- (L1) Z^c ∩ int(∪ T^j) is the union of the 2(k-1) seam paths, each joining a seam tip to ∂(∪ T^j). This gives G2.
- (L2) Every sub-piece of T^j other than B_{j-1}, B_j touches ∂T^j outside the footprints of T^{j±1}. B_j contains
  the two seam tips of the pair (T^j, T^{j+1}). Together these give G3.
- (L3) Σ splits at the seams and at ∂(∪ T^j). Each copy contributes at most its centre, and each overlapping pair
  contributes two seam tips or corners, each in its own component. This gives G5.

All of (L1)-(L3) are statements about the double decomposition of Annals Lemma 7.3 (proof, Claims 1-3) translated by
the lattice rules. The natural proof is Annals' own: apply the topological Lemma 6.1 to the tiling obtained by
adding the chain's translates.
- Expected cost: comparable to Annals sec. 7.
- A cheaper alternative: a finite-type computer-assisted proof. Show that the combinatorial layout of a chain near
  each seam and junction depends only on the order type of (c, c_1, c_2, c_3, c_4) and its parents' (six cases per
  level, Annals Fig. "six decompositions"), then check each type once.
- **I have not verified that the layout is finite-type.** The number of web-skeleton shapes grows with c in the crude
  count (31 types to c = 120), because arm lengths are not normalised.

## 6. Status of (a2) and what Annals inputs are used

### 6.1 Annals inputs

> **Superseded (orchestrator note, 2026-12-13).** This table predates the line-check in `lines/L23/REPORT.md` and
> the use-by-use audit in `lines/L23/USES.md`, which are current. In particular: Lemma 4.4 is no longer an input
> (replaced by Lemma BR', referee 11 fix 3.2); only the LOWER bound of Lemma 10.3 is needed, not its exact value
> (referee 11 sec. 3); "Lemma 10.2 (Lap = 1 on the web)" below means the remark after 10.2, not 10.2's statement,
> whose R/S half is false (L23, confirmed by referee 10).

| input | used for | published proof | here |
|---|---|---|---|
| sec. 5, Lemma 5.1 (lattice rules), Lemma 5.2 (Λ ⊂ L) | vectors, centroids | short. (a)-(c) and (e) are written out; (d) is "analogous computations" for i = 2, 3 | [cert] c <= 1500 (Λ ⊂ L, det = c) |
| Def. 7.1, Lemma 7.2 (prototiles) | tiles | complete for existence | [cert] c <= 1500 |
| Lemma 7.3, Thm 7.4 (tiles are 90°-symmetric discs, tiling, touching structure) | the tiling in Thm R; G2/G3 for single tiles; any general proof of (L1)-(L3) | long; rests on Lemma 6.1 (homotopy argument) and figure-based claims. **Not line-checked** [cited] | [cert] c <= 1500 (disc, area, symmetry, tiling) |
| secs. 8-9, Lemma 10.1 (boundary strings, tile odometers, gluing, global odometer) | existence of an integer g_C with the pattern | long. **Not line-checked** [cited] | [cert] c <= 600 (pattern = Lap of an integer odometer) |
| proof of Lemma 7.3: the double decomposition, Q_4^- = S_4^+, the claim isolating the Soddy twin (Q_4^- surrounded by T_1^+ ∪ T_1^-) | the Step B picture (sec. 4), F2's explanation (sec. 3.2), the single-tile G5 sketch, the candidate (L1)-(L3) | figure-based claims inside the proof of 7.3. **Not line-checked** [cited] | consistent with every computed cluster (c <= 1500): consecutive copies always overlap in exactly one shared sub-piece |
| Lemma 10.2 (Lap = 1 on the web), 10.3 (interior Lap) | Lap values in Lemma A and Thm R | induction via the adjacency lemmas of sec. 9. 10.3's centre case uses the Ford formula. **Not line-checked** [cited] | [cert] c <= 600 |
| Lemma 10.5 (maximality) | **not used**: its Claim is replaced by Thm R; its first reduction is reproved in Thm R step 2 | the Claim's induction is broken (referee 5 A2) | - |
| Lemma 4.4 (rigidity implies maximality) | Thm R step 3 | complete (referee 5 sec. 4.1) | - |

### 6.2 (a2) as of this line

* **Ford circles, all q:** referee 5's chain induction (hand proof; write-up pending in L13). The Ford tiles are also
  among the circles covered below.
* **All circles with c <= 600** (1228 circles per vertical period, Ford and non-Ford) [cert]:
  - tile and tiling (`gtiles.build_all`);
  - the pattern equals Lap of an integer odometer (`crosscheck.py 600`);
  - (R_T) by direct burning of int T_C (`stepA.py`, "plain burning");
  - Thm R steps 2-3 then give maximality and (a2).

  This extends the L13 certificate (c <= 150) by a different method.
* **All circles with c <= 1500:** G0-G5 and (R_T) [cert], given the Lemma 10.3 pattern. The pattern is cross-checked
  against an integer odometer only to c = 600.
* **General c:** reduced to (L1)-(L3), a topological statement about chains of Annals tiles. Not proved. The risk
  rating of referee 5 sec. 5 ("moderate") is unchanged, though the remaining gap is now narrower and of a different
  kind: topology of tiles, no longer burning.

## 7. Files

| file | what | runtime |
|---|---|---|
| `gtiles.py` | Descartes forest, tiles, Lemma 10.3 pattern, structural checks | 1500: about 1 min |
| `certodo.py` | the L13 least-action odometer (copied functions; importing the original truncates its log) | - |
| `crosscheck.py K` → `crosscheck.log` | sec. 1 cross-check | 300: 81 s; 600: about 1 h |
| `chain.py K --log` → `chain.log` | referee 5's chain induction, literal | 1500: 1 min 51 s |
| `stepA.py K --log` → `stepA.log` | G0-G5 for every cluster (G0 via `gtiles.build_all`), Step B classification, check of Lemma A's conclusion, plain burning of int T_C ((R_T)) | 1500: 4 min 14 s |
| `failed_candidates.py K` → `failed_candidates.log` | F1-F3 and their smallest counterexamples | 100: seconds |

All scripts use exact integer and rational arithmetic and exit nonzero on failure. Paper text is not reproduced
beyond short quotes.

## 7. Notes added by the orchestrator (2026-12-13, after referee 8b)

- **Prior appearance of the cycle idea.** The idea that the web part of a stable set has minimum degree >= 2, so
  contains a cycle, which must meet the tile boundary, appears in a one-paragraph sketch in arXiv v1 (Sept 2013) of the
  Annals paper, Lemma 8.5. There it is incomplete: it misses the deficit-1 points (which force the leaves argument and
  G5) and sets spread across overlapping subtiles (Step B). Its first reduction is also false as stated (referee 8b,
  `docs/referee_8b.md` sec. 2b: periodic co-infinite stable sets exist from c = 12). v2 replaced it with the
  Claim-based induction. Lemma A's additions beyond v1: separating edges in place of the induced graph, the forest
  proof via G1-G3, the leaves argument via G4-G5, and group separation.
- **Theorem R step 2 can use finite sets only.** By Lemma BR' (`analysis/recurrence/LEMMA_BR.md`, refereed by
  referee 8b), (a2) follows from "no nonempty finite set is stable for Lap g_C", and that follows from (R_T), Lap = 1 on
  the web, web connectivity (Thm 7.4) and covering. Annals Lemma 4.4 and the infinite-X form of step 2 are then not
  needed.
