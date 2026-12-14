import L37LPS.Prop28

/-!
# LPS GAFA Prop. 2.8: the proof

`prop28_key` is LPS's argument with `φ − (ε/2)|x − x₀|²` in place of their quadratic: the gradients `p` of the
tilted minimisers fill a ball, the map `y ↦ p(y)` is Lipschitz, so the set of minimisers has positive measure
and contains a point where `D²u` exists and lies in `G`; there `D²φ(y) − εI ≤ D²u(y)`.
-/

namespace L37

open MeasureTheory Measure Filter Topology Metric Set Complex Matrix

noncomputable section

theorem hessMat_isSymm {φ : ℂ → ℝ} (hφ : ContDiff ℝ 2 φ) (y : ℂ) : (hessMat φ y).IsSymm := by
  have hs := hφ.contDiffAt.isSymmSndFDerivAt (x := y) (by simp)
  refine Matrix.IsSymm.ext fun i j => ?_
  simp only [hessMat, bilinMat, Matrix.of_apply]
  exact hs _ _

theorem quad_sub_smul_one (B : Matrix (Fin 2) (Fin 2) ℝ) (ε : ℝ) (v : Fin 2 → ℝ) :
    v ⬝ᵥ ((B - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ)) *ᵥ v) =
      v ⬝ᵥ (B *ᵥ v) - ε * Lq (vecC v) (vecC v) := by
  rw [Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_sub, dotProduct_smul]
  simp [vecC, dotProduct, Fin.sum_univ_two]

theorem continuous_bilinMat : Continuous bilinMat := by
  refine continuous_pi fun i => continuous_pi fun j => ?_
  simp only [bilinMat, Matrix.of_apply]
  exact ((ContinuousLinearMap.apply ℝ ℝ (e2 j)).continuous.comp
    (ContinuousLinearMap.apply ℝ (ℂ →L[ℝ] ℝ) (e2 i)).continuous)

theorem continuous_hessMat {φ : ℂ → ℝ} (hφ : ContDiff ℝ 2 φ) : Continuous (hessMat φ) := by
  have h1 : ContDiff ℝ 1 (fderiv ℝ φ) := hφ.fderiv_right (by norm_num)
  exact continuous_bilinMat.comp (h1.continuous_fderiv (by norm_num))

/-- Derivative of the tilted function `w p`. -/
theorem hasFDerivAt_tilt {u φ : ℂ → ℝ} {x₀ y p : ℂ} {ε : ℝ} (hu : DifferentiableAt ℝ u y)
    (hφ : DifferentiableAt ℝ φ y) :
    HasFDerivAt (fun x => u x - φ x + ε / 2 * Lq (x - x₀) (x - x₀) - Lq p (x - x₀))
      (fderiv ℝ u y - fderiv ℝ φ y + (ε • Lq) (y - x₀) - Lq p) y := by
  have hs : HasFDerivAt (fun x : ℂ => x - x₀) (ContinuousLinearMap.id ℝ ℂ) y :=
    (hasFDerivAt_id y).sub_const x₀
  have hq : HasFDerivAt (fun x : ℂ => ε / 2 * Lq (x - x₀) (x - x₀)) ((ε • Lq) (y - x₀)) y := by
    have h2 := (Lq.hasFDerivAt_of_bilinear hs hs : HasFDerivAt _ _ y).const_mul (ε / 2)
    convert h2 using 1
    ext h
    simp [Lq_apply]
    ring
  have hl : HasFDerivAt (fun x : ℂ => Lq p (x - x₀)) (Lq p) y := (Lq p).hasFDerivAt.comp y hs
  exact ((hu.hasFDerivAt.sub hφ.hasFDerivAt).add hq).sub hl

theorem prop28_key {G : Set (Matrix (Fin 2) (Fin 2) ℝ)} (hGd : DownClosed G)
    {U : Set ℂ} (hU : IsOpen U) {u : ℂ → ℝ} (hdiff : DifferentiableOn ℝ u U)
    {K : NNReal} (hlip : LipschitzOnWith K (fderiv ℝ u) U)
    (hae : ∀ᵐ x ∂(volume : Measure ℂ), x ∈ U → DifferentiableAt ℝ (fderiv ℝ u) x ∧ hessMat u x ∈ G)
    {x₀ : ℂ} (hx₀ : x₀ ∈ U) {φ : ℂ → ℝ} (hφ : ContDiff ℝ 2 φ) (heq : φ x₀ = u x₀)
    (hle : ∀ᶠ x in 𝓝 x₀, φ x ≤ u x) {ε : ℝ} (hε : 0 < ε) {r : ℝ} (hr : 0 < r) :
    ∃ y ∈ ball x₀ r, hessMat φ y - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∈ G := by
  have hφ1 : ContDiff ℝ 1 (fderiv ℝ φ) := hφ.fderiv_right (by norm_num)
  have hφd : Differentiable ℝ φ := hφ.differentiable (by norm_num)
  obtain ⟨Kφ, t, ht, hlipφ⟩ := hφ1.contDiffAt (x := x₀) |>.exists_lipschitzOnWith
  have hnhds : U ∩ t ∩ {x | φ x ≤ u x} ∈ 𝓝 x₀ := inter_mem (inter_mem (hU.mem_nhds hx₀) ht) hle
  obtain ⟨ρ1, hρ1, hsub⟩ := Metric.mem_nhds_iff.mp hnhds
  set ρ : ℝ := min (ρ1 / 2) (r / 2) with hρdef
  have hρ : 0 < ρ := lt_min (half_pos hρ1) (half_pos hr)
  have hcb : closedBall x₀ ρ ⊆ U ∩ t ∩ {x | φ x ≤ u x} :=
    (closedBall_subset_ball (lt_of_le_of_lt (min_le_left _ _) (half_lt_self hρ1))).trans hsub
  have hbU : ball x₀ ρ ⊆ U := fun x hx => (hcb (ball_subset_closedBall hx)).1.1
  have hbt : ball x₀ ρ ⊆ t := fun x hx => (hcb (ball_subset_closedBall hx)).1.2
  -- the tilted functions
  set w : ℂ → ℂ → ℝ := fun p x => u x - φ x + ε / 2 * Lq (x - x₀) (x - x₀) - Lq p (x - x₀)
    with hw
  set δ : ℝ := ε * ρ / 2 with hδ
  have hδpos : 0 < δ := by positivity
  -- (1) minimisers lie in the open ball
  have hmin : ∀ p : ℂ, ‖p‖ < δ → ∃ y ∈ ball x₀ ρ, IsMinOn (w p) (closedBall x₀ ρ) y := by
    intro p hp
    have hcont : ContinuousOn (w p) (closedBall x₀ ρ) := by
      have hu : ContinuousOn u (closedBall x₀ ρ) :=
        hdiff.continuousOn.mono (fun x hx => (hcb hx).1.1)
      refine ((hu.sub hφd.continuous.continuousOn).add (continuousOn_const.mul ?_)).sub ?_
      · exact (Lq.continuous₂.comp ((continuous_id.sub continuous_const).prodMk
          (continuous_id.sub continuous_const))).continuousOn
      · exact ((Lq p).continuous.comp (continuous_id.sub continuous_const)).continuousOn
    obtain ⟨y, hy, hymin⟩ := (isCompact_closedBall x₀ ρ).exists_isMinOn
      ⟨x₀, mem_closedBall_self hρ.le⟩ hcont
    refine ⟨y, ?_, hymin⟩
    have hw0 : w p x₀ = 0 := by simp [hw, heq]
    have hwy : w p y ≤ 0 := hw0 ▸ hymin (mem_closedBall_self hρ.le)
    rw [mem_ball]
    by_contra hcon
    have hyd : dist y x₀ = ρ := le_antisymm (mem_closedBall.mp hy) (not_lt.mp hcon)
    have hn : ‖y - x₀‖ = ρ := by rw [← dist_eq_norm]; exact hyd
    have h1 : 0 ≤ u y - φ y := sub_nonneg.mpr (hcb hy).2
    have h2 : Lq (y - x₀) (y - x₀) = ρ ^ 2 := by rw [Lq_self, hn]
    have h3 : Lq p (y - x₀) ≤ ‖p‖ * ρ := by
      have := abs_Lq_le p (y - x₀); rw [hn] at this; exact (abs_le.mp this).2
    have h4 : ‖p‖ * ρ < δ * ρ := mul_lt_mul_of_pos_right hp hρ
    have : w p y = u y - φ y + ε / 2 * Lq (y - x₀) (y - x₀) - Lq p (y - x₀) := rfl
    rw [h2] at this
    nlinarith
  -- (2) the gradient map
  obtain ⟨Gm, hGm⟩ : ∃ Gm : ℂ → ℂ →L[ℝ] ℝ,
      Gm = fun y => fderiv ℝ u y - fderiv ℝ φ y + (ε • Lq) (y - x₀) := ⟨_, rfl⟩
  set Fm : ℂ → ℂ := fun y => ⟨Gm y 1, Gm y I⟩ with hFm
  have hderiv : ∀ p y, y ∈ ball x₀ ρ →
      HasFDerivAt (w p) (Gm y - Lq p) y := by
    intro p y hy
    rw [hGm]
    exact hasFDerivAt_tilt ((hdiff y (hbU hy)).differentiableAt (hU.mem_nhds (hbU hy))) (hφd y)
  have hFp : ∀ p y, y ∈ ball x₀ ρ → IsMinOn (w p) (closedBall x₀ ρ) y → Fm y = p := by
    intro p y hy hm
    have hloc : IsLocalMin (w p) y :=
      Filter.mem_of_superset (isOpen_ball.mem_nhds hy) (fun x hx => hm (ball_subset_closedBall hx))
    have h0 := hloc.hasFDerivAt_eq_zero (hderiv p y hy)
    have hG : Gm y = Lq p := sub_eq_zero.mp h0
    apply Complex.ext
    · simp only [hFm, hG, Lq_apply, Complex.one_re, Complex.one_im]; ring
    · simp only [hFm, hG, Lq_apply, Complex.I_re, Complex.I_im]; ring
  -- (3) Fm is Lipschitz on the ball
  have hGlip : LipschitzOnWith (K + Kφ + ‖ε • Lq‖₊) Gm (ball x₀ ρ) := by
    have a := (hlip.mono hbU).sub (hlipφ.mono hbt)
    have b : LipschitzWith ‖ε • Lq‖₊ (fun y : ℂ => (ε • Lq) (y - x₀)) := by
      refine LipschitzWith.of_dist_le_mul fun a b => ?_
      rw [dist_eq_norm, dist_eq_norm, ← map_sub, sub_sub_sub_cancel_right]
      exact (ε • Lq).le_opNorm (a - b)
    rw [hGm]
    exact a.add (b.lipschitzOnWith (s := ball x₀ ρ))
  have hFlip : LipschitzOnWith (2 * (K + Kφ + ‖ε • Lq‖₊)) Fm (ball x₀ ρ) := by
    refine LipschitzOnWith.of_dist_le_mul fun a ha b hb => ?_
    have hG := hGlip.dist_le_mul a ha b hb
    have e1 : |Gm a 1 - Gm b 1| ≤ dist (Gm a) (Gm b) := by
      have := (Gm a - Gm b).le_opNorm 1
      simp only [_root_.sub_apply, norm_one, mul_one,
        Real.norm_eq_abs] at this
      rwa [dist_eq_norm]
    have e2 : |Gm a I - Gm b I| ≤ dist (Gm a) (Gm b) := by
      have := (Gm a - Gm b).le_opNorm I
      simp only [_root_.sub_apply, Complex.norm_I, mul_one,
        Real.norm_eq_abs] at this
      rwa [dist_eq_norm]
    have e3 : dist (Fm a) (Fm b) ≤ |Gm a 1 - Gm b 1| + |Gm a I - Gm b I| := by
      rw [dist_eq_norm]
      have := Complex.norm_le_abs_re_add_abs_im (Fm a - Fm b)
      simpa [hFm] using this
    push_cast at hG ⊢
    linarith
  -- (4) a good minimiser exists
  set A : Set ℂ := {y | y ∈ ball x₀ ρ ∧ ∃ p : ℂ, ‖p‖ < δ ∧ IsMinOn (w p) (closedBall x₀ ρ) y}
  have hcover : ball (0 : ℂ) δ ⊆ Fm '' A := by
    intro p hp
    rw [mem_ball, dist_zero_right] at hp
    obtain ⟨y, hy, hm⟩ := hmin p hp
    exact ⟨y, ⟨hy, p, hp, hm⟩, hFp p y hy hm⟩
  have hgood : ∃ y ∈ A, DifferentiableAt ℝ (fderiv ℝ u) y ∧ hessMat u y ∈ G := by
    by_contra hno
    push Not at hno
    have hAN : A ⊆ {x | ¬ (x ∈ U → DifferentiableAt ℝ (fderiv ℝ u) x ∧ hessMat u x ∈ G)} := by
      intro y hy
      simp only [mem_ofPred_eq, not_imp]
      refine ⟨hbU hy.1, fun h => ?_⟩
      exact hno y hy h.1 h.2
    have hA0 : volume A = 0 := measure_mono_null hAN (ae_iff.mp hae)
    have hF0 : volume (Fm '' A) = 0 :=
      volume_image_null (hFlip.mono (fun y hy => hy.1)) hA0
    have := measure_mono_null hcover hF0
    exact (measure_ball_pos volume (0 : ℂ) hδpos).ne' this
  obtain ⟨y, ⟨hyb, p, hp, hm⟩, hyd, hyG⟩ := hgood
  -- (5) second-order condition at y
  have hloc : IsLocalMin (w p) y :=
    Filter.mem_of_superset (isOpen_ball.mem_nhds hyb) (fun x hx => hm (ball_subset_closedBall hx))
  have hdw : ∀ᶠ x in 𝓝 y, DifferentiableAt ℝ (w p) x :=
    Filter.mem_of_superset (isOpen_ball.mem_nhds hyb) (fun x hx => (hderiv p x hx).differentiableAt)
  have hfd : fderiv ℝ (w p) =ᶠ[𝓝 y]
      fun x => fderiv ℝ u x - fderiv ℝ φ x + (ε • Lq) (x - x₀) - Lq p := by
    refine Filter.mem_of_superset (isOpen_ball.mem_nhds hyb) (fun x hx => ?_)
    have := (hderiv p x hx).fderiv
    rw [hGm] at this
    exact this
  have hWd : HasFDerivAt (fderiv ℝ (w p))
      (fderiv ℝ (fderiv ℝ u) y - fderiv ℝ (fderiv ℝ φ) y + ε • Lq) y := by
    have h1 : HasFDerivAt (fderiv ℝ u) (fderiv ℝ (fderiv ℝ u) y) y := hyd.hasFDerivAt
    have h2 : HasFDerivAt (fderiv ℝ φ) (fderiv ℝ (fderiv ℝ φ) y) y :=
      ((hφ1.differentiable (by norm_num)) y).hasFDerivAt
    have h3 : HasFDerivAt (fun x : ℂ => (ε • Lq) (x - x₀)) (ε • Lq) y := by
      have := ((ε • Lq).hasFDerivAt).comp y ((hasFDerivAt_id y).sub_const x₀)
      rwa [ContinuousLinearMap.comp_id] at this
    exact (((h1.sub h2).add h3).sub_const (Lq p)).congr_of_eventuallyEq hfd
  have hsec := second_order_of_isLocalMin hdw hWd hloc
  -- (6) conclude
  refine ⟨y, ?_, ?_⟩
  · exact lt_of_lt_of_le hyb (le_trans (min_le_right _ _) (half_le_self hr.le))
  · apply hGd _ hyG
    · exact (hessMat_isSymm hφ y).sub (Matrix.isSymm_one.smul ε)
    · intro v
      rw [quad_sub_smul_one]
      simp only [hessMat, bilinMat_quad]
      have := hsec (vecC v)
      simp only [_root_.add_apply, _root_.sub_apply, _root_.smul_apply, smul_eq_mul] at this
      linarith

/-- **LPS GAFA Prop. 2.8, supersolution half.** -/
theorem prop28_super {G : Set (Matrix (Fin 2) (Fin 2) ℝ)} (hGc : IsClosed G) (hGd : DownClosed G)
    {U : Set ℂ} (hU : IsOpen U) {u : ℂ → ℝ} (hdiff : DifferentiableOn ℝ u U)
    {K : NNReal} (hlip : LipschitzOnWith K (fderiv ℝ u) U)
    (hae : ∀ᵐ x ∂(volume : Measure ℂ), x ∈ U → DifferentiableAt ℝ (fderiv ℝ u) x ∧ hessMat u x ∈ G) :
    ViscSuper G U u := by
  intro x₀ hx₀ φ hφ heq hle
  have hε : ∀ ε : ℝ, 0 < ε → hessMat φ x₀ - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∈ G := by
    intro ε hε
    by_contra hnot
    have hc : Continuous fun x => hessMat φ x - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ) :=
      (continuous_hessMat hφ).sub continuous_const
    have hn : (fun x => hessMat φ x - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ)) ⁻¹' Gᶜ ∈ 𝓝 x₀ :=
      hc.continuousAt.preimage_mem_nhds (hGc.isOpen_compl.mem_nhds hnot)
    obtain ⟨r, hr, hsub⟩ := Metric.mem_nhds_iff.mp hn
    obtain ⟨y, hy, hyG⟩ := prop28_key hGd hU hdiff hlip hae hx₀ hφ heq hle hε hr
    exact hsub hy hyG
  by_contra hnot
  have hc : Continuous fun ε : ℝ => hessMat φ x₀ - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ) :=
    continuous_const.sub (continuous_id.smul continuous_const)
  have hn : (fun ε : ℝ => hessMat φ x₀ - ε • (1 : Matrix (Fin 2) (Fin 2) ℝ)) ⁻¹' Gᶜ ∈ 𝓝 (0 : ℝ) :=
    hc.continuousAt.preimage_mem_nhds (by simpa using hGc.isOpen_compl.mem_nhds hnot)
  obtain ⟨r, hr, hsub⟩ := Metric.mem_nhds_iff.mp hn
  have : (r / 2 : ℝ) ∈ ball (0 : ℝ) r := by
    rw [mem_ball, Real.dist_eq, sub_zero, abs_of_pos (half_pos hr)]; exact half_lt_self hr
  exact hsub this (hε (r / 2) (half_pos hr))

theorem hessMat_neg (f : ℂ → ℝ) (x : ℂ) : hessMat (fun y => -f y) x = -hessMat f x := by
  have h1 : fderiv ℝ (fun y => -f y) = fun y => -fderiv ℝ f y := by
    funext y; exact fderiv_neg
  have h2 : fderiv ℝ (fun y => -fderiv ℝ f y) x = -fderiv ℝ (fderiv ℝ f) x := fderiv_neg
  ext i j
  simp [hessMat, bilinMat, h1, h2]

/-- **LPS GAFA Prop. 2.8, subsolution half.** -/
theorem prop28_sub {H : Set (Matrix (Fin 2) (Fin 2) ℝ)} (hHc : IsClosed H) (hHu : UpClosed H)
    {U : Set ℂ} (hU : IsOpen U) {u : ℂ → ℝ} (hdiff : DifferentiableOn ℝ u U)
    {K : NNReal} (hlip : LipschitzOnWith K (fderiv ℝ u) U)
    (hae : ∀ᵐ x ∂(volume : Measure ℂ), x ∈ U → DifferentiableAt ℝ (fderiv ℝ u) x ∧ hessMat u x ∈ H) :
    ViscSub H U u := by
  set G : Set (Matrix (Fin 2) (Fin 2) ℝ) := {A | -A ∈ H} with hG
  have hGc : IsClosed G := hHc.preimage continuous_neg
  have hGd : DownClosed G := by
    intro A hA B hB hBA
    refine hHu (-A) hA (-B) hB.neg fun v => ?_
    have := hBA v
    simp only [Matrix.neg_mulVec, dotProduct_neg]
    linarith
  have hfd : fderiv ℝ (fun y => -u y) = fun y => -fderiv ℝ u y := by
    funext y; exact fderiv_neg
  have hdiff' : DifferentiableOn ℝ (fun y => -u y) U := hdiff.neg
  have hlip' : LipschitzOnWith K (fderiv ℝ (fun y => -u y)) U := by
    rw [hfd]
    exact LipschitzOnWith.of_dist_le_mul fun a ha b hb => by
      rw [dist_neg_neg]; exact hlip.dist_le_mul a ha b hb
  have hae' : ∀ᵐ x ∂(volume : Measure ℂ), x ∈ U →
      DifferentiableAt ℝ (fderiv ℝ (fun y => -u y)) x ∧ hessMat (fun y => -u y) x ∈ G := by
    filter_upwards [hae] with x hx hxU
    obtain ⟨h1, h2⟩ := hx hxU
    refine ⟨?_, ?_⟩
    · rw [hfd]; exact h1.neg
    · rw [hG, mem_ofPred_eq, hessMat_neg, neg_neg]; exact h2
  have hsup := prop28_super hGc hGd hU hdiff' hlip' hae'
  intro x₀ hx₀ ψ hψ heq hle
  have := hsup x₀ hx₀ (fun y => -ψ y) hψ.neg (by simp [heq]) (by
    filter_upwards [hle] with x hx; linarith)
  rw [hG, mem_ofPred_eq, hessMat_neg, neg_neg] at this
  exact this

end

end L37
