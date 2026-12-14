import L33Topology.Theta

/-!
# Radial control of a C¹ arc at its initial point

For an arc `γ` from `a`, differentiable on `[0, δ)` with derivative continuous at `0` and
`γ'(0) ≠ 0`: for every `α > 0` there is `r > 0` such that
* (window) every point `z ≠ a` of the arc with `‖z - a‖ < r` has `|arg ((z - a) / γ'(0))| < α`;
* (one crossing) every circle `‖z - a‖ = ρ`, `0 < ρ < r`, meets the arc in exactly one point.
-/

open Set Function Filter Topology Complex

namespace L33

/-- Two vectors close to `v ≠ 0` have positive real inner product. -/
theorem inner_pos_of_near {v A B : ℂ} (hv : v ≠ 0) (hA : ‖A - v‖ < ‖v‖ / 3)
    (hB : ‖B - v‖ < ‖v‖ / 3) : 0 < @inner ℝ ℂ _ A B := by
  have hvpos : 0 < ‖v‖ := norm_pos_iff.mpr hv
  have e : @inner ℝ ℂ _ A B =
      @inner ℝ ℂ _ v v + @inner ℝ ℂ _ (A - v) B + @inner ℝ ℂ _ v (B - v) := by
    simp only [inner_sub_left, inner_sub_right]; ring
  have h1 : |@inner ℝ ℂ _ (A - v) B| ≤ ‖A - v‖ * ‖B‖ := abs_real_inner_le_norm _ _
  have h2 : |@inner ℝ ℂ _ v (B - v)| ≤ ‖v‖ * ‖B - v‖ := abs_real_inner_le_norm _ _
  have h3 : @inner ℝ ℂ _ v v = ‖v‖ ^ 2 := real_inner_self_eq_norm_sq v
  have hBn : ‖B‖ ≤ ‖v‖ + ‖B - v‖ := by
    calc ‖B‖ = ‖v + (B - v)‖ := by ring_nf
      _ ≤ ‖v‖ + ‖B - v‖ := norm_add_le _ _
  have hAv := norm_nonneg (A - v)
  have hBv := norm_nonneg (B - v)
  have k1 : ‖A - v‖ * ‖B‖ ≤ ‖v‖ / 3 * (‖v‖ + ‖v‖ / 3) :=
    mul_le_mul hA.le (hBn.trans (by linarith)) (norm_nonneg _) (by positivity)
  have k2 : ‖v‖ * ‖B - v‖ ≤ ‖v‖ * (‖v‖ / 3) := mul_le_mul_of_nonneg_left hB.le hvpos.le
  rw [e, h3]
  nlinarith [abs_le.mp h1, abs_le.mp h2]

theorem radial_control {a b : ℂ} {γ : Path a b} (hγ : Injective γ) {γ' : ℝ → ℂ} {δ : ℝ}
    (hδ : 0 < δ) (hd0 : HasDerivWithinAt γ.extend (γ' 0) (Ici 0) 0)
    (hd : ∀ t ∈ Ioo 0 δ, HasDerivAt γ.extend (γ' t) t)
    (hc : ContinuousWithinAt γ' (Ioi 0) 0) (hv : γ' 0 ≠ 0) {α : ℝ} (hα : 0 < α) :
    ∃ r > 0, (∀ z ∈ range γ, z ≠ a → ‖z - a‖ < r → |arg ((z - a) / γ' 0)| < α) ∧
      (∀ ρ ∈ Ioo 0 r, ∃ z ∈ range γ, ‖z - a‖ = ρ) ∧
      (∀ z ∈ range γ, ∀ z' ∈ range γ, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z') := by
  set v := γ' 0 with hvdef
  set f : ℝ → ℂ := fun t => γ.extend t - a with hfdef
  have hvpos : 0 < ‖v‖ := norm_pos_iff.mpr hv
  -- A. the slope converges to `v`
  have hslope : Tendsto (fun t : ℝ => t⁻¹ • f t) (𝓝[>] 0) (𝓝 v) := by
    have := hasDerivWithinAt_iff_tendsto_slope.mp hd0
    have e : Ici (0 : ℝ) \ {0} = Ioi 0 := by
      ext t; simp [lt_iff_le_and_ne, eq_comm]
    rw [e] at this
    refine this.congr fun t => ?_
    simp [slope_def_module, hfdef]
  -- B. the direction converges to that of `v`
  have hdir : ∀ᶠ t in 𝓝[>] (0 : ℝ), |arg (f t / v)| < α := by
    have hq : Tendsto (fun t : ℝ => (t⁻¹ • f t) / v) (𝓝[>] 0) (𝓝 1) := by
      have := hslope.div_const v
      rwa [div_self hv] at this
    have harg : Tendsto (fun t : ℝ => arg ((t⁻¹ • f t) / v)) (𝓝[>] 0) (𝓝 0) := by
      have hcont := (continuousAt_arg (x := 1) (by simp [slitPlane])).tendsto.comp hq
      rw [arg_one] at hcont
      exact hcont
    have hev := harg.eventually (Metric.ball_mem_nhds (0 : ℝ) hα)
    filter_upwards [hev, self_mem_nhdsWithin] with t ht htpos
    have htpos' : (0 : ℝ) < t := htpos
    have e : (t⁻¹ • f t) / v = ((t⁻¹ : ℝ) : ℂ) * (f t / v) := by
      rw [Complex.real_smul, mul_div_assoc]
    simp only [Real.dist_eq, sub_zero] at ht
    rwa [e, arg_ofReal_mul (inv_pos.mpr htpos')] at ht
  -- C. the radial derivative is positive
  have hpos : ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < @inner ℝ ℂ _ (f t) (γ' t) := by
    have h1 := (Metric.tendsto_nhds.mp hslope) (‖v‖ / 3) (by positivity)
    have h2 := (Metric.tendsto_nhds.mp hc) (‖v‖ / 3) (by positivity)
    filter_upwards [h1, h2, self_mem_nhdsWithin] with t ht1 ht2 htpos
    have htpos' : (0 : ℝ) < t := htpos
    rw [dist_eq_norm] at ht1 ht2
    have hin := inner_pos_of_near hv ht1 ht2
    have e : f t = t • (t⁻¹ • f t) := by rw [smul_smul, mul_inv_cancel₀ htpos'.ne', one_smul]
    rw [e, real_inner_smul_left]
    exact mul_pos htpos' hin
  -- D. a common initial interval `(0, t₁]`
  obtain ⟨u, hu, hsub⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp (hdir.and hpos)
  set t₁ := min (u / 2) (min (δ / 2) (1 / 2)) with ht₁def
  have hu' : 0 < u := hu
  have ht₁pos : 0 < t₁ := lt_min (by linarith) (lt_min (by linarith) (by norm_num))
  have ht₁u : t₁ < u := by
    have := min_le_left (u / 2) (min (δ / 2) (1 / 2)); linarith [hu]
  have ht₁δ : t₁ < δ := by
    have := min_le_right (u / 2) (min (δ / 2) (1 / 2))
    have := min_le_left (δ / 2) (1 / 2 : ℝ); linarith
  have ht₁1 : t₁ < 1 := by
    have := min_le_right (u / 2) (min (δ / 2) (1 / 2))
    have := min_le_right (δ / 2) (1 / 2 : ℝ); linarith
  have hgood : ∀ t ∈ Ioc 0 t₁, |arg (f t / v)| < α ∧ 0 < @inner ℝ ℂ _ (f t) (γ' t) :=
    fun t ht => hsub ⟨ht.1, lt_of_le_of_lt ht.2 ht₁u⟩
  -- E. strict monotonicity of the squared radius on `[0, t₁]`
  set g : ℝ → ℝ := fun t => ‖f t‖ ^ 2 with hgdef
  have hgcont : Continuous g := ((γ.continuous_extend.sub continuous_const).norm).pow 2
  have hgmono : StrictMonoOn g (Icc 0 t₁) := by
    refine strictMonoOn_of_deriv_pos (convex_Icc 0 t₁) hgcont.continuousOn fun t ht => ?_
    rw [interior_Icc] at ht
    have hder : HasDerivAt g (2 * @inner ℝ ℂ _ (f t) (γ' t)) t :=
      ((hd t ⟨ht.1, ht.2.trans ht₁δ⟩).sub_const a).norm_sq
    rw [hder.deriv]
    exact mul_pos two_pos (hgood t ⟨ht.1, ht.2.le⟩).2
  -- F. the far part of the arc stays away from `a`
  obtain ⟨m, hm, hfar⟩ : ∃ m > 0, ∀ t : unitInterval, t₁ ≤ (t : ℝ) → m ≤ ‖γ t - a‖ := by
    have hK : IsCompact {t : unitInterval | t₁ ≤ (t : ℝ)} :=
      (isClosed_le continuous_const continuous_subtypeVal).isCompact
    have hne : ({t : unitInterval | t₁ ≤ (t : ℝ)}).Nonempty := ⟨1, by simp; exact ht₁1.le⟩
    obtain ⟨t₀, ht₀, hmin⟩ := hK.exists_isMinOn hne
      ((γ.continuous.sub continuous_const).norm.continuousOn)
    refine ⟨‖γ t₀ - a‖, ?_, fun t ht => hmin ht⟩
    refine norm_pos_iff.mpr (sub_ne_zero.mpr fun h => ?_)
    have : t₀ = 0 := hγ (h.trans γ.source.symm)
    have h0 : t₁ ≤ ((0 : unitInterval) : ℝ) := this ▸ ht₀
    simp at h0; linarith
  -- G. the radius
  have hft₁ : 0 < ‖f t₁‖ := by
    refine norm_pos_iff.mpr (sub_ne_zero.mpr fun h => ?_)
    rw [γ.extend_extends' ⟨t₁, ht₁pos.le, ht₁1.le⟩] at h
    have := congrArg Subtype.val (hγ (h.trans γ.source.symm))
    simp at this; linarith
  refine ⟨min m ‖f t₁‖, lt_min hm hft₁, ?_, ?_, ?_⟩
  all_goals
    have hnear : ∀ t : unitInterval, ‖γ t - a‖ < min m ‖f t₁‖ → (t : ℝ) < t₁ := by
      intro t ht
      by_contra h
      have := hfar t (not_lt.mp h)
      have := min_le_left m ‖f t₁‖
      linarith
    have hext : ∀ t : unitInterval, f t = γ t - a := fun t => by
      simp only [hfdef, γ.extend_extends']
  · rintro _ ⟨t, rfl⟩ hza hr
    have h1 := hnear t hr
    have h0 : 0 < (t : ℝ) := by
      refine lt_of_le_of_ne t.2.1 fun h => hza ?_
      have : t = 0 := Subtype.ext h.symm
      rw [this, γ.source]
    have := (hgood t ⟨h0, h1.le⟩).1
    rwa [hext] at this
  · rintro ρ ⟨hρ0, hρr⟩
    have hρf : ρ < ‖f t₁‖ := lt_of_lt_of_le hρr (min_le_right _ _)
    have hIVT := intermediate_value_Icc ht₁pos.le hgcont.continuousOn
    have hmem : ρ ^ 2 ∈ Icc (g 0) (g t₁) := by
      simp only [hgdef, hfdef, Path.extend_zero, sub_self, norm_zero]
      constructor
      · nlinarith [sq_nonneg ρ]
      · exact pow_le_pow_left₀ hρ0.le hρf.le 2
    obtain ⟨s, hs, hgs⟩ := hIVT hmem
    refine ⟨γ ⟨s, hs.1, hs.2.trans ht₁1.le⟩, mem_range_self _, ?_⟩
    rw [← hext]
    have : ‖f s‖ ^ 2 = ρ ^ 2 := hgs
    exact (pow_left_inj₀ (norm_nonneg _) hρ0.le two_ne_zero).mp this
  · rintro _ ⟨t, rfl⟩ _ ⟨t', rfl⟩ hr heq
    have h1 := hnear t hr
    have h2 := hnear t' (heq ▸ hr)
    have hg : g t = g t' := by
      simp only [hgdef, hext, heq]
    have := hgmono.injOn ⟨t.2.1, h1.le⟩ ⟨t'.2.1, h2.le⟩ hg
    rw [show t = t' from Subtype.ext this]

end L33
