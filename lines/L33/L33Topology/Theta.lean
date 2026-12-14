import TauCeti.Analysis.Complex.Conformal.PrimeEnd.Crosscut.Decomposition

/-!
# L33 phase B: the theta-curve theorem for general arcs, and the cross-cut corollary

All planar topology here is on `ℂ` and rests on the TauCeti library (Apache-2.0), pinned in
`lakefile.toml`. TauCeti supplies the Jordan curve theorem in `filledHull` form and the
decomposition of a bounded open Jordan domain along a crosscut
(`Path.IsCrosscut.disjoint_and_union_filledHull_sdiff`,
`Path.IsCrosscut.filledHull_union_filledHull_eq_closure`, ...), for arbitrary (not only
polygonal) crosscuts. We only restate them in the two forms the project uses.

* `L33.theta_curve_inside_cases`: the HOL Light / Isabelle theta-curve statement
  (HOL Light `Multivariate/moretop.ml`, `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE`, by J. Harrison;
  Isabelle `HOL-Analysis/Jordan_Curve.thy`, `split_inside_simple_closed_curve`, L. C. Paulson's
  port). The statement shape is theirs; the proof is not a port of theirs: it goes through
  TauCeti's crosscut decomposition.
* `L33.crosscut_split`: an arc across a Jordan domain, endpoints on the curve and relative
  interior in the open domain, splits it into exactly two Jordan domains bounded by the arc and
  the two complementary boundary arcs (closed and open forms, and "exactly two" as a statement
  about connected components).

`L33.inside K` is HOL Light's `inside` for compact `K`: the union of the bounded components of
`Kᶜ`, i.e. `filledHull K \ K`.
-/

open Set Function TauCeti

namespace L33

/-- HOL Light's `inside`: the union of the bounded components of the complement. -/
noncomputable def inside (K : Set ℂ) : Set ℂ := filledHull K \ K

theorem inside_def (K : Set ℂ) : inside K = filledHull K \ K := rfl

theorem isOpen_inside {K : Set ℂ} (hK : IsClosed K) : IsOpen (inside K) :=
  hK.isOpen_filledHull_sdiff

theorem isBounded_inside {K : Set ℂ} (hK : Bornology.IsBounded K) :
    Bornology.IsBounded (inside K) :=
  (isBounded_filledHull.mpr hK).subset sdiff_subset

theorem disjoint_inside (K : Set ℂ) : Disjoint (inside K) K :=
  disjoint_sdiff_left

/-- The open parameter interval of a path. -/
theorem isPreconnected_image_Ioo {a b : ℂ} (c : Path a b) :
    IsPreconnected (c '' Ioo (0 : unitInterval) 1) :=
  isPreconnected_Ioo.image _ c.continuous.continuousOn

/-- For an injective path, a value at an interior parameter is not an endpoint. -/
theorem apply_ne_of_mem_Ioo {a b : ℂ} {c : Path a b} (hc : Injective c) {t : unitInterval}
    (ht : t ∈ Ioo (0 : unitInterval) 1) : c t ≠ a ∧ c t ≠ b := by
  refine ⟨fun h => ht.1.ne' (hc (h.trans c.source.symm)), fun h => ht.2.ne (hc (h.trans c.target.symm))⟩

/-- The relative interior of an injective path is its range minus the two endpoints. -/
theorem image_Ioo_eq {a b : ℂ} {c : Path a b} (hc : Injective c) :
    c '' Ioo (0 : unitInterval) 1 = range c \ {a, b} := by
  ext p
  constructor
  · rintro ⟨t, ht, rfl⟩
    obtain ⟨h1, h2⟩ := apply_ne_of_mem_Ioo hc ht
    exact ⟨mem_range_self t, by simp [h1, h2]⟩
  · rintro ⟨⟨t, rfl⟩, hp⟩
    refine ⟨t, ⟨?_, ?_⟩, rfl⟩
    · refine lt_of_le_of_ne (t.2.1) fun h => hp ?_
      left; rw [← h]; exact c.source
    · refine lt_of_le_of_ne (t.2.2) fun h => hp ?_
      right; rw [h]; exact c.target

/-- A connected set that misses a Jordan curve and meets its inside lies in its inside. -/
theorem subset_inside_of_isPreconnected {J S : Set ℂ} (hJ : IsJordanCurve J)
    (hS : IsPreconnected S) (hSJ : Disjoint S J) (hSin : (S ∩ inside J).Nonempty) :
    S ⊆ inside J := by
  have hcl : IsClosed (filledHull J) := hJ.isClosed.isClosed_filledHull
  refine hS.subset_left_of_subset_union (isOpen_inside hJ.isClosed) hcl.isOpen_compl
    (disjoint_compl_right.mono_left sdiff_subset) ?_ hSin
  intro p hp
  by_cases h : p ∈ filledHull J
  · exact Or.inl ⟨h, hSJ.notMem_of_mem_left hp⟩
  · exact Or.inr h

/-- An injective path whose relative interior misses a Jordan curve `J`, with endpoints on `J`
and some point in the inside of `J`, is a crosscut of the inside of `J`. -/
theorem isCrosscut_inside {J : Set ℂ} (hJ : IsJordanCurve J) {a b : ℂ} {c : Path a b}
    (hc : Injective c) (ha : a ∈ J) (hb : b ∈ J) (hcJ : Disjoint (range c \ {a, b}) J)
    (hin : (range c ∩ inside J).Nonempty) : c.IsCrosscut (inside J) := by
  have hfr : frontier (inside J) = J := hJ.frontier_filledHull_sdiff
  refine ⟨hc, by rw [hfr]; exact ha, by rw [hfr]; exact hb, ?_⟩
  have hsub : c '' Ioo (0 : unitInterval) 1 ⊆ inside J := by
    rw [image_Ioo_eq hc] at *
    refine subset_inside_of_isPreconnected hJ ?_ hcJ ?_
    · rw [← image_Ioo_eq hc]; exact isPreconnected_image_Ioo c
    · obtain ⟨p, hpc, hpJ⟩ := hin
      refine ⟨p, ⟨hpc, ?_⟩, hpJ⟩
      rintro (rfl | rfl)
      exacts [hpJ.2 ha, hpJ.2 hb]
  exact fun t ht => hsub ⟨t, ht, rfl⟩

/-- **Theta-curve theorem** (shape of HOL Light `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE` and Isabelle
`split_inside_simple_closed_curve`). Three arcs `c₁, c₂, c` from `a` to `b`, pairwise meeting
exactly in `{a, b}`, with `c` meeting the inside of the Jordan curve `c₁ ∪ c₂`: the insides of
`c₁ ∪ c` and `c₂ ∪ c` are disjoint, and together with the relative interior of `c` they make up
the inside of `c₁ ∪ c₂`. (HOL Light's hypothesis `~(a = b)` is implied by injectivity.) -/
theorem theta_curve_inside_cases {a b : ℂ} {c₁ c₂ c : Path a b}
    (h₁ : Injective c₁) (h₂ : Injective c₂) (hc : Injective c)
    (h₁₂ : range c₁ ∩ range c₂ = {a, b}) (h₁c : range c₁ ∩ range c = {a, b})
    (h₂c : range c₂ ∩ range c = {a, b})
    (hin : (range c ∩ inside (range c₁ ∪ range c₂)).Nonempty) :
    Disjoint (inside (range c₁ ∪ range c)) (inside (range c₂ ∪ range c)) ∧
      inside (range c₁ ∪ range c) ∪ inside (range c₂ ∪ range c) ∪ (range c \ {a, b}) =
        inside (range c₁ ∪ range c₂) := by
  set J := range c₁ ∪ range c₂ with hJdef
  have hJ : IsJordanCurve J := isJordanCurve_range_union_range_of_inter_eq_pair h₁ h₂ h₁₂
  have hcJ : Disjoint (range c \ {a, b}) J := by
    rw [disjoint_left]
    rintro p ⟨hpc, hpab⟩ (hp1 | hp2)
    · exact hpab (h₁c ▸ ⟨hp1, hpc⟩)
    · exact hpab (h₂c ▸ ⟨hp2, hpc⟩)
  have haJ : a ∈ J := Or.inl c₁.source_mem_range
  have hbJ : b ∈ J := Or.inl c₁.target_mem_range
  have hcut : c.IsCrosscut (inside J) := isCrosscut_inside hJ hc haJ hbJ hcJ hin
  have hfr : frontier (inside J) = J := hJ.frontier_filledHull_sdiff
  have hUo : IsOpen (inside J) := isOpen_inside hJ.isClosed
  have hUb : Bornology.IsBounded (inside J) := isBounded_inside hJ.isCompact.isBounded
  have hUJ : IsJordanCurve (frontier (inside J)) := by rw [hfr]; exact hJ
  obtain ⟨hdisj, hunion⟩ := hcut.disjoint_and_union_filledHull_sdiff hUo hUb hUJ h₁ h₂
    (by rw [hfr]; exact subset_union_left) (by rw [hfr]; exact subset_union_right) h₁₂
  have e₁ : range c₁ ∪ range c = range c ∪ range c₁ := union_comm _ _
  have e₂ : range c₂ ∪ range c = range c ∪ range c₂ := union_comm _ _
  refine ⟨by rw [inside, inside, e₁, e₂]; exact hdisj, ?_⟩
  have hrel : range c \ {a, b} ⊆ inside J := by
    rw [← image_Ioo_eq hc]; exact fun p ⟨t, ht, hp⟩ => hp ▸ hcut.mapsTo_interior ht
  have hint : inside J ∩ range c ⊆ range c \ {a, b} := by
    rintro p ⟨hpU, hpc⟩
    refine ⟨hpc, ?_⟩
    rintro (rfl | rfl)
    exacts [hpU.2 haJ, hpU.2 hbJ]
  rw [inside, inside, e₁, e₂, hunion]
  ext p
  constructor
  · rintro (⟨hp, -⟩ | hp)
    exacts [hp, hrel hp]
  · intro hp
    by_cases hpc : p ∈ range c
    · exact Or.inr (hint ⟨hp, hpc⟩)
    · exact Or.inl ⟨hp, hpc⟩

/-- **Cross-cut corollary.** Let the Jordan curve `J` be split at `a ≠ b` into two arcs `α, β`
from `a` to `b` (`range α ∪ range β = J`, `range α ∩ range β = {a, b}`), and let `τ` be an arc
from `a` to `b` whose relative interior lies in the open domain `inside J`. Then:
1. `range τ ∪ range α` and `range τ ∪ range β` are Jordan curves;
2. their insides are disjoint and, with the relative interior of `τ`, make up `inside J`;
3. closed form: their filled hulls cover `filledHull J` and meet exactly in `range τ`;
4. exactly two pieces: every connected component of `inside J \ range τ` is one of the two
   insides, and both insides are such components. -/
theorem crosscut_split {a b : ℂ} {α β τ : Path a b} (hα : Injective α) (hβ : Injective β)
    (hτ : Injective τ) (hαβ : range α ∩ range β = {a, b})
    (hτin : range τ \ {a, b} ⊆ inside (range α ∪ range β)) :
    IsJordanCurve (range τ ∪ range α) ∧ IsJordanCurve (range τ ∪ range β) ∧
      Disjoint (inside (range τ ∪ range α)) (inside (range τ ∪ range β)) ∧
      inside (range τ ∪ range α) ∪ inside (range τ ∪ range β) ∪ (range τ \ {a, b}) =
        inside (range α ∪ range β) ∧
      filledHull (range τ ∪ range α) ∪ filledHull (range τ ∪ range β) =
        filledHull (range α ∪ range β) ∧
      filledHull (range τ ∪ range α) ∩ filledHull (range τ ∪ range β) = range τ ∧
      (∀ z ∈ inside (range α ∪ range β) \ range τ,
        connectedComponentIn (inside (range α ∪ range β) \ range τ) z =
            inside (range τ ∪ range α) ∨
          connectedComponentIn (inside (range α ∪ range β) \ range τ) z =
            inside (range τ ∪ range β)) ∧
      (∀ z ∈ inside (range τ ∪ range α),
        connectedComponentIn (inside (range α ∪ range β) \ range τ) z =
          inside (range τ ∪ range α)) ∧
      (∀ z ∈ inside (range τ ∪ range β),
        connectedComponentIn (inside (range α ∪ range β) \ range τ) z =
          inside (range τ ∪ range β)) := by
  set J := range α ∪ range β with hJdef
  have hJ : IsJordanCurve J := isJordanCurve_range_union_range_of_inter_eq_pair hα hβ hαβ
  have hfr : frontier (inside J) = J := hJ.frontier_filledHull_sdiff
  have hUo : IsOpen (inside J) := isOpen_inside hJ.isClosed
  have hUb : Bornology.IsBounded (inside J) := isBounded_inside hJ.isCompact.isBounded
  have hUJ : IsJordanCurve (frontier (inside J)) := by rw [hfr]; exact hJ
  have hcut : τ.IsCrosscut (inside J) := by
    refine ⟨hτ, by rw [hfr]; exact Or.inl α.source_mem_range,
      by rw [hfr]; exact Or.inl α.target_mem_range, ?_⟩
    intro t ht
    exact hτin ((image_Ioo_eq hτ).subset ⟨t, ht, rfl⟩)
  have hαf : range α ⊆ frontier (inside J) := by rw [hfr]; exact subset_union_left
  have hβf : range β ⊆ frontier (inside J) := by rw [hfr]; exact subset_union_right
  have hJα := hcut.isJordanCurve_range_union_range hUo hα hαf
  have hJβ := hcut.isJordanCurve_range_union_range hUo hβ hβf
  obtain ⟨hdisj, hunion⟩ := hcut.disjoint_and_union_filledHull_sdiff hUo hUb hUJ hα hβ hαf hβf hαβ
  have hcl : closure (inside J) = filledHull J := hJ.closure_filledHull_sdiff
  have hcov := hcut.filledHull_union_filledHull_eq_closure hUo hUb hUJ hα hβ hαf hβf hαβ
  have hcap := hcut.filledHull_inter_filledHull_eq_range hUo hUb hUJ hα hβ hαf hβf hαβ
  have hrel : range τ \ {a, b} ⊆ inside J := hτin
  have hint : inside J ∩ range τ ⊆ range τ \ {a, b} := by
    rintro p ⟨hpU, hpc⟩
    refine ⟨hpc, ?_⟩
    rintro (rfl | rfl)
    exacts [hpU.2 (Or.inl α.source_mem_range), hpU.2 (Or.inl α.target_mem_range)]
  have hcompα : ∀ z ∈ inside (range τ ∪ range α),
      connectedComponentIn (inside J \ range τ) z = inside (range τ ∪ range α) :=
    fun z hz => hcut.connectedComponentIn_eq_filledHull_sdiff hUo hUb hUJ hα hαf hz
  have hcompβ : ∀ z ∈ inside (range τ ∪ range β),
      connectedComponentIn (inside J \ range τ) z = inside (range τ ∪ range β) :=
    fun z hz => hcut.connectedComponentIn_eq_filledHull_sdiff hUo hUb hUJ hβ hβf hz
  refine ⟨hJα, hJβ, hdisj, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [inside, inside, hunion]
    ext p
    constructor
    · rintro (⟨hp, -⟩ | hp)
      exacts [hp, hrel hp]
    · intro hp
      by_cases hpc : p ∈ range τ
      · exact Or.inr (hint ⟨hp, hpc⟩)
      · exact Or.inl ⟨hp, hpc⟩
  · exact hcov.trans hcl
  · exact hcap
  · intro z hz
    rw [← hunion] at hz
    rcases hz with hz | hz
    exacts [Or.inl (hcompα z hz), Or.inr (hcompβ z hz)]
  · exact hcompα
  · exact hcompβ

end L33
