# Referee report 30 (session R29): does each L8 Trellis-bridge theorem say what our proof needs?

**Scope.** The statements of the Lean bridge `lines/L8/TrellisBridge/` (L8, namespace `L8Bridge`), read against
(a) the Trellis definitions they use (wpegden/superharmonic, package `tablet`, pin
`45094b210503f117502dec51caf737e96da221f8`) and (b) the forms our proof uses (lines/L23/USES.md rows 8, 12, 13, 15,
20; docs/paper/paper.md (A2) and App. A.1; analysis/recurrence/LEMMA_BR.md). Proofs were not audited and nothing was
built (as instructed): every "the bridge proves X" below means "the statement says X; L8 reports it compiled with the
three standard axioms".

**What I read, at which commits.**
- Integration branch `claude/sleepy-newton-ik980m` at 0e61024 (then 5abecce, which only adds this referee to the
  lines table): README "Proof status"; lines/L8/TRELLIS_CHECK.md (all); Bridge.lean, Unique.lean,
  InteriorCount.lean; lines/L23/USES.md (all of sec. 2, sec. 3, sec. 5); REPORT.md 3.1-3.3, 4.2; PROOFMAP.md sec. 0;
  docs/paper/paper.md (A2), App. A.1-A.2; analysis/recurrence/LEMMA_BR.md (Lemma BR').
- L8 branch `claude/line-L8-lean` at **6305851** (latest at the time of reading, 2026-12-14 08:12 UTC): the new file
  `TrellisBridge/Canonical.lean` and TRELLIS_CHECK.md sec. 8. The three earlier bridge files are unchanged there
  relative to 0e61024.
- Trellis, cloned read-only into an empty scratch directory outside the repository, at the pin. Read: the definitions
  listed in sec. 2 and the statements of `BandPeriodicOdometer`, `BandOdometerInteriorTable`,
  `PeriodicBoundaryWebLaplacian`, `BandOdometerMaximality`, `BandOdometerTheorem`, `FordExceptionalMaximality`,
  `DiamondExceptionalMaximality`, `FordOdometerFamilyExistsUnique`, `DiamondOdometerExistsUnique`,
  `TileOdometerTranslationUniqueness`, `PositiveCurvatureTileOdometerDomain`, `BandTileTopologyApplication`,
  `TileOdometerBandPrototile`. No Trellis file is in this repository; quotes below are single definition or
  statement lines.

**Indexing used throughout.** Trellis piece `S i s`, `i : Fin 3`, is a copy of parent `q i.succ` = our C_{i+1}.
Trellis vectors are the negatives of ours (TRELLIS_CHECK sec. 6 item 3), so `S i true` is our T_{i+1}^- and
`S i false` our T_{i+1}^+. I verified this dictionary independently (sec. 5, check OCC/SLOPE, with Trellis's own
vector recursion run from Trellis's base; the opposite dictionary is a mutant that fails).

---

## 1. Verdicts

*Update (follow-up read, sec. 8): at L8 4196d0f the MISMATCH below is resolved, by `Own.lean` and the exported
tile link; (A2) is now in Lean (`A2.lean`). The table below is the verdict at 6305851.*

| bridge theorem | replaces (our use) | verdict |
|---|---|---|
| `interior_lower_bound_all` | USES row 12 (Lemma 10.3 lower bound, every k ≥ 2), at any g extending a `TileOdometer` with its decomposition | **FAITHFUL WITH NOTE** |
| `interior_count_le_four` | k ≤ 4 at interior points (the k ≥ 5 exclusion that row 8 used to supply) | **FAITHFUL** |
| `interior_lower_bound` | row 12 for k ∈ {2,3,4} | FAITHFUL (superseded by `_all`) |
| `canonical_interior_lower_bound` (6305851) | row 12 for Trellis's canonical g, every band circle | **FAITHFUL**; it is the canonical instance for the three above |
| `lower_bound_transfer_all`, `lower_bound_transfer` | "row 12 for our g_C" (TRELLIS_CHECK 7.1, 7.3) | **MISMATCH** (true, non-vacuous, but too weak for the stated use; easy fix, sec. 3.5) |
| `lap_eq_canonical` | "row 13 for our g_C" | **MISMATCH**, same defect |
| `web_lap_eq_one`, `web_lap_ge_one` | USES row 13 (remark after Lemma 10.2), any g extending a `TileOdometer` with the Λ_C cocycle | FAITHFUL WITH NOTE |
| `canonical_web` | row 13 for Trellis's canonical g, every band circle | **FAITHFUL** |
| `canonical_maximality` | (A2), every circle, via the f-form (it is the root `BandOdometerTheorem` verbatim) | **FAITHFUL WITH NOTE** |
| `maximality_fform` | Lemma 10.5, f-form, hypothesis form | FAITHFUL WITH NOTE (c = 1 instance not exported) |
| `canonical_maximality_instance` (6305851) | non-vacuity of `maximality_fform`, c > 1 | FAITHFUL |
| `ford_maximality_fform`, `diamond_maximality_fform` | Prop. 4.3, f-form, for the sec. 4 odometers | **FAITHFUL WITH NOTE** |
| `odometer_unique_affine` | reconcile item 4 / rows 9, 20 (uniqueness up to translation and affine terms) | FAITHFUL WITH NOTE |
| `extension_unique` | same | FAITHFUL |
| `canonical_transfer_instance`, `canonical_decomposes`, `tileOdometer_domain` (6305851) | non-vacuity, side facts | FAITHFUL |
| helpers (`weakCocycle_of_cocycle`, `cocycle_vec_eq`, `covers_of_tiling`, `lap_translate_affine`, `footprint_incident_cell`, `boundary_incident_cell`, `interior_all_incident`, `diamond_cell_re`, `general_descent_count_le_one`, `general_count_le_four`, `diamond_count_le_four`, `no_interior_of_card_le_one`) | not consumed by our proof directly | FAITHFUL (meaning checked where it is plain; see sec. 3.9) |

No VACUITY RISK remains at 6305851: every hypothesis-form theorem has a canonical instance discharging all of its
hypotheses for every band circle with c > 1, and for c ≤ 1 the row 12 statements are vacuous for a geometric reason
(no interior vertex), not because a hypothesis fails (sec. 4).

**The one substantive finding** (sec. 3.5): the two transfer theorems, and `lap_eq_canonical`, existentially quantify
the translation u without saying how it relates to *our* tile T₁. As stated they give the bound (or the web value) on
*some* translate of a band prototile of C, not on our tile. TRELLIS_CHECK 6, 7.1 and 7.3 describe them as "row 12 /
row 13 for our g_C"; the statements do not say that. The fix is one conjunct (the dropped
`T₁.cells = (TileTranslation T u).cells` from `TileOdometerTranslationUniqueness`), or, simpler, not using them:
`interior_lower_bound_all` and `web_lap_eq_one` already apply to our g_C directly, under the same hypothesis the
transfer theorems need (our tile odometer is a `TileOdometer`).

---

## 2. The Trellis definitions the statements depend on

All read in the Lean source at the pin. "Ours" means the convention of lines/L23/annals_odo.py and the USES/REPORT text.

| Trellis definition | what it says | same as ours? |
|---|---|---|
| `ProtoTile` | finite set of cells (cell z = closed unit square with lower-left corner z) plus an anchor point, used only when the cell set is empty | yes; the anchor encodes a line piece's point |
| `FootprintVertices T` | nonempty: all corners of cells; empty: `{anchor}` | yes (our `verts_of`); checked DOM below |
| `BoundaryFootprintEdges T` | unit edges {z, z+1} with exactly one of the cells z, z−i in T; {z, z+i} with exactly one of z, z−1 in T | yes: edges of the topological boundary |
| `BoundaryFootprintVertices T` | nonempty: endpoints of boundary edges; empty: `{anchor}` | yes for nonempty tiles. For a line piece Trellis puts its point on the "boundary"; our k ignores line pieces. The two agree at interior points because a line piece's point is never interior to T₀ (REPORT 3.2, "degenerate subtiles"; 0 cases to 1500 here, and the mutant that drops the anchor convention is equivalent) |
| interior footprint vertex | `x ∈ FootprintVertices T ∧ x ∉ BoundaryFootprintVertices T` | yes: = our "4 incident squares in T" (`interior_boundary`), checked INT; also `interior_all_incident` |
| k | `Nat.card {is : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S is.1 is.2)}`: the six labelled occurrences, both members of each ± pair counted | yes at interior points (checked K, equal at every interior vertex to c = 1500) |
| `TileCentroid T` | nonempty: mean of cell lower-left corners + (1/2, 1/2) (centre of mass of the union of squares); empty: the anchor | yes |
| `GaussianRealPoint x` | (Re x, Im x) in ℝ² | the centroid indicator `GaussianRealPoint x = TileCentroid T` is our 1[x = cent T_P] (checked CEN) |
| `FourNeighborLaplacian` | f(x+1)+f(x−1)+f(x+i)+f(x−i) − 4f(x) | yes |
| `ProperBandQuadruple q` | `SemiProperQuadruple q` and every parent curvature < child curvature | yes. `SemiProperQuadruple` = base ((1,1+2z),(1,1+2z+2i),(0,1),(0,−1)), z ∈ ℤ[i], closed under rotate (q0,q2,q3,q1) and successor (2q0+2q2+2q3−q1, q0, q2, q3): exactly our `enumerate_quads` moves (`soddy`, rotations). Our quadruples (z = 0, one vertical period) are among them; my independent enumeration reproduced every one of our circles with the same parent order (check OCC-parents) |
| `BandCircle` | a pair (c, c·centre), c > 0, occurring in some `SemiProperQuadruple` | contains our circles. It also contains all 2ℤ[i]-translates (z ranges over ℤ[i]), so "∀ C : BandCircle" covers our band and more |
| `CircleMatrix C` | ½[[r + Re z₀, Im z₀],[Im z₀, r − Re z₀]], z₀ = w/c, r = 1/c (`BandCircleEuclideanData`) | = our `AC` |
| `TilingLattice C` | ℤ² if c = 1; else the subgroup generated by the incoming parent vectors `BandVectors.1 (q j.succ) (q 0)` | = our Λ = span(v_i0) up to the global sign, which does not change a lattice |
| `BandPrototile` | inductive: line ⟨∅, x⟩ at (0, ±1); unit ⟨{x}, anchor⟩ at (1, 1+2z); decompose: proper q, six pieces that are prototiles of the parents, cell union, footprint inclusion, centroid offsets ±½(v − iv) with v = v(q_{i+2}, q_{i+1}) (Trellis indices) | Def. 7.1, with Trellis's vector sign |
| `BandSubtileOccurrence q T i s S` | S is a prototile of `q i.succ`, footprint(S) ⊆ footprint(T), and the decompose centroid offset | the three geometric clauses of one piece; no odometer data |
| `TileOdometer` | inductive: line (domain = {x}); unit (an odometer translation of `CurvatureOneOdometer z`, value Im z at 1+i, on a one-cell tile); decompose (as `BandPrototile`, plus six sub-odometers that are `TileOdometer`s of the parents, domain = union of their domains, **equal** values on each sub-domain, pairwise compatibility, slope offsets ±½(Re a − Im a, Im a + Re a), a = a(q_{i+2}, q_{i+1}), required only for positive-curvature pieces) | Def. 9.3 with the corrected base Im z. The slope is `PartialOdometerSlope`: the mean discrete gradient over the squares whose four corners lie in the domain, not over the cells. L8's tocheck.py found these square sets equal to the cells for every h₀ to 1500; my SLOPE check uses Trellis's definition directly |
| `GlobalOdometerExtends g h` | ∃ c, g = h.value + c on h.domain | yes ("g extends h up to a constant") |
| `BandPeriodicOdometer C` | ∃ (T, h, g): `BandPrototile C T`, `TileOdometer C T h`, g extends h, the Λ_C cocycle g(x+v) = g(x) + ⟨x, a⟩ + g(v) with A_C v = a, and a periodic remainder after subtracting ½xᵀA_Cx and a linear term | Lemma 10.1 for Trellis's canonical g |

Two remarks on the cocycle as written (`hcocycle`): putting x = 0 gives g(0) = 0, so any g satisfying it is
normalised at 0. Our g_C satisfies the weak form (`L8Bridge.WeakCocycle`, constant K_v instead of g(v)); g_C − g_C(0)
satisfies the strong form, and `GlobalOdometerExtends` is unaffected by the shift. This matters only if one applies the
hypothesis-form theorems to our own g_C.

---

## 3. Theorem by theorem

### 3.1 `interior_lower_bound_all` (InteriorCount.lean l.330): FAITHFUL WITH NOTE
- **Says.** Let q be a proper band quadruple, T a band prototile of q 0 with a tile odometer h, and g any integer
  function extending h. Let S i s be six occurrences (prototile of the parent q i.succ, footprint inside T's, the
  prescribed centroid offset) whose cells union to T's cells, each carrying a tile odometer hs i s that g also
  extends. Then at every interior footprint vertex x of T with k(x) ≥ 2,
  Δg(x) ≥ 3 − k − 1[x = centroid of T].
- **Our row 12.** "Lap g_P ≥ 3 − k − 1[cent] at k ≥ 2 points of int T_P, every P." Interior, k, the centroid
  indicator, the sign and the index range all match (sec. 2; checked numerically in sec. 5). The paired pieces
  T_1^± both count, as in ours; line pieces are counted by Trellis only at their own point, which is never interior.
- **Which g.** Any g that extends a `TileOdometer` and its six sub-odometers. No cocycle or global hypothesis: the
  statement is local, as it should be (all four neighbours of an interior x lie in the footprint). So it applies to
  Trellis's canonical g (sec. 4) and to our g_P as soon as our recursive odometer is a `TileOdometer`.
- **Note.** That last identification (our Def. 9.3 construction is a Trellis `TileOdometer`) is the remaining
  statement-level link for using it on *our* g_P. L8 checked it clause by clause to c = 1500 (tocheck.py); my sec. 5
  run re-checks the top-level clauses (cells, footprint, centroid offsets with Trellis's own vectors, slope offsets
  with Trellis's own a-vectors and slope definition) to 1500. That the pieces are themselves `TileOdometer`s follows
  by induction on c from the same top-level check at every smaller circle, provided a translate (plus affine term) of
  a `TileOdometer` is again one; I did not check that lemma in Trellis, nor the pairwise `OdometerCompatibility`
  clause (annals_odo's E96 gluing check covers the latter numerically). So for our g_P this stays "to c = 1500". The alternative route, citing only Trellis's canonical g and
  transporting by uniqueness, needs the same identification, so it is not avoided by switching g.

### 3.2 `interior_count_le_four` (l.291): FAITHFUL
- **Says.** Same setting (without hs, hsub, hrest; g and h appear only as hypotheses): k(x) ≤ 4 at every interior
  footprint vertex.
- **Ours.** Our row 8 ("subtiles overlap only in Q") was cited to exclude k ≥ 5. The Lean statement gives k ≤ 4
  directly, for every proper quadruple. Matches our numerics: max k = 4, only at Ford/Diamond circles (annals_odo
  L103; my K4 check).

### 3.3 `interior_lower_bound` (Bridge.lean l.115): FAITHFUL
- Same as 3.1 restricted to k ∈ {2,3,4}; the value table of `BandOdometerInteriorTable` (k = 2: 1, centre 0;
  k = 3: 0; k = 4: −1, centre −2) is reproduced exactly on our data (TAB, sec. 5), so the table itself, not only the
  bound, agrees with ours (annals_odo L103 has the same exact values).

### 3.4 `canonical_interior_lower_bound` (Canonical.lean, 6305851): FAITHFUL
- **Says.** For every band circle C, Trellis's canonical (T, h, g) satisfies the base hypotheses and either
  (a) there are (q, S, hs) with q proper, q 0 = C, every hypothesis of `interior_lower_bound_all` true and the bound
  holding at every interior x with k ≥ 2, or (b) c ≤ 1 and T has no interior footprint vertex.
- This is the canonical instance asked for: it shows the hypotheses of 3.1-3.3 are jointly satisfiable for every
  c > 1 (with `canonical_decomposes`: for c > 1 case (a) is the only one possible), and gives row 12 for Trellis's g.
  For c = 1 (one cell) and c = 0 (no cell) there is indeed no interior vertex, so (b) is the correct geometric
  statement.

### 3.5 `lower_bound_transfer_all`, `lower_bound_transfer` (Unique.lean l.207, InteriorCount l.354) and `lap_eq_canonical` (Unique l.181): MISMATCH
- **Says.** For c > 1 and any g₁ that extends a `TileOdometer` (T₁, h₁) of C with domain = footprint, T₁ + Λ_C an
  exact tiling, and the weak cocycle: **there exist** q, T, S and u such that q is proper with q 0 = C, T is a band
  prototile of C decomposed into occurrences S, and Δg₁(x + u) ≥ 3 − k − 1[cent T] at every interior x of T with
  k ≥ 2 (k counted on S). `lap_eq_canonical`: there exist (T, h, g, u), T a prototile with a tile odometer h extended
  by g, with Δg₁(x) = Δg(x − u) for all x, and Δg₁ = 1 on (web of T) + u.
- **Our need.** "Row 12 (resp. 13) for our g_C" means the bound at the interior points of *our* tile T₁, with k
  counted on *our* six subtiles (resp. Δg_C = 1 on ∂T₁ + Λ_C).
- **Defect.** Nothing in the conclusion relates u, T or S to T₁. Since all band prototiles of C are translates of one
  another, T + u = T₁ + w for some w, but the statement does not say w ∈ Λ_C, so it does not put the bound at our
  tile's points. (The proofs do have the link: `odometer_unique_affine` discards the first conjunct
  `T₁.cells = (TileTranslation T₂ u).cells` of `TileOdometerTranslationUniqueness` with a `-` pattern, Unique.lean
  l.148.) The statements are true and, by `canonical_transfer_instance`, non-vacuous; they are just weaker than the
  use claimed for them in TRELLIS_CHECK secs. 6, 7.1, 7.3 and 8.1.
- **Fix (either).** (i) Export the link: add `T₁.cells = (TileTranslation T u).cells` (and, for the transfer of
  row 12, that our occurrences are the S translated by u, which follows from `BandPrototileCentroidUnique` and the
  centroid clause) to the conclusions of `odometer_unique_affine`, `lap_eq_canonical` and the transfer theorems.
  (ii) Drop them for our purpose: `interior_lower_bound_all` and `web_lap_eq_one` apply to (T₁, h₁, g₁) directly. The
  transfer theorems need `TileOdometer C T₁ h₁` as a hypothesis anyway, which is exactly what the direct route needs
  (plus our decomposition data, which a `decompose`-constructed `TileOdometer` provides, and for the web the strong
  cocycle, which g₁ − g₁(0) satisfies). Route (ii) needs no new Lean.
- **Severity.** Low for the chain: no conclusion of ours is wrong, and route (ii) closes it. But the README sentence
  "L8 has also written Lean proofs that derive the forms we use" should not be read as covering our own g_C through
  these three theorems until (i) is done or (ii) is stated.

### 3.6 `web_lap_eq_one`, `web_lap_ge_one` (Bridge l.66, l.79): FAITHFUL WITH NOTE; `canonical_web` (l.93): FAITHFUL
- **Says.** If T is a band prototile of C with tile odometer h, g extends h and satisfies the Λ_C cocycle (strong
  form), then Δg = 1 (resp. ≥ 1) at every boundary footprint vertex of every translate T + v, v ∈ Λ_C.
  `canonical_web`: every band circle has such (T, h, g), with Δg = 1 on its web. It is `BandPeriodicOdometer` composed
  with `PeriodicBoundaryWebLaplacian`, both Trellis nodes.
- **Our row 13.** "Lap g_C ≥ 1 (LAP: = 1) on the web", web = ∂T_C + Λ_C. Matches; it is stronger (= 1) and holds for
  every band circle, with no (M)/N̄ hypothesis. My WEB check confirms Δg = 1 at every Trellis boundary vertex of T₀ for
  our g to 1500 (v = 0; Λ-periodicity of Δg is annals_odo's own L101 check).
- **Note.** For our g_C: normalise g_C(0) = 0 (sec. 2) and supply `TileOdometer` for our odometer (as in 3.1).

### 3.7 `canonical_maximality` (Bridge l.165): FAITHFUL WITH NOTE; `maximality_fform` (l.147): FAITHFUL WITH NOTE; `canonical_maximality_instance` (6305851): FAITHFUL
- **Says.** `canonical_maximality` is the root `BandOdometerTheorem` (one of Trellis's five human-approved root
  statements) restated: for every band circle there is g : ℤ² → ℤ with two-sided growth ½xᵀA_Cx + o(|x|²), Δg ≤ 1,
  quasi-periodic on L_C with a = A_C v, and maximal in the f-form: every f ≥ g with Δf ≤ 1 has f − g bounded.
  `maximality_fform` is `BandOdometerMaximality`: the same f-form for any (T, h, g) satisfying the listed hypotheses.
- **Our use.** (A2): m(C) is not in int Γ₃ (paper.md (A2); one-sided witnesses, LEMMA_BR.md). Our route was Lemma BR'
  plus "no finite stable set" (P1-P3, which needs the lower half of 10.3). The f-form gives the conclusion of Lemma BR'
  directly: if f has Δf ≤ 1 and f ≥ ½xᵀ(A_C + δI)x − o(|x|²), then f − g → +∞ (g's upper growth is enough), so
  f + M ≥ g for some M, and the f-form makes f + M − g bounded, a contradiction. The Corollary step of LEMMA_BR.md then
  applies unchanged. So `canonical_maximality` gives (A2) for every band circle with no input from Lemma 10.3, about
  Trellis's g, which is all (A2) needs: (A2) is a statement about A_C, not about our g_C.
- **Note 1.** This three-line implication is ours and is not in the bridge; it should be written where (A2) cites
  Trellis.
- **Note 2.** `maximality_fform` has no c = 1 canonical instance (TRELLIS_CHECK 8.3; the c = 1 tile and tiling facts
  live inside Trellis's proof of `BandOdometerTheorem`). Harmless: `canonical_maximality` covers c = 1.
  `canonical_maximality_instance` discharges every hypothesis for c > 1 from named Trellis nodes
  (`BandTileSimultaneousInduction`, `BandTileTopologyApplication`, `BandPeriodicSuperharmonicity`,
  `tileOdometer_domain`; Trellis also has `PositiveCurvatureTileOdometerDomain` for the last).

### 3.8 `ford_maximality_fform`, `diamond_maximality_fform` (Bridge l.34, l.48): FAITHFUL WITH NOTE
- **Says.** For every Farey parameter P (p ∈ ℤ, q > 0 coprime, with its Farey parents) and every f ≥ FordOdometer P
  with Δf ≤ 1, f − FordOdometer P is bounded; the same for DiamondOdometer K, k ≥ 1.
- **Is FordOdometer our g_{p,q}?** `FordOdometer` is defined as the unique family with: the q = 1 formula
  x₁(x₁−1)/2 + p x₁x₂; ⌈p x₁x₂ / q⌉ on [0,q]² minus [2,q−2]²; the three translation laws for (0,−q), (q,q₁), (−q,q₂);
  and the four parent prescriptions on [0,q₁]², [q₂,q]², [q₁,q]×[0,q₂], [0,q₂]×[q₁,q]. I compared these line by line
  with lines/L23/annals_fd.py `ford_square` and its `gens`: identical, including the parent conventions
  (p₁q − q₁p = 1 with q₁ < q, p₂q − q₂p = −1 with q₂ > 0; for q = 1, (1,0) and (p−1,1)) and the ceiling (Lean's
  `-((-a)/b)` with b > 0 is the ceiling, like Python's `-((-a)//b)`). The Diamond definition (three translation laws
  and the closed form |x₁|(|x₁|−1)/2 − (x₁−x₂)²/4 on the same diamond domain) is likewise identical to annals_fd.py's.
  So, by Trellis's uniqueness, FordOdometer and DiamondOdometer are our sec. 4 odometers in sec. 4's normalisation.
- **Note.** Our (A2) at Ford/Diamond circles also needs the growth matrix of these g to be A_C. That part is clause 2
  of `Ford/DiamondExceptionalMaximality` plus `Ford/DiamondExceptionalMatrixLatticeIdentification`, which the bridge
  statements drop. Since `canonical_maximality` covers Ford and Diamond circles anyway (they are band circles), these
  two theorems are redundant for (A2); they matter only if a text cites "Prop. 4.3 for g_{p,q}" specifically.

### 3.9 `odometer_unique_affine` (Unique l.137): FAITHFUL WITH NOTE; `extension_unique` (l.55): FAITHFUL
- `extension_unique`: two functions extending the same tile odometer (domain = footprint of T), both weak Λ_C
  cocycles, with T + Λ_C covering ℤ², differ by a constant. Correct reading of "same tile odometer + same cocycle ⇒
  same g up to a constant".
- `odometer_unique_affine`: for two tile odometers of one band circle with cocycle extensions (the first with domain =
  footprint and an exact tiling), g₁(x) = g₂(x − u) + ⟨a, x⟩ + c for some u, a, c. This is the "unique up to
  translation and affine terms" of rows 9 and 20, at the level of global functions. Note: it drops the tile relation
  T₁ = T₂ + u (cause of 3.5). Rows 9/20 at the tile-odometer level are Trellis's `TileOdometerTranslationUniqueness`
  itself, which keeps it.
- Helpers. `lap_translate_affine` (Δ of a translate plus affine is the translated Δ), `cocycle_vec_eq`,
  `weakCocycle_of_cocycle`, `covers_of_tiling`, `footprint_incident_cell`, `boundary_incident_cell`,
  `interior_all_incident` (= our INT identity), `diamond_cell_re`, `no_interior_of_card_le_one`,
  `tileOdometer_domain`: each says what its docstring says. `general_descent_count_le_one`, `general_count_le_four`,
  `diamond_count_le_four` are stated in Trellis's internal layout-certificate and Diamond objects
  (`BandOrderedGeneralLayoutCertificate`, `DiamondRecursiveQuadruple`, `DiamondCellDomain`), whose definitions I did not
  read. They are not consumed by our proof; only `interior_count_le_four`'s statement is, and it uses only the core
  definitions of sec. 2. A wrong reading of those internal objects could not make `interior_count_le_four` false,
  given that it compiles.

---

## 4. Vacuity

| theorem | hypotheses jointly satisfiable for every band circle? | canonical instance (at 6305851) |
|---|---|---|
| `interior_lower_bound(_all)`, `interior_count_le_four` | yes for c > 1 (all discharged); c ≤ 1: no interior vertex exists, so the conclusion is empty for a geometric reason | `canonical_interior_lower_bound` + `canonical_decomposes` |
| `web_lap_eq_one`, `web_lap_ge_one` | yes, every band circle including c = 1 | `canonical_web` |
| `maximality_fform` | yes for c > 1 (all discharged); c = 1 not exported, conclusion covered by `canonical_maximality` | `canonical_maximality_instance` |
| `lower_bound_transfer(_all)`, `lap_eq_canonical`, `odometer_unique_affine` | yes for c > 1 with g₁ = canonical g | `canonical_transfer_instance` |
| `ford/diamond_maximality_fform`, `canonical_web`, `canonical_maximality`, `canonical_interior_lower_bound` | no hypotheses beyond the parameter | n/a |

Non-vacuity of the *conclusions* on real data: to c = 1500 our tiles have interior vertices with k = 2, 3 and 4,
including centre points with k = 2 and k = 4 (sec. 5), and they satisfy the top-level `TileOdometer` clauses, so the
row 12 table is exercised in every case it states.

At the earlier commit 0e61024 (before Canonical.lean) only `canonical_web` and `canonical_maximality` existed; the
row 12 and Lemma 10.5 hypothesis forms then had their hypotheses discharged only inside proofs. That gap is closed at
6305851. Canonical.lean is, like the rest of the bridge, compiled only in L8's session.

---

## 5. Independent numerical cross-check

`analysis/referee_30/trellis_k_check.py` (run with `python3 -I`; reads our tiles from lines/L23/annals_odo.py). I
wrote the Trellis definitions from the Lean source by hand: `FootprintVertices`, `BoundaryFootprintEdges`,
`BoundaryFootprintVertices` (line pieces as empty tiles anchored at their point), `TileCentroid`,
`GaussianRealPoint`, `PartialOdometerSlope`, and Trellis's vector recursion (`RecursiveVectorSystem`: base values,
successor rule, rotation), run from Trellis's own base and not from our vectors. annals_odo's own k, interior set,
centre and vectors are used only as the comparison side.

Checks on every circle 1 < c ≤ K of one vertical period: DOM (footprint = domain of our h₀), INT (Trellis interior =
ours), K (Trellis k = our k at every interior vertex), CEN (centroid indicator), OCC (centroid clause of
`BandSubtileOccurrence` with Trellis's vectors under the dictionary `S i true` = our (i+1, −); footprint inclusion),
SLOPE (the `decompose` slope clause with Trellis's a-vectors and `PartialOdometerSlope`), CELL (cell union), K4,
TAB (the exact table of `BandOdometerInteriorTable`), BOUND (3 − k − 1[cent] ≤ Δg), MORE (the table's last clause for
k ∉ {2,3,4}), WEB (Δg = 1 at every boundary footprint vertex of T₀).

| run | circles | interior vertices by Trellis k | centre points | web points | slope clauses | result |
|---|---|---|---|---|---|---|
| K = 600 (`k_check_600.log`) | 1228 | k0 306840, k1 32856, k2 26286, k3 4072, k4 62 | k=2: 110, k=4: 2 | 104544 | 6652 | PASS |
| K = 1500 (`k_check_1500.log`, 2 min 10 s) | 4024 | k0 2798640, k1 182848, k2 154886, k3 14096, k4 102 | k=2: 270, k=4: 2 | 557664 | 22348 | PASS |

Both k-histograms are identical to annals_odo's own (`lines/L23/annals_odo_600.log`, `annals_odo_1500.log`), as they
must be if the two definitions of k agree pointwise; check K tests the pointwise agreement. No k = 3 point is a centre
(consistent with annals_odo's "k = 3 never at the centre").

Mutants at K = 300 (`k_check_mut_*_300.log`), each a one-line change:

| mutant | change | expected | result |
|---|---|---|---|
| edge | boundary edge = both adjacent cells in T | FAIL | FAIL (INT 498, K 6832, WEB 51154) |
| cent | `TileCentroid` without the +1/2 | FAIL | FAIL (OCC 380, CEN 498, TAB 84, BOUND 56) |
| dict | `S i true` = our (i+1, +) (the naive dictionary) | FAIL | FAIL (OCC 2988, SLOPE 2576) |
| fin3 | k counts indices i, not occurrences (i, s) | FAIL | FAIL (K 1908, TAB 994, BOUND 994, MORE 914) |
| tab3 | table value −1 at k = 3 | FAIL | FAIL (TAB 1528) |
| slopesign | x-slope sign flipped | FAIL | FAIL (SLOPE 2488) |
| noanchor | line pieces have no boundary point | equivalent at interior points: PASS | PASS |

The `noanchor` result is the numerical form of REPORT 3.2's remark: whether line pieces count towards k is irrelevant
at interior points, so the Trellis convention and ours cannot disagree there.

---

## 6. What I did not check

- Any Lean proof, and whether anything compiles. I did not build Trellis or the bridge (instructed). In particular I
  did not check that the `rfl` closing `q 0 = C.1.1` after `generalize … at hT hodo; cases hodo` (Unique.lean l.238,
  InteriorCount l.385, Canonical l.129) elaborates as intended; that is a compile question, and the bridge has been
  compiled only in L8's session.
- The definitions of Trellis's internal layout objects used only in helper statements (sec. 3.9), `LatticeTile`,
  `TileBordering`, and `PrimitiveVectorOrientation`. `RegularTileFamily`, `ExactTileTiling`, `IntegralityLattice`,
  `IntegerSuperharmonicRepresentative`, `QuadraticGrowthAtInfinity`, `BoundedDifference` I read; they say what
  TRELLIS_CHECK sec. 2 says.
- That our recursive odometers are `TileOdometer`s below the top level (recursion, `OdometerCompatibility`); see 3.1.
- Lambda-periodicity of Δg and the web on translates other than v = 0 (annals_odo's own L101/WEB checks cover them;
  I did not re-implement them).
- The Ford/Diamond identification beyond reading the two definitions against annals_fd.py; I ran nothing on them.
- The (A2) conversion of 3.7 is a three-line argument I wrote here; it is not refereed and not in Lean.
- Whether Trellis's root statements mean the printed Annals theorems (TRELLIS_CHECK sec. 1); I only checked what the
  bridge statements need.

## 7. Recommendations

1. Fix or retire the transfer theorems (3.5): either export the tile link in `odometer_unique_affine`,
   `lap_eq_canonical` and `lower_bound_transfer(_all)`, or state in TRELLIS_CHECK and README that our g_C is covered by
   applying `interior_lower_bound_all` and `web_lap_eq_one` to our own decomposition, given the `TileOdometer`
   identification (cert to 1500).
2. Write the three-line f-form ⇒ Lemma BR' conclusion step (3.7) where (A2) cites Trellis; with it, (A2) for every
   circle rests on a human-approved Trellis root and no longer needs the lower half of Lemma 10.3.
3. Keep "locally compiled only" on every bridge claim until a second session or CI builds it.

---

## 8. Follow-up read: L8 up to 4196d0f (Own.lean, A2.lean, TRELLIS_CHECK secs. 8-10)

**Read.** Integration branch `claude/sleepy-newton-ik980m` at fcf9b4d, which contains L8 up to 4196d0f (also the head
of `claude/line-L8-lean`). Deltas from 6305851 only: `Own.lean` (new), `A2.lean` (new), `Unique.lean` and
`InteriorCount.lean` (conclusions extended), TRELLIS_CHECK secs. 8-10. Same rules as before: read only, no Lean built.

### 8.1 Verdicts on the deltas

| theorem | our use | verdict |
|---|---|---|
| `own_interior_lower_bound` | USES row 12 at any `TileOdometer`'s own tile, every k ≥ 2 | **FAITHFUL WITH NOTE** |
| `own_web_lap_eq_one` | USES row 13 on the web of any `TileOdometer`'s own tiling | **FAITHFUL WITH NOTE** |
| `strong_cocycle_of_weak` | g − g(0) satisfies the strong cocycle | FAITHFUL |
| `odometer_unique_affine` (extended) | uniqueness up to translation, now with T₁.cells = (T₂ + u).cells and the empty-tile anchor clause | FAITHFUL |
| `lap_eq_canonical`, `lower_bound_transfer(_all)` (extended) | comparison of our g with Trellis's g | FAITHFUL WITH NOTE (relabelled "comparison only"; no longer claimed for rows 12/13) |
| `band_no_strictly_larger` | conclusion of Lemma BR', every band circle | **FAITHFUL** |
| `Gamma3`, `mC` (defs), `mC_circle` | paper.md Γ₃ and m(C) | **FAITHFUL** |
| `mC_add_not_mem_Gamma3` | LEMMA_BR.md Corollary (its δ form) | **FAITHFUL** |
| `A2` | paper.md (A2) | **FAITHFUL WITH NOTE** |
| `quadForm_add_smul_one`, `eShift`, `two_eShift`, `lap_eShift` | helpers | FAITHFUL |

**My MISMATCH (sec. 3.5) is resolved.** No VACUITY RISK in the deltas.

### 8.2 Own.lean (ec2aa34)

- **`own_interior_lower_bound C T₁ h₁ g₁`.** Hypotheses: (T₁, h₁) is a `TileOdometer` of C and g₁ extends h₁; nothing
  else, no cocycle, domain or tiling hypothesis. Conclusion, one of two cases:
  - (a) there are q (proper, q 0 = C), occurrences S i s of T₁ whose cells union to T₁'s, sub-odometers hs i s that
    g₁ extends, and Δg₁(x) ≥ 3 − k − 1[x = centroid T₁] at every interior footprint vertex x **of T₁** with k ≥ 2,
    **k counted on these S**;
  - (b) c ≤ 1 and T₁ has no interior footprint vertex.

  This is row 12 at T₁ itself, as claimed: the points, the centroid and the tile are T₁'s; there is no translation.
  - **Note 1 (whose subtiles).** S is existential: it is the decomposition carried by the `TileOdometer` witness
    (the proof does `cases` on it). For "k counted on *our* six subtiles" one needs our subtiles to be these S. That
    holds by construction if the witness that h_0 is a `TileOdometer` is built by `decompose` from our six pieces (the
    route TRELLIS_CHECK 10.2 describes). It also holds for any witness, because an occurrence of a given (q, i, s) is
    fixed by its centroid (`BandPrototileCentroidUnique`, cells and anchor), and a circle with c > 1 has one parent
    triple, so another witness can only permute labels, which does not change k. Neither fact is in the statement.
    Numerically, my sec. 5 check (OCC, K) already shows that our six pieces satisfy the occurrence clauses with
    Trellis's vectors and give the same k at every interior vertex, to c = 1500.
  - **Note 2 (premise).** "h_0 is a `TileOdometer`" remains a statement about our Python construction. It is
    checked to c = 1500 (L8 tocheck.py; my OCC, SLOPE, CELL and DOM checks at the top level), not proved.
    TRELLIS_CHECK 10.2 states this correctly. It is not needed if the chain cites Trellis's g throughout.
- **`own_web_lap_eq_one C T₁ h₁ g₁`.** Hypotheses: `TileOdometer C T₁ h₁`, g₁ extends h₁, the weak Λ_C cocycle.
  Conclusion: Δg₁ = 1 at every boundary footprint vertex of T₁ + v, v ∈ Λ_C. That is row 13 on our own web
  ∂T₁ + Λ_C. The `BandPrototile` hypothesis of `web_lap_eq_one` is discharged by `TileOdometerBandPrototile`, and the
  g(0) = 0 normalisation of sec. 2 by `strong_cocycle_of_weak` (Δ ignores the constant). Same Note 2.
- **`strong_cocycle_of_weak`.** From g(x+v) = g(x) + ⟨x, a⟩ + K, put x = 0: K = g(v) − g(0); then g − g(0)
  satisfies the strong form. Correct.
- **Exported link (Unique.lean).** `odometer_unique_affine` now concludes T₁.cells = (TileTranslation T₂ u).cells and,
  if T₁ is empty, T₁.anchor = (T₂ + u).anchor, with the same u as in g₁(x) = g₂(x − u) + affine. The direction is
  right (from `TileOdometerTranslationUniqueness` with T = T₁, U = T₂). `lap_eq_canonical`, `lower_bound_transfer`
  and `lower_bound_transfer_all` export T₁.cells = (T + u).cells. So a point x interior to the canonical T gives
  x + u interior to T₁, and Δg₁(x + u) is now located on our tile. k there is still counted on the canonical S, not on
  S + u; that S + u equals our subtiles is again the centroid-uniqueness fact of Note 1, not stated. TRELLIS_CHECK
  now calls these "comparison only" and points rows 12 and 13 to Own.lean, which is the right reading.

### 8.3 A2.lean (ec2aa34, 4196d0f)

- **`band_no_strictly_larger C`.** For Trellis's g from the root `BandOdometerTheorem C` (superharmonic representative
  of A_C, cocycle on L_C), for every δ > 0 there is no f : ℤ² → ℤ with Δf ≤ 1 and
  f(x) ≥ ½xᵀ(A_C + δI)x − ε|x|² for |x|² ≥ R(ε), every ε > 0. This is the conclusion of Lemma BR' (LEMMA_BR.md
  l.27-29) word for word, one-sided growth included, for Trellis's g in place of g_C.
- **`Gamma3`.** Symmetric A with some w : ℤ² → ℤ, Δw ≤ 3 and w(x) ≥ ½xᵀAx − ε|x|² outside a ball, every ε. Verbatim
  paper.md l.158-159 and LEMMA_BR.md l.24, with o(|x|²) in the same ε-R form as Trellis's `QuadraticGrowthAtInfinity`.
  Not trivially small: I ∈ Γ₃ (w = e), and for the unit circle C = (1, 1), m(C) = diag(2, 1) ∈ Γ₃
  (w = e + x₁(x₁−1)/2, Δw = 3), so (A2) is a real boundary statement there, not vacuous.
- **`mC` and `mC_circle`.** m(C) = A_C + I (LEMMA_BR.md l.40-41). I redid `mC_circle` by hand: with
  A_C = ½[[r + x₁, x₂],[x₂, r − x₁]], the triple (a, b, c) = (A₁₁ + 1, A₂₂ + 1, A₁₂) gives a − b = x₁, 2c = x₂,
  a + b − 2 = r, which is paper.md's map (centre (a − b, 2c), radius a + b − 2) sending m(C) to C. Correct.
- **`mC_add_not_mem_Gamma3`.** A witness w for m(C) + δI gives f = w − e with Δf = Δw − 2 ≤ 1 and
  f ≥ ½xᵀ(A_C + δI)x − o(|x|²), the linear term −(x₁ + x₂)/2 absorbed into ε. This is exactly LEMMA_BR's
  Corollary proof (l.42-44: "f = w − e … contradicts Lemma BR'"), with `band_no_strictly_larger` in the role of
  Lemma BR'. **The step from `band_no_strictly_larger` to (A2) is what the Corollary does.** The Corollary itself
  only proves "m(C) + δI ∉ Γ₃ for all δ > 0" and calls that "not in int Γ₃". `A2` adds the last topological step.
- **`A2 C`.** No open U ⊆ M₂(ℝ) with m(C) ∈ U and U ∩ {symmetric} ⊆ Γ₃. That is "m(C) ∉ interior of Γ₃ in the
  subspace topology of the symmetric matrices S²". Proof: t ↦ m(C) + tI is continuous, so U contains some
  m(C) + δI, which is symmetric, contradiction.
  - **Is relative interior our meaning? Yes.** Γ₃ ⊆ S² by definition (paper.md l.158: "real symmetric 2×2 matrices"),
    so its interior in all of M₂(ℝ) is empty, and that reading would make (A2) say nothing. Everywhere our proof uses
    int Γ₃ it compares symmetric matrices. Lines/L9/PROOF.md l.235-240: the viscosity sub/supersolution tests
    "D²φ not in int Γ₃", with D²φ a Hessian, and (G2) "cl Γ₃ − εI inside int Γ₃". The Corollary's own proof shows
    the δI direction only, which is a statement in S². So the S²-relative reading is the one used.
  - **Note 1 (which circles).** `A2` is for every Trellis `BandCircle`: positive curvature, in some
    `SemiProperQuadruple` with base z ∈ ℤ[i], so the 2ℤ[i]-periodic family of bands [2 Re z, 2 Re z + 2]. paper.md
    l.161-164 defines the packing as "the strip between x = −2 and x = 2 generated by the unit circles centred at
    (±1, 2n) together with those lines". Read literally, that list omits the line x = 0, so the region between the two
    columns of unit circles is a curvilinear quadrilateral (corners (0,0), (1,1), (0,2), (−1,1)), and circles such as
    Trellis's (4, 1+4i) (centre (1/4, 1), radius 1/4, tangent to x = 0) would not be generated. Our own construction
    (annals_odo base ((1,1),(1,1+2i),(0,1),(0,−1))) and Trellis both include x = 0. Our circles are all band circles
    (sec. 2), so `A2` covers them. This is a wording fix for paper.md (add "and the line x = 0", i.e. the union of the
    bands [−2, 0] and [0, 2]); it does not affect the Lean. TRELLIS_CHECK 10.1 correctly says the identification of
    `BandCircle` with the paper's packing is not re-proved there.
  - **Note 2 (what it replaces).** LEMMA_BR's Corollary is conditional ("if g_C satisfies the hypotheses of Lemma
    BR'"), and those hypotheses (no finite stable set for Δg_C) are what P1-P3 prove, using the lower half of
    Lemma 10.3. `A2` uses only the root `BandOdometerTheorem` and nothing about g_C. So, granting Trellis's root (a
    human-approved statement, kernel-checked proof) and the local-only build, (A2) for every band circle no longer
    depends on Lemma 10.3, row 12 or row 13. paper.md's status text for (A2) should say so once the build is
    reproduced outside L8's session.

### 8.4 TRELLIS_CHECK sec. 8 spot check (6 rows against the Lean at fcf9b4d)

| row | Lean | table accurate? |
|---|---|---|
| `own_interior_lower_bound` | Own.lean l.24-40 | yes: hypotheses (TileOdometer, extension only), cases (a)/(b), k on "these S i s", centroid of T₁ |
| `own_web_lap_eq_one` | Own.lean l.86-91 | yes: weak cocycle, Δg₁ = 1 on ∂(T₁ + v), v ∈ Λ_C |
| `odometer_unique_affine` | Unique.lean l.137-150 | yes, including the anchor clause |
| `lower_bound_transfer` | Unique.lean l.211-228 | yes: T₁.cells = (T + u).cells, k ∈ {2,3,4} counted on the canonical S |
| `band_no_strictly_larger` | A2.lean l.33-44 | yes: root g, representative of A_C, L_C cocycle, one-sided growth |
| `A2` | A2.lean l.259-261 | yes: interior relative to the symmetric matrices |

One stale count: the sec. 8 header says `AxiomCheck.lean` lists "37 after sec. 9". At fcf9b4d the bridge has **42**
theorems/lemmas (sec. 10 added `mC_circle`, `two_eShift`, `lap_eShift`, `mC_add_not_mem_Gamma3`, `A2`), and I checked
by script that the 42 names declared with `theorem`/`lemma` in `TrellisBridge/*.lean` are exactly the 42
`#print axioms` lines in `AxiomCheck.lean`. Four `def`s (`WeakCocycle`, `Gamma3`, `mC`, `eShift`) are not listed, as
expected. No `sorry`, `admit` or `native_decide` in the bridge files (grep). I did not run `#print axioms`.

### 8.5 Not checked in this follow-up

- Compilation and proofs of Own.lean and A2.lean (as before, nothing built).
- TRELLIS_CHECK 10.2's claims about `TileOdometerExists` and `TileOdometerReindexedDecomposition` (I did not open
  those nodes); they are not used by any bridge statement.
- No new numerics: the deltas are statement-level, and the sec. 5 run already covers the occurrence and k data that
  Own.lean's Note 1 relies on.
