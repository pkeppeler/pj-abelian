import L33Topology.HexCone

/-!
# A.2 (ours): the child-cusp / parent-cusp pattern (lines/L10/NOTES.md sec. 9.1)

N 9.1: at `z_am` the chain fill is the hexagon of the left child `(a, m)`, with `r' = 1 + r` and `z_{a'b'} = z_am`. Its
rays there point along `(-1, -(r+1))` (`l_a`, the opposite ray) and `(r+1, -1)` (`l_m`, the same ray). At `z_mb` the
right child has `r'' = r/(1+r)`; after multiplying by `1 + r`, its rays are `(-(r+1), -r)` (`l_m`, the same ray) and
`(r, -(r+1))` (`l_b`, the opposite ray).

* `child_rays_left`, `child_rays_right`: these identities for `H(r)` (`hexP`), as exact algebra.
* `pattern_left`, `pattern_right`: with the parent's scale `s` and the child's scale `s'`, the child's ray vectors are
  `(s'/s)` times the parent's (shared parent `m`) and `-(s'/s)` times (smooth parent `a` / `b`). So if `s s' > 0`
  (P side, walls, Y side with equal signs of `Λ_Y`) the pattern is child-cusp; if `s s' < 0` (Y side, Q crosses 1),
  the roles swap: parent-cusp.
* The Y side is the coordinate swap, which is linear, so the same identities hold after `swapC`.
-/

namespace L33

theorem child_rays_left (r : ℝ) :
    hexP (1 + r) 1 - hexP (1 + r) 0 = -(hexP r 1 - hexP r 2) ∧
      hexP (1 + r) 5 - hexP (1 + r) 0 = hexP r 3 - hexP r 2 := by
  constructor <;> apply Complex.ext <;> simp [hexP] <;> ring

theorem child_rays_right {r : ℝ} (hr : 0 ≤ r) :
    ((1 + r : ℝ) : ℂ) * (hexP (r / (1 + r)) 1 - hexP (r / (1 + r)) 0) = hexP r 3 - hexP r 4 ∧
      ((1 + r : ℝ) : ℂ) * (hexP (r / (1 + r)) 5 - hexP (r / (1 + r)) 0) = -(hexP r 5 - hexP r 4) := by
  have h : (1 + r) ≠ 0 := by positivity
  constructor <;> apply Complex.ext <;> simp [hexP, Complex.mul_re, Complex.mul_im] <;> field_simp <;> ring

/-- **The pattern at `z_am`.** Child ray toward `c_a'` is `-(s'/s)` times the parent's ray toward `c_a`; child ray
toward `c_b' = c_m'` is `(s'/s)` times the parent's ray toward `c_m`. -/
theorem pattern_left {r s s' : ℝ} (hs : s ≠ 0) :
    (s' : ℂ) * (hexP (1 + r) 1 - hexP (1 + r) 0) = ((-(s' / s) : ℝ) : ℂ) * ((s : ℂ) * (hexP r 1 - hexP r 2)) ∧
      (s' : ℂ) * (hexP (1 + r) 5 - hexP (1 + r) 0) = ((s' / s : ℝ) : ℂ) * ((s : ℂ) * (hexP r 3 - hexP r 2)) := by
  obtain ⟨h1, h2⟩ := child_rays_left r
  have hs' : (s : ℂ) ≠ 0 := by exact_mod_cast hs
  rw [h1, h2]
  constructor <;> (push_cast; field_simp)

/-- **The pattern at `z_mb`** (child scale `s'`, normalised by `1 + r`). -/
theorem pattern_right {r s s' : ℝ} (hr : 0 ≤ r) (hs : s ≠ 0) :
    ((s' * (1 + r) : ℝ) : ℂ) * (hexP (r / (1 + r)) 1 - hexP (r / (1 + r)) 0) =
        ((s' / s : ℝ) : ℂ) * ((s : ℂ) * (hexP r 3 - hexP r 4)) ∧
      ((s' * (1 + r) : ℝ) : ℂ) * (hexP (r / (1 + r)) 5 - hexP (r / (1 + r)) 0) =
        ((-(s' / s) : ℝ) : ℂ) * ((s : ℂ) * (hexP r 5 - hexP r 4)) := by
  obtain ⟨h1, h2⟩ := child_rays_right hr
  have hs' : (s : ℂ) ≠ 0 := by exact_mod_cast hs
  constructor
  · rw [show ((s' * (1 + r) : ℝ) : ℂ) * (hexP (r / (1 + r)) 1 - hexP (r / (1 + r)) 0) =
      (s' : ℂ) * (((1 + r : ℝ) : ℂ) * (hexP (r / (1 + r)) 1 - hexP (r / (1 + r)) 0)) by push_cast; ring, h1]
    push_cast; field_simp
  · rw [show ((s' * (1 + r) : ℝ) : ℂ) * (hexP (r / (1 + r)) 5 - hexP (r / (1 + r)) 0) =
      (s' : ℂ) * (((1 + r : ℝ) : ℂ) * (hexP (r / (1 + r)) 5 - hexP (r / (1 + r)) 0)) by push_cast; ring, h2]
    push_cast; field_simp

/-- Signs: the shared ray has coefficient `s'/s`, the opposite one `-(s'/s)`. Same sign of the scales gives
`0 < s'/s` (child-cusp: m's rays coincide); opposite signs give `s'/s < 0` (parent-cusp: a's rays coincide). -/
theorem pattern_sign {s s' : ℝ} (hs : s ≠ 0) : (0 < s * s' → 0 < s' / s) ∧ (s * s' < 0 → s' / s < 0) := by
  have h2 : 0 < s * s := mul_self_pos.mpr hs
  have e : s' / s = s * s' / (s * s) := by field_simp
  rw [e]
  exact ⟨fun h => div_pos h h2, fun h => div_neg_of_neg_of_pos h h2⟩

end L33
