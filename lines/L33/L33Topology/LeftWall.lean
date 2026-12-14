import L33Topology.CornerBall

/-!
# The left wall: the wall consumers transported by `swapH`

The left wall is the `ξ ↔ η` mirror of the wall family (N 11.1 (B1), "Left wall: the mirror"). `swapH` is an isometric
involution, so the wall results transport.

* `L33.Wall.cover_limit_wall_left`: Lemma T (iv) for the left-wall gaps `G^L`; centres `swapH (w_a, 0)`.
* `L33.Wall.wall_concat_arc_chain_left`: `concat_arc` for a left-wall chain (`P_n`'s wall chains); arcs in the
  mirrored hexagons, junctions the mirrored contacts.
-/

open Set Function Metric Filter Topology

namespace L33.Wall

open L33.Corner

theorem swapH_mem_image {X : Set ℂ} {p : ℂ} : p ∈ swapH '' X ↔ swapH p ∈ X := mem_swapH_image

open LemmaTIter LemmaT in
/-- **Lemma T (iv) for the left-wall gaps.** -/
theorem cover_limit_wall_left {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
    (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
    (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})
    {root : WSt} (hroot : root.Valid)
    (hstruct : ∀ σ, J G σ ⊆ (⋃ q, swapH '' whex (wNode (σ.reverse ++ q) root)) ∪
      swapH '' wseg (wNode σ.reverse root))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ := by
  refine cover_limit hG hL hR (ε := fun d => 99 / 35 * ((2 / 3) ^ d * (root.wb - root.wa))) ?_
    (fun σ => swapH (wA (wNode σ.reverse root))) (fun σ => ?_) hseam
  · have := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 2 / 3)
      (by norm_num : (2 / 3 : ℝ) < 1)).mul_const (root.wb - root.wa)).const_mul (99 / 35)
    simpa using this
  · obtain ⟨hh, hs⟩ := g3_ball_wall hroot σ.reverse
    have hD := wNode_Dw_le hroot σ.reverse
    rw [List.length_reverse] at hD
    have hrad := closedBall_subset_closedBall (x := swapH (wA (wNode σ.reverse root))) (pow_mul_le hD)
    exact (hstruct σ).trans (union_subset (iUnion_subset fun q => (swap_ball (hh q)).trans hrad)
      ((swap_ball hs).trans hrad))

/-- **`concat_arc` for a left-wall chain.** -/
theorem wall_concat_arc_chain_left {root : WSt} (hroot : root.Valid) (nodes : ℕ → List Bool)
    (hlen : ∀ n, n ≤ (nodes n).length) {q : ℂ}
    (hq : ∀ n, wA (wNode (nodes n) root) = q ∨ wB (wNode (nodes n) root) = q)
    {γ : ∀ n, Path (swapH (wz (wNode (nodes n) root))) (swapH (wz (wNode (nodes (n + 1)) root)))}
    (hinj : ∀ n, Injective (γ n))
    (hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) = {swapH (wz (wNode (nodes (n + 1)) root))})
    (hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n)))
    (hhex : ∀ n, range (γ n) ⊆ swapH '' whex (wNode (nodes n) root))
    (hqγ : ∀ n, swapH q ∉ range (γ n)) :
    ∃ Γ : Path (swapH (wz (wNode (nodes 0) root))) (swapH q), Injective Γ ∧
      range Γ = insert (swapH q) (⋃ n, range (γ n)) ∧
      closure (⋃ n, range (γ n)) = insert (swapH q) (⋃ n, range (γ n)) := by
  have hA : ∀ n, swapH '' range (γ n) ⊆ whex (wNode (nodes n) root) := by
    rintro n _ ⟨p, hp, rfl⟩
    exact swapH_mem_image.mp (hhex n hp)
  have hdiam : Tendsto (fun n => diam (range (γ n))) atTop (𝓝 0) := by
    have h := wall_chain_diam hroot nodes hlen hA
    refine h.congr fun n => ?_
    exact isometry_swapH.diam_image _
  have hp : Tendsto (fun n => swapH (wz (wNode (nodes n) root))) atTop (𝓝 (swapH q)) :=
    (swapH.continuous.tendsto q).comp (wall_chain_contacts hroot nodes hlen hq)
  exact L33.concat_arc (p := fun n => swapH (wz (wNode (nodes n) root))) hinj hcons hfar hdiam hp hqγ

end L33.Wall
