import SandpileL8.SeamWitness

/-!
# L8: closed-form scaling of the seam data on unit intervals and of the wall touches (for L33)

The closed form of the seam on the unit intervals `[-k-1, -k]`: `X(-k) = X0 λ^k`, `Y(-k) = Y0 μ^k`
(`X0 = (τ+1)/(τ²+1)`, `Y0 = 1 - X0`, `λ = τ²/(τ²+τ+1)`, `μ = 1/(τ²+τ+1)`), the same data as the wall-law witness
`Xw` (`SeamWitness.lean`). Top-wall touches `w_k = (τ X(-k) - Y(-k)/τ)/2` (L10 sec. 3.1), widths `Dw_k = w_k - w_(k+1)`.

* `unit_scaling`: `dX_k = X0 λ^k (1-λ)`, `dY_k = Y0 μ^k (1-μ)`, `Y(-k) ≤ Y0 μ^(k-1)` (`k ≥ 1`), and
  `dX_k + dY_k ≤ (X0 (1-λ) + Y0 (1-μ)) λ^k`.
* `wall_scaling`: `0 < Dw_k ≤ C0 λ^k` with `C0 = τ X0 (1-λ)/2`, and the lower bound `c0 λ^k ≤ Dw_k` with
  `c0 = τ(τ+1) / ((τ²+1)(τ²+τ+1)) > 0`.
-/

namespace SandpileL8

noncomputable def Ys (k : ℕ) : ℝ := (1 - X0c) * mu ^ k
noncomputable def wTouch (k : ℕ) : ℝ := (tau * Xw k - Ys k / tau) / 2
noncomputable def DwT (k : ℕ) : ℝ := wTouch k - wTouch (k + 1)

theorem Y0_pos : 0 < 1 - X0c := by
  unfold X0c; have := one_lt_tau; rw [sub_pos, div_lt_one (by positivity)]; nlinarith

theorem mu_le_lam : mu ≤ lam := by
  rw [mu_eq_inv, lam_K]; have := one_lt_tau
  exact div_le_div_of_nonneg_right (by nlinarith) (by positivity)

/-- Unit-interval scaling of the seam data (L11 N 11.1 (E3) form). -/
theorem unit_scaling (k : ℕ) :
    Xw k - Xw (k + 1) = X0c * lam ^ k * (1 - lam) ∧ Ys k - Ys (k + 1) = (1 - X0c) * mu ^ k * (1 - mu) ∧
    (1 ≤ k → Ys k ≤ (1 - X0c) * mu ^ (k - 1)) ∧
    (Xw k - Xw (k + 1)) + (Ys k - Ys (k + 1)) ≤ (X0c * (1 - lam) + (1 - X0c) * (1 - mu)) * lam ^ k := by
  obtain ⟨m0, m1⟩ := mu_pos'
  obtain ⟨l0, l1⟩ := lam_pos'
  have hY := Y0_pos
  have hml : mu ^ k ≤ lam ^ k := pow_le_pow_left₀ m0.le mu_le_lam k
  refine ⟨by unfold Xw; ring, by unfold Ys; ring, fun hk => ?_, ?_⟩
  · unfold Ys
    obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    simp only [Nat.add_sub_cancel, pow_succ]
    have : 0 ≤ mu ^ j := by positivity
    nlinarith [mul_le_mul_of_nonneg_left m1.le this]
  · have e1 : Xw k - Xw (k + 1) = X0c * lam ^ k * (1 - lam) := by unfold Xw; ring
    have e2 : Ys k - Ys (k + 1) = (1 - X0c) * mu ^ k * (1 - mu) := by unfold Ys; ring
    rw [e1, e2]
    have : (1 - X0c) * (1 - mu) * mu ^ k ≤ (1 - X0c) * (1 - mu) * lam ^ k :=
      mul_le_mul_of_nonneg_left hml (by nlinarith)
    nlinarith

theorem gap_pos : tau * X0c * (1 - lam) - (1 - X0c) * (1 - mu) / tau
    = tau * (tau + 1) / ((tau ^ 2 + 1) * (tau ^ 2 + tau + 1)) * 2 := by
  have ht := tau_pos
  rw [lam_K, mu_eq_inv]; unfold X0c; field_simp; ring

/-- Wall-touch scaling (L10 sec. 3.1 / 6.6): `c0 λ^k ≤ Dw_k ≤ C0 λ^k`, `c0 > 0`. -/
theorem wall_scaling (k : ℕ) :
    DwT k = (tau * X0c * lam ^ k * (1 - lam) - (1 - X0c) * mu ^ k * (1 - mu) / tau) / 2 ∧
    DwT k ≤ tau * X0c * (1 - lam) / 2 * lam ^ k ∧
    tau * (tau + 1) / ((tau ^ 2 + 1) * (tau ^ 2 + tau + 1)) * lam ^ k ≤ DwT k ∧
    0 < tau * (tau + 1) / ((tau ^ 2 + 1) * (tau ^ 2 + tau + 1)) ∧ 0 < DwT k := by
  obtain ⟨m0, m1⟩ := mu_pos'
  obtain ⟨l0, l1⟩ := lam_pos'
  have hY := Y0_pos
  have ht := tau_pos
  have hml : mu ^ k ≤ lam ^ k := pow_le_pow_left₀ m0.le mu_le_lam k
  have e : DwT k = (tau * X0c * lam ^ k * (1 - lam) - (1 - X0c) * mu ^ k * (1 - mu) / tau) / 2 := by
    unfold DwT wTouch Xw Ys; field_simp; ring
  have c0 : 0 < tau * (tau + 1) / ((tau ^ 2 + 1) * (tau ^ 2 + tau + 1)) := by positivity
  have b : 0 ≤ (1 - X0c) * mu ^ k * (1 - mu) / tau := by
    have : 0 ≤ 1 - mu := by linarith
    positivity
  have lo : tau * (tau + 1) / ((tau ^ 2 + 1) * (tau ^ 2 + tau + 1)) * lam ^ k ≤ DwT k := by
    rw [e]
    have hg := gap_pos
    have : (1 - X0c) * mu ^ k * (1 - mu) / tau ≤ (1 - X0c) * lam ^ k * (1 - mu) / tau := by
      apply div_le_div_of_nonneg_right _ ht.le
      have : 0 ≤ (1 - X0c) * (1 - mu) := by nlinarith
      nlinarith [mul_le_mul_of_nonneg_left hml this]
    have e2 : (tau * X0c * lam ^ k * (1 - lam) - (1 - X0c) * lam ^ k * (1 - mu) / tau) / 2
        = lam ^ k * (tau * X0c * (1 - lam) - (1 - X0c) * (1 - mu) / tau) / 2 := by ring
    rw [hg] at e2
    nlinarith
  refine ⟨e, ?_, lo, c0, lt_of_lt_of_le (by positivity) lo⟩
  rw [e]; nlinarith

end SandpileL8
