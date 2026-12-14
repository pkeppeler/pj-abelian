import L33Topology.CuspSectors
import L33Topology.Arcs

/-!
# A satisfiability witness for `L33.theta_cusp`

The version of `theta_cusp` at 9cd76e5 had contradictory hypotheses (referee R30). This file shows
that the corrected hypotheses all hold for a concrete instance, and applies the theorem to it.

Instance (`a = 0`, `b = -1`):
* `arc σ` (`σ = ±1`): the parabola `s ↦ s + σ s² i` from `0` to `1 + σ i`, then the segments
  `1 + σ i → -1 + σ i → -1`. So `c₁ = arc 1`, `c₂ = arc (-1)`, tangent to `1` at `0`, on opposite
  sides of the real axis near `0`.
* `c`: the segment from `0` to `-1`, tangent to `-1`.
* The point `-1/2` of `c` is inside `c₁ ∪ c₂`: the open region
  `S = {-1 < re, |im| < 1, re·|re| < |im|}` is bounded, contains `-1/2`, and has frontier in
  `c₁ ∪ c₂` (TauCeti `subset_filledHull_of_frontier_subset`).
-/

open Set Function Filter Topology Complex TauCeti

namespace L33.CuspWitness

/-- The segment path. -/
noncomputable def seg (x y : ℂ) : Path x y where
  toFun t := x + ((t : ℝ) : ℂ) * (y - x)
  continuous_toFun := by fun_prop
  source' := by simp
  target' := by simp

theorem seg_apply (x y : ℂ) (t : unitInterval) : seg x y t = x + ((t : ℝ) : ℂ) * (y - x) := rfl

theorem seg_injective {x y : ℂ} (h : x ≠ y) : Injective (seg x y) := by
  intro s t hst
  simp only [seg_apply, add_right_inj] at hst
  have hyx : y - x ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  have := mul_right_cancel₀ hyx hst
  exact Subtype.ext (by exact_mod_cast this)

theorem mem_range_seg {x y z : ℂ} :
    z ∈ range (seg x y) ↔ ∃ t : ℝ, t ∈ Icc (0 : ℝ) 1 ∧ z = x + (t : ℂ) * (y - x) := by
  constructor
  · rintro ⟨t, rfl⟩; exact ⟨t, t.2, rfl⟩
  · rintro ⟨t, ht, rfl⟩; exact ⟨⟨t, ht⟩, rfl⟩

/-- The parabola piece. -/
noncomputable def par (σ : ℝ) : Path 0 (1 + (σ : ℂ) * I) where
  toFun t := ((t : ℝ) : ℂ) + ((σ * (t : ℝ) ^ 2 : ℝ) : ℂ) * I
  continuous_toFun := by fun_prop
  source' := by simp
  target' := by simp

theorem par_apply (σ : ℝ) (t : unitInterval) :
    par σ t = ((t : ℝ) : ℂ) + ((σ * (t : ℝ) ^ 2 : ℝ) : ℂ) * I := rfl

theorem par_re (σ : ℝ) (t : unitInterval) : (par σ t).re = t := by
  rw [par_apply]
  simp only [Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.I_im,
    Complex.ofReal_im]
  ring

theorem par_im (σ : ℝ) (t : unitInterval) : (par σ t).im = σ * (t : ℝ) ^ 2 := by
  rw [par_apply]
  simp only [Complex.add_im, Complex.ofReal_re, Complex.mul_im, Complex.I_re, Complex.I_im,
    Complex.ofReal_im]
  ring

theorem par_injective (σ : ℝ) : Injective (par σ) := by
  intro s t h
  have := congrArg Complex.re h
  rw [par_re, par_re] at this
  exact Subtype.ext this

/-- The arc `0 → 1 + σi → -1 + σi → -1`. -/
noncomputable def arc (σ : ℝ) : Path (0 : ℂ) (-1 : ℂ) :=
  ((par σ).trans (seg (1 + (σ : ℂ) * I) (-1 + (σ : ℂ) * I))).trans (seg (-1 + (σ : ℂ) * I) (-1))

/-- Membership in the arc, piece by piece. -/
theorem mem_arc {σ : ℝ} {z : ℂ} :
    z ∈ range (arc σ) ↔
      (∃ s : ℝ, s ∈ Icc (0 : ℝ) 1 ∧ z = (s : ℂ) + ((σ * s ^ 2 : ℝ) : ℂ) * I) ∨
      (∃ t : ℝ, t ∈ Icc (0 : ℝ) 1 ∧
        z = 1 + (σ : ℂ) * I + (t : ℂ) * (-1 + (σ : ℂ) * I - (1 + (σ : ℂ) * I))) ∨
      (∃ t : ℝ, t ∈ Icc (0 : ℝ) 1 ∧ z = -1 + (σ : ℂ) * I + (t : ℂ) * (-1 - (-1 + (σ : ℂ) * I))) := by
  rw [arc, Path.trans_range, Path.trans_range, mem_union, mem_union, mem_range_seg, mem_range_seg]
  constructor
  · rintro ((⟨t, rfl⟩ | h) | h)
    · exact Or.inl ⟨t, t.2, rfl⟩
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr h)
  · rintro (⟨s, hs, rfl⟩ | h | h)
    · exact Or.inl (Or.inl ⟨⟨s, hs⟩, rfl⟩)
    · exact Or.inl (Or.inr h)
    · exact Or.inr h

/-- Membership in the arc in coordinates. -/
theorem mem_arc_coords {σ : ℝ} {z : ℂ} :
    z ∈ range (arc σ) ↔
      (∃ s ∈ Icc (0 : ℝ) 1, z.re = s ∧ z.im = σ * s ^ 2) ∨
      (∃ t ∈ Icc (0 : ℝ) 1, z.re = 1 - 2 * t ∧ z.im = σ) ∨
      (∃ t ∈ Icc (0 : ℝ) 1, z.re = -1 ∧ z.im = σ * (1 - t)) := by
  rw [mem_arc]
  have key : ∀ (w : ℂ) (x y : ℝ), w = (x : ℂ) + (y : ℂ) * I ↔ w.re = x ∧ w.im = y := by
    intro w x y
    constructor
    · rintro rfl; simp
    · rintro ⟨h1, h2⟩; apply Complex.ext <;> simp [h1, h2]
  have e2 : ∀ t : ℝ, (1 + (σ : ℂ) * I + (t : ℂ) * (-1 + (σ : ℂ) * I - (1 + (σ : ℂ) * I))) =
      ((1 - 2 * t : ℝ) : ℂ) + (σ : ℂ) * I := by intro t; push_cast; ring
  have e3 : ∀ t : ℝ, (-1 + (σ : ℂ) * I + (t : ℂ) * (-1 - (-1 + (σ : ℂ) * I))) =
      ((-1 : ℝ) : ℂ) + ((σ * (1 - t) : ℝ) : ℂ) * I := by intro t; push_cast; ring
  simp only [e2, e3, key]

/-- Basic facts, for `σ = ±1`. -/
theorem arc_facts {σ : ℝ} (hσ : σ = 1 ∨ σ = -1) {z : ℂ} (hz : z ∈ range (arc σ)) :
    0 ≤ σ * z.im ∧ (z.im = 0 → z = 0 ∨ z = -1) ∧ -1 ≤ z.re ∧ z.re ≤ 1 ∧ |z.im| ≤ 1 ∧
      (‖z‖ < 1 / 2 → z ≠ 0 → 0 < σ * z.im) := by
  have hσ2 : σ * σ = 1 := by rcases hσ with rfl | rfl <;> norm_num
  have hσa : |σ| = 1 := by rcases hσ with rfl | rfl <;> norm_num
  have hre := Complex.abs_re_le_norm z
  have him := Complex.abs_im_le_norm z
  rw [mem_arc_coords] at hz
  rcases hz with ⟨s, ⟨hs0, hs1⟩, hre', him'⟩ | ⟨t, ⟨ht0, ht1⟩, hre', him'⟩ |
    ⟨t, ⟨ht0, ht1⟩, hre', him'⟩
  · refine ⟨by rw [him', ← mul_assoc, hσ2]; positivity, fun h0 => ?_, by linarith, by linarith,
      ?_, fun hn hz0 => ?_⟩
    · left
      have : s = 0 := by
        rw [h0] at him'
        have : σ * s ^ 2 = 0 := him'.symm
        rcases mul_eq_zero.mp this with h | h
        · rcases hσ with rfl | rfl <;> norm_num at h
        · exact pow_eq_zero_iff (by norm_num) |>.mp h
      apply Complex.ext <;> simp [hre', h0, this]
    · rw [him', abs_mul, hσa, one_mul, abs_of_nonneg (by positivity)]; nlinarith
    · rw [him', ← mul_assoc, hσ2, one_mul]
      have : s ≠ 0 := by
        intro h; apply hz0; apply Complex.ext <;> simp [hre', him', h]
      positivity
  · refine ⟨by rw [him', hσ2]; norm_num, fun h0 => ?_, by linarith, by linarith,
      by rw [him', hσa], fun hn _ => ?_⟩
    · rw [him'] at h0; rcases hσ with rfl | rfl <;> norm_num at h0
    · exfalso; rw [him', hσa] at him; linarith
  · refine ⟨by rw [him', ← mul_assoc, hσ2, one_mul]; linarith, fun h0 => ?_, by linarith,
      by linarith, ?_, fun hn _ => ?_⟩
    · right
      have : t = 1 := by
        rw [h0] at him'
        rcases mul_eq_zero.mp him'.symm with h | h
        · rcases hσ with rfl | rfl <;> norm_num at h
        · linarith
      apply Complex.ext <;> simp [hre', h0]
    · rw [him', abs_mul, hσa, one_mul, abs_of_nonneg (by linarith)]; linarith
    · exfalso; rw [hre'] at hre; norm_num at hre; linarith

theorem arc_injective {σ : ℝ} (hσ : σ = 1 ∨ σ = -1) : Injective (arc σ) := by
  have hσ0 : σ ≠ 0 := by rcases hσ with rfl | rfl <;> norm_num
  have n1 : (1 + (σ : ℂ) * I) ≠ (-1 + (σ : ℂ) * I) := by
    intro h; have := congrArg Complex.re h; simp at this; norm_num at this
  have n2 : (-1 + (σ : ℂ) * I) ≠ -1 := by
    intro h; have := congrArg Complex.im h; simp at this; exact hσ0 this
  refine L33.injective_trans (L33.injective_trans (par_injective σ) (seg_injective n1) ?_)
    (seg_injective n2) ?_
  · rintro z ⟨⟨u, rfl⟩, hz2⟩
    rw [mem_range_seg] at hz2
    obtain ⟨t, ht, ht'⟩ := hz2
    have him := congrArg Complex.im ht'
    rw [par_im] at him
    simp at him
    have hu : (u : ℝ) ^ 2 = 1 := by
      have : σ * ((u : ℝ) ^ 2 - 1) = 0 := by linarith
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hσ0
      · linarith
    have hu1 : (u : ℝ) = 1 := by nlinarith [u.2.1, u.2.2]
    have : u = 1 := Subtype.ext hu1
    rw [this, (par σ).target]; rfl
  · rintro z ⟨hz1, hz3⟩
    rw [Path.trans_range] at hz1
    rw [mem_range_seg] at hz3
    obtain ⟨t, ht, rfl⟩ := hz3
    rcases hz1 with ⟨u, hu⟩ | hz2
    · exfalso
      have := congrArg Complex.re hu
      rw [par_re] at this
      simp at this
      linarith [u.2.1]
    · rw [mem_range_seg] at hz2
      obtain ⟨t', ht', h⟩ := hz2
      have h1 := congrArg Complex.re h
      have h2 := congrArg Complex.im h
      simp at h1 h2
      have : t = 0 := h2.resolve_right hσ0
      simp [this]

/-- Near `0` the arc is the parabola at four times the speed. -/
theorem arc_extend_eq (σ : ℝ) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) (1 / 4)) :
    (arc σ).extend t = ((4 * t : ℝ) : ℂ) + ((σ * (4 * t) ^ 2 : ℝ) : ℂ) * I := by
  rw [Path.extend_extends' _ ⟨t, ht.1, by linarith [ht.2]⟩]
  simp only [arc, Path.trans_apply]
  split_ifs with h1 h2
  · rw [par_apply]
    push_cast
    ring
  · exfalso; apply h2; linarith [ht.2]
  · exfalso; apply h1; linarith [ht.2]

theorem arc_C1 (σ : ℝ) : C1Start (arc σ) 4 := by
  set g : ℝ → ℂ := fun t => ((4 * t : ℝ) : ℂ) + ((σ * (4 * t) ^ 2 : ℝ) : ℂ) * I with hg
  set g' : ℝ → ℂ := fun t => (4 : ℂ) + ((σ * (32 * t) : ℝ) : ℂ) * I with hg'
  have hder : ∀ t, HasDerivAt g (g' t) t := by
    intro t
    have h1 : HasDerivAt (fun t : ℝ => 4 * t) 4 t := by
      simpa using (hasDerivAt_id t).const_mul (4 : ℝ)
    have h2 : HasDerivAt (fun t : ℝ => σ * (4 * t) ^ 2) (σ * (32 * t)) t := by
      have := ((h1.pow 2).const_mul σ)
      convert this using 1
      push_cast; ring
    have := (h1.ofReal_comp).add ((h2.ofReal_comp).mul_const I)
    convert this using 1
  have heq : ∀ t ∈ Icc (0 : ℝ) (1 / 4), (arc σ).extend t = g t := fun t ht => arc_extend_eq σ ht
  refine ⟨g', 1 / 4, by norm_num, by simp [hg'], ?_, ?_, ?_⟩
  · have : g' 0 = 4 := by simp [hg']
    rw [← this]
    refine (hder 0).hasDerivWithinAt.congr_of_eventuallyEq ?_ (heq 0 ⟨le_rfl, by norm_num⟩)
    filter_upwards [Ico_mem_nhdsGE (show (0 : ℝ) < 1 / 4 by norm_num)] with u hu
    exact heq u ⟨hu.1, hu.2.le⟩
  · intro t ht
    refine (hder t).congr_of_eventuallyEq ?_
    filter_upwards [Ioo_mem_nhds ht.1 ht.2] with u hu
    exact heq u ⟨hu.1.le, hu.2.le⟩
  · exact (show Continuous g' by fun_prop).continuousWithinAt

/-- The chord `c = seg 0 (-1)`. -/
theorem seg_C1 : C1Start (seg (0 : ℂ) (-1)) (-1) := by
  set g : ℝ → ℂ := fun t => ((-t : ℝ) : ℂ) with hg
  have hder : ∀ t, HasDerivAt g (-1) t := by
    intro t
    have := (hasDerivAt_id t).neg.ofReal_comp
    simpa [hg] using this
  have heq : ∀ t ∈ Icc (0 : ℝ) 1, (seg (0 : ℂ) (-1)).extend t = g t := by
    intro t ht
    rw [Path.extend_extends' _ ⟨t, ht⟩, seg_apply]
    simp [hg]
  refine ⟨fun _ => -1, 1, by norm_num, rfl, ?_, ?_, continuousWithinAt_const⟩
  · refine (hder 0).hasDerivWithinAt.congr_of_eventuallyEq ?_ (heq 0 ⟨le_rfl, by norm_num⟩)
    filter_upwards [Ico_mem_nhdsGE (show (0 : ℝ) < 1 by norm_num)] with u hu
    exact heq u ⟨hu.1, hu.2.le⟩
  · intro t ht
    refine (hder t).congr_of_eventuallyEq ?_
    filter_upwards [Ioo_mem_nhds ht.1 ht.2] with u hu
    exact heq u ⟨hu.1.le, hu.2.le⟩

/-- The region bounded by `arc 1 ∪ arc (-1)`. -/
def S : Set ℂ := {z | -1 < z.re ∧ |z.im| < 1 ∧ z.re * |z.re| < |z.im|}

theorem isOpen_S : IsOpen S := by
  have : S = {z : ℂ | -1 < z.re} ∩ ({z : ℂ | |z.im| < 1} ∩ {z : ℂ | z.re * |z.re| < |z.im|}) := by
    ext z; simp [S]
  rw [this]
  exact (isOpen_lt continuous_const Complex.continuous_re).inter
    ((isOpen_lt (by fun_prop) continuous_const).inter (isOpen_lt (by fun_prop) (by fun_prop)))

theorem S_bounded : Bornology.IsBounded S := by
  refine (Metric.isBounded_closedBall (x := (0 : ℂ)) (r := 2)).subset fun z hz => ?_
  obtain ⟨h1, h2, h3⟩ := hz
  have hre : z.re < 1 := by
    by_contra h
    push Not at h
    have : z.re * |z.re| ≥ 1 := by rw [abs_of_nonneg (by linarith)]; nlinarith
    linarith
  rw [Metric.mem_closedBall, dist_zero_right]
  have := Complex.norm_le_abs_re_add_abs_im z
  have : |z.re| ≤ 1 := abs_le.mpr ⟨by linarith, hre.le⟩
  linarith

theorem frontier_S : frontier S ⊆ range (arc 1) ∪ range (arc (-1)) := by
  intro z hz
  rw [isOpen_S.frontier_eq] at hz
  obtain ⟨hcl, hnS⟩ := hz
  have hT : -1 ≤ z.re ∧ |z.im| ≤ 1 ∧ z.re * |z.re| ≤ |z.im| := by
    have hclosed : IsClosed {z : ℂ | -1 ≤ z.re ∧ |z.im| ≤ 1 ∧ z.re * |z.re| ≤ |z.im|} := by
      have : {z : ℂ | -1 ≤ z.re ∧ |z.im| ≤ 1 ∧ z.re * |z.re| ≤ |z.im|} =
          {z : ℂ | -1 ≤ z.re} ∩ ({z : ℂ | |z.im| ≤ 1} ∩ {z : ℂ | z.re * |z.re| ≤ |z.im|}) := by
        ext z; simp
      rw [this]
      exact (isClosed_le continuous_const Complex.continuous_re).inter
        ((isClosed_le (by fun_prop) continuous_const).inter (isClosed_le (by fun_prop) (by fun_prop)))
    exact closure_minimal (fun w hw => by obtain ⟨a, b, c⟩ := hw; exact ⟨a.le, b.le, c.le⟩) hclosed hcl
  obtain ⟨t1, t2, t3⟩ := hT
  have hre1 : z.re ≤ 1 := by
    by_contra h
    push Not at h
    have : z.re * |z.re| > 1 := by rw [abs_of_nonneg (by linarith)]; nlinarith
    linarith
  by_cases h1 : z.re = -1
  · rcases le_or_gt 0 z.im with him | him
    · left
      refine mem_arc_coords.mpr (Or.inr (Or.inr ⟨1 - z.im, ⟨?_, ?_⟩, h1, by ring⟩))
      · have := (abs_le.mp t2).2; linarith
      · linarith
    · right
      refine mem_arc_coords.mpr (Or.inr (Or.inr ⟨1 + z.im, ⟨?_, ?_⟩, h1, by ring⟩))
      · have := (abs_le.mp t2).1; linarith
      · linarith
  by_cases h2 : |z.im| = 1
  · rcases abs_eq (zero_le_one) |>.mp h2 with h | h
    · left
      refine mem_arc_coords.mpr (Or.inr (Or.inl ⟨(1 - z.re) / 2, ⟨?_, ?_⟩, by ring, by rw [h]⟩))
      · linarith
      · linarith
    · right
      refine mem_arc_coords.mpr (Or.inr (Or.inl ⟨(1 - z.re) / 2, ⟨?_, ?_⟩, by ring, by rw [h]⟩))
      · linarith
      · linarith
  have h3 : z.re * |z.re| = |z.im| := by
    by_contra h3
    exact hnS ⟨lt_of_le_of_ne t1 (Ne.symm h1), lt_of_le_of_ne t2 h2, lt_of_le_of_ne t3 h3⟩
  have hre0 : 0 ≤ z.re := by
    by_contra h
    push Not at h
    have : z.re * |z.re| < 0 := by rw [abs_of_neg h]; nlinarith
    linarith [abs_nonneg z.im]
  rw [abs_of_nonneg hre0] at h3
  rcases le_or_gt 0 z.im with him | him
  · left
    rw [abs_of_nonneg him] at h3
    exact mem_arc_coords.mpr (Or.inl ⟨z.re, ⟨hre0, hre1⟩, rfl, by rw [← h3]; ring⟩)
  · right
    rw [abs_of_neg him] at h3
    exact mem_arc_coords.mpr (Or.inl ⟨z.re, ⟨hre0, hre1⟩, rfl, by linarith⟩)

theorem half_inside : (-1 / 2 : ℂ) ∈ inside (range (arc 1) ∪ range (arc (-1))) := by
  have hS := subset_filledHull_of_frontier_subset S_bounded frontier_S
  refine ⟨hS ⟨by norm_num, by norm_num, by norm_num⟩, ?_⟩
  have hne : ∀ σ : ℝ, (σ = 1 ∨ σ = -1) → (-1 / 2 : ℂ) ∉ range (arc σ) := by
    intro σ hσ h
    rcases (arc_facts hσ h).2.1 (by simp) with h' | h'
    · have := congrArg Complex.re h'; norm_num at this
    · have := congrArg Complex.re h'; norm_num at this
  rintro (h | h)
  exacts [hne 1 (Or.inl rfl) h, hne (-1) (Or.inr rfl) h]

theorem arc_inter_arc : range (arc 1) ∩ range (arc (-1)) = {0, -1} := by
  apply Subset.antisymm
  · rintro z ⟨h1, h2⟩
    have f1 := arc_facts (Or.inl rfl) h1
    have f2 := arc_facts (Or.inr rfl) h2
    have him : z.im = 0 := by linarith [f1.1, f2.1]
    rcases f1.2.1 him with rfl | rfl
    exacts [Or.inl rfl, Or.inr rfl]
  · rintro z (rfl | rfl)
    exacts [⟨(arc 1).source_mem_range, (arc (-1)).source_mem_range⟩,
      ⟨(arc 1).target_mem_range, (arc (-1)).target_mem_range⟩]

theorem arc_inter_seg {σ : ℝ} (hσ : σ = 1 ∨ σ = -1) :
    range (arc σ) ∩ range (seg (0 : ℂ) (-1)) = {0, -1} := by
  apply Subset.antisymm
  · rintro z ⟨h1, h2⟩
    rw [mem_range_seg] at h2
    obtain ⟨t, _, rfl⟩ := h2
    rcases (arc_facts hσ h1).2.1 (by simp) with h | h
    · rw [h]; exact Or.inl rfl
    · rw [h]; exact Or.inr rfl
  · rintro z (rfl | rfl)
    exacts [⟨(arc σ).source_mem_range, (seg (0 : ℂ) (-1)).source_mem_range⟩,
      ⟨(arc σ).target_mem_range, (seg (0 : ℂ) (-1)).target_mem_range⟩]

/-- **All hypotheses of `theta_cusp` hold for the instance.** -/
theorem theta_cusp_hyps :
    Injective (arc 1) ∧ Injective (arc (-1)) ∧ Injective (seg (0 : ℂ) (-1)) ∧
      range (arc 1) ∩ range (arc (-1)) = {0, -1} ∧
      range (arc 1) ∩ range (seg (0 : ℂ) (-1)) = {0, -1} ∧
      range (arc (-1)) ∩ range (seg (0 : ℂ) (-1)) = {0, -1} ∧
      (range (seg (0 : ℂ) (-1)) ∩ inside (range (arc 1) ∪ range (arc (-1)))).Nonempty ∧
      C1Start (arc 1) 4 ∧ C1Start (arc (-1)) 4 ∧ C1Start (seg (0 : ℂ) (-1)) (-1) ∧
      (4 : ℂ) ≠ 0 ∧ (-1 : ℂ) ≠ 0 ∧
      (4 : ℂ) = ‖(4 : ℂ)‖ * exp (((0 : ℝ) : ℂ) * I) ∧
      (-1 : ℂ) = ‖(-1 : ℂ)‖ * exp ((Real.pi : ℂ) * I) ∧
      (∃ ρ > 0, ∀ z ∈ range (arc 1), z ≠ 0 → ‖z - 0‖ < ρ → 0 < ((z - 0) / 4).im) ∧
      (∃ ρ > 0, ∀ z ∈ range (arc (-1)), z ≠ 0 → ‖z - 0‖ < ρ → ((z - 0) / 4).im < 0) ∧
      (0 : ℝ) < Real.pi ∧ Real.pi < 0 + 2 * Real.pi := by
  refine ⟨arc_injective (Or.inl rfl), arc_injective (Or.inr rfl),
    seg_injective (by norm_num), arc_inter_arc, arc_inter_seg (Or.inl rfl),
    arc_inter_seg (Or.inr rfl), ⟨-1 / 2, ?_, half_inside⟩, arc_C1 1, arc_C1 (-1), seg_C1,
    by norm_num, by norm_num, by simp, by simp [Complex.exp_pi_mul_I], ?_, ?_,
    Real.pi_pos, by linarith [Real.pi_pos]⟩
  · rw [mem_range_seg]; exact ⟨1 / 2, ⟨by norm_num, by norm_num⟩, by push_cast; ring⟩
  · refine ⟨1 / 2, by norm_num, fun z hz hz0 hn => ?_⟩
    rw [sub_zero] at hn ⊢
    have := (arc_facts (Or.inl rfl) hz).2.2.2.2.2 hn hz0
    have e : (z / 4).im = z.im / 4 := by simp
    rw [e]; linarith
  · refine ⟨1 / 2, by norm_num, fun z hz hz0 hn => ?_⟩
    rw [sub_zero] at hn ⊢
    have := (arc_facts (Or.inr rfl) hz).2.2.2.2.2 hn hz0
    have e : (z / 4).im = z.im / 4 := by simp
    rw [e]; linarith

/-- **`theta_cusp` applies to the instance** (so its hypotheses are satisfiable). -/
theorem theta_cusp_applies :
    (∃ r > 0, ∀ t ∈ Ioo 0 r, polar 0 t 0 ∈ outside (range (arc 1) ∪ range (arc (-1)))) ∧
      (∀ φ ∈ Ioo 0 Real.pi, ∃ r > 0, ∀ t ∈ Ioo 0 r,
        polar 0 t φ ∈ inside (range (arc 1) ∪ range (seg (0 : ℂ) (-1)))) ∧
      (∀ φ ∈ Ioo Real.pi (0 + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r,
        polar 0 t φ ∈ inside (range (arc (-1)) ∪ range (seg (0 : ℂ) (-1)))) := by
  obtain ⟨h₁, h₂, hc, h₁₂, h₁c, h₂c, hin, d₁, d₂, d, n₁, n, e₁, e, s₁, s₂, o1, o2⟩ :=
    theta_cusp_hyps
  exact theta_cusp (β := 0) (β₃ := Real.pi) h₁ h₂ hc h₁₂ h₁c h₂c hin d₁ d₂ d n₁ n₁ n e₁ e₁ e s₁ s₂ o1 o2

end L33.CuspWitness
