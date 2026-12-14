import SandpileL8.YTest

/-!
# L8 (b): linear-functional sign tests at `r = 1`, one-dimensional in `q`

For the cross-interval step (different unit intervals, `yside_hex_proof.py` Part 4) every certificate is the sign of
`ℓ(a) - ℓ(c)` for two roles `a, c` (container or hexagon vertices) at `r = 1` (`s = 1/2`), with `ℓ` one of the two
functionals `y` and `x + y` (the boundary lines of the cone `C`), for `q` in a range `(0, Q]`.

The test polynomial is the role forms' numerator `ℓ_a W_c - ℓ_c W_a` (times the weight signs), collapsed at `s = 1/2`
(`half`: `2 · half P (w) = 2^len · P(1/2, w)`) and substituted `q = (c/d) w` (`lin`), then checked by the Bernstein
checker on a dyadic `w`-box (`checkTree` strict with `w = 0` open, or `checkTreeNN`). `LP_sound`, `LN_sound` give the
statement for the actual Lean objects `ptObj`.
-/

namespace SandpileL8.YCross

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YPoints SandpileL8.YTest P2

/-- Collapse `s = 1/2` (integer form). -/
def half : P2 → List QS
  | [] => []
  | r :: rs => addW (scaleW (QS.ofInt (2 ^ rs.length)) r) (half rs)

theorem half_ev : ∀ (P : P2) (w : ℝ), 2 * evW (half P) w = 2 ^ P.length * ev P (1 / 2) w
  | [], w => by simp [half, evW, ev]
  | r :: rs, w => by
    have ih := half_ev rs w
    simp only [half, evW_addW, evW_scaleW, QS.val_ofInt, ev, List.length_cons]
    push_cast
    rw [pow_succ]
    linear_combination ih

/-- Substitute `q = (c/d) w` (integer form). -/
def lin (c d : Int) : List QS → List QS
  | [] => []
  | x :: xs => QS.mul (QS.ofInt (d ^ xs.length)) x :: scaleW (QS.ofInt c) (lin c d xs)

theorem lin_ev (c d : Int) (hd : (d : ℝ) ≠ 0) : ∀ (p : List QS) (w : ℝ),
    (d : ℝ) * evW (lin c d p) w = (d : ℝ) ^ p.length * evW p (c * w / d)
  | [], w => by simp [lin, evW]
  | x :: xs, w => by
    have ih := lin_ev c d hd xs w
    simp only [lin, evW, evW_scaleW, QS.val_mul, QS.val_ofInt, List.length_cons]
    push_cast
    generalize evW xs (↑c * w / ↑d) = E at ih ⊢
    generalize evW (lin c d xs) w = F at ih ⊢
    rw [pow_succ]
    field_simp
    linear_combination (↑c * w * ↑d) * ih

/-- The two functionals: `y` (`k = false`) and `x + y` (`k = true`). -/
def lfun (k : Bool) (p : Pt) : ℝ := if k then p.1 + p.2 else p.2

def lform (k : Bool) (a : PR) : P2 := if k then add (hX a) (hY a) else hY a

def lnum (k : Bool) (a c : PR) : P2 := sub (mul (lform k a) (hW c)) (mul (lform k c) (hW a))

def ltest (sg : Int) (k : Bool) (a c : PR) : P2 := mul (const (QS.ofInt (sg * (wsg a * wsg c)))) (lnum k a c)

def lpoly (c d sg : Int) (k : Bool) (a c' : PR) : P2 := [lin c d (half (ltest sg k a c'))]

/-- The tested quantity: `ℓ(a) - ℓ(c)` at `r = 1`, `dX = 1 - q`, `dY = q`. -/
noncomputable def lval (k : Bool) (a c : PR) (q : ℝ) : ℝ := lfun k (ptObj a (1 / 2) q) - lfun k (ptObj c (1 / 2) q)

theorem lfun_frac (k : Bool) (a : PR) (s q : ℝ) (_hw : ev (hW a) s q ≠ 0) :
    lfun k (ev (hX a) s q / ev (hW a) s q, ev (hY a) s q / ev (hW a) s q) = ev (lform k a) s q / ev (hW a) s q := by
  cases k <;> simp [lfun, lform, ev_add, add_div]

theorem lval_core {k : Bool} {a c : PR} (sg : Int) (ha : roleOK a = true) (hc : roleOK c = true)
    (wa : wOK a = true) (wc : wOK c = true) {q : ℝ} (hq0 : 0 < q) (hq1 : q < 1) :
    ∃ M : ℝ, 0 < M ∧ (sg : ℝ) * lval k a c q = ev (ltest sg k a c) (1 / 2) q / M := by
  have hs0 : (0:ℝ) < 1 / 2 := by norm_num
  have hs1 : (1:ℝ) / 2 < 1 := by norm_num
  obtain ⟨pa, na⟩ := pt_eq ha hs0 hs1 hq0 hq1
  obtain ⟨pc, nc⟩ := pt_eq hc hs0 hs1 hq0 hq1
  obtain ⟨sa, ea⟩ := wsg_pos wa hs0 hs1 hq0 hq1
  obtain ⟨sc, ec⟩ := wsg_pos wc hs0 hs1 hq0 hq1
  refine ⟨((wsg a : ℝ) * ev (hW a) (1 / 2) q) * ((wsg c : ℝ) * ev (hW c) (1 / 2) q), by positivity, ?_⟩
  unfold lval
  rw [pa, pc, lfun_frac k a _ _ na, lfun_frac k c _ _ nc]
  simp only [ltest, lnum, ev_mul, ev_sub, ev_const, QS.val_ofInt]
  push_cast
  have h1 : (wsg a : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at ea; norm_num at ea
  have h3 : (wsg c : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at ec; norm_num at ec
  field_simp
  ring

/-- A strict test on the `w`-box `[kb/2^kl, (kb+1)/2^kl]`, `w = 0` open. -/
def LP (c d sg : Int) (k : Bool) (a c' : PR) (kb kl : Nat) (t : Cert) : Bool :=
  let P := lpoly c d sg k a c'
  shapeOK (degS P) (degW P) (toQT P) && checkTree (degS P) (degW P) (toQT P) false false true false 0 0 kb kl t

/-- A nonnegative test on the `w`-box. -/
def LN (c d sg : Int) (k : Bool) (a c' : PR) (kb kl : Nat) (t : Cert) : Bool :=
  let P := lpoly c d sg k a c'
  shapeOK (degS P) (degW P) (toQT P) && checkTreeNN (degS P) (degW P) (toQT P) 0 0 kb kl t

theorem ev_single (r : List QS) (s w : ℝ) : ev [r] s w = evW r w := by simp [ev]

/-- The sign of `ev (ltest) (1/2) q` is that of the checked polynomial at `w = q d / c`. -/
theorem ltest_scale {c d : Int} (hc : 0 < c) (hd : 0 < d) (sg : Int) (k : Bool) (a c' : PR) (q : ℝ) :
    ∃ N : ℝ, 0 < N ∧ ev (ltest sg k a c') (1 / 2) q = N * ev (lpoly c d sg k a c') 0 (q * d / c) := by
  have hc' : (0:ℝ) < c := by exact_mod_cast hc
  have hd' : (0:ℝ) < d := by exact_mod_cast hd
  have e1 := half_ev (ltest sg k a c') q
  have e2 := lin_ev c d hd'.ne' (half (ltest sg k a c')) (q * d / c)
  have hq : (c : ℝ) * (q * d / c) / d = q := by field_simp
  rw [hq] at e2
  refine ⟨2 * (d : ℝ) / ((d : ℝ) ^ (half (ltest sg k a c')).length * 2 ^ (ltest sg k a c').length), by positivity, ?_⟩
  simp only [lpoly, ev_single]
  have hp : (0:ℝ) < 2 ^ (ltest sg k a c').length := by positivity
  have hdp : (0:ℝ) < (d : ℝ) ^ (half (ltest sg k a c')).length := by positivity
  field_simp
  linear_combination (-((d : ℝ) ^ (half (ltest sg k a c')).length)) * e1 - 2 * e2

theorem q_lt_one {c d : Int} (hc : 0 < c) (hcd : c < d) {q : ℝ} (b3 : q * d / c ≤ 1) : q < 1 := by
  have hc' : (0:ℝ) < c := by exact_mod_cast hc
  have hcd' : (c:ℝ) < d := by exact_mod_cast hcd
  rw [div_le_one hc'] at b3
  nlinarith

theorem LP_sound {c d sg : Int} {k : Bool} {a c' : PR} {kb kl : Nat} {t : Cert} (h : LP c d sg k a c' kb kl t = true)
    (ha : roleOK a = true) (hc : roleOK c' = true) (wa : wOK a = true) (wc : wOK c' = true)
    (h0 : 0 < c) (hcd : c < d) {q : ℝ} (hq0 : 0 < q) (b1 : (kb : ℝ) / 2 ^ kl ≤ q * d / c)
    (b2 : q * d / c ≤ (kb + 1) / 2 ^ kl) (b3 : q * d / c ≤ 1) : 0 < (sg : ℝ) * lval k a c' q := by
  have hd : 0 < d := by omega
  obtain ⟨M, hM, e⟩ := lval_core (k := k) sg ha hc wa wc hq0 (q_lt_one h0 hcd b3)
  obtain ⟨N, hN, e'⟩ := ltest_scale h0 hd sg k a c' q
  rw [e, e']
  have hc0 : (0:ℝ) < c := by exact_mod_cast h0
  have hd0 : (0:ℝ) < d := by exact_mod_cast hd
  have hw0 : q * d / c ≠ 0 := by positivity
  simp only [LP, Bool.and_eq_true] at h
  obtain ⟨hsh, htr⟩ := h
  simp only [shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hsh
  have hP := checkTree_sound _ _ _ hsh.1 hsh.2 false false true false t 0 0 kb kl htr 0 (q * d / c)
    (by norm_num) (by norm_num) b1 b2 (by simp) (by simp) (fun _ => hw0) (by simp)
  rw [eval2_toQT] at hP
  exact div_pos (mul_pos hN hP) hM

theorem LN_sound {c d sg : Int} {k : Bool} {a c' : PR} {kb kl : Nat} {t : Cert} (h : LN c d sg k a c' kb kl t = true)
    (ha : roleOK a = true) (hc : roleOK c' = true) (wa : wOK a = true) (wc : wOK c' = true)
    (h0 : 0 < c) (hcd : c < d) {q : ℝ} (hq0 : 0 < q) (b1 : (kb : ℝ) / 2 ^ kl ≤ q * d / c)
    (b2 : q * d / c ≤ (kb + 1) / 2 ^ kl) (b3 : q * d / c ≤ 1) : 0 ≤ (sg : ℝ) * lval k a c' q := by
  have hd : 0 < d := by omega
  obtain ⟨M, hM, e⟩ := lval_core (k := k) sg ha hc wa wc hq0 (q_lt_one h0 hcd b3)
  obtain ⟨N, hN, e'⟩ := ltest_scale h0 hd sg k a c' q
  rw [e, e']
  simp only [LN, Bool.and_eq_true] at h
  obtain ⟨hsh, htr⟩ := h
  simp only [shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hsh
  have hP := checkTreeNN_sound _ _ _ hsh.1 hsh.2 t 0 0 kb kl htr 0 (q * d / c) (by norm_num) (by norm_num) b1 b2
  rw [eval2_toQT] at hP
  exact div_nonneg (mul_nonneg hN.le hP) hM.le

end SandpileL8.YCross
