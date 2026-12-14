import L33Topology.Arcs

/-!
# Arcs as sets

`L33.IsArc A x y`: `A` is the range of an injective path from `x` to `y`. Gluing, reversal, the
Jordan curve made of two arcs, and the cross-cut corollary in set form.
-/

open Set Function TauCeti

namespace L33

/-- `A` is an arc from `x` to `y`. -/
def IsArc (A : Set ℂ) (x y : ℂ) : Prop := ∃ γ : Path x y, Injective γ ∧ range γ = A

namespace IsArc

variable {A B : Set ℂ} {x y z : ℂ}

theorem left_mem (h : IsArc A x y) : x ∈ A := by
  obtain ⟨γ, -, rfl⟩ := h; exact γ.source_mem_range

theorem right_mem (h : IsArc A x y) : y ∈ A := by
  obtain ⟨γ, -, rfl⟩ := h; exact γ.target_mem_range

theorem ne (h : IsArc A x y) : x ≠ y := by
  obtain ⟨γ, hγ, -⟩ := h
  intro hxy
  have : (0 : unitInterval) = 1 := hγ (by rw [γ.source, γ.target, hxy])
  exact zero_ne_one this

theorem symm (h : IsArc A x y) : IsArc A y x := by
  obtain ⟨γ, hγ, rfl⟩ := h
  exact ⟨γ.symm, injective_symm hγ, range_symm γ⟩

theorem union (hA : IsArc A x y) (hB : IsArc B y z) (h : A ∩ B ⊆ {y}) : IsArc (A ∪ B) x z := by
  obtain ⟨γ, hγ, rfl⟩ := hA
  obtain ⟨δ, hδ, rfl⟩ := hB
  exact ⟨γ.trans δ, injective_trans hγ hδ h, range_trans γ δ⟩

theorem isCompact (h : IsArc A x y) : IsCompact A := by
  obtain ⟨γ, -, rfl⟩ := h; exact isCompact_range γ.continuous

theorem isClosed (h : IsArc A x y) : IsClosed A := h.isCompact.isClosed

theorem isPreconnected_relint (h : IsArc A x y) : IsPreconnected (A \ {x, y}) := by
  obtain ⟨γ, hγ, rfl⟩ := h
  rw [← image_Ioo_eq hγ]
  exact isPreconnected_image_Ioo γ

theorem nonempty_relint (h : IsArc A x y) : (A \ {x, y}).Nonempty := by
  obtain ⟨γ, hγ, rfl⟩ := h
  rw [← image_Ioo_eq hγ]
  refine ⟨γ ⟨1 / 2, by norm_num, by norm_num⟩, _, ⟨?_, ?_⟩, rfl⟩
  · show ((0 : unitInterval) : ℝ) < 1 / 2; norm_num
  · show (1 / 2 : ℝ) < ((1 : unitInterval) : ℝ); norm_num

/-- The relative interior accumulates at the first endpoint. -/
theorem left_mem_closure_relint (h : IsArc A x y) : x ∈ closure (A \ {x, y}) := by
  obtain ⟨γ, hγ, rfl⟩ := h
  rw [← image_Ioo_eq hγ]
  have hseq : Filter.Tendsto (fun n : ℕ => (⟨1 / (n + 2), by positivity,
      by rw [div_le_one (by positivity)]; linarith [(n.cast_nonneg : (0 : ℝ) ≤ n)]⟩ :
      unitInterval)) Filter.atTop (nhds 0) := by
    rw [tendsto_subtype_rng]
    have : Filter.Tendsto (fun n : ℕ => (1 : ℝ) / ((n : ℝ) + 2)) Filter.atTop (nhds 0) := by
      have h0 : Filter.Tendsto (fun n : ℕ => (1 : ℝ) / ((n : ℝ) + 1)) Filter.atTop (nhds 0) :=
        tendsto_one_div_add_atTop_nhds_zero_nat
      have h2 := h0.comp (Filter.tendsto_add_atTop_nat 1)
      refine h2.congr fun n => ?_
      simp only [Function.comp_apply, Nat.cast_add, Nat.cast_one]
      ring_nf
    simpa using this
  have hlim := (γ.continuous.tendsto 0).comp hseq
  rw [γ.source] at hlim
  refine mem_closure_of_tendsto hlim (Filter.Eventually.of_forall fun n => ⟨_, ⟨?_, ?_⟩, rfl⟩)
  · show (0 : ℝ) < 1 / ((n : ℝ) + 2); positivity
  · show 1 / ((n : ℝ) + 2) < 1
    rw [div_lt_one (by positivity)]; linarith [(n.cast_nonneg : (0 : ℝ) ≤ n)]

theorem right_mem_closure_relint (h : IsArc A x y) : y ∈ closure (A \ {x, y}) := by
  have := h.symm.left_mem_closure_relint
  rwa [pair_comm] at this

/-- Two arcs between the same points, meeting only there, form a Jordan curve. -/
theorem isJordanCurve_union (hA : IsArc A x y) (hB : IsArc B x y) (h : A ∩ B ⊆ {x, y}) :
    IsJordanCurve (A ∪ B) := by
  obtain ⟨γ, hγ, rfl⟩ := hA
  obtain ⟨δ, hδ, rfl⟩ := hB
  refine isJordanCurve_range_union_range_of_inter_eq_pair hγ hδ (Subset.antisymm h ?_)
  rintro p (rfl | rfl)
  exacts [⟨γ.source_mem_range, δ.source_mem_range⟩, ⟨γ.target_mem_range, δ.target_mem_range⟩]

end IsArc

/-- **Cross-cut corollary, set form.** A Jordan curve `A ∪ B` made of two arcs from `x` to `y`
meeting only at `x, y`, cut by an arc `T` from `x` to `y` whose relative interior lies in its
inside. -/
theorem crosscut_split_set {A B T : Set ℂ} {x y : ℂ} (hA : IsArc A x y) (hB : IsArc B x y)
    (hAB : A ∩ B ⊆ {x, y}) (hT : IsArc T x y) (hTin : T \ {x, y} ⊆ inside (A ∪ B)) :
    IsJordanCurve (T ∪ A) ∧ IsJordanCurve (T ∪ B) ∧
      Disjoint (inside (T ∪ A)) (inside (T ∪ B)) ∧
      inside (T ∪ A) ∪ inside (T ∪ B) ∪ (T \ {x, y}) = inside (A ∪ B) ∧
      filledHull (T ∪ A) ∪ filledHull (T ∪ B) = filledHull (A ∪ B) ∧
      filledHull (T ∪ A) ∩ filledHull (T ∪ B) = T ∧
      filledHull (T ∪ A) ∩ (A ∪ B) = A ∧ filledHull (T ∪ B) ∩ (A ∪ B) = B := by
  obtain ⟨α, hα, rfl⟩ := hA
  obtain ⟨β, hβ, rfl⟩ := hB
  obtain ⟨τ, hτ, rfl⟩ := hT
  have hαβ : range α ∩ range β = {x, y} := by
    refine Subset.antisymm hAB ?_
    rintro p (rfl | rfl)
    exacts [⟨α.source_mem_range, β.source_mem_range⟩, ⟨α.target_mem_range, β.target_mem_range⟩]
  obtain ⟨h1, h2, h3, h4, h5, h6, -⟩ := crosscut_split hα hβ hτ hαβ hTin
  refine ⟨h1, h2, h3, h4, h5, h6, ?_, ?_⟩
  all_goals
    have hJ : IsJordanCurve (range α ∪ range β) :=
      isJordanCurve_range_union_range_of_inter_eq_pair hα hβ hαβ
    have hfr : frontier (inside (range α ∪ range β)) = range α ∪ range β :=
      hJ.frontier_filledHull_sdiff
    have hUo : IsOpen (inside (range α ∪ range β)) := isOpen_inside hJ.isClosed
    have hUb : Bornology.IsBounded (inside (range α ∪ range β)) :=
      isBounded_inside hJ.isCompact.isBounded
    have hUJ : IsJordanCurve (frontier (inside (range α ∪ range β))) := by rw [hfr]; exact hJ
    have hcut : τ.IsCrosscut (inside (range α ∪ range β)) := by
      refine ⟨hτ, by rw [hfr]; exact Or.inl α.source_mem_range,
        by rw [hfr]; exact Or.inl α.target_mem_range, ?_⟩
      intro t ht
      exact hTin ((image_Ioo_eq hτ).subset ⟨t, ht, rfl⟩)
  · have := hcut.filledHull_range_union_range_inter_frontier hUo hUb hUJ
      (α := α) (by rw [hfr]; exact subset_union_left)
    rwa [hfr] at this
  · have := hcut.filledHull_range_union_range_inter_frontier hUo hUb hUJ
      (α := β) (by rw [hfr]; exact subset_union_right)
    rwa [hfr] at this

end L33
