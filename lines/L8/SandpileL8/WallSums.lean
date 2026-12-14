import SandpileL8.SeamWitness

/-!
# L8: the wall laws for the construction's own infinite sums (E for the wall rows)

`Construction.lean` defines the unit-interval integral of `X` (`unitIntX`, the closed form of L10 sec. 2.0) and
`I_X(0)` as an infinite sum. Here, for every `n`:
* `unitIntX2 n`: the unit-interval integral of `X²` from the same profile (`X(a)² + 2 X(a) θ dX + (v + θ²) dX²`,
  `θ = τ/(τ+1)`, `v = (τ-1)/(2(τ+1))`), with the same status as `unitIntX` (closed form = definition, input E1);
* `IXs n = Σ_{k≥0} unitIntX (n+k)` (`= I_X(-n)`, `IXs_zero : IXs 0 = IX0`) and `JXs n = Σ_{k≥0} unitIntX2 (n+k)`.
`wall_sums_hyps`: these actual sums satisfy every hypothesis of `wall_recursion` with `ell ≡ λ`, including the wall
law `J = (I² - X²)/2` (a closed geometric identity). `wall_sums_applies`: hence (by `IX_eq_tau`) `I_X(-n) = τ X(-n)`
for every `n`, and `levels_eq_lam` holds for the construction.
-/

namespace SandpileL8

noncomputable def unitIntX2 (n : ℕ) : ℝ :=
  (X0c * lam ^ (n + 1)) ^ 2 + 2 * (X0c * lam ^ (n + 1)) * (tau / (tau + 1)) * (X0c * lam ^ n - X0c * lam ^ (n + 1))
    + ((tau - 1) / (2 * (tau + 1)) + (tau / (tau + 1)) ^ 2) * (X0c * lam ^ n - X0c * lam ^ (n + 1)) ^ 2

noncomputable def IXs (n : ℕ) : ℝ := ∑' k, unitIntX (n + k)
noncomputable def JXs (n : ℕ) : ℝ := ∑' k, unitIntX2 (n + k)

theorem IXs_zero : IXs 0 = IX0 := by simp [IXs, IX0]

theorem unitIntX_w (n : ℕ) : unitIntX n = Xw n * a1W lam := by
  unfold unitIntX Xw a1W; ring

theorem unitIntX2_w (n : ℕ) : unitIntX2 n = Xw n ^ 2 * a2W lam := by
  unfold unitIntX2 Xw a2W; ring

theorem IXs_closed (n : ℕ) : IXs n = Xw n * a1W lam / (1 - lam) := by
  obtain ⟨l0, l1⟩ := lam_pos'
  unfold IXs
  have e : ∀ k, unitIntX (n + k) = Xw n * a1W lam * lam ^ k := fun k => by
    rw [unitIntX_w]; unfold Xw; ring
  simp_rw [e]
  rw [tsum_mul_left, tsum_geometric_of_lt_one l0.le l1, div_eq_mul_inv]

theorem JXs_closed (n : ℕ) : JXs n = Xw n ^ 2 * a2W lam / (1 - lam ^ 2) := by
  obtain ⟨l0, l1⟩ := lam_pos'
  have q0 : 0 ≤ lam ^ 2 := by positivity
  have q1 : lam ^ 2 < 1 := by nlinarith
  unfold JXs
  have e : ∀ k, unitIntX2 (n + k) = Xw n ^ 2 * a2W lam * (lam ^ 2) ^ k := fun k => by
    rw [unitIntX2_w]; unfold Xw; ring
  simp_rw [e]
  rw [tsum_mul_left, tsum_geometric_of_lt_one q0 q1, div_eq_mul_inv]

theorem IXs_tau (n : ℕ) : IXs n = tau * Xw n := by
  obtain ⟨l0, l1⟩ := lam_pos'
  rw [IXs_closed, a1W_lam]; field_simp [show (1 - lam) ≠ 0 by linarith]; ring

/-- The construction's sums satisfy every hypothesis of `wall_recursion` (`ell ≡ λ`). -/
theorem wall_sums_hyps :
    (∀ n, 0 < Xw n) ∧ (∀ n : ℕ, 0 ≤ (fun _ : ℕ => lam) n ∧ (fun _ : ℕ => lam) n ≤ 1) ∧
    (∀ n, Xw (n + 1) = (fun _ : ℕ => lam) n * Xw n) ∧
    (∀ n, IXs n = IXs (n + 1) + Xw n * a1W ((fun _ : ℕ => lam) n)) ∧
    (∀ n, JXs n = JXs (n + 1) + Xw n ^ 2 * a2W ((fun _ : ℕ => lam) n)) ∧
    (∀ n, JXs n = (IXs n ^ 2 - Xw n ^ 2) / 2) := by
  obtain ⟨h1, h2, h3, -, -, -⟩ := wall_hyps
  obtain ⟨l0, l1⟩ := lam_pos'
  have q1 : (1 - lam ^ 2) ≠ 0 := by nlinarith
  have q2 : (1 - lam) ≠ 0 := by linarith
  refine ⟨h1, h2, h3, fun n => ?_, fun n => ?_, fun n => ?_⟩
  · simp only [IXs_closed, Xw, pow_succ]; field_simp; ring
  · simp only [JXs_closed, Xw]; rw [div_add' _ _ _ q1]; congr 1; ring
  · rw [JXs_closed, IXs_tau, a2W_lam]; field_simp; ring

/-- **`levels_eq_lam` and `IX_eq_tau` applied to the construction's own sums**: `I_X(-n) = τ X(-n)` for every `n`. -/
theorem wall_sums_applies : 7 * lam ^ 3 - 10 * lam ^ 2 + 11 * lam - 4 = 0 ∧ ∀ n, IXs n = tau * Xw n := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := wall_sums_hyps
  exact ⟨(levels_eq_lam Xw IXs JXs (fun _ => lam) h1 h2 h3 h4 h5 h6 0).2,
    IX_eq_tau Xw IXs JXs (fun _ => lam) h1 h2 h3 h4 h5 h6⟩

end SandpileL8
