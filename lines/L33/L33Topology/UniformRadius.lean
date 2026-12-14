import L33Topology.Seam

/-!
# Lemma T (iv) from per-node (G3) (referee R30 F2)

`LemmaTIter.cover_limit` asked for one radius `ε d` for all nodes of depth `d`. Here that hypothesis is derived from
NOTES' per-node (G3) (N 7.4, l. 538; constant N 8.2): the gap curve of node `σ` lies within `C (dX_σ + dY_σ)` of
`c σ` (`S(a_σ)`). The node increments are those of L10's tree (`Seam.sbNode`, path read from the root, so the
path of `σ` in L33's child-by-cons convention is `σ.reverse`). `Seam.node_bounds` (L10 Thm 1 (b), re-proved from L8)
gives `dX_σ + dY_σ ≤ κ^d (dX₀ + dY₀)`, `0 ≤ κ < 1`.
-/

open Set Filter Topology Metric TauCeti

namespace L33.LemmaTIter

open LemmaT Seam

variable {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
  (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
  (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})

include hG hL hR in
/-- **Lemma T (iv) with NOTES' per-node (G3).** -/
theorem cover_limit_G3 {t r₀ x₀ y₀ C : ℝ} (ht : 1 < t) (hr₀ : 0 < r₀) (hx₀ : 0 < x₀) (hy₀ : 0 < y₀)
    (hC : 0 ≤ C) (c : List Bool → ℂ)
    (hG3 : ∀ σ, J G σ ⊆ closedBall (c σ)
      (C * ((sbNode t σ.reverse (r₀, x₀, y₀)).2.1 + (sbNode t σ.reverse (r₀, x₀, y₀)).2.2)))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ := by
  refine cover_limit hG hL hR (ε := fun d => C * (kap t ^ d * (x₀ + y₀))) ?_ c ?_ hseam
  · have h0 : Tendsto (fun d : ℕ => kap t ^ d) atTop (𝓝 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (kap_nonneg ht) (kap_lt_one ht)
    have := (h0.mul_const (x₀ + y₀)).const_mul C
    simpa using this
  · intro σ
    refine (hG3 σ).trans (closedBall_subset_closedBall ?_)
    obtain ⟨-, -, hx, -, hy⟩ := node_bounds ht σ.reverse r₀ x₀ y₀ hr₀ hx₀ hy₀
    rw [List.length_reverse] at hx hy
    have : (sbNode t σ.reverse (r₀, x₀, y₀)).2.1 + (sbNode t σ.reverse (r₀, x₀, y₀)).2.2 ≤
        kap t ^ σ.length * (x₀ + y₀) := by linarith
    exact mul_le_mul_of_nonneg_left this hC

end L33.LemmaTIter
