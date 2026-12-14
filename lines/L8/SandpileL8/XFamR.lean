import SandpileL8.XFamL
import SandpileL8.YFaithL10

/-!
# L8: `wRootOff` discharged, and L11 4.5 with every hypothesis except the P tree

`wroot_next`: the root contact of the top-wall node `[m-1, m]` (normalisation of `I_n`) is `λ` times the seam-Y root
contact of `I_(n+1)` in its own normalisation, `e ↦ e/τ²` (kernel-checked identity in `e`, `wnext_chk`; mutant
`wnext_mut`). With the placement `o₀ = S(-1) = Spt(X0 λ, Y0 μ)`, both normalisations are the absolute frame scaled
by `λ^(-n)`, `λ^(-n-1)` (`oN_seam`, `zcY_unitRoot`), so the wall root contact is L8's contact `zcY (rootN o₀ (n+1)) []`
scaled back, and `yAll_II` (contacts of different unit intervals differ) gives `wRootOff_holds`.
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.CertPilot (contW hexW)
open SandpileL8.YT SandpileL8.YCross

set_option maxRecDepth 100000

def wC'R : RP := ((wvPR RE.w 2 + (wvPR RE.w 1 - wvPR RE.w 2) * (1 - 1 / 2)), wvPR RE.w 1 - wvPR RE.w 2)
def zNextR : RP := (lamR * (zYeR (RE.w / RE.tau ^ 2)).1, lamR * (zYeR (RE.w / RE.tau ^ 2)).2)

theorem wnext_chk : zeroRE F false false true false (zNextR.1 - wC'R.1) = true ∧
    zeroRE F false false true false (zNextR.2 - wC'R.2) = true := by
  constructor <;> decide +kernel

/-- Mutant: without the factor `λ` the identity check computes `false`. -/
theorem wnext_mut : zeroRE F false false true false ((zYeR (RE.w / RE.tau ^ 2)).2 - wC'R.2) = false := by
  decide +kernel

theorem wroot_next {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1) :
    wC (rtW' e) = (lam * (zYe (e / tau ^ 2)).1, lam * (zYe (e / tau ^ 2)).2) := by
  obtain ⟨h1, h2⟩ := wnext_chk
  have z1 := zeroRE_sound h1 (s := 0) (w := e) le_rfl zero_le_one he0.le he1 (by simp) (by simp)
    (fun _ => he0.ne') (by simp)
  have z2 := zeroRE_sound h2 (s := 0) (w := e) le_rfl zero_le_one he0.le he1 (by simp) (by simp)
    (fun _ => he0.ne') (by simp)
  have hz := evalP_zYeR 0 e (RE.w / RE.tau ^ 2)
  simp only [evalP, Prod.ext_iff, RE.eval_div', RE.eval_w, RE.eval_pow', RE.eval_tau] at hz
  simp only [zNextR, wC'R, RE.eval_sub', RE.eval_mul', hz.1, hz.2, eval_lamR, RE.eval_add', eval_wvPR,
    RE.eval_w] at z1 z2
  simp only [wC, rtW', place, hexW]
  ext
  · simp only; norm_num at z1 ⊢; linarith
  · simp only; norm_num at z2 ⊢; linarith

/-- The placement `o₀ = S(-1)`. -/
noncomputable def o0 : Pt := Spt (X0c * lam) ((1 - X0c) * mu)

theorem oN_scale (n : ℕ) : oN o0 n = (lam ^ n * (Sa (eN n)).1, lam ^ n * (Sa (eN n)).2) := by
  have hl : 0 < lam := by have := lam_mem; linarith
  rw [o0, oN_seam]
  simp only [Sa, Spt, eN, div_pow]
  have : (0:ℝ) < lam ^ n := by positivity
  ext <;> simp only <;> field_simp <;> ring

theorem zc_rootN (n : ℕ) (p : List Bool) :
    zcY (rootN o0 n) p = aff (0, 0) (lam ^ n) (zcY (rtN n) p) := by
  rw [rootN, zcY_unitRoot, oN_scale]
  simp

theorem eN_succ (n : ℕ) : eN (n + 1) = eN n / tau ^ 2 := by
  unfold eN; rw [pow_succ, mu_div_lam]; ring

/-- **`CrossHyp.wRootOff`, proved**, every `n`. -/
theorem wRootOff_holds (n : ℕ) : wC (rtW' (eN n)) ∉ Set.range (zcY (rtN n)) := by
  rintro ⟨p, hp⟩
  have he0 : 0 < eN n := by
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rw [eN_zero]; exact one_pos
    · exact (eN_range hn).1
  have he1 : eN n ≤ 1 := by
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rw [eN_zero]
    · have := (eN_range hn).2; have := one_lt_tau
      have : 1 / tau ^ 2 ≤ 1 := by rw [div_le_one (by positivity)]; nlinarith
      linarith
  have hw := wroot_next he0 he1
  rw [← eN_succ] at hw
  apply yAll_II o0 n (n + 1) p [] (by simp)
  rw [zc_rootN, zc_rootN, hp, hw]
  have : zcY (rtN (n + 1)) [] = zYe (eN (n + 1)) := zcY_rtN_nil _
  rw [this]
  simp only [aff, pow_succ]; ext <;> simp <;> ring

/-! ## L11 4.5 with every hypothesis discharged except the P tree -/

theorem eN_le_one (n : ℕ) : 0 < eN n ∧ eN n ≤ 1 := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · rw [eN_zero]; exact ⟨one_pos, le_rfl⟩
  · obtain ⟨h0, h1⟩ := eN_range hn
    have := one_lt_tau
    have : 1 / tau ^ 2 ≤ 1 := by rw [div_le_one (by positivity)]; nlinarith
    exact ⟨h0, by linarith⟩

/-- **L11 4.5 for every unit interval `I_n`**: L8's seam-Y tree (`zcY (rtN n)`), the Lean top-wall trees (`CWe`,
`CWe'`) and left-wall trees (`CLe`, `CLe'`); the only hypotheses left are about the seam-P contact set `CP`:
`pTree` (every P contact is the root contact or in a child container hull) and `pRight` (`ξ ≥ S_ξ(m)`). -/
theorem crossFamily_contacts_all (n : ℕ) {CP : Set Pt}
    (pTree : ∀ x ∈ CP, x = zPe (eN n) ∨
      x ∈ convexHull ℝ (range2 (PL (eN n))) ∪ convexHull ℝ (range2 (PR (eN n))))
    (pRight : ∀ x ∈ CP, (Sa (eN n)).1 ≤ x.1) :
    Set.range (zcY (rtN n)) ∩ CWe (eN n) ⊆ {zYe (eN n)} ∧ Set.range (zcY (rtN n)) ∩ CWe' (eN n) = ∅ ∧
      CLe (eN n) ∩ CP ⊆ {zPe (eN n)} ∧ CP ∩ CLe' (eN n) = ∅ := by
  obtain ⟨e0, e1⟩ := eN_le_one n
  have H : CrossHypPL (eN n) CP (CLe (eN n)) (CLe' (eN n)) :=
    ⟨pTree, lTree_holds e0 e1, pRight, lLeft_holds e0.le⟩
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · have := crossFamily_contacts0_YW H (yAbove_holds 0) (wRootOff_holds 0)
    rw [eN_zero] at this ⊢
    exact this
  · exact crossFamily_contacts_YW hn H (yAbove_holds n) (wRootOff_holds n)

end SandpileL8.XFam
