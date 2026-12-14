# Referee R32: statement faithfulness and non-vacuity of the Lean analytic core (L35, L36, L37)

Objects: L35 at **b872f84** (`claude/line-L35-convergence`), L37 at **ec004fc** (`claude/line-L37-lps`), L36 at
**eecdcbf** (`claude/line-L36-identification`), all read from detached worktrees. Hand side: lines/L9/PROOF.md secs.
0-3, lines/L9/NOTES.md secs. 2.1-2.7. Library: willmfeldman/viscosity-solution-theory @ e34fe7e (fetched by lake at the
manifest pin). Classes: A = false statement / vacuous definition / gap with no evident fix; B = real mismatch with a
fix; C = presentation or minor.

Status of this file: **Part 1 (L35) complete.** Parts 2 (L37) and 3 (L36) follow below when done.

## Part 1. L35 at b872f84

### Verdict

| item | verdict | class |
|---|---|---|
| `Gamma3`, `IsWitness` (growth, `lap`, cutoff 3, quadratic form) | **FAITHFUL** | |
| `Gamma3` on all of `Mat2` instead of symmetric matrices | **FAITHFUL** (interior and closure agree with NOTES on symmetric points, sec. 1.2) | |
| `hess` | **FAITHFUL**; symmetric for C² (library lemma, used in Touch.lean) | |
| `IsViscSuper`, `IsViscSub`, `IsViscSol` | **FAITHFUL** to NOTES 2.1 and to CIL sec. 2 for open Ω | C1 (no `IsOpen Ω` in the definition) |
| `rect`, `Hn`, `un` | **FAITHFUL** to PROOF.md sec. 2 / NOTES 2.0 | |
| non-vacuity, positive side | present in L35 (super, sub, zero-boundary barrier pair) | |
| non-vacuity, negative side | **was missing** (B1); now proved here in Lean: `0 ∈ int Γ₃`, `0` not a subsolution, `(3/2)\|z\|²` not a supersolution, plus a solution witness | B1 |
| viscosity library statements L35 will use | **match** CIL Thm 3.2 (with α = 1/a) and CIL sec. 2 | C2, C3 (forward notes) |
| one-token `smulRightL` patch | **cannot change any statement** | |
| Step A port | statement text **identical** to lines/L8 (diff below) | |

No class A finding in Part 1.

### 1.1 Build

Reproduced here: L35 @ b872f84 with the manifest pins and the one-line `smulRightL` patch applied to the fetched
`viscosity_solns`, `lake exe cache get && lake build`: "Build completed successfully (18647 jobs)". Then
`lake env lean analysis/referee_32/R32NegWitness.lean` (sec. 1.5): no errors, every theorem
`[propext, Classical.choice, Quot.sound]`.

Side note (C4): `.github/workflows/lean-l35.yml` (integration branch, dc4fa86) runs `bash ci/patch_vst.sh` in
lines/L35, but b872f84 has no `lines/L35/ci/` directory. Until L35 commits that script the CI job fails at the patch
step, independently of the Lean.

### 1.2 `Gamma3` and `IsWitness` (Defs.lean:39-47) against NOTES 2.1 / PROOF.md sec. 2

NOTES: Γ₃ = {A symmetric 2x2 : some w: ℤ² → ℤ with Lap w ≤ 3 on ℤ² and liminf_{|y|→∞} (w(y) - q_A(y))/|y|² ≥ 0},
q_A(y) = y·Ay/2.

* `lap` is L8's `SandpileL8.Grid.lap` (Grid.lean:34): `U(x+1,y) + U(x-1,y) + U(x,y+1) + U(x,y-1) - 4U(x,y)`, the
  four-neighbour Laplacian with the right sign (Lap of q_A is tr A, `lap_qf`). Bound `≤ 3` on all of ℤ² (every
  `a b`). Correct.
* Growth: `∀ ε > 0, ∀ᶠ p in cofinite, q_A(p) - ε|p|² ≤ w(p)`. On ℤ², "all but finitely many" is "|p| ≥ R(ε)", so this
  is liminf ≥ 0 verbatim. `w` is integer valued (`ℤ → ℤ → ℤ`). Correct.
* Quadratic form: `qf A y = ½ (A y)·y` (Defs.lean:30), q_A(y) = y·Ay/2 as in NOTES. Same ½ convention as the library's
  `quadraticModel` (r + p·(x-x₀) + ½ X(x-x₀)·(x-x₀)) and so as CIL (2.2). Correct.
* All of `Mat2` instead of symmetric A. `qf A = qf (sym A)`, sym A = (A + Aᵀ)/2, so `Gamma3 = sym⁻¹(Gamma3 ∩ Sym)`.
  sym is a continuous linear retraction of Mat2 onto Sym, so for symmetric A:
  - A ∈ cl_Mat2 Γ₃ ⇔ A ∈ cl_Sym(Γ₃ ∩ Sym), and
  - A ∈ int_Mat2 Γ₃ ⇔ A ∈ int_Sym(Γ₃ ∩ Sym). (⇒: intersect the open set with Sym. ⇐: if U is Sym-open around A
    inside Γ₃, then sym⁻¹(U) is Mat2-open around A and inside Γ₃.)
  Since `hess φ x₀` is symmetric for C² φ, `IsViscSuper`/`IsViscSub` read exactly as NOTES' symmetric-matrix
  definitions. This is the right way to avoid the trap L37 flagged: a symmetric-only Γ₃ has empty Mat2-interior, and
  "∉ int" would be vacuous. L35's Γ₃ does have nonempty interior (sec. 1.5, `zero_mem_interior_Gamma3`).
* Cross-line consequence (for Part 2): L37's `Gamma3` is symmetric-only and uses `symInterior`. By the two equivalences
  above, for symmetric A: `A ∈ L35.Gamma3 ↔ A ∈ L37.Gamma3` (after ℤ→ℤ→ℤ ≅ GaussianInt → ℤ and cofinite ↔ ε-R), and
  `A ∈ interior L35.Gamma3 ↔ A ∈ L37.symInterior L37.Gamma3`. Step D will need this as a Lean bridge lemma (see Part 2).

### 1.3 `hess` (Defs.lean:52)

`hess φ x = bilinearMapHessian (fderiv ℝ (fderiv ℝ φ) x)`, i.e. entries `D²φ(x)(eᵢ, eⱼ)` (library Smooth.lean:122).
For C² φ it is symmetric: Touch.lean uses the library's `contDiff_two_bilinearMapHessian_isHermitian`. Index order
is then immaterial. `hess_qf`: `hess (qf A) = A` for symmetric A, so the convention "D²(½ y·Ay) = A" holds. Correct.

### 1.4 `IsViscSuper`, `IsViscSub`, `IsViscSol` (Defs.lean:58-77)

| point | NOTES 2.1 / CIL sec. 2 | Lean | ok |
|---|---|---|---|
| super: touching from below | u - φ local min at x₀ ∈ Ω ⇒ D²φ(x₀) ∈ cl Γ₃ | `IsLocalMin (u - φ) x₀ → hess φ x₀ ∈ closure Gamma3` | yes |
| sub: touching from above | u - φ local max ⇒ D²φ(x₀) ∉ int Γ₃ | `IsLocalMax (u - φ) x₀ → hess φ x₀ ∉ interior Gamma3` | yes |
| closure vs interior | super: cl, sub: int | same | yes |
| test functions | C² (CIL: C² near x₀) | global `ContDiff ℝ 2` | yes, standard equivalence by cutoff; it is also the library's `SmoothTestFunction*` class |
| semicontinuity | super lsc, sub usc; comparison needs it on cl Ω | `LowerSemicontinuousOn u (closure Ω)` / `Upper...` | yes |
| solution | continuous, both | `ContinuousOn u (closure Ω) ∧ super ∧ sub` | yes |
| boundary condition | u = 0 on ∂Ω is part of T1, not of the definition | not in the definition | yes (T1 must add it, sec. 1.7) |

Sign and ellipticity check: Γ₃ is downward closed (G1). Touching from above makes D²φ ≥ D²u, so the subsolution
condition must say "D²φ is large", i.e. not in int Γ₃; touching from below makes D²φ ≤ D²u, so the supersolution
condition says "small", i.e. in cl Γ₃. That is what both texts say. In the library's convention (sub: F ≤ 0 on
superjets, super: F ≥ 0 on subjets, `DegenerateElliptic`: Y ≤ X ⇒ F X ≤ F Y, as in CIL (0.1)), L35's planned
operator `G(X) = infDist X (int Γ₃)ᶜ - infDist X (cl Γ₃)` gives exactly these: G ≤ 0 ⇔ X ∉ int Γ₃, G ≥ 0 ⇔
X ∈ cl Γ₃, and G is degenerate elliptic because Γ₃, cl Γ₃ and int Γ₃ are downward closed and translation commutes
with the order. G depends on X only through sym X (Γ₃ is invariant under adding antisymmetric matrices, so
infDist X S = infDist (sym X) S for any norm on Mat2), as `HessianSymmetricInvariant` requires; G is continuous.
(C3: Mathlib gives `Matrix` no global metric instance; L35 has to pick one with a local instance. Any norm works.)

**C1.** `IsViscSuper Ω u` / `IsViscSub Ω u` do not require Ω open. For open Ω, "local min in the plane at x₀ ∈ Ω" is
the same as "local min within Ω" (library `TouchesBelowOn Ω`), and the library iffs need `IsOpen C` anyway. Every use
is with `rect ρ`, which is open (`isOpen_rect`). Fix: either add `IsOpen Ω` to T1's hypotheses (it is there through
`rect`) or note in the docstring that the definition is intended for open Ω only. No Lean change needed.

### 1.5 Non-vacuity

Positive side, present in L35 (NonVacuity.lean): `q_{diag(2,1)}` super, `(3/4)|z|²` sub, `0` super, the barrier
max(2ξ(ξ-1), 2η(η-ρ)) sub with value 0 on ∂ rect and ≤ 0 inside; `Gamma3_ne_univ`, trace bound.

**B1 (now closed by this report).** The negative side was missing. Without it, the definitions are consistent with
int Γ₃ = ∅, in which case `IsViscSub` holds for every usc function. L35 had `trace_lt_of_mem_interior` (an upper
bound on int Γ₃) but no element of it. Proved here, `analysis/referee_32/R32NegWitness.lean`, building against
L35 @ b872f84:

* `zero_mem_interior_Gamma3 : (0 : Mat2) ∈ interior Gamma3`. Proof: if every entry of X is < 1/4 in absolute value,
  then q_X ≤ q_{diag(2,1)} (the cross term is handled by (1/2 - s)(y₀+y₁)² + (1/2 + s)(y₀-y₁)² ≥ 0 with
  s = X₀₁ + X₁₀), so X ∈ Γ₃ by (G1) and `diag21_mem_Gamma3`; that set of X is an entrywise-open neighbourhood of 0.
  So the full-space interior is nonempty.
* `not_isViscSub_zero : Ω.Nonempty → ¬ IsViscSub Ω (fun _ => 0)` (φ = 0 touches from above everywhere, D²φ = 0 ∈ int Γ₃).
* `not_isViscSuper_threeHalves_sq : Ω.Nonempty → ¬ IsViscSuper Ω (qf (3 • 1))`, where qf (3•1) z = (3/2)|z|²
  (φ = u touches from below, D²φ = 3I has trace 6, and cl Γ₃ ⊆ {tr ≤ 3}, a closed set containing Γ₃).
* `isViscSol_qf_diag21 : IsViscSol Ω (qf diag21)` for every Ω: `IsViscSol` is inhabited. (D² = diag(2,1) has trace 3,
  so it is in Γ₃ and not in int Γ₃; touching from above or below gives the comparison of Hessians via
  `qle_hess_of_isLocalMax`.)

Recommendation: L35 copies these four into NonVacuity.lean and AxiomCheck.lean (they need nothing beyond its own
lemmas).

### 1.6 `rect`, `Hn`, `un` (Defs.lean:79-91) against PROOF.md sec. 2 / NOTES 2.0

* Ω = (0,1) × (0,ρ): `rect ρ`, open, `closure_rect` = [0,1] × [0,ρ] for ρ > 0. Correct.
* n = W + 1, H_n = ⌈ρn⌉ - 1: `Ustar ((n : ℤ) - 1) (Hn ρ n)`, `Hn ρ n = ⌈ρ * n⌉ - 1`. L8's `Ustar W H` is the least
  admissible potential on `InGrid W H x y := 1 ≤ x ≤ W ∧ 1 ≤ y ≤ H` (L8 Grid.lean:29). So G_n = {1..n-1} × {1..H_n} =
  ℤ² ∩ nΩ, as NOTES 2.0 says (y < ρn ⇔ y ≤ ⌈ρn⌉ - 1). Correct.
* u_n(ζ) = n⁻² U*(round(nζ)): `Ustar ... (round (n * z 0)) (round (n * z 1)) / n²`. Coordinate 0 = ξ goes with L8's x
  (the width W direction), coordinate 1 = η with L8's y (rows, η = 0 the sink row y = 0). Matches the barrier
  2ξ(ξ-1), 2η(η-ρ) and NOTES 2.7 (row 0 carries the data of the half-strip). Mathlib `round x = ⌊x + 1/2⌋` (half up);
  PROOF.md does not fix ties and nothing depends on them. Values off cl Ω are 0 (sink), irrelevant. Correct.
* n = 0 gives `un = 0` (division by zero); T1 is a limit statement, so harmless.

### 1.7 Viscosity library statements (vst @ e34fe7e) L35 will rely on

* **`Comparator.challenge_ishii_lemma`** (Comparator.lean:79): for `C D` locally compact, u usc on C, v lsc on D,
  `QuadraticPenaltyIshiiLemmaOn C D u v`: for α > 0 and every local max (x, y) on C × D of
  u(x') - v(y') - (α/2)|x' - y'|², there are X, Y with (α(x - y), X) ∈ closed superjet of u at x relative to C,
  (α(x - y), Y) ∈ closed subjet of v at y relative to D (the conclusion uses `-quadraticPenaltyGradientRight = α(x-y)`),
  and `IshiiMatrixRelation α`: -3α I ≤ diag(X, -Y) ≤ 3α [I -I; -I I]. This is CIL Thm 3.2 with u₁ = u, u₂ = -v,
  φ = (α/2)|x - y|², A = D²φ = α[I -I; -I I], ε = 1/α: -(1/ε + |A|) = -3α and A + εA² = 3A (CIL (3.10)). NOTES 2.6 uses
  |z - z'|²/(2a), i.e. α = 1/a. Closed semijets: closure of the graph {(x, u x, J) : x ∈ C, J ∈ J^{2,±}_C u(x)}
  (Closure.lean:28, 82), which is CIL's closed semijet with base points in C. Match.
* **`IshiiMatrixRelation.left_le_right`** (QuadraticModel.lean:394): the relation gives X ≤ Y in Mathlib's Loewner
  order (and X, Y Hermitian). This is the "X ≤ Y" NOTES 2.6 uses (test on (z, z)). Match. To use it with Γ₃'s (G1),
  L35 needs Loewner ≤ ⇒ `QLe` (one line from `PosSemidef`).
* **`viscositySubsolution_iff_smoothTestFunctionSubsolution`** and the super version (Characterization.lean:543,
  559): on open C, for F continuous in X and `HessianSymmetricInvariant`, the semijet definitions (sub: F ≤ 0 on
  superjets relative to C, usc on C) are equivalent to: usc on C, and for every global C² φ with
  `TouchesAboveOn C u φ x` (u - φ ≤ u(x) - φ(x) near x within C), F(x, u x, Dφ, D²φ) ≤ 0, Hessian read by the same
  `bilinearMapHessian (fderiv (fderiv φ))` as L35's `hess`. With G as in sec. 1.4 and C = rect ρ, L35's
  `IsViscSub (rect ρ) u` implies the library's `SmoothTestFunctionSubsolution (rect ρ) G u` (L35 asks usc on the
  closure, the library on C), and conversely with usc on the closure added. Same for super. This is CIL sec. 2. Match.
* What the library does not give: CIL Lemma 3.1 (penalisation), as L35 NOTES already says. The comparison will have to
  prove it (or the library's `challenge_comparison_boundary_compact` could be used instead, but its `Proper` needs F
  nondecreasing in r, which a constant-in-r G is, and a `UniformScalarDecreaseOn` hypothesis that G, being
  independent of r, does not satisfy; NOTES 2.6's ε q perturbation is the right route).
* **C2 (forward).** When T1 is stated, check that its comparison principle takes `UpperSemicontinuousOn` /
  `LowerSemicontinuousOn` on `closure (rect ρ)`, boundary inequality on `closure \ rect`, and that the T1 conclusion
  includes `u = 0` on `closure (rect ρ) \ rect ρ`, `ContinuousOn u (closure (rect ρ))`, uniform convergence on
  `closure (rect ρ)`, and uniqueness among `IsViscSol` with zero boundary values.

### 1.8 The `smulRightL` patch

At Mathlib a7bad5ae, `ContinuousLinearMap.smulRightL` takes explicit `(𝕜 𝕜₂ S E F)`
(Topology/Algebra/Module/Spaces/ContinuousLinearMap.lean:546). The patch turns `smulRightL Real (Point n) Real` into
`smulRightL Real Real Real (Point n) Real` in the body of one definition, `gradientLinearMapCLM`
(JetsAndFTC.lean:90), whose type is fixed by its ascription `Point n →L[ℝ] Point n →L[ℝ] ℝ`. It cannot change any
statement: (i) it is inside a `def` body, not a theorem statement; (ii) grep over the whole package finds
`gradientLinearMapCLM` only at JetsAndFTC.lean:90, 97, 98, 100, i.e. the definition and its `_apply` lemma; (iii) the
`_apply` lemma `gradientLinearMapCLM p = gradientLinearMap p` is kernel-checked after the patch, so the patched body
denotes the intended map. No statement L35 uses mentions it.

### 1.9 Step A port: diff against lines/L8

`diff lines/L8/SandpileL8/X.lean lines/L35/L35Convergence/StepA/X.lean` for X in Burning, Grid, Identity,
LeastAction, Recurrent, Switch (lines/L8 identical at b872f84 and on the integration branch):

* Grid: identical.
* Burning, Recurrent, Switch: `import` lines only.
* Identity: import, and l. 101 inside a proof: `simp only at h2 ⊢` → `(try simp only at h2 ⊢)`.
* LeastAction: import, and l. 152 inside a proof: `Finset.not_mem_empty` → `Finset.notMem_empty`.

Every statement and definition text is identical, names and namespace `SandpileL8.Grid` unchanged. Identical.
