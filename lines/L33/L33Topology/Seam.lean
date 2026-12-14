import L33Topology.LemmaTIter

/-!
# L10 Theorem 1 (a), (b) at finite depth: re-proved from L8

Re-proof at L33's pin of `lines/L8/SandpileL8/SeamCurve.lean` (L8 theorem names kept: `Kt`, `sX`, `sY`, `kap`,
`seam_bounds`, `sbStep`, `sbNode`, `node_bounds`; statements identical, proofs adapted where Mathlib changed).
Mediant rules `sX(r) = t² (r+t+1)/((r+t)K)`, `sY(r) = (rt+t+1)/((rt+1)K)`, `K = t²+t+1`, `κ = 1 - 1/K`.
`node_bounds`: on the Stern-Brocot tree, depth-`d` increments of X and Y are positive and `≤ κ^d` times the root's.
-/

namespace L33.Seam

noncomputable def Kt (t : ℝ) : ℝ := t ^ 2 + t + 1
noncomputable def sX (r t : ℝ) : ℝ := t ^ 2 * (r + t + 1) / ((r + t) * Kt t)
noncomputable def sY (r t : ℝ) : ℝ := (r * t + t + 1) / ((r * t + 1) * Kt t)
noncomputable def kap (t : ℝ) : ℝ := 1 - 1 / Kt t

section bounds
variable {r t : ℝ} (hr : 0 < r) (ht : 1 < t)
include hr ht

omit hr in
lemma Kt_pos : 0 < Kt t := by unfold Kt; nlinarith

lemma one_sub_sX : 1 - sX r t = (r * t + r + t) / ((r + t) * Kt t) := by
  have := Kt_pos ht
  have h1 : r + t ≠ 0 := by linarith
  unfold sX; field_simp; unfold Kt; ring

lemma one_sub_sY : 1 - sY r t = t ^ 2 * (r * t + r + 1) / ((r * t + 1) * Kt t) := by
  have := Kt_pos ht
  have h1 : r * t + 1 ≠ 0 := by nlinarith
  unfold sY; field_simp; unfold Kt; ring

lemma kap_sub_sX : kap t - sX r t = r * t / ((r + t) * Kt t) := by
  have := Kt_pos ht
  have h1 : r + t ≠ 0 := by linarith
  unfold kap sX; field_simp; unfold Kt; ring

lemma kap_sub_one_sub_sY : kap t - (1 - sY r t) = t / ((r * t + 1) * Kt t) := by
  have := Kt_pos ht
  have h1 : r * t + 1 ≠ 0 := by nlinarith
  unfold kap sY; field_simp; unfold Kt; ring

lemma kap_sub_one_sub_sX : kap t - (1 - sX r t) =
    ((t - 1) ^ 3 + (t - 1) ^ 2 * r + 4 * (t - 1) ^ 2 + 2 * (t - 1) * r + 4 * (t - 1) + 1) /
      ((r + t) * Kt t) := by
  have := Kt_pos ht
  have h1 : r + t ≠ 0 := by linarith
  unfold kap sX; field_simp; unfold Kt; ring

lemma kap_sub_sY : kap t - sY r t =
    ((t - 1) ^ 3 * r + 4 * (t - 1) ^ 2 * r + (t - 1) ^ 2 + 4 * (t - 1) * r + 2 * (t - 1) + r) /
      ((r * t + 1) * Kt t) := by
  have := Kt_pos ht
  have h1 : r * t + 1 ≠ 0 := by nlinarith
  unfold kap sY; field_simp; unfold Kt; ring

/-- **L10 Theorem 1 (a).** -/
theorem seam_bounds :
    (0 < sX r t ∧ sX r t < kap t) ∧ (0 < 1 - sX r t ∧ 1 - sX r t < kap t) ∧
    (0 < sY r t ∧ sY r t < kap t) ∧ (0 < 1 - sY r t ∧ 1 - sY r t < kap t) := by
  have hK := Kt_pos ht
  have he : 0 < t - 1 := by linarith
  have ht0 : 0 < t := by linarith
  have d1 : 0 < (r + t) * Kt t := mul_pos (by linarith) hK
  have d2 : 0 < (r * t + 1) * Kt t := mul_pos (by nlinarith) hK
  have N1 : 0 < (t - 1) ^ 3 + (t - 1) ^ 2 * r + 4 * (t - 1) ^ 2 + 2 * (t - 1) * r + 4 * (t - 1) + 1 := by
    have := pow_pos he 3; have := mul_pos (pow_pos he 2) hr; have := pow_pos he 2
    have := mul_pos he hr; linarith
  have N2 : 0 < (t - 1) ^ 3 * r + 4 * (t - 1) ^ 2 * r + (t - 1) ^ 2 + 4 * (t - 1) * r + 2 * (t - 1) + r := by
    have := mul_pos (pow_pos he 3) hr; have := mul_pos (pow_pos he 2) hr; have := pow_pos he 2
    have := mul_pos he hr; linarith
  have a1 : 0 < sX r t := by unfold sX; exact div_pos (by positivity) d1
  have a2 : 0 < kap t - sX r t := by rw [kap_sub_sX hr ht]; exact div_pos (by positivity) d1
  have a3 : 0 < 1 - sX r t := by rw [one_sub_sX hr ht]; exact div_pos (by positivity) d1
  have a4 : 0 < kap t - (1 - sX r t) := by rw [kap_sub_one_sub_sX hr ht]; exact div_pos N1 d1
  have b1 : 0 < sY r t := by unfold sY; exact div_pos (by positivity) d2
  have b2 : 0 < kap t - sY r t := by rw [kap_sub_sY hr ht]; exact div_pos N2 d2
  have b3 : 0 < 1 - sY r t := by rw [one_sub_sY hr ht]; exact div_pos (by positivity) d2
  have b4 : 0 < kap t - (1 - sY r t) := by rw [kap_sub_one_sub_sY hr ht]; exact div_pos ht0 d2
  exact ⟨⟨a1, by linarith⟩, ⟨a3, by linarith⟩, ⟨b1, by linarith⟩, ⟨b3, by linarith⟩⟩

end bounds

/-! ## Finite-depth increments on the Stern-Brocot tree -/

/-- One step down the tree: `false` = left child (`r ↦ 1 + r`, factors `sX`, `sY`),
`true` = right child (`r ↦ r/(1+r)`, factors `1 - sX`, `1 - sY`). State `(r, dX, dY)`. -/
noncomputable def sbStep (t : ℝ) (st : ℝ × ℝ × ℝ) (b : Bool) : ℝ × ℝ × ℝ :=
  if b then (st.1 / (1 + st.1), (1 - sX st.1 t) * st.2.1, (1 - sY st.1 t) * st.2.2)
  else (1 + st.1, sX st.1 t * st.2.1, sY st.1 t * st.2.2)

/-- State at the node reached by path `p` from `(r, dX, dY)`. -/
noncomputable def sbNode (t : ℝ) (p : List Bool) (st : ℝ × ℝ × ℝ) : ℝ × ℝ × ℝ :=
  p.foldl (sbStep t) st

/-- **L10 Theorem 1 (b), finite depth.** For `t > 1`, starting from `r > 0` and positive increments,
every node at depth `d = p.length` has positive increments bounded by `κ^d` times the root ones. -/
theorem node_bounds {t : ℝ} (ht : 1 < t) :
    ∀ (p : List Bool) (r x y : ℝ), 0 < r → 0 < x → 0 < y →
      0 < (sbNode t p (r, x, y)).1 ∧
      0 < (sbNode t p (r, x, y)).2.1 ∧ (sbNode t p (r, x, y)).2.1 ≤ kap t ^ p.length * x ∧
      0 < (sbNode t p (r, x, y)).2.2 ∧ (sbNode t p (r, x, y)).2.2 ≤ kap t ^ p.length * y := by
  intro p
  induction p with
  | nil => intro r x y hr hx hy; simp [sbNode]; exact ⟨hr, hx, hy⟩
  | cons b p ih =>
    intro r x y hr hx hy
    obtain ⟨⟨a1, a2⟩, ⟨a3, a4⟩, ⟨b1, b2⟩, ⟨b3, b4⟩⟩ := seam_bounds hr ht
    have hk : 0 < kap t := by linarith
    have hstep : sbNode t (b :: p) (r, x, y) = sbNode t p (sbStep t (r, x, y) b) := rfl
    rw [hstep]
    cases b with
    | false =>
      have h := ih (1 + r) (sX r t * x) (sY r t * y) (by linarith) (mul_pos a1 hx) (mul_pos b1 hy)
      simp only [sbStep, Bool.false_eq_true, ite_false]
      refine ⟨h.1, h.2.1, ?_, h.2.2.2.1, ?_⟩
      · calc _ ≤ kap t ^ p.length * (sX r t * x) := h.2.2.1
          _ ≤ kap t ^ p.length * (kap t * x) := by
              apply mul_le_mul_of_nonneg_left _ (pow_nonneg hk.le _); nlinarith
          _ = kap t ^ (p.length + 1) * x := by ring
      · calc _ ≤ kap t ^ p.length * (sY r t * y) := h.2.2.2.2
          _ ≤ kap t ^ p.length * (kap t * y) := by
              apply mul_le_mul_of_nonneg_left _ (pow_nonneg hk.le _); nlinarith
          _ = kap t ^ (p.length + 1) * y := by ring
    | true =>
      have h := ih (r / (1 + r)) ((1 - sX r t) * x) ((1 - sY r t) * y)
        (div_pos hr (by linarith)) (mul_pos a3 hx) (mul_pos b3 hy)
      simp only [sbStep, ite_true]
      refine ⟨h.1, h.2.1, ?_, h.2.2.2.1, ?_⟩
      · calc _ ≤ kap t ^ p.length * ((1 - sX r t) * x) := h.2.2.1
          _ ≤ kap t ^ p.length * (kap t * x) := by
              apply mul_le_mul_of_nonneg_left _ (pow_nonneg hk.le _); nlinarith
          _ = kap t ^ (p.length + 1) * x := by ring
      · calc _ ≤ kap t ^ p.length * ((1 - sY r t) * y) := h.2.2.2.2
          _ ≤ kap t ^ p.length * (kap t * y) := by
              apply mul_le_mul_of_nonneg_left _ (pow_nonneg hk.le _); nlinarith
          _ = kap t ^ (p.length + 1) * y := by ring

theorem kap_nonneg {t : ℝ} (ht : 1 < t) : 0 ≤ kap t := by
  have hK : 1 < Kt t := by unfold Kt; nlinarith
  unfold kap
  have : 1 / Kt t < 1 := by rw [div_lt_one (by linarith)]; exact hK
  linarith

theorem kap_lt_one {t : ℝ} (ht : 1 < t) : kap t < 1 := by
  have hK : 0 < Kt t := by unfold Kt; nlinarith
  unfold kap
  have : 0 < 1 / Kt t := by positivity
  linarith

end L33.Seam
