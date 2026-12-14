import Mathlib

/-!
# A5. Lemma B1 (L9 NOTES 4.12; PROOF.md sec. 4.5 step 3)

L9 NOTES 4.12: "If u* is in C^1(Q cap Omega) with |Du*| <= G there, then u* is G-Lipschitz on the convex set
Q cap Omega, so it extends uniquely and continuously to Q. If u* -> 0 at a dense set of boundary points of Q in dOmega,
the extension is 0 on all of Q cap dOmega."

Lean form (`lemmaB1`). `u` is a function on the whole space (in the application u* is defined everywhere on `Q`,
with value `0` on the walls). Hypotheses: `u` is `G`-Lipschitz on `S ∪ D` (`S` = the open part, `D` = the dense wall
touches, where `u = 0`), `B ⊆ closure D` (the walls), and `u = 0` on `B`. Conclusion: `u` is `G`-Lipschitz on
`S ∪ B`, hence continuous there. The first step (`|Du| ≤ G` on a convex open set gives `G`-Lipschitz) is Mathlib's
`Convex.lipschitzOnWith_of_nnnorm_hasFDerivWithin_le`; `lipschitzOnWith_of_deriv_bound` packages it.
-/

namespace L36

open Set Filter Topology
open scoped NNReal

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- `|Du| ≤ G` on a convex set gives `G`-Lipschitz (Mathlib, restated for reference). -/
theorem lipschitzOnWith_of_deriv_bound {S : Set V} (hS : Convex ℝ S) {u : V → ℝ} {u' : V → V →L[ℝ] ℝ}
    {G : ℝ≥0} (hu : ∀ x ∈ S, HasFDerivWithinAt u (u' x) S x) (hbd : ∀ x ∈ S, ‖u' x‖₊ ≤ G) :
    LipschitzOnWith G u S :=
  hS.lipschitzOnWith_of_nnNorm_hasFDerivWithin_le hu hbd

/-- **Lemma B1.** Lipschitz on `S ∪ D`, zero on `D` and on `B ⊆ closure D`: then Lipschitz on `S ∪ B`. -/
theorem lemmaB1 {S D B : Set V} {u : V → ℝ} {G : ℝ≥0} (hu : LipschitzOnWith G u (S ∪ D))
    (hD0 : ∀ x ∈ D, u x = 0) (hB : B ⊆ closure D) (hB0 : ∀ x ∈ B, u x = 0) :
    LipschitzOnWith G u (S ∪ B) := by
  -- the key estimate: `|u s| ≤ G dist s b` for `s ∈ S`, `b ∈ B`
  have key : ∀ s ∈ S, ∀ b ∈ B, dist (u s) (u b) ≤ G * dist s b := by
    intro s hs b hb
    obtain ⟨d, hdD, hdlim⟩ := mem_closure_iff_seq_limit.1 (hB hb)
    have hle : ∀ n, dist (u s) (u (d n)) ≤ G * dist s (d n) := fun n =>
      hu.dist_le_mul s (Or.inl hs) (d n) (Or.inr (hdD n))
    have hlim : Tendsto (fun n => G * dist s (d n)) atTop (𝓝 (G * dist s b)) :=
      (tendsto_const_nhds.dist hdlim).const_mul _
    have hconst : ∀ n, dist (u s) (u (d n)) = dist (u s) (u b) := fun n => by
      rw [hD0 _ (hdD n), hB0 b hb]
    exact ge_of_tendsto' hlim fun n => (hconst n) ▸ hle n
  refine LipschitzOnWith.of_dist_le_mul fun x hx y hy => ?_
  rcases hx with hx | hx <;> rcases hy with hy | hy
  · exact hu.dist_le_mul x (Or.inl hx) y (Or.inl hy)
  · exact key x hx y hy
  · rw [dist_comm, dist_comm x]; exact key y hy x hx
  · rw [hB0 x hx, hB0 y hy, dist_self]; positivity

/-- Consequence: continuity on `S ∪ B`, in particular on `closure S` when `closure S ⊆ S ∪ B`. -/
theorem lemmaB1_continuousOn {S D B : Set V} {u : V → ℝ} {G : ℝ≥0} (hu : LipschitzOnWith G u (S ∪ D))
    (hD0 : ∀ x ∈ D, u x = 0) (hB : B ⊆ closure D) (hB0 : ∀ x ∈ B, u x = 0) (hSB : closure S ⊆ S ∪ B) :
    ContinuousOn u (closure S) :=
  ((lemmaB1 hu hD0 hB hB0).continuousOn).mono hSB

end L36
