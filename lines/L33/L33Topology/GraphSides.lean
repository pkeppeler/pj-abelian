import L33Topology.LocalSides

/-!
# The two sides of a graph in a box

NOTES sec. 9.2 places A1, A2 by "near x0, J_ab is the graph alone" and a vertical ray. The local
sides lemma (`L33.meets_inside_of_local_sides`) takes the two sides as preconnected sets. Here we
prove that, in an open box `(x₁, x₂) × (y₁, y₂)`, the parts strictly above and strictly below the
graph of a function continuous on `(x₁, x₂)` and with values in `(y₁, y₂)` are preconnected. So the
hypothesis becomes "`J` meets the box exactly in the graph of `f`".

* `L33.isPreconnected_above`, `L33.isPreconnected_below`.
* `L33.meets_inside_of_graph`: placement by a graph and an upward vertical ray (Y side).
* `L33.meets_inside_of_graph_mirror`: the same with a downward ray (P side; NOTES' "above" is smaller `η`).
-/

open Set Function TauCeti

namespace L33

variable {x₁ x₂ y₁ y₂ : ℝ} {f : ℝ → ℝ}

/-- The open box. -/
def box (x₁ x₂ y₁ y₂ : ℝ) : Set ℂ := Ioo x₁ x₂ ×ℂ Ioo y₁ y₂

theorem isOpen_box : IsOpen (box x₁ x₂ y₁ y₂) := isOpen_Ioo.reProdIm isOpen_Ioo

theorem isPreconnected_above (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂) :
    IsPreconnected {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im} := by
  set g : ℝ × ℝ → ℂ := fun p => (p.1 : ℂ) + ((f p.1 + p.2 * (y₂ - f p.1) : ℝ) : ℂ) * Complex.I
  have hg : ContinuousOn g (Ioo x₁ x₂ ×ˢ Ioo 0 1) := by
    have h1 : ContinuousOn (fun p : ℝ × ℝ => f p.1) (Ioo x₁ x₂ ×ˢ Ioo 0 1) :=
      hf.comp continuousOn_fst (fun p hp => hp.1)
    have h2 : ContinuousOn (fun p : ℝ × ℝ => f p.1 + p.2 * (y₂ - f p.1)) (Ioo x₁ x₂ ×ˢ Ioo 0 1) :=
      h1.add (continuousOn_snd.mul (continuousOn_const.sub h1))
    exact (Complex.continuous_ofReal.comp continuous_fst).continuousOn.add
      ((Complex.continuous_ofReal.comp_continuousOn h2).mul continuousOn_const)
  have himage : g '' (Ioo x₁ x₂ ×ˢ Ioo 0 1) = {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im} := by
    ext z
    constructor
    · rintro ⟨⟨x, s⟩, ⟨hx, hs⟩, rfl⟩
      have hfx := hfb x hx
      have hre : (g (x, s)).re = x := by simp [g]
      have him : (g (x, s)).im = f x + s * (y₂ - f x) := by simp [g]
      refine ⟨⟨?_, ?_⟩, ?_⟩
      · show (g (x, s)).re ∈ Ioo x₁ x₂; rw [hre]; exact hx
      · show (g (x, s)).im ∈ Ioo y₁ y₂
        rw [him]
        have := hfa x hx
        constructor <;> nlinarith [hs.1, hs.2]
      · rw [hre, him]; nlinarith [hs.1, hs.2]
    · rintro ⟨⟨hre, him⟩, habove⟩
      have hfx := hfb z.re hre
      refine ⟨(z.re, (z.im - f z.re) / (y₂ - f z.re)), ⟨hre, ?_, ?_⟩, ?_⟩
      · exact div_pos (by linarith) (by linarith)
      · rw [div_lt_one (by linarith)]; linarith [him.2]
      · apply Complex.ext
        · simp only [g, Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.ofReal_im,
            Complex.I_re, Complex.I_im, mul_zero, mul_one, sub_zero, add_zero]
        · have hne : y₂ - f z.re ≠ 0 := by linarith
          have key : f z.re + (z.im - f z.re) / (y₂ - f z.re) * (y₂ - f z.re) = z.im := by
            rw [div_mul_cancel₀ _ hne]; ring
          simp only [g, Complex.add_im, Complex.ofReal_im, Complex.mul_im, Complex.ofReal_re,
            Complex.I_re, Complex.I_im, mul_one, mul_zero, add_zero, zero_add]
          exact key
  rw [← himage]
  exact (isPreconnected_Ioo.prod isPreconnected_Ioo).image g hg

theorem isPreconnected_below (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂) :
    IsPreconnected {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re} := by
  have h := isPreconnected_above (x₁ := x₁) (x₂ := x₂) (y₁ := -y₂) (y₂ := -y₁) (f := fun x => -f x)
    hf.neg (fun x hx => by linarith [hfb x hx]) (fun x hx => by linarith [hfa x hx])
  have heq : {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re} =
      (starRingEnd ℂ) '' {z ∈ box x₁ x₂ (-y₂) (-y₁) | (fun x => -f x) z.re < z.im} := by
    ext z
    constructor
    · rintro ⟨⟨hre, him⟩, hb⟩
      refine ⟨(starRingEnd ℂ) z, ⟨⟨?_, ?_, ?_⟩, ?_⟩, by simp⟩
      · simpa using hre
      · simp; linarith [him.2]
      · simp; linarith [him.1]
      · simp; linarith
    · rintro ⟨w, ⟨⟨hre, him⟩, hb⟩, rfl⟩
      refine ⟨⟨?_, ?_, ?_⟩, ?_⟩
      · simpa using hre
      · simp; linarith [him.2]
      · simp; linarith [him.1]
      · simp at hb ⊢; linarith
  rw [heq]
  exact h.image _ Complex.continuous_conj.continuousOn

/-- **Placement by a graph and a vertical ray** (NOTES 9.2): if a Jordan curve `J` meets an open
box exactly in the graph of a continuous `f`, a point `q` of the box above the graph sees no point
of `J` straight above it, and `A` meets the box below the graph, then `A` meets the inside of `J`. -/
theorem meets_inside_of_graph {J A : Set ℂ} (hJ : IsJordanCurve J) (hx : x₁ < x₂)
    (hf : ContinuousOn f (Ioo x₁ x₂)) (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x)
    (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    {q : ℂ} (hq : q ∈ box x₁ x₂ y₁ y₂) (hqa : f q.re < q.im)
    (hray : ∀ z ∈ J, z.re = q.re → z.im < q.im)
    (hA : (A ∩ {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re}).Nonempty) :
    (A ∩ inside J).Nonempty := by
  set m := (x₁ + x₂) / 2
  have hm : m ∈ Ioo x₁ x₂ := ⟨by simp only [m]; linarith, by simp only [m]; linarith⟩
  set x₀ : ℂ := (m : ℂ) + (f m : ℂ) * Complex.I
  have hx₀box : x₀ ∈ box x₁ x₂ y₁ y₂ :=
    ⟨by simpa [x₀] using hm, by simpa [x₀] using ⟨hfa m hm, hfb m hm⟩⟩
  have hx₀J : x₀ ∈ J := by
    have : x₀ ∈ {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re} := ⟨hx₀box, by simp [x₀]⟩
    rw [← hgraph] at this; exact this.1
  set R : Set ℂ := (fun t : ℝ => q + (t : ℂ) * Complex.I) '' Ici 0
  have hR : IsPreconnected R := isPreconnected_Ici.image _ (by fun_prop)
  have hqR : q ∈ R := ⟨0, mem_Ici.mpr le_rfl, by simp⟩
  have hRJ : Disjoint R J := by
    rw [disjoint_left]
    rintro _ ⟨t, ht, rfl⟩ hJt
    have := hray _ hJt (by simp)
    simp at this
    linarith [show (0 : ℝ) ≤ t from ht]
  have hRu : ¬ Bornology.IsBounded R := by
    intro hb
    obtain ⟨r, hr⟩ := (Metric.isBounded_iff_subset_closedBall 0).mp hb
    have hmem : q + ((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I ∈ R :=
      ⟨‖q‖ + |r| + 1, by simp only [mem_Ici]; positivity, rfl⟩
    have h1 := hr hmem
    rw [Metric.mem_closedBall, dist_zero_right] at h1
    have h2 : ‖((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I‖ ≤ ‖q + ((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I‖ + ‖q‖ := by
      have := norm_sub_le (q + ((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I) q
      simpa using this
    have h3 : ‖((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I‖ = ‖q‖ + |r| + 1 := by
      rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_eq_abs,
        abs_of_nonneg (by positivity)]
    linarith [norm_nonneg q, le_abs_self r]
  have hsplit : box x₁ x₂ y₁ y₂ \ J =
      {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im} ∪ {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re} := by
    ext z
    constructor
    · rintro ⟨hz, hzJ⟩
      rcases lt_trichotomy (f z.re) z.im with h | h | h
      · exact Or.inl ⟨hz, h⟩
      · exfalso
        have : z ∈ {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re} := ⟨hz, h.symm⟩
        rw [← hgraph] at this; exact hzJ this.1
      · exact Or.inr ⟨hz, h⟩
    · rintro (⟨hz, h⟩ | ⟨hz, h⟩)
      · refine ⟨hz, fun hzJ => ?_⟩
        have h' : z ∈ J ∩ box x₁ x₂ y₁ y₂ := ⟨hzJ, hz⟩
        rw [hgraph] at h'
        linarith [h'.2]
      · refine ⟨hz, fun hzJ => ?_⟩
        have h' : z ∈ J ∩ box x₁ x₂ y₁ y₂ := ⟨hzJ, hz⟩
        rw [hgraph] at h'
        linarith [h'.2]
  exact meets_inside_of_local_sides hJ hx₀J isOpen_box hx₀box hsplit
    (isPreconnected_above hf hfa hfb) (isPreconnected_below hf hfa hfb) ⟨hq, hqa⟩ hR hqR hRJ hRu hA

/-- **Placement by a graph and a vertical ray, mirrored** (NOTES 9.2, P side). In `lemmaG_Q`'s coordinates
(`re = ξ`, `im = η`) the P side is `{η > f(ξ)}`, and NOTES' "above" means smaller `η`. So on the P side the far
point `q` is below the graph with a downward ray, and `A` meets the box above the graph. `meets_inside_of_graph`
is the Y-side orientation. -/
theorem meets_inside_of_graph_mirror {J A : Set ℂ} (hJ : IsJordanCurve J) (hx : x₁ < x₂)
    (hf : ContinuousOn f (Ioo x₁ x₂)) (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x)
    (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    {q : ℂ} (hq : q ∈ box x₁ x₂ y₁ y₂) (hqb : q.im < f q.re)
    (hray : ∀ z ∈ J, z.re = q.re → q.im < z.im)
    (hA : (A ∩ {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im}).Nonempty) :
    (A ∩ inside J).Nonempty := by
  set m := (x₁ + x₂) / 2
  have hm : m ∈ Ioo x₁ x₂ := ⟨by simp only [m]; linarith, by simp only [m]; linarith⟩
  set x₀ : ℂ := (m : ℂ) + (f m : ℂ) * Complex.I
  have hx₀box : x₀ ∈ box x₁ x₂ y₁ y₂ :=
    ⟨by simpa [x₀] using hm, by simpa [x₀] using ⟨hfa m hm, hfb m hm⟩⟩
  have hx₀J : x₀ ∈ J := by
    have : x₀ ∈ {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re} := ⟨hx₀box, by simp [x₀]⟩
    rw [← hgraph] at this; exact this.1
  set R : Set ℂ := (fun t : ℝ => q - (t : ℂ) * Complex.I) '' Ici 0
  have hR : IsPreconnected R := isPreconnected_Ici.image _ (by fun_prop)
  have hqR : q ∈ R := ⟨0, mem_Ici.mpr le_rfl, by simp⟩
  have hRJ : Disjoint R J := by
    rw [disjoint_left]
    rintro _ ⟨t, ht, rfl⟩ hJt
    have := hray _ hJt (by simp)
    simp at this
    linarith [show (0 : ℝ) ≤ t from ht]
  have hRu : ¬ Bornology.IsBounded R := by
    intro hb
    obtain ⟨r, hr⟩ := (Metric.isBounded_iff_subset_closedBall 0).mp hb
    have hmem : q - ((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I ∈ R :=
      ⟨‖q‖ + |r| + 1, by simp only [mem_Ici]; positivity, rfl⟩
    have h1 := hr hmem
    rw [Metric.mem_closedBall, dist_zero_right] at h1
    have h2 : ‖((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I‖ ≤ ‖q - ((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I‖ + ‖q‖ := by
      have := norm_sub_le q (q - ((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I)
      simp at this ⊢; linarith
    have h3 : ‖((‖q‖ + |r| + 1 : ℝ) : ℂ) * Complex.I‖ = ‖q‖ + |r| + 1 := by
      rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_eq_abs,
        abs_of_nonneg (by positivity)]
    linarith [norm_nonneg q, le_abs_self r]
  have hsplit : box x₁ x₂ y₁ y₂ \ J =
      {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re} ∪ {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im} := by
    ext z
    constructor
    · rintro ⟨hz, hzJ⟩
      rcases lt_trichotomy (f z.re) z.im with h | h | h
      · exact Or.inr ⟨hz, h⟩
      · exfalso
        have : z ∈ {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re} := ⟨hz, h.symm⟩
        rw [← hgraph] at this; exact hzJ this.1
      · exact Or.inl ⟨hz, h⟩
    · rintro (⟨hz, h⟩ | ⟨hz, h⟩)
      · refine ⟨hz, fun hzJ => ?_⟩
        have h' : z ∈ J ∩ box x₁ x₂ y₁ y₂ := ⟨hzJ, hz⟩
        rw [hgraph] at h'
        linarith [h'.2]
      · refine ⟨hz, fun hzJ => ?_⟩
        have h' : z ∈ J ∩ box x₁ x₂ y₁ y₂ := ⟨hzJ, hz⟩
        rw [hgraph] at h'
        linarith [h'.2]
  exact meets_inside_of_local_sides hJ hx₀J isOpen_box hx₀box hsplit
    (isPreconnected_below hf hfa hfb) (isPreconnected_above hf hfa hfb) ⟨hq, hqb⟩ hR hqR hRJ hRu hA

end L33
