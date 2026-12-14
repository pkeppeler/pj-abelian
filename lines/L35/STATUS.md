# L35 status: Steps B and C in Lean (convergence, cap convergence; CIL)

Base: TauCeti @ `36c3a6a`, Lean v4.37.0-rc2, Mathlib `a7bad5ae` (the L33 pin; `lake-manifest.json` equals L33's plus
`viscosity_solns` and `AleksandrovDifferentiability`). Outside Lean code enters only as pinned Lake requires:
- TauCeti (Apache-2.0) @ `36c3a6a1a733119b5df3dc6028e26d69ecca6a8c`;
- viscosity-solution-theory (Apache-2.0, willmfeldman) @ `e34fe7ee502d572c7d2933209c46212e4652af89` (release 0.5.0),
  which pulls aleksandrov-differentiability (Apache-2.0) @ `058378f`.
  `viscosity_solns` is listed before TauCeti in `lakefile.toml` so that Mathlib resolves to TauCeti's pin.

**Library compatibility fix (orchestrator decision: route (b)).** At this Mathlib, one module of `viscosity_solns`
(`Analysis/SemiconvexJensen/Aleksandrov/Basic/Core/JetsAndFTC.lean:92`) fails: `ContinuousLinearMap.smulRightL` gained
two explicit scalar arguments. With the one-token change `smulRightL Real (Point n) Real` →
`smulRightL Real Real Real (Point n) Real` applied to the fetched package (not stored in this repo), the whole library
builds, and `#print axioms ViscositySolns.Comparator.challenge_ishii_lemma` is `[propext, Classical.choice, Quot.sound]`.
`ci/patch_vst.sh` applies it in CI after the dependencies are fetched. It checks the file's sha256 at the pin
(`436f645b…7e23`), changes that one identifier with `sed`, fails unless exactly one line changed, and prints the diff.
Licences: viscosity-solution-theory Apache-2.0, aleksandrov-differentiability Apache-2.0 (LICENSE files at the pins).

Layout: two Lake libraries. `SandpileA` (directory `SandpileA/`) is Step A at this pin. `L35Convergence` is everything
else and imports `SandpileA`.

Build: `lake build` in this directory. Axioms: `lake env lean AxiomCheck.lean` (output in `axioms.txt`: every listed
theorem `[propext, Classical.choice, Quot.sound]`). No `sorry`, `axiom`, `native_decide`, `implemented_by`, `unsafe`,
`ofReduceBool` in `L35Convergence/` (grep: 0 hits).

## Hypothesis-only items

None so far. No theorem in L35 takes an unproved named input.

## Proved

| item | Lean | status |
|---|---|---|
| Step A at this pin (L8 statements, names and namespace `SandpileL8.Grid` unchanged) | library `SandpileA`: `SandpileA/Grid, Identity, Switch, Recurrent, Burning, LeastAction` (`exists_least`, `phi_le`, `Ustar_ge_B`, `sum_formula`, `switch_iff`, `cap_lt_sqrt2`, `band_of_twos_iff`, `sandpile_identity`, `least_action`, `burns_iff_odometer_one`, ...) | **proved**. Copied from `lines/L8/SandpileL8` with two proof-line fixes for the newer Mathlib (Identity.lean:101 `try simp`, LeastAction.lean:152 `Finset.notMem_empty`) and `import` paths; statements unchanged |
| (G1) downward closed | `L35.Gamma3_downward` | proved |
| members of Γ₃ | `L35.zero_mem_Gamma3`, `L35.diag21_mem_Gamma3` (witness `a(a-1) + b(b-1)/2`, `Lap = 3`) | proved |
| trace bound | `L35.trace_le_of_mem_Gamma3`: `A ∈ Γ₃ → A₀₀ + A₁₁ ≤ 3`; `L35.trace_lt_of_mem_interior`: `X ∈ int Γ₃ → tr X < 3`; `L35.Gamma3_ne_univ` | proved |
| second-order touching | `L35.qf_hess_nonneg_of_isLocalMin`, `L35.qle_hess_of_isLocalMax`, `L35.hess_quadraticModel` | proved (uses the viscosity library's semijet lemmas) |
| non-vacuity | `isViscSuper_qf_diag21`, `isViscSub_qf_threeHalves`, `isViscSuper_zero`, `isViscSub_barrier`, `barrier_le_zero`, `barrier_eq_zero_of_boundary`, `closure_rect` | proved |
| (G1) for the closure | `L35.closure_Gamma3_downward` | proved |
| (G2) cl Γ₃ - εI ⊆ int Γ₃ | `L35.sub_smul_one_mem_interior` | proved |
| bridge to CIL's operator form | `L35.G0`, `L35.Gop ε` (`G₀(X) = dist(X, (int Γ₃)ᶜ) - dist(X, cl Γ₃)` on the symmetric part, shifted by εI); `G0_nonneg_iff` (≥ 0 iff ∈ cl Γ₃), `G0_nonpos_iff` (≤ 0 iff ∉ int Γ₃); `IsViscSub.toViscositySubsolution`, `IsViscSuper.toViscositySupersolution_sub` (u - ε\|z\|²/2 is a semijet supersolution of `Gop ε`) | proved; the test-function → semijet step is the library's `ViscositySubsolution.of_smoothTestFunctionSubsolution` (CIL sec. 2) |
| penalisation (the use of CIL Lemma 3.1 in 2.6) | `L35.exists_interior_doubled_max`: K compact, Ω ⊆ K open, w usc, v lsc on K, w - v ≥ M at a point of K, w - v < M on K \ Ω ⇒ ∃ α > 0 and a maximiser of w(x) - v(y) - (α/2)\|x - y\|² over K × K with x, y ∈ Ω | proved here (not taken from CIL) |
| negative non-vacuity | `one_mem_Gamma3`; `zero_mem_interior_Gamma3` (`0 ∈ int Γ₃`); `trace_le_of_mem_closure`; `not_isViscSub_zero` (`0` is NOT a subsolution on `rect ρ`, ρ > 0); `not_isViscSuper_qf_three` (`(3/2)\|z\|² = q_{3I}` is NOT a supersolution on `rect ρ`) | proved |
| **comparison 2.6** | `L35.comparison`: Ω open bounded, `IsViscSub Ω w`, `IsViscSuper Ω v`, `w ≤ v` on `cl Ω \ Ω` ⇒ `w ≤ v` on `cl Ω`. `L35.viscSol_unique` | **proved**. CIL Thm 3.2 enters as the library's proved `Comparator.challenge_ishii_lemma` (no hypothesis) |

## Definitions (`L35Convergence/Defs.lean`), against PROOF.md sec. 2 / NOTES 2.1-2.2

Conventions: `P2 = Fin 2 → ℝ` (the viscosity library's `Point 2`; coordinate 0 = ξ, coordinate 1 = η, η = 0 is the
grid's top row); `Mat2 = Matrix (Fin 2) (Fin 2) ℝ`, entrywise topology, not assumed symmetric;
`qf A y = (1/2) y·(A y)`; `zv a b = (a, b) ∈ ℝ²`; `nsq a b = a² + b²`; `lap` is L8's
`lap w x y = w(x+1,y) + w(x-1,y) + w(x,y+1) + w(x,y-1) - 4w(x,y)`.

| PROOF.md / NOTES text | Lean |
|---|---|
| Γ₃ := {A : some w: ℤ² → ℤ, Lap w ≤ 3 on ℤ², w(y) ≥ y·Ay/2 - o(\|y\|²)}, where o(\|y\|²) means liminf_{\|y\|→∞} (w(y) - q_A(y))/\|y\|² ≥ 0 | `Gamma3 = {A \| ∃ w, IsWitness A w}`; `IsWitness A w := (∀ a b, lap w a b ≤ 3) ∧ ∀ ε > 0, ∀ᶠ p in cofinite, qf A (zv p.1 p.2) - ε * nsq p.1 p.2 ≤ w p.1 p.2`. "For all but finitely many lattice points" is exactly "for \|y\| large" on ℤ², so this is the liminf condition verbatim. |
| D²φ(x₀) | `hess φ x₀ = bilinearMapHessian (fderiv ℝ (fderiv ℝ φ) x₀)`, the matrix `(D²φ(x₀)(eᵢ, eⱼ))ᵢⱼ` |
| u lsc is a supersolution if φ ∈ C² touching u from below at x₀ ∈ Ω (u - φ has a local min at x₀) implies D²φ(x₀) ∈ cl Γ₃ | `IsViscSuper Ω u := LowerSemicontinuousOn u (closure Ω) ∧ ∀ x₀ ∈ Ω, ∀ φ, ContDiff ℝ 2 φ → IsLocalMin (fun z => u z - φ z) x₀ → hess φ x₀ ∈ closure Gamma3` |
| u usc is a subsolution if φ touching from above at x₀ implies D²φ(x₀) ∉ int Γ₃ | `IsViscSub Ω u := UpperSemicontinuousOn u (closure Ω) ∧ ∀ x₀ ∈ Ω, ∀ φ, ContDiff ℝ 2 φ → IsLocalMax (fun z => u z - φ z) x₀ → hess φ x₀ ∉ interior Gamma3` |
| a solution is a continuous function that is both | `IsViscSol Ω u := ContinuousOn u (closure Ω) ∧ IsViscSuper Ω u ∧ IsViscSub Ω u` |
| Ω = (0,1) × (0,ρ) | `rect ρ = {z \| 0 < z 0 < 1 ∧ 0 < z 1 < ρ}`; `closure_rect`: `cl = [0,1] × [0,ρ]` for ρ > 0 |
| n = W + 1, H_n = ceil(ρn) - 1, u_n(ζ) = n⁻² U*(round(nζ)) | `Hn ρ n = ⌈ρ n⌉ - 1`; `un ρ n z = Ustar (n - 1) (Hn ρ n) (round (n z₀)) (round (n z₁)) / n²` (Mathlib `round` = round half up) |

Notes for the referee on the definitions:
- `IsViscSuper Ω`, `IsViscSub Ω` do not themselves require `Ω` open (R32 C1). Every theorem that uses them for a
  conclusion assumes `IsOpen Ω` (`comparison`, the bridge lemmas) or is stated on `rect ρ`, which is open
  (`isOpen_rect`). `isViscSol_qf_diag21`: `q_{diag(2,1)}` is a solution on every Ω, so `IsViscSol` is inhabited.
- Test functions are global C² (`ContDiff ℝ 2`) and "touching" is a local min / max of `u - φ` in the whole plane at an
  interior point (so it is the same as within Ω). This is the PROOF.md wording. Equivalence with the semijet
  formulation (CIL sec. 2) will come from the viscosity library's
  `viscosity{Sub,Super}solution_iff_smoothTestFunction{Sub,Super}solution`.
- u's values off `cl Ω` never matter: semicontinuity is on `cl Ω`, touching is at points of the open Ω.
- Γ₃ is not trivial either way: `0, diag(2,1) ∈ Γ₃` and `tr ≤ 3` on Γ₃ (so `4I ∉ Γ₃`).

## Non-vacuity of the viscosity notions (brief item 1)

- Supersolution: `q_{diag(2,1)}(z) = z₀² + z₁²/2` on any Ω (`isViscSuper_qf_diag21`), and `0` (`isViscSuper_zero`).
- Subsolution: `(3/4)|z|²` on any Ω (`isViscSub_qf_threeHalves`).
- Zero boundary problem on `rect ρ`, ρ > 0: the barrier `b(z) = max(2z₀(z₀-1), 2z₁(z₁-ρ))` of PROOF.md 2.2 is a
  subsolution (`isViscSub_barrier`), `0` is a supersolution, `b ≤ 0` on `cl Ω` (`barrier_le_zero`) and `b = 0` on
  `cl Ω \ Ω` (`barrier_eq_zero_of_boundary`). (Existence of the solution itself is T1.)

## Viscosity-library statements used (a referee checks these statements, not their proofs)

Definitions there (`ViscositySolns`, @e34fe7e): `Point n = Fin n → ℝ`, `Hessian n = Matrix (Fin n) (Fin n) ℝ`,
`Jet n = {gradient : Point n, hessian : Hessian n}`,
`quadraticModel x₀ r p X x = r + p·(x - x₀) + (1/2) (X(x - x₀))·(x - x₀)`,
`SemijetRemainder C x₀ ρ := ρ =o[𝓝[C] x₀] (x ↦ ‖x - x₀‖²)`,
`Superjet C u x₀ := {J | ∃ ρ, SemijetRemainder C x₀ ρ ∧ ∀ᶠ x in 𝓝[C] x₀, u x ≤ quadraticModel x₀ (u x₀) J.gradient J.hessian x + ρ x}`
(`Subjet`: `≥`), `ClosedSuperjet C u x := {J | ((x, u x), J) ∈ closure {((z, u z), K) | z ∈ C, K ∈ Superjet C u z}}`
(`ClosedSubjet` likewise). `ViscositySubsolution C F u := UpperSemicontinuousOn u C ∧ ∀ x ∈ C, ∀ J ∈ Superjet C u x,
F x (u x) J.gradient J.hessian ≤ 0`; `ViscositySupersolution`: lsc, `Subjet`, `0 ≤ F …`.
`quadraticPenalty α x y = (α/2) (x - y)·(x - y)`.

1. **CIL Theorem 3.2** `ViscositySolns.Comparator.challenge_ishii_lemma`: for `C, D` locally compact, `u` usc on `C`,
   `v` lsc on `D`: `QuadraticPenaltyIshiiLemmaOn C D u v`, i.e. for every `α > 0` and every `(x, y) ∈ C × D` that is a
   local maximum relative to `C × D` of `u x' - v y' - quadraticPenalty α x' y'`, there are `X, Y` with
   `(α(x - y), X) ∈ ClosedSuperjet C u x`, `(α(x - y), Y) ∈ ClosedSubjet D v y` and `IshiiMatrixRelation α x y X Y`
   (`-3α I ≤ diag(X, -Y) ≤ 3 [αI, -αI; -αI, αI]`, Loewner order on `2n × 2n`). No hypotheses beyond those.
2. `IshiiMatrixRelation.quadraticForm_left_le_right`: `IshiiMatrixRelation α x y X Y → ∀ z, z·(Xz) ≤ z·(Yz)`.
3. **CIL sec. 2** `ViscositySubsolution.of_smoothTestFunctionSubsolution` (and `…Supersolution…`): if `F` is
   continuous in `X` and `F x r p X = F x r p (symHessian X)`, then the smooth test-function form (usc on `C`; for every
   `x ∈ C` and globally C² `φ` with `u - φ ≤ u x - φ x` near `x` in `C`,
   `F x (u x) (∇φ x) (bilinearMapHessian (fderiv ℝ (fderiv ℝ φ) x)) ≤ 0`) implies `ViscositySubsolution C F u`.
4. `ViscositySubsolution.closedSuperjet_le_of_operatorContinuous` (and `ViscositySupersolution.closedSubjet_nonneg_…`):
   for `F` jointly continuous, the inequality extends to `ClosedSuperjet` (`ClosedSubjet`).
5. Used in `Touch.lean` (second-order touching): `hasSecondOrderExpansionWithin_of_contDiff_two_isOpen` (a C² `φ` has
   the second-order expansion with jet `(∇φ(x₀), D²φ(x₀))`), `superjet_of_touchesAbove_hasSecondOrderExpansionWithin`,
   `quadraticModel_superjet_hessian_le_of_gradient_eq_of_isHermitian_sub` (a superjet of a quadratic polynomial at a
   point, with the polynomial's gradient there and Hermitian difference, has Hessian ≥ the polynomial's, Loewner
   order), `contDiff_two_bilinearMapHessian_isHermitian`, `fderiv_fderiv_quadraticModel_center`.
