import L35Convergence.StepA.Grid
import ViscositySolns.TestFunctions.Smooth

/-!
# L35 definitions: Gamma_3, viscosity sub/supersolutions, the rescaled potentials

Source: `lines/L9/PROOF.md` sec. 2 and `lines/L9/NOTES.md` secs. 2.1, 2.2, 2.6.

* Lattice: `ℤ²` written curried, `w : ℤ → ℤ → ℤ`, with L8's Laplacian
  `lap w x y = w(x+1,y) + w(x-1,y) + w(x,y+1) + w(x,y-1) - 4 w(x,y)` (`SandpileL8.Grid.lap`).
* Continuum: `P2 := ViscositySolns.Point 2 = (Fin 2 → ℝ)`; coordinate `0` is `xi` (column / width
  direction), coordinate `1` is `eta` (row direction, `eta = 0` is the top row of the grid).
* Matrices: `Mat2 := Matrix (Fin 2) (Fin 2) ℝ` with the entrywise (product) topology. Not assumed
  symmetric; `qf A y = y·Ay/2` only sees the symmetric part.
-/

namespace L35

open SandpileL8.Grid Filter Topology

/-- The continuum plane, `ℝ²` as `Fin 2 → ℝ` (the viscosity library's `Point 2`). -/
abbrev P2 : Type := ViscositySolns.Point 2

/-- Real 2×2 matrices (the viscosity library's `Hessian 2`). -/
abbrev Mat2 : Type := Matrix (Fin 2) (Fin 2) ℝ

/-- The quadratic form `q_A(y) = y·Ay/2`. -/
noncomputable def qf (A : Mat2) (y : Fin 2 → ℝ) : ℝ := (1 / 2 : ℝ) * dotProduct (A.mulVec y) y

/-- The lattice point `(a, b) ∈ ℤ²` as a vector of `ℝ²`. -/
noncomputable def zv (a b : ℤ) : Fin 2 → ℝ := ![(a : ℝ), (b : ℝ)]

/-- `|(a, b)|²`. -/
def nsq (a b : ℤ) : ℝ := (a : ℝ) ^ 2 + (b : ℝ) ^ 2

/-- `w : ℤ² → ℤ` is a witness for `A` (PROOF.md sec. 2, NOTES 2.1): `Lap w ≤ 3` on all of `ℤ²` and
`w(y) ≥ y·Ay/2 - o(|y|²)`, i.e. `liminf_{|y| → ∞} (w(y) - q_A(y)) / |y|² ≥ 0`, written as: for every
`ε > 0`, `w(y) ≥ q_A(y) - ε |y|²` for all but finitely many `y ∈ ℤ²`. -/
def IsWitness (A : Mat2) (w : ℤ → ℤ → ℤ) : Prop :=
  (∀ a b : ℤ, lap w a b ≤ 3) ∧
    ∀ ε : ℝ, 0 < ε →
      ∀ᶠ p : ℤ × ℤ in cofinite, qf A (zv p.1 p.2) - ε * nsq p.1 p.2 ≤ (w p.1 p.2 : ℝ)

/-- `Gamma_3 = {A : some w : ℤ² → ℤ with Lap w ≤ 3 and w(y) ≥ y·Ay/2 - o(|y|²)}`. -/
def Gamma3 : Set Mat2 := {A | ∃ w, IsWitness A w}

/-- The Hessian of `φ` at `x`: the matrix `(D²φ(x)(e_i, e_j))_{ij}` read off from Mathlib's second
Fréchet derivative (the viscosity library's `bilinearMapHessian`). -/
noncomputable def hess (φ : P2 → ℝ) (x : P2) : Mat2 :=
  ViscositySolns.bilinearMapHessian (fderiv ℝ (fderiv ℝ φ) x)

/-- Viscosity **supersolution** of `D²u ∈ ∂Γ₃` in the open set `Ω` (PROOF.md sec. 2, NOTES 2.1):
`u` is lower semicontinuous on `cl Ω`, and whenever a `C²` function `φ` touches `u` from below at
`x₀ ∈ Ω` (`u - φ` has a local minimum at `x₀`), `D²φ(x₀) ∈ cl Γ₃`. -/
def IsViscSuper (Ω : Set P2) (u : P2 → ℝ) : Prop :=
  LowerSemicontinuousOn u (closure Ω) ∧
    ∀ x₀ ∈ Ω, ∀ φ : P2 → ℝ, ContDiff ℝ 2 φ → IsLocalMin (fun z => u z - φ z) x₀ →
      hess φ x₀ ∈ closure Gamma3

/-- Viscosity **subsolution** of `D²u ∈ ∂Γ₃` in the open set `Ω`: `u` is upper semicontinuous on
`cl Ω`, and whenever a `C²` function `φ` touches `u` from above at `x₀ ∈ Ω` (`u - φ` has a local
maximum at `x₀`), `D²φ(x₀) ∉ int Γ₃`. -/
def IsViscSub (Ω : Set P2) (u : P2 → ℝ) : Prop :=
  UpperSemicontinuousOn u (closure Ω) ∧
    ∀ x₀ ∈ Ω, ∀ φ : P2 → ℝ, ContDiff ℝ 2 φ → IsLocalMax (fun z => u z - φ z) x₀ →
      hess φ x₀ ∉ interior Gamma3

/-- A (viscosity) **solution** of `D²u ∈ ∂Γ₃` in `Ω`: continuous on `cl Ω`, both sub and super. -/
def IsViscSol (Ω : Set P2) (u : P2 → ℝ) : Prop :=
  ContinuousOn u (closure Ω) ∧ IsViscSuper Ω u ∧ IsViscSub Ω u

/-- The rectangle `Ω_ρ = (0,1) × (0,ρ)`. -/
def rect (ρ : ℝ) : Set P2 := {z | 0 < z 0 ∧ z 0 < 1 ∧ 0 < z 1 ∧ z 1 < ρ}

/-- `H_n = ⌈ρ n⌉ - 1`, the grid height at scale `n` (PROOF.md sec. 2). -/
noncomputable def Hn (ρ : ℝ) (n : ℕ) : ℤ := ⌈ρ * n⌉ - 1

/-- The rescaled potentials `u_n(ζ) = n⁻² U*(round(n ζ))` on the `W × H_n` grid, `W = n - 1`
(PROOF.md sec. 2; `Ustar` is L8's least admissible potential, `round` rounds half up). -/
noncomputable def un (ρ : ℝ) (n : ℕ) (z : P2) : ℝ :=
  (Ustar ((n : ℤ) - 1) (Hn ρ n) (round ((n : ℝ) * z 0)) (round ((n : ℝ) * z 1)) : ℝ) / (n : ℝ) ^ 2

end L35
