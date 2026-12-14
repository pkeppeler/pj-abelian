import L36StepD.L8.Contact

/-!
# L8 Phase C: L10 Theorem 3, the wall family (top wall `η = 0`)

`W(k, c, g, w)(ξ, η) = η (η + c ξ + g) + (ξ - w)^2/(2k^2)`: Hessian `(1/k^2, 2, c)`, minimum `0` on the wall at `ξ = w`.
* `wall_form`: a quadratic with Hessian `(1/k^2, 2, c)` that vanishes to first order at `(w, 0)` along the wall is
  exactly `W(k, c, g, w)`.
* `wall_contact`: for Farey neighbours `a < b` (`b - a = 1/(k_a k_b)`), if `g_a - g_b = (b - a) ξ*` with
  `ξ* = (k_b w_a + k_a w_b)/(k_a + k_b)` (branch '-'), then `(ξ*, w_b - w_a)` is a critical point of `W_a - W_b` with
  value 0 (no constant or linear term in the expansion): the pieces touch there.
* `wall_child`: the mediant piece's touch is `w_m = w_a + (2 + r)/(3(1 + r)) (w_b - w_a)`, `r = k_b/k_a` (tau-free).
* `wall_triangle`: the contact triangle `(z_am, z_mb, z_ab)` is `Dw/(3(1+r)) · T(r)`, the same universal `T(r)`
  as on the seam (`T_angles`).
-/

namespace SandpileL8

noncomputable def Wp (k c g w ξ η : ℝ) : ℝ := η * (η + c * ξ + g) + (ξ - w) ^ 2 / (2 * k ^ 2)

/-- Any quadratic with Hessian `(1/k^2, 2, c)` that vanishes with zero `ξ`-derivative at `(w, 0)` is `Wp`. -/
theorem wall_form {k c al be ga w : ℝ} (hk : k ≠ 0)
    (h0 : w ^ 2 / (2 * k ^ 2) + al * w + ga = 0) (h1 : w / k ^ 2 + al = 0) (ξ η : ℝ) :
    ξ ^ 2 / (2 * k ^ 2) + η ^ 2 + c * ξ * η + al * ξ + be * η + ga = Wp k c be w ξ η := by
  have hal : al = -(w / k ^ 2) := by linarith
  have hga : ga = -(w ^ 2 / (2 * k ^ 2)) - al * w := by linarith
  rw [hga, hal]
  unfold Wp
  field_simp
  ring

/-- Branch-'-' contact point `ξ*`. -/
noncomputable def xiStar (ka kb wa wb : ℝ) : ℝ := (kb * wa + ka * wb) / (ka + kb)

/-- **Contact of neighbouring wall pieces.** -/
theorem wall_contact {ka kb a wa wb ga gb : ℝ} (ha : 0 < ka) (hb : 0 < kb)
    (hg : ga - gb = 1 / (ka * kb) * xiStar ka kb wa wb) (u v : ℝ) :
    Wp ka a ga wa (xiStar ka kb wa wb + u) (wb - wa + v)
      - Wp kb (a + 1 / (ka * kb)) gb wb (xiStar ka kb wa wb + u) (wb - wa + v)
      = -(1 / (ka * kb)) * u * v + u ^ 2 * (1 / (2 * ka ^ 2) - 1 / (2 * kb ^ 2)) := by
  have hga : ga = gb + 1 / (ka * kb) * xiStar ka kb wa wb := by linarith
  rw [hga]
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  unfold Wp xiStar
  field_simp
  ring

/-- **Child touch.** With `k_m = k_a + k_b`, `m - a = 1/(k_a k_m)`, `b - m = 1/(k_m k_b)`, `b - a = 1/(k_a k_b)` and
branch-'-' contacts for `(a, m)`, `(m, b)`, `(a, b)`, the touch of the mediant piece is forced:
`w_m = w_a + (2 + r)/(3 (1 + r)) (w_b - w_a)` with `r = k_b/k_a`. -/
theorem wall_child {ka kb wa wb wm ga gb gm : ℝ} (ha : 0 < ka) (hb : 0 < kb)
    (ham : ga - gm = 1 / (ka * (ka + kb)) * xiStar ka (ka + kb) wa wm)
    (hmb : gm - gb = 1 / ((ka + kb) * kb) * xiStar (ka + kb) kb wm wb)
    (hab : ga - gb = 1 / (ka * kb) * xiStar ka kb wa wb) :
    wm = wa + (2 + kb / ka) / (3 * (1 + kb / ka)) * (wb - wa) := by
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have hE : 1 / (ka * (ka + kb)) * xiStar ka (ka + kb) wa wm
      + 1 / ((ka + kb) * kb) * xiStar (ka + kb) kb wm wb - 1 / (ka * kb) * xiStar ka kb wa wb = 0 := by
    linarith
  have hlin : 1 / (ka * (ka + kb)) * xiStar ka (ka + kb) wa wm
      + 1 / ((ka + kb) * kb) * xiStar (ka + kb) kb wm wb - 1 / (ka * kb) * xiStar ka kb wa wb
      = 3 / ((ka + 2 * kb) * (2 * ka + kb)) * (wm - (wa + (2 + kb / ka) / (3 * (1 + kb / ka)) * (wb - wa))) := by
    have h3 : ka + kb ≠ 0 := by positivity
    have h4 : ka + (ka + kb) ≠ 0 := by positivity
    have h5 : ka + kb + kb ≠ 0 := by positivity
    have h6 : ka + 2 * kb ≠ 0 := by positivity
    have h7 : 2 * ka + kb ≠ 0 := by positivity
    have h8 : 1 + kb / ka ≠ 0 := by positivity
    unfold xiStar
    field_simp
    ring
  rw [hlin] at hE
  have hc : 3 / ((ka + 2 * kb) * (2 * ka + kb)) ≠ 0 := by positivity
  have := (mul_eq_zero.1 hE).resolve_left hc
  linarith

/-- **Wall contact triangle = `T(r)`.** With the child touch of `wall_child`, `Dw = w_b - w_a` and contacts
`z_xy = (ξ*_xy, w_y - w_x)`: `z_am - z_ab = Dw/(3(1+r)) (-2, -(2r+1))` and
`z_mb - z_ab = Dw/(3(1+r)) (2r, -(r+2))`. -/
theorem wall_triangle {ka kb wa wb : ℝ} (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    let wm := wa + (2 + r) / (3 * (1 + r)) * (wb - wa)
    let s := (wb - wa) / (3 * (1 + r))
    xiStar ka (ka + kb) wa wm - xiStar ka kb wa wb = s * (-2) ∧
    (wm - wa) - (wb - wa) = s * (-(2 * r + 1)) ∧
    xiStar (ka + kb) kb wm wb - xiStar ka kb wa wb = s * (2 * r) ∧
    (wb - wm) - (wb - wa) = s * (-(r + 2)) := by
  intro r wm s
  have h1 : ka ≠ 0 := ha.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  have h4 : ka + (ka + kb) ≠ 0 := by positivity
  have h5 : ka + kb + kb ≠ 0 := by positivity
  have h8 : 1 + kb / ka ≠ 0 := by positivity
  have h9 : 3 * (1 + kb / ka) ≠ 0 := by positivity
  simp only [r, wm, s, xiStar]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> (field_simp; ring)

/-- **Branch selection (L10 Theorem 3 (a)).** Let `(ξ*, η*)` be the critical point of `W_a - W_b` for Farey neighbours
(`b - a = 1/(k_a k_b)`). In cleared form, `η* k_a k_b = k_b^2 (ξ* - w_a) - k_a^2 (ξ* - w_b)` (the ξ-derivative
vanishes), and the gap is zero: `k_b^2 (ξ* - w_a)^2 = k_a^2 (ξ* - w_b)^2`. If the touches are ordered (`w_a < w_b`)
and the contact is in the closed domain (`η* ≥ 0`), it is the branch-'-' contact:
`ξ* = (k_b w_a + k_a w_b)/(k_a + k_b)` and `η* = w_b - w_a`. Branch '+' would give `η* = w_a - w_b < 0`. -/
theorem wall_branch {ka kb wa wb xs eta : ℝ} (ha : 0 < ka) (hb : 0 < kb) (hw : wa < wb)
    (hcrit : eta * ka * kb = kb ^ 2 * (xs - wa) - ka ^ 2 * (xs - wb))
    (hgap : kb ^ 2 * (xs - wa) ^ 2 = ka ^ 2 * (xs - wb) ^ 2) (heta : 0 ≤ eta) :
    xs = xiStar ka kb wa wb ∧ eta = wb - wa := by
  have hfac : (kb * (xs - wa) - ka * (xs - wb)) * (kb * (xs - wa) + ka * (xs - wb)) = 0 := by
    linear_combination hgap
  have hkk : 0 < ka * kb := mul_pos ha hb
  rcases mul_eq_zero.1 hfac with h | h
  · -- branch '+': eta = wa - wb < 0
    exfalso
    have : eta * (ka * kb) = (wa - wb) * (ka * kb) := by
      linear_combination hcrit + (ka + kb) * h
    have := mul_right_cancel₀ hkk.ne' this
    linarith
  · have hx : xs * (ka + kb) = kb * wa + ka * wb := by linear_combination h
    have hxs : xs = xiStar ka kb wa wb := by
      unfold xiStar; rw [eq_div_iff (by positivity)]; exact hx
    refine ⟨hxs, ?_⟩
    have : eta * (ka * kb) = (wb - wa) * (ka * kb) := by
      linear_combination hcrit + (kb - ka) * h
    exact mul_right_cancel₀ hkk.ne' this

end SandpileL8
