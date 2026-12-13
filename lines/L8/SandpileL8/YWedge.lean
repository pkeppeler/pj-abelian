import SandpileL8.YGeom

/-!
# Covering half of the winding lemma (W2-cover), without angles

For a fan `v, V_0, ..., V_m` with strictly positive orientations
`orient v V_i V_(i+1) > 0` and `orient v V_m V_0 > 0`, every point `x` lies

* in some closed sector `i` (`orient v V_i x ≥ 0`, `orient v x V_(i+1) ≥ 0`), or
* in the closed exterior wedge (`orient v V_m x ≥ 0`, `orient v x V_0 ≥ 0`).

Inside sector `i`, `x` is either in the fan triangle or strictly beyond its outer edge. This is all that Lemma Y (ii)
containment needs: no winding number, no three-arc test.

Key step (`not_all_pos`): cyclically positive directions are not contained in an open half-plane
`{d | cross u d > 0}`, because `dot u d / cross u d` strictly decreases along the cycle.
-/

namespace SandpileL8.YSide

open SandpileL8.CertPilot (orient)

/-- 2D cross product. -/
def cr (a b : Pt) : ℝ := a.1 * b.2 - a.2 * b.1

/-- Dot product. -/
def dt (a b : Pt) : ℝ := a.1 * b.1 + a.2 * b.2

theorem orient_eq_cr (p q x : Pt) : orient p q x = cr (q - p) (x - p) := by
  simp only [orient, cr, Prod.fst_sub, Prod.snd_sub]

theorem cr_key (u a b : Pt) : dt u a * cr u b - dt u b * cr u a = (u.1 ^ 2 + u.2 ^ 2) * cr a b := by
  simp only [dt, cr]; ring

theorem cr_neg_left (u d : Pt) : cr (-u) d = - cr u d := by
  simp only [cr, Prod.fst_neg, Prod.snd_neg]; ring

theorem cr_swap (a b : Pt) : cr b a = - cr a b := by
  simp only [cr]; ring

/-- The ratio `dot u d / cross u d` strictly decreases along a positive turn inside the half-plane. -/
theorem ratio_lt {u a b : Pt} (ha : 0 < cr u a) (hb : 0 < cr u b) (hab : 0 < cr a b) :
    dt u b / cr u b < dt u a / cr u a := by
  have hu : 0 < u.1 ^ 2 + u.2 ^ 2 := by
    rcases eq_or_ne u.1 0 with h1 | h1
    · rcases eq_or_ne u.2 0 with h2 | h2
      · exfalso; simp only [cr, h1, h2, zero_mul, sub_zero] at ha; exact lt_irrefl 0 ha
      · positivity
    · positivity
  rw [div_lt_div_iff₀ hb ha]
  have := cr_key u a b
  nlinarith [mul_pos hu hab]

/-- **No open half-plane contains a cyclically positive direction list.** -/
theorem not_all_pos (d : ℕ → Pt) (m : ℕ) (hstep : ∀ i < m, 0 < cr (d i) (d (i + 1)))
    (hwrap : 0 < cr (d m) (d 0)) (u : Pt) : ¬ ∀ i ≤ m, 0 < cr u (d i) := by
  intro hall
  let f : ℕ → ℝ := fun i => dt u (d i) / cr u (d i)
  have hmono : ∀ i ≤ m, f i ≤ f 0 := by
    intro i
    induction i with
    | zero => intro _; exact le_refl _
    | succ k ih =>
      intro hk
      have := ratio_lt (hall k (by omega)) (hall (k + 1) hk) (hstep k (by omega))
      exact le_trans this.le (ih (by omega))
  have h1 := hmono m le_rfl
  have h2 := ratio_lt (hall m le_rfl) (hall 0 (Nat.zero_le _)) hwrap
  exact absurd h1 (not_le.mpr h2)

/-- **Sector covering.** Every direction `u` lies in a closed sector `[d_i, d_(i+1)]` (`i < m`) or in the closed
wrap sector `[d_m, d_0]`. -/
theorem sector_cover (d : ℕ → Pt) (m : ℕ) (hstep : ∀ i < m, 0 < cr (d i) (d (i + 1)))
    (hwrap : 0 < cr (d m) (d 0)) (u : Pt) :
    (∃ i < m, 0 ≤ cr (d i) u ∧ 0 ≤ cr u (d (i + 1))) ∨ (0 ≤ cr (d m) u ∧ 0 ≤ cr u (d 0)) := by
  by_contra hno
  push_neg at hno
  obtain ⟨hsec, hW⟩ := hno
  -- some `d_i0` has `cr (d i0) u ≥ 0`
  obtain ⟨i0, hi0, h0⟩ : ∃ i ≤ m, 0 ≤ cr (d i) u := by
    by_contra h
    push_neg at h
    exact not_all_pos d m hstep hwrap u (fun i hi => by have := h i hi; rw [cr_swap] at this; linarith)
  -- propagate forward to `m`
  have hfwd : ∀ k, i0 + k ≤ m → 0 ≤ cr (d (i0 + k)) u := by
    intro k
    induction k with
    | zero => intro _; simpa using h0
    | succ k ih =>
      intro hk
      have hp := ih (by omega)
      have := hsec (i0 + k) (by omega) hp
      rw [cr_swap] at this
      rw [← Nat.add_assoc]; linarith
  have hm : 0 ≤ cr (d m) u := by
    have := hfwd (m - i0) (by omega); rwa [Nat.add_sub_cancel' hi0] at this
  have hz : 0 < cr (d 0) u := by have := hW hm; rw [cr_swap] at this; linarith
  -- from 0, everything is strictly positive
  have hall : ∀ i ≤ m, 0 < cr (d i) u := by
    intro i
    induction i with
    | zero => intro _; exact hz
    | succ k ih =>
      intro hk
      have := hsec k (by omega) (ih (by omega)).le
      rw [cr_swap] at this; linarith
  exact not_all_pos d m hstep hwrap (-u) (fun i hi => by
    rw [cr_neg_left, cr_swap]; have := hall i hi; linarith)

/-- **Fan covering (W2-cover).** For a strictly positive fan with closed wrap, every point is in the fan union
`InU`, or strictly beyond the outer edge of some closed sector (`E_i`), or in the closed exterior wedge `W`. -/
theorem fan_cover (v : Pt) (Vs : List Pt) (m : ℕ) (hlen : Vs.length = m + 1)
    (hstep : ∀ i (h : i + 1 < Vs.length), 0 < orient v (Vs[i]'(by omega)) (Vs[i + 1]'h))
    (hwrap : (0:ℝ) < orient v (Vs[m]'(by omega)) (Vs[0]'(by omega))) (x : Pt) :
    InU v Vs x ∨
    (∃ i, ∃ h : i + 1 < Vs.length, 0 ≤ orient v (Vs[i]'(by omega)) x ∧ 0 ≤ orient v x (Vs[i + 1]'h) ∧
        orient (Vs[i]'(by omega)) (Vs[i + 1]'h) x < 0) ∨
    ((0:ℝ) ≤ orient v (Vs[m]'(by omega)) x ∧ (0:ℝ) ≤ orient v x (Vs[0]'(by omega))) := by
  let d : ℕ → Pt := fun i => Vs.getD i (0, 0) - v
  have hd : ∀ i (h : i < Vs.length), d i = Vs[i] - v := by
    intro i h; simp only [d, List.getD_eq_getElem _ _ h]
  have ho : ∀ i j (hi : i < Vs.length) (hj : j < Vs.length), orient v Vs[i] Vs[j] = cr (d i) (d j) := by
    intro i j hi hj; rw [orient_eq_cr, hd i hi, hd j hj]
  have hox : ∀ i (hi : i < Vs.length), orient v Vs[i] x = cr (d i) (x - v) := by
    intro i hi; rw [orient_eq_cr, hd i hi]
  have hxo : ∀ i (hi : i < Vs.length), orient v x Vs[i] = cr (x - v) (d i) := by
    intro i hi; rw [orient_eq_cr, hd i hi]
  have hs' : ∀ i < m, 0 < cr (d i) (d (i + 1)) := by
    intro i hi; rw [← ho i (i + 1) (by omega) (by omega)]; exact hstep i (by omega)
  have hw' : 0 < cr (d m) (d 0) := by rw [← ho m 0 (by omega) (by omega)]; exact hwrap
  rcases sector_cover d m hs' hw' (x - v) with ⟨i, hi, h1, h2⟩ | ⟨h1, h2⟩
  · have hi' : i + 1 < Vs.length := by omega
    rw [← hox i (by omega)] at h1
    rw [← hxo (i + 1) hi'] at h2
    rcases le_or_gt 0 (orient (Vs[i]'(by omega)) (Vs[i + 1]'hi') x) with h3 | h3
    · left
      refine ⟨i, hi', fanTri_of_orient h1 h3 ?_ (hstep i hi')⟩
      have : orient (Vs[i + 1]'hi') v x = orient v x (Vs[i + 1]'hi') := by simp only [orient]; ring
      rw [this]; exact h2
    · exact Or.inr (Or.inl ⟨i, hi', h1, h2, h3⟩)
  · right; right
    rw [← hox m (by omega)] at h1
    rw [← hxo 0 (by omega)] at h2
    exact ⟨h1, h2⟩

/-! ## Containment from separating-line certificates (Lemma Y (ii) semantics) -/

theorem fanTri_iff {v a b x : Pt} (hD : 0 < orient v a b) :
    FanTri v a b x ↔ 0 ≤ orient v a x ∧ 0 ≤ orient a b x ∧ 0 ≤ orient b v x := by
  constructor
  · rintro ⟨α, β, γ, hα, hβ, hγ, hs, rfl⟩
    have e1 : orient v a (α * v.1 + β * a.1 + γ * b.1, α * v.2 + β * a.2 + γ * b.2) = γ * orient v a b := by
      have : α = 1 - β - γ := by linarith
      subst this; simp only [orient]; ring
    have e2 : orient a b (α * v.1 + β * a.1 + γ * b.1, α * v.2 + β * a.2 + γ * b.2) = α * orient v a b := by
      have : β = 1 - α - γ := by linarith
      subst this; simp only [orient]; ring
    have e3 : orient b v (α * v.1 + β * a.1 + γ * b.1, α * v.2 + β * a.2 + γ * b.2) = β * orient v a b := by
      have : γ = 1 - α - β := by linarith
      subst this; simp only [orient]; ring
    rw [e1, e2, e3]
    exact ⟨mul_nonneg hγ hD.le, mul_nonneg hα hD.le, mul_nonneg hβ hD.le⟩
  · rintro ⟨h1, h2, h3⟩; exact fanTri_of_orient h1 h2 h3 hD

theorem continuous_orient (a b : Pt) : Continuous (fun y : Pt => orient a b y) := by
  unfold orient; fun_prop

/-- A strictly positive fan union is closed. -/
theorem isClosed_InU (v : Pt) (Vs : List Pt)
    (hstep : ∀ i (h : i + 1 < Vs.length), 0 < orient v (Vs[i]'(by omega)) (Vs[i + 1]'h)) :
    IsClosed {x | InU v Vs x} := by
  have heq : {x | InU v Vs x} = ⋃ i ∈ Finset.range (Vs.length - 1),
      {x | 0 ≤ orient v (Vs.getD i (0, 0)) x ∧ 0 ≤ orient (Vs.getD i (0, 0)) (Vs.getD (i + 1) (0, 0)) x ∧
        0 ≤ orient (Vs.getD (i + 1) (0, 0)) v x} := by
    ext x
    simp only [Set.mem_setOf_eq, Set.mem_iUnion, Finset.mem_range, exists_prop]
    constructor
    · rintro ⟨i, hi, hT⟩
      refine ⟨i, by omega, ?_⟩
      rw [List.getD_eq_getElem _ _ (by omega), List.getD_eq_getElem _ _ hi]
      exact (fanTri_iff (hstep i hi)).1 hT
    · rintro ⟨i, hi, hT⟩
      have hi' : i + 1 < Vs.length := by omega
      rw [List.getD_eq_getElem _ _ (by omega), List.getD_eq_getElem _ _ hi'] at hT
      exact ⟨i, hi', (fanTri_iff (hstep i hi')).2 hT⟩
  rw [heq]
  refine isClosed_biUnion_finset (fun i _ => ?_)
  have k : Continuous (fun _ : Pt => (0 : ℝ)) := continuous_const
  have := ((isClosed_le k (continuous_orient v (Vs.getD i (0, 0)))).inter
    (isClosed_le k (continuous_orient (Vs.getD i (0, 0)) (Vs.getD (i + 1) (0, 0))))).inter
    (isClosed_le k (continuous_orient (Vs.getD (i + 1) (0, 0)) v))
  convert this using 1
  ext y; simp [and_assoc]

/-- Closed outer region `E` of a sector `[P1, P2]` at `v`: in the closed sector and on the closed outer side of the
edge `P1 P2`. -/
def EReg (v P1 P2 x : Pt) : Prop := 0 ≤ orient v P1 x ∧ 0 ≤ orient v x P2 ∧ orient P1 P2 x ≤ 0

/-- Closed exterior wedge `W` at `v` between `P1 = V_m` and `P2 = V_0`. -/
def WReg (v P1 P2 x : Pt) : Prop := 0 ≤ orient v P1 x ∧ 0 ≤ orient v x P2

/-- Signed line functional of a certificate: `sg * orient a b x` (affine in `x`). -/
def lf (a b : Pt) (sg : ℝ) (x : Pt) : ℝ := sg * orient a b x

theorem lf_interp (a b : Pt) (sg : ℝ) (y c : Pt) (ε : ℝ) :
    lf a b sg (y + ε • (c - y)) = (1 - ε) * lf a b sg y + ε * lf a b sg c := by
  simp only [lf, orient, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, Prod.fst_sub, Prod.snd_sub,
    smul_eq_mul]; ring

/-- **Region-type certificate, outer region `E`** (`cands_region` / `cands_region_lines`, kind `E`): the line
functional is `≤ 0` at both region vertices `P1, P2` and on both recession directions `P1 - v`, `P2 - v`
(`crossdiff(a, b, v, P_i)`); with a strictly positive sector angle this bounds it on the whole closed region. -/
theorem lf_nonpos_E {v P1 P2 a b : Pt} {sg : ℝ} (hD : 0 < orient v P1 P2)
    (hP1 : lf a b sg P1 ≤ 0) (hP2 : lf a b sg P2 ≤ 0)
    (hd1 : sg * cr (b - a) (P1 - v) ≤ 0) (hd2 : sg * cr (b - a) (P2 - v) ≤ 0) :
    ∀ x, EReg v P1 P2 x → lf a b sg x ≤ 0 := by
  rintro x ⟨hM, hL, hE⟩
  -- Λ = orient v x P2, M = orient v P1 x, D = orient v P1 P2, S = Λ + M ≥ D
  set D := orient v P1 P2
  set Λ := orient v x P2
  set M := orient v P1 x
  set L1 := sg * cr (b - a) (P1 - v)
  set L2 := sg * cr (b - a) (P2 - v)
  have hEdge : orient P1 P2 x = D - Λ - M := by simp only [D, Λ, M, orient]; ring
  have hS : D ≤ Λ + M := by linarith
  have hfv1 : lf a b sg P1 = lf a b sg v + L1 := by
    simp only [lf, L1, orient, cr, Prod.fst_sub, Prod.snd_sub]; ring
  have hfv2 : lf a b sg P2 = lf a b sg v + L2 := by
    simp only [lf, L2, orient, cr, Prod.fst_sub, Prod.snd_sub]; ring
  have hfx : D * lf a b sg x = D * lf a b sg v + Λ * L1 + M * L2 := by
    simp only [lf, D, Λ, M, L1, L2, orient, cr, Prod.fst_sub, Prod.snd_sub]; ring
  -- (Λ + M) D f(x) ≤ (Λ + M - D)(Λ L1 + M L2) ≤ 0
  have hΛM : 0 < Λ + M := by linarith
  have key : (Λ + M) * (D * lf a b sg x) ≤ 0 := by
    rw [hfx]
    have hv1 : lf a b sg v ≤ -L1 := by linarith
    have hv2 : lf a b sg v ≤ -L2 := by linarith
    have h1 := mul_le_mul_of_nonneg_left hv1 (mul_nonneg hL hD.le)
    have h2 := mul_le_mul_of_nonneg_left hv2 (mul_nonneg hM hD.le)
    have h3 : 0 ≤ (Λ + M - D) := by linarith
    have h4 : Λ * L1 + M * L2 ≤ 0 := by nlinarith [mul_nonpos_iff.mpr (Or.inl ⟨hL, hd1⟩), mul_nonpos_iff.mpr (Or.inl ⟨hM, hd2⟩)]
    have h5 := mul_nonneg h3 (neg_nonneg.mpr h4)
    nlinarith [h1, h2, h5]
  have hpos : 0 < (Λ + M) * D := mul_pos hΛM hD
  by_contra hc
  push_neg at hc
  have : 0 < (Λ + M) * (D * lf a b sg x) := by rw [← mul_assoc]; exact mul_pos hpos hc
  linarith

/-- **Region-type certificate, exterior wedge `W`**: `≤ 0` at the apex `v` and on both recession directions. -/
theorem lf_nonpos_W {v P1 P2 a b : Pt} {sg : ℝ} (hD : 0 < orient v P1 P2)
    (hv : lf a b sg v ≤ 0) (hd1 : sg * cr (b - a) (P1 - v) ≤ 0) (hd2 : sg * cr (b - a) (P2 - v) ≤ 0) :
    ∀ x, WReg v P1 P2 x → lf a b sg x ≤ 0 := by
  rintro x ⟨hM, hL⟩
  set D := orient v P1 P2
  set Λ := orient v x P2
  set M := orient v P1 x
  set L1 := sg * cr (b - a) (P1 - v)
  set L2 := sg * cr (b - a) (P2 - v)
  have hfx : D * lf a b sg x = D * lf a b sg v + Λ * L1 + M * L2 := by
    simp only [lf, D, Λ, M, L1, L2, orient, cr, Prod.fst_sub, Prod.snd_sub]; ring
  have : D * lf a b sg x ≤ 0 := by rw [hfx]; nlinarith [mul_nonneg hL (neg_nonneg.mpr hd1), mul_nonneg hM (neg_nonneg.mpr hd2), mul_nonneg hD.le (neg_nonneg.mpr hv)]
  by_contra hc; push_neg at hc; linarith [mul_pos hD hc]

/-- A separating-line certificate for a convex piece `S` (interior witness `c`) against a closed region `R`. -/
def SepCert (S : Set Pt) (c : Pt) (R : Pt → Prop) : Prop :=
  ∃ a b : Pt, ∃ sg : ℝ, (∀ y ∈ S, 0 ≤ lf a b sg y) ∧ 0 < lf a b sg c ∧ ∀ x, R x → lf a b sg x ≤ 0

/-- **Containment (Lemma Y (ii), semantic form).** A convex piece `S` containing `c`, separated by a certificate
from every closed outer region `E_i` and from the closed exterior wedge `W` of a strictly positive fan, lies in the
fan union `U`. (Points of `S` near `c` avoid every region, so they are in `U` by `fan_cover`; `U` is closed.) -/
theorem subset_InU_of_certs (v : Pt) (Vs : List Pt) (m : ℕ) (hlen : Vs.length = m + 1)
    (hstep : ∀ i (h : i + 1 < Vs.length), 0 < orient v (Vs[i]'(by omega)) (Vs[i + 1]'h))
    (hwrap : (0:ℝ) < orient v (Vs[m]'(by omega)) (Vs[0]'(by omega)))
    (S : Set Pt) (hS : Convex ℝ S) (c : Pt) (hc : c ∈ S)
    (hE : ∀ i (h : i + 1 < Vs.length), SepCert S c (EReg v (Vs[i]'(by omega)) (Vs[i + 1]'h)))
    (hW : SepCert S c (WReg v (Vs[m]'(by omega)) (Vs[0]'(by omega)))) :
    ∀ y ∈ S, InU v Vs y := by
  intro y hy
  -- points y_ε = y + ε (c - y), ε ∈ (0, 1], are in U
  have hnear : ∀ ε : ℝ, 0 < ε → ε ≤ 1 → InU v Vs (y + ε • (c - y)) := by
    intro ε he0 he1
    have hyε : y + ε • (c - y) ∈ S := by
      have := hS hy hc (by linarith : (0:ℝ) ≤ 1 - ε) he0.le (by ring)
      convert this using 1
      ext <;> simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, Prod.fst_sub, Prod.snd_sub,
        smul_eq_mul] <;> ring
    have pos : ∀ a b : Pt, ∀ sg : ℝ, (∀ y ∈ S, 0 ≤ lf a b sg y) → 0 < lf a b sg c →
        0 < lf a b sg (y + ε • (c - y)) := by
      intro a b sg h1 h2
      rw [lf_interp]
      have := h1 y hy
      nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ 1 - ε) this, mul_pos he0 h2]
    rcases fan_cover v Vs m hlen hstep hwrap (y + ε • (c - y)) with h | ⟨i, hi, h1, h2, h3⟩ | ⟨h1, h2⟩
    · exact h
    · exfalso
      obtain ⟨a, b, sg, hS1, hc1, hR⟩ := hE i hi
      have := hR _ ⟨h1, h2, h3.le⟩
      linarith [pos a b sg hS1 hc1]
    · exfalso
      obtain ⟨a, b, sg, hS1, hc1, hR⟩ := hW
      have := hR _ ⟨h1, h2⟩
      linarith [pos a b sg hS1 hc1]
  -- closedness
  have hcl := isClosed_InU v Vs hstep
  have ht : Filter.Tendsto (fun n : ℕ => y + (1 / ((n : ℝ) + 1)) • (c - y)) Filter.atTop (nhds y) := by
    have h0 : Filter.Tendsto (fun n : ℕ => 1 / ((n : ℝ) + 1)) Filter.atTop (nhds 0) :=
      tendsto_one_div_add_atTop_nhds_zero_nat
    have := (h0.smul_const (c - y)).const_add y
    simpa using this
  refine hcl.mem_of_tendsto ht (Filter.Eventually.of_forall (fun n => ?_))
  have hn : (0:ℝ) < (n : ℝ) + 1 := by positivity
  exact hnear _ (by positivity) (by rw [div_le_one hn]; linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)])

end SandpileL8.YSide
