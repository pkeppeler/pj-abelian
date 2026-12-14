import L33Topology.LocalSides

/-!
# C4, the nested regions shrinking to the corner (lines/L10/NOTES.md sec. 11.3, Step 3)

Closed regions `filledHull (R k)` (with `R k` the boundary curves), each the union of finitely
many closed pieces `filledHull (P k j)` and the next region `filledHull (R (k+1))`, all regions
containing the corner `O` and contained in balls about `O` with radii tending to `0`. Then the
first region minus the corner is the union of all pieces, and the insides of all pieces are
pairwise disjoint.
-/

open Set Function Filter Topology Metric TauCeti

namespace L33

theorem filledHull_subset_closedBall {K : Set ℂ} {O : ℂ} {ε : ℝ} (hK : K.Nonempty)
    (h : K ⊆ closedBall O ε) : filledHull K ⊆ closedBall O ε :=
  (filledHull_subset_closedConvexHull hK).trans
    (closedConvexHull_min h (convex_closedBall O ε) isClosed_closedBall)

variable {ι : Type*} {O : ℂ} {R : ℕ → Set ℂ} {P : ℕ → ι → Set ℂ} {ε : ℕ → ℝ}

theorem filledHull_antitone
    (hsplit : ∀ k, filledHull (R k) = (⋃ j, filledHull (P k j)) ∪ filledHull (R (k + 1))) :
    ∀ k, filledHull (R k) ⊆ filledHull (R 0) := by
  intro k
  induction k with
  | zero => exact subset_rfl
  | succ k ih =>
    have h : filledHull (R (k + 1)) ⊆ filledHull (R k) := by
      rw [hsplit k]; exact subset_union_right
    exact h.trans ih

/-- **Step 3 of Lemma G, abstractly.** -/
theorem nested_cover
    (hsplit : ∀ k, filledHull (R k) = (⋃ j, filledHull (P k j)) ∪ filledHull (R (k + 1)))
    (hO : ∀ k, O ∈ R k) (hball : ∀ k, R k ⊆ closedBall O (ε k))
    (hε : Tendsto ε atTop (𝓝 0)) :
    filledHull (R 0) \ {O} = (⋃ k, ⋃ j, filledHull (P k j)) \ {O} := by
  apply Subset.antisymm
  · rintro p ⟨hp, hpO⟩
    have hd : 0 < dist p O := dist_pos.mpr hpO
    obtain ⟨K, hK⟩ := (Metric.tendsto_atTop.mp hε) (dist p O) hd
    have hout : ∃ k, p ∉ filledHull (R k) := by
      refine ⟨K, fun h => ?_⟩
      have := filledHull_subset_closedBall ⟨O, hO K⟩ (hball K) h
      rw [mem_closedBall] at this
      have h2 := hK K le_rfl
      rw [Real.dist_eq, sub_zero] at h2
      linarith [le_abs_self (ε K)]
    classical
    set m := Nat.find hout with hm
    have hmout : p ∉ filledHull (R m) := Nat.find_spec hout
    have hm0 : m ≠ 0 := by
      intro h; rw [h] at hmout; exact hmout hp
    obtain ⟨m', hm'⟩ : ∃ m', m = m' + 1 := ⟨m - 1, by omega⟩
    have hin : p ∈ filledHull (R m') := by
      by_contra h
      have := Nat.find_min' hout h
      omega
    rw [hsplit m'] at hin
    rcases hin with h | h
    · exact ⟨mem_iUnion.mpr ⟨m', h⟩, hpO⟩
    · rw [← hm'] at h; exact absurd h hmout
  · rintro p ⟨hp, hpO⟩
    refine ⟨?_, hpO⟩
    obtain ⟨k, hk⟩ := mem_iUnion.mp hp
    refine filledHull_antitone hsplit k ?_
    rw [hsplit k]
    exact Or.inl hk

/-- Disjointness of the insides of all pieces. -/
theorem nested_disjoint (hRmono : ∀ k, inside (R (k + 1)) ⊆ inside (R k))
    (hPin : ∀ k j, inside (P k j) ⊆ inside (R k))
    (hPR : ∀ k j, Disjoint (inside (P k j)) (inside (R (k + 1))))
    (hPP : ∀ k j j', j ≠ j' → Disjoint (inside (P k j)) (inside (P k j'))) :
    ∀ k j k' j', (k, j) ≠ (k', j') → Disjoint (inside (P k j)) (inside (P k' j')) := by
  have hmono : ∀ a b, a ≤ b → inside (R b) ⊆ inside (R a) := by
    intro a b hab
    induction b, hab using Nat.le_induction with
    | base => exact subset_rfl
    | succ b _ ih => exact (hRmono b).trans ih
  have hlt : ∀ k j k' j', k < k' → Disjoint (inside (P k j)) (inside (P k' j')) :=
    fun k j k' j' h => (hPR k j).mono_right ((hPin k' j').trans (hmono (k + 1) k' h))
  intro k j k' j' hne
  rcases lt_trichotomy k k' with h | rfl | h
  · exact hlt k j k' j' h
  · exact hPP k j j' fun hj => hne (by rw [hj])
  · exact (hlt k' j' k j h).symm

end L33
