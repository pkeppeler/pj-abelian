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
| C2: Lemma T (ii)-(iii) | | open |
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
