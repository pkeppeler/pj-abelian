import L36StepD.Eilenberg
import L36StepD.C1Glue

/-!
# A8. Regularity part of Theorem I: C¹ and locally Lipschitz gradient from a piece decomposition

L9 NOTES 4.0, proof of Theorem I: "P5 and Lemma R (any two directions) with P4 and P2 give u* in C^{1,1}_loc on the
open quadrant." PROOF.md 4.1 steps 1-2.

Setting: the plane `P2 = Fin 2 → ℝ` (L35's `P2`, sup norm), the coordinate directions `e₀ = (1, 0)`, `e₁ = (0, 1)`
(since A3 gives countability on a.e. line in *every* direction for a countable union of Lipschitz curves, the
NOTES' choice of steep directions is not needed).

`regularity`: hypotheses
* `Ω` open; `u`, `G` continuous on `Ω` (`G` is the candidate gradient, assembled piecewise: P2);
* pieces `D i ⊆ Ω` open, `u` has derivative `G x` at every point of every piece;
* (P4 + Lemma R (i)) for each compact `K ⊆ Ω` a constant `C` with `‖G x - G y‖ ≤ C ‖x - y‖` whenever the segment
  `[x, y]` lies in one piece and in `K`;
* (P5) `Ω \ ⋃ D i` is covered by countably many Lipschitz curves `γ n : [0, 1] → P2`.
Conclusions: `u` has derivative `G x` at every `x ∈ Ω`, and `G` is Lipschitz on a neighbourhood of each point
(`Du` locally Lipschitz, i.e. `u ∈ C^{1,1}_loc(Ω)`).
-/

namespace L36

open Set Filter Topology MeasureTheory
open scoped NNReal

/-- The plane (L35's `P2 = ViscositySolns.Point 2`). -/
abbrev P2 : Type := Fin 2 → ℝ

/-- Unit coordinate vectors. -/
def e₀ : P2 := Pi.single 0 1
def e₁ : P2 := Pi.single 1 1

lemma pg_apply (x : P2) (a b : ℝ) : pg x e₀ e₁ a b = fun i => if i = 0 then x 0 + a else x 1 + b := by
  funext i; fin_cases i <;> simp [pg, e₀, e₁]

lemma pg_apply0 (x : P2) (a b : ℝ) : pg x e₀ e₁ a b 0 = x 0 + a := by simp [pg_apply]
lemma pg_apply1 (x : P2) (a b : ℝ) : pg x e₀ e₁ a b 1 = x 1 + b := by simp [pg_apply]

lemma norm_e₀ : ‖e₀‖ = 1 := by rw [e₀, Pi.norm_single, norm_one]
lemma norm_e₁ : ‖e₁‖ = 1 := by rw [e₁, Pi.norm_single, norm_one]

/-- Every vector is `h 0 • e₀ + h 1 • e₁`, with `|h 0| + |h 1| ≤ 2 ‖h‖`. -/
lemma coord_decomp (h : P2) : h = h 0 • e₀ + h 1 • e₁ ∧ |h 0| + |h 1| ≤ 2 * ‖h‖ := by
  refine ⟨?_, ?_⟩
  · funext i; fin_cases i <;> simp [e₀, e₁]
  · have h0 : |h 0| ≤ ‖h‖ := by simpa using norm_le_pi_norm h 0
    have h1 : |h 1| ≤ ‖h‖ := by simpa using norm_le_pi_norm h 1
    linarith

/-- The square `Pgram x e₀ e₁ r` is the closed sup-norm ball. -/
lemma pgram_eq_closedBall (x : P2) {r : ℝ} (hr : 0 ≤ r) : Pgram x e₀ e₁ r = Metric.closedBall x r := by
  ext z
  constructor
  · rintro ⟨⟨a, b⟩, ⟨ha, hb⟩, rfl⟩
    rw [Metric.mem_closedBall, dist_pi_le_iff hr]
    intro i; fin_cases i
    · simp [pg_apply0, Real.dist_eq, abs_le]; constructor <;> linarith [ha.1, ha.2]
    · simp [pg_apply1, Real.dist_eq, abs_le]; constructor <;> linarith [hb.1, hb.2]
  · intro hz
    rw [Metric.mem_closedBall, dist_pi_le_iff hr] at hz
    refine ⟨(z 0 - x 0, z 1 - x 1), ⟨?_, ?_⟩, ?_⟩
    · have := hz 0; rw [Real.dist_eq, abs_le] at this; constructor <;> linarith [this.1, this.2]
    · have := hz 1; rw [Real.dist_eq, abs_le] at this; constructor <;> linarith [this.1, this.2]
    · funext i; fin_cases i <;> simp [pg_apply]

/-- A.e. line of either family meets a countable union of Lipschitz curves countably (A3 for the square). -/
lemma lines_of_curves {N : Set P2} (γ : ℕ → ℝ → P2) (L : ℕ → ℝ≥0)
    (hγ : ∀ n, LipschitzOnWith (L n) (γ n) (Icc 0 1)) (hN : N ⊆ ⋃ n, γ n '' Icc 0 1) (x : P2) (r : ℝ) :
    (∀ᵐ b ∂(volume.restrict (Icc (-r) r)), {a ∈ Icc (-r) r | pg x e₀ e₁ a b ∈ N}.Countable) ∧
    (∀ᵐ a ∂(volume.restrict (Icc (-r) r)), {b ∈ Icc (-r) r | pg x e₀ e₁ a b ∈ N}.Countable) := by
  have hcoordLip : ∀ i : Fin 2, LipschitzWith 1 (fun z : P2 => z i - x i) := fun i =>
    LipschitzWith.of_dist_le_mul fun z w => by
      rw [NNReal.coe_one, one_mul, Real.dist_eq, sub_sub_sub_cancel_right, ← Real.dist_eq]
      exact dist_le_pi_dist z w i
  have hc1 := hcoordLip 1
  have hc0 := hcoordLip 0
  refine ⟨ae_countable_line_restrict γ L hγ hN hc1 (line := fun a b => pg x e₀ e₁ a b)
    (fun a b => by simp [pg_apply1]) (fun b a a' h => ?_) _, ?_⟩
  · have := congrFun h 0; simp [pg_apply0] at this; exact this
  · have := ae_countable_line_restrict γ L hγ hN hc0 (line := fun b a => pg x e₀ e₁ a b)
      (fun b a => by simp [pg_apply0]) (fun a b b' h => by
        have := congrFun h 1; simp [pg_apply1] at this; exact this) (Icc (-r) r)
    exact this

/-- A Lipschitz curve is Lebesgue-null in the plane (`dimH ≤ 1 < 2`). -/
lemma volume_curve_eq_zero {γ : ℝ → P2} {L : ℝ≥0} (hγ : LipschitzOnWith L γ (Icc 0 1)) :
    volume (γ '' Icc 0 1) = 0 := by
  have h1 : dimH (γ '' Icc 0 1) ≤ ((1 : ℝ≥0) : ENNReal) :=
    dimH_le_of_hausdorffMeasure_ne_top (by simpa using hausdorff_one_image_ne_top hγ)
  have h2 : dimH (γ '' Icc 0 1) < ((2 : ℝ≥0) : ENNReal) := h1.trans_lt (by norm_num)
  have h3 := hausdorffMeasure_of_dimH_lt h2
  have hpi : (μH[((Fintype.card (Fin 2) : ℕ) : ℝ)] : Measure P2) = volume := hausdorffMeasure_pi_real
  simp only [Fintype.card_fin, Nat.cast_ofNat] at hpi
  rw [← hpi]
  simpa using h3

/-- **The residual is null** (PROOF.md N0 for the curve part): a.e. point of `Ω` lies in a piece. -/
theorem ae_mem_pieces {Ω : Set P2} {ι : Type*} (D : ι → Set P2)
    (γ : ℕ → ℝ → P2) (L : ℕ → ℝ≥0) (hγ : ∀ n, LipschitzOnWith (L n) (γ n) (Icc 0 1))
    (hN : Ω \ ⋃ i, D i ⊆ ⋃ n, γ n '' Icc 0 1) :
    ∀ᵐ x ∂(volume : Measure P2), x ∈ Ω → ∃ i, x ∈ D i := by
  have hnull : volume (⋃ n, γ n '' Icc 0 1) = 0 := measure_iUnion_null fun n => volume_curve_eq_zero (hγ n)
  have : ∀ᵐ x ∂(volume : Measure P2), x ∉ ⋃ n, γ n '' Icc 0 1 := measure_eq_zero_iff_ae_notMem.1 hnull
  filter_upwards [this] with x hx hxΩ
  by_contra h
  push Not at h
  exact hx (hN ⟨hxΩ, by simpa using h⟩)

/-- **A8: regularity part of Theorem I.** -/
theorem regularity {Ω : Set P2} (hΩ : IsOpen Ω) {u : P2 → ℝ} {G : P2 → P2 →L[ℝ] ℝ}
    (hu : ContinuousOn u Ω) (hG : ContinuousOn G Ω) {ι : Type*} (D : ι → Set P2) (hDo : ∀ i, IsOpen (D i))
    (hDΩ : ∀ i, D i ⊆ Ω) (hpiece : ∀ i, ∀ x ∈ D i, HasFDerivAt u (G x) x)
    (hlip : ∀ K ⊆ Ω, IsCompact K → ∃ C, 0 ≤ C ∧
      ∀ i x y, segment ℝ x y ⊆ D i ∩ K → ‖G x - G y‖ ≤ C * ‖x - y‖)
    (γ : ℕ → ℝ → P2) (L : ℕ → ℝ≥0) (hγ : ∀ n, LipschitzOnWith (L n) (γ n) (Icc 0 1))
    (hN : Ω \ ⋃ i, D i ⊆ ⋃ n, γ n '' Icc 0 1) :
    (∀ x ∈ Ω, HasFDerivAt u (G x) x) ∧
      (∀ x ∈ Ω, ∃ r > 0, ∃ C : ℝ≥0, LipschitzOnWith C G (Metric.closedBall x r)) := by
  set N := Ω \ ⋃ i, D i with hNdef
  -- a square of radius 2r around each point inside Ω
  have hsq : ∀ x ∈ Ω, ∃ r > 0, Metric.closedBall x (2 * r) ⊆ Ω := by
    intro x hx
    obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.1 hΩ x hx
    exact ⟨ε / 4, by positivity, (Metric.closedBall_subset_ball (by linarith)).trans hball⟩
  -- local data at x
  have local_ : ∀ x ∈ Ω, ∃ r > 0, ∃ C, 0 ≤ C ∧ Metric.closedBall x (2 * r) ⊆ Ω ∧
      (∀ z ∈ Pgram x e₀ e₁ r, z ∉ N → ∀ v ∈ ({e₀, e₁} : Set P2), ∀ ε > 0,
        ∀ᶠ s in 𝓝[>] (0 : ℝ), ‖G (z + s • v) - G z‖ ≤ (C + ε) * s) := by
    intro x hx
    obtain ⟨r, hr, hsub⟩ := hsq x hx
    obtain ⟨C, hC, hCl⟩ := hlip (Metric.closedBall x (2 * r)) hsub (isCompact_closedBall x _)
    refine ⟨r, hr, C, hC, hsub, fun z hz hzN v hv ε hε => ?_⟩
    rw [pgram_eq_closedBall x hr.le] at hz
    have hzΩ : z ∈ Ω := hsub (Metric.closedBall_subset_closedBall (by linarith) hz)
    have hzD : z ∈ ⋃ i, D i := by by_contra h; exact hzN ⟨hzΩ, h⟩
    obtain ⟨i, hi⟩ := mem_iUnion.1 hzD
    have hK : Metric.closedBall x (2 * r) ∈ 𝓝 z := by
      refine Metric.closedBall_mem_nhds_of_mem ?_
      have : dist z x ≤ r := hz
      rw [Metric.mem_ball]; linarith
    have hv1 : ‖v‖ = 1 := by
      rcases hv with rfl | hv
      · exact norm_e₀
      · rw [mem_singleton_iff] at hv; rw [hv]; exact norm_e₁
    have := hloc_of_pieces (G := G) (hDo i) hK (v := v) hi hC (fun y w hyw => hCl i y w hyw) ε hε
    rw [hv1, mul_one] at this
    exact this
  have hlines := fun x r => lines_of_curves γ L hγ (N := N) hN x r
  constructor
  · intro x hx
    obtain ⟨r, hr, C, hC, hsub, -⟩ := local_ x hx
    have hP : Pgram x e₀ e₁ r ⊆ Ω := by
      rw [pgram_eq_closedBall x hr.le]
      exact (Metric.closedBall_subset_closedBall (by linarith)).trans hsub
    have hd : ∀ a ∈ Ioo (-r) r, ∀ b ∈ Ioo (-r) r, pg x e₀ e₁ a b ∉ N →
        HasFDerivAt u (G (pg x e₀ e₁ a b)) (pg x e₀ e₁ a b) := by
      intro a ha b hb hN'
      have hzΩ : pg x e₀ e₁ a b ∈ Ω := hP (pg_mem ⟨ha.1.le, ha.2.le⟩ ⟨hb.1.le, hb.2.le⟩)
      have hzD : pg x e₀ e₁ a b ∈ ⋃ i, D i := by by_contra h; exact hN' ⟨hzΩ, h⟩
      obtain ⟨i, hi⟩ := mem_iUnion.1 hzD
      exact hpiece i _ hi
    obtain ⟨hlE, hlF⟩ := hlines x r
    refine hasFDerivAt_of_off_thin hr (hu.mono hP) (hG.mono hP) hd hlE hlF norm_e₀.le norm_e₁.le
      (by norm_num : (0 : ℝ) ≤ 2) fun h => ⟨h 0, h 1, (coord_decomp h).1, (coord_decomp h).2⟩
  · intro x hx
    obtain ⟨r, hr, C, hC, hsub, hloc⟩ := local_ x hx
    have hP : Pgram x e₀ e₁ r ⊆ Ω := by
      rw [pgram_eq_closedBall x hr.le]
      exact (Metric.closedBall_subset_closedBall (by linarith)).trans hsub
    obtain ⟨hlE, hlF⟩ := hlines x r
    refine ⟨r, hr, ⟨2 * C, by positivity⟩, LipschitzOnWith.of_dist_le_mul fun z hz w hw => ?_⟩
    rw [← pgram_eq_closedBall x hr.le] at hz hw
    obtain ⟨⟨a, b⟩, ⟨ha, hb⟩, rfl⟩ := hz
    obtain ⟨⟨a', b'⟩, ⟨ha', hb'⟩, rfl⟩ := hw
    have hR := lemmaR_pg (G := G) hr hC (hG.mono hP) (N := N)
      (fun z hz hzN ε hε => hloc z hz hzN e₀ (by simp) ε hε)
      (fun z hz hzN ε hε => hloc z hz hzN e₁ (by simp) ε hε) hlE hlF ha hb ha' hb'
    rw [dist_eq_norm, dist_eq_norm]
    have hd := coord_decomp (pg x e₀ e₁ a b - pg x e₀ e₁ a' b')
    have h0 : (pg x e₀ e₁ a b - pg x e₀ e₁ a' b') 0 = a - a' := by simp [pg_apply0]
    have h1 : (pg x e₀ e₁ a b - pg x e₀ e₁ a' b') 1 = b - b' := by simp [pg_apply1]
    rw [h0, h1] at hd
    simp only at hR
    show ‖G (pg x e₀ e₁ a b) - G (pg x e₀ e₁ a' b')‖ ≤ 2 * C * ‖pg x e₀ e₁ a b - pg x e₀ e₁ a' b'‖
    nlinarith [mul_le_mul_of_nonneg_left hd.2 hC]

end L36
