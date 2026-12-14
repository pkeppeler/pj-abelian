import L33Topology.CornerSectors

/-!
# 11.4 corner sector: which sector is the inside

lines/L10/NOTES.md sec. 11.4 l. 937-944 and L33 NOTES item 2 (ii). The fill `F` lies in its hexagon `Z`
(LPS Thm 7.1, an input), and `Z` lies in the closed cone at the corner spanned by the rays to the two apexes. So
the inside of `F` lies on one side of the tangent line `l_m`, and the reflex sector at the corner cannot be the
inside. With `L33.corner_sectors`, every direction strictly inside the convex corner points into the inside.

* `L33.cross u w = u.re * w.im - u.im * w.re` (`= Im (conj u * w)`).
* `L33.corner_inside`: two C¹ arcs `c₀, c₁` from the corner `a`, tangent vectors `v₀, v₁` with
  `cross v₀ v₁ > 0` (convex corner, opening in `(0, π)`), and the filled curve on the left of `v₀`
  (`filledHull ⊆ {w | 0 ≤ cross v₀ (w - a)}`). Then for every direction `d` strictly between `v₀` and `v₁`
  (`cross v₀ d > 0`, `cross d v₁ > 0`), `a + t d` is in the inside for all small `t > 0`.
-/

open Set Function Filter Topology Complex Metric TauCeti

namespace L33

/-- Cross product of plane vectors. -/
def cross (u w : ℂ) : ℝ := u.re * w.im - u.im * w.re

theorem cross_polar {u a : ℂ} {β : ℝ} (hu : u = ‖u‖ * exp (β * I)) (t θ : ℝ) :
    cross u (polar a t θ - a) = ‖u‖ * t * Real.sin (θ - β) := by
  have hre : u.re = ‖u‖ * Real.cos β := by
    conv_lhs => rw [hu]
    simp [Complex.mul_re, exp_ofReal_mul_I_re, exp_ofReal_mul_I_im]
  have him : u.im = ‖u‖ * Real.sin β := by
    conv_lhs => rw [hu]
    simp [Complex.mul_im, exp_ofReal_mul_I_re, exp_ofReal_mul_I_im]
  simp only [cross, polar, add_sub_cancel_left, hre, him, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, exp_ofReal_mul_I_re, exp_ofReal_mul_I_im, Real.sin_sub]
  ring

theorem polar_cross {u a : ℂ} {β : ℝ} (hu : u = ‖u‖ * exp (β * I)) (t θ : ℝ) :
    cross (polar a t θ - a) u = ‖u‖ * t * Real.sin (β - θ) := by
  have h := cross_polar (a := a) hu t θ
  have e : cross (polar a t θ - a) u = - cross u (polar a t θ - a) := by simp only [cross]; ring
  rw [e, h, show β - θ = -(θ - β) by ring, Real.sin_neg]; ring

theorem polar_zero (ρ θ : ℝ) : polar 0 ρ θ - 0 = polar 0 ρ θ := sub_zero _

theorem polar_zero_eq {v : ℂ} {θ : ℝ} (h : v = ‖v‖ * exp (θ * I)) : polar 0 ‖v‖ θ = v := by
  unfold polar; rw [zero_add]; exact h.symm

theorem polar_scale (a : ℂ) {d : ℂ} {φ : ℝ} (hd : d = ‖d‖ * exp (φ * I)) (t : ℝ) :
    a + t * d = polar a (t * ‖d‖) φ := by
  unfold polar; conv_lhs => rw [hd]
  push_cast; ring

/-- A unit-free angle for a nonzero vector, relative to `v₀ = ‖v₀‖ e^{iβ₀}`. -/
theorem dir_angle {v₀ d : ℂ} {β₀ : ℝ} (e₀ : v₀ = ‖v₀‖ * exp (β₀ * I)) (n₀ : v₀ ≠ 0) :
    d = ‖d‖ * exp ((β₀ + arg (d / v₀) : ℝ) * I) := by
  have h := eq_polar_of_dir (a := 0) (z := d) e₀ n₀
  simp only [sub_zero] at h
  conv_lhs => rw [h]
  simp [polar]

theorem sin_pos_angle {x : ℝ} (h1 : -Real.pi < x) (h : 0 < Real.sin x) : 0 < x := by
  by_contra hx
  push Not at hx
  exact absurd (Real.sin_nonpos_of_nonpos_of_neg_pi_le hx h1.le) (not_le.mpr h)

/-- **11.4 corner sector.** `c₀, c₁` from `a` to `b`, meeting only at `a, b`, C¹ at `a` with tangent vectors
`v₀, v₁`, convex corner `cross v₀ v₁ > 0`, and the filled curve on the left of `v₀`. Then every direction `d`
strictly between `v₀` and `v₁` points into the inside near `a`. -/
theorem corner_inside {a b : ℂ} {c₀ c₁ : Path a b} {v₀ v₁ : ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁) (h₀₁ : range c₀ ∩ range c₁ = {a, b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) (hopen : 0 < cross v₀ v₁)
    (hZ : filledHull (range c₀ ∪ range c₁) ⊆ {w | 0 ≤ cross v₀ (w - a)})
    {d : ℂ} (hd₀ : 0 < cross v₀ d) (hd₁ : 0 < cross d v₁) :
    ∃ r > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) r, a + (t : ℂ) * d ∈ inside (range c₀ ∪ range c₁) := by
  have hπ := Real.pi_pos
  have n₀ : v₀ ≠ 0 := by rintro rfl; simp [cross] at hopen
  have n₁ : v₁ ≠ 0 := by rintro rfl; simp [cross] at hopen
  have nd : d ≠ 0 := by rintro rfl; simp [cross] at hd₀
  set β₀ := arg v₀
  have e₀ : v₀ = ‖v₀‖ * exp (β₀ * I) := (norm_mul_exp_arg_mul_I v₀).symm
  set B := arg (v₁ / v₀)
  set A := arg (d / v₀)
  have e₁ : v₁ = ‖v₁‖ * exp ((β₀ + B : ℝ) * I) := dir_angle e₀ n₀
  have ed : d = ‖d‖ * exp ((β₀ + A : ℝ) * I) := dir_angle e₀ n₀
  have pv₀ : 0 < ‖v₀‖ := norm_pos_iff.mpr n₀
  have pv₁ : 0 < ‖v₁‖ := norm_pos_iff.mpr n₁
  have pd : 0 < ‖d‖ := norm_pos_iff.mpr nd
  -- the three cross products as sines
  have cB : cross v₀ v₁ = ‖v₀‖ * ‖v₁‖ * Real.sin B := by
    have := cross_polar (a := 0) e₀ ‖v₁‖ (β₀ + B)
    rw [polar_zero, polar_zero_eq e₁] at this
    rw [this, show β₀ + B - β₀ = B by ring]
  have cA : cross v₀ d = ‖v₀‖ * ‖d‖ * Real.sin A := by
    have := cross_polar (a := 0) e₀ ‖d‖ (β₀ + A)
    rw [polar_zero, polar_zero_eq ed] at this
    rw [this, show β₀ + A - β₀ = A by ring]
  have cBA : cross d v₁ = ‖v₁‖ * ‖d‖ * Real.sin (B - A) := by
    have := polar_cross (a := 0) e₁ ‖d‖ (β₀ + A)
    rw [polar_zero, polar_zero_eq ed] at this
    rw [this, show β₀ + B - (β₀ + A) = B - A by ring]
  have sB : 0 < Real.sin B := by
    rw [cB] at hopen; exact pos_of_mul_pos_right hopen (by positivity)
  have sA : 0 < Real.sin A := by
    rw [cA] at hd₀; exact pos_of_mul_pos_right hd₀ (by positivity)
  have sBA : 0 < Real.sin (B - A) := by
    rw [cBA] at hd₁; exact pos_of_mul_pos_right hd₁ (by positivity)
  have hB0 : 0 < B := sin_pos_angle (neg_pi_lt_arg _) sB
  have hA0 : 0 < A := sin_pos_angle (neg_pi_lt_arg _) sA
  have hBπ : B < Real.pi := lt_of_le_of_ne (arg_le_pi _)
    (by intro h; rw [h, Real.sin_pi] at sB; exact lt_irrefl 0 sB)
  have hAπ : A < Real.pi := lt_of_le_of_ne (arg_le_pi _)
    (by intro h; rw [h, Real.sin_pi] at sA; exact lt_irrefl 0 sA)
  have hAB : 0 < B - A := sin_pos_angle (by linarith) sBA
  -- the reflex direction: angle `β₀ - π/2 + 2π`
  obtain ⟨r, hr, h⟩ := corner_sectors (β₀ := β₀) (β₁ := β₀ + B) (φ₀ := β₀ + A) (φ₁ := β₀ + (B / 2 - Real.pi / 2) + 2 * Real.pi)
    h₀ h₁ h₀₁ n₀ n₁ d₀ d₁ e₀ e₁ ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
  rcases h with h | h
  · refine ⟨r / ‖d‖, by positivity, fun t ht => ?_⟩
    rw [polar_scale a ed t]
    have : t * ‖d‖ ∈ Ioo 0 r := ⟨by nlinarith [ht.1], by
      have := ht.2; rwa [lt_div_iff₀ pd] at this⟩
    exact (h _ this).1
  · exfalso
    have hin := (h (r / 2) ⟨by linarith, by linarith⟩).2
    have hc := hZ hin.1
    simp only [mem_ofPred_eq] at hc
    rw [cross_polar e₀, show β₀ + (B / 2 - Real.pi / 2) + 2 * Real.pi - β₀ = (B / 2 - Real.pi / 2) + 2 * Real.pi by ring,
      Real.sin_add_two_pi] at hc
    have : Real.sin (B / 2 - Real.pi / 2) < 0 :=
      Real.sin_neg_of_neg_of_neg_pi_lt (by linarith) (by linarith)
    have : 0 < ‖v₀‖ * (r / 2) := by positivity
    nlinarith

end L33
