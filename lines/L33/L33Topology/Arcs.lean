import L33Topology.LocalSides

/-!
# Gluing arcs

`Path.trans` of two arcs meeting only at the junction is an arc; `Path.symm` of an arc is an arc.
-/

open Set Function

namespace L33

variable {X : Type*} [TopologicalSpace X]

theorem injective_symm {x y : X} {γ : Path x y} (hγ : Injective γ) : Injective γ.symm := by
  intro s t h
  simp only [Path.symm_apply] at h
  have := hγ h
  simpa using congrArg unitInterval.symm this

theorem range_symm {x y : X} (γ : Path x y) : range γ.symm = range γ := Path.symm_range γ

theorem range_trans {x y z : X} (γ : Path x y) (δ : Path y z) :
    range (γ.trans δ) = range γ ∪ range δ := Path.trans_range γ δ

/-- Two arcs meeting exactly at the junction point glue to an arc. -/
theorem injective_trans {x y z : X} {γ : Path x y} {δ : Path y z} (hγ : Injective γ)
    (hδ : Injective δ) (hmeet : range γ ∩ range δ ⊆ {y}) : Injective (γ.trans δ) := by
  intro s t hst
  rw [Path.trans_apply, Path.trans_apply] at hst
  split_ifs at hst with hs ht ht
  · have h : (2 : ℝ) * s = 2 * t := congrArg Subtype.val (hγ hst)
    exact Subtype.ext (show (s : ℝ) = (t : ℝ) by linarith)
  · have hy : γ ⟨2 * s, _⟩ = y := hmeet ⟨mem_range_self _, by rw [hst]; exact mem_range_self _⟩
    have h1 : (2 : ℝ) * s = 1 := congrArg Subtype.val (hγ (hy.trans γ.target.symm))
    have h2 : δ ⟨2 * t - 1, _⟩ = y := hst ▸ hy
    have h3 : (2 : ℝ) * t - 1 = 0 := congrArg Subtype.val (hδ (h2.trans δ.source.symm))
    exact Subtype.ext (show (s : ℝ) = (t : ℝ) by linarith)
  · have hy : γ ⟨2 * t, _⟩ = y := hmeet ⟨mem_range_self _, by rw [← hst]; exact mem_range_self _⟩
    have h1 : (2 : ℝ) * t = 1 := congrArg Subtype.val (hγ (hy.trans γ.target.symm))
    have h2 : δ ⟨2 * s - 1, _⟩ = y := hst.symm ▸ hy
    have h3 : (2 : ℝ) * s - 1 = 0 := congrArg Subtype.val (hδ (h2.trans δ.source.symm))
    exact Subtype.ext (show (s : ℝ) = (t : ℝ) by linarith)
  · have h : (2 : ℝ) * s - 1 = 2 * t - 1 := congrArg Subtype.val (hδ hst)
    exact Subtype.ext (show (s : ℝ) = (t : ℝ) by linarith)

end L33
