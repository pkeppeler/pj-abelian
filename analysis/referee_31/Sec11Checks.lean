import L33Topology.GraphSides
import L33Topology.HexCone

/-! R30 (docs/referee_31.md sec. 11), against L33 1912ce9.
1. `graph_witness_mirror`: L33's hand witness for `meets_inside_of_graph_mirror`, all hypotheses discharged.
2. The three corner compositions that L33 states as "the same one-line composition" but leaves uncomposed:
   `fill_corner_mb` (P side / walls, corner z_mb), `fillY_corner_am`, `fillY_corner_mb` (Y side, swapped
   coordinates). Each is `corner_inside_cone` with the matching `hex*_cone_*` and component of
   `hex_corners_open`; if an edge order or a component did not match, these would not compile. -/

open Set Complex TauCeti

namespace R31

theorem graph_hyp_mirror : Metric.sphere (0 : ℂ) 1 ∩ L33.box (-1/2) (1/2) (-3/2) (-1/2) =
    {z ∈ L33.box (-1/2) (1/2) (-3/2) (-1/2) | z.im = -Real.sqrt (1 - z.re ^ 2)} := by
  ext z
  have hn : ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]; ring
  constructor
  · rintro ⟨hz, hb⟩
    refine ⟨hb, ?_⟩
    have h1 : ‖z‖ = 1 := by simpa using hz
    have him : 0 ≤ -z.im := by have := hb.2.2; linarith
    have : (-z.im) ^ 2 = 1 - z.re ^ 2 := by nlinarith [hn, h1]
    rw [← this, Real.sqrt_sq him]; ring
  · rintro ⟨hb, hz⟩
    refine ⟨?_, hb⟩
    have hre := hb.1
    have h1 : 0 ≤ 1 - z.re ^ 2 := by nlinarith [hre.1, hre.2]
    have : z.im ^ 2 = 1 - z.re ^ 2 := by rw [hz, neg_sq, Real.sq_sqrt h1]
    have h2 : ‖z‖ ^ 2 = 1 := by rw [hn, this]; ring
    have h3 : ‖z‖ = 1 := by
      have := norm_nonneg z
      nlinarith [sq_nonneg (‖z‖ - 1), sq_nonneg (‖z‖ + 1)]
    simpa using h3

theorem graph_witness_mirror :
    ({(-(3 : ℝ) / 5 : ℂ) * I} ∩ L33.inside (Metric.sphere (0 : ℂ) 1)).Nonempty := by
  refine L33.meets_inside_of_graph_mirror (x₁ := -1/2) (x₂ := 1/2) (y₁ := -3/2) (y₂ := -1/2)
    (f := fun x => -Real.sqrt (1 - x ^ 2)) (isJordanCurve_sphere 0 one_pos) (by norm_num)
    (by fun_prop) ?_ ?_ graph_hyp_mirror (q := (-(6 : ℝ) / 5 : ℂ) * I) ?_ ?_ ?_ ?_
  · intro x hx
    have : Real.sqrt (1 - x ^ 2) ≤ 1 := by
      rw [Real.sqrt_le_one]; nlinarith [sq_nonneg x]
    linarith
  · intro x hx
    have : (1 / 2 : ℝ) ^ 2 < 1 - x ^ 2 := by nlinarith [hx.1, hx.2]
    have h : (1 / 2 : ℝ) < Real.sqrt (1 - x ^ 2) := by
      calc (1 / 2 : ℝ) = Real.sqrt ((1 / 2) ^ 2) := by rw [Real.sqrt_sq (by norm_num)]
        _ < Real.sqrt (1 - x ^ 2) := Real.sqrt_lt_sqrt (by positivity) this
    linarith
  · refine ⟨?_, ?_⟩ <;> simp <;> norm_num
  · simp; norm_num
  · intro z hz _
    have h1 : ‖z‖ = 1 := by simpa using hz
    have : |z.im| ≤ 1 := h1 ▸ Complex.abs_im_le_norm z
    simp; linarith [neg_abs_le z.im]
  · refine ⟨(-(3 : ℝ) / 5 : ℂ) * I, rfl, ⟨?_, ?_⟩, ?_⟩
    · simp; norm_num
    · simp; norm_num
    · simp; norm_num

open L33 in
/-- P side / walls, corner at `z_mb`: directions `p (c_b - z_mb) + q (c_m - z_mb)` point into the fill. -/
theorem fill_corner_mb {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * hexP r 4) b} {v₀ v₁ : ℂ}
    (h₀ : Function.Injective c₀) (h₁ : Function.Injective c₁)
    (h₀₁ : range c₀ ∩ range c₁ = {z₀ + s * hexP r 4, b})
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) {k₀ k₁ : ℝ} (l₀ : 0 < k₀) (l₁ : 0 < k₁)
    (hv₀ : v₀ = k₀ * (s * (hexP r 5 - hexP r 4))) (hv₁ : v₁ = k₁ * (s * (hexP r 3 - hexP r 4)))
    (hF : filledHull (range c₀ ∪ range c₁) ⊆ convexHull ℝ (range fun i => z₀ + s * hexP r i))
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ, z₀ + s * hexP r 4 +
      (t : ℂ) * (p * (s * (hexP r 5 - hexP r 4)) + q * (s * (hexP r 3 - hexP r 4))) ∈
        inside (range c₀ ∪ range c₁) :=
  corner_inside_cone h₀ h₁ h₀₁ d₀ d₁ l₀ l₁ hv₀ hv₁ (hex_corners_open s hr hs).2.1 hF
    (hex_cone_mb s z₀ hr) hp hq

open L33 in
/-- Y side, corner at `z_am` (swapped coordinates, any sign of the scale). -/
theorem fillY_corner_am {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * swapC (hexP r 2)) b} {v₀ v₁ : ℂ}
    (h₀ : Function.Injective c₀) (h₁ : Function.Injective c₁)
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

open L33 in
/-- Y side, corner at `z_mb`. -/
theorem fillY_corner_mb {r s : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (z₀ : ℂ) {b : ℂ}
    {c₀ c₁ : Path (z₀ + s * swapC (hexP r 4)) b} {v₀ v₁ : ℂ}
    (h₀ : Function.Injective c₀) (h₁ : Function.Injective c₁)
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

end R31

#print axioms R31.graph_witness_mirror
#print axioms R31.fill_corner_mb
#print axioms R31.fillY_corner_am
#print axioms R31.fillY_corner_mb
