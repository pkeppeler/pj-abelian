import L33Topology.Theta

/-!
# Local sides of a Jordan curve

Two elementary consequences of the Jordan curve theorem used in lines/L10/NOTES.md sec. 9.2
("the two local sides of an arc of a Jordan curve lie in different complementary components")
and sec. 11.3 Step 2 ("a connected open arc missing the boundary and having points inside is
inside"):

* `L33.notMem_filledHull_of_unbounded`: a point joined to infinity by a connected unbounded set
  missing `J` is outside `J`.
* `L33.local_sides`: if near a point `x₀` of a Jordan curve `J` the complement of `J` splits into
  two connected pieces `N₁`, `N₂`, then one piece is inside `J` and the other outside.
-/

open Set Function TauCeti

namespace L33

/-- The outside of a Jordan curve, `(filledHull J)ᶜ`. -/
noncomputable def outside (K : Set ℂ) : Set ℂ := (filledHull K)ᶜ

theorem isOpen_outside {J : Set ℂ} (hJ : IsJordanCurve J) : IsOpen (outside J) :=
  hJ.isClosed.isClosed_filledHull.isOpen_compl

theorem disjoint_inside_outside (K : Set ℂ) : Disjoint (inside K) (outside K) :=
  disjoint_compl_right.mono_left sdiff_subset

theorem compl_eq_inside_union_outside (K : Set ℂ) : Kᶜ = inside K ∪ outside K := by
  ext p
  simp only [mem_compl_iff, mem_union, inside, outside, mem_sdiff]
  constructor
  · intro hp
    by_cases h : p ∈ filledHull K
    · exact Or.inl ⟨h, hp⟩
    · exact Or.inr h
  · rintro (⟨-, h⟩ | h)
    · exact h
    · exact fun hK => h (subset_filledHull hK)

/-- A point on a connected unbounded set missing `J` is outside `J`. -/
theorem notMem_filledHull_of_unbounded {J S : Set ℂ} {p : ℂ} (hS : IsPreconnected S) (hp : p ∈ S)
    (hSJ : Disjoint S J) (hSu : ¬ Bornology.IsBounded S) : p ∉ filledHull J := by
  intro hpJ
  have hsub : S ⊆ connectedComponentIn Jᶜ p :=
    hS.subset_connectedComponentIn hp (subset_compl_iff_disjoint_right.mpr hSJ)
  exact hSu ((mem_filledHull_iff.mp hpJ).subset hsub)

/-- A preconnected set missing a Jordan curve lies inside it or outside it. -/
theorem subset_inside_or_subset_outside {J S : Set ℂ} (hJ : IsJordanCurve J)
    (hS : IsPreconnected S) (hSJ : Disjoint S J) : S ⊆ inside J ∨ S ⊆ outside J := by
  have hsub : S ⊆ inside J ∪ outside J :=
    (compl_eq_inside_union_outside J) ▸ subset_compl_iff_disjoint_right.mpr hSJ
  rcases S.eq_empty_or_nonempty with rfl | ⟨p, hp⟩
  · exact Or.inl (empty_subset _)
  rcases hsub hp with h | h
  · exact Or.inl (hS.subset_left_of_subset_union (isOpen_inside hJ.isClosed) (isOpen_outside hJ)
      (disjoint_inside_outside J) hsub ⟨p, hp, h⟩)
  · exact Or.inr (hS.subset_right_of_subset_union (isOpen_inside hJ.isClosed) (isOpen_outside hJ)
      (disjoint_inside_outside J) hsub ⟨p, hp, h⟩)

/-- Every neighbourhood of a point of a Jordan curve meets its inside. -/
theorem inside_inter_nonempty {J N : Set ℂ} (hJ : IsJordanCurve J) {x₀ : ℂ} (hx : x₀ ∈ J)
    (hN : IsOpen N) (hxN : x₀ ∈ N) : (N ∩ inside J).Nonempty := by
  have hfr : x₀ ∈ frontier (inside J) := hJ.frontier_filledHull_sdiff.symm ▸ hx
  obtain ⟨y, hyN, hy⟩ := mem_closure_iff.mp (frontier_subset_closure hfr) N hN hxN
  exact ⟨y, hyN, hy⟩

/-- Every neighbourhood of a point of a Jordan curve meets its outside. -/
theorem outside_inter_nonempty {J N : Set ℂ} (hJ : IsJordanCurve J) {x₀ : ℂ} (hx : x₀ ∈ J)
    (hN : IsOpen N) (hxN : x₀ ∈ N) : (N ∩ outside J).Nonempty := by
  have hfr : x₀ ∈ frontier (outside J) := by
    rw [outside, frontier_compl, hJ.frontier_filledHull]; exact hx
  obtain ⟨y, hyN, hy⟩ := mem_closure_iff.mp (frontier_subset_closure hfr) N hN hxN
  exact ⟨y, hyN, hy⟩

/-- **Local sides.** If near a point `x₀` of a Jordan curve `J` the complement of `J` in an open
neighbourhood `N` of `x₀` is the union of two preconnected sets, then one of them lies inside
`J` and the other outside. -/
theorem local_sides {J N N₁ N₂ : Set ℂ} (hJ : IsJordanCurve J) {x₀ : ℂ} (hx : x₀ ∈ J)
    (hN : IsOpen N) (hxN : x₀ ∈ N) (hsplit : N \ J = N₁ ∪ N₂) (h₁ : IsPreconnected N₁)
    (h₂ : IsPreconnected N₂) :
    (N₁ ⊆ inside J ∧ N₂ ⊆ outside J) ∨ (N₂ ⊆ inside J ∧ N₁ ⊆ outside J) := by
  have hN₁J : Disjoint N₁ J := by
    rw [← subset_compl_iff_disjoint_right]
    intro p hp
    have : p ∈ N \ J := by rw [hsplit]; exact Or.inl hp
    exact this.2
  have hN₂J : Disjoint N₂ J := by
    rw [← subset_compl_iff_disjoint_right]
    intro p hp
    have : p ∈ N \ J := by rw [hsplit]; exact Or.inr hp
    exact this.2
  -- the inside and the outside both meet `N₁ ∪ N₂`
  have hmeet : ∀ W : Set ℂ, (N ∩ W).Nonempty → Disjoint W J → (W ∩ (N₁ ∪ N₂)).Nonempty := by
    rintro W ⟨y, hyN, hyW⟩ hWJ
    have : y ∈ N \ J := ⟨hyN, hWJ.notMem_of_mem_left hyW⟩
    rw [hsplit] at this
    exact ⟨y, hyW, this⟩
  obtain ⟨y, hyI, hy⟩ := hmeet _ (inside_inter_nonempty hJ hx hN hxN) (disjoint_inside J)
  obtain ⟨w, hwO, hw⟩ := hmeet _ (outside_inter_nonempty hJ hx hN hxN)
    (disjoint_compl_left.mono_right subset_filledHull)
  have hIO := disjoint_inside_outside J
  rcases subset_inside_or_subset_outside hJ h₁ hN₁J with hA | hA <;>
    rcases subset_inside_or_subset_outside hJ h₂ hN₂J with hB | hB
  · exfalso
    rcases hw with hw | hw
    exacts [hIO.notMem_of_mem_left (hA hw) hwO, hIO.notMem_of_mem_left (hB hw) hwO]
  · exact Or.inl ⟨hA, hB⟩
  · exact Or.inr ⟨hB, hA⟩
  · exfalso
    rcases hy with hy | hy
    exacts [hIO.notMem_of_mem_left hyI (hA hy), hIO.notMem_of_mem_left hyI (hB hy)]

/-- **Placement by local sides** (NOTES sec. 9.2, "A1 and A2 inside J_ab"). Near a point `x₀` of a
Jordan curve `J` the complement splits into two connected pieces `N₁` (the side above the seam)
and `N₂` (below). A point `q ∈ N₁` lies on a connected unbounded set missing `J` (the vertical
ray upward). Then every set meeting `N₂` meets the inside of `J`. -/
theorem meets_inside_of_local_sides {J N N₁ N₂ R A : Set ℂ} (hJ : IsJordanCurve J) {x₀ q : ℂ}
    (hx : x₀ ∈ J) (hN : IsOpen N) (hxN : x₀ ∈ N) (hsplit : N \ J = N₁ ∪ N₂)
    (h₁ : IsPreconnected N₁) (h₂ : IsPreconnected N₂) (hq : q ∈ N₁) (hR : IsPreconnected R)
    (hqR : q ∈ R) (hRJ : Disjoint R J) (hRu : ¬ Bornology.IsBounded R)
    (hA : (A ∩ N₂).Nonempty) : (A ∩ inside J).Nonempty := by
  have hqout : q ∉ filledHull J := notMem_filledHull_of_unbounded hR hqR hRJ hRu
  rcases local_sides hJ hx hN hxN hsplit h₁ h₂ with ⟨hin, -⟩ | ⟨hin, -⟩
  · exact absurd (hin hq).1 hqout
  · obtain ⟨p, hpA, hp⟩ := hA
    exact ⟨p, hpA, hin hp⟩

/-- **A Jordan domain is the inside of its boundary.** A bounded open set whose frontier is the
Jordan curve `F` is `inside F`. Used as: int fill(a, m, b) = `inside F` once (A) gives that the
fill's interior is bounded with frontier the three arcs. -/
theorem eq_inside_of_frontier_eq {U F : Set ℂ} (hF : IsJordanCurve F) (hUo : IsOpen U)
    (hUb : Bornology.IsBounded U) (hfr : frontier U = F) : U = inside F := by
  subst hfr
  exact hF.eq_filledHull_sdiff_of_isOpen_of_isBounded hUo hUb

end L33
