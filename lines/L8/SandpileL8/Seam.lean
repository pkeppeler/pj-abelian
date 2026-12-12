import SandpileL8.Algebra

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
