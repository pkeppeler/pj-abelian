import SandpileL8.XFamW

/-!
# L8: `yAbove` discharged (L11 4.3: the line `η = S_η(m)`)

Every seam-Y contact of `I_n` lies in the root container hull `conv(YP e)` (`zc_desc` + `Uset_sub_hull`), and every
vertex of `YP e` has `η ≥ Dw_(m-1) = wvP e 1 - wvP e 2` (kernel-checked, `e ∈ (0, τ^-2]` and `e = 1`; the bottom
edge is exactly on the line). Mutant: with the bound raised by `1`, the check fails (`yAbove_mut`).
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.YT

def N2 (x : RE) : Bool := nnRE F false false true false x

theorem N2_sound {x : RE} (h : N2 x = true) {e : ℝ} (he0 : 0 < e) (he1 : e * tau ^ 2 ≤ 1) :
    0 ≤ RE.eval 0 (e * tau ^ 2) x :=
  nnRE_sound h le_rfl zero_le_one (by have := tau_pos'; positivity) he1 (by simp) (by simp)
    (fun _ => by have := tau_pos'; positivity) (by simp)

set_option maxRecDepth 100000

def aboveChk (C : RE → Bool) (E : RE) : Bool :=
  (List.finRange 8).all (fun i => C ((YPR E i).2 - (wvPR E 1 - wvPR E 2)))

theorem above2_ok : aboveChk N2 e2 = true := by decide +kernel
theorem above1_ok : aboveChk N1 e1 = true := by decide +kernel
theorem yAbove_mut :
    (List.finRange 8).all (fun i => N1 ((YPR e1 i).2 - (wvPR e1 1 - wvPR e1 2) - 1)) = false := by
  decide +kernel

theorem YP_above_of {C : RE → Bool} {E : RE} {s w e : ℝ} (h : aboveChk C E = true)
    (hC : ∀ x, C x = true → 0 ≤ RE.eval s w x) (hE : RE.eval s w E = e) :
    ∀ i, wvP e 1 - wvP e 2 ≤ (YP e i).2 := by
  intro i
  simp only [aboveChk, List.all_eq_true, List.mem_finRange, true_implies] at h
  have := hC _ (h i)
  have h1 := congrArg Prod.snd (evalP_YPR s w E i)
  simp only [evalP] at h1
  rw [RE.eval_sub', RE.eval_sub', h1, eval_wvPR, eval_wvPR, hE] at this
  linarith

theorem hull_above {n : ℕ} {V : Fin n → Pt} {c : ℝ} (h : ∀ i, c ≤ (V i).2) :
    ∀ x ∈ convexHull ℝ (Set.range V), c ≤ x.2 := by
  have hc : Convex ℝ {y : Pt | c ≤ y.2} := by
    intro y hy z hz α β hα hβ hab
    simp only [Set.mem_setOf_eq, Prod.snd_add, Prod.smul_snd, smul_eq_mul] at hy hz ⊢
    have hcc : c = α * c + β * c := by rw [← add_mul, hab, one_mul]
    nlinarith [mul_le_mul_of_nonneg_left hy hα, mul_le_mul_of_nonneg_left hz hβ]
  exact fun x hx => convexHull_min (by rintro _ ⟨i, rfl⟩; exact h i) hc hx

theorem zc_in_YP (n : ℕ) : ∀ x ∈ Set.range (zcY (rtN n)), x ∈ convexHull ℝ (Set.range (YP (eN n))) := by
  rintro _ ⟨p, rfl⟩
  have hm := zc_desc (rtN_real n) [] p
  simp only [List.nil_append] at hm
  have e : UY (rtN n) (-(n : ℤ)) [] = Uset (YP (eN n)) (fanP (-(n : ℤ))) := by
    simp [UY, nodeY, jN, rtN, YP]
  rw [e] at hm
  exact Uset_sub_hull _ _ (fanP_ok _) hm

/-- **`yAbove`, proved**, every `n`. -/
theorem yAbove_holds (n : ℕ) : ∀ x ∈ Set.range (zcY (rtN n)), wvP (eN n) 1 - wvP (eN n) 2 ≤ x.2 := by
  intro x hx
  have hv : ∀ i, wvP (eN n) 1 - wvP (eN n) 2 ≤ (YP (eN n) i).2 := by
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rw [eN_zero]; exact YP_above_of above1_ok (fun x h => N1_sound h) (eval_e1 0 0)
    · obtain ⟨e0, e1'⟩ := eN_range hn
      have he : eN n * tau ^ 2 ≤ 1 := by
        have := tau_pos'; rw [le_div_iff₀ (by positivity)] at e1'; exact e1'
      exact YP_above_of above2_ok (fun x h => N2_sound h e0 he) (eval_e2 0)
  exact hull_above hv x (zc_in_YP n x hx)

end SandpileL8.XFam
