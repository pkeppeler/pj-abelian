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

/-! ## LEMMA_BR's Corollary: (A2) in the paper's form

Source lines matched (integration branch at 4daec7a):
* docs/paper/paper.md l.158-168: "Let Γ₃ be the set of real symmetric 2×2 matrices A for which there is an
  integer function w on ℤ² with Δw ≤ 3 and w(x) ≥ x·Ax/2 − o(|x|²)." … "m(C) denotes the corresponding matrix"
  (triple (a,b,c) ↦ circle with centre (a−b, 2c), radius a+b−2) … "(A2) Maximality. For every circle C of the
  band packing, m(C) is not in the interior of Γ₃."
* analysis/recurrence/LEMMA_BR.md, Corollary: "m(C) = A_C + I is not in int Γ₃", via f = w − e,
  e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2.

`Gamma3` below is the paper's Γ₃ verbatim, with o(|x|²) in Trellis's ε–R form. `mC C = CircleMatrix C + 1`,
and `mC_circle` checks it against the paper's (a,b,c) ↦ circle map. "Interior" is the interior inside the
space of symmetric matrices (Γ₃ ⊆ S², so its interior in all 2×2 matrices is empty):
m ∉ int Γ₃ means no open U ∋ m has U ∩ S² ⊆ Γ₃.
-/

/-- The paper's Γ₃. -/
def Gamma3 : Set (Matrix (Fin 2) (Fin 2) ℝ) :=
  {A | A.IsSymm ∧ ∃ w : IntegerLatticeFunction, (∀ x, FourNeighborLaplacian w x ≤ 3) ∧
    ∀ ε : ℝ, 0 < ε → ∃ R : ℝ, ∀ x : GaussianInt, R ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 →
      LatticeQuadraticForm A x - ε * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) ≤ (w x : ℝ)}

/-- The paper's m(C): the apex matrix `A_C + I`. -/
noncomputable def mC (C : BandCircle) : Matrix (Fin 2) (Fin 2) ℝ := CircleMatrix C + 1

/-- `mC C`, read as the triple (a, b, c) = (m₁₁, m₂₂, m₁₂), maps to C under the paper's convention:
centre (a − b, 2c), radius a + b − 2. -/
theorem mC_circle (C : BandCircle) :
    mC C 0 0 - mC C 1 1 = (BandCircleEuclideanData C).center.re ∧
    2 * mC C 0 1 = (BandCircleEuclideanData C).center.im ∧
    mC C 0 0 + mC C 1 1 - 2 = (BandCircleEuclideanData C).radius := by
  have h00 : mC C 0 0 = CircleMatrix C 0 0 + 1 := by
    simp only [mC, Matrix.add_apply, Matrix.one_apply_eq]
  have h11 : mC C 1 1 = CircleMatrix C 1 1 + 1 := by
    simp only [mC, Matrix.add_apply, Matrix.one_apply_eq]
  have h01 : mC C 0 1 = CircleMatrix C 0 1 := by
    simp [mC, Matrix.add_apply, Matrix.one_apply_ne]
  rw [h00, h11, h01]
  refine ⟨?_, ?_, ?_⟩ <;> simp [CircleMatrix] <;> ring

/-- `e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2` (integer valued). -/
def eShift (x : GaussianInt) : ℤ := x.re * (x.re - 1) / 2 + x.im * (x.im - 1) / 2

theorem two_eShift (x : GaussianInt) :
    2 * eShift x = x.re * (x.re - 1) + x.im * (x.im - 1) := by
  have h1 : (2 : ℤ) ∣ x.re * (x.re - 1) := by
    have := Int.even_mul_pred_self x.re; exact even_iff_two_dvd.mp this
  have h2 : (2 : ℤ) ∣ x.im * (x.im - 1) := by
    have := Int.even_mul_pred_self x.im; exact even_iff_two_dvd.mp this
  simp only [eShift, mul_add, Int.mul_ediv_cancel' h1, Int.mul_ediv_cancel' h2]

theorem lap_eShift (x : GaussianInt) : FourNeighborLaplacian eShift x = 2 := by
  have a := two_eShift (x + 1)
  have b := two_eShift (x - 1)
  have c := two_eShift (x + ⟨0, 1⟩)
  have d := two_eShift (x - ⟨0, 1⟩)
  have e0 := two_eShift x
  simp only [Zsqrtd.re_add, Zsqrtd.im_add, Zsqrtd.re_sub, Zsqrtd.im_sub, Zsqrtd.re_one,
    Zsqrtd.im_one] at a b c d
  have h : 2 * FourNeighborLaplacian eShift x = 4 := by
    simp only [FourNeighborLaplacian]
    linear_combination a + b + c + d - 4 * e0
  omega

/-- **LEMMA_BR Corollary, δ form.** For every band circle and every δ > 0, `m(C) + δI ∉ Γ₃`. -/
theorem mC_add_not_mem_Gamma3 (C : BandCircle) (δ : ℝ) (hδ : 0 < δ) :
    mC C + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∉ Gamma3 := by
  rintro ⟨-, w, hw, hgrow⟩
  obtain ⟨g, -, -, hno⟩ := band_no_strictly_larger C
  apply hno δ hδ (fun x => w x - eShift x)
  · intro x
    have : FourNeighborLaplacian (fun x => w x - eShift x) x =
        FourNeighborLaplacian w x - FourNeighborLaplacian eShift x := by
      simp only [FourNeighborLaplacian]; ring
    rw [this, lap_eShift]; linarith [hw x]
  · intro ε hε
    obtain ⟨R, hR⟩ := hgrow (ε / 2) (by linarith)
    refine ⟨max R (4 / ε ^ 2), fun x hx => ?_⟩
    have hx1 := hR x (le_trans (le_max_left _ _) hx)
    have hx2 : 4 / ε ^ 2 ≤ (x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2 := le_trans (le_max_right _ _) hx
    have hq : LatticeQuadraticForm (mC C + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x =
        LatticeQuadraticForm (CircleMatrix C + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x +
          1 / 2 * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) := by
      have e1 : mC C + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ) =
          (CircleMatrix C + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) + (1 : ℝ) • 1 := by
        simp only [mC, one_smul]; abel
      rw [e1, quadForm_add_smul_one]
    rw [hq] at hx1
    have he : ((eShift x : ℤ) : ℝ) =
        ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) / 2 - ((x.re : ℝ) + x.im) / 2 := by
      have := two_eShift x
      have : (2 : ℝ) * (eShift x : ℝ) = (x.re : ℝ) * (x.re - 1) + (x.im : ℝ) * (x.im - 1) := by
        exact_mod_cast this
      linarith
    push_cast
    rw [he]
    -- -t ≤ (ε/4) t² + 1/ε
    have ab : ∀ t : ℝ, -t ≤ ε / 4 * t ^ 2 + 1 / ε := by
      intro t
      have : 0 ≤ ε / 4 * (t + 2 / ε) ^ 2 := by positivity
      have e : ε / 4 * (t + 2 / ε) ^ 2 = ε / 4 * t ^ 2 + t + 1 / ε := by
        field_simp; ring
      linarith
    have a1 := ab (x.re : ℝ)
    have a2 := ab (x.im : ℝ)
    have hεn : 1 / ε ≤ ε / 4 * ((x.re : ℝ) ^ 2 + (x.im : ℝ) ^ 2) := by
      have := mul_le_mul_of_nonneg_left hx2 (by linarith : (0 : ℝ) ≤ ε / 4)
      calc 1 / ε = ε / 4 * (4 / ε ^ 2) := by field_simp
        _ ≤ _ := this
    nlinarith

/-- **(A2), the paper's statement:** for every band circle `C`, `m(C)` is not in the interior of
`Γ₃` (interior relative to the symmetric matrices). -/
theorem A2 (C : BandCircle) :
    ¬ ∃ U : Set (Matrix (Fin 2) (Fin 2) ℝ), IsOpen U ∧ mC C ∈ U ∧
      ∀ A ∈ U, A.IsSymm → A ∈ Gamma3 := by
  rintro ⟨U, hU, hm, hsub⟩
  obtain ⟨g, hrep, -, -⟩ := band_no_strictly_larger C
  have hsymA : (CircleMatrix C).IsSymm := hrep.1
  have hcont : Continuous (fun t : ℝ => mC C + t • (1 : Matrix (Fin 2) (Fin 2) ℝ)) :=
    continuous_const.add (continuous_id.smul continuous_const)
  have hpre : (fun t : ℝ => mC C + t • (1 : Matrix (Fin 2) (Fin 2) ℝ)) ⁻¹' U ∈ nhds (0 : ℝ) := by
    apply hcont.continuousAt.preimage_mem_nhds
    simpa using hU.mem_nhds hm
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.mp hpre
  have hmem : mC C + (ε / 2) • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∈ U := by
    apply hball
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos (by linarith)]
    linarith
  apply mC_add_not_mem_Gamma3 C (ε / 2) (by linarith)
  apply hsub _ hmem
  exact (hsymA.add Matrix.isSymm_one).add (Matrix.isSymm_one.smul _)

