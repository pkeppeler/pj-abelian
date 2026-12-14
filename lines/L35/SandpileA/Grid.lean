import Mathlib

/-!
# L8 Phase B: the finite grid

Conventions (docs/brief.md sec. 2): sites `(x, y) ∈ ℤ²`, the grid is `1 ≤ x ≤ W`, `1 ≤ y ≤ H`
(x = column, y = row), everything else is sink. An integer potential `U` vanishes off the grid
and its Laplacian at a grid site is `U(x+1,y) + U(x-1,y) + U(x,y+1) + U(x,y-1) - 4 U(x,y)`.

Main results
* `admissible_min`   : admissible potentials are closed under pointwise min.
* `phi_le`           : every admissible potential is bounded below by `2x(x - W - 1)`.
* `exists_least`, `least_unique` : there is a unique least admissible potential `Ustar`.
* `lbr_admissible`   : the Le Borgne-Rossin potential `V = B + T(y) + T(H+1-y)` is admissible.
* `band_rows`        : if the least potential is `≥ B` (hypothesis), it equals the band on rows
                       `yb ≤ y ≤ H + 1 - yb`.
* `exists_yb_sqrt2`  : a valid `yb` with `yb < (W+1)/√2 + 1` exists (the √2 bound).
* `integrality_lemma`: L6 sec. 5.1.

**Not formalized (stated as hypotheses where used):** that `Ustar` is the potential of the sandpile
identity (`e = Lap Ustar`), and Le Borgne-Rossin's `U_id ≥ B`.
-/

namespace SandpileL8.Grid

variable (W H : ℤ)

/-- Grid membership. -/
def InGrid (x y : ℤ) : Prop := 1 ≤ x ∧ x ≤ W ∧ 1 ≤ y ∧ y ≤ H

instance (x y : ℤ) : Decidable (InGrid W H x y) := by unfold InGrid; infer_instance

/-- Discrete Laplacian (integer fields). -/
def lap (U : ℤ → ℤ → ℤ) (x y : ℤ) : ℤ :=
  U (x + 1) y + U (x - 1) y + U x (y + 1) + U x (y - 1) - 4 * U x y

/-- Admissible: zero on the sink and `Lap U ≤ 3` on the grid. -/
def Admissible (U : ℤ → ℤ → ℤ) : Prop :=
  (∀ x y, ¬ InGrid W H x y → U x y = 0) ∧ (∀ x y, InGrid W H x y → lap U x y ≤ 3)

theorem admissible_zero : Admissible W H (fun _ _ => 0) :=
  ⟨fun _ _ _ => rfl, fun x y _ => by simp [lap]⟩

/-- Closure under pointwise min. -/
theorem admissible_min {U V : ℤ → ℤ → ℤ} (hU : Admissible W H U) (hV : Admissible W H V) :
    Admissible W H (fun x y => min (U x y) (V x y)) := by
  refine ⟨fun x y h => by simp [hU.1 x y h, hV.1 x y h], fun x y h => ?_⟩
  rcases le_total (U x y) (V x y) with hle | hle
  · have hl := hU.2 x y h
    simp only [lap] at hl ⊢
    rw [min_eq_left hle]
    have h1 := min_le_left (U (x + 1) y) (V (x + 1) y)
    have h2 := min_le_left (U (x - 1) y) (V (x - 1) y)
    have h3 := min_le_left (U x (y + 1)) (V x (y + 1))
    have h4 := min_le_left (U x (y - 1)) (V x (y - 1))
    linarith
  · have hl := hV.2 x y h
    simp only [lap] at hl ⊢
    rw [min_eq_right hle]
    have h1 := min_le_right (U (x + 1) y) (V (x + 1) y)
    have h2 := min_le_right (U (x - 1) y) (V (x - 1) y)
    have h3 := min_le_right (U x (y + 1)) (V x (y + 1))
    have h4 := min_le_right (U x (y - 1)) (V x (y - 1))
    linarith

/-- The grid as a finset. -/
def gridFinset : Finset (ℤ × ℤ) := Finset.Icc 1 W ×ˢ Finset.Icc 1 H

lemma mem_gridFinset (x y : ℤ) : (x, y) ∈ gridFinset W H ↔ InGrid W H x y := by
  simp [gridFinset, InGrid, Finset.mem_product, Finset.mem_Icc, and_assoc]

lemma mem_gridFinset' (p : ℤ × ℤ) : p ∈ gridFinset W H ↔ InGrid W H p.1 p.2 :=
  mem_gridFinset W H p.1 p.2

/-- Lower barrier `phi(x, y) = 2 x (x - W - 1)`, `Lap phi = 4`. -/
def phi (x : ℤ) : ℤ := 2 * x * (x - W - 1)

lemma phi_nonpos {x : ℤ} (h1 : 0 ≤ x) (h2 : x ≤ W + 1) : phi W x ≤ 0 := by
  unfold phi
  nlinarith [mul_nonneg h1 (sub_nonneg.2 h2)]

/-- Every admissible potential is `≥ 2x(x - W - 1)` on the grid (discrete maximum principle). -/
theorem phi_le {U : ℤ → ℤ → ℤ} (hU : Admissible W H U) :
    ∀ x y, InGrid W H x y → phi W x ≤ U x y := by
  by_contra hcon
  push_neg at hcon
  obtain ⟨x1, y1, hg1, hlt1⟩ := hcon
  have hne : (gridFinset W H).Nonempty := ⟨(x1, y1), (mem_gridFinset W H x1 y1).2 hg1⟩
  obtain ⟨⟨x0, y0⟩, hp, hmin⟩ :=
    (gridFinset W H).exists_min_image (fun p => U p.1 p.2 - phi W p.1) hne
  have hmin' : ∀ a b, InGrid W H a b → U x0 y0 - phi W x0 ≤ U a b - phi W a :=
    fun a b h => hmin (a, b) ((mem_gridFinset W H a b).2 h)
  have hpg : InGrid W H x0 y0 := (mem_gridFinset W H x0 y0).1 hp
  have hm : U x0 y0 - phi W x0 < 0 := lt_of_le_of_lt (hmin' x1 y1 hg1) (by linarith)
  have key : ∀ a b, 0 ≤ a → a ≤ W + 1 → U x0 y0 - phi W x0 ≤ U a b - phi W a := by
    intro a b h1 h2
    by_cases hq : InGrid W H a b
    · exact hmin' a b hq
    · rw [hU.1 a b hq]
      have := phi_nonpos W h1 h2
      linarith
  obtain ⟨hx1, hxW, _, _⟩ := hpg
  have k1 := key (x0 + 1) y0 (by linarith) (by linarith)
  have k2 := key (x0 - 1) y0 (by linarith) (by linarith)
  have k3 := key x0 (y0 + 1) (by linarith) (by linarith)
  have k4 := key x0 (y0 - 1) (by linarith) (by linarith)
  have hl := hU.2 x0 y0 (mem_gridFinset W H x0 y0 |>.1 hp)
  have hphi : phi W (x0 + 1) + phi W (x0 - 1) - 2 * phi W x0 = 4 := by unfold phi; ring
  simp only [lap] at hl
  linarith

/-- `S(U) = Σ_grid (U - phi) ≥ 0`, used for the well-founded choice of the least element. -/
def S (U : ℤ → ℤ → ℤ) : ℤ := ∑ p ∈ gridFinset W H, (U p.1 p.2 - phi W p.1)

lemma S_nonneg {U : ℤ → ℤ → ℤ} (hU : Admissible W H U) : 0 ≤ S W H U := by
  unfold S
  apply Finset.sum_nonneg
  intro p hp
  have := phi_le W H hU p.1 p.2 ((mem_gridFinset' W H p).1 hp)
  linarith

/-- **Existence of the least admissible integer potential.** -/
theorem exists_least : ∃ U, IsLeast {U | Admissible W H U} U := by
  classical
  have hex : ∃ n : ℕ, ∃ U, Admissible W H U ∧ S W H U = n :=
    ⟨(S W H (fun _ _ => 0)).toNat, fun _ _ => 0, admissible_zero W H,
      (Int.toNat_of_nonneg (S_nonneg W H (admissible_zero W H))).symm⟩
  obtain ⟨U, hU, hS⟩ := Nat.find_spec hex
  refine ⟨U, hU, fun V hV => ?_⟩
  have hM : Admissible W H (fun x y => min (U x y) (V x y)) := admissible_min W H hU hV
  have hterm : ∀ p ∈ gridFinset W H,
      min (U p.1 p.2) (V p.1 p.2) - phi W p.1 ≤ U p.1 p.2 - phi W p.1 := by
    intro p _
    have := min_le_left (U p.1 p.2) (V p.1 p.2)
    linarith
  have hle : S W H (fun x y => min (U x y) (V x y)) ≤ S W H U := Finset.sum_le_sum hterm
  have h0 := Int.toNat_of_nonneg (S_nonneg W H hM)
  have hk : Nat.find hex ≤ (S W H (fun x y => min (U x y) (V x y))).toNat :=
    Nat.find_min' hex ⟨_, hM, h0.symm⟩
  have hk' : ((Nat.find hex : ℕ) : ℤ) ≤ S W H (fun x y => min (U x y) (V x y)) := by
    have : ((Nat.find hex : ℕ) : ℤ) ≤ (((S W H (fun x y => min (U x y) (V x y))).toNat : ℕ) : ℤ) := by
      exact_mod_cast hk
    rwa [h0] at this
  have heq : S W H (fun x y => min (U x y) (V x y)) = S W H U := by linarith
  have hpt := (Finset.sum_eq_sum_iff_of_le hterm).1 heq
  intro x y
  by_cases hg : InGrid W H x y
  · have h3 := hpt (x, y) ((mem_gridFinset W H x y).2 hg)
    have h4 : min (U x y) (V x y) - phi W x = U x y - phi W x := h3
    have h5 := min_le_right (U x y) (V x y)
    linarith
  · rw [hU.1 x y hg, hV.1 x y hg]

theorem least_unique {U V : ℤ → ℤ → ℤ} (hU : IsLeast {U | Admissible W H U} U)
    (hV : IsLeast {U | Admissible W H U} V) : U = V :=
  hU.unique hV

/-- The least admissible integer potential (brief sec. 2). Its identification with the potential of
the sandpile identity is NOT formalized here. -/
noncomputable def Ustar : ℤ → ℤ → ℤ := Classical.choose (exists_least W H)

theorem Ustar_isLeast : IsLeast {U | Admissible W H U} (Ustar W H) :=
  Classical.choose_spec (exists_least W H)

/-! ## Le Borgne-Rossin explicit potential and the √2 bound -/

/-- Triangular numbers. -/
def tri : ℕ → ℤ
  | 0 => 0
  | n + 1 => tri n + ((n : ℤ) + 1)

lemma tri_nonneg (n : ℕ) : 0 ≤ tri n := by
  induction n with
  | zero => simp [tri]
  | succ n ih =>
    simp only [tri]
    have h0 : (0:ℤ) ≤ (n:ℤ) := by positivity
    linarith

lemma two_mul_tri (n : ℕ) : 2 * tri n = (n : ℤ) * (n + 1) := by
  induction n with
  | zero => simp [tri]
  | succ n ih =>
    simp only [tri]
    push_cast
    linear_combination ih

/-- The band `B(x) = x (x - W - 1)`. -/
def B (x : ℤ) : ℤ := x * (x - W - 1)

/-- `T(y) = tri(yb - y)` for `y ≤ yb`, `0` below. -/
def T (yb y : ℤ) : ℤ := tri (yb - y).toNat

lemma toNat_zero_of_nonpos {s : ℤ} (h : s ≤ 0) : s.toNat = 0 := Int.toNat_eq_zero.mpr h

lemma T_nonneg (yb y : ℤ) : 0 ≤ T yb y := tri_nonneg _

lemma T_zero_of_le {yb y : ℤ} (h : yb ≤ y) : T yb y = 0 := by
  unfold T; rw [toNat_zero_of_nonpos (show yb - y ≤ 0 by linarith)]; rfl

/-- Second difference of `T`: `1` for `y ≤ yb`, `0` for `y > yb`. -/
lemma T_sd (yb y : ℤ) :
    T yb (y + 1) + T yb (y - 1) - 2 * T yb y = if y ≤ yb then 1 else 0 := by
  rcases lt_trichotomy y yb with h | h | h
  · rw [if_pos h.le]
    have h0 : ((yb - y - 1).toNat : ℤ) = yb - y - 1 := Int.toNat_of_nonneg (by linarith)
    set n := (yb - y - 1).toNat with hn
    have a1 : (yb - (y + 1)).toNat = n := by
      have := Int.toNat_of_nonneg (show 0 ≤ yb - (y + 1) by linarith); omega
    have a2 : (yb - y).toNat = n + 1 := by
      have := Int.toNat_of_nonneg (show 0 ≤ yb - y by linarith); omega
    have a3 : (yb - (y - 1)).toNat = n + 1 + 1 := by
      have := Int.toNat_of_nonneg (show 0 ≤ yb - (y - 1) by linarith); omega
    simp only [T, a1, a2, a3, tri]
    push_cast
    ring
  · rw [if_pos h.le]
    have a1 : (yb - (y + 1)).toNat = 0 := toNat_zero_of_nonpos (by linarith)
    have a2 : (yb - y).toNat = 0 := toNat_zero_of_nonpos (by linarith)
    have a3 : (yb - (y - 1)).toNat = 0 + 1 := by
      have := Int.toNat_of_nonneg (show 0 ≤ yb - (y - 1) by linarith); omega
    simp only [T, a1, a2, a3, tri]
    push_cast
    try ring
  · rw [if_neg (not_le.2 h)]
    rw [T_zero_of_le (by linarith : yb ≤ y + 1), T_zero_of_le (by linarith : yb ≤ y - 1),
      T_zero_of_le h.le]
    ring

/-- The Le Borgne-Rossin formula `V = B + T(y) + T(H + 1 - y)` (before zeroing the sink). -/
def Vf (yb x y : ℤ) : ℤ := B W x + T yb y + T yb (H + 1 - y)

/-- The LB-R potential, zero on the sink. -/
def Vlbr (yb : ℤ) (x y : ℤ) : ℤ := if InGrid W H x y then Vf W H yb x y else 0

/-- Hypothesis on `yb`: `tri yb ≥ x (W + 1 - x)` for every `0 ≤ x ≤ W + 1`. -/
def YbOK (yb : ℕ) : Prop := ∀ x : ℤ, 0 ≤ x → x ≤ W + 1 → x * (W + 1 - x) ≤ tri yb

lemma Vf_nonneg_frame {yb : ℕ} (hyb : YbOK W yb) {a b : ℤ} (ha0 : 0 ≤ a) (ha1 : a ≤ W + 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ H + 1) (hng : ¬ InGrid W H a b) : 0 ≤ Vf W H yb a b := by
  unfold Vf
  have t1 := T_nonneg (yb : ℤ) b
  have t2 := T_nonneg (yb : ℤ) (H + 1 - b)
  have hcase : a = 0 ∨ a = W + 1 ∨ b = 0 ∨ b = H + 1 := by
    unfold InGrid at hng; omega
  have hT0 : T (yb : ℤ) 0 = tri yb := by
    unfold T; congr 1; try simp
  rcases hcase with h | h | h | h
  · subst h
    have hB0 : B W 0 = 0 := by unfold B; ring
    rw [hB0]; linarith
  · subst h
    have hB0 : B W (W + 1) = 0 := by unfold B; ring
    rw [hB0]; linarith
  · subst h
    rw [hT0]
    have := hyb a ha0 ha1
    unfold B; linarith
  · subst h
    have e : H + 1 - (H + 1) = 0 := by ring
    rw [e, hT0]
    have := hyb a ha0 ha1
    unfold B; linarith

/-- **The Le Borgne-Rossin potential is admissible** when `2 yb ≤ H`. -/
theorem lbr_admissible {yb : ℕ} (hyb : YbOK W yb) (hH : 2 * (yb : ℤ) ≤ H) :
    Admissible W H (Vlbr W H yb) := by
  refine ⟨fun x y h => by simp [Vlbr, h], fun x y hg => ?_⟩
  -- neighbours: Vlbr ≤ Vf
  have nb : ∀ a b, 0 ≤ a → a ≤ W + 1 → 0 ≤ b → b ≤ H + 1 → Vlbr W H yb a b ≤ Vf W H yb a b := by
    intro a b h1 h2 h3 h4
    unfold Vlbr
    split_ifs with hq
    · exact le_rfl
    · exact Vf_nonneg_frame W H hyb h1 h2 h3 h4 hq
  have hg' := hg
  obtain ⟨hx1, hxW, hy1, hyH⟩ := hg'
  have n1 := nb (x + 1) y (by linarith) (by linarith) (by linarith) (by linarith)
  have n2 := nb (x - 1) y (by linarith) (by linarith) (by linarith) (by linarith)
  have n3 := nb x (y + 1) (by linarith) (by linarith) (by linarith) (by linarith)
  have n4 := nb x (y - 1) (by linarith) (by linarith) (by linarith) (by linarith)
  have hc : Vlbr W H yb x y = Vf W H yb x y := by
    unfold Vlbr; rw [if_pos hg]
  have hB : B W (x + 1) + B W (x - 1) - 2 * B W x = 2 := by unfold B; ring
  have h1 := T_sd (yb : ℤ) y
  have h2 := T_sd (yb : ℤ) (H + 1 - y)
  have e1 : H + 1 - (y + 1) = H + 1 - y - 1 := by ring
  have e2 : H + 1 - (y - 1) = H + 1 - y + 1 := by ring
  have hsum : (if y ≤ (yb : ℤ) then (1:ℤ) else 0) + (if H + 1 - y ≤ (yb : ℤ) then 1 else 0) ≤ 1 := by
    split_ifs with ha hb <;> omega
  unfold lap
  rw [hc]
  unfold Vf at n1 n2 n3 n4 ⊢
  rw [e1] at n3
  rw [e2] at n4
  linarith

/-- **Band rows.** If the least potential satisfies `Ustar ≥ B` on the grid (Le Borgne-Rossin's
`U_id ≥ band`, taken here as a HYPOTHESIS), then it equals the band on rows
`yb ≤ y ≤ H + 1 - yb`; i.e. the cap has fewer than `yb` rows. -/
theorem band_rows {yb : ℕ} (hyb : YbOK W yb) (hH : 2 * (yb : ℤ) ≤ H)
    (hB : ∀ x y, InGrid W H x y → B W x ≤ Ustar W H x y) :
    ∀ x y, InGrid W H x y → (yb : ℤ) ≤ y → y ≤ H + 1 - yb → Ustar W H x y = B W x := by
  intro x y hg h1 h2
  have hle := (Ustar_isLeast W H).2 (lbr_admissible W H hyb hH) x y
  have hv : Vlbr W H yb x y = B W x := by
    unfold Vlbr Vf
    rw [if_pos hg, T_zero_of_le h1, T_zero_of_le (by linarith)]
    ring
  rw [hv] at hle
  exact le_antisymm hle (hB x y hg)

/-- The integer condition `2 yb^2 ≥ (W+1)^2` implies `YbOK`. -/
lemma ybOK_of_sq {yb : ℕ} (h : (W + 1) ^ 2 ≤ 2 * (yb : ℤ) ^ 2) : YbOK W yb := by
  intro x _ _
  have ht := two_mul_tri yb
  have hy0 : (0:ℤ) ≤ (yb:ℤ) := by positivity
  nlinarith [sq_nonneg (2 * x - (W + 1))]

/-- **√2 bound**: there is a valid `yb` (hence a band whenever `H ≥ 2 yb`) with
`yb < (W + 1)/√2 + 1`. So the switch ratio is at most `√2` in the limit. -/
theorem exists_yb_sqrt2 (hW : 0 ≤ W) :
    ∃ yb : ℕ, YbOK W yb ∧ (yb : ℝ) < ((W : ℝ) + 1) / Real.sqrt 2 + 1 := by
  set x : ℝ := ((W : ℝ) + 1) / Real.sqrt 2 with hx
  have hx0 : 0 ≤ x := by
    have : (0:ℝ) ≤ (W : ℝ) + 1 := by exact_mod_cast (by linarith : (0:ℤ) ≤ W + 1)
    positivity
  refine ⟨⌈x⌉₊, ybOK_of_sq W ?_, Nat.ceil_lt_add_one hx0⟩
  have hc : x ≤ (⌈x⌉₊ : ℝ) := Nat.le_ceil x
  have hsq : x ^ 2 = ((W : ℝ) + 1) ^ 2 / 2 := by
    rw [hx, div_pow, Real.sq_sqrt (by norm_num)]
  have h2 : x ^ 2 ≤ (⌈x⌉₊ : ℝ) ^ 2 := by nlinarith
  have hreal : ((W : ℝ) + 1) ^ 2 ≤ 2 * (⌈x⌉₊ : ℝ) ^ 2 := by linarith
  exact_mod_cast hreal

/-! ## L6 integrality lemma (lines/L6/NOTES.md sec. 5.1) -/

def dxx (Φ : ℤ → ℤ → ℝ) (x y : ℤ) : ℝ := Φ (x + 1) y + Φ (x - 1) y - 2 * Φ x y
def dyy (Φ : ℤ → ℤ → ℝ) (x y : ℤ) : ℝ := Φ x (y + 1) + Φ x (y - 1) - 2 * Φ x y

/-- **L6 integrality lemma.** Let `U` be admissible with `U ≥ B` on the grid (for the sandpile
identity this is Le Borgne-Rossin; here a hypothesis). Let `Φ` be real, zero on the sink, with
`dxx Φ + ⌈dyy Φ⌉ > 3` at every grid site where `Φ > B`. Then `Φ ≤ U` everywhere. -/
theorem integrality_lemma {U : ℤ → ℤ → ℤ} (hU : Admissible W H U)
    (hUB : ∀ x y, InGrid W H x y → B W x ≤ U x y)
    {Φ : ℤ → ℤ → ℝ} (hΦ0 : ∀ x y, ¬ InGrid W H x y → Φ x y = 0)
    (hΦ : ∀ x y, InGrid W H x y → (B W x : ℝ) < Φ x y →
      3 < dxx Φ x y + (⌈dyy Φ x y⌉ : ℝ)) :
    ∀ x y, Φ x y ≤ U x y := by
  -- off the grid both vanish; on the grid argue at a maximum of Φ - U
  have hgrid : ∀ x y, InGrid W H x y → Φ x y ≤ U x y := by
    by_contra hcon
    push_neg at hcon
    obtain ⟨x1, y1, hg1, hlt1⟩ := hcon
    have hne : (gridFinset W H).Nonempty := ⟨(x1, y1), (mem_gridFinset W H x1 y1).2 hg1⟩
    obtain ⟨⟨x0, y0⟩, hp, hmax⟩ :=
      (gridFinset W H).exists_max_image (fun p => Φ p.1 p.2 - (U p.1 p.2 : ℝ)) hne
    have hmax' : ∀ a b, InGrid W H a b → Φ a b - (U a b : ℝ) ≤ Φ x0 y0 - (U x0 y0 : ℝ) :=
      fun a b h => hmax (a, b) ((mem_gridFinset W H a b).2 h)
    have hpg : InGrid W H x0 y0 := (mem_gridFinset W H x0 y0).1 hp
    have hM : 0 < Φ x0 y0 - (U x0 y0 : ℝ) := by
      have := hmax' x1 y1 hg1; linarith
    have key : ∀ a b, Φ a b - (U a b : ℝ) ≤ Φ x0 y0 - (U x0 y0 : ℝ) := by
      intro a b
      by_cases hq : InGrid W H a b
      · exact hmax' a b hq
      · rw [hΦ0 a b hq, hU.1 a b hq]; push_cast; linarith
    have k1 := key (x0 + 1) y0
    have k2 := key (x0 - 1) y0
    have k3 := key x0 (y0 + 1)
    have k4 := key x0 (y0 - 1)
    have hBp : (B W x0 : ℝ) < Φ x0 y0 := by
      have := hUB x0 y0 hpg
      have : (B W x0 : ℝ) ≤ (U x0 y0 : ℝ) := by exact_mod_cast this
      linarith
    have hh := hΦ x0 y0 hpg hBp
    have hc : ⌈dyy Φ x0 y0⌉ ≤ U x0 (y0 + 1) + U x0 (y0 - 1) - 2 * U x0 y0 := by
      apply Int.ceil_le.mpr
      unfold dyy; push_cast; linarith
    have hc' : (⌈dyy Φ x0 y0⌉ : ℝ) ≤ ((U x0 (y0 + 1) + U x0 (y0 - 1) - 2 * U x0 y0 : ℤ) : ℝ) := by
      exact_mod_cast hc
    have hl : ((lap U x0 y0 : ℤ) : ℝ) ≤ 3 := by exact_mod_cast hU.2 x0 y0 hpg
    unfold lap at hl
    unfold dxx at hh
    push_cast at hc' hl
    linarith
  intro x y
  by_cases hg : InGrid W H x y
  · exact hgrid x y hg
  · rw [hΦ0 x y hg, hU.1 x y hg]; simp

end SandpileL8.Grid
