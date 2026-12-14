import L33Topology.Placement

/-!
# The positive-distance fact behind the box pictures (group D)

The box pictures (`hgraph : J ∩ box = graph`) rest on: the other pieces of `J` are compact and miss the box's centre
point, so a small enough box sees only the graph piece. (N 9.2 / 11.3; worked out for `S(m)` in STATUS; referee R30
sec. 13.)

* `L33.local_piece`: if `J = Γ ∪ K` with `K` closed and `x ∉ K`, then some ball around `x` meets `J` only in `Γ`.
* `L33.box_sub_ball`: a box `(x₀ - δ, x₀ + δ) × (y₀ - δ, y₀ + δ)` lies in the ball of radius `2δ` about `x₀ + i y₀`.
* `L33.hgraph_of_local`: so `hgraph` for `J` follows from `hgraph` for the graph piece `Γ` alone, in any box inside
  that ball.
-/

open Set Metric

namespace L33

theorem local_piece {J Γ K : Set ℂ} (hJ : J = Γ ∪ K) (hK : IsClosed K) {x : ℂ} (hx : x ∉ K) :
    ∃ ε > 0, ∀ B ⊆ ball x ε, J ∩ B = Γ ∩ B := by
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.mp hK.isOpen_compl x hx
  refine ⟨ε, hε, fun B hB => ?_⟩
  rw [hJ, union_inter_distrib_right]
  have : K ∩ B = ∅ := by
    rw [eq_empty_iff_forall_notMem]
    rintro p ⟨hpK, hpB⟩
    exact hball (hB hpB) hpK
  rw [this, union_empty]

theorem box_sub_ball {x₀ y₀ δ : ℝ} :
    box (x₀ - δ) (x₀ + δ) (y₀ - δ) (y₀ + δ) ⊆ ball (⟨x₀, y₀⟩ : ℂ) (2 * δ) := by
  intro p hp
  obtain ⟨⟨a1, a2⟩, ⟨b1, b2⟩⟩ := Complex.mem_reProdIm.mp hp
  have hδ : 0 < δ := by linarith
  rw [mem_ball, dist_eq_norm]
  have e1 : |p.re - x₀| < δ := abs_lt.mpr ⟨by linarith, by linarith⟩
  have e2 : |p.im - y₀| < δ := abs_lt.mpr ⟨by linarith, by linarith⟩
  calc ‖p - ⟨x₀, y₀⟩‖ ≤ |(p - ⟨x₀, y₀⟩).re| + |(p - ⟨x₀, y₀⟩).im| := Complex.norm_le_abs_re_add_abs_im _
    _ = |p.re - x₀| + |p.im - y₀| := by simp
    _ < 2 * δ := by linarith

/-- **`hgraph` from the graph piece alone.** If `J = Γ ∪ K`, `K` closed, the centre `(x₀, y₀)` not in `K`, then for all
small `δ`, `J ∩ box = Γ ∩ box`; so `hgraph` for `J` reduces to the graph picture of `Γ`. -/
theorem hgraph_of_local {J Γ K : Set ℂ} (hJ : J = Γ ∪ K) (hK : IsClosed K) {x₀ y₀ : ℝ}
    (hx : (⟨x₀, y₀⟩ : ℂ) ∉ K) :
    ∃ δ₀ > 0, ∀ δ ∈ Ioc 0 δ₀, J ∩ box (x₀ - δ) (x₀ + δ) (y₀ - δ) (y₀ + δ) =
      Γ ∩ box (x₀ - δ) (x₀ + δ) (y₀ - δ) (y₀ + δ) := by
  obtain ⟨ε, hε, h⟩ := local_piece hJ hK hx
  refine ⟨ε / 2, by positivity, fun δ hδ => h _ (box_sub_ball.trans (ball_subset_ball ?_))⟩
  linarith [hδ.2]

end L33
