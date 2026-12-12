import Mathlib

/-!
# L8 Phase A: the algebra of the seam-system closed form

All statements here are unconditional facts about real numbers. They do not depend on the
seam laws; they say that *if* the seam system yields `tau`, then the derived constants are the
algebraic numbers claimed in `lines/L7/derivation.md` and `lines/L3c/NOTES.md`.

Main results
* `tau_existsUnique` : `2t^3 - t^2 - 3t - 2` has exactly one real root.
* `ratio_cubic`      : `(tau^2 + 2tau - 1)/(tau^2 + 1)` is a root of `13x^3 + 23x^2 - 21x - 47`.
* `beta_cubic`, `lam_cubic`, `mu_cubic` : the minimal-polynomial statements for beta, lambda, mu.
* `h_sq_add_beta_sq` : `h^2 + beta^2 = 1/2`.
* `F_diag_fixed_iff` : the node map satisfies `F(t,t) = t` iff `t` is a root of the cubic (t >= 0).
* `ratio_mem`        : `1.3627941 < ratio < 1.3627942`.
-/

namespace SandpileL8

/-! ## The tau cubic -/

/-- `p(t) = 2t^3 - t^2 - 3t - 2`. -/
def pT (t : ℝ) : ℝ := 2 * t ^ 3 - t ^ 2 - 3 * t - 2

lemma pT_neg_of_le_one {t : ℝ} (ht : t ≤ 1) : pT t < 0 := by
  have hs : 0 ≤ 1 - t := by linarith
  -- with s = 1 - t:  -p = 2 s (s - 3/2)^2 + (s - 7/4)^2 + 15/16
  have key : pT t = -(2 * (1 - t) * (1 - t - 3 / 2) ^ 2 + (1 - t - 7 / 4) ^ 2 + 15 / 16) := by
    unfold pT; ring
  have h1 : 0 ≤ 2 * (1 - t) * (1 - t - 3 / 2) ^ 2 :=
    mul_nonneg (mul_nonneg (by norm_num) hs) (sq_nonneg _)
  have h2 : 0 ≤ (1 - t - 7 / 4) ^ 2 := sq_nonneg _
  rw [key]; linarith

lemma pT_sub (s t : ℝ) :
    pT t - pT s = (t - s) * (2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3) := by
  unfold pT; ring

lemma pT_factor_pos {s t : ℝ} (hs : 1 ≤ s) (ht : 1 ≤ t) :
    0 < 2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3 := by
  nlinarith [mul_nonneg (sub_nonneg.2 hs) (sub_nonneg.2 ht),
    mul_nonneg (by linarith : (0:ℝ) ≤ s) (sub_nonneg.2 hs),
    mul_nonneg (by linarith : (0:ℝ) ≤ t) (sub_nonneg.2 ht)]

/-- `p` is monotone on `[1, ∞)`. -/
lemma pT_mono {s t : ℝ} (hs : 1 ≤ s) (hst : s ≤ t) : pT s ≤ pT t := by
  have h := pT_sub s t
  have hf := pT_factor_pos hs (le_trans hs hst)
  have : 0 ≤ (t - s) * (2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3) :=
    mul_nonneg (by linarith) hf.le
  linarith

/-- `p` is strictly monotone on `[1, ∞)`. -/
lemma pT_strictMono {s t : ℝ} (hs : 1 ≤ s) (hst : s < t) : pT s < pT t := by
  have h := pT_sub s t
  have hf := pT_factor_pos hs (le_trans hs hst.le)
  have : 0 < (t - s) * (2 * (t ^ 2 + t * s + s ^ 2) - (t + s) - 3) :=
    mul_pos (by linarith) hf
  linarith

lemma one_lt_of_pT_eq_zero {t : ℝ} (h : pT t = 0) : 1 < t := by
  by_contra hc
  push_neg at hc
  have := pT_neg_of_le_one hc
  linarith

/-- **Existence and uniqueness** of the real root of `2t^3 - t^2 - 3t - 2`. -/
theorem tau_existsUnique : ∃! t : ℝ, pT t = 0 := by
  have hc : Continuous pT := by unfold pT; fun_prop
  have hivt := intermediate_value_Icc (by norm_num : (1:ℝ) ≤ 2) hc.continuousOn
  have h0 : (0:ℝ) ∈ Set.Icc (pT 1) (pT 2) := by
    refine ⟨?_, ?_⟩ <;> norm_num [pT]
  obtain ⟨t, _, ht⟩ := hivt h0
  refine ⟨t, ht, fun s hs => ?_⟩
  have h1s := one_lt_of_pT_eq_zero hs
  have h1t := one_lt_of_pT_eq_zero ht
  rcases lt_trichotomy s t with h | h | h
  · have := pT_strictMono h1s.le h; linarith
  · exact h
  · have := pT_strictMono h1t.le h; linarith

/-- `tau`: the unique real root of `2t^3 - t^2 - 3t - 2` (tau = 1.7148059167...). -/
noncomputable def tau : ℝ := Classical.choose tau_existsUnique.exists

theorem tau_root : pT tau = 0 := Classical.choose_spec tau_existsUnique.exists

theorem tau_root' : 2 * tau ^ 3 - tau ^ 2 - 3 * tau - 2 = 0 := tau_root

theorem tau_unique {t : ℝ} (h : pT t = 0) : t = tau :=
  tau_existsUnique.unique h tau_root

theorem one_lt_tau : 1 < tau := one_lt_of_pT_eq_zero tau_root

lemma lt_tau_of {lo : ℝ} (h : pT lo < 0) : lo < tau := by
  by_contra hc
  push_neg at hc
  have := pT_mono one_lt_tau.le hc
  rw [tau_root] at this
  linarith

lemma tau_lt_of {hi : ℝ} (h : 0 < pT hi) : tau < hi := by
  have h1 : 1 ≤ hi := by
    by_contra h'
    push_neg at h'
    have := pT_neg_of_le_one h'.le
    linarith
  by_contra hc
  push_neg at hc
  have := pT_mono h1 hc
  rw [tau_root] at this
  linarith

/-- Rational enclosure of tau (width 1e-10). -/
theorem tau_mem : (1.7148059167 : ℝ) < tau ∧ tau < 1.7148059168 :=
  ⟨lt_tau_of (by norm_num [pT]), tau_lt_of (by norm_num [pT])⟩

/-! ## The switch ratio -/

/-- The switch ratio `rho* = (tau^2 + 2 tau - 1)/(tau^2 + 1)`. -/
noncomputable def ratio : ℝ := (tau ^ 2 + 2 * tau - 1) / (tau ^ 2 + 1)

/-- Polynomial form of the ratio in `Q(tau)`. -/
theorem ratio_poly : ratio = 12 / 13 * tau ^ 2 + 2 / 13 * tau - 21 / 13 := by
  unfold ratio
  rw [div_eq_iff (by positivity)]
  linear_combination (-(6 / 13 * tau + 4 / 13)) * tau_root'

/-- **The switch ratio is a root of `13x^3 + 23x^2 - 21x - 47`.** -/
theorem ratio_cubic : 13 * ratio ^ 3 + 23 * ratio ^ 2 - 21 * ratio - 47 = 0 := by
  rw [ratio_poly]
  linear_combination
    (864 / 169 * tau ^ 3 + 864 / 169 * tau ^ 2 - 1080 / 169 * tau + 664 / 169) * tau_root'

/-- `g(x) = 13x^3 + 23x^2 - 21x - 47`. -/
def gR (x : ℝ) : ℝ := 13 * x ^ 3 + 23 * x ^ 2 - 21 * x - 47

lemma gR_mono {s x : ℝ} (hs : 1 ≤ s) (hsx : s ≤ x) : gR s ≤ gR x := by
  have key : gR x - gR s = (x - s) * (13 * (x ^ 2 + x * s + s ^ 2) + 23 * (x + s) - 21) := by
    unfold gR; ring
  have hx : 1 ≤ x := le_trans hs hsx
  have hf : 0 ≤ 13 * (x ^ 2 + x * s + s ^ 2) + 23 * (x + s) - 21 := by
    nlinarith [sq_nonneg x, sq_nonneg s, mul_nonneg (by linarith : (0:ℝ) ≤ x) (by linarith : (0:ℝ) ≤ s)]
  have : 0 ≤ (x - s) * (13 * (x ^ 2 + x * s + s ^ 2) + 23 * (x + s) - 21) :=
    mul_nonneg (by linarith) hf
  linarith

theorem one_lt_ratio : 1 < ratio := by
  unfold ratio
  rw [one_lt_div (by positivity)]
  linarith [one_lt_tau]

/-- **Rational enclosure of the switch ratio**: `1.3627941 < ratio < 1.3627942`. -/
theorem ratio_mem : (1.3627941 : ℝ) < ratio ∧ ratio < 1.3627942 := by
  have hg : gR ratio = 0 := ratio_cubic
  constructor
  · by_contra hc
    push_neg at hc
    have := gR_mono one_lt_ratio.le hc
    have hlo : gR 1.3627941 < 0 := by norm_num [gR]
    linarith
  · by_contra hc
    push_neg at hc
    have := gR_mono (by norm_num) hc
    have hhi : 0 < gR 1.3627942 := by norm_num [gR]
    linarith

/-! ## beta and h -/

/-- `beta = S_eta(0) = (1 + 2 tau - tau^2) / (2 (1 + tau^2))`. -/
noncomputable def beta : ℝ := (1 + 2 * tau - tau ^ 2) / (2 * (1 + tau ^ 2))

/-- `h = I_xi(0) = cap / W = (tau^2 + 2 tau - 1) / (2 (1 + tau^2))`. -/
noncomputable def hcap : ℝ := (tau ^ 2 + 2 * tau - 1) / (2 * (1 + tau ^ 2))

theorem beta_poly : beta = (1 + 16 * tau - 8 * tau ^ 2) / 26 := by
  unfold beta
  rw [div_eq_iff (by positivity)]
  linear_combination (-(6 / 13 - 4 / 13 * tau)) * tau_root'

theorem beta_cubic : 104 * beta ^ 3 + 60 * beta ^ 2 + 22 * beta - 7 = 0 := by
  rw [beta_poly]
  linear_combination
    (-256 / 169 * tau ^ 3 + 1408 / 169 * tau ^ 2 - 2176 / 169 * tau + 512 / 169) * tau_root'

/-- The identity `2(1+t^2)^2 = (1+2t-t^2)^2 + (t^2+2t-1)^2`, for every `t`. -/
theorem sum_sq_identity (t : ℝ) :
    2 * (1 + t ^ 2) ^ 2 = (1 + 2 * t - t ^ 2) ^ 2 + (t ^ 2 + 2 * t - 1) ^ 2 := by ring

/-- `h^2 + beta^2 = 1/2` holds identically in `t` (not only at tau). -/
theorem h_sq_add_beta_sq_general (t : ℝ) :
    ((t ^ 2 + 2 * t - 1) / (2 * (1 + t ^ 2))) ^ 2 + ((1 + 2 * t - t ^ 2) / (2 * (1 + t ^ 2))) ^ 2
      = 1 / 2 := by
  rw [div_pow, div_pow, div_add_div_same, div_eq_iff (by positivity)]
  ring

theorem h_sq_add_beta_sq : hcap ^ 2 + beta ^ 2 = 1 / 2 :=
  h_sq_add_beta_sq_general tau

theorem ratio_eq_two_h : ratio = 2 * hcap := by
  unfold ratio hcap
  have : (0:ℝ) < 1 + tau ^ 2 := by positivity
  field_simp
  ring

/-- `ratio = 2 sqrt(1/2 - beta^2)` (the brief's switch formula). -/
theorem ratio_eq_two_sqrt : ratio = 2 * Real.sqrt (1 / 2 - beta ^ 2) := by
  have hh : 1 / 2 - beta ^ 2 = hcap ^ 2 := by linarith [h_sq_add_beta_sq]
  have hpos : 0 ≤ hcap := by
    have := one_lt_ratio
    rw [ratio_eq_two_h] at this
    linarith
  rw [hh, Real.sqrt_sq hpos, ratio_eq_two_h]

/-! ## lambda and mu (corner constants) -/

/-- `lambda = (6 tau^2 - 7 tau - 2)/7` (X-mode level ratio). -/
noncomputable def lam : ℝ := (6 * tau ^ 2 - 7 * tau - 2) / 7

/-- `mu = (13 - 4 tau^2)/7` (Y-mode level ratio). -/
noncomputable def mu : ℝ := (13 - 4 * tau ^ 2) / 7

theorem lam_cubic : 7 * lam ^ 3 - 10 * lam ^ 2 + 11 * lam - 4 = 0 := by
  unfold lam
  linear_combination
    (108 / 49 * tau ^ 3 - 324 / 49 * tau ^ 2 + 153 / 49 * tau + 199 / 49) * tau_root'

theorem mu_cubic : 7 * mu ^ 3 - 26 * mu ^ 2 + 27 * mu - 4 = 0 := by
  unfold mu
  linear_combination
    (-32 / 49 * tau ^ 3 - 16 / 49 * tau ^ 2 + 48 / 49 * tau - 32 / 49) * tau_root'

/-- lambda solves the symmetric wall quadratic `(2tau-1) l^2 - (7tau+3) l + (3tau+2) = 0`. -/
theorem lam_wall : (2 * tau - 1) * lam ^ 2 - (7 * tau + 3) * lam + (3 * tau + 2) = 0 := by
  unfold lam
  linear_combination (36 / 49 * tau ^ 2 - 12 / 7 * tau - 68 / 49) * tau_root'

/-- `mu = 1/(tau^2 + tau + 1)`. -/
theorem mu_mul : mu * (tau ^ 2 + tau + 1) = 1 := by
  unfold mu
  linear_combination (-2 / 7 * tau - 3 / 7) * tau_root'

theorem mu_eq_inv : mu = 1 / (tau ^ 2 + tau + 1) := by
  rw [eq_div_iff (by nlinarith [one_lt_tau] : (0:ℝ) < tau ^ 2 + tau + 1).ne']
  exact mu_mul

/-! ## The node map -/

/-- L3c node map: `F(a, b) = (5ab + 2a + 2b + 2)/(2ab + 2a + 2b + 1)`. -/
noncomputable def F (a b : ℝ) : ℝ := (5 * a * b + 2 * a + 2 * b + 2) / (2 * a * b + 2 * a + 2 * b + 1)

/-- `F(t,t) = t` iff `t` is a root of the tau cubic (for `t >= 0`). -/
theorem F_diag_fixed_iff {t : ℝ} (ht : 0 ≤ t) : F t t = t ↔ pT t = 0 := by
  have hD : 0 < 2 * t * t + 2 * t + 2 * t + 1 := by nlinarith
  unfold F pT
  rw [div_eq_iff hD.ne']
  constructor <;> intro h <;> linear_combination -h

theorem F_tau : F tau tau = tau :=
  (F_diag_fixed_iff (by linarith [one_lt_tau])).2 tau_root

/-! ## Pillar regime formulas (L7 Lemma 12), for a general parameter t > 0 -/

/-- Half-width coordinate of the pillar corner, `X_L(rho)`. -/
noncomputable def pillarXL (t rho : ℝ) : ℝ := ((1 + rho) / (2 * t) + t * (rho - 1) / 2) / 2

/-- Top coordinate of the pillar corner, `Y_T(rho)`. -/
noncomputable def pillarYT (t rho : ℝ) : ℝ := ((1 + rho) / (2 * t) - t * (rho - 1) / 2) / 2

noncomputable def pillarWidth (t rho : ℝ) : ℝ := 1 - 2 * pillarXL t rho
noncomputable def pillarHeight (t rho : ℝ) : ℝ := rho - 2 * pillarYT t rho

theorem pillar_wall (t rho : ℝ) (ht : t ≠ 0) :
    (rho / 2) ^ 2 - pillarXL t rho ^ 2 = 1 / 4 - pillarYT t rho ^ 2 := by
  unfold pillarXL pillarYT
  field_simp
  ring

theorem pillar_square (t : ℝ) (ht : t ≠ 0) :
    pillarWidth t 1 = 1 - 1 / t ∧ pillarHeight t 1 = 1 - 1 / t := by
  unfold pillarWidth pillarHeight pillarXL pillarYT
  constructor <;> field_simp <;> ring

theorem pillar_width_linear (t rho : ℝ) (ht : t ≠ 0) :
    pillarWidth t rho = pillarWidth t 1 - (rho - 1) * (1 + t ^ 2) / (2 * t) := by
  unfold pillarWidth pillarXL
  field_simp
  ring

theorem pillar_height_linear (t rho : ℝ) (ht : t ≠ 0) :
    pillarHeight t rho = pillarHeight t 1 + (rho - 1) * (1 + (t ^ 2 - 1) / (2 * t)) := by
  unfold pillarHeight pillarYT
  field_simp
  ring

/-- Pillar death: the width vanishes exactly at `rho = (t^2 + 2t - 1)/(t^2 + 1)`,
the same expression as the band-side ratio `2h`. -/
theorem pillar_death (t rho : ℝ) (ht : 0 < t) :
    pillarWidth t rho = 0 ↔ rho = (t ^ 2 + 2 * t - 1) / (t ^ 2 + 1) := by
  have h1 : (0:ℝ) < t ^ 2 + 1 := by positivity
  have key : pillarWidth t rho = (t ^ 2 + 2 * t - 1 - rho * (t ^ 2 + 1)) / (2 * t) := by
    unfold pillarWidth pillarXL
    field_simp
    ring
  rw [key, div_eq_zero_iff, eq_div_iff h1.ne']
  constructor
  · rintro (h | h)
    · linarith
    · linarith
  · intro h; left; linarith

theorem pillar_death_tau (rho : ℝ) : pillarWidth tau rho = 0 ↔ rho = ratio :=
  pillar_death tau rho (by linarith [one_lt_tau])

end SandpileL8
