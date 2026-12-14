import L33Topology.LemmaTIter

/-!
# Closures of the patches (PROOF.md l. 394: "closures meet pairwise in single points (the contacts)")

* `L33.closure_inside_inter`: for two Jordan curves with disjoint insides, the closures of the
  insides meet exactly in the intersection of the curves.
* `L33.LemmaTIter.patch_closures_inter`: in the tree of Lemma T (iv), the closures of the patches
  of two different nodes meet exactly where their boundary curves meet. So they meet only at
  contacts as soon as the two boundary curves do. That arc-level fact is (G2c-side) via N 9.2:
  patch boundaries consist of fill arcs and closed fills meet only at shared contacts. It is
  taken as the hypothesis `hmeet`.
-/

open Set TauCeti

namespace L33

/-- **Two Jordan domains with disjoint insides have closures meeting exactly on the common part of
their boundaries.** -/
theorem closure_inside_inter {J J' : Set ℂ} (hJ : IsJordanCurve J) (hJ' : IsJordanCurve J')
    (h : Disjoint (inside J) (inside J')) :
    closure (inside J) ∩ closure (inside J') = J ∩ J' := by
  have c1 : closure (inside J) = filledHull J := hJ.closure_filledHull_sdiff
  have c2 : closure (inside J') = filledHull J' := hJ'.closure_filledHull_sdiff
  rw [c1, c2]
  apply Subset.antisymm
  · rintro p ⟨hp, hp'⟩
    -- a point of the open inside of one curve would have a neighbourhood meeting the other inside
    have k1 : p ∈ J := by
      by_contra hpJ
      have hin : p ∈ inside J := ⟨hp, hpJ⟩
      have : p ∈ closure (inside J') := c2 ▸ hp'
      obtain ⟨y, hy, hy'⟩ := mem_closure_iff.mp this _ (isOpen_inside hJ.isClosed) hin
      exact h.notMem_of_mem_left hy hy'
    have k2 : p ∈ J' := by
      by_contra hpJ'
      have hin : p ∈ inside J' := ⟨hp', hpJ'⟩
      have : p ∈ closure (inside J) := c1 ▸ hp
      obtain ⟨y, hy, hy'⟩ := mem_closure_iff.mp this _ (isOpen_inside hJ'.isClosed) hin
      exact h.notMem_of_mem_left hy' hy
    exact ⟨k1, k2⟩
  · rintro p ⟨hp, hp'⟩
    exact ⟨subset_filledHull hp, subset_filledHull hp'⟩

namespace LemmaTIter

open LemmaT

variable {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
  (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
  (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})

include hG in
theorem patch_jordan (σ : List Bool) : IsJordanCurve ((G σ).EU {8, 7, 6}) := by
  obtain ⟨-, -, -, -, h, -⟩ := lemmaT (G σ) (hG σ).hA1 (hG σ).hA2 (hG σ).hfillA (hG σ).hfillD
  exact h

include hG in
theorem fill_jordan (σ : List Bool) : IsJordanCurve ((G σ).EU {8, 5, 0}) := by
  obtain ⟨-, -, -, h, -⟩ := lemmaT (G σ) (hG σ).hA1 (hG σ).hA2 (hG σ).hfillA (hG σ).hfillD
  exact h

include hG hL hR in
/-- **Closures of the patches of two nodes** meet exactly where their boundary curves meet; hence
only at contacts if the boundary curves do. -/
theorem patch_closures_inter (σ τ : List Bool) (hne : σ ≠ τ) :
    closure (inside ((G σ).EU {8, 7, 6})) ∩ closure (inside ((G τ).EU {8, 7, 6})) =
      (G σ).EU {8, 7, 6} ∩ (G τ).EU {8, 7, 6} := by
  refine closure_inside_inter (patch_jordan hG σ) (patch_jordan hG τ) ?_
  have h := cells_disjoint hG hL hR σ τ hne
  refine h.mono ?_ ?_ <;> intro p hp <;> exact Or.inl (Or.inl (Or.inl (Or.inr hp)))

include hG hL hR in
/-- The same with a contact set: if the boundary curves of the two patches meet only in `K`,
the closed patches meet only in `K`. -/
theorem patch_closures_inter_subset (σ τ : List Bool) (hne : σ ≠ τ) {K : Set ℂ}
    (hmeet : (G σ).EU {8, 7, 6} ∩ (G τ).EU {8, 7, 6} ⊆ K) :
    closure (inside ((G σ).EU {8, 7, 6})) ∩ closure (inside ((G τ).EU {8, 7, 6})) ⊆ K := by
  rw [patch_closures_inter hG hL hR σ τ hne]; exact hmeet

include hG hL hR in
/-- Fills: the closed fills of two nodes meet exactly where their boundary curves meet. -/
theorem fill_closures_inter (σ τ : List Bool) (hne : σ ≠ τ) :
    closure (inside ((G σ).EU {8, 5, 0})) ∩ closure (inside ((G τ).EU {8, 5, 0})) =
      (G σ).EU {8, 5, 0} ∩ (G τ).EU {8, 5, 0} := by
  refine closure_inside_inter (fill_jordan hG σ) (fill_jordan hG τ) ?_
  have h := cells_disjoint hG hL hR σ τ hne
  refine h.mono ?_ ?_ <;> intro p hp <;> exact Or.inl (Or.inl (Or.inl (Or.inl hp)))

end LemmaTIter

end L33
