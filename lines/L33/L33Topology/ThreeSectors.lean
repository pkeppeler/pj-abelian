import L33Topology.Sectors
import L33Topology.LocalSides

/-!
# C3 (lines/L10/NOTES.md sec. 11.4): three C¹ arcs at a vertex of a theta-curve

"If three arcs leave a vertex of a theta-curve with distinct tangent rays, the three faces near
the vertex are the three sectors."

* `L33.three_sectors`: three arcs `c i` from `a`, C¹ at `a` with tangent vectors
  `v i = ‖v i‖ e^{i β i}`, `β 0 < β 1 < β 2 < β 0 + 2π`, and three faces `F i` (open, pairwise
  disjoint, missing the arcs, covering their complement, arc `i` in the closure of `F i` and
  `F (i - 1)`). Then for every angle `φ` strictly between `β j` and `β (j+1)` (cyclically), the
  segment from `a` in direction `e^{iφ}` lies in `F j` up to some positive radius.
* `L33.theta_faces`: the three faces of a theta-curve have these properties.
* `L33.theta_sectors_A`, `L33.theta_sectors_B`: the two cyclic orders, for a theta-curve.
-/

open Set Function Filter Topology Complex TauCeti

namespace L33

/-- `γ` is C¹ at its initial point with tangent vector `v`. -/
def C1Start {a b : ℂ} (γ : Path a b) (v : ℂ) : Prop :=
  ∃ γ' : ℝ → ℂ, ∃ δ > 0, γ' 0 = v ∧ HasDerivWithinAt γ.extend v (Ici 0) 0 ∧
    (∀ t ∈ Ioo 0 δ, HasDerivAt γ.extend (γ' t) t) ∧ ContinuousWithinAt γ' (Ioi 0) 0

section

variable {a : ℂ} {b : Fin 3 → ℂ} (c : ∀ i, Path a (b i)) (v : Fin 3 → ℂ) (β : Fin 3 → ℝ)
  (F : Fin 3 → Set ℂ)

/-- Building the sector data for a given window `α`. -/
theorem exists_sectorData (hinj : ∀ i, Injective (c i)) (hv0 : ∀ i, v i ≠ 0)
    (hC1 : ∀ i, C1Start (c i) (v i)) (hv : ∀ i, v i = ‖v i‖ * exp (β i * I))
    {α : ℝ} (hα : 0 < α) (g01 : 4 * α < β 1 - β 0) (g12 : 4 * α < β 2 - β 1)
    (g20 : 4 * α < β 0 + 2 * Real.pi - β 2)
    (Fopen : ∀ k, IsOpen (F k)) (Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l))
    (Fmiss : ∀ k i, Disjoint (F k) (range (c i)))
    (Fcover : ∀ z, (∀ i, z ∉ range (c i)) → ∃ k, z ∈ F k)
    (adj : ∀ i, ∀ x ∈ range (c i), x ≠ a → x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))) :
    ∃ D : SectorData a, D.β = β ∧ D.α = α ∧ D.F = F := by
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
  set R := min (r 0) (min (r 1) (r 2)) with hR
  have hRle : ∀ i, R ≤ r i := by
    intro i; fin_cases i
    · exact min_le_left _ _
    · exact (min_le_right _ _).trans (min_le_left _ _)
    · exact (min_le_right _ _).trans (min_le_right _ _)
  have hRpos : 0 < R := lt_min (hr 0) (lt_min (hr 1) (hr 2))
  refine ⟨{
    C := fun i => range (c i), v := v, β := β, r := R, α := α, F := F, hr := hRpos, hα := hα,
    hv := hv, hv0 := hv0, g01 := g01, g12 := g12, g20 := g20,
    win := fun i z hz hza hzr => hwin i z hz hza (lt_of_lt_of_le hzr (hRle i)),
    ex := fun i ρ hρ => hex i ρ ⟨hρ.1, lt_of_lt_of_le hρ.2 (hRle i)⟩,
    uniq := fun i z hz z' hz' hzr => huniq i z hz z' hz' (lt_of_lt_of_le hzr (hRle i)),
    Fopen := Fopen, Fdisj := Fdisj, Fmiss := Fmiss, Fcover := Fcover,
    adj := fun i x hx hxa _ => adj i x hx hxa }, rfl, rfl, rfl⟩

/-- **C3: three C¹ arcs at a vertex.** -/
theorem three_sectors (hinj : ∀ i, Injective (c i)) (hv0 : ∀ i, v i ≠ 0)
    (hC1 : ∀ i, C1Start (c i) (v i)) (hv : ∀ i, v i = ‖v i‖ * exp (β i * I))
    (h01 : β 0 < β 1) (h12 : β 1 < β 2) (h20 : β 2 < β 0 + 2 * Real.pi)
    (Fopen : ∀ k, IsOpen (F k)) (Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l))
    (Fmiss : ∀ k i, Disjoint (F k) (range (c i)))
    (Fcover : ∀ z, (∀ i, z ∉ range (c i)) → ∃ k, z ∈ F k)
    (adj : ∀ i, ∀ x ∈ range (c i), x ≠ a → x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))) :
    (∀ φ ∈ Ioo (β 0) (β 1), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 0) ∧
      (∀ φ ∈ Ioo (β 1) (β 2), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 1) ∧
      (∀ φ ∈ Ioo (β 2) (β 0 + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 2) := by
  -- a window adapted to `φ`, then the sector lemma
  have key : ∀ φ : ℝ, ∀ m : ℝ, 0 < m → m ≤ β 1 - β 0 → m ≤ β 2 - β 1 →
      m ≤ β 0 + 2 * Real.pi - β 2 →
      ∃ D : SectorData a, D.β = β ∧ D.α = m / 5 ∧ D.F = F := by
    intro φ m hm h1 h2 h3
    exact exists_sectorData c v β F hinj hv0 hC1 hv (by positivity) (by linarith) (by linarith)
      (by linarith) Fopen Fdisj Fmiss Fcover adj
  refine ⟨fun φ hφ => ?_, fun φ hφ => ?_, fun φ hφ => ?_⟩
  · set m := min (min (β 1 - β 0) (β 2 - β 1))
      (min (β 0 + 2 * Real.pi - β 2) (min (φ - β 0) (β 1 - φ)))
    have hm : 0 < m := lt_min (lt_min (by linarith) (by linarith))
      (lt_min (by linarith) (lt_min (by linarith [hφ.1]) (by linarith [hφ.2])))
    obtain ⟨D, hβ, hα, hF⟩ := key φ m hm (by simp [m]) (by simp [m]) (by simp [m])
    have hm4 : m ≤ φ - β 0 ∧ m ≤ β 1 - φ := ⟨by simp [m], by simp [m]⟩
    refine ⟨D.r, D.hr, fun t ht => ?_⟩
    have := D.sector_zero (φ := φ) ⟨by rw [hβ, hα]; linarith, by rw [hβ, hα]; linarith⟩
    rw [hF] at this
    exact this ⟨t, ht, rfl⟩
  · set m := min (min (β 1 - β 0) (β 2 - β 1))
      (min (β 0 + 2 * Real.pi - β 2) (min (φ - β 1) (β 2 - φ)))
    have hm : 0 < m := lt_min (lt_min (by linarith) (by linarith))
      (lt_min (by linarith) (lt_min (by linarith [hφ.1]) (by linarith [hφ.2])))
    obtain ⟨D, hβ, hα, hF⟩ := key φ m hm (by simp [m]) (by simp [m]) (by simp [m])
    have hm4 : m ≤ φ - β 1 ∧ m ≤ β 2 - φ := ⟨by simp [m], by simp [m]⟩
    refine ⟨D.r, D.hr, fun t ht => ?_⟩
    have := D.sector_one (φ := φ) ⟨by rw [hβ, hα]; linarith, by rw [hβ, hα]; linarith⟩
    rw [hF] at this
    exact this ⟨t, ht, rfl⟩
  · set m := min (min (β 1 - β 0) (β 2 - β 1))
      (min (β 0 + 2 * Real.pi - β 2) (min (φ - β 2) (β 0 + 2 * Real.pi - φ)))
    have hm : 0 < m := lt_min (lt_min (by linarith) (by linarith))
      (lt_min (by linarith) (lt_min (by linarith [hφ.1]) (by linarith [hφ.2])))
    obtain ⟨D, hβ, hα, hF⟩ := key φ m hm (by simp [m]) (by simp [m]) (by simp [m])
    have hm4 : m ≤ φ - β 2 ∧ m ≤ β 0 + 2 * Real.pi - φ := ⟨by simp [m], by simp [m]⟩
    refine ⟨D.r, D.hr, fun t ht => ?_⟩
    have := D.sector_two (φ := φ) ⟨by rw [hβ, hα]; linarith, by rw [hβ, hα]; linarith⟩
    rw [hF] at this
    exact this ⟨t, ht, rfl⟩

end

/-- Points of a Jordan curve are in the closure of its inside and of its outside. -/
theorem mem_closure_inside_outside {J : Set ℂ} (hJ : IsJordanCurve J) {x : ℂ} (hx : x ∈ J) :
    x ∈ closure (inside J) ∧ x ∈ closure (outside J) := by
  constructor
  · rw [Metric.mem_closure_iff]
    intro ε hε
    obtain ⟨y, hy1, hy2⟩ := inside_inter_nonempty hJ hx Metric.isOpen_ball (Metric.mem_ball_self hε)
    exact ⟨y, hy2, by rw [dist_comm]; exact hy1⟩
  · rw [Metric.mem_closure_iff]
    intro ε hε
    obtain ⟨y, hy1, hy2⟩ := outside_inter_nonempty hJ hx Metric.isOpen_ball (Metric.mem_ball_self hε)
    exact ⟨y, hy2, by rw [dist_comm]; exact hy1⟩

/-- **The three faces of a theta-curve.** For arcs `c₁, c₂, c` from `a` to `b`, pairwise meeting
in `{a, b}`, with `c` meeting the inside of `c₁ ∪ c₂`, the faces `outside (c₁ ∪ c₂)`,
`inside (c₁ ∪ c)`, `inside (c₂ ∪ c)` are open, pairwise disjoint, miss the three arcs, cover the
complement of the theta-curve, and each arc lies in the closure of the two faces it bounds. -/
theorem theta_faces {a b : ℂ} {c₁ c₂ c : Path a b}
    (h₁ : Injective c₁) (h₂ : Injective c₂) (hc : Injective c)
    (h₁₂ : range c₁ ∩ range c₂ = {a, b}) (h₁c : range c₁ ∩ range c = {a, b})
    (h₂c : range c₂ ∩ range c = {a, b})
    (hin : (range c ∩ inside (range c₁ ∪ range c₂)).Nonempty) :
    let O := outside (range c₁ ∪ range c₂)
    let I₁ := inside (range c₁ ∪ range c)
    let I₂ := inside (range c₂ ∪ range c)
    IsOpen O ∧ IsOpen I₁ ∧ IsOpen I₂ ∧ Disjoint O I₁ ∧ Disjoint O I₂ ∧ Disjoint I₁ I₂ ∧
      Disjoint O (range c₁) ∧ Disjoint O (range c₂) ∧ Disjoint O (range c) ∧
      Disjoint I₁ (range c₁) ∧ Disjoint I₁ (range c₂) ∧ Disjoint I₁ (range c) ∧
      Disjoint I₂ (range c₁) ∧ Disjoint I₂ (range c₂) ∧ Disjoint I₂ (range c) ∧
      (∀ z, z ∉ range c₁ → z ∉ range c₂ → z ∉ range c → z ∈ O ∨ z ∈ I₁ ∨ z ∈ I₂) ∧
      (∀ x ∈ range c₁, x ∈ closure O ∧ x ∈ closure I₁) ∧
      (∀ x ∈ range c₂, x ∈ closure O ∧ x ∈ closure I₂) ∧
      (∀ x ∈ range c, x ∈ closure I₁ ∧ x ∈ closure I₂) := by
  intro O I₁ I₂
  have hJ : IsJordanCurve (range c₁ ∪ range c₂) :=
    isJordanCurve_range_union_range_of_inter_eq_pair h₁ h₂ h₁₂
  have hJ₁ : IsJordanCurve (range c₁ ∪ range c) :=
    isJordanCurve_range_union_range_of_inter_eq_pair h₁ hc h₁c
  have hJ₂ : IsJordanCurve (range c₂ ∪ range c) :=
    isJordanCurve_range_union_range_of_inter_eq_pair h₂ hc h₂c
  obtain ⟨hd, hu⟩ := theta_curve_inside_cases h₁ h₂ hc h₁₂ h₁c h₂c hin
  have sI₁ : I₁ ⊆ inside (range c₁ ∪ range c₂) := fun p hp => hu ▸ Or.inl (Or.inl hp)
  have sI₂ : I₂ ⊆ inside (range c₁ ∪ range c₂) := fun p hp => hu ▸ Or.inl (Or.inr hp)
  have sc : range c \ {a, b} ⊆ inside (range c₁ ∪ range c₂) := fun p hp => hu ▸ Or.inr hp
  have hIO := disjoint_inside_outside (range c₁ ∪ range c₂)
  have hcF : range c ⊆ filledHull (range c₁ ∪ range c₂) := by
    intro p hp
    by_cases hab : p ∈ ({a, b} : Set ℂ)
    · refine subset_filledHull (Or.inl ?_)
      rcases hab with rfl | rfl
      exacts [c₁.source_mem_range, c₁.target_mem_range]
    · exact (sc ⟨hp, hab⟩).1
  have dO : ∀ S ⊆ filledHull (range c₁ ∪ range c₂), Disjoint O S :=
    fun S hS => disjoint_compl_left.mono_right hS
  refine ⟨isOpen_outside hJ, isOpen_inside hJ₁.isClosed, isOpen_inside hJ₂.isClosed,
    hIO.symm.mono_right sI₁, hIO.symm.mono_right sI₂, hd,
    dO _ (subset_union_left.trans subset_filledHull),
    dO _ (subset_union_right.trans subset_filledHull), dO _ hcF,
    (disjoint_inside _).mono_right subset_union_left,
    ((disjoint_inside _).mono_right subset_union_right).mono_left sI₁,
    (disjoint_inside _).mono_right subset_union_right,
    ((disjoint_inside _).mono_right subset_union_left).mono_left sI₂,
    (disjoint_inside _).mono_right subset_union_left,
    (disjoint_inside _).mono_right subset_union_right, ?_, ?_, ?_, ?_⟩
  · intro z hz1 hz2 hzc
    have : z ∈ inside (range c₁ ∪ range c₂) ∪ outside (range c₁ ∪ range c₂) := by
      rw [← compl_eq_inside_union_outside]; rintro (h | h) <;> contradiction
    rcases this with h | h
    · rw [← hu] at h
      rcases h with (h | h) | h
      · exact Or.inr (Or.inl h)
      · exact Or.inr (Or.inr h)
      · exact absurd h.1 hzc
    · exact Or.inl h
  · intro x hx
    exact ⟨(mem_closure_inside_outside hJ (Or.inl hx)).2,
      (mem_closure_inside_outside hJ₁ (Or.inl hx)).1⟩
  · intro x hx
    exact ⟨(mem_closure_inside_outside hJ (Or.inr hx)).2,
      (mem_closure_inside_outside hJ₂ (Or.inl hx)).1⟩
  · intro x hx
    exact ⟨(mem_closure_inside_outside hJ₁ (Or.inr hx)).1,
      (mem_closure_inside_outside hJ₂ (Or.inr hx)).1⟩

section theta

variable {a b : ℂ} {c₁ c₂ c : Path a b} {v₁ v₂ v : ℂ} {β₁ β₂ β : ℝ}

/-- Shared step: the theta faces feed `three_sectors` for any assignment of arcs and faces. -/
theorem theta_three {cc : Fin 3 → Path a b} {vv : Fin 3 → ℂ} {ββ : Fin 3 → ℝ} {F : Fin 3 → Set ℂ}
    (hinj : ∀ i, Injective (cc i)) (hv0 : ∀ i, vv i ≠ 0) (hC1 : ∀ i, C1Start (cc i) (vv i))
    (hv : ∀ i, vv i = ‖vv i‖ * exp (ββ i * I)) (h01 : ββ 0 < ββ 1) (h12 : ββ 1 < ββ 2)
    (h20 : ββ 2 < ββ 0 + 2 * Real.pi) (Fopen : ∀ k, IsOpen (F k))
    (Fdisj : ∀ k l, k ≠ l → Disjoint (F k) (F l)) (Fmiss : ∀ k i, Disjoint (F k) (range (cc i)))
    (Fcover : ∀ z, (∀ i, z ∉ range (cc i)) → ∃ k, z ∈ F k)
    (adj : ∀ i, ∀ x ∈ range (cc i), x ∈ closure (F i) ∧ x ∈ closure (F (i - 1))) :
    (∀ φ ∈ Ioo (ββ 0) (ββ 1), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 0) ∧
      (∀ φ ∈ Ioo (ββ 1) (ββ 2), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 1) ∧
      (∀ φ ∈ Ioo (ββ 2) (ββ 0 + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ F 2) :=
  three_sectors (b := fun _ => b) cc vv ββ F hinj hv0 hC1 hv h01 h12 h20 Fopen Fdisj Fmiss Fcover
    (fun i x hx _ => adj i x hx)

/-- **C3 for a theta-curve, cyclic order `c₁, c₂, c`** of the tangent rays at `a`: near `a` the
sector between `c₁` and `c₂` is the outside of `c₁ ∪ c₂`, the sector between `c₂` and `c` is the
inside of `c₂ ∪ c`, and the sector between `c` and `c₁` is the inside of `c₁ ∪ c`. -/
theorem theta_sectors_A (h₁ : Injective c₁) (h₂ : Injective c₂) (hc : Injective c)
    (h₁₂ : range c₁ ∩ range c₂ = {a, b}) (h₁c : range c₁ ∩ range c = {a, b})
    (h₂c : range c₂ ∩ range c = {a, b})
    (hin : (range c ∩ inside (range c₁ ∪ range c₂)).Nonempty)
    (d₁ : C1Start c₁ v₁) (d₂ : C1Start c₂ v₂) (d : C1Start c v)
    (n₁ : v₁ ≠ 0) (n₂ : v₂ ≠ 0) (n : v ≠ 0)
    (e₁ : v₁ = ‖v₁‖ * exp (β₁ * I)) (e₂ : v₂ = ‖v₂‖ * exp (β₂ * I)) (e : v = ‖v‖ * exp (β * I))
    (o₁ : β₁ < β₂) (o₂ : β₂ < β) (o₃ : β < β₁ + 2 * Real.pi) :
    (∀ φ ∈ Ioo β₁ β₂, ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ outside (range c₁ ∪ range c₂)) ∧
      (∀ φ ∈ Ioo β₂ β, ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ inside (range c₂ ∪ range c)) ∧
      (∀ φ ∈ Ioo β (β₁ + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r,
        polar a t φ ∈ inside (range c₁ ∪ range c)) := by
  obtain ⟨oO, oI₁, oI₂, dOI₁, dOI₂, dI₁I₂, mO₁, mO₂, mO, mI₁₁, mI₁₂, mI₁, mI₂₁, mI₂₂, mI₂,
    cov, a₁, a₂, a₃⟩ := theta_faces h₁ h₂ hc h₁₂ h₁c h₂c hin
  exact theta_three (cc := ![c₁, c₂, c]) (vv := ![v₁, v₂, v]) (ββ := ![β₁, β₂, β])
    (F := ![outside (range c₁ ∪ range c₂), inside (range c₂ ∪ range c),
      inside (range c₁ ∪ range c)])
    (fun i => by fin_cases i <;> assumption) (fun i => by fin_cases i <;> assumption)
    (fun i => by fin_cases i <;> assumption) (fun i => by fin_cases i <;> assumption)
    o₁ o₂ o₃ (fun k => by fin_cases k <;> assumption)
    (fun k l hkl => by
      fin_cases k <;> fin_cases l <;>
        (first | exact absurd rfl hkl | assumption | exact Disjoint.symm (by assumption)))
    (fun k i => by fin_cases k <;> fin_cases i <;> assumption)
    (fun z hz => by
      rcases cov z (hz 0) (hz 1) (hz 2) with h | h | h
      exacts [⟨0, h⟩, ⟨2, h⟩, ⟨1, h⟩])
    (fun i x hx => by
      fin_cases i
      · exact a₁ x hx
      · exact ⟨(a₂ x hx).2, (a₂ x hx).1⟩
      · exact ⟨(a₃ x hx).1, (a₃ x hx).2⟩)

/-- **C3 for a theta-curve, cyclic order `c₁, c, c₂`**: near `a` the sector between `c₁` and `c`
is the inside of `c₁ ∪ c`, the sector between `c` and `c₂` the inside of `c₂ ∪ c`, and the
sector between `c₂` and `c₁` the outside of `c₁ ∪ c₂`. -/
theorem theta_sectors_B (h₁ : Injective c₁) (h₂ : Injective c₂) (hc : Injective c)
    (h₁₂ : range c₁ ∩ range c₂ = {a, b}) (h₁c : range c₁ ∩ range c = {a, b})
    (h₂c : range c₂ ∩ range c = {a, b})
    (hin : (range c ∩ inside (range c₁ ∪ range c₂)).Nonempty)
    (d₁ : C1Start c₁ v₁) (d₂ : C1Start c₂ v₂) (d : C1Start c v)
    (n₁ : v₁ ≠ 0) (n₂ : v₂ ≠ 0) (n : v ≠ 0)
    (e₁ : v₁ = ‖v₁‖ * exp (β₁ * I)) (e₂ : v₂ = ‖v₂‖ * exp (β₂ * I)) (e : v = ‖v‖ * exp (β * I))
    (o₁ : β₁ < β) (o₂ : β < β₂) (o₃ : β₂ < β₁ + 2 * Real.pi) :
    (∀ φ ∈ Ioo β₁ β, ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ inside (range c₁ ∪ range c)) ∧
      (∀ φ ∈ Ioo β β₂, ∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈ inside (range c₂ ∪ range c)) ∧
      (∀ φ ∈ Ioo β₂ (β₁ + 2 * Real.pi), ∃ r > 0, ∀ t ∈ Ioo 0 r,
        polar a t φ ∈ outside (range c₁ ∪ range c₂)) := by
  obtain ⟨oO, oI₁, oI₂, dOI₁, dOI₂, dI₁I₂, mO₁, mO₂, mO, mI₁₁, mI₁₂, mI₁, mI₂₁, mI₂₂, mI₂,
    cov, a₁, a₂, a₃⟩ := theta_faces h₁ h₂ hc h₁₂ h₁c h₂c hin
  exact theta_three (cc := ![c₁, c, c₂]) (vv := ![v₁, v, v₂]) (ββ := ![β₁, β, β₂])
    (F := ![inside (range c₁ ∪ range c), inside (range c₂ ∪ range c),
      outside (range c₁ ∪ range c₂)])
    (fun i => by fin_cases i <;> assumption) (fun i => by fin_cases i <;> assumption)
    (fun i => by fin_cases i <;> assumption) (fun i => by fin_cases i <;> assumption)
    o₁ o₂ o₃ (fun k => by fin_cases k <;> assumption)
    (fun k l hkl => by
      fin_cases k <;> fin_cases l <;>
        (first | exact absurd rfl hkl | assumption | exact Disjoint.symm (by assumption)))
    (fun k i => by fin_cases k <;> fin_cases i <;> assumption)
    (fun z hz => by
      rcases cov z (hz 0) (hz 2) (hz 1) with h | h | h
      exacts [⟨2, h⟩, ⟨0, h⟩, ⟨1, h⟩])
    (fun i x hx => by
      fin_cases i
      · exact ⟨(a₁ x hx).2, (a₁ x hx).1⟩
      · exact ⟨(a₃ x hx).2, (a₃ x hx).1⟩
      · exact ⟨(a₂ x hx).1, (a₂ x hx).2⟩)

end theta

end L33
