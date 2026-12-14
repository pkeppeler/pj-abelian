import L35Convergence.NonVacuity
import ViscositySolns.Solutions
import ViscositySolns.Operators.Continuity
import ViscositySolns.Operators.Proper

/-!
# (G2), and the bridge to the viscosity library's operator form

* `closure_Gamma3_downward`: `cl Γ₃` is downward closed for `QLe`.
* (G2) `sub_smul_one_mem_interior`: `A ∈ cl Γ₃, ε > 0 → A - εI ∈ int Γ₃` (NOTES 2.1).
* Skew invariance: `Γ₃`, `cl Γ₃`, `int Γ₃` only see the symmetric part.
* The operator `Gop ε` with `Gop ε X ≥ 0 ↔ X + εI ∈ cl Γ₃` and `Gop ε X ≤ 0 ↔ X + εI ∉ int Γ₃`,
  continuous and depending only on the symmetric part of `X`; then
  `IsViscSub → ViscositySubsolution (Gop 0)` and `IsViscSuper` of `u` gives the library's
  `ViscositySupersolution (Gop ε)` for `u - ε|z|²/2`.
-/

namespace L35

open ViscositySolns Filter Topology

attribute [local instance] Matrix.normedAddCommGroup

/-- Entrywise smallness bounds the quadratic form. -/
lemma qf_le_of_entry_le {E : Mat2} {δ : ℝ} (hE : ∀ i j, |E i j| ≤ δ) (y : Fin 2 → ℝ) :
    qf E y ≤ δ * (y 0 ^ 2 + y 1 ^ 2) := by
  rw [qf_apply]
  have h00 := abs_le.1 (hE 0 0); have h01 := abs_le.1 (hE 0 1)
  have h10 := abs_le.1 (hE 1 0); have h11 := abs_le.1 (hE 1 1)
  have hδ : 0 ≤ δ := le_trans (abs_nonneg _) (hE 0 0)
  have e1 : E 0 0 * y 0 ^ 2 ≤ δ * y 0 ^ 2 := by nlinarith [sq_nonneg (y 0)]
  have e2 : E 1 1 * y 1 ^ 2 ≤ δ * y 1 ^ 2 := by nlinarith [sq_nonneg (y 1)]
  have e3 : (E 0 1 + E 1 0) * y 0 * y 1 ≤ 2 * δ * |y 0 * y 1| := by
    have : |(E 0 1 + E 1 0) * (y 0 * y 1)| ≤ 2 * δ * |y 0 * y 1| := by
      rw [abs_mul]
      apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
      calc |E 0 1 + E 1 0| ≤ |E 0 1| + |E 1 0| := abs_add_le _ _
        _ ≤ 2 * δ := by linarith [hE 0 1, hE 1 0]
    calc (E 0 1 + E 1 0) * y 0 * y 1 = (E 0 1 + E 1 0) * (y 0 * y 1) := by ring
      _ ≤ _ := le_trans (le_abs_self _) this
  have e4 : 2 * |y 0 * y 1| ≤ y 0 ^ 2 + y 1 ^ 2 := by
    rw [abs_mul]
    nlinarith [sq_nonneg (|y 0| - |y 1|), sq_abs (y 0), sq_abs (y 1)]
  nlinarith

lemma qf_sub (A B : Mat2) (y) : qf (A - B) y = qf A y - qf B y := by
  simp [qf, Matrix.sub_mulVec]; ring

/-- The open box `{B : |B i j - A i j| < r}` is open. -/
lemma isOpen_box (A : Mat2) (r : ℝ) : IsOpen {B : Mat2 | ∀ i j, |B i j - A i j| < r} := by
  have : {B : Mat2 | ∀ i j, |B i j - A i j| < r} = ⋂ i, ⋂ j, {B : Mat2 | |B i j - A i j| < r} := by
    ext B; simp
  rw [this]
  refine isOpen_iInter_of_finite fun i => isOpen_iInter_of_finite fun j => ?_
  have hc : Continuous fun B : Mat2 => |B i j - A i j| := by fun_prop
  exact isOpen_lt hc continuous_const

lemma exists_near_of_mem_closure {S : Set Mat2} {A : Mat2} (hA : A ∈ closure S) {r : ℝ}
    (hr : 0 < r) : ∃ C ∈ S, ∀ i j, |C i j - A i j| < r := by
  have hmem : A ∈ {B : Mat2 | ∀ i j, |B i j - A i j| < r} := by simp [hr]
  obtain ⟨C, hC, hCS⟩ :=
    mem_closure_iff.1 hA _ (isOpen_box A r) hmem
  exact ⟨C, hCS, hC⟩

/-- `cl Γ₃` is downward closed. -/
theorem closure_Gamma3_downward {A B : Mat2} (hBA : QLe B A) (hA : A ∈ closure Gamma3) :
    B ∈ closure Gamma3 := by
  rw [mem_closure_iff]
  intro U hU hBU
  -- `B + (C - A) ≤ C ∈ Γ₃` and is close to `B` when `C` is close to `A`
  have hcont : Continuous fun C : Mat2 => B + (C - A) := by fun_prop
  have hpre : IsOpen ((fun C : Mat2 => B + (C - A)) ⁻¹' U) := hU.preimage hcont
  have hApre : A ∈ (fun C : Mat2 => B + (C - A)) ⁻¹' U := by simpa using hBU
  obtain ⟨C, hCU, hCG⟩ := mem_closure_iff.1 hA _ hpre hApre
  refine ⟨B + (C - A), hCU, Gamma3_downward (fun y => ?_) hCG⟩
  rw [qf_add, qf_sub]; linarith [hBA y]

/-- **(G2)** `cl Γ₃ - εI ⊆ int Γ₃` for every `ε > 0`. -/
theorem sub_smul_one_mem_interior {A : Mat2} (hA : A ∈ closure Gamma3) {ε : ℝ} (hε : 0 < ε) :
    A - ε • (1 : Mat2) ∈ interior Gamma3 := by
  obtain ⟨C, hC, hCA⟩ := exists_near_of_mem_closure hA (show 0 < ε / 4 by linarith)
  rw [mem_interior]
  refine ⟨{B : Mat2 | ∀ i j, |B i j - (A - ε • (1 : Mat2)) i j| < ε / 4}, ?_, isOpen_box _ _,
    by simp; linarith⟩
  intro B hB
  refine Gamma3_downward (fun y => ?_) hC
  -- `B = C - εI + (A - C) + (B - (A - εI))`
  have e : B = C - ε • (1 : Mat2) + (A - C) + (B - (A - ε • (1 : Mat2))) := by abel
  have h1 := qf_le_of_entry_le (E := A - C) (δ := ε / 4)
    (fun i j => by
      have := hCA i j; rw [abs_sub_comm] at this; simp only [Matrix.sub_apply]; exact this.le) y
  have h2 := qf_le_of_entry_le (E := B - (A - ε • (1 : Mat2))) (δ := ε / 4)
    (fun i j => by have := hB i j; simp only [Matrix.sub_apply] at this ⊢; exact this.le) y
  rw [e, qf_add, qf_add, qf_sub, qf_smul, qf_one]
  nlinarith [sq_nonneg (y 0), sq_nonneg (y 1)]

/-! ### Skew invariance -/

lemma qf_symHessian (X : Mat2) (y : Fin 2 → ℝ) : qf (symHessian X) y = qf X y := by
  simp only [qf_apply, symHessian]
  simp [Matrix.transpose_apply]; ring

lemma mem_Gamma3_congr {A B : Mat2} (h : ∀ y, qf A y = qf B y) : A ∈ Gamma3 ↔ B ∈ Gamma3 :=
  ⟨Gamma3_downward fun y => (h y).symm.le, Gamma3_downward fun y => (h y).le⟩

/-- Translation by a matrix with zero quadratic form preserves `Γ₃`, hence its closure and
interior. -/
lemma preimage_add_Gamma3 {K : Mat2} (hK : ∀ y, qf K y = 0) :
    (fun Y => Y + K) ⁻¹' Gamma3 = Gamma3 := by
  ext Y; simp only [Set.mem_preimage]
  exact mem_Gamma3_congr fun y => by rw [qf_add, hK, add_zero]

lemma mem_closure_add_iff {K : Mat2} (hK : ∀ y, qf K y = 0) (Y : Mat2) :
    Y + K ∈ closure Gamma3 ↔ Y ∈ closure Gamma3 := by
  have h := (Homeomorph.addRight K).preimage_closure Gamma3
  have h2 : (Homeomorph.addRight K) ⁻¹' Gamma3 = Gamma3 := preimage_add_Gamma3 hK
  rw [h2] at h
  constructor
  · intro hY; rw [← h]; exact hY
  · intro hY; rw [← h] at hY; exact hY

lemma mem_interior_add_iff {K : Mat2} (hK : ∀ y, qf K y = 0) (Y : Mat2) :
    Y + K ∈ interior Gamma3 ↔ Y ∈ interior Gamma3 := by
  have h := (Homeomorph.addRight K).preimage_interior Gamma3
  have h2 : (Homeomorph.addRight K) ⁻¹' Gamma3 = Gamma3 := preimage_add_Gamma3 hK
  rw [h2] at h
  constructor
  · intro hY; rw [← h]; exact hY
  · intro hY; rw [← h] at hY; exact hY

lemma skew_part (X : Mat2) : ∀ y, qf (X - symHessian X) y = 0 := by
  intro y; rw [qf_sub, qf_symHessian]; ring

lemma mem_closure_symHessian_iff (X : Mat2) :
    symHessian X ∈ closure Gamma3 ↔ X ∈ closure Gamma3 := by
  have := mem_closure_add_iff (skew_part X) (symHessian X)
  simp at this; exact this.symm

lemma mem_interior_symHessian_iff (X : Mat2) :
    symHessian X ∈ interior Gamma3 ↔ X ∈ interior Gamma3 := by
  have := mem_interior_add_iff (skew_part X) (symHessian X)
  simp at this; exact this.symm

lemma symHessian_symHessian (X : Mat2) : symHessian (symHessian X) = symHessian X := by
  ext i j; simp [symHessian, Matrix.transpose_apply]; ring

lemma symHessian_add_smul_one (X : Mat2) (c : ℝ) :
    symHessian (X + c • (1 : Mat2)) = symHessian X + c • (1 : Mat2) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [symHessian, Matrix.transpose_apply] <;> ring

/-! ### The bridge operator -/

/-- `G₀(X) = dist(X, (int Γ₃)ᶜ) - dist(X, cl Γ₃)`: `≥ 0` iff `X ∈ cl Γ₃`, `≤ 0` iff `X ∉ int Γ₃`. -/
noncomputable def G0 (X : Mat2) : ℝ :=
  Metric.infDist X (interior Gamma3)ᶜ - Metric.infDist X (closure Gamma3)

lemma interior_compl_nonempty : ((interior Gamma3)ᶜ).Nonempty := by
  refine ⟨4 • (1 : Mat2), fun h => ?_⟩
  have := trace_lt_of_mem_interior h
  norm_num at this

lemma closure_nonempty : (closure Gamma3).Nonempty := Gamma3_nonempty.closure

lemma G0_nonneg_iff (X : Mat2) : 0 ≤ G0 X ↔ X ∈ closure Gamma3 := by
  constructor
  · intro h
    by_contra hX
    have h1 : 0 < Metric.infDist X (closure Gamma3) :=
      (isClosed_closure.notMem_iff_infDist_pos closure_nonempty).1 hX
    have hXi : X ∈ (interior Gamma3)ᶜ := fun hi => hX (interior_subset_closure hi)
    have h2 : Metric.infDist X (interior Gamma3)ᶜ = 0 := Metric.infDist_zero_of_mem hXi
    unfold G0 at h; linarith
  · intro hX
    have h2 : Metric.infDist X (closure Gamma3) = 0 := Metric.infDist_zero_of_mem hX
    unfold G0; rw [h2]; simpa using Metric.infDist_nonneg

lemma G0_nonpos_iff (X : Mat2) : G0 X ≤ 0 ↔ X ∉ interior Gamma3 := by
  constructor
  · intro h hX
    have hc : IsClosed (interior Gamma3)ᶜ := isOpen_interior.isClosed_compl
    have h1 : 0 < Metric.infDist X (interior Gamma3)ᶜ :=
      (hc.notMem_iff_infDist_pos interior_compl_nonempty).1 (fun h' => h' hX)
    have h2 : Metric.infDist X (closure Gamma3) = 0 :=
      Metric.infDist_zero_of_mem (interior_subset_closure hX)
    unfold G0 at h; linarith
  · intro hX
    have h2 : Metric.infDist X (interior Gamma3)ᶜ = 0 := Metric.infDist_zero_of_mem hX
    unfold G0; rw [h2]; simpa using Metric.infDist_nonneg

lemma continuous_G0 : Continuous G0 :=
  (Metric.continuous_infDist_pt _).sub (Metric.continuous_infDist_pt _)

/-- The operator `F(x, r, p, X) = G₀(sym X + εI)`. -/
noncomputable def Gop (ε : ℝ) : Operator 2 := fun _ _ _ X => G0 (symHessian X + ε • (1 : Mat2))

lemma continuous_symHessian : Continuous (symHessian : Mat2 → Mat2) := by
  unfold symHessian; fun_prop

lemma Gop_continuous (ε : ℝ) : OperatorContinuous (Gop ε) := by
  unfold OperatorContinuous operatorGraphEval Gop
  exact continuous_G0.comp ((continuous_symHessian.comp
    (Jet.continuous_hessian.comp continuous_snd)).add continuous_const)

lemma Gop_sym (ε : ℝ) : HessianSymmetricInvariant (Gop ε) := by
  intro x r p X
  simp [Gop, symHessian_symHessian]

lemma Gop_cont_X (ε : ℝ) (x : P2) (r : ℝ) (p : P2) : Continuous fun X : Mat2 => Gop ε x r p X :=
  continuous_G0.comp (continuous_symHessian.add continuous_const)

lemma Gop_nonneg_iff (ε : ℝ) (x r p) (X : Mat2) :
    0 ≤ Gop ε x r p X ↔ X + ε • (1 : Mat2) ∈ closure Gamma3 := by
  simp only [Gop, G0_nonneg_iff, ← symHessian_add_smul_one, mem_closure_symHessian_iff]

lemma Gop_nonpos_iff (ε : ℝ) (x r p) (X : Mat2) :
    Gop ε x r p X ≤ 0 ↔ X + ε • (1 : Mat2) ∉ interior Gamma3 := by
  simp only [Gop, G0_nonpos_iff, ← symHessian_add_smul_one, mem_interior_symHessian_iff]

/-! ### From our test-function notions to the library's semijet notions -/

lemma isLocalMax_of_touchesAboveOn {Ω : Set P2} (hΩ : IsOpen Ω) {u φ : P2 → ℝ} {x : P2}
    (hx : x ∈ Ω) (h : TouchesAboveOn Ω u φ x) : IsLocalMax (fun z => u z - φ z) x := by
  unfold TouchesAboveOn at h
  rw [nhdsWithin_eq_nhds.2 (hΩ.mem_nhds hx)] at h
  exact h

lemma isLocalMin_of_touchesBelowOn {Ω : Set P2} (hΩ : IsOpen Ω) {u φ : P2 → ℝ} {x : P2}
    (hx : x ∈ Ω) (h : TouchesBelowOn Ω u φ x) : IsLocalMin (fun z => u z - φ z) x := by
  unfold TouchesBelowOn at h
  rw [nhdsWithin_eq_nhds.2 (hΩ.mem_nhds hx)] at h
  exact h

/-- Our subsolutions are the library's (semijet) subsolutions of `Gop 0 = 0`. -/
theorem IsViscSub.toViscositySubsolution {Ω : Set P2} (hΩ : IsOpen Ω) {u : P2 → ℝ}
    (hu : IsViscSub Ω u) : ViscositySubsolution Ω (Gop 0) u := by
  apply ViscositySubsolution.of_smoothTestFunctionSubsolution (Gop_cont_X 0) (Gop_sym 0)
  refine ⟨hu.1.mono subset_closure, fun x hx φ hφ htouch => ?_⟩
  have h := hu.2 x hx φ hφ (isLocalMax_of_touchesAboveOn hΩ hx htouch)
  rw [Gop_nonpos_iff]; simpa [hess] using h

lemma hess_add_smul_qf_one {φ : P2 → ℝ} (hφ : ContDiff ℝ 2 φ) (ε : ℝ) (x : P2) :
    hess (fun z => φ z + ε * qf 1 z) x = hess φ x + ε • (1 : Mat2) := by
  have hq : ContDiff ℝ 2 (fun z => -(ε * qf 1 z)) := ((contDiff_qf 1).const_smul ε).neg
  have e : (fun z => φ z + ε * qf 1 z) = fun z => φ z - (-(ε * qf 1 z)) := by funext z; ring
  rw [e, hess_sub hφ hq]
  have e2 : (fun z => -(ε * qf 1 z)) = qf ((-ε) • (1 : Mat2)) := by
    funext z; rw [qf_smul]; ring
  rw [e2, hess_qf _ (by ext i j; fin_cases i <;> fin_cases j <;> simp)]
  simp [sub_eq_add_neg]

/-- If `u` is a supersolution then `u - ε|z|²/2` is a semijet supersolution of `Gop ε = 0`,
i.e. its test Hessians lie in `cl Γ₃ - εI` (the strict perturbation of NOTES 2.6). -/
theorem IsViscSuper.toViscositySupersolution_sub {Ω : Set P2} (hΩ : IsOpen Ω) {u : P2 → ℝ}
    (hu : IsViscSuper Ω u) (ε : ℝ) :
    ViscositySupersolution Ω (Gop ε) (fun z => u z - ε * qf 1 z) := by
  apply ViscositySupersolution.of_smoothTestFunctionSupersolution (Gop_cont_X ε) (Gop_sym ε)
  have hqc : Continuous fun z => ε * qf 1 z := ((contDiff_qf 1).continuous).const_smul ε
  have hlsc : LowerSemicontinuousOn (fun z => u z + -(ε * qf 1 z)) Ω :=
    (hu.1.mono subset_closure).add (hqc.neg.continuousOn.lowerSemicontinuousOn)
  refine ⟨by simpa [sub_eq_add_neg] using hlsc, fun x hx φ hφ htouch => ?_⟩
  have hmin := isLocalMin_of_touchesBelowOn hΩ hx htouch
  have hφ' : ContDiff ℝ 2 (fun z => φ z + ε * qf 1 z) := hφ.add ((contDiff_qf 1).const_smul ε)
  have hmin' : IsLocalMin (fun z => u z - (φ z + ε * qf 1 z)) x := by
    filter_upwards [hmin] with z hz; linarith
  have h := hu.2 x hx _ hφ' hmin'
  rw [hess_add_smul_qf_one hφ] at h
  rw [Gop_nonneg_iff]; simpa [hess] using h

end L35
