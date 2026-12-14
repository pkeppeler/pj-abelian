import SandpileL8.XFam

/-!
# L8: the cross-family contact certificates of L11 sec. 4.5 (`crosscontacts.py`), kernel-checked

Every check of `crosscontacts.py` is restated for the Lean objects of `XFam.lean` and checked by `posRE` (strict) or
`nnRE` (non-strict) in the kernel. Two parameter ranges, as in the script:
* case 2: `0 < e ≤ tau^(-2)` (unit intervals `n ≥ 1`), via `w = e tau^2 ∈ (0, 1]` (`e2 = w / tau^2`);
* case 1: `e = 1` (`n = 0`, the interval `[-1, 0]`).

Results (all for the Lean objects, no hypotheses):
* `topWall_side` (case 2): the top wall's two child containers lie strictly on the wall side of the `(1,1)` line `l`
  through the shared contact `z = zYe e`, and the Y root's two child containers strictly on the seam side.
* `chkRoot_ok`, `chkYL_ok`, `chkYR_ok` (case 1): strict separating lines through vertices of the Y root octagon, per
  fan triangle of L8's own fans; their semantic form (`topWall_m1_*`, in `XFamFan.lean`, which needs `YTree`): the
  wall child containers miss the Y root's `U`, and the Y child containers' `U` miss the wall root container.
* `hull_nonneg`, `hull_neg`, `fanTri_nonneg`, `fanTri_neg`: the affine sign along convex hulls and fan triangles.
* `wallStep_pos` (cases 1, 2): `Dw_(m-1) > 0`, so the child wall heights `sW Dw`, `(1 - sW) Dw` are `< Dw` (`sW 1 = 1/2`).
* `leftWall_side` (cases 1, 2): the left wall's child containers strictly on the wall side of `l` through the P contact
  `zPe e`, the P root's child containers (49 vertices each) strictly on the seam side; and `Dv_(m-1) < S_ξ(m)`.
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.CertPilot (orient)

/-! ## Non-strict sign -/

def nnRE (fuel : Nat) (os0 os1 ow0 ow1 : Bool) (e : RE) : Bool :=
  (RE.divs e).all (dsgn fuel os0 os1 ow0 ow1) &&
    (P2.isZeroP (RE.norm e).1 || autoBox fuel os0 os1 ow0 ow1 (P2.mul (RE.norm e).1 (RE.norm e).2))

theorem nnRE_sound {fuel : Nat} {os0 os1 ow0 ow1 : Bool} {e : RE} (h : nnRE fuel os0 os1 ow0 ow1 e = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0)
    (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : 0 ≤ RE.eval s w e := by
  unfold nnRE at h
  rw [Bool.and_eq_true, List.all_eq_true] at h
  obtain ⟨hd, hp⟩ := h
  obtain ⟨hD, he⟩ := RE.norm_sound s w e (fun d hd' => dsgn_sound (hd d hd') hs0 hs1 hw0 hw1 e0 e1 f0 f1)
  rw [he]
  rcases Bool.or_eq_true_iff.mp hp with hz | hp
  · rw [P2.isZeroP_sound _ hz s w, zero_div]
  · have hND := autoBox_sound hp hs0 hs1 hw0 hw1 e0 e1 f0 f1
    rw [P2.ev_mul] at hND
    have : P2.ev (RE.norm e).1 s w / P2.ev (RE.norm e).2 s w
        = P2.ev (RE.norm e).1 s w * P2.ev (RE.norm e).2 s w / (P2.ev (RE.norm e).2 s w) ^ 2 := by
      field_simp; ring
    rw [this]
    exact (div_pos hND (by positivity)).le

/-! ## The two parameter ranges -/

def e2 : RE := RE.w / RE.tau ^ 2
def e1 : RE := 1
def F : Nat := 8

/-- Case 2 strict check. -/
def C2 (x : RE) : Bool := posRE F false false true false x
/-- Case 1 strict and non-strict checks (constants). -/
def C1 (x : RE) : Bool := posRE F false false false false x
def N1 (x : RE) : Bool := nnRE F false false false false x

theorem tau_pos' : 0 < tau := lt_trans zero_lt_one one_lt_tau

theorem eval_e2 (s : ℝ) {e : ℝ} : RE.eval s (e * tau ^ 2) e2 = e := by
  have := tau_pos'
  simp [e2]; field_simp

theorem eval_e1 (s w : ℝ) : RE.eval s w e1 = 1 := by simp [e1]

theorem C2_sound {x : RE} (h : C2 x = true) {e : ℝ} (he0 : 0 < e) (he1 : e * tau ^ 2 ≤ 1) :
    0 < RE.eval 0 (e * tau ^ 2) x :=
  posRE_sound h le_rfl zero_le_one (by have := tau_pos'; positivity) he1 (by simp) (by simp)
    (fun _ => by have := tau_pos'; positivity) (by simp)

theorem C1_sound {x : RE} (h : C1 x = true) : 0 < RE.eval 0 0 x :=
  posRE_sound h le_rfl zero_le_one le_rfl zero_le_one (by simp) (by simp) (by simp) (by simp)

theorem N1_sound {x : RE} (h : N1 x = true) : 0 ≤ RE.eval 0 0 x :=
  nnRE_sound h le_rfl zero_le_one le_rfl zero_le_one (by simp) (by simp) (by simp) (by simp)

set_option maxRecDepth 100000

/-! ## Top wall vs seam Y, case 2 -/

def chkW2 : Bool :=
  (List.finRange 7).all (fun i => C2 (-(sideR (zYeR e2) (WLR e2 i))) && C2 (-(sideR (zYeR e2) (WRR e2 i)))) &&
  (List.finRange 8).all (fun i => C2 (sideR (zYeR e2) (YLR e2 i)) && C2 (sideR (zYeR e2) (YRR e2 i)))

theorem chkW2_ok : chkW2 = true := by decide +kernel

theorem topWall_side {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1 / tau ^ 2) :
    (∀ i, side (zYe e) (WL e i) < 0) ∧ (∀ i, side (zYe e) (WR e i) < 0) ∧
    (∀ i, 0 < side (zYe e) (YL e i)) ∧ (∀ i, 0 < side (zYe e) (YR e i)) := by
  have ht := tau_pos'
  have he1' : e * tau ^ 2 ≤ 1 := by rw [le_div_iff₀ (by positivity)] at he1; exact he1
  have h := chkW2_ok
  simp only [chkW2, Bool.and_eq_true, List.all_eq_true, List.mem_finRange, true_implies] at h
  obtain ⟨hW, hY⟩ := h
  refine ⟨fun i => ?_, fun i => ?_, fun i => ?_, fun i => ?_⟩
  · have := C2_sound (hW i).1 he0 he1'
    rw [RE.eval_neg', eval_sideR, evalP_zYeR, evalP_WLR, eval_e2] at this; linarith
  · have := C2_sound (hW i).2 he0 he1'
    rw [RE.eval_neg', eval_sideR, evalP_zYeR, evalP_WRR, eval_e2] at this; linarith
  · have := C2_sound (hY i).1 he0 he1'
    rwa [eval_sideR, evalP_zYeR, evalP_YLR, eval_e2] at this
  · have := C2_sound (hY i).2 he0 he1'
    rwa [eval_sideR, evalP_zYeR, evalP_YRR, eval_e2] at this


/-! ## Left wall vs seam P and the wall step, cases 1 and 2 -/

def lwChecks (C : RE → Bool) (E : RE) : Bool :=
  (List.finRange 7).all (fun i => C (sideR (zPeR E) (LWLR E i)) && C (sideR (zPeR E) (LWRR E i))) &&
  (List.finRange 7).all (fun i => (List.finRange 7).all (fun j =>
    C (-(sideR (zPeR E) (PLR E i j))) && C (-(sideR (zPeR E) (PRR E i j))))) &&
  C ((SaR E).1 - (vvPR E 1 - vvPR E 2)) && C (wvPR E 1 - wvPR E 2)

theorem lw2_ok : lwChecks C2 e2 = true := by decide +kernel
theorem lw1_ok : lwChecks C1 e1 = true := by decide +kernel

/-- The left-wall statements at one parameter `e`. -/
def LeftWallSide (e : ℝ) : Prop :=
  (∀ i, 0 < side (zPe e) (LWL e i)) ∧ (∀ i, 0 < side (zPe e) (LWR e i)) ∧
  (∀ i j, side (zPe e) (PL e i j) < 0) ∧ (∀ i j, side (zPe e) (PR e i j) < 0) ∧
  vvP e 1 - vvP e 2 < (Sa e).1 ∧ 0 < wvP e 1 - wvP e 2

theorem lw_of {C : RE → Bool} {E : RE} {s w e : ℝ} (h : lwChecks C E = true)
    (hC : ∀ x, C x = true → 0 < RE.eval s w x) (hE : RE.eval s w E = e) : LeftWallSide e := by
  simp only [lwChecks, Bool.and_eq_true, List.all_eq_true, List.mem_finRange, true_implies] at h
  obtain ⟨⟨⟨hL, hP⟩, hS⟩, hD⟩ := h
  refine ⟨fun i => ?_, fun i => ?_, fun i j => ?_, fun i j => ?_, ?_, ?_⟩
  · have := hC _ (hL i).1; rwa [eval_sideR, evalP_zPeR, evalP_LWLR, hE] at this
  · have := hC _ (hL i).2; rwa [eval_sideR, evalP_zPeR, evalP_LWRR, hE] at this
  · have := hC _ (hP i j).1; rw [RE.eval_neg', eval_sideR, evalP_zPeR, evalP_PLR, hE] at this; linarith
  · have := hC _ (hP i j).2; rw [RE.eval_neg', eval_sideR, evalP_zPeR, evalP_PRR, hE] at this; linarith
  · have := hC _ hS
    have h1 := congrArg Prod.fst (evalP_SaR s w E)
    simp only [evalP] at h1
    rw [RE.eval_sub', RE.eval_sub', h1, eval_vvPR, eval_vvPR, hE] at this; linarith
  · have := hC _ hD; rwa [RE.eval_sub', eval_wvPR, eval_wvPR, hE] at this

theorem leftWall_side2 {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1 / tau ^ 2) : LeftWallSide e := by
  have ht := tau_pos'
  have he1' : e * tau ^ 2 ≤ 1 := by rw [le_div_iff₀ (by positivity)] at he1; exact he1
  exact lw_of lw2_ok (fun _ hx => C2_sound hx he0 he1') (eval_e2 0)

theorem leftWall_side1 : LeftWallSide 1 := lw_of lw1_ok (fun _ hx => C1_sound hx) (eval_e1 0 0)

/-- The wall step: child heights are `sW Dw = Dw/2 < Dw` and `(1 - sW) Dw = Dw/2 < Dw` (`Dw = Dw_(m-1) > 0`). -/
theorem sW_one : sW 1 = 1 / 2 := by norm_num [sW]

theorem wallStep {e : ℝ} (h : LeftWallSide e) :
    (wvP e 1 - wvP e 2) * sW 1 < wvP e 1 - wvP e 2 ∧ (wvP e 1 - wvP e 2) * (1 - sW 1) < wvP e 1 - wvP e 2 := by
  have := h.2.2.2.2.2; rw [sW_one]; constructor <;> linarith

/-! ## Top wall vs seam Y at `m = -1` (case 1): strict separating lines, L8's fans -/

/-- Vertex `n mod 8` of an octagon. -/
def cn {α : Type*} (C : Fin 8 → α) (n : ℕ) : α := C ⟨n % 8, Nat.mod_lt _ (by norm_num)⟩

/-- Separator for fan triangle `i`: line through `YP 1` vertices `a`, `b`, sign `sg`. -/
abbrev Sep := ℕ × ℕ × Int

def sepYL : List Sep := [(0, 3, -1), (1, 3, -1), (1, 3, -1), (2, 3, -1), (2, 3, -1), (2, 3, -1)]
def sepYR : List Sep := [(0, 3, -1), (0, 3, -1), (3, 5, -1), (3, 4, 1), (3, 4, 1), (0, 3, -1)]

/-- `sg · orient(a, b, ·)` as a reified expression. -/
def fR (sp : Sep) (p : RP) : RE := RE.int sp.2.2 * orientR (cn (YPR e1) sp.1) (cn (YPR e1) sp.2.1) p

/-- Fan of the octagon `C` from vertex `k`: triangle `i` is `(k, k+1+i, k+2+i) mod 8`. Weak side: all `W` vertices;
strict side: the triangle. -/
def chkFan (C : Fin 8 → RP) (k : ℕ) (W : Fin 7 → RP) (seps : List Sep) : Bool :=
  (List.range 6).all (fun i =>
    let sp := seps.getD i (0, 0, 0)
    (List.finRange 7).all (fun j => N1 (fR sp (W j))) &&
    [k, k + 1 + i, k + 2 + i].all (fun n => C1 (-(fR sp (cn C n)))))

/-- Root: all `YP 1` vertices weakly above the line `S(a) A`, the wall children strictly below. -/
def chkRoot : Bool :=
  (List.range 8).all (fun n => N1 (fR (0, 1, 1) (cn (YPR e1) n))) &&
  (List.finRange 7).all (fun j => C1 (-(fR (0, 1, 1) (WLR e1 j))) && C1 (-(fR (0, 1, 1) (WRR e1 j))))

theorem chkRoot_ok : chkRoot = true := by decide +kernel
theorem chkYL_ok : chkFan (YLR e1) 5 (WPR e1) sepYL = true := by decide +kernel
theorem chkYR_ok : chkFan (YRR e1) 1 (WPR e1) sepYR = true := by decide +kernel

/-! ### Semantics: affine sign along fan triangles and convex hulls -/

theorem orient_comb3 (a b v p q : Pt) (α β γ : ℝ) (h : α + β + γ = 1) :
    orient a b (α * v.1 + β * p.1 + γ * q.1, α * v.2 + β * p.2 + γ * q.2)
      = α * orient a b v + β * orient a b p + γ * orient a b q := by
  simp only [orient]
  linear_combination ((b.1 - a.1) * a.2 - (b.2 - a.2) * a.1) * h

theorem fanTri_nonneg {a b v p q x : Pt} {sg : ℝ} (hx : FanTri v p q x) (hv : 0 ≤ sg * orient a b v)
    (hp : 0 ≤ sg * orient a b p) (hq : 0 ≤ sg * orient a b q) : 0 ≤ sg * orient a b x := by
  obtain ⟨α, β, γ, ha, hb, hc, hs, rfl⟩ := hx
  rw [orient_comb3 a b v p q α β γ hs]
  nlinarith [mul_nonneg ha hv, mul_nonneg hb hp, mul_nonneg hc hq]

theorem fanTri_neg {a b v p q x : Pt} {sg : ℝ} (hx : FanTri v p q x) (hv : sg * orient a b v < 0)
    (hp : sg * orient a b p < 0) (hq : sg * orient a b q < 0) : sg * orient a b x < 0 := by
  obtain ⟨α, β, γ, ha, hb, hc, hs, rfl⟩ := hx
  rw [orient_comb3 a b v p q α β γ hs]
  have e : sg * (α * orient a b v + β * orient a b p + γ * orient a b q)
      = α * (sg * orient a b v) + β * (sg * orient a b p) + γ * (sg * orient a b q) := by ring
  rw [e]
  rcases ha.lt_or_eq with ha' | ha'
  · nlinarith [mul_neg_of_pos_of_neg ha' hv, mul_nonpos_iff.mpr (Or.inl ⟨hb, hp.le⟩),
      mul_nonpos_iff.mpr (Or.inl ⟨hc, hq.le⟩)]
  · subst ha'
    rcases hb.lt_or_eq with hb' | hb'
    · nlinarith [mul_neg_of_pos_of_neg hb' hp, mul_nonpos_iff.mpr (Or.inl ⟨hc, hq.le⟩)]
    · subst hb'
      have hc' : γ = 1 := by linarith
      subst hc'; linarith

theorem orient_comb2 (a b y z : Pt) (α β : ℝ) (h : α + β = 1) :
    orient a b (α • y + β • z) = α * orient a b y + β * orient a b z := by
  simp only [orient, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  linear_combination ((b.1 - a.1) * a.2 - (b.2 - a.2) * a.1) * h

theorem hull_nonneg {n : ℕ} {W : Fin n → Pt} {a b : Pt} {sg : ℝ} (hW : ∀ j, 0 ≤ sg * orient a b (W j)) :
    ∀ y ∈ convexHull ℝ (Set.range W), 0 ≤ sg * orient a b y := by
  have hc : Convex ℝ {y : Pt | 0 ≤ sg * orient a b y} := by
    intro y hy z hz α β hα hβ hab
    simp only [Set.mem_setOf_eq] at hy hz ⊢
    rw [orient_comb2 a b y z α β hab]
    nlinarith [mul_nonneg hα hy, mul_nonneg hβ hz]
  intro y hy
  exact convexHull_min (by rintro _ ⟨j, rfl⟩; exact hW j) hc hy

theorem hull_neg {n : ℕ} {W : Fin n → Pt} {a b : Pt} {sg : ℝ} (hW : ∀ j, sg * orient a b (W j) < 0) :
    ∀ y ∈ convexHull ℝ (Set.range W), sg * orient a b y < 0 := by
  have hc : Convex ℝ {y : Pt | sg * orient a b y < 0} := by
    intro y hy z hz α β hα hβ hab
    simp only [Set.mem_setOf_eq] at hy hz ⊢
    rw [orient_comb2 a b y z α β hab]
    rcases hα.lt_or_eq with hα' | hα'
    · nlinarith [mul_neg_of_pos_of_neg hα' hy, mul_nonpos_iff.mpr (Or.inl ⟨hβ, hz.le⟩)]
    · subst hα'; have : β = 1 := by linarith
      subst this; linarith
  intro y hy
  exact convexHull_min (by rintro _ ⟨j, rfl⟩; exact hW j) hc hy

/-! ## Mutants: each container check fails when one inequality is flipped or one object is perturbed

Every theorem below is a check of the same shape as one above, run on a mutated input, and the kernel computes `false`.
Flipped (`fl*`): the sign test of one vertex with the opposite inequality. Perturbed (`pt*`): the same inequality as the
real check, but at a moved point (contact shifted by `(1, 0)` or a vertex replaced), or with a wrong separating line. -/

def shiftR (p : RP) : RP := (p.1 + 1, p.2)

-- top wall vs Y, case 2
theorem flWL : C2 (sideR (zYeR e2) (WLR e2 0)) = false := by decide +kernel
theorem flWR : C2 (sideR (zYeR e2) (WRR e2 0)) = false := by decide +kernel
theorem flYL : C2 (-(sideR (zYeR e2) (YLR e2 0))) = false := by decide +kernel
theorem flYR : C2 (-(sideR (zYeR e2) (YRR e2 0))) = false := by decide +kernel
theorem ptWL : C2 (-(sideR (shiftR (zYeR e2)) (WLR e2 0))) = false := by decide +kernel
theorem ptYL : C2 (sideR (zYeR e2) (shiftR (YLR e2 0))) = false := by decide +kernel
-- left wall vs P, cases 1 and 2
theorem flLWL2 : C2 (-(sideR (zPeR e2) (LWLR e2 0))) = false := by decide +kernel
theorem flLWR2 : C2 (-(sideR (zPeR e2) (LWRR e2 0))) = false := by decide +kernel
theorem flPL2 : C2 (sideR (zPeR e2) (PLR e2 0 0)) = false := by decide +kernel
theorem flPR2 : C2 (sideR (zPeR e2) (PRR e2 0 0)) = false := by decide +kernel
theorem flSa2 : C2 (-((SaR e2).1 - (vvPR e2 1 - vvPR e2 2))) = false := by decide +kernel
theorem flDw2 : C2 (-(wvPR e2 1 - wvPR e2 2)) = false := by decide +kernel
theorem flLWL1 : C1 (-(sideR (zPeR e1) (LWLR e1 0))) = false := by decide +kernel
theorem flPL1 : C1 (sideR (zPeR e1) (PLR e1 0 0)) = false := by decide +kernel
theorem ptPL2 : C2 (-(sideR (shiftR (zPeR e2)) (PLR e2 0 0))) = false := by decide +kernel
theorem ptLWL2 : C2 (sideR (zPeR e2) (shiftR (shiftR (LWLR e2 0)))) = false := by decide +kernel
-- m = -1 separations: wrong lines
theorem flRoot : (List.finRange 7).all (fun j => C1 (-(fR (0, 1, -1) (WLR e1 j)))) = false := by decide +kernel
theorem ptYL1 : chkFan (YLR e1) 5 (WPR e1) [(0, 1, 1), (1, 3, -1), (1, 3, -1), (2, 3, -1), (2, 3, -1), (2, 3, -1)]
    = false := by decide +kernel
theorem ptYR1 : chkFan (YRR e1) 1 (WPR e1) [(0, 3, -1), (0, 3, -1), (3, 5, 1), (3, 4, 1), (3, 4, 1), (0, 3, -1)]
    = false := by decide +kernel

/-! ## The parameter of unit interval `n` and the bundled statement -/

/-- The parameter of the unit interval `I_n = [-n-1, -n]` (`m = -n-1`): `e_n = (mu/lam)^n = tau^(-2n)`. -/
noncomputable def eN (n : ℕ) : ℝ := (mu / lam) ^ n

theorem mu_div_lam : mu / lam = 1 / tau ^ 2 := by
  have ht := tau_pos'
  have hmu : 0 < mu := by rw [mu_eq_inv]; positivity
  have hlam : lam = tau ^ 2 * mu := by rw [lam_eq, mu_eq_inv]; ring
  rw [hlam]; field_simp; ring

theorem eN_range {n : ℕ} (hn : 1 ≤ n) : 0 < eN n ∧ eN n ≤ 1 / tau ^ 2 := by
  have ht := one_lt_tau
  have h1 : 1 / tau ^ 2 ≤ 1 := by rw [div_le_one (by positivity)]; nlinarith
  have h0 : 0 < 1 / tau ^ 2 := by positivity
  unfold eN; rw [mu_div_lam]
  refine ⟨by positivity, ?_⟩
  calc (1 / tau ^ 2) ^ n ≤ (1 / tau ^ 2) ^ 1 := pow_le_pow_of_le_one h0.le h1 hn
    _ = 1 / tau ^ 2 := pow_one _

theorem eN_zero : eN 0 = 1 := by simp [eN]


end SandpileL8.XFam
