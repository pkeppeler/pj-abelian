import L37LPS.Basic

/-!
# Auxiliary lemmas for LPS GAFA Prop. 2.8

* `volume_image_null`: a map Lipschitz on a volume-null subset of ℂ has a volume-null image
  (via `μHE[2] = volume` and the Lipschitz bound for `μH[2]`).
* `second_order_of_isLocalMin`: at a local minimum `y` of a function `w` that is differentiable near `y`,
  with `fderiv w` differentiable at `y` with derivative `W`, `W h h ≥ 0` for every `h`.
-/

namespace L37

open MeasureTheory Measure Filter Topology Metric Set

theorem volume_image_null {F : ℂ → ℂ} {K : NNReal} {A : Set ℂ} (hF : LipschitzOnWith K F A)
    (hA : volume A = 0) : volume (F '' A) = 0 := by
  have hv : (volume : Measure ℂ) = μHE[Module.finrank ℝ ℂ] :=
    (InnerProductSpace.euclideanHausdorffMeasure_eq_volume).symm
  rw [hv] at hA ⊢
  rw [euclideanHausdorffMeasure_def] at hA ⊢
  simp only [smul_apply, ENNReal.smul_def, smul_eq_mul, mul_eq_zero, ENNReal.coe_eq_zero] at hA ⊢
  rcases hA with h | h
  · exact Or.inl h
  · right
    have := hF.hausdorffMeasure_image_le (d := (Module.finrank ℝ ℂ : ℝ)) (by positivity)
    rw [h, mul_zero] at this
    exact nonpos_iff_eq_zero.mp this

/-- Second-order necessary condition at a local minimum. -/
theorem second_order_of_isLocalMin {w : ℂ → ℝ} {y : ℂ} {W : ℂ →L[ℝ] ℂ →L[ℝ] ℝ}
    (hd : ∀ᶠ x in 𝓝 y, DifferentiableAt ℝ w x) (hW : HasFDerivAt (fderiv ℝ w) W y)
    (hmin : IsLocalMin w y) (h : ℂ) : 0 ≤ W h h := by
  by_contra hneg
  push Not at hneg
  -- k t = (fderiv w (y + t h)) h, k 0 = 0, k'(0) = W h h < 0
  set k : ℝ → ℝ := fun t => fderiv ℝ w (y + t • h) h with hk
  have hpath : HasDerivAt (fun t : ℝ => y + t • h) h 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).smul_const h).const_add y
  have hk' : HasDerivAt k (W h h) 0 := by
    have hW0 : HasFDerivAt (fderiv ℝ w) W (y + (0 : ℝ) • h) := by simpa using hW
    have h1 : HasDerivAt (fun t : ℝ => fderiv ℝ w (y + t • h)) (W h) 0 :=
      hW0.comp_hasDerivAt (0 : ℝ) hpath
    exact ((ContinuousLinearMap.apply ℝ ℝ h).hasFDerivAt).comp_hasDerivAt (0 : ℝ) h1
  have hk0 : k 0 = 0 := by simp [hk, hmin.fderiv_eq_zero]
  -- eventually for t > 0, k t < 0
  have hslope := hk'.tendsto_slope_zero_right
  have hev : ∀ᶠ t in 𝓝[>] (0 : ℝ), k t < 0 := by
    have : ∀ᶠ t in 𝓝[>] (0 : ℝ), t⁻¹ • (k (0 + t) - k 0) < 0 :=
      hslope (Iio_mem_nhds hneg)
    filter_upwards [this, self_mem_nhdsWithin] with t ht htpos
    simp only [zero_add, hk0, sub_zero, smul_eq_mul] at ht
    have htp : (0 : ℝ) < t := htpos
    by_contra hc
    push Not at hc
    have : 0 ≤ t⁻¹ * k t := mul_nonneg (inv_nonneg.mpr htp.le) hc
    linarith
  -- the line t ↦ y + t h stays where w is differentiable and ≥ w y
  have hline : Tendsto (fun t : ℝ => y + t • h) (𝓝 0) (𝓝 y) := by
    have := hpath.continuousAt.tendsto; simpa using this
  have hdl : ∀ᶠ t in 𝓝 (0 : ℝ), DifferentiableAt ℝ w (y + t • h) := hline.eventually hd
  have hml : ∀ᶠ t in 𝓝 (0 : ℝ), w y ≤ w (y + t • h) := hline.eventually hmin
  obtain ⟨a, ha, hall⟩ : ∃ a > 0, ∀ t ∈ Ioo (0 : ℝ) a, k t < 0 := by
    rcases (mem_nhdsGT_iff_exists_Ioo_subset).mp hev with ⟨a, ha, hsub⟩
    exact ⟨a, ha, fun t ht => hsub ht⟩
  obtain ⟨b, hb, hball⟩ := Metric.eventually_nhds_iff_ball.mp (hdl.and hml)
  set t1 : ℝ := min (a / 2) (b / 2)
  have ht1 : 0 < t1 := lt_min (half_pos ha) (half_pos hb)
  have hin : ∀ t ∈ Icc (0 : ℝ) t1, DifferentiableAt ℝ w (y + t • h) ∧ w y ≤ w (y + t • h) := by
    intro t ht
    apply hball
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_nonneg ht.1]
    exact lt_of_le_of_lt ht.2 (lt_of_le_of_lt (min_le_right _ _) (half_lt_self hb))
  -- g t = w (y + t h) is strictly decreasing on [0, t1]
  set g : ℝ → ℝ := fun t => w (y + t • h)
  have hg' : ∀ t ∈ Icc (0 : ℝ) t1, HasDerivAt g (k t) t := by
    intro t ht
    have hp : HasDerivAt (fun s : ℝ => y + s • h) h t := by
      simpa using ((hasDerivAt_id t).smul_const h).const_add y
    exact (hin t ht).1.hasFDerivAt.comp_hasDerivAt t hp
  have hanti : StrictAntiOn g (Icc 0 t1) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc 0 t1)
    · intro t ht; exact (hg' t ht).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      rw [(hg' t (Ioo_subset_Icc_self ht)).deriv]
      exact hall t ⟨ht.1, lt_of_lt_of_le ht.2 (le_trans (min_le_left _ _) (half_le_self ha.le))⟩
  have hlt : g t1 < g 0 := hanti ⟨le_refl 0, ht1.le⟩ ⟨ht1.le, le_refl t1⟩ ht1
  have hge := (hin t1 ⟨ht1.le, le_refl t1⟩).2
  simp only [g, zero_smul, add_zero] at hlt
  linarith

end L37
