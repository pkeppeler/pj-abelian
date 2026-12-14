import SandpileL8.YTree
import SandpileL8.YCrossGeo

/-!
# L8 (b): contact injectivity (II) and interior-disjoint fills across the unit intervals of the Y side

The unit intervals `I_n = [-n-1, -n]`, `n ≥ 0`, with roots `rootN o n = unitRoot n (S(-n-1))` placed consistently
(`oN`: `S(b)` of `I_(n+1)` is `S(a)` of `I_n`). For `n < m`: every contact of the tree of `I_n` is in the open cone
`coneO (S(-n-1))` (the three root contacts by `gC`, the deeper ones are interior to `U(I_n) ⊆ coneK (S(-n-1))`), while
`U(I_m)` misses that cone (`crossU`: per-triangle certificate at `I_m`, then the cones increase). With `yUnit_II` /
`yUnit_fills` (same interval) this gives (II) and fill disjointness for all nodes of all unit intervals `n ≥ 0`.
-/

namespace SandpileL8.YT

open SandpileL8.Checker SandpileL8.YTest SandpileL8.YPoints SandpileL8.YSide SandpileL8.YCross

noncomputable def rootN (o : Pt) (n : ℕ) : ℝ × ℝ × ℝ × Pt := unitRoot n (oN o n)

theorem rootN_real (o : Pt) (n : ℕ) : RealRoot (rootN o n) (-(n : ℤ)) := unitRoot_real n _

theorem UY_root (o : Pt) (n : ℕ) :
    UY (rootN o n) (-(n : ℤ)) [] = Uset (Cg n (oN o n)) (fanP (-(n : ℤ))) := by
  simp only [UY, nodeY, jN, List.foldl_nil, List.count_nil, Nat.cast_zero, add_zero, sub_zero]; rfl

/-- (a) The tree of `I_n` lies in the closed cone at `S(-n-1)`. -/
theorem crossA (o : Pt) (n : ℕ) : UY (rootN o n) (-(n : ℤ)) [] ⊆ coneK (oN o n) := by
  rw [UY_root]
  intro x hx
  have hf := fanP_ok (-(n : ℤ))
  have hl := polyOf_length_ge (Cg n (oN o n)) _ hf
  exact fan_coneK _ _ _ (by have := hf.1; omega) (gA n (oN o n)) hx

theorem fanP_m1 : fanP (-1) = (none, 5) := by unfold fanP; norm_num [fP27]
theorem fanP_m2 : fanP (-2) = (some 5, 5) := by unfold fanP; norm_num [fP25]
theorem fanP_m3 : fanP (-3) = (none, 6) := by unfold fanP; norm_num [fP23]

/-- (b) `U(I_(n+1))` misses the open cone at `S(-n-1)`. -/
theorem crossB (o : Pt) (n : ℕ) : ∀ x ∈ UY (rootN o (n + 1)) (-((n + 1 : ℕ) : ℤ)) [], x ∉ coneO (oN o n) := by
  intro x hx
  rw [UY_root] at hx
  rw [← oN_six o n]
  have F := gB (n + 1) (by omega) (oN o (n + 1))
  rcases (by omega : n = 0 ∨ n = 1 ∨ n = 2 ∨ 3 ≤ n) with rfl | rfl | rfl | hn
  · rw [show (-((0 + 1 : ℕ) : ℤ)) = -1 by norm_num, fanP_m1] at hx
    exact fan5_out F (gB5 _) hx
  · rw [show (-((1 + 1 : ℕ) : ℤ)) = -2 by norm_num, fanP_m2] at hx
    exact fan55_out F hx
  · rw [show (-((2 + 1 : ℕ) : ℤ)) = -3 by norm_num, fanP_m3] at hx
    exact fan6_out F hx
  · rw [(fans0 _ (by omega)).1] at hx
    exact fan6_out F hx

/-- For `n < m`, `U(I_m)` misses the open cone at `S(-n-1)`. -/
theorem crossU (o : Pt) {n m : ℕ} (h : n < m) : ∀ x ∈ UY (rootN o m) (-(m : ℤ)) [], x ∉ coneO (oN o n) := by
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
  intro x hx hc
  exact crossB o k x hx (coneO_mono o (by omega : n ≤ k) hc)

theorem int_root (o : Pt) (n : ℕ) : interior (UY (rootN o n) (-(n : ℤ)) []) ⊆ coneO (oN o n) :=
  (interior_mono (crossA o n)).trans (interior_coneK _)

/-- Every contact of the tree of `I_n` is in the open cone at `S(-n-1)`. -/
theorem zc_cone (o : Pt) (n : ℕ) (p : List Bool) : zcY (rootN o n) p ∈ coneO (oN o n) := by
  have h := rootN_real o n
  rcases p with _ | ⟨b, _ | ⟨b', s⟩⟩
  · exact gC n (oN o n) 0 (by simp)
  · cases b
    · have := zc_L h []; simp only [List.nil_append] at this; rw [this]
      exact gC n (oN o n) 2 (by simp)
    · have := zc_R h []; simp only [List.nil_append] at this; rw [this]
      exact gC n (oN o n) 4 (by simp)
  · have := zc_deep h [] (b :: b' :: s) (by simp)
    simp only [List.nil_append] at this
    exact int_root o n this

/-- **(II) across unit intervals**: contacts of different unit intervals' trees differ. -/
theorem yCross_II (o : Pt) {n m : ℕ} (h : n ≠ m) (p p' : List Bool) : zcY (rootN o n) p ≠ zcY (rootN o m) p' := by
  wlog hlt : n < m generalizing n m p p'
  · exact fun e => this (Ne.symm h) p' p (by omega) e.symm
  intro e
  have h1 := zc_cone o n p
  have h2 : zcY (rootN o m) p' ∈ UY (rootN o m) (-(m : ℤ)) [] := zc_desc (rootN_real o m) [] p'
  rw [e] at h1
  exact crossU o hlt _ h2 h1

/-- **Fills across unit intervals**: fill hexagons of different unit intervals' trees have disjoint interiors. -/
theorem yCross_fills (o : Pt) {n m : ℕ} (h : n ≠ m) (p p' : List Bool) :
    interior (ZY (rootN o n) p) ∩ interior (ZY (rootN o m) p') = ∅ := by
  wlog hlt : n < m generalizing n m p p'
  · rw [Set.inter_comm]; exact this (Ne.symm h) p' p (by omega)
  ext x
  simp only [Set.mem_inter_iff, Set.mem_empty_iff_false, iff_false, not_and]
  intro hx hx'
  have a : interior (ZY (rootN o n) p) ⊆ interior (UY (rootN o n) (-(n : ℤ)) []) :=
    interior_mono ((Z_sub (rootN_real o n) p).trans (by simpa using sub_desc (rootN_real o n) [] p))
  have b : ZY (rootN o m) p' ⊆ UY (rootN o m) (-(m : ℤ)) [] :=
    (Z_sub (rootN_real o m) p').trans (by simpa using sub_desc (rootN_real o m) [] p')
  exact crossU o hlt x (b (interior_subset hx')) (int_root o n (a hx))

/-- **(II), Y side, all unit intervals `n ≥ 0`**: distinct nodes `(n, p) ≠ (m, p')` have distinct contacts. -/
theorem yAll_II (o : Pt) (n m : ℕ) (p p' : List Bool) (h : (n, p) ≠ (m, p')) :
    zcY (rootN o n) p ≠ zcY (rootN o m) p' := by
  by_cases hn : n = m
  · subst hn
    exact yUnit_II n _ p p' (fun e => h (by rw [e]))
  · exact yCross_II o hn p p'

/-- **Fill hexagons, Y side, all unit intervals `n ≥ 0`**: distinct nodes have interior-disjoint fills. -/
theorem yAll_fills (o : Pt) (n m : ℕ) (p p' : List Bool) (h : (n, p) ≠ (m, p')) :
    interior (ZY (rootN o n) p) ∩ interior (ZY (rootN o m) p') = ∅ := by
  by_cases hn : n = m
  · subst hn
    exact yUnit_fills n _ p p' (fun e => h (by rw [e]))
  · exact yCross_fills o hn p p'

end SandpileL8.YT
