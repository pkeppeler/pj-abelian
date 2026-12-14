import Mathlib

/-!
# B0. Second-order necessary condition at a local maximum (used by Lemma V, L9 NOTES 4.1/4.6)

L9 NOTES 4.1: "At that local max, D^2u(x) <= D^2phi(x)." In Lemma V, `u - φ + p·x` has a local maximum at a point
where `Du` is differentiable (Rademacher). Here: if `g` is differentiable near `x`, has a local maximum at `x`, and
`Dg` is differentiable at `x` with derivative `H`, then `H h h ≤ 0` for every `h`.
-/

namespace L36

open Filter Topology Set

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- **Second-order necessary condition.** -/
theorem hess_nonpos_of_isLocalMax {g : E → ℝ} {g' : E → E →L[ℝ] ℝ} {H : E →L[ℝ] E →L[ℝ] ℝ} {x : E}
    (hmax : IsLocalMax g x) (hg : ∀ᶠ y in 𝓝 x, HasFDerivAt g (g' y) y) (hH : HasFDerivAt g' H x) (h : E) :
    H h h ≤ 0 := by
  by_contra hpos
  push Not at hpos
  -- one-variable restriction
  set φ : ℝ → ℝ := fun s => g (x + s • h) with hφ
  set ψ : ℝ → ℝ := fun s => g' (x + s • h) h with hψ
  have hline : Tendsto (fun s : ℝ => x + s • h) (𝓝 0) (𝓝 x) := by
    have : Continuous (fun s : ℝ => x + s • h) := by fun_prop
    simpa using this.tendsto 0
  have hφd : ∀ᶠ s in 𝓝 (0 : ℝ), HasDerivAt φ (ψ s) s := by
    filter_upwards [hline.eventually hg] with s hs
    have hl : HasDerivAt (fun s : ℝ => x + s • h) h s := by
      simpa using ((hasDerivAt_id s).smul_const h).const_add x
    exact hs.comp_hasDerivAt s hl
  have hg0 : g' x = 0 := hmax.hasFDerivAt_eq_zero (hg.self_of_nhds)
  have hψ0 : ψ 0 = 0 := by simp [hψ, hg0]
  -- ψ has derivative H h h at 0
  have hψd : HasDerivAt ψ (H h h) 0 := by
    have hl : HasDerivAt (fun s : ℝ => x + s • h) h 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).smul_const h).const_add x
    have h1 : HasFDerivAt g' H (x + (0 : ℝ) • h) := by simpa using hH
    have h2 := h1.comp_hasDerivAt (0 : ℝ) hl
    have h3 := h2.clm_apply (hasDerivAt_const (0 : ℝ) h)
    simpa [hψ] using h3
  -- so ψ > 0 on a right neighbourhood of 0
  have hslope := hψd.tendsto_slope_zero_right
  have hevpos : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < ψ s := by
    filter_upwards [hslope.eventually (lt_mem_nhds hpos), self_mem_nhdsWithin] with s hs hs0
    simp only [zero_add, hψ0, sub_zero, smul_eq_mul] at hs
    have hs0' : (0 : ℝ) < s := hs0
    have : 0 < s⁻¹ * ψ s := hs
    exact (pos_iff_pos_of_mul_pos this).1 (inv_pos.2 hs0')
  -- φ has a local max at 0
  have hφmax : ∀ᶠ s in 𝓝 (0 : ℝ), φ s ≤ φ 0 := by
    have := hline.eventually hmax
    filter_upwards [this] with s hs
    simpa [hφ] using hs
  -- pick δ with all three properties on (0, δ]
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff_ball.1 (hφd.and hφmax)
  obtain ⟨δ', hδ', hpos'⟩ : ∃ δ' > 0, ∀ s ∈ Ioo (0 : ℝ) δ', 0 < ψ s := by
    obtain ⟨u, hu, hsub⟩ := mem_nhdsGT_iff_exists_Ioo_subset.1 hevpos
    exact ⟨u, hu, fun s hs => hsub hs⟩
  set s0 := min (δ / 2) (δ' / 2) with hs0
  have hs0pos : 0 < s0 := lt_min (half_pos hδ) (half_pos hδ')
  have hmem : ∀ s ∈ Icc (0 : ℝ) s0, s ∈ Metric.ball (0 : ℝ) δ := fun s hs => by
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_nonneg hs.1]
    linarith [min_le_left (δ / 2) (δ' / 2), hs.2]
  obtain ⟨c, hc, hcd⟩ := exists_hasDerivAt_eq_slope φ ψ hs0pos
    (fun s hs => (hball s (hmem s hs)).1.continuousAt.continuousWithinAt)
    (fun s hs => (hball s (hmem s (Ioo_subset_Icc_self hs))).1)
  have hψc : 0 < ψ c := hpos' c ⟨hc.1, lt_of_lt_of_le hc.2 (min_le_right _ _ |>.trans (by linarith))⟩
  have hle := (hball s0 (hmem s0 ⟨hs0pos.le, le_rfl⟩)).2
  rw [hcd, lt_div_iff₀ (by linarith)] at hψc
  linarith

end L36
