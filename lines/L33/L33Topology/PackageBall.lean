import L33Topology.PackageStep

/-!
# The modelling package, step 4 (iv), part 1: A.8 for the built step graphs (N 11.3 Step 3)

The region `R_{n+1}` of step `k` (`(stepGraph k).EU {0,…,5}`) lies in `closedBall 0 (epsY k)` with
`epsY k = 2 S_ξ(n+1) + (259/60)(dX + dY)(U k) + 3 w_{n+1}`:
* wall segments: `|p| ≤ w_{n+1}`;
* the wall chain: in the wall (G3) ball about `(w_n, 0)` (`g3_ball_wall`), so `|p| ≤ 3 w_{n+1}`;
* the seam chain: in the (G3) ball about `S(n)` (`Frame.g3_ball`), and `|S(n)| ≤ 2 S_ξ(n)`;
* the seam over `[0, S_ξ(n+1)]`: `0 ≤ f ξ ≤ ξ`, so `|p| ≤ 2 S_ξ(n+1)`.
The extra (a) input is `QSeamBound.fle`: `f ξ ≤ ξ` ((E3): `S_η = (X − Y)/2 ≤ (X + Y)/2 = S_ξ`).
`epsY_tendsto`: `epsY k → 0` when the unit sizes do (A.7 / L8 closed form: `λ^k`, `μ^k` decay).
-/

open Set Function Filter Topology Metric

namespace L33.Pkg

open L33.G3 L33.Seam L33.Contact L33.Wall

/-- **(a)** The seam lies below the diagonal (E3). -/
structure QSeamBound (Q : QData) : Prop where
  fle : ∀ ξ, 0 ≤ ξ → ξ ≤ (Sb (Q.U 0)).re → Q.f ξ ≤ ξ

/-- The radius of step `k`. -/
noncomputable def epsY (Q : QData) (k : ℕ) : ℝ :=
  2 * (Sb (Q.U k)).re + 259 / 60 * ((Q.U k).dX + (Q.U k).dY) + 3 * (Q.W k).wb

section ball
variable {Q : QData} (hq : QUnits Q)
  (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
  (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
  (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k))
  (hp : QPairs Q) (hF : Q.F.Good) (hfl : QSeamBound Q)

theorem norm_le_re_im (p : ℂ) : ‖p‖ ≤ |p.re| + |p.im| := Complex.norm_le_abs_re_add_abs_im p

include hq hfl in
/-- Seam points over `[0, x]`, `x ≤ S_ξ(0)`, have `|p| ≤ 2x`. -/
theorem seam_norm {a x : ℝ} (ha : 0 ≤ a) (hx : x ≤ (Sb (Q.U 0)).re) {p : ℂ} (hp' : p ∈ graphOn Q.f a x) :
    ‖p‖ ≤ 2 * x := by
  obtain ⟨⟨h1, h2⟩, h3⟩ := hp'
  have hre : 0 ≤ p.re := ha.trans h1
  have hf0 : 0 ≤ Q.f p.re := by
    rcases hre.lt_or_eq with h | h
    · exact (hq.E3 _ h (h2.trans hx)).le
    · rw [← h, hq.f0]
  have hfl' := hfl.fle _ hre (h2.trans hx)
  refine (norm_le_re_im p).trans ?_
  rw [abs_of_nonneg hre, h3, abs_of_nonneg hf0]
  linarith

include hq hfl hs in
theorem S_norm (k : ℕ) : ‖S (Q.U k)‖ ≤ 2 * (S (Q.U k)).re := by
  have e : (S (Q.U k)).im = Q.f (S (Q.U k)).re := by rw [← hq.sf k]; exact (hs k).onS []
  have hle : (S (Q.U k)).re ≤ (Sb (Q.U 0)).re := (S_re_le_Sb_re (hq.hU k)).trans (Sb_U_le hq k)
  exact seam_norm hq hfl (le_refl 0) hle ⟨⟨(hq.Spos k).le, le_rfl⟩, e⟩ |>.trans (le_refl _)

include hq hc hb hs wc wb hp hF hfl in
/-- **A.8 for the built step graphs** (`hYball`). -/
theorem stepGraph_ball (k : ℕ) :
    (stepGraph hq hc hb hs wc wb hp hF k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall 0 (epsY Q k) := by
  rw [EU_six']
  have hU := hq.hU k
  have hW := hq.hW k
  have hwa := hq.wpos k
  have hSl := S_re_le_Sb_re hU
  have hSb := Sb_U_le hq k
  have hSpos := hq.Spos k
  have hdx := hU.2.1
  have hdy := hU.2.2
  have hSn := S_norm hq hs hfl k
  have hE : 0 ≤ epsY Q k := by unfold epsY; linarith [hW.2.2]
  have seg : ∀ {a b : ℝ}, 0 ≤ a → b ≤ (Q.W k).wb → ∀ p ∈ graphOn (fun _ => (0 : ℝ)) a b, ‖p‖ ≤ epsY Q k := by
    intro a b ha hb' p ⟨⟨h1, h2⟩, h3⟩
    refine (norm_le_re_im p).trans ?_
    simp only at h3
    rw [h3, abs_zero, add_zero, abs_of_nonneg (ha.trans h1)]
    unfold epsY; nlinarith
  have wch : ∀ p ∈ wchainSet (Q.WF k) (Q.W k) true [], ‖p‖ ≤ epsY Q k := by
    obtain ⟨g1, g2⟩ := g3_ball_wall hW []
    have g1' : ∀ q, whex (wNode q (Q.W k)) ⊆
        closedBall (wA (Q.W k)) (99 / 35 * ((Q.W k).wb - (Q.W k).wa)) := fun q => g1 q
    have g2' : wseg (Q.W k) ⊆ closedBall (wA (Q.W k)) (99 / 35 * ((Q.W k).wb - (Q.W k).wa)) := g2
    have hball : wchainSet (Q.WF k) (Q.W k) true [] ⊆
        closedBall (wA (Q.W k)) (99 / 35 * ((Q.W k).wb - (Q.W k).wa)) := by
      rintro p (rfl | hp')
      · exact g2' ⟨⟨hW.2.2.le, le_rfl⟩, rfl⟩
      · obtain ⟨j, hj⟩ := mem_iUnion.mp hp'
        have := (wc k).hex _ hj
        exact g1' _ this
    intro p hp'
    have h := mem_closedBall.mp (hball hp')
    rw [dist_eq_norm] at h
    have : ‖wA (Q.W k)‖ = (Q.W k).wa := by
      simp [wA, Complex.norm_def, Complex.normSq_apply, Real.sqrt_mul_self hwa.le]
    calc ‖p‖ = ‖(p - wA (Q.W k)) + wA (Q.W k)‖ := by ring_nf
      _ ≤ ‖p - wA (Q.W k)‖ + ‖wA (Q.W k)‖ := norm_add_le _ _
      _ ≤ epsY Q k := by unfold epsY; nlinarith [hW.2.2]
  have sch : ∀ p ∈ chainSet (Q.SF k) (Q.U k) true [], ‖p‖ ≤ epsY Q k := by
    obtain ⟨g1, g2⟩ := Frame.g3_ball hF hU []
    have g1' : ∀ q, Q.F.hexF (gNode tau q (Q.U k)) ⊆
        closedBall (S (Q.U k)) (259 / 60 * ((Q.U k).dX + (Q.U k).dY)) := fun q => g1 q
    have g2' : seamRect (Q.U k) ⊆ closedBall (S (Q.U k)) (259 / 60 * ((Q.U k).dX + (Q.U k).dY)) := g2
    have hball : chainSet (Q.SF k) (Q.U k) true [] ⊆
        closedBall (S (Q.U k)) (259 / 60 * ((Q.U k).dX + (Q.U k).dY)) := by
      rintro p (rfl | hp')
      · exact g2' ⟨(Q.U k).Xa + (Q.U k).dX, ⟨by linarith, le_rfl⟩, (Q.U k).Ya + (Q.U k).dY,
          ⟨by linarith, le_rfl⟩, rfl⟩
      · obtain ⟨j, hj⟩ := mem_iUnion.mp hp'
        have := (hc k).hex _ hj
        exact g1' _ this
    intro p hp'
    have h := mem_closedBall.mp (hball hp')
    rw [dist_eq_norm] at h
    calc ‖p‖ = ‖(p - S (Q.U k)) + S (Q.U k)‖ := by ring_nf
      _ ≤ ‖p - S (Q.U k)‖ + ‖S (Q.U k)‖ := norm_add_le _ _
      _ ≤ epsY Q k := by unfold epsY; linarith [hW.2.2]
  intro p hp'
  rw [mem_closedBall, dist_zero_right]
  simp only [mem_union] at hp'
  rcases hp' with ((((h | h) | h) | h) | h) | h
  · exact seg (le_refl 0) hW.2.2.le p h
  · exact seg hwa.le le_rfl p h
  · exact wch p h
  · exact sch p h
  · have := seam_norm hq hfl hSpos.le hSb h; unfold epsY; linarith [hW.2.2]
  · have := seam_norm hq hfl (le_refl 0) (hSl.trans hSb) h; unfold epsY; linarith [hW.2.2]

/-- **`hεY`**: the radii tend to `0` when the unit sizes do (A.7 decay). -/
theorem epsY_tendsto (hS : Tendsto (fun k => (Sb (Q.U k)).re) atTop (𝓝 0))
    (hD : Tendsto (fun k => (Q.U k).dX + (Q.U k).dY) atTop (𝓝 0))
    (hw : Tendsto (fun k => (Q.W k).wb) atTop (𝓝 0)) : Tendsto (epsY Q) atTop (𝓝 0) := by
  have := ((hS.const_mul 2).add (hD.const_mul (259 / 60))).add (hw.const_mul 3)
  simp only [mul_zero, add_zero] at this
  exact this

end ball

end L33.Pkg
