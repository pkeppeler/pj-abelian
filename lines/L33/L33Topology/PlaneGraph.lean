import L33Topology.IsArc

/-!
# Plane graphs made of arcs

A finite plane graph: vertices `v : Fin nV → ℂ` (distinct), edges `E i` that are arcs from
`v (src i)` to `v (tgt i)`, two distinct edges meeting only in common endpoints. This is the form
in which lines/L10/NOTES.md uses (G2c) + (A): "closed fills meet only at shared contacts", hence
arcs of different fills meet only at common contacts.

`EU S` is the union of the edges indexed by a finset `S`, `VS S` the finset of their endpoints.
Intersections of edge unions are computed by `inter_EU_subset`, which reduces every side condition
of the cross-cut steps to a `decide` on finsets.
-/

open Set Function TauCeti

namespace L33

/-- Endpoints of the edges in `S`. -/
def VS {nV nE : ℕ} (src tgt : Fin nE → Fin nV) (S : Finset (Fin nE)) : Finset (Fin nV) :=
  S.biUnion fun i => {src i, tgt i}

/-- A plane graph with the given incidence. -/
structure PlaneGraph {nV nE : ℕ} (src tgt : Fin nE → Fin nV) where
  v : Fin nV → ℂ
  E : Fin nE → Set ℂ
  v_inj : Injective v
  arc : ∀ i, IsArc (E i) (v (src i)) (v (tgt i))
  meet : ∀ i j, i ≠ j → E i ∩ E j ⊆ v '' ↑(({src i, tgt i} : Finset (Fin nV)) ∩ {src j, tgt j})

namespace PlaneGraph

variable {nV nE : ℕ} {src tgt : Fin nE → Fin nV} (G : PlaneGraph src tgt)

/-- Union of the edges in `S`. -/
def EU (S : Finset (Fin nE)) : Set ℂ := ⋃ i ∈ S, G.E i

theorem EU_singleton (i : Fin nE) : G.EU {i} = G.E i := by simp [EU]

theorem EU_insert (i : Fin nE) (S : Finset (Fin nE)) : G.EU (insert i S) = G.E i ∪ G.EU S := by
  simp [EU]

theorem EU_union (S T : Finset (Fin nE)) : G.EU (S ∪ T) = G.EU S ∪ G.EU T := by
  rw [EU, EU, EU, Finset.set_biUnion_union]

theorem subset_EU {i : Fin nE} {S : Finset (Fin nE)} (h : i ∈ S) : G.E i ⊆ G.EU S :=
  subset_biUnion_of_mem (u := G.E) h

theorem EU_mono {S T : Finset (Fin nE)} (h : S ⊆ T) : G.EU S ⊆ G.EU T :=
  biUnion_subset_biUnion_left h

theorem src_mem (i : Fin nE) : G.v (src i) ∈ G.E i := (G.arc i).left_mem

theorem tgt_mem (i : Fin nE) : G.v (tgt i) ∈ G.E i := (G.arc i).right_mem

/-- **Intersections of edge unions.** -/
theorem inter_EU_subset (S T : Finset (Fin nE)) :
    G.EU S ∩ G.EU T ⊆ G.EU (S ∩ T) ∪ G.v '' ↑(VS src tgt S ∩ VS src tgt T) := by
  rintro p ⟨hp1, hp2⟩
  simp only [EU, mem_iUnion] at hp1 hp2
  obtain ⟨i, hi, hpi⟩ := hp1
  obtain ⟨j, hj, hpj⟩ := hp2
  by_cases hij : i = j
  · subst hij
    exact Or.inl (G.subset_EU (Finset.mem_inter.mpr ⟨hi, hj⟩) hpi)
  · obtain ⟨k, hk, rfl⟩ := G.meet i j hij ⟨hpi, hpj⟩
    rw [Finset.coe_inter, mem_inter_iff] at hk
    refine Or.inr ⟨k, ?_, rfl⟩
    simp only [VS, Finset.coe_inter, mem_inter_iff, Finset.mem_coe, Finset.mem_biUnion]
    exact ⟨⟨i, hi, hk.1⟩, ⟨j, hj, hk.2⟩⟩

theorem inter_EU_subset_of_disjoint {S T : Finset (Fin nE)} (h : Disjoint S T)
    {W : Finset (Fin nV)} (hW : VS src tgt S ∩ VS src tgt T ⊆ W) :
    G.EU S ∩ G.EU T ⊆ G.v '' ↑W := by
  intro p hp
  rcases G.inter_EU_subset S T hp with hp | hp
  · rw [Finset.disjoint_iff_inter_eq_empty.mp h] at hp
    simp [EU] at hp
  · exact image_mono (Finset.coe_subset.mpr hW) hp

/-- A vertex lies on an edge only as one of its endpoints (given one other incident edge). -/
theorem v_notMem_EU {k : Fin nV} {j : Fin nE} {S : Finset (Fin nE)} (hj : k = src j ∨ k = tgt j)
    (hjS : j ∉ S) (hk : k ∉ VS src tgt S) : G.v k ∉ G.EU S := by
  intro h
  have hvj : G.v k ∈ G.E j := by
    rcases hj with rfl | rfl
    exacts [G.src_mem j, G.tgt_mem j]
  have hsub := G.inter_EU_subset S {j} ⟨h, by rw [G.EU_singleton]; exact hvj⟩
  rcases hsub with hp | ⟨k', hk', hkk'⟩
  · rw [show S ∩ {j} = ∅ from Finset.disjoint_iff_inter_eq_empty.mp
      (Finset.disjoint_singleton_right.mpr hjS)] at hp
    simp [EU] at hp
  · rw [G.v_inj hkk'] at hk'
    exact hk (Finset.mem_of_mem_inter_left hk')

/-- Appending an edge to a chain of edges. -/
theorem isArc_insert {S : Finset (Fin nE)} {i : Fin nE} {a k l : Fin nV}
    (hS : IsArc (G.EU S) (G.v a) (G.v k)) (hi : IsArc (G.E i) (G.v k) (G.v l)) (hiS : i ∉ S)
    (hV : VS src tgt S ∩ VS src tgt {i} ⊆ {k}) : IsArc (G.EU (insert i S)) (G.v a) (G.v l) := by
  rw [G.EU_insert, union_comm]
  refine hS.union hi ?_
  have := G.inter_EU_subset_of_disjoint (Finset.disjoint_singleton_right.mpr hiS) hV
  rw [G.EU_singleton] at this
  simpa using this

/-- The relative interior of an edge `i ∉ S` misses `EU S`, if they share at most the endpoints. -/
theorem disjoint_relint {S : Finset (Fin nE)} {i : Fin nE} {x y : Fin nV} (hiS : i ∉ S)
    (hV : VS src tgt {i} ∩ VS src tgt S ⊆ {x, y}) :
    Disjoint (G.E i \ {G.v x, G.v y}) (G.EU S) := by
  rw [disjoint_left]
  rintro p ⟨hpi, hpxy⟩ hpS
  have := G.inter_EU_subset_of_disjoint (Finset.disjoint_singleton_left.mpr hiS) hV
    ⟨by rw [G.EU_singleton]; exact hpi, hpS⟩
  apply hpxy
  simpa using this


/-- **Cross-cut step on a plane graph.** The Jordan curve `EU S₁ ∪ EU S₂` (two edge chains from
`x` to `y`) cut by the edge `i` from `x` to `y`, whose relative interior lies inside. -/
theorem crosscut {S₁ S₂ : Finset (Fin nE)} {i : Fin nE} {x y : Fin nV}
    (hA : IsArc (G.EU S₁) (G.v x) (G.v y)) (hB : IsArc (G.EU S₂) (G.v x) (G.v y))
    (hT : IsArc (G.E i) (G.v x) (G.v y)) (h12 : Disjoint S₁ S₂)
    (hV : VS src tgt S₁ ∩ VS src tgt S₂ ⊆ {x, y})
    (hTin : G.E i \ {G.v x, G.v y} ⊆ inside (G.EU (S₁ ∪ S₂))) :
    IsJordanCurve (G.EU (insert i S₁)) ∧ IsJordanCurve (G.EU (insert i S₂)) ∧
      Disjoint (inside (G.EU (insert i S₁))) (inside (G.EU (insert i S₂))) ∧
      inside (G.EU (insert i S₁)) ∪ inside (G.EU (insert i S₂)) ∪ (G.E i \ {G.v x, G.v y}) =
        inside (G.EU (S₁ ∪ S₂)) ∧
      filledHull (G.EU (insert i S₁)) ∩ G.EU (S₁ ∪ S₂) = G.EU S₁ ∧
      filledHull (G.EU (insert i S₂)) ∩ G.EU (S₁ ∪ S₂) = G.EU S₂ := by
  have hAB : G.EU S₁ ∩ G.EU S₂ ⊆ {G.v x, G.v y} := by
    have := G.inter_EU_subset_of_disjoint h12 hV
    simpa using this
  rw [G.EU_union] at hTin
  obtain ⟨h1, h2, h3, h4, -, -, h7, h8⟩ := crosscut_split_set hA hB hAB hT hTin
  rw [G.EU_insert, G.EU_insert, G.EU_union]
  exact ⟨h1, h2, h3, h4, h7, h8⟩

/-- An edge meeting the inside of a Jordan curve made of other edges, sharing only its endpoints
with it, has its whole relative interior inside. -/
theorem relint_subset_inside {S : Finset (Fin nE)} {i : Fin nE} {x y : Fin nV}
    (hJ : IsJordanCurve (G.EU S)) (hT : IsArc (G.E i) (G.v x) (G.v y)) (hiS : i ∉ S)
    (hV : VS src tgt {i} ∩ VS src tgt S ⊆ {x, y}) (hx : G.v x ∈ G.EU S) (hy : G.v y ∈ G.EU S)
    (hmeet : (G.E i ∩ inside (G.EU S)).Nonempty) :
    G.E i \ {G.v x, G.v y} ⊆ inside (G.EU S) := by
  refine subset_inside_of_isPreconnected hJ hT.isPreconnected_relint (G.disjoint_relint hiS hV) ?_
  obtain ⟨p, hp, hpin⟩ := hmeet
  refine ⟨p, ⟨hp, ?_⟩, hpin⟩
  rintro (rfl | rfl)
  exacts [hpin.2 hx, hpin.2 hy]

/-- **Cross-cut step by a chain of edges.** The Jordan curve `EU S₁ ∪ EU S₂` cut by the chain
`EU S₀` (an arc from `x` to `y`) whose relative interior lies inside. -/
theorem crosscutChain {S₀ S₁ S₂ : Finset (Fin nE)} {x y : Fin nV}
    (hA : IsArc (G.EU S₁) (G.v x) (G.v y)) (hB : IsArc (G.EU S₂) (G.v x) (G.v y))
    (hT : IsArc (G.EU S₀) (G.v x) (G.v y)) (h12 : Disjoint S₁ S₂)
    (hV : VS src tgt S₁ ∩ VS src tgt S₂ ⊆ {x, y})
    (hTin : G.EU S₀ \ {G.v x, G.v y} ⊆ inside (G.EU (S₁ ∪ S₂))) :
    IsJordanCurve (G.EU (S₀ ∪ S₁)) ∧ IsJordanCurve (G.EU (S₀ ∪ S₂)) ∧
      Disjoint (inside (G.EU (S₀ ∪ S₁))) (inside (G.EU (S₀ ∪ S₂))) ∧
      inside (G.EU (S₀ ∪ S₁)) ∪ inside (G.EU (S₀ ∪ S₂)) ∪ (G.EU S₀ \ {G.v x, G.v y}) =
        inside (G.EU (S₁ ∪ S₂)) ∧
      filledHull (G.EU (S₀ ∪ S₁)) ∪ filledHull (G.EU (S₀ ∪ S₂)) = filledHull (G.EU (S₁ ∪ S₂)) ∧
      filledHull (G.EU (S₀ ∪ S₁)) ∩ G.EU (S₁ ∪ S₂) = G.EU S₁ ∧
      filledHull (G.EU (S₀ ∪ S₂)) ∩ G.EU (S₁ ∪ S₂) = G.EU S₂ := by
  have hAB : G.EU S₁ ∩ G.EU S₂ ⊆ {G.v x, G.v y} := by
    have := G.inter_EU_subset_of_disjoint h12 hV
    simpa using this
  rw [G.EU_union] at hTin
  obtain ⟨h1, h2, h3, h4, h5, -, h7, h8⟩ := crosscut_split_set hA hB hAB hT hTin
  rw [G.EU_union, G.EU_union, G.EU_union]
  exact ⟨h1, h2, h3, h4, h5, h7, h8⟩

/-- A chain meeting the inside of a Jordan curve made of other edges, sharing only its endpoints
with it, has its whole relative interior inside. -/
theorem relintChain_subset_inside {S S₀ : Finset (Fin nE)} {x y : Fin nV}
    (hJ : IsJordanCurve (G.EU S)) (hT : IsArc (G.EU S₀) (G.v x) (G.v y)) (hdis : Disjoint S₀ S)
    (hV : VS src tgt S₀ ∩ VS src tgt S ⊆ {x, y}) (hx : G.v x ∈ G.EU S) (hy : G.v y ∈ G.EU S)
    (hmeet : (G.EU S₀ ∩ inside (G.EU S)).Nonempty) :
    G.EU S₀ \ {G.v x, G.v y} ⊆ inside (G.EU S) := by
  have hd : Disjoint (G.EU S₀ \ {G.v x, G.v y}) (G.EU S) := by
    rw [disjoint_left]
    rintro p ⟨hp0, hpxy⟩ hpS
    have := G.inter_EU_subset_of_disjoint hdis hV ⟨hp0, hpS⟩
    apply hpxy; simpa using this
  refine subset_inside_of_isPreconnected hJ hT.isPreconnected_relint hd ?_
  obtain ⟨p, hp, hpin⟩ := hmeet
  refine ⟨p, ⟨hp, ?_⟩, hpin⟩
  rintro (rfl | rfl)
  exacts [hpin.2 hx, hpin.2 hy]

end PlaneGraph

end L33
