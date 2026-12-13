import SandpileL8.Checker

/-!
# Checker examples (sanity tests of the kernel execution path)

* `ex_split`: `100 s^2 - 100 s + 26 > 0` on `[0,1]` needs one bisection (its Bernstein coefficient 1 on `[0,1]` is
  negative); the certificate tree `ss leaf leaf` passes.
* `ex_tau`: `tau^2 - tau - 1 > 0` (`tau = 1.7148...`), a pure `Z[tau]` sign.
* `ex_ring`: `(s + tau)(s - tau) = s^2 - tau^2` as a polynomial identity over `Z[σ]` (`isZeroP` of the difference).
-/

namespace SandpileL8.Checker

def exP : List (List QT) := [[⟨26, 0, 0⟩], [⟨-100, 0, 0⟩], [⟨100, 0, 0⟩]]

theorem ex_split_check : checkBox 2 0 exP false false false false (.ss .leaf .leaf) = true := by decide +kernel

theorem ex_split {s : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) : 0 < eval2 exP s 0 :=
  checkBox_sound ex_split_check hs0 hs1 le_rfl zero_le_one (by simp) (by simp) (by simp) (by simp)

theorem ex_split' {s : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) : 0 < 100 * s ^ 2 - 100 * s + 26 := by
  have := ex_split hs0 hs1
  simp [exP, eval2, peval, QT.val] at this
  nlinarith [this]

theorem ex_tau_check : QT.pos ⟨-1, -1, 1⟩ = true := by decide +kernel

theorem ex_tau : 0 < tau ^ 2 - tau - 1 := by
  have := QT.pos_sound ex_tau_check
  simp only [QT.val] at this; push_cast at this; linarith

def exL : RE := .mul (.add .s .tau) (.sub .s .tau)
def exR : RE := .sub (.pow .s 2) (.pow .tau 2)

theorem ex_ring_check :
    P2.isZeroP (P2.sub (P2.mul (RE.norm exL).1 (RE.norm exR).2) (P2.mul (RE.norm exR).1 (RE.norm exL).2)) = true := by
  decide +kernel

theorem ex_ring (s : ℝ) : (s + tau) * (s - tau) = s ^ 2 - tau ^ 2 := by
  have h0 := P2.isZeroP_sound _ ex_ring_check s 0
  have hL := RE.norm_sound s 0 exL (by simp [exL, RE.divs])
  have hR := RE.norm_sound s 0 exR (by simp [exR, RE.divs])
  rw [P2.ev_sub, P2.ev_mul, P2.ev_mul] at h0
  have e1 : RE.eval s 0 exL = (s + tau) * (s - tau) := rfl
  have e2 : RE.eval s 0 exR = s ^ 2 - tau ^ 2 := rfl
  rw [← e1, ← e2, hL.2, hR.2, div_eq_div_iff hL.1 hR.1]
  linarith

end SandpileL8.Checker
