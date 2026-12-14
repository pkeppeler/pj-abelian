import L33Topology.PackageStep
import L33Topology.LemmaG

/-! Referee R30, sec. 18 (against L33 de72397). The built step graphs plug into `LemmaG.side` with no adapter:
`stepGraph_match` is literally `side`'s `hmatch`, and `stepGraph_v0` is its `hO` with `O = 0`. What remains for one
side of Lemma G is `StepHyps` at every step and the corner balls (`hball`, `hε`). -/

open Set Metric Filter Topology L33 L33.Pkg L33.G3 L33.Wall

namespace R31

noncomputable def side_pkg {Q : QData} (hq : QUnits Q)
    (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
    (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
    (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k)) (hp : QPairs Q)
    (hF : Q.F.Good)
    (hG : ∀ k, LemmaG.StepHyps (stepGraph hq hc hb hs wc wb hp hF k)) {ε : ℕ → ℝ}
    (hball : ∀ k, (stepGraph hq hc hb hs wc wb hp hF k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall 0 (ε k))
    (hε : Tendsto ε atTop (𝓝 0)) :=
  LemmaG.side hG (stepGraph_match hq hc hb hs wc wb hp hF) (stepGraph_v0 hq hc hb hs wc wb hp hF) hball hε

end R31

#print axioms R31.side_pkg
#check @R31.side_pkg
