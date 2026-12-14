import L35Convergence.StepA.Identity

/-!
# L8 Phase B: T4, the exact switch theorem (lines/L9/NOTES.md secs. 1.2-1.4)

* `vH = Ustar - B` (odometer). It lies in the half-strip class `HalfAdm`: `v ≥ 0`, `Lap v ≤ 1` on the
  half-strip `[1,W] × [1,∞)`, with data `g(x) = x(W+1-x)` on row 0 and 0 on the side columns.
* `vinf`: the least element of `HalfAdm` (per-site minimum). `capC`: the last nonzero row of `vinf`.
* Lemma D (`trunc_mem`): truncating at a zero row stays in the class.
* Lemma E: `vinf ≤ vH`, and `vH` is symmetric in `y ↦ H + 1 - y`.
* **T4** (`switch_iff`): for `W ≥ 1`, some row of the `W × H` grid has `Ustar = B` iff `H ≥ 2c + 2`.
  For `H ≥ 2c + 2`, `Ustar = B + vinf(y) + vinf(H+1-y)` (`sum_formula`), and the rows with `Ustar = B`
  are exactly `c+1 .. H-c` (`band_row_iff`).
-/

namespace SandpileL8.Grid

open Classical

variable (W H : ℤ)

/-- Top data `g(x) = x (W + 1 - x) = -B(x)`. -/
def g (x : ℤ) : ℤ := x * (W + 1 - x)

lemma g_eq (x : ℤ) : g W x = -B W x := by unfold g B; ring

lemma g_pos {x : ℤ} (h1 : 1 ≤ x) (h2 : x ≤ W) : 1 ≤ g W x := by
  unfold g; nlinarith

lemma lap_B (x y : ℤ) : lap (fun a _ => B W a) x y = 2 := by simp only [lap, B]; ring

/-- Half-strip class. -/
def HalfAdm (v : ℤ → ℤ → ℤ) : Prop :=
  (∀ x, 1 ≤ x → x ≤ W → v x 0 = g W x) ∧
  (∀ y, 1 ≤ y → v 0 y = 0 ∧ v (W + 1) y = 0) ∧
  (∀ x y, 1 ≤ x → x ≤ W → 1 ≤ y → 0 ≤ v x y) ∧
  (∀ x y, 1 ≤ x → x ≤ W → 1 ≤ y → lap v x y ≤ 1)

/-- Two members of the class: `f ≤ h` on the strip implies `f ≤ h` at every neighbour of a strip site. -/
lemma halfAdm_le_nb {f h : ℤ → ℤ → ℤ}
    (hf : (∀ x, 1 ≤ x → x ≤ W → f x 0 = g W x) ∧ (∀ y, 1 ≤ y → f 0 y = 0 ∧ f (W + 1) y = 0))
    (hh : (∀ x, 1 ≤ x → x ≤ W → h x 0 = g W x) ∧ (∀ y, 1 ≤ y → h 0 y = 0 ∧ h (W + 1) y = 0))
    (hle : ∀ a b, 1 ≤ a → a ≤ W → 1 ≤ b → f a b ≤ h a b) :
    ∀ a b, 0 ≤ a → a ≤ W + 1 → 0 ≤ b → ((a = 0 ∨ a = W + 1) → 1 ≤ b) → f a b ≤ h a b := by
  intro a b h0 h1 h2 h3
  by_cases ha : a = 0
  · subst ha; have hb := h3 (Or.inl rfl); rw [(hf.2 b hb).1, (hh.2 b hb).1]
  by_cases ha' : a = W + 1
  · subst ha'; have hb := h3 (Or.inr rfl); rw [(hf.2 b hb).2, (hh.2 b hb).2]
  by_cases hb : b = 0
  · subst hb; rw [hf.1 a (by omega) (by omega), hh.1 a (by omega) (by omega)]
  exact hle a b (by omega) (by omega) (by omega)

/-! ## The odometer `vH = Ustar - B` -/

noncomputable def vH (x y : ℤ) : ℤ := Ustar W H x y - B W x

lemma Ustar_nonpos (x y : ℤ) : Ustar W H x y ≤ 0 :=
  (Ustar_isLeast W H).2 (admissible_zero W H) x y

lemma vH_le (x y : ℤ) : vH W H x y ≤ -B W x := by
  unfold vH; have := Ustar_nonpos W H x y; linarith

lemma vH_off {x y : ℤ} (hg : ¬ InGrid W H x y) : vH W H x y = -B W x := by
  unfold vH; rw [(Ustar_isLeast W H).1.1 x y hg]; ring

lemma lap_vH (x y : ℤ) : lap (vH W H) x y = lap (Ustar W H) x y - 2 := by
  simp only [lap, vH, B]; ring

theorem vH_mem (hH : 0 ≤ H) : HalfAdm W (vH W H) := by
  refine ⟨fun x h1 h2 => ?_, fun y hy => ?_, fun x y h1 h2 hy => ?_, fun x y h1 h2 hy => ?_⟩
  · rw [vH_off W H (by unfold InGrid; omega), g_eq]
  · rw [vH_off W H (by unfold InGrid; omega), vH_off W H (by unfold InGrid; omega)]
    unfold B; constructor <;> ring
  · by_cases hg : InGrid W H x y
    · have := Ustar_ge_B W H x y hg; unfold vH; linarith
    · rw [vH_off W H hg, ← g_eq]; have := g_pos W h1 h2; linarith
  · by_cases hy' : y ≤ H
    · have := (Ustar_isLeast W H).1.2 x y ⟨h1, h2, hy, hy'⟩
      rw [lap_vH]; linarith
    · have e0 := vH_off W H (x := x) (y := y) (by unfold InGrid; omega)
      have k1 := vH_le W H (x + 1) y
      have k2 := vH_le W H (x - 1) y
      have k3 := vH_le W H x (y + 1)
      have k4 := vH_le W H x (y - 1)
      have hB : B W (x + 1) + B W (x - 1) - 2 * B W x = 2 := by unfold B; ring
      simp only [lap]
      linarith

/-- Reflection symmetry `y ↦ H + 1 - y` of the least potential. -/
theorem Ustar_symm (x y : ℤ) : Ustar W H x y = Ustar W H x (H + 1 - y) := by
  have hR : ∀ U, Admissible W H U → Admissible W H (fun a b => U a (H + 1 - b)) := by
    intro U hU
    refine ⟨fun a b h => hU.1 a _ (by unfold InGrid at h ⊢; omega), fun a b h => ?_⟩
    have := hU.2 a (H + 1 - b) (by unfold InGrid at h ⊢; omega)
    simp only [lap] at this ⊢
    have e1 : H + 1 - (b + 1) = H + 1 - b - 1 := by ring
    have e2 : H + 1 - (b - 1) = H + 1 - b + 1 := by ring
    rw [e1, e2]; linarith
  have h1 := (Ustar_isLeast W H).2 (hR _ (Ustar_isLeast W H).1)
  have a1 := h1 x y
  have a2 := h1 x (H + 1 - y)
  simp only at a1 a2
  rw [show H + 1 - (H + 1 - y) = y by ring] at a2
  exact le_antisymm a1 a2

lemma vH_symm (x y : ℤ) : vH W H x y = vH W H x (H + 1 - y) := by
  unfold vH; rw [Ustar_symm W H x y]

/-! ## The least half-strip function `vinf` -/

/-- Per-site minimum over the class on the strip; boundary data elsewhere. -/
noncomputable def vinf (x y : ℤ) : ℤ :=
  if 1 ≤ x ∧ x ≤ W ∧ 1 ≤ y then
    (if h : ∃ n : ℕ, ∃ v, HalfAdm W v ∧ v x y = n then (Nat.find h : ℤ) else 0)
  else if y = 0 ∧ 1 ≤ x ∧ x ≤ W then g W x else 0

lemma exists_val (hW : 0 ≤ W) {x y : ℤ} (h1 : 1 ≤ x) (h2 : x ≤ W) (hy : 1 ≤ y) :
    ∃ n : ℕ, ∃ v, HalfAdm W v ∧ v x y = n := by
  have hm := vH_mem W 0 le_rfl
  exact ⟨(vH W 0 x y).toNat, vH W 0, hm, (Int.toNat_of_nonneg (hm.2.2.1 x y h1 h2 hy)).symm⟩

lemma vinf_le (hW : 0 ≤ W) {v : ℤ → ℤ → ℤ} (hv : HalfAdm W v) {x y : ℤ} (h1 : 1 ≤ x) (h2 : x ≤ W)
    (hy : 1 ≤ y) : vinf W x y ≤ v x y := by
  have he := exists_val W hW h1 h2 hy
  unfold vinf
  rw [if_pos ⟨h1, h2, hy⟩, dif_pos he]
  have := Nat.find_min' he ⟨v, hv, (Int.toNat_of_nonneg (hv.2.2.1 x y h1 h2 hy)).symm⟩
  have h0 := Int.toNat_of_nonneg (hv.2.2.1 x y h1 h2 hy)
  have : ((Nat.find he : ℕ) : ℤ) ≤ ((v x y).toNat : ℤ) := by exact_mod_cast this
  linarith

lemma vinf_attained (hW : 0 ≤ W) {x y : ℤ} (h1 : 1 ≤ x) (h2 : x ≤ W) (hy : 1 ≤ y) :
    ∃ v, HalfAdm W v ∧ v x y = vinf W x y := by
  have he := exists_val W hW h1 h2 hy
  obtain ⟨v, hv, hvx⟩ := Nat.find_spec he
  refine ⟨v, hv, ?_⟩
  unfold vinf
  rw [if_pos ⟨h1, h2, hy⟩, dif_pos he, hvx]

theorem vinf_mem (hW : 0 ≤ W) : HalfAdm W (vinf W) := by
  have hdata : ∀ x, 1 ≤ x → x ≤ W → vinf W x 0 = g W x := by
    intro x h1 h2; unfold vinf; rw [if_neg (by omega), if_pos ⟨rfl, h1, h2⟩]
  have hside : ∀ y, 1 ≤ y → vinf W 0 y = 0 ∧ vinf W (W + 1) y = 0 := by
    intro y hy; unfold vinf
    constructor
    · rw [if_neg (by omega), if_neg (by omega)]
    · rw [if_neg (by omega), if_neg (by omega)]
  have hnn : ∀ x y, 1 ≤ x → x ≤ W → 1 ≤ y → 0 ≤ vinf W x y := by
    intro x y h1 h2 hy
    unfold vinf; rw [if_pos ⟨h1, h2, hy⟩, dif_pos (exists_val W hW h1 h2 hy)]; positivity
  refine ⟨hdata, hside, hnn, fun x y h1 h2 hy => ?_⟩
  obtain ⟨v, hv, hvx⟩ := vinf_attained W hW h1 h2 hy
  have nb := halfAdm_le_nb W (f := vinf W) (h := v) ⟨hdata, hside⟩ ⟨hv.1, hv.2.1⟩
    (fun a b ha1 ha2 hb => vinf_le W hW hv ha1 ha2 hb)
  have k1 := nb (x + 1) y (by omega) (by omega) (by omega) (fun _ => by omega)
  have k2 := nb (x - 1) y (by omega) (by omega) (by omega) (fun _ => by omega)
  have k3 := nb x (y + 1) (by omega) (by omega) (by omega) (fun _ => by omega)
  have k4 := nb x (y - 1) (by omega) (by omega) (by omega) (fun h => by omega)
  have hl := hv.2.2.2 x y h1 h2 hy
  simp only [lap] at hl ⊢
  linarith


lemma vinf_off {x y : ℤ} (hy : 1 ≤ y) (hx : ¬ (1 ≤ x ∧ x ≤ W)) : vinf W x y = 0 := by
  unfold vinf
  rw [if_neg (by tauto), if_neg (by omega)]

/-! ## Lemma D: truncation at a zero row -/

def trunc (v : ℤ → ℤ → ℤ) (y0 x y : ℤ) : ℤ := if y < y0 then v x y else 0

theorem trunc_mem {v : ℤ → ℤ → ℤ} {y0 : ℤ} (hy0 : 1 ≤ y0)
    (hdata : ∀ x, 1 ≤ x → x ≤ W → v x 0 = g W x)
    (hside : ∀ y, 1 ≤ y → y ≤ y0 → v 0 y = 0 ∧ v (W + 1) y = 0)
    (hnn : ∀ x y, 1 ≤ x → x ≤ W → 1 ≤ y → y ≤ y0 + 1 → 0 ≤ v x y)
    (hlap : ∀ x y, 1 ≤ x → x ≤ W → 1 ≤ y → y ≤ y0 → lap v x y ≤ 1)
    (hzero : ∀ x, 1 ≤ x → x ≤ W → v x y0 = 0) :
    HalfAdm W (trunc v y0) := by
  refine ⟨fun x h1 h2 => ?_, fun y hy => ?_, fun x y h1 h2 hy => ?_, fun x y h1 h2 hy => ?_⟩
  · simp only [trunc, if_pos (show (0:ℤ) < y0 by omega)]; exact hdata x h1 h2
  · simp only [trunc]
    split_ifs with h
    · exact hside y hy h.le
    · exact ⟨rfl, rfl⟩
  · simp only [trunc]
    split_ifs with h
    · exact hnn x y h1 h2 hy (by omega)
    · exact le_rfl
  · rcases lt_trichotomy y y0 with h | h | h
    · -- below the cut: trunc = v at all five points
      have e1 : trunc v y0 (x + 1) y = v (x + 1) y := by simp only [trunc, if_pos h]
      have e2 : trunc v y0 (x - 1) y = v (x - 1) y := by simp only [trunc, if_pos h]
      have e3 : trunc v y0 x (y - 1) = v x (y - 1) := by
        simp only [trunc, if_pos (show y - 1 < y0 by omega)]
      have e0 : trunc v y0 x y = v x y := by simp only [trunc, if_pos h]
      have e4 : trunc v y0 x (y + 1) = v x (y + 1) := by
        simp only [trunc]
        split_ifs with h'
        · rfl
        · rw [show y + 1 = y0 by omega, hzero x h1 h2]
      have := hlap x y h1 h2 hy h.le
      simp only [lap] at this ⊢
      rw [e1, e2, e3, e4, e0]; exact this
    · subst h
      have nbnn : ∀ a, 0 ≤ a → a ≤ W + 1 → 0 ≤ v a y := by
        intro a ha0 ha1
        by_cases ha : a = 0
        · subst ha; rw [(hside y hy le_rfl).1]
        by_cases ha' : a = W + 1
        · subst ha'; rw [(hside y hy le_rfl).2]
        exact hnn a y (by omega) (by omega) hy (by omega)
      have k1 := nbnn (x + 1) (by omega) (by omega)
      have k2 := nbnn (x - 1) (by omega) (by omega)
      have k3 := hnn x (y + 1) h1 h2 (by omega) le_rfl
      have k0 := hzero x h1 h2
      have hl := hlap x y h1 h2 hy le_rfl
      simp only [lap] at hl
      simp only [lap, trunc, lt_irrefl, if_false, if_pos (show y - 1 < y by omega),
        if_neg (show ¬ (y + 1 < y) by omega)]
      linarith
    · simp only [lap, trunc, if_neg (show ¬ (y < y0) by omega),
        if_neg (show ¬ (y + 1 < y0) by omega), if_neg (show ¬ (y - 1 < y0) by omega)]
      norm_num

/-! ## The cap `c(W)` -/

/-- All rows above `n` of `vinf` vanish. -/
def RowsZeroAbove (n : ℕ) : Prop := ∀ x y, (n : ℤ) < y → vinf W x y = 0

lemma vH_zero_row_trunc (hW : 0 ≤ W) (hH : 0 ≤ H) {y0 : ℤ} (h1 : 1 ≤ y0) (h2 : y0 ≤ H)
    (hz : ∀ x, 1 ≤ x → x ≤ W → Ustar W H x y0 = B W x) :
    ∀ x y, y0 ≤ y → vinf W x y = 0 := by
  have hm := vH_mem W H hH
  have ht := trunc_mem W (v := vH W H) h1 hm.1 (fun y hy _ => hm.2.1 y hy)
    (fun x y a b c _ => hm.2.2.1 x y a b c) (fun x y a b c _ => hm.2.2.2 x y a b c)
    (fun x a b => by unfold vH; rw [hz x a b]; ring)
  have hvm := vinf_mem W hW
  intro x y hy
  by_cases hx : 1 ≤ x ∧ x ≤ W
  · have a := vinf_le W hW ht (y := y) hx.1 hx.2 (by omega)
    have b := hvm.2.2.1 x y hx.1 hx.2 (by omega)
    unfold trunc at a
    rw [if_neg (show ¬ (y < y0) by omega)] at a
    omega
  · exact vinf_off W (by omega) hx

lemma rowsZero_of_ybOK (hW : 1 ≤ W) {yb : ℕ} (hyb : YbOK W yb) : RowsZeroAbove W yb := by
  have hyb1 : 1 ≤ (yb : ℤ) := by
    by_contra h
    have h0 : yb = 0 := by omega
    have := hyb 1 (by norm_num) (by omega)
    rw [h0] at this
    simp [tri] at this
    omega
  have hz := band_rows' W (2 * yb) hyb le_rfl
  intro x y hy
  exact vH_zero_row_trunc W (2 * yb) (by omega) (by omega) hyb1 (by omega)
    (fun x a b => hz x yb ⟨a, b, hyb1, by omega⟩ le_rfl (by omega)) x y (by omega)

lemma exists_rowsZero (hW : 1 ≤ W) : ∃ n : ℕ, RowsZeroAbove W n := by
  obtain ⟨yb, hyb, _⟩ := exists_yb_sqrt2 W (by omega)
  exact ⟨yb, rowsZero_of_ybOK W hW hyb⟩

/-- The cap: the last nonzero row of `vinf` (`0` if `vinf` vanishes on the strip). -/
noncomputable def capC : ℕ := if h : ∃ n : ℕ, RowsZeroAbove W n then Nat.find h else 0

lemma cap_spec (hW : 1 ≤ W) : RowsZeroAbove W (capC W) := by
  have h := exists_rowsZero W hW
  unfold capC; rw [dif_pos h]; exact Nat.find_spec h

lemma cap_min (hW : 1 ≤ W) {n : ℕ} (hn : RowsZeroAbove W n) : capC W ≤ n := by
  have h := exists_rowsZero W hW
  unfold capC; rw [dif_pos h]; exact Nat.find_min' h hn

/-- (D1) No zero row of `vinf` among `1..c`. -/
theorem vinf_row_nonzero (hW : 1 ≤ W) {y0 : ℤ} (h1 : 1 ≤ y0) (h2 : y0 ≤ capC W) :
    ∃ x, 1 ≤ x ∧ x ≤ W ∧ vinf W x y0 ≠ 0 := by
  by_contra hcon
  push_neg at hcon
  have hvm := vinf_mem W (by omega)
  have ht := trunc_mem W (v := vinf W) h1 hvm.1 (fun y hy _ => hvm.2.1 y hy)
    (fun x y a b c _ => hvm.2.2.1 x y a b c) (fun x y a b c _ => hvm.2.2.2 x y a b c)
    (fun x a b => hcon x a b)
  have hz : RowsZeroAbove W (y0 - 1).toNat := by
    intro x y hy
    have hy' : y0 ≤ y := by have := Int.toNat_of_nonneg (show 0 ≤ y0 - 1 by omega); omega
    by_cases hx : 1 ≤ x ∧ x ≤ W
    · have a := vinf_le W (by omega) ht (y := y) hx.1 hx.2 (by omega)
      have b := hvm.2.2.1 x y hx.1 hx.2 (by omega)
      unfold trunc at a
      rw [if_neg (show ¬ (y < y0) by omega)] at a
      omega
    · exact vinf_off W (by omega) hx
  have := cap_min W hW hz
  have := Int.toNat_of_nonneg (show 0 ≤ y0 - 1 by omega)
  omega

/-- (D2) A zero row of the odometer lies above the cap. -/
theorem cap_lt_zero_row (hW : 1 ≤ W) (hH : 0 ≤ H) {y0 : ℤ} (h1 : 1 ≤ y0) (h2 : y0 ≤ H)
    (hz : ∀ x, 1 ≤ x → x ≤ W → Ustar W H x y0 = B W x) : (capC W : ℤ) ≤ y0 - 1 := by
  have h := vH_zero_row_trunc W H (by omega) hH h1 h2 hz
  have hz' : RowsZeroAbove W (y0 - 1).toNat := by
    intro x y hy
    have := Int.toNat_of_nonneg (show 0 ≤ y0 - 1 by omega)
    exact h x y (by omega)
  have := cap_min W hW hz'
  have := Int.toNat_of_nonneg (show 0 ≤ y0 - 1 by omega)
  omega

/-! ## Lemma E -/

lemma vinf_le_vH (hW : 0 ≤ W) (hH : 0 ≤ H) {x y : ℤ} (h1 : 1 ≤ x) (h2 : x ≤ W) (hy : 1 ≤ y) :
    vinf W x y ≤ vH W H x y :=
  vinf_le W hW (vH_mem W H hH) h1 h2 hy

/-! ## T4 -/

/-- **T4 (i), sum formula.** For `H ≥ 2c + 2`: `Ustar = B + vinf(y) + vinf(H + 1 - y)` on the grid. -/
theorem sum_formula (hW : 1 ≤ W) (hH : 2 * (capC W : ℤ) + 2 ≤ H) :
    ∀ x y, InGrid W H x y → Ustar W H x y = B W x + vinf W x y + vinf W x (H + 1 - y) := by
  set c := capC W with hc
  have hcs := cap_spec W hW
  have hvm := vinf_mem W (by omega)
  set U' : ℤ → ℤ → ℤ := fun x y =>
    if InGrid W H x y then B W x + vinf W x y + vinf W x (H + 1 - y) else 0 with hU'
  have nbF : ∀ a b, 0 ≤ a → a ≤ W + 1 → 0 ≤ b → b ≤ H + 1 →
      ((a = 0 ∨ a = W + 1) → 1 ≤ b ∧ b ≤ H) → ((b = 0 ∨ b = H + 1) → 1 ≤ a ∧ a ≤ W) →
      U' a b = B W a + vinf W a b + vinf W a (H + 1 - b) := by
    intro a b ha0 ha1 hb0 hb1 hs ht
    by_cases hg : InGrid W H a b
    · simp only [hU', if_pos hg]
    simp only [hU', if_neg hg]
    by_cases ha : a = 0
    · obtain ⟨hb1', hb2'⟩ := hs (Or.inl ha); subst ha
      rw [(hvm.2.1 b hb1').1, (hvm.2.1 (H + 1 - b) (by omega)).1]; unfold B; ring
    by_cases ha' : a = W + 1
    · obtain ⟨hb1', hb2'⟩ := hs (Or.inr ha'); subst ha'
      rw [(hvm.2.1 b hb1').2, (hvm.2.1 (H + 1 - b) (by omega)).2]; unfold B; ring
    by_cases hb : b = 0
    · obtain ⟨hx1, hx2⟩ := ht (Or.inl hb); subst hb
      rw [hvm.1 a hx1 hx2, hcs a (H + 1 - 0) (by omega), g_eq]; ring
    · have hb' : b = H + 1 := by unfold InGrid at hg; omega
      obtain ⟨hx1, hx2⟩ := ht (Or.inr hb'); subst hb'
      rw [show H + 1 - (H + 1) = 0 by ring, hvm.1 a hx1 hx2, hcs a (H + 1) (by omega), g_eq]; ring
  have hadm : Admissible W H U' := by
    refine ⟨fun x y h => by simp only [hU', if_neg h], fun x y hg => ?_⟩
    obtain ⟨hx1, hxW, hy1, hyH⟩ := id hg
    have f0 := nbF x y (by omega) (by omega) (by omega) (by omega) (fun _ => ⟨hy1, hyH⟩) (fun _ => ⟨hx1, hxW⟩)
    have f1 := nbF (x + 1) y (by omega) (by omega) (by omega) (by omega) (fun _ => ⟨hy1, hyH⟩) (fun h => by omega)
    have f2 := nbF (x - 1) y (by omega) (by omega) (by omega) (by omega) (fun _ => ⟨hy1, hyH⟩) (fun h => by omega)
    have f3 := nbF x (y + 1) (by omega) (by omega) (by omega) (by omega) (fun h => by omega) (fun _ => ⟨hx1, hxW⟩)
    have f4 := nbF x (y - 1) (by omega) (by omega) (by omega) (by omega) (fun h => by omega) (fun _ => ⟨hx1, hxW⟩)
    have hB : B W (x + 1) + B W (x - 1) - 2 * B W x = 2 := by unfold B; ring
    have L1 := hvm.2.2.2 x y hx1 hxW hy1
    have L2 := hvm.2.2.2 x (H + 1 - y) hx1 hxW (by omega)
    have e1 : H + 1 - (y + 1) = H + 1 - y - 1 := by ring
    have e2 : H + 1 - (y - 1) = H + 1 - y + 1 := by ring
    simp only [lap] at L1 L2 ⊢
    rw [f0, f1, f2, f3, f4, e1, e2]
    by_cases hy : c + 2 ≤ y
    · have z0 := hcs x y (by omega)
      have z1 := hcs (x + 1) y (by omega)
      have z2 := hcs (x - 1) y (by omega)
      have z3 := hcs x (y + 1) (by omega)
      have z4 := hcs x (y - 1) (by omega)
      linarith
    · have z0 := hcs x (H + 1 - y) (by omega)
      have z1 := hcs (x + 1) (H + 1 - y) (by omega)
      have z2 := hcs (x - 1) (H + 1 - y) (by omega)
      have z3 := hcs x (H + 1 - y + 1) (by omega)
      have z4 := hcs x (H + 1 - y - 1) (by omega)
      linarith
  have hupper := (Ustar_isLeast W H).2 hadm
  intro x y hg
  obtain ⟨hx1, hxW, hy1, hyH⟩ := id hg
  have hu := hupper x y
  simp only [hU', if_pos hg] at hu
  have E1 := vinf_le_vH W H (by omega) (by omega) hx1 hxW hy1
  have E2 := vinf_le_vH W H (by omega) (by omega) (y := H + 1 - y) hx1 hxW (by omega)
  rw [← vH_symm] at E2
  unfold vH at E1 E2
  by_cases hy : (c : ℤ) < y
  · have := hcs x y hy; rw [this] at hu ⊢; linarith
  · have := hcs x (H + 1 - y) (by omega); rw [this] at hu ⊢; linarith

/-- **T4 (ii).** For `H ≤ 2c + 1` no row of the grid has `Ustar = B`. -/
theorem no_band_row (hW : 1 ≤ W) (hH1 : 1 ≤ H) (hH : H ≤ 2 * (capC W : ℤ) + 1) :
    ∀ y, 1 ≤ y → y ≤ H → ∃ x, 1 ≤ x ∧ x ≤ W ∧ Ustar W H x y ≠ B W x := by
  set c := capC W with hc
  by_contra hcon
  push_neg at hcon
  obtain ⟨y0, h1, h2, hz⟩ := hcon
  have d1 := cap_lt_zero_row W H hW (by omega) h1 h2 hz
  have hz' : ∀ x, 1 ≤ x → x ≤ W → Ustar W H x (H + 1 - y0) = B W x := by
    intro x a b; rw [← Ustar_symm]; exact hz x a b
  have d2 := cap_lt_zero_row W H hW (by omega) (y0 := H + 1 - y0) (by omega) (by omega) hz'
  have hy0 : y0 = c + 1 := by omega
  have hvm := vinf_mem W (by omega)
  have hm := vH_mem W H (by omega)
  -- a column x0 with vinf x0 c ≥ 1
  obtain ⟨x0, hx1, hx2, hv1⟩ : ∃ x0, 1 ≤ x0 ∧ x0 ≤ W ∧ 1 ≤ vinf W x0 c := by
    by_cases hc0 : (c : ℤ) = 0
    · refine ⟨1, le_rfl, hW, ?_⟩
      rw [hc0, hvm.1 1 le_rfl hW]; exact g_pos W le_rfl hW
    · obtain ⟨x0, a, b, hne⟩ := vinf_row_nonzero W hW (y0 := c) (by omega) le_rfl
      have := hvm.2.2.1 x0 c a b (by omega)
      exact ⟨x0, a, b, by omega⟩
  -- vH x0 c ≥ vinf x0 c
  have hc_ge : vinf W x0 c ≤ vH W H x0 c := by
    by_cases hc0 : (c : ℤ) = 0
    · rw [hc0, hvm.1 x0 hx1 hx2, hm.1 x0 hx1 hx2]
    · exact vinf_le_vH W H (by omega) (by omega) hx1 hx2 (by omega)
  have hsym : vH W H x0 (c + 2) = vH W H x0 c := by
    rw [vH_symm W H x0 (c + 2)]; congr 1; omega
  have hzero : vH W H x0 (c + 1) = 0 := by unfold vH; rw [← hy0, hz x0 hx1 hx2]; ring
  have nbnn : ∀ a, 0 ≤ a → a ≤ W + 1 → 0 ≤ vH W H a (c + 1) := by
    intro a ha0 ha1
    by_cases ha : a = 0
    · subst ha; rw [(hm.2.1 (c + 1) (by omega)).1]
    by_cases ha' : a = W + 1
    · subst ha'; rw [(hm.2.1 (c + 1) (by omega)).2]
    exact hm.2.2.1 a (c + 1) (by omega) (by omega) (by omega)
  have k1 := nbnn (x0 + 1) (by omega) (by omega)
  have k2 := nbnn (x0 - 1) (by omega) (by omega)
  have hl := hm.2.2.2 x0 (c + 1) hx1 hx2 (by omega)
  simp only [lap] at hl
  rw [show (c : ℤ) + 1 + 1 = c + 2 by ring, show (c : ℤ) + 1 - 1 = c by ring, hsym, hzero] at hl
  linarith

/-- **T4 (switch).** For `W, H ≥ 1`: some row of the `W × H` grid has `Ustar = B` iff
`H ≥ 2 c(W) + 2`. -/
theorem switch_iff (hW : 1 ≤ W) (hH1 : 1 ≤ H) :
    (∃ y, 1 ≤ y ∧ y ≤ H ∧ ∀ x, 1 ≤ x → x ≤ W → Ustar W H x y = B W x) ↔
      2 * (capC W : ℤ) + 2 ≤ H := by
  constructor
  · rintro ⟨y, h1, h2, hz⟩
    by_contra hlt
    obtain ⟨x, a, b, hne⟩ := no_band_row W H hW hH1 (by omega) y h1 h2
    exact hne (hz x a b)
  · intro hH
    have hcs := cap_spec W hW
    refine ⟨capC W + 1, by omega, by omega, fun x a b => ?_⟩
    rw [sum_formula W H hW hH x _ ⟨a, b, by omega, by omega⟩, hcs x _ (by omega),
      hcs x _ (by omega)]
    ring

/-- **Band rows exactly.** For `H ≥ 2c + 2`, row `y` has `Ustar = B` iff `c + 1 ≤ y ≤ H - c`. -/
theorem band_row_iff (hW : 1 ≤ W) (hH : 2 * (capC W : ℤ) + 2 ≤ H) {y : ℤ} (h1 : 1 ≤ y)
    (h2 : y ≤ H) :
    (∀ x, 1 ≤ x → x ≤ W → Ustar W H x y = B W x) ↔ (capC W : ℤ) + 1 ≤ y ∧ y ≤ H - capC W := by
  have hcs := cap_spec W hW
  have hvm := vinf_mem W (by omega)
  have sf := sum_formula W H hW hH
  constructor
  · intro hz
    by_contra hcon
    rcases not_and_or.1 hcon with h | h
    · obtain ⟨x, a, b, hne⟩ := vinf_row_nonzero W hW (y0 := y) h1 (by omega)
      have e := sf x y ⟨a, b, h1, h2⟩
      have n1 := hvm.2.2.1 x y a b h1
      have n2 := hvm.2.2.1 x (H + 1 - y) a b (by omega)
      rw [hz x a b] at e
      omega
    · obtain ⟨x, a, b, hne⟩ := vinf_row_nonzero W hW (y0 := H + 1 - y) (by omega) (by omega)
      have e := sf x y ⟨a, b, h1, h2⟩
      have n1 := hvm.2.2.1 x y a b h1
      have n2 := hvm.2.2.1 x (H + 1 - y) a b (by omega)
      rw [hz x a b] at e
      omega
  · rintro ⟨a1, a2⟩ x a b
    rw [sf x y ⟨a, b, h1, h2⟩, hcs x y (by omega), hcs x (H + 1 - y) (by omega)]
    ring

/-- `c(W) < (W + 1)/√2 + 1`; so the switch height `2c + 2` is at most `√2 (W + 1) + 4`. -/
theorem cap_lt_sqrt2 (hW : 1 ≤ W) : (capC W : ℝ) < ((W : ℝ) + 1) / Real.sqrt 2 + 1 := by
  obtain ⟨yb, hyb, hlt⟩ := exists_yb_sqrt2 W (by omega)
  have := cap_min W hW (rowsZero_of_ybOK W hW hyb)
  have : (capC W : ℝ) ≤ yb := by exact_mod_cast this
  linarith

/-- For `H ≥ 2c + 2`, `Ustar` equals the formula `B + vinf(y) + vinf(H+1-y)` on the grid and at
every sink neighbour of the grid. -/
lemma Ustar_eq_formula (hW : 1 ≤ W) (hH : 2 * (capC W : ℤ) + 2 ≤ H) :
    ∀ a b, 0 ≤ a → a ≤ W + 1 → 0 ≤ b → b ≤ H + 1 →
      ((a = 0 ∨ a = W + 1) → 1 ≤ b ∧ b ≤ H) → ((b = 0 ∨ b = H + 1) → 1 ≤ a ∧ a ≤ W) →
      Ustar W H a b = B W a + vinf W a b + vinf W a (H + 1 - b) := by
  have hcs := cap_spec W hW
  have hvm := vinf_mem W (by omega)
  intro a b ha0 ha1 hb0 hb1 hs ht
  by_cases hg : InGrid W H a b
  · exact sum_formula W H hW hH a b hg
  rw [(Ustar_isLeast W H).1.1 a b hg]
  by_cases ha : a = 0
  · obtain ⟨hb1', hb2'⟩ := hs (Or.inl ha); subst ha
    rw [(hvm.2.1 b hb1').1, (hvm.2.1 (H + 1 - b) (by omega)).1]; unfold B; ring
  by_cases ha' : a = W + 1
  · obtain ⟨hb1', hb2'⟩ := hs (Or.inr ha'); subst ha'
    rw [(hvm.2.1 b hb1').2, (hvm.2.1 (H + 1 - b) (by omega)).2]; unfold B; ring
  by_cases hb : b = 0
  · obtain ⟨hx1, hx2⟩ := ht (Or.inl hb); subst hb
    rw [hvm.1 a hx1 hx2, hcs a (H + 1 - 0) (by omega), g_eq]; ring
  · have hb' : b = H + 1 := by unfold InGrid at hg; omega
    obtain ⟨hx1, hx2⟩ := ht (Or.inr hb'); subst hb'
    rw [show H + 1 - (H + 1) = 0 by ring, hvm.1 a hx1 hx2, hcs a (H + 1) (by omega), g_eq]; ring

/-- `e = Lap Ustar = 2 + Lap vinf (x, y) + Lap vinf (x, H + 1 - y)` on the grid, for `H ≥ 2c + 2`. -/
lemma e_formula (hW : 1 ≤ W) (hH : 2 * (capC W : ℤ) + 2 ≤ H) {x y : ℤ} (hg : InGrid W H x y) :
    lap (Ustar W H) x y = 2 + lap (vinf W) x y + lap (vinf W) x (H + 1 - y) := by
  obtain ⟨hx1, hxW, hy1, hyH⟩ := id hg
  have F := Ustar_eq_formula W H hW hH
  have f0 := F x y (by omega) (by omega) (by omega) (by omega) (fun _ => ⟨hy1, hyH⟩) (fun _ => ⟨hx1, hxW⟩)
  have f1 := F (x + 1) y (by omega) (by omega) (by omega) (by omega) (fun _ => ⟨hy1, hyH⟩) (fun h => by omega)
  have f2 := F (x - 1) y (by omega) (by omega) (by omega) (by omega) (fun _ => ⟨hy1, hyH⟩) (fun h => by omega)
  have f3 := F x (y + 1) (by omega) (by omega) (by omega) (by omega) (fun h => by omega) (fun _ => ⟨hx1, hxW⟩)
  have f4 := F x (y - 1) (by omega) (by omega) (by omega) (by omega) (fun h => by omega) (fun _ => ⟨hx1, hxW⟩)
  have hB : B W (x + 1) + B W (x - 1) - 2 * B W x = 2 := by unfold B; ring
  have e1 : H + 1 - (y + 1) = H + 1 - y - 1 := by ring
  have e2 : H + 1 - (y - 1) = H + 1 - y + 1 := by ring
  simp only [lap]
  rw [f0, f1, f2, f3, f4, e1, e2]
  linarith

/-- **T4 (iii).** For `H ≥ 2c + 2`: `e = 2` on rows `c+2 .. H-c-1`. On row `c+1`, `e = 2 + vinf(x, c)`,
which is `2` or `3`, and equals `3` for some column. -/
theorem e_values (hW : 1 ≤ W) (hH : 2 * (capC W : ℤ) + 2 ≤ H) :
    (∀ x y, InGrid W H x y → (capC W : ℤ) + 2 ≤ y → y ≤ H - capC W - 1 → lap (Ustar W H) x y = 2) ∧
    (∀ x, 1 ≤ x → x ≤ W → lap (Ustar W H) x (capC W + 1) = 2 + vinf W x (capC W) ∧
      0 ≤ vinf W x (capC W) ∧ vinf W x (capC W) ≤ 1) ∧
    (∃ x, 1 ≤ x ∧ x ≤ W ∧ lap (Ustar W H) x (capC W + 1) = 3) := by
  set c := capC W with hc
  have hcs := cap_spec W hW
  have hvm := vinf_mem W (by omega)
  -- Lap vinf vanishes at rows ≥ c + 2
  have lz : ∀ a b, (c : ℤ) + 2 ≤ b → lap (vinf W) a b = 0 := by
    intro a b hb
    simp only [lap]
    rw [hcs a b (by omega), hcs (a + 1) b (by omega), hcs (a - 1) b (by omega),
      hcs a (b + 1) (by omega), hcs a (b - 1) (by omega)]
    ring
  -- Lap vinf at row c + 1 is vinf(x, c)
  have lrow : ∀ x, lap (vinf W) x (c + 1) = vinf W x c := by
    intro x
    simp only [lap]
    rw [hcs x (c + 1) (by omega), hcs (x + 1) (c + 1) (by omega), hcs (x - 1) (c + 1) (by omega),
      hcs x (c + 1 + 1) (by omega), show (c : ℤ) + 1 - 1 = c by ring]
    ring
  have row1 : ∀ x, 1 ≤ x → x ≤ W → lap (Ustar W H) x (c + 1) = 2 + vinf W x c ∧
      0 ≤ vinf W x c ∧ vinf W x c ≤ 1 := by
    intro x h1 h2
    have ef := e_formula W H hW hH (x := x) (y := c + 1) ⟨h1, h2, by omega, by omega⟩
    rw [lrow x, lz x (H + 1 - (c + 1)) (by omega)] at ef
    have hl := hvm.2.2.2 x (c + 1) h1 h2 (by omega)
    rw [lrow x] at hl
    have hnn : 0 ≤ vinf W x c := by
      by_cases hc0 : (c : ℤ) = 0
      · rw [hc0, hvm.1 x h1 h2]; have := g_pos W h1 h2; omega
      · exact hvm.2.2.1 x c h1 h2 (by omega)
    exact ⟨by rw [ef]; ring, hnn, hl⟩
  refine ⟨fun x y hg h1 h2 => ?_, row1, ?_⟩
  · rw [e_formula W H hW hH hg, lz x y h1, lz x (H + 1 - y) (by omega)]; ring
  · by_cases hc0 : (c : ℤ) = 0
    · refine ⟨1, le_rfl, hW, ?_⟩
      obtain ⟨e, n, l⟩ := row1 1 le_rfl hW
      have h1 := hvm.1 1 le_rfl hW
      have h2 := g_pos W le_rfl hW
      rw [hc0] at n l
      rw [e, hc0]; omega
    · obtain ⟨x, a, b, hne⟩ := vinf_row_nonzero W hW (y0 := c) (by omega) le_rfl
      obtain ⟨e, n, l⟩ := row1 x a b
      exact ⟨x, a, b, by rw [e]; omega⟩

end SandpileL8.Grid
