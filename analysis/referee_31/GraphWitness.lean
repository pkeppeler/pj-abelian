import L33Topology.GraphSides

/-! R30 (docs/referee_31.md sec. 10): a Lean instance of `L33.meets_inside_of_graph` (L33 98b83f6),
the hand witness of L33's STATUS: `J` the unit circle, box `(-1/2, 1/2) × (1/2, 3/2)`,
`f x = √(1 - x²)`, `q = 6/5 i`, `A = {4/5 i}`. Every hypothesis is discharged; the conclusion
is then `4/5 i ∈ inside J`. -/

open Set Complex TauCeti

namespace R31

theorem graph_hyp : Metric.sphere (0 : ℂ) 1 ∩ L33.box (-1/2) (1/2) (1/2) (3/2) =
    {z ∈ L33.box (-1/2) (1/2) (1/2) (3/2) | z.im = Real.sqrt (1 - z.re ^ 2)} := by
  ext z
  have hn : ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]; ring
  constructor
  · rintro ⟨hz, hb⟩
    refine ⟨hb, ?_⟩
    have h1 : ‖z‖ = 1 := by simpa using hz
    have him : 0 ≤ z.im := by have := hb.2.1; linarith
    have : z.im ^ 2 = 1 - z.re ^ 2 := by nlinarith [hn, h1]
    rw [← this, Real.sqrt_sq him]
  · rintro ⟨hb, hz⟩
    refine ⟨?_, hb⟩
    have hre := hb.1
    have h1 : 0 ≤ 1 - z.re ^ 2 := by nlinarith [hre.1, hre.2]
    have : z.im ^ 2 = 1 - z.re ^ 2 := by rw [hz, Real.sq_sqrt h1]
    have h2 : ‖z‖ ^ 2 = 1 := by rw [hn, this]; ring
    have h3 : ‖z‖ = 1 := by
      have := norm_nonneg z
      nlinarith [sq_nonneg (‖z‖ - 1), sq_nonneg (‖z‖ + 1)]
    simpa using h3

theorem graph_witness :
    ({((4 : ℝ) / 5 : ℂ) * I} ∩ L33.inside (Metric.sphere (0 : ℂ) 1)).Nonempty := by
  refine L33.meets_inside_of_graph (x₁ := -1/2) (x₂ := 1/2) (y₁ := 1/2) (y₂ := 3/2)
    (f := fun x => Real.sqrt (1 - x ^ 2)) (isJordanCurve_sphere 0 one_pos) (by norm_num)
    (by fun_prop) ?_ ?_ graph_hyp (q := ((6 : ℝ) / 5 : ℂ) * I) ?_ ?_ ?_ ?_
  · intro x hx
    have : (1 / 2 : ℝ) ^ 2 < 1 - x ^ 2 := by nlinarith [hx.1, hx.2]
    calc (1 / 2 : ℝ) = Real.sqrt ((1 / 2) ^ 2) := by rw [Real.sqrt_sq (by norm_num)]
      _ < Real.sqrt (1 - x ^ 2) := Real.sqrt_lt_sqrt (by positivity) this
  · intro x hx
    have : Real.sqrt (1 - x ^ 2) ≤ 1 := by
      rw [Real.sqrt_le_one]; nlinarith [sq_nonneg x]
    linarith
  · refine ⟨?_, ?_⟩ <;> simp <;> norm_num
  · simp; norm_num
  · intro z hz _
    have h1 : ‖z‖ = 1 := by simpa using hz
    have : |z.im| ≤ 1 := h1 ▸ Complex.abs_im_le_norm z
    simp; linarith [le_abs_self z.im]
  · refine ⟨((4 : ℝ) / 5 : ℂ) * I, rfl, ⟨?_, ?_⟩, ?_⟩
    · simp; norm_num
    · simp; norm_num
    · simp; norm_num

end R31

#print axioms R31.graph_witness
