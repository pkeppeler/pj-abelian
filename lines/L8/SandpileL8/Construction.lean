import SandpileL8.Lambda

/-!
# L8 Phase C: the corner integrals of the construction, and a hypothesis-free switch-ratio theorem

Referee issue (docs/referee_2.md, issue 6): `centre_closure` / `switch_ratio_of_seam` take `I_X(0) = tau X0` and
`tau I_Y(0) = Y0` as hypotheses. For the construction they follow from the exact interval moments
(lines/L10/NOTES.md sec. 2.0), and this file proves that.

**Definitions (the construction, L10 sec. 2.0).** `X(-n) = X0 λ^n`, `Y(-n) = Y0 μ^n`, `X0 = (tau+1)/(tau^2+1)`,
`Y0 = 1 - X0`. On the unit interval `[-n-1, -n]` (`r = 1`) the profile has the exact normalised means
`th_X(1) = tau/(tau+1)` and `th_Y(1) = 1/(1+tau)`. This is the `r = 1` case of `tree_of_intervals`
(`A1 = tau/(tau + r)`), and for Y it is the mirrored profile. The integral over the unit interval (length 1) is
therefore `X(-n-1) + th_X(1) (X(-n) - X(-n-1))` (`unitIntX`), and likewise for Y.
`I_X(0) = Σ_n unitIntX n` and `I_Y(0) = Σ_n unitIntY n` are genuine infinite sums (`tsum`). They are evaluated
exactly with Mathlib's geometric series.

Taken as given, not proved here: that the moments on each unit interval are the closed-form ones. L10 sec. 2.0 proves
this via mediant additivity plus Riemann sums (Theorem 1 (b)). The additivity itself is proved here
(`tree_of_intervals`). The Riemann-sum limit is not. So `unitIntX` is the definition of the construction's integral over
a unit interval, not a theorem about a pre-given function.

Results:
* `IX0_eq`: `I_X(0) = tau X0` (equivalent to `λ K = tau^2`, `K = tau^2+tau+1`).
* `IY0_eq`: `tau I_Y(0) = Y0` (equivalent to `μ K = 1`).
* `Ieta0_eq`: `I_eta(0) = (I_X - I_Y)/2 = 1/2`, and `S_xi(0) = (X0 + Y0)/2 = 1/2`: the centre conditions hold.
* **`switch_ratio_of_construction`**: with no hypotheses, `S_eta(0) = beta`, `I_xi(0) = h`, `2 I_xi(0) = ratio`, the
  cubic, and the enclosure.
-/

namespace SandpileL8

/-- `λ K = tau^2`, `K = tau^2 + tau + 1` (with `λ = (6 tau^2 - 7 tau - 2)/7`). -/
theorem lam_mul_K : lam * (tau ^ 2 + tau + 1) = tau ^ 2 := by
  unfold lam
  linear_combination (3 / 7 * tau + 1 / 7) * tau_root'

/-- `λ/(1 - λ) = tau^2/(tau + 1)`. -/
theorem lam_ratio_eq : lam / (1 - lam) = tau ^ 2 / (tau + 1) := by
  have ht := one_lt_tau
  have hl := lam_mem
  rw [div_eq_div_iff (by linarith) (by linarith)]
  linear_combination lam_mul_K

/-- `μ/(1 - μ) = 1/(tau (tau + 1))`. -/
theorem mu_ratio_eq : mu / (1 - mu) = 1 / (tau * (tau + 1)) := by
  have ht := one_lt_tau
  have hm : mu < 1 := by
    rw [mu_eq_inv, div_lt_one (by positivity)]; nlinarith
  rw [div_eq_div_iff (by linarith) (by positivity)]
  linear_combination mu_mul

/-- Integral of X over the unit interval `[-n-1, -n]`. -/
noncomputable def unitIntX (n : ℕ) : ℝ :=
  X0c * lam ^ (n + 1) + tau / (tau + 1) * (X0c * lam ^ n - X0c * lam ^ (n + 1))

/-- Integral of Y over the unit interval `[-n-1, -n]` (mirrored profile, mean `1/(1+tau)`). -/
noncomputable def unitIntY (n : ℕ) : ℝ :=
  (1 - X0c) * mu ^ (n + 1) + 1 / (1 + tau) * ((1 - X0c) * mu ^ n - (1 - X0c) * mu ^ (n + 1))

/-- `I_X(0) = ∫_{-∞}^0 X`. -/
noncomputable def IX0 : ℝ := ∑' n, unitIntX n
/-- `I_Y(0) = ∫_{-∞}^0 Y`. -/
noncomputable def IY0 : ℝ := ∑' n, unitIntY n

lemma lam_pos_lt : 0 < lam ∧ lam < 1 := by
  have := lam_mem; constructor <;> linarith

lemma mu_pos_lt : 0 < mu ∧ mu < 1 := by
  have ht := one_lt_tau
  rw [mu_eq_inv]
  constructor
  · positivity
  · rw [div_lt_one (by positivity)]; nlinarith

lemma unitIntX_eq (n : ℕ) : unitIntX n = (X0c * (lam + tau / (tau + 1) * (1 - lam))) * lam ^ n := by
  unfold unitIntX; ring

lemma unitIntY_eq (n : ℕ) : unitIntY n = ((1 - X0c) * (mu + 1 / (1 + tau) * (1 - mu))) * mu ^ n := by
  unfold unitIntY; ring

/-- **`I_X(0) = tau X0`.** -/
theorem IX0_eq : IX0 = tau * X0c := by
  have ht := one_lt_tau
  obtain ⟨hl0, hl1⟩ := lam_pos_lt
  unfold IX0
  simp_rw [unitIntX_eq]
  rw [tsum_mul_left, tsum_geometric_of_lt_one hl0.le hl1]
  have hK : lam * (tau ^ 2 + tau + 1) = tau ^ 2 := by
    rw [lam_eq]; field_simp
  have h1 : (1 - lam) ≠ 0 := by linarith
  have h2 : tau + 1 ≠ 0 := by linarith
  have e : tau * (1 - lam) - (lam + tau / (tau + 1) * (1 - lam))
      = (tau ^ 2 - lam * (tau ^ 2 + tau + 1)) / (tau + 1) := by
    field_simp; ring
  rw [hK, sub_self, zero_div, sub_eq_zero] at e
  rw [← e]
  field_simp
  ring

/-- **`tau I_Y(0) = Y0`.** -/
theorem IY0_eq : tau * IY0 = 1 - X0c := by
  have ht := one_lt_tau
  obtain ⟨hm0, hm1⟩ := mu_pos_lt
  unfold IY0
  simp_rw [unitIntY_eq]
  rw [tsum_mul_left, tsum_geometric_of_lt_one hm0.le hm1]
  have hK : mu * (tau ^ 2 + tau + 1) = 1 := mu_mul
  have h1 : (1 - mu) ≠ 0 := by linarith
  have h2 : 1 + tau ≠ 0 := by linarith
  have h3 : tau ≠ 0 := by linarith
  have e : (1 - mu) / tau - (mu + 1 / (1 + tau) * (1 - mu))
      = (1 - mu * (tau ^ 2 + tau + 1)) / (tau * (1 + tau)) := by
    field_simp; ring
  rw [hK, sub_self, zero_div, sub_eq_zero] at e
  rw [← e]
  field_simp
  ring

/-- The centre conditions hold for the construction: `S_xi(0) = 1/2` and `I_eta(0) = 1/2`. -/
theorem centre_conditions : (X0c + (1 - X0c)) / 2 = 1 / 2 ∧ (IX0 - IY0) / 2 = 1 / 2 := by
  have ht := one_lt_tau
  refine ⟨by ring, ?_⟩
  have hY : IY0 = (1 - X0c) / tau := by
    rw [eq_div_iff (by linarith)]; rw [mul_comm]; exact IY0_eq
  rw [IX0_eq, hY]
  unfold X0c
  have h1 : tau ^ 2 + 1 ≠ 0 := by positivity
  have h3 : tau ≠ 0 := by linarith
  field_simp
  ring

/-- **Switch ratio of the construction, with no hypotheses.** With `X0 = (tau+1)/(tau^2+1)`, `Y0 = 1 - X0` and
`I_X(0)`, `I_Y(0)` the exact infinite sums: `S_eta(0) = (X0 - Y0)/2 = beta`, `I_xi(0) = (I_X + I_Y)/2 = h`,
`2 I_xi(0) = ratio`, `ratio` is the real root of `13x^3 + 23x^2 - 21x - 47`, and `1.3627941 < ratio < 1.3627942`. -/
theorem switch_ratio_of_construction :
    (X0c - (1 - X0c)) / 2 = beta ∧ (IX0 + IY0) / 2 = hcap ∧ 2 * ((IX0 + IY0) / 2) = ratio ∧
      13 * ratio ^ 3 + 23 * ratio ^ 2 - 21 * ratio - 47 = 0 ∧
      (1.3627941 : ℝ) < ratio ∧ ratio < 1.3627942 :=
  switch_ratio_of_seam IX0_eq IY0_eq centre_conditions.1 centre_conditions.2

end SandpileL8
