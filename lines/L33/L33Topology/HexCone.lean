import L33Topology.CornerCone

/-!
# 11.4 corner sector: the hexagon's corner cone (L10 Theorem 5)

**Re-proved from L8** (`lines/L8/SandpileL8/Hexagon.lean`, `Hexagon2.lean`; statements and proofs copied verbatim, same
names, in `namespace L33.Hex`; the only change: the `linear_combination` coefficients in `halfDir_ford` and
`right_angles`, adapted to `field_simp`'s normal form at L33's Mathlib pin): `halfDir`, `fordCentre`, `tangentDir`, `halfDir_ford`, `OnLine`, `apex_a`, `apex_m`,
`apex_b`, `right_angles`, `apexY_a`, `apexY_m`, `apexY_b`. They say that the apexes `c_a`, `c_m`, `c_b` of L10 Theorem 5
lie on the LPS tangent lines (LPS Thm 5.5 direction rule, which L8 takes as a definition) at the contacts, so the
corner rays of the hexagon at a contact are along the tangent lines of the two fill arcs there.

**New here:**
* `hexP r`: the six vertices of `H(r) = (0,0), c_a, z_am, c_m, z_mb, c_b` (Theorem 5's closed form, as in L8's
  `hexagon_area`), and `swapC` for the Y side (`apexY_*`: the Y apexes are the coordinate swaps).
* `Cone z u w = {p | 0 ≤ cross u (p - z) ∧ 0 ≤ cross (p - z) w}`, convex.
* `hex_cone_am`, `hex_cone_mb`, `hexY_cone_am`, `hexY_cone_mb`: for `r ≥ 0` and any real scale `s` and translation
  `z₀`, the hexagon `z₀ + s H(r)` (P side and walls) or `z₀ + s swap(H(r))` (Y side) lies in the closed cone at the
  contact spanned by the rays to its two apexes, and that cone is convex (opening in `(0, π)`) when `s ≠ 0`.
* `corner_inside_cone`: `L33.corner_inside` with the half-plane hypothesis replaced by "the fill lies in a convex set
  inside the cone" and the tangent vectors positive multiples of the cone's edge vectors.
-/

open Set Function Complex TauCeti

namespace L33

namespace Hex

/-! ## Re-proved from L8 (`Hexagon.lean`, `Hexagon2.lean`) -/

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
    linear_combination (4 * ki ^ 2 * kj ^ 2) * hσ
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
  linear_combination (-4) * hσ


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

end Hex

/-! ## New: the corner cones of the hexagon -/

/-- The six vertices of `H(r)`: `(0,0), c_a, z_am, c_m, z_mb, c_b` (L10 Theorem 5, Theorem 2's frame). -/
def hexP (r : ℝ) : Fin 6 → ℂ :=
  ![0, ⟨-1, -r⟩, ⟨-2, -(2 * r + 1)⟩, ⟨r - 1, -2 * (r + 1)⟩, ⟨2 * r, -(r + 2)⟩, ⟨r, -1⟩]

/-- Coordinate swap (Y side). -/
def swapC (p : ℂ) : ℂ := ⟨p.im, p.re⟩

/-- The closed cone at `z` from edge `u` counterclockwise to edge `w`. -/
def Cone (z u w : ℂ) : Set ℂ := {p | 0 ≤ cross u (p - z) ∧ 0 ≤ cross (p - z) w}

theorem convex_cone (z u w : ℂ) : Convex ℝ (Cone z u w) := by
  intro x hx y hy p q hp hq hpq
  obtain ⟨hx1, hx2⟩ := hx
  obtain ⟨hy1, hy2⟩ := hy
  have e1 : cross u (p • x + q • y - z) = p * cross u (x - z) + q * cross u (y - z) := by
    simp only [cross, Complex.real_smul, Complex.add_re, Complex.add_im, Complex.sub_re,
      Complex.sub_im, Complex.re_ofReal_mul, Complex.im_ofReal_mul]
    linear_combination (u.re * z.im - u.im * z.re) * hpq
  have e2 : cross (p • x + q • y - z) w = p * cross (x - z) w + q * cross (y - z) w := by
    simp only [cross, Complex.real_smul, Complex.add_re, Complex.add_im, Complex.sub_re,
      Complex.sub_im, Complex.re_ofReal_mul, Complex.im_ofReal_mul]
    linear_combination (z.re * w.im - z.im * w.re) * hpq
  refine ⟨?_, ?_⟩
  · show 0 ≤ cross u (p • x + q • y - z)
    rw [e1]; positivity
  · show 0 ≤ cross (p • x + q • y - z) w
    rw [e2]; positivity

theorem hull_subset_cone {ι : Type*} {f : ι → ℂ} {z u w : ℂ} (h : ∀ i, f i ∈ Cone z u w) :
    convexHull ℝ (range f) ⊆ Cone z u w :=
  convexHull_min (range_subset_iff.mpr h) (convex_cone z u w)

section hex

variable {r : ℝ} (s : ℝ) (z₀ : ℂ)

/-- **P side (and walls), corner at `z_am`.** `z₀ + s H(r)` lies in the cone at `z_am` from the ray to `c_m`
counterclockwise to the ray to `c_a`. -/
theorem hex_cone_am (hr : 0 ≤ r) :
    convexHull ℝ (range fun i => z₀ + s * hexP r i) ⊆
      Cone (z₀ + s * hexP r 2) (s * (hexP r 3 - hexP r 2)) (s * (hexP r 1 - hexP r 2)) := by
  refine hull_subset_cone fun i => ?_
  have h1 := mul_nonneg (sq_nonneg s) hr
  have h2 := mul_nonneg h1 hr
  fin_cases i <;>
    simp [Cone, hexP, cross, Complex.mul_re, Complex.mul_im] <;> constructor <;>
    nlinarith [sq_nonneg s]

/-- **P side (and walls), corner at `z_mb`**: from the ray to `c_b` counterclockwise to the ray to `c_m`. -/
theorem hex_cone_mb (hr : 0 ≤ r) :
    convexHull ℝ (range fun i => z₀ + s * hexP r i) ⊆
      Cone (z₀ + s * hexP r 4) (s * (hexP r 5 - hexP r 4)) (s * (hexP r 3 - hexP r 4)) := by
  refine hull_subset_cone fun i => ?_
  have h1 := mul_nonneg (sq_nonneg s) hr
  have h2 := mul_nonneg h1 hr
  fin_cases i <;>
    simp [Cone, hexP, cross, Complex.mul_re, Complex.mul_im] <;> constructor <;>
    nlinarith [sq_nonneg s]

/-- **Y side, corner at `z_am`** (coordinates swapped, so the orientation flips): from the ray to `c_a`
counterclockwise to the ray to `c_m`. -/
theorem hexY_cone_am (hr : 0 ≤ r) :
    convexHull ℝ (range fun i => z₀ + s * swapC (hexP r i)) ⊆
      Cone (z₀ + s * swapC (hexP r 2)) (s * (swapC (hexP r 1) - swapC (hexP r 2)))
        (s * (swapC (hexP r 3) - swapC (hexP r 2))) := by
  refine hull_subset_cone fun i => ?_
  have h1 := mul_nonneg (sq_nonneg s) hr
  have h2 := mul_nonneg h1 hr
  fin_cases i <;>
    simp [Cone, hexP, swapC, cross, Complex.mul_re, Complex.mul_im] <;> constructor <;>
    nlinarith [sq_nonneg s]

/-- **Y side, corner at `z_mb`**: from the ray to `c_m` counterclockwise to the ray to `c_b`. -/
theorem hexY_cone_mb (hr : 0 ≤ r) :
    convexHull ℝ (range fun i => z₀ + s * swapC (hexP r i)) ⊆
      Cone (z₀ + s * swapC (hexP r 4)) (s * (swapC (hexP r 3) - swapC (hexP r 4)))
        (s * (swapC (hexP r 5) - swapC (hexP r 4))) := by
  refine hull_subset_cone fun i => ?_
  have h1 := mul_nonneg (sq_nonneg s) hr
  have h2 := mul_nonneg h1 hr
  fin_cases i <;>
    simp [Cone, hexP, swapC, cross, Complex.mul_re, Complex.mul_im] <;> constructor <;>
    nlinarith [sq_nonneg s]

/-- The four corners are convex (opening in `(0, π)`) for `s ≠ 0`. -/
theorem hex_corners_open (hr : 0 ≤ r) (hs : s ≠ 0) :
    0 < cross (s * (hexP r 3 - hexP r 2)) (s * (hexP r 1 - hexP r 2)) ∧
    0 < cross (s * (hexP r 5 - hexP r 4)) (s * (hexP r 3 - hexP r 4)) ∧
    0 < cross (s * (swapC (hexP r 1) - swapC (hexP r 2))) (s * (swapC (hexP r 3) - swapC (hexP r 2))) ∧
    0 < cross (s * (swapC (hexP r 3) - swapC (hexP r 4))) (s * (swapC (hexP r 5) - swapC (hexP r 4))) := by
  have hs2 : 0 < s ^ 2 := by positivity
  have h1 := mul_nonneg hs2.le hr
  have h2 := mul_nonneg h1 hr
  refine ⟨?_, ?_, ?_, ?_⟩ <;> simp [hexP, swapC, cross, Complex.mul_re, Complex.mul_im] <;> nlinarith

end hex

theorem cross_ofReal_mul_left (k : ℝ) (u w : ℂ) : cross (k * u) w = k * cross u w := by
  simp only [cross, Complex.re_ofReal_mul, Complex.im_ofReal_mul]; ring

theorem cross_ofReal_mul_right (k : ℝ) (u w : ℂ) : cross u (k * w) = k * cross u w := by
  simp only [cross, Complex.re_ofReal_mul, Complex.im_ofReal_mul]; ring

theorem cross_add_right (u w w' : ℂ) : cross u (w + w') = cross u w + cross u w' := by
  simp only [cross, Complex.add_re, Complex.add_im]; ring

theorem cross_add_left (u u' w : ℂ) : cross (u + u') w = cross u w + cross u' w := by
  simp only [cross, Complex.add_re, Complex.add_im]; ring

theorem cross_self (u : ℂ) : cross u u = 0 := by simp only [cross]; ring

/-- **11.4 corner sector, cone form.** Two C¹ arcs from the corner `a` with tangent vectors positive multiples of the
edges `u` (arc `c₀`) and `w` (arc `c₁`) of a convex cone at `a`, and the filled curve inside a set `K` inside that cone.
Then every direction `p u + q w` (`p, q > 0`) strictly inside the corner points into the inside near `a`. -/
theorem corner_inside_cone {a b : ℂ} {c₀ c₁ : Path a b} {u w v₀ v₁ : ℂ} {K : Set ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁) (h₀₁ : range c₀ ∩ range c₁ = {a, b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) {k₀ k₁ : ℝ} (l₀ : 0 < k₀) (l₁ : 0 < k₁)
    (hv₀ : v₀ = k₀ * u) (hv₁ : v₁ = k₁ * w) (huw : 0 < cross u w)
    (hF : filledHull (range c₀ ∪ range c₁) ⊆ K) (hK : K ⊆ Cone a u w)
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ,
      a + (t : ℂ) * (p * u + q * w) ∈ inside (range c₀ ∪ range c₁) := by
  subst hv₀ hv₁
  refine corner_inside h₀ h₁ h₀₁ d₀ d₁ ?_ (fun x hx => ?_) ?_ ?_
  · rw [cross_ofReal_mul_left, cross_ofReal_mul_right]; positivity
  · have := (hK (hF hx)).1
    show 0 ≤ cross (k₀ * u) (x - a)
    rw [cross_ofReal_mul_left]; positivity
  · rw [cross_ofReal_mul_left, cross_add_right, cross_ofReal_mul_right, cross_ofReal_mul_right,
      cross_self]
    have := mul_pos hq huw
    nlinarith
  · rw [cross_ofReal_mul_right, cross_add_left, cross_ofReal_mul_left, cross_ofReal_mul_left,
      cross_self]
    have := mul_pos hp huw
    nlinarith

/-- **11.4 corner sector at `z_am`, P side and walls.** The fill's boundary near `z_am = z₀ + s z_am` consists of
`m`'s arc `c₀` (tangent a positive multiple of `c_m - z_am`) and `a`'s arc `c₁` (tangent a positive multiple of
`c_a - z_am`): LPS Thm 5.5 with L10 Theorem 5 (input). The filled fill lies in its hexagon (LPS Thm 7.1, input). Then
every direction `p (c_m - z_am) + q (c_a - z_am)`, `p, q > 0`, points into the inside of the fill near `z_am`. -/
theorem fill_corner_am {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * hexP r 2) b} {v₀ v₁ : ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁) (h₀₁ : range c₀ ∩ range c₁ = {z₀ + s * hexP r 2, b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) {k₀ k₁ : ℝ} (l₀ : 0 < k₀) (l₁ : 0 < k₁)
    (hv₀ : v₀ = k₀ * (s * (hexP r 3 - hexP r 2))) (hv₁ : v₁ = k₁ * (s * (hexP r 1 - hexP r 2)))
    (hF : filledHull (range c₀ ∪ range c₁) ⊆ convexHull ℝ (range fun i => z₀ + s * hexP r i))
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ, z₀ + s * hexP r 2 +
      (t : ℂ) * (p * (s * (hexP r 3 - hexP r 2)) + q * (s * (hexP r 1 - hexP r 2))) ∈
        inside (range c₀ ∪ range c₁) :=
  corner_inside_cone h₀ h₁ h₀₁ d₀ d₁ l₀ l₁ hv₀ hv₁ (hex_corners_open s hr hs).1 hF
    (hex_cone_am s z₀ hr) hp hq

/-- **11.4 corner sector at `z_mb`, P side and walls.** `c₀` is `b`'s arc (tangent a positive multiple of
`c_b - z_mb`), `c₁` is `m`'s arc (tangent a positive multiple of `c_m - z_mb`). -/
theorem fill_corner_mb {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * hexP r 4) b} {v₀ v₁ : ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁) (h₀₁ : range c₀ ∩ range c₁ = {z₀ + s * hexP r 4, b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) {k₀ k₁ : ℝ} (l₀ : 0 < k₀) (l₁ : 0 < k₁)
    (hv₀ : v₀ = k₀ * (s * (hexP r 5 - hexP r 4))) (hv₁ : v₁ = k₁ * (s * (hexP r 3 - hexP r 4)))
    (hF : filledHull (range c₀ ∪ range c₁) ⊆ convexHull ℝ (range fun i => z₀ + s * hexP r i))
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ, z₀ + s * hexP r 4 +
      (t : ℂ) * (p * (s * (hexP r 5 - hexP r 4)) + q * (s * (hexP r 3 - hexP r 4))) ∈
        inside (range c₀ ∪ range c₁) :=
  corner_inside_cone h₀ h₁ h₀₁ d₀ d₁ l₀ l₁ hv₀ hv₁ (hex_corners_open s hr hs).2.1 hF
    (hex_cone_mb s z₀ hr) hp hq

/-- **11.4 corner sector at `z_am`, Y side** (swapped coordinates, any sign of the scale). `c₀` is `a`'s arc
(tangent a positive multiple of `swap c_a - swap z_am`), `c₁` is `m`'s arc (`swap c_m - swap z_am`). -/
theorem fillY_corner_am {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * swapC (hexP r 2)) b} {v₀ v₁ : ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁)
    (h₀₁ : range c₀ ∩ range c₁ = {z₀ + s * swapC (hexP r 2), b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) {k₀ k₁ : ℝ} (l₀ : 0 < k₀) (l₁ : 0 < k₁)
    (hv₀ : v₀ = k₀ * (s * (swapC (hexP r 1) - swapC (hexP r 2))))
    (hv₁ : v₁ = k₁ * (s * (swapC (hexP r 3) - swapC (hexP r 2))))
    (hF : filledHull (range c₀ ∪ range c₁) ⊆
      convexHull ℝ (range fun i => z₀ + s * swapC (hexP r i)))
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ, z₀ + s * swapC (hexP r 2) +
      (t : ℂ) * (p * (s * (swapC (hexP r 1) - swapC (hexP r 2))) +
        q * (s * (swapC (hexP r 3) - swapC (hexP r 2)))) ∈ inside (range c₀ ∪ range c₁) :=
  corner_inside_cone h₀ h₁ h₀₁ d₀ d₁ l₀ l₁ hv₀ hv₁ (hex_corners_open s hr hs).2.2.1 hF
    (hexY_cone_am s z₀ hr) hp hq

/-- **11.4 corner sector at `z_mb`, Y side.** `c₀` is `m`'s arc (`swap c_m - swap z_mb`), `c₁` is `b`'s arc
(`swap c_b - swap z_mb`). -/
theorem fillY_corner_mb {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * swapC (hexP r 4)) b} {v₀ v₁ : ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁)
    (h₀₁ : range c₀ ∩ range c₁ = {z₀ + s * swapC (hexP r 4), b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) {k₀ k₁ : ℝ} (l₀ : 0 < k₀) (l₁ : 0 < k₁)
    (hv₀ : v₀ = k₀ * (s * (swapC (hexP r 3) - swapC (hexP r 4))))
    (hv₁ : v₁ = k₁ * (s * (swapC (hexP r 5) - swapC (hexP r 4))))
    (hF : filledHull (range c₀ ∪ range c₁) ⊆
      convexHull ℝ (range fun i => z₀ + s * swapC (hexP r i)))
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ, z₀ + s * swapC (hexP r 4) +
      (t : ℂ) * (p * (s * (swapC (hexP r 3) - swapC (hexP r 4))) +
        q * (s * (swapC (hexP r 5) - swapC (hexP r 4)))) ∈ inside (range c₀ ∪ range c₁) :=
  corner_inside_cone h₀ h₁ h₀₁ d₀ d₁ l₀ l₁ hv₀ hv₁ (hex_corners_open s hr hs).2.2.2 hF
    (hexY_cone_mb s z₀ hr) hp hq

end L33
