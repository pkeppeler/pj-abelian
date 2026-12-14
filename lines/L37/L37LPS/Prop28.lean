import L37LPS.Prop28Aux

/-!
# C1(c): LPS GAFA Prop. 2.8, proved

LPS GAFA (arXiv 1208.4839v2) **Prop. 2.8**: "If U ⊂ ℝ² is open, u ∈ C^{1,1}(U), and for Lebesgue almost every
x ∈ U, D²u(x) exists and D²u(x) ∈ ∂Γ, then D²u ∈ ∂Γ holds in the viscosity sense."

We prove the two halves separately and for any target set, following LPS's proof (the supersolution half is
the one LPS write out; the subsolution half is the same argument applied to `-u`):
* `prop28_super`: `G` closed and downward closed (in the quadratic-form order on symmetric matrices),
  `D²u ∈ G` a.e. ⇒ `u` is a viscosity supersolution of `D²u ∈ G` (test functions `C²`).
* `prop28_sub`: `H` closed and upward closed, `D²u ∈ H` a.e. ⇒ viscosity subsolution of `D²u ∈ H`.
For Γ₃: `G = closure Gamma3` and `H = (symInterior Gamma3)ᶜ ∩ {symmetric}` (instantiation in `Prop28Gamma.lean`).

Conventions: the plane is ℂ; the Hessian matrix of `f` at `x` is `hessMat f x i j = D²f(x)(e i, e j)`,
`e = (1, I)`. "`φ` touches `u` from below at `x₀`": `φ x₀ = u x₀` and `φ ≤ u` near `x₀`. "`u ∈ C^{1,1}(U)`":
`u` differentiable on `U` and `fderiv u` Lipschitz on `U`. "`D²u(x)` exists": `fderiv u` is differentiable at `x`.
-/

namespace L37

open MeasureTheory Measure Filter Topology Metric Set Complex Matrix

noncomputable section

/-- The basis `(1, I)` of ℂ over ℝ. -/
def e2 : Fin 2 → ℂ := ![1, I]

/-- The point of ℂ with coordinates `v`. -/
def vecC (v : Fin 2 → ℝ) : ℂ := ⟨v 0, v 1⟩

/-- Matrix of a real bilinear form on ℂ in the basis `(1, I)`. -/
def bilinMat (B : ℂ →L[ℝ] ℂ →L[ℝ] ℝ) : Matrix (Fin 2) (Fin 2) ℝ := Matrix.of fun i j => B (e2 i) (e2 j)

/-- **Hessian matrix** of `f : ℂ → ℝ` at `x` (basis `(1, I)`). -/
def hessMat (f : ℂ → ℝ) (x : ℂ) : Matrix (Fin 2) (Fin 2) ℝ := bilinMat (fderiv ℝ (fderiv ℝ f) x)

/-- Quadratic-form order: `B ≤ A` iff `vᵀBv ≤ vᵀAv` for all `v` (the semidefinite order on symmetric
matrices). -/
def QLe (B A : Matrix (Fin 2) (Fin 2) ℝ) : Prop := ∀ v : Fin 2 → ℝ, v ⬝ᵥ (B *ᵥ v) ≤ v ⬝ᵥ (A *ᵥ v)

/-- Downward closed among symmetric matrices. -/
def DownClosed (G : Set (Matrix (Fin 2) (Fin 2) ℝ)) : Prop :=
  ∀ A ∈ G, ∀ B : Matrix (Fin 2) (Fin 2) ℝ, B.IsSymm → QLe B A → B ∈ G

/-- Upward closed among symmetric matrices. -/
def UpClosed (H : Set (Matrix (Fin 2) (Fin 2) ℝ)) : Prop :=
  ∀ A ∈ H, ∀ B : Matrix (Fin 2) (Fin 2) ℝ, B.IsSymm → QLe A B → B ∈ H

/-- Viscosity supersolution of `D²u ∈ G` in `U` (test functions `C²`, touching from below). -/
def ViscSuper (G : Set (Matrix (Fin 2) (Fin 2) ℝ)) (U : Set ℂ) (u : ℂ → ℝ) : Prop :=
  ∀ x₀ ∈ U, ∀ φ : ℂ → ℝ, ContDiff ℝ 2 φ → φ x₀ = u x₀ → (∀ᶠ x in 𝓝 x₀, φ x ≤ u x) →
    hessMat φ x₀ ∈ G

/-- Viscosity subsolution of `D²u ∈ H` in `U` (test functions `C²`, touching from above). -/
def ViscSub (H : Set (Matrix (Fin 2) (Fin 2) ℝ)) (U : Set ℂ) (u : ℂ → ℝ) : Prop :=
  ∀ x₀ ∈ U, ∀ ψ : ℂ → ℝ, ContDiff ℝ 2 ψ → ψ x₀ = u x₀ → (∀ᶠ x in 𝓝 x₀, u x ≤ ψ x) →
    hessMat ψ x₀ ∈ H

theorem vecC_eq (v : Fin 2 → ℝ) : vecC v = (v 0 : ℝ) • (1 : ℂ) + (v 1 : ℝ) • I := by
  apply Complex.ext <;> simp [vecC]

theorem bilinMat_quad (B : ℂ →L[ℝ] ℂ →L[ℝ] ℝ) (v : Fin 2 → ℝ) :
    v ⬝ᵥ (bilinMat B *ᵥ v) = B (vecC v) (vecC v) := by
  rw [vecC_eq]
  simp only [map_add, map_smul, add_apply, smul_apply, smul_eq_mul, dotProduct, Matrix.mulVec,
    bilinMat, Matrix.of_apply, Fin.sum_univ_two, e2, Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

/-- `Lq z = ⟨z, ·⟩`: `Lq z h = z.re h.re + z.im h.im`. -/
def Lq : ℂ →L[ℝ] ℂ →L[ℝ] ℝ := reCLM.smulRight reCLM + imCLM.smulRight imCLM

@[simp] theorem Lq_apply (z h : ℂ) : Lq z h = z.re * h.re + z.im * h.im := by
  simp [Lq]

theorem abs_Lq_le (z h : ℂ) : |Lq z h| ≤ ‖z‖ * ‖h‖ := by
  rw [Lq_apply]
  have : z.re * h.re + z.im * h.im = ((starRingEnd ℂ) z * h).re := by simp
  rw [this]
  calc |((starRingEnd ℂ) z * h).re| ≤ ‖(starRingEnd ℂ) z * h‖ := Complex.abs_re_le_norm _
    _ = ‖z‖ * ‖h‖ := by rw [norm_mul, Complex.norm_conj]

theorem Lq_self (z : ℂ) : Lq z z = ‖z‖ ^ 2 := by
  rw [Lq_apply, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]

end

end L37
