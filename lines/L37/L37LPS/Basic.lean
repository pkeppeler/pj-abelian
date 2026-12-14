import Mathlib

/-!
# L37 basic objects: the lattice Laplacian, quadratic growth, Γ₃, and the symmetric interior

Conventions shared with L35/L36 (proposed; see `lines/L37/STATUS.md`):
* Points of ℤ² are Gaussian integers (Mathlib's `GaussianInt`), with `x.re, x.im` the coordinates.
* 2×2 real matrices are `Matrix (Fin 2) (Fin 2) ℝ`; "symmetric" is `Matrix.IsSymm`.
* `Gamma3` is the paper's Γ₃ (`docs/paper/paper.md`, L9 NOTES 2.1): the symmetric `A` for which some
  `w : ℤ² → ℤ` has `Δw ≤ 3` and `w(x) ≥ xᵀAx/2 − o(|x|²)`, with the `o` in ε–R form. This is the same
  text as `lines/L8/TrellisBridge/TrellisBridge/A2.lean`'s `Gamma3`, restated over our own `lap4`.
* "Interior of Γ₃" is the interior **relative to the symmetric matrices** (`symInterior`). Γ₃ consists
  of symmetric matrices only, so its interior in all 2×2 matrices is empty, and with that reading the
  subsolution condition "D²φ ∉ int Γ₃" would hold for every function (a vacuous definition).
-/

namespace L37

open Matrix

/-- The four-neighbour Laplacian `Δf(x) = Σ_{y ∼ x} (f y − f x)` on ℤ² = ℤ[i]. -/
def lap4 (f : GaussianInt → ℤ) (x : GaussianInt) : ℤ :=
  f (x + 1) + f (x - 1) + f (x + ⟨0, 1⟩) + f (x - ⟨0, 1⟩) - 4 * f x

/-- `|x|²` for a lattice point, as a real number. -/
def nsq (x : GaussianInt) : ℝ := (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2

/-- The quadratic form `q_A(x) = ½ xᵀ A x` at a lattice point. -/
noncomputable def qf (A : Matrix (Fin 2) (Fin 2) ℝ) (x : GaussianInt) : ℝ :=
  (1 / 2 : ℝ) * (![(x.re : ℝ), (x.im : ℝ)] ⬝ᵥ (A *ᵥ ![(x.re : ℝ), (x.im : ℝ)]))

/-- One-sided growth: `w(x) ≥ q_A(x) − o(|x|²)`, in ε–R form. -/
def GrowsAtLeast (A : Matrix (Fin 2) (Fin 2) ℝ) (w : GaussianInt → ℤ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ R : ℝ, ∀ x : GaussianInt, R ≤ nsq x → qf A x - ε * nsq x ≤ (w x : ℝ)

/-- Two-sided growth: `g(x) = q_A(x) + o(|x|²)`, in ε–R form (Annals (1.2)). -/
def GrowsLike (A : Matrix (Fin 2) (Fin 2) ℝ) (g : GaussianInt → ℤ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ R : ℝ, ∀ x : GaussianInt, R ≤ nsq x → |(g x : ℝ) - qf A x| ≤ ε * nsq x

/-- **Γ₃** (paper / L9 NOTES 2.1): symmetric `A` with an integer witness `w`, `Δw ≤ 3`,
`w ≥ q_A − o(|x|²)`. -/
def Gamma3 : Set (Matrix (Fin 2) (Fin 2) ℝ) :=
  {A | A.IsSymm ∧ ∃ w : GaussianInt → ℤ, (∀ x, lap4 w x ≤ 3) ∧ GrowsAtLeast A w}

/-- Interior of a set of matrices **relative to the symmetric matrices**: `A` is a point of it iff `A`
is symmetric and some open `U ∋ A` has every symmetric member of `U` in `S`. -/
def symInterior (S : Set (Matrix (Fin 2) (Fin 2) ℝ)) : Set (Matrix (Fin 2) (Fin 2) ℝ) :=
  {A | A.IsSymm ∧ ∃ U : Set (Matrix (Fin 2) (Fin 2) ℝ), IsOpen U ∧ A ∈ U ∧ ∀ B ∈ U, B.IsSymm → B ∈ S}

theorem qf_add_smul_one (A : Matrix (Fin 2) (Fin 2) ℝ) (δ : ℝ) (x : GaussianInt) :
    qf (A + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x = qf A x + δ / 2 * nsq x := by
  simp only [qf, nsq, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
    Fin.sum_univ_two, dotProduct, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

/-- `e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2`, integer valued with `Δe = 2`; it shifts the cutoff by 2 and the
quadratic part by `I`. -/
def eShift (x : GaussianInt) : ℤ := x.re * (x.re - 1) / 2 + x.im * (x.im - 1) / 2

theorem two_eShift (x : GaussianInt) :
    2 * eShift x = x.re * (x.re - 1) + x.im * (x.im - 1) := by
  have h1 : (2 : ℤ) ∣ x.re * (x.re - 1) := even_iff_two_dvd.mp (Int.even_mul_pred_self x.re)
  have h2 : (2 : ℤ) ∣ x.im * (x.im - 1) := even_iff_two_dvd.mp (Int.even_mul_pred_self x.im)
  simp only [eShift, mul_add, Int.mul_ediv_cancel' h1, Int.mul_ediv_cancel' h2]

theorem lap4_eShift (x : GaussianInt) : lap4 eShift x = 2 := by
  have a := two_eShift (x + 1)
  have b := two_eShift (x - 1)
  have c := two_eShift (x + ⟨0, 1⟩)
  have d := two_eShift (x - ⟨0, 1⟩)
  have e0 := two_eShift x
  simp only [Zsqrtd.re_add, Zsqrtd.im_add, Zsqrtd.re_sub, Zsqrtd.im_sub, Zsqrtd.re_one,
    Zsqrtd.im_one] at a b c d
  have h : 2 * lap4 eShift x = 4 := by
    simp only [lap4]
    linear_combination a + b + c + d - 4 * e0
  omega

theorem eShift_real (x : GaussianInt) :
    ((eShift x : ℤ) : ℝ) = nsq x / 2 - ((x.re : ℝ) + x.im) / 2 := by
  have h := two_eShift x
  have : (2 : ℝ) * (eShift x : ℝ) = (x.re : ℝ) * (x.re - 1) + (x.im : ℝ) * (x.im - 1) := by
    exact_mod_cast h
  simp only [nsq]
  linarith

end L37
