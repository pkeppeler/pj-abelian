import L33Topology.HexCone

/-!
# A.2 ray orientation: a C¹ arc in a closed cone leaves into the cone

N 9.1 / L10 Theorem 5: at a contact, each fill arc leaves along its tangent line toward the apex. The LPS tangent rule
gives the line (`apex_*` re-proved from L8); the orientation follows from F ⊆ Z (A.3) and the corner cone of `Z`
(`hex_cone_*`): an arc that stays in the closed half-plane `{0 ≤ cross u (p - a)}` has its tangent in that closed
half-plane.

* `L33.cross_tangent_nonneg`: the half-plane statement, from the slope limit.
* `L33.tangent_toward_apex`: if the arc stays in `Cone a u w` (`cross u w > 0`) and its tangent is `k w` (on the edge
  line through the apex), then `k > 0`; likewise for `k u`.
-/

open Set Function Filter Topology

namespace L33

theorem continuous_cross_left (u : ℂ) : Continuous fun p : ℂ => cross u p := by
  unfold cross; fun_prop

theorem cross_smul_right (u p : ℂ) (t : ℝ) : cross u (t • p) = t * cross u p := by
  simp only [cross, Complex.real_smul, Complex.re_ofReal_mul, Complex.im_ofReal_mul]; ring

/-- **Tangent in the closed half-plane.** -/
theorem cross_tangent_nonneg {a b : ℂ} {c : Path a b} {v u : ℂ} (hC1 : C1Start c v)
    (hside : ∀ p ∈ range c, 0 ≤ cross u (p - a)) : 0 ≤ cross u v := by
  obtain ⟨γ', δ, hδ, h0, hd0, -, -⟩ := hC1
  have hslope : Tendsto (fun t : ℝ => t⁻¹ • (c.extend t - a)) (𝓝[>] 0) (𝓝 v) := by
    have := hasDerivWithinAt_iff_tendsto_slope.mp hd0
    have e : Ici (0 : ℝ) \ {0} = Ioi 0 := by
      ext t; simp [lt_iff_le_and_ne, eq_comm]
    rw [e] at this
    refine this.congr fun t => ?_
    simp [slope_def_module]
  have hlim : Tendsto (fun t : ℝ => cross u (t⁻¹ • (c.extend t - a))) (𝓝[>] 0) (𝓝 (cross u v)) :=
    ((continuous_cross_left u).tendsto v).comp hslope
  refine ge_of_tendsto hlim ?_
  filter_upwards [self_mem_nhdsWithin] with t ht
  rw [cross_smul_right]
  have hmem : c.extend t ∈ range c := by rw [← Path.extend_range]; exact mem_range_self t
  exact mul_nonneg (inv_nonneg.mpr (le_of_lt ht)) (hside _ hmem)

/-- **Toward the apex.** An arc staying in the corner cone, with tangent on an edge line, leaves along the edge
toward the apex. -/
theorem tangent_toward_apex {a b : ℂ} {c : Path a b} {u w v : ℂ} (hC1 : C1Start c v) (hv : v ≠ 0)
    (huw : 0 < cross u w) (hcone : range c ⊆ Cone a u w) :
    (∀ k : ℝ, v = k * w → 0 < k) ∧ (∀ k : ℝ, v = k * u → 0 < k) := by
  have h1 := cross_tangent_nonneg hC1 (fun p hp => (hcone hp).1)
  -- the second half-plane: `0 ≤ cross (p - a) w`, i.e. `0 ≤ cross (-w) (p - a)`
  have h2 := cross_tangent_nonneg (u := -w) hC1 (fun p hp => by
    have := (hcone hp).2
    simp only [cross, Complex.neg_re, Complex.neg_im] at this ⊢; linarith)
  refine ⟨fun k hk => ?_, fun k hk => ?_⟩
  · rw [hk, cross_ofReal_mul_right] at h1
    have hk0 : k ≠ 0 := by rintro rfl; simp at hk; exact hv hk
    rcases lt_or_gt_of_ne hk0 with h | h
    · exfalso; nlinarith
    · exact h
  · rw [hk, cross_ofReal_mul_right] at h2
    have hk0 : k ≠ 0 := by rintro rfl; simp at hk; exact hv hk
    have e : cross (-w) u = cross u w := by simp only [cross, Complex.neg_re, Complex.neg_im]; ring
    rw [e] at h2
    rcases lt_or_gt_of_ne hk0 with h | h
    · exfalso; nlinarith
    · exact h

end L33
