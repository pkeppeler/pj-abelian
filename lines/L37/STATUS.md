# L37 status: C1 in Lean (the LPS results we cite)

Branch `claude/line-L37-lps`. Pin: Lean `v4.37.0-rc2`, TauCeti `36c3a6a1a733119b5df3dc6028e26d69ecca6a8c`
(Mathlib `a7bad5ae`), `lake-manifest.json` identical to `lines/L33`'s. Build: `lake exe cache get && lake build`;
axioms: `lake env lean AxiomCheck.lean`. A referee reads this file and the Lean only.

Sources: LPS GAFA = Levine-Pegden-Smart, "Apollonian structure in the abelian sandpile", arXiv 1208.4839**v2**;
LPS Annals = Levine-Pegden-Smart, "The Apollonian structure of integer superharmonic matrices", arXiv 1309.3267**v4**.

## Conventions (shared with L35/L36; proposed, to be aligned with L35's definitions)

- Plane: `ℂ` (as in L33). Lattice: Mathlib `GaussianInt`; `lap4` = four-neighbour Laplacian Σ_{y∼x}(f y − f x).
- Matrices: `Matrix (Fin 2) (Fin 2) ℝ`. `Gamma3` (`Basic.lean`) = the paper's Γ₃: symmetric A with an integer witness w,
  `lap4 w ≤ 3`, `w(x) ≥ ½xᵀAx − ε|x|²` for |x|² ≥ R(ε). Same text as `lines/L8/TrellisBridge/.../A2.lean`'s `Gamma3`.
- **Interior of Γ₃ is relative to the symmetric matrices** (`symInterior`). Γ₃ ⊆ S², so its interior in all 2×2
  matrices is empty; with that reading "D²φ ∉ int Γ₃" holds always and the subsolution notion would be vacuous.
- Band packing (`Packing.lean`): Annals sec. 1.1 verbatim in structure. General circles `circ c r`, `line n d`;
  `B_k` = least family containing `x = 2k`, `x = 2k+2`, `circ (2k+1) 1` and closed under adding Soddy general circles of
  its pairwise tangent triples; `bandPacking = ⋃ B_k`. `AC c r = ½[[r + c.re, c.im], [c.im, r − c.re]]` (Annals (1.3)),
  `mC c r = AC c r + 1` (paper's m(C); `mC_circle`: centre `(m₁₁ − m₂₂, 2m₁₂)`, radius `m₁₁ + m₂₂ − 2`).

## Proved (Lean, standard axioms only; `AxiomCheck.lean`)

| theorem | statement | inputs |
|---|---|---|
| `C1a1` | `circ c r ∈ bandPacking → mC c r ∈ Gamma3` (C1(a)(a1)) | `AnnalsThm12` |
| `C1a2` | `circ c r ∈ bandPacking → mC c r ∉ symInterior Gamma3` (C1(a)(a2), every circle) | `AnnalsThm12` |
| `mC_add_not_mem_Gamma3` | `δ > 0 → mC c r + δI ∉ Gamma3` | `AnnalsThm12` |
| `no_strictly_larger` | no `f`, `lap4 f ≤ 1`, grows at least like `q_{A_C + δI}` | `AnnalsThm12` |
| `lap4_eShift`, `qf_add_smul_one`, `mC_circle`, `mC_isSymm` | helpers | none |

Proof of (a1): Thm 1.2's g is a two-sided representative of A_C with Δg ≤ 1; `g + e`, `e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2`
(Δe = 2, e = ½|x|² − (x₁+x₂)/2) witnesses A_C + I in Γ₃. Proof of (a2): the L8 bridge's (`A2.lean`), ported.

## Hypothesis-only items (named Props; never `axiom`)

| name | file | source (exact) | faithful / no stronger / satisfiable |
|---|---|---|---|
| `AnnalsThm12` | `C1a.lean` | LPS Annals v4 **Thm 1.2** (existence, periodicity (1.5) on L_C (1.4), maximality); representative = (1.2) | Clause by clause the printed statement. Kernel-checked in Trellis (`wpegden/superharmonic` @ 45094b2, v4.33.0) as root `BandOdometerTheorem` (L8 TRELLIS_CHECK sec. 1.2: EXACT; CI `lean-trellis.yml`). Satisfiable because it is a theorem there, **provided our `bandPacking` is the band packing** (no extra circles): see referee item R1. |

## Referee items (statement matching)

- **R1 (band packing).** `bandPacking` must contain exactly the circles of Annals sec. 1.1's B. An extra circle would make
  `AnnalsThm12` stronger than its source. Checks: `Tangent` = "distinct, meet in exactly one point, or are parallel
  lines"; `PairwiseTangent` requires three distinct tangency points (∞ for parallel lines); `IsSoddy` requires the
  six tangency points to be distinct, which removes the degenerate Apollonius solutions through a contact point.
  Planned Lean support: at most two Soddy circles per pairwise tangent triple, and the Descartes rule (1.7) on our
  definitions.
- **R2 (Trellis match).** `AnnalsThm12` against Trellis `BandOdometerTheorem` (verbatim in L8 TRELLIS_CHECK sec. 1.2).
  - Trellis states periodicity as `∃ a, A_C v = a ∧ g(x+v) = g x + x.re a.re + x.im a.im + g v`; ours is
    `g(x+v) = g x + xᵀ A_C v + g v` for v with `A_C v ∈ ℤ²`. These are the same.
  - Maximality is `|f − g| ≤ B` (real) against Trellis's `natAbs ≤ B` (ℕ). Equivalent.
  - Trellis's `BandCircle` uses integer curvature-centre coordinates. Ours is geometric (sec. 1.1).
