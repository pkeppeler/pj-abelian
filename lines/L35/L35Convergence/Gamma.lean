import L35Convergence.Defs

/-!
# Basic facts about Gamma_3

* `qf_apply`: the quadratic form in coordinates.
* `QLe` (order of quadratic forms) and (G1) `Gamma3_downward`.
* `zero_mem_Gamma3`, `diag21_mem_Gamma3`: explicit members.
* `trace_le_of_mem_Gamma3`: every `A ∈ Γ₃` has `A₀₀ + A₁₁ ≤ 3` (discrete maximum principle).
-/

namespace L35

open SandpileL8.Grid Filter Topology

lemma qf_apply (A : Mat2) (y : Fin 2 → ℝ) :
    qf A y = (A 0 0 * y 0 ^ 2 + (A 0 1 + A 1 0) * y 0 * y 1 + A 1 1 * y 1 ^ 2) / 2 := by
  simp [qf, dotProduct, Matrix.mulVec, Fin.sum_univ_two]; ring

lemma qf_zv (A : Mat2) (a b : ℤ) :
    qf A (zv a b) = (A 0 0 * (a : ℝ) ^ 2 + (A 0 1 + A 1 0) * a * b + A 1 1 * (b : ℝ) ^ 2) / 2 := by
  rw [qf_apply]; simp [zv]

/-- `B ≤ A` as quadratic forms. -/
def QLe (B A : Mat2) : Prop := ∀ y, qf B y ≤ qf A y

lemma qf_add (A B : Mat2) (y) : qf (A + B) y = qf A y + qf B y := by
  simp [qf, Matrix.add_mulVec, add_dotProduct]; ring

lemma qf_smul (c : ℝ) (A : Mat2) (y) : qf (c • A) y = c * qf A y := by
  simp [qf, Matrix.smul_mulVec, smul_dotProduct]; ring

lemma qf_one (y : Fin 2 → ℝ) : qf 1 y = (y 0 ^ 2 + y 1 ^ 2) / 2 := by
  rw [qf_apply]; simp

lemma qf_one_zv (a b : ℤ) : qf 1 (zv a b) = nsq a b / 2 := by
  rw [qf_one]; simp [zv, nsq]

/-- (G1): `Γ₃` is downward closed for the order of quadratic forms. -/
theorem Gamma3_downward {A B : Mat2} (hBA : QLe B A) (hA : A ∈ Gamma3) : B ∈ Gamma3 := by
  obtain ⟨w, hlap, hgr⟩ := hA
  refine ⟨w, hlap, fun ε hε => (hgr ε hε).mono fun p hp => ?_⟩
  linarith [hBA (zv p.1 p.2)]

/-- A linear lower bound gives the `o(|y|²)` growth condition. -/
lemma eventually_of_linear_bound {f : ℤ → ℤ → ℝ} {K C : ℝ} (hK : 0 ≤ K) (hC : 0 ≤ C)
    (hf : ∀ a b : ℤ, -(K * (|(a : ℝ)| + |(b : ℝ)|) + C) ≤ f a b) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ p : ℤ × ℤ in cofinite, -(ε * nsq p.1 p.2) ≤ f p.1 p.2 := by
  intro ε hε
  rw [Filter.eventually_cofinite]
  set M : ℝ := max 1 (2 * (K + C) / ε)
  obtain ⟨R, hR⟩ := exists_nat_ge M
  apply (Set.Finite.prod (Set.finite_Icc (-(R : ℤ)) R) (Set.finite_Icc (-(R : ℤ)) R)).subset
  rintro ⟨a, b⟩ hp
  simp only [Set.mem_ofPred_eq, not_le] at hp
  have h1 := hf a b
  have hs : |(a : ℝ)| + |(b : ℝ)| ≤ M := by
    by_contra hcon
    push Not at hcon
    set s := |(a : ℝ)| + |(b : ℝ)|
    have hs1 : 1 < s := lt_of_le_of_lt (le_max_left _ _) hcon
    have hs2 : 2 * (K + C) / ε < s := lt_of_le_of_lt (le_max_right _ _) hcon
    have hnsq : s ^ 2 / 2 ≤ nsq a b := by
      have := sq_abs (a : ℝ); have := sq_abs (b : ℝ)
      have := sq_nonneg (|(a : ℝ)| - |(b : ℝ)|)
      simp only [nsq]; nlinarith
    have : ε * (s ^ 2 / 2) < K * s + C := by nlinarith
    have h3 : 2 * (K + C) < ε * s := by rw [div_lt_iff₀ hε] at hs2; linarith
    nlinarith
  have ha : |(a : ℝ)| ≤ R := by linarith [abs_nonneg (b : ℝ)]
  have hb : |(b : ℝ)| ≤ R := by linarith [abs_nonneg (a : ℝ)]
  rw [abs_le] at ha hb
  simp only [Set.mem_prod, Set.mem_Icc]
  exact ⟨⟨by exact_mod_cast ha.1, by exact_mod_cast ha.2⟩,
    ⟨by exact_mod_cast hb.1, by exact_mod_cast hb.2⟩⟩

theorem zero_mem_Gamma3 : (0 : Mat2) ∈ Gamma3 := by
  refine ⟨fun _ _ => 0, fun a b => by simp [lap], fun ε hε => ?_⟩
  refine (eventually_of_linear_bound (f := fun _ _ => 0) le_rfl le_rfl
    (fun a b => by simp) ε hε).mono fun p hp => ?_
  simp [qf] at hp ⊢; linarith

/-- `diag(2, 1)`. -/
def diag21 : Mat2 := !![2, 0; 0, 1]

/-- The witness `w(a, b) = a(a - 1) + b(b - 1)/2` for `diag(2, 1)`: integer, `Lap w = 2 + 1 = 3`. -/
def w21 (a b : ℤ) : ℤ := a * (a - 1) + b * (b - 1) / 2

lemma two_mul_half (b : ℤ) : 2 * (b * (b - 1) / 2) = b * (b - 1) := by
  have : Even (b * (b - 1)) := by
    have := Int.even_mul_pred_self b; simpa using this
  obtain ⟨k, hk⟩ := this
  rw [hk]; omega

lemma lap_w21 (a b : ℤ) : lap w21 a b = 3 := by
  have h1 := two_mul_half b
  have h2 := two_mul_half (b + 1)
  have h3 := two_mul_half (b - 1)
  simp only [lap, w21]
  have e2 : (b + 1) * (b + 1 - 1) = b * (b - 1) + 2 * b := by ring
  have e3 : (b - 1) * (b - 1 - 1) = b * (b - 1) - 2 * b + 2 := by ring
  rw [e2] at h2; rw [e3] at h3
  have e2' : (b + 1) * (b + 1 - 1) / 2 = b * (b - 1) / 2 + b := by omega
  have e3' : (b - 1) * (b - 1 - 1) / 2 = b * (b - 1) / 2 - b + 1 := by omega
  rw [e2', e3']; ring

theorem diag21_mem_Gamma3 : diag21 ∈ Gamma3 := by
  refine ⟨w21, fun a b => (lap_w21 a b).le, fun ε hε => ?_⟩
  have hb : ∀ a b : ℤ, -(1 * (|(a : ℝ)| + |(b : ℝ)|) + 0) ≤ (w21 a b : ℝ) - qf diag21 (zv a b) := by
    intro a b
    have h := two_mul_half b
    have h' : ((b * (b - 1) / 2 : ℤ) : ℝ) = (b : ℝ) * (b - 1) / 2 := by
      have : ((2 * (b * (b - 1) / 2) : ℤ) : ℝ) = ((b * (b - 1) : ℤ) : ℝ) := by rw [h]
      push_cast at this; linarith
    rw [qf_zv]; simp only [w21, diag21]; push_cast; rw [h']
    simp
    have := le_abs_self (a : ℝ); have := le_abs_self (b : ℝ); have := abs_nonneg (b : ℝ)
    nlinarith
  refine (eventually_of_linear_bound (by norm_num) le_rfl hb ε hε).mono fun p hp => ?_
  linarith

/-- The real discrete Laplacian of the quadratic form `q_A` on `ℤ²` is `tr A = A₀₀ + A₁₁`. -/
lemma lap_qf (A : Mat2) (a b : ℤ) :
    qf A (zv (a + 1) b) + qf A (zv (a - 1) b) + qf A (zv a (b + 1)) + qf A (zv a (b - 1))
      - 4 * qf A (zv a b) = A 0 0 + A 1 1 := by
  simp only [qf_zv]; push_cast; ring

/-- **Trace bound.** If `A ∈ Γ₃` then `A₀₀ + A₁₁ ≤ 3`. Proof: otherwise
`g = w - q_A + δ|y|²` has `Lap g < 0` and `g → +∞`, so it has a global minimum on `ℤ²`, where
`Lap g ≥ 0`. -/
theorem trace_le_of_mem_Gamma3 {A : Mat2} (hA : A ∈ Gamma3) : A 0 0 + A 1 1 ≤ 3 := by
  obtain ⟨w, hlap, hgr⟩ := hA
  by_contra hcon
  push Not at hcon
  set δ : ℝ := (A 0 0 + A 1 1 - 3) / 8 with hδ
  have hδ0 : 0 < δ := by rw [hδ]; linarith
  obtain ⟨g, hg⟩ : ∃ g : ℤ → ℤ → ℝ, g = fun a b => (w a b : ℝ) - qf A (zv a b) + δ * nsq a b :=
    ⟨_, rfl⟩
  -- `g` grows: eventually `g ≥ (δ/2)|y|² > g(0,0)`
  have hev := hgr (δ / 2) (by linarith)
  have hev2 : ∀ᶠ p : ℤ × ℤ in cofinite, g 0 0 < δ / 2 * nsq p.1 p.2 := by
    rw [Filter.eventually_cofinite]
    obtain ⟨R, hR⟩ := exists_nat_ge (2 * |g 0 0| / δ)
    apply (Set.Finite.prod (Set.finite_Icc (-(R : ℤ)) R) (Set.finite_Icc (-(R : ℤ)) R)).subset
    rintro ⟨a, b⟩ hp
    simp only [Set.mem_ofPred_eq, not_lt] at hp
    have hab : nsq a b ≤ 2 * |g 0 0| / δ := by
      rw [le_div_iff₀ hδ0]; nlinarith [le_abs_self (g 0 0)]
    have hn1 : (a : ℝ) ^ 2 ≤ (R : ℝ) := by
      simp only [nsq] at hab; nlinarith [sq_nonneg (b : ℝ)]
    have hn2 : (b : ℝ) ^ 2 ≤ (R : ℝ) := by
      simp only [nsq] at hab; nlinarith [sq_nonneg (a : ℝ)]
    have ha : a ^ 2 ≤ (R : ℤ) := by exact_mod_cast hn1
    have hb : b ^ 2 ≤ (R : ℤ) := by exact_mod_cast hn2
    simp only [Set.mem_prod, Set.mem_Icc]
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> nlinarith
  have hfin := (hev.and hev2)
  rw [Filter.eventually_cofinite] at hfin
  -- the sublevel set `{g ≤ g 0 0}` is finite and contains `(0,0)`
  set S := {p : ℤ × ℤ | g p.1 p.2 ≤ g 0 0}
  have hS : S ⊆ {x | ¬(qf A (zv x.1 x.2) - δ / 2 * nsq x.1 x.2 ≤ (w x.1 x.2 : ℝ) ∧
      g 0 0 < δ / 2 * nsq x.1 x.2)} := by
    rintro ⟨a, b⟩ hp ⟨h1, h2⟩
    simp only [S, Set.mem_ofPred_eq] at hp h1 h2
    subst hg
    simp only at hp
    linarith
  have hSfin : S.Finite := hfin.subset hS
  have h00 : ((0 : ℤ), (0 : ℤ)) ∈ S := by simp [S]
  obtain ⟨⟨a, b⟩, hmemS, hmin⟩ :=
    Set.exists_min_image S (fun p => g p.1 p.2) hSfin ⟨_, h00⟩
  have hglob : ∀ c d : ℤ, g a b ≤ g c d := by
    intro c d
    by_cases hcd : (c, d) ∈ S
    · exact hmin _ hcd
    · simp only [S, Set.mem_ofPred_eq, not_le] at hcd hmemS
      linarith
  have hlapg : g (a + 1) b + g (a - 1) b + g a (b + 1) + g a (b - 1) - 4 * g a b < 0 := by
    have hl := hlap a b
    simp only [lap] at hl
    have hl' : ((w (a + 1) b + w (a - 1) b + w a (b + 1) + w a (b - 1) - 4 * w a b : ℤ) : ℝ) ≤ 3 := by
      exact_mod_cast hl
    push_cast at hl'
    have hq := lap_qf A a b
    have hn : nsq (a + 1) b + nsq (a - 1) b + nsq a (b + 1) + nsq a (b - 1) - 4 * nsq a b = 4 := by
      simp only [nsq]; push_cast; ring
    have key : g (a + 1) b + g (a - 1) b + g a (b + 1) + g a (b - 1) - 4 * g a b =
        ((w (a + 1) b : ℝ) + w (a - 1) b + w a (b + 1) + w a (b - 1) - 4 * w a b)
        - (qf A (zv (a + 1) b) + qf A (zv (a - 1) b) + qf A (zv a (b + 1)) + qf A (zv a (b - 1))
            - 4 * qf A (zv a b))
        + δ * (nsq (a + 1) b + nsq (a - 1) b + nsq a (b + 1) + nsq a (b - 1) - 4 * nsq a b) := by
      subst hg; ring
    rw [key, hq, hn]
    linarith
  linarith [hglob (a + 1) b, hglob (a - 1) b, hglob a (b + 1), hglob a (b - 1)]

end L35
