import SandpileL8.Tree
import SandpileL8.Construction
import SandpileL8.SeamCurve
import SandpileL8.XSign
import SandpileL8.Checker.RENotation

/-!
# L8: the closed-form τ data satisfy the hypotheses of the Phase C seam theorems (witnesses, "W")

Each Phase C seam theorem is a uniqueness statement over candidate data. Here the closed-form τ model is shown to
satisfy each hypothesis list, and each theorem is applied to it (`*_applies`), so Lean checks that the hypothesis
lists match. This shows the theorems are not vacuous and that the τ model is a solution. It does not show that the
closed-form moments are integrals of a limit curve (input E1, see STATUS.md), nor that the sandpile seam obeys the
laws (the physics input).
-/

namespace SandpileL8

/-! ## Interval law (H1) -/

/-- Closed-form interval moments at ratio `r`. -/
noncomputable def A1c (r : ℝ) : ℝ := tau / (tau + r)
noncomputable def Vc (r : ℝ) : ℝ := r * (tau ^ 2 - 1) / (2 * (tau + r) ^ 2)
noncomputable def σc (r : ℝ) : ℝ := tau ^ 2 * (r + tau + 1) / ((r + tau) * (tau ^ 2 + tau + 1))

theorem tau_pos : 0 < tau := lt_trans zero_lt_one one_lt_tau

theorem law_c {r : ℝ} (hr : 0 < r) : r * A1c r ^ 2 - (1 - A1c r) ^ 2 / r = 2 * Vc r := by
  have ht := tau_pos
  unfold A1c Vc
  field_simp
  ring

theorem A1c_mem {r : ℝ} (hr : 0 < r) : 0 < A1c r ∧ A1c r < 1 := by
  have ht := tau_pos
  unfold A1c; exact ⟨by positivity, by rw [div_lt_one (by positivity)]; linarith⟩

theorem Vc_nonneg {r : ℝ} (hr : 0 < r) : 0 ≤ Vc r := by
  have ht := one_lt_tau
  unfold Vc; apply div_nonneg (mul_nonneg hr.le (by nlinarith)) (by positivity)

theorem σc_mem {r : ℝ} (hr : 0 < r) : 0 ≤ σc r ∧ σc r ≤ 1 := by
  have ht := one_lt_tau
  unfold σc
  refine ⟨by positivity, ?_⟩
  rw [div_le_one (by positivity)]; nlinarith

/-- **`law_param` applied to the closed form**: its `t` is `τ`. -/
theorem law_param_applies {r : ℝ} (hr : 0 < r) : r * A1c r / (1 - A1c r) = tau := by
  have ht := tau_pos
  have h := (A1c_mem hr).2
  unfold A1c; field_simp

/-! ## Node law -/

theorem hm1_c {r : ℝ} (hr : 0 < r) :
    A1c r = r / (1 + r) * σc r * A1c (1 + r) + 1 / (1 + r) * (σc r + (1 - σc r) * A1c (r / (1 + r))) := by
  have ht := tau_pos
  unfold A1c σc
  field_simp
  ring

/-! ### The second-moment node identity, by the kernel checker

`hm2_c` is a rational identity in `r` and `τ` that needs the cubic. A direct `field_simp; ring` proof peaks at
about 13 GB of memory, so it is checked instead by the reflective checker (`Checker/`): with `r = w/(1-w)`,
`w ∈ (0,1)`, the difference is reified, its numerator in `Z[σ][w]` is the zero polynomial (`P2.isZeroP`, exact,
reduction modulo the cubic built in), and every divisor has a certified constant sign on the open box. -/

open Checker in
def zeroChk (e : RE) : Bool :=
  (RE.divs e).all (dsgn 8 false false true true) && P2.isZeroP (RE.norm e).1

open Checker in
theorem zeroChk_sound {e : RE} (h : zeroChk e = true) {w : ℝ} (hw0 : 0 < w) (hw1 : w < 1) :
    RE.eval 0 w e = 0 := by
  unfold zeroChk at h
  rw [Bool.and_eq_true, List.all_eq_true] at h
  obtain ⟨hd, hz⟩ := h
  obtain ⟨-, he⟩ := RE.norm_sound 0 w e (fun d hd' => dsgn_sound (hd d hd') le_rfl zero_le_one hw0.le hw1.le
    (by simp) (by simp) (fun _ => hw0.ne') (fun _ => hw1.ne))
  rw [he, P2.isZeroP_sound _ hz 0 w, zero_div]

open Checker in
def A1cR (r : RE) : RE := RE.tau / (RE.tau + r)
open Checker in
def VcR (r : RE) : RE := r * (RE.tau ^ 2 - 1) / (2 * (RE.tau + r) ^ 2)
open Checker in
def σcR (r : RE) : RE := RE.tau ^ 2 * (r + RE.tau + 1) / ((r + RE.tau) * (RE.tau ^ 2 + RE.tau + 1))
open Checker in
def hm2R (r : RE) : RE :=
  VcR r + A1cR r ^ 2 - (r / (1 + r) * σcR r ^ 2 * (VcR (1 + r) + A1cR (1 + r) ^ 2)
      + 1 / (1 + r) * (σcR r ^ 2 + 2 * σcR r * (1 - σcR r) * A1cR (r / (1 + r))
        + (1 - σcR r) ^ 2 * (VcR (r / (1 + r)) + A1cR (r / (1 + r)) ^ 2)))
open Checker in
def rW : RE := RE.w / (1 - RE.w)

set_option maxRecDepth 100000 in
theorem hm2_chk : zeroChk (hm2R rW) = true := by decide +kernel

set_option maxRecDepth 100000 in
/-- Mutant: with `σ` replaced by `1/2` the identity check computes `false`. -/
theorem hm2_mut : zeroChk (VcR rW + A1cR rW ^ 2 - (rW / (1 + rW) * (1 / 2) ^ 2 * (VcR (1 + rW) + A1cR (1 + rW) ^ 2)
    + 1 / (1 + rW) * ((1 / 2) ^ 2 + 2 * (1 / 2) * (1 - 1 / 2) * A1cR (rW / (1 + rW))
      + (1 - 1 / 2) ^ 2 * (VcR (rW / (1 + rW)) + A1cR (rW / (1 + rW)) ^ 2)))) = false := by decide +kernel

theorem hm2_c {r : ℝ} (hr : 0 < r) :
    Vc r + A1c r ^ 2 = r / (1 + r) * σc r ^ 2 * (Vc (1 + r) + A1c (1 + r) ^ 2)
      + 1 / (1 + r) * (σc r ^ 2 + 2 * σc r * (1 - σc r) * A1c (r / (1 + r))
        + (1 - σc r) ^ 2 * (Vc (r / (1 + r)) + A1c (r / (1 + r)) ^ 2)) := by
  obtain ⟨w, hw⟩ : ∃ w : ℝ, w = r / (1 + r) := ⟨_, rfl⟩
  have hw0 : 0 < w := by rw [hw]; positivity
  have hw1 : w < 1 := by rw [hw, div_lt_one (by linarith)]; linarith
  have hrw : w / (1 - w) = r := by rw [hw]; field_simp
  have h := zeroChk_sound hm2_chk hw0 hw1
  have ev : ∀ x : Checker.RE, Checker.RE.eval 0 w (A1cR x) = A1c (Checker.RE.eval 0 w x) ∧
      Checker.RE.eval 0 w (VcR x) = Vc (Checker.RE.eval 0 w x) ∧
      Checker.RE.eval 0 w (σcR x) = σc (Checker.RE.eval 0 w x) := fun x => by
    refine ⟨?_, ?_, ?_⟩ <;> simp [A1cR, A1c, VcR, Vc, σcR, σc]
  have er : Checker.RE.eval 0 w rW = r := by simp [rW, hrw]
  simp only [hm2R, Checker.RE.eval_sub', Checker.RE.eval_add', Checker.RE.eval_mul', Checker.RE.eval_div',
    Checker.RE.eval_pow', (ev _).1, (ev _).2.1, (ev _).2.2, er, Checker.RE.eval_one', Checker.RE.eval_ofNat'] at h
  linarith

/-! ## `node_equation` applied to the closed form (`tL = tR = τ`, `σ = σc r`) -/

theorem a1L_tau (r : ℝ) : a1L r tau = A1c (1 + r) := by unfold a1L A1c; ring_nf

theorem a1R_tau {r : ℝ} (hr : 0 < r) : a1R r tau = A1c (r / (1 + r)) := by
  have ht := tau_pos
  unfold a1R A1c; field_simp

theorem m2L_tau (r : ℝ) : m2L r tau = Vc (1 + r) + A1c (1 + r) ^ 2 := by
  unfold m2L a1L Vc A1c; ring_nf

theorem m2R_tau {r : ℝ} (hr : 0 < r) : m2R r tau = Vc (r / (1 + r)) + A1c (r / (1 + r)) ^ 2 := by
  have ht := tau_pos
  unfold m2R a1R Vc A1c; field_simp; ring

theorem nodeP1_c {r : ℝ} (hr : 0 < r) : nodeP1 r tau tau (σc r) = A1c r := by
  rw [hm1_c hr]; unfold nodeP1; rw [a1L_tau, a1R_tau hr]

theorem nodeP2_c {r : ℝ} (hr : 0 < r) : nodeP2 r tau tau (σc r) = Vc r + A1c r ^ 2 := by
  rw [hm2_c hr]; unfold nodeP2; rw [m2L_tau, m2R_tau hr, a1R_tau hr]

/-- The closed form satisfies `node_equation`'s hypotheses. -/
theorem node_equation_hyps {r : ℝ} (hr : 0 < r) :
    1 ≤ tau ∧ 0 ≤ σc r ∧ σc r ≤ 1 ∧
    r * nodeP1 r tau tau (σc r) ^ 2 - (1 - nodeP1 r tau tau (σc r)) ^ 2 / r
      = 2 * (nodeP2 r tau tau (σc r) - nodeP1 r tau tau (σc r) ^ 2) := by
  refine ⟨one_lt_tau.le, (σc_mem hr).1, (σc_mem hr).2, ?_⟩
  rw [nodeP1_c hr, nodeP2_c hr, law_c hr]; ring

/-- **`node_equation` applied to the closed form.** -/
theorem node_equation_applies {r : ℝ} (hr : 0 < r) :
    σc r = nodeN r tau tau / nodeE r tau tau ∧
      r * nodeP1 r tau tau (σc r) / (1 - nodeP1 r tau tau (σc r)) = F tau tau := by
  obtain ⟨h1, h2, h3, h4⟩ := node_equation_hyps hr
  exact node_equation hr h1 h1 h2 h3 h4

/-! ## `tree_unique` and `tree_of_intervals` applied to the closed form -/

/-- **`tree_unique` applied**: the constant `τ` tree satisfies its hypotheses. -/
theorem tree_unique_applies {ι : Type*} (L R : ι → ι) : ∀ i : ι, (fun _ : ι => tau) i = tau :=
  tree_unique L R (fun _ => tau) (fun _ => one_lt_tau.le) (fun _ => F_tau.symm)

/-- The Calkin-Wilf tree of ratios from a root `r0`: `L p = false :: p` (ratio `1 + r`), `R p = true :: p`
(ratio `r/(1+r)`). -/
noncomputable def cwR (r0 : ℝ) : List Bool → ℝ
  | [] => r0
  | b :: p => if b then cwR r0 p / (1 + cwR r0 p) else 1 + cwR r0 p

theorem cwR_pos {r0 : ℝ} (h : 0 < r0) : ∀ p, 0 < cwR r0 p
  | [] => h
  | b :: p => by
    have := cwR_pos h p
    cases b <;> simp only [cwR, Bool.false_eq_true, if_false, if_true] <;> positivity

/-- **`tree_of_intervals` applied to the closed form** on the Calkin-Wilf tree from any root `r0 > 0`: all of its
hypotheses (law, ranges, mediant moment additivity) hold for `A1c`, `Vc`, `σc`. -/
theorem tree_of_intervals_applies {r0 : ℝ} (h0 : 0 < r0) : ∀ p : List Bool,
    A1c (cwR r0 p) = tau / (tau + cwR r0 p) ∧ Vc (cwR r0 p) = cwR r0 p * (tau ^ 2 - 1) / (2 * (tau + cwR r0 p) ^ 2) ∧
      σc (cwR r0 p) = tau ^ 2 * (cwR r0 p + tau + 1) / ((cwR r0 p + tau) * (tau ^ 2 + tau + 1)) :=
  tree_of_intervals (fun p => false :: p) (fun p => true :: p) (cwR r0) (fun p => A1c (cwR r0 p))
    (fun p => Vc (cwR r0 p)) (fun p => σc (cwR r0 p)) (cwR_pos h0) (fun _ => rfl) (fun _ => rfl)
    (fun p => A1c_mem (cwR_pos h0 p)) (fun p => Vc_nonneg (cwR_pos h0 p)) (fun p => σc_mem (cwR_pos h0 p))
    (fun p => law_c (cwR_pos h0 p)) (fun p => hm1_c (cwR_pos h0 p)) (fun p => hm2_c (cwR_pos h0 p))

/-! ## Wall laws -/

theorem lam_K : lam = tau ^ 2 / (tau ^ 2 + tau + 1) := lam_eq

theorem a1W_lam : a1W lam = tau * (1 - lam) := by
  have ht := tau_pos
  rw [lam_K]; unfold a1W; field_simp; ring

theorem a2W_lam : a2W lam = (tau ^ 2 - 1) * (1 - lam ^ 2) / 2 := by
  have ht := tau_pos
  rw [lam_K, ← sub_eq_zero]
  have key : a2W (tau ^ 2 / (tau ^ 2 + tau + 1)) - (tau ^ 2 - 1) * (1 - (tau ^ 2 / (tau ^ 2 + tau + 1)) ^ 2) / 2
      = -(tau * (tau + 1)) * (2 * tau ^ 3 - tau ^ 2 - 3 * tau - 2) / (2 * (tau ^ 2 + tau + 1) ^ 2) := by
    unfold a2W; field_simp; ring
  rw [key, tau_root']; simp

/-- The closed-form X-mode wall data: `X_n = X0 λ^n`, `ell ≡ λ`, `I_n = τ X_n`, `J_n = (I_n² - X_n²)/2`. -/
noncomputable def Xw (n : ℕ) : ℝ := X0c * lam ^ n
noncomputable def Iw (n : ℕ) : ℝ := tau * Xw n
noncomputable def Jw (n : ℕ) : ℝ := (Iw n ^ 2 - Xw n ^ 2) / 2

theorem X0c_pos : 0 < X0c := by unfold X0c; have := tau_pos; positivity
theorem lam_pos' : 0 < lam ∧ lam < 1 := by have := lam_mem; constructor <;> linarith

/-- The closed form satisfies every hypothesis of `wall_recursion` / `levels_eq_lam` / `IX_eq_tau`. -/
theorem wall_hyps :
    (∀ n, 0 < Xw n) ∧ (∀ n : ℕ, 0 ≤ (fun _ : ℕ => lam) n ∧ (fun _ : ℕ => lam) n ≤ 1) ∧
    (∀ n, Xw (n + 1) = (fun _ : ℕ => lam) n * Xw n) ∧
    (∀ n, Iw n = Iw (n + 1) + Xw n * a1W ((fun _ : ℕ => lam) n)) ∧
    (∀ n, Jw n = Jw (n + 1) + Xw n ^ 2 * a2W ((fun _ : ℕ => lam) n)) ∧
    (∀ n, Jw n = (Iw n ^ 2 - Xw n ^ 2) / 2) := by
  obtain ⟨l0, l1⟩ := lam_pos'
  have hX := X0c_pos
  refine ⟨fun n => by unfold Xw; positivity, fun _ => ⟨l0.le, l1.le⟩, fun n => by unfold Xw; ring,
    fun n => ?_, fun n => ?_, fun _ => rfl⟩
  · simp only [Iw, Xw, a1W_lam]; ring
  · simp only [Jw, Iw, Xw, a2W_lam]; ring

/-- **`levels_eq_lam` and `IX_eq_tau` applied to the closed form.** -/
theorem wall_applies : 7 * lam ^ 3 - 10 * lam ^ 2 + 11 * lam - 4 = 0 ∧ ∀ n, Iw n = tau * Xw n := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := wall_hyps
  exact ⟨(levels_eq_lam Xw Iw Jw (fun _ => lam) h1 h2 h3 h4 h5 h6 0).2,
    IX_eq_tau Xw Iw Jw (fun _ => lam) h1 h2 h3 h4 h5 h6⟩

/-! ## Cross wall, Y mode, and the composed switch ratio from the walls -/

theorem IY_c : tau * ((1 - X0c) / tau) = 1 - X0c := by have := tau_pos; field_simp

theorem centre_hyps : (Xw 0 + (1 - X0c)) / 2 = 1 / 2 ∧ (Iw 0 - (1 - X0c) / tau) / 2 = 1 / 2 := by
  have ht := tau_pos
  refine ⟨by simp [Xw], ?_⟩
  simp only [Iw, Xw, pow_zero, mul_one]
  unfold X0c; field_simp; ring

/-- **`switch_ratio_of_walls` applied to the closed form** (all hypotheses discharged). -/
theorem switch_ratio_of_walls_applies :
    (Xw 0 - (1 - X0c)) / 2 = beta ∧ (Iw 0 + (1 - X0c) / tau) / 2 = hcap ∧
      2 * ((Iw 0 + (1 - X0c) / tau) / 2) = ratio ∧
      13 * ratio ^ 3 + 23 * ratio ^ 2 - 21 * ratio - 47 = 0 ∧ (1.3627941 : ℝ) < ratio ∧ ratio < 1.3627942 := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := wall_hyps
  have ht := tau_pos
  exact switch_ratio_of_walls Xw Iw Jw (fun _ => lam) h1 h2 h3 h4 h5 h6
    (by simp only [Iw, Xw, pow_zero, mul_one]; field_simp; ring) centre_hyps.1 centre_hyps.2

/-- **`cross_wall_IY` applied**: `I_X = τ X` and the cross wall give `τ I_Y = Y` for the closed form. -/
theorem cross_wall_IY_applies : tau * ((1 - X0c) / tau) = 1 - X0c := by
  have ht := tau_pos
  exact cross_wall_IY X0c_pos rfl (by field_simp; ring)

theorem mu_pos' : 0 < mu ∧ mu < 1 := by
  have ht := one_lt_tau
  rw [mu_eq_inv]; exact ⟨by positivity, by rw [div_lt_one (by positivity)]; nlinarith⟩

/-- **`mu_of_cross` applied to the closed form** (`Y_1 = μ Y_0`, `I = Y/τ`): its conclusion `m = μ` is consistent. -/
theorem mu_of_cross_applies : mu = mu := by
  have ht := tau_pos
  have hY : 0 < 1 - X0c := by
    unfold X0c; have := one_lt_tau; rw [sub_pos, div_lt_one (by positivity)]; nlinarith
  refine mu_of_cross (Y0 := 1 - X0c) (Y1 := mu * (1 - X0c)) (I0 := (1 - X0c) / tau)
    (I1 := mu * (1 - X0c) / tau) hY rfl ?_ (by field_simp) (by field_simp)
  rw [mu_eq_inv]; field_simp; ring

/-! ## Centre -/

/-- **`centre_wall` applied**: with `Ixi = h`, `Seta = β`, `Sxi = Ieta = 1/2`, the two c = 0 wall laws hold for
`R = (h² - 1/4)/2`. -/
theorem centre_wall_applies : hcap ^ 2 + beta ^ 2 = 1 / 2 :=
  centre_wall (R := (hcap ^ 2 - (1 / 2) ^ 2) / 2) (Sxi := 1 / 2) (Ieta := 1 / 2) (by ring)
    (by have := h_sq_add_beta_sq; linarith) rfl rfl

end SandpileL8
