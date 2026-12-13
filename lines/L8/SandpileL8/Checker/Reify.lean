import SandpileL8.Checker.Ring

/-!
# Reflective checker, part 6: reified real expressions and their normal form

`RE` is a syntax for rational expressions in `s`, `w`, `tau` and integer constants. `RE.eval` reads it in `ℝ`.
`RE.norm e = (N, D)` computes numerator and denominator polynomials in `Z[σ][s, w]` (no cancellation).
`RE.divs e` lists the numerators of all divisors that occur. **`norm_sound`**: if every divisor is nonzero at
`(s, w)`, then `D(s, w) ≠ 0` and `eval e = N / D`.
-/

namespace SandpileL8.Checker

inductive RE where
  | s : RE
  | w : RE
  | tau : RE
  | int : Int → RE
  | add : RE → RE → RE
  | sub : RE → RE → RE
  | mul : RE → RE → RE
  | div : RE → RE → RE
  | neg : RE → RE
  | pow : RE → Nat → RE
  /-- A precomputed fraction `N / D`. -/
  | lit : P2 → P2 → RE

namespace RE

noncomputable def eval (s w : ℝ) : RE → ℝ
  | .s => s
  | .w => w
  | .tau => SandpileL8.tau
  | .int k => k
  | .add a b => eval s w a + eval s w b
  | .sub a b => eval s w a - eval s w b
  | .mul a b => eval s w a * eval s w b
  | .div a b => eval s w a / eval s w b
  | .neg a => -eval s w a
  | .pow a n => eval s w a ^ n
  | .lit N D => P2.ev N s w / P2.ev D s w

def sigma : QS := ⟨0, 1, 0⟩

def norm : RE → P2 × P2
  | .s => (P2.varS, P2.const QS.one)
  | .w => (P2.varW, P2.const QS.one)
  | .tau => (P2.const sigma, P2.const (QS.ofInt 2))
  | .int k => (P2.const (QS.ofInt k), P2.const QS.one)
  | .add a b => let x := norm a; let y := norm b
      (P2.add (P2.mul x.1 y.2) (P2.mul y.1 x.2), P2.mul x.2 y.2)
  | .sub a b => let x := norm a; let y := norm b
      (P2.sub (P2.mul x.1 y.2) (P2.mul y.1 x.2), P2.mul x.2 y.2)
  | .mul a b => let x := norm a; let y := norm b
      (P2.mul x.1 y.1, P2.mul x.2 y.2)
  | .div a b => let x := norm a; let y := norm b
      (P2.mul x.1 y.2, P2.mul x.2 y.1)
  | .neg a => let x := norm a; (P2.neg x.1, x.2)
  | .pow a n => let x := norm a; (P2.pow x.1 n, P2.pow x.2 n)
  | .lit N D => (N, D)

/-- Numerators of all divisors. -/
def divs : RE → List P2
  | .add a b | .sub a b | .mul a b => divs a ++ divs b
  | .div a b => (norm b).1 :: (divs a ++ divs b)
  | .neg a | .pow a _ => divs a
  | .lit _ D => [D]
  | _ => []

theorem norm_sound (s w : ℝ) : ∀ e : RE, (∀ d ∈ divs e, P2.ev d s w ≠ 0) →
    P2.ev (norm e).2 s w ≠ 0 ∧ eval s w e = P2.ev (norm e).1 s w / P2.ev (norm e).2 s w
  | .s, _ => by simp [norm, eval]
  | .w, _ => by simp [norm, eval]
  | .tau, _ => by
    have hs : sigma.val = 2 * SandpileL8.tau := by simp [sigma, QS.val]
    simp only [norm, eval, P2.ev_const, QS.val_ofInt, hs]
    constructor
    · norm_num
    · push_cast; field_simp
  | .int k, _ => by simp [norm, eval]
  | .add a b, h => by
    have ha := norm_sound s w a (fun d hd => h d (by simp [divs, hd]))
    have hb := norm_sound s w b (fun d hd => h d (by simp [divs, hd]))
    simp only [norm, eval, P2.ev_add, P2.ev_mul]
    refine ⟨mul_ne_zero ha.1 hb.1, ?_⟩
    rw [ha.2, hb.2]; field_simp [ha.1, hb.1]; try ring
  | .sub a b, h => by
    have ha := norm_sound s w a (fun d hd => h d (by simp [divs, hd]))
    have hb := norm_sound s w b (fun d hd => h d (by simp [divs, hd]))
    simp only [norm, eval, P2.ev_sub, P2.ev_mul]
    refine ⟨mul_ne_zero ha.1 hb.1, ?_⟩
    rw [ha.2, hb.2]; field_simp [ha.1, hb.1]; try ring
  | .mul a b, h => by
    have ha := norm_sound s w a (fun d hd => h d (by simp [divs, hd]))
    have hb := norm_sound s w b (fun d hd => h d (by simp [divs, hd]))
    simp only [norm, eval, P2.ev_mul]
    refine ⟨mul_ne_zero ha.1 hb.1, ?_⟩
    rw [ha.2, hb.2]; field_simp [ha.1, hb.1]
  | .div a b, h => by
    have ha := norm_sound s w a (fun d hd => h d (by simp [divs, hd]))
    have hb := norm_sound s w b (fun d hd => h d (by simp [divs, hd]))
    have hnb : P2.ev (norm b).1 s w ≠ 0 := h _ (by simp [divs])
    simp only [norm, eval, P2.ev_mul]
    refine ⟨mul_ne_zero ha.1 hnb, ?_⟩
    rw [ha.2, hb.2]; field_simp [ha.1, hb.1, hnb]
  | .neg a, h => by
    have ha := norm_sound s w a (fun d hd => h d (by simp [divs, hd]))
    simp only [norm, eval, P2.ev_neg]
    exact ⟨ha.1, by rw [ha.2]; ring⟩
  | .pow a n, h => by
    have ha := norm_sound s w a (fun d hd => h d (by simp [divs, hd]))
    simp only [norm, eval, P2.ev_pow]
    exact ⟨pow_ne_zero _ ha.1, by rw [ha.2, div_pow]⟩
  | .lit N D, h => by
    exact ⟨h D (by simp [divs]), rfl⟩

end RE

end SandpileL8.Checker

namespace SandpileL8.Checker

/-- A polynomial certified of strict constant sign on the box (minus open edges) is nonzero there. -/
theorem P2.ne_zero_of_check {ds dw : Nat} {d : P2} {os0 os1 ow0 ow1 : Bool} {c : Cert}
    (h : checkBox ds dw (P2.toQT d) os0 os1 ow0 ow1 c = true ∨
      checkBox ds dw (P2.toQT (P2.neg d)) os0 os1 ow0 ow1 c = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0)
    (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : P2.ev d s w ≠ 0 := by
  rcases h with h | h
  · have := checkBox_sound h hs0 hs1 hw0 hw1 e0 e1 f0 f1
    rw [P2.eval2_toQT] at this; exact this.ne'
  · have := checkBox_sound h hs0 hs1 hw0 hw1 e0 e1 f0 f1
    rw [P2.eval2_toQT, P2.ev_neg] at this; linarith

end SandpileL8.Checker
