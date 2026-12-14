import TauCeti.MeasureTheory.Function.Coarea.Eilenberg
import TauCeti.MeasureTheory.Measure.Hausdorff
import L36StepD.LemmaR

/-!
# A3. C3 (Eilenberg's inequality) in the form Lemma R uses (L9 NOTES 4.0 P5, PROOF.md sec. 4.1 step 1)

PROOF.md 4.1 step 1: "P5 + Eilenberg's inequality (Federer 2.10.25) [cited, standard]: a.e. line meets N' cap K
countably." C3 (PROOF.md sec. 6): "for E with H^1(E) < inf, the number of points of E on a.e. line in a fixed direction
is finite."

Source in Lean: TauCeti `LipschitzOnWith.ae_hausdorffMeasure_inter_preimage_lt_top` (Coarea/Eilenberg.lean @ 36c3a6a),
used with `t = 0` (`μH[0]` is counting measure) and target `ℝ`. Its constant `μ (ball 0 1)` is not Federer's sharp
one; we use only that the fibre counts are a.e. finite, so the constant is irrelevant (FORMALIZATIONS sec. 2 item 2).

`N` is covered by countably many Lipschitz curves `γ n : [0, 1] → V` (rectifiable curves, Lipschitz parametrised).
The lines are `a ↦ line a b`, labelled by `b = coord (line a b)` for a Lipschitz `coord`.
-/

namespace L36

open Set Filter MeasureTheory
open scoped NNReal ENNReal

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [MeasurableSpace V] [BorelSpace V]

/-- A Lipschitz curve on `[0, 1]` has finite `μH[1]` measure. -/
lemma hausdorff_one_image_ne_top {γ : ℝ → V} {L : ℝ≥0} (hγ : LipschitzOnWith L γ (Icc 0 1)) :
    μH[1] (γ '' Icc 0 1) ≠ ∞ := by
  refine ne_top_of_le_ne_top ?_ (hγ.hausdorffMeasure_image_le zero_le_one)
  rw [MeasureTheory.hausdorffMeasure_real, Real.volume_Icc]
  exact ENNReal.mul_ne_top (by simp) ENNReal.ofReal_ne_top

/-- **A3 (C3 applied, PROOF.md 4.1 step 1).** If `N` lies in a countable union of Lipschitz curves, then a.e. line of
a parallel family meets `N` in a countable (indeed, for each curve, finite) set. -/
theorem ae_countable_line {N : Set V} (γ : ℕ → ℝ → V) (L : ℕ → ℝ≥0)
    (hγ : ∀ n, LipschitzOnWith (L n) (γ n) (Icc 0 1)) (hN : N ⊆ ⋃ n, γ n '' Icc 0 1)
    {coord : V → ℝ} {Kc : ℝ≥0} (hcoord : LipschitzWith Kc coord)
    {line : ℝ → ℝ → V} (hline : ∀ a b, coord (line a b) = b)
    (hinj : ∀ b, Function.Injective fun a => line a b) :
    ∀ᵐ b ∂(volume : Measure ℝ), {a | line a b ∈ N}.Countable := by
  have hfin : ∀ n, ∀ᵐ b ∂(volume : Measure ℝ), (γ n '' Icc 0 1 ∩ coord ⁻¹' {b}).Finite := by
    intro n
    have hA : μH[(Module.finrank ℝ ℝ : ℝ) + 0] (γ n '' Icc 0 1) ≠ ∞ := by
      simpa using hausdorff_one_image_ne_top (hγ n)
    filter_upwards [(hcoord.lipschitzOnWith (s := γ n '' Icc 0 1)).ae_hausdorffMeasure_inter_preimage_lt_top
      volume hA] with b hb
    rw [TauCeti.hausdorffMeasure_zero_eq_count, Measure.count_apply_lt_top] at hb
    exact hb
  rw [← ae_all_iff] at hfin
  filter_upwards [hfin] with b hb
  have hsub : {a | line a b ∈ N} ⊆ ⋃ n, (fun a => line a b) ⁻¹' (γ n '' Icc 0 1 ∩ coord ⁻¹' {b}) := by
    intro a ha
    obtain ⟨n, hn⟩ := mem_iUnion.1 (hN ha)
    exact mem_iUnion.2 ⟨n, hn, by simp [hline]⟩
  refine Countable.mono hsub (countable_iUnion fun n => ?_)
  exact ((hb n).preimage (hinj b).injOn).countable

/-- The same, restricted to a parameter interval (the form `lemmaR_pg` takes). -/
theorem ae_countable_line_restrict {N : Set V} (γ : ℕ → ℝ → V) (L : ℕ → ℝ≥0)
    (hγ : ∀ n, LipschitzOnWith (L n) (γ n) (Icc 0 1)) (hN : N ⊆ ⋃ n, γ n '' Icc 0 1)
    {coord : V → ℝ} {Kc : ℝ≥0} (hcoord : LipschitzWith Kc coord)
    {line : ℝ → ℝ → V} (hline : ∀ a b, coord (line a b) = b)
    (hinj : ∀ b, Function.Injective fun a => line a b) (I : Set ℝ) :
    ∀ᵐ b ∂(volume.restrict I), {a ∈ I | line a b ∈ N}.Countable := by
  filter_upwards [ae_restrict_of_ae (ae_countable_line γ L hγ hN hcoord hline hinj)] with b hb
  exact hb.mono fun a ha => ha.2

end L36
