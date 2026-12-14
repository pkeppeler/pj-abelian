import L37LPS.ApCurve

/-!
# Apollonian curves of a control triangle

`apCurve a c b`: the curve of LPS GAFA sec. 6's recursion with endpoints `a, b` and endpoint-tangent
intersection `c`. It is the affine image of the standard curve: in coordinates `(x, y)` relative to
`(a; b − a, c − a)`. Proved here:
- it is a path from `a` to `b` (`apPath`);
- it is injective when `a, b, c` are not collinear (`apCurve_injective`), so its image is an arc
  (`apCurve_isArc`, in L33's `IsArc` form);
- it lies in the closed triangle `conv {a, b, c}` (`apCurve_mem_convexHull`).
-/

namespace L37

open Set Function

noncomputable section

/-- L33's arc notion (`lines/L33/L33Topology/IsArc.lean`), restated verbatim so the statements match. -/
def IsArc (A : Set ℂ) (x y : ℂ) : Prop := ∃ γ : Path x y, Injective γ ∧ range γ = A

/-- The curve of the control triangle `(a, c, b)`. -/
def apCurve (a c b : ℂ) (t : unitInterval) : ℂ :=
  a + ((stdCurve.1 t).1 : ℂ) * (b - a) + ((3 / 4 * (stdCurve.1 t).2 : ℝ) : ℂ) * (c - a)

theorem continuous_apCurve (a c b : ℂ) : Continuous (apCurve a c b) := by
  unfold apCurve
  have h := stdCurve.1.continuous
  fun_prop

theorem apCurve_zero (a c b : ℂ) : apCurve a c b 0 = a := by simp [apCurve, stdCurve_zero]
theorem apCurve_one (a c b : ℂ) : apCurve a c b 1 = b := by simp [apCurve, stdCurve_one]

/-- The curve as a `Path a b`. -/
def apPath (a c b : ℂ) : Path a b where
  toFun := apCurve a c b
  continuous_toFun := continuous_apCurve a c b
  source' := apCurve_zero a c b
  target' := apCurve_one a c b

/-- Non-collinearity of `a, b, c`. -/
def NonColl (a c b : ℂ) : Prop := (b - a).re * (c - a).im - (b - a).im * (c - a).re ≠ 0

theorem apCurve_injective {a c b : ℂ} (h : NonColl a c b) : Injective (apCurve a c b) := by
  intro t₁ t₂ e
  apply stdCurve_injective
  have e' : (((stdCurve.1 t₁).1 - (stdCurve.1 t₂).1 : ℝ) : ℂ) * (b - a) +
      ((3 / 4 * ((stdCurve.1 t₁).2 - (stdCurve.1 t₂).2) : ℝ) : ℂ) * (c - a) = 0 := by
    simp only [apCurve] at e
    push_cast at e ⊢
    linear_combination e
  have hre := congrArg Complex.re e'
  have him := congrArg Complex.im e'
  simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero,
    Complex.add_im, Complex.mul_im, add_zero, Complex.zero_re, Complex.zero_im] at hre him
  unfold NonColl at h
  have hp : ((stdCurve.1 t₁).1 - (stdCurve.1 t₂).1) *
      ((b - a).re * (c - a).im - (b - a).im * (c - a).re) = 0 := by
    linear_combination (c - a).im * hre - (c - a).re * him
  have hq : (3 / 4 * ((stdCurve.1 t₁).2 - (stdCurve.1 t₂).2)) *
      ((b - a).re * (c - a).im - (b - a).im * (c - a).re) = 0 := by
    linear_combination -(b - a).im * hre + (b - a).re * him
  have hp0 := (mul_eq_zero.mp hp).resolve_right h
  have hq0 := (mul_eq_zero.mp hq).resolve_right h
  exact Prod.ext (by linarith) (by linarith)

/-- **The Apollonian curve of a non-degenerate control triangle is an arc from `a` to `b`.** -/
theorem apCurve_isArc {a c b : ℂ} (h : NonColl a c b) : IsArc (range (apCurve a c b)) a b :=
  ⟨apPath a c b, apCurve_injective h, rfl⟩

/-- The curve lies in the closed triangle `conv {a, b, c}`. -/
theorem apCurve_mem_convexHull (a c b : ℂ) (t : unitInterval) :
    apCurve a c b t ∈ convexHull ℝ {a, b, c} := by
  obtain ⟨h1, h2, h3⟩ := stdCurve_mem_Tri t
  have := (convex_convexHull ℝ ({a, b, c} : Set ℂ)).sum_mem (t := Finset.univ)
    (w := ![1 - (stdCurve.1 t).1 - 3 / 4 * (stdCurve.1 t).2, (stdCurve.1 t).1, 3 / 4 * (stdCurve.1 t).2])
    (z := ![a, b, c])
    (by intro i _; fin_cases i <;> simp <;> linarith)
    (by simp [Fin.sum_univ_three]; ring)
    (by intro i _; fin_cases i <;> simp <;> apply subset_convexHull <;> simp)
  convert this using 1
  simp only [Fin.sum_univ_three, apCurve, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons, Complex.real_smul]
  push_cast
  ring

end

end L37
