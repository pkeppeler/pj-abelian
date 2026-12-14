import L37LPS.C1a
import L37LPS.Ford

/-!
# C1(a) for the Ford circles of the band packing

For every `k : ℤ` and reduced `p/q` (`q ≥ 1`), the Ford circles tangent to `x = 2k` from the right and to
`x = 2k + 2` from the left have `m(C) ∈ Γ₃` and `m(C) ∉ int Γ₃` (given `AnnalsThm12`). With `k = 0` and
`k = −1` these are the seam families tangent to `x = 0` (`P_c` from the right, `Y_c` from the left), and the
wall families tangent to `x = 2` and `x = −2`.
-/

namespace L37

open GCircle

/-- `m(C)` of the Ford circle `fordR L s p q`, explicitly. -/
theorem mC_ford (L s p q : ℝ) :
    mC ⟨L + s / q ^ 2, 2 * p / q⟩ (1 / q ^ 2) =
      (2 : ℝ)⁻¹ • !![1 / q ^ 2 + (L + s / q ^ 2), 2 * p / q; 2 * p / q, 1 / q ^ 2 - (L + s / q ^ 2)] + 1 := rfl

theorem ford_C1a (hT : AnnalsThm12) (k : ℤ) (q : ℕ) (p : ℤ) (hq : 1 ≤ q) (hcop : Int.gcd p q = 1) :
    (mC ⟨2 * k + 1 / (q : ℝ) ^ 2, 2 * p / q⟩ (1 / (q : ℝ) ^ 2) ∈ Gamma3 ∧
      mC ⟨2 * k + 1 / (q : ℝ) ^ 2, 2 * p / q⟩ (1 / (q : ℝ) ^ 2) ∉ symInterior Gamma3) ∧
    (mC ⟨2 * k + 2 + -1 / (q : ℝ) ^ 2, 2 * p / q⟩ (1 / (q : ℝ) ^ 2) ∈ Gamma3 ∧
      mC ⟨2 * k + 2 + -1 / (q : ℝ) ^ 2, 2 * p / q⟩ (1 / (q : ℝ) ^ 2) ∉ symInterior Gamma3) := by
  obtain ⟨h1, h2⟩ := ford_mem_bandPacking k q p hq hcop
  exact ⟨⟨C1a1 hT h1, C1a2 hT h1⟩, ⟨C1a1 hT h2, C1a2 hT h2⟩⟩

end L37
