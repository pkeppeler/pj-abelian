import TrellisBridge.Own

/-!
# L8 bridge: (A2) from Trellis's root theorem, via the conclusion of Lemma BR'

Referee R29 (docs/referee_30.md, sec. 3.7): the f-form maximality of `BandOdometerTheorem` gives the
conclusion of our Lemma BR' (analysis/recurrence/LEMMA_BR.md) directly, for every band circle,
with no input from Lemma 10.3. This file formalizes that step.

`band_no_strictly_larger C`: for Trellis's g of `C` and every δ > 0, no `f : ℤ² → ℤ` with `Δ f ≤ 1`
satisfies `f(x) ≥ ½ xᵀ(A_C + δ I)x − o(|x|²)`.

Proof: g ≤ ½ xᵀA_C x + o(|x|²) (its growth clause), so f − g ≥ (δ/4)|x|² outside a ball; inside the
ball f − g is bounded below (finitely many points). Hence f + M ≥ g for some M, and the f-form makes
f + M − g bounded, contradicting the quadratic growth of f − g along the real axis.
-/

namespace L8Bridge

/-- `½ xᵀ(A + δI)x = ½ xᵀAx + (δ/2)|x|²`. -/
theorem quadForm_add_smul_one (A : Matrix (Fin 2) (Fin 2) ℝ) (δ : ℝ) (x : GaussianInt) :
    LatticeQuadraticForm (A + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x =
      LatticeQuadraticForm A x + δ / 2 * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) := by
  simp only [LatticeQuadraticForm, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
    Fin.sum_univ_two, dotProduct, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

/-- **(A2) via Lemma BR' conclusion, every band circle.** Trellis's `g` for `C`
(`BandOdometerTheorem`, a root statement) is a superharmonic representative of `A_C`, a cocycle on
the integrality lattice, and for every δ > 0 there is no `f` with `Δ f ≤ 1` and
`f(x) ≥ ½ xᵀ(A_C + δI)x − o(|x|²)`. -/
theorem band_no_strictly_larger (C : BandCircle) :
    ∃ g : IntegerLatticeFunction,
      IntegerSuperharmonicRepresentative (CircleMatrix C) g ∧
      (∀ v, v ∈ IntegralityLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ∀ δ : ℝ, 0 < δ → ∀ f : IntegerLatticeFunction, (∀ x, FourNeighborLaplacian f x ≤ 1) →
        ¬ (∀ ε : ℝ, 0 < ε → ∃ R : ℝ, ∀ x : GaussianInt,
            R ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 →
            LatticeQuadraticForm (CircleMatrix C + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x -
                ε * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) ≤ (f x : ℝ)) := by
  obtain ⟨g, hrep, hcoc, hmax⟩ := BandOdometerTheorem C
  refine ⟨g, hrep, hcoc, fun δ hδ f hf hgrow => ?_⟩
  obtain ⟨-, hgq, -⟩ := hrep
  obtain ⟨R1, h1⟩ := hgrow (δ / 8) (by linarith)
  obtain ⟨R2, h2⟩ := hgq (δ / 8) (by linarith)
  -- outside the ball of squared radius R, f - g ≥ (δ/4)|x|²
  set R : ℝ := max (max R1 R2) 0 with hR
  have far : ∀ x : GaussianInt, R ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 →
      δ / 4 * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) ≤ (f x : ℝ) - g x := by
    intro x hx
    have hx1 : R1 ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 :=
      le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hx
    have hx2 : R2 ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 :=
      le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hx
    have a1 := h1 x hx1
    have a2 := (abs_le.mp (h2 x hx2)).2
    rw [quadForm_add_smul_one] at a1
    linarith
  -- a box containing the ball
  set N : ℕ := ⌈R⌉₊ with hN
  have hRN : R ≤ (N : ℝ) := Nat.le_ceil R
  let B : Finset GaussianInt :=
    (Finset.Icc (-(N : ℤ)) N ×ˢ Finset.Icc (-(N : ℤ)) N).image (fun p => (⟨p.1, p.2⟩ : GaussianInt))
  have outside : ∀ x : GaussianInt, x ∉ B → R ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 := by
    intro x hx
    have : ¬ ((-(N : ℤ) ≤ x.re ∧ x.re ≤ N) ∧ (-(N : ℤ) ≤ x.im ∧ x.im ≤ N)) := by
      intro hb
      apply hx
      refine Finset.mem_image.mpr ⟨(x.re, x.im), ?_, rfl⟩
      simp only [Finset.mem_product, Finset.mem_Icc]
      exact hb
    have hbig : (N : ℤ) + 1 ≤ |x.re| ∨ (N : ℤ) + 1 ≤ |x.im| := by
      by_contra hc
      push Not at hc
      apply this
      constructor <;> constructor <;>
        [linarith [neg_abs_le x.re]; linarith [le_abs_self x.re];
         linarith [neg_abs_le x.im]; linarith [le_abs_self x.im]]
    have sq_ge : ∀ t : ℤ, (N : ℤ) + 1 ≤ |t| → (N : ℝ) ≤ (t : ℝ) ^ 2 := by
      intro t ht
      have h1 : ((N : ℤ) + 1 : ℝ) ≤ |(t : ℝ)| := by exact_mod_cast ht
      have h2 : (0 : ℝ) ≤ N := Nat.cast_nonneg N
      have h3 : |(t : ℝ)| ^ 2 = (t : ℝ) ^ 2 := sq_abs _
      have h4 : ((N : ℝ) + 1) ^ 2 ≤ |(t : ℝ)| ^ 2 :=
        pow_le_pow_left₀ (by positivity) (by exact_mod_cast h1) 2
      nlinarith
    rcases hbig with hb | hb
    · have := sq_ge _ hb; nlinarith [sq_nonneg (x.im : ℝ)]
    · have := sq_ge _ hb; nlinarith [sq_nonneg (x.re : ℝ)]
  -- f + M ≥ g
  set M : ℤ := ∑ x ∈ B, |f x - g x| with hM
  have hM0 : 0 ≤ M := Finset.sum_nonneg (fun x _ => abs_nonneg _)
  have dom : ∀ x, g x ≤ f x + M := by
    intro x
    by_cases hx : x ∈ B
    · have hle : |f x - g x| ≤ M := Finset.single_le_sum (f := fun x => |f x - g x|)
        (fun x _ => abs_nonneg _) hx
      linarith [neg_abs_le (f x - g x)]
    · have := far x (outside x hx)
      have hnn : (0 : ℝ) ≤ δ / 4 * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) := by positivity
      have : (g x : ℝ) ≤ f x := by linarith
      have : g x ≤ f x := by exact_mod_cast this
      linarith
  have hlapM : ∀ x, FourNeighborLaplacian (fun y => f y + M) x ≤ 1 := by
    intro x
    have : FourNeighborLaplacian (fun y => f y + M) x = FourNeighborLaplacian f x := by
      simp only [FourNeighborLaplacian]; ring
    rw [this]; exact hf x
  obtain ⟨B0, hB0⟩ := hmax (fun y => f y + M) dom hlapM
  -- contradiction along the real axis
  set t : ℕ := N + 1 + ⌈4 * ((B0 : ℝ) + M + 1) / δ⌉₊ with ht
  let x : GaussianInt := ⟨t, 0⟩
  have hxre : (x.re : ℝ) = t := by simp [x]
  have hxim : (x.im : ℝ) = 0 := by simp [x]
  have ht1 : (N : ℝ) + 1 ≤ t := by
    have : N + 1 ≤ t := by omega
    exact_mod_cast this
  have ht2 : 4 * ((B0 : ℝ) + M + 1) / δ ≤ t := by
    have : ⌈4 * ((B0 : ℝ) + M + 1) / δ⌉₊ ≤ t := by omega
    exact le_trans (Nat.le_ceil _) (by exact_mod_cast this)
  have hRt : R ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 := by
    rw [hxre, hxim]
    have h0 : (0 : ℝ) ≤ N := Nat.cast_nonneg N
    nlinarith
  have hfar := far x hRt
  rw [hxre, hxim] at hfar
  have hbd : ((f x + M - g x : ℤ) : ℝ) ≤ B0 := by
    have := hB0 x
    have h' : |f x + M - g x| ≤ (B0 : ℤ) := by
      rw [Int.abs_eq_natAbs]; exact_mod_cast this
    exact_mod_cast (abs_le.mp h').2
  push_cast at hbd
  have hMr : (0 : ℝ) ≤ M := by exact_mod_cast hM0
  have hdt : (B0 : ℝ) + M + 1 ≤ δ / 4 * t := by
    have := (div_le_iff₀ hδ).mp ht2
    linarith
  have htt : (t : ℝ) ≤ (t : ℝ) ^ 2 + 0 ^ 2 := by
    have : (1 : ℝ) ≤ t := by linarith [Nat.cast_nonneg (α := ℝ) N]
    nlinarith
  nlinarith
