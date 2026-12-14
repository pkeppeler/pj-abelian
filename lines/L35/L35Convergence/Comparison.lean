import L35Convergence.Penalization
import ViscositySolns.Comparator

/-!
# Comparison (NOTES 2.6, PROOF.md sec. 2, item 2.6)

`Ω` bounded open, `w` an usc subsolution, `v` a lsc supersolution (on `cl Ω`), `w ≤ v` on `cl Ω \ Ω`.
Then `w ≤ v` on `cl Ω`.

Proof as in NOTES 2.6: strict perturbation `v_ε = v - ε|z|²/2`, doubling of variables with interior
maximisers (`exists_interior_doubled_max`), CIL Theorem 3.2 (`challenge_ishii_lemma` of the viscosity
library, quadratic-penalty form, fully proved there) giving `X ≤ Y` with `X ∉ int Γ₃` (closed superjet
of `w`) and `Y + εI ∈ cl Γ₃` (closed subjet of `v_ε`), and (G1), (G2): `X + εI ∈ cl Γ₃`, so
`X ∈ int Γ₃`, a contradiction.
-/

namespace L35

open ViscositySolns Filter Topology

lemma qle_of_ishii {α : ℝ} {x y : P2} {X Y : Mat2} (h : IshiiMatrixRelation α x y X Y) :
    QLe X Y := by
  intro z
  have := h.quadraticForm_left_le_right z
  simp only [qf]
  rw [dotProduct_comm (X.mulVec z), dotProduct_comm (Y.mulVec z)]
  linarith

theorem comparison {Ω : Set P2} (hΩ : IsOpen Ω) (hΩb : Bornology.IsBounded Ω) {w v : P2 → ℝ}
    (hw : IsViscSub Ω w) (hv : IsViscSuper Ω v)
    (hbd : ∀ z ∈ closure Ω, z ∉ Ω → w z ≤ v z) :
    ∀ z ∈ closure Ω, w z ≤ v z := by
  intro z₀ hz₀
  by_contra hcon
  push Not at hcon
  set K := closure Ω
  have hK : IsCompact K := hΩb.isCompact_closure
  set s := w z₀ - v z₀ with hs
  have hs0 : 0 < s := by linarith
  -- `q(z) = |z|²/2` is bounded on `K`
  obtain ⟨Q, hQ⟩ := usc_bddAbove hK ((contDiff_qf 1).continuous.upperSemicontinuous.upperSemicontinuousOn K)
  set Q' := max Q 1
  set ε := s / (2 * Q') with hε
  have hQ' : 0 < Q' := lt_of_lt_of_le one_pos (le_max_right _ _)
  have hε0 : 0 < ε := by positivity
  have hεQ : ε * Q' = s / 2 := by rw [hε]; field_simp
  set vε : P2 → ℝ := fun z => v z - ε * qf 1 z with hvε
  have hq0 : ∀ z, 0 ≤ qf 1 z := fun z => by rw [qf_one]; positivity
  have hvεlsc : LowerSemicontinuousOn vε K := by
    have hqc : Continuous fun z => ε * qf 1 z := ((contDiff_qf 1).continuous).const_smul ε
    have := hv.1.add (hqc.neg.continuousOn.lowerSemicontinuousOn (s := K))
    simpa [hvε, sub_eq_add_neg] using this
  -- penalisation: an interior maximiser
  obtain ⟨α, hα, x, hx, y, hy, hmax⟩ := exists_interior_doubled_max hK subset_closure hΩ hw.1
    hvεlsc (M := s) hz₀ (by simp only [hvε]; nlinarith [hq0 z₀])
    (fun z hzK hzΩ => by
      have h1 := hbd z hzK hzΩ
      have h2 := hQ z hzK
      have h3 : ε * qf 1 z ≤ ε * Q' := by
        apply mul_le_mul_of_nonneg_left _ hε0.le; exact le_trans h2 (le_max_left _ _)
      simp only [hvε]; linarith)
  -- CIL Theorem 3.2
  haveI : LocallyCompactSpace Ω := hΩ.locallyCompactSpace
  have hish := Comparator.challenge_ishii_lemma (C := Ω) (D := Ω)
    (hw.1.mono subset_closure) (hvεlsc.mono subset_closure)
  have hloc : HasQuadraticPenaltyLocalMaximumOn Ω Ω w vε α x y := by
    refine ⟨⟨hx, hy⟩, IsMaxOn.isLocalMaxOn fun q hq => ?_⟩
    simp only [Set.mem_ofPred_eq]
    exact hmax q.1 (subset_closure hq.1) q.2 (subset_closure hq.2)
  obtain ⟨P⟩ := hish α hα x y hloc
  -- the subsolution at the closed superjet
  have hsub := (hw.toViscositySubsolution hΩ).closedSuperjet_le_of_operatorContinuous
    (Gop_continuous 0) P.superjet_mem
  rw [Gop_nonpos_iff] at hsub
  simp only [zero_smul, add_zero] at hsub
  -- the strict supersolution at the closed subjet
  have hsup := (hv.toViscositySupersolution_sub hΩ ε).closedSubjet_nonneg_of_operatorContinuous
    (Gop_continuous ε) P.subjet_mem
  rw [Gop_nonneg_iff] at hsup
  have hXY := qle_of_ishii P.matrix_relation
  have hXε : P.X + ε • (1 : Mat2) ∈ closure Gamma3 :=
    closure_Gamma3_downward (fun y' => by rw [qf_add, qf_add]; linarith [hXY y']) hsup
  have := sub_smul_one_mem_interior hXε hε0
  simp only [add_sub_cancel_right] at this
  exact hsub this

/-- Uniqueness: two solutions with the same boundary values agree on `cl Ω`. -/
theorem viscSol_unique {Ω : Set P2} (hΩ : IsOpen Ω) (hΩb : Bornology.IsBounded Ω) {u v : P2 → ℝ}
    (hu : IsViscSol Ω u) (hv : IsViscSol Ω v) (hbd : ∀ z ∈ closure Ω, z ∉ Ω → u z = v z) :
    ∀ z ∈ closure Ω, u z = v z := fun z hz =>
  le_antisymm (comparison hΩ hΩb hu.2.2 hv.2.1 (fun z h1 h2 => (hbd z h1 h2).le) z hz)
    (comparison hΩ hΩb hv.2.2 hu.2.1 (fun z h1 h2 => (hbd z h1 h2).ge) z hz)

end L35
