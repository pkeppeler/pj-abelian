import L33Topology.G3
import L33Topology.Concat

/-!
# (G3) for the walls (lines/L10/NOTES.md sec. 3.1, 8.2, 11.1 (B1))

**Re-proved from L8** `lines/L8/SandpileL8/Wall.lean` (statements and proofs copied, L8 names kept, in
`namespace L33.Wall`): `Wp`, `wall_form`, `xiStar`, `wall_contact`, `wall_child`, **`wall_triangle`** (the wall contact
triangle is `Dw/(3(1+r)) · T(r)`, L10 Theorem 3) and `wall_branch`.

New:
* `WSt` (`k_a, k_b, w_a, w_b`), `wStep`, `wNode`: the wall tree. Children are `[a, m]` = `(k_a, k_a+k_b, w_a, w_m)`
  and `[m, b]` = `(k_a+k_b, k_b, w_m, w_b)`, with `w_m` from `wall_child`.
* `wz`: the contact `(ξ*, w_b - w_a)`. `wbox`: `[w_a, w_b] × [0, Dw]`, which contains the contact and both
  children's contacts.
* `whex`: the hexagon `z + Dw/(3(1+r)) H(r)` (L10 Theorem 5 in the wall frame; `wall_tangentDir`).
* **`g3_ball_wall`**: every hexagon of the subtree of a wall node, and the node's wall segment, lie in
  `closedBall (w_a, 0) ((99/35) Dw)`. This is N 8.2's `2 √2 Dw = 2.83 Dw`, with `√2 ≤ 99/70`.
* `wNode_Dw_le`: depth-`d` nodes have `Dw ≤ (2/3)^d Dw₀`.
-/

open Set Function Metric

namespace L33.Wall

noncomputable def Wp (k c g w ξ η : ℝ) : ℝ := η * (η + c * ξ + g) + (ξ - w) ^ 2 / (2 * k ^ 2)

/-- Any quadratic with Hessian `(1/k^2, 2, c)` that vanishes with zero `ξ`-derivative at `(w, 0)` is `Wp`. -/
theorem wall_form {k c al be ga w : ℝ} (hk : k ≠ 0)
    (h0 : w ^ 2 / (2 * k ^ 2) + al * w + ga = 0) (h1 : w / k ^ 2 + al = 0) (ξ η : ℝ) :
    ξ ^ 2 / (2 * k ^ 2) + η ^ 2 + c * ξ * η + al * ξ + be * η + ga = Wp k c be w ξ η := by
  have hal : al = -(w / k ^ 2) := by linarith
  have hga : ga = -(w ^ 2 / (2 * k ^ 2)) - al * w := by linarith
  rw [hga, hal]
  unfold Wp
  field_simp
  ring

/-- Branch-'-' contact point `ξ*`. -/
noncomputable def xiStar (ka kb wa wb : ℝ) : ℝ := (kb * wa + ka * wb) / (ka + kb)

/-- **Contact of neighbouring wall pieces.** -/
theorem wall_contact {ka kb a wa wb ga gb : ℝ} (ha : 0 < ka) (hb : 0 < kb)
    (hg : ga - gb = 1 / (ka * kb) * xiStar ka kb wa wb) (u v : ℝ) :
    Wp ka a ga wa (xiStar ka kb wa wb + u) (wb - wa + v)
      - Wp kb (a + 1 / (ka * kb)) gb wb (xiStar ka kb wa wb + u) (wb - wa + v)
      = -(1 / (ka * kb)) * u * v + u ^ 2 * (1 / (2 * ka ^ 2) - 1 / (2 * kb ^ 2)) := by
  have hga : ga = gb + 1 / (ka * kb) * xiStar ka kb wa wb := by linarith
  rw [hga]
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  unfold Wp xiStar
  field_simp
  ring

/-- **Child touch.** With `k_m = k_a + k_b`, `m - a = 1/(k_a k_m)`, `b - m = 1/(k_m k_b)`, `b - a = 1/(k_a k_b)` and
branch-'-' contacts for `(a, m)`, `(m, b)`, `(a, b)`, the touch of the mediant piece is forced:
`w_m = w_a + (2 + r)/(3 (1 + r)) (w_b - w_a)` with `r = k_b/k_a`. -/
theorem wall_child {ka kb wa wb wm ga gb gm : ℝ} (ha : 0 < ka) (hb : 0 < kb)
    (ham : ga - gm = 1 / (ka * (ka + kb)) * xiStar ka (ka + kb) wa wm)
    (hmb : gm - gb = 1 / ((ka + kb) * kb) * xiStar (ka + kb) kb wm wb)
    (hab : ga - gb = 1 / (ka * kb) * xiStar ka kb wa wb) :
    wm = wa + (2 + kb / ka) / (3 * (1 + kb / ka)) * (wb - wa) := by
  have h1 : ka ≠ 0 := ha.ne'
  have h2 : kb ≠ 0 := hb.ne'
  have hE : 1 / (ka * (ka + kb)) * xiStar ka (ka + kb) wa wm
      + 1 / ((ka + kb) * kb) * xiStar (ka + kb) kb wm wb - 1 / (ka * kb) * xiStar ka kb wa wb = 0 := by
    linarith
  have hlin : 1 / (ka * (ka + kb)) * xiStar ka (ka + kb) wa wm
      + 1 / ((ka + kb) * kb) * xiStar (ka + kb) kb wm wb - 1 / (ka * kb) * xiStar ka kb wa wb
      = 3 / ((ka + 2 * kb) * (2 * ka + kb)) * (wm - (wa + (2 + kb / ka) / (3 * (1 + kb / ka)) * (wb - wa))) := by
    have h3 : ka + kb ≠ 0 := by positivity
    have h4 : ka + (ka + kb) ≠ 0 := by positivity
    have h5 : ka + kb + kb ≠ 0 := by positivity
    have h6 : ka + 2 * kb ≠ 0 := by positivity
    have h7 : 2 * ka + kb ≠ 0 := by positivity
    have h8 : 1 + kb / ka ≠ 0 := by positivity
    unfold xiStar
    field_simp
    ring
  rw [hlin] at hE
  have hc : 3 / ((ka + 2 * kb) * (2 * ka + kb)) ≠ 0 := by positivity
  have := (mul_eq_zero.1 hE).resolve_left hc
  linarith

/-- **Wall contact triangle = `T(r)`.** With the child touch of `wall_child`, `Dw = w_b - w_a` and contacts
`z_xy = (ξ*_xy, w_y - w_x)`: `z_am - z_ab = Dw/(3(1+r)) (-2, -(2r+1))` and
`z_mb - z_ab = Dw/(3(1+r)) (2r, -(r+2))`. -/
theorem wall_triangle {ka kb wa wb : ℝ} (ha : 0 < ka) (hb : 0 < kb) :
    let r := kb / ka
    let wm := wa + (2 + r) / (3 * (1 + r)) * (wb - wa)
    let s := (wb - wa) / (3 * (1 + r))
    xiStar ka (ka + kb) wa wm - xiStar ka kb wa wb = s * (-2) ∧
    (wm - wa) - (wb - wa) = s * (-(2 * r + 1)) ∧
    xiStar (ka + kb) kb wm wb - xiStar ka kb wa wb = s * (2 * r) ∧
    (wb - wm) - (wb - wa) = s * (-(r + 2)) := by
  intro r wm s
  have h1 : ka ≠ 0 := ha.ne'
  have h3 : ka + kb ≠ 0 := by positivity
  have h4 : ka + (ka + kb) ≠ 0 := by positivity
  have h5 : ka + kb + kb ≠ 0 := by positivity
  have h8 : 1 + kb / ka ≠ 0 := by positivity
  have h9 : 3 * (1 + kb / ka) ≠ 0 := by positivity
  simp only [r, wm, s, xiStar]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> (field_simp; ring)

/-- **Branch selection (L10 Theorem 3 (a)).** Let `(ξ*, η*)` be the critical point of `W_a - W_b` for Farey neighbours
(`b - a = 1/(k_a k_b)`). In cleared form, `η* k_a k_b = k_b^2 (ξ* - w_a) - k_a^2 (ξ* - w_b)` (the ξ-derivative
vanishes), and the gap is zero: `k_b^2 (ξ* - w_a)^2 = k_a^2 (ξ* - w_b)^2`. If the touches are ordered (`w_a < w_b`)
and the contact is in the closed domain (`η* ≥ 0`), it is the branch-'-' contact:
`ξ* = (k_b w_a + k_a w_b)/(k_a + k_b)` and `η* = w_b - w_a`. Branch '+' would give `η* = w_a - w_b < 0`. -/
theorem wall_branch {ka kb wa wb xs eta : ℝ} (ha : 0 < ka) (hb : 0 < kb) (hw : wa < wb)
    (hcrit : eta * ka * kb = kb ^ 2 * (xs - wa) - ka ^ 2 * (xs - wb))
    (hgap : kb ^ 2 * (xs - wa) ^ 2 = ka ^ 2 * (xs - wb) ^ 2) (heta : 0 ≤ eta) :
    xs = xiStar ka kb wa wb ∧ eta = wb - wa := by
  have hfac : (kb * (xs - wa) - ka * (xs - wb)) * (kb * (xs - wa) + ka * (xs - wb)) = 0 := by
    linear_combination hgap
  have hkk : 0 < ka * kb := mul_pos ha hb
  rcases mul_eq_zero.1 hfac with h | h
  · -- branch '+': eta = wa - wb < 0
    exfalso
    have : eta * (ka * kb) = (wa - wb) * (ka * kb) := by
      linear_combination hcrit + (ka + kb) * h
    have := mul_right_cancel₀ hkk.ne' this
    linarith
  · have hx : xs * (ka + kb) = kb * wa + ka * wb := by linear_combination h
    have hxs : xs = xiStar ka kb wa wb := by
      unfold xiStar; rw [eq_div_iff (by positivity)]; exact hx
    refine ⟨hxs, ?_⟩
    have : eta * (ka * kb) = (wb - wa) * (ka * kb) := by
      linear_combination hcrit + (kb - ka) * h
    exact mul_right_cancel₀ hkk.ne' this


/-! ## The wall tree -/

/-- A wall node: curvatures `k_a, k_b` of the Farey neighbours and their touches `w_a < w_b`. -/
structure WSt where
  ka : ℝ
  kb : ℝ
  wa : ℝ
  wb : ℝ

def WSt.Valid (s : WSt) : Prop := 0 < s.ka ∧ 0 < s.kb ∧ s.wa < s.wb

/-- The touch of the mediant piece (`wall_child`). -/
noncomputable def WSt.wm (s : WSt) : ℝ :=
  s.wa + (2 + s.kb / s.ka) / (3 * (1 + s.kb / s.ka)) * (s.wb - s.wa)

noncomputable def wStep (s : WSt) (b : Bool) : WSt :=
  if b then ⟨s.ka + s.kb, s.kb, s.wm, s.wb⟩ else ⟨s.ka, s.ka + s.kb, s.wa, s.wm⟩

noncomputable def wNode (p : List Bool) (s : WSt) : WSt := p.foldl wStep s

theorem wNode_append (p q : List Bool) (s : WSt) : wNode (p ++ q) s = wNode q (wNode p s) :=
  List.foldl_append ..

theorem frac_bounds {r : ℝ} (hr : 0 ≤ r) :
    1 / 3 ≤ (2 + r) / (3 * (1 + r)) ∧ (2 + r) / (3 * (1 + r)) ≤ 2 / 3 := by
  have h : 0 < 3 * (1 + r) := by positivity
  constructor
  · rw [le_div_iff₀ h]; linarith
  · rw [div_le_iff₀ h]; linarith

theorem wStep_valid {s : WSt} (hs : s.Valid) (b : Bool) :
    (wStep s b).Valid ∧ s.wa ≤ (wStep s b).wa ∧ (wStep s b).wb ≤ s.wb ∧
      (wStep s b).wb - (wStep s b).wa ≤ 2 / 3 * (s.wb - s.wa) := by
  obtain ⟨ha, hb, hw⟩ := hs
  obtain ⟨f1, f2⟩ := frac_bounds (div_nonneg hb.le ha.le)
  have hD : 0 < s.wb - s.wa := by linarith
  have m1 : s.wa + 1 / 3 * (s.wb - s.wa) ≤ s.wm := by
    unfold WSt.wm; nlinarith [mul_le_mul_of_nonneg_right f1 hD.le]
  have m2 : s.wm ≤ s.wa + 2 / 3 * (s.wb - s.wa) := by
    unfold WSt.wm; nlinarith [mul_le_mul_of_nonneg_right f2 hD.le]
  cases b
  · refine ⟨⟨ha, by show 0 < s.ka + s.kb; linarith, by show s.wa < s.wm; linarith⟩, le_rfl, ?_, ?_⟩
    · show s.wm ≤ s.wb; linarith
    · show s.wm - s.wa ≤ 2 / 3 * (s.wb - s.wa); linarith
  · refine ⟨⟨by show 0 < s.ka + s.kb; linarith, hb, by show s.wm < s.wb; linarith⟩, ?_, le_rfl, ?_⟩
    · show s.wa ≤ s.wm; linarith
    · show s.wb - s.wm ≤ 2 / 3 * (s.wb - s.wa); linarith

theorem wNode_valid (p : List Bool) : ∀ s : WSt, s.Valid →
    (wNode p s).Valid ∧ s.wa ≤ (wNode p s).wa ∧ (wNode p s).wb ≤ s.wb ∧
      (wNode p s).wb - (wNode p s).wa ≤ (2 / 3) ^ p.length * (s.wb - s.wa) := by
  induction p with
  | nil => exact fun s hs => ⟨hs, le_rfl, le_rfl, by simp [wNode]⟩
  | cons b p ih =>
    intro s hs
    obtain ⟨hv, h1, h2, h3⟩ := wStep_valid hs b
    obtain ⟨hv', h1', h2', h3'⟩ := ih _ hv
    refine ⟨hv', h1.trans h1', h2'.trans h2, ?_⟩
    show (wNode p (wStep s b)).wb - (wNode p (wStep s b)).wa ≤ (2 / 3) ^ (p.length + 1) * (s.wb - s.wa)
    rw [pow_succ]
    have : 0 ≤ (2 / 3 : ℝ) ^ p.length := by positivity
    nlinarith

/-- **Depth-`d` wall nodes have `Dw ≤ (2/3)^d Dw₀`.** -/
theorem wNode_Dw_le {s : WSt} (hs : s.Valid) (p : List Bool) :
    (wNode p s).wb - (wNode p s).wa ≤ (2 / 3) ^ p.length * (s.wb - s.wa) :=
  (wNode_valid p s hs).2.2.2

/-! ## Contacts, boxes, hexagons -/

/-- The wall contact `(ξ*, w_b - w_a)`. -/
noncomputable def wz (s : WSt) : ℂ := ⟨xiStar s.ka s.kb s.wa s.wb, s.wb - s.wa⟩

/-- The wall point `(w_a, 0)`. -/
def wA (s : WSt) : ℂ := ⟨s.wa, 0⟩

/-- The box `[w_a, w_b] × [0, Dw]`. -/
def wbox (s : WSt) : Set ℂ := {p | p.re ∈ Icc s.wa s.wb ∧ p.im ∈ Icc 0 (s.wb - s.wa)}

theorem xiStar_mem {s : WSt} (hs : s.Valid) : xiStar s.ka s.kb s.wa s.wb ∈ Icc s.wa s.wb := by
  obtain ⟨ha, hb, hw⟩ := hs
  unfold xiStar
  have h : 0 < s.ka + s.kb := by linarith
  constructor
  · rw [le_div_iff₀ h]; nlinarith
  · rw [div_le_iff₀ h]; nlinarith

theorem wz_mem {s : WSt} (hs : s.Valid) : wz s ∈ wbox s :=
  ⟨xiStar_mem hs, by show s.wb - s.wa ∈ Icc 0 (s.wb - s.wa); exact ⟨by linarith [hs.2.2], le_rfl⟩⟩

theorem wA_mem {s : WSt} (hs : s.Valid) : wA s ∈ wbox s :=
  ⟨⟨le_rfl, hs.2.2.le⟩, ⟨le_rfl, by show (0 : ℝ) ≤ s.wb - s.wa; linarith [hs.2.2]⟩⟩

theorem wbox_mono {s' s : WSt} (h1 : s.wa ≤ s'.wa) (h2 : s'.wb ≤ s.wb) : wbox s' ⊆ wbox s :=
  fun p ⟨⟨a1, a2⟩, ⟨b1, b2⟩⟩ => ⟨⟨h1.trans a1, a2.trans h2⟩, ⟨b1, by linarith⟩⟩

theorem wbox_close {s : WSt} {p q : ℂ} (hp : p ∈ wbox s) (hq : q ∈ wbox s) :
    ‖p - q‖ ≤ 99 / 70 * (s.wb - s.wa) := by
  obtain ⟨⟨a1, a2⟩, ⟨b1, b2⟩⟩ := hp
  obtain ⟨⟨c1, c2⟩, ⟨d1, d2⟩⟩ := hq
  have hD : 0 ≤ s.wb - s.wa := by linarith
  refine G3.norm_le_of_sq (by positivity) ?_
  simp only [Complex.sub_re, Complex.sub_im]
  have e1 : (p.re - q.re) ^ 2 ≤ (s.wb - s.wa) ^ 2 := sq_le_sq' (by linarith) (by linarith)
  have e2 : (p.im - q.im) ^ 2 ≤ (s.wb - s.wa) ^ 2 := sq_le_sq' (by linarith) (by linarith)
  nlinarith

theorem child_wz_mem {s : WSt} (hs : s.Valid) (b : Bool) : wz (wStep s b) ∈ wbox s := by
  obtain ⟨hv, h1, h2, -⟩ := wStep_valid hs b
  exact wbox_mono h1 h2 (wz_mem hv)

/-- The wall frame's scale `Dw/(3(1+r))`. -/
noncomputable def wsc (s : WSt) : ℝ := (s.wb - s.wa) / (3 * (1 + s.kb / s.ka))

/-- The wall node's hexagon `z + Dw/(3(1+r)) H(r)`. -/
noncomputable def whex (s : WSt) : Set ℂ :=
  convexHull ℝ (range fun i => wz s + (wsc s : ℂ) * hexP (s.kb / s.ka) i)

theorem children_wz {s : WSt} (hs : s.Valid) :
    wz (wStep s false) = wz s + (wsc s : ℂ) * hexP (s.kb / s.ka) 2 ∧
      wz (wStep s true) = wz s + (wsc s : ℂ) * hexP (s.kb / s.ka) 4 := by
  have hwt := wall_triangle (wa := s.wa) (wb := s.wb) hs.1 hs.2.1
  simp only at hwt
  obtain ⟨h1, h2, h3, h4⟩ := hwt
  have e : (s.wb - s.wa) / (3 * (1 + s.kb / s.ka)) = wsc s := rfl
  rw [e] at h1 h2 h3 h4
  refine ⟨?_, ?_⟩ <;> apply Complex.ext <;>
    simp [wz, wStep, hexP, WSt.wm, Complex.mul_re, Complex.mul_im] <;> linarith

theorem whex_close {s : WSt} (hs : s.Valid) {p : ℂ} (hp : p ∈ whex s) :
    ‖p - wz s‖ ≤ 99 / 70 * (s.wb - s.wa) := by
  obtain ⟨hl, hr⟩ := children_wz hs
  have hside : ‖wz (wStep s true) - wz (wStep s false)‖ ≤ 99 / 70 * (s.wb - s.wa) :=
    wbox_close (child_wz_mem hs true) (child_wz_mem hs false)
  rw [hl, hr, show wz s + (wsc s : ℂ) * hexP (s.kb / s.ka) 4 - (wz s + (wsc s : ℂ) * hexP (s.kb / s.ka) 2)
    = (wsc s : ℂ) * (hexP (s.kb / s.ka) 4 - hexP (s.kb / s.ka) 2) by ring] at hside
  have hr0 : 0 ≤ s.kb / s.ka := div_nonneg hs.2.1.le hs.1.le
  have hsub : whex s ⊆ closedBall (wz s)
      ‖(wsc s : ℂ) * (hexP (s.kb / s.ka) 4 - hexP (s.kb / s.ka) 2)‖ := by
    refine convexHull_min (range_subset_iff.mpr fun i => ?_) (convex_closedBall _ _)
    rw [mem_closedBall, dist_eq_norm, add_sub_cancel_left, norm_mul, norm_mul]
    exact mul_le_mul_of_nonneg_left (G3.hexP_norm_le hr0 i) (norm_nonneg _)
  have := hsub hp
  rw [mem_closedBall, dist_eq_norm] at this
  exact this.trans hside

/-- The wall segment `[w_a, w_b] × {0}` of a node. -/
def wseg (s : WSt) : Set ℂ := {p | p.re ∈ Icc s.wa s.wb ∧ p.im = 0}

/-- **(G3) for the walls.** Every hexagon of the subtree of the wall node `p`, and the node's wall segment, lie in
`closedBall (w_a, 0) ((99/35) Dw)`. -/
theorem g3_ball_wall {root : WSt} (hroot : root.Valid) (p : List Bool) :
    (∀ q : List Bool, whex (wNode (p ++ q) root) ⊆
      closedBall (wA (wNode p root)) (99 / 35 * ((wNode p root).wb - (wNode p root).wa))) ∧
    wseg (wNode p root) ⊆
      closedBall (wA (wNode p root)) (99 / 35 * ((wNode p root).wb - (wNode p root).wa)) := by
  set n := wNode p root
  obtain ⟨hn, -⟩ := wNode_valid p root hroot
  have hD : 0 ≤ n.wb - n.wa := by linarith [hn.2.2]
  refine ⟨fun q w hw => ?_, fun w hw => ?_⟩
  · rw [wNode_append] at hw
    obtain ⟨hv, h1, h2, h3⟩ := wNode_valid q n hn
    set n' := wNode q n
    have hc := whex_close hv hw
    have hz := wbox_close (wbox_mono h1 h2 (wz_mem hv)) (wA_mem hn)
    have hD' : n'.wb - n'.wa ≤ n.wb - n.wa := by linarith
    rw [mem_closedBall, dist_eq_norm]
    calc ‖w - wA n‖ = ‖(w - wz n') + (wz n' - wA n)‖ := by ring_nf
      _ ≤ ‖w - wz n'‖ + ‖wz n' - wA n‖ := norm_add_le _ _
      _ ≤ 99 / 35 * (n.wb - n.wa) := by linarith
  · have hw' : w ∈ wbox n := ⟨hw.1, ⟨by rw [hw.2], by rw [hw.2]; exact hD⟩⟩
    have := wbox_close hw' (wA_mem hn)
    rw [mem_closedBall, dist_eq_norm]
    linarith

/-! ## Consumers: wall gaps (Lemma T (iv)) and wall chains (`concat_arc`) -/

theorem pow_mul_le {d : ℕ} {D₀ x : ℝ} (hx : x ≤ (2 / 3) ^ d * D₀) :
    99 / 35 * x ≤ 99 / 35 * ((2 / 3) ^ d * D₀) := by linarith

open LemmaTIter LemmaT in
/-- **Lemma T (iv) for the wall gaps, with (G3) proved.** `LemmaTIter.cover_limit` for the wall family: the gap curve
of node `σ` lies in its subtree's wall hexagons and its wall segment (`hstruct`, the wall analogue of A.5). The radius
`(99/35) (2/3)^d Dw₀` comes from `g3_ball_wall` and `wNode_Dw_le`. -/
theorem cover_limit_wall {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
    (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
    (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})
    {root : WSt} (hroot : root.Valid)
    (hstruct : ∀ σ, J G σ ⊆ (⋃ q, whex (wNode (σ.reverse ++ q) root)) ∪ wseg (wNode σ.reverse root))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ := by
  refine cover_limit hG hL hR (ε := fun d => 99 / 35 * ((2 / 3) ^ d * (root.wb - root.wa))) ?_
    (fun σ => wA (wNode σ.reverse root)) (fun σ => ?_) hseam
  · have := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 2 / 3)
      (by norm_num : (2 / 3 : ℝ) < 1)).mul_const (root.wb - root.wa)).const_mul (99 / 35)
    simpa using this
  · obtain ⟨hh, hs⟩ := g3_ball_wall hroot σ.reverse
    have hD := wNode_Dw_le hroot σ.reverse
    rw [List.length_reverse] at hD
    have hrad := closedBall_subset_closedBall (x := wA (wNode σ.reverse root)) (pow_mul_le hD)
    exact (hstruct σ).trans (union_subset (iUnion_subset fun q => (hh q).trans hrad) (hs.trans hrad))

/-- The wall point `(w_b, 0)`. -/
def wB (s : WSt) : ℂ := ⟨s.wb, 0⟩

theorem whex_subset_ball {s : WSt} (hs : s.Valid) : whex s ⊆ closedBall (wz s) (99 / 70 * (s.wb - s.wa)) :=
  fun p hp => by rw [mem_closedBall, dist_eq_norm]; exact whex_close hs hp

/-- **`hdiam` for a wall chain.** -/
theorem wall_chain_diam {root : WSt} (hroot : root.Valid) (nodes : ℕ → List Bool)
    (hlen : ∀ n, n ≤ (nodes n).length) {A : ℕ → Set ℂ} (hA : ∀ n, A n ⊆ whex (wNode (nodes n) root)) :
    Filter.Tendsto (fun n => diam (A n)) Filter.atTop (nhds 0) := by
  have hD0 : 0 ≤ root.wb - root.wa := by linarith [hroot.2.2]
  have hb : ∀ n, diam (A n) ≤ 2 * (99 / 70) * ((2 / 3) ^ n * (root.wb - root.wa)) := by
    intro n
    obtain ⟨hv, -⟩ := wNode_valid (nodes n) root hroot
    have hsub := (hA n).trans (whex_subset_ball hv)
    have hR : 0 ≤ 99 / 70 * ((wNode (nodes n) root).wb - (wNode (nodes n) root).wa) := by
      have := hv.2.2; nlinarith
    have h1 := (diam_mono hsub isBounded_closedBall).trans (diam_closedBall hR)
    have h2 := wNode_Dw_le hroot (nodes n)
    have h3 : (2 / 3 : ℝ) ^ (nodes n).length ≤ (2 / 3) ^ n :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) (hlen n)
    have h5 := mul_le_mul_of_nonneg_right h3 hD0
    nlinarith
  have h0 : Filter.Tendsto (fun n : ℕ => 2 * (99 / 70) * ((2 / 3) ^ n * (root.wb - root.wa)))
      Filter.atTop (nhds 0) := by
    have := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 2 / 3)
      (by norm_num : (2 / 3 : ℝ) < 1)).mul_const (root.wb - root.wa)).const_mul (2 * (99 / 70))
    simpa using this
  exact squeeze_zero (fun n => diam_nonneg) hb h0

/-- **`hp` for a wall chain.** Junctions are the nodes' contacts, with common left (or right) wall point `q`. -/
theorem wall_chain_contacts {root : WSt} (hroot : root.Valid) (nodes : ℕ → List Bool)
    (hlen : ∀ n, n ≤ (nodes n).length) {q : ℂ}
    (hq : ∀ n, wA (wNode (nodes n) root) = q ∨ wB (wNode (nodes n) root) = q) :
    Filter.Tendsto (fun n => wz (wNode (nodes n) root)) Filter.atTop (nhds q) := by
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have hD0 : 0 ≤ root.wb - root.wa := by linarith [hroot.2.2]
  have hb : ∀ n, ‖wz (wNode (nodes n) root) - q‖ ≤ 99 / 70 * ((2 / 3) ^ n * (root.wb - root.wa)) := by
    intro n
    set s := wNode (nodes n) root
    obtain ⟨hv, -⟩ := wNode_valid (nodes n) root hroot
    have hqb : q ∈ wbox s := by
      rcases hq n with h | h
      · rw [← h]; exact wA_mem hv
      · rw [← h]; exact ⟨⟨hv.2.2.le, le_rfl⟩, ⟨le_rfl, by show (0 : ℝ) ≤ s.wb - s.wa; linarith [hv.2.2]⟩⟩
    have h1 := wbox_close (wz_mem hv) hqb
    have h2 := wNode_Dw_le hroot (nodes n)
    have h3 : (2 / 3 : ℝ) ^ (nodes n).length ≤ (2 / 3) ^ n :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) (hlen n)
    have h5 := mul_le_mul_of_nonneg_right h3 hD0
    nlinarith
  have h0 : Filter.Tendsto (fun n : ℕ => 99 / 70 * ((2 / 3) ^ n * (root.wb - root.wa)))
      Filter.atTop (nhds 0) := by
    have := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 2 / 3)
      (by norm_num : (2 / 3 : ℝ) < 1)).mul_const (root.wb - root.wa)).const_mul (99 / 70)
    simpa using this
  exact squeeze_zero (fun n => norm_nonneg _) hb h0

/-- **`concat_arc` for a wall chain**, with `hdiam` and `hp` from the wall (G3). -/
theorem wall_concat_arc_chain {root : WSt} (hroot : root.Valid) (nodes : ℕ → List Bool)
    (hlen : ∀ n, n ≤ (nodes n).length) {q : ℂ}
    (hq : ∀ n, wA (wNode (nodes n) root) = q ∨ wB (wNode (nodes n) root) = q)
    {γ : ∀ n, Path (wz (wNode (nodes n) root)) (wz (wNode (nodes (n + 1)) root))}
    (hinj : ∀ n, Injective (γ n))
    (hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) = {wz (wNode (nodes (n + 1)) root)})
    (hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n)))
    (hhex : ∀ n, range (γ n) ⊆ whex (wNode (nodes n) root)) (hqγ : ∀ n, q ∉ range (γ n)) :
    ∃ Γ : Path (wz (wNode (nodes 0) root)) q, Injective Γ ∧
      range Γ = insert q (⋃ n, range (γ n)) ∧
      closure (⋃ n, range (γ n)) = insert q (⋃ n, range (γ n)) :=
  L33.concat_arc (p := fun n => wz (wNode (nodes n) root)) hinj hcons hfar
    (wall_chain_diam hroot nodes hlen hhex) (wall_chain_contacts hroot nodes hlen hq) hqγ

end L33.Wall
