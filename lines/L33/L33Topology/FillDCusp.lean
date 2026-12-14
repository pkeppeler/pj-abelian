import L33Topology.FillD
import L33Topology.ChainC1

/-!
# `hfillD` in the Y-side parent-cusp pattern (lines/L10/NOTES.md sec. 11.4 l. 947-958)

Q crosses 1: a's two arcs at `z = z_am` share the ray `ρ_a`. `α₁(a) = E0` (a's fill arc) and `α₂(a) = E1` (a's chain
arc) lie in opposite open half-planes of `l_a` near `z` (`s₁`, `s₂`; N l. 949-951, our argument). `α₁(a)` is on the fill's
side, i.e. on the side of `ρ_m`. m is smooth: A1 = E6 leaves along `-ρ_m`, A3 = E8 along `ρ_m`.

Same route as the child-cusp case (`L33.LemmaT.hfillD_of_corner`): `E1` is outside `D` (`relint_E1_outside_D`, valid in
every pattern). `D`'s corner at `z` has the rays `ρ_a` (E0) and `-ρ_m` (A1). The sector containing `ρ_m` is the reflex
one, and E1 lies near `z` in the other one, so the reflex sector is the inside of `D` near `z`. Here `E1` is tangent to
`ρ_a`, a boundary ray of that sector, so the windows are the cusp windows: E0 in `(β_a, β_a + α)` on its side, E1 in
`(β_a - α, β_a)` on the other.

* `L33.window_sym`, `window_left`, `window_right`: angular windows from C¹ data (and a half-plane condition).
* `L33.exists_win2_gen`: `Win2` data with arbitrary windows.
* `L33.Win2.ray_of_point`: a point of `F₁` in gap 1 forces gap 0 into `F₀`.
* `L33.corner_cusp`: the cusp corner in cross-product form, either orientation.
* `L33.LemmaT.hfillD_cusp_of_corner`, `hfillD_cusp_cone`: `hfillD` in the parent-cusp pattern.
-/

open Set Function Complex TauCeti

namespace L33

section windows

variable {a b : ℂ} (c : Path a b) (v : ℂ) {β α : ℝ}

theorem radial_full (hinj : Injective c) (hv0 : v ≠ 0) (hC1 : C1Start c v) (hα : 0 < α) :
    ∃ r > 0, (∀ z ∈ range c, z ≠ a → ‖z - a‖ < r → |arg ((z - a) / v)| < α) ∧
      (∀ ρ ∈ Ioo 0 r, ∃ z ∈ range c, ‖z - a‖ = ρ) ∧
      (∀ z ∈ range c, ∀ z' ∈ range c, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z') := by
  obtain ⟨γ', δ, hδ, h0, hd0, hd, hc⟩ := hC1
  rw [← h0] at hd0
  have h := radial_control hinj hδ hd0 hd hc (by rw [h0]; exact hv0) hα
  rwa [h0] at h

theorem window_sym (hinj : Injective c) (hv0 : v ≠ 0) (hC1 : C1Start c v)
    (e : v = ‖v‖ * exp (β * I)) (hα : 0 < α) :
    ∃ r > 0, ∀ z ∈ range c, z ≠ a → ‖z - a‖ < r →
      ∃ θ ∈ Ioo (β - α) (β + α), z = polar a ‖z - a‖ θ := by
  obtain ⟨r, hr, hw, -, -⟩ := radial_full c v hinj hv0 hC1 hα
  refine ⟨r, hr, fun z hz hza hzr => ?_⟩
  have h := hw z hz hza hzr
  exact ⟨_, ⟨by linarith [(abs_lt.mp h).1], by linarith [(abs_lt.mp h).2]⟩, eq_polar_of_dir e hv0⟩

theorem window_left (hinj : Injective c) (hv0 : v ≠ 0) (hC1 : C1Start c v)
    (e : v = ‖v‖ * exp (β * I)) (hα : 0 < α)
    (s : ∃ ρ > 0, ∀ z ∈ range c, z ≠ a → ‖z - a‖ < ρ → 0 < ((z - a) / v).im) :
    ∃ r > 0, ∀ z ∈ range c, z ≠ a → ‖z - a‖ < r →
      ∃ θ ∈ Ioo β (β + α), z = polar a ‖z - a‖ θ := by
  obtain ⟨r, hr, hw, -, -⟩ := radial_full c v hinj hv0 hC1 hα
  obtain ⟨ρ, hρ, hs⟩ := s
  refine ⟨min r ρ, lt_min hr hρ, fun z hz hza hzr => ?_⟩
  have h := hw z hz hza (lt_of_lt_of_le hzr (min_le_left _ _))
  have hpos := arg_pos_of_im_pos (hs z hz hza (lt_of_lt_of_le hzr (min_le_right _ _)))
  exact ⟨_, ⟨by linarith, by linarith [(abs_lt.mp h).2]⟩, eq_polar_of_dir e hv0⟩

theorem window_right (hinj : Injective c) (hv0 : v ≠ 0) (hC1 : C1Start c v)
    (e : v = ‖v‖ * exp (β * I)) (hα : 0 < α)
    (s : ∃ ρ > 0, ∀ z ∈ range c, z ≠ a → ‖z - a‖ < ρ → ((z - a) / v).im < 0) :
    ∃ r > 0, ∀ z ∈ range c, z ≠ a → ‖z - a‖ < r →
      ∃ θ ∈ Ioo (β - α) β, z = polar a ‖z - a‖ θ := by
  obtain ⟨r, hr, hw, -, -⟩ := radial_full c v hinj hv0 hC1 hα
  obtain ⟨ρ, hρ, hs⟩ := s
  refine ⟨min r ρ, lt_min hr hρ, fun z hz hza hzr => ?_⟩
  have h := hw z hz hza (lt_of_lt_of_le hzr (min_le_left _ _))
  have hneg := arg_neg_iff.mpr (hs z hz hza (lt_of_lt_of_le hzr (min_le_right _ _)))
  exact ⟨_, ⟨by linarith [(abs_lt.mp h).1], by linarith⟩, eq_polar_of_dir e hv0⟩

end windows

/-- `Win2` data with arbitrary windows. -/
theorem exists_win2_gen {a b₀ b₁ : ℂ} (c₀ : Path a b₀) (c₁ : Path a b₁) (v₀ v₁ : ℂ) (β₀ : ℝ)
    (F₀ F₁ : Set ℂ) (h₀ : Injective c₀) (h₁ : Injective c₁) (n₀ : v₀ ≠ 0) (n₁ : v₁ ≠ 0)
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) (e₀ : v₀ = ‖v₀‖ * exp (β₀ * I))
    {α : ℝ} (hα : 0 < α) (hα1 : α < 1) {lo₀ hi₀ lo₁ hi₁ : ℝ}
    (hw₀ : ∃ r > 0, ∀ z ∈ range c₀, z ≠ a → ‖z - a‖ < r →
      ∃ θ ∈ Ioo lo₀ hi₀, z = polar a ‖z - a‖ θ)
    (hw₁ : ∃ r > 0, ∀ z ∈ range c₁, z ≠ a → ‖z - a‖ < r →
      ∃ θ ∈ Ioo lo₁ hi₁, z = polar a ‖z - a‖ θ)
    (o01 : hi₀ ≤ lo₁) (o10 : hi₁ ≤ lo₀ + 2 * Real.pi)
    (g1 : β₀ + 2 * α ≤ lo₁) (g2 : hi₁ - 2 * Real.pi ≤ β₀ - 2 * α)
    (open₀ : IsOpen F₀) (open₁ : IsOpen F₁) (disj : Disjoint F₀ F₁)
    (miss₀ : Disjoint (F₀ ∪ F₁) (range c₀)) (miss₁ : Disjoint (F₀ ∪ F₁) (range c₁))
    (cover : ∃ ρ > 0, ∀ z, ‖z - a‖ < ρ → z ∉ range c₀ → z ∉ range c₁ → z ∈ F₀ ∨ z ∈ F₁)
    (adj : ∀ x ∈ range c₀, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁) :
    ∃ D : Win2 a, D.lo₀ = lo₀ ∧ D.hi₀ = hi₀ ∧ D.lo₁ = lo₁ ∧ D.hi₁ = hi₁ ∧
      D.F₀ = F₀ ∧ D.F₁ = F₁ := by
  have hπ := Real.pi_gt_three
  obtain ⟨r₀, hr₀, w₀, x₀, u₀⟩ := radial_full c₀ v₀ h₀ n₀ d₀ hα
  obtain ⟨r₁, hr₁, -, x₁, u₁⟩ := radial_full c₁ v₁ h₁ n₁ d₁ hα
  obtain ⟨ρ₀, hρ₀, hw₀⟩ := hw₀
  obtain ⟨ρ₁, hρ₁, hw₁⟩ := hw₁
  obtain ⟨ρc, hρc, cover⟩ := cover
  set R := min (min r₀ r₁) (min (min ρ₀ ρ₁) ρc)
  have hR0 : R ≤ r₀ := (min_le_left _ _).trans (min_le_left _ _)
  have hR1 : R ≤ r₁ := (min_le_left _ _).trans (min_le_right _ _)
  have hRw0 : R ≤ ρ₀ := (min_le_right _ _).trans ((min_le_left _ _).trans (min_le_left _ _))
  have hRw1 : R ≤ ρ₁ := (min_le_right _ _).trans ((min_le_left _ _).trans (min_le_right _ _))
  have hRc : R ≤ ρc := (min_le_right _ _).trans (min_le_right _ _)
  have hRpos : 0 < R := lt_min (lt_min hr₀ hr₁) (lt_min (lt_min hρ₀ hρ₁) hρc)
  refine ⟨{
    C₀ := range c₀, C₁ := range c₁, lo₀ := lo₀, hi₀ := hi₀, lo₁ := lo₁, hi₁ := hi₁,
    r := R, F₀ := F₀, F₁ := F₁, hr := hRpos, o01 := o01, o10 := o10,
    win₀ := fun z hz hza hzr => hw₀ z hz hza (lt_of_lt_of_le hzr hRw0),
    win₁ := fun z hz hza hzr => hw₁ z hz hza (lt_of_lt_of_le hzr hRw1),
    ex₀ := fun ρ hρ => x₀ ρ ⟨hρ.1, lt_of_lt_of_le hρ.2 hR0⟩,
    ex₁ := fun ρ hρ => x₁ ρ ⟨hρ.1, lt_of_lt_of_le hρ.2 hR1⟩,
    uniq₀ := fun z hz z' hz' hzr => u₀ z hz z' hz' (lt_of_lt_of_le hzr hR0),
    uniq₁ := fun z hz z' hz' hzr => u₁ z hz z' hz' (lt_of_lt_of_le hzr hR1),
    open₀ := open₀, open₁ := open₁, disj := disj, miss₀ := miss₀, miss₁ := miss₁,
    cover := fun z hz => cover z (lt_of_lt_of_le hz hRc),
    adj := fun x hx hxa _ => adj x hx hxa, loc := fun x hx hxa hxr => ?_ },
    rfl, rfl, rfl, rfl, rfl, rfl⟩
  have hwx := w₀ x hx hxa (lt_of_lt_of_le hxr hR0)
  obtain ⟨ε, hε, h⟩ := loc_helper hxa hxr n₀ hα hwx (by linarith) isOpen_univ (mem_univ x)
  refine ⟨ε, hε, fun y hy => ?_⟩
  obtain ⟨hya, hyr, hd, -⟩ := h y hy
  exact ⟨hya, hyr, _, ⟨by linarith [(abs_lt.mp hd).1, (abs_lt.mp hwx).1],
    by linarith [(abs_lt.mp hd).2, (abs_lt.mp hwx).2]⟩, eq_polar_of_dir e₀ n₀⟩

/-- A point of `F₁` at an angle in gap 1 forces the rays of gap 0 into `F₀`. -/
theorem Win2.ray_of_point {a : ℂ} (D : Win2 a) {φ θ ρ : ℝ} (hφ : φ ∈ Icc D.hi₀ D.lo₁)
    (hθ : θ ∈ Icc D.hi₁ (D.lo₀ + 2 * Real.pi)) (hρ : ρ ∈ Ioo 0 D.r) (hx : polar a ρ θ ∈ D.F₁) :
    D.ray φ ⊆ D.F₀ := by
  rcases D.sides hφ hθ with ⟨k0, -⟩ | ⟨-, k1⟩
  · exact k0
  · exact absurd hx (D.disj.notMem_of_mem_left (k1 ⟨ρ, hρ, rfl⟩))

theorem im_div_eq_cross (z v : ℂ) : (z / v).im = cross v z / Complex.normSq v := by
  rw [Complex.div_im, cross]; ring

theorem neg_dir {v : ℂ} {θ : ℝ} (h : v = ‖v‖ * exp (θ * I)) {k : ℝ} (hk : 0 < k) :
    -((k : ℂ) * v) = ‖-((k : ℂ) * v)‖ * exp ((θ + Real.pi : ℝ) * I) := by
  have hn : ‖-((k : ℂ) * v)‖ = k * ‖v‖ := by
    rw [norm_neg, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hk]
  rw [hn]
  conv_lhs => rw [h]
  rw [show ((θ + Real.pi : ℝ) : ℂ) * I = (θ : ℂ) * I + Real.pi * I by push_cast; ring, exp_add,
    Complex.exp_pi_mul_I]
  push_cast; ring

theorem pos_dir {v : ℂ} {θ : ℝ} (h : v = ‖v‖ * exp (θ * I)) {k : ℝ} (hk : 0 < k) :
    (k : ℂ) * v = ‖(k : ℂ) * v‖ * exp (θ * I) := by
  have hn : ‖(k : ℂ) * v‖ = k * ‖v‖ := by
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hk]
  rw [hn]
  conv_lhs => rw [h]
  push_cast; ring

theorem dir_add_two_pi {v : ℂ} {θ : ℝ} (h : v = ‖v‖ * exp (θ * I)) :
    v = ‖v‖ * exp ((θ + 2 * Real.pi : ℝ) * I) := by
  conv_lhs => rw [h]
  rw [show ((θ + 2 * Real.pi : ℝ) : ℂ) * I = (θ : ℂ) * I + 2 * Real.pi * I by push_cast; ring,
    exp_add, Complex.exp_two_pi_mul_I, mul_one]

/-- **The cusp corner, cross-product form.** At `a`: `cE` (tangent `va`) and `c₂` (tangent `kc va`) share the ray of
`va` and lie near `a` on opposite sides of it, `cE` on the side of `vm` (`sE`, `s₂`; the sign is measured against
`cross va vm`, so either orientation). `cA` has tangent `-(kA vm)`. Faces `F₀, F₁` as in `two_arc_sectors` for
`cE, cA`, and `c₂` lies near `a` in `F₁`. Then every direction `p va + q vm` (`p, q > 0`) points into `F₀` near `a`. -/
theorem corner_cusp {a bE bA b₂ : ℂ} {cE : Path a bE} {cA : Path a bA} {c₂ : Path a b₂}
    {va vm : ℂ} {F₀ F₁ : Set ℂ} {kA kc : ℝ} (hkA : 0 < kA) (hkc : 0 < kc)
    (iE : Injective cE) (iA : Injective cA) (i₂ : Injective c₂)
    (dE : C1Start cE va) (dA : C1Start cA (-(kA * vm))) (d₂ : C1Start c₂ (kc * va))
    (hcr : cross va vm ≠ 0)
    (sE : ∃ ρ > 0, ∀ x ∈ range cE, x ≠ a → ‖x - a‖ < ρ → 0 < cross va (x - a) * cross va vm)
    (s₂ : ∃ ρ > 0, ∀ x ∈ range c₂, x ≠ a → ‖x - a‖ < ρ → cross va (x - a) * cross va vm < 0)
    (open₀ : IsOpen F₀) (open₁ : IsOpen F₁) (disj : Disjoint F₀ F₁)
    (missE : Disjoint (F₀ ∪ F₁) (range cE)) (missA : Disjoint (F₀ ∪ F₁) (range cA))
    (cover : ∃ ρ > 0, ∀ z, ‖z - a‖ < ρ → z ∉ range cE → z ∉ range cA → z ∈ F₀ ∨ z ∈ F₁)
    (adjE : ∀ x ∈ range cE, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁)
    (adjA : ∀ x ∈ range cA, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁)
    (side₂ : ∃ ρ > 0, ∀ x ∈ range c₂, x ≠ a → ‖x - a‖ < ρ → x ∈ F₁)
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    ∃ r > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) r, a + (t : ℂ) * (p * va + q * vm) ∈ F₀ := by
  have hπ := Real.pi_gt_three
  have nE : va ≠ 0 := by rintro rfl; simp [cross] at hcr
  have nm : vm ≠ 0 := by rintro rfl; simp [cross] at hcr
  set d := (p : ℂ) * va + (q : ℂ) * vm
  have cd₀ : cross va d = q * cross va vm := by
    simp only [d]; rw [cross_add_right, cross_ofReal_mul_right, cross_ofReal_mul_right, cross_self]
    ring
  have cd₁ : cross d vm = p * cross va vm := by
    simp only [d]; rw [cross_add_left, cross_ofReal_mul_left, cross_ofReal_mul_left, cross_self]
    ring
  have nd : d ≠ 0 := by
    intro h; rw [h] at cd₀; simp [cross] at cd₀
    rcases cd₀ with h' | h'
    · linarith
    · exact hcr h'
  set βa := arg va
  have ea : va = ‖va‖ * exp (βa * I) := (norm_mul_exp_arg_mul_I va).symm
  set M := arg (vm / va)
  set A := arg (d / va)
  have em : vm = ‖vm‖ * exp ((βa + M : ℝ) * I) := dir_angle ea nE
  have ed : d = ‖d‖ * exp ((βa + A : ℝ) * I) := dir_angle ea nE
  have pa : 0 < ‖va‖ := norm_pos_iff.mpr nE
  have pm : 0 < ‖vm‖ := norm_pos_iff.mpr nm
  have pd : 0 < ‖d‖ := norm_pos_iff.mpr nd
  have cM : cross va vm = ‖va‖ * ‖vm‖ * Real.sin M := by
    have := cross_polar (a := 0) ea ‖vm‖ (βa + M)
    rw [polar_zero, polar_zero_eq em] at this
    rw [this, show βa + M - βa = M by ring]
  have cAd : cross va d = ‖va‖ * ‖d‖ * Real.sin A := by
    have := cross_polar (a := 0) ea ‖d‖ (βa + A)
    rw [polar_zero, polar_zero_eq ed] at this
    rw [this, show βa + A - βa = A by ring]
  have cMA : cross d vm = ‖vm‖ * ‖d‖ * Real.sin (M - A) := by
    have := polar_cross (a := 0) em ‖d‖ (βa + A)
    rw [polar_zero, polar_zero_eq ed] at this
    rw [this, show βa + M - (βa + A) = M - A by ring]
  have hMπ : M ≤ Real.pi := arg_le_pi _
  have hMm : -Real.pi < M := neg_pi_lt_arg _
  have hAπ : A ≤ Real.pi := arg_le_pi _
  have hAm : -Real.pi < A := neg_pi_lt_arg _
  -- half-plane conditions in `im` form
  have imv : ∀ x : ℂ, ((x - a) / va).im = cross va (x - a) / Complex.normSq va :=
    fun x => im_div_eq_cross _ _
  have imkv : ∀ x : ℂ, ((x - a) / ((kc : ℂ) * va)).im =
      kc * cross va (x - a) / Complex.normSq ((kc : ℂ) * va) := fun x => by
    rw [im_div_eq_cross, cross_ofReal_mul_left]
  have nsa : 0 < Complex.normSq va := Complex.normSq_pos.mpr nE
  have nska : 0 < Complex.normSq ((kc : ℂ) * va) :=
    Complex.normSq_pos.mpr (mul_ne_zero (by exact_mod_cast hkc.ne') nE)
  have e₂ := pos_dir ea hkc
  have eA := neg_dir em hkA
  have nA : -((kA : ℂ) * vm) ≠ 0 := neg_ne_zero.mpr (mul_ne_zero (by exact_mod_cast hkA.ne') nm)
  have n₂ : (kc : ℂ) * va ≠ 0 := mul_ne_zero (by exact_mod_cast hkc.ne') nE
  obtain ⟨ρE, hρE, sE⟩ := sE
  obtain ⟨ρ₂, hρ₂, s₂⟩ := s₂
  obtain ⟨ρs, hρs, side₂⟩ := side₂
  rcases lt_or_gt_of_ne hcr with hneg | hpos
  · ------------------------------------------------------------------ orientation B
    have sM : Real.sin M < 0 := by
      rw [cM] at hneg; by_contra h; push Not at h; nlinarith [mul_nonneg (mul_nonneg pa.le pm.le) h]
    have hM0 : M < 0 := by
      by_contra h; push Not at h
      exact absurd (Real.sin_nonneg_of_nonneg_of_le_pi h hMπ) (not_le.mpr sM)
    have sA : Real.sin A < 0 := by
      have h1 : cross va d < 0 := by rw [cd₀]; nlinarith
      rw [cAd] at h1; by_contra h; push Not at h; nlinarith [mul_nonneg (mul_nonneg pa.le pd.le) h]
    have hA0 : A < 0 := by
      by_contra h; push Not at h
      exact absurd (Real.sin_nonneg_of_nonneg_of_le_pi h hAπ) (not_le.mpr sA)
    have sMA : Real.sin (M - A) < 0 := by
      have h1 : cross d vm < 0 := by rw [cd₁]; nlinarith
      rw [cMA] at h1; by_contra h; push Not at h; nlinarith [mul_nonneg (mul_nonneg pm.le pd.le) h]
    have hMA : M < A := by
      by_contra h; push Not at h
      exact absurd (Real.sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith)) (not_le.mpr sMA)
    -- arc 0 = cA at `β₀ = βa + M + π`, arc 1 = cE at `β₁ = βa + 2π` (window on the right)
    set β₀ := βa + M + Real.pi
    set β₁ := βa + 2 * Real.pi
    set φ := βa + A + 2 * Real.pi
    set m := min (min (φ - β₀) (β₁ - φ)) (min (β₁ - β₀) (β₀ + 2 * Real.pi - β₁))
    have hm : 0 < m := lt_min (lt_min (by simp only [φ, β₀]; linarith) (by simp only [φ, β₁]; linarith))
      (lt_min (by simp only [β₀, β₁]; linarith) (by simp only [β₀, β₁]; linarith))
    have m1 : m ≤ φ - β₀ := (min_le_left _ _).trans (min_le_left _ _)
    have m2 : m ≤ β₁ - φ := (min_le_left _ _).trans (min_le_right _ _)
    have m3 : m ≤ β₁ - β₀ := (min_le_right _ _).trans (min_le_left _ _)
    have m4 : m ≤ β₀ + 2 * Real.pi - β₁ := (min_le_right _ _).trans (min_le_right _ _)
    set α := min (m / 4) (1 / 2)
    have hα : 0 < α := lt_min (by positivity) (by norm_num)
    have hle : α ≤ m / 4 := min_le_left _ _
    have hα1 : α < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
    have eA' : -((kA : ℂ) * vm) = ‖-((kA : ℂ) * vm)‖ * exp (β₀ * I) := by
      simpa [β₀, add_assoc] using eA
    have ea' : va = ‖va‖ * exp (β₁ * I) := dir_add_two_pi ea
    have e₂' : (kc : ℂ) * va = ‖(kc : ℂ) * va‖ * exp (β₁ * I) := dir_add_two_pi e₂
    have wA := window_sym cA _ iA nA dA eA' hα
    have wE := window_right cE va iE nE dE ea' hα ⟨ρE, hρE, fun x hx hxa hxr => by
      rw [imv]; have h := sE x hx hxa hxr
      have hn : cross va (x - a) < 0 := by
        by_contra h'; push Not at h'
        exact absurd h (not_lt.mpr (mul_nonpos_of_nonneg_of_nonpos h' hneg.le))
      exact div_neg_of_neg_of_pos hn nsa⟩
    obtain ⟨D, hlo₀, hhi₀, hlo₁, hhi₁, hF₀, hF₁⟩ := exists_win2_gen cA cE _ va β₀ F₀ F₁ iA iE nA nE
      dA dE eA' hα hα1 wA wE (by linarith) (by linarith) (by linarith) (by linarith)
      open₀ open₁ disj missA missE
      (by obtain ⟨ρ, hρ, h⟩ := cover; exact ⟨ρ, hρ, fun z hz hA hE => h z hz hE hA⟩) adjA
    have tφ : φ ∈ Icc D.hi₀ D.lo₁ := by rw [hhi₀, hlo₁]; constructor <;> linarith
    -- a point of c₂ near `a`, at an angle in `(β₁, β₁ + α)`
    have w₂ := window_left c₂ ((kc : ℂ) * va) i₂ n₂ d₂ e₂' hα ⟨ρ₂, hρ₂, fun x hx hxa hxr => by
      rw [imkv]; have h := s₂ x hx hxa hxr
      have hp' : 0 < cross va (x - a) := by
        by_contra h'; push Not at h'
        exact absurd h (not_lt.mpr (mul_nonneg_of_nonpos_of_nonpos h' hneg.le))
      exact div_pos (mul_pos hkc hp') nska⟩
    obtain ⟨r₂, hr₂, w₂⟩ := w₂
    obtain ⟨rr, hrr, -, x₂, -⟩ := radial_full c₂ _ i₂ n₂ d₂ hα
    have hDr := D.hr
    set ρ' := min (min D.r r₂) (min rr ρs) / 2
    have hlt : ρ' < min (min D.r r₂) (min rr ρs) := by
      have := lt_min (lt_min hDr hr₂) (lt_min hrr hρs); simp only [ρ']; linarith
    have hρ'0 : 0 < ρ' := by have := lt_min (lt_min hDr hr₂) (lt_min hrr hρs); positivity
    have l1 : ρ' < D.r := hlt.trans_le ((min_le_left _ _).trans (min_le_left _ _))
    have l2 : ρ' < r₂ := hlt.trans_le ((min_le_left _ _).trans (min_le_right _ _))
    have l3 : ρ' < rr := hlt.trans_le ((min_le_right _ _).trans (min_le_left _ _))
    have l4 : ρ' < ρs := hlt.trans_le ((min_le_right _ _).trans (min_le_right _ _))
    obtain ⟨x, hx, hxn⟩ := x₂ ρ' ⟨hρ'0, l3⟩
    have hxa : x ≠ a := by intro h; rw [h, sub_self, norm_zero] at hxn; linarith
    obtain ⟨θ, hθ, hxp⟩ := w₂ x hx hxa (by rw [hxn]; exact l2)
    rw [hxn] at hxp
    have hxF := side₂ x hx hxa (by rw [hxn]; exact l4)
    rw [hxp, ← hF₁] at hxF
    have hray := D.ray_of_point tφ (by rw [hhi₁, hlo₀]; constructor <;> linarith [hθ.1, hθ.2])
      ⟨hρ'0, l1⟩ hxF
    refine ⟨D.r / ‖d‖, by positivity, fun t ht => ?_⟩
    have ht' : t * ‖d‖ ∈ Ioo 0 D.r := ⟨by nlinarith [ht.1], by
      have := ht.2; rwa [lt_div_iff₀ pd] at this⟩
    have := hray ⟨t * ‖d‖, ht', rfl⟩
    have key : polar a (t * ‖d‖) φ = a + (t : ℂ) * d := by
      rw [show φ = (βa + A) + 2 * Real.pi from rfl, SectorData.polar_add_two_pi,
        ← polar_scale a ed t]
    rw [hF₀] at this
    simpa only [key] using this
  · ------------------------------------------------------------------ orientation A
    have sM : 0 < Real.sin M := by
      rw [cM] at hpos; exact pos_of_mul_pos_right hpos (by positivity)
    have hM0 : 0 < M := sin_pos_angle hMm sM
    have hMπ' : M < Real.pi := lt_of_le_of_ne hMπ
      (by intro h; rw [h, Real.sin_pi] at sM; exact lt_irrefl 0 sM)
    have sA : 0 < Real.sin A := by
      have h1 : 0 < cross va d := by rw [cd₀]; positivity
      rw [cAd] at h1; exact pos_of_mul_pos_right h1 (by positivity)
    have hA0 : 0 < A := sin_pos_angle hAm sA
    have sMA : 0 < Real.sin (M - A) := by
      have h1 : 0 < cross d vm := by rw [cd₁]; positivity
      rw [cMA] at h1; exact pos_of_mul_pos_right h1 (by positivity)
    have hMA : A < M := by
      have := sin_pos_angle (by linarith) sMA; linarith
    -- arc 0 = cE at `βa` (window on the left), arc 1 = cA at `β₁ = βa + M + π`
    set β₁ := βa + M + Real.pi
    set φ := βa + A
    set m := min (min (φ - βa) (β₁ - φ)) (min (β₁ - βa) (βa + 2 * Real.pi - β₁))
    have hm : 0 < m := lt_min (lt_min (by simp only [φ]; linarith) (by simp only [φ, β₁]; linarith))
      (lt_min (by simp only [β₁]; linarith) (by simp only [β₁]; linarith))
    have m1 : m ≤ φ - βa := (min_le_left _ _).trans (min_le_left _ _)
    have m2 : m ≤ β₁ - φ := (min_le_left _ _).trans (min_le_right _ _)
    have m3 : m ≤ β₁ - βa := (min_le_right _ _).trans (min_le_left _ _)
    have m4 : m ≤ βa + 2 * Real.pi - β₁ := (min_le_right _ _).trans (min_le_right _ _)
    set α := min (m / 4) (1 / 2)
    have hα : 0 < α := lt_min (by positivity) (by norm_num)
    have hle : α ≤ m / 4 := min_le_left _ _
    have hα1 : α < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
    have eA' : -((kA : ℂ) * vm) = ‖-((kA : ℂ) * vm)‖ * exp (β₁ * I) := by
      simpa [β₁, add_assoc] using eA
    have wE := window_left cE va iE nE dE ea hα ⟨ρE, hρE, fun x hx hxa hxr => by
      rw [imv]; have h := sE x hx hxa hxr
      exact div_pos (pos_of_mul_pos_left h hpos.le) nsa⟩
    have wA := window_sym cA _ iA nA dA eA' hα
    obtain ⟨D, hlo₀, hhi₀, hlo₁, hhi₁, hF₀, hF₁⟩ := exists_win2_gen cE cA va _ βa F₀ F₁ iE iA nE nA
      dE dA ea hα hα1 wE wA (by linarith) (by linarith) (by linarith) (by linarith)
      open₀ open₁ disj missE missA cover adjE
    have tφ : φ ∈ Icc D.hi₀ D.lo₁ := by rw [hhi₀, hlo₁]; constructor <;> linarith
    have w₂ := window_right c₂ ((kc : ℂ) * va) i₂ n₂ d₂ e₂ hα ⟨ρ₂, hρ₂, fun x hx hxa hxr => by
      rw [imkv]; have h := s₂ x hx hxa hxr
      have hn : cross va (x - a) < 0 := by
        by_contra h'; push Not at h'; exact absurd h (not_lt.mpr (mul_nonneg h' hpos.le))
      exact div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hkc hn) nska⟩
    obtain ⟨r₂, hr₂, w₂⟩ := w₂
    obtain ⟨rr, hrr, -, x₂, -⟩ := radial_full c₂ _ i₂ n₂ d₂ hα
    have hDr := D.hr
    set ρ' := min (min D.r r₂) (min rr ρs) / 2
    have hlt : ρ' < min (min D.r r₂) (min rr ρs) := by
      have := lt_min (lt_min hDr hr₂) (lt_min hrr hρs); simp only [ρ']; linarith
    have hρ'0 : 0 < ρ' := by have := lt_min (lt_min hDr hr₂) (lt_min hrr hρs); positivity
    have l1 : ρ' < D.r := hlt.trans_le ((min_le_left _ _).trans (min_le_left _ _))
    have l2 : ρ' < r₂ := hlt.trans_le ((min_le_left _ _).trans (min_le_right _ _))
    have l3 : ρ' < rr := hlt.trans_le ((min_le_right _ _).trans (min_le_left _ _))
    have l4 : ρ' < ρs := hlt.trans_le ((min_le_right _ _).trans (min_le_right _ _))
    obtain ⟨x, hx, hxn⟩ := x₂ ρ' ⟨hρ'0, l3⟩
    have hxa : x ≠ a := by intro h; rw [h, sub_self, norm_zero] at hxn; linarith
    obtain ⟨θ, hθ, hxp⟩ := w₂ x hx hxa (by rw [hxn]; exact l2)
    rw [hxn] at hxp
    have hxF := side₂ x hx hxa (by rw [hxn]; exact l4)
    rw [hxp, ← SectorData.polar_add_two_pi, ← hF₁] at hxF
    have hray := D.ray_of_point tφ (by rw [hhi₁, hlo₀]; constructor <;> linarith [hθ.1, hθ.2])
      ⟨hρ'0, l1⟩ hxF
    refine ⟨D.r / ‖d‖, by positivity, fun t ht => ?_⟩
    have ht' : t * ‖d‖ ∈ Ioo 0 D.r := ⟨by nlinarith [ht.1], by
      have := ht.2; rwa [lt_div_iff₀ pd] at this⟩
    have := hray ⟨t * ‖d‖, ht', rfl⟩
    rw [hF₀] at this
    simpa only [← polar_scale a ed t] using this

namespace LemmaT

variable (G : PlaneGraph src tgt)

/-- **`hfillD` from the corner data, parent-cusp pattern** (Y side, Q crosses 1). Paths from `z_am`: `γA` (A1, `E6`,
tangent `-(kA vm)`), `γa` (α₁(a), `E0`, tangent `va`), `γc` (α₂(a), `E1`, tangent `kc va`: a has a cusp). Near
`z_am`, `E0` lies on the side of `l_a` where `vm` points and `E1` on the other side (`sE`, `s₂`; N l. 949-951). If the
inside of the fill contains `z_am + t (p va + q vm)` for small `t`, then `hfillD` holds. -/
theorem hfillD_cusp_of_corner (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    {va vm : ℂ} {kA kc : ℝ} (hkA : 0 < kA) (hkc : 0 < kc) (dA : C1Start γA (-(kA * vm)))
    (da : C1Start γa va) (dc : C1Start γc (kc * va)) (hcr : cross va vm ≠ 0)
    (sE : ∃ ρ > 0, ∀ x ∈ G.E 0, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ →
      0 < cross va (x - G.v 1) * cross va vm)
    (s₂ : ∃ ρ > 0, ∀ x ∈ G.E 1, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ →
      cross va (x - G.v 1) * cross va vm < 0)
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q)
    (hfill : ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ,
      G.v 1 + (t : ℂ) * (p * va + q * vm) ∈ inside (G.EU {8, 5, 0})) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  have hD := jordan_D G
  set D := G.EU {7, 6, 0, 5}
  have mI : Disjoint (inside D) D := disjoint_inside _
  have mO : Disjoint (outside D) D := disjoint_compl_left.mono_right subset_filledHull
  have sub6 : G.E 6 ⊆ D := G.subset_EU (by decide)
  have sub0 : G.E 0 ⊆ D := G.subset_EU (by decide)
  have miss : ∀ {S : Set ℂ}, S ⊆ D → Disjoint (inside D ∪ outside D) S := fun hS =>
    disjoint_union_left.mpr ⟨mI.mono_right hS, mO.mono_right hS⟩
  have hfar : G.v 1 ∉ G.EU {7, 5} :=
    G.v_notMem_EU (k := 1) (j := 0) (Or.inr rfl) (by decide) (by decide)
  obtain ⟨ρf, hρf, hball⟩ := Metric.isOpen_iff.mp (isClosed_EU G {7, 5}).isOpen_compl (G.v 1) hfar
  have cover : ∃ ρ > 0, ∀ w, ‖w - G.v 1‖ < ρ → w ∉ range γa → w ∉ range γA →
      w ∈ inside D ∨ w ∈ outside D := by
    refine ⟨ρf, hρf, fun w hw h0 h6 => ?_⟩
    rw [ra] at h0; rw [rA] at h6
    have h75 : w ∉ G.EU {7, 5} := hball (by rw [Metric.mem_ball, dist_eq_norm]; exact hw)
    have hwD : w ∉ D := by
      intro hwD
      simp only [D, PlaneGraph.EU, Finset.mem_insert, Finset.mem_singleton, mem_iUnion] at hwD
      obtain ⟨i, hi, hwi⟩ := hwD
      rcases hi with rfl | rfl | rfl | rfl
      · exact h75 (G.subset_EU (i := 7) (by decide) hwi)
      · exact h6 hwi
      · exact h0 hwi
      · exact h75 (G.subset_EU (i := 5) (by decide) hwi)
    have : w ∈ inside D ∪ outside D := by
      rw [← compl_eq_inside_union_outside]; exact hwD
    exact this
  have side : ∃ ρ > 0, ∀ x ∈ range γc, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ → x ∈ outside D := by
    have h13 : G.v 3 ≠ G.v 1 := fun h => absurd (G.v_inj h) (by decide)
    refine ⟨‖G.v 3 - G.v 1‖, norm_pos_iff.mpr (sub_ne_zero.mpr h13), fun x hx hxz hxr => ?_⟩
    rw [rc] at hx
    have hx3 : x ≠ G.v 3 := by rintro rfl; exact lt_irrefl _ hxr
    exact relint_E1_outside_D G hA1 hA2 ⟨hx, by rintro (h | h) <;> contradiction⟩
  have adj : ∀ {S : Set ℂ}, S ⊆ D → ∀ x ∈ S, x ≠ G.v 1 →
      x ∈ closure (inside D) ∧ x ∈ closure (outside D) :=
    fun hS x hx _ => mem_closure_inside_outside hD (hS hx)
  obtain ⟨r, hr, hrD⟩ := corner_cusp (F₀ := inside D) (F₁ := outside D) hkA hkc ia iA ic da dA dc
    hcr (by obtain ⟨ρ, hρ, h⟩ := sE; exact ⟨ρ, hρ, fun x hx => h x (ra ▸ hx)⟩)
    (by obtain ⟨ρ, hρ, h⟩ := s₂; exact ⟨ρ, hρ, fun x hx => h x (rc ▸ hx)⟩)
    (isOpen_inside hD.isClosed) (isOpen_outside hD) (disjoint_inside_outside D)
    (miss (ra ▸ sub0)) (miss (rA ▸ sub6)) cover (adj (ra ▸ sub0)) (adj (rA ▸ sub6)) side hp hq
  obtain ⟨ρ, hρ, hF⟩ := hfill
  set t := min r ρ / 2
  have ht : 0 < t := by positivity
  have htr : t < r := by have := min_le_left r ρ; simp only [t]; linarith
  have htρ : t < ρ := by have := min_le_right r ρ; simp only [t]; linarith
  exact ⟨_, hF t ⟨ht, htρ⟩, hrD t ⟨ht, htr⟩⟩

/-- **`hfillD`, parent-cusp pattern, cone form.** The fill boundary at `z_am` is `c₈` (A3 followed by `E5`, tangent
along `vm`) and `γa`. The filled fill lies in `K ⊆ Cone z_am u w` (LPS Thm 7.1 with `hexY_cone_am`). Here `va` is a
positive multiple of `u` and `vm` of `w`, or `va` of `w` and `vm` of `u` (`hor`), covering both orientations. -/
theorem hfillD_cusp_cone (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    {c₈ : Path (G.v 1) (G.v 0)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc) (i₈ : Injective c₈)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    (r₈ : range c₈ = G.E 8 ∪ G.E 5)
    {va vm : ℂ} {kA kc k₈ : ℝ} (hkA : 0 < kA) (hkc : 0 < kc) (hk₈ : 0 < k₈)
    (dA : C1Start γA (-(kA * vm))) (da : C1Start γa va) (dc : C1Start γc (kc * va))
    (d₈ : C1Start c₈ (k₈ * vm))
    (sE : ∃ ρ > 0, ∀ x ∈ G.E 0, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ →
      0 < cross va (x - G.v 1) * cross va vm)
    (s₂ : ∃ ρ > 0, ∀ x ∈ G.E 1, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ →
      cross va (x - G.v 1) * cross va vm < 0)
    {u w : ℂ} (huw : 0 < cross u w) {ka km : ℝ} (hka : 0 < ka) (hkm : 0 < km)
    (hor : (va = ka * u ∧ vm = km * w) ∨ (va = ka * w ∧ vm = km * u))
    {K : Set ℂ} (hF : filledHull (G.EU {8, 5, 0}) ⊆ K) (hK : K ⊆ Cone (G.v 1) u w) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  have e1 : range c₈ ∪ range γa = G.EU {8, 5, 0} := by rw [r₈, ra, EU_850]
  have i1 : range c₈ ∩ range γa = {G.v 1, G.v 0} := by rw [r₈, ra, inter_850]
  have e2 : range γa ∪ range c₈ = G.EU {8, 5, 0} := by rw [r₈, ra, EU_850, union_comm]
  have i2 : range γa ∩ range c₈ = {G.v 1, G.v 0} := by rw [r₈, ra, inter_comm, inter_850]
  rcases hor with ⟨hva, hvm⟩ | ⟨hva, hvm⟩
  · -- `va ∝ u`, `vm ∝ w`: the fill corner is `Cone u w` with `c₀ = γa`
    have da' : C1Start γa ((ka : ℂ) * u) := hva ▸ da
    have d₈' : C1Start c₈ (((k₈ * km : ℝ) : ℂ) * w) := by
      have : (k₈ : ℂ) * vm = ((k₈ * km : ℝ) : ℂ) * w := by rw [hvm]; push_cast; ring
      exact this ▸ d₈
    obtain ⟨ρ, hρ, h⟩ := corner_inside_cone ia i₈ i2 da' d₈' hka (mul_pos hk₈ hkm) rfl rfl huw
      (e2 ▸ hF) hK one_pos one_pos
    have hcr : cross va vm ≠ 0 := by
      rw [hva, hvm, cross_ofReal_mul_left, cross_ofReal_mul_right]; positivity
    refine hfillD_cusp_of_corner G hA1 hA2 iA ia ic rA ra rc hkA hkc dA da dc hcr sE s₂
      (p := 1 / ka) (q := 1 / km) (by positivity) (by positivity) ⟨ρ, hρ, fun t ht => ?_⟩
    have := h t ht
    rw [e2] at this
    convert this using 3
    rw [hva, hvm]
    have h1 : (ka : ℂ) ≠ 0 := by exact_mod_cast hka.ne'
    have h2 : (km : ℂ) ≠ 0 := by exact_mod_cast hkm.ne'
    push_cast
    rw [← mul_assoc, ← mul_assoc, div_mul_cancel₀ (1 : ℂ) h1, div_mul_cancel₀ (1 : ℂ) h2]
  · -- `va ∝ w`, `vm ∝ u`: the fill corner is `Cone u w` with `c₀ = c₈`
    have da' : C1Start γa ((ka : ℂ) * w) := hva ▸ da
    have d₈' : C1Start c₈ (((k₈ * km : ℝ) : ℂ) * u) := by
      have : (k₈ : ℂ) * vm = ((k₈ * km : ℝ) : ℂ) * u := by rw [hvm]; push_cast; ring
      exact this ▸ d₈
    obtain ⟨ρ, hρ, h⟩ := corner_inside_cone i₈ ia i1 d₈' da' (mul_pos hk₈ hkm) hka rfl rfl huw
      (e1 ▸ hF) hK one_pos one_pos
    have hcr : cross va vm ≠ 0 := by
      rw [hva, hvm, cross_ofReal_mul_left, cross_ofReal_mul_right]
      have : cross w u = - cross u w := by simp only [cross]; ring
      rw [this]
      have := mul_pos hka (mul_pos hkm huw)
      intro h0; nlinarith
    refine hfillD_cusp_of_corner G hA1 hA2 iA ia ic rA ra rc hkA hkc dA da dc hcr sE s₂
      (p := 1 / ka) (q := 1 / km) (by positivity) (by positivity) ⟨ρ, hρ, fun t ht => ?_⟩
    have := h t ht
    rw [e1] at this
    convert this using 3
    rw [hva, hvm]
    have h1 : (ka : ℂ) ≠ 0 := by exact_mod_cast hka.ne'
    have h2 : (km : ℂ) ≠ 0 := by exact_mod_cast hkm.ne'
    push_cast
    rw [← mul_assoc, ← mul_assoc, div_mul_cancel₀ (1 : ℂ) h1, div_mul_cancel₀ (1 : ℂ) h2]
    ring

end LemmaT

end L33
