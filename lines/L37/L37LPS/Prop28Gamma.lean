import L37LPS.Prop28Main

/-!
# C1(c) for Γ₃: LPS GAFA Prop. 2.8 with `Γ = Γ₃`

`gafa_prop_2_8`: if `U` is open, `u ∈ C^{1,1}(U)`, and for a.e. `x ∈ U` the Hessian `D²u(x)` exists and lies on
`∂Γ₃` (in `cl Γ₃` and not in `int Γ₃`, the interior relative to the symmetric matrices), then `u` is a viscosity
supersolution of `D²u ∈ cl Γ₃` and a viscosity subsolution of `D²u ∉ int Γ₃` (L9 NOTES 2.1's two notions,
with `C²` test functions).
-/

namespace L37

open MeasureTheory Filter Topology Metric Set Matrix

noncomputable section

/-- (G1) `Γ₃` is downward closed. -/
theorem gamma3_downClosed : DownClosed Gamma3 := by
  rintro A ⟨-, w, hw, hg⟩ B hB hBA
  refine ⟨hB, w, hw, fun ε hε => ?_⟩
  obtain ⟨R, hR⟩ := hg ε hε
  refine ⟨R, fun x hx => le_trans ?_ (hR x hx)⟩
  have := hBA ![(x.re : ℝ), x.im]
  simp only [qf]
  linarith

theorem gamma3_symm {A : Matrix (Fin 2) (Fin 2) ℝ} (h : A ∈ Gamma3) : A.IsSymm := h.1

theorem closure_gamma3_downClosed : DownClosed (closure Gamma3) := by
  intro A hA B hB hBA
  have hsymc : IsClosed {M : Matrix (Fin 2) (Fin 2) ℝ | M.IsSymm} := by
    have : {M : Matrix (Fin 2) (Fin 2) ℝ | M.IsSymm} = {M | M.transpose = M} := rfl
    rw [this]
    exact isClosed_eq (continuous_id.matrix_transpose) continuous_id
  have hA' : A.IsSymm :=
    (closure_minimal (fun M hM => gamma3_symm hM) hsymc) hA
  have hf : Continuous fun M : Matrix (Fin 2) (Fin 2) ℝ => B + (M - A) :=
    continuous_const.add (continuous_id.sub continuous_const)
  have hmaps : MapsTo (fun M : Matrix (Fin 2) (Fin 2) ℝ => B + (M - A)) Gamma3 Gamma3 := by
    intro M hM
    apply gamma3_downClosed M hM
    · exact hB.add ((gamma3_symm hM).sub hA')
    · intro v
      have := hBA v
      simp only [Matrix.add_mulVec, Matrix.sub_mulVec, dotProduct_add, dotProduct_sub]
      linarith
  have := map_mem_closure hf hA hmaps
  simpa using this

/-- The open set of matrices having a neighbourhood whose symmetric members are in `Γ₃`. -/
def gammaOpenCore : Set (Matrix (Fin 2) (Fin 2) ℝ) :=
  {A | ∃ U : Set (Matrix (Fin 2) (Fin 2) ℝ), IsOpen U ∧ A ∈ U ∧ ∀ B ∈ U, B.IsSymm → B ∈ Gamma3}

theorem isOpen_gammaOpenCore : IsOpen gammaOpenCore := by
  rw [isOpen_iff_forall_mem_open]
  rintro A ⟨U, hU, hAU, hsub⟩
  exact ⟨U, fun B hB => ⟨U, hU, hB, hsub⟩, hU, hAU⟩

theorem symInterior_subset_core : symInterior Gamma3 ⊆ gammaOpenCore := fun _ h => h.2

/-- The closed, upward closed target of the subsolution half: symmetric and not in the open core. -/
def gammaSubTarget : Set (Matrix (Fin 2) (Fin 2) ℝ) :=
  gammaOpenCoreᶜ ∩ {M | M.IsSymm}

theorem isClosed_symm : IsClosed {M : Matrix (Fin 2) (Fin 2) ℝ | M.IsSymm} := by
  have : {M : Matrix (Fin 2) (Fin 2) ℝ | M.IsSymm} = {M | M.transpose = M} := rfl
  rw [this]
  exact isClosed_eq (continuous_id.matrix_transpose) continuous_id

theorem isClosed_gammaSubTarget : IsClosed gammaSubTarget :=
  isOpen_gammaOpenCore.isClosed_compl.inter isClosed_symm

theorem gammaSubTarget_upClosed : UpClosed gammaSubTarget := by
  rintro A ⟨hA, hAs⟩ B hB hAB
  refine ⟨fun hBc => hA ?_, hB⟩
  obtain ⟨U, hU, hBU, hsub⟩ := hBc
  refine ⟨(fun M => M + (B - A)) ⁻¹' U, hU.preimage (continuous_id.add continuous_const),
    by simpa using hBU, fun C hC hCs => ?_⟩
  have hCs' : (C + (B - A)).IsSymm := hCs.add (hB.sub hAs)
  apply gamma3_downClosed _ (hsub _ hC hCs') C hCs
  intro v
  have := hAB v
  simp only [Matrix.add_mulVec, Matrix.sub_mulVec, dotProduct_add, dotProduct_sub]
  linarith

theorem not_mem_symInterior_iff {A : Matrix (Fin 2) (Fin 2) ℝ} (hA : A.IsSymm) :
    A ∉ symInterior Gamma3 ↔ A ∈ gammaSubTarget :=
  ⟨fun h => ⟨fun hc => h ⟨hA, hc⟩, hA⟩, fun h hc => h.1 (symInterior_subset_core hc)⟩

/-- At a point where `D²u` exists (and `u` is differentiable nearby), the Hessian matrix is symmetric. -/
theorem hessMat_isSymm_of_diff {u : ℂ → ℝ} {x : ℂ} (hd : ∀ᶠ y in 𝓝 x, DifferentiableAt ℝ u y)
    (h2 : DifferentiableAt ℝ (fderiv ℝ u) x) : (hessMat u x).IsSymm := by
  refine Matrix.IsSymm.ext fun i j => ?_
  simp only [hessMat, bilinMat, Matrix.of_apply]
  exact second_derivative_symmetric_of_eventually (f' := fderiv ℝ u)
    (hd.mono fun y hy => hy.hasFDerivAt) h2.hasFDerivAt _ _

/-- **C1(c): LPS GAFA Prop. 2.8 for Γ₃** (arXiv 1208.4839v2). `U` open, `u ∈ C^{1,1}(U)`, and for a.e.
`x ∈ U`, `D²u(x)` exists and lies on `∂Γ₃`. Then `u` is a viscosity supersolution of `D²u ∈ cl Γ₃` and a
viscosity subsolution of `D²u ∉ int Γ₃` in `U`. -/
theorem gafa_prop_2_8 {U : Set ℂ} (hU : IsOpen U) {u : ℂ → ℝ} (hdiff : DifferentiableOn ℝ u U)
    {K : NNReal} (hlip : LipschitzOnWith K (fderiv ℝ u) U)
    (hae : ∀ᵐ x ∂(volume : Measure ℂ), x ∈ U → DifferentiableAt ℝ (fderiv ℝ u) x ∧
      hessMat u x ∈ closure Gamma3 ∧ hessMat u x ∉ symInterior Gamma3) :
    ViscSuper (closure Gamma3) U u ∧ ViscSub (symInterior Gamma3)ᶜ U u := by
  refine ⟨prop28_super isClosed_closure closure_gamma3_downClosed hU hdiff hlip ?_, ?_⟩
  · filter_upwards [hae] with x hx hxU
    exact ⟨(hx hxU).1, (hx hxU).2.1⟩
  · have hsub := prop28_sub isClosed_gammaSubTarget gammaSubTarget_upClosed hU hdiff hlip (by
      filter_upwards [hae] with x hx hxU
      obtain ⟨h1, -, h3⟩ := hx hxU
      have hd : ∀ᶠ y in 𝓝 x, DifferentiableAt ℝ u y :=
        Filter.mem_of_superset (hU.mem_nhds hxU)
          (fun y hy => (hdiff y hy).differentiableAt (hU.mem_nhds hy))
      exact ⟨h1, (not_mem_symInterior_iff (hessMat_isSymm_of_diff hd h1)).mp h3⟩)
    intro x₀ hx₀ ψ hψ heq hle hint
    exact (hsub x₀ hx₀ ψ hψ heq hle).1 (symInterior_subset_core hint)

end

end L37
