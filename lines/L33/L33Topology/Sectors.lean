import L33Topology.Radial

/-!
# C3 core: near a vertex, the faces are the sectors

Data (`SectorData a`): three sets `C 0, C 1, C 2` (arcs leaving the vertex `a`) with tangent vectors
`v i = ‖v i‖ e^{i β i}`, `β 0 < β 1 < β 2 < β 0 + 2π`, gaps `> 4α`, and radial control on the
disc of radius `r` (window `|arg ((z - a) / v i)| < α`, each circle `‖z - a‖ = ρ < r` meets each
arc exactly once, as given by `L33.radial_control`). Three faces `F 0, F 1, F 2`: open, pairwise
disjoint, missing the arcs, covering the complement of the arcs; arc `i` near `a` is in the
closure of the faces `F i` and `F (i - 1)` (face `F i` lies between arcs `i` and `i + 1`).

`SectorData.sector_zero`: every radial segment from `a` in a direction strictly between
`β 0` and `β 1` (by more than `2α`) lies in `F 0` up to radius `r`.
-/

open Set Function Filter Topology Complex

namespace L33

/-- The point at distance `ρ` and angle `θ` from `a`. -/
noncomputable def polar (a : ℂ) (ρ θ : ℝ) : ℂ := a + ρ * exp (θ * I)

theorem norm_polar_sub (a : ℂ) {ρ : ℝ} (hρ : 0 ≤ ρ) (θ : ℝ) : ‖polar a ρ θ - a‖ = ρ := by
  simp [polar, norm_exp_ofReal_mul_I, abs_of_nonneg hρ]

theorem continuous_polar_angle (a : ℂ) (ρ : ℝ) : Continuous fun θ : ℝ => polar a ρ θ := by
  unfold polar; fun_prop

theorem continuous_polar_radius (a : ℂ) (θ : ℝ) : Continuous fun ρ : ℝ => polar a ρ θ := by
  unfold polar; fun_prop

theorem angle_eq_of_polar_eq {a : ℂ} {ρ θ θ' : ℝ} (hρ : 0 < ρ) (h : polar a ρ θ = polar a ρ θ') :
    ∃ n : ℤ, θ = θ' + n * (2 * Real.pi) := by
  unfold polar at h
  have h1 : exp (θ * I) = exp (θ' * I) := by
    have hρ' : (ρ : ℂ) ≠ 0 := by exact_mod_cast hρ.ne'
    exact mul_left_cancel₀ hρ' (add_left_cancel h)
  obtain ⟨n, hn⟩ := exp_eq_exp_iff_exists_int.mp h1
  refine ⟨n, ?_⟩
  have := congrArg Complex.im hn
  simpa using this

/-- A point is `polar a ‖z - a‖ (β + arg ((z - a) / v))` when `v = ‖v‖ e^{iβ}`. -/
theorem eq_polar_of_dir {a z v : ℂ} {β : ℝ} (hv : v = ‖v‖ * exp (β * I)) (hv0 : v ≠ 0) :
    z = polar a ‖z - a‖ (β + arg ((z - a) / v)) := by
  set q := (z - a) / v
  have hq : z - a = v * q := by rw [mul_div_cancel₀ _ hv0]
  have hnq : ‖z - a‖ = ‖v‖ * ‖q‖ := by rw [hq, norm_mul]
  unfold polar
  have e1 := norm_mul_exp_arg_mul_I q
  have : z = a + v * q := by rw [← hq]; ring
  rw [hnq]
  conv_lhs => rw [this, hv, ← e1]
  push_cast
  rw [show ((β : ℂ) + (arg q : ℂ)) * I = β * I + arg q * I by ring, exp_add]
  ring

/-- An integer multiple of `2π` strictly between `-2π` and `2π` is `0`. -/
theorem not_mem_lattice {θ ψ : ℝ} (h0 : θ ≠ ψ) (h1 : |θ - ψ| < 2 * Real.pi) (n : ℤ) :
    θ ≠ ψ + n * (2 * Real.pi) := by
  intro h
  have hp := Real.pi_pos
  rcases lt_trichotomy n 0 with hn | rfl | hn
  · have : (n : ℝ) ≤ -1 := by exact_mod_cast Int.le_sub_one_of_lt hn
    rw [h] at h1; rw [abs_lt] at h1
    nlinarith
  · simp at h; exact h0 h
  · have : (1 : ℝ) ≤ n := by exact_mod_cast hn
    rw [h] at h1; rw [abs_lt] at h1
    nlinarith

/-- Data for the three-sector argument. -/
structure SectorData (a : ℂ) where
  C : Fin 3 → Set ℂ
  v : Fin 3 → ℂ
  β : Fin 3 → ℝ
  r : ℝ
  α : ℝ
  F : Fin 3 → Set ℂ
  hr : 0 < r
  hα : 0 < α
  hv : ∀ i, v i = ‖v i‖ * exp (β i * I)
  hv0 : ∀ i, v i ≠ 0
  g01 : 4 * α < β 1 - β 0
  g12 : 4 * α < β 2 - β 1
  g20 : 4 * α < β 0 + 2 * Real.pi - β 2
  win : ∀ i, ∀ z ∈ C i, z ≠ a → ‖z - a‖ < r → |arg ((z - a) / v i)| < α
  ex : ∀ i, ∀ ρ ∈ Ioo 0 r, ∃ z ∈ C i, ‖z - a‖ = ρ
  uniq : ∀ i, ∀ z ∈ C i, ∀ z' ∈ C i, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z'
  Fopen : ∀ k, IsOpen (F k)
  Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l)
  Fmiss : ∀ k i, Disjoint (F k) (C i)
  Fcover : ∀ z, (∀ i, z ∉ C i) → ∃ k, z ∈ F k
  adj : ∀ i, ∀ x ∈ C i, x ≠ a → ‖x - a‖ < r → x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))

namespace SectorData

variable {a : ℂ} (D : SectorData a)

/-- A preconnected set off the arcs lies in one face. -/
theorem subset_face {T : Set ℂ} (hT : IsPreconnected T) (_hTn : T.Nonempty)
    (hoff : ∀ z ∈ T, ∀ i, z ∉ D.C i) : ∃ k, T ⊆ D.F k := by
  have hcov : T ⊆ D.F 0 ∪ (D.F 1 ∪ D.F 2) := by
    intro z hz
    obtain ⟨k, hk⟩ := D.Fcover z (hoff z hz)
    fin_cases k
    · exact Or.inl hk
    · exact Or.inr (Or.inl hk)
    · exact Or.inr (Or.inr hk)
  have hd : Disjoint (D.F 0) (D.F 1 ∪ D.F 2) :=
    disjoint_union_right.mpr ⟨D.Fdisj 0 1 (by decide), D.Fdisj 0 2 (by decide)⟩
  rcases hT.subset_or_subset (D.Fopen 0) ((D.Fopen 1).union (D.Fopen 2)) hd hcov with h | h
  · exact ⟨0, h⟩
  · rcases hT.subset_or_subset (D.Fopen 1) (D.Fopen 2) (D.Fdisj 1 2 (by decide)) h with h' | h'
    · exact ⟨1, h'⟩
    · exact ⟨2, h'⟩

/-- If a preconnected set off the arcs contains a point of face `k`, it lies in face `k`. -/
theorem subset_face_of_mem {T : Set ℂ} (hT : IsPreconnected T) (hoff : ∀ z ∈ T, ∀ i, z ∉ D.C i)
    {k : Fin 3} {y : ℂ} (hyT : y ∈ T) (hyk : y ∈ D.F k) : T ⊆ D.F k := by
  obtain ⟨l, hl⟩ := D.subset_face hT ⟨y, hyT⟩ hoff
  by_cases hkl : k = l
  · subst hkl; exact hl
  · exact absurd (hl hyT) ((D.Fdisj k l hkl).notMem_of_mem_left hyk)

/-- The crossing angle of arc `i` at radius `ρ`. -/
theorem crossing (i : Fin 3) {ρ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) :
    ∃ ψ ∈ Ioo (D.β i - D.α) (D.β i + D.α), polar a ρ ψ ∈ D.C i ∧
      ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ ψ := by
  obtain ⟨z₀, hz₀, hnz₀⟩ := D.ex i ρ hρ
  have hz₀a : z₀ ≠ a := by
    intro h; rw [h, sub_self, norm_zero] at hnz₀; exact hρ.1.ne hnz₀
  have hw := D.win i z₀ hz₀ hz₀a (hnz₀ ▸ hρ.2)
  refine ⟨D.β i + arg ((z₀ - a) / D.v i), ⟨?_, ?_⟩, ?_, ?_⟩
  · linarith [(abs_lt.mp hw).1]
  · linarith [(abs_lt.mp hw).2]
  · have := eq_polar_of_dir (a := a) (z := z₀) (D.hv i) (D.hv0 i)
    rw [hnz₀] at this; rw [← this]; exact hz₀
  · intro z hz hnz
    have := D.uniq i z hz z₀ hz₀ (hnz ▸ hρ.2) (hnz.trans hnz₀.symm)
    rw [this]
    have h2 := eq_polar_of_dir (a := a) (z := z₀) (D.hv i) (D.hv0 i)
    rwa [hnz₀] at h2

/-- At radius `ρ < r`, a point whose angle is off all three crossing angles (within `2π`) is off
the arcs. -/
theorem polar_notMem {ρ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) {ψ : Fin 3 → ℝ}
    (hψ : ∀ i, ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ (ψ i)) {θ : ℝ}
    (hθ : ∀ i, θ ≠ ψ i ∧ |θ - ψ i| < 2 * Real.pi) (i : Fin 3) : polar a ρ θ ∉ D.C i := by
  intro h
  have := hψ i _ h (norm_polar_sub a hρ.1.le θ)
  obtain ⟨n, hn⟩ := angle_eq_of_polar_eq hρ.1 this
  exact not_mem_lattice (hθ i).1 (hθ i).2 n hn

/-- The radial segment at angle `τ`. -/
noncomputable def ray (τ : ℝ) : Set ℂ := (fun t => polar a t τ) '' Ioo 0 D.r

theorem isPreconnected_ray (τ : ℝ) : IsPreconnected (D.ray τ) :=
  isPreconnected_Ioo.image _ (continuous_polar_radius a τ).continuousOn

/-- The three open angular intervals between consecutive crossing angles, as a predicate. -/
def Between (ψ : Fin 3 → ℝ) (j : Fin 3) (θ : ℝ) : Prop :=
  (j = 0 ∧ ψ 0 < θ ∧ θ < ψ 1) ∨ (j = 1 ∧ ψ 1 < θ ∧ θ < ψ 2) ∨
    (j = 2 ∧ ψ 2 < θ ∧ θ < ψ 0 + 2 * Real.pi)

theorem between_free {ψ : Fin 3 → ℝ} (h01 : ψ 0 < ψ 1) (h12 : ψ 1 < ψ 2)
    (h20 : ψ 2 < ψ 0 + 2 * Real.pi) {j : Fin 3} {θ : ℝ} (h : Between ψ j θ) :
    ∀ i, θ ≠ ψ i ∧ |θ - ψ i| < 2 * Real.pi := by
  intro i
  have hp := Real.pi_pos
  rcases h with ⟨-, h1, h2⟩ | ⟨-, h1, h2⟩ | ⟨-, h1, h2⟩ <;> fin_cases i <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;>
    refine ⟨by intro h; linarith, abs_lt.mpr ⟨by linarith, by linarith⟩⟩

theorem between_convex {ψ : Fin 3 → ℝ} {j : Fin 3} {θ τ : ℝ} (hθ : Between ψ j θ)
    (hτ : Between ψ j τ) : ∀ θ' ∈ uIcc θ τ, Between ψ j θ' := by
  intro θ' h'
  rw [mem_uIcc] at h'
  rcases hθ with ⟨rfl, h1, h2⟩ | ⟨rfl, h1, h2⟩ | ⟨rfl, h1, h2⟩ <;>
    rcases hτ with ⟨hj, k1, k2⟩ | ⟨hj, k1, k2⟩ | ⟨hj, k1, k2⟩ <;>
    first
    | exact absurd hj (by decide)
    | (rcases h' with ⟨l1, l2⟩ | ⟨l1, l2⟩
       · first
         | exact Or.inl ⟨rfl, by linarith, by linarith⟩
         | exact Or.inr (Or.inl ⟨rfl, by linarith, by linarith⟩)
         | exact Or.inr (Or.inr ⟨rfl, by linarith, by linarith⟩)
       · first
         | exact Or.inl ⟨rfl, by linarith, by linarith⟩
         | exact Or.inr (Or.inl ⟨rfl, by linarith, by linarith⟩)
         | exact Or.inr (Or.inr ⟨rfl, by linarith, by linarith⟩))

/-- Crossing angles at radius `ρ`, in cyclic order. -/
theorem crossings {ρ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) :
    ∃ ψ : Fin 3 → ℝ, (∀ i, ψ i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) ∧
      (∀ i, polar a ρ (ψ i) ∈ D.C i) ∧ (∀ i, ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ (ψ i)) := by
  choose ψ hψ using fun i => D.crossing i hρ
  exact ⟨ψ, fun i => (hψ i).1, fun i => (hψ i).2.1, fun i => (hψ i).2.2⟩

/-- **The walk.** At radius `ρ < r`, a point at an angle `θ` in the `j`-th gap between crossing
angles, lying in face `k`, forces the whole ray at any angle `τ` of the same gap into face `k`,
provided `τ` lies in the `j`-th gap at every radius. -/
theorem ray_subset_of_mem {ρ θ τ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) {ψ : Fin 3 → ℝ}
    (hψI : ∀ i, ψ i ∈ Ioo (D.β i - D.α) (D.β i + D.α))
    (hψ : ∀ i, ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ (ψ i)) {j : Fin 3}
    (hθ : Between ψ j θ) (hτ : Between ψ j τ)
    (hτall : ∀ ρ' ∈ Ioo 0 D.r, ∀ ψ' : Fin 3 → ℝ, (∀ i, ψ' i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) →
      Between ψ' j τ)
    {k : Fin 3} (hk : polar a ρ θ ∈ D.F k) : D.ray τ ⊆ D.F k := by
  have g01 := D.g01; have g12 := D.g12; have g20 := D.g20; have hα := D.hα
  have hord : ∀ ψ' : Fin 3 → ℝ, (∀ i, ψ' i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) →
      ψ' 0 < ψ' 1 ∧ ψ' 1 < ψ' 2 ∧ ψ' 2 < ψ' 0 + 2 * Real.pi := by
    intro ψ' h
    have h0 := h 0; have h1 := h 1; have h2 := h 2
    exact ⟨by linarith [h0.2, h1.1], by linarith [h1.2, h2.1], by linarith [h2.2, h0.1]⟩
  obtain ⟨o1, o2, o3⟩ := hord ψ hψI
  set S := (fun θ' => polar a ρ θ') '' uIcc θ τ
  have hS : IsPreconnected S :=
    isPreconnected_uIcc.image _ (continuous_polar_angle a ρ).continuousOn
  have hSoff : ∀ z ∈ S, ∀ i, z ∉ D.C i := by
    rintro _ ⟨θ', hθ', rfl⟩ i
    exact D.polar_notMem hρ hψ (between_free o1 o2 o3 (between_convex hθ hτ θ' hθ')) i
  have hRoff : ∀ z ∈ D.ray τ, ∀ i, z ∉ D.C i := by
    rintro _ ⟨t, ht, rfl⟩ i
    obtain ⟨ψ', hψ'I, -, hψ'⟩ := D.crossings ht
    obtain ⟨p1, p2, p3⟩ := hord ψ' hψ'I
    exact D.polar_notMem ht hψ' (between_free p1 p2 p3 (hτall t ht ψ' hψ'I)) i
  have hmeet : polar a ρ τ ∈ S ∩ D.ray τ :=
    ⟨⟨τ, right_mem_uIcc, rfl⟩, ⟨ρ, hρ, rfl⟩⟩
  have hT : IsPreconnected (S ∪ D.ray τ) := hS.union _ hmeet.1 hmeet.2 (D.isPreconnected_ray τ)
  have hTsub := D.subset_face_of_mem hT
    (fun z hz => hz.elim (hSoff z) (hRoff z)) (Or.inl ⟨θ, left_mem_uIcc, rfl⟩) hk
  exact subset_union_right.trans hTsub

theorem α_lt : D.α < 1 := by
  have := D.g01; have := D.g12; have := D.g20; have := Real.pi_lt_d2
  linarith

/-- Near a point of arc `i` (at radius `r/2`) that lies in the closure of face `k`, face `k` has a
point at radius in `(0, r)` and angle within `2α` of `β i`. -/
theorem near_arc (i k : Fin 3)
    (hcl : ∀ x ∈ D.C i, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    ∃ ρ ∈ Ioo 0 D.r, ∃ θ ∈ Ioo (D.β i - 2 * D.α) (D.β i + 2 * D.α), polar a ρ θ ∈ D.F k := by
  have hr := D.hr; have hα := D.hα; have hα2 := D.α_lt; have hpi := Real.pi_gt_three
  obtain ⟨x, hx, hnx⟩ := D.ex i (D.r / 2) ⟨by linarith, by linarith⟩
  have hxa : x ≠ a := by intro h; rw [h, sub_self, norm_zero] at hnx; linarith
  have hw := D.win i x hx hxa (by rw [hnx]; linarith)
  set q := (x - a) / D.v i
  have hslit : q ∈ slitPlane := by
    refine mem_slitPlane_iff_arg.mpr ⟨?_, ?_⟩
    · intro h; rw [h] at hw; rw [abs_of_pos Real.pi_pos] at hw; linarith
    · exact div_ne_zero (sub_ne_zero.mpr hxa) (D.hv0 i)
  have hcont : ContinuousAt (fun z => arg ((z - a) / D.v i)) x :=
    ContinuousAt.comp (g := arg) (f := fun z : ℂ => (z - a) / D.v i) (continuousAt_arg hslit)
      (by fun_prop)
  obtain ⟨ε₁, hε₁, hball⟩ := Metric.continuousAt_iff.mp hcont D.α hα
  obtain ⟨y, hyF, hyx⟩ := Metric.mem_closure_iff.mp (hcl x hx hxa (by rw [hnx]; linarith))
    (min ε₁ (D.r / 4)) (lt_min hε₁ (by linarith))
  rw [dist_comm] at hyx
  have hy1 := hball (lt_of_lt_of_le hyx (min_le_left _ _))
  have hy2 : dist y x < D.r / 4 := lt_of_lt_of_le hyx (min_le_right _ _)
  have hya1 : ‖y - a‖ < D.r := by
    have : ‖y - a‖ ≤ ‖y - x‖ + ‖x - a‖ := by
      calc ‖y - a‖ = ‖(y - x) + (x - a)‖ := by ring_nf
        _ ≤ _ := norm_add_le _ _
    rw [dist_eq_norm] at hy2; linarith
  have hya0 : 0 < ‖y - a‖ := by
    have : ‖x - a‖ ≤ ‖x - y‖ + ‖y - a‖ := by
      calc ‖x - a‖ = ‖(x - y) + (y - a)‖ := by ring_nf
        _ ≤ _ := norm_add_le _ _
    rw [dist_eq_norm, ← norm_neg, neg_sub] at hy2; linarith
  refine ⟨‖y - a‖, ⟨hya0, hya1⟩, D.β i + arg ((y - a) / D.v i), ⟨?_, ?_⟩, ?_⟩
  · rw [Real.dist_eq] at hy1; linarith [(abs_lt.mp hy1).1, (abs_lt.mp hw).1]
  · rw [Real.dist_eq] at hy1; linarith [(abs_lt.mp hy1).2, (abs_lt.mp hw).2]
  · rw [← eq_polar_of_dir (D.hv i) (D.hv0 i)]; exact hyF

theorem polar_add_two_pi (a : ℂ) (ρ θ : ℝ) : polar a ρ (θ + 2 * Real.pi) = polar a ρ θ := by
  unfold polar
  push_cast
  rw [add_mul, exp_add, show (2 * (Real.pi : ℂ)) * I = 2 * Real.pi * I by ring, exp_two_pi_mul_I,
    mul_one]

/-- The three target angles. -/
noncomputable def τ1 : ℝ := (D.β 1 + D.β 2) / 2
noncomputable def τ2 : ℝ := (D.β 2 + D.β 0 + 2 * Real.pi) / 2

theorem windows_ord {ψ : Fin 3 → ℝ} (h : ∀ i, ψ i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) :
    ψ 0 < ψ 1 ∧ ψ 1 < ψ 2 ∧ ψ 2 < ψ 0 + 2 * Real.pi := by
  have := D.g01; have := D.g12; have := D.g20; have := D.hα
  have h0 := h 0; have h1 := h 1; have h2 := h 2
  exact ⟨by linarith [h0.2, h1.1], by linarith [h1.2, h2.1], by linarith [h2.2, h0.1]⟩

theorem all_τ1 : ∀ ρ' ∈ Ioo 0 D.r, ∀ ψ' : Fin 3 → ℝ,
    (∀ i, ψ' i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) → Between ψ' 1 D.τ1 := by
  intro _ _ ψ' h
  have := D.g12; have := D.hα; have h1 := h 1; have h2 := h 2
  exact Or.inr (Or.inl ⟨rfl, by unfold τ1; linarith [h1.2], by unfold τ1; linarith [h2.1]⟩)

theorem all_τ2 : ∀ ρ' ∈ Ioo 0 D.r, ∀ ψ' : Fin 3 → ℝ,
    (∀ i, ψ' i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) → Between ψ' 2 D.τ2 := by
  intro _ _ ψ' h
  have := D.g20; have := D.hα; have h0 := h 0; have h2 := h 2
  exact Or.inr (Or.inr ⟨rfl, by unfold τ2; linarith [h2.2], by unfold τ2; linarith [h0.1]⟩)

theorem all_φ {φ : ℝ} (hφ : D.β 0 + 2 * D.α < φ ∧ φ < D.β 1 - 2 * D.α) :
    ∀ ρ' ∈ Ioo 0 D.r, ∀ ψ' : Fin 3 → ℝ,
    (∀ i, ψ' i ∈ Ioo (D.β i - D.α) (D.β i + D.α)) → Between ψ' 0 φ := by
  intro _ _ ψ' h
  have := D.hα; have h0 := h 0; have h1 := h 1
  exact Or.inl ⟨rfl, by linarith [h0.2], by linarith [h1.1]⟩

/-- At arc `0`, a face touching it contains the ray of gap `0` or the ray of gap `2`. -/
theorem at_arc0 {φ : ℝ} (hφ : D.β 0 + 2 * D.α < φ ∧ φ < D.β 1 - 2 * D.α) (k : Fin 3)
    (hcl : ∀ x ∈ D.C 0, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    D.ray φ ⊆ D.F k ∨ D.ray D.τ2 ⊆ D.F k := by
  obtain ⟨ρ, hρ, θ, hθ, hk⟩ := D.near_arc 0 k hcl
  obtain ⟨ψ, hψI, hψC, hψ⟩ := D.crossings hρ
  have := D.g01; have := D.g20; have := D.hα
  have hψ0 := hψI 0; have hψ1 := hψI 1; have hψ2 := hψI 2
  rcases lt_trichotomy θ (ψ 0) with h | h | h
  · right
    have hb : Between ψ 2 (θ + 2 * Real.pi) :=
      Or.inr (Or.inr ⟨rfl, by linarith [hθ.1, hψ2.2], by linarith⟩)
    rw [← polar_add_two_pi] at hk
    exact D.ray_subset_of_mem hρ hψI hψ hb (D.all_τ2 ρ hρ ψ hψI) D.all_τ2 hk
  · subst h
    exact absurd (hψC 0) ((D.Fmiss k 0).notMem_of_mem_left hk)
  · left
    have hb : Between ψ 0 θ := Or.inl ⟨rfl, h, by linarith [hθ.2, hψ1.1]⟩
    exact D.ray_subset_of_mem hρ hψI hψ hb (D.all_φ hφ ρ hρ ψ hψI) (D.all_φ hφ) hk

/-- At arc `1`, a face touching it contains the ray of gap `0` or the ray of gap `1`. -/
theorem at_arc1 {φ : ℝ} (hφ : D.β 0 + 2 * D.α < φ ∧ φ < D.β 1 - 2 * D.α) (k : Fin 3)
    (hcl : ∀ x ∈ D.C 1, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    D.ray φ ⊆ D.F k ∨ D.ray D.τ1 ⊆ D.F k := by
  obtain ⟨ρ, hρ, θ, hθ, hk⟩ := D.near_arc 1 k hcl
  obtain ⟨ψ, hψI, hψC, hψ⟩ := D.crossings hρ
  have := D.g01; have := D.g12; have := D.hα
  have hψ0 := hψI 0; have hψ1 := hψI 1; have hψ2 := hψI 2
  rcases lt_trichotomy θ (ψ 1) with h | h | h
  · left
    have hb : Between ψ 0 θ := Or.inl ⟨rfl, by linarith [hθ.1, hψ0.2], h⟩
    exact D.ray_subset_of_mem hρ hψI hψ hb (D.all_φ hφ ρ hρ ψ hψI) (D.all_φ hφ) hk
  · subst h
    exact absurd (hψC 1) ((D.Fmiss k 1).notMem_of_mem_left hk)
  · right
    have hb : Between ψ 1 θ := Or.inr (Or.inl ⟨rfl, h, by linarith [hθ.2, hψ2.1]⟩)
    exact D.ray_subset_of_mem hρ hψI hψ hb (D.all_τ1 ρ hρ ψ hψI) D.all_τ1 hk

theorem ray_nonempty (τ : ℝ) : (D.ray τ).Nonempty :=
  ⟨_, D.r / 2, ⟨by linarith [D.hr], by linarith [D.hr]⟩, rfl⟩

/-- **C3 core.** The rays strictly inside the sector between arcs `0` and `1` lie in face `0`. -/
theorem sector_zero {φ : ℝ} (hφ : D.β 0 + 2 * D.α < φ ∧ φ < D.β 1 - 2 * D.α) :
    D.ray φ ⊆ D.F 0 := by
  have a00 := D.at_arc0 hφ 0 fun x hx hxa hr => (D.adj 0 x hx hxa hr).1
  have a02 := D.at_arc0 hφ 2 fun x hx hxa hr => (D.adj 0 x hx hxa hr).2
  have a10 := D.at_arc1 hφ 0 fun x hx hxa hr => (D.adj 1 x hx hxa hr).2
  have a11 := D.at_arc1 hφ 1 fun x hx hxa hr => (D.adj 1 x hx hxa hr).1
  by_contra hno
  have h2 : D.ray D.τ2 ⊆ D.F 0 := a00.resolve_left hno
  have h1 : D.ray D.τ1 ⊆ D.F 0 := a10.resolve_left hno
  have dis : ∀ {k l : Fin 3} {S : Set ℂ}, k ≠ l → S.Nonempty → S ⊆ D.F k → ¬ S ⊆ D.F l :=
    fun hkl ⟨p, hp⟩ hk hl => (D.Fdisj _ _ hkl).notMem_of_mem_left (hk hp) (hl hp)
  have h02 : D.ray φ ⊆ D.F 2 := a02.resolve_right (dis (by decide) (D.ray_nonempty _) h2)
  rcases a11 with h | h
  · exact dis (by decide) (D.ray_nonempty _) h02 h
  · exact dis (by decide) (D.ray_nonempty _) h1 h

/-- Rotating the labels by one. -/
noncomputable def rot : SectorData a where
  C i := D.C (i + 1)
  v i := D.v (i + 1)
  β := ![D.β 1, D.β 2, D.β 0 + 2 * Real.pi]
  r := D.r
  α := D.α
  F i := D.F (i + 1)
  hr := D.hr
  hα := D.hα
  hv i := by
    fin_cases i
    · exact D.hv 1
    · exact D.hv 2
    · show D.v 0 = ‖D.v 0‖ * exp (((D.β 0 + 2 * Real.pi : ℝ) : ℂ) * I)
      have := D.hv 0
      rw [this]
      congr 1
      · simp
      · push_cast
        rw [add_mul, exp_add, show (2 * (Real.pi : ℂ)) * I = 2 * Real.pi * I by ring,
          exp_two_pi_mul_I, mul_one]
  hv0 i := D.hv0 (i + 1)
  g01 := by simpa using D.g12
  g12 := by simpa using D.g20
  g20 := by
    have := D.g01
    simp only [Matrix.cons_val_zero, Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons]
    linarith
  win i := D.win (i + 1)
  ex i := D.ex (i + 1)
  uniq i := D.uniq (i + 1)
  Fopen k := D.Fopen (k + 1)
  Fdisj k l h := D.Fdisj (k + 1) (l + 1) (fun h' => h (add_right_cancel h'))
  Fmiss k i := D.Fmiss (k + 1) (i + 1)
  Fcover z hz := by
    obtain ⟨k, hk⟩ := D.Fcover z (fun i => by simpa using hz (i - 1))
    exact ⟨k - 1, by simpa using hk⟩
  adj i x hx hxa hr := by
    have := D.adj (i + 1) x hx hxa hr
    refine ⟨this.1, ?_⟩
    have e : i - 1 + 1 = i + 1 - 1 := by fin_cases i <;> rfl
    show x ∈ closure (D.F (i - 1 + 1))
    rw [e]; exact this.2

theorem rot_ray (τ : ℝ) : D.rot.ray τ = D.ray τ := rfl

/-- The sector between arcs `1` and `2` lies in face `1`. -/
theorem sector_one {φ : ℝ} (hφ : D.β 1 + 2 * D.α < φ ∧ φ < D.β 2 - 2 * D.α) :
    D.ray φ ⊆ D.F 1 :=
  D.rot.sector_zero (φ := φ) (by simpa [rot] using hφ)

/-- The sector between arcs `2` and `0` (going round) lies in face `2`. -/
theorem sector_two {φ : ℝ} (hφ : D.β 2 + 2 * D.α < φ ∧ φ < D.β 0 + 2 * Real.pi - 2 * D.α) :
    D.ray φ ⊆ D.F 2 :=
  D.rot.rot.sector_zero (φ := φ) (by simpa [rot] using hφ)

end SectorData

end L33
