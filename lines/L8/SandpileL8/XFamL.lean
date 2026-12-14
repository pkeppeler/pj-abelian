import SandpileL8.XFamA

/-!
# L8: the left-wall tree; `lTree` and `lLeft` discharged

The left wall is the top-wall family after the swap `ξ ↔ η` (L10 sec. 3.1, L11 NOTES 1.4). Its tree is the top-wall
tree of `XFamW` with root `rtL e = (1/2, vvP e 1, Dv)`, swapped. `lroot_eq_zP`: its root contact is the seam-P root
contact `zPe e` (kernel-checked identity in `e`, `lroot_chk`; mutant `lroot_mut`), as in `alphaP_proof.py`.
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.CertPilot (contW hexW)

/-- `swap` as a linear map. -/
noncomputable def swapL : (ℝ × ℝ) →ₗ[ℝ] (ℝ × ℝ) := (LinearEquiv.prodComm ℝ ℝ ℝ).toLinearMap

theorem swapL_apply (p : Pt) : swapL p = swap p := rfl

theorem swap_hull {n : ℕ} (V : Fin n → Pt) :
    convexHull ℝ (Set.range (fun i => swap (V i))) = swap '' convexHull ℝ (Set.range V) := by
  have h := LinearMap.image_convexHull swapL (Set.range V)
  have e1 : (⇑swapL '' Set.range V) = Set.range (fun i => swap (V i)) := by
    ext y; simp [swapL_apply]
  rw [e1] at h; rw [← h]; rfl

noncomputable def rtL (e : ℝ) : WNode := (1 / 2, vvP e 1, vvP e 0 - vvP e 1)
noncomputable def rtL' (e : ℝ) : WNode := (1 / 2, vvP e 2, vvP e 1 - vvP e 2)

theorem rtL_ok (e : ℝ) : WOK (rtL e) := ⟨by norm_num [rtL], by norm_num [rtL]⟩
theorem rtL'_ok (e : ℝ) : WOK (rtL' e) := ⟨by norm_num [rtL'], by norm_num [rtL']⟩

theorem LWL_eq (e : ℝ) : LWL e = fun i => swap (wK (wStep (rtL e) false) i) := by
  funext i; rw [LWL, wCont_eq two_pos]; simp only [wStep, rtL, Bool.false_eq_true, if_false, sWs, sW]; norm_num

theorem LWR_eq (e : ℝ) : LWR e = fun i => swap (wK (wStep (rtL e) true) i) := by
  funext i; rw [LWR, wCont_eq (by norm_num)]; simp only [wStep, rtL, if_true, sWs, sW]; norm_num

set_option maxRecDepth 100000

def lCR : RP := (vvPR RE.w 0 - vvPR RE.w 1, (vvPR RE.w 1 + (vvPR RE.w 0 - vvPR RE.w 1) * (1 - 1 / 2)))

theorem lroot_chk : zeroRE F false false true false ((zPeR RE.w).1 - lCR.1) = true ∧
    zeroRE F false false true false ((zPeR RE.w).2 - lCR.2) = true := by
  constructor <;> decide +kernel

/-- Mutant: unswapped, the identity check computes `false`. -/
theorem lroot_mut : zeroRE F false false true false ((zPeR RE.w).1 - lCR.2) = false := by decide +kernel

theorem lroot_eq_zP {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1) : swap (wC (rtL e)) = zPe e := by
  obtain ⟨h1, h2⟩ := lroot_chk
  have z1 := zeroRE_sound h1 (s := 0) (w := e) le_rfl zero_le_one he0.le he1 (by simp) (by simp)
    (fun _ => he0.ne') (by simp)
  have z2 := zeroRE_sound h2 (s := 0) (w := e) le_rfl zero_le_one he0.le he1 (by simp) (by simp)
    (fun _ => he0.ne') (by simp)
  have hz := evalP_zPeR 0 e RE.w
  simp only [evalP, Prod.ext_iff, RE.eval_w] at hz
  simp only [RE.eval_sub', hz.1, hz.2, lCR, RE.eval_add', RE.eval_mul', eval_vvPR, RE.eval_w] at z1 z2
  simp only [swap, wC, rtL, place, hexW]
  ext
  · simp only; norm_num at z1 ⊢; linarith
  · simp only; norm_num at z2 ⊢; linarith

/-- Left-wall contacts of `[m, m+1]` and `[m-1, m]`. -/
noncomputable def CLe (e : ℝ) : Set Pt := Set.range (fun p => swap (wC (wNode (rtL e) p)))
noncomputable def CLe' (e : ℝ) : Set Pt := Set.range (fun p => swap (wC (wNode (rtL' e) p)))

/-- **`CrossHyp.lTree`, proved.** -/
theorem lTree_holds {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1) : ∀ x ∈ CLe e,
    x = zPe e ∨ x ∈ convexHull ℝ (Set.range (LWL e)) ∪ convexHull ℝ (Set.range (LWR e)) := by
  rintro _ ⟨p, rfl⟩
  rcases p with _ | ⟨b, t⟩
  · left; exact lroot_eq_zP he0 he1
  · right
    have hm := wc_desc (rtL_ok e) [b] t
    simp only [List.singleton_append] at hm
    have e1 : wNode (rtL e) [b] = wStep (rtL e) b := rfl
    rw [e1] at hm
    have hs := Set.mem_image_of_mem swap hm
    cases b
    · left; rw [LWL_eq, swap_hull]; exact hs
    · right; rw [LWR_eq, swap_hull]; exact hs

theorem Dv_pos (e : ℝ) (he : 0 ≤ e) : 0 < vvP e 1 - vvP e 2 := by
  have hl := lam_mem
  have l0 : 0 < lam := by linarith
  have l1 : lam < 1 := by linarith
  have hm : 0 < mu ∧ mu < 1 := by
    have ht := one_lt_tau
    rw [mu_eq_inv]; exact ⟨by positivity, by rw [div_lt_one (by positivity)]; nlinarith⟩
  have hX : 0 < X0c := by unfold X0c; have := one_lt_tau; positivity
  have hX1 : 0 < 1 - X0c := by
    unfold X0c; have := one_lt_tau; rw [sub_pos, div_lt_one (by positivity)]; nlinarith
  have ht := tau_pos'
  unfold vvP
  have a : 0 < tau * X0c * lam * (1 - lam) := by
    have : 0 < 1 - lam := by linarith
    positivity
  have b : 0 ≤ e * (1 - X0c) * mu * (1 - mu) / tau := by
    have : 0 ≤ 1 - mu := by linarith [hm.2]
    have := hm.1; positivity
  have e : (tau * X0c * lam ^ 1 + e * (1 - X0c) * mu ^ 1 / tau) / 2 -
      (tau * X0c * lam ^ 2 + e * (1 - X0c) * mu ^ 2 / tau) / 2 =
      (tau * X0c * lam * (1 - lam) + e * (1 - X0c) * mu * (1 - mu) / tau) / 2 := by ring
  rw [e]; linarith

/-- **`CrossHyp.lLeft`, proved** (`e ≥ 0`): left-wall contacts of `[m-1, m]` have `ξ ≤ Dv_(m-1)`. -/
theorem lLeft_holds {e : ℝ} (he : 0 ≤ e) : ∀ x ∈ CLe' e, x.1 ≤ vvP e 1 - vvP e 2 := by
  rintro _ ⟨p, rfl⟩
  have hm := wc_desc (rtL'_ok e) [] p
  simp only [List.nil_append] at hm
  have := wK_height (wNode_ok (rtL'_ok e) []) (by simp [wNode, rtL']; linarith [Dv_pos e he]) _ hm
  simpa [swap, wNode, rtL'] using this

end SandpileL8.XFam
