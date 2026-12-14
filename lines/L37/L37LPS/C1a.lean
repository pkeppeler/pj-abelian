import L37LPS.Packing

/-!
# C1(a): (a1) `m(C) ∈ Γ₃` and (a2) `m(C) ∉ int Γ₃`, for every circle of the band packing

Both are proved from one named input, `AnnalsThm12`: LPS Annals (arXiv 1309.3267v4) **Theorem 1.2**, stated
over our own types. It is kernel-checked in Trellis (`wpegden/superharmonic` @ 45094b2, Lean v4.33.0) as the
root theorem `BandOdometerTheorem`; L8 checks that statement (TRELLIS_CHECK.md sec. 1.2, verdict EXACT) and
builds it in CI (`lean-trellis.yml`). The two toolchains cannot meet in one build, so the link here is by
statement: `AnnalsThm12` must say what `BandOdometerTheorem` says (referee item, STATUS.md).

The proofs are the ones of `lines/L8/TrellisBridge/TrellisBridge/A2.lean` (`band_no_strictly_larger`,
`mC_add_not_mem_Gamma3`, `A2`), redone over our types; (a1) is new here.
-/

namespace L37

open Matrix GCircle

/-- **LPS Annals Thm 1.2** (arXiv 1309.3267v4). "For each circle C ∈ B, there exists an integer
superharmonic representative g_C for A_C which satisfies the periodicity condition
g_C(x + v) = g_C(x) + xᵗ A_C v + g_C(v) for all v ∈ L_C and x ∈ ℤ². Moreover, g_C is maximal in the sense
that g − g_C is bounded whenever g : ℤ² → ℤ satisfies Δg ≤ 1 and g ≥ g_C."
Here "integer superharmonic representative for A" is (1.2): `g(x) = ½ xᵗAx + o(|x|²)` and `Δg ≤ 1`, and
`L_C = {v ∈ ℤ² | A_C v ∈ ℤ²}` (1.4). -/
def AnnalsThm12 : Prop :=
  ∀ (c : ℂ) (r : ℝ), circ c r ∈ bandPacking →
    ∃ g : GaussianInt → ℤ,
      (GrowsLike (AC c r) g ∧ ∀ x, lap4 g x ≤ 1) ∧
      (∀ v : GaussianInt, (∃ a : GaussianInt, AC c r *ᵥ ![(v.re : ℝ), v.im] = ![(a.re : ℝ), a.im]) →
        ∀ x : GaussianInt, (g (x + v) : ℝ) =
          g x + ![(x.re : ℝ), x.im] ⬝ᵥ (AC c r *ᵥ ![(v.re : ℝ), v.im]) + g v) ∧
      (∀ f : GaussianInt → ℤ, (∀ x, lap4 f x ≤ 1) → (∀ x, g x ≤ f x) →
        ∃ B : ℝ, ∀ x, |((f x - g x : ℤ) : ℝ)| ≤ B)

/-- A finite box of lattice points containing `{x | nsq x < R}`. -/
private theorem box_cover (R : ℝ) : ∃ S : Finset GaussianInt, ∀ x, x ∉ S → R ≤ nsq x := by
  set N : ℕ := ⌈R⌉₊
  refine ⟨(Finset.Icc (-(N : ℤ)) N ×ˢ Finset.Icc (-(N : ℤ)) N).image
    (fun p => (⟨p.1, p.2⟩ : GaussianInt)), fun x hx => ?_⟩
  have hRN : R ≤ (N : ℝ) := Nat.le_ceil R
  have hb : ¬ ((-(N : ℤ) ≤ x.re ∧ x.re ≤ N) ∧ (-(N : ℤ) ≤ x.im ∧ x.im ≤ N)) := by
    intro hb
    exact hx (Finset.mem_image.mpr ⟨(x.re, x.im), by simpa [Finset.mem_product] using hb, rfl⟩)
  have sq_ge : ∀ t : ℤ, ¬ (-(N : ℤ) ≤ t ∧ t ≤ N) → (N : ℝ) ≤ (t : ℝ) ^ 2 := by
    intro t ht
    have : (N : ℤ) + 1 ≤ |t| := by
      rcases le_or_gt 0 t with h | h
      · rw [abs_of_nonneg h]; omega
      · rw [abs_of_neg h]; omega
    have h1 : ((N : ℝ) + 1) ≤ |(t : ℝ)| := by exact_mod_cast this
    have h3 : |(t : ℝ)| ^ 2 = (t : ℝ) ^ 2 := sq_abs _
    have h4 : ((N : ℝ) + 1) ^ 2 ≤ |(t : ℝ)| ^ 2 := pow_le_pow_left₀ (by positivity) h1 2
    nlinarith [Nat.cast_nonneg (α := ℝ) N]
  simp only [nsq]
  by_cases h1 : -(N : ℤ) ≤ x.re ∧ x.re ≤ N
  · have := sq_ge x.im (fun h2 => hb ⟨h1, h2⟩); nlinarith [sq_nonneg (x.re : ℝ)]
  · have := sq_ge x.re h1; nlinarith [sq_nonneg (x.im : ℝ)]

/-- Bridge step (`band_no_strictly_larger`): for a band circle, no `f` with `Δf ≤ 1` grows like
`q_{A_C + δI}` from below, `δ > 0`. -/
theorem no_strictly_larger (hT : AnnalsThm12) {c : ℂ} {r : ℝ} (hC : circ c r ∈ bandPacking)
    {δ : ℝ} (hδ : 0 < δ) (f : GaussianInt → ℤ) (hf : ∀ x, lap4 f x ≤ 1) :
    ¬ GrowsAtLeast (AC c r + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) f := by
  intro hgrow
  obtain ⟨g, ⟨hgq, -⟩, -, hmax⟩ := hT c r hC
  obtain ⟨R1, h1⟩ := hgrow (δ / 8) (by linarith)
  obtain ⟨R2, h2⟩ := hgq (δ / 8) (by linarith)
  set R : ℝ := max (max R1 R2) 0
  have far : ∀ x, R ≤ nsq x → δ / 4 * nsq x ≤ (f x : ℝ) - g x := by
    intro x hx
    have a1 := h1 x (le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hx)
    have a2 := (abs_le.mp (h2 x (le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hx))).2
    rw [qf_add_smul_one] at a1
    linarith
  obtain ⟨S, hS⟩ := box_cover R
  set M : ℤ := ∑ x ∈ S, |f x - g x|
  have hM0 : 0 ≤ M := Finset.sum_nonneg (fun x _ => abs_nonneg _)
  have dom : ∀ x, g x ≤ f x + M := by
    intro x
    by_cases hx : x ∈ S
    · have : |f x - g x| ≤ M :=
        Finset.single_le_sum (f := fun x => |f x - g x|) (fun x _ => abs_nonneg _) hx
      linarith [neg_abs_le (f x - g x)]
    · have h := far x (hS x hx)
      have : (0 : ℝ) ≤ δ / 4 * nsq x := by unfold nsq; positivity
      have : (g x : ℝ) ≤ f x := by linarith
      have : g x ≤ f x := by exact_mod_cast this
      linarith
  have hlapM : ∀ x, lap4 (fun y => f y + M) x ≤ 1 := by
    intro x
    have : lap4 (fun y => f y + M) x = lap4 f x := by simp only [lap4]; ring
    rw [this]; exact hf x
  obtain ⟨B0, hB0⟩ := hmax (fun y => f y + M) hlapM dom
  -- contradiction along the real axis
  set t : ℕ := ⌈R⌉₊ + 1 + ⌈4 * (|B0| + M + 1) / δ⌉₊
  let x : GaussianInt := ⟨t, 0⟩
  have hnx : nsq x = (t : ℝ) ^ 2 := by simp [nsq, x]
  have ht0 : (1 : ℝ) ≤ t := by
    have : 1 ≤ t := by omega
    exact_mod_cast this
  have ht1 : R ≤ (t : ℝ) := by
    have : ⌈R⌉₊ ≤ t := by omega
    exact le_trans (Nat.le_ceil R) (by exact_mod_cast this)
  have ht2 : 4 * (|B0| + M + 1) / δ ≤ t := by
    have : ⌈4 * (|B0| + M + 1) / δ⌉₊ ≤ t := by omega
    exact le_trans (Nat.le_ceil _) (by exact_mod_cast this)
  have hRt : R ≤ nsq x := by rw [hnx]; nlinarith
  have hfar := far x hRt
  rw [hnx] at hfar
  have hbd := (abs_le.mp (hB0 x)).2
  push_cast at hbd
  have hMr : (0 : ℝ) ≤ M := by exact_mod_cast hM0
  have hdt : |B0| + M + 1 ≤ δ / 4 * t := by
    have := (div_le_iff₀ hδ).mp ht2
    linarith
  have htt : (t : ℝ) ≤ (t : ℝ) ^ 2 := by nlinarith
  nlinarith [le_abs_self B0]

/-- **C1(a)(a1)**: for every circle `C` of the band packing, `m(C) ∈ Γ₃`. -/
theorem C1a1 (hT : AnnalsThm12) {c : ℂ} {r : ℝ} (hC : circ c r ∈ bandPacking) :
    mC c r ∈ Gamma3 := by
  obtain ⟨g, ⟨hgq, hlap⟩, -, -⟩ := hT c r hC
  refine ⟨mC_isSymm c r, fun x => g x + eShift x, fun x => ?_, fun ε hε => ?_⟩
  · have : lap4 (fun x => g x + eShift x) x = lap4 g x + lap4 eShift x := by
      simp only [lap4]; ring
    rw [this, lap4_eShift]; linarith [hlap x]
  · obtain ⟨R, hR⟩ := hgq (ε / 2) (by linarith)
    refine ⟨max R (4 / ε ^ 2), fun x hx => ?_⟩
    have hx1 := (abs_le.mp (hR x (le_trans (le_max_left _ _) hx))).1
    have hx2 : 4 / ε ^ 2 ≤ nsq x := le_trans (le_max_right _ _) hx
    have hq : qf (mC c r) x = qf (AC c r) x + 1 / 2 * nsq x := by
      have e1 : mC c r = AC c r + (1 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
        simp [mC]
      rw [e1, qf_add_smul_one]
    rw [hq]
    push_cast
    rw [eShift_real]
    have ab : ∀ t : ℝ, t ≤ ε / 4 * t ^ 2 + 1 / ε := by
      intro t
      have : 0 ≤ ε / 4 * (t - 2 / ε) ^ 2 := by positivity
      have e : ε / 4 * (t - 2 / ε) ^ 2 = ε / 4 * t ^ 2 - t + 1 / ε := by field_simp; ring
      linarith
    have a1 := ab (x.re : ℝ)
    have a2 := ab (x.im : ℝ)
    have hεn : 1 / ε ≤ ε / 4 * nsq x := by
      have := mul_le_mul_of_nonneg_left hx2 (by linarith : (0 : ℝ) ≤ ε / 4)
      calc 1 / ε = ε / 4 * (4 / ε ^ 2) := by field_simp
        _ ≤ _ := this
    simp only [nsq] at *
    nlinarith

/-- The δ form of (a2): `m(C) + δI ∉ Γ₃` for `δ > 0`. -/
theorem mC_add_not_mem_Gamma3 (hT : AnnalsThm12) {c : ℂ} {r : ℝ} (hC : circ c r ∈ bandPacking)
    {δ : ℝ} (hδ : 0 < δ) : mC c r + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∉ Gamma3 := by
  rintro ⟨-, w, hw, hgrow⟩
  apply no_strictly_larger hT hC hδ (fun x => w x - eShift x)
  · intro x
    have : lap4 (fun x => w x - eShift x) x = lap4 w x - lap4 eShift x := by
      simp only [lap4]; ring
    rw [this, lap4_eShift]; linarith [hw x]
  · intro ε hε
    obtain ⟨R, hR⟩ := hgrow (ε / 2) (by linarith)
    refine ⟨max R (4 / ε ^ 2), fun x hx => ?_⟩
    have hx1 := hR x (le_trans (le_max_left _ _) hx)
    have hx2 : 4 / ε ^ 2 ≤ nsq x := le_trans (le_max_right _ _) hx
    have hq : qf (mC c r + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x =
        qf (AC c r + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) x + 1 / 2 * nsq x := by
      have e1 : mC c r + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ) =
          (AC c r + δ • (1 : Matrix (Fin 2) (Fin 2) ℝ)) + (1 : ℝ) • 1 := by
        simp only [mC, one_smul]; abel
      rw [e1, qf_add_smul_one]
    rw [hq] at hx1
    push_cast
    rw [eShift_real]
    have ab : ∀ t : ℝ, -t ≤ ε / 4 * t ^ 2 + 1 / ε := by
      intro t
      have : 0 ≤ ε / 4 * (t + 2 / ε) ^ 2 := by positivity
      have e : ε / 4 * (t + 2 / ε) ^ 2 = ε / 4 * t ^ 2 + t + 1 / ε := by field_simp; ring
      linarith
    have a1 := ab (x.re : ℝ)
    have a2 := ab (x.im : ℝ)
    have hεn : 1 / ε ≤ ε / 4 * nsq x := by
      have := mul_le_mul_of_nonneg_left hx2 (by linarith : (0 : ℝ) ≤ ε / 4)
      calc 1 / ε = ε / 4 * (4 / ε ^ 2) := by field_simp
        _ ≤ _ := this
    simp only [nsq] at *
    nlinarith

/-- **C1(a)(a2)**: for every circle `C` of the band packing, `m(C)` is not in the interior of `Γ₃`
(relative to the symmetric matrices). -/
theorem C1a2 (hT : AnnalsThm12) {c : ℂ} {r : ℝ} (hC : circ c r ∈ bandPacking) :
    mC c r ∉ symInterior Gamma3 := by
  rintro ⟨-, U, hU, hm, hsub⟩
  have hcont : Continuous (fun t : ℝ => mC c r + t • (1 : Matrix (Fin 2) (Fin 2) ℝ)) :=
    continuous_const.add (continuous_id.smul continuous_const)
  have hpre : (fun t : ℝ => mC c r + t • (1 : Matrix (Fin 2) (Fin 2) ℝ)) ⁻¹' U ∈ nhds (0 : ℝ) := by
    apply hcont.continuousAt.preimage_mem_nhds
    simpa using hU.mem_nhds hm
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.mp hpre
  have hmem : mC c r + (ε / 2) • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∈ U := by
    apply hball
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos (by linarith)]
    linarith
  apply mC_add_not_mem_Gamma3 hT hC (half_pos hε)
  exact hsub _ hmem ((mC_isSymm c r).add (Matrix.isSymm_one.smul _))

end L37
