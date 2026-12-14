import L35Convergence.Bridge

/-!
# Negative non-vacuity: the viscosity notions exclude something

* `one_mem_Gamma3`, `zero_mem_interior_Gamma3`: `I ∈ Γ₃` and `0 ∈ int Γ₃`.
* `trace_le_of_mem_closure`: `tr ≤ 3` on `cl Γ₃`.
* `not_isViscSub_zero`: the zero function is **not** a subsolution on `rect ρ` (`0` touches it from
  above and `D²0 = 0 ∈ int Γ₃`).
* `not_isViscSuper_qf_three`: `(3/2)|z|² = q_{3I}` is **not** a supersolution on `rect ρ`
  (it touches itself from below, and `3I ∉ cl Γ₃` since `tr = 6 > 3`).
-/

namespace L35

open ViscositySolns Filter Topology

theorem one_mem_Gamma3 : (1 : Mat2) ∈ Gamma3 :=
  Gamma3_downward (fun y => by
    rw [qf_one, qf_apply]; simp [diag21]; nlinarith [sq_nonneg (y 0), sq_nonneg (y 1)])
    diag21_mem_Gamma3

theorem zero_mem_interior_Gamma3 : (0 : Mat2) ∈ interior Gamma3 := by
  have := sub_smul_one_mem_interior (subset_closure one_mem_Gamma3) one_pos
  simpa using this

theorem trace_le_of_mem_closure {X : Mat2} (hX : X ∈ closure Gamma3) : X 0 0 + X 1 1 ≤ 3 := by
  have hc : IsClosed {X : Mat2 | X 0 0 + X 1 1 ≤ 3} :=
    isClosed_le (by fun_prop) continuous_const
  exact closure_minimal (fun A hA => trace_le_of_mem_Gamma3 hA) hc hX

/-- The centre of the rectangle. -/
noncomputable def ctr (ρ : ℝ) : P2 := ![1 / 2, ρ / 2]

lemma ctr_mem {ρ : ℝ} (hρ : 0 < ρ) : ctr ρ ∈ rect ρ := by
  simp only [rect, ctr, Set.mem_ofPred_eq]
  refine ⟨by simp, by simp; norm_num, by simp; positivity, by simp; linarith⟩

lemma hess_const (c : ℝ) (x : P2) : hess (fun _ => c) x = 0 := by
  ext i j; simp [hess, bilinearMapHessian_apply]

theorem not_isViscSub_zero {ρ : ℝ} (hρ : 0 < ρ) : ¬ IsViscSub (rect ρ) (fun _ => 0) := by
  intro h
  have := h.2 (ctr ρ) (ctr_mem hρ) (fun _ => 0) contDiff_const
    (Filter.Eventually.of_forall fun _ => le_refl _)
  rw [hess_const] at this
  exact this zero_mem_interior_Gamma3

theorem not_isViscSuper_qf_three {ρ : ℝ} (hρ : 0 < ρ) :
    ¬ IsViscSuper (rect ρ) (qf ((3 : ℝ) • (1 : Mat2))) := by
  intro h
  have := h.2 (ctr ρ) (ctr_mem hρ) (qf ((3 : ℝ) • (1 : Mat2))) (contDiff_qf _)
    (Filter.Eventually.of_forall fun _ => by simp)
  rw [hess_qf _ (by ext i j; fin_cases i <;> fin_cases j <;> simp)] at this
  have := trace_le_of_mem_closure this
  norm_num at this

end L35
