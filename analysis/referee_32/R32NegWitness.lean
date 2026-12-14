import L35Convergence.NonVacuity

/-!
# Referee 32: negative non-vacuity witnesses for L35's definitions (L35 @ b872f84)

Run from `lines/L35` (L35 @ b872f84, viscosity_solns patched as in CI):
`lake env lean ../../analysis/referee_32/R32NegWitness.lean`

* `zero_mem_interior_Gamma3`: `0 ∈ int Γ₃` (full-space interior in `Mat2`, entrywise topology).
  So `int Γ₃ ≠ ∅` and the subsolution clause is not vacuous.
* `not_isViscSub_zero`: `u = 0` is not a subsolution on any nonempty `Ω`.
* `not_isViscSuper_threeHalves_sq`: `u(z) = (3/2)|z|² = q_{3I}` is not a supersolution on any nonempty `Ω`.
* `isViscSol_qf_diag21`: `q_{diag(2,1)}` is a viscosity solution on every `Ω` (so `IsViscSol` is inhabited).
-/

namespace L35.Referee32

open L35 Filter Topology

/-- Entrywise-small matrices lie below `diag(2,1)` as quadratic forms. -/
lemma qle_diag21_of_small {X : Mat2} (h : ∀ i j, |X i j| < 1 / 4) : QLe X diag21 := by
  intro y
  rw [qf_apply, qf_apply]
  have h00 := h 0 0; have h01 := h 0 1; have h10 := h 1 0; have h11 := h 1 1
  rw [abs_lt] at h00 h01 h10 h11
  have d00 : (diag21 0 0) = 2 := by simp [diag21]
  have d01 : (diag21 0 1) = 0 := by simp [diag21]
  have d10 : (diag21 1 0) = 0 := by simp [diag21]
  have d11 : (diag21 1 1) = 1 := by simp [diag21]
  rw [d00, d01, d10, d11]
  set s := X 0 1 + X 1 0
  have hs1 : 0 ≤ 1 / 2 - s := by simp only [s]; linarith
  have hs2 : 0 ≤ 1 / 2 + s := by simp only [s]; linarith
  nlinarith [mul_nonneg hs1 (sq_nonneg (y 0 + y 1)), mul_nonneg hs2 (sq_nonneg (y 0 - y 1)),
    mul_nonneg (sub_nonneg.2 h00.2.le) (sq_nonneg (y 0)),
    mul_nonneg (sub_nonneg.2 h11.2.le) (sq_nonneg (y 1)), sq_nonneg (y 0), sq_nonneg (y 1)]

/-- `0 ∈ int Γ₃` (interior in all of `Mat2`). -/
theorem zero_mem_interior_Gamma3 : (0 : Mat2) ∈ interior Gamma3 := by
  rw [mem_interior_iff_mem_nhds]
  have hij : ∀ i j : Fin 2, ∀ᶠ X : Mat2 in 𝓝 0, |X i j| < 1 / 4 := by
    intro i j
    have hc : Continuous fun X : Mat2 => |X i j| :=
      continuous_abs.comp (continuous_id.matrix_elem i j)
    have ht := hc.tendsto 0
    simp only [Matrix.zero_apply, abs_zero] at ht
    exact ht.eventually (gt_mem_nhds (by norm_num))
  have hall : ∀ᶠ X : Mat2 in 𝓝 0, ∀ i j : Fin 2, |X i j| < 1 / 4 := by
    rw [eventually_all]; intro i; rw [eventually_all]; exact hij i
  filter_upwards [hall] with X hX
  exact Gamma3_downward (qle_diag21_of_small hX) diag21_mem_Gamma3

theorem interior_Gamma3_nonempty : (interior Gamma3).Nonempty := ⟨0, zero_mem_interior_Gamma3⟩

lemma qf_zero_fun : qf 0 = fun _ => (0 : ℝ) := by funext y; simp [qf]

/-- `u = 0` is not a viscosity subsolution on any nonempty `Ω`. -/
theorem not_isViscSub_zero {Ω : Set P2} (hΩ : Ω.Nonempty) : ¬ IsViscSub Ω (fun _ => 0) := by
  rintro ⟨-, h⟩
  obtain ⟨x, hx⟩ := hΩ
  have hmax : IsLocalMax (fun z : P2 => (fun _ : P2 => (0 : ℝ)) z - (fun _ : P2 => (0 : ℝ)) z) x := by
    simpa using (isLocalMax_const : IsLocalMax (fun _ : P2 => (0 : ℝ)) x)
  have hn := h x hx (fun _ => 0) contDiff_const hmax
  have hh : hess (fun _ : P2 => (0 : ℝ)) x = 0 := by
    rw [← qf_zero_fun]; exact hess_qf 0 (by simp) x
  rw [hh] at hn
  exact hn zero_mem_interior_Gamma3

lemma closure_Gamma3_subset_trace : closure Gamma3 ⊆ {A : Mat2 | A 0 0 + A 1 1 ≤ 3} :=
  closure_minimal (fun _ hA => trace_le_of_mem_Gamma3 hA)
    (isClosed_le ((continuous_id.matrix_elem 0 0).add (continuous_id.matrix_elem 1 1))
      continuous_const)

lemma threeI_isHermitian : ((3 : ℝ) • (1 : Mat2)).IsHermitian := by
  ext i j; fin_cases i <;> fin_cases j <;> simp

/-- `q_{3I}(z) = (3/2)|z|²`. -/
lemma qf_threeI (z : P2) : qf ((3 : ℝ) • (1 : Mat2)) z = (3 / 2) * (z 0 ^ 2 + z 1 ^ 2) := by
  rw [qf_smul, qf_one]; ring

/-- `u(z) = (3/2)|z|²` is not a viscosity supersolution on any nonempty `Ω`. -/
theorem not_isViscSuper_threeHalves_sq {Ω : Set P2} (hΩ : Ω.Nonempty) :
    ¬ IsViscSuper Ω (qf ((3 : ℝ) • (1 : Mat2))) := by
  rintro ⟨-, h⟩
  obtain ⟨x, hx⟩ := hΩ
  have hmin : IsLocalMin (fun z => qf ((3 : ℝ) • (1 : Mat2)) z - qf ((3 : ℝ) • (1 : Mat2)) z) x := by
    simpa using (isLocalMin_const : IsLocalMin (fun _ : P2 => (0 : ℝ)) x)
  have hm := h x hx _ (contDiff_qf _) hmin
  rw [hess_qf _ threeI_isHermitian x] at hm
  have := closure_Gamma3_subset_trace hm
  simp at this
  norm_num at this

/-- `q_{diag(2,1)}` is a viscosity solution (trace exactly 3: in `Γ₃`, not in `int Γ₃`). -/
theorem isViscSol_qf_diag21 (Ω : Set P2) : IsViscSol Ω (qf diag21) := by
  refine ⟨(contDiff_qf _).continuous.continuousOn, isViscSuper_qf_diag21 Ω,
    (contDiff_qf _).continuous.upperSemicontinuous.upperSemicontinuousOn _, ?_⟩
  intro x₀ _ φ hφ hmax
  have h := qle_hess_of_isLocalMax (contDiff_qf _) hφ hmax
  rw [hess_qf diag21 diag21_isHermitian] at h
  exact not_mem_interior_of_qle (by simp [diag21]; norm_num) h

end L35.Referee32

#print axioms L35.Referee32.zero_mem_interior_Gamma3
#print axioms L35.Referee32.not_isViscSub_zero
#print axioms L35.Referee32.not_isViscSuper_threeHalves_sq
#print axioms L35.Referee32.isViscSol_qf_diag21
