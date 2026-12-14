import L36StepD.L8.SeamCurve

/-!
# L8 Phase C: L10 Theorem 2, the universal shape of the Farey contact triangles

For a Farey interval with ratio `r`, increments `dX`, `dY` and seam point `S(a) = ((Xa+Ya)/2, (Xa-Ya)/2)`,
the P_a/P_b contact is `zP = (m_ξ, m_η + r (m_ξ - S_ξ(a)) + (S_ξ(b) - m_ξ)/r)` (L10 sec. 2.1, from L7 Lemma 4 /
`Pieces.farey_gap`). Here `m` is the mean of S with the tau-profile moments. For general `t`, each component of
`z_am - z_ab - c Λ_P (-2, -(2r+1))` and `z_mb - z_ab - c Λ_P (2r, -(r+2))` equals `q · p(t) / Den`
(`tri_*_gen`). Consequences:
* **`contact_triangle_tau`**: at `t = tau` the identities hold exactly: every P-side contact triangle is the
  universal triangle `T(r)` scaled by `c Λ_P`.
* **`rigidity`**: conversely, for `t > 0`, the first identity at `r = 1`, `dX = 1`, `dY = 0` forces
  `2t^3 - t^2 - 3t - 2 = 0`. The cubic is exactly what makes the triangles rigid.
* **`T_angles`**: every angle of `T(r)` has cosine in `[5/13, 3/5]`, i.e. lies in
  `[arccos 3/5, arccos 5/13] = [53.13°, 67.38°]`, for every `r > 0`. The triangles are uniformly acute.
-/

namespace SandpileL8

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

/-- **Rigidity.** For `t > 0`, if the first contact identity holds on the unit interval (`r = 1`) with
`dX = 1`, `dY = 0`, then `t` is a root of `2t^3 - t^2 - 3t - 2`, hence `t = tau`. -/
theorem rigidity {t : ℝ} (ht : 0 < t)
    (h : zPx t (1 + 1) 0 0 (sX 1 t * 1) (sY 1 t * 0) - zPx t 1 0 0 1 0 = cT t 1 * lamP t 1 1 0 * (-2)) :
    t = tau := by
  have d1 := (contact_defects t 1 0 0 1 0).1
  rw [E_am_x_X_eq ht one_pos] at d1
  have hq : 0 < t * (t + 1) * (2 * 1 ^ 2 + 2 * 1 * t + 3 * 1 + 2) := by positivity
  have hd : 0 < 2 * (1 + t) * (t ^ 2 + t + 1) * (6 * 1 ^ 2 * t ^ 2 + 10 * 1 ^ 2 * t + 4 * 1 ^ 2 +
      17 * 1 * t ^ 2 + 17 * 1 * t + 10 * 1 + 6 * t ^ 2 + 10 * t + 4) := by positivity
  have h0 : t * (t + 1) * (2 * 1 ^ 2 + 2 * 1 * t + 3 * 1 + 2) * pT t /
      (2 * (1 + t) * (t ^ 2 + t + 1) * (6 * 1 ^ 2 * t ^ 2 + 10 * 1 ^ 2 * t + 4 * 1 ^ 2 +
        17 * 1 * t ^ 2 + 17 * 1 * t + 10 * 1 + 6 * t ^ 2 + 10 * t + 4)) = 0 := by
    have : (1:ℝ) * (t * (t + 1) * (2 * 1 ^ 2 + 2 * 1 * t + 3 * 1 + 2) * pT t /
      (2 * (1 + t) * (t ^ 2 + t + 1) * (6 * 1 ^ 2 * t ^ 2 + 10 * 1 ^ 2 * t + 4 * 1 ^ 2 +
        17 * 1 * t ^ 2 + 17 * 1 * t + 10 * 1 + 6 * t ^ 2 + 10 * t + 4))) + 0 * E_am_x_Y t 1 = 0 := by
      rw [← d1]; linarith
    linarith
  rw [div_eq_zero_iff] at h0
  rcases h0 with h0 | h0
  · exact tau_unique ((mul_eq_zero.1 h0).resolve_left hq.ne')
  · exact absurd h0 hd.ne'

/-! ### The universal triangle `T(r)` is uniformly acute -/

/-- Cosine bounds at the three vertices of `T(r) = {(0,0), (-2, -(2r+1)), (2r, -(r+2))}`. With edge vectors
`u, v` at a vertex: `u·v > 0`, `25 |u|^2 |v|^2 ≤ 169 (u·v)^2` (cos ≥ 5/13) and `25 (u·v)^2 ≤ 9 |u|^2 |v|^2`
(cos ≤ 3/5). So every angle lies in `[arccos 3/5, arccos 5/13] = [53.13°, 67.38°]`. -/
theorem T_angles {r : ℝ} (hr : 0 < r) :
    let cosOK : ℝ → ℝ → ℝ → ℝ → Prop := fun u1 u2 v1 v2 =>
      0 < u1 * v1 + u2 * v2 ∧
      25 * ((u1 ^ 2 + u2 ^ 2) * (v1 ^ 2 + v2 ^ 2)) ≤ 169 * (u1 * v1 + u2 * v2) ^ 2 ∧
      25 * (u1 * v1 + u2 * v2) ^ 2 ≤ 9 * ((u1 ^ 2 + u2 ^ 2) * (v1 ^ 2 + v2 ^ 2))
    cosOK (-2) (-(2 * r + 1)) (2 * r) (-(r + 2)) ∧
    cosOK 2 (2 * r + 1) (2 * r + 2) (r - 1) ∧
    cosOK (-2 * r) (r + 2) (-2 * r - 2) (1 - r) := by
  intro cosOK
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · nlinarith
  · have : 169 * ((-2) * (2 * r) + (-(2 * r + 1)) * (-(r + 2))) ^ 2 -
        25 * (((-2) ^ 2 + (-(2 * r + 1)) ^ 2) * ((2 * r) ^ 2 + (-(r + 2)) ^ 2))
        = 16 * (r - 1) ^ 2 * (11 * r ^ 2 + 8 * r + 11) := by ring
    nlinarith [sq_nonneg (r - 1), mul_nonneg (sq_nonneg (r - 1)) (by positivity : (0:ℝ) ≤ 11 * r ^ 2 + 8 * r + 11)]
  · have : 9 * (((-2) ^ 2 + (-(2 * r + 1)) ^ 2) * ((2 * r) ^ 2 + (-(r + 2)) ^ 2)) -
        25 * ((-2) * (2 * r) + (-(2 * r + 1)) * (-(r + 2))) ^ 2
        = 16 * (r + 1) ^ 2 * (5 * r ^ 2 + 4 * r + 5) := by ring
    nlinarith [mul_nonneg (sq_nonneg (r + 1)) (by positivity : (0:ℝ) ≤ 5 * r ^ 2 + 4 * r + 5)]
  · nlinarith
  · have : 169 * (2 * (2 * r + 2) + (2 * r + 1) * (r - 1)) ^ 2 -
        25 * ((2 ^ 2 + (2 * r + 1) ^ 2) * ((2 * r + 2) ^ 2 + (r - 1) ^ 2))
        = 16 * (r + 2) ^ 2 * (11 * r ^ 2 + 14 * r + 14) := by ring
    nlinarith [mul_nonneg (sq_nonneg (r + 2)) (by positivity : (0:ℝ) ≤ 11 * r ^ 2 + 14 * r + 14)]
  · have : 9 * ((2 ^ 2 + (2 * r + 1) ^ 2) * ((2 * r + 2) ^ 2 + (r - 1) ^ 2)) -
        25 * (2 * (2 * r + 2) + (2 * r + 1) * (r - 1)) ^ 2
        = 16 * r ^ 2 * (5 * r ^ 2 + 6 * r + 6) := by ring
    nlinarith [mul_nonneg (sq_nonneg r) (by positivity : (0:ℝ) ≤ 5 * r ^ 2 + 6 * r + 6)]
  · nlinarith
  · have : 169 * ((-2 * r) * (-2 * r - 2) + (r + 2) * (1 - r)) ^ 2 -
        25 * (((-2 * r) ^ 2 + (r + 2) ^ 2) * ((-2 * r - 2) ^ 2 + (1 - r) ^ 2))
        = 16 * (2 * r + 1) ^ 2 * (14 * r ^ 2 + 14 * r + 11) := by ring
    nlinarith [mul_nonneg (sq_nonneg (2 * r + 1)) (by positivity : (0:ℝ) ≤ 14 * r ^ 2 + 14 * r + 11)]
  · have : 9 * (((-2 * r) ^ 2 + (r + 2) ^ 2) * ((-2 * r - 2) ^ 2 + (1 - r) ^ 2)) -
        25 * ((-2 * r) * (-2 * r - 2) + (r + 2) * (1 - r)) ^ 2
        = 16 * (6 * r ^ 2 + 6 * r + 5) := by ring
    nlinarith [(by positivity : (0:ℝ) ≤ 6 * r ^ 2 + 6 * r + 5)]

end SandpileL8
