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
| C3: three C^1 arcs at a vertex | | open |
| C4: Lemma G | | open |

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
| int fill(a,m,b) | `inside F`. Identifying it with the topological interior of the closed fill needs (A): the fill is compact with frontier F. Then TauCeti `IsJordanCurve.eq_filledHull_sdiff_of_isOpen_of_isBounded` gives int fill = inside F. Not stated as a separate theorem yet |

Placement lemma `L33.meets_inside_of_local_sides` (NOTES 9.2, "A1, A2 inside J_ab"). Hypotheses, all geometric:
- an open `N ∋ x₀ ∈ J` with `N \ J = N₁ ∪ N₂`, both preconnected ("near x0, J_ab is the graph alone");
- a point `q ∈ N₁` on a connected unbounded set `R` missing `J` ("the vertical segment [p, q] meets J_ab only at x0",
  extended upward: "above the graph there are no P-side points");
- `A` meets `N₂` ("A1, A2 leave S(m) into the P side").
Conclusion: `A` meets the inside of `J`. The proof uses `local_sides`: the two local sides lie in different components.

Not formalized from 7.4: (iv) (iteration to depth d, intersection over d). The brief's C2 is (ii)-(iii).
