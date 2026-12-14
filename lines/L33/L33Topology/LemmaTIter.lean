import L33Topology.LemmaT
import L33Topology.Nested

/-!
# Lemma T (iv) (lines/L10/NOTES.md sec. 7.4): iterating (iii) over the Farey tree

Nodes of the subtree of `[a, b]` are `σ : List Bool` (the root is `[]`; the children of `σ` are
`false :: σ` for `[a, m]` and `true :: σ` for `[m, b]`). Each node carries the plane graph of
C2 (`LemmaT`), and the children's curves `J_{am}`, `J_{mb}` are the parent's
(`hL`, `hR`, equalities of curves as sets).

The cells of a node: the insides of its fill `F` and patch `P`, and the relative interiors of its
cut arcs A1, A2, A3.

* `cover_depth`: the inside of the root gap is the union of the cells of the nodes of depth `< d`
  and the insides of the gaps of depth `d`; the depth-`d` gaps are pairwise disjoint.
* `cover_limit` ((iv), with (G3)): if the gaps of depth `d` lie in balls of radius `ε d → 0` and
  each gap curve meets the root seam arc, then the inside of the root gap is the union of all
  cells; equivalently the closed root gap is its boundary curve plus all cells ("every point of
  cl G(a, b) is in an open fill, an open patch, on an arc, or on the seam").
* `cells_disjoint`: cells of different nodes are disjoint (within one node: C2).
-/

open Set Function Filter Topology Metric TauCeti

namespace L33.LemmaTIter

open LemmaT

/-- The hypotheses of C2 at one node. -/
structure NodeHyps (G : PlaneGraph LemmaT.src LemmaT.tgt) : Prop where
  hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty
  hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty
  hfillA : Disjoint (inside (G.EU {8, 5, 0})) (G.E 6 ∪ G.E 7)
  hfillD : (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty

variable {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
  (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
  (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})

/-- The gap curve `J_σ`. -/
def J (G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt) (σ : List Bool) : Set ℂ :=
  (G σ).EU {0, 1, 2, 3, 4, 5}

/-- The cells of a node: open fill, open patch, open cut arcs. -/
noncomputable def cells (G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt) (σ : List Bool) : Set ℂ :=
  inside ((G σ).EU {8, 5, 0}) ∪ inside ((G σ).EU {8, 7, 6}) ∪
    ((G σ).E 6 \ {(G σ).v 1, (G σ).v 4}) ∪ ((G σ).E 7 \ {(G σ).v 2, (G σ).v 4}) ∪
    ((G σ).E 8 \ {(G σ).v 1, (G σ).v 2})

include hG hL hR in
/-- One node: its gap is its two child gaps plus its cells, all disjoint. -/
theorem node (σ : List Bool) :
    IsJordanCurve (J G σ) ∧
      inside (J G σ) = inside (J G (false :: σ)) ∪ inside (J G (true :: σ)) ∪ cells G σ ∧
      Disjoint (inside (J G (false :: σ))) (inside (J G (true :: σ))) ∧
      Disjoint (inside (J G (false :: σ))) (cells G σ) ∧
      Disjoint (inside (J G (true :: σ))) (cells G σ) := by
  obtain ⟨hJ, -, -, -, -, hu, hp⟩ :=
    lemmaT (G σ) (hG σ).hA1 (hG σ).hA2 (hG σ).hfillA (hG σ).hfillD
  have eL : J G (false :: σ) = (G σ).EU {6, 2, 1} := hL σ
  have eR : J G (true :: σ) = (G σ).EU {7, 3, 4} := hR σ
  have d : ∀ i j : Fin 7, i ≠ j → Disjoint _ _ := fun i j h => hp h
  refine ⟨hJ, ?_, ?_, ?_, ?_⟩
  · rw [eL, eR, J, hu, cells]
    ext p; simp only [mem_union]; tauto
  · rw [eL, eR]; exact d 0 1 (by decide)
  · rw [eL, cells]
    simp only [disjoint_union_right]
    exact ⟨⟨⟨⟨d 0 2 (by decide), d 0 3 (by decide)⟩, d 0 4 (by decide)⟩, d 0 5 (by decide)⟩,
      d 0 6 (by decide)⟩
  · rw [eR, cells]
    simp only [disjoint_union_right]
    exact ⟨⟨⟨⟨d 1 2 (by decide), d 1 3 (by decide)⟩, d 1 4 (by decide)⟩, d 1 5 (by decide)⟩,
      d 1 6 (by decide)⟩

include hG hL hR in
theorem child_subset (b : Bool) (σ : List Bool) : inside (J G (b :: σ)) ⊆ inside (J G σ) := by
  obtain ⟨-, hu, -⟩ := node hG hL hR σ
  intro p hp
  rw [hu]
  cases b
  · exact Or.inl (Or.inl hp)
  · exact Or.inl (Or.inr hp)

include hG hL hR in
theorem cells_subset (σ : List Bool) : cells G σ ⊆ inside (J G σ) := by
  obtain ⟨-, hu, -⟩ := node hG hL hR σ
  intro p hp; rw [hu]; exact Or.inr hp

include hG hL hR in
/-- Descendants' gaps lie in the ancestors' gaps. -/
theorem append_subset (τ σ : List Bool) : inside (J G (τ ++ σ)) ⊆ inside (J G σ) := by
  induction τ with
  | nil => exact subset_rfl
  | cons b τ ih => exact (child_subset hG hL hR b (τ ++ σ)).trans ih

include hG hL hR in
/-- Gaps of the same depth are pairwise disjoint. -/
theorem depth_disjoint (d : ℕ) : ∀ σ τ : List Bool, σ.length = d → τ.length = d → σ ≠ τ →
    Disjoint (inside (J G σ)) (inside (J G τ)) := by
  induction d with
  | zero =>
    intro σ τ hσ hτ hne
    rw [List.length_eq_zero_iff] at hσ hτ
    exact absurd (hσ.trans hτ.symm) hne
  | succ d ih =>
    intro σ τ hσ hτ hne
    obtain ⟨b, σ', rfl⟩ : ∃ b σ', σ = b :: σ' := by
      cases σ with
      | nil => simp at hσ
      | cons b σ' => exact ⟨b, σ', rfl⟩
    obtain ⟨c, τ', rfl⟩ : ∃ c τ', τ = c :: τ' := by
      cases τ with
      | nil => simp at hτ
      | cons c τ' => exact ⟨c, τ', rfl⟩
    simp only [List.length_cons, Nat.add_right_cancel_iff] at hσ hτ
    by_cases h : σ' = τ'
    · subst h
      have hbc : b ≠ c := fun h' => hne (by rw [h'])
      obtain ⟨-, -, hd, -, -⟩ := node hG hL hR σ'
      cases b <;> cases c
      · exact absurd rfl hbc
      · exact hd
      · exact hd.symm
      · exact absurd rfl hbc
    · exact (ih σ' τ' hσ hτ h).mono (child_subset hG hL hR b σ') (child_subset hG hL hR c τ')

include hG hL hR in
/-- **Depth-`d` cover.** -/
theorem cover_depth (d : ℕ) :
    inside (J G []) = (⋃ σ ∈ {σ : List Bool | σ.length < d}, cells G σ) ∪
      (⋃ σ ∈ {σ : List Bool | σ.length = d}, inside (J G σ)) := by
  induction d with
  | zero =>
    ext p
    simp only [mem_union, mem_iUnion, mem_ofPred_eq, Nat.not_lt_zero, false_and, exists_false,
      false_or, List.length_eq_zero_iff, exists_prop, exists_eq_left]
  | succ d ih =>
    rw [ih]
    ext p
    simp only [mem_union, mem_iUnion, mem_ofPred_eq, exists_prop]
    constructor
    · rintro (⟨σ, hσ, hp⟩ | ⟨σ, hσ, hp⟩)
      · exact Or.inl ⟨σ, by omega, hp⟩
      · obtain ⟨-, hu, -⟩ := node hG hL hR σ
        rw [hu] at hp
        rcases hp with (hp | hp) | hp
        · exact Or.inr ⟨false :: σ, by simp [hσ], hp⟩
        · exact Or.inr ⟨true :: σ, by simp [hσ], hp⟩
        · exact Or.inl ⟨σ, by omega, hp⟩
    · rintro (⟨σ, hσ, hp⟩ | ⟨σ, hσ, hp⟩)
      · rcases Nat.lt_succ_iff_lt_or_eq.mp hσ with h | h
        · exact Or.inl ⟨σ, h, hp⟩
        · exact Or.inr ⟨σ, h, cells_subset hG hL hR σ hp⟩
      · obtain ⟨b, σ', rfl⟩ : ∃ b σ', σ = b :: σ' := by
          cases σ with
          | nil => simp at hσ
          | cons b σ' => exact ⟨b, σ', rfl⟩
        simp only [List.length_cons, Nat.add_right_cancel_iff] at hσ
        exact Or.inr ⟨σ', hσ, child_subset hG hL hR b σ' hp⟩

include hG hL hR in
/-- **Lemma T (iv).** With (G3) (gaps of depth `d` in balls of radius `ε d → 0`) and every gap
curve meeting the root seam arc `S([a, b]) = E2 ∪ E3` of the root graph, the open root gap is the
union of all cells. -/
theorem cover_limit {ε : ℕ → ℝ} (hε : Tendsto ε atTop (𝓝 0)) (c : List Bool → ℂ)
    (hball : ∀ σ, J G σ ⊆ closedBall (c σ) (ε σ.length))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ := by
  apply Subset.antisymm
  · intro p hp
    -- the root seam arc is closed and misses the open root gap
    have hsc : IsClosed ((G []).EU {2, 3}) := by
      have e : (G []).EU {2, 3} = (G []).E 2 ∪ (G []).E 3 := by
        rw [(G []).EU_insert, (G []).EU_singleton]
      rw [e]; exact ((G []).arc 2).isClosed.union ((G []).arc 3).isClosed
    have hps : p ∉ (G []).EU {2, 3} := fun h =>
      hp.2 ((G []).EU_mono (by decide) h)
    have hδ : 0 < infDist p ((G []).EU {2, 3}) := by
      obtain ⟨s, hs⟩ := hseam []
      exact (hsc.notMem_iff_infDist_pos ⟨s, hs.2⟩).mp hps
    obtain ⟨D, hD⟩ := (Metric.tendsto_atTop.mp hε) (infDist p ((G []).EU {2, 3}) / 3)
      (by positivity)
    have hcov := cover_depth hG hL hR D
    rw [hcov] at hp
    rcases hp with hp | hp
    · obtain ⟨σ, -, hσ⟩ := mem_iUnion₂.mp hp
      exact mem_iUnion.mpr ⟨σ, hσ⟩
    · exfalso
      obtain ⟨σ, hσ, hpσ⟩ := mem_iUnion₂.mp hp
      have hσ' : σ.length = D := hσ
      obtain ⟨s, hsJ, hsS⟩ := hseam σ
      have hball' := filledHull_subset_closedBall ⟨s, hsJ⟩ (hball σ)
      have h1 : dist p (c σ) ≤ ε σ.length := mem_closedBall.mp (hball' hpσ.1)
      have h2 : dist s (c σ) ≤ ε σ.length := mem_closedBall.mp (hball σ hsJ)
      have h3 : infDist p ((G []).EU {2, 3}) ≤ dist p s := infDist_le_dist_of_mem hsS
      have h4 := hD D le_rfl
      rw [Real.dist_eq, sub_zero] at h4
      have h5 := abs_lt.mp h4
      rw [hσ'] at h1 h2
      have := dist_triangle_right p s (c σ)
      linarith
  · intro p hp
    obtain ⟨σ, hσ⟩ := mem_iUnion.mp hp
    have := append_subset hG hL hR σ []
    rw [List.append_nil] at this
    exact this (cells_subset hG hL hR σ hσ)

include hG hL hR in
/-- (iv), closed form: the closed root gap is its boundary curve plus all cells. -/
theorem cover_limit_closed {ε : ℕ → ℝ} (hε : Tendsto ε atTop (𝓝 0)) (c : List Bool → ℂ)
    (hball : ∀ σ, J G σ ⊆ closedBall (c σ) (ε σ.length))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    filledHull (J G []) = J G [] ∪ ⋃ σ, cells G σ := by
  rw [← cover_limit hG hL hR hε c hball hseam]
  ext p
  constructor
  · intro h
    by_cases hp : p ∈ J G []
    · exact Or.inl hp
    · exact Or.inr ⟨h, hp⟩
  · rintro (h | h)
    · exact subset_filledHull h
    · exact h.1

include hG hL hR in
/-- Cells of different nodes are disjoint. -/
theorem cells_disjoint (σ τ : List Bool) (hne : σ ≠ τ) : Disjoint (cells G σ) (cells G τ) := by
  -- reduce to `σ.length ≤ τ.length`
  wlog hle : σ.length ≤ τ.length generalizing σ τ
  · exact (this τ σ hne.symm (by omega)).symm
  set k := τ.length - σ.length with hk
  set τ' := τ.drop k with hτ'
  have hτlen : τ'.length = σ.length := by rw [hτ', List.length_drop]; omega
  have hτsplit : τ = τ.take k ++ τ' := (List.take_append_drop k τ).symm
  have hsubτ : inside (J G τ) ⊆ inside (J G τ') := by
    have := append_subset hG hL hR (τ.take k) τ'
    rwa [← hτsplit] at this
  by_cases hst : τ' = σ
  · -- `τ` is a proper descendant of `σ`
    have hk0 : k ≠ 0 := by
      intro h0
      apply hne
      rw [← hst, hτ', h0, List.drop_zero]
    obtain ⟨k', hk'⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    have hlen : k' < τ.length := by omega
    set ρ := τ.drop k'
    have hρ : ρ = τ[k'] :: τ' := by
      show List.drop k' τ = τ[k'] :: List.drop k τ
      rw [List.drop_eq_getElem_cons hlen, hk']
    have hsubρ : inside (J G τ) ⊆ inside (J G ρ) := by
      have hsplit : τ = τ.take k' ++ ρ := (List.take_append_drop k' τ).symm
      have := append_subset hG hL hR (τ.take k') ρ
      rwa [← hsplit] at this
    rw [hρ, hst] at hsubρ
    obtain ⟨-, -, -, d0, d1⟩ := node hG hL hR σ
    have hc := (cells_subset hG hL hR τ).trans hsubρ
    cases h : τ[k']
    · rw [h] at hc; exact (d0.mono_left hc).symm
    · rw [h] at hc; exact (d1.mono_left hc).symm
  · exact (depth_disjoint hG hL hR σ.length σ τ' rfl hτlen (Ne.symm hst)).mono
      (cells_subset hG hL hR σ) ((cells_subset hG hL hR τ).trans hsubτ)

end L33.LemmaTIter
