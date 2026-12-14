import L36StepD.LemmaR

/-!
# A6. Corners: integrating a log-growing Hessian bound along rays (PROOF.md sec. 4.5 step 2; L9 NOTES 4.12)

PROOF.md 4.5 step 2: "Du* is locally Lipschitz in Omega (Lemma R, given the decomposition). Fix x1 at distance r0
from the corner, and x on the segment from x1 toward the corner at distance r. [...] |Du*(x) - Du*(x1)| <=
int_r^{r0} C(1 + ln(1/s)) ds <= C(r0 + r0 ln(1/r0) + r0) < inf, uniformly in r, since ln is integrable at 0. So
sup |Du*| < inf on the sector."

Lean form. `g : ℝ → W` is `Du*` along the ray (`g s = Du*(corner + s v)`, `s` = distance parameter). The local
hypothesis is the same Dini-type bound as in Lemma R, now with a variable constant `β t` (in the application
`β t = C (1 + ln(1/t))`, from `|D² u*| ≤ C (1 + ln 1/r)` on the pieces), off a countable set (the points of N' on
the ray; for a.e. ray these are countable by A3, and every ray by continuity, as in Lemma R).
* `ray_bound`: `‖g r0 - g ρ‖ ≤ ∫_ρ^{r0} β` for a continuous `β`.
* `integral_one_sub_log_le`: `∫_ρ^{r0} (1 - log s) ds ≤ r0 (2 - log r0)` for `0 < ρ ≤ r0`.
* `ray_bound_log`: the combination: `‖g r0 - g ρ‖ ≤ C r0 (2 - log r0)`, uniformly in `ρ ∈ (0, r0]`.
-/

namespace L36

open Set Filter Topology MeasureTheory intervalIntegral

variable {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]

/-- **A6, general form.** Dini bound with a continuous variable constant `β` gives the integral bound. -/
theorem ray_bound {g : ℝ → W} {ρ r0 : ℝ} (hρ : ρ ≤ r0) (hg : ContinuousOn g (Icc ρ r0))
    {β : ℝ → ℝ} (hβ : ContinuousOn β (Icc ρ r0)) {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ico ρ r0, t ∉ E → ∀ ε > 0, ∀ᶠ s in 𝓝[>] t, ‖g s - g t‖ ≤ (β t + ε) * (s - t)) :
    ‖g r0 - g ρ‖ ≤ ∫ s in ρ..r0, β s := by
  obtain ⟨ℓ, hℓ, hℓx⟩ := exists_dual_vector'' ℝ (g r0 - g ρ)
  have hint : IntegrableOn β (uIcc ρ r0) := by
    rw [uIcc_of_le hρ]; exact hβ.integrableOn_Icc
  have hprim : ContinuousOn (fun t => ∫ s in ρ..t, β s) (Icc ρ r0) := by
    have := continuousOn_primitive_interval (μ := volume) hint
    rwa [uIcc_of_le hρ] at this
  set φ : ℝ → ℝ := fun t => ℓ (g t) - ∫ s in ρ..t, β s with hφ
  have hφc : ContinuousOn φ (Icc ρ r0) := (ℓ.continuous.comp_continuousOn hg).sub hprim
  have key := sub_le_of_dini (C := 0) hφc hE (by
    intro t ht htE ε hε
    -- continuity of β at t, from the right inside [ρ, r0]
    have htI : t ∈ Icc ρ r0 := Ico_subset_Icc_self ht
    have hβt : ∀ᶠ s in 𝓝[Icc ρ r0] t, β t - ε / 2 < β s :=
      (hβ t htI).eventually (lt_mem_nhds (by linarith))
    obtain ⟨δ, hδ, hball⟩ := Metric.mem_nhdsWithin_iff.1 hβt
    have hnear : ∀ᶠ s in 𝓝[>] t, s < min (t + δ) r0 := by
      have : t < min (t + δ) r0 := lt_min (by linarith) ht.2
      exact nhdsWithin_le_nhds (gt_mem_nhds this)
    filter_upwards [hD t ht htE (ε / 2) (half_pos hε), hnear, self_mem_nhdsWithin] with s hs hsn hst
    have hst' : t < s := hst
    have hsr0 : s ≤ r0 := (lt_of_lt_of_le hsn (min_le_right _ _)).le
    -- lower bound for the integral over [t, s]
    have hlow : (β t - ε / 2) * (s - t) ≤ ∫ x in t..s, β x := by
      have hcI : ∫ x in t..s, (β t - ε / 2) = (β t - ε / 2) * (s - t) := by
        rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm]
      rw [← hcI]
      refine intervalIntegral.integral_mono_on hst'.le intervalIntegrable_const ?_ ?_
      · refine (hβ.mono ?_).intervalIntegrable_of_Icc hst'.le
        exact Icc_subset_Icc htI.1 hsr0
      · intro x hx
        refine (hball ⟨?_, ⟨le_trans htI.1 hx.1, le_trans hx.2 hsr0⟩⟩).le
        rw [Metric.mem_ball, Real.dist_eq, abs_lt]
        constructor
        · linarith [hx.1]
        · linarith [hx.2, lt_of_lt_of_le hsn (min_le_left _ _)]
    have hsplit : (∫ x in ρ..s, β x) - ∫ x in ρ..t, β x = ∫ x in t..s, β x := by
      rw [sub_eq_iff_eq_add', intervalIntegral.integral_add_adjacent_intervals]
      · exact (hβ.mono (Icc_subset_Icc le_rfl htI.2)).intervalIntegrable_of_Icc htI.1
      · exact (hβ.mono (Icc_subset_Icc htI.1 hsr0)).intervalIntegrable_of_Icc hst'.le
    have hℓs : ℓ (g s) - ℓ (g t) ≤ ‖g s - g t‖ := by
      have h1 : ℓ (g s) - ℓ (g t) = ℓ (g s - g t) := by simp
      rw [h1]
      refine (le_abs_self _).trans ((ℓ.le_opNorm _).trans ?_)
      nlinarith [norm_nonneg (g s - g t), norm_nonneg ℓ]
    simp only [hφ]
    nlinarith) (left_mem_Icc.2 hρ) (right_mem_Icc.2 hρ) hρ
  simp only [hφ, intervalIntegral.integral_same, sub_zero, zero_mul] at key
  have : ℓ (g r0) - ℓ (g ρ) = ‖g r0 - g ρ‖ := by
    have := hℓx; simp only [map_sub] at this; exact_mod_cast this
  linarith

/-- `∫_ρ^{r0} (1 - log s) ds ≤ r0 (2 - log r0)` for `0 < ρ ≤ r0 ≤ 1`. -/
theorem integral_one_sub_log_le {ρ r0 : ℝ} (hρ : 0 < ρ) (hρr : ρ ≤ r0) (hr1 : r0 ≤ 1) :
    ∫ s in ρ..r0, (1 - Real.log s) ≤ r0 * (2 - Real.log r0) := by
  rw [intervalIntegral.integral_sub intervalIntegrable_const
    (intervalIntegral.intervalIntegrable_log' : IntervalIntegrable Real.log volume ρ r0),
    intervalIntegral.integral_const, integral_log, smul_eq_mul, mul_one]
  have hlogρ : Real.log ρ ≤ 0 := Real.log_nonpos hρ.le (le_trans hρr hr1)
  have : ρ * Real.log ρ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hρ.le hlogρ
  nlinarith

/-- **A6 (PROOF.md 4.5 step 2).** If along a ray toward a corner the local Lipschitz constant of `g = Du*` at
distance `t` is at most `C (1 - log t)` (off a countable set), then `‖g ρ - g r0‖ ≤ C r0 (2 - log r0)` for every
`ρ ∈ (0, r0]`: `Du*` is bounded on the ray, uniformly. -/
theorem ray_bound_log {g : ℝ → W} {r0 C : ℝ} (hr1 : r0 ≤ 1) (hC : 0 ≤ C)
    (hg : ContinuousOn g (Ioc 0 r0)) {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ioo 0 r0, t ∉ E → ∀ ε > 0, ∀ᶠ s in 𝓝[>] t,
      ‖g s - g t‖ ≤ (C * (1 - Real.log t) + ε) * (s - t))
    {ρ : ℝ} (hρ : 0 < ρ) (hρr : ρ ≤ r0) :
    ‖g r0 - g ρ‖ ≤ C * (r0 * (2 - Real.log r0)) := by
  have hsub : Icc ρ r0 ⊆ Ioc 0 r0 := fun x hx => ⟨lt_of_lt_of_le hρ hx.1, hx.2⟩
  have hβ : ContinuousOn (fun s => C * (1 - Real.log s)) (Icc ρ r0) := by
    refine ContinuousOn.mul continuousOn_const (ContinuousOn.sub continuousOn_const ?_)
    exact Real.continuousOn_log.mono fun x hx => (lt_of_lt_of_le hρ hx.1).ne'
  have h1 := ray_bound hρr (hg.mono hsub) hβ hE (fun t ht htE ε hε =>
    hD t ⟨lt_of_lt_of_le hρ ht.1, ht.2⟩ htE ε hε)
  rw [intervalIntegral.integral_const_mul] at h1
  exact h1.trans (mul_le_mul_of_nonneg_left (integral_one_sub_log_le hρ hρr hr1) hC)

end L36
