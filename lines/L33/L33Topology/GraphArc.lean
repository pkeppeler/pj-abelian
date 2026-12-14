import L33Topology.IsArc

/-!
# The graph of a continuous function is an arc (`lemmaT` `G.arc 2, 3`)

L10 Theorem 1: the seam is the graph of a continuous `f` (in `lemmaG_Q`'s coordinates `re = ξ`, `im = η`). So each
seam piece `S([a, b])` is `{(x, f x) | x ∈ [x₁, x₂]}`, and that is an arc (`IsArc`) from `(x₁, f x₁)` to `(x₂, f x₂)`.

* `L33.isArc_graph`: for `x₁ < x₂` and `f` continuous on `[x₁, x₂]`.
-/

open Set Function

namespace L33

/-- The graph of `f` over `[x₁, x₂]`. -/
def graphOn (f : ℝ → ℝ) (x₁ x₂ : ℝ) : Set ℂ := {z | z.re ∈ Icc x₁ x₂ ∧ z.im = f z.re}

theorem isArc_graph {f : ℝ → ℝ} {x₁ x₂ : ℝ} (hx : x₁ < x₂) (hf : ContinuousOn f (Icc x₁ x₂)) :
    IsArc (graphOn f x₁ x₂) ⟨x₁, f x₁⟩ ⟨x₂, f x₂⟩ := by
  set g : ℝ → ℝ := fun t => x₁ + t * (x₂ - x₁)
  have hg : Continuous g := by fun_prop
  have hgI : ∀ t ∈ Icc (0 : ℝ) 1, g t ∈ Icc x₁ x₂ := fun t ht =>
    ⟨by simp only [g]; nlinarith [ht.1], by simp only [g]; nlinarith [ht.2]⟩
  have hfg : ContinuousOn (fun t => f (g t)) (Icc 0 1) := hf.comp hg.continuousOn hgI
  set F : ℝ → ℂ := fun t => (g t : ℂ) + (f (g t) : ℂ) * Complex.I
  have hF : ContinuousOn F (Icc 0 1) :=
    (Complex.continuous_ofReal.comp hg).continuousOn.add
      ((Complex.continuous_ofReal.comp_continuousOn hfg).mul continuousOn_const)
  let γ : Path (⟨x₁, f x₁⟩ : ℂ) ⟨x₂, f x₂⟩ :=
    { toFun := fun t => F t
      continuous_toFun := hF.comp_continuous continuous_subtypeVal (fun t => t.2)
      source' := by apply Complex.ext <;> simp [F, g]
      target' := by apply Complex.ext <;> simp [F, g] }
  refine ⟨γ, fun s t hst => ?_, ?_⟩
  · have h := congrArg Complex.re hst
    simp only [γ, F, Path.coe_mk_mk, Complex.add_re, Complex.ofReal_re,
      Complex.mul_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, mul_zero, mul_one, sub_zero,
      add_zero, g] at h
    have : (s : ℝ) = t := by
      have hne : x₂ - x₁ ≠ 0 := by linarith
      have := mul_right_cancel₀ hne (by linarith : (s : ℝ) * (x₂ - x₁) = t * (x₂ - x₁))
      exact this
    exact Subtype.ext this
  · ext z
    constructor
    · rintro ⟨t, rfl⟩
      have ht := hgI t t.2
      refine ⟨by simpa [γ, F] using ht, by simp [γ, F]⟩
    · rintro ⟨hz, hzf⟩
      have hd : 0 < x₂ - x₁ := by linarith
      refine ⟨⟨(z.re - x₁) / (x₂ - x₁), ⟨div_nonneg (by linarith [hz.1]) hd.le, ?_⟩⟩, ?_⟩
      · rw [div_le_one hd]; linarith [hz.2]
      · have hgt : g ((z.re - x₁) / (x₂ - x₁)) = z.re := by
          simp only [g]; field_simp; ring
        apply Complex.ext
        · simp [γ, F, hgt]
        · simp [γ, F, hgt, hzf]

end L33
