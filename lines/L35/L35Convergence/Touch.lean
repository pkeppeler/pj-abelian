import L35Convergence.Gamma
import ViscositySolns.TestFunctions.Characterization
import ViscositySolns.Semijets.Calculus.QuadraticControl
import ViscositySolns.Analysis.SemiconvexJensen.Jensen.ContDiffHessian

/-!
# Second-order touching for `C²` functions

* `qf_hess_nonneg_of_isLocalMin`: at a local minimum of a `C²` function the Hessian is `≥ 0`.
* `qle_hess_of_isLocalMax`: if `f - φ` has a local max at `x₀` (`φ` touches `f` from above) and
  both are `C²`, then `D²f(x₀) ≤ D²φ(x₀)` as quadratic forms.
* `hess_quadraticModel`: the Hessian of a quadratic polynomial with symmetric matrix `X` is `X`.
-/

namespace L35

open ViscositySolns Filter Topology

lemma qf_eq_dot (A : Mat2) (v : P2) : qf A v = (1 / 2 : ℝ) * dotProduct (A.mulVec v) v := rfl

/-- At a local minimum of a `C²` function the Hessian is positive semidefinite. -/
theorem qf_hess_nonneg_of_isLocalMin {ψ : P2 → ℝ} {x₀ : P2} (hψ : ContDiff ℝ 2 ψ)
    (hmin : IsLocalMin ψ x₀) (v : P2) : 0 ≤ qf (hess ψ x₀) v := by
  set J : Jet 2 := ⟨linearMapGradient (fderiv ℝ ψ x₀), hess ψ x₀⟩ with hJ
  have hexp : HasSecondOrderExpansionWithin Set.univ ψ x₀ J :=
    hasSecondOrderExpansionWithin_of_contDiff_two_isOpen isOpen_univ (Set.mem_univ _) hψ
      (by simp [J, Jet.toFirstDerivative, gradientLinearMap_linearMapGradient])
      (by simp [J, Jet.toSecondDerivative, hess, hessianBilinearMap_bilinearMapHessian])
  have htouch : TouchesAboveOn Set.univ (fun _ => ψ x₀) ψ x₀ := by
    unfold TouchesAboveOn
    rw [nhdsWithin_univ]
    filter_upwards [hmin] with x hx
    linarith
  have hsup := superjet_of_touchesAbove_hasSecondOrderExpansionWithin htouch hexp
  have hconst : (fun _ : P2 => ψ x₀) = fun y => quadraticModel x₀ (ψ x₀) 0 0 y := by
    funext y; simp [quadraticModel]
  rw [hconst] at hsup
  have hgrad0 : fderiv ℝ ψ x₀ = 0 := hmin.fderiv_eq_zero
  have hle := quadraticModel_superjet_hessian_le_of_gradient_eq_of_isHermitian_sub hsup
    (by
      ext i
      simp [J, quadraticModelJetAt, hgrad0, linearMapGradient_apply])
    (by
      simpa [quadraticModelJetAt, J, hess] using contDiff_two_bilinearMapHessian_isHermitian
        (n := 2) (f := ψ) (by exact_mod_cast hψ) x₀)
  simp only [quadraticModelJetAt, J] at hle
  have hpsd : (hess ψ x₀).PosSemidef := by
    rw [Matrix.le_iff] at hle; simpa using hle
  have := hpsd.dotProduct_mulVec_nonneg v
  rw [qf_eq_dot, dotProduct_comm]
  simp only [star_trivial] at this
  linarith

/-- The Hessian is additive on `C²` functions. -/
theorem hess_sub {φ f : P2 → ℝ} (hφ : ContDiff ℝ 2 φ) (hf : ContDiff ℝ 2 f) (x : P2) :
    hess (fun z => φ z - f z) x = hess φ x - hess f x := by
  have hφ1 : Differentiable ℝ φ := hφ.differentiable (by norm_num)
  have hf1 : Differentiable ℝ f := hf.differentiable (by norm_num)
  have hD : fderiv ℝ (fun z => φ z - f z) = fun z => fderiv ℝ φ z - fderiv ℝ f z := by
    funext z; exact fderiv_sub (hφ1 z) (hf1 z)
  have hφ2 : Differentiable ℝ (fderiv ℝ φ) :=
    (hφ.fderiv_right (m := 1) (by norm_num)).differentiable (by norm_num)
  have hf2 : Differentiable ℝ (fderiv ℝ f) :=
    (hf.fderiv_right (m := 1) (by norm_num)).differentiable (by norm_num)
  unfold hess
  rw [hD, fderiv_fun_sub (hφ2 x) (hf2 x)]
  ext i j
  simp [bilinearMapHessian_apply]

/-- If `φ` touches `f` from above at `x₀` (`f - φ` has a local max), both `C²`, then
`q_{D²f(x₀)} ≤ q_{D²φ(x₀)}`. -/
theorem qle_hess_of_isLocalMax {f φ : P2 → ℝ} {x₀ : P2} (hf : ContDiff ℝ 2 f) (hφ : ContDiff ℝ 2 φ)
    (hmax : IsLocalMax (fun z => f z - φ z) x₀) : QLe (hess f x₀) (hess φ x₀) := by
  intro v
  have hmin : IsLocalMin (fun z => φ z - f z) x₀ := by
    filter_upwards [hmax] with z hz; linarith
  have h := qf_hess_nonneg_of_isLocalMin (hφ.sub hf) hmin v
  rw [hess_sub hφ hf] at h
  have e : qf (hess φ x₀ - hess f x₀) v = qf (hess φ x₀) v - qf (hess f x₀) v := by
    simp [qf, Matrix.sub_mulVec]; ring
  linarith

lemma contDiff_quadraticModel (x0 : P2) (r : ℝ) (p : P2) (X : Mat2) :
    ContDiff ℝ 2 (quadraticModel x0 r p X) := by
  have : quadraticModel x0 r p X = fun x => r + dotProduct p (x - x0) +
      (1 / 2 : ℝ) * dotProduct (X.mulVec (x - x0)) (x - x0) := by
    funext x; simp [quadraticModel]
  rw [this]
  simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_two]
  fun_prop

/-- The Hessian of the quadratic polynomial `quadraticModel x0 r p X` (with `X` symmetric) is `X`
at every point. -/
theorem hess_quadraticModel (x0 : P2) (r : ℝ) (p : P2) {X : Mat2} (hX : X.IsHermitian) (x : P2) :
    hess (quadraticModel x0 r p X) x = X := by
  have hrec : quadraticModel x0 r p X =
      quadraticModel x (quadraticModel x0 r p X x) (quadraticModelJetAt x0 p X x).gradient X := by
    funext y; rw [quadraticModel_recenter x0 r p X x y]; rfl
  have hsym : IsSymmetricBilinear (hessianBilinearMap X) :=
    isSymmetricBilinear_hessianBilinearMap fun i j => by
      have := congrFun (congrFun hX i) j; simpa [Matrix.conjTranspose_apply] using this.symm
  unfold hess
  rw [hrec, fderiv_fderiv_quadraticModel_center _ _ _ hsym, bilinearMapHessian_hessianBilinearMap]

lemma qf_eq_quadraticModel (A : Mat2) : qf A = quadraticModel 0 0 0 A := by
  funext y; simp [qf, quadraticModel]

end L35
