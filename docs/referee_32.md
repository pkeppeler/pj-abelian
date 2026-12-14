# Referee R32: statement faithfulness and non-vacuity of the Lean analytic core (L35, L36, L37)

Objects: L35 at **b872f84** (`claude/line-L35-convergence`), L37 at **ec004fc** (`claude/line-L37-lps`), L36 at
**eecdcbf** (`claude/line-L36-identification`), all read from detached worktrees. Hand side: lines/L9/PROOF.md secs.
0-3, lines/L9/NOTES.md secs. 2.1-2.7. Library: willmfeldman/viscosity-solution-theory @ e34fe7e (fetched by lake at the
manifest pin). Classes: A = false statement / vacuous definition / gap with no evident fix; B = real mismatch with a
fix; C = presentation or minor.

Status of this file: **complete** (Part 1 L35, Part 2 L37, Part 3 L36). Lean checks: `analysis/referee_32/` (sec. 1.5, 2.6).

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

## Part 2. L37 at ec004fc

### Verdict

| item | verdict | class |
|---|---|---|
| `AnnalsThm12` vs Annals v4 Thm 1.2 (text re-read from arXiv 1309.3267v4, pp. 1-4) | **FAITHFUL**, clause by clause | |
| `AnnalsThm12` vs Trellis `BandOdometerTheorem` @ 45094b2 | **implied by it**, clause by clause, *given* that every L37 band circle is a Trellis `BandCircle` with the same centre and radius | B2 (that identification is unproved) |
| `bandPacking` vs Annals sec. 1.1 | **FAITHFUL** (verbatim structure; `IsSoddy` admits exactly the two Soddy circles, sec. 2.3) | |
| `AC`, `mC`, `mC_circle` | **FAITHFUL** to Annals (1.3) and PROOF.md's m(C) = A_C + I convention | |
| `Gamma3` (symmetric-only), `symInterior` | **FAITHFUL**; equal to L35's Γ₃ / interior at symmetric points, now **proved in Lean** (sec. 2.6) | B3 (cross-line, closed here) |
| `C1a1`, `C1a2` | **FAITHFUL** to PROOF.md C1(a)(a1), (a2); (a2) **non-vacuous**: `0 ∈ symInterior Gamma3` proved here | B4 (closed here) |
| satisfiability of `AnnalsThm12` | not accidentally false or stronger (modulo B2); independent hand check on the base circles | |

No class A finding in Part 2.

### 2.1 `AnnalsThm12` against Annals v4 Thm 1.2

Annals v4, p. 1-3: (1.2) "g(x) = ½xᵗAx + o(|x|²) and Δg(x) ≤ 1 for all x ∈ ℤ²" defines an integer superharmonic
representative for A; (1.3) A_C = ½[[r + x₁, x₂], [x₂, r − x₁]] for the circle with centre (x₁, x₂), radius r > 0;
(1.4) L_C = {v ∈ ℤ² | A_C v ∈ ℤ²}; Thm 1.2: "For each circle C ∈ B, there exists an integer superharmonic
representative g_C for A_C which satisfies the periodicity condition g_C(x + v) = g_C(x) + xᵗA_C v + g_C(v) (1.5) for
all v ∈ L_C and x ∈ ℤ². Moreover, g_C is maximal in the sense that g − g_C is bounded whenever g : ℤ² → ℤ satisfies
Δg ≤ 1 and g ≥ g_C." Δ is Σ_{y∼x}(g(y) − g(x)) (p. 1), i.e. `lap4`.

| Thm 1.2 | `AnnalsThm12` (C1a.lean:26) | ok |
|---|---|---|
| for each circle C ∈ B | `∀ c r, circ c r ∈ bandPacking` (circles only, lines excluded, as in (1.3)) | yes |
| g(x) = ½xᵗA_Cx + o(\|x\|²) | `GrowsLike (AC c r) g`: ∀ε>0 ∃R, nsq x ≥ R ⇒ \|g x − q_{A_C}(x)\| ≤ ε nsq x | yes |
| Δg ≤ 1 | `∀ x, lap4 g x ≤ 1` | yes |
| v ∈ L_C | `∃ a : ℤ[i], A_C (v.re, v.im) = (a.re, a.im)` | yes |
| (1.5) | `g(x+v) = g x + (x.re, x.im)·(A_C v) + g v` (in ℝ) | yes |
| maximality | `∀ f, Δf ≤ 1 → g ≤ f → ∃ B : ℝ, ∀ x, \|f x − g x\| ≤ B` | yes |

### 2.2 `AnnalsThm12` against Trellis `BandOdometerTheorem` (45094b2, fetched read-only into a scratch directory)

Trellis: `∀ C : BandCircle, ∃ g, IntegerSuperharmonicRepresentative (CircleMatrix C) g ∧ (∀ v ∈ IntegralityLattice C,
∃ a : ℤ[i], A_C v = a ∧ ∀ x, g (x + v) = g x + x.re a.re + x.im a.im + g v) ∧ ∀ f, (∀ x, g x ≤ f x) →
(∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g`. Definitions read:
* `IntegerSuperharmonicRepresentative A g = A.IsSymm ∧ QuadraticGrowthAtInfinity A g ∧ ∀ x, Δg x ≤ 1`;
  `QuadraticGrowthAtInfinity` is the same ε-R text as L37's `GrowsLike`; `LatticeQuadraticForm A x =
  ½ v·(A v)` with v = (x.re, x.im), the same as L37's `qf`; `FourNeighborLaplacian` is L37's `lap4` verbatim.
* `CircleMatrix C = ½[[ρ + c.re, c.im], [c.im, ρ − c.re]]` with centre c = κc/κ and radius ρ = 1/κ from the
  curvature-centre coordinates (κ, κc) ∈ ℤ × ℤ[i] (`BandCircleEuclideanData`); L37's `AC c r` is the same matrix.
* `IntegralityLattice C = {u | ∀ i, ∃ n : ℤ, (A_C u)_i = n}`, the same as L37's `∃ a, A_C v = (a.re, a.im)`.
* `BoundedDifference f g = ∃ B : ℕ, ∀ x, natAbs (f x − g x) ≤ B`, equivalent to L37's real bound.

So each clause of `AnnalsThm12` at (c, r) follows from the corresponding clause of `BandOdometerTheorem` at any
`C : BandCircle` with centre c and radius r (IsSymm dropped, the a-witness dropped because a = A_C v is forced).
`AnnalsThm12` is **no stronger** than Trellis's theorem **provided** every circle of L37's `bandPacking` is a Trellis
`BandCircle`.

**B2 (identification of the circle sets).** That proviso is L37's own referee item R1 and has no proof, in Lean or on
paper, in L37. Trellis's `BandCircle` is {(κ, κc) : κ > 0, occurring in some `SemiProperQuadruple`}, generated from
the base quadruples ((1, 1 + 2z), (1, 1 + 2z + 2i), (0, 1), (0, −1)), z ∈ ℤ[i] (the unit circles at (2k+1, 2m) and
(2k+1, 2m+2) between the lines Re = 2k, 2k+2, with k = Re z), by cyclic rotation of positions 1-3 and the Descartes
reflection q₁ ↦ 2(q₀ + q₂ + q₃) − q₁ in curvature-centre coordinates. L37's B_k is the Soddy closure of
(Re = 2k, Re = 2k+2, unit circle at 2k+1). The two are the same set of circles (each Trellis base quadruple lies in
L37's B_k, and Descartes reflection in a Descartes quadruple is exactly "add the other Soddy circle of the triple"),
and L8's audit (TRELLIS_CHECK sec. 1.2, EXACT) rests on the same identification. I see no reason to doubt it, but it is
a written-argument gap in the trust chain of a named input. Two fixes, either suffices:
1. (preferred) Restate the named input over Trellis's encoding, by verbatim port of the six Mathlib-only definitions
   (`CircleCoordinates`, `SemiProperQuadruple`, `BandGeneralCircle`, `BandCircle`, `BandCircleEuclideanData`,
   `CircleMatrix`, `IntegralityLattice`). Then `AnnalsThm12` *is* `BandOdometerTheorem`'s text and satisfiability is
   immediate. L10's circles are given in curvature coordinates anyway (e.g. (153, 17, 120)), so Step D can consume that
   encoding directly; the geometric `bandPacking` is then only needed, if at all, through a separately proved lemma.
2. Keep the geometric form and write the identification as a short lemma in STATUS (or prove the direction
   "geometric band circle ⇒ Trellis band circle" in Lean by induction on `InApollonian`, which needs Descartes'
   theorem in curvature-centre form: substantial).

### 2.3 `bandPacking` against Annals sec. 1.1

Annals: "every triple of pairwise tangent general circles has exactly two Soddy general circles tangent to all three.
An Apollonian circle packing is a minimal collection of general circles containing a given triple of pairwise-tangent
general circles that is closed under the addition of Soddy general circles. Let B_k denote the Apollonian circle
packing generated by the vertical lines through (2k, 0) and (2k+2, 0) together with the circle of radius 1 centered at
(2k+1, 0). The band packing is the union B = ⋃ B_k."

* `bandK k` = least set (`inductive InApollonian`) containing `line 1 (2k)` = {Re z = 2k}, `line 1 (2k+2)`,
  `circ (2k+1) 1`, closed under `IsSoddy` of `PairwiseTangent` triples in it; `bandPacking = ⋃ₖ bandK k`. Verbatim.
* Base triple is pairwise tangent with tangency points ∞, 2k, 2k+2 (distinct), so the generation is not empty, and
  `circ (2k+1) 1 ∈ bandPacking` by `base₃`: the hypothesis of `C1a1`/`C1a2` is inhabited.
* Over-inclusion check (the risk L37 names: an extra circle would make `AnnalsThm12` stronger than its source).
  `IsSoddy A B C D` asks D tangent to A, B, C (each pair: distinct point sets, one common point, or parallel lines) and
  the six tangency points distinct. Invert at the tangency point p_AB of the triple: A, B become parallel lines, C a
  circle between them touching both. A general circle D' tangent to all three images is either a circle between the
  lines of the same diameter touching C' (the two Soddy circles) or a line, which must be parallel to the two lines
  (tangent at ∞) and tangent to C', hence equal to one of them, excluded by "distinct point sets". The images of the
  degenerate Apollonius solutions are lines through ∞, i.e. D through p_AB; the same argument at each tangency point
  leaves nothing else. So `IsSoddy` picks out exactly the two Soddy circles; the six-distinct-points clause is
  harmless (a true Soddy circle does not pass through a contact point of the triple). Internal tangency is allowed by
  `Tangent`, as it must be. Representation of a line by (n, d) is not unique, which only duplicates lines; circle
  terms `circ c r` are unique, and the statements quantify over `circ c r`. Correct.

### 2.4 `AC`, `mC`, `Gamma3`, `symInterior` (Basic.lean, Packing.lean)

* `AC c r = ½[[r + c.re, c.im], [c.im, r − c.re]]`: (1.3) with (x₁, x₂) = (c.re, c.im). `mC = AC + 1`;
  `mC_circle` reads back centre (m₁₁ − m₂₂, 2m₁₂) and radius m₁₁ + m₂₂ − 2, PROOF.md / paper.md's convention.
  The cutoff shift is right: Annals' cutoff is 1, Γ₃'s is 3, and e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2 has Δe = 2 and
  e = ½|x|² + O(|x|), so A ↦ A + I maps cutoff-1 representatives to cutoff-3 witnesses (`lap4_eShift`, `eShift_real`).
* `Gamma3`: symmetric A with w : ℤ[i] → ℤ, `lap4 w ≤ 3`, `GrowsAtLeast` (ε-R). Same as NOTES 2.1.
* `symInterior S = {A symmetric | ∃ U open ∋ A, ∀ B ∈ U, B symmetric → B ∈ S}`: the interior relative to Sym. Correct,
  and necessary for this symmetric-only Γ₃.

### 2.5 `C1a1`, `C1a2` (C1a.lean)

* `C1a1 : AnnalsThm12 → circ c r ∈ bandPacking → mC c r ∈ Gamma3`. PROOF.md sec. 0: "(a1): every packing-circle
  Hessian m(C) lies in Gamma (Annals Thm 1.2, existence part)". Faithful. Proof uses only existence and growth.
* `C1a2 : AnnalsThm12 → circ c r ∈ bandPacking → mC c r ∉ symInterior Gamma3`. PROOF.md: "(a2) m(C) is not in
  int Gamma". Faithful (interior relative to Sym, which is the right reading for a symmetric-only Γ₃, sec. 1.2).
  Proof: maximality ⇒ no f with Δf ≤ 1 grows like q_{A_C + δI} (`no_strictly_larger`) ⇒ m(C) + δI ∉ Γ₃ ⇒ (a2).
  I checked the argument by hand; the kernel checks it.
* Status consequence the orchestrator should note: (a2) for **every** circle now follows from the single named input
  `AnnalsThm12`, i.e. from Trellis's kernel-checked `BandOdometerTheorem` (modulo B2). PROOF.md sec. 0 still lists
  (a2) for general circles as outside the trust base because the *published* proof of maximality has a gap; with
  Trellis's root theorem as the input, that gap is replaced by Trellis's own (repaired, deviation-annotated) proof.
  This is already L8 `A2.lean`'s position; L37 carries it over. The decision to rely on it is a trust-base decision,
  not a statement issue.

### 2.6 Non-vacuity and cross-line bridge (Lean, `analysis/referee_32/R32Bridge.lean`)

L37 proves no element of `symInterior Gamma3`. Without one, `C1a2` could be trivially true. Proved here against the
real L35 (b872f84) and L37 (ec004fc) sources built together at the shared pin (procedure in the file header), all five
theorems `[propext, Classical.choice, Quot.sound]`:

* `mem_L37Gamma3_iff : A ∈ L37.Gamma3 ↔ A.IsSymm ∧ A ∈ L35.Gamma3` (lap4 ↔ lap via ℤ[i] ≅ ℤ², ε-R ↔ cofinite).
* `mem_symInterior_iff : A ∈ L37.symInterior L37.Gamma3 ↔ A.IsSymm ∧ A ∈ interior L35.Gamma3` (sec. 1.2's argument,
  through the continuous retraction X ↦ (X + Xᵀ)/2).
* `zero_mem_symInterior : 0 ∈ L37.symInterior L37.Gamma3` (B4 closed: (a2) is not vacuous).
* `C1a1_L35`, `C1a2_L35`: L37's (a1), (a2) restated with L35's Γ₃ and full-space interior, the form Step D will
  combine with L35's `IsViscSuper`/`IsViscSub`.

**B3 (closed here).** L35 and L37 define Γ₃ differently (full Mat2 with interior vs symmetric with `symInterior`).
Both are correct, but Step D needs them linked; the bridge above is that link. Recommendation: L36 imports both and
copies `R32Bridge.lean` (or L37 adopts L35's definitions once L35 is merged; then C1a2 is directly about
`interior L35.Gamma3`).

### 2.7 Satisfiability, independent of Trellis, on the base circles

For C = circ (2k+1) 1: A_C = diag(k+1, −k), L_C = ℤ². Take g(x) = (k+1)·x₁(x₁−1)/2 − k·x₂(x₂−1)/2: integer, Δg = 1,
g = ½xᵗA_Cx + O(|x|), and g(x+v) − g(x) − g(v) = (k+1)x₁v₁ − k x₂v₂ = xᵗA_Cv exactly. Maximality: f ≥ g, Δf ≤ 1 gives
h = f − g ≥ 0 with Δh ≤ 0 on ℤ²; a superharmonic function bounded below on ℤ² is constant (recurrence of the 2-d walk),
so f − g is bounded. So `AnnalsThm12` holds on these circles by hand; nothing in its form makes it false.

## Part 3. L36 at eecdcbf

### Verdict

| item | verdict | class |
|---|---|---|
| 12 ported L8 files | statement text **identical** to lines/L8 (diff below) | |
| A1 `antitoneOn_of_dini`, `antitoneOn_of_frequently_dini`, `sub_le_of_dini` | **FAITHFUL** to NOTES 4.3's 1-D fact (the `∃ᶠ` version is a stronger, still true, theorem) | |
| A2 `lemmaR_pg`, `segment_bound`, `hloc_of_pieces` | **FAITHFUL** to NOTES 4.3 Lemma R, parallelogram form | C5, C6 |
| A3 `ae_countable_line(_restrict)` | **FAITHFUL** to PROOF.md 4.1 step 1 / C3; composes with `lemmaR_pg`'s `hlineE`/`hlineF` | |
| A5 `lemmaB1`, `lemmaB1_continuousOn` | **FAITHFUL WITH FIX**: hypothesis shape differs from NOTES 4.12 by a short lemma | C7 |

No class A or B finding in Part 3. Not rebuilt here (L36 CI); I checked statements only.

### 3.1 The 12 ported files

`diff` of lines/L8/SandpileL8/X.lean (import paths rewritten `SandpileL8.` → `L36StepD.L8.`) against
lines/L36/L36StepD/L8/X.lean, X ∈ {Algebra, Seam, Tree, SeamCurve, Contact, ContactY, Lambda, Construction, Hexagon,
Hexagon2, Wall, Pieces} (these 12 files are identical in lines/L8 at eecdcbf and on the integration branch):
* SeamCurve, Contact, ContactY, Lambda, Wall: identical.
* Pieces: identical (the only diff lines were my sed renaming its `namespace SandpileL8.Pieces`; L36 keeps the
  namespace).
* Algebra l. 194 (`div_add_div_same` → `← add_div`), Seam (three trailing `ring` removed; one added
  `have h' : tau + 1 ≠ 0` in `GW_mul`), Tree (one `ring`), Construction (two `ring`), Hexagon l. 43, 108 and Hexagon2
  l. 46 (`linear_combination` coefficients): all inside tactic proofs.
Every statement and definition text is identical. Matches L36 STATUS's claim.

### 3.2 A1 (OneDim.lean) against NOTES 4.3

NOTES: f continuous on [a, b], D⁺f(t) ≤ 0 for t outside a countable E ⇒ f nonincreasing. `antitoneOn_of_dini`:
`ContinuousOn f (Icc a b)`, `E.Countable`, and for t ∈ [a, b) \ E, ∀ ε > 0, ∀ᶠ s in 𝓝[>] t, f s − f t ≤ ε(s − t)
(that is D⁺f(t) ≤ 0) ⇒ `AntitoneOn f (Icc a b)`. Faithful. The `∃ᶠ` version assumes only that the lower right Dini
derivative is ≤ 0; that is a known true strengthening and the NOTES proof gives it verbatim (at t*, F(s) > F(t*) for
every s > t*). `sub_le_of_dini` is the Lipschitz form used in Lemma R.

### 3.3 A2 Lemma R (LemmaR.lean) against NOTES 4.3

| NOTES | `lemmaR_pg` | ok |
|---|---|---|
| u ∈ C¹(Ω) | `ContinuousOn G (Pgram p e f r)`, G = Du | yes (only continuity of Du on P is used) |
| (i) \|Du(x) − Du(y)\| ≤ C_K\|x − y\| on segments in one D_j ∩ K | `hlocE`, `hlocF`: forward difference quotients along e, f at points of P off N are ≤ C; `hloc_of_pieces` derives them (constant C‖v‖) from (i) at any x in an open piece D with K a neighbourhood of x | yes |
| (ii) a.e. line in direction eᵢ meets N' ∩ K countably | `hlineE`/`hlineF`: for a.e. parameter b ∈ [−r, r], {a ∈ [−r, r] : pg a b ∈ N} countable (and symmetrically) | yes |
| Du Lipschitz on compact parallelograms, constant κ C_P | `‖G(pg a b) − G(pg a' b')‖ ≤ C(\|a − a'\| + \|b − b'\|)` | yes, in parameter form |

* **C5.** `hlocE` is required at every x ∈ P \ N including boundary points of P, and evaluates G at x + s e just
  outside P. In the application P ⊂ Ω is compact and x ∉ N' lies in an open piece, so `hloc_of_pieces` supplies it;
  nothing is lost. Worth one sentence in STATUS.
* **C6.** The step from parameter form to "constant κ C_P" (κ = norm of the coordinate map of (e, f)) is stated in
  the docstring but not as a theorem. Add the corollary when Step D uses it.
* Hypotheses are satisfiable (G constant, N = ∅), and the conclusion is not vacuous.

### 3.4 A3 (Eilenberg.lean) against PROOF.md 4.1 step 1 and C3

`ae_countable_line`: N ⊆ ⋃ₙ γₙ([0, 1]) with γₙ Lipschitz on [0, 1] (P5: countably many rectifiable curves, Lipschitz
parametrised), lines a ↦ line a b injective, labelled by a Lipschitz `coord` with coord(line a b) = b ⇒ for a.e. b,
{a | line a b ∈ N} is countable. Proof from TauCeti's `LipschitzOnWith.ae_hausdorffMeasure_inter_preimage_lt_top` at
t = 0 (μH⁰ = counting measure) with target ℝ: for A = γₙ([0, 1]), μH¹(A) < ∞ ⇒ for a.e. b, A ∩ coord⁻¹{b} is finite,
which is C3's "finitely many points on a.e. line". Faithful; the non-sharp constant is irrelevant, as L36 says.
Composition with A2: take `line a b = pg p e f a b` (injective in a since e ≠ 0) and `coord` the f-coordinate of the
basis (e, f) (Lipschitz in finite dimension); `ae_countable_line_restrict` with I = [−r, r] has exactly the shape of
`hlineE`, and the swapped parametrisation gives `hlineF`.

### 3.5 A5 Lemma B1 (LemmaB1.lean) against NOTES 4.12

NOTES: u* ∈ C¹(Q ∩ Ω), |Du*| ≤ G ⇒ G-Lipschitz on the convex Q ∩ Ω, extends continuously to Q; if u* → 0 at a dense
set of boundary points, the extension is 0 on Q ∩ ∂Ω. Lean: `lipschitzOnWith_of_deriv_bound` (Mathlib's convex mean
value inequality) is the first sentence. `lemmaB1`: u G-Lipschitz on S ∪ D, u = 0 on D, B ⊆ closure D, u = 0 on B ⇒
u G-Lipschitz on S ∪ B.

**C7.** NOTES' hypothesis is "Lipschitz on S and u → 0 at the points of D"; Lean's is "Lipschitz on S ∪ D with u = 0
on D". The step between (if u is G-Lipschitz on S, d ∈ closure S and u(s) → 0 as s → d in S, then setting u(d) = 0
keeps u G-Lipschitz on S ∪ {d}) is a three-line lemma that Step D must supply when it applies B1 with D = the wall
touches; or state `lemmaB1` with that hypothesis. Not a mismatch in substance.

## Summary for the orchestrator

* No class A finding.
* Closed by this report, with Lean: B1 (L35 negative witnesses: `0 ∈ int Γ₃`, `0` not a subsolution, `(3/2)|z|²` not a
  supersolution, `IsViscSol` inhabited), B3 (L35 ↔ L37 Γ₃ and interior bridge), B4 (`0 ∈ symInterior Gamma3`, so
  L37's (a2) is not vacuous).
* Open: B2 (identify L37's geometric band packing with Trellis's `BandCircle`, or restate `AnnalsThm12` over Trellis's
  encoding; preferred).
* Minor: C1 (`IsOpen Ω` not in the viscosity definitions), C2 (what T1's final statement must contain), C3 (metric on
  `Mat2` for the planned operator G), C4 (`lean-l35.yml` calls a patch script L35 has not committed), C5-C6 (Lemma R
  presentation), C7 (Lemma B1 hypothesis shape).
