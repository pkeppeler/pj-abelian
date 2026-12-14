import L36StepD.L8.Algebra

/-!
# L8 Phase C: the seam-law system, conditional statements

Everything here is conditional on the seam laws, which enter as explicit hypotheses
(they are conjectural: L7 derives them from S0-S5, which are not proved).

Formalized so far
* Interval families (L7 Lemma 4): the X and Y families solve the separated laws; the shared
  parameter is equivalent to the cross law; the Y profile is the mirrored X profile.
* Node map `F` (L3c sec. 8.1 steps 5-7): `F` is a contraction on `[1, ∞)^2` (constant 3/4,
  elementary; L3c used the sharper arb bound 0.1998, which is not needed for uniqueness), hence
  **every solution of the tree equation `t_i = F(t_{L i}, t_{R i})` with `t_i ≥ 1` has `t_i = tau`**.
  Steps 1-3 of L3c (that the interval law and the mediant moment recursion give exactly this node
  equation) are NOT yet formalized: the tree equation is the hypothesis.
* Wall recursion (L3c sec. 9): every admissible level-ratio sequence `ell_n ∈ [0,1]` with
  `ell_n = psi(ell_{n+1})` is constant `= lambda`.
* Centre closure (L7 Lemma 7 / L3c sec. 5): from the corner relations `I_X = tau X(0)`,
  `tau I_Y = Y(0)` and the centre conditions `S_xi(0) = 1/2`, `I_eta(0) = 1/2`, the values of
  `beta` and `h` follow, and the c = 0 wall law gives `h^2 + beta^2 = 1/2`.
-/

namespace SandpileL8

/-! ## A contraction helper -/

lemma eq_zero_of_abs_le_pow {d k : ℝ} (hk0 : 0 < k) (hk : k < 1) (h : ∀ n : ℕ, |d| ≤ k ^ n) :
    d = 0 := by
  by_contra hd
  have hpos : 0 < |d| := abs_pos.2 hd
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hpos hk
  have := h n
  linarith

/-! ## Interval families (L7 Lemma 4) -/

/-- Normalised mean of the X profile on an interval with denominator ratio `r`. -/
noncomputable def thX (r t : ℝ) : ℝ := t / (t + r)
/-- Normalised variance of the X profile. -/
noncomputable def vX (r t : ℝ) : ℝ := r * (t ^ 2 - 1) / (2 * (t + r) ^ 2)
noncomputable def thY (r t : ℝ) : ℝ := 1 / (1 + r * t)
noncomputable def vY (r t : ℝ) : ℝ := r * (t ^ 2 - 1) / (2 * (1 + r * t) ^ 2)

theorem X_family_law {r t : ℝ} (hr : 0 < r) (ht : 0 < t) :
    r * thX r t ^ 2 - (1 - thX r t) ^ 2 / r = 2 * vX r t := by
  have h1 : t + r ≠ 0 := by positivity
  have h2 : r ≠ 0 := hr.ne'
  unfold thX vX
  field_simp
  ring

theorem Y_family_law {r t : ℝ} (hr : 0 < r) (ht : 0 < t) :
    r * thY r t ^ 2 - (1 - thY r t) ^ 2 / r = -(2 * vY r t) := by
  have h1 : 1 + r * t ≠ 0 := by positivity
  have h2 : r ≠ 0 := hr.ne'
  unfold thY vY
  field_simp
  ring

/-- A shared parameter `t` for X and Y is the cross law `r^2 th_X th_Y = (1 - th_X)(1 - th_Y)`. -/
theorem cross_law {r t : ℝ} (hr : 0 < r) (ht : 0 < t) :
    r ^ 2 * thX r t * thY r t = (1 - thX r t) * (1 - thY r t) := by
  have h1 : t + r ≠ 0 := by positivity
  have h2 : 1 + r * t ≠ 0 := by positivity
  unfold thX thY
  field_simp
  ring

/-- The Y profile is the mirrored X profile: `th_Y(r) = 1 - th_X(1/r)`. -/
theorem thY_mirror {r t : ℝ} (hr : 0 < r) (ht : 0 < t) : thY r t = 1 - thX (1 / r) t := by
  have h1 : 1 + r * t ≠ 0 := by positivity
  have h2 : t + 1 / r ≠ 0 := by positivity
  have h3 : r ≠ 0 := hr.ne'
  unfold thY thX
  field_simp
  ring

/-! ## The node map is a contraction on `[1, ∞)^2` -/

theorem F_symm (a b : ℝ) : F a b = F b a := by
  unfold F
  congr 1 <;> ring

lemma F_sub_left {a b c : ℝ} (h1 : 2 * a * b + 2 * a + 2 * b + 1 ≠ 0)
    (h2 : 2 * c * b + 2 * c + 2 * b + 1 ≠ 0) :
    F a b - F c b = (a - c) * ((2 * b - 1) * (3 * b + 2)) /
      ((2 * a * b + 2 * a + 2 * b + 1) * (2 * c * b + 2 * c + 2 * b + 1)) := by
  unfold F
  rw [div_sub_div _ _ h1 h2]
  congr 1
  ring

lemma F_lip_left {a b c : ℝ} (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) :
    |F a b - F c b| ≤ 3 / 8 * |a - c| := by
  have hD1 : 4 * b + 3 ≤ 2 * a * b + 2 * a + 2 * b + 1 := by
    nlinarith [mul_nonneg (sub_nonneg.2 ha) (by linarith : (0:ℝ) ≤ b + 1)]
  have hD2 : 4 * b + 3 ≤ 2 * c * b + 2 * c + 2 * b + 1 := by
    nlinarith [mul_nonneg (sub_nonneg.2 hc) (by linarith : (0:ℝ) ≤ b + 1)]
  have hP1 : 0 < 2 * a * b + 2 * a + 2 * b + 1 := by linarith
  have hP2 : 0 < 2 * c * b + 2 * c + 2 * b + 1 := by linarith
  have hDD : (4 * b + 3) * (4 * b + 3) ≤
      (2 * a * b + 2 * a + 2 * b + 1) * (2 * c * b + 2 * c + 2 * b + 1) :=
    mul_le_mul hD1 hD2 (by linarith) hP1.le
  have hK : 0 ≤ (2 * b - 1) * (3 * b + 2) := mul_nonneg (by linarith) (by linarith)
  have hK' : (2 * b - 1) * (3 * b + 2) ≤
      3 / 8 * ((2 * a * b + 2 * a + 2 * b + 1) * (2 * c * b + 2 * c + 2 * b + 1)) := by
    nlinarith [hDD]
  have hPP := mul_pos hP1 hP2
  rw [F_sub_left hP1.ne' hP2.ne', abs_div, abs_mul, abs_of_nonneg hK, abs_of_pos hPP,
    div_le_iff₀ hPP]
  calc |a - c| * ((2 * b - 1) * (3 * b + 2))
      ≤ |a - c| * (3 / 8 * ((2 * a * b + 2 * a + 2 * b + 1) * (2 * c * b + 2 * c + 2 * b + 1))) :=
        mul_le_mul_of_nonneg_left hK' (abs_nonneg _)
    _ = 3 / 8 * |a - c| *
        ((2 * a * b + 2 * a + 2 * b + 1) * (2 * c * b + 2 * c + 2 * b + 1)) := by ring

/-- `|F(a,b) - F(c,d)| ≤ 3/8 |a - c| + 3/8 |b - d|` on `[1, ∞)^4`. -/
theorem F_lip {a b c d : ℝ} (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hd : 1 ≤ d) :
    |F a b - F c d| ≤ 3 / 8 * |a - c| + 3 / 8 * |b - d| := by
  have e1 := F_lip_left ha hb hc
  have e2 : |F c b - F c d| ≤ 3 / 8 * |b - d| := by
    rw [F_symm c b, F_symm c d]
    exact F_lip_left hb hc hd
  have := abs_sub_le (F a b) (F c b) (F c d)
  linarith

theorem F_lt {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) : F a b < 5 / 2 := by
  have hD : 0 < 2 * a * b + 2 * a + 2 * b + 1 := by positivity
  unfold F
  rw [div_lt_iff₀ hD]
  nlinarith

/-- **Tree uniqueness (L3c sec. 8.1, steps 5-7).** On any tree (index type `ι` with children
`L i`, `R i`), every solution of the node equation `t_i = F(t_{L i}, t_{R i})` with all
`t_i ≥ 1` is constant, equal to tau. Hypothesis: the node equation itself (L3c steps 1-3,
derived there from the seam laws (H1) and regularity (H2); not yet formalized here). -/
theorem tree_unique {ι : Type*} (L R : ι → ι) (t : ι → ℝ) (h1 : ∀ i, 1 ≤ t i)
    (hF : ∀ i, t i = F (t (L i)) (t (R i))) : ∀ i, t i = tau := by
  have htau := tau_mem
  have hb : ∀ i, |t i - tau| ≤ 1 := by
    intro i
    have hlt : t i < 5 / 2 := by
      rw [hF i]
      exact F_lt (by linarith [h1 (L i)]) (by linarith [h1 (R i)])
    rw [abs_le]
    constructor <;> linarith [h1 i]
  have hn : ∀ n : ℕ, ∀ i, |t i - tau| ≤ (3 / 4 : ℝ) ^ n := by
    intro n
    induction n with
    | zero => intro i; simpa using hb i
    | succ n ih =>
      intro i
      have e : t i - tau = F (t (L i)) (t (R i)) - F tau tau := by rw [← hF i, F_tau]
      rw [e]
      have hl := F_lip (h1 (L i)) (h1 (R i)) one_lt_tau.le one_lt_tau.le
      have hL := ih (L i)
      have hR := ih (R i)
      have : (3 / 4 : ℝ) ^ (n + 1) = 3 / 8 * (3 / 4) ^ n + 3 / 8 * (3 / 4) ^ n := by ring
      rw [this]
      linarith
  intro i
  have := eq_zero_of_abs_le_pow (by norm_num) (by norm_num) (fun n => hn n i)
  linarith

/-! ## L3c sec. 8.1 step 1: every interval obeying the law has a parameter `t ≥ 1` -/

/-- **Law manifold (L3c step 1).** If an interval's normalised mean `A1 ∈ (0,1)` and variance
`V ≥ 0` satisfy the (symmetric / separated X) interval law `r A1^2 - (1 - A1)^2/r = 2 V`, then
`t := r A1/(1 - A1)` satisfies `t ≥ 1`, `A1 = t/(t + r)` and `V = r (t^2 - 1)/(2 (t + r)^2)`.
So `t < 1` cannot occur: it would force `V < 0`. -/
theorem law_param {r A1 V : ℝ} (hr : 0 < r) (h0 : 0 < A1) (h1 : A1 < 1)
    (hlaw : r * A1 ^ 2 - (1 - A1) ^ 2 / r = 2 * V) (hV : 0 ≤ V) :
    1 ≤ r * A1 / (1 - A1) ∧ A1 = (r * A1 / (1 - A1)) / (r * A1 / (1 - A1) + r) ∧
      V = r * ((r * A1 / (1 - A1)) ^ 2 - 1) / (2 * (r * A1 / (1 - A1) + r) ^ 2) := by
  have hb : (0:ℝ) < 1 - A1 := by linarith
  have hb0 : (1 - A1) ≠ 0 := hb.ne'
  have hr0 : r ≠ 0 := hr.ne'
  have htr : r * A1 / (1 - A1) + r = r / (1 - A1) := by
    field_simp; ring
  have hA : A1 = (r * A1 / (1 - A1)) / (r * A1 / (1 - A1) + r) := by
    rw [htr]; field_simp
  have hVe : V = r * ((r * A1 / (1 - A1)) ^ 2 - 1) / (2 * (r * A1 / (1 - A1) + r) ^ 2) := by
    have hV2 : V = (r * A1 ^ 2 - (1 - A1) ^ 2 / r) / 2 := by linarith
    rw [hV2, htr]
    field_simp
  refine ⟨?_, hA, hVe⟩
  -- r (t^2 - 1) = 2 V (t + r)^2 ≥ 0 and t > 0
  set t := r * A1 / (1 - A1) with ht
  have htpos : 0 < t := div_pos (mul_pos hr h0) hb
  have hden : 0 < 2 * (t + r) ^ 2 := by positivity
  have hmul : V * (2 * (t + r) ^ 2) = r * (t ^ 2 - 1) := by
    rw [hVe, div_mul_cancel₀ _ hden.ne']
  have hnn : 0 ≤ r * (t ^ 2 - 1) := by rw [← hmul]; positivity
  have hsq : 0 ≤ t ^ 2 - 1 := by
    by_contra hc; push_neg at hc
    have := mul_neg_of_pos_of_neg hr hc
    linarith
  nlinarith

/-! ## L3c sec. 8.1 steps 2-3: the node equation from the interval law

An interval with denominator ratio `r` splits at its mediant into a left child (ratio `1 + r`,
length fraction `r/(1+r)`) and a right child (ratio `r/(1+r)`, fraction `1/(1+r)`). Each child
carries the law-manifold moments with its own parameter (`tL`, `tR`). `σ` is the normalised seam
value at the mediant. -/

/-- Left child mean, `thX (1 + r) tL`. -/
noncomputable def a1L (r tL : ℝ) : ℝ := tL / (tL + 1 + r)
/-- Left child second moment, `vX (1 + r) tL + a1L^2`. -/
noncomputable def m2L (r tL : ℝ) : ℝ := (1 + r) * (tL ^ 2 - 1) / (2 * (tL + 1 + r) ^ 2) + a1L r tL ^ 2
/-- Right child mean, `thX (r/(1+r)) tR`. -/
noncomputable def a1R (r tR : ℝ) : ℝ := tR * (1 + r) / (tR * (1 + r) + r)
/-- Right child second moment, `vX (r/(1+r)) tR + a1R^2`. -/
noncomputable def m2R (r tR : ℝ) : ℝ :=
  r * (1 + r) * (tR ^ 2 - 1) / (2 * (tR * (1 + r) + r) ^ 2) + a1R r tR ^ 2

/-- Parent mean from the mediant split. -/
noncomputable def nodeP1 (r tL tR σ : ℝ) : ℝ :=
  r / (1 + r) * σ * a1L r tL + 1 / (1 + r) * (σ + (1 - σ) * a1R r tR)
/-- Parent second moment from the mediant split. -/
noncomputable def nodeP2 (r tL tR σ : ℝ) : ℝ :=
  r / (1 + r) * σ ^ 2 * m2L r tL +
    1 / (1 + r) * (σ ^ 2 + 2 * σ * (1 - σ) * a1R r tR + (1 - σ) ^ 2 * m2R r tR)

theorem a1L_eq {r tL : ℝ} : a1L r tL = thX (1 + r) tL := by
  unfold a1L thX; ring_nf

theorem a1R_eq {r tR : ℝ} (hr : 0 < r) (ht : 0 ≤ tR) : a1R r tR = thX (r / (1 + r)) tR := by
  have h1 : (1 + r) ≠ 0 := by linarith
  have h2 : tR * (1 + r) + r ≠ 0 := by nlinarith
  have h3 : tR + r / (1 + r) ≠ 0 := by
    have : 0 < tR + r / (1 + r) := by have := div_pos hr (by linarith : (0:ℝ) < 1 + r); linarith
    exact this.ne'
  unfold a1R thX
  field_simp

/-- Factor not vanishing on `[0,1]`. -/
noncomputable def nodeF1 (r tL tR σ : ℝ) : ℝ := r * σ + r * tR - σ * tL * tR + tL * tR + tR
/-- `E` and `N`: the admissible root is `σ = N/E`. -/
noncomputable def nodeE (r tL tR : ℝ) : ℝ :=
  2 * r * tL * tR + 2 * r * tL + 2 * r * tR + r + 5 * tL * tR + 2 * tL + 2 * tR + 2
noncomputable def nodeN (r tL tR : ℝ) : ℝ := (3 * tR + 2) * (r + tL + 1)

/-- Numerator of the parent mean over `(1+r)(tL+1+r)(tR(1+r)+r)`. -/
noncomputable def nodeA (r tL tR σ : ℝ) : ℝ :=
  r * σ * tL * (tR * (1 + r) + r) + (σ * (tR * (1 + r) + r) + (1 - σ) * tR * (1 + r)) * (tL + 1 + r)

/-- Numerator of the parent second moment over `2(1+r)(tL+1+r)^2(tR(1+r)+r)^2`. -/
noncomputable def nodeB (r tL tR σ : ℝ) : ℝ :=
  r * σ ^ 2 * ((1 + r) * (tL ^ 2 - 1) + 2 * tL ^ 2) * (tR * (1 + r) + r) ^ 2 +
    (tL + 1 + r) ^ 2 * (2 * σ ^ 2 * (tR * (1 + r) + r) ^ 2 +
      4 * σ * (1 - σ) * tR * (1 + r) * (tR * (1 + r) + r) +
      (1 - σ) ^ 2 * (r * (1 + r) * (tR ^ 2 - 1) + 2 * tR ^ 2 * (1 + r) ^ 2))

lemma nodeP1_frac {r tL tR σ : ℝ} (hr : 0 < r) (ha : 0 ≤ tL) (hb : 0 ≤ tR) :
    nodeP1 r tL tR σ = nodeA r tL tR σ / ((1 + r) * (tL + 1 + r) * (tR * (1 + r) + r)) := by
  have h1 : (1 + r) ≠ 0 := by linarith
  have h2 : tL + 1 + r ≠ 0 := by linarith
  have h3 : tR * (1 + r) + r ≠ 0 := by nlinarith
  unfold nodeP1 a1L a1R nodeA
  field_simp

lemma nodeP2_frac {r tL tR σ : ℝ} (hr : 0 < r) (ha : 0 ≤ tL) (hb : 0 ≤ tR) :
    nodeP2 r tL tR σ =
      nodeB r tL tR σ / (2 * (1 + r) * (tL + 1 + r) ^ 2 * (tR * (1 + r) + r) ^ 2) := by
  have h1 : (1 + r) ≠ 0 := by linarith
  have h2 : tL + 1 + r ≠ 0 := by linarith
  have h3 : tR * (1 + r) + r ≠ 0 := by nlinarith
  unfold nodeP2 m2L m2R a1L a1R nodeB
  field_simp
  ring

/-- The law in terms of numerators, with `k = 1 + r` and the child denominators `u`, `v` as atoms. -/
lemma law_abstract {r k u v A B : ℝ} (hr : r ≠ 0) (hk : k ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0) :
    r * (A / (k * u * v)) ^ 2 - (1 - A / (k * u * v)) ^ 2 / r
        - 2 * (B / (2 * k * u ^ 2 * v ^ 2) - (A / (k * u * v)) ^ 2)
      = (r ^ 2 * A ^ 2 - (k * u * v - A) ^ 2 - r * k * B + 2 * r * A ^ 2) / (r * (k * u * v) ^ 2) := by
  field_simp
  ring

/-- **The parent law factors** (L3c step 2), exactly:
`law = r * f1 * (E σ - N) / ((tL + 1 + r)^2 (tR (1 + r) + r)^2)`. -/
theorem node_law_factor {r tL tR σ : ℝ} (hr : 0 < r) (ha : 0 ≤ tL) (hb : 0 ≤ tR) :
    r * nodeP1 r tL tR σ ^ 2 - (1 - nodeP1 r tL tR σ) ^ 2 / r
        - 2 * (nodeP2 r tL tR σ - nodeP1 r tL tR σ ^ 2)
      = r * nodeF1 r tL tR σ * (nodeE r tL tR * σ - nodeN r tL tR) /
          ((tL + 1 + r) ^ 2 * (tR * (1 + r) + r) ^ 2) := by
  have h0 : r ≠ 0 := hr.ne'
  have h1 : (1 + r) ≠ 0 := by linarith
  have h2 : tL + 1 + r ≠ 0 := by linarith
  have h3 : tR * (1 + r) + r ≠ 0 := by nlinarith
  rw [nodeP1_frac hr ha hb, nodeP2_frac hr ha hb, law_abstract h0 h1 h2 h3,
    div_eq_div_iff (by positivity) (by positivity)]
  unfold nodeA nodeB nodeF1 nodeE nodeN
  ring

lemma nodeE_pos {r tL tR : ℝ} (hr : 0 < r) (ha : 0 ≤ tL) (hb : 0 ≤ tR) : 0 < nodeE r tL tR := by
  unfold nodeE; positivity

lemma nodeP1_at {r tL tR : ℝ} (hr : 0 < r) (ha : 0 ≤ tL) (hb : 0 ≤ tR) :
    nodeP1 r tL tR (nodeN r tL tR / nodeE r tL tR) =
      (5 * tL * tR + 2 * tL + 2 * tR + 2) / nodeE r tL tR := by
  have hE := (nodeE_pos hr ha hb).ne'
  have h1 : (1 + r) ≠ 0 := by linarith
  have h2 : tL + 1 + r ≠ 0 := by linarith
  have h3 : tR * (1 + r) + r ≠ 0 := by nlinarith
  unfold nodeE at hE ⊢
  unfold nodeP1 a1L a1R nodeN
  field_simp
  ring

/-- **Node equation (L3c sec. 8.1 steps 2-3).** If the children are on the law manifold with
parameters `tL, tR ≥ 1`, the mediant value `σ ∈ [0,1]`, and the parent satisfies the interval law
`r A1^2 - (1 - A1)^2/r = 2 Var`, then `σ = N/E` (unique) and the parent's parameter
`t = r A1/(1 - A1)` equals `F(tL, tR)`, independently of `r`. -/
theorem node_equation {r tL tR σ : ℝ} (hr : 0 < r) (ha : 1 ≤ tL) (hb : 1 ≤ tR)
    (hσ0 : 0 ≤ σ) (hσ1 : σ ≤ 1)
    (hlaw : r * nodeP1 r tL tR σ ^ 2 - (1 - nodeP1 r tL tR σ) ^ 2 / r
        = 2 * (nodeP2 r tL tR σ - nodeP1 r tL tR σ ^ 2)) :
    σ = nodeN r tL tR / nodeE r tL tR ∧
      r * nodeP1 r tL tR σ / (1 - nodeP1 r tL tR σ) = F tL tR := by
  have ha0 : 0 ≤ tL := by linarith
  have hb0 : 0 ≤ tR := by linarith
  have hE := nodeE_pos hr ha0 hb0
  have hz := sub_eq_zero.mpr hlaw
  rw [node_law_factor hr ha0 hb0] at hz
  have hD : (tL + 1 + r) ^ 2 * (tR * (1 + r) + r) ^ 2 ≠ 0 := by
    have : 0 < tR * (1 + r) + r := by nlinarith
    positivity
  have hf1 : 0 < nodeF1 r tL tR σ := by
    have e : nodeF1 r tL tR σ = (1 - σ) * (tR * (r + tL + 1)) + σ * (r + r * tR + tR) := by
      unfold nodeF1; ring
    rw [e]
    have hX : 0 < tR * (r + tL + 1) := mul_pos (by linarith) (by linarith)
    have hY : 0 < r + r * tR + tR := by nlinarith
    rcases le_total σ (1 / 2) with h | h
    · nlinarith [mul_nonneg hσ0 hY.le]
    · nlinarith [mul_nonneg (sub_nonneg.2 hσ1) hX.le]
  have hf2 : nodeE r tL tR * σ - nodeN r tL tR = 0 := by
    rcases div_eq_zero_iff.1 hz with h | h
    · rcases mul_eq_zero.1 h with h' | h'
      · rcases mul_eq_zero.1 h' with h'' | h''
        · exact absurd h'' hr.ne'
        · exact absurd h'' hf1.ne'
      · exact h'
    · exact absurd h hD
  have hσ : σ = nodeN r tL tR / nodeE r tL tR := by
    rw [eq_div_iff hE.ne']
    linear_combination hf2
  refine ⟨hσ, ?_⟩
  rw [hσ, nodeP1_at hr ha0 hb0]
  have hD2 : 0 < 2 * tL * tR + 2 * tL + 2 * tR + 1 := by nlinarith
  have hsub : 1 - (5 * tL * tR + 2 * tL + 2 * tR + 2) / nodeE r tL tR
      = r * (2 * tL * tR + 2 * tL + 2 * tR + 1) / nodeE r tL tR := by
    have hE0 : nodeE r tL tR ≠ 0 := hE.ne'
    field_simp
    unfold nodeE; ring
  rw [hsub]
  unfold F
  have hr0 : r ≠ 0 := hr.ne'
  have hE0 : nodeE r tL tR ≠ 0 := hE.ne'
  have hD20 : 2 * tL * tR + 2 * tL + 2 * tR + 1 ≠ 0 := hD2.ne'
  field_simp

/-! ## The integer-level wall recursion (L3c sec. 9) -/

/-- `psi(l) = (3 tau + 2)/(7 tau + 3 - (2 tau - 1) l)`: `ell_{n-1} = psi(ell_n)`. -/
noncomputable def psi (l : ℝ) : ℝ := (3 * tau + 2) / (7 * tau + 3 - (2 * tau - 1) * l)

lemma psi_den_ge {l : ℝ} (hl : l ≤ 1) : 5 * tau + 4 ≤ 7 * tau + 3 - (2 * tau - 1) * l := by
  have h := one_lt_tau
  nlinarith [mul_le_mul_of_nonneg_left hl (by linarith : (0:ℝ) ≤ 2 * tau - 1)]

lemma psi_sub {a b : ℝ} (ha : a ≤ 1) (hb : b ≤ 1) :
    psi a - psi b = (3 * tau + 2) * (2 * tau - 1) * (a - b) /
      ((7 * tau + 3 - (2 * tau - 1) * a) * (7 * tau + 3 - (2 * tau - 1) * b)) := by
  have h := one_lt_tau
  have h1 := psi_den_ge ha
  have h2 := psi_den_ge hb
  unfold psi
  rw [div_sub_div _ _ (by linarith) (by linarith)]
  congr 1
  ring

theorem psi_lip {a b : ℝ} (ha : a ≤ 1) (hb : b ≤ 1) : |psi a - psi b| ≤ 1 / 2 * |a - b| := by
  have h := one_lt_tau
  have h1 := psi_den_ge ha
  have h2 := psi_den_ge hb
  have hP1 : 0 < 7 * tau + 3 - (2 * tau - 1) * a := by linarith
  have hP2 : 0 < 7 * tau + 3 - (2 * tau - 1) * b := by linarith
  have hPP := mul_pos hP1 hP2
  have hK : 0 ≤ (3 * tau + 2) * (2 * tau - 1) := mul_nonneg (by linarith) (by linarith)
  have hDD : (5 * tau + 4) * (5 * tau + 4) ≤
      (7 * tau + 3 - (2 * tau - 1) * a) * (7 * tau + 3 - (2 * tau - 1) * b) :=
    mul_le_mul h1 h2 (by linarith) hP1.le
  have hK' : (3 * tau + 2) * (2 * tau - 1) ≤
      1 / 2 * ((7 * tau + 3 - (2 * tau - 1) * a) * (7 * tau + 3 - (2 * tau - 1) * b)) := by
    nlinarith [hDD]
  rw [psi_sub ha hb, abs_div, abs_mul, abs_of_nonneg hK, abs_of_pos hPP, div_le_iff₀ hPP]
  calc (3 * tau + 2) * (2 * tau - 1) * |a - b|
      = |a - b| * ((3 * tau + 2) * (2 * tau - 1)) := by ring
    _ ≤ |a - b| * (1 / 2 * ((7 * tau + 3 - (2 * tau - 1) * a) *
          (7 * tau + 3 - (2 * tau - 1) * b))) := mul_le_mul_of_nonneg_left hK' (abs_nonneg _)
    _ = _ := by ring

theorem lam_mem : (0.51 : ℝ) < lam ∧ lam < 0.53 := by
  have h := tau_mem
  have hsq := mul_pos (sub_pos.2 h.1) (sub_pos.2 h.2)
  have hsq2 := sq_nonneg (tau - 1.7148059167)
  unfold lam
  constructor <;> nlinarith

theorem psi_lam : psi lam = lam := by
  have hl := lam_mem
  have hd := psi_den_ge (show lam ≤ 1 by linarith)
  have h := one_lt_tau
  unfold psi
  rw [div_eq_iff (by linarith)]
  linear_combination lam_wall

/-! ### Derivation of the level recursion from the wall laws (L3c sec. 9) -/

/-- Mean of `X / X(-n)` over the unit interval `[-n-1, -n]` when `X(-n-1) = ell X(-n)` and the
normalised profile is the tau profile at `r = 1` (mean `tau/(tau+1)`). -/
noncomputable def a1W (l : ℝ) : ℝ := l + tau / (tau + 1) * (1 - l)
/-- Second moment of the same (variance of the tau profile at `r = 1`: `(tau-1)/(2(tau+1))`). -/
noncomputable def a2W (l : ℝ) : ℝ :=
  l ^ 2 + 2 * l * (tau / (tau + 1)) * (1 - l) +
    ((tau - 1) / (2 * (tau + 1)) + (tau / (tau + 1)) ^ 2) * (1 - l) ^ 2
/-- `G(ell) = ell * g(ell)`, so that `I(-n-1) = X(-n) G(ell_n)`. -/
noncomputable def GW (l : ℝ) : ℝ := ((3 * tau + 2) - (2 * tau + 1) * l) / (2 * (tau + 1))

lemma wall_key (l : ℝ) : 2 * a2W l + 1 - l ^ 2 - a1W l ^ 2 = 2 * a1W l * GW l := by
  have h : tau + 1 ≠ 0 := by linarith [one_lt_tau]
  unfold a2W a1W GW
  field_simp
  ring

lemma GW_mul (l : ℝ) : GW l * (2 * (tau + 1)) = (3 * tau + 2) - (2 * tau + 1) * l := by
  have h : 2 * (tau + 1) ≠ 0 := by linarith [one_lt_tau]
  have h' : tau + 1 ≠ 0 := by linarith [one_lt_tau]
  unfold GW
  field_simp

lemma GA_mul (l : ℝ) : (GW l + a1W l) * (2 * (tau + 1)) = (5 * tau + 2) - (2 * tau - 1) * l := by
  have h : tau + 1 ≠ 0 := by linarith [one_lt_tau]
  unfold GW a1W
  field_simp
  ring

lemma a1W_pos {l : ℝ} (h0 : 0 ≤ l) (h1 : l ≤ 1) : 0 < a1W l := by
  have ht := one_lt_tau
  have hth : 0 < tau / (tau + 1) := div_pos (by linarith) (by linarith)
  have hth1 : tau / (tau + 1) < 1 := by rw [div_lt_one (by linarith)]; linarith
  unfold a1W
  rcases le_total l (1 / 2) with h | h
  · nlinarith [mul_le_mul_of_nonneg_left h hth.le]
  · nlinarith [mul_nonneg hth.le (sub_nonneg.2 h1)]

/-- **Level recursion from the walls (L3c sec. 9).** Level `n` is the integer `c = -n`.
`X n > 0` is the diagonal seam coordinate there, `I n = int X` and `J n = int X^2` up to `-n`.
`ell n = X (n+1) / X n` lies in `[0,1]`. Assume three things:
* each unit interval adds the tau-profile moments: `I n = I (n+1) + X n * a1W (ell n)` and
  `J n = J (n+1) + X n^2 * a2W (ell n)`;
* the symmetric wall law `J n = (I n^2 - X n^2)/2` holds at every integer.
Then `ell n = psi (ell (n+1))` for all `n`. With `wall_unique`, `ell n = lambda`. -/
theorem wall_recursion (X I J ell : ℕ → ℝ) (hX : ∀ n, 0 < X n) (h01 : ∀ n, 0 ≤ ell n ∧ ell n ≤ 1)
    (hstep : ∀ n, X (n + 1) = ell n * X n)
    (hI : ∀ n, I n = I (n + 1) + X n * a1W (ell n))
    (hJ : ∀ n, J n = J (n + 1) + X n ^ 2 * a2W (ell n))
    (hwall : ∀ n, J n = (I n ^ 2 - X n ^ 2) / 2) :
    ∀ n, ell n = psi (ell (n + 1)) := by
  have step : ∀ n, I (n + 1) = X n * GW (ell n) := by
    intro n
    have e : 2 * a1W (ell n) * X n * (I (n + 1) - X n * GW (ell n)) = 0 := by
      linear_combination (-2) * hwall n + 2 * hwall (n + 1) + 2 * hJ n
        - (I n + I (n + 1) + X n * a1W (ell n)) * hI n
        - (X (n + 1) + ell n * X n) * hstep n + X n ^ 2 * wall_key (ell n)
    have hne : 2 * a1W (ell n) * X n ≠ 0 :=
      mul_ne_zero (mul_ne_zero two_ne_zero (a1W_pos (h01 n).1 (h01 n).2).ne') (hX n).ne'
    have := (mul_eq_zero.1 e).resolve_left hne
    linarith
  intro n
  have E : X n * (GW (ell n) - ell n * (GW (ell (n + 1)) + a1W (ell (n + 1)))) = 0 := by
    linear_combination -(step n) + hI (n + 1) + step (n + 1)
      + (GW (ell (n + 1)) + a1W (ell (n + 1))) * hstep n
  have E2 := (mul_eq_zero.1 E).resolve_left (hX n).ne'
  have ht := one_lt_tau
  have hd := psi_den_ge (h01 (n + 1)).2
  unfold psi
  rw [eq_div_iff (by linarith)]
  linear_combination (-2 * (tau + 1)) * E2 - ell n * GA_mul (ell (n + 1)) + GW_mul (ell n)

/-- **Wall recursion uniqueness (L3c sec. 9).** If the level ratios `ell_n = X(-n-1)/X(-n)` lie in
`[0,1]` and satisfy `ell_n = psi(ell_{n+1})` for all `n` (the consecutive-wall relation derived in
L3c from the wall laws and the tau profile; hypothesis here), then `ell_n = lambda` for all `n`. -/
theorem wall_unique (ell : ℕ → ℝ) (h01 : ∀ n, 0 ≤ ell n ∧ ell n ≤ 1)
    (hrec : ∀ n, ell n = psi (ell (n + 1))) : ∀ n, ell n = lam := by
  have hl := lam_mem
  have hm : ∀ m : ℕ, ∀ n, |ell n - lam| ≤ (1 / 2 : ℝ) ^ m := by
    intro m
    induction m with
    | zero =>
      intro n
      simp only [pow_zero]
      rw [abs_le]
      constructor <;> linarith [(h01 n).1, (h01 n).2]
    | succ m ih =>
      intro n
      have e : ell n - lam = psi (ell (n + 1)) - psi lam := by rw [← hrec n, psi_lam]
      rw [e]
      have := psi_lip (h01 (n + 1)).2 (show lam ≤ 1 by linarith)
      have := ih (n + 1)
      have : (1 / 2 : ℝ) ^ (m + 1) = 1 / 2 * (1 / 2) ^ m := by ring
      rw [this]
      linarith
  intro n
  have := eq_zero_of_abs_le_pow (by norm_num) (by norm_num) (fun m => hm m n)
  linarith

/-- **Corner level ratio (L3c secs. 8-9 combined, symmetric corner).** Under the hypotheses of
`wall_recursion`, every level ratio equals lambda, the real root of `7l^3 - 10l^2 + 11l - 4`. -/
theorem levels_eq_lam (X I J ell : ℕ → ℝ) (hX : ∀ n, 0 < X n) (h01 : ∀ n, 0 ≤ ell n ∧ ell n ≤ 1)
    (hstep : ∀ n, X (n + 1) = ell n * X n)
    (hI : ∀ n, I n = I (n + 1) + X n * a1W (ell n))
    (hJ : ∀ n, J n = J (n + 1) + X n ^ 2 * a2W (ell n))
    (hwall : ∀ n, J n = (I n ^ 2 - X n ^ 2) / 2) :
    ∀ n, ell n = lam ∧ 7 * ell n ^ 3 - 10 * ell n ^ 2 + 11 * ell n - 4 = 0 := by
  intro n
  have h := wall_unique ell h01 (wall_recursion X I J ell hX h01 hstep hI hJ hwall) n
  exact ⟨h, by rw [h]; exact lam_cubic⟩

/-- **`I_X = tau X` at every integer (L3c sec. 2/9).** Under the hypotheses of `wall_recursion`,
`I n = tau * X n` for every level `n` (including `c = 0`, `n = 0`). This is the corner input of
`switch_ratio_of_seam`. -/
theorem IX_eq_tau (X I J ell : ℕ → ℝ) (hX : ∀ n, 0 < X n) (h01 : ∀ n, 0 ≤ ell n ∧ ell n ≤ 1)
    (hstep : ∀ n, X (n + 1) = ell n * X n)
    (hI : ∀ n, I n = I (n + 1) + X n * a1W (ell n))
    (hJ : ∀ n, J n = J (n + 1) + X n ^ 2 * a2W (ell n))
    (hwall : ∀ n, J n = (I n ^ 2 - X n ^ 2) / 2) :
    ∀ n, I n = tau * X n := by
  have hl : ∀ n, ell n = lam := fun n => (levels_eq_lam X I J ell hX h01 hstep hI hJ hwall n).1
  -- from the proof of `wall_recursion`: I (n+1) = X n * GW (ell n)
  have step : ∀ n, I (n + 1) = X n * GW (ell n) := by
    intro n
    have e : 2 * a1W (ell n) * X n * (I (n + 1) - X n * GW (ell n)) = 0 := by
      linear_combination (-2) * hwall n + 2 * hwall (n + 1) + 2 * hJ n
        - (I n + I (n + 1) + X n * a1W (ell n)) * hI n
        - (X (n + 1) + ell n * X n) * hstep n + X n ^ 2 * wall_key (ell n)
    have hne : 2 * a1W (ell n) * X n ≠ 0 :=
      mul_ne_zero (mul_ne_zero two_ne_zero (a1W_pos (h01 n).1 (h01 n).2).ne') (hX n).ne'
    have := (mul_eq_zero.1 e).resolve_left hne
    linarith
  have ht := one_lt_tau
  have hG : GW lam * (2 * (tau + 1)) = tau * lam * (2 * (tau + 1)) := by
    rw [GW_mul]; unfold lam
    linear_combination (-6 / 7 * tau - 8 / 7) * tau_root'
  have hG' : GW lam = tau * lam := mul_right_cancel₀ (by linarith) hG
  have hA : (GW lam + a1W lam) * (2 * (tau + 1)) = tau * (2 * (tau + 1)) := by
    rw [GA_mul]; unfold lam
    linear_combination (-6 / 7) * tau_root'
  have hA' : GW lam + a1W lam = tau := mul_right_cancel₀ (by linarith) hA
  intro n
  rw [hI n, step n, hl n]
  linear_combination X n * hA'

/-! ## Closed-form mediant rule and the Y mode -/

/-- **Mediant rule (L3c sec. 2).** At the fixed point `tL = tR = tau` the unique admissible mediant
value `N/E` (`node_equation`) is `sigma(r) = tau^2 (r + tau + 1)/((r + tau)(tau^2 + tau + 1))`. -/
theorem sigma_closed {r : ℝ} (hr : 0 < r) :
    nodeN r tau tau / nodeE r tau tau
      = tau ^ 2 * (r + tau + 1) / ((r + tau) * (tau ^ 2 + tau + 1)) := by
  have ht := one_lt_tau
  have hE := nodeE_pos hr (by linarith) (by linarith : (0:ℝ) ≤ tau)
  have h2 : 0 < (r + tau) * (tau ^ 2 + tau + 1) := by positivity
  rw [div_eq_div_iff hE.ne' h2.ne']
  unfold nodeN nodeE
  linear_combination (-(r + tau + 1) * (r * tau + r + tau)) * tau_root'

/-- Cross wall `I_X I_Y = X Y` with `I_X = tau X` and `X > 0` gives `tau I_Y = Y`. -/
theorem cross_wall_IY {X Y IX IY : ℝ} (hX : 0 < X) (hIX : IX = tau * X) (hcross : IX * IY = X * Y) :
    tau * IY = Y := by
  rw [hIX] at hcross
  have : X * (tau * IY - Y) = 0 := by linear_combination hcross
  have := (mul_eq_zero.1 this).resolve_left hX.ne'
  linarith

/-- **Y mode level ratio (L3c sec. 4), under separation (S5).** At consecutive integers, assume
`tau I_Y = Y` (from `cross_wall_IY`), `Y(n+1) = m Y(n)`, `Y(n) > 0`, and that the unit interval adds the
mirrored profile (mean `1/(1 + tau)`). Then `m = mu = 1/(tau^2 + tau + 1)`. -/
theorem mu_of_cross {Y0 Y1 I0 I1 m : ℝ} (hY : 0 < Y0) (hstep : Y1 = m * Y0)
    (hI : I0 = I1 + Y0 * (m + 1 / (1 + tau) * (1 - m)))
    (hq0 : tau * I0 = Y0) (hq1 : tau * I1 = Y1) : m = mu := by
  have ht := one_lt_tau
  have h1 : (1 + tau) ≠ 0 := by linarith
  have hθ : 1 / (1 + tau) * (1 + tau) = 1 := by field_simp
  generalize 1 / (1 + tau) = θ at hI hθ
  have key : Y0 * (m * (tau ^ 2 + tau + 1) - 1) = 0 := by
    linear_combination (-(1 + tau)) * (-hq0 + tau * hI + hq1 + hstep) - tau * (1 - m) * Y0 * hθ
  have := (mul_eq_zero.1 key).resolve_left hY.ne'
  rw [mu_eq_inv, eq_div_iff (by nlinarith)]
  linarith

/-! ## Centre closure: the conditional switch-ratio theorem -/

/-- **Centre closure (L7 Lemma 7, L3c sec. 5).** Hypotheses, all at `c = 0`, in the X/Y
coordinates `X = S_xi + S_eta`, `Y = S_xi - S_eta` with integrals `I_X`, `I_Y`:
* corner output (L3c, from the seam laws + separation): `I_X = t X0` and `t I_Y = Y0`;
* centre conditions (S4): `S_xi(0) = (X0 + Y0)/2 = 1/2` and `I_eta(0) = (I_X - I_Y)/2 = 1/2`.
Then `beta = S_eta(0)` and `h = I_xi(0)` are the closed forms. -/
theorem centre_closure {t X0 Y0 IX IY : ℝ} (ht : 0 < t) (hIX : IX = t * X0) (hIY : t * IY = Y0)
    (hSxi : (X0 + Y0) / 2 = 1 / 2) (hIeta : (IX - IY) / 2 = 1 / 2) :
    (X0 - Y0) / 2 = (1 + 2 * t - t ^ 2) / (2 * (1 + t ^ 2)) ∧
      (IX + IY) / 2 = (t ^ 2 + 2 * t - 1) / (2 * (1 + t ^ 2)) := by
  have hY : Y0 = 1 - X0 := by linarith
  have hX : X0 * (t ^ 2 + 1) = t + 1 := by
    linear_combination 2 * t * hIeta - t * hIX + hIY + hY
  have hIYc' : t * (IY * (t ^ 2 + 1)) = t * (t - 1) := by
    linear_combination (t ^ 2 + 1) * hIY + (t ^ 2 + 1) * hY - hX
  have hIYc : IY * (t ^ 2 + 1) = t - 1 := mul_left_cancel₀ ht.ne' hIYc'
  have hd : (0:ℝ) < 2 * (1 + t ^ 2) := by positivity
  constructor
  · rw [eq_div_iff hd.ne', hY]
    linear_combination 2 * hX
  · rw [eq_div_iff hd.ne', hIX]
    linear_combination t * hX + hIYc

/-- The c = 0 wall law `int S_xi S_eta = 1/2 (I_xi^2 - S_xi^2) = 1/2 (I_eta^2 - S_eta^2)` with the
centre conditions `S_xi = 1/2`, `I_eta = 1/2` gives `h^2 + beta^2 = 1/2` (`h = I_xi`, `beta = S_eta`). -/
theorem centre_wall {R Ixi Ieta Sxi Seta : ℝ} (hw1 : R = 1 / 2 * (Ixi ^ 2 - Sxi ^ 2))
    (hw2 : R = 1 / 2 * (Ieta ^ 2 - Seta ^ 2)) (hS : Sxi = 1 / 2) (hI : Ieta = 1 / 2) :
    Ixi ^ 2 + Seta ^ 2 = 1 / 2 := by
  subst hS hI
  linear_combination 2 * hw2 - 2 * hw1

/-- **Conditional switch-ratio theorem.** Assume the corner closure at tau (I_X = tau X0,
tau I_Y = Y0 at c = 0: the output of the seam laws + separation via L3c, NOT proved here) and the
centre conditions. Then `S_eta(0) = beta`, `I_xi(0) = h`, `2 I_xi(0) = ratio`, and
`ratio` is the real root of `13x^3 + 23x^2 - 21x - 47`, with `1.3627941 < ratio < 1.3627942`. -/
theorem switch_ratio_of_seam {X0 Y0 IX IY : ℝ} (hIX : IX = tau * X0) (hIY : tau * IY = Y0)
    (hSxi : (X0 + Y0) / 2 = 1 / 2) (hIeta : (IX - IY) / 2 = 1 / 2) :
    (X0 - Y0) / 2 = beta ∧ (IX + IY) / 2 = hcap ∧ 2 * ((IX + IY) / 2) = ratio ∧
      13 * ratio ^ 3 + 23 * ratio ^ 2 - 21 * ratio - 47 = 0 ∧
      (1.3627941 : ℝ) < ratio ∧ ratio < 1.3627942 := by
  obtain ⟨h1, h2⟩ := centre_closure (by linarith [one_lt_tau]) hIX hIY hSxi hIeta
  refine ⟨h1, h2, ?_, ratio_cubic, ratio_mem.1, ratio_mem.2⟩
  rw [h2, ratio_eq_two_h]
  rfl

end SandpileL8

namespace SandpileL8

/-- **Composed conditional theorem (symmetric-corner walls + cross wall + centre).**
Hypotheses, all explicit:
* X mode (L3c secs. 8-9): level data `X, I, J, ell` with `X > 0` and `ell ∈ [0,1]`. Unit intervals
  add the tau-profile moments; the symmetric wall law holds at every integer.
* Y mode at `c = 0`: the cross wall `I_X(0) I_Y(0) = X(0) Y(0)`.
* Centre (S4): `S_xi(0) = (X(0) + Y(0))/2 = 1/2` and `I_eta(0) = (I_X(0) - I_Y(0))/2 = 1/2`.
Conclusion: `S_eta(0) = beta`, `I_xi(0) = h`, `2 I_xi(0) = ratio`, `ratio` is the real root of
`13x^3 + 23x^2 - 21x - 47`, and `1.3627941 < ratio < 1.3627942`.
Not covered here: that the per-coordinate seam laws reduce to these hypotheses. That reduction goes
through the tree results `law_param`, `node_equation`, `tree_unique`, and `r = 1` gives the tau
profile on unit intervals. -/
theorem switch_ratio_of_walls (X I J ell : ℕ → ℝ) (hX : ∀ n, 0 < X n)
    (h01 : ∀ n, 0 ≤ ell n ∧ ell n ≤ 1)
    (hstep : ∀ n, X (n + 1) = ell n * X n)
    (hI : ∀ n, I n = I (n + 1) + X n * a1W (ell n))
    (hJ : ∀ n, J n = J (n + 1) + X n ^ 2 * a2W (ell n))
    (hwall : ∀ n, J n = (I n ^ 2 - X n ^ 2) / 2)
    {Y0 IY : ℝ} (hcross : I 0 * IY = X 0 * Y0)
    (hSxi : (X 0 + Y0) / 2 = 1 / 2) (hIeta : (I 0 - IY) / 2 = 1 / 2) :
    (X 0 - Y0) / 2 = beta ∧ (I 0 + IY) / 2 = hcap ∧ 2 * ((I 0 + IY) / 2) = ratio ∧
      13 * ratio ^ 3 + 23 * ratio ^ 2 - 21 * ratio - 47 = 0 ∧
      (1.3627941 : ℝ) < ratio ∧ ratio < 1.3627942 := by
  have hIX := IX_eq_tau X I J ell hX h01 hstep hI hJ hwall 0
  have hIY := cross_wall_IY (hX 0) hIX hcross
  exact switch_ratio_of_seam hIX hIY hSxi hIeta

end SandpileL8
