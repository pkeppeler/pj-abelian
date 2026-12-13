import SandpileL8.Checker.RENotation

/-!
# Reflective checker, part 7: glue for faithfulness proofs

* `step_sound`: if `N_e · W - X · D_e` is the zero polynomial (`(N_e, D_e) = norm e`), every divisor of `e` is nonzero,
  and `W ≠ 0`, then `eval e = X / W`. This certifies an intermediate object as an explicit fraction.
* `subst2 P Qn Qd n = Σ_i s^i Σ_j P_ij Qn^j Qd^(n-j)`: substituting `w := Qn/Qd` (`ev_subst2`).
* `sgnPos d`: `d` (or `-d`) passes the strict box check with all edges open (`sgn_sound`).
-/

namespace SandpileL8.Checker

open P2

theorem step_sound {e : RE} {X W : P2}
    (hz : isZeroP (sub (mul (RE.norm e).1 W) (mul X (RE.norm e).2)) = true) {s w : ℝ}
    (hd : ∀ d ∈ RE.divs e, ev d s w ≠ 0) (hW : ev W s w ≠ 0) : RE.eval s w e = ev X s w / ev W s w := by
  have h0 := isZeroP_sound _ hz s w
  rw [ev_sub, ev_mul, ev_mul] at h0
  obtain ⟨hD, he⟩ := RE.norm_sound s w e hd
  rw [he, div_eq_div_iff hD hW]
  linarith

/-! ## Substitution of the second variable -/

/-- `Σ_j r_j Qn^j Qd^(n-j)` for one row `r` (Horner, with the `Qd` powers). -/
def substRow (Qn Qd : P2) : Nat → List QS → P2
  | _, [] => []
  | n, c :: cs => add (mul (const c) (pow Qd n)) (mul Qn (substRow Qn Qd (n - 1) cs))

def subst2 (Qn Qd : P2) (n : Nat) : P2 → P2
  | [] => []
  | r :: rs => add (substRow Qn Qd n r) (mul varS (subst2 Qn Qd n rs))

theorem ev_substRow (Qn Qd : P2) (s w : ℝ) (hd : ev Qd s w ≠ 0) :
    ∀ (n : Nat) (r : List QS), r.length ≤ n + 1 →
    ev (substRow Qn Qd n r) s w = ev Qd s w ^ n * evW r (ev Qn s w / ev Qd s w)
  | n, [], _ => by simp [substRow, ev, evW]
  | 0, [c], _ => by simp [substRow, ev_add, ev_mul, ev_pow, evW, ev]
  | 0, _ :: _ :: _, h => by simp at h
  | n + 1, c :: cs, h => by
    have hc : cs.length ≤ n + 1 := by simpa using h
    simp only [substRow, ev_add, ev_mul, ev_const, ev_pow, Nat.add_sub_cancel, evW]
    rw [ev_substRow Qn Qd s w hd n cs hc]
    field_simp
    ring

theorem ev_subst2 (Qn Qd : P2) (n : Nat) (s w : ℝ) (hd : ev Qd s w ≠ 0) :
    ∀ (P : P2), (∀ r ∈ P, r.length ≤ n + 1) →
    ev (subst2 Qn Qd n P) s w = ev Qd s w ^ n * ev P s (ev Qn s w / ev Qd s w)
  | [], _ => by simp [subst2, ev]
  | r :: rs, h => by
    simp only [subst2, ev_add, ev_mul, ev_varS, ev]
    rw [ev_substRow Qn Qd s w hd n r (h r (List.mem_cons_self ..)),
      ev_subst2 Qn Qd n s w hd rs (fun r' hr' => h r' (List.mem_cons_of_mem _ hr'))]
    ring

def rowsLe (n : Nat) (P : P2) : Bool := P.all (fun r => decide (r.length ≤ n + 1))

theorem rowsLe_sound {n : Nat} {P : P2} (h : rowsLe n P = true) : ∀ r ∈ P, r.length ≤ n + 1 := by
  simpa [rowsLe] using h

/-! ## Sign certificates with all edges open -/

def degS (P : P2) : Nat := P.length - 1
def degW (P : P2) : Nat := P.foldl (fun m r => max m (r.length - 1)) 0

/-- `d > 0` on the open square (strict criterion, all edges open, no subdivision). -/
def posOpen (d : P2) : Bool := checkBox (degS d) (degW d) (toQT d) true true true true .leaf

theorem posOpen_sound {d : P2} (h : posOpen d = true) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w)
    (hw1 : w < 1) : 0 < ev d s w := by
  have := checkBox_sound h hs0.le hs1.le hw0.le hw1.le (fun _ => hs0.ne') (fun _ => hs1.ne) (fun _ => hw0.ne')
    (fun _ => hw1.ne)
  rwa [eval2_toQT] at this

/-- `d` has a strict constant sign on the open square. -/
def sgnOpen (d : P2) : Bool := posOpen d || posOpen (neg d)

theorem sgnOpen_sound {d : P2} (h : sgnOpen d = true) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w)
    (hw1 : w < 1) : ev d s w ≠ 0 := by
  simp only [sgnOpen, Bool.or_eq_true] at h
  rcases h with h | h
  · exact (posOpen_sound h hs0 hs1 hw0 hw1).ne'
  · have := posOpen_sound h hs0 hs1 hw0 hw1
    rw [ev_neg] at this; linarith

/-- All divisors of `e` have a strict constant sign on the open square. -/
def divsOpen (e : RE) : Bool := (RE.divs e).all sgnOpen

theorem divsOpen_sound {e : RE} (h : divsOpen e = true) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w)
    (hw1 : w < 1) : ∀ d ∈ RE.divs e, ev d s w ≠ 0 := by
  intro d hd
  simp only [divsOpen, List.all_eq_true] at h
  exact sgnOpen_sound (h d hd) hs0 hs1 hw0 hw1

/-- A certified step on the open square: identity, divisors, and the new denominator. -/
def stepOK (e : RE) (X W : P2) : Bool :=
  isZeroP (sub (mul (RE.norm e).1 W) (mul X (RE.norm e).2)) && divsOpen e && sgnOpen W

theorem stepOK_sound {e : RE} {X W : P2} (h : stepOK e X W = true) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1)
    (hw0 : 0 < w) (hw1 : w < 1) : RE.eval s w e = ev X s w / ev W s w ∧ ev W s w ≠ 0 := by
  simp only [stepOK, Bool.and_eq_true] at h
  obtain ⟨⟨hz, hd⟩, hW⟩ := h
  have hW' := sgnOpen_sound hW hs0 hs1 hw0 hw1
  exact ⟨step_sound hz (divsOpen_sound hd hs0 hs1 hw0 hw1) hW', hW'⟩

end SandpileL8.Checker

namespace SandpileL8.Checker

open P2

/-- Strict positivity on the box with given open edges (no subdivision). -/
def posBox (os0 os1 ow0 ow1 : Bool) (d : P2) : Bool :=
  checkBox (degS d) (degW d) (toQT d) os0 os1 ow0 ow1 .leaf

theorem posBox_sound {os0 os1 ow0 ow1 : Bool} {d : P2} (h : posBox os0 os1 ow0 ow1 d = true) {s w : ℝ}
    (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0) (e1 : os1 = true → s ≠ 1)
    (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : 0 < ev d s w := by
  have := checkBox_sound h hs0 hs1 hw0 hw1 e0 e1 f0 f1
  rwa [eval2_toQT] at this

/-- The band step: `N/D` at `(s, q)` with `q = Qn/Qd` equals `L · A / B` (polynomial identity after substitution),
so it is positive when `L > 0` and `A B > 0`. -/
theorem band_pos {N D Qn Qd L A B : P2} {n : ℕ} {s w : ℝ}
    (hid : isZeroP (sub (mul (subst2 Qn Qd n N) B) (mul (mul L A) (subst2 Qn Qd n D))) = true)
    (hN : rowsLe n N = true) (hD : rowsLe n D = true) (hQd : ev Qd s w ≠ 0)
    (hD0 : ev D s (ev Qn s w / ev Qd s w) ≠ 0) (hL : 0 < ev L s w) (hAB : 0 < ev A s w * ev B s w) :
    0 < ev N s (ev Qn s w / ev Qd s w) / ev D s (ev Qn s w / ev Qd s w) := by
  have h0 := isZeroP_sound _ hid s w
  rw [ev_sub, ev_mul, ev_mul, ev_mul, ev_subst2 Qn Qd n s w hQd N (rowsLe_sound hN),
    ev_subst2 Qn Qd n s w hQd D (rowsLe_sound hD)] at h0
  set x := ev N s (ev Qn s w / ev Qd s w)
  set y := ev D s (ev Qn s w / ev Qd s w)
  have hp : ev Qd s w ^ n ≠ 0 := pow_ne_zero _ hQd
  have hB : ev B s w ≠ 0 := by intro h; rw [h, mul_zero] at hAB; exact lt_irrefl _ hAB
  have key : x * ev B s w = ev L s w * ev A s w * y := by
    have := mul_left_cancel₀ hp (by linear_combination h0 : ev Qd s w ^ n * (x * ev B s w) = ev Qd s w ^ n * (ev L s w * ev A s w * y))
    exact this
  have : x / y = ev L s w * (ev A s w * ev B s w) / (ev B s w) ^ 2 := by
    field_simp; linear_combination (ev B s w) * key
  rw [this]
  positivity

/-- Sign pair: `A` and `B` both positive or both negative on the box. -/
def samesign (os0 os1 ow0 ow1 : Bool) (A B : P2) : Bool :=
  (posBox os0 os1 ow0 ow1 A && posBox os0 os1 ow0 ow1 B) ||
  (posBox os0 os1 ow0 ow1 (neg A) && posBox os0 os1 ow0 ow1 (neg B))

theorem samesign_sound {os0 os1 ow0 ow1 : Bool} {A B : P2} (h : samesign os0 os1 ow0 ow1 A B = true) {s w : ℝ}
    (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0) (e1 : os1 = true → s ≠ 1)
    (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : 0 < ev A s w * ev B s w := by
  simp only [samesign, Bool.or_eq_true, Bool.and_eq_true] at h
  rcases h with ⟨ha, hb⟩ | ⟨ha, hb⟩
  · exact mul_pos (posBox_sound ha hs0 hs1 hw0 hw1 e0 e1 f0 f1) (posBox_sound hb hs0 hs1 hw0 hw1 e0 e1 f0 f1)
  · have h1 := posBox_sound ha hs0 hs1 hw0 hw1 e0 e1 f0 f1
    have h2 := posBox_sound hb hs0 hs1 hw0 hw1 e0 e1 f0 f1
    rw [ev_neg] at h1 h2
    nlinarith

end SandpileL8.Checker

namespace SandpileL8.Checker

open P2

/-- Cross polynomial of three points `(X/W, Y/W)` (homogeneous form, as `ystrict_proof.py`'s `crossdiff`). -/
def crossP (Xa Ya Wa Xb Yb Wb Xx Yx Wx : P2) : P2 :=
  sub (mul (sub (mul Xb Wa) (mul Xa Wb)) (sub (mul Yx Wa) (mul Ya Wx)))
      (mul (sub (mul Yb Wa) (mul Ya Wb)) (sub (mul Xx Wa) (mul Xa Wx)))

/-- Band step for a cross polynomial (`q`-degree ≤ 2): `k1 · Qd^2 C(s, Qn/Qd) = k2 · L` with `k1 k2 > 0` and `L > 0`
gives `C(s, Qn/Qd) > 0`. -/
theorem band_cross_pos {C Qn Qd L : P2} {k1 k2 : Int} {s w : ℝ}
    (hid : isZeroP (sub (mul (const (QS.ofInt k1)) (subst2 Qn Qd 2 C)) (mul (const (QS.ofInt k2)) L)) = true)
    (hk : 0 < k1 * k2) (hC : rowsLe 2 C = true) (hQd : ev Qd s w ≠ 0) (hL : 0 < ev L s w) :
    0 < ev C s (ev Qn s w / ev Qd s w) := by
  have h0 := isZeroP_sound _ hid s w
  rw [ev_sub, ev_mul, ev_mul, ev_const, ev_const, QS.val_ofInt, QS.val_ofInt,
    ev_subst2 Qn Qd 2 s w hQd C (rowsLe_sound hC)] at h0
  have hk' : (0 : ℝ) < k1 * k2 := by exact_mod_cast hk
  have hq : 0 < ev Qd s w ^ 2 := by positivity
  have hk1 : (k1 : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at hk'; exact lt_irrefl _ hk'
  have e : (k1 : ℝ) ^ 2 * ev Qd s w ^ 2 * ev C s (ev Qn s w / ev Qd s w) = k1 * k2 * ev L s w := by
    linear_combination (k1 : ℝ) * h0
  have h2 : 0 < (k1 : ℝ) ^ 2 * ev Qd s w ^ 2 := by positivity
  have h3 : 0 < (k1 : ℝ) * k2 * ev L s w := mul_pos hk' hL
  rw [← e] at h3
  exact pos_of_mul_pos_right h3 h2.le

end SandpileL8.Checker

namespace SandpileL8.Checker

open P2

/-! ## Fast substitution of a `w`-degree-2 polynomial with precomputed powers -/

/-- Column `j` of `C` (the coefficient of `w^j`), as a polynomial in `s` only. -/
def colP (j : Nat) (C : P2) : P2 := C.map (fun r => [r.getD j QS.zero])

/-- `C(s, Qn/Qd) · Qd^2` from `A = Qd^2`, `B = Qn Qd`, `D = Qn^2`. -/
def subst2q (A B D C : P2) : P2 := add (add (mul (colP 0 C) A) (mul (colP 1 C) B)) (mul (colP 2 C) D)

theorem evW_getD : ∀ (r : List QS) (w : ℝ), r.length ≤ 3 →
    evW r w = (r.getD 0 QS.zero).val + (r.getD 1 QS.zero).val * w + (r.getD 2 QS.zero).val * w ^ 2
  | [], w, _ => by simp [evW]
  | [a], w, _ => by simp [evW]
  | [a, b], w, _ => by simp [evW]; ring
  | [a, b, c], w, _ => by simp [evW]; ring
  | _ :: _ :: _ :: _ :: _, _, h => by simp at h

theorem ev_colP (j : Nat) : ∀ (C : P2) (s w : ℝ), ev (colP j C) s w = ev (C.map (fun r => [r.getD j QS.zero])) s w
  | _, _, _ => rfl

theorem ev_cols : ∀ (C : P2) (s w : ℝ), (∀ r ∈ C, r.length ≤ 3) →
    ev C s w = ev (colP 0 C) s w + ev (colP 1 C) s w * w + ev (colP 2 C) s w * w ^ 2
  | [], s, w, _ => by simp [colP, ev]
  | r :: rs, s, w, h => by
    simp only [colP, List.map_cons, ev] at *
    rw [ev_cols rs s w (fun r' hr' => h r' (List.mem_cons_of_mem _ hr')), evW_getD r w (h r (List.mem_cons_self ..))]
    simp only [colP, evW, mul_zero, add_zero]
    ring

theorem ev_colP_indep (j : Nat) : ∀ (C : P2) (s u v : ℝ), ev (colP j C) s u = ev (colP j C) s v
  | [], s, u, v => by simp [colP, ev]
  | r :: rs, s, u, v => by
    have ih := ev_colP_indep j rs s u v
    simp only [colP, List.map_cons, ev, evW, mul_zero, add_zero] at ih ⊢
    rw [ih]

theorem ev_subst2q {A B D C Qn Qd : P2} {s w : ℝ} (hA : ev A s w = ev Qd s w ^ 2)
    (hB : ev B s w = ev Qn s w * ev Qd s w) (hD : ev D s w = ev Qn s w ^ 2) (hQd : ev Qd s w ≠ 0)
    (hC : ∀ r ∈ C, r.length ≤ 3) :
    ev (subst2q A B D C) s w = ev Qd s w ^ 2 * ev C s (ev Qn s w / ev Qd s w) := by
  rw [ev_cols C s _ hC]
  have c0 := fun u v => ev_colP_indep 0 C s u v
  have c1 := fun u v => ev_colP_indep 1 C s u v
  have c2 := fun u v => ev_colP_indep 2 C s u v
  simp only [subst2q, ev_add, ev_mul, hA, hB, hD]
  rw [c0 w (ev Qn s w / ev Qd s w), c1 w (ev Qn s w / ev Qd s w), c2 w (ev Qn s w / ev Qd s w)]
  field_simp
  ring

/-- The precomputed powers of a piece are correct. -/
def powsOK (Qn Qd A B D : P2) : Bool :=
  isZeroP (sub A (mul Qd Qd)) && isZeroP (sub B (mul Qn Qd)) && isZeroP (sub D (mul Qn Qn))

theorem powsOK_sound {Qn Qd A B D : P2} (h : powsOK Qn Qd A B D = true) (s w : ℝ) :
    ev A s w = ev Qd s w ^ 2 ∧ ev B s w = ev Qn s w * ev Qd s w ∧ ev D s w = ev Qn s w ^ 2 := by
  simp only [powsOK, Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, h3⟩ := h
  have e1 := isZeroP_sound _ h1 s w; have e2 := isZeroP_sound _ h2 s w; have e3 := isZeroP_sound _ h3 s w
  rw [ev_sub, ev_mul] at e1 e2 e3
  exact ⟨by linarith, by linarith, by nlinarith⟩

end SandpileL8.Checker
