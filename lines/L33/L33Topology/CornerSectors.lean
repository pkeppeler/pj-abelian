import L33Topology.CuspSectors

/-!
# 11.4 corner sector, topology: two C¹ arcs at a corner of a Jordan curve

lines/L10/NOTES.md sec. 11.4 l. 937-944: "The fill(a, m, b) corner is the sector (ρ_a, ρ_m)". The topological half:
a Jordan curve made of two arcs leaving the corner `a` with distinct tangent rays has, near `a`, its two faces
(inside, outside) equal to the two sectors cut out by the rays. This is the two-arc analogue of C3
(`L33.three_sectors`), with the same circle-walk proof on angular windows (`L33.WinData`).

* `L33.Win2`: two arcs `C₀, C₁` at `a` with windows `(lo₀, hi₀)`, `(lo₁, hi₁)` in cyclic order, two faces `F₀, F₁`.
* `L33.Win2.sides`: the radial segments in the gap `[hi₀, lo₁]` lie in one face, those in `[hi₁, lo₀ + 2π]` in the
  other.
* `L33.two_arc_sectors`: for C¹ arcs with tangent angles `β₀ < β₁ < β₀ + 2π` and any two faces with the
  properties of inside and outside: for any directions `φ₀ ∈ (β₀, β₁)` and `φ₁ ∈ (β₁, β₀ + 2π)` the two radial segments
  lie, near `a`, in different faces.
* `L33.corner_sectors`: the same for the inside and the outside of the Jordan curve `range c₀ ∪ range c₁`.
-/

open Set Function Filter Topology Complex Metric TauCeti

namespace L33

/-- Data for the windowed two-arc argument. Only arc `0` needs the face-closure and localisation data. -/
structure Win2 (a : ℂ) where
  C₀ : Set ℂ
  C₁ : Set ℂ
  lo₀ : ℝ
  hi₀ : ℝ
  lo₁ : ℝ
  hi₁ : ℝ
  r : ℝ
  F₀ : Set ℂ
  F₁ : Set ℂ
  hr : 0 < r
  o01 : hi₀ ≤ lo₁
  o10 : hi₁ ≤ lo₀ + 2 * Real.pi
  win₀ : ∀ z ∈ C₀, z ≠ a → ‖z - a‖ < r → ∃ θ ∈ Ioo lo₀ hi₀, z = polar a ‖z - a‖ θ
  win₁ : ∀ z ∈ C₁, z ≠ a → ‖z - a‖ < r → ∃ θ ∈ Ioo lo₁ hi₁, z = polar a ‖z - a‖ θ
  ex₀ : ∀ ρ ∈ Ioo 0 r, ∃ z ∈ C₀, ‖z - a‖ = ρ
  ex₁ : ∀ ρ ∈ Ioo 0 r, ∃ z ∈ C₁, ‖z - a‖ = ρ
  uniq₀ : ∀ z ∈ C₀, ∀ z' ∈ C₀, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z'
  uniq₁ : ∀ z ∈ C₁, ∀ z' ∈ C₁, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z'
  open₀ : IsOpen F₀
  open₁ : IsOpen F₁
  disj : Disjoint F₀ F₁
  miss₀ : Disjoint (F₀ ∪ F₁) C₀
  miss₁ : Disjoint (F₀ ∪ F₁) C₁
  cover : ∀ z, ‖z - a‖ < r → z ∉ C₀ → z ∉ C₁ → z ∈ F₀ ∨ z ∈ F₁
  adj : ∀ x ∈ C₀, x ≠ a → ‖x - a‖ < r → x ∈ closure F₀ ∧ x ∈ closure F₁
  loc : ∀ x ∈ C₀, x ≠ a → ‖x - a‖ < r → ∃ ε > 0, ∀ y, dist y x < ε →
    y ≠ a ∧ ‖y - a‖ < r ∧ ∃ θ ∈ Ioo (hi₁ - 2 * Real.pi) lo₁, y = polar a ‖y - a‖ θ

/-- The unique crossing of a windowed arc with a small circle. -/
theorem crossing_of_win {a : ℂ} {C : Set ℂ} {lo hi r ρ : ℝ}
    (win : ∀ z ∈ C, z ≠ a → ‖z - a‖ < r → ∃ θ ∈ Ioo lo hi, z = polar a ‖z - a‖ θ)
    (ex : ∀ ρ ∈ Ioo 0 r, ∃ z ∈ C, ‖z - a‖ = ρ)
    (uniq : ∀ z ∈ C, ∀ z' ∈ C, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z') (hρ : ρ ∈ Ioo 0 r) :
    ∃ ψ ∈ Ioo lo hi, polar a ρ ψ ∈ C ∧ ∀ z ∈ C, ‖z - a‖ = ρ → z = polar a ρ ψ := by
  obtain ⟨z₀, hz₀, hn⟩ := ex ρ hρ
  have hz₀a : z₀ ≠ a := by intro h; rw [h, sub_self, norm_zero] at hn; exact hρ.1.ne hn
  obtain ⟨θ, hθ, hz⟩ := win z₀ hz₀ hz₀a (hn ▸ hρ.2)
  rw [hn] at hz
  refine ⟨θ, hθ, hz ▸ hz₀, fun z hzC hzn => ?_⟩
  rw [uniq z hzC z₀ hz₀ (hzn ▸ hρ.2) (hzn.trans hn.symm), hz]

theorem polar_notMem_of {a : ℂ} {C : Set ℂ} {ρ ψ θ : ℝ} (hρ : 0 < ρ)
    (hψ : ∀ z ∈ C, ‖z - a‖ = ρ → z = polar a ρ ψ) (h0 : θ ≠ ψ) (h1 : |θ - ψ| < 2 * Real.pi) :
    polar a ρ θ ∉ C := by
  intro h
  obtain ⟨n, hn⟩ := angle_eq_of_polar_eq hρ (hψ _ h (norm_polar_sub a hρ.le θ))
  exact not_mem_lattice h0 h1 n hn

namespace Win2

variable {a : ℂ} (D : Win2 a)

noncomputable def ray (τ : ℝ) : Set ℂ := (fun t => polar a t τ) '' Ioo 0 D.r

theorem isPreconnected_ray (τ : ℝ) : IsPreconnected (D.ray τ) :=
  isPreconnected_Ioo.image _ (continuous_polar_radius a τ).continuousOn

theorem ray_nonempty (τ : ℝ) : (D.ray τ).Nonempty :=
  ⟨_, D.r / 2, ⟨by linarith [D.hr], by linarith [D.hr]⟩, rfl⟩

theorem subset_face_of_mem {T : Set ℂ} (hT : IsPreconnected T) (hTr : ∀ z ∈ T, ‖z - a‖ < D.r)
    (hoff : ∀ z ∈ T, z ∉ D.C₀ ∧ z ∉ D.C₁) {F : Set ℂ} (hF : F = D.F₀ ∨ F = D.F₁) {y : ℂ}
    (hyT : y ∈ T) (hyF : y ∈ F) : T ⊆ F := by
  have hcov : T ⊆ D.F₀ ∪ D.F₁ := fun z hz => D.cover z (hTr z hz) (hoff z hz).1 (hoff z hz).2
  rcases hT.subset_or_subset D.open₀ D.open₁ D.disj hcov with h | h <;> rcases hF with rfl | rfl
  · exact h
  · exact absurd (h hyT) (D.disj.notMem_of_mem_right hyF)
  · exact absurd (h hyT) (D.disj.notMem_of_mem_left hyF)
  · exact h

theorem crossings {ρ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) :
    ∃ ψ₀ ∈ Ioo D.lo₀ D.hi₀, ∃ ψ₁ ∈ Ioo D.lo₁ D.hi₁, polar a ρ ψ₀ ∈ D.C₀ ∧
      (∀ z ∈ D.C₀, ‖z - a‖ = ρ → z = polar a ρ ψ₀) ∧
      (∀ z ∈ D.C₁, ‖z - a‖ = ρ → z = polar a ρ ψ₁) := by
  obtain ⟨ψ₀, h₀, m₀, u₀⟩ := crossing_of_win D.win₀ D.ex₀ D.uniq₀ hρ
  obtain ⟨ψ₁, h₁, -, u₁⟩ := crossing_of_win D.win₁ D.ex₁ D.uniq₁ hρ
  exact ⟨ψ₀, h₀, ψ₁, h₁, m₀, u₀, u₁⟩

/-- On the circle of radius `ρ`, an angle in a gap between the two crossings is off both arcs. -/
theorem gap_off {ρ ψ₀ ψ₁ L U : ℝ} (hρ : 0 < ρ)
    (u₀ : ∀ z ∈ D.C₀, ‖z - a‖ = ρ → z = polar a ρ ψ₀)
    (u₁ : ∀ z ∈ D.C₁, ‖z - a‖ = ρ → z = polar a ρ ψ₁) (o1 : ψ₀ < ψ₁) (o2 : ψ₁ < ψ₀ + 2 * Real.pi)
    (hLU : (L = ψ₀ ∧ U = ψ₁) ∨ (L = ψ₁ ∧ U = ψ₀ + 2 * Real.pi)) {θ : ℝ} (hθ : θ ∈ Ioo L U) :
    polar a ρ θ ∉ D.C₀ ∧ polar a ρ θ ∉ D.C₁ := by
  have hp := Real.pi_pos
  obtain ⟨h1, h2⟩ := hθ
  rcases hLU with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact ⟨polar_notMem_of hρ u₀ (by intro h; linarith) (abs_lt.mpr ⟨by linarith, by linarith⟩),
      polar_notMem_of hρ u₁ (by intro h; linarith) (abs_lt.mpr ⟨by linarith, by linarith⟩)⟩
  · exact ⟨polar_notMem_of hρ u₀ (by intro h; linarith) (abs_lt.mpr ⟨by linarith, by linarith⟩),
      polar_notMem_of hρ u₁ (by intro h; linarith) (abs_lt.mpr ⟨by linarith, by linarith⟩)⟩

/-- Gap `0` target: the whole ray at `τ ∈ [hi₀, lo₁]` is off the arcs. -/
theorem ray_off0 {τ : ℝ} (hτ : τ ∈ Icc D.hi₀ D.lo₁) : ∀ z ∈ D.ray τ, z ∉ D.C₀ ∧ z ∉ D.C₁ := by
  rintro _ ⟨t, ht, rfl⟩
  obtain ⟨ψ₀, h₀, ψ₁, h₁, -, u₀, u₁⟩ := D.crossings ht
  have := D.o01; have := D.o10
  exact D.gap_off ht.1 u₀ u₁ (by linarith [h₀.2, h₁.1]) (by linarith [h₁.2, h₀.1])
    (Or.inl ⟨rfl, rfl⟩) ⟨by linarith [h₀.2, hτ.1], by linarith [h₁.1, hτ.2]⟩

theorem ray_off1 {τ : ℝ} (hτ : τ ∈ Icc D.hi₁ (D.lo₀ + 2 * Real.pi)) :
    ∀ z ∈ D.ray τ, z ∉ D.C₀ ∧ z ∉ D.C₁ := by
  rintro _ ⟨t, ht, rfl⟩
  obtain ⟨ψ₀, h₀, ψ₁, h₁, -, u₀, u₁⟩ := D.crossings ht
  have := D.o01; have := D.o10
  exact D.gap_off ht.1 u₀ u₁ (by linarith [h₀.2, h₁.1]) (by linarith [h₁.2, h₀.1])
    (Or.inr ⟨rfl, rfl⟩) ⟨by linarith [h₁.2, hτ.1], by linarith [h₀.1, hτ.2]⟩

/-- The walk along a circle inside a gap, then out along the ray. -/
theorem walk {ρ ψ₀ ψ₁ L U θ τ : ℝ} (hρ : ρ ∈ Ioo 0 D.r)
    (u₀ : ∀ z ∈ D.C₀, ‖z - a‖ = ρ → z = polar a ρ ψ₀)
    (u₁ : ∀ z ∈ D.C₁, ‖z - a‖ = ρ → z = polar a ρ ψ₁) (o1 : ψ₀ < ψ₁) (o2 : ψ₁ < ψ₀ + 2 * Real.pi)
    (hLU : (L = ψ₀ ∧ U = ψ₁) ∨ (L = ψ₁ ∧ U = ψ₀ + 2 * Real.pi)) (hθ : θ ∈ Ioo L U)
    (hτ : τ ∈ Ioo L U) (hray : ∀ z ∈ D.ray τ, z ∉ D.C₀ ∧ z ∉ D.C₁) {F : Set ℂ}
    (hF : F = D.F₀ ∨ F = D.F₁) (hk : polar a ρ θ ∈ F) : D.ray τ ⊆ F := by
  set S := (fun θ' => polar a ρ θ') '' uIcc θ τ
  have hS : IsPreconnected S :=
    isPreconnected_uIcc.image _ (continuous_polar_angle a ρ).continuousOn
  have hSoff : ∀ z ∈ S, z ∉ D.C₀ ∧ z ∉ D.C₁ := by
    rintro _ ⟨θ', hθ', rfl⟩
    exact D.gap_off hρ.1 u₀ u₁ o1 o2 hLU (ordConnected_Ioo.uIcc_subset hθ hτ hθ')
  have hmeet : polar a ρ τ ∈ S ∩ D.ray τ := ⟨⟨τ, right_mem_uIcc, rfl⟩, ⟨ρ, hρ, rfl⟩⟩
  have hT : IsPreconnected (S ∪ D.ray τ) := hS.union _ hmeet.1 hmeet.2 (D.isPreconnected_ray τ)
  have hTr : ∀ z ∈ S ∪ D.ray τ, ‖z - a‖ < D.r := by
    rintro _ (⟨θ', -, rfl⟩ | ⟨t, ht, rfl⟩)
    · rw [norm_polar_sub a hρ.1.le]; exact hρ.2
    · rw [norm_polar_sub a ht.1.le]; exact ht.2
  exact subset_union_right.trans (D.subset_face_of_mem hT hTr
    (fun z hz => hz.elim (hSoff z) (hray z)) hF (Or.inl ⟨θ, left_mem_uIcc, rfl⟩) hk)

/-- A face touching arc `0` contains one of the two target rays. -/
theorem at_arc {τ₀ τ₁ : ℝ} (h0 : τ₀ ∈ Icc D.hi₀ D.lo₁) (h1 : τ₁ ∈ Icc D.hi₁ (D.lo₀ + 2 * Real.pi))
    {F : Set ℂ} (hF : F = D.F₀ ∨ F = D.F₁)
    (hcl : ∀ x ∈ D.C₀, x ≠ a → ‖x - a‖ < D.r → x ∈ closure F) :
    D.ray τ₀ ⊆ F ∨ D.ray τ₁ ⊆ F := by
  have hr := D.hr
  obtain ⟨x, hx, hnx⟩ := D.ex₀ (D.r / 2) ⟨by linarith, by linarith⟩
  have hxa : x ≠ a := by intro h; rw [h, sub_self, norm_zero] at hnx; linarith
  obtain ⟨ε, hε, hball⟩ := D.loc x hx hxa (by rw [hnx]; linarith)
  obtain ⟨y, hyF, hyx⟩ := Metric.mem_closure_iff.mp (hcl x hx hxa (by rw [hnx]; linarith)) ε hε
  rw [dist_comm] at hyx
  obtain ⟨hya, hyr, θ, hθ, hy⟩ := hball y hyx
  set ρ := ‖y - a‖
  have hρ : ρ ∈ Ioo 0 D.r := ⟨norm_pos_iff.mpr (sub_ne_zero.mpr hya), hyr⟩
  rw [hy] at hyF
  obtain ⟨ψ₀, h₀, ψ₁, h₁, m₀, u₀, u₁⟩ := D.crossings hρ
  have := D.o01; have := D.o10
  have o1 : ψ₀ < ψ₁ := by linarith [h₀.2, h₁.1]
  have o2 : ψ₁ < ψ₀ + 2 * Real.pi := by linarith [h₁.2, h₀.1]
  rcases lt_trichotomy θ ψ₀ with h | h | h
  · right
    rw [← SectorData.polar_add_two_pi] at hyF
    exact D.walk hρ u₀ u₁ o1 o2 (Or.inr ⟨rfl, rfl⟩)
      ⟨by linarith [hθ.1, h₁.2], by linarith⟩ ⟨by linarith [h₁.2, h1.1], by linarith [h₀.1, h1.2]⟩
      (D.ray_off1 h1) hF hyF
  · subst h
    have : polar a ρ θ ∈ D.F₀ ∪ D.F₁ := by rcases hF with rfl | rfl; exacts [Or.inl hyF, Or.inr hyF]
    exact absurd m₀ (D.miss₀.notMem_of_mem_left this)
  · left
    exact D.walk hρ u₀ u₁ o1 o2 (Or.inl ⟨rfl, rfl⟩) ⟨h, by linarith [hθ.2, h₁.1]⟩
      ⟨by linarith [h₀.2, h0.1], by linarith [h₁.1, h0.2]⟩ (D.ray_off0 h0) hF hyF

/-- **The windowed two-arc theorem.** -/
theorem sides {τ₀ τ₁ : ℝ} (h0 : τ₀ ∈ Icc D.hi₀ D.lo₁) (h1 : τ₁ ∈ Icc D.hi₁ (D.lo₀ + 2 * Real.pi)) :
    (D.ray τ₀ ⊆ D.F₀ ∧ D.ray τ₁ ⊆ D.F₁) ∨ (D.ray τ₀ ⊆ D.F₁ ∧ D.ray τ₁ ⊆ D.F₀) := by
  have a0 := D.at_arc h0 h1 (Or.inl rfl) fun x hx hxa hr => (D.adj x hx hxa hr).1
  have a1 := D.at_arc h0 h1 (Or.inr rfl) fun x hx hxa hr => (D.adj x hx hxa hr).2
  have dis : ∀ {S : Set ℂ}, S.Nonempty → S ⊆ D.F₀ → ¬ S ⊆ D.F₁ :=
    fun ⟨p, hp⟩ h₀ h₁ => D.disj.notMem_of_mem_left (h₀ hp) (h₁ hp)
  by_cases h : D.ray τ₀ ⊆ D.F₀
  · exact Or.inl ⟨h, a1.resolve_left (dis (D.ray_nonempty τ₀) h)⟩
  · have h' := a0.resolve_left h
    exact Or.inr ⟨a1.resolve_right (dis (D.ray_nonempty τ₁) h'), h'⟩

end Win2

section two

variable {a : ℂ} {b₀ b₁ : ℂ} (c₀ : Path a b₀) (c₁ : Path a b₁) (v₀ v₁ : ℂ) (β₀ β₁ : ℝ)
  (F₀ F₁ : Set ℂ)

/-- Building the windowed data for two C¹ arcs with distinct tangent angles. -/
theorem exists_win2 (h₀ : Injective c₀) (h₁ : Injective c₁) (n₀ : v₀ ≠ 0) (n₁ : v₁ ≠ 0)
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁)
    (e₀ : v₀ = ‖v₀‖ * exp (β₀ * I)) (e₁ : v₁ = ‖v₁‖ * exp (β₁ * I))
    {α : ℝ} (hα : 0 < α) (hα1 : α < 1) (g1 : 3 * α < β₁ - β₀) (g2 : 3 * α < β₀ + 2 * Real.pi - β₁)
    (open₀ : IsOpen F₀) (open₁ : IsOpen F₁) (disj : Disjoint F₀ F₁)
    (miss₀ : Disjoint (F₀ ∪ F₁) (range c₀)) (miss₁ : Disjoint (F₀ ∪ F₁) (range c₁))
    (cover : ∃ ρ > 0, ∀ z, ‖z - a‖ < ρ → z ∉ range c₀ → z ∉ range c₁ → z ∈ F₀ ∨ z ∈ F₁)
    (adj : ∀ x ∈ range c₀, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁) :
    ∃ D : Win2 a, D.lo₀ = β₀ - α ∧ D.hi₀ = β₀ + α ∧ D.lo₁ = β₁ - α ∧ D.hi₁ = β₁ + α ∧
      D.F₀ = F₀ ∧ D.F₁ = F₁ := by
  have hπ := Real.pi_gt_three
  have rc : ∀ {b : ℂ} (c : Path a b) (v : ℂ), Injective c → v ≠ 0 → C1Start c v → ∃ r > 0,
      (∀ z ∈ range c, z ≠ a → ‖z - a‖ < r → |arg ((z - a) / v)| < α) ∧
      (∀ ρ ∈ Ioo 0 r, ∃ z ∈ range c, ‖z - a‖ = ρ) ∧
      (∀ z ∈ range c, ∀ z' ∈ range c, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z') := by
    intro b c v hinj hv0 hC1
    obtain ⟨γ', δ, hδ, h0, hd0, hd, hc⟩ := hC1
    rw [← h0] at hd0
    have h := radial_control hinj hδ hd0 hd hc (by rw [h0]; exact hv0) hα
    rwa [h0] at h
  obtain ⟨r₀, hr₀, w₀, x₀, u₀⟩ := rc c₀ v₀ h₀ n₀ d₀
  obtain ⟨r₁, hr₁, w₁, x₁, u₁⟩ := rc c₁ v₁ h₁ n₁ d₁
  obtain ⟨ρc, hρc, cover⟩ := cover
  set R := min (min r₀ r₁) ρc
  have hR0 : R ≤ r₀ := (min_le_left _ _).trans (min_le_left _ _)
  have hR1 : R ≤ r₁ := (min_le_left _ _).trans (min_le_right _ _)
  have hRc : R ≤ ρc := min_le_right _ _
  have hRpos : 0 < R := lt_min (lt_min hr₀ hr₁) hρc
  refine ⟨{
    C₀ := range c₀, C₁ := range c₁, lo₀ := β₀ - α, hi₀ := β₀ + α, lo₁ := β₁ - α, hi₁ := β₁ + α,
    r := R, F₀ := F₀, F₁ := F₁, hr := hRpos,
    o01 := by linarith, o10 := by linarith,
    win₀ := fun z hz hza hzr => ?_, win₁ := fun z hz hza hzr => ?_,
    ex₀ := fun ρ hρ => x₀ ρ ⟨hρ.1, lt_of_lt_of_le hρ.2 hR0⟩,
    ex₁ := fun ρ hρ => x₁ ρ ⟨hρ.1, lt_of_lt_of_le hρ.2 hR1⟩,
    uniq₀ := fun z hz z' hz' hzr => u₀ z hz z' hz' (lt_of_lt_of_le hzr hR0),
    uniq₁ := fun z hz z' hz' hzr => u₁ z hz z' hz' (lt_of_lt_of_le hzr hR1),
    open₀ := open₀, open₁ := open₁, disj := disj, miss₀ := miss₀, miss₁ := miss₁,
    cover := fun z hz => cover z (lt_of_lt_of_le hz hRc),
    adj := fun x hx hxa _ => adj x hx hxa, loc := fun x hx hxa hxr => ?_ },
    rfl, rfl, rfl, rfl, rfl, rfl⟩
  · have h := w₀ z hz hza (lt_of_lt_of_le hzr hR0)
    exact ⟨_, ⟨by linarith [(abs_lt.mp h).1], by linarith [(abs_lt.mp h).2]⟩, eq_polar_of_dir e₀ n₀⟩
  · have h := w₁ z hz hza (lt_of_lt_of_le hzr hR1)
    exact ⟨_, ⟨by linarith [(abs_lt.mp h).1], by linarith [(abs_lt.mp h).2]⟩, eq_polar_of_dir e₁ n₁⟩
  · have hwx := w₀ x hx hxa (lt_of_lt_of_le hxr hR0)
    obtain ⟨ε, hε, h⟩ := loc_helper hxa hxr n₀ hα hwx (by linarith) isOpen_univ (mem_univ x)
    refine ⟨ε, hε, fun y hy => ?_⟩
    obtain ⟨hya, hyr, hd, -⟩ := h y hy
    exact ⟨hya, hyr, _, ⟨by linarith [(abs_lt.mp hd).1, (abs_lt.mp hwx).1],
      by linarith [(abs_lt.mp hd).2, (abs_lt.mp hwx).2]⟩, eq_polar_of_dir e₀ n₀⟩

/-- **Two C¹ arcs at a corner.** For directions `φ₀` in the sector `(β₀, β₁)` and `φ₁` in the sector
`(β₁, β₀ + 2π)`, the two radial segments lie, near `a`, in different faces. -/
theorem two_arc_sectors (h₀ : Injective c₀) (h₁ : Injective c₁) (n₀ : v₀ ≠ 0) (n₁ : v₁ ≠ 0)
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁)
    (e₀ : v₀ = ‖v₀‖ * exp (β₀ * I)) (e₁ : v₁ = ‖v₁‖ * exp (β₁ * I))
    (open₀ : IsOpen F₀) (open₁ : IsOpen F₁) (disj : Disjoint F₀ F₁)
    (miss₀ : Disjoint (F₀ ∪ F₁) (range c₀)) (miss₁ : Disjoint (F₀ ∪ F₁) (range c₁))
    (cover : ∃ ρ > 0, ∀ z, ‖z - a‖ < ρ → z ∉ range c₀ → z ∉ range c₁ → z ∈ F₀ ∨ z ∈ F₁)
    (adj : ∀ x ∈ range c₀, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁)
    {φ₀ φ₁ : ℝ} (hφ₀ : φ₀ ∈ Ioo β₀ β₁) (hφ₁ : φ₁ ∈ Ioo β₁ (β₀ + 2 * Real.pi)) :
    ∃ r > 0, (∀ t ∈ Ioo 0 r, polar a t φ₀ ∈ F₀ ∧ polar a t φ₁ ∈ F₁) ∨
      (∀ t ∈ Ioo 0 r, polar a t φ₀ ∈ F₁ ∧ polar a t φ₁ ∈ F₀) := by
  set m := min (min (φ₀ - β₀) (β₁ - φ₀)) (min (φ₁ - β₁) (β₀ + 2 * Real.pi - φ₁))
  have hm : 0 < m := lt_min (lt_min (by linarith [hφ₀.1]) (by linarith [hφ₀.2]))
    (lt_min (by linarith [hφ₁.1]) (by linarith [hφ₁.2]))
  have m1 : m ≤ φ₀ - β₀ := (min_le_left _ _).trans (min_le_left _ _)
  have m2 : m ≤ β₁ - φ₀ := (min_le_left _ _).trans (min_le_right _ _)
  have m3 : m ≤ φ₁ - β₁ := (min_le_right _ _).trans (min_le_left _ _)
  have m4 : m ≤ β₀ + 2 * Real.pi - φ₁ := (min_le_right _ _).trans (min_le_right _ _)
  set α := min (m / 4) (1 / 2)
  have hα : 0 < α := lt_min (by positivity) (by norm_num)
  have hle : α ≤ m / 4 := min_le_left _ _
  have hα1 : α < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
  obtain ⟨D, hlo₀, hhi₀, hlo₁, hhi₁, hF₀, hF₁⟩ := exists_win2 c₀ c₁ v₀ v₁ β₀ β₁ F₀ F₁ h₀ h₁ n₀ n₁
    d₀ d₁ e₀ e₁ hα hα1 (by linarith) (by linarith) open₀ open₁ disj miss₀ miss₁ cover adj
  have t0 : φ₀ ∈ Icc D.hi₀ D.lo₁ := by rw [hhi₀, hlo₁]; constructor <;> linarith
  have t1 : φ₁ ∈ Icc D.hi₁ (D.lo₀ + 2 * Real.pi) := by rw [hhi₁, hlo₀]; constructor <;> linarith
  refine ⟨D.r, D.hr, ?_⟩
  rcases D.sides t0 t1 with ⟨k0, k1⟩ | ⟨k0, k1⟩
  · exact Or.inl fun t ht => ⟨hF₀ ▸ k0 ⟨t, ht, rfl⟩, hF₁ ▸ k1 ⟨t, ht, rfl⟩⟩
  · exact Or.inr fun t ht => ⟨hF₁ ▸ k0 ⟨t, ht, rfl⟩, hF₀ ▸ k1 ⟨t, ht, rfl⟩⟩

/-- Radial control for one C¹ arc, at window `α`. -/
theorem radial_window {b : ℂ} (c : Path a b) (v : ℂ) (hinj : Injective c) (hv0 : v ≠ 0)
    (hC1 : C1Start c v) {α : ℝ} (hα : 0 < α) : ∃ r > 0,
      (∀ z ∈ range c, z ≠ a → ‖z - a‖ < r → |arg ((z - a) / v)| < α) ∧
      (∀ ρ ∈ Ioo 0 r, ∃ z ∈ range c, ‖z - a‖ = ρ) := by
  obtain ⟨γ', δ, hδ, h0, hd0, hd, hc⟩ := hC1
  rw [← h0] at hd0
  have h := radial_control hinj hδ hd0 hd hc (by rw [h0]; exact hv0) hα
  rw [h0] at h
  obtain ⟨r, hr, h1, h2, -⟩ := h
  exact ⟨r, hr, h1, h2⟩

/-- **Two arcs and a witness arc.** In the setting of `two_arc_sectors`, a third C¹ arc `c₂` leaves `a` strictly
inside the sector `(β₁, β₀ + 2π)` and lies, near `a`, in the face `F₁`. Then the other sector `(β₀, β₁)` lies near `a`
in `F₀`. -/
theorem two_arc_third (h₀ : Injective c₀) (h₁ : Injective c₁) (n₀ : v₀ ≠ 0) (n₁ : v₁ ≠ 0)
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁)
    (e₀ : v₀ = ‖v₀‖ * exp (β₀ * I)) (e₁ : v₁ = ‖v₁‖ * exp (β₁ * I))
    (open₀ : IsOpen F₀) (open₁ : IsOpen F₁) (disj : Disjoint F₀ F₁)
    (miss₀ : Disjoint (F₀ ∪ F₁) (range c₀)) (miss₁ : Disjoint (F₀ ∪ F₁) (range c₁))
    (cover : ∃ ρ > 0, ∀ z, ‖z - a‖ < ρ → z ∉ range c₀ → z ∉ range c₁ → z ∈ F₀ ∨ z ∈ F₁)
    (adj : ∀ x ∈ range c₀, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁)
    {b₂ : ℂ} (c₂ : Path a b₂) {v₂ : ℂ} {β₂ : ℝ} (h₂ : Injective c₂) (n₂ : v₂ ≠ 0)
    (d₂ : C1Start c₂ v₂) (e₂ : v₂ = ‖v₂‖ * exp (β₂ * I)) (hβ₂ : β₂ ∈ Ioo β₁ (β₀ + 2 * Real.pi))
    (side₂ : ∃ ρ > 0, ∀ x ∈ range c₂, x ≠ a → ‖x - a‖ < ρ → x ∈ F₁)
    {φ : ℝ} (hφ : φ ∈ Ioo β₀ β₁) :
    ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F₀ := by
  set m := min (min (φ - β₀) (β₁ - φ)) (min (β₂ - β₁) (β₀ + 2 * Real.pi - β₂))
  have hm : 0 < m := lt_min (lt_min (by linarith [hφ.1]) (by linarith [hφ.2]))
    (lt_min (by linarith [hβ₂.1]) (by linarith [hβ₂.2]))
  have m1 : m ≤ φ - β₀ := (min_le_left _ _).trans (min_le_left _ _)
  have m2 : m ≤ β₁ - φ := (min_le_left _ _).trans (min_le_right _ _)
  have m3 : m ≤ β₂ - β₁ := (min_le_right _ _).trans (min_le_left _ _)
  have m4 : m ≤ β₀ + 2 * Real.pi - β₂ := (min_le_right _ _).trans (min_le_right _ _)
  set α := min (m / 4) (1 / 2)
  have hα : 0 < α := lt_min (by positivity) (by norm_num)
  have hle : α ≤ m / 4 := min_le_left _ _
  have hα1 : α < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
  obtain ⟨D, hlo₀, hhi₀, hlo₁, hhi₁, hF₀, hF₁⟩ := exists_win2 c₀ c₁ v₀ v₁ β₀ β₁ F₀ F₁ h₀ h₁ n₀ n₁
    d₀ d₁ e₀ e₁ hα hα1 (by linarith) (by linarith) open₀ open₁ disj miss₀ miss₁ cover adj
  have t0 : φ ∈ Icc D.hi₀ D.lo₁ := by rw [hhi₀, hlo₁]; constructor <;> linarith
  obtain ⟨r₂, hr₂, w₂, x₂⟩ := radial_window c₂ v₂ h₂ n₂ d₂ hα
  obtain ⟨ρ₂, hρ₂, s₂⟩ := side₂
  have hDr := D.hr
  set ρ' := min (min D.r r₂) ρ₂ / 2
  have hρ'0 : 0 < ρ' := by positivity
  have hρ'1 : ρ' < D.r := by
    have := (min_le_left _ _).trans (min_le_left (D.r) r₂) |>.trans_lt' (show ρ' < min (min D.r r₂) ρ₂ by
      simp only [ρ']; linarith [lt_min (lt_min hDr hr₂) hρ₂])
    exact this
  have hρ'2 : ρ' < r₂ := by
    have h := lt_min (lt_min hDr hr₂) hρ₂
    have : ρ' < min (min D.r r₂) ρ₂ := by simp only [ρ']; linarith
    exact this.trans_le ((min_le_left _ _).trans (min_le_right _ _))
  have hρ'3 : ρ' < ρ₂ := by
    have h := lt_min (lt_min hDr hr₂) hρ₂
    have : ρ' < min (min D.r r₂) ρ₂ := by simp only [ρ']; linarith
    exact this.trans_le (min_le_right _ _)
  obtain ⟨x, hx, hxn⟩ := x₂ ρ' ⟨hρ'0, hρ'2⟩
  have hxa : x ≠ a := by intro h; rw [h, sub_self, norm_zero] at hxn; linarith
  have hw := w₂ x hx hxa (by rw [hxn]; exact hρ'2)
  have hxp := eq_polar_of_dir (a := a) (z := x) e₂ n₂
  rw [hxn] at hxp
  set θ := β₂ + arg ((x - a) / v₂)
  have t1 : θ ∈ Icc D.hi₁ (D.lo₀ + 2 * Real.pi) := by
    rw [hhi₁, hlo₀]; constructor <;> linarith [(abs_lt.mp hw).1, (abs_lt.mp hw).2]
  have hxF₁ := s₂ x hx hxa (by rw [hxn]; exact hρ'3)
  rcases D.sides t0 t1 with ⟨k0, -⟩ | ⟨-, k1⟩
  · exact ⟨D.r, D.hr, fun t ht => hF₀ ▸ k0 ⟨t, ht, rfl⟩⟩
  · exfalso
    have : x ∈ F₀ := by rw [hxp, ← hF₀]; exact k1 ⟨ρ', ⟨hρ'0, hρ'1⟩, rfl⟩
    exact disj.notMem_of_mem_left this hxF₁

end two

/-- **Two C¹ arcs at a corner of a Jordan curve.** `c₀, c₁` from `a` to `b`, meeting only at `a, b`, C¹ at `a` with
tangent angles `β₀, β₁`. For directions `φ₀ ∈ (β₀, β₁)` and `φ₁ ∈ (β₁, β₀ + 2π)`, near `a` one radial
segment is in the inside and the other in the outside of `range c₀ ∪ range c₁`. -/
theorem corner_sectors {a b : ℂ} {c₀ c₁ : Path a b} {v₀ v₁ : ℂ} {β₀ β₁ : ℝ}
    (h₀ : Injective c₀) (h₁ : Injective c₁) (h₀₁ : range c₀ ∩ range c₁ = {a, b})
    (n₀ : v₀ ≠ 0) (n₁ : v₁ ≠ 0) (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁)
    (e₀ : v₀ = ‖v₀‖ * exp (β₀ * I)) (e₁ : v₁ = ‖v₁‖ * exp (β₁ * I))
    {φ₀ φ₁ : ℝ} (hφ₀ : φ₀ ∈ Ioo β₀ β₁) (hφ₁ : φ₁ ∈ Ioo β₁ (β₀ + 2 * Real.pi)) :
    ∃ r > 0,
      (∀ t ∈ Ioo 0 r, polar a t φ₀ ∈ inside (range c₀ ∪ range c₁) ∧
        polar a t φ₁ ∈ outside (range c₀ ∪ range c₁)) ∨
      (∀ t ∈ Ioo 0 r, polar a t φ₀ ∈ outside (range c₀ ∪ range c₁) ∧
        polar a t φ₁ ∈ inside (range c₀ ∪ range c₁)) := by
  have hJ : IsJordanCurve (range c₀ ∪ range c₁) :=
    isJordanCurve_range_union_range_of_inter_eq_pair h₀ h₁ h₀₁
  have hIO := disjoint_inside_outside (range c₀ ∪ range c₁)
  have mI : Disjoint (inside (range c₀ ∪ range c₁)) (range c₀ ∪ range c₁) := disjoint_inside _
  have mO : Disjoint (outside (range c₀ ∪ range c₁)) (range c₀ ∪ range c₁) :=
    disjoint_compl_left.mono_right subset_filledHull
  refine two_arc_sectors c₀ c₁ v₀ v₁ β₀ β₁ _ _ h₀ h₁ n₀ n₁ d₀ d₁ e₀ e₁
    (isOpen_inside hJ.isClosed) (isOpen_outside hJ) hIO
    (disjoint_union_left.mpr ⟨mI.mono_right subset_union_left, mO.mono_right subset_union_left⟩)
    (disjoint_union_left.mpr ⟨mI.mono_right subset_union_right, mO.mono_right subset_union_right⟩)
    ⟨1, one_pos, fun z _ hz₀ hz₁ => ?_⟩ (fun x hx _ => ?_) hφ₀ hφ₁
  · have : z ∈ inside (range c₀ ∪ range c₁) ∪ outside (range c₀ ∪ range c₁) := by
      rw [← compl_eq_inside_union_outside]; rintro (h | h) <;> contradiction
    exact this
  · exact mem_closure_inside_outside hJ (Or.inl hx)

end L33
