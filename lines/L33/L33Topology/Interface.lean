import L33Topology.Concat
import L33Topology.IsArc

/-!
# Interface C1 → C2 / C4

The chains of the plane graphs of `LemmaT`, `LemmaGStep`, `LemmaGInit` are edges `IsArc (E i) x y`.
For a chain built from countably many fill arcs (NOTES 7.4 (i)), `concat_isArc` produces exactly
that from the hypotheses of `concat_arc` (C1).
-/

open Set Function Filter Topology Metric

namespace L33

/-- **C1 output as a plane-graph edge.** -/
theorem concat_isArc {p : ℕ → ℂ} {γ : ∀ n, Path (p n) (p (n + 1))} {q : ℂ}
    (hinj : ∀ n, Injective (γ n))
    (hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) = {p (n + 1)})
    (hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n)))
    (hdiam : Tendsto (fun n => diam (range (γ n))) atTop (𝓝 0))
    (hp : Tendsto p atTop (𝓝 q)) (hq : ∀ n, q ∉ range (γ n)) :
    IsArc (insert q (⋃ n, range (γ n))) (p 0) q := by
  obtain ⟨Γ, hΓ, hrange, -⟩ := concat_arc hinj hcons hfar hdiam hp hq
  exact ⟨Γ, hΓ, hrange⟩

end L33
