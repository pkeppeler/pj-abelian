import SandpileL8.Checker.Box

/-!
# Reflective checker, part 5: exact arithmetic in `Z[σ]` (`σ = 2 tau`) and bivariate polynomials over it

`σ = 2 tau` is an algebraic integer: `σ^3 = σ^2 + 6σ + 8` (from `2tau^3 - tau^2 - 3tau - 2 = 0`), so products of
`a + bσ + cσ^2` with integer `a, b, c` stay integral; this is the reduction modulo the cubic.
`P2 = List (List QS)` is a dense polynomial `Σ_i s^i Σ_j P_ij w^j` with `Z[σ]` coefficients; `add`, `neg`, `mul` with
`ev` a ring homomorphism into `ℝ` (`ev_add`, `ev_neg`, `ev_mul`). `isZeroP` decides `P = 0` coefficientwise
(`isZeroP_sound`), so polynomial identities are checked as "difference is the zero polynomial".
`toQT` converts to the `tau`-basis used by the Bernstein checker (`a + bσ + cσ^2 = a + 2b tau + 4c tau^2`).
-/

namespace SandpileL8.Checker

structure QS where
  a : Int
  b : Int
  c : Int

namespace QS

def zero : QS := ⟨0, 0, 0⟩
def one : QS := ⟨1, 0, 0⟩
def ofInt (k : Int) : QS := ⟨k, 0, 0⟩
def add (x y : QS) : QS := ⟨Int.add x.a y.a, Int.add x.b y.b, Int.add x.c y.c⟩
def neg (x : QS) : QS := ⟨Int.neg x.a, Int.neg x.b, Int.neg x.c⟩
/-- Product, reduced by `σ^3 = σ^2 + 6σ + 8`, `σ^4 = 7σ^2 + 14σ + 8` (written with `Int.add`/`Int.mul` directly, which
the kernel reduces faster than the notation). -/
def mulCore (a0 b0 c0 a1 b1 c1 : Int) (p3 p4 : Int) : QS :=
  ⟨Int.add (Int.mul a0 a1) (Int.add (Int.mul 8 p3) (Int.mul 8 p4)),
   Int.add (Int.add (Int.mul a0 b1) (Int.mul b0 a1)) (Int.add (Int.mul 6 p3) (Int.mul 14 p4)),
   Int.add (Int.add (Int.add (Int.mul a0 c1) (Int.mul b0 b1)) (Int.mul c0 a1)) (Int.add p3 (Int.mul 7 p4))⟩
def mul (x y : QS) : QS :=
  mulCore x.a x.b x.c y.a y.b y.c (Int.add (Int.mul x.b y.c) (Int.mul x.c y.b)) (Int.mul x.c y.c)
def isZero (x : QS) : Bool := x.a == 0 && x.b == 0 && x.c == 0

noncomputable def val (x : QS) : ℝ := (x.a : ℝ) + x.b * (2 * tau) + x.c * (2 * tau) ^ 2

def toQT (x : QS) : QT := ⟨x.a, 2 * x.b, 4 * x.c⟩

@[simp] theorem val_zero : zero.val = 0 := by simp [val, zero]
@[simp] theorem val_one : one.val = 1 := by simp [val, one]
@[simp] theorem val_ofInt (k : Int) : (ofInt k).val = k := by simp [val, ofInt]
@[simp] theorem val_add (x y : QS) : (add x y).val = x.val + y.val := by
  simp only [val, add, Int.add_def, Int.cast_add]; ring
@[simp] theorem val_neg (x : QS) : (neg x).val = -x.val := by
  simp only [val, neg, show ∀ z : Int, Int.neg z = -z from fun _ => rfl, Int.cast_neg]; ring
@[simp] theorem val_mul (x y : QS) : (mul x y).val = x.val * y.val := by
  simp only [val, mul, mulCore, Int.add_def, Int.mul_def, Int.cast_add, Int.cast_mul, Int.cast_ofNat]
  have h := tau_root'
  linear_combination (-4 * ((x.b : ℝ) * y.c + x.c * y.b + 2 * x.c * y.c * tau + x.c * y.c)) * h
theorem val_toQT (x : QS) : (toQT x).val = x.val := by simp only [QT.val, toQT, val, Int.cast_mul]; push_cast; ring
theorem isZero_sound {x : QS} (h : x.isZero = true) : x.val = 0 := by
  simp only [isZero, Bool.and_eq_true, beq_iff_eq] at h
  obtain ⟨⟨ha, hb⟩, hc⟩ := h; simp [val, ha, hb, hc]

end QS

/-! ## Univariate lists over `Z[σ]` (the inner variable `w`) -/

def addW : List QS → List QS → List QS
  | x :: xs, y :: ys => QS.add x y :: addW xs ys
  | xs, [] => xs
  | [], ys => ys

def scaleW (c : QS) (p : List QS) : List QS := p.map (QS.mul c)

def mulW : List QS → List QS → List QS
  | [], _ => []
  | c :: cs, q => addW (scaleW c q) (QS.zero :: mulW cs q)

noncomputable def evW : List QS → ℝ → ℝ
  | [], _ => 0
  | c :: cs, w => c.val + w * evW cs w

theorem evW_addW : ∀ (p q : List QS) (w : ℝ), evW (addW p q) w = evW p w + evW q w
  | x :: xs, y :: ys, w => by simp only [addW, evW, QS.val_add]; rw [evW_addW xs ys w]; ring
  | x :: xs, [], w => by simp [addW, evW]
  | [], ys, w => by cases ys <;> simp [addW, evW]

theorem evW_scaleW (c : QS) : ∀ (p : List QS) (w : ℝ), evW (scaleW c p) w = c.val * evW p w
  | [], w => by simp [scaleW, evW]
  | x :: xs, w => by
    simp only [scaleW, List.map_cons, evW, QS.val_mul] at *
    rw [show (List.map (QS.mul c) xs) = scaleW c xs from rfl, evW_scaleW c xs w]; ring

theorem evW_mulW : ∀ (p q : List QS) (w : ℝ), evW (mulW p q) w = evW p w * evW q w
  | [], q, w => by simp [mulW, evW]
  | c :: cs, q, w => by
    simp only [mulW, evW_addW, evW_scaleW, evW, QS.val_zero]; rw [evW_mulW cs q w]; ring

/-! ## Bivariate dense polynomials -/

abbrev P2 := List (List QS)

namespace P2

def add : P2 → P2 → P2
  | x :: xs, y :: ys => addW x y :: add xs ys
  | xs, [] => xs
  | [], ys => ys

def neg (P : P2) : P2 := P.map (fun r => r.map QS.neg)

def sub (P Q : P2) : P2 := add P (neg Q)

/-- Multiply every row by the univariate `r(w)`. -/
def mulRow (r : List QS) (Q : P2) : P2 := Q.map (mulW r)

def mul : P2 → P2 → P2
  | [], _ => []
  | r :: rs, Q => add (mulRow r Q) ([] :: mul rs Q)

def const (c : QS) : P2 := [[c]]
def varS : P2 := [[], [QS.one]]
def varW : P2 := [[QS.zero, QS.one]]

def pow (P : P2) : Nat → P2
  | 0 => const QS.one
  | n + 1 => mul P (pow P n)

def isZeroP (P : P2) : Bool := P.all (fun r => r.all QS.isZero)

def toQT (P : P2) : List (List QT) := P.map (fun r => r.map QS.toQT)

noncomputable def ev : P2 → ℝ → ℝ → ℝ
  | [], _, _ => 0
  | r :: rs, s, w => evW r w + s * ev rs s w

theorem ev_add : ∀ (P Q : P2) (s w : ℝ), ev (add P Q) s w = ev P s w + ev Q s w
  | x :: xs, y :: ys, s, w => by simp only [add, ev, evW_addW]; rw [ev_add xs ys s w]; ring
  | x :: xs, [], s, w => by simp [add, ev]
  | [], ys, s, w => by cases ys <;> simp [add, ev]

theorem evW_negW : ∀ (p : List QS) (w : ℝ), evW (p.map QS.neg) w = -evW p w
  | [], w => by simp [evW]
  | x :: xs, w => by simp only [List.map_cons, evW, QS.val_neg]; rw [evW_negW xs w]; ring

theorem ev_neg : ∀ (P : P2) (s w : ℝ), ev (neg P) s w = -ev P s w
  | [], s, w => by simp [neg, ev]
  | r :: rs, s, w => by
    simp only [neg, List.map_cons, ev, evW_negW] at *
    rw [show List.map (fun r => List.map QS.neg r) rs = neg rs from rfl, ev_neg rs s w]; ring

theorem ev_sub (P Q : P2) (s w : ℝ) : ev (sub P Q) s w = ev P s w - ev Q s w := by
  simp [sub, ev_add, ev_neg]; ring

theorem ev_mulRow (r : List QS) : ∀ (Q : P2) (s w : ℝ), ev (mulRow r Q) s w = evW r w * ev Q s w
  | [], s, w => by simp [mulRow, ev]
  | q :: qs, s, w => by
    simp only [mulRow, List.map_cons, ev, evW_mulW] at *
    rw [show List.map (mulW r) qs = mulRow r qs from rfl, ev_mulRow r qs s w]; ring

theorem ev_mul : ∀ (P Q : P2) (s w : ℝ), ev (mul P Q) s w = ev P s w * ev Q s w
  | [], Q, s, w => by simp [mul, ev]
  | r :: rs, Q, s, w => by
    simp only [mul, ev_add, ev_mulRow, ev, evW]; rw [ev_mul rs Q s w]; ring

@[simp] theorem ev_const (c : QS) (s w : ℝ) : ev (const c) s w = c.val := by simp [const, ev, evW]
@[simp] theorem ev_varS (s w : ℝ) : ev varS s w = s := by simp [varS, ev, evW]
@[simp] theorem ev_varW (s w : ℝ) : ev varW s w = w := by simp [varW, ev, evW]

theorem ev_pow (P : P2) (s w : ℝ) : ∀ n, ev (pow P n) s w = ev P s w ^ n
  | 0 => by simp [pow]
  | n + 1 => by rw [pow, ev_mul, ev_pow P s w n]; ring

theorem evW_zero_of_all : ∀ (r : List QS), r.all QS.isZero = true → ∀ w, evW r w = 0
  | [], _, w => by simp [evW]
  | x :: xs, h, w => by
    simp only [List.all_cons, Bool.and_eq_true] at h
    simp only [evW, QS.isZero_sound h.1, evW_zero_of_all xs h.2 w]; ring

theorem isZeroP_sound : ∀ (P : P2), isZeroP P = true → ∀ s w, ev P s w = 0
  | [], _, s, w => by simp [ev]
  | r :: rs, h, s, w => by
    simp only [isZeroP, List.all_cons, Bool.and_eq_true] at h
    simp only [ev, evW_zero_of_all r h.1 w, isZeroP_sound rs h.2 s w]; ring

/-- The `tau`-basis copy has the same value. -/
theorem eval2_toQT : ∀ (P : P2) (s w : ℝ), eval2 (toQT P) s w = ev P s w
  | [], s, w => by simp [toQT, eval2, ev]
  | r :: rs, s, w => by
    have hr : ∀ (p : List QS), peval (p.map QS.toQT) w = evW p w := by
      intro p; induction p with
      | nil => simp [peval, evW]
      | cons x xs ih => simp only [List.map_cons, peval, evW, QS.val_toQT, ih]
    simp only [toQT, List.map_cons, eval2, ev, hr] at *
    rw [show List.map (fun r => List.map QS.toQT r) rs = toQT rs from rfl, eval2_toQT rs s w]

end P2

end SandpileL8.Checker
