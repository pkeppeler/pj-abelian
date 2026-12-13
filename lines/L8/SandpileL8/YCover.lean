import SandpileL8.YT.Piece0
import SandpileL8.YT.Piece21
import SandpileL8.YT.Piece23
import SandpileL8.YT.Piece25
import SandpileL8.YT.Piece27
import SandpileL8.YT.Piece29
import SandpileL8.YT.Piece31
import SandpileL8.YT.Piece33
import SandpileL8.YT.Piece35

/-!
# Covering: every real parameter lies on one of the 9 pieces of `ystrict_proof.py`

For `r > 0`, `0 < q < 1` with `RealParam r q` (`Q = rho0 tau^(2j)`, L10 Thm 4), and `s = r/(1+r)`: `q` is `Qn/Qd(s, w)`
of the piece for `j` (band 0 for `j ≤ -4`, the last band for `j ≥ 4`, the curve pieces for `j = -3, ..., 3`), with `w`
in that piece's domain (`cover`). Per piece, one kernel check (`cover*_ok`): the boundary curve `g(s) = gN/gD` satisfies
`Q(s, g) = rho0 tau^(2j)` (identity through `RE.norm`), `0 < g < 1`, and the piece's parametrisation is `w g`
(band 0), `(1-w) g + w` (last band) or `g` (curves). `Q` is strictly increasing in `q` (`Qf_lt`), which places `q`.
-/

namespace SandpileL8.YT

open SandpileL8.Checker SandpileL8.YTest SandpileL8.YSide P2

def rR : RE := RE.s / (1 - RE.s)

/-- The curve `g = gN/gD` is `w`-free and lies in `(0, 1)`. -/
def gOK (gN gD : P2) : Bool :=
  rowsLe 0 gN && rowsLe 0 gD &&
  ((posOpen gD && posOpen gN && posOpen (sub gD gN)) || (posOpen (neg gD) && posOpen (neg gN) && posOpen (sub gN gD)))

theorem ev_indep0 : ∀ (P : P2), rowsLe 0 P = true → ∀ s u v : ℝ, ev P s u = ev P s v
  | [], _, s, u, v => rfl
  | r :: rs, h, s, u, v => by
    simp only [rowsLe, List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at h
    have ih := ev_indep0 rs (by simpa [rowsLe] using h.2) s u v
    simp only [ev]
    rw [ih]
    rcases r with _ | ⟨c, _ | ⟨d, t⟩⟩
    · rfl
    · simp [evW]
    · simp at h

theorem gOK_indep {gN gD : P2} (h : gOK gN gD = true) (s u v : ℝ) :
    ev gN s u = ev gN s v ∧ ev gD s u = ev gD s v := by
  simp only [gOK, Bool.and_eq_true] at h
  exact ⟨ev_indep0 gN h.1.1 s u v, ev_indep0 gD h.1.2 s u v⟩

theorem gOK_sound {gN gD : P2} (h : gOK gN gD = true) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w)
    (hw1 : w < 1) : 0 < ev gN s w / ev gD s w ∧ ev gN s w / ev gD s w < 1 ∧ ev gD s w ≠ 0 := by
  simp only [gOK, Bool.and_eq_true, Bool.or_eq_true] at h
  obtain ⟨_, h⟩ := h
  have bx := fun {d} (h : posOpen d = true) => posOpen_sound h hs0 hs1 hw0 hw1
  rcases h with ⟨⟨h1, h2⟩, h3⟩ | ⟨⟨h1, h2⟩, h3⟩
  · have a := bx h1; have b := bx h2; have c := bx h3
    rw [ev_sub] at c
    exact ⟨div_pos b a, (div_lt_one a).2 (by linarith), a.ne'⟩
  · have a := bx h1; have b := bx h2; have c := bx h3
    rw [ev_neg] at a b
    rw [ev_sub] at c
    exact ⟨div_pos_of_neg_of_neg (by linarith) (by linarith), (div_lt_one_of_neg (by linarith)).2 (by linarith),
      by linarith⟩

/-- `Q` is strictly increasing in `q` on `(0, 1)`. -/
theorem Qf_lt {r q1 q2 : ℝ} (hr : 0 < r) (h1 : 0 < q1) (h2 : q2 < 1) (h : q1 < q2) :
    Qf tau r (q1 / (1 - q1)) < Qf tau r (q2 / (1 - q2)) := by
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  unfold Qf
  have hc : 0 < (r + tau) / (r * tau + 1) := by positivity
  rw [mul_div_assoc, mul_div_assoc]
  apply mul_lt_mul_of_pos_right _ hc
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem Qf_inj {r q1 q2 : ℝ} (hr : 0 < r) (h1 : 0 < q1) (h1' : q1 < 1) (h2 : 0 < q2) (h2' : q2 < 1)
    (h : Qf tau r (q1 / (1 - q1)) = Qf tau r (q2 / (1 - q2))) : q1 = q2 := by
  rcases lt_trichotomy q1 q2 with c | c | c
  · exact absurd h (Qf_lt hr h1 h2' c).ne
  · exact c
  · exact absurd h (Qf_lt hr h2 h1' c).ne'

def gN0 : P2 := [[], [⟨0, -128, 64⟩], [⟨256, 640, -128⟩], [⟨-128, -544, 240⟩], [⟨256, 320, -96⟩]]
def gD0 : P2 := [[], [⟨1808, 1788, 854⟩], [⟨3848, 4254, 1339⟩], [⟨-216, -490, 295⟩], [⟨-432, -468, -434⟩]]
/-- `Q(s, g0(s)) = rho0 tau^(-6)`. -/
def eQ0 : RE := RE.lit gN0 gD0 / (1 - RE.lit gN0 gD0) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) / RE.tau ^ 6
theorem cover0_ok : (stepOK eQ0 [] (const QS.one) && gOK gN0 gD0 &&
    isZeroP (sub (mul Qn0 gD0) (mul (mul varW gN0) Qd0))) = true := by decide +kernel

def gN21 : P2 := [[⟨66768, 69900, 28670⟩], [⟨47912, 49494, 20615⟩]]
def gD21 : P2 := [[⟨66768, 71948, 29694⟩], [⟨52008, 49494, 19591⟩]]
/-- `Q(s, g21(s)) = rho0 tau^(8)`. -/
def eQ21 : RE := RE.lit gN21 gD21 / (1 - RE.lit gN21 gD21) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) * RE.tau ^ 8
theorem cover21_ok : (stepOK eQ21 [] (const QS.one) && gOK gN21 gD21 &&
    isZeroP (sub (mul Qn21 gD21) (mul (add (mul (sub (const QS.one) varW) gN21) (mul varW gD21)) Qd21))) = true := by decide +kernel

def gN23 : P2 := [[], [⟨0, -128, 64⟩], [⟨256, 640, -128⟩], [⟨-128, -544, 240⟩], [⟨256, 320, -96⟩]]
def gD23 : P2 := [[], [⟨1808, 1788, 854⟩], [⟨3848, 4254, 1339⟩], [⟨-216, -490, 295⟩], [⟨-432, -468, -434⟩]]
/-- `Q(s, g23(s)) = rho0 tau^(-6)`. -/
def eQ23 : RE := RE.lit gN23 gD23 / (1 - RE.lit gN23 gD23) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) / RE.tau ^ 6
theorem cover23_ok : (stepOK eQ23 [] (const QS.one) && gOK gN23 gD23 &&
    isZeroP (sub (mul Qn23 gD23) (mul (gN23) Qd23))) = true := by decide +kernel

def gN25 : P2 := [[], [⟨0, -32, 16⟩], [⟨64, 224, -64⟩], [⟨-160, -408, 132⟩], [⟨160, 264, -92⟩]]
def gD25 : P2 := [[], [⟨144, 124, 86⟩], [⟨104, 246, -89⟩], [⟨-320, -560, 136⟩], [⟨232, 342, -105⟩]]
/-- `Q(s, g25(s)) = rho0 tau^(-4)`. -/
def eQ25 : RE := RE.lit gN25 gD25 / (1 - RE.lit gN25 gD25) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) / RE.tau ^ 4
theorem cover25_ok : (stepOK eQ25 [] (const QS.one) && gOK gN25 gD25 &&
    isZeroP (sub (mul Qn25 gD25) (mul (gN25) Qd25))) = true := by decide +kernel

def gN27 : P2 := [[⟨16032, 16600, 6876⟩], [⟨32, 632, -20⟩], [⟨-13240, -15474, -5677⟩], [⟨0, 3072, 512⟩], [⟨5864, 2406, 1327⟩], [⟨-2384, -492, -302⟩]]
def gD27 : P2 := [[⟨120272, 125132, 51550⟩], [⟨-116824, -120778, -49993⟩], [⟨-19760, -23156, -8898⟩], [⟨52552, 59214, 23859⟩], [⟨-15728, -21348, -8858⟩], [⟨-192, 2352, 1144⟩]]
/-- `Q(s, g27(s)) = rho0 tau^(-2)`. -/
def eQ27 : RE := RE.lit gN27 gD27 / (1 - RE.lit gN27 gD27) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) / RE.tau ^ 2
theorem cover27_ok : (stepOK eQ27 [] (const QS.one) && gOK gN27 gD27 &&
    isZeroP (sub (mul Qn27 gD27) (mul (gN27) Qd27))) = true := by decide +kernel

def gN29 : P2 := [[⟨16, 12, -2⟩], [⟨-24, -10, 7⟩]]
def gD29 : P2 := [[⟨16, 20, 2⟩], [⟨-8, -10, 3⟩]]
/-- `Q(s, g29(s)) = rho0 tau^(0)`. -/
def eQ29 : RE := RE.lit gN29 gD29 / (1 - RE.lit gN29 gD29) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) * RE.tau ^ 0
theorem cover29_ok : (stepOK eQ29 [] (const QS.one) && gOK gN29 gD29 &&
    isZeroP (sub (mul Qn29 gD29) (mul (gN29) Qd29))) = true := by decide +kernel

def gN31 : P2 := [[⟨80, 44, 14⟩], [⟨-24, 38, 15⟩]]
def gD31 : P2 := [[⟨80, 76, 30⟩], [⟨40, 38, -1⟩]]
/-- `Q(s, g31(s)) = rho0 tau^(2)`. -/
def eQ31 : RE := RE.lit gN31 gD31 / (1 - RE.lit gN31 gD31) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) * RE.tau ^ 2
theorem cover31_ok : (stepOK eQ31 [] (const QS.one) && gOK gN31 gD31 &&
    isZeroP (sub (mul Qn31 gD31) (mul (gN31) Qd31))) = true := by decide +kernel

def gN33 : P2 := [[⟨464, 460, 222⟩], [⟨424, 438, 119⟩]]
def gD33 : P2 := [[⟨464, 588, 286⟩], [⟨680, 438, 55⟩]]
/-- `Q(s, g33(s)) = rho0 tau^(4)`. -/
def eQ33 : RE := RE.lit gN33 gD33 / (1 - RE.lit gN33 gD33) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) * RE.tau ^ 4
theorem cover33_ok : (stepOK eQ33 [] (const QS.one) && gOK gN33 gD33 &&
    isZeroP (sub (mul Qn33 gD33) (mul (gN33) Qd33))) = true := by decide +kernel

def gN35 : P2 := [[⟨5456, 5868, 2478⟩], [⟨4456, 4294, 1695⟩]]
def gD35 : P2 := [[⟨5456, 6380, 2734⟩], [⟨5480, 4294, 1439⟩]]
/-- `Q(s, g35(s)) = rho0 tau^(6)`. -/
def eQ35 : RE := RE.lit gN35 gD35 / (1 - RE.lit gN35 gD35) * (rR + RE.tau) / (rR * RE.tau + 1) - (2 + RE.tau - RE.tau ^ 2) * RE.tau ^ 6
theorem cover35_ok : (stepOK eQ35 [] (const QS.one) && gOK gN35 gD35 &&
    isZeroP (sub (mul Qn35 gD35) (mul (gN35) Qd35))) = true := by decide +kernel


/-- The boundary curve of piece 0. -/
noncomputable def G0 (s : ℝ) : ℝ := ev gN0 s (1 / 2) / ev gD0 s (1 / 2)

/-- Piece 0: the curve `g0(s) = gN0/gD0` has `Q = rho0 tau^(-6)`, lies in `(0,1)`, and the piece's `q = Qn0/Qd0` is
`w * g0(s)`. -/
theorem piece0_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G0 s ∧ G0 s < 1 ∧ Qf tau (s / (1 - s)) (G0 s / (1 - G0 s)) = rho0 * tau ^ (2 * (-3 : ℤ)) := by
  have h := cover0_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ0, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (-3 : ℤ)) = -((6 : ℕ) : ℤ) by norm_num, zpow_neg, zpow_natCast]
  unfold Qf G0
  linear_combination e

theorem piece0_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : true = true → w ≠ 0) (f1 : true = true → w ≠ 1) :
    ev Qn0 s w / ev Qd0 s w = w * G0 s := by
  have h := cover0_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece0_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD0 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G0
  field_simp
  linear_combination z

/-- The boundary curve of piece 21. -/
noncomputable def G21 (s : ℝ) : ℝ := ev gN21 s (1 / 2) / ev gD21 s (1 / 2)

/-- Piece 21: the curve `g21(s) = gN21/gD21` has `Q = rho0 tau^(8)`, lies in `(0,1)`, and the piece's `q = Qn21/Qd21` is
`(1 - w) * g21(s) + w`. -/
theorem piece21_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G21 s ∧ G21 s < 1 ∧ Qf tau (s / (1 - s)) (G21 s / (1 - G21 s)) = rho0 * tau ^ (2 * (4 : ℤ)) := by
  have h := cover21_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ21, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (4 : ℤ)) = ((8 : ℕ) : ℤ) by norm_num, zpow_natCast]
  unfold Qf G21
  linear_combination e

theorem piece21_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : true = true → w ≠ 1) :
    ev Qn21 s w / ev Qd21 s w = (1 - w) * G21 s + w := by
  have h := cover21_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece21_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD21 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G21
  field_simp
  linear_combination z

/-- The boundary curve of piece 23. -/
noncomputable def G23 (s : ℝ) : ℝ := ev gN23 s (1 / 2) / ev gD23 s (1 / 2)

/-- Piece 23: the curve `g23(s) = gN23/gD23` has `Q = rho0 tau^(-6)`, lies in `(0,1)`, and the piece's `q = Qn23/Qd23` is
`g23(s)`. -/
theorem piece23_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G23 s ∧ G23 s < 1 ∧ Qf tau (s / (1 - s)) (G23 s / (1 - G23 s)) = rho0 * tau ^ (2 * (-3 : ℤ)) := by
  have h := cover23_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ23, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (-3 : ℤ)) = -((6 : ℕ) : ℤ) by norm_num, zpow_neg, zpow_natCast]
  unfold Qf G23
  linear_combination e

theorem piece23_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn23 s w / ev Qd23 s w = G23 s := by
  have h := cover23_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece23_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD23 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G23
  field_simp
  linear_combination z

/-- The boundary curve of piece 25. -/
noncomputable def G25 (s : ℝ) : ℝ := ev gN25 s (1 / 2) / ev gD25 s (1 / 2)

/-- Piece 25: the curve `g25(s) = gN25/gD25` has `Q = rho0 tau^(-4)`, lies in `(0,1)`, and the piece's `q = Qn25/Qd25` is
`g25(s)`. -/
theorem piece25_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G25 s ∧ G25 s < 1 ∧ Qf tau (s / (1 - s)) (G25 s / (1 - G25 s)) = rho0 * tau ^ (2 * (-2 : ℤ)) := by
  have h := cover25_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ25, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (-2 : ℤ)) = -((4 : ℕ) : ℤ) by norm_num, zpow_neg, zpow_natCast]
  unfold Qf G25
  linear_combination e

theorem piece25_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn25 s w / ev Qd25 s w = G25 s := by
  have h := cover25_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece25_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD25 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G25
  field_simp
  linear_combination z

/-- The boundary curve of piece 27. -/
noncomputable def G27 (s : ℝ) : ℝ := ev gN27 s (1 / 2) / ev gD27 s (1 / 2)

/-- Piece 27: the curve `g27(s) = gN27/gD27` has `Q = rho0 tau^(-2)`, lies in `(0,1)`, and the piece's `q = Qn27/Qd27` is
`g27(s)`. -/
theorem piece27_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G27 s ∧ G27 s < 1 ∧ Qf tau (s / (1 - s)) (G27 s / (1 - G27 s)) = rho0 * tau ^ (2 * (-1 : ℤ)) := by
  have h := cover27_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ27, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (-1 : ℤ)) = -((2 : ℕ) : ℤ) by norm_num, zpow_neg, zpow_natCast]
  unfold Qf G27
  linear_combination e

theorem piece27_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn27 s w / ev Qd27 s w = G27 s := by
  have h := cover27_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece27_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD27 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G27
  field_simp
  linear_combination z

/-- The boundary curve of piece 29. -/
noncomputable def G29 (s : ℝ) : ℝ := ev gN29 s (1 / 2) / ev gD29 s (1 / 2)

/-- Piece 29: the curve `g29(s) = gN29/gD29` has `Q = rho0 tau^(0)`, lies in `(0,1)`, and the piece's `q = Qn29/Qd29` is
`g29(s)`. -/
theorem piece29_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G29 s ∧ G29 s < 1 ∧ Qf tau (s / (1 - s)) (G29 s / (1 - G29 s)) = rho0 * tau ^ (2 * (0 : ℤ)) := by
  have h := cover29_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ29, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (0 : ℤ)) = ((0 : ℕ) : ℤ) by norm_num, zpow_natCast]
  unfold Qf G29
  linear_combination e

theorem piece29_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn29 s w / ev Qd29 s w = G29 s := by
  have h := cover29_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece29_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD29 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G29
  field_simp
  linear_combination z

/-- The boundary curve of piece 31. -/
noncomputable def G31 (s : ℝ) : ℝ := ev gN31 s (1 / 2) / ev gD31 s (1 / 2)

/-- Piece 31: the curve `g31(s) = gN31/gD31` has `Q = rho0 tau^(2)`, lies in `(0,1)`, and the piece's `q = Qn31/Qd31` is
`g31(s)`. -/
theorem piece31_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G31 s ∧ G31 s < 1 ∧ Qf tau (s / (1 - s)) (G31 s / (1 - G31 s)) = rho0 * tau ^ (2 * (1 : ℤ)) := by
  have h := cover31_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ31, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (1 : ℤ)) = ((2 : ℕ) : ℤ) by norm_num, zpow_natCast]
  unfold Qf G31
  linear_combination e

theorem piece31_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn31 s w / ev Qd31 s w = G31 s := by
  have h := cover31_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece31_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD31 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G31
  field_simp
  linear_combination z

/-- The boundary curve of piece 33. -/
noncomputable def G33 (s : ℝ) : ℝ := ev gN33 s (1 / 2) / ev gD33 s (1 / 2)

/-- Piece 33: the curve `g33(s) = gN33/gD33` has `Q = rho0 tau^(4)`, lies in `(0,1)`, and the piece's `q = Qn33/Qd33` is
`g33(s)`. -/
theorem piece33_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G33 s ∧ G33 s < 1 ∧ Qf tau (s / (1 - s)) (G33 s / (1 - G33 s)) = rho0 * tau ^ (2 * (2 : ℤ)) := by
  have h := cover33_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ33, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (2 : ℤ)) = ((4 : ℕ) : ℤ) by norm_num, zpow_natCast]
  unfold Qf G33
  linear_combination e

theorem piece33_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn33 s w / ev Qd33 s w = G33 s := by
  have h := cover33_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece33_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD33 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G33
  field_simp
  linear_combination z

/-- The boundary curve of piece 35. -/
noncomputable def G35 (s : ℝ) : ℝ := ev gN35 s (1 / 2) / ev gD35 s (1 / 2)

/-- Piece 35: the curve `g35(s) = gN35/gD35` has `Q = rho0 tau^(6)`, lies in `(0,1)`, and the piece's `q = Qn35/Qd35` is
`g35(s)`. -/
theorem piece35_curve {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G35 s ∧ G35 s < 1 ∧ Qf tau (s / (1 - s)) (G35 s / (1 - G35 s)) = rho0 * tau ^ (2 * (3 : ℤ)) := by
  have h := cover35_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ35, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [show (2 * (3 : ℤ)) = ((6 : ℕ) : ℤ) by norm_num, zpow_natCast]
  unfold Qf G35
  linear_combination e

theorem piece35_param {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : false = true → w ≠ 0) (f1 : false = true → w ≠ 1) :
    ev Qn35 s w / ev Qd35 s w = G35 s := by
  have h := cover35_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece35_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD35 s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G35
  field_simp
  linear_combination z

/-- **Covering.** Every real parameter `(r, q)` (`RealParam`, L10 Thm 4) lies on one of the 9 pieces, with `s = r/(1+r)`
and `w` in the piece's domain (band 0: `0 < w < 1`; last band: `0 ≤ w < 1`; curves: `w = 0`). -/
theorem cover {r q : ℝ} (hr : 0 < r) (hq0 : 0 < q) (hq1 : q < 1) (h : RealParam r q) :
    (∃ w, 0 < w ∧ w < 1 ∧ q = ev Qn0 (r / (1 + r)) w / ev Qd0 (r / (1 + r)) w) ∨
    (∃ w, 0 ≤ w ∧ w < 1 ∧ q = ev Qn21 (r / (1 + r)) w / ev Qd21 (r / (1 + r)) w) ∨
    q = ev Qn23 (r / (1 + r)) 0 / ev Qd23 (r / (1 + r)) 0 ∨
    q = ev Qn25 (r / (1 + r)) 0 / ev Qd25 (r / (1 + r)) 0 ∨
    q = ev Qn27 (r / (1 + r)) 0 / ev Qd27 (r / (1 + r)) 0 ∨
    q = ev Qn29 (r / (1 + r)) 0 / ev Qd29 (r / (1 + r)) 0 ∨
    q = ev Qn31 (r / (1 + r)) 0 / ev Qd31 (r / (1 + r)) 0 ∨
    q = ev Qn33 (r / (1 + r)) 0 / ev Qd33 (r / (1 + r)) 0 ∨
    q = ev Qn35 (r / (1 + r)) 0 / ev Qd35 (r / (1 + r)) 0 := by
  have hs0 : 0 < r / (1 + r) := by positivity
  have hs1 : r / (1 + r) < 1 := by rw [div_lt_one (by linarith)]; linarith
  have hrs : r / (1 + r) / (1 - r / (1 + r)) = r := by field_simp
  have hr' : 0 < r / (1 + r) / (1 - r / (1 + r)) := by rw [hrs]; exact hr
  obtain ⟨j, hj⟩ := h
  rw [← hrs] at hj
  have ht : 1 < tau := one_lt_tau
  have hrho : 0 < rho0 := rho0_mem.2.2
  rcases le_or_gt j (-4) with hj4 | hj4
  · left
    obtain ⟨g0, g1, gQ⟩ := piece0_curve hs0 hs1
    have hlt : q < G0 (r / (1 + r)) := by
      by_contra hc; push_neg at hc
      rcases eq_or_lt_of_le hc with e | e
      · rw [e] at gQ
        have := hj.symm.trans gQ
        have := mul_left_cancel₀ hrho.ne' this
        have := zpow_right_injective₀ (by linarith : (0:ℝ) < tau) (by linarith : tau ≠ 1) this
        omega
      · have := Qf_lt hr' g0 hq1 e
        rw [hj, gQ] at this
        have := lt_of_mul_lt_mul_left this hrho.le
        have := (zpow_lt_zpow_iff_right₀ ht).1 this
        omega
    refine ⟨q / G0 (r / (1 + r)), div_pos hq0 g0, (div_lt_one g0).2 hlt, ?_⟩
    rw [piece0_param hs0 hs1 (div_pos hq0 g0).le ((div_lt_one g0).2 hlt).le (fun _ => (div_pos hq0 g0).ne')
      (fun _ => ((div_lt_one g0).2 hlt).ne)]
    field_simp
  rcases le_or_gt 4 j with hj4' | hj4'
  · right; left
    obtain ⟨g0, g1, gQ⟩ := piece21_curve hs0 hs1
    have hle : G21 (r / (1 + r)) ≤ q := by
      by_contra hc; push_neg at hc
      have := Qf_lt hr' hq0 g1 hc
      rw [hj, gQ] at this
      have := lt_of_mul_lt_mul_left this hrho.le
      have := (zpow_lt_zpow_iff_right₀ ht).1 this
      omega
    have hg1 : 0 < 1 - G21 (r / (1 + r)) := by linarith
    refine ⟨(q - G21 (r / (1 + r))) / (1 - G21 (r / (1 + r))), div_nonneg (by linarith) hg1.le,
      (div_lt_one hg1).2 (by linarith), ?_⟩
    rw [piece21_param hs0 hs1 (div_nonneg (by linarith) hg1.le) ((div_lt_one hg1).2 (by linarith)).le (by simp)
      (fun _ => ((div_lt_one hg1).2 (by linarith)).ne)]
    field_simp
    ring
  · right; right
    obtain ⟨a, b⟩ : -3 ≤ j ∧ j ≤ 3 := ⟨by omega, by omega⟩
    interval_cases j
    · -- j = -3: curve piece 23
      obtain ⟨g0, g1, gQ⟩ := piece23_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      left
      rw [piece23_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    · -- j = -2: curve piece 25
      obtain ⟨g0, g1, gQ⟩ := piece25_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      right; left
      rw [piece25_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    · -- j = -1: curve piece 27
      obtain ⟨g0, g1, gQ⟩ := piece27_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      right; right; left
      rw [piece27_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    · -- j = 0: curve piece 29
      obtain ⟨g0, g1, gQ⟩ := piece29_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      right; right; right; left
      rw [piece29_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    · -- j = 1: curve piece 31
      obtain ⟨g0, g1, gQ⟩ := piece31_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      right; right; right; right; left
      rw [piece31_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    · -- j = 2: curve piece 33
      obtain ⟨g0, g1, gQ⟩ := piece33_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      right; right; right; right; right; left
      rw [piece33_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    · -- j = 3: curve piece 35
      obtain ⟨g0, g1, gQ⟩ := piece35_curve hs0 hs1
      have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
      right; right; right; right; right; right
      rw [piece35_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]

end SandpileL8.YT
