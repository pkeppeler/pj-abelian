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
| C3: three C^1 arcs at a vertex | `L33.three_sectors`, `L33.theta_sectors_A`, `L33.theta_sectors_B` (ThreeSectors.lean; core in Sectors.lean, Radial.lean) | **proved** |
| C4: Lemma G | `L33.LemmaG.lemmaG` (LemmaG.lean); parts `LemmaGInit.init`, `LemmaGStep.step`, `LemmaG.side`, `nested_cover`, `nested_disjoint` | **proved** |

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
are the three sectors."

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
