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
| **`gafa_prop_2_8`** | **C1(c), LPS GAFA Prop. 2.8 for Γ₃.** `U` open, `u` differentiable on `U` with `fderiv u` Lipschitz on `U`, and for a.e. `x ∈ U`: `fderiv u` differentiable at `x`, `hessMat u x ∈ closure Gamma3`, `hessMat u x ∉ symInterior Gamma3`. Then `ViscSuper (closure Gamma3) U u ∧ ViscSub (symInterior Gamma3)ᶜ U u` | none |
| `prop28_super` | generic: `G` closed, `DownClosed G`, `D²u ∈ G` a.e. ⇒ `ViscSuper G U u` | none |
| `prop28_sub` | generic: `H` closed, `UpClosed H`, `D²u ∈ H` a.e. ⇒ `ViscSub H U u` (from `prop28_super` applied to `-u`) | none |
| `prop28_key`, `second_order_of_isLocalMin`, `volume_image_null` | the steps of LPS's proof (below) | none |
| `gamma3_downClosed`, `closure_gamma3_downClosed` | (G1) for Γ₃ and its closure | none |

| `ford_mem`, `ford_mem_bandPacking` | For `k : ℤ`, `q : ℕ`, `q ≥ 1`, `gcd(p, q) = 1`: `fordR (2k) 1 p q ∈ B_k` and `fordR (2k+2) (−1) p q ∈ B_k`. Here `fordR L s p q = circ (L + s/q², 2p/q) (1/q²)` is the Ford circle tangent to `x = L` at `(L, 2p/q)` from side `s` | none |
| `ford_C1a` | (a1) and (a2) for those Ford circles: `mC (2k + 1/q², 2p/q) (1/q²)` and `mC (2k + 2 − 1/q², 2p/q) (1/q²)` are in `Gamma3` and not in `symInterior Gamma3` | `AnnalsThm12` |
| `ford_soddy`, `unit_soddy`, `unit_mem`, `farey_split`, `sphere_inter_sphere`, `tangentAt_*` | Proof steps. The mediant Ford circle is a Soddy circle of (line, Farey neighbours). The unit circles `(2k+1, 2n)` are reached from the generator. Every reduced `p/q` with `q ≥ 2` splits as a mediant (Bezout) | none |

`ford_mem` is a non-vacuity check on `bandPacking`. Starting from the generating triple, the `IsSoddy`
constructor produces every Ford circle of the strip, and each step comes with an explicit witness of all six
tangency points.

| `stdCurve`, `stdCurve_fixed`, `stdCurve_left/right` | The standard curve of LPS GAFA sec. 6's recursion. It is the unique fixed point (Banach) of the self-similarity operator: left child `(p₁, c₁ = (2p₁+c)/3, s = (p₁+p₂+c)/3)`, right child `(s, c₂ = (2p₂+c)/3, p₂)`. Coordinates relative to the control triangle, where both child maps are `11/12`-contractions | none |
| `stdCurve_mem_Tri`, `stdCurve_injective` | It lies in the closed control triangle and is injective | none |
| `apCurve_isArc`, `apCurve_mem_convexHull`, `apCurve_zero/one` | The curve `apCurve a c b` of a control triangle (endpoints `a, b`, tangent intersection `c`) is an arc from `a` to `b` (L33's `IsArc`, restated verbatim) when `a, b, c` are not collinear. It lies in `conv {a, b, c}` | none |

LPS GAFA sec. 6 says that Def. 5.1's Apollonian curve with endpoints `p₁, p₂` and endpoint-tangent intersection
`c` is the curve of this recursion. That identification (via Lemma 4.3 and Thm 5.5) is **not yet formalized**.
Until it is, `apCurve` serves as the circle-free definition, and the identification is a statement to be named
(planned `GAFA_sec6_curve`).

**Definitions used by Prop. 2.8** (`Prop28.lean`). A referee must check these against L9 NOTES 2.1, and L35 should adopt
or match them.
- `hessMat f x i j = D²f(x)(e i, e j)`, `e = (1, I)`.
- `QLe B A`: `vᵀBv ≤ vᵀAv` for all `v`.
- `ViscSuper G U u`: for every `x₀ ∈ U` and every `C²` function `φ` with `φ x₀ = u x₀` and `φ ≤ u` near `x₀`,
  `hessMat φ x₀ ∈ G`.
- `ViscSub H U u`: the same with `u ≤ ψ` near `x₀`, concluding `hessMat ψ x₀ ∈ H`.
- L9's supersolution is `ViscSuper (closure Gamma3)`; its subsolution is `ViscSub (symInterior Gamma3)ᶜ`.
- `C^{1,1}(U)` is read as: differentiable on `U`, with `fderiv` Lipschitz on `U`. "`D²u(x)` exists" is read as:
  `fderiv u` is differentiable at `x`.

**Proof (LPS's, with `φ − (ε/2)|x − x₀|²` in place of their quadratic approximation).**
- Shrink to a ball `B̄(x₀, ρ)` on which `φ ≤ u` and `Dφ` is Lipschitz.
- For `|p| < ερ/2`, the tilted function `u − φ + (ε/2)|x − x₀|² − ⟨p, x − x₀⟩` has its minimum on `B̄` inside the open
  ball. At such a minimiser `y`, `p = F(y) := ∇u(y) − ∇φ(y) + ε(y − x₀)`.
- `F` is Lipschitz, so the minimisers form a set `A` with `B(0, ερ/2) ⊆ F(A)`. A Lipschitz image of a null set is
  null (via `μHE[2] = volume`), so `A` has positive measure and contains a point `y` where `D²u(y)` exists and lies
  in `G`.
- At `y`, the second-order condition at a minimum gives `D²φ(y) − εI ≤ D²u(y)`. `G` is downward closed, so
  `D²φ(y) − εI ∈ G`.
- Let `ρ → 0` (`D²φ` is continuous, `G` is closed), then `ε → 0`.
- Subsolution half: apply the supersolution half to `−u` with `{−A : A ∈ H}`. For Γ₃, take `H` = the symmetric
  matrices outside the open set `gammaOpenCore`. It is closed and upward closed, and on symmetric matrices "∉ H"
  is the same as "∈ symInterior Gamma3".

Proof of (a1): Thm 1.2's g is a two-sided representative of A_C with Δg ≤ 1; `g + e`, `e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2`
(Δe = 2, e = ½|x|² − (x₁+x₂)/2) witnesses A_C + I in Γ₃. Proof of (a2): the L8 bridge's (`A2.lean`), ported.

## Hypothesis-only items (named Props; never `axiom`)

| name | file | source (exact) | faithful / no stronger / satisfiable |
|---|---|---|---|
| `AnnalsThm12` | `C1a.lean` | LPS Annals v4 **Thm 1.2** (existence, periodicity (1.5) on L_C (1.4), maximality); representative = (1.2) | Clause by clause the printed statement. Kernel-checked in Trellis (`wpegden/superharmonic` @ 45094b2, v4.33.0) as root `BandOdometerTheorem` (L8 TRELLIS_CHECK sec. 1.2: EXACT; CI `lean-trellis.yml`). Satisfiable because it is a theorem there, **provided our `bandPacking` is the band packing** (no extra circles): see referee item R1. |

| `GAFA_Thm_5_5` | `GAFADefs.lean` | LPS GAFA v2 **Thm 5.5** (tangent line at `γ(α)` at angle `α/2`; the "in particular convex" sentence is not included) | Faithful to the printed text, given Def. 5.1 (`IsApCurve`). Satisfiable: a ∀-statement over curves, true for LPS's curves. Non-vacuity of `IsApCurve` (that it has instances) is pending (R4) |
| `GAFA_Thm_7_1` | `GAFADefs.lean` | LPS GAFA v2 **Thm 7.1** (existence of the triangulation; closure convex) | Faithful given Defs 5.6-5.8 (`IsApTri`, `IsDegTri`, `IsApTriangulation`). Satisfiability rests on the definitions being exactly LPS's (R3, R4). An over-constrained definition would make this ∃-statement false; see R3 |
| `GAFA_Thm_7_2` | `GAFADefs.lean` | LPS GAFA v2 **Thm 7.2** (piecewise quadratic `C^{1,1}` `u` on `S̄`, `D²u = m(C)` on `int T_C`) | READING: "piecewise quadratic, Hessian `m(C)` on `int T_C`" means `u` equals a quadratic with Hessian matrix `mC` on `interior (T C)`. `C^{1,1}(S̄)` is `IsC11On u (closure S)`. **Main risk (NOTES): LPS's proof of `C^{1,1}` is one sentence** |
| `GAFA_Sec_7_2` | `GAFADefs.lean` | LPS GAFA v2 **sec. 7.2** ("S is a full-measure subset of its convex closure Z") | `volume (closure S \ S) = 0`, literal |

## Referee items (statement matching)

- **R3 (Defs 5.6-5.8: `IsApTri`, `IsDegTri`, `IsApTriangulation`).** Check each clause against the GAFA v2 text.
  - The vertex pattern of the three degenerate triangles is not stated separately. It is forced by the tangency
    clause, which is Remark 5.9's form of "boundary curves meet at right angles".
  - "Region enclosed by" is TauCeti's `filledHull`, a closed set.
  - The successor is the smallest circle externally tangent to all three (`IsSucc`).
  - Def. 5.1 (`IsApCurve`) requires `|α(C₂) − α(C₁)| < π`, so the angle lift is the interstice arc.
- **R4 (non-vacuity of the GAFA definitions).** Planned: show that the sec. 6 recursion curve
  (`apCurve`, proved to be an arc) satisfies `IsApCurve` (needs LPS Lemma 4.3, the median rule). That gives
  instances of Def. 5.1 and, with the fill recursion, of Defs 5.6-5.8.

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
