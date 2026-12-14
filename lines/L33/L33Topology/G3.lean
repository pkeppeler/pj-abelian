import L33Topology.Contact
import L33Topology.ContactY
import L33Topology.HexCone
import L33Topology.UniformRadius
import L33Topology.Concat

/-!
# (G3): the per-node diameter bound, P side (lines/L10/NOTES.md sec. 7.4 l. 538, 8.2)

The tree of L10's seam recursion with positions: a node is `(Xa, Ya, r, dX, dY)`. Its seam point is
`S = ((Xa+Ya)/2, (Xa-Ya)/2)` and its contact is `z = (zPx, zPy)` (L8 `Contact.lean`, re-proved in
`L33.Contact`). The left child is `[a, m]` and the right child `[m, b]` (`gStep`, the positional form of
`Seam.sbStep`). The node's hexagon is `z + s H(r)` with `s = cT τ r · lamP τ r dX dY` (L10 Theorem 5 in Theorem 2's
frame; `contact_triangle_tau` says its contact triangle is `z + s T(r)`).

All constants are exact rationals:
* `contact_close`: `|z - S| ≤ (29/20)(dX + dY)` for `1 < t ≤ 43/25` (τ-range used: `τ < 1.7148059168 < 43/25`).
* `seamRect_close`: seam points of the node (`X ∈ [Xa, Xa+dX]`, `Y ∈ [Ya, Ya+dY]`) are within `(17/24)(dX + dY)`
  of `S` (`17/24 ≥ 1/√2`).
* `hex_close`: the hexagon lies within `|z_mb - z_am| ≤ (259/120)(dX + dY)` of `z`.
* **`g3_ball`**: for every node `σ` and every descendant `τ ++ σ`, the descendant's hexagon, and the seam rectangle of
  `σ`, lie in `closedBall (S σ) ((259/60)(dX_σ + dY_σ))`. NOTES' constant is 6.51; the exact route gives
  `259/60 ≈ 4.32`.
* **`cover_limit_tau`**: `LemmaTIter.cover_limit_G3` with `hG3` discharged. What remains is the structural input
  `hstruct`: the gap curve of `σ` lies in the union of its subtree's hexagons and its seam rectangle.
-/

open Set Function Metric TauCeti

namespace L33.G3

open L33.Seam L33.Contact

/-- A node of the positional tree. -/
structure St where
  Xa : ℝ
  Ya : ℝ
  r : ℝ
  dX : ℝ
  dY : ℝ

/-- The `(r, dX, dY)` part, as used by `Seam.sbNode`. -/
def St.tri (s : St) : ℝ × ℝ × ℝ := (s.r, s.dX, s.dY)

/-- One step down: `false` = `[a, m]`, `true` = `[m, b]`. -/
noncomputable def gStep (t : ℝ) (s : St) (b : Bool) : St :=
  if b then ⟨s.Xa + sX s.r t * s.dX, s.Ya + sY s.r t * s.dY, s.r / (1 + s.r), (1 - sX s.r t) * s.dX,
    (1 - sY s.r t) * s.dY⟩
  else ⟨s.Xa, s.Ya, 1 + s.r, sX s.r t * s.dX, sY s.r t * s.dY⟩

noncomputable def gNode (t : ℝ) (p : List Bool) (s : St) : St := p.foldl (gStep t) s

theorem tri_gStep (t : ℝ) (s : St) (b : Bool) : (gStep t s b).tri = sbStep t s.tri b := by
  cases b <;> rfl

theorem tri_gNode (t : ℝ) (p : List Bool) (s : St) : (gNode t p s).tri = sbNode t p s.tri := by
  induction p generalizing s with
  | nil => rfl
  | cons b p ih =>
    show (gNode t p (gStep t s b)).tri = sbNode t p (sbStep t s.tri b)
    rw [ih, tri_gStep]

theorem gNode_append (t : ℝ) (p q : List Bool) (s : St) :
    gNode t (p ++ q) s = gNode t q (gNode t p s) := List.foldl_append ..

/-- Positive data. -/
def Valid (s : St) : Prop := 0 < s.r ∧ 0 < s.dX ∧ 0 < s.dY

/-- `s'` is a sub-interval of `s` in both coordinates. -/
def Sub (s' s : St) : Prop :=
  s.Xa ≤ s'.Xa ∧ s'.Xa + s'.dX ≤ s.Xa + s.dX ∧ s.Ya ≤ s'.Ya ∧ s'.Ya + s'.dY ≤ s.Ya + s.dY

theorem Sub.refl (s : St) : Sub s s := ⟨le_rfl, le_rfl, le_rfl, le_rfl⟩

theorem Sub.trans {s'' s' s : St} (h₁ : Sub s'' s') (h₂ : Sub s' s) : Sub s'' s :=
  ⟨h₂.1.trans h₁.1, h₁.2.1.trans h₂.2.1, h₂.2.2.1.trans h₁.2.2.1, h₁.2.2.2.trans h₂.2.2.2⟩

theorem step_valid_sub {t : ℝ} (ht : 1 < t) {s : St} (hs : Valid s) (b : Bool) :
    Valid (gStep t s b) ∧ Sub (gStep t s b) s := by
  obtain ⟨hr, hx, hy⟩ := hs
  obtain ⟨⟨a1, -⟩, ⟨a2, -⟩, ⟨a3, -⟩, ⟨a4, -⟩⟩ := seam_bounds hr ht
  cases b
  · refine ⟨⟨by show 0 < 1 + s.r; linarith, mul_pos a1 hx, mul_pos a3 hy⟩, ?_⟩
    refine ⟨le_rfl, ?_, le_rfl, ?_⟩
    · show s.Xa + sX s.r t * s.dX ≤ s.Xa + s.dX; nlinarith
    · show s.Ya + sY s.r t * s.dY ≤ s.Ya + s.dY; nlinarith
  · refine ⟨⟨div_pos hr (by linarith), mul_pos a2 hx, mul_pos a4 hy⟩, ?_⟩
    refine ⟨?_, ?_, ?_, ?_⟩
    · show s.Xa ≤ s.Xa + sX s.r t * s.dX; nlinarith
    · show s.Xa + sX s.r t * s.dX + (1 - sX s.r t) * s.dX ≤ s.Xa + s.dX; nlinarith
    · show s.Ya ≤ s.Ya + sY s.r t * s.dY; nlinarith
    · show s.Ya + sY s.r t * s.dY + (1 - sY s.r t) * s.dY ≤ s.Ya + s.dY; nlinarith

theorem node_valid_sub {t : ℝ} (ht : 1 < t) (p : List Bool) :
    ∀ s : St, Valid s → Valid (gNode t p s) ∧ Sub (gNode t p s) s := by
  induction p with
  | nil => exact fun s hs => ⟨hs, Sub.refl s⟩
  | cons b p ih =>
    intro s hs
    obtain ⟨hv, hsub⟩ := step_valid_sub ht hs b
    obtain ⟨hv', hsub'⟩ := ih _ hv
    exact ⟨hv', hsub'.trans hsub⟩

/-! ## Points -/

/-- The seam point `S(a)` of a node. -/
noncomputable def S (s : St) : ℂ := ⟨(s.Xa + s.Ya) / 2, (s.Xa - s.Ya) / 2⟩

/-- The contact `z_ab` of a node. -/
noncomputable def z (t : ℝ) (s : St) : ℂ := ⟨zPx t s.r s.Xa s.Ya s.dX s.dY, zPy t s.r s.Xa s.Ya s.dX s.dY⟩

/-- The seam rectangle of a node: seam points `((X+Y)/2, (X-Y)/2)` with `X ∈ [Xa, Xa+dX]`, `Y ∈ [Ya, Ya+dY]`. -/
def seamRect (s : St) : Set ℂ :=
  {w | ∃ X ∈ Icc s.Xa (s.Xa + s.dX), ∃ Y ∈ Icc s.Ya (s.Ya + s.dY), w = ⟨(X + Y) / 2, (X - Y) / 2⟩}

theorem norm_le_of_sq {w : ℂ} {c : ℝ} (hc : 0 ≤ c) (h : w.re ^ 2 + w.im ^ 2 ≤ c ^ 2) : ‖w‖ ≤ c := by
  have h2 : ‖w‖ ^ 2 ≤ c ^ 2 := by rw [Complex.sq_norm, Complex.normSq_apply]; nlinarith
  by_contra hlt; push Not at hlt; nlinarith [norm_nonneg w]

theorem seamRect_close {s : St} (hs : Valid s) {w : ℂ} (hw : w ∈ seamRect s) :
    ‖w - S s‖ ≤ 17 / 24 * (s.dX + s.dY) := by
  obtain ⟨X, hX, Y, hY, rfl⟩ := hw
  obtain ⟨-, hx, hy⟩ := hs
  refine norm_le_of_sq (by positivity) ?_
  simp only [S, Complex.sub_re, Complex.sub_im]
  have h1 : 0 ≤ X - s.Xa := by linarith [hX.1]
  have h2 : X - s.Xa ≤ s.dX := by linarith [hX.2]
  have h3 : 0 ≤ Y - s.Ya := by linarith [hY.1]
  have h4 : Y - s.Ya ≤ s.dY := by linarith [hY.2]
  nlinarith [mul_nonneg h1 h3, mul_le_mul h2 h4 h3 hx.le, mul_le_mul h2 h2 h1 hx.le,
    mul_le_mul h4 h4 h3 hy.le, mul_pos hx hy]

theorem sub_mem_seamRect {s' s : St} (h : Sub s' s) (hs' : Valid s') : S s' ∈ seamRect s :=
  ⟨s'.Xa, ⟨h.1, by linarith [h.2.1, hs'.2.1]⟩, s'.Ya, ⟨h.2.2.1, by linarith [h.2.2.2, hs'.2.2]⟩, rfl⟩

/-! ## The contact bound (N 7.4 (G3), exact form) -/

theorem cx_eq {t r : ℝ} : cx t r = t / (2 * (t + r)) := by unfold cx; rw [div_div, mul_comm]
theorem cy_eq {t r : ℝ} : cy t r = 1 / (2 * (1 + r * t)) := by unfold cy; rw [div_div, mul_comm]

theorem ex_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) : ex t r = (r * t + t + 1) / (2 * (t + r)) := by
  unfold ex
  have h1 : t + r ≠ 0 := by positivity
  field_simp
  ring

theorem ey_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) : ey t r = (r + t - 1) / (2 * (1 + r * t)) := by
  unfold ey
  have h1 : 1 + r * t ≠ 0 := by positivity
  field_simp
  ring

/-- **Contact within `(29/20)(dX + dY)` of `S(a)`**, for `1 < t ≤ 43/25` (the τ-range: N 7.4 uses
`(rτ+1)/(τ+r) ≤ τ` and `(r+τ)/(1+rτ) ≤ τ`, valid for `τ ≥ 1`, and `(1 + τ)² ≤ 7.41`, valid for `τ ≤ 43/25`). -/
theorem contact_close {t : ℝ} (ht : 1 < t) (ht' : t ≤ 43 / 25) {s : St} (hs : Valid s) :
    ‖z t s - S s‖ ≤ 29 / 20 * (s.dX + s.dY) := by
  obtain ⟨hr, hx, hy⟩ := hs
  have ht0 : 0 < t := by linarith
  have e : z t s - S s = (s.dX : ℂ) * ⟨cx t s.r, ex t s.r⟩ + (s.dY : ℂ) * ⟨cy t s.r, ey t s.r⟩ := by
    apply Complex.ext <;> simp [z, S, zPx_lin, zPy_lin] <;> ring
  rw [e]
  have b1 : ‖(⟨cx t s.r, ex t s.r⟩ : ℂ)‖ ≤ 29 / 20 := by
    refine norm_le_of_sq (by norm_num) ?_
    simp only
    rw [cx_eq, ex_eq ht0 hr]
    have hd : 0 < 2 * (t + s.r) := by positivity
    have c1 : t / (2 * (t + s.r)) ≤ 1 / 2 := by rw [div_le_iff₀ hd]; nlinarith
    have c2 : 0 ≤ t / (2 * (t + s.r)) := by positivity
    have c3 : (s.r * t + t + 1) / (2 * (t + s.r)) ≤ (1 + t) / 2 := by
      rw [div_le_iff₀ hd]; nlinarith
    have c4 : 0 ≤ (s.r * t + t + 1) / (2 * (t + s.r)) := by positivity
    nlinarith [mul_le_mul c1 c1 c2 (by norm_num), mul_le_mul c3 c3 c4 (by linarith)]
  have b2 : ‖(⟨cy t s.r, ey t s.r⟩ : ℂ)‖ ≤ 29 / 20 := by
    refine norm_le_of_sq (by norm_num) ?_
    simp only
    rw [cy_eq, ey_eq ht0 hr]
    have hd : 0 < 2 * (1 + s.r * t) := by positivity
    have c1 : 1 / (2 * (1 + s.r * t)) ≤ 1 / 2 := by rw [div_le_iff₀ hd]; nlinarith
    have c2 : 0 ≤ 1 / (2 * (1 + s.r * t)) := by positivity
    have c3 : (s.r + t - 1) / (2 * (1 + s.r * t)) ≤ t / 2 := by
      rw [div_le_iff₀ hd]; nlinarith [mul_pos hr ht0]
    have c4 : 0 ≤ (s.r + t - 1) / (2 * (1 + s.r * t)) := div_nonneg (by linarith) hd.le
    nlinarith [mul_le_mul c1 c1 c2 (by norm_num), mul_le_mul c3 c3 c4 (by linarith)]
  calc ‖(s.dX : ℂ) * ⟨cx t s.r, ex t s.r⟩ + (s.dY : ℂ) * ⟨cy t s.r, ey t s.r⟩‖
      ≤ s.dX * ‖(⟨cx t s.r, ex t s.r⟩ : ℂ)‖ + s.dY * ‖(⟨cy t s.r, ey t s.r⟩ : ℂ)‖ := by
        refine (norm_add_le _ _).trans (le_of_eq ?_)
        rw [norm_mul, norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
          Real.norm_eq_abs, abs_of_pos hx, abs_of_pos hy]
    _ ≤ s.dX * (29 / 20) + s.dY * (29 / 20) := by gcongr
    _ = 29 / 20 * (s.dX + s.dY) := by ring

/-! ## The hexagon: generic frame -/

theorem one_lt_tau' : 1 < tau := one_lt_tau
theorem tau_le : tau ≤ 43 / 25 := by have := tau_mem; linarith

/-- A contact frame: the contact of a node, the scale of its hexagon, and the hexagon's vertex family. -/
structure Frame where
  zf : St → ℂ
  sc : St → ℝ
  v : ℝ → Fin 6 → ℂ

/-- The node's hexagon in the frame. -/
noncomputable def Frame.hexF (F : Frame) (s : St) : Set ℂ :=
  convexHull ℝ (range fun i => F.zf s + (F.sc s : ℂ) * F.v s.r i)

/-- What the bound needs from a frame. -/
structure Frame.Good (F : Frame) : Prop where
  close : ∀ s, Valid s → ‖F.zf s - S s‖ ≤ 29 / 20 * (s.dX + s.dY)
  left : ∀ s, Valid s → F.zf (gStep tau s false) = F.zf s + (F.sc s : ℂ) * F.v s.r 2
  right : ∀ s, Valid s → F.zf (gStep tau s true) = F.zf s + (F.sc s : ℂ) * F.v s.r 4
  vert : ∀ r, 0 ≤ r → ∀ i, ‖F.v r i‖ ≤ ‖F.v r 4 - F.v r 2‖

theorem Frame.hex_close {F : Frame} (hF : F.Good) {s : St} (hs : Valid s) {p : ℂ} (hp : p ∈ F.hexF s) :
    ‖p - F.zf s‖ ≤ ‖F.zf (gStep tau s true) - F.zf (gStep tau s false)‖ := by
  rw [hF.left s hs, hF.right s hs, show F.zf s + (F.sc s : ℂ) * F.v s.r 4 -
    (F.zf s + (F.sc s : ℂ) * F.v s.r 2) = (F.sc s : ℂ) * (F.v s.r 4 - F.v s.r 2) by ring]
  have hsub : F.hexF s ⊆ closedBall (F.zf s) ‖(F.sc s : ℂ) * (F.v s.r 4 - F.v s.r 2)‖ := by
    refine convexHull_min (range_subset_iff.mpr fun i => ?_) (convex_closedBall _ _)
    rw [mem_closedBall, dist_eq_norm, add_sub_cancel_left, norm_mul, norm_mul]
    exact mul_le_mul_of_nonneg_left (hF.vert s.r hs.1.le i) (norm_nonneg _)
  have := hsub hp
  rwa [mem_closedBall, dist_eq_norm] at this

/-- The triangle side `z_am z_mb` is within `(259/120)(dX + dY)`. -/
theorem Frame.side_close {F : Frame} (hF : F.Good) {s : St} (hs : Valid s) :
    ‖F.zf (gStep tau s true) - F.zf (gStep tau s false)‖ ≤ 259 / 120 * (s.dX + s.dY) := by
  obtain ⟨vl, -⟩ := step_valid_sub one_lt_tau hs false
  obtain ⟨vr, subr⟩ := step_valid_sub one_lt_tau hs true
  have cl := hF.close _ vl
  have cr := hF.close _ vr
  have hS : S (gStep tau s false) = S s := rfl
  have hsr := seamRect_close hs (sub_mem_seamRect subr vr)
  have hsum : (gStep tau s false).dX + (gStep tau s false).dY + ((gStep tau s true).dX +
      (gStep tau s true).dY) = s.dX + s.dY := by simp [gStep]; ring
  calc ‖F.zf (gStep tau s true) - F.zf (gStep tau s false)‖
      = ‖(F.zf (gStep tau s true) - S (gStep tau s true)) + (S (gStep tau s true) - S s)
          - (F.zf (gStep tau s false) - S (gStep tau s false))‖ := by rw [hS]; ring_nf
    _ ≤ ‖F.zf (gStep tau s true) - S (gStep tau s true)‖ + ‖S (gStep tau s true) - S s‖
          + ‖F.zf (gStep tau s false) - S (gStep tau s false)‖ :=
        (norm_sub_le _ _).trans (by gcongr; exact norm_add_le _ _)
    _ ≤ 259 / 120 * (s.dX + s.dY) := by nlinarith

/-- **(G3), generic frame.** For every node and every descendant, the descendant's hexagon lies in
`closedBall (S σ) ((259/60)(dX_σ + dY_σ))`, and so does `σ`'s seam rectangle. -/
theorem Frame.g3_ball {F : Frame} (hF : F.Good) {root : St} (hroot : Valid root) (p : List Bool) :
    (∀ q : List Bool, F.hexF (gNode tau (p ++ q) root) ⊆
      closedBall (S (gNode tau p root))
        (259 / 60 * ((gNode tau p root).dX + (gNode tau p root).dY))) ∧
    seamRect (gNode tau p root) ⊆ closedBall (S (gNode tau p root))
      (259 / 60 * ((gNode tau p root).dX + (gNode tau p root).dY)) := by
  set n := gNode tau p root
  obtain ⟨hn, -⟩ := node_valid_sub one_lt_tau p root hroot
  refine ⟨fun q w hw => ?_, fun w hw => ?_⟩
  · rw [gNode_append] at hw
    obtain ⟨hv, hsub⟩ := node_valid_sub one_lt_tau q n hn
    set n' := gNode tau q n
    have h1 := Frame.hex_close hF hv hw
    have h2 := Frame.side_close hF hv
    have h3 := hF.close _ hv
    have h4 := seamRect_close hn (sub_mem_seamRect hsub hv)
    have hdx : n'.dX + n'.dY ≤ n.dX + n.dY := by
      have := hsub.2.1; have := hsub.1; have := hsub.2.2.2; have := hsub.2.2.1; linarith
    have hpos : 0 ≤ n.dX + n.dY := by linarith [hn.2.1, hn.2.2]
    rw [mem_closedBall, dist_eq_norm]
    calc ‖w - S n‖ = ‖(w - F.zf n') + (F.zf n' - S n') + (S n' - S n)‖ := by ring_nf
      _ ≤ ‖w - F.zf n'‖ + ‖F.zf n' - S n'‖ + ‖S n' - S n‖ :=
          (norm_add_le _ _).trans (by gcongr; exact norm_add_le _ _)
      _ ≤ 259 / 60 * (n.dX + n.dY) := by nlinarith
  · have := seamRect_close hn hw
    rw [mem_closedBall, dist_eq_norm]
    have hpos : 0 ≤ n.dX + n.dY := by linarith [hn.2.1, hn.2.2]
    nlinarith

open LemmaTIter LemmaT in
/-- **Lemma T (iv) with (G3) proved**, generic frame. -/
theorem Frame.cover_limit {F : Frame} (hF : F.Good) {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt}
    (hG : ∀ σ, NodeHyps (G σ))
    (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
    (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})
    {root : St} (hroot : Valid root)
    (hstruct : ∀ σ, J G σ ⊆ (⋃ q, F.hexF (gNode tau (σ.reverse ++ q) root)) ∪
      seamRect (gNode tau σ.reverse root))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ := by
  refine cover_limit_G3 hG hL hR (t := tau) (r₀ := root.r) (x₀ := root.dX) (y₀ := root.dY)
    one_lt_tau hroot.1 hroot.2.1 hroot.2.2 (C := 259 / 60) (by norm_num)
    (fun σ => S (gNode tau σ.reverse root)) (fun σ => ?_) hseam
  have htri := tri_gNode tau σ.reverse root
  have e1 : (sbNode tau σ.reverse (root.r, root.dX, root.dY)).2.1 = (gNode tau σ.reverse root).dX := by
    rw [show (root.r, root.dX, root.dY) = root.tri from rfl, ← htri]; rfl
  have e2 : (sbNode tau σ.reverse (root.r, root.dX, root.dY)).2.2 = (gNode tau σ.reverse root).dY := by
    rw [show (root.r, root.dX, root.dY) = root.tri from rfl, ← htri]; rfl
  rw [e1, e2]
  obtain ⟨hh, hs⟩ := Frame.g3_ball hF hroot σ.reverse
  exact (hstruct σ).trans (union_subset (iUnion_subset fun q => hh q) hs)

theorem norm_le_norm_of_sq {w v : ℂ} (h : w.re ^ 2 + w.im ^ 2 ≤ v.re ^ 2 + v.im ^ 2) : ‖w‖ ≤ ‖v‖ := by
  have : ‖w‖ ^ 2 ≤ ‖v‖ ^ 2 := by
    rw [Complex.sq_norm, Complex.sq_norm, Complex.normSq_apply, Complex.normSq_apply]; nlinarith
  by_contra hlt; push Not at hlt; nlinarith [norm_nonneg w, norm_nonneg v]

/-! ## P side -/

/-- The scale of the P-side frame: `c Λ_P`. -/
noncomputable def scale (s : St) : ℝ := cT tau s.r * lamP tau s.r s.dX s.dY

/-- The P-side frame: contact `z`, scale `c Λ_P`, hexagon `H(r)` (L10 Theorem 5). -/
noncomputable def frameP : Frame := ⟨z tau, scale, hexP⟩

/-- The node's P-side hexagon `z + s H(r)`. -/
noncomputable def hex (s : St) : Set ℂ := frameP.hexF s

/-- L10 Theorem 2 in complex form: the children's contacts are the triangle vertices. -/
theorem children_contacts {s : St} (hr : 0 < s.r) :
    z tau (gStep tau s false) = z tau s + (scale s : ℂ) * hexP s.r 2 ∧
      z tau (gStep tau s true) = z tau s + (scale s : ℂ) * hexP s.r 4 := by
  obtain ⟨h1, h2, h3, h4⟩ := contact_triangle_tau hr s.Xa s.Ya s.dX s.dY
  refine ⟨?_, ?_⟩ <;> apply Complex.ext <;>
    simp [z, gStep, scale, hexP, Complex.mul_re, Complex.mul_im] <;> linarith

theorem hexP_norm_le {r : ℝ} (hr : 0 ≤ r) (i : Fin 6) :
    ‖hexP r i‖ ≤ ‖hexP r 4 - hexP r 2‖ := by
  apply norm_le_norm_of_sq
  fin_cases i <;> simp [hexP] <;> nlinarith

theorem frameP_good : frameP.Good where
  close _ hs := contact_close one_lt_tau tau_le hs
  left _ hs := (children_contacts hs.1).1
  right _ hs := (children_contacts hs.1).2
  vert _ hr i := hexP_norm_le hr i

theorem hex_close {s : St} (hs : Valid s) {p : ℂ} (hp : p ∈ hex s) :
    ‖p - z tau s‖ ≤ ‖z tau (gStep tau s true) - z tau (gStep tau s false)‖ :=
  Frame.hex_close frameP_good hs hp

theorem side_close {s : St} (hs : Valid s) :
    ‖z tau (gStep tau s true) - z tau (gStep tau s false)‖ ≤ 259 / 120 * (s.dX + s.dY) :=
  Frame.side_close frameP_good hs

/-- **(G3), P side.** -/
theorem g3_ball {root : St} (hroot : Valid root) (p : List Bool) :
    (∀ q : List Bool, hex (gNode tau (p ++ q) root) ⊆
      closedBall (S (gNode tau p root))
        (259 / 60 * ((gNode tau p root).dX + (gNode tau p root).dY))) ∧
    seamRect (gNode tau p root) ⊆ closedBall (S (gNode tau p root))
      (259 / 60 * ((gNode tau p root).dX + (gNode tau p root).dY)) :=
  Frame.g3_ball frameP_good hroot p

open LemmaTIter LemmaT in
/-- **Lemma T (iv) with (G3) proved** (P side). Remaining input `hstruct` (A.5). -/
theorem cover_limit_tau {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
    (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
    (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})
    {root : St} (hroot : Valid root)
    (hstruct : ∀ σ, J G σ ⊆ (⋃ q, hex (gNode tau (σ.reverse ++ q) root)) ∪
      seamRect (gNode tau σ.reverse root))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ :=
  Frame.cover_limit frameP_good hG hL hR hroot hstruct hseam

/-! ## Y side -/

/-- The Y-side contact of a node. -/
noncomputable def zY (t : ℝ) (s : St) : ℂ :=
  ⟨zYx t s.r s.Xa s.Ya s.dX s.dY, zYy t s.r s.Xa s.Ya s.dX s.dY⟩

/-- The scale of the Y-side frame: `c Λ_Y` (either sign). -/
noncomputable def scaleY (s : St) : ℝ := cT tau s.r * lamY tau s.r s.dX s.dY

/-- The Y-side frame: contact `zY`, scale `c Λ_Y`, hexagon `swap H(r)` (L8 `apexY_*`). -/
noncomputable def frameY : Frame := ⟨zY tau, scaleY, fun r i => swapC (hexP r i)⟩

/-- The node's Y-side hexagon. -/
noncomputable def hexY (s : St) : Set ℂ := frameY.hexF s

theorem fx_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) : fx t r = (r * t + t + 1) / (2 * (t + r)) := by
  unfold fx
  have h1 : t + r ≠ 0 := by positivity
  field_simp
  ring

theorem gx_eq {t r : ℝ} (ht : 0 < t) (hr : 0 < r) : gx t r = -((r + t - 1) / (2 * (1 + r * t))) := by
  unfold gx
  have h1 : 1 + r * t ≠ 0 := by positivity
  field_simp
  ring

theorem fy_eq {t r : ℝ} : fy t r = t / (2 * (t + r)) := by unfold fy; rw [div_div, mul_comm]
theorem gy_eq {t r : ℝ} : gy t r = -(1 / (2 * (1 + r * t))) := by unfold gy; rw [div_div, mul_comm]

theorem contact_close_Y {t : ℝ} (ht : 1 < t) (ht' : t ≤ 43 / 25) {s : St} (hs : Valid s) :
    ‖zY t s - S s‖ ≤ 29 / 20 * (s.dX + s.dY) := by
  obtain ⟨hr, hx, hy⟩ := hs
  have ht0 : 0 < t := by linarith
  have e : zY t s - S s = (s.dX : ℂ) * ⟨fx t s.r, fy t s.r⟩ + (s.dY : ℂ) * ⟨gx t s.r, gy t s.r⟩ := by
    apply Complex.ext <;> simp [zY, S, zYx_lin, zYy_lin] <;> ring
  rw [e]
  have b1 : ‖(⟨fx t s.r, fy t s.r⟩ : ℂ)‖ ≤ 29 / 20 := by
    refine norm_le_of_sq (by norm_num) ?_
    simp only
    rw [fx_eq ht0 hr, fy_eq]
    have hd : 0 < 2 * (t + s.r) := by positivity
    have c1 : t / (2 * (t + s.r)) ≤ 1 / 2 := by rw [div_le_iff₀ hd]; nlinarith
    have c2 : 0 ≤ t / (2 * (t + s.r)) := by positivity
    have c3 : (s.r * t + t + 1) / (2 * (t + s.r)) ≤ (1 + t) / 2 := by
      rw [div_le_iff₀ hd]; nlinarith
    have c4 : 0 ≤ (s.r * t + t + 1) / (2 * (t + s.r)) := by positivity
    nlinarith [mul_le_mul c1 c1 c2 (by norm_num), mul_le_mul c3 c3 c4 (by linarith)]
  have b2 : ‖(⟨gx t s.r, gy t s.r⟩ : ℂ)‖ ≤ 29 / 20 := by
    refine norm_le_of_sq (by norm_num) ?_
    simp only
    rw [gx_eq ht0 hr, gy_eq]
    have hd : 0 < 2 * (1 + s.r * t) := by positivity
    have c1 : 1 / (2 * (1 + s.r * t)) ≤ 1 / 2 := by rw [div_le_iff₀ hd]; nlinarith
    have c2 : 0 ≤ 1 / (2 * (1 + s.r * t)) := by positivity
    have c3 : (s.r + t - 1) / (2 * (1 + s.r * t)) ≤ t / 2 := by
      rw [div_le_iff₀ hd]; nlinarith [mul_pos hr ht0]
    have c4 : 0 ≤ (s.r + t - 1) / (2 * (1 + s.r * t)) := div_nonneg (by linarith) hd.le
    nlinarith [mul_le_mul c1 c1 c2 (by norm_num), mul_le_mul c3 c3 c4 (by linarith)]
  calc ‖(s.dX : ℂ) * ⟨fx t s.r, fy t s.r⟩ + (s.dY : ℂ) * ⟨gx t s.r, gy t s.r⟩‖
      ≤ s.dX * ‖(⟨fx t s.r, fy t s.r⟩ : ℂ)‖ + s.dY * ‖(⟨gx t s.r, gy t s.r⟩ : ℂ)‖ := by
        refine (norm_add_le _ _).trans (le_of_eq ?_)
        rw [norm_mul, norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
          Real.norm_eq_abs, abs_of_pos hx, abs_of_pos hy]
    _ ≤ s.dX * (29 / 20) + s.dY * (29 / 20) := by gcongr
    _ = 29 / 20 * (s.dX + s.dY) := by ring

/-- L10 Theorem 2, Y side, in complex form. -/
theorem children_contacts_Y {s : St} (hr : 0 < s.r) :
    zY tau (gStep tau s false) = zY tau s + (scaleY s : ℂ) * swapC (hexP s.r 2) ∧
      zY tau (gStep tau s true) = zY tau s + (scaleY s : ℂ) * swapC (hexP s.r 4) := by
  obtain ⟨h1, h2, h3, h4⟩ := contact_triangle_Y_tau hr s.Xa s.Ya s.dX s.dY
  refine ⟨?_, ?_⟩ <;> apply Complex.ext <;>
    simp [zY, gStep, scaleY, hexP, swapC, Complex.mul_re, Complex.mul_im] <;> linarith

theorem swapC_norm_le {r : ℝ} (hr : 0 ≤ r) (i : Fin 6) :
    ‖swapC (hexP r i)‖ ≤ ‖swapC (hexP r 4) - swapC (hexP r 2)‖ := by
  apply norm_le_norm_of_sq
  fin_cases i <;> simp [hexP, swapC] <;> nlinarith

theorem frameY_good : frameY.Good where
  close _ hs := contact_close_Y one_lt_tau tau_le hs
  left _ hs := (children_contacts_Y hs.1).1
  right _ hs := (children_contacts_Y hs.1).2
  vert _ hr i := swapC_norm_le hr i

/-- **(G3), Y side.** -/
theorem g3_ball_Y {root : St} (hroot : Valid root) (p : List Bool) :
    (∀ q : List Bool, hexY (gNode tau (p ++ q) root) ⊆
      closedBall (S (gNode tau p root))
        (259 / 60 * ((gNode tau p root).dX + (gNode tau p root).dY))) ∧
    seamRect (gNode tau p root) ⊆ closedBall (S (gNode tau p root))
      (259 / 60 * ((gNode tau p root).dX + (gNode tau p root).dY)) :=
  Frame.g3_ball frameY_good hroot p

open LemmaTIter LemmaT in
/-- **Lemma T (iv) with (G3) proved, Y side.** -/
theorem cover_limit_tau_Y {G : List Bool → PlaneGraph LemmaT.src LemmaT.tgt} (hG : ∀ σ, NodeHyps (G σ))
    (hL : ∀ σ, (G (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {6, 2, 1})
    (hR : ∀ σ, (G (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (G σ).EU {7, 3, 4})
    {root : St} (hroot : Valid root)
    (hstruct : ∀ σ, J G σ ⊆ (⋃ q, hexY (gNode tau (σ.reverse ++ q) root)) ∪
      seamRect (gNode tau σ.reverse root))
    (hseam : ∀ σ, (J G σ ∩ (G []).EU {2, 3}).Nonempty) :
    inside (J G []) = ⋃ σ, cells G σ :=
  Frame.cover_limit frameY_good hG hL hR hroot hstruct hseam

/-! ## Chains: `concat_arc`'s `hdiam` and `hp` -/

theorem Frame.hex_subset_ball {F : Frame} (hF : F.Good) {s : St} (hs : Valid s) :
    F.hexF s ⊆ closedBall (F.zf s) (259 / 120 * (s.dX + s.dY)) := fun p hp => by
  rw [mem_closedBall, dist_eq_norm]
  exact (Frame.hex_close hF hs hp).trans (Frame.side_close hF hs)

theorem node_sum_le {root : St} (hroot : Valid root) (p : List Bool) :
    (gNode tau p root).dX + (gNode tau p root).dY ≤ kap tau ^ p.length * (root.dX + root.dY) := by
  obtain ⟨-, -, hx, -, hy⟩ := node_bounds one_lt_tau p root.r root.dX root.dY hroot.1 hroot.2.1 hroot.2.2
  have htri := tri_gNode tau p root
  have e1 : (sbNode tau p (root.r, root.dX, root.dY)).2.1 = (gNode tau p root).dX := by
    rw [show (root.r, root.dX, root.dY) = root.tri from rfl, ← htri]; rfl
  have e2 : (sbNode tau p (root.r, root.dX, root.dY)).2.2 = (gNode tau p root).dY := by
    rw [show (root.r, root.dX, root.dY) = root.tri from rfl, ← htri]; rfl
  rw [e1] at hx; rw [e2] at hy
  linarith

theorem kap_pow_le {m n : ℕ} (h : m ≤ n) : kap tau ^ n ≤ kap tau ^ m :=
  pow_le_pow_of_le_one (kap_nonneg one_lt_tau) (kap_lt_one one_lt_tau).le h

/-- **`hdiam` for a chain.** If the `n`-th arc lies in the hexagon of a node at depth `≥ n`, the arcs' diameters
tend to `0`. -/
theorem Frame.chain_diam {F : Frame} (hF : F.Good) {root : St} (hroot : Valid root)
    (nodes : ℕ → List Bool) (hlen : ∀ n, n ≤ (nodes n).length) {A : ℕ → Set ℂ}
    (hA : ∀ n, A n ⊆ F.hexF (gNode tau (nodes n) root)) :
    Filter.Tendsto (fun n => diam (A n)) Filter.atTop (nhds 0) := by
  have hb : ∀ n, diam (A n) ≤ 2 * (259 / 120) * (kap tau ^ n * (root.dX + root.dY)) := by
    intro n
    obtain ⟨hv, -⟩ := node_valid_sub one_lt_tau (nodes n) root hroot
    have hsub := (hA n).trans (Frame.hex_subset_ball hF hv)
    have hR : 0 ≤ 259 / 120 * ((gNode tau (nodes n) root).dX + (gNode tau (nodes n) root).dY) := by
      have := hv.2.1; have := hv.2.2; positivity
    have h1 := (diam_mono hsub isBounded_closedBall).trans (diam_closedBall hR)
    have h2 := node_sum_le hroot (nodes n)
    have h3 := kap_pow_le (hlen n)
    have h4 : 0 ≤ root.dX + root.dY := by have := hroot.2.1; have := hroot.2.2; positivity
    have h5 := mul_le_mul_of_nonneg_right h3 h4
    nlinarith
  have h0 : Filter.Tendsto (fun n : ℕ => 2 * (259 / 120) * (kap tau ^ n * (root.dX + root.dY)))
      Filter.atTop (nhds 0) := by
    have := ((tendsto_pow_atTop_nhds_zero_of_lt_one (kap_nonneg one_lt_tau)
      (kap_lt_one one_lt_tau)).mul_const (root.dX + root.dY)).const_mul (2 * (259 / 120))
    simpa using this
  exact squeeze_zero (fun n => diam_nonneg) hb h0

/-- The right seam point `S(b)` of a node. -/
noncomputable def Sb (s : St) : ℂ :=
  ⟨(s.Xa + s.dX + (s.Ya + s.dY)) / 2, (s.Xa + s.dX - (s.Ya + s.dY)) / 2⟩

/-- **`hp` for a chain.** If the junction points are the contacts of nodes at depth `≥ n` whose left (or right) seam
point is `q`, they converge to `q`. -/
theorem Frame.chain_contacts {F : Frame} (hF : F.Good) {root : St} (hroot : Valid root)
    (nodes : ℕ → List Bool) (hlen : ∀ n, n ≤ (nodes n).length) {q : ℂ}
    (hq : ∀ n, S (gNode tau (nodes n) root) = q ∨ Sb (gNode tau (nodes n) root) = q) :
    Filter.Tendsto (fun n => F.zf (gNode tau (nodes n) root)) Filter.atTop (nhds q) := by
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have hb : ∀ n, ‖F.zf (gNode tau (nodes n) root) - q‖ ≤
      (29 / 20 + 17 / 24) * (kap tau ^ n * (root.dX + root.dY)) := by
    intro n
    set s := gNode tau (nodes n) root
    obtain ⟨hv, -⟩ := node_valid_sub one_lt_tau (nodes n) root hroot
    have h1 := hF.close s hv
    have hSq : ‖S s - q‖ ≤ 17 / 24 * (s.dX + s.dY) := by
      rcases hq n with h | h
      · rw [h, sub_self, norm_zero]; have := hv.2.1; have := hv.2.2; positivity
      · rw [← h, norm_sub_rev]
        exact seamRect_close hv ⟨s.Xa + s.dX, ⟨by linarith [hv.2.1], le_rfl⟩, s.Ya + s.dY,
          ⟨by linarith [hv.2.2], le_rfl⟩, rfl⟩
    have h2 := node_sum_le hroot (nodes n)
    have h3 := kap_pow_le (hlen n)
    have h4 : 0 ≤ root.dX + root.dY := by have := hroot.2.1; have := hroot.2.2; positivity
    have h5 := mul_le_mul_of_nonneg_right h3 h4
    calc ‖F.zf s - q‖ = ‖(F.zf s - S s) + (S s - q)‖ := by ring_nf
      _ ≤ ‖F.zf s - S s‖ + ‖S s - q‖ := norm_add_le _ _
      _ ≤ (29 / 20 + 17 / 24) * (kap tau ^ n * (root.dX + root.dY)) := by nlinarith
  have h0 : Filter.Tendsto (fun n : ℕ => (29 / 20 + 17 / 24) * (kap tau ^ n * (root.dX + root.dY)))
      Filter.atTop (nhds 0) := by
    have := ((tendsto_pow_atTop_nhds_zero_of_lt_one (kap_nonneg one_lt_tau)
      (kap_lt_one one_lt_tau)).mul_const (root.dX + root.dY)).const_mul (29 / 20 + 17 / 24)
    simpa using this
  exact squeeze_zero (fun n => norm_nonneg _) hb h0

/-- **`concat_arc` with (G3) for `hdiam` and `hp`.** The chain's `n`-th arc lies in the hexagon of node `nodes n`
(depth `≥ n`; fills in hexagons, LPS 7.1), and its junction points are those nodes' contacts, with common left (or
right) seam point `q`. -/
theorem Frame.concat_arc_chain {F : Frame} (hF : F.Good) {root : St} (hroot : Valid root)
    (nodes : ℕ → List Bool) (hlen : ∀ n, n ≤ (nodes n).length) {q : ℂ}
    (hq : ∀ n, S (gNode tau (nodes n) root) = q ∨ Sb (gNode tau (nodes n) root) = q)
    {γ : ∀ n, Path (F.zf (gNode tau (nodes n) root)) (F.zf (gNode tau (nodes (n + 1)) root))}
    (hinj : ∀ n, Injective (γ n))
    (hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) = {F.zf (gNode tau (nodes (n + 1)) root)})
    (hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n)))
    (hhex : ∀ n, range (γ n) ⊆ F.hexF (gNode tau (nodes n) root)) (hqγ : ∀ n, q ∉ range (γ n)) :
    ∃ Γ : Path (F.zf (gNode tau (nodes 0) root)) q, Injective Γ ∧
      range Γ = insert q (⋃ n, range (γ n)) ∧
      closure (⋃ n, range (γ n)) = insert q (⋃ n, range (γ n)) :=
  L33.concat_arc (p := fun n => F.zf (gNode tau (nodes n) root)) hinj hcons hfar
    (Frame.chain_diam hF hroot nodes hlen hhex) (Frame.chain_contacts hF hroot nodes hlen hq) hqγ

end L33.G3
