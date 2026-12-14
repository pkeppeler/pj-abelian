import L35Convergence.Bridge
import ViscositySolns.Comparison.DoublingVariables

/-!
# Penalisation (the use of CIL Lemma 3.1 in NOTES 2.6), proved here

For `K` compact, `Ω ⊆ K` open, `w` usc and `v` lsc on `K`, if `w - v` reaches `M` somewhere on `K`
but stays `< M` on `K \ Ω`, then for some `α > 0` the doubled function
`Φ_α(x, y) = w x - v y - (α/2)|x - y|²` has a maximiser over `K × K` with both points in `Ω`.

(CIL Lemma 3.1 says maximisers satisfy `α|x_α - y_α|² → 0` and cluster at maximisers of `w - v`; NOTES 2.6
uses it only to place `x_α, y_α` in `Ω` for large `α`. That is the statement proved here.)
-/

namespace L35

open ViscositySolns Filter Topology

lemma lsc_comp_snd {K K' : Set P2} {f : P2 → ℝ} (hf : LowerSemicontinuousOn f K') :
    LowerSemicontinuousOn (fun q : P2 × P2 => f q.2) (K ×ˢ K') := by
  intro q hq y hy
  have ht : Tendsto Prod.snd (𝓝[K ×ˢ K'] q) (𝓝[K'] q.2) :=
    tendsto_nhdsWithin_iff.2 ⟨(continuous_snd.tendsto q).mono_left nhdsWithin_le_nhds,
      eventually_nhdsWithin_of_forall fun p hp => hp.2⟩
  exact ht.eventually (hf q.2 hq.2 y hy)

lemma lsc_neg_comp_fst {K K' : Set P2} {f : P2 → ℝ} (hf : UpperSemicontinuousOn f K) :
    LowerSemicontinuousOn (fun q : P2 × P2 => -f q.1) (K ×ˢ K') := by
  intro q hq y hy
  have ht : Tendsto Prod.fst (𝓝[K ×ˢ K'] q) (𝓝[K] q.1) :=
    tendsto_nhdsWithin_iff.2 ⟨(continuous_fst.tendsto q).mono_left nhdsWithin_le_nhds,
      eventually_nhdsWithin_of_forall fun p hp => hp.1⟩
  have := ht.eventually (hf q.1 hq.1 (-y) (by linarith))
  exact this.mono fun p hp => by linarith

lemma continuous_quadraticPenalty (α : ℝ) :
    Continuous fun q : P2 × P2 => quadraticPenalty α q.1 q.2 := by
  simp only [quadraticPenalty, dotProduct, Fin.sum_univ_two, Pi.sub_apply]
  fun_prop

lemma dot_self_nonneg (z : P2) : 0 ≤ dotProduct z z := by
  simp only [dotProduct, Fin.sum_univ_two]; nlinarith [sq_nonneg (z 0), sq_nonneg (z 1)]

/-- Maximisers of the doubled function exist. -/
lemma exists_doubled_max {K : Set P2} (hK : IsCompact K) (hne : K.Nonempty) {w v : P2 → ℝ}
    (hw : UpperSemicontinuousOn w K) (hv : LowerSemicontinuousOn v K) (α : ℝ) :
    ∃ q ∈ K ×ˢ K, ∀ q' ∈ K ×ˢ K,
      w q'.1 - v q'.2 - quadraticPenalty α q'.1 q'.2 ≤ w q.1 - v q.2 - quadraticPenalty α q.1 q.2 := by
  have hlsc : LowerSemicontinuousOn
      (fun q : P2 × P2 => -w q.1 + v q.2 + quadraticPenalty α q.1 q.2) (K ×ˢ K) :=
    ((lsc_neg_comp_fst hw).add (lsc_comp_snd hv)).add
      (continuous_quadraticPenalty α).continuousOn.lowerSemicontinuousOn
  obtain ⟨q, hq, hmin⟩ := hlsc.exists_isMinOn (hne.prod hne) (hK.prod hK)
  refine ⟨q, hq, fun q' hq' => ?_⟩
  have := hmin hq'
  simp only [Set.mem_ofPred_eq] at this
  linarith

/-- Upper bound of an usc function on a compact set. -/
lemma usc_bddAbove {K : Set P2} (hK : IsCompact K) {w : P2 → ℝ} (hw : UpperSemicontinuousOn w K) :
    ∃ A, ∀ z ∈ K, w z ≤ A := by
  rcases K.eq_empty_or_nonempty with h | hne
  · exact ⟨0, by simp [h]⟩
  have hl : LowerSemicontinuousOn (fun z => -w z) K := by
    intro z hz y hy
    exact (hw z hz (-y) (by linarith)).mono fun p hp => by linarith
  obtain ⟨a, _, ha⟩ := hl.exists_isMinOn hne hK
  exact ⟨w a, fun z hz => by have := ha hz; simp only [Set.mem_ofPred_eq] at this; linarith⟩

lemma lsc_bddBelow {K : Set P2} (hK : IsCompact K) {v : P2 → ℝ} (hv : LowerSemicontinuousOn v K) :
    ∃ B, ∀ z ∈ K, B ≤ v z := by
  rcases K.eq_empty_or_nonempty with h | hne
  · exact ⟨0, by simp [h]⟩
  obtain ⟨a, _, ha⟩ := hv.exists_isMinOn hne hK
  exact ⟨v a, fun z hz => ha hz⟩

/-- **Penalisation.** -/
theorem exists_interior_doubled_max {K Ω : Set P2} (hK : IsCompact K) (hΩK : Ω ⊆ K)
    (hΩ : IsOpen Ω) {w v : P2 → ℝ} (hw : UpperSemicontinuousOn w K)
    (hv : LowerSemicontinuousOn v K) {M : ℝ} {z₀ : P2} (hz₀ : z₀ ∈ K) (hM : M ≤ w z₀ - v z₀)
    (hb : ∀ z ∈ K, z ∉ Ω → w z - v z < M) :
    ∃ α : ℝ, 0 < α ∧ ∃ x ∈ Ω, ∃ y ∈ Ω, ∀ x' ∈ K, ∀ y' ∈ K,
      w x' - v y' - quadraticPenalty α x' y' ≤ w x - v y - quadraticPenalty α x y := by
  by_contra hcon
  push Not at hcon
  have hne : K.Nonempty := ⟨z₀, hz₀⟩
  obtain ⟨A, hA⟩ := usc_bddAbove hK hw
  obtain ⟨B, hB⟩ := lsc_bddBelow hK hv
  -- maximisers for `α = k + 1`
  choose q hqK hqmax using fun k : ℕ => exists_doubled_max hK hne hw hv ((k : ℝ) + 1)
  have hα : ∀ k : ℕ, (0 : ℝ) < (k : ℝ) + 1 := fun k => by positivity
  -- each maximiser leaves `Ω` in one coordinate
  have hout : ∀ k, (q k).1 ∉ Ω ∨ (q k).2 ∉ Ω := by
    intro k
    by_contra h
    push Not at h
    obtain ⟨x', hx', y', hy', hlt⟩ := hcon _ (hα k) (q k).1 h.1 (q k).2 h.2
    exact absurd (hqmax k (x', y') ⟨hx', hy'⟩) (not_le.2 hlt)
  -- value bound: `M ≤ Φ_k(q k)`, so `w x_k - v y_k ≥ M` and the penalty is `≤ A - B - M`
  have hval : ∀ k, M ≤ w (q k).1 - v (q k).2 - quadraticPenalty ((k : ℝ) + 1) (q k).1 (q k).2 := by
    intro k
    have := hqmax k (z₀, z₀) ⟨hz₀, hz₀⟩
    simp only [quadraticPenalty, sub_self, dotProduct_zero, mul_zero, sub_zero] at this ⊢
    linarith
  have hpen : ∀ k : ℕ, ((k : ℝ) + 1) / 2 * dotProduct ((q k).1 - (q k).2) ((q k).1 - (q k).2)
      ≤ A - B - M := by
    intro k
    have h1 := hval k
    have h2 := hA _ (hqK k).1; have h3 := hB _ (hqK k).2
    simp only [quadraticPenalty] at h1
    linarith
  -- compactness
  obtain ⟨qhat, hqhat, φ, hφ, hlim⟩ :=
    (hK.prod hK).tendsto_subseq (fun k => hqK k)
  have hlim1 : Tendsto (fun j => (q (φ j)).1) atTop (𝓝 qhat.1) :=
    (continuous_fst.tendsto _).comp hlim
  have hlim2 : Tendsto (fun j => (q (φ j)).2) atTop (𝓝 qhat.2) :=
    (continuous_snd.tendsto _).comp hlim
  -- the two limits agree
  have hd : Tendsto (fun j => dotProduct ((q (φ j)).1 - (q (φ j)).2) ((q (φ j)).1 - (q (φ j)).2))
      atTop (𝓝 (dotProduct (qhat.1 - qhat.2) (qhat.1 - qhat.2))) := by
    have hc : Continuous fun p : P2 × P2 => dotProduct (p.1 - p.2) (p.1 - p.2) := by
      simp only [dotProduct, Fin.sum_univ_two, Pi.sub_apply]; fun_prop
    exact (hc.tendsto _).comp hlim
  have hd0 : Tendsto (fun j => dotProduct ((q (φ j)).1 - (q (φ j)).2) ((q (φ j)).1 - (q (φ j)).2))
      atTop (𝓝 0) := by
    set L := max (A - B - M) 0
    have hbound : ∀ j, dotProduct ((q (φ j)).1 - (q (φ j)).2) ((q (φ j)).1 - (q (φ j)).2)
        ≤ 2 * L / ((φ j : ℝ) + 1) := by
      intro j
      have h := hpen (φ j)
      rw [le_div_iff₀ (hα _)]
      have : A - B - M ≤ L := le_max_left _ _
      nlinarith
    have hto : Tendsto (fun j => 2 * L / ((φ j : ℝ) + 1)) atTop (𝓝 0) := by
      have h1 : Tendsto (fun j => ((φ j : ℝ) + 1)) atTop atTop :=
        tendsto_atTop_add_const_right _ _
          (tendsto_natCast_atTop_atTop.comp hφ.tendsto_atTop)
      exact tendsto_const_nhds.div_atTop h1
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hto
      (fun j => dot_self_nonneg _) hbound
  have heq : qhat.1 = qhat.2 := by
    have h := tendsto_nhds_unique hd hd0
    have h' : dotProduct (qhat.1 - qhat.2) (qhat.1 - qhat.2) = 0 := h
    have : qhat.1 - qhat.2 = 0 := by
      have hs : ((qhat.1 - qhat.2) 0) ^ 2 + ((qhat.1 - qhat.2) 1) ^ 2 = 0 := by
        simpa [dotProduct, Fin.sum_univ_two, sq] using h'
      have a0 : ((qhat.1 - qhat.2) 0) ^ 2 = 0 := by
        nlinarith [sq_nonneg ((qhat.1 - qhat.2) 0), sq_nonneg ((qhat.1 - qhat.2) 1)]
      have a1 : ((qhat.1 - qhat.2) 1) ^ 2 = 0 := by
        nlinarith [sq_nonneg ((qhat.1 - qhat.2) 0), sq_nonneg ((qhat.1 - qhat.2) 1)]
      ext i; fin_cases i
      · exact pow_eq_zero_iff (n := 2) (by norm_num) |>.1 a0
      · exact pow_eq_zero_iff (n := 2) (by norm_num) |>.1 a1
    exact sub_eq_zero.1 this
  -- the limit is outside `Ω`
  have hnot : qhat.1 ∉ Ω := by
    intro hin
    have e1 := hlim1.eventually (hΩ.mem_nhds hin)
    have e2 := hlim2.eventually (hΩ.mem_nhds (heq ▸ hin))
    obtain ⟨j, hj1, hj2⟩ := (e1.and e2).exists
    rcases hout (φ j) with h | h
    · exact h hj1
    · exact h hj2
  -- semicontinuity contradicts `M ≤ w x_k - v y_k`
  have hgap := hb qhat.1 hqhat.1 hnot
  set g := M - (w qhat.1 - v qhat.1)
  have hg : 0 < g := by simp only [g]; linarith
  have hw' := hw qhat.1 hqhat.1 (w qhat.1 + g / 3) (by linarith)
  have hv' := hv qhat.1 hqhat.1 (v qhat.1 - g / 3) (by linarith)
  have t1 : Tendsto (fun j => (q (φ j)).1) atTop (𝓝[K] qhat.1) :=
    tendsto_nhdsWithin_iff.2 ⟨hlim1, Eventually.of_forall fun j => (hqK _).1⟩
  have t2 : Tendsto (fun j => (q (φ j)).2) atTop (𝓝[K] qhat.1) :=
    tendsto_nhdsWithin_iff.2 ⟨heq ▸ hlim2, Eventually.of_forall fun j => (hqK _).2⟩
  obtain ⟨j, hj1, hj2⟩ := ((t1.eventually hw').and (t2.eventually hv')).exists
  have h1 := hval (φ j)
  have hp : 0 ≤ quadraticPenalty ((φ j : ℝ) + 1) (q (φ j)).1 (q (φ j)).2 := by
    simp only [quadraticPenalty]
    exact mul_nonneg (by positivity) (dot_self_nonneg _)
  linarith

end L35
