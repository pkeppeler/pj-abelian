import L35Convergence.R32NegWitness
import L37LPS.C1a

/-!
# Referee 32: bridge between L35's and L37's Γ₃ (L35 @ b872f84, L37 @ ec004fc)

Build: in lines/L35 at b872f84 (viscosity_solns patched as in CI), copy `L37LPS/` and `L37LPS.lean` from
lines/L37 at ec004fc next to `L35Convergence/`, add `[[lean_lib]] name = "L37LPS"` to `lakefile.toml`
(same TauCeti and Mathlib pin), copy `analysis/referee_32/R32NegWitness.lean` to
`L35Convergence/R32NegWitness.lean`, `lake build L37LPS L35Convergence.R32NegWitness`, then
`lake env lean ../../analysis/referee_32/R32Bridge.lean`.

* `mem_L37Gamma3_iff`: `A ∈ L37.Gamma3 ↔ A.IsSymm ∧ A ∈ L35.Gamma3`.
* `mem_symInterior_iff`: `A ∈ L37.symInterior L37.Gamma3 ↔ A.IsSymm ∧ A ∈ interior L35.Gamma3`.
* `zero_mem_symInterior`: `0 ∈ L37.symInterior L37.Gamma3`, so L37's (a2) `C1a2` is not vacuous.
* `C1a2_L35`: L37's (a2) restated with L35's interior: `L37.mC c r ∉ interior L35.Gamma3`.
* `C1a1_L35`: L37's (a1) restated with L35's Γ₃.
-/

namespace L35.Referee32Bridge

open Filter Topology

lemma gauss_add_one (a b : ℤ) : (⟨a, b⟩ : GaussianInt) + 1 = ⟨a + 1, b⟩ := by
  ext <;> simp
lemma gauss_sub_one (a b : ℤ) : (⟨a, b⟩ : GaussianInt) - 1 = ⟨a - 1, b⟩ := by
  ext <;> simp
lemma gauss_add_i (a b : ℤ) : (⟨a, b⟩ : GaussianInt) + ⟨0, 1⟩ = ⟨a, b + 1⟩ := by
  ext <;> simp
lemma gauss_sub_i (a b : ℤ) : (⟨a, b⟩ : GaussianInt) - ⟨0, 1⟩ = ⟨a, b - 1⟩ := by
  ext <;> simp

lemma lap4_eq (w : GaussianInt → ℤ) (a b : ℤ) :
    L37.lap4 w ⟨a, b⟩ = SandpileL8.Grid.lap (fun a b => w ⟨a, b⟩) a b := by
  simp only [L37.lap4, SandpileL8.Grid.lap, gauss_add_one, gauss_sub_one, gauss_add_i, gauss_sub_i]

lemma qf_eq (A : Mat2) (a b : ℤ) : L37.qf A ⟨a, b⟩ = L35.qf A (zv a b) := by
  simp only [L37.qf, L35.qf, zv, dotProduct_comm]

lemma nsq_eq (a b : ℤ) : L37.nsq ⟨a, b⟩ = L35.nsq a b := rfl

/-- `{p : nsq p < R}` is finite. -/
lemma finite_nsq_lt (R : ℝ) : {p : ℤ × ℤ | L35.nsq p.1 p.2 < R}.Finite := by
  set N : ℕ := ⌈R⌉₊
  apply (Set.Finite.prod (Set.finite_Icc (-(N : ℤ)) N) (Set.finite_Icc (-(N : ℤ)) N)).subset
  rintro ⟨a, b⟩ hp
  simp only [Set.mem_ofPred_eq, L35.nsq] at hp
  have hRN : R ≤ (N : ℝ) := Nat.le_ceil R
  have bnd : ∀ t : ℤ, (t : ℝ) ^ 2 < N → -(N : ℤ) ≤ t ∧ t ≤ N := by
    intro t ht
    by_contra hc
    have h1 : (N : ℤ) + 1 ≤ |t| := by
      rcases le_or_gt 0 t with h | h
      · rw [abs_of_nonneg h]; omega
      · rw [abs_of_neg h]; omega
    have h2 : ((N : ℝ) + 1) ≤ |(t : ℝ)| := by exact_mod_cast h1
    have h3 : |(t : ℝ)| ^ 2 = (t : ℝ) ^ 2 := sq_abs _
    have h4 : ((N : ℝ) + 1) ^ 2 ≤ |(t : ℝ)| ^ 2 := pow_le_pow_left₀ (by positivity) h2 2
    nlinarith [Nat.cast_nonneg (α := ℝ) N]
  have ha := bnd a (by nlinarith [sq_nonneg (b : ℝ)])
  have hb := bnd b (by nlinarith [sq_nonneg (a : ℝ)])
  simp only [Set.mem_prod, Set.mem_Icc]
  exact ⟨ha, hb⟩

theorem mem_L37Gamma3_iff (A : Mat2) : A ∈ L37.Gamma3 ↔ A.IsSymm ∧ A ∈ L35.Gamma3 := by
  constructor
  · rintro ⟨hs, w, hlap, hgr⟩
    refine ⟨hs, fun a b => w ⟨a, b⟩, fun a b => ?_, fun ε hε => ?_⟩
    · rw [← lap4_eq]; exact hlap _
    · obtain ⟨R, hR⟩ := hgr ε hε
      rw [Filter.eventually_cofinite]
      apply (finite_nsq_lt R).subset
      rintro ⟨a, b⟩ hp
      simp only [Set.mem_ofPred_eq, not_le] at hp ⊢
      by_contra hc
      push Not at hc
      have := hR ⟨a, b⟩ (by rw [nsq_eq]; exact hc)
      rw [qf_eq, nsq_eq] at this
      linarith
  · rintro ⟨hs, w, hlap, hgr⟩
    refine ⟨hs, fun x => w x.re x.im, fun x => ?_, fun ε hε => ?_⟩
    · have := lap4_eq (fun x => w x.re x.im) x.re x.im
      simp only at this
      rw [show (⟨x.re, x.im⟩ : GaussianInt) = x from rfl] at this
      rw [this]; exact hlap _ _
    · have hfin := hgr ε hε
      rw [Filter.eventually_cofinite] at hfin
      set E := hfin.toFinset
      refine ⟨1 + ∑ p ∈ E, L35.nsq p.1 p.2, fun x hx => ?_⟩
      by_contra hc
      have hmem : (x.re, x.im) ∈ E := by
        rw [Set.Finite.mem_toFinset]
        simp only [Set.mem_ofPred_eq]
        rw [← qf_eq, ← nsq_eq]
        exact hc
      have hnn : ∀ p ∈ E, (0 : ℝ) ≤ (fun p : ℤ × ℤ => L35.nsq p.1 p.2) p :=
        fun p _ => add_nonneg (sq_nonneg _) (sq_nonneg _)
      have hle : (fun p : ℤ × ℤ => L35.nsq p.1 p.2) (x.re, x.im) ≤
          ∑ p ∈ E, (fun p : ℤ × ℤ => L35.nsq p.1 p.2) p :=
        Finset.single_le_sum hnn hmem
      have e1 : L37.nsq x = L35.nsq x.re x.im := rfl
      simp only at hle
      linarith

/-- The symmetric part `(X + Xᵀ)/2`. -/
noncomputable def symPart (X : Mat2) : Mat2 := (1 / 2 : ℝ) • (X + X.transpose)

lemma continuous_symPart : Continuous symPart := by
  unfold symPart; fun_prop

lemma symPart_isSymm (X : Mat2) : (symPart X).IsSymm := by
  unfold symPart
  refine Matrix.IsSymm.ext fun i j => ?_
  simp [Matrix.transpose_apply]; ring

lemma symPart_of_isSymm {A : Mat2} (h : A.IsSymm) : symPart A = A := by
  unfold symPart
  rw [h.eq]; ext i j; simp; ring

lemma qf_symPart (X : Mat2) (y : Fin 2 → ℝ) : L35.qf (symPart X) y = L35.qf X y := by
  rw [qf_apply, qf_apply]; simp [symPart, Matrix.transpose_apply]; ring

lemma mem_Gamma3_of_symPart {X : Mat2} (h : symPart X ∈ L35.Gamma3) : X ∈ L35.Gamma3 :=
  Gamma3_downward (fun y => (qf_symPart X y).symm.le) h

theorem mem_symInterior_iff (A : Mat2) :
    A ∈ L37.symInterior L37.Gamma3 ↔ A.IsSymm ∧ A ∈ interior L35.Gamma3 := by
  constructor
  · rintro ⟨hs, U, hU, hAU, hsub⟩
    refine ⟨hs, mem_interior.2 ⟨symPart ⁻¹' U, fun X hX => ?_, hU.preimage continuous_symPart, ?_⟩⟩
    · have := hsub _ hX (symPart_isSymm X)
      exact mem_Gamma3_of_symPart ((mem_L37Gamma3_iff _).1 this).2
    · simp only [Set.mem_preimage, symPart_of_isSymm hs]; exact hAU
  · rintro ⟨hs, hA⟩
    exact ⟨hs, interior L35.Gamma3, isOpen_interior, hA, fun B hB hBs =>
      (mem_L37Gamma3_iff B).2 ⟨hBs, interior_subset hB⟩⟩

theorem zero_mem_symInterior : (0 : Mat2) ∈ L37.symInterior L37.Gamma3 :=
  (mem_symInterior_iff 0).2 ⟨Matrix.isSymm_zero, L35.Referee32.zero_mem_interior_Gamma3⟩

theorem C1a1_L35 (hT : L37.AnnalsThm12) {c : ℂ} {r : ℝ}
    (hC : L37.GCircle.circ c r ∈ L37.bandPacking) : L37.mC c r ∈ L35.Gamma3 :=
  ((mem_L37Gamma3_iff _).1 (L37.C1a1 hT hC)).2

theorem C1a2_L35 (hT : L37.AnnalsThm12) {c : ℂ} {r : ℝ}
    (hC : L37.GCircle.circ c r ∈ L37.bandPacking) : L37.mC c r ∉ interior L35.Gamma3 := fun h =>
  L37.C1a2 hT hC ((mem_symInterior_iff _).2 ⟨L37.mC_isSymm c r, h⟩)

end L35.Referee32Bridge

#print axioms L35.Referee32Bridge.mem_L37Gamma3_iff
#print axioms L35.Referee32Bridge.mem_symInterior_iff
#print axioms L35.Referee32Bridge.zero_mem_symInterior
#print axioms L35.Referee32Bridge.C1a1_L35
#print axioms L35.Referee32Bridge.C1a2_L35
