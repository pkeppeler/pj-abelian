import L33Topology.Seam

/-!
# τ and L10 Theorem 2 (P side): re-proved from L8

**Re-proved from L8**, statements and proofs copied, L8 names kept, in `namespace L33.Contact`:
* from `lines/L8/SandpileL8/Algebra.lean`: `pT`, `pT_neg_of_le_one`, `pT_sub`, `pT_factor_pos`, `pT_mono`,
  `pT_strictMono`, `one_lt_of_pT_eq_zero`, `tau_existsUnique`, `tau`, `tau_root`, `tau_root'`, `tau_unique`,
  `one_lt_tau`, `lt_tau_of`, `tau_lt_of`, `tau_mem` (`1.7148059167 < τ < 1.7148059168`, by `norm_num` on the cubic);
* from `lines/L8/SandpileL8/Contact.lean`: the contact formula `zPx`, `zPy`, the coefficients `cx`, `cy`, `ex`, `ey`,
  `zPx_lin`, `zPy_lin`, `D2`, `cT`, `lamP`, the eight identities `E_*` with their closed forms `E_*_eq`,
  `contact_defects`, and **`contact_triangle_tau`** (L10 Theorem 2, P side: at `t = τ` every contact triangle is
  `T(r)` scaled by `c Λ_P = cT τ r · lamP τ r dX dY`).

`sX`, `sY` are `L33.Seam.sX`, `L33.Seam.sY` (re-proved from L8 `SeamCurve.lean`). Changes from L8 are listed at the
place they occur (lint and Mathlib renames only).
-/

set_option linter.unusedSimpArgs false

namespace L33.Contact

open L33.Seam

/-- `p(t) = 2t^3 - t^2 - 3t - 2`. -/
def pT (t : ℝ) : ℝ := 2 * t ^ 3 - t ^ 2 - 3 * t - 2

lemma pT_neg_of_le_one {t : ℝ} (ht : t ≤ 1) : pT t < 0 := by
  have hs : 0 ≤ 1 - t := by linarith
  -- with s = 1 - t:  -p = 2 s (s - 3/2)^2 + (s - 7/4)^2 + 15/16
  have key : pT t = -(2 * (1 - t) * (1 - t - 3 / 2) ^ 2 + (1 - t - 7 / 4) ^ 2 + 15 / 16) := by
    unfold pT; ring
  have h1 : 0 ≤ 2 * (1 - t) * (1 - t - 3 / 2) ^ 2 :=
    mul_nonneg (mul_nonneg (by norm_num) hs) (sq_nonneg _)
  have h2 : 0 ≤ (1 - t - 7 / 4) ^ 2 := sq_nonneg _
  rw [key]; linarith

lemma pT_sub (s t : ℝ) :
    pT t - pT s = (t - s) * (2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3) := by
  unfold pT; ring

lemma pT_factor_pos {s t : ℝ} (hs : 1 ≤ s) (ht : 1 ≤ t) :
    0 < 2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3 := by
  nlinarith [mul_nonneg (sub_nonneg.2 hs) (sub_nonneg.2 ht),
    mul_nonneg (by linarith : (0:ℝ) ≤ s) (sub_nonneg.2 hs),
    mul_nonneg (by linarith : (0:ℝ) ≤ t) (sub_nonneg.2 ht)]

/-- `p` is monotone on `[1, ∞)`. -/
lemma pT_mono {s t : ℝ} (hs : 1 ≤ s) (hst : s ≤ t) : pT s ≤ pT t := by
  have h := pT_sub s t
  have hf := pT_factor_pos hs (le_trans hs hst)
  have : 0 ≤ (t - s) * (2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3) :=
    mul_nonneg (by linarith) hf.le
  linarith

/-- `p` is strictly monotone on `[1, ∞)`. -/
lemma pT_strictMono {s t : ℝ} (hs : 1 ≤ s) (hst : s < t) : pT s < pT t := by
  have h := pT_sub s t
  have hf := pT_factor_pos hs (le_trans hs hst.le)
  have : 0 < (t - s) * (2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3) :=
    mul_pos (by linarith) hf
  linarith

lemma one_lt_of_pT_eq_zero {t : ℝ} (h : pT t = 0) : 1 < t := by
  by_contra hc
  push Not at hc
  have := pT_neg_of_le_one hc
  linarith

/-- **Existence and uniqueness** of the real root of `2t^3 - t^2 - 3t - 2`. -/
theorem tau_existsUnique : ∃! t : ℝ, pT t = 0 := by
  have hc : Continuous pT := by unfold pT; fun_prop
  have hivt := intermediate_value_Icc (by norm_num : (1:ℝ) ≤ 2) hc.continuousOn
  have h0 : (0:ℝ) ∈ Set.Icc (pT 1) (pT 2) := by
    refine ⟨?_, ?_⟩ <;> norm_num [pT]
  obtain ⟨t, _, ht⟩ := hivt h0
  refine ⟨t, ht, fun s hs => ?_⟩
  have h1s := one_lt_of_pT_eq_zero hs
  have h1t := one_lt_of_pT_eq_zero ht
  rcases lt_trichotomy s t with h | h | h
  · have := pT_strictMono h1s.le h; linarith
  · exact h
  · have := pT_strictMono h1t.le h; linarith

/-- `tau`: the unique real root of `2t^3 - t^2 - 3t - 2` (tau = 1.7148059167...). -/
noncomputable def tau : ℝ := Classical.choose tau_existsUnique.exists

theorem tau_root : pT tau = 0 := Classical.choose_spec tau_existsUnique.exists

theorem tau_root' : 2 * tau ^ 3 - tau ^ 2 - 3 * tau - 2 = 0 := tau_root

theorem tau_unique {t : ℝ} (h : pT t = 0) : t = tau :=
  tau_existsUnique.unique h tau_root

theorem one_lt_tau : 1 < tau := one_lt_of_pT_eq_zero tau_root

lemma lt_tau_of {lo : ℝ} (h : pT lo < 0) : lo < tau := by
  by_contra hc
  push Not at hc
  have := pT_mono one_lt_tau.le hc
  rw [tau_root] at this
  linarith

lemma tau_lt_of {hi : ℝ} (h : 0 < pT hi) : tau < hi := by
  have h1 : 1 ≤ hi := by
    by_contra h'
    push Not at h'
    have := pT_neg_of_le_one h'.le
    linarith
  by_contra hc
  push Not at hc
  have := pT_mono h1 hc
  rw [tau_root] at this
  linarith

/-- Rational enclosure of tau (width 1e-10). -/
theorem tau_mem : (1.7148059167 : ℝ) < tau ∧ tau < 1.7148059168 :=
  ⟨lt_tau_of (by norm_num [pT]), tau_lt_of (by norm_num [pT])⟩


/-- ξ of the P-side contact for an interval `(r, Xa, Ya, dX, dY)`, tau-profile means with parameter `t`. -/
noncomputable def zPx (t r Xa Ya dX dY : ℝ) : ℝ :=
  ((Xa + t / (t + r) * dX) + (Ya + 1 / (1 + r * t) * dY)) / 2
/-- η of the P-side contact. -/
noncomputable def zPy (t r Xa Ya dX dY : ℝ) : ℝ :=
  ((Xa + t / (t + r) * dX) - (Ya + 1 / (1 + r * t) * dY)) / 2
    + r * (zPx t r Xa Ya dX dY - (Xa + Ya) / 2) + ((Xa + dX + Ya + dY) / 2 - zPx t r Xa Ya dX dY) / r

noncomputable def D2 (t r : ℝ) : ℝ :=
  (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4)
noncomputable def cT (t r : ℝ) : ℝ := t * (t + 1) / D2 t r
noncomputable def lamP (t r dX dY : ℝ) : ℝ := dX * (r * t + 1) + dY * (r + t)

/-! ### Linear structure: contacts are `(Xa ± Ya)/2 + dX·coef + dY·coef` -/

noncomputable def cx (t r : ℝ) : ℝ := t / (t + r) / 2
noncomputable def cy (t r : ℝ) : ℝ := 1 / (1 + r * t) / 2
noncomputable def ex (t r : ℝ) : ℝ := t / (t + r) / 2 + r * (t / (t + r) / 2) + (1 / 2 - t / (t + r) / 2) / r
noncomputable def ey (t r : ℝ) : ℝ :=
  -(1 / (1 + r * t)) / 2 + r * (1 / (1 + r * t) / 2) + (1 / 2 - 1 / (1 + r * t) / 2) / r

lemma zPx_lin (t r Xa Ya dX dY : ℝ) : zPx t r Xa Ya dX dY = (Xa + Ya) / 2 + dX * cx t r + dY * cy t r := by
  unfold zPx cx cy; ring

lemma zPy_lin (t r Xa Ya dX dY : ℝ) : zPy t r Xa Ya dX dY = (Xa - Ya) / 2 + dX * ex t r + dY * ey t r := by
  unfold zPy zPx ex ey; ring

/-! ### The eight scalar identities: each is `q · p(t) / Den` -/

noncomputable def E_am_x_X (t r : ℝ) : ℝ := cx t (1 + r) * sX r t - cx t r - cT t r * (r * t + 1) * (-2)

lemma E_am_x_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_am_x_X t r = (t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_am_x_X, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_am_x_Y (t r : ℝ) : ℝ := cy t (1 + r) * sY r t - cy t r - cT t r * (r + t) * (-2)

lemma E_am_x_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_am_x_Y t r = (t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_am_x_Y, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_am_y_X (t r : ℝ) : ℝ := sX r t * ex t (1 + r) - ex t r - cT t r * (r * t + 1) * (-(2 * r + 1))

lemma E_am_y_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_am_y_X t r = (2*r^3*t^2 + 2*r^3*t + 2*r^2*t^3 + 9*r^2*t^2 + 9*r^2*t + 2*r^2 + r*t^3 + 13*r*t^2 + 12*r*t + 5*r + 4*t^2 + 6*t + 2) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_am_y_X, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_am_y_Y (t r : ℝ) : ℝ := sY r t * ey t (1 + r) - ey t r - cT t r * (r + t) * (-(2 * r + 1))

lemma E_am_y_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_am_y_Y t r = (2*r^3*t^2 + 2*r^3*t + 2*r^2*t^3 + 3*r^2*t^2 - r^2*t - 2*r^2 + r*t^3 - 4*r*t^2 - 5*r*t - 5*r - 2*t^2 - 4*t - 2) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_am_y_Y, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_mb_x_X (t r : ℝ) : ℝ := sX r t / 2 + (1 - sX r t) * cx t (r / (1 + r)) - cx t r - cT t r * (r * t + 1) * (2 * r)

lemma E_mb_x_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_mb_x_X t r = (-r*t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_mb_x_X, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_mb_x_Y (t r : ℝ) : ℝ := sY r t / 2 + (1 - sY r t) * cy t (r / (1 + r)) - cy t r - cT t r * (r + t) * (2 * r)

lemma E_mb_x_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_mb_x_Y t r = (-r*t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_mb_x_Y, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_mb_y_X (t r : ℝ) : ℝ := sX r t / 2 + (1 - sX r t) * ex t (r / (1 + r)) - ex t r - cT t r * (r * t + 1) * (-(r + 2))

lemma E_mb_y_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_mb_y_X t r = (-2*r^3*t^2 - 4*r^3*t - 2*r^3 + r^2*t^3 - 4*r^2*t^2 - 5*r^2*t - 5*r^2 + 2*r*t^3 + 3*r*t^2 - r*t - 2*r + 2*t^2 + 2*t) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_mb_y_X, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_mb_y_Y (t r : ℝ) : ℝ := -(sY r t / 2) + (1 - sY r t) * ey t (r / (1 + r)) - ey t r - cT t r * (r + t) * (-(r + 2))

lemma E_mb_y_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_mb_y_Y t r = (4*r^3*t^2 + 6*r^3*t + 2*r^3 + r^2*t^3 + 13*r^2*t^2 + 12*r^2*t + 5*r^2 + 2*r*t^3 + 9*r*t^2 + 9*r*t + 2*r + 2*t^2 + 2*t) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : 1 + r ≠ 0 := by positivity
  have h8 : t + (1 + r) ≠ 0 := by positivity
  have h9 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h10 : t + r / (1 + r) ≠ 0 := by positivity
  have h11 : 1 + r / (1 + r) * t ≠ 0 := by positivity
  have h12 : (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4) ≠ 0 := by
    positivity
  have h13 : r ≠ 0 := hr.ne'
  have h14 : t + r ≠ 0 := by positivity
  have h15 : 1 + r * t ≠ 0 := by positivity
  have h16 : r / (1 + r) ≠ 0 := by positivity
  have h17 : 1 + r ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  simp only [E_mb_y_Y, cx, cy, ex, ey, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

/-! ### Assembly -/

/-- Component identities for general `t`: each defect is `dX · E_X + dY · E_Y`. -/
theorem contact_defects (t r Xa Ya dX dY : ℝ) :
    zPx t (1 + r) Xa Ya (sX r t * dX) (sY r t * dY) - zPx t r Xa Ya dX dY - cT t r * lamP t r dX dY * (-2)
      = dX * E_am_x_X t r + dY * E_am_x_Y t r ∧
    zPy t (1 + r) Xa Ya (sX r t * dX) (sY r t * dY) - zPy t r Xa Ya dX dY
        - cT t r * lamP t r dX dY * (-(2 * r + 1)) = dX * E_am_y_X t r + dY * E_am_y_Y t r ∧
    zPx t (r / (1 + r)) (Xa + sX r t * dX) (Ya + sY r t * dY) ((1 - sX r t) * dX) ((1 - sY r t) * dY)
        - zPx t r Xa Ya dX dY - cT t r * lamP t r dX dY * (2 * r) = dX * E_mb_x_X t r + dY * E_mb_x_Y t r ∧
    zPy t (r / (1 + r)) (Xa + sX r t * dX) (Ya + sY r t * dY) ((1 - sX r t) * dX) ((1 - sY r t) * dY)
        - zPy t r Xa Ya dX dY - cT t r * lamP t r dX dY * (-(r + 2))
      = dX * E_mb_y_X t r + dY * E_mb_y_Y t r := by
  simp only [zPx_lin, zPy_lin, lamP, E_am_x_X, E_am_x_Y, E_am_y_X, E_am_y_Y, E_mb_x_X, E_mb_x_Y,
    E_mb_y_X, E_mb_y_Y]
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- **L10 Theorem 2 (P side).** At `t = tau`, for every Farey interval (`r > 0`, any `Xa, Ya, dX, dY`):
`z_am - z_ab = c Λ_P (-2, -(2r+1))` and `z_mb - z_ab = c Λ_P (2r, -(r+2))`. -/
theorem contact_triangle_tau {r : ℝ} (hr : 0 < r) (Xa Ya dX dY : ℝ) :
    zPx tau (1 + r) Xa Ya (sX r tau * dX) (sY r tau * dY) - zPx tau r Xa Ya dX dY
      = cT tau r * lamP tau r dX dY * (-2) ∧
    zPy tau (1 + r) Xa Ya (sX r tau * dX) (sY r tau * dY) - zPy tau r Xa Ya dX dY
      = cT tau r * lamP tau r dX dY * (-(2 * r + 1)) ∧
    zPx tau (r / (1 + r)) (Xa + sX r tau * dX) (Ya + sY r tau * dY) ((1 - sX r tau) * dX)
        ((1 - sY r tau) * dY) - zPx tau r Xa Ya dX dY = cT tau r * lamP tau r dX dY * (2 * r) ∧
    zPy tau (r / (1 + r)) (Xa + sX r tau * dX) (Ya + sY r tau * dY) ((1 - sX r tau) * dX)
        ((1 - sY r tau) * dY) - zPy tau r Xa Ya dX dY = cT tau r * lamP tau r dX dY * (-(r + 2)) := by
  have ht : 0 < tau := by linarith [one_lt_tau]
  obtain ⟨d1, d2, d3, d4⟩ := contact_defects tau r Xa Ya dX dY
  rw [E_am_x_X_eq ht hr, E_am_x_Y_eq ht hr, tau_root] at d1
  rw [E_am_y_X_eq ht hr, E_am_y_Y_eq ht hr, tau_root] at d2
  rw [E_mb_x_X_eq ht hr, E_mb_x_Y_eq ht hr, tau_root] at d3
  rw [E_mb_y_X_eq ht hr, E_mb_y_Y_eq ht hr, tau_root] at d4
  simp only [mul_zero, zero_div, add_zero] at d1 d2 d3 d4
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩


end L33.Contact
