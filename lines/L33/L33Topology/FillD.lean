import L33Topology.HexCone
import L33Topology.LemmaT

/-!
# `hfillD` composed: "int fill(a, m, b) is in D" (lines/L10/NOTES.md sec. 11.4, child-cusp pattern)

N 11.4 l. 937-944, at `z = z_am`, in the child-cusp pattern (P side, walls, and Y side when the two gaps' Λ_Y have the
same sign):
* a's chain arc `E1` (α₂(a)) leaves `z` along `-ρ_a` (a is smooth through `z`; N 9.1);
* `A1 = E6` leaves along `ρ_m`, and a's fill arc `E0` along `ρ_a`;
* the fill's corner is the sector `(ρ_a, ρ_m)`.

The face `D` (bounded by `E7 ∪ E5 ∪ E0 ∪ E6`) has a corner at `z` with rays `ρ_m` (A1) and `ρ_a` (E0). `E1` lies outside
`D` (it is on `J_ab`, and `D` lies in the closed hull of `J_ab`) and leaves into the reflex sector. So the convex sector
`(ρ_a, ρ_m)` is the inside of `D` near `z` (`L33.two_arc_third`), and it is also the inside of the fill near `z`
(`L33.corner_inside_cone`). A common point gives `hfillD`.

* `L33.filledHull_filledHull_subset`: `filledHull (filledHull K) ⊆ filledHull K`.
* `L33.corner_third`: `two_arc_third` in cross-product form.
* `L33.LemmaT.hfillD_of_corner`: `hfillD` from the corner data of `D` and a fill direction.
* `L33.LemmaT.hfillD_cone_P`, `L33.LemmaT.hfillD_cone_Y`: the same, with the fill direction from
  `corner_inside_cone` (fill in a set `K` inside the corner cone; LPS Thm 7.1 with the hexagon lemmas), for the two
  orientations (P side and walls: cone from `ρ_m` to `ρ_a`; Y side: from `ρ_a` to `ρ_m`).

Not covered: the Y-side parent-cusp pattern (Q crosses 1, N 11.4 l. 947-958), where a's two arcs share a ray. There `E1`
is tangent to a boundary ray of `D`'s corner, not inside a sector, and the placement uses the cusp separation (`s₁`,
`s₂`, group A) instead.
-/

open Set Function Complex TauCeti

namespace L33

/-- Filling a filled hull adds nothing. -/
theorem filledHull_filledHull_subset {K : Set ℂ} : filledHull (filledHull K) ⊆ filledHull K := by
  intro x hx
  by_contra hxK
  have hxc : x ∈ Kᶜ := fun h => hxK (subset_filledHull h)
  have hsub : connectedComponentIn Kᶜ x ⊆ (filledHull K)ᶜ := fun y hy hyF =>
    hxK ((mem_filledHull_iff_of_mem_connectedComponentIn hy).mp hyF)
  have hcc : connectedComponentIn Kᶜ x ⊆ connectedComponentIn (filledHull K)ᶜ x :=
    isPreconnected_connectedComponentIn.subset_connectedComponentIn
      (mem_connectedComponentIn hxc) hsub
  exact hxK (mem_filledHull_iff.mpr ((mem_filledHull_iff.mp hx).subset hcc))

/-- **`two_arc_third` in cross-product form.** Two C¹ arcs at `a` with tangents `v₀, v₁` (`cross v₀ v₁ > 0`), faces
`F₀, F₁` as in `two_arc_sectors`, and a third C¹ arc with tangent `v₂` outside the closed corner cone, lying near `a`
in `F₁`. Then every direction strictly between `v₀` and `v₁` points into `F₀` near `a`. -/
theorem corner_third {a b₀ b₁ b₂ : ℂ} {c₀ : Path a b₀} {c₁ : Path a b₁} {c₂ : Path a b₂}
    {v₀ v₁ v₂ : ℂ} {F₀ F₁ : Set ℂ}
    (h₀ : Injective c₀) (h₁ : Injective c₁) (h₂ : Injective c₂)
    (d₀ : C1Start c₀ v₀) (d₁ : C1Start c₁ v₁) (d₂ : C1Start c₂ v₂)
    (hopen : 0 < cross v₀ v₁) (hv₂ : cross v₀ v₂ < 0 ∨ cross v₂ v₁ < 0)
    (open₀ : IsOpen F₀) (open₁ : IsOpen F₁) (disj : Disjoint F₀ F₁)
    (miss₀ : Disjoint (F₀ ∪ F₁) (range c₀)) (miss₁ : Disjoint (F₀ ∪ F₁) (range c₁))
    (cover : ∃ ρ > 0, ∀ z, ‖z - a‖ < ρ → z ∉ range c₀ → z ∉ range c₁ → z ∈ F₀ ∨ z ∈ F₁)
    (adj : ∀ x ∈ range c₀, x ≠ a → x ∈ closure F₀ ∧ x ∈ closure F₁)
    (side₂ : ∃ ρ > 0, ∀ x ∈ range c₂, x ≠ a → ‖x - a‖ < ρ → x ∈ F₁)
    {d : ℂ} (hd₀ : 0 < cross v₀ d) (hd₁ : 0 < cross d v₁) :
    ∃ r > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) r, a + (t : ℂ) * d ∈ F₀ := by
  have hπ := Real.pi_pos
  have n₀ : v₀ ≠ 0 := by rintro rfl; simp [cross] at hopen
  have n₁ : v₁ ≠ 0 := by rintro rfl; simp [cross] at hopen
  have n₂ : v₂ ≠ 0 := by rintro rfl; simp [cross] at hv₂
  have nd : d ≠ 0 := by rintro rfl; simp [cross] at hd₀
  set β₀ := arg v₀
  have e₀ : v₀ = ‖v₀‖ * exp (β₀ * I) := (norm_mul_exp_arg_mul_I v₀).symm
  set B := arg (v₁ / v₀)
  set A := arg (d / v₀)
  set C := arg (v₂ / v₀)
  have e₁ : v₁ = ‖v₁‖ * exp ((β₀ + B : ℝ) * I) := dir_angle e₀ n₀
  have ed : d = ‖d‖ * exp ((β₀ + A : ℝ) * I) := dir_angle e₀ n₀
  have e₂ : v₂ = ‖v₂‖ * exp ((β₀ + C : ℝ) * I) := dir_angle e₀ n₀
  have pv₀ : 0 < ‖v₀‖ := norm_pos_iff.mpr n₀
  have pv₁ : 0 < ‖v₁‖ := norm_pos_iff.mpr n₁
  have pv₂ : 0 < ‖v₂‖ := norm_pos_iff.mpr n₂
  have pd : 0 < ‖d‖ := norm_pos_iff.mpr nd
  have cB : cross v₀ v₁ = ‖v₀‖ * ‖v₁‖ * Real.sin B := by
    have := cross_polar (a := 0) e₀ ‖v₁‖ (β₀ + B)
    rw [polar_zero, polar_zero_eq e₁] at this
    rw [this, show β₀ + B - β₀ = B by ring]
  have cA : cross v₀ d = ‖v₀‖ * ‖d‖ * Real.sin A := by
    have := cross_polar (a := 0) e₀ ‖d‖ (β₀ + A)
    rw [polar_zero, polar_zero_eq ed] at this
    rw [this, show β₀ + A - β₀ = A by ring]
  have cC : cross v₀ v₂ = ‖v₀‖ * ‖v₂‖ * Real.sin C := by
    have := cross_polar (a := 0) e₀ ‖v₂‖ (β₀ + C)
    rw [polar_zero, polar_zero_eq e₂] at this
    rw [this, show β₀ + C - β₀ = C by ring]
  have cBA : cross d v₁ = ‖v₁‖ * ‖d‖ * Real.sin (B - A) := by
    have := polar_cross (a := 0) e₁ ‖d‖ (β₀ + A)
    rw [polar_zero, polar_zero_eq ed] at this
    rw [this, show β₀ + B - (β₀ + A) = B - A by ring]
  have cBC : cross v₂ v₁ = ‖v₁‖ * ‖v₂‖ * Real.sin (B - C) := by
    have := polar_cross (a := 0) e₁ ‖v₂‖ (β₀ + C)
    rw [polar_zero, polar_zero_eq e₂] at this
    rw [this, show β₀ + B - (β₀ + C) = B - C by ring]
  have sB : 0 < Real.sin B := by
    rw [cB] at hopen; exact pos_of_mul_pos_right hopen (by positivity)
  have sA : 0 < Real.sin A := by
    rw [cA] at hd₀; exact pos_of_mul_pos_right hd₀ (by positivity)
  have sBA : 0 < Real.sin (B - A) := by
    rw [cBA] at hd₁; exact pos_of_mul_pos_right hd₁ (by positivity)
  have hB0 : 0 < B := sin_pos_angle (neg_pi_lt_arg _) sB
  have hA0 : 0 < A := sin_pos_angle (neg_pi_lt_arg _) sA
  have hBπ : B < Real.pi := lt_of_le_of_ne (arg_le_pi _)
    (by intro h; rw [h, Real.sin_pi] at sB; exact lt_irrefl 0 sB)
  have hAπ : A < Real.pi := lt_of_le_of_ne (arg_le_pi _)
    (by intro h; rw [h, Real.sin_pi] at sA; exact lt_irrefl 0 sA)
  have hAB : 0 < B - A := sin_pos_angle (by linarith) sBA
  have hCπ : C ≤ Real.pi := arg_le_pi _
  have hCm : -Real.pi < C := neg_pi_lt_arg _
  -- the third tangent angle, in the sector `(β₀ + B, β₀ + 2π)`
  obtain ⟨β₂, e₂', hβ₂⟩ : ∃ β₂ : ℝ, v₂ = ‖v₂‖ * exp (β₂ * I) ∧
      β₂ ∈ Ioo (β₀ + B) (β₀ + 2 * Real.pi) := by
    by_cases hC : B < C
    · exact ⟨β₀ + C, e₂, by linarith, by linarith⟩
    · push Not at hC
      have hC0 : C < 0 := by
        by_contra h0
        push Not at h0
        have s1 : 0 ≤ Real.sin C := Real.sin_nonneg_of_nonneg_of_le_pi h0 hCπ
        have s2 : 0 ≤ Real.sin (B - C) :=
          Real.sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith)
        rcases hv₂ with h | h
        · rw [cC] at h; nlinarith [mul_nonneg (mul_nonneg pv₀.le pv₂.le) s1]
        · rw [cBC] at h; nlinarith [mul_nonneg (mul_nonneg pv₁.le pv₂.le) s2]
      refine ⟨β₀ + C + 2 * Real.pi, ?_, by linarith, by linarith⟩
      conv_lhs => rw [e₂]
      congr 1
      rw [show ((β₀ + C + 2 * Real.pi : ℝ) : ℂ) * I = ((β₀ + C : ℝ) : ℂ) * I + 2 * Real.pi * I by
        push_cast; ring, Complex.exp_add, Complex.exp_two_pi_mul_I, mul_one]
  obtain ⟨r, hr, h⟩ := two_arc_third c₀ c₁ v₀ v₁ β₀ (β₀ + B) F₀ F₁
    h₀ h₁ n₀ n₁ d₀ d₁ e₀ e₁ open₀ open₁ disj miss₀ miss₁ cover adj c₂ h₂ n₂ d₂ e₂' hβ₂ side₂
    (φ := β₀ + A) ⟨by linarith, by linarith⟩
  refine ⟨r / ‖d‖, by positivity, fun t ht => ?_⟩
  rw [polar_scale a ed t]
  have : t * ‖d‖ ∈ Ioo 0 r := ⟨by nlinarith [ht.1], by
    have := ht.2; rwa [lt_div_iff₀ pd] at this⟩
  exact h _ this

namespace LemmaT

variable (G : PlaneGraph src tgt)

theorem isClosed_EU (S : Finset (Fin 9)) : IsClosed (G.EU S) :=
  isClosed_biUnion_finset fun i _ => (G.arc i).isClosed

/-- `D = E7 ∪ E6 ∪ E0 ∪ E5` is a Jordan curve (two arcs from `z_am` to `z_mb`). -/
theorem jordan_D : IsJordanCurve (G.EU {7, 6, 0, 5}) := by
  have A₃ : IsArc (G.EU {5, 0}) (G.v 1) (G.v 2) :=
    G.isArc_insert (single G (e0 G).symm) (e5 G) (by decide) (by decide)
  have B₃ : IsArc (G.EU {7, 6}) (G.v 1) (G.v 2) :=
    G.isArc_insert (single G (e6 G).symm) (e7 G) (by decide) (by decide)
  have h := A₃.isJordanCurve_union B₃ (by
    have := G.inter_EU_subset_of_disjoint (S := {5, 0}) (T := {7, 6}) (W := {1, 2})
      (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({5, 0} ∪ {7, 6}) = G.EU {7, 6, 0, 5} := congrArg G.EU (by decide)
  rwa [e] at h

/-- `D` lies in the closed hull of `J_ab`, given that A1 and A2 meet the inside of `J_ab`. -/
theorem D_subset_filledHull (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty) :
    G.EU {7, 6, 0, 5} ⊆ filledHull (G.EU {0, 1, 2, 3, 4, 5}) := by
  have hJ := jordan_J G
  have h6 : G.E 6 \ {G.v 4, G.v 1} ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) :=
    G.relint_subset_inside hJ (e6 G) (by decide) (by decide)
      (G.subset_EU (i := 2) (by decide) (G.tgt_mem 2))
      (G.subset_EU (i := 1) (by decide) (G.src_mem 1)) hA1
  have h7 : G.E 7 \ {G.v 4, G.v 2} ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) :=
    G.relint_subset_inside hJ (e7 G) (by decide) (by decide)
      (G.subset_EU (i := 2) (by decide) (G.tgt_mem 2))
      (G.subset_EU (i := 4) (by decide) (G.src_mem 4)) hA2
  have v1 : G.v 1 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 1) (by decide) (G.src_mem 1)
  have v2 : G.v 2 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 4) (by decide) (G.src_mem 4)
  have v4 : G.v 4 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 2) (by decide) (G.tgt_mem 2)
  intro p hp
  simp only [PlaneGraph.EU, Finset.mem_insert, Finset.mem_singleton, mem_iUnion] at hp
  obtain ⟨i, hi, hpi⟩ := hp
  rcases hi with rfl | rfl | rfl | rfl
  · by_cases hq : p ∈ ({G.v 4, G.v 2} : Set ℂ)
    · rcases hq with rfl | rfl
      exacts [subset_filledHull v4, subset_filledHull v2]
    · exact (h7 ⟨hpi, hq⟩).1
  · by_cases hq : p ∈ ({G.v 4, G.v 1} : Set ℂ)
    · rcases hq with rfl | rfl
      exacts [subset_filledHull v4, subset_filledHull v1]
    · exact (h6 ⟨hpi, hq⟩).1
  · exact subset_filledHull (G.subset_EU (i := 0) (by decide) hpi)
  · exact subset_filledHull (G.subset_EU (i := 5) (by decide) hpi)

/-- a's chain arc `E1` minus its endpoints lies outside `D`. -/
theorem relint_E1_outside_D (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty) :
    G.E 1 \ {G.v 1, G.v 3} ⊆ outside (G.EU {7, 6, 0, 5}) := by
  have hD := jordan_D G
  have hJ := jordan_J G
  have hdisj : Disjoint (G.E 1 \ {G.v 1, G.v 3}) (G.EU {7, 6, 0, 5}) :=
    G.disjoint_relint (by decide) (by decide)
  rcases subset_inside_or_subset_outside hD (e1 G).isPreconnected_relint hdisj with h | h
  · exfalso
    have hcl : G.v 3 ∈ filledHull (G.EU {7, 6, 0, 5}) :=
      closure_minimal (h.trans sdiff_subset) hD.isClosed.isClosed_filledHull
        (e1 G).right_mem_closure_relint
    have hv3D : G.v 3 ∉ G.EU {7, 6, 0, 5} :=
      G.v_notMem_EU (k := 3) (j := 1) (Or.inr rfl) (by decide) (by decide)
    have hv3J : G.v 3 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 1) (by decide) (G.tgt_mem 1)
    have hin : G.v 3 ∈ inside (G.EU {7, 6, 0, 5}) := ⟨hcl, hv3D⟩
    obtain ⟨w, hwI, hwO⟩ := mem_closure_iff.mp (mem_closure_inside_outside hJ hv3J).2 _
      (isOpen_inside hD.isClosed) hin
    have : w ∈ filledHull (G.EU {0, 1, 2, 3, 4, 5}) :=
      filledHull_filledHull_subset (filledHull_mono (D_subset_filledHull G hA1 hA2) hwI.1)
    exact hwO this
  · exact h

/-- **`hfillD` from the corner data** (child-cusp pattern at `z_am`). Paths: `γA` for A1 (`E6`, from `z_am`), `γa` for
a's fill arc (`E0`, from `z_am`), `γc` for a's chain arc (`E1`, from `z_am`), C¹ at `z_am` with tangents `vA`, `va` and
`-k va` (a smooth through `z_am`), the corner nondegenerate (`cross vA va ≠ 0`, either orientation). If the inside of
the fill contains `z_am + t (p vA + q va)` for small `t` (`p, q > 0`), then `hfillD` holds. -/
theorem hfillD_of_corner (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    {vA va : ℂ} {k : ℝ} (hk : 0 < k) (dA : C1Start γA vA) (da : C1Start γa va)
    (dc : C1Start γc (-(k * va))) (hcr : cross vA va ≠ 0)
    {p q : ℝ} (hp : 0 < p) (hq : 0 < q)
    (hfill : ∃ ρ > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) ρ,
      G.v 1 + (t : ℂ) * (p * vA + q * va) ∈ inside (G.EU {8, 5, 0})) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  have hD := jordan_D G
  set D := G.EU {7, 6, 0, 5}
  have mI : Disjoint (inside D) D := disjoint_inside _
  have mO : Disjoint (outside D) D := disjoint_compl_left.mono_right subset_filledHull
  have sub6 : G.E 6 ⊆ D := G.subset_EU (by decide)
  have sub0 : G.E 0 ⊆ D := G.subset_EU (by decide)
  have miss : ∀ {S : Set ℂ}, S ⊆ D → Disjoint (inside D ∪ outside D) S := fun hS =>
    disjoint_union_left.mpr ⟨mI.mono_right hS, mO.mono_right hS⟩
  -- the other two edges of `D` stay away from `G.v 1`
  have hfar : G.v 1 ∉ G.EU {7, 5} :=
    G.v_notMem_EU (k := 1) (j := 0) (Or.inr rfl) (by decide) (by decide)
  obtain ⟨ρf, hρf, hball⟩ := Metric.isOpen_iff.mp (isClosed_EU G {7, 5}).isOpen_compl (G.v 1) hfar
  have cover : ∃ ρ > 0, ∀ w, ‖w - G.v 1‖ < ρ → w ∉ G.E 6 → w ∉ G.E 0 →
      w ∈ inside D ∨ w ∈ outside D := by
    refine ⟨ρf, hρf, fun w hw h6 h0 => ?_⟩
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
  -- the chain arc `E1` near `G.v 1` is outside `D`
  have side : ∃ ρ > 0, ∀ x ∈ range γc, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ → x ∈ outside D := by
    have h13 : G.v 3 ≠ G.v 1 := fun h => absurd (G.v_inj h) (by decide)
    refine ⟨‖G.v 3 - G.v 1‖, norm_pos_iff.mpr (sub_ne_zero.mpr h13), fun x hx hxz hxr => ?_⟩
    rw [rc] at hx
    have hx3 : x ≠ G.v 3 := by rintro rfl; exact lt_irrefl _ hxr
    exact relint_E1_outside_D G hA1 hA2 ⟨hx, by rintro (h | h) <;> contradiction⟩
  have adj : ∀ {S : Set ℂ}, S ⊆ D → ∀ x ∈ S, x ≠ G.v 1 → x ∈ closure (inside D) ∧ x ∈ closure (outside D) :=
    fun hS x hx _ => mem_closure_inside_outside hD (hS hx)
  have hck : -(k * va) = ((-k : ℝ) : ℂ) * va := by push_cast; ring
  -- the inside of `D` near `G.v 1` along the direction
  obtain ⟨r, hr, hrD⟩ : ∃ r > (0 : ℝ), ∀ t ∈ Ioo (0 : ℝ) r,
      G.v 1 + (t : ℂ) * (p * vA + q * va) ∈ inside D := by
    rcases lt_or_gt_of_ne hcr with hneg | hpos
    · -- orientation `(va, vA)`
      have hpos' : 0 < cross va vA := by
        have : cross va vA = - cross vA va := by simp only [cross]; ring
        linarith
      refine corner_third (c₀ := γa) (c₁ := γA) (c₂ := γc) ia iA ic da dA dc hpos' (Or.inr ?_)
        (isOpen_inside hD.isClosed) (isOpen_outside hD) (disjoint_inside_outside D)
        (miss (ra ▸ sub0)) (miss (rA ▸ sub6)) ?_ (adj (ra ▸ sub0)) side ?_ ?_
      · rw [hck, cross_ofReal_mul_left]; nlinarith
      · obtain ⟨ρ, hρ, h⟩ := cover
        exact ⟨ρ, hρ, fun w hw h0 h6 => h w hw (rA ▸ h6) (ra ▸ h0)⟩
      · rw [cross_add_right, cross_ofReal_mul_right, cross_ofReal_mul_right, cross_self]
        nlinarith
      · rw [cross_add_left, cross_ofReal_mul_left, cross_ofReal_mul_left, cross_self]
        nlinarith
    · refine corner_third (c₀ := γA) (c₁ := γa) (c₂ := γc) iA ia ic dA da dc hpos (Or.inl ?_)
        (isOpen_inside hD.isClosed) (isOpen_outside hD) (disjoint_inside_outside D)
        (miss (rA ▸ sub6)) (miss (ra ▸ sub0)) ?_ (adj (rA ▸ sub6)) side ?_ ?_
      · rw [hck, cross_ofReal_mul_right]; nlinarith
      · obtain ⟨ρ, hρ, h⟩ := cover
        exact ⟨ρ, hρ, fun w hw h6 h0 => h w hw (rA ▸ h6) (ra ▸ h0)⟩
      · rw [cross_add_right, cross_ofReal_mul_right, cross_ofReal_mul_right, cross_self]
        nlinarith
      · rw [cross_add_left, cross_ofReal_mul_left, cross_ofReal_mul_left, cross_self]
        nlinarith
  obtain ⟨ρ, hρ, hF⟩ := hfill
  set t := min r ρ / 2
  have ht : 0 < t := by positivity
  have htr : t < r := by have := min_le_left r ρ; simp only [t]; linarith
  have htρ : t < ρ := by have := min_le_right r ρ; simp only [t]; linarith
  exact ⟨_, hF t ⟨ht, htρ⟩, hrD t ⟨ht, htr⟩⟩

theorem EU_850 : G.EU {8, 5, 0} = (G.E 8 ∪ G.E 5) ∪ G.E 0 := by
  rw [G.EU_insert, G.EU_insert, G.EU_singleton, union_assoc]

theorem inter_850 : (G.E 8 ∪ G.E 5) ∩ G.E 0 = {G.v 1, G.v 0} := by
  refine Subset.antisymm ?_ ?_
  · have h := G.inter_EU_subset_of_disjoint (S := {8, 5}) (T := {0}) (W := {1, 0})
      (by decide) (by decide)
    rw [G.EU_insert, G.EU_singleton, G.EU_singleton] at h
    simpa using h
  · rintro _ (rfl | rfl)
    · exact ⟨Or.inl (G.src_mem 8), G.tgt_mem 0⟩
    · exact ⟨Or.inr (G.src_mem 5), G.src_mem 0⟩

/-- **`hfillD`, P side and walls** (cone at `z_am` from `ρ_m` counterclockwise to `ρ_a`). The fill boundary at `z_am`
is `c₈` (m's arc `A3 = E8`, then `E5`, to `z_ab`) and `γa` (a's arc `E0`); tangents: `A3` and `A1` along the cone
edge `u` (m has a cusp), a's fill arc along `w`, a's chain arc along `-w`. The filled fill lies in `K ⊆ Cone z_am u w`
(LPS Thm 7.1 with `hex_cone_am`). -/
theorem hfillD_cone_P (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    {c₈ : Path (G.v 1) (G.v 0)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc) (i₈ : Injective c₈)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    (r₈ : range c₈ = G.E 8 ∪ G.E 5)
    {u w : ℂ} (huw : 0 < cross u w) {kA ka kc k₈ : ℝ} (lA : 0 < kA) (la : 0 < ka) (lc : 0 < kc)
    (l₈ : 0 < k₈) (dA : C1Start γA (kA * u)) (da : C1Start γa (ka * w))
    (dc : C1Start γc (-(kc * (ka * w)))) (d₈ : C1Start c₈ (k₈ * u))
    {K : Set ℂ} (hF : filledHull (G.EU {8, 5, 0}) ⊆ K) (hK : K ⊆ Cone (G.v 1) u w) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  have e : range c₈ ∪ range γa = G.EU {8, 5, 0} := by rw [r₈, ra, EU_850]
  have hi : range c₈ ∩ range γa = {G.v 1, G.v 0} := by rw [r₈, ra, inter_850]
  obtain ⟨ρ, hρ, h⟩ := corner_inside_cone i₈ ia hi d₈ da l₈ la rfl rfl huw (e ▸ hF) hK
    one_pos one_pos
  have hcr : cross (kA * u) (ka * w) ≠ 0 := by
    rw [cross_ofReal_mul_left, cross_ofReal_mul_right]; positivity
  refine hfillD_of_corner G hA1 hA2 iA ia ic rA ra rc lc dA da dc hcr
    (p := 1 / kA) (q := 1 / ka) (by positivity) (by positivity) ⟨ρ, hρ, fun t ht => ?_⟩
  have := h t ht
  rw [e] at this
  convert this using 3
  push_cast
  field_simp

/-- **`hfillD`, Y side, child-cusp pattern** (the two gaps' Λ_Y of the same sign; swapped coordinates reverse the
orientation: cone at `z_am` from `ρ_a` counterclockwise to `ρ_m`). -/
theorem hfillD_cone_Y (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    {c₈ : Path (G.v 1) (G.v 0)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc) (i₈ : Injective c₈)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    (r₈ : range c₈ = G.E 8 ∪ G.E 5)
    {u w : ℂ} (huw : 0 < cross u w) {kA ka kc k₈ : ℝ} (lA : 0 < kA) (la : 0 < ka) (lc : 0 < kc)
    (l₈ : 0 < k₈) (dA : C1Start γA (kA * w)) (da : C1Start γa (ka * u))
    (dc : C1Start γc (-(kc * (ka * u)))) (d₈ : C1Start c₈ (k₈ * w))
    {K : Set ℂ} (hF : filledHull (G.EU {8, 5, 0}) ⊆ K) (hK : K ⊆ Cone (G.v 1) u w) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  have e : range γa ∪ range c₈ = G.EU {8, 5, 0} := by rw [r₈, ra, EU_850, union_comm]
  have hi : range γa ∩ range c₈ = {G.v 1, G.v 0} := by rw [r₈, ra, inter_comm, inter_850]
  obtain ⟨ρ, hρ, h⟩ := corner_inside_cone ia i₈ hi da d₈ la l₈ rfl rfl huw (e ▸ hF) hK
    one_pos one_pos
  have hcr : cross (kA * w) (ka * u) ≠ 0 := by
    rw [cross_ofReal_mul_left, cross_ofReal_mul_right]
    have : cross w u = - cross u w := by simp only [cross]; ring
    rw [this]
    have := mul_pos lA (mul_pos la huw)
    intro h0; nlinarith
  refine hfillD_of_corner G hA1 hA2 iA ia ic rA ra rc lc dA da dc hcr
    (p := 1 / kA) (q := 1 / ka) (by positivity) (by positivity) ⟨ρ, hρ, fun t ht => ?_⟩
  have := h t ht
  rw [e] at this
  convert this using 3
  push_cast
  field_simp
  ring

end LemmaT

end L33
