# L22: finite-type route to G1-G5 for chain clusters

Brief: docs/lines.md, L22. Context: lines/L20/general_repair.md (Lemma A, Theorem R, G1-G5), docs/referee_8.md.
Labels: [proved] (proof here), [cert] (script, range, log), [cited] (Annals, not line-checked), [conj].
Ground truth: lines/L20/gtiles.py and analysis/referee_8/ref8_tiles.py. Every certificate below that matters was
run on both (they share no code).

## 0. Summary

1. **Verdict on finite type: NO for whole clusters (kill criterion met).** Under the natural normalisation N1
   (contract every label-boundary arc to one edge; sec. 1) single tiles have 14 types, all present by c = 100 and
   stable to c = 1500. Chain clusters do not stabilise, for any fixed k >= 3. The cause is measurable and
   structural, not an artefact of arc lengths:
   - the overlap reach r (copies T^0 and T^r still touch) and the square multiplicity m (number of sub-pieces
     containing one square) both grow linearly along parabolic runs of the packing: r = 7, 11, 13, 15, 17, 19 and
     m = 8, 11, 14, 16, 18, 19 in the bands c <= 250, ..., 1251-1500 (both implementations agree);
   - m is a property of single squares, so no arc contraction and no local normalisation that keeps the sub-piece
     labels can bound it.
   The worst families are the Ford staircases (q x q squares at unit diagonal steps) and their non-Ford analogue
   (circles tangent to a fixed tangent pair). These are exactly the long chains of Step B (sec. 4 of L20).
2. **But G4/G5 are finite-type in a different sense [cert], and reduce to single tiles [proved modulo NI, NI2].**
   - N2 (sec. 2): Sigma-components with arm interiors contracted have only 9 types, all present by c = 250, stable
     to c = 1500 on both implementations. Every component has exactly one d = 1 point and lies in one copy.
   - Reduction lemma (sec. 3) [proved]: if a cluster satisfies two pairwise non-interference conditions NI and NI2,
     then every Sigma-component of the cluster is a whole Sigma-component of a single copy {T^j}, with the same
     deficits. So G4 and G5 for the cluster follow from G4 and G5 for single tiles.
   - NI and NI2 hold on every cluster to c = 1500 [cert, both implementations].
   - Single tiles: referee 8 proved G4, and G5 up to |X| = 2 (L21's P1).
   So **G4 and G5 for all clusters reduce to |X| = 2 for single tiles plus NI and NI2**, both of which are
   statements about two translates of one tile, not about a whole chain.
3. **The normalisation lemma for N1 is easy, but useless here.** Along an arc every vertex has the same Z, F, s, k
   and d; this is proved in sec. 1. It does not help because the type count grows.
4. **Even a stable count would not be a proof.** A type list found to c = 1500 is complete for all c only if the
   type of a cluster is determined by the types at the previous level (a finite recursion closed under Def. 7.1).
   With m unbounded, the state of any such recursion at a seam of a parabolic run is unbounded. This is the precise
   reason the finite-type route fails as a proof method for general chains.
5. **Side question: no [proved].** Every admissible grouping in Step B coarsens the finest one, and the finest one
   already forces a 3-chain at c = 25 (sec. 4).
6. **Not done:** G2 and G3 for chains (L21's (L1), (L2)), and a proof of NI, NI2.

## 1. N1: contracted label maps (clmap.py, ntypes.py, growth.py)

**Definition.** For a cluster, label each square q by lab(q) = the set of sub-pieces containing q (OUT = {} off
D). A lattice vertex is *uniform* if its four squares carry one label, *ordinary* if they carry exactly two labels,
each on a contiguous arc of the four, and the vertex is not a copy centroid, and *special* otherwise. An *arc* is a
maximal lattice path through ordinary vertices along label boundaries. M(K) is the planar map whose vertices are the
special vertices (with their four-square label pattern and centroid flags) and whose edges are the arcs (rotation
system, left and right label), together with each sub-piece's owners (copy, parent index i, sign). N1(K) = the
canonical form of M(K) (least BFS dart code, invariant under translation, 90-degree rotation and renaming).
Arc lengths are forgotten.

**Normalisation lemma for N1 [proved].** Let y be an ordinary vertex on an arc between labels A and B. Then:
- y is in Z iff the copies owning A and B intersect (all four squares lie in a common copy);
- y is in F iff A and B intersect (a sub-piece contains all four squares);
- the separating edges at y are exactly the two arc edges if A and B are disjoint, and none otherwise;
- for every copy j with y in int T^j, k_j(y) = |(A xor B) cap subs(j)|, and y is not a centroid, so
  Lap(y) = 3 - k_j(y) and d(y) = k_j(y) - s(y) (Lemma 10.3 [cited]).

All four depend only on (A, B), so they are constant along the arc. Hence Sigma restricted to an arc is either the
whole path or empty, and d is constant on it. G3, G4 and G5 are therefore unchanged when an arc is lengthened or
shortened, provided it keeps at least one interior vertex. G2 needs one more condition: a lattice edge crossing a
face from one arc to a non-adjacent arc. This is not pursued, because the count grows (below).

**Data [cert].** `ntypes.py 600` (gtiles): 84,300 clusters, 772 N1 types. Single tiles: 14 types, all with top
circle c <= 100, and growth.py shows none new to c = 1500. For each k >= 3, new types keep appearing in every band
(k = 3: 23, 20, 8, 8, 6, 2 new per band of 100 up to 600). `growth.py 1500` (log `growth_1500.log`, 678,144 clusters, 1,853 N1 types), new types per band of 250:

| band | k = 1 | k = 2 | k >= 3, r <= 1 | k >= 3, r >= 2 |
|---|---|---|---|---|
| 1-250 | 14 | 50 | 32 | 220 |
| 251-500 | 0 | 6 | 36 | 293 |
| 501-750 | 0 | 0 | 30 | 276 |
| 751-1000 | 0 | 0 | 30 | 277 |
| 1001-1250 | 0 | 0 | 22 | 317 |
| 1251-1500 | 0 | 0 | 18 | 232 |

Single tiles and 2-chains stabilise (14 and 56 types). Chains with k >= 3 do not, even with reach <= 1 (there the
growth comes from k itself).

**Why it grows.** Two parameters of a cluster, both invariant under any arc contraction:
- the reach r = max j with foot(T^0) and foot(T^j) sharing a vertex (r = 0 for one copy);
- the square multiplicity m = max over squares of |lab(q)|.

| top-circle band | 1-250 | 251-500 | 501-750 | 751-1000 | 1001-1250 | 1251-1500 |
|---|---|---|---|---|---|---|
| max r | 7 | 11 | 13 | 15 | 17 | 19 |
| max m | 8 | 11 | 14 | 16 | 18 | 19 |
| clusters | 10,752 | 42,478 | 83,162 | 123,662 | 190,938 | 227,152 |

From `xcheck_ref8.py 1500` (ref8 tiles, log `xcheck_ref8_1500.log`, 678,144 clusters = stepA's count). gtiles
gives the same r and m (growth.py, c <= 300). The extremes are Ford chains: C = (196,(1,28)) has an 8-chain of the
q = 7 Ford tile, a 7 x 7 square, at unit diagonal steps, so every pair of copies touches (r = 7). The non-Ford
analogue is circles with parents (P1, 1, 1), e.g. C = (840,(799,840)) with an 11-chain of (220,(199,220)) at r = 10.
`kr.py 600` (log `kr_600.log`): for k >= 3 every reach 1..k-1 occurs, and r >= 2 is the majority (k = 3: 5,742 of
6,458 clusters).

m is unbounded, so the label alphabet at a single vertex is unbounded. A normalisation that keeps the information G4
needs (which pairs of squares at y share a sub-piece) can be made alphabet-finite, but the number of copies whose
boundaries pass near a seam of a parabolic chain is r + 1, which is unbounded. **Kill criterion met for N1** (and for
any normalisation of whole clusters or of fixed-radius windows that keeps the copies' boundaries).

## 2. N2: Sigma-component types (sigma_types.py, xcheck_sigma_ref8.py)

G4 and G5 are statements about one Sigma-component at a time, so the right object to normalise is a component, not
a cluster.

**Definition.** For each component of Sigma, suppress every vertex of Sigma-degree 2 with d = 0 (arm interiors).
Keep branch points, leaves and d = 1 points, each marked (Sigma-degree, d, s). The N2 type is the isomorphism class
of the resulting marked tree (AHU code, minimised over roots).

**Normalisation lemma for N2 [proved, trivial].** Suppressing degree-2, d = 0 vertices does not change:
- the maximum of d over the component;
- the number of d = 1 points in it.

So G4 and G5 for the component can be read off its N2 type.

**Data [cert].**
- `sigma_types.py 1500` (gtiles, log `sigma_types_1500.log`): 9 types, all present by c = 250, no new type to
  c = 1500. Contracted size <= 11, while raw size grows (31, 43, 55, 67, 75, 83 per band): the arms get longer, the
  shape does not change.
- `xcheck_sigma_ref8.py 1500` (ref8, log `xcheck_sigma_ref8_1500.log`): the same 9 types, the same counts at
  c <= 400, 1,765,000 components at c <= 1500.
  - That equals stepA's count of d = 1 points (stepA.log): **every component contains exactly one d = 1 point**.
  - Every component lies in the interior of a single copy.
  - Every type first occurs in a single-tile cluster.

| count (c <= 1500) | first (top C) | type (marks: Sigma-degree, d, s) |
|---|---|---|
| 842,976 | (9,(1,6)) | isolated d = 1 point, s = 2 |
| 604,438 | (4,(1,4)) | isolated d = 1 point, s = 4 |
| 91,224 | (25,(1,20)) | path: d = 1 point (s = 2) with two arms |
| 56,608 | (24,(17,24)) | d = 1 leaf (s = 1) on one arm to a s = 4 vertex |
| 50,902 | (12,(7,12)) | d = 1 point (s = 2) between two s = 4 leaves |
| 75,776 | (33,(17,30)) | one branch point, d = 1 leaf (s = 1) |
| 20,272 | (81,(17,60)) | two branch points, d = 1 leaf (s = 1) |
| 19,880 | (28,(7,20)) | two branch points, d = 1 point (s = 2) |
| 2,924 | (76,(7,60)) | four branch points, d = 1 point (s = 2), 11 kept vertices |

**Per-type check (brief item 2) [cert].** Each of the 9 types has max d = 1 and exactly one d = 1 point. So G4 and
G5 hold for each type. This is a check of the 9 types, not a proof for all c. Completeness of the list for
c > 1500 is not proved (sec. 0 item 4). Sec. 3 replaces it with a reduction to single tiles.

## 3. Reduction of G4/G5 for chains to single tiles

Notation: cluster with copies T^0, ..., T^{k-1}; subs(j) = the sub-pieces of T^j; S = the union of the subs(j);
Z_j = int T^j; F_j = the union of int A over A in subs(j); W_j = Z_j - F_j; Sigma_j and d_j are the separating graph
and deficit of the single-copy cluster {T^j}, with the ambient Lap g_C. Z, F, W, Sigma and d are the cluster's own.

**Conditions.**
- (NI) For every j and every A in S - subs(j): foot(A) does not meet W_j.
- (NI2) For every j: no vertex of W_j is 4-adjacent to a vertex of W - Z_j.

**Reduction lemma [proved].** If a cluster satisfies NI and NI2, then:
- W is the union of the W_j;
- d = d_j on W_j;
- every component of Sigma is a component of Sigma_j for some j, with the same vertex set and edges.

Hence G4 for the cluster follows from G4 for the single tiles {T^j}, and so does G5.

*Proof.*
1. **W is the union of the W_j.** If y is in W, then y is in some Z_j and not in F, which contains F_j, so y is in
   W_j. Conversely, let y be in W_j. Then y is in Z. It is not in int A for A in subs(j), since y is not in F_j. It
   is not in int A for A not in subs(j) either, since int A lies in foot(A) and NI applies. So y is not in F.
2. **Separation is local.** Let y be in W_j and e an edge at y. Both squares along e are among the four squares at
   y, all in T^j. A sub-piece containing either square has y in its footprint, so by NI it lies in subs(j).
   So e is separating for S iff it is separating for subs(j). Hence s(y) = s_j(y). Lap is the ambient Lap g_C in
   both, so d(y) = d_j(y).
3. **Sigma restricted to W_j is Sigma_j.**
   - Let yy' be a Sigma-edge with y in W_j. By NI2, y' is in Z_j. Also y' is in W, so not in F, which contains
     F_j, so y' is in W_j. By 2 the edge is separating for subs(j), so it is a Sigma_j-edge.
   - Conversely, let yy' be a Sigma_j-edge. Both ends are in W_j, which lies in W by 1. By 2 the edge is
     S-separating, so it is a Sigma-edge.
4. **Components.** Let K be the Sigma-component of y in W_j. By 3 (and induction along paths) every edge of K is a
   Sigma_j-edge, so K lies in the Sigma_j-component K_j of y. Again by 3, K_j lies in Sigma, so K = K_j.
   By 2, d = d_j on K. ∎

**Consequences.**
- G4 and G5 are statements about one Sigma-component at a time. So for a cluster satisfying NI and NI2, G4 and G5
  hold if they hold for every single-copy cluster {T^j}.
- {T^j} is a translate of the single tile T_P. Its d_j uses Lap g_C on int T^j, which is the translated pattern of
  T_P. That is the Lemma 10.3 recursion's consistency [cited], asserted by stepA.py at every vertex [cert].
- For single tiles, referee 8 (docs/referee_8.md sec. 6) proved G4, and G5 up to |X| = 2.
- So, given NI and NI2 for every cluster of the recursion, **G4 and G5 for every cluster follow from |X| = 2 for
  single tiles** (L21's P1).

**Certificates.**
- `reduce_single.py 1500` (gtiles, log `reduce_single_1500.log`): checks the conclusion directly. 299,164 clusters with k >= 2, 1,256,108 components, all equal to whole single-copy components with equal d; no single-copy component is split or lost. PASS.
- `ni.py 1500` (gtiles, log `ni_1500.log`): NI holds for all 8,835,032 (copy, foreign sub-piece) pairs; NI2 for all 842,592 copies. PASS.
- `xcheck_ni_ref8.py 1500` (ref8 tiles, log `xcheck_ni_ref8_1500.log`): identical counts, 8,835,032 NI pairs and 842,592 NI2 copies. PASS.
- At c <= 300 the two implementations give identical counts (197,068 NI pairs, 21,276 NI2 copies).

**What NI and NI2 say geometrically.** W_j is the part of T^j's own subtile web that lies off every sub-piece
interior. By N2 it is a union of at most a few small trees, one around each d = 1 point (centroid, seam tip,
corner), with arms reaching ∂T^j. NI says no foreign sub-piece of the chain touches these trees. NI2 says the
arms leave T^j only into Z^c. Both are statements about two translates T_P and T_P + m w of one tile with their
subtiles, for m up to the reach r. That is a strictly smaller target than the chain layout lemma (L1)-(L3):
- it needs no statement about Z^c of the whole chain (that is G2/G3);
- it needs no statement about how Sigma-components of different copies interact.

The reach is unbounded, so a finite enumeration over m does not prove NI either. A proof has to be geometric, or
parametric along parabolic runs, as referee 5 did for Ford circles.

## 4. Side question: groupings that avoid chains longer than 2 [proved, cert]

Step B needs the groups to be separated: for sub-pieces A, B in different groups, no vertex of int A equals or is
4-adjacent to a vertex of int B (referee 8 sec. 2). So if int A and int B overlap or are 4-adjacent, A and B share a
group, and every admissible grouping coarsens the components of that relation (the *finest grouping*).

**No admissible grouping avoids chains of length >= 3 [proved].**
- Smallest case: C = (25, (1,10)), the Ford tile q = 5 (a 5 x 5 square).
- Its child cluster is the 2-chain of 4 x 4 squares at doubled offsets ±(1,1).
- That cluster's sub-pieces include three 3 x 3 squares, at unit diagonal steps, with doubled offsets (-2,-2),
  (0,0), (2,2).
- A 3 x 3 square has a 2 x 2 block of interior vertices, and a unit diagonal shift of it shares one interior vertex
  with the original. So consecutive squares have overlapping interiors and must share a group.

`grouping.py 600` (log `grouping_600.log`):
- the finest grouping makes groups of up to 22 sub-pieces at c <= 750;
- the finest-grouping recursion is itself admissible, and G1-G5 PASS on all 116,972 of its clusters.

So the grouping is not where long chains come from. They are forced by the overlap of consecutive copies along
parabolic runs.

## 5. Annals facts used

| fact | where | status |
|---|---|---|
| Def. 7.1 (T_0 = the union of the T_i^±, centroid offsets) | all tiles, sub-pieces, owners | [cited]; implemented independently twice |
| Lemma 10.3 (Lap = 3 - k - 1[centre] for k >= 2) | N1 normalisation lemma (uses the equality, both directions); G4 per N2 type (d <= 1 uses the Lap >= rule only); NOT used by the reduction lemma (sec. 3 only needs that both sides use the same ambient Lap) | [cited; statement cert c <= 1500; published proof under audit (L23, referee 10)] |
| sec. 9 subodometer restriction (k <= 1 rule; ambient Lap = the copy's own pattern on int T^j) | d_j in the reduction lemma | [cited]; [cert] by stepA.py at every vertex to c <= 1500 |
| Lemma 7.3 T1, T6 and its proof (via referee 8's single-tile G4, and G5 up to \|X\| = 2) | consequence of the reduction lemma | [cited] |

The reduction lemma itself (sec. 3) and the grouping argument (sec. 4) use no Annals input beyond the definitions
of clusters, W, Sigma and d.

## 6. Files (all in lines/L22/)

| file | what | log | runtime |
|---|---|---|---|
| `clmap.py` | N1: label map, arcs, canonical form | - | - |
| `ntypes.py K` | N1 type counts per k | (numbers quoted above, K = 600) | 600: 66 s |
| `growth.py K --log` | N1 growth by band, reach r, multiplicity m | `growth_1500.log` | 1500: 12 min |
| `xcheck_ref8.py K` | r, m, cluster counts on ref8 tiles | `xcheck_ref8_1500.log` | 1500: about 10 min |
| `kr.py K` | joint distribution of chain length and reach | `kr_600.log` | 600: about 1 min |
| `sigma_types.py K --log` | N2 types (gtiles) | `sigma_types_1500.log` | 1500: 4 min |
| `xcheck_sigma_ref8.py K --log` | N2 types (ref8) | `xcheck_sigma_ref8_1500.log` | 1500: 3 min |
| `reduce_single.py K --log` | the reduction's conclusion, directly | `reduce_single_1500.log` | 1500: 6 min |
| `ni.py K --log` | NI, NI2 (gtiles) | `ni_1500.log` | 1500: 9 min |
| `xcheck_ni_ref8.py K --log` | NI, NI2 (ref8) | `xcheck_ni_ref8_1500.log` | 1500: 3 min |
| `grouping.py K` | finest admissible grouping; G1-G5 on its recursion | `grouping_600.log` | 600: about 5 min |

## 7. What this leaves open, for the orchestrator

For (a2) for every circle, after L20, referee 8 and this line, Theorem R needs:
- **G1**: proved (L20).
- **G4, G5**:
  - single tiles: proved up to |X| = 2 (referee 8; L21's P1);
  - chains: reduced to single tiles by the reduction lemma [proved], given NI and NI2 [cert c <= 1500].
- **G2, G3** for chains: open (L21's (L1), (L2)). Not addressed here.
- **NI, NI2**: open in general. They are pairwise statements about T_P and T_P + m w with their subtiles. The reach m
  is unbounded along parabolic runs, so they need a geometric or parametric proof, not an enumeration.
- The Step B classification is no longer needed for G4/G5: the reduction lemma holds for any cluster satisfying NI
  and NI2, chain or not. It may still be needed for G2/G3.
