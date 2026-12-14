import Mathlib

/-!
# L8 Phase C: piece-level lemmas of L7 (Lemmas 1-3), as exact identities

Quadratic pieces are written out in coordinates `(ξ, η)`. `H(c) = [[1, c], [c, 1]]`.
-/

namespace SandpileL8.Pieces

/-! ## L7 Lemma 1: P/Y contact = Ford piece formula -/

/-- `P_c`: Hessian `H(c) + e1 e1^T / k^2`. -/
noncomputable def P (k c g1 g2 rP ξ η : ℝ) : ℝ :=
  ((1 + 1 / k ^ 2) * ξ ^ 2 + 2 * c * ξ * η + η ^ 2) / 2 + g1 * ξ + g2 * η + rP
/-- `Y_c`: Hessian `H(c) + e2 e2^T / k^2`. -/
noncomputable def Y (k c h1 h2 rY ξ η : ℝ) : ℝ :=
  (ξ ^ 2 + 2 * c * ξ * η + (1 + 1 / k ^ 2) * η ^ 2) / 2 + h1 * ξ + h2 * η + rY

/-- **L7 Lemma 1.** With `s = (k^2 (h1 - g1), k^2 (g2 - h2))`, the critical point of `P - Y`,
`P - (ξ - s_ξ)^2/2k^2` and `Y - (η - s_η)^2/2k^2` differ by the constant `gap = (P - Y)(s)`.
Both have Hessian `H(c)` (`qP_hessian`). So a common `q_c` exists iff `gap = 0`. -/
theorem ford_formula (k c g1 g2 rP h1 h2 rY ξ η : ℝ) (hk : k ≠ 0) :
    let s1 := k ^ 2 * (h1 - g1)
    let s2 := k ^ 2 * (g2 - h2)
    (P k c g1 g2 rP ξ η - (ξ - s1) ^ 2 / (2 * k ^ 2)) - (Y k c h1 h2 rY ξ η - (η - s2) ^ 2 / (2 * k ^ 2))
      = P k c g1 g2 rP s1 s2 - Y k c h1 h2 rY s1 s2 := by
  intro s1 s2
  simp only [s1, s2, P, Y]
  field_simp
  ring

/-- `s` is a critical point of `P - Y`: the difference has no linear term at `s`. -/
theorem ford_crit (k c g1 g2 rP h1 h2 rY u v : ℝ) (hk : k ≠ 0) :
    let s1 := k ^ 2 * (h1 - g1)
    let s2 := k ^ 2 * (g2 - h2)
    P k c g1 g2 rP (s1 + u) (s2 + v) - Y k c h1 h2 rY (s1 + u) (s2 + v)
      = (P k c g1 g2 rP s1 s2 - Y k c h1 h2 rY s1 s2) + (u ^ 2 - v ^ 2) / (2 * k ^ 2) := by
  intro s1 s2
  simp only [s1, s2, P, Y]
  field_simp
  ring

/-- `q_c := P - (ξ - s_ξ)^2/2k^2` has Hessian `H(c)`: it equals `(ξ^2 + 2cξη + η^2)/2` plus an affine function. -/
theorem qP_hessian (k c g1 g2 rP s1 ξ η : ℝ) (hk : k ≠ 0) :
    P k c g1 g2 rP ξ η - (ξ - s1) ^ 2 / (2 * k ^ 2)
      = (ξ ^ 2 + 2 * c * ξ * η + η ^ 2) / 2 + (g1 + s1 / k ^ 2) * ξ + g2 * η + (rP - s1 ^ 2 / (2 * k ^ 2)) := by
  unfold P
  field_simp
  ring

/-! ## L7 Lemma 2: gap of Farey-neighbour Ford pieces -/

/-- `q_a`, Hessian `H(a)`. -/
noncomputable def qa (a w1 w2 r0 ξ η : ℝ) : ℝ := (ξ ^ 2 + 2 * a * ξ * η + η ^ 2) / 2 + w1 * ξ + w2 * η + r0
/-- `q_b`, Hessian `H(a + D)`, parametrised by `m = J(w_a - w_b)/D` and `C`. -/
noncomputable def qb (a D w1 w2 r0 mx my C0 ξ η : ℝ) : ℝ :=
  (ξ ^ 2 + 2 * (a + D) * ξ * η + η ^ 2) / 2 + (w1 - D * my) * ξ + (w2 - D * mx) * η
    + (r0 + D * (mx * my + C0))

theorem q_diff (a D w1 w2 r0 mx my C0 ξ η : ℝ) :
    qa a w1 w2 r0 ξ η - qb a D w1 w2 r0 mx my C0 ξ η = -D * ((ξ - mx) * (η - my) + C0) := by
  unfold qa qb; ring

/-- `P_a - P_b` with Ford pieces `P_x = q_x + (ξ - S_ξ(x))^2/2k_x^2`. -/
noncomputable def dP (a D w1 w2 r0 mx my C0 ka kb sa sb ξ η : ℝ) : ℝ :=
  (qa a w1 w2 r0 ξ η + (ξ - sa) ^ 2 / (2 * ka ^ 2))
    - (qb a D w1 w2 r0 mx my C0 ξ η + (ξ - sb) ^ 2 / (2 * kb ^ 2))

/-- The per-coordinate Farey law expression. -/
noncomputable def fareyLaw (D mx C0 ka kb sa sb : ℝ) : ℝ :=
  kb ^ 2 * (mx - sa) ^ 2 - ka ^ 2 * (mx - sb) ^ 2 - 2 * ka ^ 2 * kb ^ 2 * D * C0

/-- `η` of the critical point of `P_a - P_b`. -/
noncomputable def etaZ (D mx my ka kb sa sb : ℝ) : ℝ :=
  my + (kb ^ 2 * (mx - sa) - ka ^ 2 * (mx - sb)) / (D * ka ^ 2 * kb ^ 2)

/-- **L7 Lemma 2 (corrected sign).** `z = (m_ξ, η_z)` is the critical point of `P_a - P_b`. The
expansion around `z` has no linear term. Its critical value is `gap = +law/(2 k_a^2 k_b^2)`.
NOTE: `lines/L7/derivation.md` and the assert message in `algebra.py` state `-1/(2 k_a^2 k_b^2)`. The
script's own printed ratio is `+1/(2 k_a^2 k_b^2)`, so the minus sign is a typo. It does not affect
`gap = 0 ⇔ law = 0`. -/
theorem farey_gap (a D w1 w2 r0 mx my C0 ka kb sa sb u v : ℝ) (hD : D ≠ 0) (ha : ka ≠ 0)
    (hb : kb ≠ 0) :
    dP a D w1 w2 r0 mx my C0 ka kb sa sb mx (etaZ D mx my ka kb sa sb)
        = fareyLaw D mx C0 ka kb sa sb / (2 * ka ^ 2 * kb ^ 2) ∧
    dP a D w1 w2 r0 mx my C0 ka kb sa sb (mx + u) (etaZ D mx my ka kb sa sb + v)
      = dP a D w1 w2 r0 mx my C0 ka kb sa sb mx (etaZ D mx my ka kb sa sb) - D * u * v
          + u ^ 2 * (1 / (2 * ka ^ 2) - 1 / (2 * kb ^ 2)) := by
  constructor
  · unfold dP qa qb fareyLaw etaZ
    field_simp
    ring
  · have he : etaZ D mx my ka kb sa sb * (D * ka ^ 2 * kb ^ 2)
        = my * (D * ka ^ 2 * kb ^ 2) + (kb ^ 2 * (mx - sa) - ka ^ 2 * (mx - sb)) := by
      unfold etaZ; field_simp
    generalize etaZ D mx my ka kb sa sb = e at he ⊢
    have key : dP a D w1 w2 r0 mx my C0 ka kb sa sb (mx + u) (e + v)
        - (dP a D w1 w2 r0 mx my C0 ka kb sa sb mx e - D * u * v
          + u ^ 2 * (1 / (2 * ka ^ 2) - 1 / (2 * kb ^ 2)))
        = -u / (ka ^ 2 * kb ^ 2) * (e * (D * ka ^ 2 * kb ^ 2)
          - (my * (D * ka ^ 2 * kb ^ 2) + (kb ^ 2 * (mx - sa) - ka ^ 2 * (mx - sb)))) := by
      unfold dP qa qb
      field_simp
      ring
    rw [he, sub_self, mul_zero] at key
    linarith

/-! ## L7 Lemma 3: per-coordinate laws ⇔ cross law and sum law in X = ξ + η, Y = ξ - η -/

/-- **L7 Lemma 3.** With `S = ((X+Y)/2, (X-Y)/2)` and `Cov = (VarX - VarY)/4`:
`law_ξ - law_η = cross` and `2 (law_ξ + law_η) = sum`. -/
theorem cross_sum (ka kb mX mY Xa Ya Xb Yb VX VY : ℝ) :
    let C := (VX - VY) / 4
    let lawξ := kb ^ 2 * ((mX + mY) / 2 - (Xa + Ya) / 2) ^ 2
      - ka ^ 2 * ((mX + mY) / 2 - (Xb + Yb) / 2) ^ 2 - 2 * ka * kb * C
    let lawη := kb ^ 2 * ((mX - mY) / 2 - (Xa - Ya) / 2) ^ 2
      - ka ^ 2 * ((mX - mY) / 2 - (Xb - Yb) / 2) ^ 2 - 2 * ka * kb * C
    lawξ - lawη = kb ^ 2 * (mX - Xa) * (mY - Ya) - ka ^ 2 * (mX - Xb) * (mY - Yb) ∧
      2 * (lawξ + lawη) = kb ^ 2 * ((mX - Xa) ^ 2 + (mY - Ya) ^ 2)
        - ka ^ 2 * ((mX - Xb) ^ 2 + (mY - Yb) ^ 2) - 2 * ka * kb * (VX - VY) := by
  intro C lawξ lawη
  constructor <;> (simp only [C, lawξ, lawη]; ring)

end SandpileL8.Pieces
