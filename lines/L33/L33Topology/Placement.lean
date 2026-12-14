import L33Topology.GraphSides
import L33Topology.IsArc

/-!
# Placement by a graph (N 9.2, N 11.3): generic forms

The group D placements ("A meets the inside of J") all have the same local picture. Near a point, `J` is the graph of a
continuous `f` and `J` lies (over the strip of the box) on one closed side of that graph. Then:
* `L33.subset_inside_above` / `L33.subset_inside_below`: a preconnected set disjoint from `J` that meets the box
  strictly on the other side of the graph lies inside `J`.
* `L33.arc_inside_above` / `L33.arc_inside_below`: an arc leaving a point of the box, whose relative interior misses
  `J`, and which lies over the strip on the same closed side as `J`, has its relative interior inside `J`.

"above" means `J ⊆ {f ≤ im}` (in `lemmaG_Q`'s coordinates `re = ξ`, `im = η`: the P side `{η > f}` and the top wall
`{η ≥ 0}`); "below" means `J ⊆ {im ≤ f}` (the Y side). The far point and its ray are constructed here; the geometric
inputs are the box picture (`hgraph`) and the two side conditions.
-/

open Set Function TauCeti

namespace L33

variable {x₁ x₂ y₁ y₂ : ℝ} {f : ℝ → ℝ}

theorem subset_inside_above {J U : Set ℂ} (hJ : IsJordanCurve J) (hx : x₁ < x₂)
    (hf : ContinuousOn f (Ioo x₁ x₂)) (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x)
    (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ J, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (hU : IsPreconnected U) (hUJ : Disjoint U J)
    (hUb : (U ∩ {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im}).Nonempty) : U ⊆ inside J := by
  set m := (x₁ + x₂) / 2
  have hm : m ∈ Ioo x₁ x₂ := ⟨by simp only [m]; linarith, by simp only [m]; linarith⟩
  set q : ℂ := (m : ℂ) + (((y₁ + f m) / 2 : ℝ) : ℂ) * Complex.I
  have hqre : q.re = m := by simp [q]
  have hqim : q.im = (y₁ + f m) / 2 := by simp [q]
  have h1 := hfa m hm
  have h2 := hfb m hm
  have hq : q ∈ box x₁ x₂ y₁ y₂ :=
    Complex.mem_reProdIm.mpr ⟨by rw [hqre]; exact hm, by rw [hqim]; constructor <;> linarith⟩
  have hqb : q.im < f q.re := by rw [hqre, hqim]; linarith
  have hray : ∀ z ∈ J, z.re = q.re → q.im < z.im := fun z hz hre => by
    have := hside z hz (by rw [hre, hqre]; exact hm)
    rw [hre, hqre] at this; rw [hqim]; linarith
  exact subset_inside_of_isPreconnected hJ hU hUJ
    (meets_inside_of_graph_mirror hJ hx hf hfa hfb hgraph hq hqb hray hUb)

theorem subset_inside_below {J U : Set ℂ} (hJ : IsJordanCurve J) (hx : x₁ < x₂)
    (hf : ContinuousOn f (Ioo x₁ x₂)) (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x)
    (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ J, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (hU : IsPreconnected U) (hUJ : Disjoint U J)
    (hUb : (U ∩ {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re}).Nonempty) : U ⊆ inside J := by
  set m := (x₁ + x₂) / 2
  have hm : m ∈ Ioo x₁ x₂ := ⟨by simp only [m]; linarith, by simp only [m]; linarith⟩
  set q : ℂ := (m : ℂ) + (((y₂ + f m) / 2 : ℝ) : ℂ) * Complex.I
  have hqre : q.re = m := by simp [q]
  have hqim : q.im = (y₂ + f m) / 2 := by simp [q]
  have h1 := hfa m hm
  have h2 := hfb m hm
  have hq : q ∈ box x₁ x₂ y₁ y₂ :=
    Complex.mem_reProdIm.mpr ⟨by rw [hqre]; exact hm, by rw [hqim]; constructor <;> linarith⟩
  have hqa : f q.re < q.im := by rw [hqre, hqim]; linarith
  have hray : ∀ z ∈ J, z.re = q.re → z.im < q.im := fun z hz hre => by
    have := hside z hz (by rw [hre, hqre]; exact hm)
    rw [hre, hqre] at this; rw [hqim]; linarith
  exact subset_inside_of_isPreconnected hJ hU hUJ
    (meets_inside_of_graph hJ hx hf hfa hfb hgraph hq hqa hray hUb)

/-- Points of an arc's relative interior near its start `s` lie in any open set around `s`. -/
theorem relint_meets_open {A : Set ℂ} {s e : ℂ} (hA : IsArc A s e) {N : Set ℂ} (hN : IsOpen N)
    (hs : s ∈ N) : ((A \ {s, e}) ∩ N).Nonempty := by
  obtain ⟨z, hzN, hzA⟩ := mem_closure_iff.mp hA.left_mem_closure_relint N hN hs
  exact ⟨z, hzA, hzN⟩

theorem arc_inside_above {J A : Set ℂ} {s e : ℂ} (hJ : IsJordanCurve J) (hx : x₁ < x₂)
    (hf : ContinuousOn f (Ioo x₁ x₂)) (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x)
    (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ J, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (hA : IsArc A s e) (hAJ : Disjoint (A \ {s, e}) J) (hs : s ∈ box x₁ x₂ y₁ y₂)
    (hAside : ∀ z ∈ A, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im) : A \ {s, e} ⊆ inside J := by
  refine subset_inside_above hJ hx hf hfa hfb hgraph hside hA.isPreconnected_relint hAJ ?_
  obtain ⟨z, hzA, hzb⟩ := relint_meets_open hA isOpen_box hs
  refine ⟨z, hzA, hzb, lt_of_le_of_ne (hAside z hzA.1 hzb.1) fun h => ?_⟩
  have : z ∈ J ∩ box x₁ x₂ y₁ y₂ := by rw [hgraph]; exact ⟨hzb, h.symm⟩
  exact hAJ.notMem_of_mem_left hzA this.1

theorem arc_inside_below {J A : Set ℂ} {s e : ℂ} (hJ : IsJordanCurve J) (hx : x₁ < x₂)
    (hf : ContinuousOn f (Ioo x₁ x₂)) (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x)
    (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ J, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (hA : IsArc A s e) (hAJ : Disjoint (A \ {s, e}) J) (hs : s ∈ box x₁ x₂ y₁ y₂)
    (hAside : ∀ z ∈ A, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re) : A \ {s, e} ⊆ inside J := by
  refine subset_inside_below hJ hx hf hfa hfb hgraph hside hA.isPreconnected_relint hAJ ?_
  obtain ⟨z, hzA, hzb⟩ := relint_meets_open hA isOpen_box hs
  refine ⟨z, hzA, hzb, lt_of_le_of_ne (hAside z hzA.1 hzb.1) fun h => ?_⟩
  have : z ∈ J ∩ box x₁ x₂ y₁ y₂ := by rw [hgraph]; exact ⟨hzb, h⟩
  exact hAJ.notMem_of_mem_left hzA this.1

/-- The meets form used by `lemmaT` and Lemma G. -/
theorem arc_meets_inside {J A : Set ℂ} {s e : ℂ} (hA : IsArc A s e) (h : A \ {s, e} ⊆ inside J) :
    (A ∩ inside J).Nonempty := by
  obtain ⟨z, hz⟩ := hA.nonempty_relint
  exact ⟨z, hz.1, h hz⟩

/-! ## Vertical lines: transfer by the coordinate swap -/

/-- The coordinate swap `x + iy ↦ y + ix`, a homeomorphism (an isometric involution). -/
def swapH : ℂ ≃ₜ ℂ where
  toFun z := (z.im : ℂ) + (z.re : ℂ) * Complex.I
  invFun z := (z.im : ℂ) + (z.re : ℂ) * Complex.I
  left_inv z := by apply Complex.ext <;> simp
  right_inv z := by apply Complex.ext <;> simp
  continuous_toFun := by fun_prop
  continuous_invFun := by fun_prop

@[simp] theorem swapH_re (z : ℂ) : (swapH z).re = z.im := by simp [swapH]
@[simp] theorem swapH_im (z : ℂ) : (swapH z).im = z.re := by simp [swapH]
@[simp] theorem swapH_swapH (z : ℂ) : swapH (swapH z) = z := by apply Complex.ext <;> simp

theorem isometry_swapH : Isometry swapH := by
  refine Isometry.of_dist_eq fun z w => ?_
  rw [dist_eq_norm, dist_eq_norm, ← sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _), Complex.sq_norm,
    Complex.sq_norm, Complex.normSq_apply, Complex.normSq_apply]
  simp only [Complex.sub_re, Complex.sub_im, swapH_re, swapH_im]
  ring

theorem isBounded_swapH_image (S : Set ℂ) : Bornology.IsBounded (swapH '' S) ↔ Bornology.IsBounded S := by
  constructor
  · intro h
    have := isometry_swapH.lipschitzWith.isBounded_image h
    rwa [← image_comp, show (swapH ∘ swapH) = id from funext swapH_swapH, image_id] at this
  · exact fun h => isometry_swapH.lipschitzWith.isBounded_image h

theorem swapH_image_inside (J : Set ℂ) : swapH '' inside J = inside (swapH '' J) :=
  swapH.image_filledHull_sdiff isBounded_swapH_image J

theorem isJordanCurve_swapH {J : Set ℂ} (hJ : IsJordanCurve J) : IsJordanCurve (swapH '' J) :=
  ⟨(swapH.image J).symm.trans hJ.some⟩

theorem isArc_swapH {A : Set ℂ} {s e : ℂ} (hA : IsArc A s e) : IsArc (swapH '' A) (swapH s) (swapH e) := by
  obtain ⟨γ, hγ, rfl⟩ := hA
  refine ⟨γ.map swapH.continuous, swapH.injective.comp hγ, ?_⟩
  rw [← range_comp]; rfl

theorem mem_swapH_image {S : Set ℂ} {z : ℂ} : z ∈ swapH '' S ↔ swapH z ∈ S := by
  constructor
  · rintro ⟨w, hw, rfl⟩; rwa [swapH_swapH]
  · intro h; exact ⟨swapH z, h, swapH_swapH z⟩

theorem swapH_image_box (x₁ x₂ y₁ y₂ : ℝ) :
    swapH '' box x₁ x₂ y₁ y₂ = box y₁ y₂ x₁ x₂ := by
  ext z
  rw [mem_swapH_image]
  simp [box, Complex.mem_reProdIm, and_comm]

/-- **Vertical-line placement, `J` on the right** (`J ⊆ {g(η) ≤ ξ}`; the left wall `ξ = 0` with `g = 0`). -/
theorem arc_inside_right {J A : Set ℂ} {s e : ℂ} {g : ℝ → ℝ} (hJ : IsJordanCurve J) (hy : y₁ < y₂)
    (hg : ContinuousOn g (Ioo y₁ y₂)) (hga : ∀ y ∈ Ioo y₁ y₂, x₁ < g y)
    (hgb : ∀ y ∈ Ioo y₁ y₂, g y < x₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.re = g z.im})
    (hside : ∀ z ∈ J, z.im ∈ Ioo y₁ y₂ → g z.im ≤ z.re)
    (hA : IsArc A s e) (hAJ : Disjoint (A \ {s, e}) J) (hs : s ∈ box x₁ x₂ y₁ y₂)
    (hAside : ∀ z ∈ A, z.im ∈ Ioo y₁ y₂ → g z.im ≤ z.re) : A \ {s, e} ⊆ inside J := by
  have hJ' := isJordanCurve_swapH hJ
  have hgraph' : swapH '' J ∩ box y₁ y₂ x₁ x₂ = {z ∈ box y₁ y₂ x₁ x₂ | z.im = g z.re} := by
    ext z
    have hb : z ∈ box y₁ y₂ x₁ x₂ ↔ swapH z ∈ box x₁ x₂ y₁ y₂ := by
      rw [← swapH_image_box, mem_swapH_image]
    have key := Set.ext_iff.mp hgraph (swapH z)
    simp only [mem_inter_iff, mem_sep_iff, swapH_re, swapH_im] at key
    rw [mem_inter_iff, mem_sep_iff, mem_swapH_image, hb]
    exact key
  have hside' : ∀ z ∈ swapH '' J, z.re ∈ Ioo y₁ y₂ → g z.re ≤ z.im := by
    intro z hz hre
    rw [mem_swapH_image] at hz
    simpa using hside _ hz (by simpa using hre)
  have hA' := isArc_swapH hA
  have hAJ' : Disjoint (swapH '' A \ {swapH s, swapH e}) (swapH '' J) := by
    rw [disjoint_left]
    rintro z ⟨hzA, hzse⟩ hzJ
    rw [mem_swapH_image] at hzA hzJ
    refine disjoint_left.mp hAJ ⟨hzA, fun h => hzse ?_⟩ hzJ
    simp only [mem_insert_iff, mem_singleton_iff] at h ⊢
    rcases h with h | h
    exacts [Or.inl (by rw [← h, swapH_swapH]), Or.inr (by rw [← h, swapH_swapH])]
  have hs' : swapH s ∈ box y₁ y₂ x₁ x₂ := by
    rw [← swapH_image_box]; exact ⟨s, hs, rfl⟩
  have hAside' : ∀ z ∈ swapH '' A, z.re ∈ Ioo y₁ y₂ → g z.re ≤ z.im := by
    intro z hz hre
    rw [mem_swapH_image] at hz
    simpa using hAside _ hz (by simpa using hre)
  have h := arc_inside_above hJ' hy hg hga hgb hgraph' hside' hA' hAJ' hs' hAside'
  intro z hz
  have hz' : swapH z ∈ swapH '' A \ {swapH s, swapH e} := by
    refine ⟨⟨z, hz.1, rfl⟩, fun h' => hz.2 ?_⟩
    simp only [mem_insert_iff, mem_singleton_iff] at h' ⊢
    rcases h' with h' | h'
    exacts [Or.inl (swapH.injective h'), Or.inr (swapH.injective h')]
  have := h hz'
  rw [← swapH_image_inside, mem_swapH_image, swapH_swapH] at this
  exact this

/-- **Vertical-line placement, `J` on the left** (`J ⊆ {ξ ≤ g(η)}`; the axis `ξ = 1/2`). -/
theorem arc_inside_left {J A : Set ℂ} {s e : ℂ} {g : ℝ → ℝ} (hJ : IsJordanCurve J) (hy : y₁ < y₂)
    (hg : ContinuousOn g (Ioo y₁ y₂)) (hga : ∀ y ∈ Ioo y₁ y₂, x₁ < g y)
    (hgb : ∀ y ∈ Ioo y₁ y₂, g y < x₂)
    (hgraph : J ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.re = g z.im})
    (hside : ∀ z ∈ J, z.im ∈ Ioo y₁ y₂ → z.re ≤ g z.im)
    (hA : IsArc A s e) (hAJ : Disjoint (A \ {s, e}) J) (hs : s ∈ box x₁ x₂ y₁ y₂)
    (hAside : ∀ z ∈ A, z.im ∈ Ioo y₁ y₂ → z.re ≤ g z.im) : A \ {s, e} ⊆ inside J := by
  have hJ' := isJordanCurve_swapH hJ
  have hgraph' : swapH '' J ∩ box y₁ y₂ x₁ x₂ = {z ∈ box y₁ y₂ x₁ x₂ | z.im = g z.re} := by
    ext z
    have hb : z ∈ box y₁ y₂ x₁ x₂ ↔ swapH z ∈ box x₁ x₂ y₁ y₂ := by
      rw [← swapH_image_box, mem_swapH_image]
    have key := Set.ext_iff.mp hgraph (swapH z)
    simp only [mem_inter_iff, mem_sep_iff, swapH_re, swapH_im] at key
    rw [mem_inter_iff, mem_sep_iff, mem_swapH_image, hb]
    exact key
  have hside' : ∀ z ∈ swapH '' J, z.re ∈ Ioo y₁ y₂ → z.im ≤ g z.re := by
    intro z hz hre
    rw [mem_swapH_image] at hz
    simpa using hside _ hz (by simpa using hre)
  have hA' := isArc_swapH hA
  have hAJ' : Disjoint (swapH '' A \ {swapH s, swapH e}) (swapH '' J) := by
    rw [disjoint_left]
    rintro z ⟨hzA, hzse⟩ hzJ
    rw [mem_swapH_image] at hzA hzJ
    refine disjoint_left.mp hAJ ⟨hzA, fun h => hzse ?_⟩ hzJ
    simp only [mem_insert_iff, mem_singleton_iff] at h ⊢
    rcases h with h | h
    exacts [Or.inl (by rw [← h, swapH_swapH]), Or.inr (by rw [← h, swapH_swapH])]
  have hs' : swapH s ∈ box y₁ y₂ x₁ x₂ := by
    rw [← swapH_image_box]; exact ⟨s, hs, rfl⟩
  have hAside' : ∀ z ∈ swapH '' A, z.re ∈ Ioo y₁ y₂ → z.im ≤ g z.re := by
    intro z hz hre
    rw [mem_swapH_image] at hz
    simpa using hAside _ hz (by simpa using hre)
  have h := arc_inside_below hJ' hy hg hga hgb hgraph' hside' hA' hAJ' hs' hAside'
  intro z hz
  have hz' : swapH z ∈ swapH '' A \ {swapH s, swapH e} := by
    refine ⟨⟨z, hz.1, rfl⟩, fun h' => hz.2 ?_⟩
    simp only [mem_insert_iff, mem_singleton_iff] at h' ⊢
    rcases h' with h' | h'
    exacts [Or.inl (swapH.injective h'), Or.inr (swapH.injective h')]
  have := h hz'
  rw [← swapH_image_inside, mem_swapH_image, swapH_swapH] at this
  exact this

/-! ## Regions between two graphs -/

/-- The open region between two graphs over `(x₁, x₂)`. -/
def between (x₁ x₂ : ℝ) (l u : ℝ → ℝ) : Set ℂ :=
  {z | z.re ∈ Ioo x₁ x₂ ∧ l z.re < z.im ∧ z.im < u z.re}

theorem isPreconnected_between {l u : ℝ → ℝ} (hl : ContinuousOn l (Ioo x₁ x₂))
    (hu : ContinuousOn u (Ioo x₁ x₂)) (hlu : ∀ x ∈ Ioo x₁ x₂, l x < u x) :
    IsPreconnected (between x₁ x₂ l u) := by
  set g : ℝ × ℝ → ℂ := fun p => (p.1 : ℂ) + ((l p.1 + p.2 * (u p.1 - l p.1) : ℝ) : ℂ) * Complex.I
  have hg : ContinuousOn g (Ioo x₁ x₂ ×ˢ Ioo 0 1) := by
    have h1 : ContinuousOn (fun p : ℝ × ℝ => l p.1) (Ioo x₁ x₂ ×ˢ Ioo 0 1) :=
      hl.comp continuousOn_fst (fun p hp => hp.1)
    have h1' : ContinuousOn (fun p : ℝ × ℝ => u p.1) (Ioo x₁ x₂ ×ˢ Ioo 0 1) :=
      hu.comp continuousOn_fst (fun p hp => hp.1)
    have h2 : ContinuousOn (fun p : ℝ × ℝ => l p.1 + p.2 * (u p.1 - l p.1)) (Ioo x₁ x₂ ×ˢ Ioo 0 1) :=
      h1.add (continuousOn_snd.mul (h1'.sub h1))
    exact (Complex.continuous_ofReal.comp continuous_fst).continuousOn.add
      ((Complex.continuous_ofReal.comp_continuousOn h2).mul continuousOn_const)
  have himage : g '' (Ioo x₁ x₂ ×ˢ Ioo 0 1) = between x₁ x₂ l u := by
    ext z
    constructor
    · rintro ⟨⟨x, t⟩, ⟨hx, ht⟩, rfl⟩
      have hre : (g (x, t)).re = x := by simp [g]
      have him : (g (x, t)).im = l x + t * (u x - l x) := by simp [g]
      have := hlu x hx
      refine ⟨by rw [hre]; exact hx, ?_, ?_⟩
      · rw [hre, him]; nlinarith [ht.1]
      · rw [hre, him]; nlinarith [ht.2]
    · rintro ⟨hre, h1, h2⟩
      have hne : u z.re - l z.re ≠ 0 := by linarith
      refine ⟨(z.re, (z.im - l z.re) / (u z.re - l z.re)), ⟨hre, ?_, ?_⟩, ?_⟩
      · exact div_pos (by linarith) (by linarith)
      · rw [div_lt_one (by linarith)]; linarith
      · apply Complex.ext
        · simp only [g, Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.ofReal_im,
            Complex.I_re, Complex.I_im, mul_zero, mul_one, sub_zero, add_zero]
        · simp only [g, Complex.add_im, Complex.ofReal_im, Complex.mul_im, Complex.ofReal_re,
            Complex.I_re, Complex.I_im, mul_one, mul_zero, add_zero, zero_add]
          rw [div_mul_cancel₀ _ hne]; ring
  rw [← himage]
  exact (isPreconnected_Ioo.prod isPreconnected_Ioo).image g hg

end L33
