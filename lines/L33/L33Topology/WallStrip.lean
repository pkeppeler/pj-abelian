import L33Topology.WallG3
import L33Topology.LemmaG

/-!
# (B1), strip form (lines/L10/NOTES.md sec. 11.1 (B1)), and `LemmaG.StepHyps.strip`

(B1): "Top-wall hexagons of `[c, c']` lie in `(w_c, w_c') × [Dw/3, Dw]`, with `Dw = w_c' - w_c`. Proof:
`Z = z_ab + Dw/(3(1+r)) H(r)`. The ξ-offsets of `H(r)` range over `[-2, 2r]`, attained at `z_am`, `z_mb`, whose ξ are
weighted means of touches in `(w_c, w_c')`. The η-offsets range over `[-2(r+1), 0]`, so η is in `[Dw/3, Dw]`."

* `L33.Wall.whex_strip`: exactly this, in Lean (exact algebra from `wall_triangle` / `children_wz`).
* `L33.Wall.subtree_strip`: every hexagon of the subtree of a wall node lies in the open strip `w_a < ξ < w_b`.
* `L33.Wall.strip_of_B1`: `LemmaG.StepHyps.strip`. `G_W(n, n+1)` lies in the subtree hexagons and wall segment of
  `[w_n, w_{n+1}]`; the wall part of cut (c) minus `(w_n, 0)` lies in the subtree hexagons of `[w_{n-1}, w_n]`
  (wall-chain inputs, A.6). Then the closed strip `w_n ≤ ξ ≤ w_{n+1}` is the required convex closed set.
-/

open Set Function Metric

namespace L33.Wall

theorem xiStar_strict {s : WSt} (hs : s.Valid) :
    s.wa < xiStar s.ka s.kb s.wa s.wb ∧ xiStar s.ka s.kb s.wa s.wb < s.wb := by
  obtain ⟨ha, hb, hw⟩ := hs
  unfold xiStar
  have h : 0 < s.ka + s.kb := by linarith
  constructor
  · rw [lt_div_iff₀ h]; nlinarith
  · rw [div_lt_iff₀ h]; nlinarith

theorem wsc_nonneg {s : WSt} (hs : s.Valid) : 0 ≤ wsc s := by
  unfold wsc
  have := hs.2.2
  have : 0 ≤ s.kb / s.ka := div_nonneg hs.2.1.le hs.1.le
  apply div_nonneg <;> linarith

/-- **(B1)**: a wall hexagon lies in `(w_a, w_b) × [Dw/3, Dw]`. -/
theorem whex_strip {s : WSt} (hs : s.Valid) :
    whex s ⊆ {p | p.re ∈ Ioo s.wa s.wb ∧ p.im ∈ Icc ((s.wb - s.wa) / 3) (s.wb - s.wa)} := by
  obtain ⟨hl, hr⟩ := children_wz hs
  obtain ⟨vl, -, -, -⟩ := wStep_valid hs false
  obtain ⟨vr, -, -, -⟩ := wStep_valid hs true
  have xl : s.wa < xiStar s.ka (s.ka + s.kb) s.wa s.wm := (xiStar_strict vl).1
  have xr : xiStar (s.ka + s.kb) s.kb s.wm s.wb < s.wb := (xiStar_strict vr).2
  have x0 := xiStar_strict hs
  have hl1 := congrArg Complex.re hl
  have hr1 := congrArg Complex.re hr
  simp [wz, wStep, hexP, Complex.mul_re] at hl1 hr1
  have hsc := wsc_nonneg hs
  have hr0 : 0 ≤ s.kb / s.ka := div_nonneg hs.2.1.le hs.1.le
  have hk : wsc s * (2 * (s.kb / s.ka + 1)) = 2 / 3 * (s.wb - s.wa) := by
    unfold wsc
    have : 1 + s.kb / s.ka ≠ 0 := by positivity
    field_simp
    ring
  have hD := hs.2.2
  refine convexHull_min (range_subset_iff.mpr fun i => ?_) ?_
  · -- the six vertices
    fin_cases i <;> simp [wz, hexP, Complex.mul_re, Complex.mul_im] <;>
      and_intros <;> nlinarith [mul_nonneg hsc hr0]
  · -- the strip is convex
    intro x hx y hy a b ha hb hab
    obtain ⟨⟨x1, x2⟩, x3, x4⟩ := hx
    obtain ⟨⟨y1, y2⟩, y3, y4⟩ := hy
    simp only [mem_ofPred_eq, Complex.add_re, Complex.add_im, Complex.real_smul, Complex.re_ofReal_mul,
      Complex.im_ofReal_mul]
    have hb' : b = 1 - a := by linarith
    subst hb'
    refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;>
      rcases ha.eq_or_lt with rfl | ha' <;> rcases hb.eq_or_lt with h0 | hb'' <;> nlinarith

/-- Every hexagon of the subtree of a wall node lies in the open strip `w_a < ξ < w_b`. -/
theorem subtree_strip {s : WSt} (hs : s.Valid) (q : List Bool) :
    whex (wNode q s) ⊆ {p | s.wa < p.re ∧ p.re < s.wb} := by
  obtain ⟨hv, h1, h2, -⟩ := wNode_valid q s hs
  intro p hp
  obtain ⟨⟨a1, a2⟩, -⟩ := whex_strip hv hp
  exact ⟨lt_of_le_of_lt h1 a1, lt_of_lt_of_le a2 h2⟩

/-- **`LemmaG.StepHyps.strip` from (B1).** `G_W(n, n+1)` lies in the subtree hexagons and wall segment of the wall
node `cur = [w_n, w_{n+1}]`; the wall part of cut (c), minus `(w_n, 0)`, lies in the subtree hexagons of
`prev = [w_{n-1}, w_n]` (wall-chain inputs, A.6). Then the closed strip `w_n ≤ ξ ≤ w_{n+1}` works. -/
theorem strip_of_B1 (G : PlaneGraph LemmaGStep.src LemmaGStep.tgt) {cur prev : WSt} (hcur : cur.Valid)
    (hprev : prev.Valid) (hadj : prev.wb ≤ cur.wa)
    (hGW : G.EU {1, 2, 7} ⊆ (⋃ q, whex (wNode q cur)) ∪ wseg cur)
    (hc9 : G.E 9 \ {G.v 1} ⊆ ⋃ q, whex (wNode q prev)) :
    ∃ Sg : Set ℂ, Convex ℝ Sg ∧ IsClosed Sg ∧ G.EU {1, 2, 7} ⊆ Sg ∧ Disjoint (G.E 9 \ {G.v 1}) Sg := by
  refine ⟨{p | cur.wa ≤ p.re ∧ p.re ≤ cur.wb}, ?_, ?_, ?_, ?_⟩
  · intro x hx y hy a b ha hb hab
    obtain ⟨x1, x2⟩ := hx
    obtain ⟨y1, y2⟩ := hy
    simp only [mem_ofPred_eq, Complex.add_re, Complex.real_smul, Complex.re_ofReal_mul]
    have e1 : a * cur.wa + b * cur.wa = cur.wa := by rw [← add_mul, hab, one_mul]
    have e2 : a * cur.wb + b * cur.wb = cur.wb := by rw [← add_mul, hab, one_mul]
    constructor <;> nlinarith [mul_le_mul_of_nonneg_left x1 ha, mul_le_mul_of_nonneg_left y1 hb,
      mul_le_mul_of_nonneg_left x2 ha, mul_le_mul_of_nonneg_left y2 hb]
  · exact (isClosed_le continuous_const Complex.continuous_re).inter
      (isClosed_le Complex.continuous_re continuous_const)
  · intro p hp
    rcases hGW hp with h | h
    · obtain ⟨q, hq⟩ := mem_iUnion.mp h
      obtain ⟨a1, a2⟩ := subtree_strip hcur q hq
      exact ⟨a1.le, a2.le⟩
    · exact ⟨h.1.1, h.1.2⟩
  · rw [disjoint_left]
    intro p hp hpS
    obtain ⟨q, hq⟩ := mem_iUnion.mp (hc9 hp)
    obtain ⟨-, a2⟩ := subtree_strip hprev q hq
    have := hpS.1
    linarith

end L33.Wall
