import L35Convergence.Touch

/-!
# Second-order Taylor bounds along a segment

* `seg_lower`, `seg_upper` (1D): if `g'' ≥ 2c` (resp. `≤`) on `[0,1]` then
  `g(1) ≥ g(0) + g'(0) + c` (resp. `≤`).
* `taylor_lower`, `taylor_upper`: for `φ ∈ C²` and a segment `[a, a+h]` on which
  `q_B(h) ≤ q_{D²φ}(h)` (resp. `≥`): `φ(a+h) ≥ φ(a) + Dφ(a)h + q_B(h)` (resp. `≤`).
* `quartic_*`: the algebra of `Q(z) = s(z - x₀)²`, `s` the squared Euclidean norm, used to make touching
  strict.
-/

namespace L35

open ViscositySolns Filter Topology Set

lemma mono_of_hasDerivAt {k k' : ℝ → ℝ} (hk : ∀ t, HasDerivAt k (k' t) t)
    (hpos : ∀ t ∈ Ioo (0 : ℝ) 1, 0 ≤ k' t) : MonotoneOn k (Icc 0 1) := by
  apply monotoneOn_of_deriv_nonneg (convex_Icc 0 1)
  · exact (continuous_iff_continuousAt.2 fun t => (hk t).continuousAt).continuousOn
  · intro t _; exact (hk t).differentiableAt.differentiableWithinAt
  · intro t ht
    rw [interior_Icc] at ht
    rw [(hk t).deriv]; exact hpos t ht

lemma seg_lower {g g' g'' : ℝ → ℝ} (hg : ∀ t, HasDerivAt g (g' t) t)
    (hg' : ∀ t, HasDerivAt g' (g'' t) t) {c : ℝ} (hc : ∀ t ∈ Icc (0 : ℝ) 1, 2 * c ≤ g'' t) :
    g 0 + g' 0 + c ≤ g 1 := by
  have hd1 : ∀ t, HasDerivAt (fun t => g' t - g' 0 - 2 * c * t) (g'' t - 2 * c) t := fun t => by
    have := ((hg' t).sub_const (g' 0)).fun_sub ((hasDerivAt_id' t).const_mul (2 * c))
    convert this using 1; ring
  have hk1 := mono_of_hasDerivAt hd1 (fun t ht => by linarith [hc t (Ioo_subset_Icc_self ht)])
  have hd2 : ∀ t, HasDerivAt (fun t => g t - g 0 - g' 0 * t - c * t ^ 2)
      (g' t - g' 0 - 2 * c * t) t := fun t => by
    have := (((hg t).sub_const (g 0)).fun_sub ((hasDerivAt_id' t).const_mul (g' 0))).fun_sub
      ((hasDerivAt_pow 2 t).const_mul c)
    convert this using 1; simp; ring
  have hk := mono_of_hasDerivAt hd2 (fun t ht => by
    have := hk1 (left_mem_Icc.2 zero_le_one) (Ioo_subset_Icc_self ht) ht.1.le
    simp at this; linarith)
  have := hk (left_mem_Icc.2 zero_le_one) (right_mem_Icc.2 zero_le_one) zero_le_one
  simp at this; linarith

lemma seg_upper {g g' g'' : ℝ → ℝ} (hg : ∀ t, HasDerivAt g (g' t) t)
    (hg' : ∀ t, HasDerivAt g' (g'' t) t) {c : ℝ} (hc : ∀ t ∈ Icc (0 : ℝ) 1, g'' t ≤ 2 * c) :
    g 1 ≤ g 0 + g' 0 + c := by
  have := seg_lower (g := fun t => -g t) (g' := fun t => -g' t) (g'' := fun t => -g'' t)
    (fun t => (hg t).neg) (fun t => (hg' t).neg) (c := -c) (fun t ht => by linarith [hc t ht])
  linarith

/-- `D²φ(z)(h, h) = 2 q_{D²φ(z)}(h)`. -/
lemma bilin_eq_two_qf (D2 : P2 →L[ℝ] P2 →L[ℝ] ℝ) (h : P2) :
    D2 h h = 2 * qf (bilinearMapHessian D2) h := by
  have eh : h = h 0 • coordinateVector (0 : Fin 2) + h 1 • coordinateVector (1 : Fin 2) := by
    ext i; fin_cases i <;> simp [coordinateVector]
  rw [qf_apply]
  simp only [bilinearMapHessian_apply]
  conv_lhs => rw [eh]
  simp [map_add, map_smul]
  ring

lemma contDiff_two_aux {φ : P2 → ℝ} (hφ : ContDiff ℝ 2 φ) :
    (∀ z, HasFDerivAt φ (fderiv ℝ φ z) z) ∧
      ∀ z, HasFDerivAt (fderiv ℝ φ) (fderiv ℝ (fderiv ℝ φ) z) z := by
  refine ⟨fun z => (hφ.differentiable (by norm_num) z).hasFDerivAt, fun z => ?_⟩
  exact ((hφ.fderiv_right (m := 1) (by norm_num)).differentiable (by norm_num) z).hasFDerivAt

theorem taylor_lower {φ : P2 → ℝ} (hφ : ContDiff ℝ 2 φ) {a h : P2} {B : Mat2}
    (hB : ∀ t ∈ Icc (0 : ℝ) 1, qf B h ≤ qf (hess φ (a + t • h)) h) :
    φ a + fderiv ℝ φ a h + qf B h ≤ φ (a + h) := by
  obtain ⟨h1, h2⟩ := contDiff_two_aux hφ
  have hg : ∀ t : ℝ, HasDerivAt (fun s => φ (a + s • h)) (fderiv ℝ φ (a + t • h) h) t :=
    fun t => HasFDerivAt.hasDerivAt_line (h1 _)
  have hg' : ∀ t : ℝ, HasDerivAt (fun s => fderiv ℝ φ (a + s • h) h)
      (fderiv ℝ (fderiv ℝ φ) (a + t • h) h h) t := by
    intro t
    have hline : HasDerivAt (fun s : ℝ => a + s • h) h t := by
      simpa using ((hasDerivAt_id' t).smul_const h).const_add a
    have := (h2 (a + t • h)).comp_hasDerivAt t hline
    exact (ContinuousLinearMap.apply ℝ ℝ h).hasFDerivAt.comp_hasDerivAt t this
  have := seg_lower hg hg' (c := qf B h) (fun t ht => by
    rw [bilin_eq_two_qf]; have := hB t ht; simp only [hess] at this; linarith)
  simpa using this

theorem taylor_upper {φ : P2 → ℝ} (hφ : ContDiff ℝ 2 φ) {a h : P2} {B : Mat2}
    (hB : ∀ t ∈ Icc (0 : ℝ) 1, qf (hess φ (a + t • h)) h ≤ qf B h) :
    φ (a + h) ≤ φ a + fderiv ℝ φ a h + qf B h := by
  obtain ⟨h1, h2⟩ := contDiff_two_aux hφ
  have hg : ∀ t : ℝ, HasDerivAt (fun s => φ (a + s • h)) (fderiv ℝ φ (a + t • h) h) t :=
    fun t => HasFDerivAt.hasDerivAt_line (h1 _)
  have hg' : ∀ t : ℝ, HasDerivAt (fun s => fderiv ℝ φ (a + s • h) h)
      (fderiv ℝ (fderiv ℝ φ) (a + t • h) h h) t := by
    intro t
    have hline : HasDerivAt (fun s : ℝ => a + s • h) h t := by
      simpa using ((hasDerivAt_id' t).smul_const h).const_add a
    have := (h2 (a + t • h)).comp_hasDerivAt t hline
    exact (ContinuousLinearMap.apply ℝ ℝ h).hasFDerivAt.comp_hasDerivAt t this
  have := seg_upper hg hg' (c := qf B h) (fun t ht => by
    rw [bilin_eq_two_qf]; have := hB t ht; simp only [hess] at this; linarith)
  simpa using this

/-- `Dφ(a)h = ∇φ(a)·h` in coordinates. -/
lemma fderiv_apply_coord (D : P2 →L[ℝ] ℝ) (h : P2) :
    D h = D (coordinateVector 0) * h 0 + D (coordinateVector 1) * h 1 := by
  have eh : h = h 0 • coordinateVector (0 : Fin 2) + h 1 • coordinateVector (1 : Fin 2) := by
    ext i; fin_cases i <;> simp [coordinateVector]
  conv_lhs => rw [eh]
  simp only [map_add, map_smul, smul_eq_mul]; ring

/-! ### The quartic `Q(z) = s(z - x₀)²` -/

/-- Squared Euclidean norm. -/
def esq (z : P2) : ℝ := z 0 ^ 2 + z 1 ^ 2

lemma esq_nonneg (z : P2) : 0 ≤ esq z := by unfold esq; positivity

lemma qf_one_eq_esq (z : P2) : qf 1 z = esq z / 2 := by rw [qf_one]; rfl

lemma norm_sq_le_esq (z : P2) : ‖z‖ ^ 2 ≤ esq z := by
  have h0 : |z 0| ≤ ‖z‖ := by simpa using norm_le_pi_norm z 0
  rcases (pi_norm_le_iff_of_nonneg (norm_nonneg z)).1 le_rfl |> fun _ => le_total |z 0| |z 1| with h | h
  · have : ‖z‖ = |z 1| := by
      apply le_antisymm
      · refine (pi_norm_le_iff_of_nonneg (abs_nonneg _)).2 fun i => ?_
        fin_cases i <;> simp [h]
      · simpa using norm_le_pi_norm z 1
    rw [this, sq_abs]; unfold esq; nlinarith [sq_nonneg (z 0)]
  · have : ‖z‖ = |z 0| := by
      apply le_antisymm
      · refine (pi_norm_le_iff_of_nonneg (abs_nonneg _)).2 fun i => ?_
        fin_cases i <;> simp [h]
      · exact h0
    rw [this, sq_abs]; unfold esq; nlinarith [sq_nonneg (z 1)]

lemma esq_le_two_norm_sq (z : P2) : esq z ≤ 2 * ‖z‖ ^ 2 := by
  have h0 : |z 0| ≤ ‖z‖ := by simpa using norm_le_pi_norm z 0
  have h1 : |z 1| ≤ ‖z‖ := by simpa using norm_le_pi_norm z 1
  unfold esq
  rw [← sq_abs (z 0), ← sq_abs (z 1)]
  nlinarith [abs_nonneg (z 0), abs_nonneg (z 1)]

/-- `Q(a + h) - Q(a) = L·h + R` with `L = 4 s(a - x₀)(a - x₀)` and
`|R| ≤ 11 d² s(h)` when `s(a - x₀), s(h) ≤ d²`. Here `x₀` is absorbed: `e = a - x₀`. -/
lemma quartic_expand (e h : P2) :
    esq (e + h) ^ 2 - esq e ^ 2 =
      4 * esq e * (e 0 * h 0 + e 1 * h 1) +
        (2 * esq e * esq h + (2 * (e 0 * h 0 + e 1 * h 1) + esq h) ^ 2) := by
  simp only [esq, Pi.add_apply]; ring

lemma quartic_rem_bound {e h : P2} {d : ℝ} (hd : 0 ≤ d) (he : esq e ≤ d ^ 2) (hh : esq h ≤ d ^ 2) :
    0 ≤ 2 * esq e * esq h + (2 * (e 0 * h 0 + e 1 * h 1) + esq h) ^ 2 ∧
      2 * esq e * esq h + (2 * (e 0 * h 0 + e 1 * h 1) + esq h) ^ 2 ≤ 11 * d ^ 2 * esq h := by
  have hs := esq_nonneg e; have hsh := esq_nonneg h
  refine ⟨by positivity, ?_⟩
  -- Cauchy-Schwarz: `(e·h)² ≤ s(e) s(h)`
  have cs : (e 0 * h 0 + e 1 * h 1) ^ 2 ≤ esq e * esq h := by
    unfold esq; nlinarith [sq_nonneg (e 0 * h 1 - e 1 * h 0)]
  have h1 : (2 * (e 0 * h 0 + e 1 * h 1) + esq h) ^ 2 ≤
      2 * (4 * (e 0 * h 0 + e 1 * h 1) ^ 2) + 2 * esq h ^ 2 := by
    nlinarith [sq_nonneg (2 * (e 0 * h 0 + e 1 * h 1) - esq h)]
  have h2 : esq h ^ 2 ≤ d ^ 2 * esq h := by nlinarith
  have h3 : esq e * esq h ≤ d ^ 2 * esq h := by nlinarith
  nlinarith

end L35
