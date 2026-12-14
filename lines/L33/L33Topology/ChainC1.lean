import L33Topology.ThreeSectors
import L33Topology.IsArc

/-!
# C¹ start of a chain from its first piece

The corner and theta theorems take arcs as paths with `C1Start` at the vertex. A chain arc (a fill arc followed by
the rest of the chain, glued by `concat_isArc`) has no derivative information of its own. Its start is the start of its
first piece: on `[0, 1/2]` the concatenation `γ.trans δ` is `γ(2t)`, so it is C¹ at `0` with tangent `2 v`.

* `L33.extend_trans_of_le`: `(γ.trans δ).extend t = γ.extend (2 t)` for `t ≤ 1/2`.
* `L33.C1Start.trans`: `C1Start γ v → C1Start (γ.trans δ) ((2 : ℝ) • v)`.
* `L33.exists_C1_chain`: an injective C¹-start path `γ` from `x` to `y` and an arc `R` from `y` to `z` meeting
  `range γ` only at `y` give an injective path from `x` to `z` with range `range γ ∪ R`, C¹ at `x` with tangent `2 v`
  (the same ray).
-/

open Set Function Filter Topology

namespace L33

theorem extend_trans_of_le {x y z : ℂ} (γ : Path x y) (δ : Path y z) {t : ℝ} (ht : t ≤ 1 / 2) :
    (γ.trans δ).extend t = γ.extend (2 * t) := by
  rcases le_or_gt t 0 with h0 | h0
  · rw [Path.extend_of_le_zero _ h0, Path.extend_of_le_zero _ (by linarith)]
  · have hmem : t ∈ (Icc 0 1 : Set ℝ) := ⟨h0.le, by linarith⟩
    have hmem2 : 2 * t ∈ (Icc 0 1 : Set ℝ) := ⟨by linarith, by linarith⟩
    rw [Path.extend_apply _ hmem, Path.extend_apply _ hmem2, Path.trans_apply]
    simp only
    rw [dite_eq_left_of_eq_true (eq_true ht)]

theorem C1Start.trans {x y z : ℂ} {γ : Path x y} (δ : Path y z) {v : ℂ} (h : C1Start γ v) :
    C1Start (γ.trans δ) ((2 : ℝ) • v) := by
  obtain ⟨γ', d, hd, h0, hd0, hder, hc⟩ := h
  have heq : ∀ᶠ t in 𝓝 (0 : ℝ), (γ.trans δ).extend t = γ.extend (2 * t) := by
    filter_upwards [Iio_mem_nhds (show (0 : ℝ) < 1 / 2 by norm_num)] with t ht
    exact extend_trans_of_le γ δ (le_of_lt ht)
  have hlin : ∀ t : ℝ, HasDerivAt (fun s : ℝ => 2 * s) 2 t := fun t => by
    simpa using (hasDerivAt_id t).const_mul (2 : ℝ)
  refine ⟨fun t => (2 : ℝ) • γ' (2 * t), min (d / 2) (1 / 2), by positivity, by simp [h0], ?_, ?_, ?_⟩
  · have hmaps : MapsTo (fun s : ℝ => 2 * s) (Ici 0) (Ici 0) := fun s hs => by
      simp only [mem_Ici] at hs ⊢; linarith
    have hd0' : HasDerivWithinAt γ.extend v (Ici 0) (2 * 0) := by simpa using hd0
    have hcomp := hd0'.scomp (0 : ℝ) (hlin 0).hasDerivWithinAt hmaps
    refine hcomp.congr_of_eventuallyEq (nhdsWithin_le_nhds heq) ?_
    exact extend_trans_of_le γ δ (by norm_num)
  · intro t ht
    have ht1 : t < 1 / 2 := lt_of_lt_of_le ht.2 (min_le_right _ _)
    have ht2 : 2 * t ∈ Ioo 0 d := ⟨by linarith [ht.1], by
      have := lt_of_lt_of_le ht.2 (min_le_left _ _); linarith⟩
    have hcomp := (hder (2 * t) ht2).scomp t (hlin t)
    refine hcomp.congr_of_eventuallyEq ?_
    filter_upwards [Iio_mem_nhds ht1] with s hs
    exact extend_trans_of_le γ δ (le_of_lt hs)
  · have hmaps : MapsTo (fun s : ℝ => 2 * s) (Ioi 0) (Ioi 0) := fun s hs => by
      simp only [mem_Ioi] at hs ⊢; linarith
    have hc' : ContinuousWithinAt γ' (Ioi 0) (2 * 0) := by simpa using hc
    have := hc'.comp (continuous_const.mul continuous_id).continuousWithinAt hmaps
    exact this.const_smul (2 : ℝ)

/-- **A chain is C¹ at its start, along the ray of its first piece.** -/
theorem exists_C1_chain {x y z : ℂ} {γ : Path x y} {R : Set ℂ} {v : ℂ} (hγ : Injective γ)
    (hC1 : C1Start γ v) (hR : IsArc R y z) (hm : range γ ∩ R ⊆ {y}) :
    ∃ Γ : Path x z, Injective Γ ∧ range Γ = range γ ∪ R ∧ C1Start Γ ((2 : ℝ) • v) := by
  obtain ⟨δ, hδ, rfl⟩ := hR
  exact ⟨γ.trans δ, injective_trans hγ hδ hm, range_trans γ δ, hC1.trans δ⟩

end L33
