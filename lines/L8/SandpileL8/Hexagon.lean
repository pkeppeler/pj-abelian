import SandpileL8.Contact

/-!
# L8 Phase C: L10 Theorem 5, the LPS hexagon of a P-side Farey triple

**Definition taken from LPS (Thm 5.5), stated explicitly.** A piece with Hessian `(A, B, C)` has LPS circle centre
`(A - B, 2C)`. The tangent line of piece `i` at its contact with piece `j` has direction
`halfDir (C_j - C_i)`, where `halfDir (p, q) = (|(p,q)| + p, q)` points at half the angle of `(p, q)`.
Ford piece `P_c` (`c = p/k`) has Hessian `(1 + 1/k^2, 1, c)`, hence centre `(1/k^2, 2c)`.

Results, in Theorem 2's frame (`z_ab` at the origin, scale `s = c Λ_P > 0`, contacts `z_am = s(-2, -(2r+1))`,
`z_mb = s(2r, -(r+2))`):
* `halfDir_ford`: for Farey neighbours, the tangent direction is `(2/k_j^2, ± 2/(k_i k_j))`. It is rational, with no
  square root left.
* `apex_a`, `apex_m`, `apex_b`: the apexes `c_a = s(-1, -r)`, `c_m = s(r-1, -2(r+1))`, `c_b = s(r, -1)` lie on both end
  tangents of the corresponding piece. Each is the intersection point.
* `right_angles`: at every contact the two tangents are perpendicular.
* `hexagon_area`: the shoelace area of `H(r) = (0,0), c_a, z_am, c_m, z_mb, c_b` is `3(r^2+r+1) = (3/2)·area T(r)`.
-/

namespace SandpileL8

/-- Half-angle direction of a plane vector. -/
noncomputable def halfDir (w : ℝ × ℝ) : ℝ × ℝ := (Real.sqrt (w.1 ^ 2 + w.2 ^ 2) + w.1, w.2)

/-- LPS centre of the Ford P-piece with denominator `k` at `c`. -/
noncomputable def fordCentre (k c : ℝ) : ℝ × ℝ := (1 / k ^ 2, 2 * c)

/-- Tangent direction of piece `i` at its contact with piece `j` (LPS rule). -/
noncomputable def tangentDir (ki ci kj cj : ℝ) : ℝ × ℝ :=
  halfDir (fordCentre kj cj - fordCentre ki ci)

/-- For Farey neighbours (`c_j - c_i = σ/(k_i k_j)`, `σ = ±1`) the tangent direction is rational. -/
theorem halfDir_ford {ki kj ci cj σ : ℝ} (hi : 0 < ki) (hj : 0 < kj) (hσ : σ ^ 2 = 1)
    (hc : cj - ci = σ / (ki * kj)) :
    tangentDir ki ci kj cj = (2 / kj ^ 2, 2 * σ / (ki * kj)) := by
  unfold tangentDir halfDir fordCentre
  simp only [Prod.fst_sub, Prod.snd_sub]
  have hsq : (1 / kj ^ 2 - 1 / ki ^ 2) ^ 2 + (2 * cj - 2 * ci) ^ 2 = (1 / kj ^ 2 + 1 / ki ^ 2) ^ 2 := by
    have : 2 * cj - 2 * ci = 2 * σ / (ki * kj) := by rw [← mul_sub, hc]; ring
    rw [this]
    field_simp
    linear_combination (4 * ki ^ 8 * kj ^ 8) * hσ
  rw [hsq, Real.sqrt_sq (by positivity)]
  ext
  · simp only; ring
  · simp only; rw [show 2 * cj - 2 * ci = 2 * (cj - ci) by ring, hc]; ring

section frame
variable {ka kb s : ℝ}

/-- `x` lies on the line through `z` with direction `d`. -/
def OnLine (x z d : ℝ × ℝ) : Prop := ∃ l : ℝ, x = z + l • d

/-- **Apex of piece `a`.** `c_a = s(-1, -r)` lies on `a`'s tangent at `z_ab` (contact with `b`, `c_b - c_a = 1/(k_a k_b)`)
and on its tangent at `z_am` (contact with `m`, `c_m - c_a = 1/(k_a k_m)`, `k_m = k_a + k_b`). -/
theorem apex_a (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    OnLine (s * (-1), s * (-r)) (0, 0) (2 / kb ^ 2, 2 * 1 / (ka * kb)) ∧
    OnLine (s * (-1), s * (-r)) (s * (-2), s * (-(2 * r + 1))) (2 / (ka + kb) ^ 2, 2 * 1 / (ka * (ka + kb))) := by
  intro r
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  refine ⟨⟨-s * kb ^ 2 / 2, ?_⟩, ⟨s * (ka + kb) ^ 2 / 2, ?_⟩⟩ <;>
    (ext <;> simp only [r, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;>
      field_simp <;> ring)

/-- **Apex of the mediant piece `m`.** `c_m = s(r-1, -2(r+1))` lies on `m`'s tangent at `z_am`
(`c_a - c_m = -1/(k_a k_m)`) and at `z_mb` (`c_b - c_m = 1/(k_m k_b)`). -/
theorem apex_m (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    OnLine (s * (r - 1), s * (-2 * (r + 1))) (s * (-2), s * (-(2 * r + 1)))
      (2 / ka ^ 2, 2 * (-1) / ((ka + kb) * ka)) ∧
    OnLine (s * (r - 1), s * (-2 * (r + 1))) (s * (2 * r), s * (-(r + 2)))
      (2 / kb ^ 2, 2 * 1 / ((ka + kb) * kb)) := by
  intro r
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  refine ⟨⟨s * (kb / ka + 1) * ka ^ 2 / 2, ?_⟩, ⟨-s * (kb / ka + 1) * kb ^ 2 / 2, ?_⟩⟩ <;>
    (ext <;> simp only [r, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;>
      field_simp <;> ring)

/-- **Apex of piece `b`.** `c_b = s(r, -1)` lies on `b`'s tangent at `z_mb` (`c_m - c_b = -1/(k_m k_b)`) and at
`z_ab` (`c_a - c_b = -1/(k_a k_b)`). -/
theorem apex_b (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    OnLine (s * r, s * (-1)) (s * (2 * r), s * (-(r + 2))) (2 / (ka + kb) ^ 2, 2 * (-1) / (kb * (ka + kb))) ∧
    OnLine (s * r, s * (-1)) (0, 0) (2 / ka ^ 2, 2 * (-1) / (kb * ka)) := by
  intro r
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  refine ⟨⟨-s * (kb / ka) * (ka + kb) ^ 2 / 2, ?_⟩, ⟨s * (kb / ka) * ka ^ 2 / 2, ?_⟩⟩ <;>
    (ext <;> simp only [r, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;>
      field_simp <;> ring)

end frame

/-- **Right angles at the contacts.** The tangents of `i` and `j` at their common contact are perpendicular
(`halfDir_ford` for `σ` and `-σ`). -/
theorem right_angles {ki kj σ : ℝ} (hi : 0 < ki) (hj : 0 < kj) (hσ : σ ^ 2 = 1) :
    (2 / kj ^ 2) * (2 / ki ^ 2) + (2 * σ / (ki * kj)) * (2 * (-σ) / (kj * ki)) = 0 := by
  have h1 : ki ≠ 0 := hi.ne'
  have h2 : kj ≠ 0 := hj.ne'
  field_simp
  linear_combination (-(4 * ki ^ 2 * kj ^ 2)) * hσ

/-- Shoelace (twice the signed area) of a polygon given by its vertex list. -/
def shoelace2 : List (ℝ × ℝ) → ℝ
  | [] => 0
  | (p :: l) => ((p :: l).zip (l ++ [p])).foldr (fun q acc => acc + (q.1.1 * q.2.2 - q.2.1 * q.1.2)) 0

/-- **Area of the hexagon `H(r)` is `3(r^2+r+1)`, and `= (3/2) area T(r)`** (`area T = 2(r^2+r+1)`). Orientation:
the vertex order `(0,0), c_a, z_am, c_m, z_mb, c_b` is counterclockwise. -/
theorem hexagon_area (r : ℝ) :
    shoelace2 [(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)] / 2
      = 3 * (r ^ 2 + r + 1) ∧
    shoelace2 [(0, 0), (-2, -(2 * r + 1)), (2 * r, -(r + 2))] / 2 = 2 * (r ^ 2 + r + 1) := by
  simp only [shoelace2, List.cons_append, List.nil_append, List.zip_cons_cons, List.zip_nil_right,
    List.foldr_cons, List.foldr_nil]
  constructor <;> ring

end SandpileL8
