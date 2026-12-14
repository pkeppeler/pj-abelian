import L36StepD.L8.Hexagon

/-!
# L8 Phase C: L10 Theorem 5 on the Y side and the walls; L10 Theorem 6 (the LPS chord rule)

Uses the LPS conventions of `Hexagon.lean`: the circle centre is `(A - B, 2C)`, and the tangent direction is
`halfDir (C_j - C_i)` (definition).
* Y pieces `(1, 1 + 1/k^2, c)` have centre `(-1/k^2, 2c)`. Wall pieces `(1/k^2, 2, c)` have centre `(1/k^2 - 2, 2c)`,
  which is the P centre shifted by `(-2, 0)`, so their tangent directions equal the P ones (`wall_tangentDir`).
* `halfDir_fordY`: Y tangent direction `(2/k_i^2, ±2/(k_i k_j))`.
* `apexY_a`, `apexY_m`, `apexY_b`: the Y-side apexes are the coordinate swaps of the P ones, in the swapped frame
  of `contact_triangle_Y_tau`, for any real scale `s` (also `s < 0`). For the walls the frame, the contact triangle
  (`wall_triangle`) and the tangent directions are those of the P side, so `apex_a/m/b` apply verbatim.
* **Theorem 6 (`chord_rule_P`, `chord_rule_Y`)**: normalise `k_a = 1`, `k_b = r`, `k_m = 1 + r`, `c_a = 0`. The inner
  Soddy circle `G` (curvature `4(r^2+r+1)`, explicit centre) is tangent to the three Ford circles. Each edge of the
  contact triangle is parallel to the half-angle line of `c_G - c_i` of the parent `i` whose two contacts it joins.
-/

namespace SandpileL8

lemma halfDir_of_norm {w : ℝ × ℝ} {d : ℝ} (hd : 0 ≤ d) (h : w.1 ^ 2 + w.2 ^ 2 = d ^ 2) :
    halfDir w = (d + w.1, w.2) := by
  unfold halfDir; rw [h, Real.sqrt_sq hd]

/-! ## Y side and walls: tangent directions -/

noncomputable def yCentre (k c : ℝ) : ℝ × ℝ := (-(1 / k ^ 2), 2 * c)
noncomputable def wallCentre (k c : ℝ) : ℝ × ℝ := (1 / k ^ 2 - 2, 2 * c)

noncomputable def tangentDirY (ki ci kj cj : ℝ) : ℝ × ℝ := halfDir (yCentre kj cj - yCentre ki ci)
noncomputable def tangentDirW (ki ci kj cj : ℝ) : ℝ × ℝ := halfDir (wallCentre kj cj - wallCentre ki ci)

theorem wall_tangentDir (ki ci kj cj : ℝ) : tangentDirW ki ci kj cj = tangentDir ki ci kj cj := by
  unfold tangentDirW tangentDir wallCentre fordCentre
  congr 1
  ext <;> simp only [Prod.fst_sub, Prod.snd_sub] <;> ring

theorem halfDir_fordY {ki kj ci cj σ : ℝ} (hi : 0 < ki) (hj : 0 < kj) (hσ : σ ^ 2 = 1)
    (hc : cj - ci = σ / (ki * kj)) :
    tangentDirY ki ci kj cj = (2 / ki ^ 2, 2 * σ / (ki * kj)) := by
  unfold tangentDirY
  have hw : (-(1 / kj ^ 2) - -(1 / ki ^ 2)) ^ 2 + (2 * cj - 2 * ci) ^ 2 = (1 / kj ^ 2 + 1 / ki ^ 2) ^ 2 := by
    have : 2 * cj - 2 * ci = 2 * σ / (ki * kj) := by rw [← mul_sub, hc]; ring
    rw [this]
    field_simp
    linear_combination (4 * ki ^ 2 * kj ^ 2) * hσ
  rw [halfDir_of_norm (w := yCentre kj cj - yCentre ki ci) (d := 1 / kj ^ 2 + 1 / ki ^ 2) (by positivity)
    (by simp only [yCentre, Prod.fst_sub, Prod.snd_sub]; exact hw)]
  ext
  · simp only [yCentre, Prod.fst_sub]; ring
  · simp only [yCentre, Prod.snd_sub]; rw [show 2 * cj - 2 * ci = 2 * (cj - ci) by ring, hc]; ring

/-! ## Y-side apexes (swapped frame: `z_am = s(-(2r+1), -2)`, `z_mb = s(-(r+2), 2r)`) -/

section Yframe
variable {ka kb s : ℝ}

theorem apexY_a (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    OnLine (s * (-r), s * (-1)) (0, 0) (2 / ka ^ 2, 2 * 1 / (ka * kb)) ∧
    OnLine (s * (-r), s * (-1)) (s * (-(2 * r + 1)), s * (-2)) (2 / ka ^ 2, 2 * 1 / (ka * (ka + kb))) := by
  intro r
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  refine ⟨⟨-s * r * ka ^ 2 / 2, ?_⟩, ⟨s * (r + 1) * ka ^ 2 / 2, ?_⟩⟩ <;>
    (ext <;> simp only [r, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;>
      field_simp <;> ring)

theorem apexY_m (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    OnLine (s * (-2 * (r + 1)), s * (r - 1)) (s * (-(2 * r + 1)), s * (-2))
      (2 / (ka + kb) ^ 2, 2 * (-1) / ((ka + kb) * ka)) ∧
    OnLine (s * (-2 * (r + 1)), s * (r - 1)) (s * (-(r + 2)), s * (2 * r))
      (2 / (ka + kb) ^ 2, 2 * 1 / ((ka + kb) * kb)) := by
  intro r
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  refine ⟨⟨-s * (ka + kb) ^ 2 / 2, ?_⟩, ⟨-s * r * (ka + kb) ^ 2 / 2, ?_⟩⟩ <;>
    (ext <;> simp only [r, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;>
      field_simp <;> ring)

theorem apexY_b (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    OnLine (s * (-1), s * r) (s * (-(r + 2)), s * (2 * r)) (2 / kb ^ 2, 2 * (-1) / (kb * (ka + kb))) ∧
    OnLine (s * (-1), s * r) (0, 0) (2 / kb ^ 2, 2 * (-1) / (kb * ka)) := by
  intro r
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  refine ⟨⟨s * (r + 1) * kb ^ 2 / 2, ?_⟩, ⟨-s * kb ^ 2 / 2, ?_⟩⟩ <;>
    (ext <;> simp only [r, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;>
      field_simp <;> ring)

end Yframe

/-! ## Theorem 6: the chord rule via the inner Soddy circle -/

/-- Cross product of plane vectors. -/
def cross2 (u v : ℝ × ℝ) : ℝ := u.1 * v.2 - u.2 * v.1

noncomputable def Kr (r : ℝ) : ℝ := r ^ 2 + r + 1
noncomputable def soddyP (r : ℝ) : ℝ × ℝ := (7 / (4 * Kr r), (2 * r + 1) / Kr r)
noncomputable def soddyY (r : ℝ) : ℝ × ℝ := (-(7 / (4 * Kr r)), (2 * r + 1) / Kr r)
noncomputable def soddyRad (r : ℝ) : ℝ := 1 / (4 * Kr r)

/-- **Theorem 6, P side.** With `k_a = 1, k_b = r, k_m = 1 + r`, `c_a = 0, c_b = 1/r, c_m = 1/(1+r)`: the inner Soddy
circle is tangent to the three Ford circles (`|G - C_i| = ρ_G + ρ_i`, `ρ_i = 1/k_i^2`), and the edges `z_ab z_am`,
`z_ab z_mb`, `z_am z_mb` of `T(r)` are parallel to the half-angle lines of `G - C_a`, `G - C_b`, `G - C_m`. -/
theorem chord_rule_P {r : ℝ} (hr : 0 < r) :
    let Ca := fordCentre 1 0
    let Cb := fordCentre r (1 / r)
    let Cm := fordCentre (1 + r) (1 / (1 + r))
    let G := soddyP r
    (G - Ca).1 ^ 2 + (G - Ca).2 ^ 2 = (soddyRad r + 1) ^ 2 ∧
    (G - Cb).1 ^ 2 + (G - Cb).2 ^ 2 = (soddyRad r + 1 / r ^ 2) ^ 2 ∧
    (G - Cm).1 ^ 2 + (G - Cm).2 ^ 2 = (soddyRad r + 1 / (1 + r) ^ 2) ^ 2 ∧
    cross2 (-2, -(2 * r + 1)) (halfDir (G - Ca)) = 0 ∧
    cross2 (2 * r, -(r + 2)) (halfDir (G - Cb)) = 0 ∧
    cross2 (2 * r - (-2), -(r + 2) - (-(2 * r + 1))) (halfDir (G - Cm)) = 0 := by
  intro Ca Cb Cm G
  have hK : 0 < Kr r := by unfold Kr; positivity
  have h1 : r ≠ 0 := hr.ne'
  have h2 : 1 + r ≠ 0 := by positivity
  have h3 : Kr r ≠ 0 := hK.ne'
  have ta : (G - Ca).1 ^ 2 + (G - Ca).2 ^ 2 = (soddyRad r + 1) ^ 2 := by
    simp only [G, Ca, soddyP, fordCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  have tb : (G - Cb).1 ^ 2 + (G - Cb).2 ^ 2 = (soddyRad r + 1 / r ^ 2) ^ 2 := by
    simp only [G, Cb, soddyP, fordCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  have tm : (G - Cm).1 ^ 2 + (G - Cm).2 ^ 2 = (soddyRad r + 1 / (1 + r) ^ 2) ^ 2 := by
    simp only [G, Cm, soddyP, fordCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  have hR : 0 < soddyRad r := by unfold soddyRad; positivity
  refine ⟨ta, tb, tm, ?_, ?_, ?_⟩
  · rw [halfDir_of_norm (by positivity) ta]
    simp only [cross2, G, Ca, soddyP, fordCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  · rw [halfDir_of_norm (by positivity) tb]
    simp only [cross2, G, Cb, soddyP, fordCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  · rw [halfDir_of_norm (by positivity) tm]
    simp only [cross2, G, Cm, soddyP, fordCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring

/-- **Theorem 6, Y side** (centres `(-1/k^2, 2c)`, edges of the coordinate-swapped `T(r)`). -/
theorem chord_rule_Y {r : ℝ} (hr : 0 < r) :
    let Ca := yCentre 1 0
    let Cb := yCentre r (1 / r)
    let Cm := yCentre (1 + r) (1 / (1 + r))
    let G := soddyY r
    (G - Ca).1 ^ 2 + (G - Ca).2 ^ 2 = (soddyRad r + 1) ^ 2 ∧
    (G - Cb).1 ^ 2 + (G - Cb).2 ^ 2 = (soddyRad r + 1 / r ^ 2) ^ 2 ∧
    (G - Cm).1 ^ 2 + (G - Cm).2 ^ 2 = (soddyRad r + 1 / (1 + r) ^ 2) ^ 2 ∧
    cross2 (-(2 * r + 1), -2) (halfDir (G - Ca)) = 0 ∧
    cross2 (-(r + 2), 2 * r) (halfDir (G - Cb)) = 0 ∧
    cross2 (-(r + 2) - (-(2 * r + 1)), 2 * r - (-2)) (halfDir (G - Cm)) = 0 := by
  intro Ca Cb Cm G
  have hK : 0 < Kr r := by unfold Kr; positivity
  have h1 : r ≠ 0 := hr.ne'
  have h2 : 1 + r ≠ 0 := by positivity
  have h3 : Kr r ≠ 0 := hK.ne'
  have ta : (G - Ca).1 ^ 2 + (G - Ca).2 ^ 2 = (soddyRad r + 1) ^ 2 := by
    simp only [G, Ca, soddyY, yCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  have tb : (G - Cb).1 ^ 2 + (G - Cb).2 ^ 2 = (soddyRad r + 1 / r ^ 2) ^ 2 := by
    simp only [G, Cb, soddyY, yCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  have tm : (G - Cm).1 ^ 2 + (G - Cm).2 ^ 2 = (soddyRad r + 1 / (1 + r) ^ 2) ^ 2 := by
    simp only [G, Cm, soddyY, yCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  have hR : 0 < soddyRad r := by unfold soddyRad; positivity
  refine ⟨ta, tb, tm, ?_, ?_, ?_⟩
  · rw [halfDir_of_norm (by positivity) ta]
    simp only [cross2, G, Ca, soddyY, yCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  · rw [halfDir_of_norm (by positivity) tb]
    simp only [cross2, G, Cb, soddyY, yCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring
  · rw [halfDir_of_norm (by positivity) tm]
    simp only [cross2, G, Cm, soddyY, yCentre, soddyRad, Prod.fst_sub, Prod.snd_sub]; unfold Kr at *
    field_simp; ring

end SandpileL8
