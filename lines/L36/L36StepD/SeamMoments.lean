import L36StepD.Moments
import L36StepD.L8.SeamCurve

/-!
# C3b. Exact moments of the seam profiles (L10 NOTES 2.0), instantiated

L10 NOTES 2.0: "The closed-form interval moments (mean X = X(a) + thX(r) dX with thX = tau/(tau + r),
Var X = vX(r) dX^2 with vX = r(tau^2 - 1)/(2(tau + r)^2); Y: thY = 1/(1 + r tau), vY(r) = vX(1/r)) are the true moments
of the limit profile on every Farey interval."

`Moments.integral_prof` / `integral_prof_sq` with the L8 mediant rules (`SandpileL8.sX`, `sY`), means (`thX`, `thY`)
and variances (`vX`, `vY`). Additivity of the means holds for every `t > 1` (`hadd_X`, `hadd_Y`); additivity of the
second moments holds exactly when `t` is a root of `2t³ - t² - 3t - 2` (`hadd2_X_gen`, `hadd2_Y_gen` give the defect
`r t (t + 1) p(t) / (2 (r + t)² K²)`, resp. with `(1 + r t)²`), so at `t = tau` (`tau_root'`).

Main results (`root` any valid node; `X(c) = prof (sXt t) root c`):
* `moment1_X`, `moment1_Y` (any `t > 1`): `∫_node X = ℓ (X(a) + thX(r) dX)`, `∫_node Y = ℓ (Y(a) + thY(r) dY)`.
* `moment2_X`, `moment2_Y` (`t = tau`, `X(a_root) ≥ 0`): `∫_node X² = ℓ ((X(a) + thX dX)² + vX dX²)`, same for Y.
-/

namespace L36.SeamMoments

open L36.Moments SandpileL8

/-- The X split rule as a function of `r`. -/
noncomputable def sXt (t : ℝ) : ℝ → ℝ := fun r => sX r t
/-- The Y split rule. -/
noncomputable def sYt (t : ℝ) : ℝ → ℝ := fun r => sY r t

theorem splitOK_X {t : ℝ} (ht : 1 < t) : SplitOK (sXt t) (kap t) := by
  refine ⟨?_, fun r hr => ?_⟩
  · have hK := Kt_pos (r := 1) one_pos ht
    unfold kap; have : 0 < 1 / Kt t := by positivity
    linarith
  · obtain ⟨⟨a1, a2⟩, ⟨a3, a4⟩, -, -⟩ := seam_bounds hr ht
    exact ⟨a1, a2.le, a4.le⟩

theorem splitOK_Y {t : ℝ} (ht : 1 < t) : SplitOK (sYt t) (kap t) := by
  refine ⟨?_, fun r hr => ?_⟩
  · have hK := Kt_pos (r := 1) one_pos ht
    unfold kap; have : 0 < 1 / Kt t := by positivity
    linarith
  · obtain ⟨-, -, ⟨a1, a2⟩, ⟨a3, a4⟩⟩ := seam_bounds hr ht
    exact ⟨a1, a2.le, a4.le⟩

lemma Kt_ne {t : ℝ} (ht : 1 < t) : Kt t ≠ 0 := by unfold Kt; nlinarith

theorem hadd_X {t : ℝ} (ht : 1 < t) (r : ℝ) (hr : 0 < r) :
    thX r t = r / (1 + r) * sXt t r * thX (1 + r) t +
      1 / (1 + r) * (sXt t r + (1 - sXt t r) * thX (r / (1 + r)) t) := by
  have hK : t ^ 2 + t + 1 ≠ 0 := by nlinarith
  have h1 : 1 + r ≠ 0 := by linarith
  have h2 : t + r ≠ 0 := by linarith
  have h3 : t + (1 + r) ≠ 0 := by linarith
  have h4 : t * (1 + r) + r ≠ 0 := by nlinarith
  have h5 : t + r / (1 + r) ≠ 0 := by
    have : 0 < r / (1 + r) := by positivity
    linarith
  have h6 : r + t ≠ 0 := by linarith
  simp only [sXt, sX, thX, Kt]
  field_simp
  ring

theorem hadd_Y {t : ℝ} (ht : 1 < t) (r : ℝ) (hr : 0 < r) :
    thY r t = r / (1 + r) * sYt t r * thY (1 + r) t +
      1 / (1 + r) * (sYt t r + (1 - sYt t r) * thY (r / (1 + r)) t) := by
  have hK : t ^ 2 + t + 1 ≠ 0 := by nlinarith
  have h1 : 1 + r ≠ 0 := by linarith
  have h2 : 1 + r * t ≠ 0 := by nlinarith
  have h3 : 1 + (1 + r) * t ≠ 0 := by nlinarith
  have h4 : r * t + 1 ≠ 0 := by nlinarith
  have h5 : 1 + r / (1 + r) * t ≠ 0 := by
    have h0 : (0 : ℝ) < 1 + r := by linarith
    have : 0 < r / (1 + r) * t := by
      have : 0 < t := by linarith
      positivity
    linarith
  have h6 : (1 + r) + r * t ≠ 0 := by nlinarith
  simp only [sYt, sY, thY, Kt]
  field_simp
  ring

/-- Second-moment defect, X family, any `t`: proportional to the tau cubic. -/
theorem hadd2_X_gen {t : ℝ} (ht : 1 < t) (r : ℝ) (hr : 0 < r) :
    thX r t ^ 2 + vX r t - (r / (1 + r) * sXt t r ^ 2 * (thX (1 + r) t ^ 2 + vX (1 + r) t) +
      1 / (1 + r) * ((sXt t r + (1 - sXt t r) * thX (r / (1 + r)) t) ^ 2 +
        (1 - sXt t r) ^ 2 * vX (r / (1 + r)) t)) =
    r * t * (t + 1) * (2 * t ^ 3 - t ^ 2 - 3 * t - 2) / (2 * (r + t) ^ 2 * (t ^ 2 + t + 1) ^ 2) := by
  have hK : t ^ 2 + t + 1 ≠ 0 := by nlinarith
  have h1 : 1 + r ≠ 0 := by linarith
  have h2 : t + r ≠ 0 := by linarith
  have h3 : t + (1 + r) ≠ 0 := by linarith
  have h5 : t + r / (1 + r) ≠ 0 := by
    have : 0 < r / (1 + r) := by positivity
    linarith
  have h6 : r + t ≠ 0 := by linarith
  have h7 : t * (1 + r) + r ≠ 0 := by nlinarith
  simp only [sXt, sX, thX, vX, Kt]
  field_simp
  ring

theorem hadd2_Y_gen {t : ℝ} (ht : 1 < t) (r : ℝ) (hr : 0 < r) :
    thY r t ^ 2 + vY r t - (r / (1 + r) * sYt t r ^ 2 * (thY (1 + r) t ^ 2 + vY (1 + r) t) +
      1 / (1 + r) * ((sYt t r + (1 - sYt t r) * thY (r / (1 + r)) t) ^ 2 +
        (1 - sYt t r) ^ 2 * vY (r / (1 + r)) t)) =
    r * t * (t + 1) * (2 * t ^ 3 - t ^ 2 - 3 * t - 2) / (2 * (r * t + 1) ^ 2 * (t ^ 2 + t + 1) ^ 2) := by
  have hK : t ^ 2 + t + 1 ≠ 0 := by nlinarith
  have h1 : 1 + r ≠ 0 := by linarith
  have h2 : 1 + r * t ≠ 0 := by nlinarith
  have h3 : 1 + (1 + r) * t ≠ 0 := by nlinarith
  have h4 : r * t + 1 ≠ 0 := by nlinarith
  have h5 : 1 + r / (1 + r) * t ≠ 0 := by
    have h0 : (0 : ℝ) < 1 + r := by linarith
    have : 0 < r / (1 + r) * t := by
      have : 0 < t := by linarith
      positivity
    linarith
  have h6 : (1 + r) + r * t ≠ 0 := by nlinarith
  simp only [sYt, sY, thY, vY, Kt]
  field_simp
  ring

lemma thX_mem {t : ℝ} (ht : 1 < t) (r : ℝ) (hr : 0 < r) : 0 ≤ thX r t ∧ thX r t ≤ 1 := by
  unfold thX
  constructor
  · apply div_nonneg <;> linarith
  · rw [div_le_one (by linarith)]; linarith

lemma thY_mem {t : ℝ} (ht : 1 < t) (r : ℝ) (hr : 0 < r) : 0 ≤ thY r t ∧ thY r t ≤ 1 := by
  unfold thY
  have : 0 < r * t := by nlinarith
  constructor
  · apply div_nonneg <;> linarith
  · rw [div_le_one (by linarith)]; linarith

/-- `0 ≤ vX ≤ thX (1 - thX)` when `t² ≤ 2t + 1` (true at tau ≈ 1.7148). -/
lemma vX_mem {t : ℝ} (ht : 1 < t) (ht2 : t ^ 2 ≤ 2 * t + 1) (r : ℝ) (hr : 0 < r) :
    0 ≤ vX r t ∧ vX r t ≤ thX r t * (1 - thX r t) := by
  have h2 : 0 < t + r := by linarith
  unfold vX thX
  constructor
  · apply div_nonneg
    · have : 0 ≤ t ^ 2 - 1 := by nlinarith
      positivity
    · positivity
  · rw [div_le_iff₀ (by positivity)]
    have e : t / (t + r) * (1 - t / (t + r)) * (2 * (t + r) ^ 2) = 2 * t * r := by
      field_simp; ring
    rw [e]
    nlinarith

lemma vY_mem {t : ℝ} (ht : 1 < t) (ht2 : t ^ 2 ≤ 2 * t + 1) (r : ℝ) (hr : 0 < r) :
    0 ≤ vY r t ∧ vY r t ≤ thY r t * (1 - thY r t) := by
  have h2 : 0 < 1 + r * t := by nlinarith
  unfold vY thY
  constructor
  · apply div_nonneg
    · have : 0 ≤ t ^ 2 - 1 := by nlinarith
      positivity
    · positivity
  · rw [div_le_iff₀ (by positivity)]
    have e : 1 / (1 + r * t) * (1 - 1 / (1 + r * t)) * (2 * (1 + r * t) ^ 2) = 2 * r * t := by
      field_simp; ring
    rw [e]
    nlinarith

lemma tau_sq_le : tau ^ 2 ≤ 2 * tau + 1 := by
  have := tau_mem; nlinarith [this.1, this.2]

/-- **L10 NOTES 2.0, mean of X**, on every node of every valid tree (any `t > 1`). -/
theorem moment1_X {t : ℝ} (ht : 1 < t) {root : Node} (hr : Valid root) (p : List Bool) :
    ∫ c in (node (sXt t) p root).c..((node (sXt t) p root).c + (node (sXt t) p root).ℓ), prof (sXt t) root c =
      F1 (fun r => thX r t) (node (sXt t) p root) :=
  integral_prof (splitOK_X ht) hr _ (fun r hr => thX_mem ht r hr) (fun r hr => hadd_X ht r hr) p

/-- **L10 NOTES 2.0, mean of Y.** -/
theorem moment1_Y {t : ℝ} (ht : 1 < t) {root : Node} (hr : Valid root) (p : List Bool) :
    ∫ c in (node (sYt t) p root).c..((node (sYt t) p root).c + (node (sYt t) p root).ℓ), prof (sYt t) root c =
      F1 (fun r => thY r t) (node (sYt t) p root) :=
  integral_prof (splitOK_Y ht) hr _ (fun r hr => thY_mem ht r hr) (fun r hr => hadd_Y ht r hr) p

/-- **L10 NOTES 2.0, second moment of X** (at tau). -/
theorem moment2_X {root : Node} (hr : Valid root) (hx0 : 0 ≤ root.x) (p : List Bool) :
    ∫ c in (node (sXt tau) p root).c..((node (sXt tau) p root).c + (node (sXt tau) p root).ℓ),
      prof (sXt tau) root c ^ 2 = F2 (fun r => thX r tau) (fun r => vX r tau) (node (sXt tau) p root) := by
  refine integral_prof_sq (splitOK_X one_lt_tau) hr hx0 _ _ (fun r hr => thX_mem one_lt_tau r hr)
    (fun r hr => vX_mem one_lt_tau tau_sq_le r hr) (fun r hr => hadd_X one_lt_tau r hr) (fun r hr => ?_) p
  have := hadd2_X_gen one_lt_tau r hr
  rw [tau_root', mul_zero, zero_div, sub_eq_zero] at this
  exact this

/-- **L10 NOTES 2.0, second moment of Y** (at tau). -/
theorem moment2_Y {root : Node} (hr : Valid root) (hx0 : 0 ≤ root.x) (p : List Bool) :
    ∫ c in (node (sYt tau) p root).c..((node (sYt tau) p root).c + (node (sYt tau) p root).ℓ),
      prof (sYt tau) root c ^ 2 = F2 (fun r => thY r tau) (fun r => vY r tau) (node (sYt tau) p root) := by
  refine integral_prof_sq (splitOK_Y one_lt_tau) hr hx0 _ _ (fun r hr => thY_mem one_lt_tau r hr)
    (fun r hr => vY_mem one_lt_tau tau_sq_le r hr) (fun r hr => hadd_Y one_lt_tau r hr) (fun r hr => ?_) p
  have := hadd2_Y_gen one_lt_tau r hr
  rw [tau_root', mul_zero, zero_div, sub_eq_zero] at this
  exact this

end L36.SeamMoments
