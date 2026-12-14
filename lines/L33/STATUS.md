# L33 status: Lean topology for Lemmas T and G

Base: TauCeti @ `36c3a6a`, Lean v4.37.0-rc2, Mathlib `a7bad5ae` (choice and build evidence: PHASE_A.md).
Build: `lake build` in this directory. Axioms: `lake env lean AxiomCheck.lean` (every top theorem
`[propext, Classical.choice, Quot.sound]`). No `sorry`, no `axiom`, no `native_decide` / `implemented_by` / `unsafe` /
`ofReduceBool` (grep over `L33Topology/`: 0 hits).

| item | Lean | status |
|---|---|---|
| phase A | `lakefile.toml`, `lake-manifest.json` | **done**: TauCeti @36c3a6a |
| B: theta-curve, HOL Light form | `L33.theta_curve_inside_cases` (Theta.lean) | **proved** |
| B: cross-cut corollary | `L33.crosscut_split` (Theta.lean) | **proved** |
| tool: local sides | `L33.local_sides`, `subset_inside_or_subset_outside`, `notMem_filledHull_of_unbounded` (LocalSides.lean) | proved |
| tool: gluing arcs | `L33.injective_trans`, `injective_symm` (Arcs.lean) | proved |
| C1: Lemma T (i) | `L33.concat_arc` (Concat.lean) | **proved** |
| C2: Lemma T (ii)-(iii) | `L33.LemmaT.jordan_J`, `L33.LemmaT.lemmaT` (LemmaT.lean), tools `PlaneGraph.crosscut`, `meets_inside_of_local_sides` | **proved** |
| C3: three C^1 arcs at a vertex | distinct rays: `L33.three_sectors`, `L33.theta_sectors_A`, `L33.theta_sectors_B` (ThreeSectors.lean; core in Sectors.lean, Radial.lean). Parent-cusp case (two arcs on one ray): `L33.cusp_sectors`, `L33.theta_cusp` (CuspSectors.lean) | **proved** (both cases) |
| C4: Lemma G | `L33.LemmaG.lemmaG` (LemmaG.lean); parts `LemmaGInit.init`, `LemmaGStep.step`, `LemmaG.side`, `nested_cover`, `nested_disjoint` | **proved** |
| 11.4 corner sector | topology: `L33.corner_sectors`, `L33.two_arc_sectors`, core `L33.Win2.sides` (CornerSectors.lean). Inside: `L33.corner_inside`, `L33.corner_inside_cone` (CornerCone.lean, HexCone.lean). Hexagon cones: `hex_cone_am/_mb`, `hexY_cone_am/_mb`, `hex_corners_open`. Composed at all four corners: `L33.fill_corner_am`, `fill_corner_mb`, `fillY_corner_am`, `fillY_corner_mb` | **proved**, given LPS Thm 7.1 (F ⊆ Z) and LPS Thm 5.5 (C¹ tangent rays) as named inputs |
| `hfillD` (N 11.4, child-cusp) | `L33.LemmaT.hfillD_cone_P`, `hfillD_cone_Y`, core `hfillD_of_corner`, `corner_third`, `two_arc_third` (FillD.lean, CornerSectors.lean) | **proved** in all patterns: child-cusp (P side, walls, Y side with same-sign Λ_Y) and the Y-side parent-cusp pattern (`hfillD_cusp_cone`, FillDCusp.lean) |
| group D placements | `L33.LemmaT.hA12_P`/`_Y`; `L33.LemmaGStep.stepHyps_Y`/`_P`; `L33.LemmaGInit.hband_of_wall`, `hseam_of_axis`, `hY0_of_region`, `hP0_of_region` (PlacementT.lean); generic `arc_inside_above/below/left/right`, `subset_inside_above/below`, `isPreconnected_between` (Placement.lean) | **proved** from local graph pictures (named geometric inputs) |

Definitions: `L33.inside K := filledHull K \ K` (HOL Light's `inside` for compact `K`: the union of the bounded
components of `Kᶜ`), `L33.outside K := (filledHull K)ᶜ`. TauCeti's `filledHull K` is
`{x | IsBounded (connectedComponentIn Kᶜ x)}`; `IsJordanCurve C` is `Nonempty (C ≃ₜ Circle)`. An arc is an injective
`Path a b` in `ℂ` (unit-interval parametrisation).

## B. Theta-curve theorem

**Lean** (`L33.theta_curve_inside_cases`): for `c₁ c₂ c : Path a b` injective, with
`range c₁ ∩ range c₂ = range c₁ ∩ range c = range c₂ ∩ range c = {a, b}` and
`(range c ∩ inside (range c₁ ∪ range c₂)).Nonempty`:
`Disjoint (inside (c₁ ∪ c)) (inside (c₂ ∪ c))` and
`inside (c₁ ∪ c) ∪ inside (c₂ ∪ c) ∪ (range c \ {a, b}) = inside (c₁ ∪ c₂)`.

**Source**: HOL Light `Multivariate/moretop.ml` `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE` (hypotheses: three simple paths
from a to b, a ≠ b, pairwise meeting in {a, b}, `path_image c ∩ inside(c₁ ∪ c₂) ≠ ∅`; the same two conclusions);
Isabelle `split_inside_simple_closed_curve`. Match: EXACT (HOL's `a ≠ b` follows from injectivity; HOL's `inside` of
the compact path image equals `L33.inside`). The proof is not a port: it applies TauCeti's general crosscut
decomposition `Path.IsCrosscut.disjoint_and_union_filledHull_sdiff`.

**Corollary** (`L33.crosscut_split`), the form the brief asks for: Jordan curve `J = range α ∪ range β`
(α, β arcs a → b, `range α ∩ range β = {a, b}`), arc τ a → b with `range τ \ {a, b} ⊆ inside J`. Then
`range τ ∪ range α` and `range τ ∪ range β` are Jordan curves; their insides are disjoint and with
`range τ \ {a, b}` make up `inside J`; closed form: their filled hulls cover `filledHull J` and meet exactly in
`range τ`; "exactly two": every connected component of `inside J \ range τ` is one of the two insides, and each inside
is such a component.

## C1. Lemma T (i), NOTES sec. 7.4

| NOTES 7.4 (i) | Lean `L33.concat_arc` (any metric space) |
|---|---|
| arcs alpha_j, j ≥ 1, alpha_j from z_{x d_j} to z_{x d_{j+1}} | `γ : ∀ n, Path (p n) (p (n+1))`, `hinj : ∀ n, Injective (γ n)` (n = j - 1) |
| "consecutive alpha_j share exactly z_{x d_{j+1}}" (G2c + (A)) | `hcons : range (γ n) ∩ range (γ (n+1)) = {p (n+1)}` |
| "non-consecutive ones ... are disjoint" (G2c) | `hfar : m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n))` |
| "diameter ≤ 8.68 (dX_j + dY_j) → 0" (G3) | `hdiam : Tendsto (fun n => diam (range (γ n))) atTop (𝓝 0)` |
| "around S(x)": contacts converge to S(x) (G3) | `hp : Tendsto p atTop (𝓝 q)` |
| "S(x) is on no fill" (G2c) | `hq : ∀ n, q ∉ range (γ n)` |
| conclusion: Gamma_x^{(y)} := closure of ∪ alpha_j is a simple arc from z_xy to S(x) | `∃ Γ : Path (p 0) q, Injective Γ ∧ range Γ = insert q (⋃ n, range (γ n)) ∧ closure (⋃ n, range (γ n)) = insert q (⋃ n, range (γ n))` |
| recursion Gamma_x^{(y)} = alpha_1 ∪ Gamma_x^{(x ⊕ y)} | apply the theorem to the shifted sequence `γ (n+1)`; the range identity is then set algebra |

Note on the hypothesis "→ S(x)": NOTES derives it from (G3), which bounds every fill of the subtree by
6.51 (dX + dY) of S(x). The Lean hypotheses (`hdiam`, `hp`) are exactly what the proof uses. What the NOTES
calls "diameters to 0" alone would not give convergence of the endpoints; it is (G3)'s localisation at S(x) that does.

## C2. Lemma T (ii)-(iii), NOTES sec. 7.4 with the sec. 9.2 / 11.4 placements

Setting (LemmaT.lean): a plane graph `G : PlaneGraph LemmaT.src LemmaT.tgt` with 6 vertices and 9 edges (numbering in
the file header: `v 0..5 = z_ab, z_am, z_mb, S(a), S(m), S(b)`; `E 0..8 = alpha_1(a), Gamma_a^(m), S([a,m]), S([m,b]),
Gamma_b^(m), alpha_1(b), A1, A2, A3`). `G.EU S` is the union of the edges in `S`. A `PlaneGraph` is: distinct vertices,
each edge an arc between its two vertices, two distinct edges meeting only in common endpoints.

| NOTES 7.4 / 9.2 / 11.4 | Lean |
|---|---|
| (i) for the chains: Gamma_a^(m), Gamma_b^(m), Gamma_m^(a) = A1, Gamma_m^(b) = A2 are simple arcs | `G.arc 1, 4, 6, 7` (supplied by C1 `concat_arc`) |
| (A): alpha_1(a), alpha_1(b), A3 are simple arcs (Apollonian curves); S([a,b]) simple (Theorem 1) | `G.arc 0, 5, 8` and `G.arc 2, 3` |
| (A) + (G2c): "the two Gammas share only fill(a,m,b), whose a- and b-arcs meet only at z_ab"; "the other fills ... have no common contacts"; "the Gammas meet the seam only at S(a), S(b)"; cut arcs' "relative interiors are disjoint from J_ab and from each other"; "A1, A2 meet only at S(m)" | `G.meet` (two distinct edges meet only in common endpoints) and `G.v_inj` (the six points distinct) |
| (ii) J_ab is a Jordan curve | `jordan_J : IsJordanCurve (G.EU {0,1,2,3,4,5})` |
| 9.2: "A1 and A2 lie inside" J_ab | hypotheses `hA1`, `hA2`: `(G.E 6 ∩ inside J_ab).Nonempty`, same for `E 7`. Discharged from the local picture by `meets_inside_of_local_sides` (see below) |
| 7.4 (iii), "placement of A2, referee 3a B2": A2 lies in J' | proved inside `lemmaT` (z_mb is not in the closed hull of J_am, because that hull meets J_ab only in the arc z_am → S(a) → S(m)) |
| (A) + (G2c): int fill(a,m,b) misses A1, A2 | hypothesis `hfillA : Disjoint (inside F) (G.E 6 ∪ G.E 7)`, `F = G.EU {8,5,0}` |
| 11.4: int fill(a,m,b) lies in D | hypothesis `hfillD : (inside F ∩ inside D).Nonempty`, `D = G.EU {7,6,0,5}` |
| "A3 lies in D" | proved from `hfillD`, `hfillA` (inside F ⊆ inside D, then A3 ⊆ closure (inside F)) |
| (iii) the interior of J_ab is the disjoint union of int fill(a,m,b), int P_m patch, int G(a,m), int G(m,b), and A1, A2, A3 minus endpoints | `inside J_ab = inside J_am ∪ inside J_mb ∪ inside F ∪ inside P ∪ relint A1 ∪ relint A2 ∪ relint A3`, the seven sets `Pairwise` disjoint; `J_am = G.EU {6,2,1}`, `J_mb = G.EU {7,3,4}`, `F`, `P = G.EU {8,7,6}` all Jordan curves |
| "the P_m patch is the Jordan domain bounded by A1 ∪ A2 ∪ A3"; G(a,m) := int J_am | these are definitions in NOTES, so `inside P`, `inside J_am` are them |
| int fill(a,m,b) | `inside F`. `L33.eq_inside_of_frontier_eq`: a bounded open set with frontier `F` is `inside F`. So int fill = inside F once (A) gives that the fill's interior is bounded with frontier the three arcs |

Placement lemma `L33.meets_inside_of_local_sides` (NOTES 9.2, "A1, A2 inside J_ab"). Hypotheses, all geometric:
- an open `N ∋ x₀ ∈ J` with `N \ J = N₁ ∪ N₂`, both preconnected ("near x0, J_ab is the graph alone");
- a point `q ∈ N₁` on a connected unbounded set `R` missing `J` ("the vertical segment [p, q] meets J_ab only at x0",
  extended upward: "above the graph there are no P-side points");
- `A` meets `N₂` ("A1, A2 leave S(m) into the P side").
Conclusion: `A` meets the inside of `J`. The proof uses `local_sides`: the two local sides lie in different components.

7.4 (iv) is formalized in LemmaTIter.lean; see the section on Lemma T (iv) below.

## C3. Three C¹ arcs at a vertex of a theta-curve, NOTES sec. 11.4

NOTES 11.4: "if three arcs leave a vertex of a theta-curve with distinct tangent rays, the three faces near the vertex
are the three sectors." NOTES applies this at z_am on the P side, the top wall, and the Y side with equal signs. The
Y-side parent-cusp case (N l. 947-958) has two arcs along the same ray `ρ_a`. It is covered separately: see "C3, cusp case"
below. (Referee R30, docs/referee_31.md F1, found that an earlier version of this file claimed the cusp case
under `theta_sectors_A/B`. That claim was wrong; it is corrected here.)

| NOTES | Lean `L33.theta_sectors_A` / `_B` (ThreeSectors.lean) |
|---|---|
| a theta-curve: three arcs from the vertex `a` to `b`, pairwise meeting only at `a, b` | `c₁ c₂ c : Path a b` injective, `range c₁ ∩ range c₂ = range c₁ ∩ range c = range c₂ ∩ range c = {a, b}`, `c` meets the inside of `c₁ ∪ c₂` (which arc crosses is a label choice) |
| its three faces | `outside (c₁ ∪ c₂)`, `inside (c₁ ∪ c)`, `inside (c₂ ∪ c)`; `L33.theta_faces` proves they are open, pairwise disjoint, miss the arcs, cover the complement, and each arc lies in the closure of the two faces it bounds |
| C¹ arcs with tangent rays at the vertex | `C1Start cᵢ vᵢ`: `cᵢ.extend` has right derivative `vᵢ ≠ 0` at 0, a derivative on `(0, δ)` continuous at `0⁺` |
| distinct tangent rays | `vᵢ = ‖vᵢ‖ e^{i βᵢ}` with the three angles strictly increasing within one turn: `β₁ < β₂ < β < β₁ + 2π` (order A) or `β₁ < β < β₂ < β₁ + 2π` (order B); every configuration of distinct rays is one of these after adding multiples of 2π |
| "near the vertex the three faces are the three sectors" | for each sector, each direction `φ` strictly inside it: `∃ r > 0, ∀ t ∈ (0, r), polar a t φ ∈` the face bounded by the two arcs that bound the sector (the outside of `c₁ ∪ c₂` for the sector between `c₁` and `c₂`) |

The general form `L33.three_sectors` takes three C¹ arcs and any three faces with the face properties listed above.

Proof outline (Sectors.lean, Radial.lean):
- `radial_control`: near `a`, each arc stays in the window `|arg ((z-a)/vᵢ)| < α`, and each circle `‖z-a‖ = ρ < r`
  meets it exactly once, because `‖γ(t)-a‖²` is strictly increasing on `[0, t₁]`.
- A point off the arcs at radius `ρ < r` is joined along its circle, without crossing an arc, to the radial segment of
  its gap (`ray_subset_of_mem`).
- Each arc touches the two faces it bounds (closure), and these faces must contain the rays of the two gaps next to
  it. Comparing arcs `0` and `1` gives the sector of gap `0` (`sector_zero`); relabelling cyclically (`rot`) gives the
  other two gaps.

### C3, cusp case (N 11.4, Y side, Q crosses 1, l. 947-958)

NOTES: "a's arcs of both fills leave z along the same ray ρ_a (a has a cusp). Tangent rays alone do not fix their order.
But each arc lies in its outer triangle, which has a side on l_a, and by strict convexity it meets l_a only at z; so
α₁(a) and α₂(a) lie in opposite open half-planes of l_a ..., which fixes the cyclic order."

| NOTES | Lean `L33.theta_cusp` / `L33.cusp_sectors` (CuspSectors.lean) |
|---|---|
| α₁(a), α₂(a) leave z along the same ray ρ_a | `c₁, c₂` with `C1Start` and tangent vectors `v₁ = ‖v₁‖e^{iβ}`, `v₂ = ‖v₂‖e^{iβ}` (same angle) |
| "lie in opposite open half-planes of l_a" | `s₁ : ∃ ρ₁ > 0, ∀ z ∈ range c₁, z ≠ a → ‖z-a‖ < ρ₁ → 0 < Im((z-a)/v₁)`, `s₂` likewise with `Im < 0`, i.e. near `a` only |
| the third arc (A1 along -ρ_m, or m's fill arc along ρ_m) | `c` with tangent angle `β₃`, `β < β₃ < β + 2π` |
| "fixes the cyclic order" and the faces near z | the common tangent ray lies in the cusp face (outside of `c₁ ∪ c₂` in `theta_cusp`); directions in `(β, β₃)` lie in the face between `c₁` and `c`; directions in `(β₃, β + 2π)` in the face between `c` and `c₂` |

**Correction (referee R30, docs/referee_31.md sec. 7).** The version at 9cd76e5 stated `s₁`, `s₂` globally, for all `z ≠ a` on the arcs. In `theta_cusp` both arcs end at `b`, so `z = b` gives `Im((b-a)e^{-iβ}) > 0` and `< 0` at once: the hypotheses were contradictory and the theorem vacuous (R30's Lean proof of `False`: analysis/referee_31/ThetaCuspVacuous.lean). The proof only uses `s₁`, `s₂` within radius `R` of `a`, so they are now localised to a ball (`exists_cuspData` shrinks `R` to the ball). `cusp_sectors` is fixed the same way. A satisfiability witness is in the section "Satisfiability witnesses" below.

Proof: the sector core is generalised to open angular windows `(lo i, hi i)` that may touch (`WinData`). With the
half-planes, the two cusp arcs have windows `(β - α, β)` and `(β, β + α)`, which meet at `β`. The common tangent ray
is then off all arcs and serves as the reference ray of the thin cusp face. After that the combinatorics is the same
as in the strict case (`WinData.sectors`). The strict case is the special case of windows `β i ± α`.

How 11.4 uses it: the corner of fill(a, m, b) at `z` is a right-angle sector between the tangent rays, so a direction
`φ` strictly inside it has `polar z t φ ∈ int fill(a, m, b)` for small `t`. That step is the geometric input (A)/(H-L'),
not part of C3. C3 then puts those points in the stated face, and connectedness of int fill (missing the arcs) puts
all of int fill there.

## C4. Lemma G, NOTES sec. 11.3, Steps 0-4

Three plane graphs (numbering in the file headers):
- `LemmaGInit` (9 vertices, 13 edges): `∂Q` (top wall, axis, the side η = 3/4, left wall), the line η = h, the seam,
  and the chains of `Y_0` and `P_0`.
- `LemmaGStep` (7 vertices, 10 edges): one step `R_{n+1} → G^Y(n,n+1), G_W(n,n+1), Y_n, R_n`. The P side uses the same
  graph with the left wall: `G^P(n,n+1), G^L(n,n+1), P_n`.
- `LemmaG.lemmaG`: `G₀` initial, and sequences `GY k`, `GP k` (`k = 0, 1, ...` is `n = -1, -2, ...`).

| NOTES 11.3 | Lean |
|---|---|
| each chain is a simple arc (Lemma T (i) for seam chains, "the same proof for wall chains", (G2c-side), (B1)) | edges of the plane graphs are arcs (`PlaneGraph.arc`); C1 `concat_arc` supplies them |
| "the two chains of a cut meet only at their common point" ((alpha_Y), 11.2, (B1), (E3), (beta3)); "not meeting the current boundary except at the endpoints" ((gamma_Y), (B1), (alpha_Y), (G2c-side)(1), (E3)) | `PlaneGraph.meet` (two distinct edges meet only in common endpoints) and `v_inj` |
| Step 0: η = h is a cross-cut of Q | `init` hypothesis `hband`: the line meets the inside of `∂Q` |
| Step 1: (E3) "the seam ... with interior in int C" | `hseam`: the seam meets the inside of the cap `C` |
| Step 2 start: the cut of `Y_0` against the axis; Step 4 start: the cut of `P_0` against the axis and the line η = h | `hY0`, `hP0`: the chains meet the insides of `C_Y`, `C_P` |
| Step 2, "(a) leaves S(n) ... ; (b) leaves (w_n, 0) ...", precise version (referee 3a 1.2) | `StepHyps.ha`, `.hb`: cuts (a), (b) meet the inside of `R_{n+1}` (by local sides: `meets_inside_of_local_sides`) |
| cut (c), referee 3a B1 fix: "G_W(n,n+1) ... lies in the strip w_n ≤ ξ ≤ w_{n+1}; the wall part of (c) lies in w_{n-1} < ξ < w_n" (B1) | `StepHyps.hc`: (c) meets the inside of `R_{n+1}`; `StepHyps.strip`: the curve of `G_W` lies in a closed convex `Sg` that the wall chain of (c) minus `(w_n, 0)` misses |
| "the closure of G^Y(n,n+1) misses (w_n, 0)" | proved (the closed hull of `G^Y` meets `∂R_{n+1}` only in `Γ^S_{Y_{n+1}}(n) ∪ S([n,n+1])`) |
| "(b) enters the rest, not G^Y"; "(c) enters R''" | proved in `step` |
| "the theta-curve theorem gives each piece as a Jordan domain bounded by the arcs listed" | `step`, `init`: the curves are Jordan; closed hulls split, insides disjoint |
| the regions of consecutive steps fit together (R_n is the next step's R_{n+1}; the wall [0, w_n] is [0, w_{n-1}] ∪ [w_{n-1}, w_n], the seam likewise) | `hYmatch`, `hPmatch`, `hY0match`, `hP0match`: equalities of the boundary curves as sets; `hYO`, `hPO`: vertex 0 is the corner |
| Step 3: "R_n lies in the disc of radius C lam^{-n} about the corner" (G3, B1) | `hYball`, `hPball` with radii `εY k, εP k → 0` |
| "the intersection of all R_n is the corner point, and Q minus the corner is covered" | `nested_cover` |
| conclusion: Q is the union of the closures of the listed regions and the corner; interiors pairwise disjoint; each closed region bounded by a Jordan curve | `filledHull ∂Q = insert corner (⋃ π, filledHull (curve π))`; `Pairwise (Disjoint on inside ∘ curve)`; `∀ π, IsJordanCurve (curve π)`, over `π : Piece` = band, `Y_0`, `P_0`, `ystep k j`, `pstep k j` |
| Q = [0, 1/2] × [0, 3/4] | `L33.LemmaG.lemmaG_Q` (Rectangle.lean): with `hQ : ∂Q-curve of G₀ = frontier Q`, `Q = insert corner (⋃ π, filledHull (curve π))`. Uses `filledHull_frontier_of_convex` (closed bounded convex K = filledHull (frontier K)) and `filledHull_frontier_Q` |
| "Inside each gap, Lemma T gives the tiling into fills, Ford patches and subgaps" | separate: C2 |

The NOTES Remark after Step 4 (two-sided corner localisation) is marked "not proved and not used" there, and is not
formalized here.

## Lemma T (iv), NOTES sec. 7.4 (iv): iterating (iii) over the Farey tree

Who uses it: (G4), the tiling statement, is consumed in NOTES sec. 4.2 row 2c (C¹ across the seam) and row 3''
(|N'| = 0: the residual after depth d lies in the depth-d gaps). It is also consumed by PROOF.md row T and the
"patches" discussion at PROOF.md l. 395. (iv) is what turns the node-wise (iii) into the statement about all of
G(a, b), so it is used and is formalized.

| NOTES 7.4 (iv) | Lean (LemmaTIter.lean) |
|---|---|
| the subtree of [a, b] | nodes `σ : List Bool`; children `false :: σ` ([a, m]) and `true :: σ` ([m, b]) |
| (iii) at every node | `NodeHyps (G σ)`: the four C2 hypotheses at every node |
| the child gaps G(a, m), G(m, b) are bounded by J_am, J_mb | `hL`, `hR`: the child's J curve equals the parent's J_am, J_mb (equalities of sets) |
| "the depth-d residual ... is contained in the countable union of the arcs" (finite depth) | `cover_depth d`: inside J_root = cells of depth `< d` ∪ insides of depth-`d` gaps; `depth_disjoint`: depth-`d` gaps pairwise disjoint |
| "intersecting over d with (G3)" | `cover_limit`: hypotheses: depth-`d` gap curves lie in balls of radius `ε d → 0` (G3), and every gap curve meets the root seam arc S([a, b]) (at S(a_σ), by definition of the node's gap) |
| "every point of cl G(a, b) is in an open fill, an open patch, on an arc, or on the seam" | `cover_limit_closed`: filledHull J_root = J_root ∪ ⋃ σ, cells σ; `cells_disjoint`: cells of different nodes are disjoint |

## Hypothesis ledger (for a referee)

One row per explicit hypothesis of each top theorem. "Hand proof" says where the fact is established. Abbreviations:
N = lines/L10/NOTES.md, L11 = lines/L11/NOTES.md. "Strength" compares the Lean hypothesis with the hand statement:
- **=** means equivalent;
- **weaker** means the Lean hypothesis assumes less, so the hand statement implies it and the Lean theorem is at least as strong as needed;
- **added** means NOTES does not state it.

### `concat_arc` (C1, N 7.4 (i))

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `hinj`: each `γ n` injective | alpha_j are simple arcs | (A): LPS Thm 5.5 / Def 5.6 [R]; N 7.4 (A) | = |
| `hcons`: `range γn ∩ range γ(n+1) = {p(n+1)}` | "consecutive alpha_j share exactly z_{x d_{j+1}}" | (G2c) + (A), N 7.4 (i); closed-fill form from (G2c-side)(1b) and the strict-convexity step, N 9.2; (G2c-side) certified in L11 1.5, 2.5, 3.7-3.8 | = |
| `hfar`: non-consecutive disjoint | "non-consecutive ... no common contact, hence disjoint" | (G2c-side)(1a), N 9.2; L11 as above | = |
| `hdiam`: `diam → 0` | "alpha_j lies in a set of diameter ≤ 8.68 (dX_j + dY_j) → 0" | (G3), N 8.1-8.2 | weaker (no constant) |
| `hp`: `p n → q` | contacts converge to S(x) | (G3): contacts within 2.17 (dX+dY) of S(a), N 7.4 | **added**: NOTES uses it without stating it (FINDINGS logs this) |
| `hq`: `q ∉ range γn` | "S(x) is on no fill" | (G2c-side)(2), N 9.2 | = |

### `LemmaT.lemmaT` and `LemmaT.jordan_J` (C2, N 7.4 (ii)-(iii), 9.2, 11.4)

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `G.arc 1, 4, 6, 7` (chains are arcs) | Lemma T (i) for Gamma_a^(m), Gamma_b^(m), A1, A2 | C1 `concat_arc` | = |
| `G.arc 0, 5, 8` | fill arcs alpha_1(a), alpha_1(b), A3 simple | (A), LPS [R] | = |
| `G.arc 2, 3` | S([a,m]), S([m,b]) simple | Theorem 1, N 1.2 | = |
| `G.meet` (distinct edges meet only at common endpoints) | "the two Gammas share only fill(a,m,b) ...", "other fills ... no common contacts", "Gammas meet the seam only at S(a), S(b)", "cut arcs' relative interiors disjoint from J_ab and from each other", "A1, A2 meet only at S(m)" | (A) + (G2c-side)(1a)(1b)(2), N 7.4 (ii)-(iii), N 9.2; L11 | = (one condition covering the NOTES sentences) |
| `G.v_inj` (six points distinct) | z_ab, z_am, z_mb, S(a), S(m), S(b) distinct | contacts are not seam points ((G2c-side)(2)); distinct Farey pairs give distinct contacts (L11 3.8 (II), 4.5) | **added** (implicit in NOTES) |
| `hA1`, `hA2`: A1, A2 meet inside J_ab | "A1, A2 inside" | N 9.2 (vertical segment and local sides); `meets_inside_of_local_sides` turns the local data into this | weaker (meets, not "lies in") |
| `hfillA`: inside F misses A1 ∪ A2 | "int fill(a,m,b) ... misses J_ab, A1, A2 (G2c)" | (G2c) / (G2c-side), N 7.4 (iii) | = |
| `hfillD`: inside F meets inside D | "int fill(a,m,b) is in D" | now discharged by `hfillD_cone_P` / `_Y` (child-cusp pattern; see its ledger). N 11.4: uses C3 (`theta_sectors_A`/`_B` for distinct rays; `theta_cusp` for the Y-side parent-cusp case, N l. 947-958) plus (H-L'), N 9.1; the corner-sector input (A), now `fill_corner_am` / `corner_inside_cone` given LPS Thm 7.1 and LPS Thm 5.5 (see the 11.4 corner sector ledger) | weaker (meets, not "in") |

### `three_sectors`, `theta_sectors_A`/`_B` (C3, N 11.4)

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| theta hypotheses (`h₁ h₂ hc`, pairwise intersections `{a,b}`, `hin`) | "a vertex of a theta-curve" | the theta-curve at z_am in N 11.4: J_am with a's chain arc and A1, (G2c-side) | = |
| `C1Start cᵢ vᵢ`, `vᵢ ≠ 0` | "C^1 arcs" with tangent rays | Apollonian arcs are C^1 with nonzero tangent (A), (H-L') rays N 9.1; chain arcs at z start with a fill arc | weaker (only right-C^1 at the vertex) |
| ordered angles `β₁ < β₂ < β < β₁ + 2π` (or B) | "distinct tangent rays" | rays explicit in N 9.1 (Theorem 5) | = for distinct rays. The parent-cusp case (two equal rays) is **not** covered by these theorems; see `theta_cusp` |
| `theta_cusp`, `cusp_sectors`: equal angles `β` for `c₁, c₂`; `s₁`, `s₂` (opposite open half-planes of the common tangent line, within some radius of `a`) | parent-cusp case: "α₁(a) and α₂(a) lie in opposite open half-planes of l_a" | N 11.4 l. 950-953 (each arc in its outer triangle, which has a side on l_a; strict convexity); numerical check: referee 3a test E | weaker (local; NOTES' statement is global for the two fill arcs, which do not share a far endpoint) |
| `three_sectors` only: `Fopen, Fdisj, Fmiss, Fcover, adj` | "the three faces" | proved for theta-curves by `theta_faces` | — (no hand counterpart; discharged in Lean) |

### `corner_sectors`, `corner_inside`, `corner_inside_cone`, `fill_corner_am` (11.4 corner sector)

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `c₀ c₁ : Path a b` injective, `range c₀ ∩ range c₁ = {a, b}` | the boundary of fill(a, m, b) as two arcs from the corner `z` (m's arc, then the rest; a's arc, then the rest) | (A): fills are Jordan domains bounded by three Apollonian arcs; arcs concatenated by `concat_isArc` | = |
| `C1Start c₀ v₀`, `C1Start c₁ v₁` with `v₀ = k₀ (c_m - z)`, `v₁ = k₁ (c_a - z)`, `k₀, k₁ > 0` | "the corner rays ρ_m, ρ_a point at the apexes" | **LPS input: LPS Thm 5.5 (C¹ arcs, tangent rule; L8 takes the rule as a definition)**, with L10 Theorem 5: the apexes lie on the tangent lines (`L33.Hex.apex_a`, `apex_m`, `apex_b`, Y side `apexY_*`, **re-proved from L8** Hexagon.lean / Hexagon2.lean). The ray orientation (towards the apex, not away) is part of the LPS input (N 9.1) | = |
| `hF : filledHull (range c₀ ∪ range c₁) ⊆ convexHull (hexagon)` (`fill_corner_am`); `hF`, `hK` (`corner_inside_cone`) | "F ⊆ Z" | **LPS input: LPS Thm 7.1** (an acute gap's fill lies in its hexagon; L8's (E3)) | = |
| `hZ : filledHull ⊆ {w : 0 ≤ cross v₀ (w - a)}` (`corner_inside`) | the fill is on one side of the tangent line `l_m` | from `hF` and `hex_cone_am` (Z lies in the corner cone; proved here) | weaker (half-plane, not cone) |
| `0 < cross v₀ v₁` (`corner_inside`), `huw` (`corner_inside_cone`) | the corner is convex (right angle, N 9.1) | `hex_corners_open` (proved here, `s ≠ 0`) | = |
| ordered angles `β₀, β₁` and `φ₀ ∈ (β₀, β₁)`, `φ₁ ∈ (β₁, β₀ + 2π)` (`corner_sectors`) | "two arcs leave z with distinct tangent rays" | as for C3 | = |
| `hr : 0 ≤ r`, `hs : s ≠ 0`, `z₀` (`fill_corner_am`, hexagon lemmas) | Theorem 5's frame: `r = k_b/k_a`, scale `s = c Λ_P` (Λ_Y on the Y side, any sign), translation to `z_ab` | L10 Theorem 2 (L8 `Contact.lean`) | = |

Conclusion of `fill_corner_am`: every direction `p (c_m - z) + q (c_a - z)`, `p, q > 0`, points into the inside of the
fill near `z = z_am`. This is N 11.4's "The fill(a, m, b) corner is the sector (ρ_a, ρ_m)", in the form used by C3 and
`hfillD`. The other three corners are composed in Lean as well: `fill_corner_mb` (P side and walls; `c₀` is b's arc
toward `c_b`, `c₁` is m's arc toward `c_m`), and `fillY_corner_am` (`c₀` a's arc, `c₁` m's arc) and `fillY_corner_mb`
(`c₀` m's arc, `c₁` b's arc) on the Y side. The Y orientation is reversed because of the coordinate swap, and
`corner_inside_cone` checks it: it needs `cross u w > 0`, which `hex_corners_open` proves for each corner.

### `LemmaT.hfillD_cone_P` / `_Y`, `hfillD_of_corner` (`hfillD`, N 11.4 l. 937-944, child-cusp)

Conclusion: `lemmaT`'s hypothesis `hfillD` (inside F meets inside D) exactly. The route is an alternative to N 11.4's argument (E1 outside D, instead of the theta-curve at `z_am`); same conclusion. The chain arcs' `C1Start` (`dc`, `d₈`) comes from `exists_C1_chain` (ChainC1.lean).

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `hA1`, `hA2` | A1, A2 inside J_ab | as for `lemmaT` (the same hypotheses) | weaker (meets) |
| `γA`, `γa`, `γc`, `c₈`: injective paths from `z_am` with ranges `E6`, `E0`, `E1`, `E8 ∪ E5` | A1, a's fill arc α₁(a), a's chain arc α₂(a), m's fill arc A3 followed by α₁(b), as simple arcs | (A); `c₈` by `concat_isArc` | = |
| `dA`, `d₈`: C¹ with tangents positive multiples of the cone edge `u` (P) / `w` (Y). `d₈` is for the chain arc A3 + α₁(b); `exists_C1_chain` gives it from A3's `C1Start` | "A1 = m's chain arc, ray ρ_m (the same ray as m's arc of fill(a, m, b): m's cusp)" | (H-L'), N 9.1; LPS Thm 5.5 (group A) | = |
| `da`, `dc`: tangents `ka w` and `-(kc ka w)` (P; `u` on the Y side). `dc` is for a's chain arc; `exists_C1_chain` gives it from its first fill arc's `C1Start` | "α₁(a) tangent ray ρ_a; α₂(a) ray -ρ_a (a is smooth through z)" | (H-L'), N 9.1; LPS Thm 5.5 | = |
| `huw : 0 < cross u w` | the fill corner is convex (right angle) | `hex_corners_open` | = |
| `hF : filledHull F ⊆ K`, `hK : K ⊆ Cone z_am u w` | F ⊆ Z, Z in its corner cone | LPS Thm 7.1 (input), and `hex_cone_am` (P side, walls) / `hexY_cone_am` (Y side), proved | = |

What the proof uses beyond these hypotheses, all proved in Lean:
- `D` is a Jordan curve (`jordan_D`, from the plane graph).
- `D` lies in the closed hull of `J_ab` (`D_subset_filledHull`, from `hA1`, `hA2`), so a's chain arc `E1` lies outside
  `D` (`relint_E1_outside_D`, with `filledHull_filledHull_subset`). This is an **alternative route** to N 11.4's
  conclusion. NOTES argues that "the sector next to α₂(a) belongs to int J_am", via the theta-curve at `z_am`; Lean
  uses "E1 is outside D" instead, and needs no theta-curve.
- `E1` leaves into the reflex sector of `D`'s corner, so the convex sector `(ρ_a, ρ_m)` is the inside of `D` near
  `z_am` (`two_arc_third`; only `D`'s two corner arcs need radial control, `two_arc_sectors` now asks for the face
  cover only near the corner).
- The fill's corner is the same sector (`corner_inside_cone`). A common point gives `hfillD`.

Not covered: the Y-side parent-cusp pattern (Q crosses 1, N l. 947-958). There a's two arcs leave `z_am` on the same
ray, so `E1` is tangent to a boundary ray of `D`'s corner rather than strictly inside a sector. That case stays hand,
via `theta_cusp` and the cusp separation `s₁`, `s₂` (group A).

### Group D placements (`PlacementT.lean`; N 9.2, N 11.3)

Common form. Near a point `s`, the Jordan curve `J` is a graph:
- `hgraph`: `J ∩ box = graph of f`, or `ξ = g(η)` for a vertical wall or axis;
- `hside`: `J` lies, over the strip of the box, on one closed side of that graph.

An arc leaving `s` that lies on the same closed side (`h6`, `h7`, `h8`) and whose relative interior misses `J` (proved
from the plane graph) then has its relative interior inside `J`. The far point `q` and its ray, the "local sides", and
the "connected, disjoint from J, so inside" step are proved.

| item | Lean | geometric inputs (named) | hand source | strength |
|---|---|---|---|---|
| `lemmaT` `hA1`, `hA2` | `LemmaT.hA12_P`, `hA12_Y` (box at `S(m)`) | `hgraph`: near S(m), J_ab is the seam graph alone (Theorem 1; the Gammas are compact and miss the seam). `hside`: J_ab in the closed P (Y) side over the strip. `h6`, `h7`: A1, A2 in the closed P (Y) side ((G2c-side)(2): they lie in P-side hexagons). `hs`: S(m) in the box | N 9.2, "A1, A2 inside J_ab" | = (NOTES argues at a seam point S(c), c ≠ m, then moves along the seam; the Lean box sits at S(m) itself, which needs the same graph picture there) |
| step `ha`, `hb`, `hc` | `LemmaGStep.stepHyps_Y` (seam box at S(n), top-wall box at (w_n, 0)); `stepHyps_P` (seam box at S(n), left-wall box) | `hgraph`, `hside` for `R_{n+1}` at both points (Theorem 1, (G2c-side)(2), (B1): the region lies between wall and seam); `h6`, `h8`: cuts (a), (c) on the closed Y (P) side; `h7`: cut (b) in `{η ≥ 0}` (`{ξ ≥ 0}`) ((B1), (beta3)) | N 11.3 Step 2, "(a) leaves S(n) into the Y side; (b) leaves (w_n, 0) into η > 0" (referee 3a 1.2), and (c) | = |
| init `hband` | `LemmaGInit.hband_of_wall` (box at (0, h)) | `∂Q` near (0, h) is the left wall; `∂Q` and the line η = h lie in `{ξ ≥ 0}` | N 11.3 Step 0 (elementary) | = |
| init `hseam` | `LemmaGInit.hseam_of_axis` (box at S(0)) | the cap near S(0) is the axis ξ = 1/2; the cap and the seam lie in `{ξ ≤ 1/2}` (Theorem 1) | (E3), "interior in int C" | weaker ((E3) gives the whole interior; Lean needs only the local picture at S(0)) |
| init `hY0`, `hP0` | `LemmaGInit.hY0_of_region`, `hP0_of_region` | the open Y (P) side of the cap `U = between 0 1/2 l u` misses `C_Y` (`C_P`) (`hUC`: the cap's edges are the wall, the axis, the seam and η = h); a box at a seam point with the graph picture; `hUb`: `U` meets that box on its side; `hchain`: the chain meets `U` ((G2c-side)(2), (beta3)) | N 11.3 Step 2 start / Step 4 | = |

**Is the box at S(m) usable for `hA12_P` / `hA12_Y`?** Yes. The `J` there is `J_ab = E0 ∪ ... ∪ E5`. A1, A2 and the
other arcs at `z_am` are not part of it, and the only pieces of `J_ab` through `S(m)` are the two seam pieces
`S([a, m])`, `S([m, b])`. In detail:
- The pieces of `J_ab` are `α₁(a)`, `Γ_a^{(m)}`, `S([a, m])`, `S([m, b])`, `Γ_b^{(m)}` and `α₁(b)`.
- The pieces at `z_am` that end at `S(m)`, i.e. A1 = Γ_m^{(a)}, and similarly A2 at `z_mb`, are the arcs placed by
  `hA1`, `hA2`, not parts of `J`.
- The theta arcs of the later cuts (`Γ_a^{(m)} ∪ S([a, m])`, `α₁(a) ∪ ... ∪ S([m, b])`) reach `S(m)` only through
  the seam pieces, which are the graph.

Argument for `hgraph` at `S(m)`:
1. `α₁(a)`, `Γ_a^{(m)}`, `Γ_b^{(m)}`, `α₁(b)` are compact and miss `S(m)`. They meet the seam at most at `S(a)`,
   `S(b)`, `z`-points off the seam, by (G2c-side)(2) and `G.meet`, and `S(m) ≠ S(a), S(b)` (`v_inj`). So they have
   positive distance `d` from `S(m)`.
2. By Theorem 1, the seam `S([a, b])` is the graph of the continuous `f` over `[ξ(S(a)), ξ(S(b))]`, and
   `ξ(S(a)) < ξ(S(m)) < ξ(S(b))`.
3. Take a box around `S(m)` of diameter `< d`, with `ξ`-range inside `(ξ(S(a)), ξ(S(b)))` and `η`-range containing
   `f` of that `ξ`-range (continuity of `f`). Then `J_ab ∩ box = seam ∩ box = graph of f in the box`.

`hside` (`J_ab` in the closed P side over the strip) is global and is N 9.2's "J_ab lies in the closed P side". `h6`,
`h7` are "A1, A2 lie in P-side hexagons", closed, with `S(m)` on the graph. So NOTES' choice of `S(c)` with `c ≠ m` is
not needed for the Lean form. It moves the comparison point off the endpoints of A1, A2, which matters for NOTES' vertical
segment argument but not here: the Lean arc lemma uses the box only to find points of A1 just above the graph, and the
far point `q` is constructed inside the proof.

The chains of `Y_0`, `P_0` start at corners of the cap (`S(0)`, `(1/2, 0)`, `(0, h)`). There the graph form does not
apply: at `(1/2, 0)` the chain is even tangent to the axis (N 3.1 (e)). So these two use the region `U` instead.
`isPreconnected_between` proves that `U` is connected. That `U` is inside the cap comes from the graph picture at an
interior seam point.

### `LemmaT.hfillD_cusp_cone`, `hfillD_cusp_of_corner`, `corner_cusp` (`hfillD`, Y-side parent-cusp, N 11.4 l. 947-958)

The route is the same as the child-cusp case (E1 outside D; this alternative route does not need a different argument
for the cusp). Only the windows change:
- `D`'s corner at `z_am` has the rays `ρ_a` (E0) and `-ρ_m` (A1). The fill and m's patch lie in the reflex sector
  through `ρ_m`.
- E1 is tangent to `ρ_a` (a has a cusp) but lies on the other side of `l_a` (`s₂`), so its points near `z_am` lie
  strictly inside `D`'s other sector. E0's window is the one-sided cusp window on the fill's side (`sE`).
- `corner_cusp` treats both orientations (`cross va vm > 0` or `< 0`) through `exists_win2_gen` (windows `(β, β + α)` /
  `(β - α, β)` from the half-plane conditions) and `Win2.ray_of_point`.

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `hA1`, `hA2`, paths and ranges | as in `hfillD_cone_P` | as there | as there |
| `dA : C1Start γA (-(kA vm))`, `d₈ : C1Start c₈ (k₈ vm)` | "m's arcs leave along ρ_m (fill(a, m, b)) and -ρ_m (chain fill), so m is smooth. A1 is m's chain arc, along -ρ_m" | N 11.4 l. 953-954; (H-L') N 9.1; C¹ from LPS 5.5 (A.2), `c₈` via `exists_C1_chain` | = |
| `da : C1Start γa va`, `dc : C1Start γc (kc va)` | "a's arcs of both fills leave z along the same ray ρ_a (a has a cusp)" | N 11.4 l. 948-949; `γc` via `exists_C1_chain` | = |
| `sE`, `s₂`: near `z_am`, `E0` on the `vm` side of `l_a`, `E1` on the other side | "α₁(a) and α₂(a) lie in opposite open half-planes of l_a"; α₁(a) on the fill's side | N 11.4 l. 949-951 (A.4: outer triangle with a side on l_a, plus strict convexity) | = (local, which is all NOTES uses) |
| `huw`, `hor`, `hF`, `hK` | fill corner = cone at `z_am` spanned by the apex rays, in either orientation; F ⊆ Z | `hexY_cone_am`, `hex_corners_open` (proved); LPS Thm 7.1 (A.3) | = |

### `LemmaGInit.init` (C4, N 11.3 Steps 0, 1)

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `G₀.arc` | sides of Q and the line η = h are segments; seam simple; chains of Y_0, P_0 simple | segments: elementary; seam: (E3) + Theorem 1, N 11.1; chains: C1 with (G2c-side) and (B1)/(B2), N 11.3 Step 2 "Simplicity" | = |
| `G₀.meet`, `G₀.v_inj` | the cuts meet the boundary only at their endpoints | (E3), (B1), (B2), (beta3), (G2c-side)(2), N 11.1; L11 4.1, 4.3 | = (v_inj **added**, implicit) |
| `hband` | "η = h is a cross-cut of Q" | elementary; "every piece region lies in {η < h}" (B1), (B2), (E3) | weaker (meets) |
| `hseam` | (E3) "interior in int C" | (E3), N 11.1 | weaker (meets) |
| `hY0`, `hP0` | Y_0, P_0 cut off "against the axis" | N 11.3 Step 2 start / Step 4; side placement (G2c-side)(2), (beta3) | weaker (meets). Note (referee R30): on the Y side the placement of Y_0's chains uses 0 < ξ < 1/2 (the chains stay off the axis ξ = 1/2 except at S(0) and (1/2, 0)). (G2c-side)(2) states this for the P side and for the walls but leaves it implicit for the Y side |

### `LemmaGStep.step`, via `LemmaG.StepHyps` (C4, N 11.3 Step 2)

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `G.arc`, `G.meet`, `G.v_inj` | "Simplicity" and "not meeting the current boundary except at the endpoints" | (G2c-side), (alpha_Y), 11.2, (gamma_Y), (B1), (E3), (beta3); L11 3.7-3.8, 4.1-4.5 | = (v_inj **added**) |
| `ha`, `hb` | "(a) leaves S(n) into the Y side; (b) leaves (w_n,0) into η > 0", precise version (referee 3a 1.2) | N 11.3, local sides at relative-interior boundary points | weaker (meets) |
| `hc` | cut (c) enters the region | N 11.3 (referee 3a B1 fix) | weaker (meets); the step "enters R'', not G^Y or G_W" is proved in Lean |
| `strip` (closed convex `Sg ⊇ ∂G_W`, wall chain of (c) minus (w_n,0) misses `Sg`) | "G_W(n,n+1) lies in w_n ≤ ξ ≤ w_{n+1}; the wall part of (c) lies in w_{n-1} < ξ < w_n" | (B1), N 11.1 | = |

### `LemmaG.lemmaG`, `lemmaG_Q` (C4, N 11.3 Steps 2-4)

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `hY0match`, `hP0match`, `hYmatch`, `hPmatch` | "what is left is R_n" and the next step starts from it: the wall [0,w_n] = [0,w_{n-1}] ∪ [w_{n-1},w_n], seam likewise, chains identical | definitions in N 11.3 | **added** bookkeeping (set equalities of curves) |
| `hYO`, `hPO` | vertex 0 is the corner | definition | **added** bookkeeping |
| `hYball`, `hPball`, `hεY`, `hεP` | "R_n lies in the disc of radius C lam^{-n} about the corner" | (G3), (B1) scaling, N 11.3 Step 3 | weaker (any radii → 0) |
| `lemmaG_Q` only: `hQ` (the seven boundary edges form the frontier of Q) | Q = [0,1/2] × [0,3/4] is bounded by the walls, the axis and η = 3/4 | elementary | **added** (concrete identification) |

### `LemmaTIter.cover_limit` (N 7.4 (iv))

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `hG` (C2 hypotheses at every node) | (iii) at every node | as for `lemmaT` | = |
| `hL`, `hR` | child gap boundaries are J_am, J_mb | definition of G(a,m), G(m,b) | **added** bookkeeping |
| `hball`, `hε` (in `cover_limit`) | (G3) at depth d | N 7.4 (G3), 8.2 | **stronger** (uniform per depth). Superseded by `cover_limit_G3`, whose hypothesis `hG3` is NOTES' per-node (G3): `J_σ ⊆ closedBall (c σ) (C (dX_σ + dY_σ))`, with the increments of L10's tree (`Seam.sbNode`) | `hG3`: **=** |
| `hseam` (each gap curve meets the root seam S([a,b])) | S(a_σ) ∈ J_σ | definition of J_σ | **added** (implicit in NOTES) |

### Places where a hypothesis was added that NOTES does not state

1. C1: `p n → q` (NOTES derives it silently from (G3)).
2. All plane graphs: `v_inj`, the vertices are distinct (implicit; follows from (G2c-side)(2) and contact injectivity (II), L11 3.8, 4.5).
3. C4: the curve-matching equalities between consecutive steps and the corner identity (bookkeeping of NOTES' definitions).
4. C4, `lemmaG_Q`: `hQ`, the boundary edges are the frontier of Q.
5. Lemma T (iv): `hL`/`hR` (bookkeeping) and `hseam` (each gap boundary contains a seam point).
6. C3 `three_sectors` (the general form only): the face properties, discharged for theta-curves by `theta_faces`.

One Lean hypothesis was stronger than its hand counterpart: `hball` in `LemmaTIter.cover_limit` (one radius per depth). It is now derived in Lean (`LemmaTIter.cover_limit_G3`) from NOTES' per-node (G3) and L10 Thm 1 (b) (`Seam.node_bounds`), so the top theorem to cite is `cover_limit_G3`, whose hypotheses are all "=", "weaker" or "added". All other rows are "=", "weaker" or "added". The "meets" placements (`hA1`, `hA2`, `hfillD`, `hband`,
`hseam`, `hY0`, `hP0`, `ha`, `hb`, `hc`) are weaker than the NOTES "lies inside" claims; Lean derives the full
placement from them.

### Derivation of the uniform depth radius in `LemmaTIter.cover_limit` (referee R30, F2)

`hball` asks for `J_σ ⊆ closedBall (c σ) (ε |σ|)` with `ε d → 0`, one radius for every node of depth `d`. This is
stronger than NOTES' per-node (G3). It follows by hand:
1. Width. A node of depth `d` below `[a, b] = [p/q, p'/q']` is a Farey interval `[p_σ/q_σ, p'_σ/q'_σ]` with
   `q_σ + q'_σ ≥ q + q' + d`: each mediant step replaces one endpoint by the mediant, so the denominator sum grows by
   at least 1. Its width is `1/(q_σ q'_σ) ≤ 1/(q_σ + q'_σ - 1) ≤ 1/(q + q' + d - 1)`.
2. Increments. `X` and `Y` (N 1.1) are continuous on the compact `[a, b]`, hence uniformly continuous with moduli
   `ω_X`, `ω_Y`. So `dX_σ + dY_σ ≤ ω(1/(q + q' + d - 1)) =: w_d → 0`, with `ω = ω_X + ω_Y`.
3. Localisation. By (G3) (N 7.4, constant from N 8.2), all fills of the subtree of `σ` lie within `6.51 (dX_σ + dY_σ)`
   of `S(a_σ)`. Hence the chains `Γ` of `J_σ`, which are closures of unions of arcs of those fills (C1), lie there too.
   The seam piece `S([a_σ, b_σ])` lies within `ω_S(1/(q + q' + d - 1))` of `S(a_σ)`, with `ω_S` the modulus of
   continuity of `S` (Theorem 1).
4. So `J_σ ⊆ closedBall (S(a_σ)) (6.51 w_d + ω_S(1/(q + q' + d - 1)))`. Take `c σ := S(a_σ)` and
   `ε d := 6.51 w_d + ω_S(1/(q + q' + d - 1)) → 0`.
Formalizing this needs the Farey tree and the seam parametrisation, which are outside L33's topological scope.

### Patch closures meet only at contacts (PROOF.md l. 394; referee R30, F3)

PROOF.md l. 394 (checking LPS Cor. 1.4) uses: "U_i connected open sets whose closures meet pairwise in single points (the
contacts)". In Lean (PatchClosures.lean):
- `L33.closure_inside_inter`: for two Jordan curves with disjoint insides,
  `closure (inside J) ∩ closure (inside J') = J ∩ J'`. The proof: a point of either open inside has a neighbourhood
  missing the other inside, so it cannot lie in the other closure.
- `LemmaTIter.patch_closures_inter` (and `fill_closures_inter`): in the tree of Lemma T (iv), the closed patches of
  two different nodes meet exactly where their boundary curves meet. The open insides are disjoint by
  `cells_disjoint`.
- `LemmaTIter.patch_closures_inter_subset`: if the two boundary curves meet only in a set `K` (the contacts), so do the
  closed patches.

What stays a hypothesis: the boundary curves of two patches meet only at contacts (`hmeet`). Patch boundaries consist
of fill arcs and seam pieces. Closed fills meet only at shared contacts by (G2c-side) and the strict-convexity step,
N 9.2, so this is the arc-level datum (A) + (G2c-side), the same kind as `PlaneGraph.meet` inside one node. The tree
model has no global plane graph across nodes, so it enters per pair as `hmeet`.

Patches outside one subtree (the Ford patches Y_n, P_n of Lemma G): `LemmaG.lemmaG` gives pairwise disjoint insides of
all pieces, so `closure_inside_inter` applies to them the same way.

## Satisfiability witnesses (rule: every top theorem with geometric hypotheses)

CI cannot detect contradictory hypotheses; the 9cd76e5 `theta_cusp` was an example. For each top theorem with geometric
hypotheses, here is a concrete instance with every hypothesis checked by hand. A Lean witness for the cusp theorem
would need explicit piecewise C¹ paths and a proof that a point lies inside a non-convex Jordan curve (local sides plus
an unbounded ray). I estimate several hundred lines, so these are hand instances.

**`theta_cusp` / `cusp_sectors`: Lean witness** (CuspWitness.lean, `L33.CuspWitness.theta_cusp_hyps` and
`theta_cusp_applies`, both in AxiomCheck). Instance: `a = 0`, `b = -1`.
- `c₁ = arc 1`: the parabola `s ↦ s + s² i` from `0` to `1 + i`, then segments `1 + i → -1 + i → -1`.
- `c₂ = arc (-1)`: the mirror image.
- `c`: the segment `0 → -1`.
- Tangents `v₁ = v₂ = 4` (angle `0`; the parabola runs at speed 4 on `[0, 1/4]`) and `v₃ = -1` (angle `π`); `ρ = 1/2`.
- Insideness of `-1/2` comes from the explicit open region `S = {-1 < re, |im| < 1, re·|re| < |im|}`: it is bounded,
  its frontier lies in `c₁ ∪ c₂`, and TauCeti's `subset_filledHull_of_frontier_subset` applies.
- `theta_cusp_hyps` proves every hypothesis of `theta_cusp` for this instance. `theta_cusp_applies` is `theta_cusp`
  applied to it, so the statement is not vacuous.

**`theta_sectors_A`/`_B`, `three_sectors`, `theta_curve_inside_cases`, `crosscut_split`**:
- `c₁`: upper semicircle of `|z - 1| = 1` from `0` to `2`, tangent `i` (angle `π/2`).
- `c₂`: lower semicircle, tangent `-i` (angle `-π/2 ≡ 3π/2`).
- `c`: the segment `[0, 2]`, tangent `1` (angle `0`). It is inside the circle.
- Pairwise intersections `{0, 2}`, all C¹. Angles `β₁ = π/2`, `β₂ = 3π/2`, `β = 2π` (the direction `1`) satisfy order A: `π/2 < 3π/2 < 2π < 5π/2`. For order B, swap the roles of `c₁` and `c₂`: `c₁` := the lower semicircle (angle `β₁ = -π/2`), `c₂` := the upper semicircle (angle `β₂ = π/2`), `c` the segment (angle `β = 0`). Then `-π/2 < 0 < π/2 < 3π/2`, and `c` still meets the inside of `c₁ ∪ c₂` (the same circle).

**`concat_arc`**: `γ n` the segment from `2^{-n}` to `2^{-n-1}`, `q = 0`.

**`local_sides`, `meets_inside_of_local_sides`**: `J` the unit circle, `x₀ = 1`, `N` the disc of radius `1/2` about `1`,
`N₁ = N ∩ {|z| > 1}`, `N₂ = N ∩ {|z| < 1}`. `N₂` is convex; `N₁` is not convex (`9/10 ± 9i/20 ∈ N₁` but their midpoint `9/10 ∉ N₁`, R30) but is connected (in polar coordinates about `0` it is the set of points with `1 < r` lying in the disc, an image of a connected set), which is all the lemma needs, `q = 1.2`, `R = [1.2, ∞)`, `A = [0, 1]`.

**`LemmaT.lemmaT`** (polygonal):
- `z_ab = 2i`, `z_am = -1 + i`, `z_mb = 1 + i`, `S(a) = -2`, `S(m) = 0`, `S(b) = 2`.
- All nine edges are straight segments. They triangulate the triangle `(2i, -2, 2)`, and distinct segments meet only
  at common endpoints.
- `hA1`, `hA2`: the open segments from `0` to `±1 + i` lie in the open triangle.
- `hfillA`: inside `F` is the open triangle `(2i, -1+i, 1+i)`, in `Im > 1`; A1, A2 lie in `Im ≤ 1`.
- `hfillD`: inside `F ⊆` inside `D`, the quadrilateral `(0, 1+i, 2i, -1+i)`.

**`LemmaTIter.cover_limit`, `patch_closures_inter_subset`**:
- The self-similar version of the previous instance. The children of a node are the scaled copies (ratio `1/2`) on
  `[S(a), S(m)]` and `[S(m), S(b)]`.
- `hL`, `hR`: each child's `J` is the parent's `J_am` / `J_mb`, since the child's `α₁ ∪ Γ` pieces are collinear
  subdivisions of the parent's segments.
- Diameters `4 · 2^{-d}`. Every gap curve contains its base on the real axis (the root seam).
- `hmeet` with `K` = all contact points `z`: two patch triangles of different nodes meet at most at a shared vertex
  `z` (for example, `-1/2 + i/2`, a vertex of the left child's patch, lies on an edge of the root patch, namely A1 = [0, -1+i]; it is a contact, as `hmeet` with `K` = contacts requires).

**`LemmaGStep.step`, `LemmaG.lemmaG`, `lemmaG_Q`** (self-similar polygonal model, scaled by `(x, y) ↦ (x/4, 3y/16)`
for `lemmaG_Q`; given here before scaling, with `Q = [0, 2] × [0, 4]`):
- Y template (step k is this scaled by `2^{-k}`): corner `0`, `w_n' = 1`, `w_{n+1}' = 2`, `z = 1.8 + i`,
  `S(n+1) = 2 + 2i`, `S(n) = 1 + i`, `z' = 0.9 + 0.5i`, all edges straight.
  - Strip `Sg = {1 ≤ x ≤ 2}`: contains the triangle `(1, 2, 1.8+i)`; the segment `(0.9+0.5i, 1]` has `x < 1` except
    at `1`.
  - `z/2 = z'`, `S(n+1)/2 = S(n)`, `w_{n+1}'/2 = w_n'`, so `hYmatch` holds.
  - Every non-wall edge lies strictly below the diagonal `y = x` except at the seam points.
- P template: corner `0`, `w_n' = 1.5i`, `w_{n+1}' = 3i`, `z = 1 + 2.7i`, `S(n+1) = 2 + 2i`, `S(n) = 1 + i`,
  `z' = 0.5 + 1.35i`. Strip `{1.5 ≤ y ≤ 3}`. Every non-wall edge lies strictly above the diagonal except at seam
  points.
- Initial graph: `A = 2`, `S(0) = 2 + 2i`, `(1/2, h) ↦ 2 + 3i`, `(1/2, 3/4) ↦ 2 + 4i`, `(0, 3/4) ↦ 4i`,
  `(0, h) ↦ 3i`, `z^Y = 1.8 + i`, `z^P = 1 + 2.7i`; the seam is the diagonal `0 → 2+2i`.
  - `hY0match`: `[0, 2] ∪ [2, 1.8+i] ∪ [1.8+i, 2+2i] ∪ diag` is step 0's Y curve.
  - `hP0match` likewise.
  - The placement hypotheses (`hband`, `hseam`, `hY0`, `hP0`, `ha`, `hb`, `hc`) hold because each cut's open segments
    lie in the open polygon it cuts.
  - Balls: radius `3 · 2^{-k}`.

**`corner_sectors`, `two_arc_sectors`, `corner_inside`, `corner_inside_cone`, `fill_corner_am`** (hand):
- `corner_inside`: the unit square, `a = 0`, `b = 1 + i`.
  - `c₀`: segments `0 → 1 → 1 + i`, `v₀ = 1`. `c₁`: segments `0 → i → 1 + i`, `v₁ = i`.
  - The arcs are injective, meet only at `0` and `1 + i`, and start with a straight segment, so `C1Start` holds with
    constant `γ'`.
  - `cross 1 i = 1 > 0`. The filled hull is the closed square (`filledHull_frontier_of_convex`), which lies in
    `{Im w ≥ 0} = {cross 1 w ≥ 0}`.
  - `two_arc_sectors` / `corner_sectors` hold on the same instance with `β₀ = 0`, `β₁ = π/2`, faces inside and outside.
- `fill_corner_mb`, `fillY_corner_am`, `fillY_corner_mb`: the same hexagon, with the arcs split at `z_mb` (`c₀`: `z_mb → c_b → (0,0)`;
  `c₁`: `z_mb → c_m → z_am → c_a → (0,0)`). For the Y side, take the image under `swapC` and swap the arc labels as
  in the theorem statements.
- `fill_corner_am`, `corner_inside_cone`: `r = 1`, `s = 1`, `z₀ = 0`, `K` = the hexagon `(0,0), (-1,-1), (-2,-3), (0,-4),
  (2,-3), (1,-1)`, which is convex.
  - The fill is the hexagon itself, `a = z_am = (-2,-3)`, `b = (0,0)`.
  - `c₀` runs along the boundary `z_am → c_m → z_mb → c_b → (0,0)`, and `c₁` runs `z_am → c_a → (0,0)`.
  - `v₀ = c_m - z_am`, `v₁ = c_a - z_am`, with `k₀ = k₁ = 1`.
  - `hF` holds with equality (the filled hull of a convex polygon's boundary is the polygon).
  - A global hypothesis, consistent here and in the real case, since `Z` is convex and contains `F`.

**`hfillD_cone_P`, `hfillD_of_corner`, `corner_third`, `two_arc_third`** (hand). Instance:
- Vertices: `z_ab = 2i`, `z_am = 0`, `z_mb = 3 + i`, `S(a) = -2i`, `S(m) = 2 - 2i`, `S(b) = 4 - 2i`.
- Edges:
  - `E0` is the segment `2i → 0`, and `E1` is `0 → -2i`.
  - The seam pieces `E2`, `E3` are segments, and so are `E4 = 3+i → 4-2i` and `E5 = 2i → 3+i`.
  - `E6` (A1, from `z_am`) is `0 → 1 → 2 - 2i`.
  - `E7` (A2) is `2 - 2i → 3 + i`.
  - `E8` (A3) is the parabola `t ↦ t + t² i`, `t ∈ [0, 1]`, then the segment `1 + i → 3 + i`.
- Cone `u = 1`, `w = i`, so `cross u w = 1`. Tangents at `0`:
  - `E6` and `E8` along `1` (the parabola's derivative `1 + 2ti` is continuous at `0`);
  - `E0` reversed along `i`;
  - `E1` along `-i`.
- Distinct edges meet only at common endpoints. The parabola has `im > 0` for `t > 0`, so it meets `E6` only at `0`;
  `E5` has `im > 1` for `re < 3`; the rest are segments in general position, checked directly.
- `J_ab` is the quadrilateral `2i, -2i, 4-2i, 3+i` (with `0` and `2-2i` on its edges), and A1, A2 meet its inside.
- The fill region (parabola, `1+i → 3+i → 2i → 0`) lies in the closed quadrant `K = Cone 0 1 i`.
- `two_arc_third` / `corner_third` hold on the same instance (`D` with faces inside and outside, third arc `E1`).

**`hfillD_cusp_cone`, `corner_cusp`** (hand). Instance:
- Vertices: `z_am = 0`, `z_ab = 2 + i`, `z_mb = 2i`, `S(a) = 1 - 3i`, `S(m) = -1 - 3i`, `S(b) = -3 - 3i`.
- Edges:
  - `E0` (from `z_ab`): segment `2 + i → 1 + i`, then the parabola `x + x² i` back to `0`.
  - `E1`: the parabola `x - x² i` from `0` to `1 - i`, then the segment to `1 - 3i`.
  - Seam: `1 - 3i → -1 - 3i → -3 - 3i`.
  - `E4`: `-3 - 3i → -3 + 2i → 2i`. `E5`: `2 + i → 2i`.
  - `E6` (A1): `-1 - 3i → -i → 0`, arriving along `+i`, i.e. leaving `0` along `-i`.
  - `E7` (A2): `-1 - 3i → -2 - 2i → -2 + i → 2i`. `E8` (A3): `0 → 2i`.
- Tangents at `0`: `va = 1` (E0 and E1, a cusp), `vm = i`. A1 is along `-i = -(1)·vm`, A3 along `vm`. `cross 1 i = 1`.
- E0 has `im > 0` and E1 has `im < 0` near `0` (`sE`, `s₂`).
- Distinct edges meet only at common endpoints, checked piece by piece:
  - the parabolas meet the axes only at `0`;
  - `E6`'s pieces have `re ≤ 0`;
  - `E7` runs left of `re = -1` until its last segment, which has `im < 2` before `2i`.
- `K` = the closed first quadrant = `Cone 0 1 i`, which contains the fill (parabola, `1+i → 2+i → 2i → 0`).
- `D` (`0 → E0 → z_ab → E5 → 2i → E7 → S(m) → E6 → 0`) contains the fill and the region left of `E8`. `E1` (fourth
  quadrant) is outside it.

**Group D placements** (hand):
- Generic `arc_inside_above`:
  - `J` is the square boundary `(0,0), (2,0), (2,2), (0,2)`, the box is `(1/2, 3/2) × (-1/2, 1/2)`, and `f = 0`.
  - `A` is the segment `1 → 1 + i`.
  - `below`, `left` and `right` are the reflections and rotations of this instance.
- `hA12_P`: the `hfillD` instance above. The seam is `im = -2`, so `f = -2`; the box is `(1.5, 2.5) × (-2.5, -1.5)`
  around `S(m) = 2 - 2i`.
  - J_ab meets the box only in the seam.
  - J_ab, A1 and A2 lie in `{im ≥ -2}`.
  - `hA12_Y` is the reflection `z ↦ conj z` of this instance.
- `stepHyps_Y`:
  - Corner `0`. Top wall `[0, 3]` on `η = 0`, with `w_n = 1.5` and `w_{n+1} = 3`.
  - The seam is `η = ξ`, with `S(n) = 1 + i` and `S(n+1) = 2 + 2i`, and `z_{n,n+1} = 2.5 + i`.
  - The Gammas are `3 → 2.5 + i → 2 + 2i`.
  - The cuts are (a) `2.5 + i → 1 + i`, (b) `2.5 + i → 1.5`, and (c) `1 + i → 0.8 + 0.3i → 1.5`. All lie in
    `0 ≤ η ≤ ξ`.
  - Boxes: `(0.8, 1.2) × (0.7, 1.3)` with `f(ξ) = ξ`, and `(1.3, 1.7) × (-0.2, 0.2)` with `g = 0`.
  - `stepHyps_P` is the swap `ξ ↔ η` of this instance: the left wall, the region above the seam.
- `hband_of_wall`, `hseam_of_axis`:
  - `Q = [0, 1/2] × [0, 3/4]`, `h = 1/2`. The seam is `η = ξ/2` from `0` to `S(0) = 1/2 + i/4`.
  - Boxes: `(-0.1, 0.1) × (0.4, 0.6)` with `g = 0`, and `(0.4, 0.6) × (0.2, 0.3)` with `g = 1/2`.
- `hY0_of_region`, `hP0_of_region`, on the same instance:
  - `U_Y = between 0 (1/2) 0 (ξ/2)` and `U_P = between 0 (1/2) (ξ/2) (1/2)`.
  - The chains are `S(0) → 0.4 + 0.1i → 1/2` and `S(0) → 0.3 + 0.4i → i/2`. Their middle vertices lie in `U_Y` and
    `U_P`.
  - The box is at the seam point `1/4 + i/8`: `(0.2, 0.3) × (0.05, 0.2)`.

**`init`, `crosscutChain`, `PlaneGraph` lemmas**: covered by the instances above.

## Local picture as a graph (N 9.2), and the C1 → plane-graph interface

- `L33.isPreconnected_above`, `isPreconnected_below` (GraphSides.lean): in an open box, the parts strictly above and
  strictly below the graph of a function continuous on the base interval, with values inside the box, are
  preconnected.
- `L33.meets_inside_of_graph` and `L33.meets_inside_of_graph_mirror` replace the abstract local-sides hypotheses of
  `meets_inside_of_local_sides` with what N 9.2 states.
  - **Orientation** (correction, referee R30 sec. 10). An earlier version of this paragraph glossed N 9.2's "above"
    as larger `im`, which reverses NOTES' convention without saying so. In NOTES, "above" means smaller `η`, and the P
    side is `{η > f(ξ)}` (N 9.2 (2)). In `lemmaG_Q`'s coordinates (`re = ξ`, `im = η`):
    - P side: `meets_inside_of_graph_mirror`. `q` is at `im < f` with a downward ray, and A (e.g. A1) meets the box
      at `im > f`.
    - Y side: `meets_inside_of_graph`, the mirror image: `q` at `im > f`, upward ray, A at `im < f`.
  - The shared hypotheses are:
    - "near x0, J_ab is the graph alone": `J ∩ box = graph of f`;
    - "above the graph there are no P-side points" (N 9.2's vertical segment, extended to a ray): every point of `J`
      with the same real part as `q` lies strictly on the side of `q` away from the ray (`q.im < z.im` in the mirror
      version, `z.im < q.im` in the Y-side one);
    - A meets the part of the box on the other side of the graph from `q`.

  Conclusion: A meets the inside of `J`. Witnesses:
  - Y-side form: `J` the unit circle, box `(-1/2, 1/2) × (1/2, 3/2)`, `f(x) = √(1 - x²)`, `q = 1.2i`, `A = [0, 0.9i]`.
  - Mirror form: `J` the unit circle, box `(-1/2, 1/2) × (-3/2, -1/2)`, `f(x) = -√(1 - x²)`, `q = -1.2i`,
    `A = [-0.9i, 0]`. Points of the circle with real part `0` are `±i`, both with `im > -1.2`. `A` meets the box
    at `-0.6i`, above `f(0) = -1`.
  - A machine-checked witness for the original form is R31's `graph_witness`.
- `L33.concat_isArc` (Interface.lean): the C1 hypotheses give `IsArc (insert q (⋃ n, range (γ n))) (p 0) q`. This is
  exactly the edge form `G.arc i` used for the chains in `LemmaT`, `LemmaGStep` and `LemmaGInit`.

## Lemma T (iv) with per-node (G3) (`UniformRadius.lean`, `Seam.lean`)

- `L33.Seam.seam_bounds`, `Seam.sbStep`, `Seam.sbNode`, `Seam.node_bounds`, with defs `Kt`, `sX`, `sY`, `kap`:
  **re-proved from L8** `lines/L8/SandpileL8/SeamCurve.lean`. They are L10 Thm 1 (a) and Thm 1 (b) at finite depth.
  Names and statements are identical to L8's theorems of the same names; L8's proofs compile at L33's pin with only
  lint fixes (`omit hr in` for `Kt_pos`, `ite_true`/`ite_false`).
- `Seam.kap_nonneg`, `Seam.kap_lt_one`: `0 ≤ κ < 1` for `t > 1` (new).
- **`LemmaTIter.cover_limit_G3`**: the conclusion of `cover_limit` (open root gap = union of all cells).
  - Hypothesis `hG3`, NOTES' (G3) per node: `J_σ ⊆ closedBall (c σ) (C (dX_σ + dY_σ))`, with `(dX_σ, dY_σ)` the
    increments of L10's tree at `σ` (`sbNode t σ.reverse (r₀, x₀, y₀)`; `σ.reverse` because L33's children are `b :: σ`
    while `sbNode` reads the path from the root). NOTES' constant is `C = 6.51` for the subtree, plus `1` for the seam
    piece (STATUS F2 derivation, step 3).
  - The uniform radius is derived: `ε d = C κ^d (x₀ + y₀) → 0`.
  - (G3) itself stays the hand input (N 7.4 l. 538, N 8.2).
- **Witness** (hand): the similar-triangle tree.
  - Root: the triangle `(S(a), S(b), z_ab)` with base on the real axis.
  - At node `σ` with ratio `s = sX(r_σ, t)`: `S(m) = S(a) + s (S(b) - S(a))`, `z_am = S(a) + s (z_ab - S(a))`,
    `z_mb = S(b) + (1 - s)(z_ab - S(b))`, all nine edges straight.
  - The children are the triangles `(S(a), S(m), z_am)` and `(S(m), S(b), z_mb)`, similar to the parent with ratios
    `s` and `1 - s`. So `hL`, `hR` hold: Γ, α are collinear subdivisions.
  - The C2 hypotheses hold as in the `lemmaT` witness (convex position).
  - `J_σ` is similar to the root with ratio `dX_σ / x₀` (the base lengths follow the X increments). So `hG3` holds with
    `C = diam(root) / x₀` and `c σ = S(a_σ)`.
  - `hseam`: each base lies on the real axis, the root seam.

## 11.4 corner sector (`CornerSectors.lean`, `CornerCone.lean`, `HexCone.lean`)

- **Topology**: `L33.Win2` and `L33.Win2.sides`. This is the two-arc analogue of `WinData.sectors`: windows,
  crossings, the walk along a circle, then out along a ray. Built from C¹ data by `exists_win2`; `two_arc_sectors` and
  `corner_sectors` (inside and outside of `range c₀ ∪ range c₁`) follow.
- **Which sector**: `corner_inside`. The reflex sector contains the direction at angle `β₀ + B/2 - π/2 + 2π`, which is
  strictly right of `v₀`. If that direction pointed into the inside, the filled hull would leave the half-plane
  `cross v₀ (w - a) ≥ 0`. So the convex sector is the inside.
- **Cone of Z at the corner**: new algebra.
  - `hexP r` holds the vertices of `H(r)`, and `Cone`, `convex_cone`, `hull_subset_cone` give the cone.
  - `hex_cone_am`, `hex_cone_mb` (P side and walls) and `hexY_cone_am`, `hexY_cone_mb` (Y side, swapped coordinates)
    are six vertex checks each, by `nlinarith`, valid for any real scale and `r ≥ 0`.
  - `hex_corners_open` gives the cross products `s²((r+1)² + 1)` and `s²(r² + (r+1)²)`.
- **Re-proved from L8**: `L33.Hex.halfDir_ford`, `apex_a`, `apex_m`, `apex_b`, `right_angles` (L8
  `SandpileL8/Hexagon.lean`) and `apexY_a`, `apexY_m`, `apexY_b` (`Hexagon2.lean`). Same names and statements. The
  only changes are two `linear_combination` coefficients, adapted to `field_simp`'s output at this pin. They identify the
  cone edges `c_m - z`, `c_a - z` with the LPS tangent lines.
- **Named LPS inputs**, which stay hypotheses:
  - LPS Thm 7.1 (`F ⊆ Z`; `hF`);
  - LPS Thm 5.5 (C¹ arcs, with tangent rays pointing at the apexes; `C1Start` with `hv₀`, `hv₁`).

## Hypothesis-only items (N 9.2, 11.4, Lemma T, Lemma G)

What has no Lean proof inside L33. Items are named by ledger table and row; the cited source carries each.

**A. Inputs about the fills: external (LPS, carried by L12/L13) and our own.**

LPS's own proofs of A.1 and A.3 are incomplete; L12/L13 carry them (docs/citations_hardening.md C1(b), C1(d)).
- A.1 (external): simple arcs and Jordan fills [LPS Thm 5.5 / Def 5.6; L12/L13]:
  - `concat_arc` `hinj`;
  - `lemmaT` `G.arc 0, 5, 8`;
  - corner theorems: `c₀ c₁` injective, `range ∩ = {a, b}`.
- A.2 C¹ tangent rays, in two parts:
  - (external) the fill arcs are C¹ at their ends [LPS Thm 5.5; L12]: the `C1Start` of each fill arc.
  - (ours) the ray data: which ray each arc leaves along, oriented toward the apex; the child-cusp and parent-cusp
    patterns [N 9.1, from L10 Thm 5; the apex lines `apex_*` are re-proved from L8]. These are the tangent vectors
    in `C1Start` (`hv₀`, `hv₁`, `dA`, `da`, `dc`, `d₈`, the `vᵢ` of `three_sectors` / `theta_*`).
  - Chain arcs (a fill arc followed by the rest of the chain) need their own `C1Start` (`γc` for E1 and `c₈` in
    `hfillD_cone_*`; the chain arcs in `theta_*` / corner uses). `concat_isArc` gives no derivative information, but
    `L33.exists_C1_chain` (ChainC1.lean) derives it. If the first piece is an injective path with `C1Start γ v` and
    the rest is an arc meeting it only at the junction, the glued path `γ.trans δ` is injective, has the union as
    range, and has `C1Start (2 v)` (the same ray). So a chain arc's C¹ start reduces to its first fill arc's (A.2
    external part) plus the meeting condition (B).
- A.3 (external): F ⊆ Z [LPS Thm 7.1, L8 (E3); L12/L13]: `fill_corner_*` / `hfillD_cone_*` `hF`.
- A.6 (chains in hexagons): the `n`-th arc of a chain lies in the hexagon of the `n`-th chain node, and the
  junctions are those nodes' contacts. `Frame.concat_arc_chain`'s `hhex` and node sequence `nodes` (with
  `n ≤ depth`, constant seam endpoint) record this.
  - Sources: N 7.4 (i) (the chain of `x`: `d_1 = y`, `d_{j+1} = x ⊕ d_j`; `α_j` is the arc of fill`(x, d_j, ·)`
    between `z_{x d_j}` and `z_{x d_{j+1}}`, a node of depth `≥ j` below `[x, y]`), and LPS Thm 7.1 (fills in their
    hexagons, A.3).
  - In Lean the chain's arcs are abstract paths, so this link is an input. The chain theorem is only as good as it.
  - **Wall chains** (used by A.8 and `wall_concat_arc_chain`): the same statement for a wall family. The `n`-th arc
    of a wall chain lies in the wall hexagon `whex` of the `n`-th wall node, and the junctions are those nodes' wall
    contacts `wz`, with constant wall endpoint `(w, 0)`.
    - Sources: N 11.3 (wall chains `Γ^W` are chains of wall-family fills, defined as in N 7.4 (i) on the wall's Farey
      tree, L10 3.1), LPS Thm 7.1 for the wall fills (A.3), and the wall frame of L10 Theorem 5 (`wall_tangentDir`).
    - Satisfiable in the real configuration on the same terms as the seam version.
- A.7 (unit-interval scaling; to be matched with L8's Lean closed form, which L8 is building now). Lemma G step `k`
  uses the unit interval `[-k-1, -k]`, and Lean's centres are its left ends (`S (sr k)`, `wA (wr k)`):
  - seam increments `dX_k + dY_k ≤ C₀ λ^k` and seam point `|S(-k-1) - O| ≤ C₀ λ^k`;
  - wall `Dw_k = w_{-k} - w_{-k-1} ≤ C₀ λ^k` and wall point `|(w_{-k-1}, 0) - O| ≤ C₀ λ^k`.
  The seam part of the small ball (the seam from the corner to `S(-k)`) uses L10 Theorem 1 (the seam is a monotone
  graph through these points).
  Sources: N 11.1 (E3) (`X(n) = X0 λ^k`, `Y ≤ Y0 μ^{k-1}`), L10 3.1 / 6.6, and the L8 closed form (L8's wall-law
  witness `X_n = X0 λ^n`, `ℓ ≡ λ`, `I_n = τ X_n`). Once L8's theorem lands at its pin, this becomes a re-proof or
  statement-matching task, not new geometry.
- A.8 (structural, Lemma G Step 3): the step-`k` boundary curve lies in `closedBall O (C₀ λ^k)` (its wall segment
  `[0, w]` and its seam from the corner) together with the unit interval's wall and seam hexagons (N 11.3 Step 3's
  description of `∂R_n`, with A.3 and A.6 for the chains).
- A.4 (ours): the parent-cusp separation, `theta_cusp` / `cusp_sectors` `s₁`, `s₂`. N 11.4 l. 949-951 argues it:
  each arc lies in its outer triangle, which has a side on `l_a`, and by strict convexity it meets `l_a` only at `z`.
  Only the strict convexity comes from LPS (Apollonian curves). Referee 3a's test E checks the conclusion
  numerically.

**B. Combinatorics certified in L11 / (G2c-side), and L10's own algebra.**
- `concat_arc` `hcons`, `hfar`, `hq`.
- `lemmaT` `G.meet`, `G.v_inj`, `hfillA`.
- `init` / `step` `G₀.meet`, `G₀.v_inj`, `G.meet`, `G.v_inj`.
- `step` `strip`: (B1), which is L10 sec. 11.1's own exact algebra (not L11). Now proved: `strip_of_B1`, given A.6 for the wall chains.

**C. (G3) diameter bounds.** Proved for the seam gaps on both sides (`G3.lean`), with exact rational constants:
- P side: `g3_ball`, `cover_limit_tau`; Y side: `g3_ball_Y`, `cover_limit_tau_Y`;
- through a generic `Frame` (`Frame.g3_ball`, `Frame.cover_limit`).

The chain rows `concat_arc` `hdiam`, `hp` are composed by `Frame.chain_diam`, `Frame.chain_contacts`,
`Frame.concat_arc_chain`. The remaining input there: the `n`-th chain arc lies in the hexagon of a node at depth `≥ n`
(LPS 7.1 plus the chain's node sequence, N 7.4 (i)), and the junctions are those nodes' contacts.

Remaining for C:
- the structural input `hstruct` (A.5 below);
- the walls: the bound `g3_ball_wall` (constant `99/35 ≥ 2√2`) and its consumers:
  - `cover_limit_wall`: Lemma T (iv) for the wall gaps `G_W`;
  - `wall_chain_diam`, `wall_chain_contacts`, `wall_concat_arc_chain`: wall chains in `concat_arc`;
  - `CornerBall`;
  - left wall (`G^L` gaps, `P_n` wall chains) by `swapH` transport: `cover_limit_wall_left` (centres
    `swapH (w_a, 0)`, `swap_ball`) and `wall_concat_arc_chain_left` (arcs in `swapH '' whex`, diameters invariant
    under the isometry, contacts through `swapH`'s continuity) (LeftWall.lean).
  Inputs: the wall `hstruct` (A.5's wall analogue) and A.6 (wall chains), mirrored for the left wall. See below;
- `lemmaG` `hYball`, `hPball`: **composed** (`CornerBall.lean`, `hYball_of_scaling`, `hPball_of_scaling`) from the
  scaling inputs A.7 and the structural input A.8 below.

**A.5 (structural; construction of the curves).** `cover_limit_tau`'s `hstruct`: the gap curve `J_σ` lies in the
union of the hexagons of `σ`'s subtree and `σ`'s seam rectangle. It holds because each edge of `G σ` is one of three
kinds:
- a fill arc of a subtree node;
- a chain, which is the closure of fill arcs of subtree nodes (N 7.4 (i): chain fills `fill(x, d_j, ·)` belong to the
  subtree of `[a, b]`; the closure adds seam points);
- a seam piece `S([a_σ, b_σ])`.

The fills lie in their hexagons by LPS Thm 7.1 (A.3). Seam points `S(c)`, `c ∈ [a_σ, b_σ]`, have `X(c) ∈ [Xa, Xa+dX]`
and `Y(c) ∈ [Ya, Ya+dY]`, by monotonicity of X and Y (L10 Theorem 1). Each node's data `(Xa, Ya, r, dX, dY)` is
`gNode τ` of the root's: L10 sec. 2.1 and Theorem 1 (the mediant rules `sX`, `sY`). In Lean `G σ` is an abstract
plane graph, so this link between its edges and the fills is an input.

**D. "Meets inside" placements.** All composed in Lean (`PlacementT.lean`, `FillD.lean`) down to local geometric
inputs:
- `hA1`, `hA2`, `ha`, `hb`, `hc`, `hband`, `hseam`: the graph picture at one boundary point, plus side conditions.
- `hY0`, `hP0`: the open side region of the cap, plus a graph picture at a seam point.
- `hfillD`: groups A and B (child-cusp: `hfillD_cone_P` / `_Y`; parent-cusp: `hfillD_cusp_cone`). The chain arcs' `C1Start` (`γc`, `c₈`) is no longer a hand step:
  `exists_C1_chain` derives it from the first fill arc's `C1Start` and the meeting condition.

The geometric inputs are:
- Theorem 1 (the seam is a graph);
- (G2c-side)(2) (hexagons on their side);
- the positive-distance fact behind each box picture: the other pieces of `J` are compact (C1, via `concat_arc`) and
  miss the box's centre point ((G2c-side)(2): fills meet the seam only at their seam contacts), so a small box sees
  only the graph (worked out for `S(m)` above, and checked by referee R30 sec. 13);
- (B1), (beta3), (E3) (the side of the seam). `hfillD` is now composed in every pattern, including the Y-side parent-cusp one
(`hfillD_cusp_cone`, with `s₁`, `s₂` from A.4).

**E. Bookkeeping, definitional, "added".**
- `lemmaG` `hY0match`, `hP0match`, `hYmatch`, `hPmatch`, `hYO`, `hPO`, `hQ`.
- `cover_limit` `hL`, `hR`, `hseam`.
- `lemmaT` `G.arc 1, 4, 6, 7` (from C1).

`lemmaT` `G.arc 2, 3` (the seam pieces are simple) are not bookkeeping: they are L10 Theorem 1.

## Discharge plan

Tags:
- **(a)**: dischargeable in Lean from what is proved, or from L8's closed-form witness once it lands;
- **(b)**: certified combinatorics that a Lean-checked certificate could replace;
- **(c)**: a cited external result, which stays cited;
- **(d)**: a geometric fact from our hand proof that needs real new formalization.

Sizes are rough line estimates.

| item | tag | how | size |
|---|---|---|---|
| A.1 simple arcs, Jordan fills | (c) | LPS Thm 5.5 / Def 5.6 (L12/L13 carry the proofs) | — |
| A.2 external: fill arcs C¹ at the ends | (c) | LPS Thm 5.5 (L12) | — |
| A.2 ours: ray orientation (toward the apex) | (a) **done** | `tangent_toward_apex` (RayOrient.lean): an arc in `Cone a u w` with tangent `k w` (or `k u`) has `k > 0`. With A.3 + `hex_cone_*` this fixes the orientation; the tangent line itself is the LPS rule with the apex lines `apex_*` (A.2 external) | done |
| A.2 ours: child/parent-cusp pattern (which arcs share a ray) | (a) **done** | `child_rays_left/right`, `pattern_left/right`, `pattern_sign` (CuspPattern.lean): the chain fill's rays at `z_am` (`z_mb`) are `∓(s'/s)` times the parent's, so `s s' > 0` gives child-cusp and `s s' < 0` parent-cusp; the Y side by the linear `swapC`. Remaining input: the sign of each scale (P side and walls: positive; Y side: the sign of `Λ_Y`, N 9.1 / L10 Theorem 4, now re-proved as `lam_ratio` + `Q_node` + `lamY_ne_zero`, see the sign-input row; the per-node readout `sign Λ_Y = sign (1 − Q)` is `lam_ratio` directly) | done |
| A.3 F ⊆ Z | (c) | LPS Thm 7.1 (L12/L13) | — |
| A.4 parent-cusp separation `s₁`, `s₂` | (d) | outer triangles with a side on `l_a` (explicit), plus strict convexity of the arcs (LPS, (c)) | ~200 |
| A.5 `hstruct` (seam and wall), A.6 chains in hexagons, A.8 Step 3 boundary | (d) **seam side done** (package steps 1-3) | seam side: `gapGraph`, `gap_hstruct`, `chain_isArc`, `cover_limit_pkg` (Package*.lean, see "Modelling package" below); remaining: wall version, A.8 and the Lemma G assembly (step 4) | step 4 open |
| A.7 unit-interval scaling | (a) | statement matching with L8's closed-form witness (`X_n = X0 λ^n`, `I_n = τ X_n`) once it lands | ~60-100 |
| B `concat_arc` `hcons`, `hfar`, `hq`; `lemmaT` `G.meet`, `G.v_inj`, `hfillA`; `init`/`step` `meet`, `v_inj` | (b) | L11's certificates (2.5, 3.7-3.8, 4.1-4.5; Bernstein + arb, exact modulo the cubic), plus the N 9.2 strict-convexity step "closed fills meet only at shared contacts" ((c) for strict convexity, (a) for the rest) | certificate replay: large (L11 scale); the 9.2 step ~100 |
| B `step` `strip` ((B1)) | (a) **done** | `Wall.whex_strip` ((B1) exactly: `(w_a, w_b) × [Dw/3, Dw]`), `subtree_strip`, `strip_of_B1` (WallStrip.lean); remaining input: the wall-chain containments (A.6) | done |
| D: Theorem 1 (the seam is a monotone graph) | (a) | from L8's seam results (`SeamCurve`, Theorem 1 (a)-(c)) once matched at this pin | ~100 |
| D: (G2c-side)(2), (beta3) | (b) | L11 2.5, 4.1, 4.2 | as B |
| D: the positive-distance fact behind the box pictures | (a) **done** | `local_piece`, `box_sub_ball`, `hgraph_of_local` (BoxPicture.lean): `hgraph` for `J = Γ ∪ K` reduces to the graph piece `Γ` once `K` is closed and misses the centre | done |
| D: (E3) (the seam strictly inside `(0, h)`) | (a) | exact algebra from the seam closed form (N 11.1 (E3)) once L8's witness lands | ~80 |
| E `lemmaG` `hY0match`, `hP0match`, `hYmatch`, `hPmatch`, `hYO`, `hPO`; `cover_limit` `hL`, `hR`, `hseam` | (a) `hL`, `hR`, `hseam` **done** | `gap_hL`, `gap_hR`, `gap_hseam` (PackageCover.lean); the Lemma G ones are step 4 | Lemma G part open |
| E `lemmaG` `hQ` | (a) | `filledHull_frontier_Q` already gives `Q`; `hQ` is the identification of the seven edges with `frontier Q` for concrete segments | ~40 |
| E `lemmaT` `G.arc 1, 4, 6, 7` | (a) **covered** | already the conclusion of `concat_isArc` (Interface.lean) under the C1 hypotheses; nothing further to compose | — |
| A.2 sign input: sign of `Λ_Y` at every node (N 9.1, L10 Thm 4) | (a) **done** | re-proved from L8 `Lambda.lean` with L8 names (Lambda.lean): `Q_left`, `Q_right`, `Q_node`, `lam_ratio`, `rho0_eq`, `rho0_mem`, `unit_rho`, **`lamY_ne_zero`**; corner constants `lam`, `mu`, `mu_mul`, `mu_eq_inv`, `lam_eq`, `lam_mem` from L8 `Algebra`/`SeamCurve`/`Seam` | done |
| left-wall consumers (`G^L` gaps, `P_n` wall chains) | (a) **done** | `swapH` transport: `cover_limit_wall_left`, `wall_concat_arc_chain_left` (LeftWall.lean) | done |
| `lemmaT` `G.arc 2, 3` (seam pieces simple) | (a) **done** | `isArc_graph` (GraphArc.lean): the graph of a function continuous on `[x₁, x₂]` is an arc; remaining input: Theorem 1 (the seam piece is such a graph) | done |

Counts: (a) 15 rows, 8 of them done or covered; (b) 2 rows; (c) 3 rows; (d) 2 rows (A.4, and the A.5/A.6/A.8 modelling package).

Proposed order:
1. Cheap (a) items now: (B1)'s strip form and `strip`; the positive-distance box lemma; the seam pieces simple (`G.arc 2, 3`); `hQ`; the A.2 ray orientation.
2. A.7 and (E3) as soon as L8's closed form lands.
3. The A.5/A.6/A.8 modelling package (one coherent construction; it also discharges the E bookkeeping).
4. A.4 (outer triangles).
5. (b): replay L11's certificates in Lean only if wanted; they are large. Before scoping it, check what L8's
   verified-checker track already covers (lines/L8/STATUS.md).

Fully closed in Lean, given the inputs above:
- (G3) on the P side, given A.3 and A.5 (`cover_limit_tau`);
- the theta-curve theorem;
- the C1-C4 topology;
- T(iv) given (G3);
- the patch closures;
- the corner sector, given LPS 5.5 and LPS 7.1.

## C¹ start of chain arcs (`ChainC1.lean`)

- `L33.extend_trans_of_le`: `(γ.trans δ).extend t = γ.extend (2t)` for `t ≤ 1/2`.
- `L33.C1Start.trans`: `C1Start γ v → C1Start (γ.trans δ) (2 • v)`.
- `L33.exists_C1_chain`: an injective path `γ` with `C1Start γ v`, plus an arc from its end that meets it only at
  the junction, gives an injective path for the union with `C1Start (2 • v)`.
  - Use: every chain arc that enters a corner or theta theorem gets its `C1Start` from its first fill arc's.
  - Hypotheses: injectivity and `C1Start` of the first piece (A.1, A.2), and the meeting condition (B).
  - Witness: `γ` the segment `0 → 1`, `R` the segment `1 → 1 + i`.

## (G3), P side (`Contact.lean`, `G3.lean`)

**Re-proved from L8** (marked in the file header): `tau`, `tau_mem` (`1.7148059167 < τ < 1.7148059168`), the cubic
facts (L8 `Algebra.lean`), the contact formula, and `contact_triangle_tau` (L10 Theorem 2, L8 `Contact.lean`). The
only change: L8's `simp` argument lists carry arguments unused at this Mathlib pin, so `Contact.lean` sets
`linter.unusedSimpArgs false`.

New:
- `G3.St`, `gStep`, `gNode`: the positional tree `(Xa, Ya, r, dX, dY)`.
  - `tri_gNode` identifies its `(r, dX, dY)` part with `Seam.sbNode`.
  - `node_valid_sub`: data stay positive, and each descendant's X- and Y-intervals lie inside the ancestor's.
- `seamRect_close`: seam points of a node lie within `(17/24)(dX + dY)` of `S(a)`. Exact: the squared distance is at
  most `(dX² + dY²)/2`, and `17/24 ≥ 1/√2`.
- `contact_close`: the contact lies within `(29/20)(dX + dY)` of `S(a)`.
  - The τ-range needed is `1 < t ≤ 43/25`, and `τ < 1.7148059168 < 43/25` (`tau_le`).
  - The coefficient inequalities: `cx, cy ∈ [0, 1/2]`; `0 ≤ ex = (rt+t+1)/(2(t+r)) ≤ (1+t)/2` (from `1 ≤ r + t²`);
    `0 ≤ ey = (r+t-1)/(2(1+rt)) ≤ t/2` (from `r - 1 ≤ rt²`). These are N 7.4's `(rτ+1)/(τ+r) ≤ τ`,
    `(r+τ)/(1+rτ) ≤ τ`.
  - Then `1/4 + (1+t)²/4 ≤ (29/20)²` for `t ≤ 43/25`.
- `children_contacts`: L10 Theorem 2 in complex form. The children's contacts are `z + s·hexP 2` and `z + s·hexP 4`.
- `hex_close`: every vertex of `H(r)` has norm at most `|hexP 4 - hexP 2| = √(5r²+6r+5)` (squared checks). So the
  hexagon lies within `|z_mb - z_am|` of `z_ab`.
- `side_close`: `|z_mb - z_am| ≤ (29/20 + 17/24)(dX + dY) = (259/120)(dX + dY)`. The children's increments add up
  to the parent's.
- **`g3_ball`**: for every node `σ` and descendant `σ'`, `hex σ' ⊆ closedBall (S σ) ((259/60)(dX_σ + dY_σ))`, and
  `seamRect σ ⊆` the same ball. `259/60 ≈ 4.32` is below N 8.2's 6.51; the exact route avoids NOTES' double count.
  `cover_limit_G3` accepts any `C`, so the ledger row is "=" with a better constant.
- **`cover_limit_tau`**: `cover_limit_G3` at `t = τ` with `hG3` discharged by `g3_ball`. The new hypothesis is
  `hstruct` (A.5).

Ledger: `cover_limit_tau`.

| hypothesis | stands for | hand proof | strength |
|---|---|---|---|
| `hG`, `hL`, `hR`, `hseam` | as in `cover_limit_G3` | as there | as there |
| `hroot : Valid root` | the root interval has `r > 0`, `dX, dY > 0` | L10 sec. 2.1 | = |
| `hstruct` | each gap curve lies in its subtree's fills and its seam piece; fills ⊆ hexagons | N 7.4 (i)-(iii) definitions, LPS Thm 7.1 (A.3), L10 Theorem 1 (A.5) | = (it replaces (G3) by its two ingredients) |

Witnesses:
- `g3_ball` and the lemmas before it have no geometric hypotheses (only `Valid root`), so they need none.
- For `cover_limit_tau` there is **no checked toy instance**. The real P-side τ configuration is the witness
  (referee R30 sec. 14, a50be04). Its hypotheses are met in that configuration, with no residual beyond the named
  inputs:
  - A.1-A.3 and A.5;
  - L11 2.5 ((G2) for the LPS hexagons, proved by exact certificates; Y side: L11 3.7 interior-disjointness, 3.8
    contact injectivity, 4.2 (2));
  - L10 Theorems 1-2 and the N 9.2 strict-convexity step;
  - assembling `NodeHyps` from the wrappers. `hfillD` comes from `hfillD_cone_P`, since the P side is always
    child-cusp.

### (G3), Y side and chains (`ContactY.lean`, `G3.lean`)

- **Re-proved from L8** `ContactY.lean`: `contact_triangle_Y_tau` (L10 Theorem 2, Y side). The Y contact triangle
  is the coordinate swap of `T(r)` scaled by `c Λ_Y`, of either sign.
- Generic `Frame` (contact, scale, hexagon vertex family) with `Frame.Good`: the contact bound, the two children
  identities, and the vertex bound. `Frame.g3_ball` and `Frame.cover_limit` are proved once.
  - P instance `frameP` (`hexP`); Y instance `frameY` (`swapC ∘ hexP`, `scaleY = c Λ_Y`).
  - The Y coefficients are the P ones swapped and negated: `(fx, fy) = (ex, cx)`, `(gx, gy) = (-ey, -cy)`. So
    `contact_close_Y` has the same constant `29/20` on the same τ-range.
- Chains (`concat_arc`'s `hdiam`, `hp`):
  - `Frame.chain_diam`: if the `n`-th arc lies in the hexagon of a node at depth `≥ n`, the diameters are
    `≤ 2·(259/120)·κ^n (dX₀ + dY₀) → 0`.
  - `Frame.chain_contacts`: if the junctions are those nodes' contacts with common left (or right) seam point `q`,
    then `|z_n - q| ≤ (29/20 + 17/24)·κ^n (dX₀ + dY₀) → 0`.
  - `Frame.concat_arc_chain` composes both into `concat_arc`.
  - Ledger: `hdiam`, `hp` become **=** given the chain's node sequence (N 7.4 (i): the chain fills of `x` are the
    nodes `[x, d_j]`, of increasing depth) and fills ⊆ hexagons (A.3). The left/right seam point is constant along a
    chain: left-child steps keep `(Xa, Ya)`, right-child steps keep `(Xa + dX, Ya + dY)`.
  - Witnesses: these lemmas have no geometric hypotheses beyond `Valid root` and containments. The containment
    hypotheses are satisfied by the τ-contact triangle instance (chain segments are triangle sides, triangles ⊆
    hexagons).

### (G3) for the walls (`WallG3.lean`)

- **Re-proved from L8** `Wall.lean` (all of it): `Wp`, `wall_form`, `xiStar`, `wall_contact`, `wall_child`,
  `wall_triangle` (L10 Theorem 3: the wall contact triangle is `Dw/(3(1+r)) T(r)`), `wall_branch`.
- New:
  - The wall tree `WSt` (`k_a, k_b, w_a, w_b`), children from `wall_child`.
  - `wNode_valid`: intervals nest, and `Dw` shrinks by at most `2/3` per step, since the mediant fraction
    `(2+r)/(3(1+r))` lies in `[1/3, 2/3]`. Hence `wNode_Dw_le`: `Dw ≤ (2/3)^d Dw₀`.
  - The contact `wz = (ξ*, Dw)` and both children's contacts lie in the box `[w_a, w_b] × [0, Dw]`.
  - `wbox_close`: two box points are within `(99/70) Dw` (`√2 ≤ 99/70`).
  - `whex_close`: the hexagon lies within `|z_mb - z_am| ≤ (99/70) Dw` of `z`.
  - **`g3_ball_wall`**: subtree hexagons and the wall segment of a node lie in `closedBall (w_a, 0) ((99/35) Dw)`.
    This is N 8.2's `2√2 Dw = 2.83 Dw` exactly, as a rational bound.
- The left wall is the `ξ ↔ η` mirror (N 11.1 (B1)). Its bound is the same statement in swapped coordinates (not
  written separately; `swapH` is an isometry).
- No geometric hypotheses beyond `Valid root`, so no witness is needed.

### Lemma G Step 3, corner balls (`CornerBall.lean`)

- `Corner.ball_of_scaling`: a metric composition. If the curve lies in `closedBall O (C₀ ℓ^k)` plus hexagon families
  within `(99/35) D k` of wall points and `(259/60) E k` of seam points, and all of these are `≤ C₀ ℓ^k` with
  `0 ≤ ℓ < 1`, then the curve lies in `closedBall O ((1 + 259/60) C₀ ℓ^k)`, and the radii tend to `0`.
- `hYball_of_scaling`: top wall (`g3_ball_wall`) and Y-side seam (`g3_ball_Y`). `hPball_of_scaling`: left wall as
  the `swapH` image of the wall family (`swap_ball`; `swapH` is an isometry) and P-side seam (`g3_ball`). Their
  conclusions are exactly `lemmaG`'s `hYball` / `hPball` and `hεY` / `hεP`.
- Inputs: A.7 (scaling) and A.8 (structural).
- (B1) wording: (B1) is exact algebra (L10 11.1, [proved]: `H(r)`'s offsets in the wall frame). Lean has only the
  weaker ball form: `g3_ball_wall`, from `wall_triangle` and the box `[w_a, w_b] × [0, Dw]`. Update: (B1)'s strip
  form is now proved (`Wall.whex_strip`, WallStrip.lean), and `LemmaG.StepHyps.strip` follows from it
  (`strip_of_B1`), given the wall-chain containments (A.6). The `lemmaG_checks.py` line
  "left-wall box bound true for n = -1..-11" is a numerical confirmation, not a proof step, and nothing here rests on
  it.
- Witness: the hypotheses are containments and scalar bounds. Take `R k = {O}` (in the small ball) with any valid
  `wr`, `sr` scaled by `ℓ^k` (e.g. `w_a = 0`, `w_b = ℓ^k`, `X, Y` increments `ℓ^k/2`, positions `0`, `O = 0`,
  `C₀ = 2`). For `lemmaG` itself, the real configuration with A.7 and A.8.

### Wall consumers (`WallG3.lean`, after referee R30 sec. 15 W1)

- `cover_limit_wall`: `LemmaTIter.cover_limit` for the wall gaps. Radius `(99/35)(2/3)^d Dw₀`, from `g3_ball_wall`
  and `wNode_Dw_le`.
  - Input `hstruct` (wall analogue of A.5): the gap curve of wall node `σ` lies in its subtree's wall hexagons and
    its wall segment. Sources: N 11.3 / L10 3.1 (wall gaps are tiled as seam gaps, with the wall in the seam's role),
    A.3 for the wall fills.
- `wall_chain_diam`, `wall_chain_contacts`, `wall_concat_arc_chain`: the wall chains' `hdiam` (`≤ 2·(99/70)(2/3)^n
  Dw₀`) and `hp` (junction contacts within `(99/70)(2/3)^n Dw₀` of the constant wall endpoint, both points in the
  node's box). Input: A.6 for wall chains.
- No geometric hypotheses beyond `Valid root` and the containments. The real configuration witnesses them, as for
  the seam versions.

### Λ_Y sign input (`Lambda.lean`)

- **Re-proved from L8** `lines/L8/SandpileL8/Lambda.lean` (all of it, L8 names, `namespace L33.Contact`, proofs
  copied): `Qf`, `Q_left`, `Q_right`, `Qs`, `Q_node`, `lam_ratio`, `X0c`, `rho0`, `rho0_eq`, `rho0_mem`, `unit_rho`,
  `pow_two_mul_ge`, **`lamY_ne_zero`** (L10 Theorem 4: started at a unit interval `[-n-1, -n]`, every node has
  `Q ≠ 1`, so `Λ_Y ≠ 0`). Also re-proved, L8 names: `lam`, `mu`, `mu_mul`, `mu_eq_inv` (L8 `Algebra.lean`),
  `lam_eq` (L8 `SeamCurve.lean`), `lam_mem` (L8 `Seam.lean`).
- Changes from L8: `Kt_pos hr ht` → `Kt_pos ht` (L33's `Kt_pos` omits `hr`); `if_false`/`if_true` → `ite_false`/
  `ite_true` (deprecations at this pin). No other edits.
- No geometric hypotheses (pure algebra on τ), so no witness is needed. AxiomCheck: 13 entries added (194 total).

## Modelling package, steps 1-3 (`Package.lean`, `PackageGraph.lean`, `PackageCover.lean`; NOTES sec. 5)

The gap graphs `G σ` of Lemma T are now **built** from a fill family and the seam, rather than taken as abstract plane
graphs. Generic frame `F` (P side `frameP`, Y side `frameY`), root state `root`, node state `nd σ = gNode τ σ.reverse
root`, contact `zc σ = F.zf (nd σ)`.

**Definition, not input: the fill corners are the node contacts.** `Fills.arc (σ, k)` is indexed by the node, with
endpoints `zc σ`, `zc (false :: σ)`, `zc (true :: σ)` (`lsrc`, `ltgt`). That the LPS fill of the triple `(a_σ, m_σ,
b_σ)` has exactly these three points as corners is the **contact identification** (L10 Theorem 2 with L10 sec. 2.1 /
L7 Lemma 4: the LPS contact of `P_a, P_b` is the formula `zP`, Y side `zY`). It no longer appears among the theorems'
inputs; it is used by the **real-configuration witness** below, which takes each LPS fill as the fill of its node.

**Inputs, as three separately named Props** (each a field-by-field statement R30 can check):

| Prop | tag | fields | source |
|---|---|---|---|
| `FillLPS F root Fl` | (c) | `arc`: each `Fl.arc a` is an arc from `zc (lsrc a)` to `zc (ltgt a)`; `meet`: two arcs of one fill meet only at their shared contacts; `hex`: each arc lies in its node's hexagon `F.hexF (nd σ)` | LPS Thm 5.5 / Def 5.6 (A.1), Thm 7.1 (A.3); L12/L13 |
| `FillPairs F root Fl` | (b) + LPS + hand (`meet`) | `meet`: arcs of distinct nodes meet only at shared contact labels (**not pure (b)**: L11's certificates give it for the closed hexagons / contact triangles; passing to the fills uses the N 9.2 strict-convexity step, which is LPS (strict convexity of the arcs) plus our hand argument, not a certificate); `zc_inj`: distinct nodes have distinct contacts; `seam`: no arc meets the seam over the root range | L11 2.5, 3.7-3.8, 4.1-4.2 (certificates) with the N 9.2 strict-convexity step; L10 (G2) "do not meet the seam"; `zc_inj`: a point of the packing lies on at most two disks, and distinct nodes have distinct pairs `(a_σ, b_σ)` |
| `SeamInput root Fl` | (a) | `cont`: `f` continuous on the root range; `onS`, `onSb`: every `S(nd σ)`, `Sb(nd σ)` is on the graph of `f`; `rect`: over a node's range the graph lies in the node's seam rectangle | L10 Theorem 1 ((a) once matched with L8 `SeamCurve`) |

**Theorems** (all use only the three Props, plus `F.Good` and `Valid root`, which are proved for `frameP`/`frameY` and
hold for unit-interval roots):

- `chain_isArc` (A.6 as a theorem): the chain `chainSet d β = insert (qpt d β) (⋃ j, arc (d^j :: β, d-arm))` is an arc
  from `zc β` to its seam endpoint (`S` for `d = false`, `Sb` for `d = true`). `hcons`, `hfar` from the pair Props via
  label lengths; `hhex` from `FillLPS.hex`; `hdiam`, `hp` from (G3) (`Frame.concat_arc_chain`).
- `gapGraph … σ : PlaneGraph LemmaT.src LemmaT.tgt`: vertices `zc σ, zc (false::σ), zc (true::σ), S(a), S(m), S(b)`;
  edges `E0` a-arm, `E1 = Γ_a^{(m)}`, `E2`, `E3` the seam over `[S(a), S(m)]`, `[S(m), S(b)]`, `E4 = Γ_b^{(m)}`, `E5`
  b-arm, `E6 = A1`, `E7 = A2`, `E8` m-arc. `arc`: `EE_arc` (`chain_isArc`, `isArc_graph`, `FillLPS.arc`); `v_inj`:
  `vv_inj`; `meet`: `EE_meet`. `meet` is reduced to the arc-pair statements by bookkeeping: each edge is its arcs
  (labels `AA i`) plus a seam piece (`PP i`, `EE_decomp`); distinct edges have disjoint arc labels (`AA_disjoint`),
  their common contact labels are shared vertices (`Labs_inter`, `CC_sub`, checked by `decide`), and their seam
  pieces meet only in a shared seam vertex (`PP_inter`, `seam_pairs` by `decide`, plus `S(a) < S(m) < S(b)` in `ξ`,
  `xK_lt`).
- `gap_hL`, `gap_hR` (E, as theorems): `J (false :: σ) = (G σ).EU {6, 2, 1}`, `J (true :: σ) = (G σ).EU {7, 3, 4}`,
  from `chainSet_cons` and `graphOn_union`.
- `gap_hstruct` (A.5 as a theorem, seam side): `J σ ⊆ (⋃ q, F.hexF (gNode τ (σ.reverse ++ q) root)) ∪ seamRect σ`.
- `gap_hseam`: `J σ` meets the root seam arc at `S(a_σ)`.
- **`cover_limit_pkg`**: Lemma T (iv) for the built graphs. Remaining inputs: the three Props and `NodeHyps` at every
  node (the group D placements `hA1`, `hA2`, `hfillA`, `hfillD`, unchanged).

Not in this package: C¹ data at the corners (A.2 external) enters only `hfillD_*`, unchanged.

**Satisfiability witness (hand level).** The real configuration: `Fl.arc (σ, k)` the three boundary arcs of the LPS
fill of node `σ`'s triple (corners at the node contacts by the contact identification above), `Fl.f` the seam function
of L10 Theorem 1. Then `FillLPS` is LPS 5.5 / 7.1 (L12/L13), `FillPairs` is L11's certificates with N 9.2, `SeamInput`
is L10 Theorem 1. This is the witness R30 accepted for `cover_limit_tau` (sec. 14), now with the contact identification
stated as part of it. As before there is no Lean-checked instance: the pair statements are (b), and a cheap
contact-triangle instance would still rest on L11's certificates for them (NOTES 5.3).

AxiomCheck: 20 entries added (214 total). Step 4 (wall version, A.8, the Lemma G `init`/`step` assembly with
`*match`, `hYO`, `hPO`, `hQ`) is not done yet.

## Y-side `hfillD` case split wired to the sign input (`CuspSplit.lean`; R30 sec. 17 follow-up 1)

`pattern_sign` and `lamY_ne_zero` now have a Lean consumer:

- `pattern_left_Y`: `pattern_left` after `swapC`. The child's rays at `z_am` are `-(s'/s)` (toward `c_a'`) and `(s'/s)`
  (toward `c_b'`) times the parent's rays `u` (toward `c_a`), `w` (toward `c_m`).
- `scaleY_ne_zero`: on the tree of a unit interval (`root.r = 1`, `Q · τ^{2n} = ρ0`, as `unit_rho` gives on
  `[-n-1, -n]`), `scaleY (nd σ) = cT · Λ_Y ≠ 0` at every node (`lamY_ne_zero`; `cT > 0` since `D2 > 0`).
- **`hfillD_Y_split`**: given the tangent rule at `z_am` in hexagon terms (`γa ∥ ka u`, `c₈ ∥ k₈ w`, chain arcs
  `γA`, `γc` along the child's rays scaled by `s'`), `s ≠ 0`, `s' ≠ 0`, F ⊆ Z, `hA1`, `hA2`, and A.4 (`s₁`, `s₂`)
  **only under `s s' < 0`**: `hfillD` holds. Case split: `s s' > 0` → `hfillD_cone_Y` (child-cusp); `s s' < 0` →
  `hfillD_cusp_cone` (parent-cusp), via `pattern_sign`.
- **`hfillD_Y_node`**: the same at node `σ` of a unit-interval tree with `s = scaleY (nd σ)`, `s' = scaleY (nd
  (false :: σ))`. `s, s' ≠ 0` are discharged by `scaleY_ne_zero`, so the only sign-dependent input left is A.4 in the
  parent-cusp case.

| hypothesis | NOTES | source | match |
|---|---|---|---|
| `da`, `d₈`, `dA`, `dc` (tangent vectors as positive multiples of hexagon rays) | N 9.1: arcs leave the contacts along the apex lines | LPS Thm 5.5 tangent rule (A.2 external) with ray orientation (`tangent_toward_apex`, A.2 ours) | = |
| `hF`, `hK` | F ⊆ Z, Z in its corner cone | LPS Thm 7.1 (A.3); `hexY_cone_am` | = |
| `hA1`, `hA2` | group D placements | `PlacementT` wrappers | = |
| `hA4` (only when `s s' < 0`) | N 11.4 l. 949-951 | A.4 (ours, (d)) | = |

Witness: the real configuration at a Y node, as for `hfillD_cone_Y` and `hfillD_cusp_cone` (both cases occur: the
child-cusp case wherever `Q` stays on one side of 1, and the parent-cusp case where it crosses 1). AxiomCheck: 4
entries added (218 total).

## Modelling package, step 4 (i): wall fills and wall chains (`PackageWall.lean`)

The wall copy of step 1. Wall node state `wnd σ = wNode σ.reverse root`, contact `wzc σ = wz (wnd σ)`; the fill of a
wall node is indexed by the node with corners `wzc σ`, `wzc (false :: σ)`, `wzc (true :: σ)` (definition; that these are
the LPS wall contacts is the wall contact identification, `wall_contact` / `wall_child`, used by the witness).

| Prop | tag | fields | source |
|---|---|---|---|
| `WFillLPS root Fl` | (c) | `arc`, same-fill `meet`, `hex` (`⊆ whex (wnd σ)`) | LPS 5.5 / 7.1 for the wall family |
| `WFillPairs root Fl` | (b) + LPS + hand (`meet`) | distinct-node `meet` (with the N 9.2 strict-convexity step, as for `FillPairs`); `zc_inj` | L11 (G2c-side) for the wall family |

After R30 sec. 18: the former field `WFillPairs.wall` is **proved** (`warc_off_wseg`, `warc_im_pos`: from `WFillLPS.hex` and `whex_strip`, wall hexagons lie in `η ≥ Dw/3 > 0`) and dropped.

- **`wchain_isArc`**: the wall chain `wchainSet d β` (the `d`-arms of `d^j :: β`) is an arc from `wzc β` to `(w_a, 0)`
  (`d = false`) or `(w_b, 0)` (`d = true`) of node `β` (`wqpt`, constant along the chain: `wqpt_rep`). Uses
  `wall_concat_arc_chain` (wall (G3)). `wchainSet_cons`: chain = first arc ∪ shifted chain.

Witness: the real wall configuration (LPS wall fills, L11 wall certificates), as for `wall_concat_arc_chain`.
AxiomCheck: 5 entries added (223 total).

## Modelling package, step 4 (iii): the Lemma G step graphs, Y side (`PackageStep.lean`)

Unit data `QData`: seam unit roots `U k : St` (frame `F`), top-wall unit roots `W k : WSt`, seam and wall fill
families `SF k`, `WF k`, one seam function `f`; step `k` is `n = -(k+1)`.

**`stepGraph … k : PlaneGraph LemmaGStep.src LemmaGStep.tgt`**, built: vertices `corner = 0`, `(w_n, 0) = wA (W k)`,
`(w_{n+1}, 0) = wB (W k)`, `z_{n,n+1} = F.zf (U k)`, `S(n+1) = Sb (U k)`, `S(n) = S (U k)`, `z_{n-1,n} = F.zf (U (k+1))`.
Edges: `E0`, `E1` wall segments `[0, w_n]`, `[w_n, w_{n+1}]`; `E2 = Γ^W_{Y_{n+1}}(n)` (`wchainSet true []` of `W k`);
`E3 = Γ^S_{Y_{n+1}}(n)` (`chainSet true []` of `U k`); `E4`, `E5` the seam over `[S(n), S(n+1)]` and `[0, S(n)]`;
`E6` cut (a) (`chainSet false []` of `U k`); `E7` cut (b) (`wchainSet false []` of `W k`); `E8`, `E9` cut (c)
(`chainSet true []` of `U (k+1)`, `wchainSet true []` of `W (k+1)`).
- `arc`: `stepE_arc` (`chain_isArc`, `wchain_isArc`, `isArc_graph`, `isArc_seg`).
- `meet`: `stepE_meet`. Each edge is chain arcs (`arcPart`, tree `tr i`) plus a base part on the seam or the wall
  (`basePart`, `stepE_decomp`). Same tree, opposite directions: only the root contact (`same_tree`, from the per-unit
  Props). Different trees: `Mat_inter` (the `QPairs` fields below). Arcs vs bases: `Mat_off`. Bases: `base_meet`
  (intervals along `ξ` on the seam or the wall; seam against wall only at the corner by (E3)). The finite tables
  (`tr`, `bk`, `blo`, `bhi`, `tv_shared`, `base_pairs`, `base_cross`) are checked by `decide`.
- `v_inj`: `stepV_inj`.
- **`stepGraph_match`** (`hYmatch` as a theorem): `(stepGraph (k+1)).EU {0,…,5} = (stepGraph k).EU {0, 5, 8, 9}`.
  `stepGraph_v0`: vertex 0 of every step graph is `0`. **`hYO` is not yet discharged**: it needs `G₀.v 0 = 0`, which waits
  for `G₀` (step 4 (iv)). (Corrected after R30 sec. 18.)

Inputs, as named Props (plus the per-unit `FillLPS`, `FillPairs`, `SeamInput`, `WFillLPS`, `WFillPairs`):

| Prop / field | tag | statement | source |
|---|---|---|---|
| `QUnits.adjS`, `.adjW` | A.7 | `Sb (U (k+1)) = S (U k)`, `wb (W (k+1)) = wa (W k)` (consecutive units share `S(n)`, `(w_n, 0)`) | A.7, L8 closed form `X_n = X0 λ^n` (pending) |
| `QUnits.zid` | (a), exact algebra | `wz (W k) = F.zf (U k)`: the top-wall contact of `[n, n+1]` equals the seam-Y contact `z^Y_{n,n+1}` | exact in `Q(τ)` (R30 sec. 18): `zY` of `[n, n+1]` is `((w_n + w_{n+1})/2, w_{n+1} − w_n)`, for the `λ^k` and `μ^k` parts separately (L10 Thm 2 + Thm 3 / 6.6). To discharge from L8's closed form, with A.7 |
| `QUnits.hU`, `.hW`, `.wpos`, `.Spos`, `.sf` | (a) | valid units, `w_n > 0`, `S_ξ(n) > 0`, one seam `f` | 6.6, L10 Thm 1 |
| `QUnits.cont`, `.f0`, `.E3` | (a) | `f` continuous on `[0, S_ξ(0)]`, `f 0 = 0`, `f > 0` on `(0, S_ξ(0)]` | L10 Thm 1, (E3) |
| `QPairs.gammaY` | (b) | seam fills of different units are disjoint | (gamma_Y), N 11.2 / L11 |
| `QPairs.alphaSame` | (b) | seam and wall fills of one unit meet only at `z_{n,n+1}` | (alpha_Y) with N 9.2 |
| `QPairs.alphaDiff` | (b) | seam and wall fills of different units are disjoint | (alpha_Y), N 11.2 |
| `QPairs.seamOffWall` | (b) | seam fills miss the top wall | (E3), (beta3) |
| `QPairs.wallOffSeam` | (b) | wall fills miss the seam | (beta3), (B1) |
| `QPairs.seamOffSeam` | (b) | seam fills miss the whole seam | (G2c-side)(2), L10 (G2) |

Not yet: the `StepHyps` placements (`ha`, `hb`, `hc`, and `strip` via `strip_of_B1`) stay inputs; the P side (left wall
by `swapH`, `frameP`), `G₀` with `hY0match`/`hP0match`, `hYball`/`hPball` (A.8) and `hQ` are step 4 (iv).

Witness: the real configuration (LPS fills of the four families per unit, L11's certificates for the pair Props, L10
Theorem 1 and (E3) for the seam, and the unit structure of 6.6 / A.7). AxiomCheck: 11 entries added (234 total).

## Modelling package, step 4 (iv) part 1: A.8 for the step graphs (`PackageBall.lean`)

- **`stepGraph_ball`** (`hYball` as a theorem for the built graphs): `(stepGraph k).EU {0,…,5} ⊆ closedBall 0 (epsY k)`,
  `epsY k = 2 S_ξ(n+1) + (259/60)(dX + dY)(U k) + 3 w_{n+1}`. Wall segments: `|p| ≤ w_{n+1}`. Wall chain: wall (G3) ball
  (`g3_ball_wall`). Seam chain: (G3) ball (`Frame.g3_ball`) about `S(n)`, with `|S(n)| ≤ 2 S_ξ(n)` (`S_norm`). Seam over
  `[0, S_ξ(n+1)]`: `|p| ≤ 2ξ` (`seam_norm`).
- **`epsY_tendsto`**: `epsY k → 0` given that `S_ξ(n+1)`, `dX + dY` of `U k`, and `w_{n+1}` tend to `0`.

| input | tag | statement | source |
|---|---|---|---|
| `QSeamBound.fle` | (a) | `f ξ ≤ ξ` on `[0, S_ξ(0)]` | (E3): `S_η = (X − Y)/2 ≤ (X + Y)/2 = S_ξ` (`Y ≥ 0`) |
| `epsY_tendsto` hypotheses | A.7 | unit sizes tend to `0` | L8 closed form (`X_n = X0 λ^n`, `Y_n` with `μ^n`), pending |

Witness: the real configuration, as for `stepGraph`. AxiomCheck: 4 entries added (238 total). Remaining in step 4
(iv): `G₀` with `hY0match`/`hP0match`, the P side (left wall via `swapH`), and `hQ`.

### R30 sec. 18 fixes (`PackageWall.lean`, `PackageStep.lean`)

- Over-assumed fields removed and proved from `WFillLPS.hex` with `whex_strip` / `subtree_strip` ((B1) is exact
  algebra): `WFillPairs.wall` → `warc_off_wseg`; `QPairs.wallOffWall` → `wallOffWall`; `QPairs.wallB1` → `wallB1`
  (wall hexagons of unit `k` lie in the open strip `(w_{n}, w_{n+1})` in `ξ` (`warc_re`), and these strips are ordered
  along the units, `W_order`). The trust base shrinks by three fields.
- `QUnits.zid` relabelled (a), exact algebra (Thm 2 + Thm 3 / 6.6), to be discharged from L8's closed form; the B4
  prose citation is dropped.
- `FillPairs.meet` / `WFillPairs.meet`: labelled "(b) + LPS + hand", since the N 9.2 strict-convexity step is LPS plus
  our hand argument, not a certificate.
- `hYO`: not discharged yet (needs `G₀.v 0 = 0`); the step-graph text is corrected.
