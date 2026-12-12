import SandpileL8.Seam

/-!
# L8 Phase C: the composed tree-of-intervals theorem (symmetric corner, L3c sec. 8.1)

A family of intervals indexed by `ι`, each with denominator ratio `r i` and mediant children `L i`, `R i`
(Calkin-Wilf: `r (L i) = 1 + r i`, `r (R i) = r i / (1 + r i)`). Each interval carries the normalised mean
`A1 i` and variance `V i` of the seam profile, plus the normalised mediant value `σ i`.
Hypotheses (all explicit):
* (H1) the interval law `r A1^2 - (1 - A1)^2 / r = 2 V` on every interval;
* (H2) `0 < A1 < 1`, `V ≥ 0`, `σ ∈ [0,1]`;
* moment additivity: the parent's mean and second moment come from the children's, split at the mediant.
Conclusion: every interval has `A1 = tau/(tau + r)`, `V = r (tau^2 - 1)/(2 (tau + r)^2)`, and
`σ = tau^2 (r + tau + 1)/((r + tau)(tau^2 + tau + 1))`. The solution is unique, and no bound on `t` is assumed.
-/

namespace SandpileL8

lemma child_L {r rL a v tL : ℝ} (hr : 0 < r) (htL : 0 ≤ tL) (hrL : rL = 1 + r)
    (ha : a = tL / (tL + rL)) (hv : v = rL * (tL ^ 2 - 1) / (2 * (tL + rL) ^ 2)) :
    a = a1L r tL ∧ v + a ^ 2 = m2L r tL := by
  have e : tL + rL = tL + 1 + r := by rw [hrL]; ring
  constructor
  · rw [ha, e]; rfl
  · rw [hv, ha, e, hrL]; unfold m2L a1L; ring

lemma child_R {r rR a v tR : ℝ} (hr : 0 < r) (htR : 0 ≤ tR) (hrR : rR = r / (1 + r))
    (ha : a = tR / (tR + rR)) (hv : v = rR * (tR ^ 2 - 1) / (2 * (tR + rR) ^ 2)) :
    a = a1R r tR ∧ v + a ^ 2 = m2R r tR := by
  have h1 : (1 + r) ≠ 0 := by linarith
  have h2 : tR * (1 + r) + r ≠ 0 := by nlinarith
  have h3 : tR + r / (1 + r) ≠ 0 := by
    have : 0 < tR + r / (1 + r) := by
      have := div_pos hr (by linarith : (0:ℝ) < 1 + r); linarith
    exact this.ne'
  have ea : a = a1R r tR := by
    rw [ha, hrR]; unfold a1R; field_simp
  refine ⟨ea, ?_⟩
  rw [hv, ea, hrR]
  unfold m2R
  field_simp
  ring

/-- **Tree-of-intervals theorem (L3c sec. 8.1, composed).** See the module docstring. -/
theorem tree_of_intervals {ι : Type*} (L R : ι → ι) (r A1 V σ : ι → ℝ)
    (hr : ∀ i, 0 < r i) (hrL : ∀ i, r (L i) = 1 + r i) (hrR : ∀ i, r (R i) = r i / (1 + r i))
    (hA : ∀ i, 0 < A1 i ∧ A1 i < 1) (hV : ∀ i, 0 ≤ V i) (hσ : ∀ i, 0 ≤ σ i ∧ σ i ≤ 1)
    (hlaw : ∀ i, r i * A1 i ^ 2 - (1 - A1 i) ^ 2 / r i = 2 * V i)
    (hm1 : ∀ i, A1 i = r i / (1 + r i) * σ i * A1 (L i)
      + 1 / (1 + r i) * (σ i + (1 - σ i) * A1 (R i)))
    (hm2 : ∀ i, V i + A1 i ^ 2 = r i / (1 + r i) * σ i ^ 2 * (V (L i) + A1 (L i) ^ 2)
      + 1 / (1 + r i) * (σ i ^ 2 + 2 * σ i * (1 - σ i) * A1 (R i)
        + (1 - σ i) ^ 2 * (V (R i) + A1 (R i) ^ 2))) :
    ∀ i, A1 i = tau / (tau + r i) ∧ V i = r i * (tau ^ 2 - 1) / (2 * (tau + r i) ^ 2) ∧
      σ i = tau ^ 2 * (r i + tau + 1) / ((r i + tau) * (tau ^ 2 + tau + 1)) := by
  set t : ι → ℝ := fun i => r i * A1 i / (1 - A1 i) with ht
  have hp : ∀ i, 1 ≤ t i ∧ A1 i = t i / (t i + r i) ∧
      V i = r i * (t i ^ 2 - 1) / (2 * (t i + r i) ^ 2) :=
    fun i => law_param (hr i) (hA i).1 (hA i).2 (hlaw i) (hV i)
  -- each node: t = F(t_L, t_R), and σ = N/E
  have hnode : ∀ i, t i = F (t (L i)) (t (R i)) ∧
      σ i = nodeN (r i) (t (L i)) (t (R i)) / nodeE (r i) (t (L i)) (t (R i)) := by
    intro i
    have tL1 := (hp (L i)).1
    have tR1 := (hp (R i)).1
    have cL := child_L (hr i) (by linarith) (hrL i) (hp (L i)).2.1 (hp (L i)).2.2
    have cR := child_R (hr i) (by linarith) (hrR i) (hp (R i)).2.1 (hp (R i)).2.2
    have hP1 : A1 i = nodeP1 (r i) (t (L i)) (t (R i)) (σ i) := by
      rw [hm1 i, cL.1, cR.1]; rfl
    have hP2 : V i + A1 i ^ 2 = nodeP2 (r i) (t (L i)) (t (R i)) (σ i) := by
      rw [hm2 i, cL.2, cR.2, cR.1]; rfl
    have hlaw' : r i * nodeP1 (r i) (t (L i)) (t (R i)) (σ i) ^ 2
        - (1 - nodeP1 (r i) (t (L i)) (t (R i)) (σ i)) ^ 2 / r i
        = 2 * (nodeP2 (r i) (t (L i)) (t (R i)) (σ i)
          - nodeP1 (r i) (t (L i)) (t (R i)) (σ i) ^ 2) := by
      rw [← hP1, ← hP2]; linear_combination hlaw i
    obtain ⟨hs, hF⟩ := node_equation (hr i) tL1 tR1 (hσ i).1 (hσ i).2 hlaw'
    refine ⟨?_, hs⟩
    rw [← hP1] at hF
    exact hF
  have htau : ∀ i, t i = tau :=
    tree_unique L R t (fun i => (hp i).1) (fun i => (hnode i).1)
  intro i
  have e1 := (hp i).2.1
  have e2 := (hp i).2.2
  rw [htau i] at e1 e2
  refine ⟨e1, e2, ?_⟩
  rw [(hnode i).2, htau (L i), htau (R i)]
  exact sigma_closed (hr i)

end SandpileL8
