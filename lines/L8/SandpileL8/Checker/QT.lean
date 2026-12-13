import SandpileL8.Algebra

/-!
# Reflective checker, part 1: `Z[tau]` coefficients and their signs

`QT` is a triple of integers `(a, b, c)` read as `a + b tau + c tau^2`. All checker computations use `Int` and `Nat`
only, so they run by kernel reduction (`decide +kernel`, GMP-backed `Nat` arithmetic); no `native_decide`.
The sign of a `QT` is decided from a rational enclosure `Ln/Dn < tau < Un/Dn` of width `10^-40`, proved once here
from the sign of the cubic at the two endpoints.
-/

namespace SandpileL8.Checker

structure QT where
  a : Int
  b : Int
  c : Int

namespace QT

def zero : QT := ⟨0, 0, 0⟩
def add (x y : QT) : QT := ⟨Int.add x.a y.a, Int.add x.b y.b, Int.add x.c y.c⟩
def smul (k : Int) (x : QT) : QT := ⟨Int.mul k x.a, Int.mul k x.b, Int.mul k x.c⟩

noncomputable def val (x : QT) : ℝ := (x.a : ℝ) + x.b * tau + x.c * tau ^ 2

@[simp] theorem val_zero : zero.val = 0 := by simp [val, zero]
@[simp] theorem val_add (x y : QT) : (add x y).val = x.val + y.val := by
  simp only [val, add, Int.add_def, Int.cast_add]; ring
@[simp] theorem val_smul (k : Int) (x : QT) : (smul k x).val = k * x.val := by
  simp only [val, smul, Int.mul_def, Int.cast_mul]; ring

end QT

/-! ## The enclosure of tau -/

def Ln : Int := 17148059167339864725708089277161519932886
def Un : Int := 17148059167339864725708089277161519932887
def Dn : Int := 10000000000000000000000000000000000000000

theorem tau_lo : (Ln : ℝ) / Dn < tau := lt_tau_of (by norm_num [pT, Ln, Dn])
theorem tau_hi : tau < (Un : ℝ) / Dn := tau_lt_of (by norm_num [pT, Un, Dn])

namespace QT

/-- A lower bound of `(a + b tau + c tau^2) Dn^2`. -/
def lb (x : QT) : Int :=
  x.a * Dn * Dn + x.b * (if 0 ≤ x.b then Ln else Un) * Dn + x.c * (if 0 ≤ x.c then Ln * Ln else Un * Un)

def isZero (x : QT) : Bool := x.a == 0 && x.b == 0 && x.c == 0
def pos (x : QT) : Bool := decide (0 < x.lb)
/-- Nonnegative: exactly zero, or certified positive. -/
def ok (x : QT) : Bool := x.isZero || x.pos

theorem lb_le (x : QT) : (x.lb : ℝ) ≤ x.val * (Dn : ℝ) ^ 2 := by
  have hD : (0 : ℝ) < Dn := by norm_num [Dn]
  have hlo : (Ln : ℝ) < tau * Dn := by have := tau_lo; rwa [div_lt_iff₀ hD] at this
  have hhi : tau * Dn < (Un : ℝ) := by have := tau_hi; rwa [lt_div_iff₀ hD] at this
  have hL : (0 : ℝ) < Ln := by norm_num [Ln]
  have hb : (x.b : ℝ) * (if 0 ≤ x.b then Ln else Un : Int) ≤ x.b * (tau * Dn) := by
    split_ifs with h
    · have : (0 : ℝ) ≤ x.b := by exact_mod_cast h
      push_cast; exact mul_le_mul_of_nonneg_left hlo.le this
    · have : (x.b : ℝ) ≤ 0 := by push_neg at h; exact_mod_cast h.le
      push_cast; exact mul_le_mul_of_nonpos_left hhi.le this
  have hc : (x.c : ℝ) * (if 0 ≤ x.c then Ln * Ln else Un * Un : Int) ≤ x.c * (tau * Dn) ^ 2 := by
    split_ifs with h
    · have : (0 : ℝ) ≤ x.c := by exact_mod_cast h
      push_cast
      exact mul_le_mul_of_nonneg_left (by nlinarith) this
    · have : (x.c : ℝ) ≤ 0 := by push_neg at h; exact_mod_cast h.le
      push_cast
      exact mul_le_mul_of_nonpos_left (by nlinarith) this
  have e : x.val * (Dn : ℝ) ^ 2 = x.a * Dn * Dn + x.b * (tau * Dn) * Dn + x.c * (tau * Dn) ^ 2 := by
    simp only [val]; ring
  rw [e]
  have : (x.lb : ℝ) = x.a * Dn * Dn + x.b * (if 0 ≤ x.b then Ln else Un : Int) * Dn
      + x.c * (if 0 ≤ x.c then Ln * Ln else Un * Un : Int) := by
    simp only [lb]; push_cast; ring
  rw [this]
  nlinarith

theorem pos_sound {x : QT} (h : x.pos = true) : 0 < x.val := by
  have h' : 0 < x.lb := by simpa [pos] using h
  have h1 : (0 : ℝ) < x.lb := by exact_mod_cast h'
  have h2 := lb_le x
  have hD : (0 : ℝ) < (Dn : ℝ) ^ 2 := by norm_num [Dn]
  by_contra hn
  push_neg at hn
  nlinarith

theorem isZero_sound {x : QT} (h : x.isZero = true) : x.val = 0 := by
  simp only [isZero, Bool.and_eq_true, beq_iff_eq] at h
  obtain ⟨⟨ha, hb⟩, hc⟩ := h
  simp [val, ha, hb, hc]

theorem ok_sound {x : QT} (h : x.ok = true) : 0 ≤ x.val := by
  simp only [ok, Bool.or_eq_true] at h
  rcases h with h | h
  · exact (isZero_sound h).ge
  · exact (pos_sound h).le

end QT

end SandpileL8.Checker
