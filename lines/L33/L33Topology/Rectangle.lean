import L33Topology.LemmaG

/-!
# The quadrant as a closed region

`filledHull (frontier K) = K` for a closed bounded convex `K ⊆ ℂ`, and the instance
`Q = [0, 1/2] × [0, 3/4]`. With it, `L33.LemmaG.lemmaG_Q` states Lemma G for `Q` itself, given
that the boundary curve of the initial plane graph is the frontier of `Q` (the four sides).
-/

open Set Function Filter Topology Metric TauCeti

namespace L33

/-- A closed bounded convex set is the filled hull of its frontier. -/
theorem filledHull_frontier_of_convex {K : Set ℂ} (hc : Convex ℝ K) (hcl : IsClosed K)
    (hb : Bornology.IsBounded K) : filledHull (frontier K) = K := by
  apply Subset.antisymm
  · rcases (frontier K).eq_empty_or_nonempty with h | h
    · -- the filled hull of `∅` is `∅`: the complement is `univ`, which is unbounded
      rw [h]
      intro x hx
      rw [mem_filledHull_iff, compl_empty] at hx
      have : (univ : Set ℂ) ⊆ connectedComponentIn univ x :=
        isPreconnected_univ.subset_connectedComponentIn (mem_univ x) subset_rfl
      exact absurd (hx.subset this) (NormedSpace.unbounded_univ ℝ ℂ)
    · exact (filledHull_subset_closedConvexHull h).trans
        (closedConvexHull_min (frontier_subset_closure.trans hcl.closure_subset) hc hcl)
  · exact subset_filledHull_of_frontier_subset hb subset_rfl

/-- The quadrant `Q = [0, 1/2] × [0, 3/4]`. -/
noncomputable def Q : Set ℂ := Icc (0 : ℝ) (1 / 2) ×ℂ Icc (0 : ℝ) (3 / 4)

theorem filledHull_frontier_Q : filledHull (frontier Q) = Q := by
  refine filledHull_frontier_of_convex ?_ (isClosed_Icc.reProdIm isClosed_Icc)
    (Metric.isBounded_Icc _ _ |>.reProdIm (Metric.isBounded_Icc _ _))
  exact ((convex_Icc _ _).linear_preimage Complex.reLm).inter
    ((convex_Icc _ _).linear_preimage Complex.imLm)

namespace LemmaG

/-- **Lemma G for the quadrant `Q`.** If the boundary curve of the initial plane graph is the
frontier of `Q`, then `Q` is the corner together with the closed regions of all pieces. -/
theorem lemmaG_Q (G₀ : PlaneGraph LemmaGInit.src LemmaGInit.tgt)
    (hQ : G₀.EU {0, 1, 2, 3, 4, 5, 6} = frontier Q)
    (hband : (G₀.E 7 ∩ inside (G₀.EU {0, 1, 2, 3, 4, 5, 6})).Nonempty)
    (hseam : (G₀.E 8 ∩ inside (G₀.EU {0, 1, 2, 6, 7})).Nonempty)
    (hY0 : (G₀.EU {9, 10} ∩ inside (G₀.EU {0, 1, 8})).Nonempty)
    (hP0 : (G₀.EU {11, 12} ∩ inside (G₀.EU {2, 6, 7, 8})).Nonempty)
    (GY GP : ℕ → PlaneGraph LemmaGStep.src LemmaGStep.tgt)
    (hGY : ∀ k, StepHyps (GY k)) (hGP : ∀ k, StepHyps (GP k))
    (hY0match : (GY 0).EU {0, 1, 2, 3, 4, 5} = G₀.EU {0, 8, 9, 10})
    (hP0match : (GP 0).EU {0, 1, 2, 3, 4, 5} = G₀.EU {6, 8, 11, 12})
    (hYmatch : ∀ k, (GY (k + 1)).EU {0, 1, 2, 3, 4, 5} = (GY k).EU {0, 5, 8, 9})
    (hPmatch : ∀ k, (GP (k + 1)).EU {0, 1, 2, 3, 4, 5} = (GP k).EU {0, 5, 8, 9})
    (hYO : ∀ k, (GY k).v 0 = G₀.v 0) (hPO : ∀ k, (GP k).v 0 = G₀.v 0)
    {εY εP : ℕ → ℝ}
    (hYball : ∀ k, (GY k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall (G₀.v 0) (εY k))
    (hPball : ∀ k, (GP k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall (G₀.v 0) (εP k))
    (hεY : Tendsto εY atTop (𝓝 0)) (hεP : Tendsto εP atTop (𝓝 0)) :
    (∀ π, IsJordanCurve (curve G₀ GY GP π)) ∧
      Q = insert (G₀.v 0) (⋃ π, filledHull (curve G₀ GY GP π)) ∧
      Pairwise (Disjoint on fun π => inside (curve G₀ GY GP π)) := by
  obtain ⟨h1, h2, h3⟩ := lemmaG G₀ hband hseam hY0 hP0 GY GP hGY hGP hY0match hP0match hYmatch
    hPmatch hYO hPO hYball hPball hεY hεP
  refine ⟨h1, ?_, h3⟩
  rw [← filledHull_frontier_Q, ← hQ, h2]

end LemmaG

end L33
