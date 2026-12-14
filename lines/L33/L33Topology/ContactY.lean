import L33Topology.Contact

/-!
# L10 Theorem 2, Y side: re-proved from L8

**Re-proved from L8** `lines/L8/SandpileL8/ContactY.lean` (statements and proofs copied, L8 names kept, in
`namespace L33.Contact`): `zYx`, `zYy`, `lamY`, the coefficients `fx`, `gx`, `fy`, `gy`, `zYx_lin`, `zYy_lin`, the
eight identities `E_y*` with closed forms, `contact_defects_Y`, and **`contact_triangle_Y_tau`**. At `t = τ`,
`z_am - z_ab = c Λ_Y (-(2r+1), -2)` and `z_mb - z_ab = c Λ_Y (-(r+2), 2r)`, with `Λ_Y = dX (rτ+1) - dY (r+τ)` of
either sign: the coordinate swap of `T(r)` scaled by `c Λ_Y`.
-/

set_option linter.unusedSimpArgs false

namespace L33.Contact

open L33.Seam

noncomputable def zYx (t r Xa Ya dX dY : ℝ) : ℝ :=
  ((Xa + t / (t + r) * dX) + (Ya + 1 / (1 + r * t) * dY)) / 2
    + r * (((Xa + t / (t + r) * dX) - (Ya + 1 / (1 + r * t) * dY)) / 2 - (Xa - Ya) / 2)
    + ((Xa + dX - (Ya + dY)) / 2 - ((Xa + t / (t + r) * dX) - (Ya + 1 / (1 + r * t) * dY)) / 2) / r
noncomputable def zYy (t r Xa Ya dX dY : ℝ) : ℝ :=
  ((Xa + t / (t + r) * dX) - (Ya + 1 / (1 + r * t) * dY)) / 2
noncomputable def lamY (t r dX dY : ℝ) : ℝ := dX * (r * t + 1) - dY * (r + t)

noncomputable def fx (t r : ℝ) : ℝ := t / (t + r) / 2 + r * (t / (t + r)) / 2 + (1 - t / (t + r)) / 2 / r
noncomputable def gx (t r : ℝ) : ℝ := 1 / (1 + r * t) / 2 - r * (1 / (1 + r * t)) / 2 - (1 - 1 / (1 + r * t)) / 2 / r
noncomputable def fy (t r : ℝ) : ℝ := t / (t + r) / 2
noncomputable def gy (t r : ℝ) : ℝ := -(1 / (1 + r * t) / 2)

lemma zYx_lin (t r Xa Ya dX dY : ℝ) : zYx t r Xa Ya dX dY = (Xa + Ya) / 2 + dX * fx t r + dY * gx t r := by
  unfold zYx fx gx; ring

lemma zYy_lin (t r Xa Ya dX dY : ℝ) : zYy t r Xa Ya dX dY = (Xa - Ya) / 2 + dX * fy t r + dY * gy t r := by
  unfold zYy fy gy; ring

noncomputable def E_yam_x_X (t r : ℝ) : ℝ := sX r t * fx t (1 + r) - fx t r - cT t r * (r * t + 1) * (-(2 * r + 1))

lemma E_yam_x_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_yam_x_X t r = (2*r^3*t^2 + 2*r^3*t + 2*r^2*t^3 + 9*r^2*t^2 + 9*r^2*t + 2*r^2 + r*t^3 + 13*r*t^2 + 12*r*t + 5*r + 4*t^2 + 6*t + 2) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_yam_x_X, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_yam_x_Y (t r : ℝ) : ℝ := sY r t * gx t (1 + r) - gx t r + cT t r * (r + t) * (-(2 * r + 1))

lemma E_yam_x_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_yam_x_Y t r = (-2*r^3*t^2 - 2*r^3*t - 2*r^2*t^3 - 3*r^2*t^2 + r^2*t + 2*r^2 - r*t^3 + 4*r*t^2 + 5*r*t + 5*r + 2*t^2 + 4*t + 2) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_yam_x_Y, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_yam_y_X (t r : ℝ) : ℝ := sX r t * fy t (1 + r) - fy t r - cT t r * (r * t + 1) * (-2)

lemma E_yam_y_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_yam_y_X t r = (t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_yam_y_X, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_yam_y_Y (t r : ℝ) : ℝ := sY r t * gy t (1 + r) - gy t r + cT t r * (r + t) * (-2)

lemma E_yam_y_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_yam_y_Y t r = (-t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_yam_y_Y, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_ymb_x_X (t r : ℝ) : ℝ := sX r t / 2 + (1 - sX r t) * fx t (r / (1 + r)) - fx t r - cT t r * (r * t + 1) * (-(r + 2))

lemma E_ymb_x_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_ymb_x_X t r = (-2*r^3*t^2 - 4*r^3*t - 2*r^3 + r^2*t^3 - 4*r^2*t^2 - 5*r^2*t - 5*r^2 + 2*r*t^3 + 3*r*t^2 - r*t - 2*r + 2*t^2 + 2*t) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_ymb_x_X, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_ymb_x_Y (t r : ℝ) : ℝ := sY r t / 2 + (1 - sY r t) * gx t (r / (1 + r)) - gx t r + cT t r * (r + t) * (-(r + 2))

lemma E_ymb_x_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_ymb_x_Y t r = (-4*r^3*t^2 - 6*r^3*t - 2*r^3 - r^2*t^3 - 13*r^2*t^2 - 12*r^2*t - 5*r^2 - 2*r*t^3 - 9*r*t^2 - 9*r*t - 2*r - 2*t^2 - 2*t) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_ymb_x_Y, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_ymb_y_X (t r : ℝ) : ℝ := sX r t / 2 + (1 - sX r t) * fy t (r / (1 + r)) - fy t r - cT t r * (r * t + 1) * (2 * r)

lemma E_ymb_y_X_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_ymb_y_X t r = (-r*t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r + t)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_ymb_y_X, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

noncomputable def E_ymb_y_Y (t r : ℝ) : ℝ := -(sY r t / 2) + (1 - sY r t) * gy t (r / (1 + r)) - gy t r + cT t r * (r + t) * (2 * r)

lemma E_ymb_y_Y_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) :
    E_ymb_y_Y t r = (r*t*(t + 1)*(2*r^2 + 2*r*t + 3*r + 2)) * pT t / (2*(r*t + 1)*(t^2 + t + 1)*(6*r^2*t^2 + 10*r^2*t + 4*r^2 + 17*r*t^2 + 17*r*t + 10*r + 6*t^2 + 10*t + 4)) := by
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
  simp only [E_ymb_y_Y, fx, gx, fy, gy, sX, sY, Kt, cT, D2, pT]
  field_simp
  ring

theorem contact_defects_Y (t r Xa Ya dX dY : ℝ) :
    zYx t (1 + r) Xa Ya (sX r t * dX) (sY r t * dY) - zYx t r Xa Ya dX dY
        - cT t r * lamY t r dX dY * (-(2 * r + 1)) = dX * E_yam_x_X t r + dY * E_yam_x_Y t r ∧
    zYy t (1 + r) Xa Ya (sX r t * dX) (sY r t * dY) - zYy t r Xa Ya dX dY
        - cT t r * lamY t r dX dY * (-2) = dX * E_yam_y_X t r + dY * E_yam_y_Y t r ∧
    zYx t (r / (1 + r)) (Xa + sX r t * dX) (Ya + sY r t * dY) ((1 - sX r t) * dX) ((1 - sY r t) * dY)
        - zYx t r Xa Ya dX dY - cT t r * lamY t r dX dY * (-(r + 2))
      = dX * E_ymb_x_X t r + dY * E_ymb_x_Y t r ∧
    zYy t (r / (1 + r)) (Xa + sX r t * dX) (Ya + sY r t * dY) ((1 - sX r t) * dX) ((1 - sY r t) * dY)
        - zYy t r Xa Ya dX dY - cT t r * lamY t r dX dY * (2 * r) = dX * E_ymb_y_X t r + dY * E_ymb_y_Y t r := by
  simp only [zYx_lin, zYy_lin, lamY, E_yam_x_X, E_yam_x_Y, E_yam_y_X, E_yam_y_Y, E_ymb_x_X, E_ymb_x_Y,
    E_ymb_y_X, E_ymb_y_Y]
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- **L10 Theorem 2 (Y side).** At `t = tau`, for every Farey interval: `z_am - z_ab = c Λ_Y (-(2r+1), -2)` and
`z_mb - z_ab = c Λ_Y (-(r+2), 2r)` (coordinate swap of `T(r)`). -/
theorem contact_triangle_Y_tau {r : ℝ} (hr : 0 < r) (Xa Ya dX dY : ℝ) :
    zYx tau (1 + r) Xa Ya (sX r tau * dX) (sY r tau * dY) - zYx tau r Xa Ya dX dY
      = cT tau r * lamY tau r dX dY * (-(2 * r + 1)) ∧
    zYy tau (1 + r) Xa Ya (sX r tau * dX) (sY r tau * dY) - zYy tau r Xa Ya dX dY
      = cT tau r * lamY tau r dX dY * (-2) ∧
    zYx tau (r / (1 + r)) (Xa + sX r tau * dX) (Ya + sY r tau * dY) ((1 - sX r tau) * dX)
        ((1 - sY r tau) * dY) - zYx tau r Xa Ya dX dY = cT tau r * lamY tau r dX dY * (-(r + 2)) ∧
    zYy tau (r / (1 + r)) (Xa + sX r tau * dX) (Ya + sY r tau * dY) ((1 - sX r tau) * dX)
        ((1 - sY r tau) * dY) - zYy tau r Xa Ya dX dY = cT tau r * lamY tau r dX dY * (2 * r) := by
  have ht : 0 < tau := by linarith [one_lt_tau]
  obtain ⟨d1, d2, d3, d4⟩ := contact_defects_Y tau r Xa Ya dX dY
  rw [E_yam_x_X_eq ht hr, E_yam_x_Y_eq ht hr, tau_root] at d1
  rw [E_yam_y_X_eq ht hr, E_yam_y_Y_eq ht hr, tau_root] at d2
  rw [E_ymb_x_X_eq ht hr, E_ymb_x_Y_eq ht hr, tau_root] at d3
  rw [E_ymb_y_X_eq ht hr, E_ymb_y_Y_eq ht hr, tau_root] at d4
  simp only [mul_zero, zero_div, add_zero] at d1 d2 d3 d4
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

end L33.Contact
