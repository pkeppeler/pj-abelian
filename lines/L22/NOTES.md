# L22 notes (running log)

Brief: docs/lines.md, L22. Goal: finite-type, computer-assisted proof of G1-G5 for every cluster of Theorem R's
recursion (lines/L20/general_repair.md sec. 2), or a clear negative answer.

Labels: [proved], [cert] (script, range, log), [cited], [conj].

## 2026-12-13, session start (base 26446c7)

### Normalisation N1: contract every label-boundary arc

`clmap.py`. For a cluster, label each square by the set of sub-pieces containing it (OUT = {} outside D).
A vertex is *ordinary* if its four squares carry exactly two labels, each on a contiguous arc, and it is not a copy
centroid; *special* otherwise (3-4 labels, diagonal pattern, centroid). Arcs = maximal paths through ordinary
vertices along label boundaries. The map M(K) = special vertices (with 4-square label pattern, centroid flags),
arcs (rotation system, the two labels), and for each sub-piece its owners (copy, parent index i, sign).
Canonical form: least BFS dart code over start darts, invariant under translation, 90-degree rotation, renaming.
Arc lengths are discarded.

Why this is the natural normalisation: along an arc, every ordinary vertex has the same Z-membership,
F-membership, separating-edge count s, k_j (number of subtile boundaries of copy j through it, = |(A xor B) cap
subs(j)|), hence the same deficit d. So Sigma restricted to an arc is all-or-nothing, and G3/G4/G5 only see the arc
as one unit. (G2 needs more care, see below.)

`ntypes.py K` counts types over all clusters of all circles 1 < c <= K.

### N1 results (whole-cluster contracted maps)

- ntypes.py 600: single tiles 14 types, all with top circle c <= 100. Chains: types keep appearing for every k >= 3
  in every band (k=3: 23, 20, 8, 8, 6, 2 new per band of 100).
- Cause, found by measuring two cluster parameters:
  - reach r = max j with foot(T^0) cap foot(T^j) nonempty;
  - m = max number of sub-pieces containing one square (the alphabet of any normalisation that keeps labels).
  Both grow linearly in the length of a parabolic run (circles tangent to a fixed tangent pair): Ford staircases
  (the Ford tile of c = q^2 is a q x q square, chains have unit diagonal step) and the non-Ford analogue (copied
  circle with parents (P1, 1, 1)). xcheck_ref8.py 1500 (independent tiles): r = 7, 11, 13, 15, 17, 19 and
  m = 8, 11, 14, 16, 18, 19 per band of 250. kr.py 600: for k >= 3 every reach 1..k-1 occurs, and r >= 2 is the
  majority (k = 3: 5742 of 6458).
- Arc contraction cannot remove this: m is a property of single squares.

### Side question: no admissible grouping avoids long chains [proved + cert]

Step B needs separated groups, so every admissible grouping coarsens the finest one ("interiors overlap or are
4-adjacent"). The finest grouping already makes 3-chains: smallest case C = (25, (1,10)) (Ford, 5x5), cluster =
2-chain of 4x4 squares at doubled offsets +-(1,1); its sub-pieces include three 3x3 squares at unit diagonal steps,
consecutive ones with overlapping interiors (a 3x3 square has 2x2 interior vertices; a unit diagonal shift keeps one
in common). So they must share a group. Groups grow to 22 at c <= 750 (grouping.py 600, log grouping_600.log). The
finest-grouping recursion is itself admissible: G1-G5 PASS on all 116,972 of its clusters to c = 600.

### N2: Sigma-component types (contract degree-2, d = 0 vertices) [cert]

sigma_types.py 1500: 9 types, all present by c <= 250, none new to 1500; contracted size <= 11 while raw size grows
(31 -> 83). xcheck_sigma_ref8.py: same 9 types with identical counts (c <= 400). Every Sigma-component has exactly
one d = 1 point and lies in the interior of a single copy; all 9 types first occur in single-tile clusters.

### Reduction of chains to single tiles (G4, G5)

reduce_single.py: in every cluster with k >= 2, every Sigma-component is a whole component of Sigma_j for the
single-copy cluster {T^j}, with the same d; no single-copy component is lost. ni.py: two pairwise conditions NI,
NI2 that imply this (proof in WRITEUP.md sec. 3).

### c <= 1500 runs (all PASS / as stated)

- growth_1500.log: 1,853 N1 types; k=1 (14) and k=2 (56) stable by 500; k >= 3 grows in every band, with r <= 1
  as well (32, 36, 30, 30, 22, 18) as with r >= 2 (220, 293, 276, 277, 317, 232). Kill criterion met for N1.
- sigma_types_1500.log / xcheck_sigma_ref8_1500.log: 9 N2 types on both implementations; 1,765,000 components =
  stepA's d=1 count, so one d=1 point per component.
- reduce_single_1500.log: 299,164 chain clusters, 1,256,108 components, all whole single-copy components.
- ni_1500.log / xcheck_ni_ref8_1500.log: NI 8,835,032 pairs, NI2 842,592 copies, identical on both.
- Write-up: WRITEUP.md (reduction lemma proved in sec. 3).

## Final section (wrap-up at the orchestrator's request; finite-type route superseded by L21 P2/P3)

**Type counts and verdict.**
- N1 (contract every label-boundary arc; whole cluster): to c <= 1500, 1,853 types.
  - Single tiles: 14 (stable from c = 100). 2-chains: 56 (stable from c = 500).
  - k >= 3: new types in every band of 250.
  - Cause: reach r and square multiplicity m grow linearly along parabolic runs (Ford staircases and the
    (P1,1,1) analogue): r = 7..19, m = 8..19 by band, both implementations.
  - **Verdict: not finite type; kill criterion met.**
  - Even a stable count would not have been a proof without a type recursion closed under Def. 7.1, and unbounded m
    rules that out.
- N2 (Sigma-components, arm interiors contracted): 9 types, stable from c = 250 to 1500, both implementations.
  - Exactly one d = 1 point per component (1,765,000 = stepA's d = 1 count).
  - Each component lies in one copy, and every type already occurs in single tiles.
  - Per type: max d = 1, one d = 1 point [cert]. Completeness beyond 1500 is not proved.
- Side question: no admissible grouping avoids chains of length >= 3 [proved]. Smallest case c = 25. The finest
  grouping passes G1-G5 on 116,972 clusters to c = 600.

**Bearing on L21's localization argument** (I have not read L21 P2/P3; this is independent).
- WRITEUP.md sec. 3 proves a localization lemma: if NI and NI2 hold, then
  W = union of the W_j, d = d_j on W_j, and every Sigma-component is a whole Sigma-component of one copy.
  - NI: no foreign sub-piece has a footprint vertex in W_j.
  - NI2: no vertex of W_j is 4-adjacent to a vertex of W outside int T^j.
- NI and NI2 are explicit, checkable sufficient conditions for "W, deficits and separating edges localize to the
  copies", which is what L21 says it uses. Referee 11 can compare L21's interval-property argument against them.
- Data any localization proof must reproduce:
  - ni.py and xcheck_ni_ref8.py: NI on 8,835,032 pairs, NI2 on 842,592 copies, PASS and identical on both
    implementations to c <= 1500.
  - reduce_single.py: the conclusion holds directly on 1,256,108 components in 299,164 chain clusters; no
    single-copy component is split or lost.
- Caution for the audit:
  - Localization has to survive the parabolic runs, where a square lies in up to 19 sub-pieces and up to 20 copies
    pairwise touch (C = (1444,(1,76)), 20-chain of (361,(1,38))). Non-consecutive copies touch there, so an argument
    that only uses consecutive overlaps is incomplete.
  - The NI2 step (a Sigma-edge from W_j cannot leave int T^j into another copy's W) is the one I could not derive
    from NI alone.

**Lemma 10.3 usage.**
- The N1 normalisation lemma uses the k >= 2 rule as an equality.
- The per-type G4 check (d <= 1) uses only the Lap >= 2 - s direction.
- The reduction lemma uses neither: it needs only that the cluster and the single copies use the same ambient
  Lap g_C.
- Cite as [cited; statement cert c <= 1500; published proof under audit].
