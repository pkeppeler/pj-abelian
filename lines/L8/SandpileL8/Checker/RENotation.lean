import SandpileL8.Checker.Reify

/-! Arithmetic notation on `RE`, so that reified mirrors can be written with the same text as the definitions. -/

namespace SandpileL8.Checker.RE

instance : Add RE := ⟨RE.add⟩
instance : Sub RE := ⟨RE.sub⟩
instance : Mul RE := ⟨RE.mul⟩
instance : Div RE := ⟨RE.div⟩
instance : Neg RE := ⟨RE.neg⟩
instance : HPow RE ℕ RE := ⟨RE.pow⟩
instance (n : ℕ) : OfNat RE n := ⟨RE.int n⟩

@[simp] theorem eval_add' (s w : ℝ) (a b : RE) : eval s w (a + b) = eval s w a + eval s w b := rfl
@[simp] theorem eval_sub' (s w : ℝ) (a b : RE) : eval s w (a - b) = eval s w a - eval s w b := rfl
@[simp] theorem eval_mul' (s w : ℝ) (a b : RE) : eval s w (a * b) = eval s w a * eval s w b := rfl
@[simp] theorem eval_div' (s w : ℝ) (a b : RE) : eval s w (a / b) = eval s w a / eval s w b := rfl
@[simp] theorem eval_neg' (s w : ℝ) (a : RE) : eval s w (-a) = -eval s w a := rfl
@[simp] theorem eval_pow' (s w : ℝ) (a : RE) (n : ℕ) : eval s w (a ^ n) = eval s w a ^ n := rfl
@[simp] theorem eval_ofNat' (s w : ℝ) (n : ℕ) [n.AtLeastTwo] :
    eval s w (no_index (OfNat.ofNat n : RE)) = (OfNat.ofNat n : ℝ) := by
  show ((n : Int) : ℝ) = _; simp; rfl
@[simp] theorem eval_one' (s w : ℝ) : eval s w (no_index (1 : RE)) = 1 := by show ((1 : Int) : ℝ) = _; simp
@[simp] theorem eval_zero' (s w : ℝ) : eval s w (no_index (0 : RE)) = 0 := by show ((0 : Int) : ℝ) = _; simp
@[simp] theorem eval_s (s w : ℝ) : eval s w RE.s = s := rfl
@[simp] theorem eval_w (s w : ℝ) : eval s w RE.w = w := rfl
@[simp] theorem eval_tau (s w : ℝ) : eval s w RE.tau = SandpileL8.tau := rfl

end SandpileL8.Checker.RE
