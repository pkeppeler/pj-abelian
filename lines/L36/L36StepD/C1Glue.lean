import L36StepD.LemmaR

/-!
# A7. C¹ gluing: differentiability off a "thin" set plus a continuous candidate gradient gives C¹

Used for P2 of Theorem I (L9 NOTES 4.0; PROOF.md 4.2 rows P2a-P2w, L10 NOTES 2.4 "Du* extends continuously to the
seam", 3.2): u* is built piece by piece, each piece is smooth on its open patch, and the pieces' gradients fit
together into one continuous field `G` (C¹ matching at contacts, oscillation bounds at the seam and walls). What
remains is the step "then u* is C¹ with Du* = G everywhere", including at the points of the residual set N' (seam,
arcs, contact points). It holds when a.e. line in two independent directions meets N' countably (A3), by the
fundamental theorem of calculus off a countable set (Mathlib `integral_eq_of_hasDerivAt_off_countable`).

* `segment_ftc`: on every segment of the parallelogram parallel to `e` (and to `f`),
  `u (end) - u (start) = ∫ G(·) e`.
* `hasFDerivAt_of_off_thin`: `HasFDerivAt u (G p) p` at the centre `p`.
-/

namespace L36

open Set Filter Topology MeasureTheory intervalIntegral

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- Clamp to `[-r, r]`. -/
def clampR (r x : ℝ) : ℝ := max (-r) (min r x)

lemma clampR_mem {r : ℝ} (hr : 0 ≤ r) (x : ℝ) : clampR r x ∈ Icc (-r) r :=
  ⟨le_max_left _ _, max_le (by linarith) (min_le_left _ _)⟩

lemma clampR_eq {r x : ℝ} (hx : x ∈ Icc (-r) r) : clampR r x = x := by
  unfold clampR; rw [min_eq_right hx.2, max_eq_right hx.1]

lemma continuous_clampR (r : ℝ) : Continuous (clampR r) := by unfold clampR; fun_prop

variable {u : V → ℝ} {G : V → V →L[ℝ] ℝ} {p e f : V} {r : ℝ}

/-- The clamped integrand: continuous on all of `ℝ²` when `G` is continuous on the parallelogram. -/
lemma continuous_clamped (hr : 0 ≤ r) (hG : ContinuousOn G (Pgram p e f r)) (v : V) :
    Continuous fun q : ℝ × ℝ => G (pg p e f (clampR r q.1) (clampR r q.2)) v := by
  have hm : Continuous fun q : ℝ × ℝ => pg p e f (clampR r q.1) (clampR r q.2) :=
    (continuous_pg p e f).comp ((continuous_clampR r).comp continuous_fst |>.prodMk
      ((continuous_clampR r).comp continuous_snd))
  have hGc : Continuous fun q : ℝ × ℝ => G (pg p e f (clampR r q.1) (clampR r q.2)) := by
    refine hG.comp_continuous hm fun q => pg_mem (clampR_mem hr _) (clampR_mem hr _)
  exact (ContinuousLinearMap.apply ℝ ℝ v).continuous.comp hGc

/-- **FTC along the `e`-segments**, every segment of the parallelogram. -/
theorem segment_ftc_e (hr : 0 < r) (hu : ContinuousOn u (Pgram p e f r)) (hG : ContinuousOn G (Pgram p e f r))
    {N : Set V}
    (hd : ∀ a ∈ Ioo (-r) r, ∀ b ∈ Ioo (-r) r, pg p e f a b ∉ N → HasFDerivAt u (G (pg p e f a b)) (pg p e f a b))
    (hline : ∀ᵐ b ∂(volume.restrict (Icc (-r) r)), {a ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    {b a₁ a₂ : ℝ} (hb : b ∈ Icc (-r) r) (ha₁ : a₁ ∈ Icc (-r) r) (ha₂ : a₂ ∈ Icc (-r) r) :
    u (pg p e f a₂ b) - u (pg p e f a₁ b) = ∫ a in a₁..a₂, G (pg p e f a b) e := by
  -- the clamped form of both sides, continuous in b
  set Φ : ℝ → ℝ := fun b => |u (pg p e f a₂ (clampR r b)) - u (pg p e f a₁ (clampR r b)) -
    ∫ a in a₁..a₂, G (pg p e f (clampR r a) (clampR r b)) e| with hΦ
  have hint_eq : ∀ b ∈ Icc (-r) r, (∫ a in a₁..a₂, G (pg p e f (clampR r a) (clampR r b)) e) =
      ∫ a in a₁..a₂, G (pg p e f a b) e := by
    intro b hb
    refine intervalIntegral.integral_congr fun a ha => ?_
    have haI : a ∈ Icc (-r) r := by
      rcases le_total a₁ a₂ with h | h
      · rw [uIcc_of_le h] at ha; exact ⟨le_trans ha₁.1 ha.1, le_trans ha.2 ha₂.2⟩
      · rw [uIcc_of_ge h] at ha; exact ⟨le_trans ha₂.1 ha.1, le_trans ha.2 ha₁.2⟩
    simp only [clampR_eq haI, clampR_eq hb]
  have hΦc : ContinuousOn Φ (Icc (-r) r) := by
    have h1 : Continuous fun b => u (pg p e f a₂ (clampR r b)) := by
      refine hu.comp_continuous ((continuous_pg p e f).comp (continuous_const.prodMk (continuous_clampR r)))
        fun b => pg_mem ha₂ (clampR_mem hr.le b)
    have h2 : Continuous fun b => u (pg p e f a₁ (clampR r b)) := by
      refine hu.comp_continuous ((continuous_pg p e f).comp (continuous_const.prodMk (continuous_clampR r)))
        fun b => pg_mem ha₁ (clampR_mem hr.le b)
    have h3 : Continuous fun b => ∫ a in a₁..a₂, G (pg p e f (clampR r a) (clampR r b)) e := by
      have hc := continuous_clamped hr.le hG e
      have : Continuous (Function.uncurry fun (b a : ℝ) => G (pg p e f (clampR r a) (clampR r b)) e) :=
        hc.comp continuous_swap
      exact continuous_parametric_intervalIntegral_of_continuous' this a₁ a₂
    exact ((h1.sub h2).sub h3).abs.continuousOn
  have hae : ∀ᵐ b ∂(volume.restrict (Icc (-r) r)), Φ b ≤ 0 := by
    filter_upwards [hline, ae_restrict_mem measurableSet_Icc, ae_restrict_of_ae (Measure.ae_ne volume r),
      ae_restrict_of_ae (Measure.ae_ne volume (-r))] with b hcnt hbI hbr hbr'
    have hbo : b ∈ Ioo (-r) r := ⟨lt_of_le_of_ne hbI.1 (Ne.symm hbr'), lt_of_le_of_ne hbI.2 hbr⟩
    simp only [hΦ]; rw [hint_eq b hbI, clampR_eq hbI]
    rw [abs_nonpos_iff, sub_eq_zero]
    have hsub : uIcc a₁ a₂ ⊆ Icc (-r) r := by
      rcases le_total a₁ a₂ with h | h
      · rw [uIcc_of_le h]; exact Icc_subset_Icc ha₁.1 ha₂.2
      · rw [uIcc_of_ge h]; exact Icc_subset_Icc ha₂.1 ha₁.2
    refine (integral_eq_of_hasDerivAt_off_countable (fun a => u (pg p e f a b))
      (fun a => G (pg p e f a b) e) hcnt ?_ ?_ ?_).symm
    · refine hu.comp ((continuous_pg p e f).comp (continuous_id.prodMk continuous_const)).continuousOn ?_
      intro a ha; exact pg_mem (hsub ha) hbI
    · intro a ha
      have haI : a ∈ Ioo (-r) r := by
        have := ha.1
        constructor
        · rcases le_total a₁ a₂ with h | h
          · have : a₁ < a := by simpa [min_eq_left h] using ha.1.1
            linarith [ha₁.1]
          · have : a₂ < a := by simpa [min_eq_right h] using ha.1.1
            linarith [ha₂.1]
        · rcases le_total a₁ a₂ with h | h
          · have : a < a₂ := by simpa [max_eq_right h] using ha.1.2
            linarith [ha₂.2]
          · have : a < a₁ := by simpa [max_eq_left h] using ha.1.2
            linarith [ha₁.2]
      have hnot : pg p e f a b ∉ N := fun hN => ha.2 ⟨⟨haI.1.le, haI.2.le⟩, hN⟩
      have hF := hd a haI b hbo hnot
      have hl : HasDerivAt (fun a : ℝ => pg p e f a b) e a := by
        have : HasDerivAt (fun a : ℝ => p + a • e + b • f) ((1 : ℝ) • e) a :=
          (((hasDerivAt_id a).smul_const e).const_add p).add_const (b • f)
        simpa [pg] using this
      exact hF.comp_hasDerivAt a hl
    · refine ContinuousOn.intervalIntegrable ?_
      have hc := continuous_clamped hr.le hG e
      refine (hc.comp (continuous_id.prodMk (continuous_const (y := b)))).continuousOn.congr ?_
      intro a ha
      simp only [Function.comp, id, clampR_eq (hsub ha), clampR_eq hbI]
  have := forall_of_ae_of_closed hr hΦc hae b hb
  simp only [hΦ] at this; rw [hint_eq b hb, clampR_eq hb] at this
  have h0 := abs_nonneg (u (pg p e f a₂ b) - u (pg p e f a₁ b) - ∫ a in a₁..a₂, G (pg p e f a b) e)
  linarith [abs_nonpos_iff.1 (le_antisymm this h0).le]

/-- **FTC along the `f`-segments** (the same with `e`, `f` exchanged). -/
theorem segment_ftc_f (hr : 0 < r) (hu : ContinuousOn u (Pgram p e f r)) (hG : ContinuousOn G (Pgram p e f r))
    {N : Set V}
    (hd : ∀ a ∈ Ioo (-r) r, ∀ b ∈ Ioo (-r) r, pg p e f a b ∉ N → HasFDerivAt u (G (pg p e f a b)) (pg p e f a b))
    (hline : ∀ᵐ a ∂(volume.restrict (Icc (-r) r)), {b ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    {a b₁ b₂ : ℝ} (ha : a ∈ Icc (-r) r) (hb₁ : b₁ ∈ Icc (-r) r) (hb₂ : b₂ ∈ Icc (-r) r) :
    u (pg p e f a b₂) - u (pg p e f a b₁) = ∫ b in b₁..b₂, G (pg p e f a b) f := by
  have hsw : ∀ a b, pg p e f a b = pg p f e b a := fun a b => by unfold pg; abel
  have hP : Pgram p e f r = Pgram p f e r := by
    ext x; constructor
    · rintro ⟨⟨a, b⟩, ⟨ha, hb⟩, rfl⟩; exact ⟨(b, a), ⟨hb, ha⟩, (hsw a b).symm⟩
    · rintro ⟨⟨a, b⟩, ⟨ha, hb⟩, rfl⟩; exact ⟨(b, a), ⟨hb, ha⟩, hsw b a⟩
  simp only [hsw a]
  rw [hP] at hu hG
  refine segment_ftc_e hr hu hG (N := N) (fun b hb a ha hN => ?_) ?_ ha hb₁ hb₂
  · rw [← hsw]; rw [← hsw] at hN; exact hd a ha b hb hN
  · simpa only [hsw] using hline

/-- **A7, C¹ gluing.** On a parallelogram around `p`: if `u` and the candidate gradient `G` are continuous, `u` has
derivative `G` at every interior point off `N`, and a.e. line of both families meets `N` countably, then `u` has
derivative `G p` at the centre `p`. `hcoord` says that `e`, `f` span with a coordinate bound (for `ℝ²` with the
unit vectors, `K = 2`). -/
theorem hasFDerivAt_of_off_thin (hr : 0 < r) (hu : ContinuousOn u (Pgram p e f r))
    (hG : ContinuousOn G (Pgram p e f r)) {N : Set V}
    (hd : ∀ a ∈ Ioo (-r) r, ∀ b ∈ Ioo (-r) r, pg p e f a b ∉ N → HasFDerivAt u (G (pg p e f a b)) (pg p e f a b))
    (hlineE : ∀ᵐ b ∂(volume.restrict (Icc (-r) r)), {a ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    (hlineF : ∀ᵐ a ∂(volume.restrict (Icc (-r) r)), {b ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    (he : ‖e‖ ≤ 1) (hf : ‖f‖ ≤ 1)
    {K : ℝ} (hK : 0 ≤ K) (hcoord : ∀ h : V, ∃ a b : ℝ, h = a • e + b • f ∧ |a| + |b| ≤ K * ‖h‖) :
    HasFDerivAt u (G p) p := by
  rw [hasFDerivAt_iff_isLittleO_nhds_zero, Asymptotics.isLittleO_iff]
  intro c hc
  -- continuity of G at p inside the parallelogram, which is a neighbourhood in parameter space
  have hp0 : pg p e f 0 0 = p := by simp [pg]
  have hcont : ContinuousAt (fun q : ℝ × ℝ => G (pg p e f q.1 q.2)) (0, 0) := by
    have hc' := continuous_clamped hr.le hG
    have : ContinuousAt (fun q : ℝ × ℝ => G (pg p e f (clampR r q.1) (clampR r q.2))) (0, 0) := by
      have hm : Continuous fun q : ℝ × ℝ => pg p e f (clampR r q.1) (clampR r q.2) :=
        (continuous_pg p e f).comp ((continuous_clampR r).comp continuous_fst |>.prodMk
          ((continuous_clampR r).comp continuous_snd))
      refine (hG.comp_continuous hm fun q => pg_mem (clampR_mem hr.le _) (clampR_mem hr.le _)).continuousAt
    refine this.congr ?_
    have hnb : Icc (-r) r ×ˢ Icc (-r) r ∈ 𝓝 ((0 : ℝ), (0 : ℝ)) :=
      prod_mem_nhds (Icc_mem_nhds (by linarith) hr) (Icc_mem_nhds (by linarith) hr)
    filter_upwards [hnb] with q hq
    simp only [clampR_eq hq.1, clampR_eq hq.2]
  set ε := c / (K + 1) with hε
  have hεpos : 0 < ε := div_pos hc (by linarith)
  have hball := (Metric.continuousAt_iff.1 hcont) ε hεpos
  obtain ⟨δ, hδ, hδG⟩ := hball
  set ρ := min δ r with hρ
  have hρpos : 0 < ρ := lt_min hδ hr
  -- small h have small coordinates
  have hsmall : ∀ᶠ h in 𝓝 (0 : V), (K + 1) * ‖h‖ < ρ := by
    have : Tendsto (fun h : V => (K + 1) * ‖h‖) (𝓝 0) (𝓝 ((K + 1) * ‖(0 : V)‖)) :=
      (continuous_const.mul continuous_norm).tendsto 0
    rw [norm_zero, mul_zero] at this
    exact this.eventually (gt_mem_nhds hρpos)
  filter_upwards [hsmall] with h hh
  obtain ⟨a, b, rfl, hab⟩ := hcoord h
  have hn := norm_nonneg (a • e + b • f)
  have hKn : K * ‖a • e + b • f‖ ≤ (K + 1) * ‖a • e + b • f‖ := by nlinarith
  have hha : |a| < ρ := by linarith [abs_nonneg b]
  have hhb : |b| < ρ := by linarith [abs_nonneg a]
  have hρr : ρ ≤ r := min_le_right _ _
  have hρδ : ρ ≤ δ := min_le_left _ _
  have haI : a ∈ Icc (-r) r := ⟨by linarith [neg_abs_le a], by linarith [le_abs_self a]⟩
  have hbI : b ∈ Icc (-r) r := ⟨by linarith [neg_abs_le b], by linarith [le_abs_self b]⟩
  have h0I : (0 : ℝ) ∈ Icc (-r) r := ⟨by linarith, hr.le⟩
  -- u(p + a e + b f) - u(p) = ∫_0^a G(pg s 0) e + ∫_0^b G(pg a s) f
  have hsplit : u (p + (a • e + b • f)) - u p =
      (∫ s in (0 : ℝ)..a, G (pg p e f s 0) e) + ∫ s in (0 : ℝ)..b, G (pg p e f a s) f := by
    have h1 := segment_ftc_e hr hu hG hd hlineE h0I h0I haI
    have h2 := segment_ftc_f hr hu hG hd hlineF haI h0I hbI
    have e1 : pg p e f a b = p + (a • e + b • f) := by unfold pg; abel
    rw [← e1, show u p = u (pg p e f 0 0) by rw [hp0]]
    linarith
  -- each integrand is within ε of G p
  have hclose : ∀ x y : ℝ, |x| < ρ → |y| < ρ → ‖G (pg p e f x y) - G p‖ < ε := by
    intro x y hx hy
    have hd' : dist (x, y) ((0 : ℝ), (0 : ℝ)) < δ := by
      rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq, sub_zero, sub_zero]
      exact max_lt (by linarith) (by linarith)
    have := hδG hd'
    rwa [dist_eq_norm, hp0] at this
  have hlin : G p (a • e + b • f) = (∫ s in (0 : ℝ)..a, G p e) + ∫ s in (0 : ℝ)..b, G p f := by
    simp [map_add, map_smul, smul_eq_mul, mul_comm]
  have hint1 : ‖(∫ s in (0 : ℝ)..a, G (pg p e f s 0) e) - ∫ s in (0 : ℝ)..a, G p e‖ ≤ ε * ‖e‖ * |a - 0| := by
    rw [← intervalIntegral.integral_sub]
    · refine intervalIntegral.norm_integral_le_of_norm_le_const fun s hs => ?_
      have hs' : |s| < ρ := by
        have : |s| ≤ |a| := by
          rcases le_total 0 a with h | h
          · rw [uIoc_of_le h] at hs; exact abs_le.2 ⟨by linarith [hs.1, abs_nonneg a], by linarith [hs.2, le_abs_self a]⟩
          · rw [uIoc_of_ge h] at hs; exact abs_le.2 ⟨by linarith [hs.1, neg_abs_le a], by linarith [hs.2, abs_nonneg a]⟩
        linarith
      have := hclose s 0 hs' (by simpa using hρpos)
      rw [show ∀ (A B : V →L[ℝ] ℝ) (v : V), A v - B v = (A - B) v from fun _ _ _ => rfl]
      exact (ContinuousLinearMap.le_opNorm _ _).trans (mul_le_mul_of_nonneg_right this.le (norm_nonneg _))
    · exact (continuous_clamped hr.le hG e |>.comp (continuous_id.prodMk (continuous_const (y := (0 : ℝ))))).intervalIntegrable
        _ _ |>.congr (by
          intro s hs
          have : s ∈ Icc (-r) r := by
            rcases le_total 0 a with h | h
            · rw [uIoc_of_le h] at hs; exact ⟨by linarith [hs.1], by linarith [hs.2, haI.2]⟩
            · rw [uIoc_of_ge h] at hs; exact ⟨by linarith [hs.1, haI.1], by linarith [hs.2]⟩
          simp [Function.comp, clampR_eq this, clampR_eq h0I])
    · exact intervalIntegrable_const
  have hint2 : ‖(∫ s in (0 : ℝ)..b, G (pg p e f a s) f) - ∫ s in (0 : ℝ)..b, G p f‖ ≤ ε * ‖f‖ * |b - 0| := by
    rw [← intervalIntegral.integral_sub]
    · refine intervalIntegral.norm_integral_le_of_norm_le_const fun s hs => ?_
      have hs' : |s| < ρ := by
        have : |s| ≤ |b| := by
          rcases le_total 0 b with h | h
          · rw [uIoc_of_le h] at hs; exact abs_le.2 ⟨by linarith [hs.1, abs_nonneg b], by linarith [hs.2, le_abs_self b]⟩
          · rw [uIoc_of_ge h] at hs; exact abs_le.2 ⟨by linarith [hs.1, neg_abs_le b], by linarith [hs.2, abs_nonneg b]⟩
        linarith
      have := hclose a s hha hs'
      rw [show ∀ (A B : V →L[ℝ] ℝ) (v : V), A v - B v = (A - B) v from fun _ _ _ => rfl]
      exact (ContinuousLinearMap.le_opNorm _ _).trans (mul_le_mul_of_nonneg_right this.le (norm_nonneg _))
    · exact (continuous_clamped hr.le hG f |>.comp ((continuous_const (y := a)).prodMk continuous_id)).intervalIntegrable
        _ _ |>.congr (by
          intro s hs
          have : s ∈ Icc (-r) r := by
            rcases le_total 0 b with h | h
            · rw [uIoc_of_le h] at hs; exact ⟨by linarith [hs.1], by linarith [hs.2, hbI.2]⟩
            · rw [uIoc_of_ge h] at hs; exact ⟨by linarith [hs.1, hbI.1], by linarith [hs.2]⟩
          simp [Function.comp, clampR_eq this, clampR_eq haI])
    · exact intervalIntegrable_const
  have hsum : u (p + (a • e + b • f)) - u p - G p (a • e + b • f) =
      ((∫ s in (0 : ℝ)..a, G (pg p e f s 0) e) - ∫ s in (0 : ℝ)..a, G p e) +
      ((∫ s in (0 : ℝ)..b, G (pg p e f a s) f) - ∫ s in (0 : ℝ)..b, G p f) := by
    rw [hsplit, hlin]; ring
  rw [hsum]
  have hεK : ε * K ≤ c := by
    rw [hε, div_mul_eq_mul_div, div_le_iff₀ (by linarith)]; nlinarith
  calc _ ≤ ε * ‖e‖ * |a - 0| + ε * ‖f‖ * |b - 0| := (norm_add_le _ _).trans (add_le_add hint1 hint2)
    _ ≤ ε * (|a| + |b|) := by
        rw [sub_zero, sub_zero]
        nlinarith [mul_le_mul_of_nonneg_right he (abs_nonneg a), mul_le_mul_of_nonneg_right hf (abs_nonneg b)]
    _ ≤ ε * (K * ‖a • e + b • f‖) := mul_le_mul_of_nonneg_left hab hεpos.le
    _ ≤ c * ‖a • e + b • f‖ := by
        rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right hεK (norm_nonneg _)

end L36
