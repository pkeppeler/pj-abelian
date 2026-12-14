import L33Topology.ThreeSectors

/-!
# C3, cusp case (lines/L10/NOTES.md sec. 11.4, Y side, parent-cusp pattern)

In the parent-cusp case two arcs leave the vertex along the same ray `ρ_a`. NOTES separates them
by the line `l_a`: "each arc lies in its outer triangle, which has a side on `l_a`, and by strict
convexity it meets `l_a` only at `z`; so `α₁(a)` and `α₂(a)` lie in opposite open half-planes of
`l_a`".

The general core (`WinData`): three arcs at `a` with open angular windows `(lo i, hi i)` in
cyclic order, windows allowed to touch (`hi 0 ≤ lo 1`, ...). Every radial segment at an angle `τ`
in the closed gap between consecutive windows lies, near `a`, in the face between the two arcs.
The strict case of `three_sectors` is the special case of windows `β i ± α`. The cusp case has
windows `(β - α, β)` and `(β, β + α)`, which touch at `β`, the common tangent.

`L33.cusp_sectors`: two arcs `c₁, c₂` C¹ at `a` with the same tangent direction `v`, `c₁` near `a`
in the open half-plane left of `v` and `c₂` near `a` in the one right of it (only near `a`: the arcs
may share their far endpoint, so a global half-plane condition would be contradictory; an earlier
version, 9cd76e5, stated it globally and was vacuous, referee R30), and a third C¹ arc `c₃` with a
different tangent angle `β₃ ∈ (β, β + 2π)`. Then the rays strictly between `β` and `β₃` lie in the
face between `c₁` and `c₃`, the rays strictly between `β₃` and `β + 2π` in the face between `c₃`
and `c₂`, and the ray along the common tangent in the cusp face between `c₂` and `c₁`.
-/

open Set Function Filter Topology Complex Metric

namespace L33

open SectorData (Between between_free between_convex polar_add_two_pi)

/-- Data for the windowed three-sector argument. -/
structure WinData (a : ℂ) where
  C : Fin 3 → Set ℂ
  lo : Fin 3 → ℝ
  hi : Fin 3 → ℝ
  r : ℝ
  F : Fin 3 → Set ℂ
  hr : 0 < r
  o01 : hi 0 ≤ lo 1
  o12 : hi 1 ≤ lo 2
  o20 : hi 2 ≤ lo 0 + 2 * Real.pi
  win : ∀ i, ∀ z ∈ C i, z ≠ a → ‖z - a‖ < r → ∃ θ ∈ Ioo (lo i) (hi i), z = polar a ‖z - a‖ θ
  ex : ∀ i, ∀ ρ ∈ Ioo 0 r, ∃ z ∈ C i, ‖z - a‖ = ρ
  uniq : ∀ i, ∀ z ∈ C i, ∀ z' ∈ C i, ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z'
  Fopen : ∀ k, IsOpen (F k)
  Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l)
  Fmiss : ∀ k i, Disjoint (F k) (C i)
  Fcover : ∀ z, (∀ i, z ∉ C i) → ∃ k, z ∈ F k
  adj : ∀ i, ∀ x ∈ C i, x ≠ a → ‖x - a‖ < r → x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))
  loc0 : ∀ x ∈ C 0, x ≠ a → ‖x - a‖ < r → ∃ ε > 0, ∀ y, dist y x < ε →
    y ≠ a ∧ ‖y - a‖ < r ∧ ∃ θ ∈ Ioo (hi 2 - 2 * Real.pi) (lo 1), y = polar a ‖y - a‖ θ
  loc1 : ∀ x ∈ C 1, x ≠ a → ‖x - a‖ < r → ∃ ε > 0, ∀ y, dist y x < ε →
    y ≠ a ∧ ‖y - a‖ < r ∧ ∃ θ ∈ Ioo (hi 0) (lo 2), y = polar a ‖y - a‖ θ
  loc2 : ∀ x ∈ C 2, x ≠ a → ‖x - a‖ < r → ∃ ε > 0, ∀ y, dist y x < ε →
    y ≠ a ∧ ‖y - a‖ < r ∧ ∃ θ ∈ Ioo (hi 1) (lo 0 + 2 * Real.pi), y = polar a ‖y - a‖ θ

namespace WinData

variable {a : ℂ} (D : WinData a)

noncomputable def ray (τ : ℝ) : Set ℂ := (fun t => polar a t τ) '' Ioo 0 D.r

theorem isPreconnected_ray (τ : ℝ) : IsPreconnected (D.ray τ) :=
  isPreconnected_Ioo.image _ (continuous_polar_radius a τ).continuousOn

theorem ray_nonempty (τ : ℝ) : (D.ray τ).Nonempty :=
  ⟨_, D.r / 2, ⟨by linarith [D.hr], by linarith [D.hr]⟩, rfl⟩

theorem subset_face_of_mem {T : Set ℂ} (hT : IsPreconnected T) (hoff : ∀ z ∈ T, ∀ i, z ∉ D.C i)
    {k : Fin 3} {y : ℂ} (hyT : y ∈ T) (hyk : y ∈ D.F k) : T ⊆ D.F k := by
  have hcov : T ⊆ D.F 0 ∪ (D.F 1 ∪ D.F 2) := by
    intro z hz
    obtain ⟨k, hk⟩ := D.Fcover z (hoff z hz)
    fin_cases k
    · exact Or.inl hk
    · exact Or.inr (Or.inl hk)
    · exact Or.inr (Or.inr hk)
  have hd : Disjoint (D.F 0) (D.F 1 ∪ D.F 2) :=
    disjoint_union_right.mpr ⟨D.Fdisj 0 1 (by decide), D.Fdisj 0 2 (by decide)⟩
  have one : ∃ l, T ⊆ D.F l := by
    rcases hT.subset_or_subset (D.Fopen 0) ((D.Fopen 1).union (D.Fopen 2)) hd hcov with h | h
    · exact ⟨0, h⟩
    · rcases hT.subset_or_subset (D.Fopen 1) (D.Fopen 2) (D.Fdisj 1 2 (by decide)) h with h' | h'
      · exact ⟨1, h'⟩
      · exact ⟨2, h'⟩
  obtain ⟨l, hl⟩ := one
  by_cases hkl : k = l
  · subst hkl; exact hl
  · exact absurd (hl hyT) ((D.Fdisj k l hkl).notMem_of_mem_left hyk)

theorem crossings {ρ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) :
    ∃ ψ : Fin 3 → ℝ, (∀ i, ψ i ∈ Ioo (D.lo i) (D.hi i)) ∧ (∀ i, polar a ρ (ψ i) ∈ D.C i) ∧
      (∀ i, ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ (ψ i)) := by
  have h : ∀ i, ∃ ψ ∈ Ioo (D.lo i) (D.hi i), polar a ρ ψ ∈ D.C i ∧
      ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ ψ := by
    intro i
    obtain ⟨z₀, hz₀, hn⟩ := D.ex i ρ hρ
    have hz₀a : z₀ ≠ a := by intro h; rw [h, sub_self, norm_zero] at hn; exact hρ.1.ne hn
    obtain ⟨θ, hθ, hz⟩ := D.win i z₀ hz₀ hz₀a (hn ▸ hρ.2)
    rw [hn] at hz
    refine ⟨θ, hθ, hz ▸ hz₀, fun z hzC hzn => ?_⟩
    rw [D.uniq i z hzC z₀ hz₀ (hzn ▸ hρ.2) (hzn.trans hn.symm), hz]
  choose ψ hψ using h
  exact ⟨ψ, fun i => (hψ i).1, fun i => (hψ i).2.1, fun i => (hψ i).2.2⟩

theorem ord {ψ : Fin 3 → ℝ} (h : ∀ i, ψ i ∈ Ioo (D.lo i) (D.hi i)) :
    ψ 0 < ψ 1 ∧ ψ 1 < ψ 2 ∧ ψ 2 < ψ 0 + 2 * Real.pi := by
  have := D.o01; have := D.o12; have := D.o20
  have h0 := h 0; have h1 := h 1; have h2 := h 2
  exact ⟨by linarith [h0.2, h1.1], by linarith [h1.2, h2.1], by linarith [h2.2, h0.1]⟩

theorem polar_notMem {ρ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) {ψ : Fin 3 → ℝ}
    (hψ : ∀ i, ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ (ψ i)) {θ : ℝ}
    (hθ : ∀ i, θ ≠ ψ i ∧ |θ - ψ i| < 2 * Real.pi) (i : Fin 3) : polar a ρ θ ∉ D.C i := by
  intro h
  obtain ⟨n, hn⟩ := angle_eq_of_polar_eq hρ.1 (hψ i _ h (norm_polar_sub a hρ.1.le θ))
  exact not_mem_lattice (hθ i).1 (hθ i).2 n hn

/-- The target of gap `j` lies in gap `j` at every radius. -/
def Target (j : Fin 3) (τ : ℝ) : Prop :=
  ∀ ψ' : Fin 3 → ℝ, (∀ i, ψ' i ∈ Ioo (D.lo i) (D.hi i)) → Between ψ' j τ

theorem target0 {τ : ℝ} (h : τ ∈ Icc (D.hi 0) (D.lo 1)) : D.Target 0 τ := fun ψ' hψ' =>
  Or.inl ⟨rfl, by linarith [(hψ' 0).2, h.1], by linarith [(hψ' 1).1, h.2]⟩

theorem target1 {τ : ℝ} (h : τ ∈ Icc (D.hi 1) (D.lo 2)) : D.Target 1 τ := fun ψ' hψ' =>
  Or.inr (Or.inl ⟨rfl, by linarith [(hψ' 1).2, h.1], by linarith [(hψ' 2).1, h.2]⟩)

theorem target2 {τ : ℝ} (h : τ ∈ Icc (D.hi 2) (D.lo 0 + 2 * Real.pi)) : D.Target 2 τ :=
  fun ψ' hψ' => Or.inr (Or.inr ⟨rfl, by linarith [(hψ' 2).2, h.1], by linarith [(hψ' 0).1, h.2]⟩)

/-- The walk along a circle. -/
theorem ray_subset_of_mem {ρ θ τ : ℝ} (hρ : ρ ∈ Ioo 0 D.r) {ψ : Fin 3 → ℝ}
    (hψI : ∀ i, ψ i ∈ Ioo (D.lo i) (D.hi i))
    (hψ : ∀ i, ∀ z ∈ D.C i, ‖z - a‖ = ρ → z = polar a ρ (ψ i)) {j : Fin 3}
    (hθ : Between ψ j θ) (hτ : D.Target j τ) {k : Fin 3} (hk : polar a ρ θ ∈ D.F k) :
    D.ray τ ⊆ D.F k := by
  obtain ⟨o1, o2, o3⟩ := D.ord hψI
  set S := (fun θ' => polar a ρ θ') '' uIcc θ τ
  have hS : IsPreconnected S :=
    isPreconnected_uIcc.image _ (continuous_polar_angle a ρ).continuousOn
  have hSoff : ∀ z ∈ S, ∀ i, z ∉ D.C i := by
    rintro _ ⟨θ', hθ', rfl⟩ i
    exact D.polar_notMem hρ hψ (between_free o1 o2 o3 (between_convex hθ (hτ ψ hψI) θ' hθ')) i
  have hRoff : ∀ z ∈ D.ray τ, ∀ i, z ∉ D.C i := by
    rintro _ ⟨t, ht, rfl⟩ i
    obtain ⟨ψ', hψ'I, -, hψ'⟩ := D.crossings ht
    obtain ⟨p1, p2, p3⟩ := D.ord hψ'I
    exact D.polar_notMem ht hψ' (between_free p1 p2 p3 (hτ ψ' hψ'I)) i
  have hmeet : polar a ρ τ ∈ S ∩ D.ray τ := ⟨⟨τ, right_mem_uIcc, rfl⟩, ⟨ρ, hρ, rfl⟩⟩
  have hT : IsPreconnected (S ∪ D.ray τ) := hS.union _ hmeet.1 hmeet.2 (D.isPreconnected_ray τ)
  exact subset_union_right.trans (D.subset_face_of_mem hT
    (fun z hz => hz.elim (hSoff z) (hRoff z)) (Or.inl ⟨θ, left_mem_uIcc, rfl⟩) hk)

/-- A face touching arc `i` has a point near it in the localisation window of `i`. -/
theorem near_arc {i k : Fin 3} {L U : ℝ}
    (hloc : ∀ x ∈ D.C i, x ≠ a → ‖x - a‖ < D.r → ∃ ε > 0, ∀ y, dist y x < ε →
      y ≠ a ∧ ‖y - a‖ < D.r ∧ ∃ θ ∈ Ioo L U, y = polar a ‖y - a‖ θ)
    (hcl : ∀ x ∈ D.C i, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    ∃ ρ ∈ Ioo 0 D.r, ∃ θ ∈ Ioo L U, polar a ρ θ ∈ D.F k := by
  have hr := D.hr
  obtain ⟨x, hx, hnx⟩ := D.ex i (D.r / 2) ⟨by linarith, by linarith⟩
  have hxa : x ≠ a := by intro h; rw [h, sub_self, norm_zero] at hnx; linarith
  obtain ⟨ε, hε, hball⟩ := hloc x hx hxa (by rw [hnx]; linarith)
  obtain ⟨y, hyF, hyx⟩ := Metric.mem_closure_iff.mp (hcl x hx hxa (by rw [hnx]; linarith)) ε hε
  rw [dist_comm] at hyx
  obtain ⟨hya, hyr, θ, hθ, hy⟩ := hball y hyx
  exact ⟨‖y - a‖, ⟨norm_pos_iff.mpr (sub_ne_zero.mpr hya), hyr⟩, θ, hθ, hy ▸ hyF⟩

theorem at_arc0 {k : Fin 3} {τ₀ τ₂ : ℝ} (h0 : D.Target 0 τ₀) (h2 : D.Target 2 τ₂)
    (hcl : ∀ x ∈ D.C 0, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    D.ray τ₀ ⊆ D.F k ∨ D.ray τ₂ ⊆ D.F k := by
  obtain ⟨ρ, hρ, θ, hθ, hk⟩ := D.near_arc D.loc0 hcl
  obtain ⟨ψ, hψI, hψC, hψ⟩ := D.crossings hρ
  have := D.o01; have := D.o20
  rcases lt_trichotomy θ (ψ 0) with h | h | h
  · right
    rw [← polar_add_two_pi] at hk
    exact D.ray_subset_of_mem hρ hψI hψ
      (Or.inr (Or.inr ⟨rfl, by linarith [hθ.1, (hψI 2).2], by linarith⟩)) h2 hk
  · subst h; exact absurd (hψC 0) ((D.Fmiss k 0).notMem_of_mem_left hk)
  · left
    exact D.ray_subset_of_mem hρ hψI hψ (Or.inl ⟨rfl, h, by linarith [hθ.2, (hψI 1).1]⟩) h0 hk

theorem at_arc1 {k : Fin 3} {τ₀ τ₁ : ℝ} (h0 : D.Target 0 τ₀) (h1 : D.Target 1 τ₁)
    (hcl : ∀ x ∈ D.C 1, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    D.ray τ₀ ⊆ D.F k ∨ D.ray τ₁ ⊆ D.F k := by
  obtain ⟨ρ, hρ, θ, hθ, hk⟩ := D.near_arc D.loc1 hcl
  obtain ⟨ψ, hψI, hψC, hψ⟩ := D.crossings hρ
  rcases lt_trichotomy θ (ψ 1) with h | h | h
  · left
    exact D.ray_subset_of_mem hρ hψI hψ
      (Or.inl ⟨rfl, by linarith [hθ.1, (hψI 0).2], h⟩) h0 hk
  · subst h; exact absurd (hψC 1) ((D.Fmiss k 1).notMem_of_mem_left hk)
  · right
    exact D.ray_subset_of_mem hρ hψI hψ
      (Or.inr (Or.inl ⟨rfl, h, by linarith [hθ.2, (hψI 2).1]⟩)) h1 hk

theorem at_arc2 {k : Fin 3} {τ₁ τ₂ : ℝ} (h1 : D.Target 1 τ₁) (h2 : D.Target 2 τ₂)
    (hcl : ∀ x ∈ D.C 2, x ≠ a → ‖x - a‖ < D.r → x ∈ closure (D.F k)) :
    D.ray τ₁ ⊆ D.F k ∨ D.ray τ₂ ⊆ D.F k := by
  obtain ⟨ρ, hρ, θ, hθ, hk⟩ := D.near_arc D.loc2 hcl
  obtain ⟨ψ, hψI, hψC, hψ⟩ := D.crossings hρ
  rcases lt_trichotomy θ (ψ 2) with h | h | h
  · left
    exact D.ray_subset_of_mem hρ hψI hψ
      (Or.inr (Or.inl ⟨rfl, by linarith [hθ.1, (hψI 1).2], h⟩)) h1 hk
  · subst h; exact absurd (hψC 2) ((D.Fmiss k 2).notMem_of_mem_left hk)
  · right
    exact D.ray_subset_of_mem hρ hψI hψ
      (Or.inr (Or.inr ⟨rfl, h, by linarith [hθ.2, (hψI 0).1]⟩)) h2 hk

/-- **The windowed three-sector theorem.** -/
theorem sectors {τ₀ τ₁ τ₂ : ℝ} (h0 : τ₀ ∈ Icc (D.hi 0) (D.lo 1))
    (h1 : τ₁ ∈ Icc (D.hi 1) (D.lo 2)) (h2 : τ₂ ∈ Icc (D.hi 2) (D.lo 0 + 2 * Real.pi)) :
    D.ray τ₀ ⊆ D.F 0 ∧ D.ray τ₁ ⊆ D.F 1 ∧ D.ray τ₂ ⊆ D.F 2 := by
  have t0 := D.target0 h0; have t1 := D.target1 h1; have t2 := D.target2 h2
  have a00 := D.at_arc0 t0 t2 fun x hx hxa hr => (D.adj 0 x hx hxa hr).1
  have a02 := D.at_arc0 t0 t2 fun x hx hxa hr => (D.adj 0 x hx hxa hr).2
  have a11 := D.at_arc1 t0 t1 fun x hx hxa hr => (D.adj 1 x hx hxa hr).1
  have a10 := D.at_arc1 t0 t1 fun x hx hxa hr => (D.adj 1 x hx hxa hr).2
  have a22 := D.at_arc2 t1 t2 fun x hx hxa hr => (D.adj 2 x hx hxa hr).1
  have a21 := D.at_arc2 t1 t2 fun x hx hxa hr => (D.adj 2 x hx hxa hr).2
  have dis : ∀ {k l : Fin 3} {S : Set ℂ}, k ≠ l → S.Nonempty → S ⊆ D.F k → ¬ S ⊆ D.F l :=
    fun hkl ⟨p, hp⟩ hk hl => (D.Fdisj _ _ hkl).notMem_of_mem_left (hk hp) (hl hp)
  have n0 := D.ray_nonempty τ₀; have n1 := D.ray_nonempty τ₁; have n2 := D.ray_nonempty τ₂
  by_cases h : D.ray τ₀ ⊆ D.F 0
  · refine ⟨h, ?_, ?_⟩
    · rcases a11 with h' | h'
      · exact absurd h' (dis (by decide) n0 h)
      · exact h'
    · rcases a02 with h' | h'
      · exact absurd h' (dis (by decide) n0 h)
      · exact h'
  · exfalso
    have h2' := a00.resolve_left h
    have h1' := a10.resolve_left h
    rcases a21 with h' | h'
    · exact dis (by decide) n1 h1' h'
    · exact dis (by decide) n2 h2' h'

end WinData

theorem arg_pos_of_im_pos {z : ℂ} (h : 0 < z.im) : 0 < arg z := by
  rcases (arg_nonneg_iff.mpr h.le).lt_or_eq with h' | h'
  · exact h'
  · exfalso
    have := (arg_eq_zero_iff.mp h'.symm).2
    linarith

/-- Localisation near a point `x ≠ a` of an arc: nearby points stay off `a`, inside radius `r`,
with direction close to that of `x`, and in any given open set containing `x`. -/
theorem loc_helper {a x v : ℂ} {r α : ℝ} (hxa : x ≠ a) (hxr : ‖x - a‖ < r) (hv : v ≠ 0)
    (hα : 0 < α) (hw : |arg ((x - a) / v)| < α) (hαπ : α < Real.pi) {P : Set ℂ} (hP : IsOpen P)
    (hxP : x ∈ P) :
    ∃ ε > 0, ∀ y, dist y x < ε → y ≠ a ∧ ‖y - a‖ < r ∧
      |arg ((y - a) / v) - arg ((x - a) / v)| < α ∧ y ∈ P := by
  have hslit : (x - a) / v ∈ slitPlane := by
    refine mem_slitPlane_iff_arg.mpr ⟨?_, div_ne_zero (sub_ne_zero.mpr hxa) hv⟩
    intro h; rw [h, abs_of_pos Real.pi_pos] at hw; linarith
  have hcont : ContinuousAt (fun z => arg ((z - a) / v)) x :=
    ContinuousAt.comp (g := arg) (f := fun z : ℂ => (z - a) / v) (continuousAt_arg hslit)
      (by fun_prop)
  obtain ⟨ε₁, hε₁, h1⟩ := Metric.continuousAt_iff.mp hcont α hα
  obtain ⟨ε₂, hε₂, h2⟩ := Metric.isOpen_iff.mp hP x hxP
  have hxa' : 0 < ‖x - a‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hxa)
  refine ⟨min (min ε₁ ε₂) (min (‖x - a‖ / 2) ((r - ‖x - a‖) / 2)),
    lt_min (lt_min hε₁ hε₂) (lt_min (by linarith) (by linarith)), fun y hy => ?_⟩
  have hy1 : dist y x < ε₁ := lt_of_lt_of_le hy ((min_le_left _ _).trans (min_le_left _ _))
  have hy2 : dist y x < ε₂ := lt_of_lt_of_le hy ((min_le_left _ _).trans (min_le_right _ _))
  have hy3 : dist y x < ‖x - a‖ / 2 :=
    lt_of_lt_of_le hy ((min_le_right _ _).trans (min_le_left _ _))
  have hy4 : dist y x < (r - ‖x - a‖) / 2 :=
    lt_of_lt_of_le hy ((min_le_right _ _).trans (min_le_right _ _))
  rw [dist_eq_norm] at hy3 hy4
  have t1 : ‖x - a‖ ≤ ‖x - y‖ + ‖y - a‖ := by
    calc ‖x - a‖ = ‖(x - y) + (y - a)‖ := by ring_nf
      _ ≤ _ := norm_add_le _ _
  have t2 : ‖y - a‖ ≤ ‖y - x‖ + ‖x - a‖ := by
    calc ‖y - a‖ = ‖(y - x) + (x - a)‖ := by ring_nf
      _ ≤ _ := norm_add_le _ _
  rw [← norm_neg (x - y), neg_sub] at t1
  refine ⟨fun h => ?_, by linarith, ?_, h2 hy2⟩
  · rw [h, norm_sub_rev] at hy3; linarith
  · have := h1 hy1; rwa [Real.dist_eq] at this

section cusp

variable {a : ℂ} {b : Fin 3 → ℂ} (c : ∀ i, Path a (b i)) (v : Fin 3 → ℂ) (β β₃ : ℝ)
  (F : Fin 3 → Set ℂ)

set_option linter.unusedSimpArgs false in
/-- Building the windowed data in the cusp configuration. Arc `0` and arc `1` have the common
tangent angle `β`, arc `0` right of it and arc `1` left of it; arc `2` has angle `β₃`. -/
theorem exists_cuspData (hinj : ∀ i, Injective (c i)) (hv0 : ∀ i, v i ≠ 0)
    (hC1 : ∀ i, C1Start (c i) (v i)) (e0 : v 0 = ‖v 0‖ * exp (β * I))
    (e1 : v 1 = ‖v 1‖ * exp (β * I)) (e2 : v 2 = ‖v 2‖ * exp (β₃ * I))
    (s0 : ∃ ρ₀ > 0, ∀ z ∈ range (c 0), z ≠ a → ‖z - a‖ < ρ₀ → ((z - a) / v 0).im < 0)
    (s1 : ∃ ρ₁ > 0, ∀ z ∈ range (c 1), z ≠ a → ‖z - a‖ < ρ₁ → 0 < ((z - a) / v 1).im)
    {α : ℝ} (hα : 0 < α) (hα1 : α < 1) (g1 : 3 * α < β₃ - β) (g2 : 3 * α < β + 2 * Real.pi - β₃)
    (Fopen : ∀ k, IsOpen (F k)) (Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l))
    (Fmiss : ∀ k i, Disjoint (F k) (range (c i)))
    (Fcover : ∀ z, (∀ i, z ∉ range (c i)) → ∃ k, z ∈ F k)
    (adj : ∀ i, ∀ x ∈ range (c i), x ≠ a → x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))) :
    ∃ D : WinData a, D.lo = ![β - α, β, β₃ - α] ∧ D.hi = ![β, β + α, β₃ + α] ∧ D.F = F := by
  have hπ := Real.pi_gt_three
  have hrad : ∀ i, ∃ r > 0,
      (∀ z ∈ range (c i), z ≠ a → ‖z - a‖ < r → |arg ((z - a) / v i)| < α) ∧
      (∀ ρ ∈ Ioo 0 r, ∃ z ∈ range (c i), ‖z - a‖ = ρ) ∧
      (∀ z ∈ range (c i), ∀ z' ∈ range (c i), ‖z - a‖ < r → ‖z - a‖ = ‖z' - a‖ → z = z') := by
    intro i
    obtain ⟨γ', δ, hδ, h0, hd0, hd, hc⟩ := hC1 i
    rw [← h0] at hd0
    have h := radial_control (hinj i) hδ hd0 hd hc (by rw [h0]; exact hv0 i) hα
    rwa [h0] at h
  choose r hr hwin hex huniq using hrad
  obtain ⟨ρ₀, hρ₀, s0⟩ := s0
  obtain ⟨ρ₁, hρ₁, s1⟩ := s1
  set R := min (min (r 0) (min (r 1) (r 2))) (min ρ₀ ρ₁)
  have hRle : ∀ i, R ≤ r i := by
    intro i
    refine (min_le_left _ _).trans ?_
    fin_cases i
    · exact min_le_left _ _
    · exact (min_le_right _ _).trans (min_le_left _ _)
    · exact (min_le_right _ _).trans (min_le_right _ _)
  have hR0 : R ≤ ρ₀ := (min_le_right _ _).trans (min_le_left _ _)
  have hR1 : R ≤ ρ₁ := (min_le_right _ _).trans (min_le_right _ _)
  have hRpos : 0 < R := lt_min (lt_min (hr 0) (lt_min (hr 1) (hr 2))) (lt_min hρ₀ hρ₁)
  have hw : ∀ i, ∀ z ∈ range (c i), z ≠ a → ‖z - a‖ < R → |arg ((z - a) / v i)| < α :=
    fun i z hz hza hzr => hwin i z hz hza (lt_of_lt_of_le hzr (hRle i))
  have rep : ∀ i {γ : ℝ}, v i = ‖v i‖ * exp (γ * I) → ∀ z,
      z = polar a ‖z - a‖ (γ + arg ((z - a) / v i)) :=
    fun i γ e z => eq_polar_of_dir e (hv0 i)
  -- half-planes are open
  have o0 : IsOpen {z : ℂ | ((z - a) / v 0).im < 0} :=
    isOpen_lt (by fun_prop) continuous_const
  have o1 : IsOpen {z : ℂ | 0 < ((z - a) / v 1).im} :=
    isOpen_lt continuous_const (by fun_prop)
  refine ⟨{
    C := fun i => range (c i), lo := ![β - α, β, β₃ - α], hi := ![β, β + α, β₃ + α], r := R,
    F := F, hr := hRpos,
    o01 := by simp
    o12 := by simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith
    o20 := by simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith
    win := ?_, ex := fun i ρ hρ => hex i ρ ⟨hρ.1, lt_of_lt_of_le hρ.2 (hRle i)⟩,
    uniq := fun i z hz z' hz' hzr => huniq i z hz z' hz' (lt_of_lt_of_le hzr (hRle i)),
    Fopen := Fopen, Fdisj := Fdisj, Fmiss := Fmiss, Fcover := Fcover,
    adj := fun i x hx hxa _ => adj i x hx hxa,
    loc0 := ?_, loc1 := ?_, loc2 := ?_ }, rfl, rfl, rfl⟩
  · intro i z hz hza hzr
    fin_cases i
    · have h : |arg ((z - a) / v 0)| < α := hw 0 z hz hza hzr
      have hneg := arg_neg_iff.mpr (s0 z hz hza (lt_of_lt_of_le hzr hR0))
      show ∃ θ ∈ Ioo (β - α) β, z = polar a ‖z - a‖ θ
      exact ⟨_, ⟨by linarith [(abs_lt.mp h).1], by linarith⟩, rep 0 e0 z⟩
    · have h : |arg ((z - a) / v 1)| < α := hw 1 z hz hza hzr
      have hpos := arg_pos_of_im_pos (s1 z hz hza (lt_of_lt_of_le hzr hR1))
      show ∃ θ ∈ Ioo β (β + α), z = polar a ‖z - a‖ θ
      exact ⟨_, ⟨by linarith, by linarith [(abs_lt.mp h).2]⟩, rep 1 e1 z⟩
    · have h : |arg ((z - a) / v 2)| < α := hw 2 z hz hza hzr
      show ∃ θ ∈ Ioo (β₃ - α) (β₃ + α), z = polar a ‖z - a‖ θ
      exact ⟨_, ⟨by linarith [(abs_lt.mp h).1], by linarith [(abs_lt.mp h).2]⟩, rep 2 e2 z⟩
  · intro x hx hxa hxr
    obtain ⟨ε, hε, h⟩ := loc_helper hxa hxr (hv0 0) hα (hw 0 x hx hxa hxr) (by linarith) o0
      (s0 x hx hxa (lt_of_lt_of_le hxr hR0))
    refine ⟨ε, hε, fun y hy => ?_⟩
    obtain ⟨hya, hyr, hd, hyP⟩ := h y hy
    have hwx := hw 0 x hx hxa hxr
    have hneg := arg_neg_iff.mpr (show ((y - a) / v 0).im < 0 from hyP)
    refine ⟨hya, hyr, _, ⟨?_, ?_⟩, rep 0 e0 y⟩
    · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith [(abs_lt.mp hd).1, (abs_lt.mp hwx).1]
    · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith
  · intro x hx hxa hxr
    obtain ⟨ε, hε, h⟩ := loc_helper hxa hxr (hv0 1) hα (hw 1 x hx hxa hxr) (by linarith) o1
      (s1 x hx hxa (lt_of_lt_of_le hxr hR1))
    refine ⟨ε, hε, fun y hy => ?_⟩
    obtain ⟨hya, hyr, hd, hyP⟩ := h y hy
    have hwx := hw 1 x hx hxa hxr
    have hpos := arg_pos_of_im_pos (show 0 < ((y - a) / v 1).im from hyP)
    refine ⟨hya, hyr, _, ⟨?_, ?_⟩, rep 1 e1 y⟩
    · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith
    · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith [(abs_lt.mp hd).2, (abs_lt.mp hwx).2]
  · intro x hx hxa hxr
    obtain ⟨ε, hε, h⟩ := loc_helper hxa hxr (hv0 2) hα (hw 2 x hx hxa hxr) (by linarith)
      isOpen_univ (mem_univ x)
    refine ⟨ε, hε, fun y hy => ?_⟩
    obtain ⟨hya, hyr, hd, -⟩ := h y hy
    have hwx := hw 2 x hx hxa hxr
    refine ⟨hya, hyr, _, ⟨?_, ?_⟩, rep 2 e2 y⟩
    · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith [(abs_lt.mp hd).1, (abs_lt.mp hwx).1]
    · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; linarith [(abs_lt.mp hd).2, (abs_lt.mp hwx).2]

/-- **C3, cusp case.** -/
theorem cusp_sectors (hinj : ∀ i, Injective (c i)) (hv0 : ∀ i, v i ≠ 0)
    (hC1 : ∀ i, C1Start (c i) (v i)) (e0 : v 0 = ‖v 0‖ * exp (β * I))
    (e1 : v 1 = ‖v 1‖ * exp (β * I)) (e2 : v 2 = ‖v 2‖ * exp (β₃ * I))
    (s0 : ∃ ρ₀ > 0, ∀ z ∈ range (c 0), z ≠ a → ‖z - a‖ < ρ₀ → ((z - a) / v 0).im < 0)
    (s1 : ∃ ρ₁ > 0, ∀ z ∈ range (c 1), z ≠ a → ‖z - a‖ < ρ₁ → 0 < ((z - a) / v 1).im)
    (o1 : β < β₃) (o2 : β₃ < β + 2 * Real.pi)
    (Fopen : ∀ k, IsOpen (F k)) (Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l))
    (Fmiss : ∀ k i, Disjoint (F k) (range (c i)))
    (Fcover : ∀ z, (∀ i, z ∉ range (c i)) → ∃ k, z ∈ F k)
    (adj : ∀ i, ∀ x ∈ range (c i), x ≠ a → x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))) :
    (∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t β ∈ F 0) ∧
      (∀ φ ∈ Ioo β β₃, ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 1) ∧
      (∀ φ ∈ Ioo β₃ (β + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 2) := by
  have key : ∀ m : ℝ, 0 < m → m ≤ β₃ - β → m ≤ β + 2 * Real.pi - β₃ →
      ∃ D : WinData a, D.lo = ![β - min (m / 4) (1 / 2), β, β₃ - min (m / 4) (1 / 2)] ∧
        D.hi = ![β, β + min (m / 4) (1 / 2), β₃ + min (m / 4) (1 / 2)] ∧ D.F = F := by
    intro m hm h1 h2
    have hα : 0 < min (m / 4) (1 / 2) := lt_min (by positivity) (by norm_num)
    have hle : min (m / 4) (1 / 2) ≤ m / 4 := min_le_left _ _
    exact exists_cuspData c v β β₃ F hinj hv0 hC1 e0 e1 e2 s0 s1 hα
      (lt_of_le_of_lt (min_le_right _ _) (by norm_num)) (by linarith) (by linarith)
      Fopen Fdisj Fmiss Fcover adj
  have mid : ∀ (D : WinData a) τ₀ τ₁ τ₂, τ₀ ∈ Icc (D.hi 0) (D.lo 1) →
      τ₁ ∈ Icc (D.hi 1) (D.lo 2) → τ₂ ∈ Icc (D.hi 2) (D.lo 0 + 2 * Real.pi) →
      (∀ t ∈ Ioo 0 D.r, polar a t τ₀ ∈ D.F 0) ∧ (∀ t ∈ Ioo 0 D.r, polar a t τ₁ ∈ D.F 1) ∧
        (∀ t ∈ Ioo 0 D.r, polar a t τ₂ ∈ D.F 2) := by
    intro D τ₀ τ₁ τ₂ h0 h1 h2
    obtain ⟨k0, k1, k2⟩ := D.sectors h0 h1 h2
    exact ⟨fun t ht => k0 ⟨t, ht, rfl⟩, fun t ht => k1 ⟨t, ht, rfl⟩, fun t ht => k2 ⟨t, ht, rfl⟩⟩
  refine ⟨?_, fun φ hφ => ?_, fun φ hφ => ?_⟩
  · set m := min (β₃ - β) (β + 2 * Real.pi - β₃)
    have hm : 0 < m := lt_min (by linarith) (by linarith)
    obtain ⟨D, hlo, hhi, hF⟩ := key m hm (min_le_left _ _) (min_le_right _ _)
    have hα := lt_min (show 0 < m / 4 by positivity) (show (0 : ℝ) < 1 / 2 by norm_num)
    have hle : min (m / 4) (1 / 2) ≤ m / 4 := min_le_left _ _
    have hm1 : m ≤ β₃ - β := min_le_left _ _
    have hm2 : m ≤ β + 2 * Real.pi - β₃ := min_le_right _ _
    obtain ⟨k0, -, -⟩ := mid D β (β + min (m / 4) (1 / 2)) (β₃ + min (m / 4) (1 / 2))
      (by rw [hlo, hhi]; simp) (by rw [hlo, hhi]; simp; linarith)
      (by rw [hlo, hhi]; simp; linarith)
    exact ⟨D.r, D.hr, fun t ht => hF ▸ k0 t ht⟩
  · set m := min (min (β₃ - β) (β + 2 * Real.pi - β₃)) (min (φ - β) (β₃ - φ))
    have hm : 0 < m := lt_min (lt_min (by linarith) (by linarith))
      (lt_min (by linarith [hφ.1]) (by linarith [hφ.2]))
    have hm1 : m ≤ β₃ - β := (min_le_left _ _).trans (min_le_left _ _)
    have hm2 : m ≤ β + 2 * Real.pi - β₃ := (min_le_left _ _).trans (min_le_right _ _)
    have hm3 : m ≤ φ - β := (min_le_right _ _).trans (min_le_left _ _)
    have hm4 : m ≤ β₃ - φ := (min_le_right _ _).trans (min_le_right _ _)
    obtain ⟨D, hlo, hhi, hF⟩ := key m hm hm1 hm2
    have hle : min (m / 4) (1 / 2) ≤ m / 4 := min_le_left _ _
    have hα := lt_min (show 0 < m / 4 by positivity) (show (0 : ℝ) < 1 / 2 by norm_num)
    obtain ⟨-, k1, -⟩ := mid D β φ (β₃ + min (m / 4) (1 / 2))
      (by rw [hlo, hhi]; simp) (by rw [hlo, hhi]; simp; constructor <;> linarith)
      (by rw [hlo, hhi]; simp; linarith)
    exact ⟨D.r, D.hr, fun t ht => hF ▸ k1 t ht⟩
  · set m := min (min (β₃ - β) (β + 2 * Real.pi - β₃)) (min (φ - β₃) (β + 2 * Real.pi - φ))
    have hm : 0 < m := lt_min (lt_min (by linarith) (by linarith))
      (lt_min (by linarith [hφ.1]) (by linarith [hφ.2]))
    have hm1 : m ≤ β₃ - β := (min_le_left _ _).trans (min_le_left _ _)
    have hm2 : m ≤ β + 2 * Real.pi - β₃ := (min_le_left _ _).trans (min_le_right _ _)
    have hm3 : m ≤ φ - β₃ := (min_le_right _ _).trans (min_le_left _ _)
    have hm4 : m ≤ β + 2 * Real.pi - φ := (min_le_right _ _).trans (min_le_right _ _)
    obtain ⟨D, hlo, hhi, hF⟩ := key m hm hm1 hm2
    have hle : min (m / 4) (1 / 2) ≤ m / 4 := min_le_left _ _
    have hα := lt_min (show 0 < m / 4 by positivity) (show (0 : ℝ) < 1 / 2 by norm_num)
    obtain ⟨-, -, k2⟩ := mid D β (β + min (m / 4) (1 / 2)) φ
      (by rw [hlo, hhi]; simp) (by rw [hlo, hhi]; simp; linarith)
      (by rw [hlo, hhi]; simp; constructor <;> linarith)
    exact ⟨D.r, D.hr, fun t ht => hF ▸ k2 t ht⟩

/-- **C3 for a theta-curve, cusp case.** `c₁, c₂` leave `a` along the same tangent direction `v`
(near `a`: `c₁` left of it, `c₂` right of it), `c` (the arc crossing the inside of `c₁ ∪ c₂`) at a different
angle `β₃ ∈ (β, β + 2π)`. Near `a`: the common tangent ray lies in the outside of `c₁ ∪ c₂` (the
cusp face), the sector from `β` to `β₃` in the inside of `c₁ ∪ c`, and the sector from `β₃` to
`β + 2π` in the inside of `c₂ ∪ c`. -/
theorem theta_cusp {b : ℂ} {c₁ c₂ c : Path a b} {v₁ v₂ v₃ : ℂ}
    (h₁ : Injective c₁) (h₂ : Injective c₂) (hc : Injective c)
    (h₁₂ : range c₁ ∩ range c₂ = {a, b}) (h₁c : range c₁ ∩ range c = {a, b})
    (h₂c : range c₂ ∩ range c = {a, b})
    (hin : (range c ∩ inside (range c₁ ∪ range c₂)).Nonempty)
    (d₁ : C1Start c₁ v₁) (d₂ : C1Start c₂ v₂) (d : C1Start c v₃)
    (n₁ : v₁ ≠ 0) (n₂ : v₂ ≠ 0) (n : v₃ ≠ 0)
    (e₁ : v₁ = ‖v₁‖ * exp (β * I)) (e₂ : v₂ = ‖v₂‖ * exp (β * I)) (e : v₃ = ‖v₃‖ * exp (β₃ * I))
    (s₁ : ∃ ρ₁ > 0, ∀ z ∈ range c₁, z ≠ a → ‖z - a‖ < ρ₁ → 0 < ((z - a) / v₁).im)
    (s₂ : ∃ ρ₂ > 0, ∀ z ∈ range c₂, z ≠ a → ‖z - a‖ < ρ₂ → ((z - a) / v₂).im < 0)
    (o1 : β < β₃) (o2 : β₃ < β + 2 * Real.pi) :
    (∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t β ∈ outside (range c₁ ∪ range c₂)) ∧
      (∀ φ ∈ Ioo β β₃, ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ inside (range c₁ ∪ range c)) ∧
      (∀ φ ∈ Ioo β₃ (β + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r,
        polar a t φ ∈ inside (range c₂ ∪ range c)) := by
  obtain ⟨oO, oI₁, oI₂, dOI₁, dOI₂, dI₁I₂, mO₁, mO₂, mO, mI₁₁, mI₁₂, mI₁, mI₂₁, mI₂₂, mI₂,
    cov, a₁, a₂, a₃⟩ := theta_faces h₁ h₂ hc h₁₂ h₁c h₂c hin
  exact cusp_sectors (b := fun _ => b) ![c₂, c₁, c] ![v₂, v₁, v₃] β β₃
    ![outside (range c₁ ∪ range c₂), inside (range c₁ ∪ range c), inside (range c₂ ∪ range c)]
    (fun i => by fin_cases i <;> assumption) (fun i => by fin_cases i <;> assumption)
    (fun i => by fin_cases i <;> assumption) e₂ e₁ e s₂ s₁ o1 o2
    (fun k => by fin_cases k <;> assumption)
    (fun k l hkl => by
      fin_cases k <;> fin_cases l <;>
        (first | exact absurd rfl hkl | assumption | exact Disjoint.symm (by assumption)))
    (fun k i => by fin_cases k <;> fin_cases i <;> assumption)
    (fun z hz => by
      rcases cov z (hz 1) (hz 0) (hz 2) with h | h | h
      exacts [⟨0, h⟩, ⟨1, h⟩, ⟨2, h⟩])
    (fun i x hx _ => by
      fin_cases i
      · exact ⟨(a₂ x hx).1, (a₂ x hx).2⟩
      · exact ⟨(a₁ x hx).2, (a₁ x hx).1⟩
      · exact ⟨(a₃ x hx).2, (a₃ x hx).1⟩)

end cusp

end L33
