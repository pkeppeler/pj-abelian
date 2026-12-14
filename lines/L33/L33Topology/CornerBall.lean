import L33Topology.WallG3
import L33Topology.Placement

/-!
# Lemma G Step 3: the regions shrink to the corner (lines/L10/NOTES.md sec. 11.3 Step 3)

"R_n lies in the disc of radius C λ^{-n} about the corner: its boundary is the wall segment `[0, w_n]` plus chains of
`Y_n` of size `O(λ^{-n})` (G3 and B1 scale with the unit interval's increments)."

`lemmaG`'s `hYball`, `hPball` ask that the boundary curve of step `k` lie in `closedBall O (ε k)`, `ε k → 0`.
* `L33.Corner.ball_of_scaling`: a metric composition. The curve lies in a small ball around the corner, plus the
  hexagons of a wall family (each within `(99/35) D k` of a wall point) and of a seam family (each within
  `(259/60) E k` of a seam point). If the wall and seam points, `D k`, `E k` and the small ball are all
  `≤ C₀ ℓ^k` (`0 ≤ ℓ < 1`), then `ε k = (1 + 259/60) C₀ ℓ^k`.
* `hYball_of_scaling` (top wall `whex`, Y-side seam `hexY`) and `hPball_of_scaling` (left wall = `swapH` image of
  `whex`, P-side seam `hex`) instantiate it with `g3_ball_wall` and `Frame.g3_ball`.

**Named inputs (scaling, N 11.1 (E3) and L10 3.1 / 6.6; the L8 closed form, being proved in Lean by L8):**
the depth-`k` unit interval has `dX_k + dY_k ≤ C₀ ℓ^k`, `|S(n) - O| ≤ C₀ ℓ^k`, `Dw_k ≤ C₀ ℓ^k`,
`|(w_n, 0) - O| ≤ C₀ ℓ^k` (with `ℓ = λ`; NOTES' `λ^{-n}` for `n = -k ≤ 0`).
**Structural input:** the step-`k` curve lies in the small ball (wall segment, seam from the corner) together with the
unit interval's wall and seam hexagons (A.3, A.6, and N 11.3's description of the boundary).
-/

open Set Function Metric Filter Topology

namespace L33.Corner

open L33.G3 L33.Wall

/-- **Metric composition.** -/
theorem ball_of_scaling {O : ℂ} {ℓ C₀ : ℝ} (hℓ0 : 0 ≤ ℓ) (hℓ1 : ℓ < 1) (hC : 0 ≤ C₀)
    {R : ℕ → Set ℂ} {A B : ℕ → List Bool → Set ℂ} {a b : ℕ → ℂ} {D E : ℕ → ℝ}
    (hA : ∀ k q, A k q ⊆ closedBall (a k) (99 / 35 * D k))
    (hB : ∀ k q, B k q ⊆ closedBall (b k) (259 / 60 * E k))
    (ha : ∀ k, ‖a k - O‖ ≤ C₀ * ℓ ^ k) (hD : ∀ k, D k ≤ C₀ * ℓ ^ k)
    (hb : ∀ k, ‖b k - O‖ ≤ C₀ * ℓ ^ k) (hE : ∀ k, E k ≤ C₀ * ℓ ^ k)
    (hstruct : ∀ k, R k ⊆ closedBall O (C₀ * ℓ ^ k) ∪ (⋃ q, A k q) ∪ (⋃ q, B k q)) :
    Tendsto (fun k : ℕ => (1 + 259 / 60) * (C₀ * ℓ ^ k)) atTop (𝓝 0) ∧
      ∀ k, R k ⊆ closedBall O ((1 + 259 / 60) * (C₀ * ℓ ^ k)) := by
  refine ⟨?_, fun k p hp => ?_⟩
  · have := ((tendsto_pow_atTop_nhds_zero_of_lt_one hℓ0 hℓ1).const_mul C₀).const_mul (1 + 259 / 60)
    simpa using this
  have hpos : 0 ≤ C₀ * ℓ ^ k := mul_nonneg hC (pow_nonneg hℓ0 k)
  rw [mem_closedBall, dist_eq_norm]
  rcases hstruct k hp with (h | h) | h
  · rw [mem_closedBall, dist_eq_norm] at h; linarith
  · obtain ⟨q, hq⟩ := mem_iUnion.mp h
    have h1 := hA k q hq
    rw [mem_closedBall, dist_eq_norm] at h1
    have h2 := ha k
    have h3 := hD k
    calc ‖p - O‖ = ‖(p - a k) + (a k - O)‖ := by ring_nf
      _ ≤ ‖p - a k‖ + ‖a k - O‖ := norm_add_le _ _
      _ ≤ (1 + 259 / 60) * (C₀ * ℓ ^ k) := by nlinarith
  · obtain ⟨q, hq⟩ := mem_iUnion.mp h
    have h1 := hB k q hq
    rw [mem_closedBall, dist_eq_norm] at h1
    have h2 := hb k
    have h3 := hE k
    calc ‖p - O‖ = ‖(p - b k) + (b k - O)‖ := by ring_nf
      _ ≤ ‖p - b k‖ + ‖b k - O‖ := norm_add_le _ _
      _ ≤ (1 + 259 / 60) * (C₀ * ℓ ^ k) := by nlinarith

/-- **`hYball` from the scaling inputs** (Y side: top wall and Y-side seam). -/
theorem hYball_of_scaling {O : ℂ} {ℓ C₀ : ℝ} (hℓ0 : 0 ≤ ℓ) (hℓ1 : ℓ < 1) (hC : 0 ≤ C₀)
    {R : ℕ → Set ℂ} (wr : ℕ → WSt) (sr : ℕ → St) (hw : ∀ k, (wr k).Valid) (hs : ∀ k, Valid (sr k))
    (hwpt : ∀ k, ‖wA (wr k) - O‖ ≤ C₀ * ℓ ^ k) (hDw : ∀ k, (wr k).wb - (wr k).wa ≤ C₀ * ℓ ^ k)
    (hspt : ∀ k, ‖S (sr k) - O‖ ≤ C₀ * ℓ ^ k) (hdXY : ∀ k, (sr k).dX + (sr k).dY ≤ C₀ * ℓ ^ k)
    (hstruct : ∀ k, R k ⊆ closedBall O (C₀ * ℓ ^ k) ∪ (⋃ q, whex (wNode q (wr k))) ∪
      (⋃ q, hexY (gNode Contact.tau q (sr k)))) :
    Tendsto (fun k : ℕ => (1 + 259 / 60) * (C₀ * ℓ ^ k)) atTop (𝓝 0) ∧
      ∀ k, R k ⊆ closedBall O ((1 + 259 / 60) * (C₀ * ℓ ^ k)) :=
  ball_of_scaling hℓ0 hℓ1 hC (A := fun k q => whex (wNode q (wr k))) (B := fun k q => hexY (gNode Contact.tau q (sr k)))
    (a := fun k => wA (wr k)) (b := fun k => S (sr k)) (D := fun k => (wr k).wb - (wr k).wa)
    (E := fun k => (sr k).dX + (sr k).dY)
    (fun k q => (g3_ball_wall (hw k) []).1 q)
    (fun k q => (g3_ball_Y (hs k) []).1 q) hwpt hDw hspt hdXY hstruct

/-- The left-wall hexagons: the `ξ ↔ η` mirror of the wall family. -/
theorem swap_ball {X : Set ℂ} {c : ℂ} {ρ : ℝ} (h : X ⊆ closedBall c ρ) :
    swapH '' X ⊆ closedBall (swapH c) ρ := by
  rintro _ ⟨x, hx, rfl⟩
  have := h hx
  rw [mem_closedBall] at this ⊢
  rwa [isometry_swapH.dist_eq]

/-- **`hPball` from the scaling inputs** (P side: left wall = mirrored wall family, P-side seam). -/
theorem hPball_of_scaling {O : ℂ} {ℓ C₀ : ℝ} (hℓ0 : 0 ≤ ℓ) (hℓ1 : ℓ < 1) (hC : 0 ≤ C₀)
    {R : ℕ → Set ℂ} (wr : ℕ → WSt) (sr : ℕ → St) (hw : ∀ k, (wr k).Valid) (hs : ∀ k, Valid (sr k))
    (hwpt : ∀ k, ‖swapH (wA (wr k)) - O‖ ≤ C₀ * ℓ ^ k)
    (hDw : ∀ k, (wr k).wb - (wr k).wa ≤ C₀ * ℓ ^ k)
    (hspt : ∀ k, ‖S (sr k) - O‖ ≤ C₀ * ℓ ^ k) (hdXY : ∀ k, (sr k).dX + (sr k).dY ≤ C₀ * ℓ ^ k)
    (hstruct : ∀ k, R k ⊆ closedBall O (C₀ * ℓ ^ k) ∪ (⋃ q, swapH '' whex (wNode q (wr k))) ∪
      (⋃ q, hex (gNode Contact.tau q (sr k)))) :
    Tendsto (fun k : ℕ => (1 + 259 / 60) * (C₀ * ℓ ^ k)) atTop (𝓝 0) ∧
      ∀ k, R k ⊆ closedBall O ((1 + 259 / 60) * (C₀ * ℓ ^ k)) :=
  ball_of_scaling hℓ0 hℓ1 hC (A := fun k q => swapH '' whex (wNode q (wr k)))
    (B := fun k q => hex (gNode Contact.tau q (sr k)))
    (a := fun k => swapH (wA (wr k))) (b := fun k => S (sr k)) (D := fun k => (wr k).wb - (wr k).wa)
    (E := fun k => (sr k).dX + (sr k).dY)
    (fun k q => swap_ball ((g3_ball_wall (hw k) []).1 q))
    (fun k q => (g3_ball (hs k) []).1 q) hwpt hDw hspt hdXY hstruct

end L33.Corner
