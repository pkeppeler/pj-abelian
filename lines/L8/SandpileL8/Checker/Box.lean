import SandpileL8.Checker.Biv

/-!
# Reflective checker, part 4: dyadic sub-boxes and certificate trees

A cell is `[a/2^k, (a+1)/2^k] × [b/2^l, (b+1)/2^l]`. `cellPoly` is the integer polynomial
`2^(k ds + l dw) P((a+u)/2^k, (b+v)/2^l)` in `(u, v) ∈ [0,1]^2` (Horner-type Taylor shift, `cellPoly_correct`).
A certificate is a binary tree of `s`- and `w`-bisections; at each leaf the cell criterion `checkPos` runs with an edge
required unless it lies on one of the global open edges (`os0`: `s = 0`, `os1`: `s = 1`, `ow0`: `w = 0`, `ow1`: `w = 1`).
`checkBox_sound`: `P > 0` on `[0,1]^2` minus the open edges. `checkBoxNN_sound`: `P ≥ 0` on `[0,1]^2`.
-/

namespace SandpileL8.Checker

open QT

/-! ## Computation -/

def mulLin (b : Int) (H : List QT) : List QT := addL (H.map (QT.smul b)) (QT.zero :: H)

def shiftL (b : Int) (l : Nat) : Nat → List QT → List QT
  | _, [] => []
  | n, c :: rest => addL [QT.smul (2 ^ (l * n)) c] (mulLin b (shiftL b l (n - 1) rest))

def addLL : List (List QT) → List (List QT) → List (List QT)
  | x :: xs, y :: ys => addL x y :: addLL xs ys
  | xs, [] => xs
  | [], ys => ys

def mulLinS (a : Int) (H : List (List QT)) : List (List QT) :=
  addLL (H.map (fun r => r.map (QT.smul a))) ([] :: H)

def shiftS (a : Int) (k : Nat) : Nat → List (List QT) → List (List QT)
  | _, [] => []
  | n, r :: rs => addLL [r.map (QT.smul (2 ^ (k * n)))] (mulLinS a (shiftS a k (n - 1) rs))

def cellW (dw : Nat) (b : Int) (l : Nat) (P : List (List QT)) : List (List QT) :=
  if b == 0 && l == 0 then P else P.map (shiftL b l dw)

def cellPoly (ds dw : Nat) (a : Int) (k : Nat) (b : Int) (l : Nat) (P : List (List QT)) : List (List QT) :=
  if a == 0 && k == 0 then cellW dw b l P else shiftS a k ds (cellW dw b l P)

inductive Cert where
  | leaf : Cert
  | ss : Cert → Cert → Cert
  | sw : Cert → Cert → Cert

def checkTree (ds dw : Nat) (P : List (List QT)) (os0 os1 ow0 ow1 : Bool) :
    Nat → Nat → Nat → Nat → Cert → Bool
  | a, k, b, l, .leaf => checkPos ds dw (cellPoly ds dw a k b l P)
      (!(os0 && a == 0)) (!(os1 && a + 1 == 2 ^ k)) (!(ow0 && b == 0)) (!(ow1 && b + 1 == 2 ^ l))
  | a, k, b, l, .ss L R => checkTree ds dw P os0 os1 ow0 ow1 (2 * a) (k + 1) b l L &&
      checkTree ds dw P os0 os1 ow0 ow1 (2 * a + 1) (k + 1) b l R
  | a, k, b, l, .sw L R => checkTree ds dw P os0 os1 ow0 ow1 a k (2 * b) (l + 1) L &&
      checkTree ds dw P os0 os1 ow0 ow1 a k (2 * b + 1) (l + 1) R

def checkBox (ds dw : Nat) (P : List (List QT)) (os0 os1 ow0 ow1 : Bool) (c : Cert) : Bool :=
  shapeOK ds dw P && checkTree ds dw P os0 os1 ow0 ow1 0 0 0 0 c

def checkTreeNN (ds dw : Nat) (P : List (List QT)) : Nat → Nat → Nat → Nat → Cert → Bool
  | a, k, b, l, .leaf => checkNN ds dw (cellPoly ds dw a k b l P)
  | a, k, b, l, .ss L R => checkTreeNN ds dw P (2 * a) (k + 1) b l L && checkTreeNN ds dw P (2 * a + 1) (k + 1) b l R
  | a, k, b, l, .sw L R => checkTreeNN ds dw P a k (2 * b) (l + 1) L && checkTreeNN ds dw P a k (2 * b + 1) (l + 1) R

def checkBoxNN (ds dw : Nat) (P : List (List QT)) (c : Cert) : Bool :=
  shapeOK ds dw P && checkTreeNN ds dw P 0 0 0 0 c

/-! ## Correctness of the shifts -/

theorem addL_nil (xs : List QT) : addL xs [] = xs := by cases xs <;> rfl

theorem peval_addL : ∀ (p q : List QT) (v : ℝ), peval (addL p q) v = peval p v + peval q v
  | x :: xs, y :: ys, v => by simp only [addL, peval, val_add]; rw [peval_addL xs ys v]; ring
  | x :: xs, [], v => by simp [addL, peval]
  | [], ys, v => by cases ys <;> simp [addL, peval]

theorem peval_smul (k : Int) : ∀ (p : List QT) (v : ℝ), peval (p.map (QT.smul k)) v = k * peval p v
  | [], v => by simp [peval]
  | x :: xs, v => by simp only [List.map_cons, peval, val_smul]; rw [peval_smul k xs v]; ring

theorem peval_mulLin (b : Int) (H : List QT) (v : ℝ) : peval (mulLin b H) v = (b + v) * peval H v := by
  simp only [mulLin, peval_addL, peval_smul, peval, val_zero]; ring

theorem shiftL_correct (b : Int) (l : Nat) (v : ℝ) : ∀ (n : ℕ) (c : List QT), c.length ≤ n + 1 →
    peval (shiftL b l n c) v = (2 : ℝ) ^ (l * n) * peval c ((b + v) / 2 ^ l)
  | n, [], _ => by simp [shiftL, peval]
  | 0, [c], _ => by simp [shiftL, addL, peval, mulLin, peval_addL]
  | 0, _ :: _ :: _, h => by simp at h
  | n + 1, c :: rest, h => by
    have hr : rest.length ≤ n + 1 := by simpa using h
    simp only [shiftL, Nat.add_sub_cancel, peval_addL, peval_mulLin, peval, val_smul]
    rw [shiftL_correct b l v n rest hr]
    have h2 : (2 : ℝ) ^ l ≠ 0 := by positivity
    have e : (2 : ℝ) ^ (l * (n + 1)) = 2 ^ (l * n) * 2 ^ l := by rw [Nat.mul_succ, pow_add]
    rw [e]; field_simp; ring

theorem eval2_addLL : ∀ (P Q : List (List QT)) (s w : ℝ), eval2 (addLL P Q) s w = eval2 P s w + eval2 Q s w
  | x :: xs, y :: ys, s, w => by simp only [addLL, eval2, peval_addL]; rw [eval2_addLL xs ys s w]; ring
  | x :: xs, [], s, w => by simp [addLL, eval2]
  | [], ys, s, w => by cases ys <;> simp [addLL, eval2]

theorem eval2_smul (a : Int) : ∀ (P : List (List QT)) (s w : ℝ),
    eval2 (P.map (fun r => r.map (QT.smul a))) s w = a * eval2 P s w
  | [], s, w => by simp [eval2]
  | r :: rs, s, w => by simp only [List.map_cons, eval2, peval_smul]; rw [eval2_smul a rs s w]; ring

theorem eval2_mulLinS (a : Int) (H : List (List QT)) (s w : ℝ) :
    eval2 (mulLinS a H) s w = (a + s) * eval2 H s w := by
  simp only [mulLinS, eval2_addLL, eval2_smul, eval2, peval]; ring

theorem shiftS_correct (a : Int) (k : Nat) (s w : ℝ) : ∀ (n : ℕ) (P : List (List QT)), P.length ≤ n + 1 →
    eval2 (shiftS a k n P) s w = (2 : ℝ) ^ (k * n) * eval2 P ((a + s) / 2 ^ k) w
  | n, [], _ => by simp [shiftS, eval2]
  | 0, [r], _ => by simp [shiftS, addLL, eval2, mulLinS, eval2_addLL, peval_smul, addL_nil]
  | 0, _ :: _ :: _, h => by simp at h
  | n + 1, r :: rs, h => by
    have hr : rs.length ≤ n + 1 := by simpa using h
    simp only [shiftS, Nat.add_sub_cancel, eval2_addLL, eval2_mulLinS, eval2, peval_smul]
    rw [shiftS_correct a k s w n rs hr]
    have h2 : (2 : ℝ) ^ k ≠ 0 := by positivity
    have e : (2 : ℝ) ^ (k * (n + 1)) = 2 ^ (k * n) * 2 ^ k := by rw [Nat.mul_succ, pow_add]
    rw [e]; field_simp; ring

theorem eval2_map_shiftL (b : Int) (l dw : Nat) (s v : ℝ) : ∀ (P : List (List QT)), (∀ r ∈ P, r.length ≤ dw + 1) →
    eval2 (P.map (shiftL b l dw)) s v = (2 : ℝ) ^ (l * dw) * eval2 P s ((b + v) / 2 ^ l)
  | [], _ => by simp [eval2]
  | r :: rs, h => by
    simp only [List.map_cons, eval2]
    rw [shiftL_correct b l v dw r (h r (List.mem_cons_self ..)),
      eval2_map_shiftL b l dw s v rs (fun r' hr' => h r' (List.mem_cons_of_mem _ hr'))]
    ring

theorem eval2_cellW (dw : Nat) (b : Int) (l : Nat) (P : List (List QT)) (hw : ∀ r ∈ P, r.length ≤ dw + 1)
    (s v : ℝ) : eval2 (cellW dw b l P) s v = (2 : ℝ) ^ (l * dw) * eval2 P s ((b + v) / 2 ^ l) := by
  unfold cellW
  split_ifs with h
  · simp only [Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨rfl, rfl⟩ := h
    simp
  · exact eval2_map_shiftL b l dw s v P hw

theorem cellW_length (dw : Nat) (b : Int) (l : Nat) (P : List (List QT)) : (cellW dw b l P).length = P.length := by
  unfold cellW; split_ifs <;> simp

theorem cellPoly_correct (ds dw : Nat) (a : Int) (k : Nat) (b : Int) (l : Nat) (P : List (List QT))
    (hs : P.length ≤ ds + 1) (hw : ∀ r ∈ P, r.length ≤ dw + 1) (u v : ℝ) :
    eval2 (cellPoly ds dw a k b l P) u v
      = (2 : ℝ) ^ (k * ds) * (2 : ℝ) ^ (l * dw) * eval2 P ((a + u) / 2 ^ k) ((b + v) / 2 ^ l) := by
  unfold cellPoly
  split_ifs with h
  · simp only [Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨rfl, rfl⟩ := h
    rw [eval2_cellW dw b l P hw]; simp
  · rw [shiftS_correct a k u v ds _ (by rw [cellW_length]; exact hs), eval2_cellW dw b l P hw]
    ring

/-! ## Soundness of the trees -/

theorem bool_edge (x y : Bool) : (!(x && y)) = true ∨ (x = true ∧ y = true) := by
  cases x <;> cases y <;> simp

theorem checkTree_sound (ds dw : Nat) (P : List (List QT)) (hs : P.length ≤ ds + 1)
    (hw : ∀ r ∈ P, r.length ≤ dw + 1) (os0 os1 ow0 ow1 : Bool) :
    ∀ (c : Cert) (a k b l : Nat), checkTree ds dw P os0 os1 ow0 ow1 a k b l c = true →
    ∀ s w : ℝ, (a : ℝ) / 2 ^ k ≤ s → s ≤ (a + 1) / 2 ^ k → (b : ℝ) / 2 ^ l ≤ w → w ≤ (b + 1) / 2 ^ l →
    (os0 = true → s ≠ 0) → (os1 = true → s ≠ 1) → (ow0 = true → w ≠ 0) → (ow1 = true → w ≠ 1) →
    0 < eval2 P s w
  | .leaf, a, k, b, l, h, s, w, h1, h2, h3, h4, e0, e1, f0, f1 => by
    have hk : (0 : ℝ) < 2 ^ k := by positivity
    have hl : (0 : ℝ) < 2 ^ l := by positivity
    rw [div_le_iff₀ hk] at h1
    rw [le_div_iff₀ hk] at h2
    rw [div_le_iff₀ hl] at h3
    rw [le_div_iff₀ hl] at h4
    have hsu : s = (((a : Int) : ℝ) + (s * 2 ^ k - a)) / 2 ^ k := by push_cast; field_simp
    have hwv : w = (((b : Int) : ℝ) + (w * 2 ^ l - b)) / 2 ^ l := by push_cast; field_simp
    have key := checkPos_sound ds dw _ _ _ _ _ h (s := s * 2 ^ k - a) (w := w * 2 ^ l - b)
      (by linarith) (by linarith) (by linarith) (by linarith)
      (fun e => by
        rcases bool_edge os0 (a == 0) with hb | ⟨ho, ha⟩
        · exact hb
        · exfalso; apply e0 ho; have : (a : ℝ) = 0 := by simpa using ha
          nlinarith)
      (fun e => by
        rcases bool_edge os1 (a + 1 == 2 ^ k) with hb | ⟨ho, ha⟩
        · exact hb
        · exfalso; apply e1 ho
          have : (a : ℝ) + 1 = 2 ^ k := by
            have := beq_iff_eq.1 ha; exact_mod_cast this
          have : s * 2 ^ k = 2 ^ k := by linarith
          exact (mul_eq_right₀ hk.ne').1 this)
      (fun e => by
        rcases bool_edge ow0 (b == 0) with hb | ⟨ho, ha⟩
        · exact hb
        · exfalso; apply f0 ho; have : (b : ℝ) = 0 := by simpa using ha
          nlinarith)
      (fun e => by
        rcases bool_edge ow1 (b + 1 == 2 ^ l) with hb | ⟨ho, ha⟩
        · exact hb
        · exfalso; apply f1 ho
          have : (b : ℝ) + 1 = 2 ^ l := by
            have := beq_iff_eq.1 ha; exact_mod_cast this
          have : w * 2 ^ l = 2 ^ l := by linarith
          exact (mul_eq_right₀ hl.ne').1 this)
    rw [cellPoly_correct ds dw a k b l P hs hw, ← hsu, ← hwv] at key
    have : (0 : ℝ) < 2 ^ (k * ds) * 2 ^ (l * dw) := by positivity
    exact pos_of_mul_pos_right key this.le
  | .ss L R, a, k, b, l, h, s, w, h1, h2, h3, h4, e0, e1, f0, f1 => by
    simp only [checkTree, Bool.and_eq_true] at h
    have hk : (0 : ℝ) < 2 ^ k := by positivity
    by_cases hm : s ≤ ((2 * a + 1 : ℕ) : ℝ) / 2 ^ (k + 1)
    · apply checkTree_sound ds dw P hs hw os0 os1 ow0 ow1 L (2 * a) (k + 1) b l h.1 s w _ _ h3 h4 e0 e1 f0 f1
      · rw [pow_succ]; push_cast; rw [div_le_iff₀ (by positivity)]; rw [div_le_iff₀ hk] at h1; linarith
      · push_cast at hm ⊢; linarith
    · push_neg at hm
      apply checkTree_sound ds dw P hs hw os0 os1 ow0 ow1 R (2 * a + 1) (k + 1) b l h.2 s w _ _ h3 h4 e0 e1 f0 f1
      · exact hm.le
      · rw [pow_succ]; push_cast; rw [le_div_iff₀ (by positivity)]; rw [le_div_iff₀ hk] at h2; linarith
  | .sw L R, a, k, b, l, h, s, w, h1, h2, h3, h4, e0, e1, f0, f1 => by
    simp only [checkTree, Bool.and_eq_true] at h
    have hl : (0 : ℝ) < 2 ^ l := by positivity
    by_cases hm : w ≤ ((2 * b + 1 : ℕ) : ℝ) / 2 ^ (l + 1)
    · apply checkTree_sound ds dw P hs hw os0 os1 ow0 ow1 L a k (2 * b) (l + 1) h.1 s w h1 h2 _ _ e0 e1 f0 f1
      · rw [pow_succ]; push_cast; rw [div_le_iff₀ (by positivity)]; rw [div_le_iff₀ hl] at h3; linarith
      · push_cast at hm ⊢; linarith
    · push_neg at hm
      apply checkTree_sound ds dw P hs hw os0 os1 ow0 ow1 R a k (2 * b + 1) (l + 1) h.2 s w h1 h2 _ _ e0 e1 f0 f1
      · exact hm.le
      · rw [pow_succ]; push_cast; rw [le_div_iff₀ (by positivity)]; rw [le_div_iff₀ hl] at h4; linarith

theorem checkTreeNN_sound (ds dw : Nat) (P : List (List QT)) (hs : P.length ≤ ds + 1)
    (hw : ∀ r ∈ P, r.length ≤ dw + 1) :
    ∀ (c : Cert) (a k b l : Nat), checkTreeNN ds dw P a k b l c = true →
    ∀ s w : ℝ, (a : ℝ) / 2 ^ k ≤ s → s ≤ (a + 1) / 2 ^ k → (b : ℝ) / 2 ^ l ≤ w → w ≤ (b + 1) / 2 ^ l →
    0 ≤ eval2 P s w
  | .leaf, a, k, b, l, h, s, w, h1, h2, h3, h4 => by
    have hk : (0 : ℝ) < 2 ^ k := by positivity
    have hl : (0 : ℝ) < 2 ^ l := by positivity
    rw [div_le_iff₀ hk] at h1
    rw [le_div_iff₀ hk] at h2
    rw [div_le_iff₀ hl] at h3
    rw [le_div_iff₀ hl] at h4
    have hsu : s = (((a : Int) : ℝ) + (s * 2 ^ k - a)) / 2 ^ k := by push_cast; field_simp
    have hwv : w = (((b : Int) : ℝ) + (w * 2 ^ l - b)) / 2 ^ l := by push_cast; field_simp
    have key := checkNN_sound ds dw _ h (s := s * 2 ^ k - a) (w := w * 2 ^ l - b)
      (by linarith) (by linarith) (by linarith) (by linarith)
    rw [cellPoly_correct ds dw a k b l P hs hw, ← hsu, ← hwv] at key
    have : (0 : ℝ) < 2 ^ (k * ds) * 2 ^ (l * dw) := by positivity
    exact nonneg_of_mul_nonneg_right (by linarith [key]) this |> fun h => by
      rcases (mul_nonneg_iff.1 key) with ⟨_, h'⟩ | ⟨h1', _⟩
      · exact h'
      · exact absurd h1' (not_le.2 this)
  | .ss L R, a, k, b, l, h, s, w, h1, h2, h3, h4 => by
    simp only [checkTreeNN, Bool.and_eq_true] at h
    have hk : (0 : ℝ) < 2 ^ k := by positivity
    by_cases hm : s ≤ ((2 * a + 1 : ℕ) : ℝ) / 2 ^ (k + 1)
    · apply checkTreeNN_sound ds dw P hs hw L (2 * a) (k + 1) b l h.1 s w _ _ h3 h4
      · rw [pow_succ]; push_cast; rw [div_le_iff₀ (by positivity)]; rw [div_le_iff₀ hk] at h1; linarith
      · push_cast at hm ⊢; linarith
    · push_neg at hm
      apply checkTreeNN_sound ds dw P hs hw R (2 * a + 1) (k + 1) b l h.2 s w _ _ h3 h4
      · exact hm.le
      · rw [pow_succ]; push_cast; rw [le_div_iff₀ (by positivity)]; rw [le_div_iff₀ hk] at h2; linarith
  | .sw L R, a, k, b, l, h, s, w, h1, h2, h3, h4 => by
    simp only [checkTreeNN, Bool.and_eq_true] at h
    have hl : (0 : ℝ) < 2 ^ l := by positivity
    by_cases hm : w ≤ ((2 * b + 1 : ℕ) : ℝ) / 2 ^ (l + 1)
    · apply checkTreeNN_sound ds dw P hs hw L a k (2 * b) (l + 1) h.1 s w h1 h2 _ _
      · rw [pow_succ]; push_cast; rw [div_le_iff₀ (by positivity)]; rw [div_le_iff₀ hl] at h3; linarith
      · push_cast at hm ⊢; linarith
    · push_neg at hm
      apply checkTreeNN_sound ds dw P hs hw R a k (2 * b + 1) (l + 1) h.2 s w h1 h2 _ _
      · exact hm.le
      · rw [pow_succ]; push_cast; rw [le_div_iff₀ (by positivity)]; rw [le_div_iff₀ hl] at h4; linarith

/-- **Soundness of the strict box check.** `P > 0` on `[0,1]^2` minus the global open edges. -/
theorem checkBox_sound {ds dw : Nat} {P : List (List QT)} {os0 os1 ow0 ow1 : Bool} {c : Cert}
    (h : checkBox ds dw P os0 os1 ow0 ow1 c = true) {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w)
    (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0) (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0)
    (f1 : ow1 = true → w ≠ 1) : 0 < eval2 P s w := by
  simp only [checkBox, shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨hl, hr⟩, hc⟩ := h
  exact checkTree_sound ds dw P hl hr os0 os1 ow0 ow1 c 0 0 0 0 hc s w (by simpa using hs0) (by simpa using hs1)
    (by simpa using hw0) (by simpa using hw1) e0 e1 f0 f1

/-- **Soundness of the nonnegative box check.** -/
theorem checkBoxNN_sound {ds dw : Nat} {P : List (List QT)} {c : Cert} (h : checkBoxNN ds dw P c = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) : 0 ≤ eval2 P s w := by
  simp only [checkBoxNN, shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨hl, hr⟩, hc⟩ := h
  exact checkTreeNN_sound ds dw P hl hr c 0 0 0 0 hc s w (by simpa using hs0) (by simpa using hs1)
    (by simpa using hw0) (by simpa using hw1)

end SandpileL8.Checker
