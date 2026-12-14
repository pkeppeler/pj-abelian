import L33Topology.FillDCusp
import L33Topology.CuspPattern
import L33Topology.Lambda
import L33Topology.Package

/-!
# The per-node `hfillD` case split on the Y side (N 9.1, N 11.4; L10 Theorem 4)

At node `σ` of a Y-side tree, the parent fill has scale `s = c Λ_Y(σ)` and the left child's fill (the chain fill at
`z_am`) has scale `s' = c Λ_Y(false :: σ)`. By the LPS tangent rule the arcs leave `z_am` along the hexagon rays:
`γa` (a's fill arc) along the parent's ray to `c_a`, `c₈` (m's arc) along the parent's ray to `c_m`, and the chain
arcs `γc` (`E1`), `γA` (`E6 = A1`) along the child's rays to `c_a'`, `c_b'`.

* `pattern_left_Y`: the child's rays are `-(s'/s)` and `(s'/s)` times the parent's (`pattern_left` after `swapC`).
* `scaleY_ne_zero`: on the tree of a unit interval, `s ≠ 0` at every node (`lamY_ne_zero`, with `cT > 0`).
* **`hfillD_Y_split`**: `s s' ≠ 0`, so either `s s' > 0` (child-cusp: `hfillD_cone_Y`) or `s s' < 0` (parent-cusp:
  `hfillD_cusp_cone`, which also takes the A.4 separation `s₁`, `s₂`); `hfillD` holds in both cases.
* **`hfillD_Y_node`**: the same at a node of a unit-interval tree, with `s`, `s'` the actual `scaleY` values, so the
  nonvanishing is discharged by `lamY_ne_zero`. Inputs left: the tangent rule (A.2 external), F ⊆ Z (A.3), the two
  placements `hA1`, `hA2`, and A.4 in the parent-cusp case.
-/

open Set Function TauCeti

namespace L33

theorem pattern_left_Y {r s s' : ℝ} (hs : s ≠ 0) :
    (s' : ℂ) * (swapC (hexP (1 + r) 1) - swapC (hexP (1 + r) 0)) =
        ((-(s' / s) : ℝ) : ℂ) * ((s : ℂ) * (swapC (hexP r 1) - swapC (hexP r 2))) ∧
      (s' : ℂ) * (swapC (hexP (1 + r) 5) - swapC (hexP (1 + r) 0)) =
        ((s' / s : ℝ) : ℂ) * ((s : ℂ) * (swapC (hexP r 3) - swapC (hexP r 2))) := by
  constructor <;> apply Complex.ext <;>
    simp [swapC, hexP, Complex.mul_re, Complex.mul_im] <;> field_simp <;> ring

open G3 Seam Contact Pkg in
/-- On the tree of a unit interval, the Y-side scale is nonzero at every node (L10 Theorem 4). -/
theorem scaleY_ne_zero {root : St} (hroot : Valid root) (hr1 : root.r = 1) {n : ℕ}
    (hQ : Qs (1, root.dX, root.dY) * tau ^ (2 * n) = rho0) (σ : List Bool) : scaleY (nd root σ) ≠ 0 := by
  have hv := (nd_valid root hroot σ).1
  have hD : 0 < D2 tau (nd root σ).r := by
    have := hv.1; have := one_lt_tau; unfold D2; positivity
  have hc : cT tau (nd root σ).r ≠ 0 := by
    have := one_lt_tau; unfold cT; positivity
  have hl := (lamY_ne_zero hroot.2.1 hroot.2.2 n hQ σ.reverse).2
  have ht := tri_gNode tau σ.reverse root
  have e : sbNode tau σ.reverse (1, root.dX, root.dY) = (nd root σ).tri := by
    rw [nd, ht, St.tri, hr1]
  rw [e] at hl
  exact mul_ne_zero hc hl

namespace LemmaT

variable (G : PlaneGraph src tgt)

/-- **The Y-side `hfillD` case split.** `u`, `w` are the parent's corner rays at `z_am` (toward `c_a`, `c_m`). -/
theorem hfillD_Y_split (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    {c₈ : Path (G.v 1) (G.v 0)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc) (i₈ : Injective c₈)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    (r₈ : range c₈ = G.E 8 ∪ G.E 5)
    {r s s' : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) (hs' : s' ≠ 0)
    {u w : ℂ} (hu : u = s * (swapC (hexP r 1) - swapC (hexP r 2)))
    (hw : w = s * (swapC (hexP r 3) - swapC (hexP r 2)))
    {ka k₈ kA kc : ℝ} (la : 0 < ka) (l₈ : 0 < k₈) (lA : 0 < kA) (lc : 0 < kc)
    (da : C1Start γa (ka * u)) (d₈ : C1Start c₈ (k₈ * w))
    (dA : C1Start γA (kA * (s' * (swapC (hexP (1 + r) 5) - swapC (hexP (1 + r) 0)))))
    (dc : C1Start γc (kc * (s' * (swapC (hexP (1 + r) 1) - swapC (hexP (1 + r) 0)))))
    {K : Set ℂ} (hF : filledHull (G.EU {8, 5, 0}) ⊆ K) (hK : K ⊆ Cone (G.v 1) u w)
    (hA4 : s * s' < 0 →
      (∃ ρ > 0, ∀ x ∈ G.E 0, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ → 0 < cross (ka * u) (x - G.v 1) * cross (ka * u) w) ∧
      (∃ ρ > 0, ∀ x ∈ G.E 1, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ → cross (ka * u) (x - G.v 1) * cross (ka * u) w < 0)) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  obtain ⟨p1, p5⟩ := pattern_left_Y (r := r) (s' := s') hs
  rw [← hu] at p1; rw [← hw] at p5
  have huw : 0 < cross u w := by rw [hu, hw]; exact (hex_corners_open s hr hs).2.2.1
  have hss : s * s' ≠ 0 := mul_ne_zero hs hs'
  have eA : (kA : ℂ) * ((s' : ℂ) * (swapC (hexP (1 + r) 5) - swapC (hexP (1 + r) 0))) =
      ((kA * (s' / s) : ℝ) : ℂ) * w := by rw [p5]; push_cast; ring
  have ec : (kc : ℂ) * ((s' : ℂ) * (swapC (hexP (1 + r) 1) - swapC (hexP (1 + r) 0))) =
      ((kc * (-(s' / s)) / ka : ℝ) : ℂ) * ((ka : ℂ) * u) := by
    rw [p1]; have : (ka : ℂ) ≠ 0 := by exact_mod_cast la.ne'
    push_cast; field_simp
  rw [eA] at dA; rw [ec] at dc
  rcases lt_or_gt_of_ne hss with hneg | hpos
  · -- parent-cusp
    have hq : s' / s < 0 := (pattern_sign hs).2 hneg
    obtain ⟨sE, s₂⟩ := hA4 hneg
    refine hfillD_cusp_cone G hA1 hA2 iA ia ic i₈ rA ra rc r₈ (va := ka * u) (vm := w)
      (kA := kA * (-(s' / s))) (kc := kc * (-(s' / s)) / ka) (k₈ := k₈)
      (by nlinarith) (by have := mul_pos lc (neg_pos.mpr hq); positivity) l₈ ?_ da dc d₈ sE s₂ huw
      (ka := ka) (km := 1) la one_pos (Or.inl ⟨rfl, by simp⟩) hF hK
    convert dA using 1; push_cast; ring
  · -- child-cusp
    have hq : 0 < s' / s := (pattern_sign hs).1 hpos
    refine hfillD_cone_Y G hA1 hA2 iA ia ic i₈ rA ra rc r₈ huw (kA := kA * (s' / s)) (ka := ka)
      (kc := kc * (s' / s) / ka) (k₈ := k₈) (mul_pos lA hq) la (by have := mul_pos lc hq; positivity) l₈ dA da
      ?_ d₈ hF hK
    convert dc using 1; push_cast; ring

open G3 Seam Contact Pkg in
/-- **Per node of a unit-interval tree.** With `s`, `s'` the actual Y scales of node `σ` and of its left child, the
case split is decided by their signs, which never vanish (`scaleY_ne_zero`, i.e. `lamY_ne_zero`). The child's `r` is
`1 + r` (`gStep`). -/
theorem hfillD_Y_node {root : St} (hroot : Valid root) (hr1 : root.r = 1) {n : ℕ}
    (hQ : Qs (1, root.dX, root.dY) * tau ^ (2 * n) = rho0) (σ : List Bool)
    (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {γA : Path (G.v 1) (G.v 4)} {γa : Path (G.v 1) (G.v 0)} {γc : Path (G.v 1) (G.v 3)}
    {c₈ : Path (G.v 1) (G.v 0)}
    (iA : Injective γA) (ia : Injective γa) (ic : Injective γc) (i₈ : Injective c₈)
    (rA : range γA = G.E 6) (ra : range γa = G.E 0) (rc : range γc = G.E 1)
    (r₈ : range c₈ = G.E 8 ∪ G.E 5)
    {u w : ℂ}
    (hu : u = scaleY (nd root σ) * (swapC (hexP (nd root σ).r 1) - swapC (hexP (nd root σ).r 2)))
    (hw : w = scaleY (nd root σ) * (swapC (hexP (nd root σ).r 3) - swapC (hexP (nd root σ).r 2)))
    {ka k₈ kA kc : ℝ} (la : 0 < ka) (l₈ : 0 < k₈) (lA : 0 < kA) (lc : 0 < kc)
    (da : C1Start γa (ka * u)) (d₈ : C1Start c₈ (k₈ * w))
    (dA : C1Start γA (kA * (scaleY (nd root (false :: σ)) *
      (swapC (hexP (nd root (false :: σ)).r 5) - swapC (hexP (nd root (false :: σ)).r 0)))))
    (dc : C1Start γc (kc * (scaleY (nd root (false :: σ)) *
      (swapC (hexP (nd root (false :: σ)).r 1) - swapC (hexP (nd root (false :: σ)).r 0)))))
    {K : Set ℂ} (hF : filledHull (G.EU {8, 5, 0}) ⊆ K) (hK : K ⊆ Cone (G.v 1) u w)
    (hA4 : scaleY (nd root σ) * scaleY (nd root (false :: σ)) < 0 →
      (∃ ρ > 0, ∀ x ∈ G.E 0, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ → 0 < cross (ka * u) (x - G.v 1) * cross (ka * u) w) ∧
      (∃ ρ > 0, ∀ x ∈ G.E 1, x ≠ G.v 1 → ‖x - G.v 1‖ < ρ → cross (ka * u) (x - G.v 1) * cross (ka * u) w < 0)) :
    (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty := by
  have er : (nd root (false :: σ)).r = 1 + (nd root σ).r := by rw [nd_cons]; rfl
  rw [er] at dA dc
  exact hfillD_Y_split G hA1 hA2 iA ia ic i₈ rA ra rc r₈ (nd_valid root hroot σ).1.1.le
    (scaleY_ne_zero hroot hr1 hQ σ) (scaleY_ne_zero hroot hr1 hQ (false :: σ)) hu hw la l₈ lA lc da d₈ dA dc
    hF hK hA4

end LemmaT

end L33
