import L35Convergence.Touch

/-!
# Non-vacuity of the definitions

* `Gamma3_nonempty`, `Gamma3_ne_univ`: `Γ₃` is neither empty nor everything.
* `trace_lt_of_mem_interior`: `X ∈ int Γ₃ → tr X < 3`.
* `isViscSuper_qf_diag21`: `u(z) = q_{diag(2,1)}(z) = z₀² + z₁²/2` is a supersolution on every open `Ω`.
* `isViscSub_qf_threeHalves`: `u(z) = (3/4)|z|²` is a subsolution on every open `Ω`.
* Zero boundary problem on the rectangle: `isViscSub_barrier` (the barrier
  `b(z) = max(2z₀(z₀-1), 2z₁(z₁-ρ))` of PROOF.md 2.2 is a subsolution), `isViscSuper_zero`
  (`0` is a supersolution), `barrier_le_zero`, and `barrier_eq_zero_of_boundary` (`b = 0` on
  `cl Ω \ Ω`): a subsolution and a supersolution, both vanishing on the boundary, with `b ≤ 0`.
-/

namespace L35

open ViscositySolns Filter Topology

theorem Gamma3_nonempty : Gamma3.Nonempty := ⟨0, zero_mem_Gamma3⟩

theorem Gamma3_ne_univ : Gamma3 ≠ Set.univ := by
  intro h
  have : (4 • (1 : Mat2)) ∈ Gamma3 := h ▸ Set.mem_univ _
  have := trace_le_of_mem_Gamma3 this
  norm_num at this

/-- Points of the interior of `Γ₃` have trace `< 3`. -/
theorem trace_lt_of_mem_interior {X : Mat2} (hX : X ∈ interior Gamma3) : X 0 0 + X 1 1 < 3 := by
  have hcont : Continuous fun t : ℝ => X + t • (1 : Mat2) := by fun_prop
  have hev : ∀ᶠ t in 𝓝 (0 : ℝ), X + t • (1 : Mat2) ∈ Gamma3 := by
    have := hcont.tendsto 0
    simp only [zero_smul, add_zero] at this
    exact this (mem_interior_iff_mem_nhds.mp hX)
  obtain ⟨t, htpos, ht⟩ := hev.exists_gt
  have := trace_le_of_mem_Gamma3 ht
  simp at this
  linarith

lemma qle_diag {A X : Mat2} (h : QLe A X) : A 0 0 ≤ X 0 0 ∧ A 1 1 ≤ X 1 1 := by
  have h0 := h ![1, 0]; have h1 := h ![0, 1]
  simp [qf_apply] at h0 h1
  exact ⟨by linarith, by linarith⟩

lemma hess_qf (A : Mat2) (hA : A.IsHermitian) (x : P2) : hess (qf A) x = A := by
  rw [qf_eq_quadraticModel]; exact hess_quadraticModel 0 0 0 hA x

lemma contDiff_qf (A : Mat2) : ContDiff ℝ 2 (qf A) := by
  rw [qf_eq_quadraticModel]; exact contDiff_quadraticModel 0 0 0 A

lemma diag21_isHermitian : diag21.IsHermitian := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [diag21]

/-- `q_{diag(2,1)}` is a supersolution on every open set. -/
theorem isViscSuper_qf_diag21 (Ω : Set P2) : IsViscSuper Ω (qf diag21) := by
  refine ⟨(contDiff_qf diag21).continuous.lowerSemicontinuous.lowerSemicontinuousOn _, ?_⟩
  intro x₀ _ φ hφ hmin
  have hmax : IsLocalMax (fun z => φ z - qf diag21 z) x₀ := by
    filter_upwards [hmin] with z hz; linarith
  have h := qle_hess_of_isLocalMax hφ (contDiff_qf diag21) hmax
  rw [hess_qf diag21 diag21_isHermitian] at h
  exact subset_closure (Gamma3_downward h diag21_mem_Gamma3)

/-- If `D²u ≥` a matrix of trace `≥ 3` wherever a test function touches from above, then `u` is a
subsolution. Packaged for `C²` functions. -/
lemma not_mem_interior_of_qle {A X : Mat2} (hA : 3 ≤ A 0 0 + A 1 1) (h : QLe A X) :
    X ∉ interior Gamma3 := by
  intro hX
  have := trace_lt_of_mem_interior hX
  have := qle_diag h
  linarith

/-- `(3/2) I`. -/
noncomputable def threeHalves : Mat2 := (3 / 2 : ℝ) • (1 : Mat2)

lemma threeHalves_isHermitian : threeHalves.IsHermitian := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [threeHalves]

/-- `u(z) = (3/4)|z|²` is a subsolution on every open set. -/
theorem isViscSub_qf_threeHalves (Ω : Set P2) : IsViscSub Ω (qf threeHalves) := by
  refine ⟨(contDiff_qf _).continuous.upperSemicontinuous.upperSemicontinuousOn _, ?_⟩
  intro x₀ _ φ hφ hmax
  have h := qle_hess_of_isLocalMax (contDiff_qf _) hφ hmax
  rw [hess_qf _ threeHalves_isHermitian] at h
  exact not_mem_interior_of_qle (by simp [threeHalves]) h

/-- `0` is a supersolution on every open set. -/
theorem isViscSuper_zero (Ω : Set P2) : IsViscSuper Ω (fun _ => 0) := by
  refine ⟨continuous_const.lowerSemicontinuous.lowerSemicontinuousOn _, ?_⟩
  intro x₀ _ φ hφ hmin
  have hmax : IsLocalMax (fun z => φ z - qf 0 z) x₀ := by
    filter_upwards [hmin] with z hz; simp [qf]; linarith
  have h := qle_hess_of_isLocalMax hφ (contDiff_qf 0) hmax
  rw [hess_qf 0 (by simp)] at h
  exact subset_closure (Gamma3_downward h zero_mem_Gamma3)

/-! ### The barrier of PROOF.md 2.2 on the rectangle -/

/-- `2 z₀ (z₀ - 1)` -/
noncomputable def bx (z : P2) : ℝ := 2 * z 0 * (z 0 - 1)
/-- `2 z₁ (z₁ - ρ)` -/
noncomputable def byρ (ρ : ℝ) (z : P2) : ℝ := 2 * z 1 * (z 1 - ρ)

/-- The barrier `b(z) = max(2z₀(z₀ - 1), 2z₁(z₁ - ρ))`. -/
noncomputable def barrier (ρ : ℝ) (z : P2) : ℝ := max (bx z) (byρ ρ z)

noncomputable def diag40 : Mat2 := !![4, 0; 0, 0]
noncomputable def diag04 : Mat2 := !![0, 0; 0, 4]

lemma bx_eq : bx = quadraticModel 0 0 ![-2, 0] diag40 := by
  funext z; simp [bx, quadraticModel, diag40, dotProduct, Matrix.mulVec, Fin.sum_univ_two]; ring

lemma by_eq (ρ : ℝ) : byρ ρ = quadraticModel 0 0 ![0, -2 * ρ] diag04 := by
  funext z; simp [byρ, quadraticModel, diag04, dotProduct, Matrix.mulVec, Fin.sum_univ_two]; ring

/-- A local max of `max f g - φ` at a point where `f` realises the max is a local max of `f - φ`. -/
lemma isLocalMax_of_max_left {f g φ : P2 → ℝ} {x₀ : P2}
    (hmax : IsLocalMax (fun z => max (f z) (g z) - φ z) x₀) (hfg : g x₀ ≤ f x₀) :
    IsLocalMax (fun z => f z - φ z) x₀ := by
  filter_upwards [hmax] with z hz
  simp only [max_eq_left hfg] at hz
  linarith [le_max_left (f z) (g z)]

theorem isViscSub_barrier (ρ : ℝ) (Ω : Set P2) : IsViscSub Ω (barrier ρ) := by
  have hcx : ContDiff ℝ 2 bx := by rw [bx_eq]; exact contDiff_quadraticModel _ _ _ _
  have hcy : ContDiff ℝ 2 (byρ ρ) := by rw [by_eq]; exact contDiff_quadraticModel _ _ _ _
  refine ⟨(hcx.continuous.max hcy.continuous).upperSemicontinuous.upperSemicontinuousOn _, ?_⟩
  intro x₀ _ φ hφ hmax
  rcases le_total (byρ ρ x₀) (bx x₀) with h | h
  · have hm := isLocalMax_of_max_left (f := bx) (g := byρ ρ) hmax h
    have hq := qle_hess_of_isLocalMax hcx hφ hm
    rw [bx_eq, hess_quadraticModel _ _ _ (by ext i j; fin_cases i <;> fin_cases j <;> simp [diag40])]
      at hq
    exact not_mem_interior_of_qle (by simp [diag40]; norm_num) hq
  · have hmax' : IsLocalMax (fun z => max (byρ ρ z) (bx z) - φ z) x₀ := by
      filter_upwards [hmax] with z hz; simp only [barrier] at hz; rw [max_comm, max_comm (byρ ρ x₀)]; exact hz
    have hm := isLocalMax_of_max_left (f := byρ ρ) (g := bx) hmax' h
    have hq := qle_hess_of_isLocalMax hcy hφ hm
    rw [by_eq, hess_quadraticModel _ _ _ (by ext i j; fin_cases i <;> fin_cases j <;> simp [diag04])]
      at hq
    exact not_mem_interior_of_qle (by simp [diag04]; norm_num) hq

lemma rect_eq_pi (ρ : ℝ) : rect ρ = Set.univ.pi ![Set.Ioo (0 : ℝ) 1, Set.Ioo 0 ρ] := by
  ext z; simp [rect, Set.mem_pi, Fin.forall_fin_two, and_assoc]

/-- `cl Ω_ρ = [0,1] × [0,ρ]`. -/
theorem closure_rect {ρ : ℝ} (hρ : 0 < ρ) :
    closure (rect ρ) = {z : P2 | 0 ≤ z 0 ∧ z 0 ≤ 1 ∧ 0 ≤ z 1 ∧ z 1 ≤ ρ} := by
  rw [rect_eq_pi, closure_pi_set]
  ext z
  simp only [Set.mem_pi, Set.mem_univ, true_implies, Fin.forall_fin_two]
  simp [closure_Ioo (zero_ne_one' ℝ), closure_Ioo hρ.ne, and_assoc]

theorem isOpen_rect (ρ : ℝ) : IsOpen (rect ρ) := by
  rw [rect_eq_pi]
  exact isOpen_set_pi Set.finite_univ (by simp [Fin.forall_fin_two, isOpen_Ioo])

theorem barrier_le_zero {ρ : ℝ} (hρ : 0 < ρ) {z : P2} (hz : z ∈ closure (rect ρ)) :
    barrier ρ z ≤ 0 := by
  rw [closure_rect hρ] at hz
  obtain ⟨h1, h2, h3, h4⟩ := hz
  simp only [barrier, bx, byρ, max_le_iff]
  constructor <;> nlinarith

theorem barrier_eq_zero_of_boundary {ρ : ℝ} (hρ : 0 < ρ) {z : P2}
    (hz : z ∈ closure (rect ρ) \ rect ρ) : barrier ρ z = 0 := by
  obtain ⟨hc, hn⟩ := hz
  have hle := barrier_le_zero hρ hc
  rw [closure_rect hρ] at hc
  obtain ⟨h1, h2, h3, h4⟩ := hc
  simp only [rect, Set.mem_ofPred_eq, not_and_or, not_lt] at hn
  apply le_antisymm hle
  simp only [barrier, bx, byρ]
  rcases hn with h | h | h | h
  · have : z 0 = 0 := le_antisymm h h1
    exact le_max_of_le_left (by rw [this]; ring_nf; rfl)
  · have : z 0 = 1 := le_antisymm h2 h
    exact le_max_of_le_left (by rw [this]; ring_nf; rfl)
  · have : z 1 = 0 := le_antisymm h h3
    exact le_max_of_le_right (by rw [this]; ring_nf; rfl)
  · have : z 1 = ρ := le_antisymm h4 h
    exact le_max_of_le_right (by rw [this]; ring_nf; rfl)

end L35

namespace L35

/-- `q_{diag(2,1)}` is a subsolution too (trace 3), hence a solution: `IsViscSol` is inhabited. -/
theorem isViscSub_qf_diag21 (Ω : Set P2) : IsViscSub Ω (qf diag21) := by
  refine ⟨(contDiff_qf _).continuous.upperSemicontinuous.upperSemicontinuousOn _, ?_⟩
  intro x₀ _ φ hφ hmax
  have h := qle_hess_of_isLocalMax (contDiff_qf _) hφ hmax
  rw [hess_qf _ diag21_isHermitian] at h
  exact not_mem_interior_of_qle (by simp [diag21]; norm_num) h

theorem isViscSol_qf_diag21 (Ω : Set P2) : IsViscSol Ω (qf diag21) :=
  ⟨(contDiff_qf _).continuous.continuousOn, isViscSuper_qf_diag21 Ω, isViscSub_qf_diag21 Ω⟩

end L35
