import L33Topology.Placement
import L33Topology.LemmaT
import L33Topology.LemmaG
import L33Topology.LemmaGInit

/-!
# Group D placements composed: `lemmaT`'s `hA1`, `hA2` and Lemma G step's `ha`, `hb`, `hc`

* `L33.LemmaT.hA12_P`, `L33.LemmaT.hA12_Y`: N 9.2 "A1, A2 inside J_ab" from the box picture at `S(m)`.
  - Near `S(m)`, `J_ab` is the seam graph alone (Theorem 1 and the Gammas compact, disjoint from the seam;
    (G2c-side)(2)).
  - `J_ab`, A1 and A2 lie, over the strip of the box, in the closed P side `{f ≤ η}` (resp. Y side `{η ≤ f}`):
    (G2c-side)(2) with the seam on the graph.
* `L33.LemmaGStep.stepHyps_Y`: N 11.3 Step 2 (Y side), the placements `ha`, `hb`, `hc` of `LemmaG.StepHyps`.
  - Cuts (a) and (c) leave `S(n)`: near `S(n)`, `R_{n+1}` is the seam graph alone, and `R_{n+1}`, (a), (c) lie on the
    closed Y side.
  - Cut (b) leaves `(w_n, 0)`: near it `R_{n+1}` is the top wall `η = g` alone (`g = 0` in NOTES), and `R_{n+1}` and (b)
    lie in `{η ≥ g}`.
-/

open Set Function TauCeti

namespace L33

namespace LemmaT

variable (G : PlaneGraph src tgt) {x₁ x₂ y₁ y₂ : ℝ} {f : ℝ → ℝ}

/-- **A1, A2 inside J_ab, P side** (N 9.2). -/
theorem hA12_P (hx : x₁ < x₂) (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : G.EU {0, 1, 2, 3, 4, 5} ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5}, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (hs : G.v 4 ∈ box x₁ x₂ y₁ y₂)
    (h6 : ∀ z ∈ G.E 6, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (h7 : ∀ z ∈ G.E 7, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im) :
    (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty ∧
      (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty :=
  ⟨arc_meets_inside (e6 G) (arc_inside_above (jordan_J G) hx hf hfa hfb hgraph hside (e6 G)
      (G.disjoint_relint (by decide) (by decide)) hs h6),
    arc_meets_inside (e7 G) (arc_inside_above (jordan_J G) hx hf hfa hfb hgraph hside (e7 G)
      (G.disjoint_relint (by decide) (by decide)) hs h7)⟩

/-- **A1, A2 inside J_ab, Y side** (N 9.2, "the same with the vertical segment going downward"). -/
theorem hA12_Y (hx : x₁ < x₂) (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : G.EU {0, 1, 2, 3, 4, 5} ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5}, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (hs : G.v 4 ∈ box x₁ x₂ y₁ y₂)
    (h6 : ∀ z ∈ G.E 6, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (h7 : ∀ z ∈ G.E 7, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re) :
    (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty ∧
      (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty :=
  ⟨arc_meets_inside (e6 G) (arc_inside_below (jordan_J G) hx hf hfa hfb hgraph hside (e6 G)
      (G.disjoint_relint (by decide) (by decide)) hs h6),
    arc_meets_inside (e7 G) (arc_inside_below (jordan_J G) hx hf hfa hfb hgraph hside (e7 G)
      (G.disjoint_relint (by decide) (by decide)) hs h7)⟩

end LemmaT

namespace LemmaGStep

variable (G : PlaneGraph src tgt) {x₁ x₂ y₁ y₂ u₁ u₂ w₁ w₂ : ℝ} {f g : ℝ → ℝ}

/-- **The placements of one step of Lemma G, Y side** (N 11.3 Step 2). Box 1 around `S(n)` (seam graph `f`, `R_{n+1}`
and the cuts (a), (c) on the closed Y side `{η ≤ f}`); box 2 around `(w_n, 0)` (top wall graph `g`, `R_{n+1}` and cut
(b) in `{η ≥ g}`). -/
theorem stepHyps_Y (hx : x₁ < x₂) (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : G.EU {0, 1, 2, 3, 4, 5} ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5}, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (hs : G.v 5 ∈ box x₁ x₂ y₁ y₂)
    (h6 : ∀ z ∈ G.E 6, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (h8 : ∀ z ∈ G.E 8, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    (hu : u₁ < u₂) (hg : ContinuousOn g (Ioo u₁ u₂))
    (hga : ∀ x ∈ Ioo u₁ u₂, w₁ < g x) (hgb : ∀ x ∈ Ioo u₁ u₂, g x < w₂)
    (hgraph' : G.EU {0, 1, 2, 3, 4, 5} ∩ box u₁ u₂ w₁ w₂ = {z ∈ box u₁ u₂ w₁ w₂ | z.im = g z.re})
    (hside' : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5}, z.re ∈ Ioo u₁ u₂ → g z.re ≤ z.im)
    (hs' : G.v 1 ∈ box u₁ u₂ w₁ w₂)
    (h7 : ∀ z ∈ G.E 7, z.re ∈ Ioo u₁ u₂ → g z.re ≤ z.im) :
    (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty ∧
      (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty ∧
      (G.EU {8, 9} ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty := by
  have hR := jordan_R G
  refine ⟨arc_meets_inside (e6 G).symm (arc_inside_below hR hx hf hfa hfb hgraph hside (e6 G).symm
      ?_ hs h6), arc_meets_inside (e7 G).symm (arc_inside_above hR hu hg hga hgb hgraph' hside'
      (e7 G).symm ?_ hs' h7), ?_⟩
  · rw [pair_comm]; exact G.disjoint_relint (by decide) (by decide)
  · rw [pair_comm]; exact G.disjoint_relint (by decide) (by decide)
  · obtain ⟨p, hp1, hp2⟩ := arc_meets_inside (e8 G) (arc_inside_below hR hx hf hfa hfb hgraph hside
      (e8 G) (G.disjoint_relint (by decide) (by decide)) hs h8)
    exact ⟨p, G.subset_EU (i := 8) (by decide) hp1, hp2⟩

/-- **The placements of one step of Lemma G, P side** (N 11.3 Step 4: "the same with the left wall"). Box 1 around
`S(n)` (seam graph `f`, `R_{n+1}` and the cuts (a), (c) on the closed P side `{f ≤ η}`); box 2 around the wall point
`v 1` on the left wall `ξ = g(η)` (`g = 0` in NOTES), `R_{n+1}` and cut (b) in `{ξ ≥ g(η)}`. -/
theorem stepHyps_P (hx : x₁ < x₂) (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : G.EU {0, 1, 2, 3, 4, 5} ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5}, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (hs : G.v 5 ∈ box x₁ x₂ y₁ y₂)
    (h6 : ∀ z ∈ G.E 6, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (h8 : ∀ z ∈ G.E 8, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    (hw : w₁ < w₂) (hg : ContinuousOn g (Ioo w₁ w₂))
    (hga : ∀ y ∈ Ioo w₁ w₂, u₁ < g y) (hgb : ∀ y ∈ Ioo w₁ w₂, g y < u₂)
    (hgraph' : G.EU {0, 1, 2, 3, 4, 5} ∩ box u₁ u₂ w₁ w₂ = {z ∈ box u₁ u₂ w₁ w₂ | z.re = g z.im})
    (hside' : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5}, z.im ∈ Ioo w₁ w₂ → g z.im ≤ z.re)
    (hs' : G.v 1 ∈ box u₁ u₂ w₁ w₂)
    (h7 : ∀ z ∈ G.E 7, z.im ∈ Ioo w₁ w₂ → g z.im ≤ z.re) :
    (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty ∧
      (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty ∧
      (G.EU {8, 9} ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty := by
  have hR := jordan_R G
  refine ⟨arc_meets_inside (e6 G).symm (arc_inside_above hR hx hf hfa hfb hgraph hside (e6 G).symm
      ?_ hs h6), arc_meets_inside (e7 G).symm (arc_inside_right hR hw hg hga hgb hgraph' hside'
      (e7 G).symm ?_ hs' h7), ?_⟩
  · rw [pair_comm]; exact G.disjoint_relint (by decide) (by decide)
  · rw [pair_comm]; exact G.disjoint_relint (by decide) (by decide)
  · obtain ⟨p, hp1, hp2⟩ := arc_meets_inside (e8 G) (arc_inside_above hR hx hf hfa hfb hgraph hside
      (e8 G) (G.disjoint_relint (by decide) (by decide)) hs h8)
    exact ⟨p, G.subset_EU (i := 8) (by decide) hp1, hp2⟩

end LemmaGStep

namespace LemmaGInit

variable (G : PlaneGraph src tgt) {x₁ x₂ y₁ y₂ u₁ u₂ w₁ w₂ : ℝ} {f g : ℝ → ℝ}

/-- The cap `C = E0 ∪ E1 ∪ E2 ∪ E6 ∪ E7` is a Jordan curve. -/
theorem jordan_C : IsJordanCurve (G.EU {0, 1, 2, 6, 7}) := by
  have A₁ : IsArc (G.EU {1, 0}) (G.v 0) (G.v 2) :=
    G.isArc_insert (single G (G.arc 0)) (G.arc 1) (by decide) (by decide)
  have B₁ : IsArc (G.EU {2, 7, 6}) (G.v 0) (G.v 2) :=
    G.isArc_insert (G.isArc_insert (single G (G.arc 6).symm) (G.arc 7) (by decide) (by decide))
      (G.arc 2).symm (by decide) (by decide)
  have h := A₁.isJordanCurve_union B₁ (by
    have := G.inter_EU_subset_of_disjoint (S := {1, 0}) (T := {2, 7, 6}) (W := {0, 2})
      (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({1, 0} ∪ {2, 7, 6}) = G.EU {0, 1, 2, 6, 7} := congrArg G.EU (by decide)
  rwa [e] at h

/-- **Step 0: the band line is a cross-cut of `Q`** (`hband`). Near `(0, h)` the boundary `∂Q` is the left wall
`ξ = g(η)` alone (`g = 0`); `∂Q` and the line `η = h` lie in `{ξ ≥ g(η)}`. -/
theorem hband_of_wall (hw : w₁ < w₂) (hg : ContinuousOn g (Ioo w₁ w₂))
    (hga : ∀ y ∈ Ioo w₁ w₂, u₁ < g y) (hgb : ∀ y ∈ Ioo w₁ w₂, g y < u₂)
    (hgraph : G.EU {0, 1, 2, 3, 4, 5, 6} ∩ box u₁ u₂ w₁ w₂ = {z ∈ box u₁ u₂ w₁ w₂ | z.re = g z.im})
    (hside : ∀ z ∈ G.EU {0, 1, 2, 3, 4, 5, 6}, z.im ∈ Ioo w₁ w₂ → g z.im ≤ z.re)
    (hs : G.v 6 ∈ box u₁ u₂ w₁ w₂)
    (h7 : ∀ z ∈ G.E 7, z.im ∈ Ioo w₁ w₂ → g z.im ≤ z.re) :
    (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5, 6})).Nonempty :=
  arc_meets_inside (G.arc 7) (arc_inside_right (jordan_Q G) hw hg hga hgb hgraph hside (G.arc 7)
    (G.disjoint_relint (by decide) (by decide)) hs h7)

/-- **Step 1: the seam enters the cap** (`hseam`, the topological half of (E3)). Near `S(0)` the cap `C` is the axis
`ξ = g(η)` alone (`g = 1/2`); `C` and the seam lie in `{ξ ≤ g(η)}`. -/
theorem hseam_of_axis (hw : w₁ < w₂) (hg : ContinuousOn g (Ioo w₁ w₂))
    (hga : ∀ y ∈ Ioo w₁ w₂, u₁ < g y) (hgb : ∀ y ∈ Ioo w₁ w₂, g y < u₂)
    (hgraph : G.EU {0, 1, 2, 6, 7} ∩ box u₁ u₂ w₁ w₂ = {z ∈ box u₁ u₂ w₁ w₂ | z.re = g z.im})
    (hside : ∀ z ∈ G.EU {0, 1, 2, 6, 7}, z.im ∈ Ioo w₁ w₂ → z.re ≤ g z.im)
    (hs : G.v 2 ∈ box u₁ u₂ w₁ w₂)
    (h8 : ∀ z ∈ G.E 8, z.im ∈ Ioo w₁ w₂ → z.re ≤ g z.im) :
    (G.E 8 ∩ inside (G.EU {0, 1, 2, 6, 7})).Nonempty := by
  refine arc_meets_inside (G.arc 8).symm (arc_inside_left (jordan_C G) hw hg hga hgb hgraph hside
    (G.arc 8).symm ?_ hs h8)
  rw [pair_comm]; exact G.disjoint_relint (by decide) (by decide)

theorem jordan_CY : IsJordanCurve (G.EU {0, 1, 8}) := by
  have A : IsArc (G.EU {1, 0}) (G.v 0) (G.v 2) :=
    G.isArc_insert (single G (G.arc 0)) (G.arc 1) (by decide) (by decide)
  have h := A.isJordanCurve_union (single G (G.arc 8)) (by
    have := G.inter_EU_subset_of_disjoint (S := {1, 0}) (T := {8}) (W := {0, 2})
      (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({1, 0} ∪ {8}) = G.EU {0, 1, 8} := congrArg G.EU (by decide)
  rwa [e] at h

theorem jordan_CP : IsJordanCurve (G.EU {2, 6, 7, 8}) := by
  have B : IsArc (G.EU {2, 7, 6}) (G.v 0) (G.v 2) :=
    G.isArc_insert (G.isArc_insert (single G (G.arc 6).symm) (G.arc 7) (by decide) (by decide))
      (G.arc 2).symm (by decide) (by decide)
  have h := B.isJordanCurve_union (single G (G.arc 8)) (by
    have := G.inter_EU_subset_of_disjoint (S := {2, 7, 6}) (T := {8}) (W := {0, 2})
      (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({2, 7, 6} ∪ {8}) = G.EU {2, 6, 7, 8} := congrArg G.EU (by decide)
  rwa [e] at h

/-- **Step 2 start: `Y_0`'s chain enters `C_Y`** (`hY0`). `U` is the open region between two graphs `l < u` (in NOTES
`{0 < ξ < 1/2, 0 < η < f(ξ)}`, the open Y side of the cap). It misses `C_Y`, and it meets the box at a seam point just
below the seam, where `C_Y` is the seam graph alone and lies below it. The chain meets `U` ((G2c-side)(2), (beta3)). -/
theorem hY0_of_region (hx : x₁ < x₂) (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : G.EU {0, 1, 8} ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ G.EU {0, 1, 8}, z.re ∈ Ioo x₁ x₂ → z.im ≤ f z.re)
    {l u : ℝ → ℝ} (hl : ContinuousOn l (Ioo u₁ u₂)) (hu : ContinuousOn u (Ioo u₁ u₂))
    (hlu : ∀ x ∈ Ioo u₁ u₂, l x < u x) (hUC : Disjoint (between u₁ u₂ l u) (G.EU {0, 1, 8}))
    (hUb : (between u₁ u₂ l u ∩ {z ∈ box x₁ x₂ y₁ y₂ | z.im < f z.re}).Nonempty)
    (hchain : (G.EU {9, 10} ∩ between u₁ u₂ l u).Nonempty) :
    (G.EU {9, 10} ∩ inside (G.EU {0, 1, 8})).Nonempty := by
  have h := subset_inside_below (jordan_CY G) hx hf hfa hfb hgraph hside
    (isPreconnected_between hl hu hlu) hUC hUb
  obtain ⟨p, hp1, hp2⟩ := hchain
  exact ⟨p, hp1, h hp2⟩

/-- **Step 4 start: `P_0`'s chain enters `C_P`** (`hP0`). As `hY0_of_region`, with the open P side of the cap
(`{0 < ξ < 1/2, f(ξ) < η < h}`) and `C_P` above the seam. -/
theorem hP0_of_region (hx : x₁ < x₂) (hf : ContinuousOn f (Ioo x₁ x₂))
    (hfa : ∀ x ∈ Ioo x₁ x₂, y₁ < f x) (hfb : ∀ x ∈ Ioo x₁ x₂, f x < y₂)
    (hgraph : G.EU {2, 6, 7, 8} ∩ box x₁ x₂ y₁ y₂ = {z ∈ box x₁ x₂ y₁ y₂ | z.im = f z.re})
    (hside : ∀ z ∈ G.EU {2, 6, 7, 8}, z.re ∈ Ioo x₁ x₂ → f z.re ≤ z.im)
    {l u : ℝ → ℝ} (hl : ContinuousOn l (Ioo u₁ u₂)) (hu : ContinuousOn u (Ioo u₁ u₂))
    (hlu : ∀ x ∈ Ioo u₁ u₂, l x < u x) (hUC : Disjoint (between u₁ u₂ l u) (G.EU {2, 6, 7, 8}))
    (hUb : (between u₁ u₂ l u ∩ {z ∈ box x₁ x₂ y₁ y₂ | f z.re < z.im}).Nonempty)
    (hchain : (G.EU {11, 12} ∩ between u₁ u₂ l u).Nonempty) :
    (G.EU {11, 12} ∩ inside (G.EU {2, 6, 7, 8})).Nonempty := by
  have h := subset_inside_above (jordan_CP G) hx hf hfa hfb hgraph hside
    (isPreconnected_between hl hu hlu) hUC hUb
  obtain ⟨p, hp1, hp2⟩ := hchain
  exact ⟨p, hp1, h hp2⟩

end LemmaGInit

end L33
