import L33Topology.CuspSectors

/-! R30 follow-up (docs/referee_31.md sec. 7). Checked against lines/L33/L33Topology/CuspSectors.lean
at 9cd76e5 (sha256 e625baa1...), built on the 499bfb6 base (CuspSectors.lean is the only new module).

The hypotheses of `L33.theta_cusp` are jointly unsatisfiable: both cusp arcs `c₁, c₂ : Path a b` end
at the same point `b ≠ a`, `s₁` puts `b` strictly left of `v₁`, `s₂` puts it strictly right of
`v₂`, and `e₁`, `e₂` give `v₁`, `v₂` the same angle `β`. So `theta_cusp` holds vacuously. -/

open Set Function Complex

namespace R31

/-- The contradiction, from the subset of `theta_cusp`'s hypotheses it needs. -/
theorem theta_cusp_hyps_false {a b : ℂ} {c₁ c₂ : Path a b} {v₁ v₂ : ℂ} {β : ℝ}
    (h₁ : Injective c₁) (n₁ : v₁ ≠ 0) (n₂ : v₂ ≠ 0)
    (e₁ : v₁ = ‖v₁‖ * exp (β * I)) (e₂ : v₂ = ‖v₂‖ * exp (β * I))
    (s₁ : ∀ z ∈ range c₁, z ≠ a → 0 < ((z - a) / v₁).im)
    (s₂ : ∀ z ∈ range c₂, z ≠ a → ((z - a) / v₂).im < 0) : False := by
  have hab : b ≠ a := by
    intro h
    have : (1 : unitInterval) = 0 := h₁ (by rw [c₁.target, c₁.source, h])
    exact one_ne_zero this
  have h1 := s₁ b ⟨1, c₁.target⟩ hab
  have h2 := s₂ b ⟨1, c₂.target⟩ hab
  have k₁ : (‖v₁‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr n₁
  have k₂ : (‖v₂‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr n₂
  have hE : exp (β * I) ≠ 0 := exp_ne_zero _
  have key : (b - a) / v₂ = ((‖v₁‖ / ‖v₂‖ : ℝ) : ℂ) * ((b - a) / v₁) := by
    have r : (b - a) / v₂ = (b - a) / (‖v₂‖ * exp (β * I)) := by rw [← e₂]
    have r' : (b - a) / v₁ = (b - a) / (‖v₁‖ * exp (β * I)) := by rw [← e₁]
    rw [r, r']; push_cast; field_simp
  rw [key, Complex.im_ofReal_mul] at h2
  exact absurd h2 (not_lt.mpr (mul_nonneg (div_nonneg (norm_nonneg _) (norm_nonneg _)) h1.le))

/-- Hence `theta_cusp`, fed its own hypotheses, proves anything; here: the common tangent ray is
in the *inside* of `c₁ ∪ c₂`, contradicting its own first conclusion (the cusp face is the outside). -/
theorem theta_cusp_absurd {a b : ℂ} {c₁ c₂ c : Path a b} {v₁ v₂ v₃ : ℂ} {β β₃ : ℝ}
    (h₁ : Injective c₁) (h₂ : Injective c₂) (hc : Injective c)
    (h₁₂ : range c₁ ∩ range c₂ = {a, b}) (h₁c : range c₁ ∩ range c = {a, b})
    (h₂c : range c₂ ∩ range c = {a, b})
    (hin : (range c ∩ L33.inside (range c₁ ∪ range c₂)).Nonempty)
    (d₁ : L33.C1Start c₁ v₁) (d₂ : L33.C1Start c₂ v₂) (d : L33.C1Start c v₃)
    (n₁ : v₁ ≠ 0) (n₂ : v₂ ≠ 0) (n : v₃ ≠ 0)
    (e₁ : v₁ = ‖v₁‖ * exp (β * I)) (e₂ : v₂ = ‖v₂‖ * exp (β * I)) (e : v₃ = ‖v₃‖ * exp (β₃ * I))
    (s₁ : ∀ z ∈ range c₁, z ≠ a → 0 < ((z - a) / v₁).im)
    (s₂ : ∀ z ∈ range c₂, z ≠ a → ((z - a) / v₂).im < 0)
    (o1 : β < β₃) (o2 : β₃ < β + 2 * Real.pi) :
    ∀ t > 0, L33.polar a t β ∈ L33.inside (range c₁ ∪ range c₂) :=
  (theta_cusp_hyps_false h₁ n₁ n₂ e₁ e₂ s₁ s₂).elim

end R31

#print axioms R31.theta_cusp_hyps_false
#print axioms R31.theta_cusp_absurd
#check @L33.theta_cusp
