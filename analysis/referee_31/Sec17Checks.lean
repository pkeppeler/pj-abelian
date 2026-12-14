import L33Topology.G3
import L33Topology.WallG3

/-! Referee R30, sec. 17 (against L33 979ca23): the cheap non-vacuity instance.
The contact triangle `T = conv {z_ab, z_am, z_mb}` lies in the node's hexagon, for the P frame, the Y frame and the
wall, directly from the children identities (`Frame.Good.left/right` = `children_contacts(_Y)`, `children_wz`):
the three contacts are vertices 0, 2, 4 of the hexagon (vertex 0 of `hexP r` is `0`), and the convex hull is
monotone. `T` is the convex hull of a finite set, hence compact, so its closure is `T` itself. -/

open Set L33 L33.G3 L33.Wall L33.Contact

namespace R31

theorem frame_tri_subset {F : Frame} (hF : F.Good) (h0 : ∀ r, F.v r 0 = 0) {s : St} (hs : Valid s) :
    convexHull ℝ {F.zf s, F.zf (gStep tau s false), F.zf (gStep tau s true)} ⊆ F.hexF s := by
  apply convexHull_min _ (convex_convexHull ℝ _)
  have hv : ∀ i : Fin 6, F.zf s + (F.sc s : ℂ) * F.v s.r i ∈ F.hexF s :=
    fun i => subset_convexHull ℝ _ (mem_range_self i)
  intro p hp
  rcases hp with rfl | rfl | rfl
  · have h := hv 0
    simp only [h0, mul_zero, add_zero] at h
    exact h
  · rw [hF.left s hs]; exact hv 2
  · rw [hF.right s hs]; exact hv 4

theorem tri_subset_hex {s : St} (hs : Valid s) :
    convexHull ℝ {z tau s, z tau (gStep tau s false), z tau (gStep tau s true)} ⊆ hex s :=
  frame_tri_subset (F := frameP) frameP_good (fun r => by simp [frameP, hexP]) hs

theorem tri_subset_hexY {s : St} (hs : Valid s) :
    convexHull ℝ {zY tau s, zY tau (gStep tau s false), zY tau (gStep tau s true)} ⊆ hexY s :=
  frame_tri_subset (F := frameY) frameY_good (fun r => by simp [frameY, hexP, swapC]; rfl) hs

theorem tri_subset_whex {s : WSt} (hs : s.Valid) :
    convexHull ℝ {wz s, wz (wStep s false), wz (wStep s true)} ⊆ whex s := by
  apply convexHull_min _ (convex_convexHull ℝ _)
  have hv : ∀ i : Fin 6, wz s + (wsc s : ℂ) * hexP (s.kb / s.ka) i ∈ whex s :=
    fun i => subset_convexHull ℝ _ (mem_range_self i)
  obtain ⟨hl, hr⟩ := children_wz hs
  intro p hp
  rcases hp with rfl | rfl | rfl
  · have h := hv 0
    have e : hexP (s.kb / s.ka) 0 = 0 := by simp [hexP]
    simp only [e, mul_zero, add_zero] at h
    exact h
  · rw [hl]; exact hv 2
  · rw [hr]; exact hv 4

theorem tri_closed {a b c : ℂ} : IsClosed (convexHull ℝ {a, b, c}) :=
  (Set.Finite.isCompact_convexHull (𝕜 := ℝ) (Set.toFinite ({a, b, c} : Set ℂ))).isClosed

end R31

#print axioms R31.tri_subset_hex
#print axioms R31.tri_subset_hexY
#print axioms R31.tri_subset_whex
#print axioms R31.tri_closed
