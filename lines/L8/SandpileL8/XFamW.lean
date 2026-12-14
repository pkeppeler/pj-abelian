import SandpileL8.XFamY
import SandpileL8.CertPilot

/-!
# L8: the top-wall tree in Lean; `CrossHyp.wTree`, `wBelow`, `wRoot_h` and `CrossHyp0.wInRoot` discharged

* `in_tri`: a point on the inner side of the three edges of a positively oriented triangle is a convex combination of
  its vertices (barycentric coordinates are the three orientations over the area).
* `in_hept`: a point on the inner side of all seven edges of a heptagon whose fan triangles from vertex 0 have positive
  area lies in the convex hull of its vertices (the fan from vertex 0 covers the half-plane intersection).
* `contW_hull`: for L11's container `Pi_Z(s)` (`CertPilot.contW`), the fan areas are `s/3`, `2(s^2+3)/9`,
  `(s^2-s+1)/3`, `(s-1)^2/3`, `2(s-1)^2/9`, all `> 0` on `(0,1)`; so Lemma WZ (ii) (child vertices on the inner side
  of every parent edge, `lemma_WZ`) gives **hull nesting** `conv(child) ⊆ conv(parent)` (`childL_hull`, `childR_hull`).
* The wall tree: node `(s, w_a, Dw)`, children `(1/(2-s), w_a, Dw sW)` and `(s/(1+s), w_a + Dw sW, Dw (1-sW))`,
  `sW = (2-s)/3` (L11 NOTES 1.1-1.5 / `CertPilot`'s `AL`, `AR`); container `wK` = `Pi_Z(s)` placed by
  `(x, y) ↦ (w_a + Dw x, Dw y)`; contact `wC = (w_a + Dw (1-s), Dw)` (vertex 4).
* `wc_desc`: every contact of the subtree of a node lies in that node's container hull.
* Link to `XFam`: `wNorm r = contW (r/(1+r))` (`wNorm_eq`), so `WP e`, `WL e`, `WR e` are the root `(1/2, wvP e 1, Dw)`
  container and its two children; and the wall root contact equals the seam-Y root contact, `zYe e` (`wroot_eq_zY`,
  kernel-checked polynomial identity in `e`, L11 `alpha_proof.py`'s "z_wall = z^Y identically in eps").
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.CertPilot (orient contW hexW AL AR childL childR lemma_WZ)
open SandpileL8.YT

/-! ## Triangles and the heptagon -/

theorem in_tri {P Q R x : Pt} (hA : 0 < orient P Q R) (ha : 0 ≤ orient Q R x) (hb : 0 ≤ orient R P x)
    (hc : 0 ≤ orient P Q x) : FanTri P Q R x := by
  set A := orient P Q R
  refine ⟨orient Q R x / A, orient R P x / A, orient P Q x / A, div_nonneg ha hA.le, div_nonneg hb hA.le,
    div_nonneg hc hA.le, ?_, ?_⟩
  · rw [div_add_div_same, div_add_div_same, div_eq_one_iff_eq hA.ne']
    simp only [A, orient]; ring
  · have hA' := hA.ne'
    ext <;> simp only <;> field_simp <;> simp only [A, orient] <;> ring

theorem orient_swap (p q x : Pt) : orient q p x = -orient p q x := by simp only [orient]; ring
theorem orient_cyc (p q x : Pt) : orient q x p = orient p q x := by simp only [orient]; ring

theorem in_hept {V : Fin 7 → Pt} {x : Pt}
    (a1 : 0 < orient (V 0) (V 1) (V 2)) (a2 : 0 < orient (V 0) (V 2) (V 3)) (a3 : 0 < orient (V 0) (V 3) (V 4))
    (a4 : 0 < orient (V 0) (V 4) (V 5)) (a5 : 0 < orient (V 0) (V 5) (V 6))
    (e0 : 0 ≤ orient (V 0) (V 1) x) (e1 : 0 ≤ orient (V 1) (V 2) x) (e2 : 0 ≤ orient (V 2) (V 3) x)
    (e3 : 0 ≤ orient (V 3) (V 4) x) (e4 : 0 ≤ orient (V 4) (V 5) x) (e5 : 0 ≤ orient (V 5) (V 6) x)
    (e6 : 0 ≤ orient (V 6) (V 0) x) : x ∈ convexHull ℝ (Set.range V) := by
  have mem : ∀ i, V i ∈ Set.range V := fun i => ⟨i, rfl⟩
  have tri : ∀ i j : Fin 7, 0 < orient (V 0) (V i) (V j) → 0 ≤ orient (V i) (V j) x →
      orient (V 0) (V j) x ≤ 0 → 0 ≤ orient (V 0) (V i) x → x ∈ convexHull ℝ (Set.range V) := by
    intro i j hA h1 h2 h3
    exact fanTri_hull (mem 0) (mem i) (mem j) (in_tri hA h1 (by rw [orient_swap]; linarith) h3)
  have g6 : orient (V 0) (V 6) x ≤ 0 := by rw [← neg_nonneg, ← orient_swap]; exact e6
  by_cases h2 : orient (V 0) (V 2) x ≤ 0
  · exact tri 1 2 a1 e1 h2 e0
  by_cases h3 : orient (V 0) (V 3) x ≤ 0
  · exact tri 2 3 a2 e2 h3 (by linarith)
  by_cases h4 : orient (V 0) (V 4) x ≤ 0
  · exact tri 3 4 a3 e3 h4 (by linarith)
  by_cases h5 : orient (V 0) (V 5) x ≤ 0
  · exact tri 4 5 a4 e4 h5 (by linarith)
  · exact tri 5 6 a5 e5 g6 (by linarith)

theorem contW_areas {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < orient (contW s 0) (contW s 1) (contW s 2) ∧ 0 < orient (contW s 0) (contW s 2) (contW s 3) ∧
    0 < orient (contW s 0) (contW s 3) (contW s 4) ∧ 0 < orient (contW s 0) (contW s 4) (contW s 5) ∧
    0 < orient (contW s 0) (contW s 5) (contW s 6) := by
  simp only [contW, orient, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
    Fin.isValue]
  have h1 : 0 < 1 - s := by linarith
  refine ⟨by nlinarith, by nlinarith, by nlinarith [sq_nonneg (s - 1/2)], by nlinarith [mul_pos h1 h1],
    by nlinarith [mul_pos h1 h1]⟩

/-- A point on the inner side of every edge of `Pi_Z(s)` lies in its convex hull. -/
theorem contW_hull {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) {x : Pt}
    (h : ∀ i : Fin 7, 0 ≤ orient (contW s i) (contW s (i + 1)) x) : x ∈ convexHull ℝ (Set.range (contW s)) := by
  obtain ⟨a1, a2, a3, a4, a5⟩ := contW_areas hs0 hs1
  exact in_hept a1 a2 a3 a4 a5 (h 0) (h 1) (h 2) (h 3) (h 4) (h 5) (h 6)

theorem childL_hull {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    convexHull ℝ (Set.range (childL s)) ⊆ convexHull ℝ (Set.range (contW s)) :=
  convexHull_min (by rintro _ ⟨j, rfl⟩; exact contW_hull hs0 hs1 (fun i => (lemma_WZ hs0 hs1).2.2.1 j i))
    (convex_convexHull ℝ _)

theorem childR_hull {s : ℝ} (hs0 : 0 < s) (hs1 : s < 1) :
    convexHull ℝ (Set.range (childR s)) ⊆ convexHull ℝ (Set.range (contW s)) :=
  convexHull_min (by rintro _ ⟨j, rfl⟩; exact contW_hull hs0 hs1 (fun i => (lemma_WZ hs0 hs1).2.2.2.1 j i))
    (convex_convexHull ℝ _)

/-! ## The wall tree -/

/-- Placement `(x, y) ↦ (w_a + Dw x, Dw y)`. -/
def place (wa Dw : ℝ) (p : Pt) : Pt := (wa + Dw * p.1, Dw * p.2)

theorem place_eq_aff (wa Dw : ℝ) (p : Pt) : place wa Dw p = aff (wa, 0) Dw p := by simp [place, aff]

theorem place_hull (wa Dw : ℝ) {n : ℕ} (V : Fin n → Pt) :
    convexHull ℝ (Set.range (fun i => place wa Dw (V i))) = place wa Dw '' convexHull ℝ (Set.range V) := by
  have : (fun i => place wa Dw (V i)) = fun i => aff (wa, 0) Dw (V i) := by funext i; exact place_eq_aff _ _ _
  rw [this, convexHull_range_aff]
  ext y; simp only [Set.mem_image]
  constructor <;> rintro ⟨p, hp, rfl⟩ <;> exact ⟨p, hp, by simp [place, aff]⟩

/-- A wall node: `(s, w_a, Dw)`. -/
abbrev WNode := ℝ × ℝ × ℝ

noncomputable def sWs (s : ℝ) : ℝ := (2 - s) / 3

noncomputable def wStep (nd : WNode) (b : Bool) : WNode :=
  if b then (nd.1 / (1 + nd.1), nd.2.1 + nd.2.2 * sWs nd.1, nd.2.2 * (1 - sWs nd.1))
  else (1 / (2 - nd.1), nd.2.1, nd.2.2 * sWs nd.1)

noncomputable def wNode (rt : WNode) (p : List Bool) : WNode := p.foldl wStep rt

noncomputable def wK (nd : WNode) (i : Fin 7) : Pt := place nd.2.1 nd.2.2 (contW nd.1 i)
noncomputable def wC (nd : WNode) : Pt := place nd.2.1 nd.2.2 (hexW nd.1 0)

def WOK (nd : WNode) : Prop := 0 < nd.1 ∧ nd.1 < 1

theorem wStep_ok {nd : WNode} (h : WOK nd) (b : Bool) : WOK (wStep nd b) := by
  obtain ⟨h0, h1⟩ := h
  cases b <;> simp only [wStep, WOK, Bool.false_eq_true, if_false, if_true]
  · have : 0 < 2 - nd.1 := by linarith
    exact ⟨by positivity, by rw [div_lt_one this]; linarith⟩
  · exact ⟨by positivity, by rw [div_lt_one (by linarith)]; linarith⟩

theorem wNode_ok {rt : WNode} (h : WOK rt) : ∀ p, WOK (wNode rt p) := by
  intro p
  induction p using List.reverseRecOn with
  | nil => exact h
  | append_singleton p b ih => simp only [wNode, List.foldl_append, List.foldl_cons, List.foldl_nil]; exact wStep_ok ih b

theorem wK_child (nd : WNode) (h : WOK nd) (b : Bool) :
    convexHull ℝ (Set.range (wK (wStep nd b))) ⊆ convexHull ℝ (Set.range (wK nd)) := by
  obtain ⟨h0, h1⟩ := h
  have hp : ∀ (V : Fin 7 → Pt), convexHull ℝ (Set.range (fun i => place nd.2.1 nd.2.2 (V i))) =
      place nd.2.1 nd.2.2 '' convexHull ℝ (Set.range V) := fun V => place_hull _ _ V
  cases b
  · have e : wK (wStep nd false) = fun i => place nd.2.1 nd.2.2 (childL nd.1 i) := by
      funext i; simp only [wK, wStep, Bool.false_eq_true, if_false, place, childL, AL, sWs]; ext <;> simp <;> ring
    rw [e, hp, show wK nd = fun i => place nd.2.1 nd.2.2 (contW nd.1 i) from rfl, hp]
    exact Set.image_mono (childL_hull h0 h1)
  · have e : wK (wStep nd true) = fun i => place nd.2.1 nd.2.2 (childR nd.1 i) := by
      funext i; simp only [wK, wStep, if_true, place, childR, AR, sWs]; ext <;> simp <;> ring
    rw [e, hp, show wK nd = fun i => place nd.2.1 nd.2.2 (contW nd.1 i) from rfl, hp]
    exact Set.image_mono (childR_hull h0 h1)

theorem wC_mem (nd : WNode) : wC nd ∈ convexHull ℝ (Set.range (wK nd)) := by
  apply subset_convexHull
  refine ⟨4, ?_⟩
  simp [wK, wC, (CertPilot.contW_vertices nd.1).2.1]

theorem wK_desc {rt : WNode} (h : WOK rt) (p s : List Bool) :
    convexHull ℝ (Set.range (wK (wNode rt (p ++ s)))) ⊆ convexHull ℝ (Set.range (wK (wNode rt p))) := by
  induction s using List.reverseRecOn with
  | nil => simp
  | append_singleton s b ih =>
    have e : wNode rt (p ++ (s ++ [b])) = wStep (wNode rt (p ++ s)) b := by
      simp [wNode, List.foldl_append]
    rw [e]; exact (wK_child _ (wNode_ok h (p ++ s)) b).trans ih

/-- **Wall nesting**: every contact of the subtree of `p` lies in `p`'s container hull. -/
theorem wc_desc {rt : WNode} (h : WOK rt) (p s : List Bool) :
    wC (wNode rt (p ++ s)) ∈ convexHull ℝ (Set.range (wK (wNode rt p))) :=
  wK_desc h p s (wC_mem _)

/-- Container heights: every point of a node's container hull has `y ≤ Dw` (for `Dw ≥ 0`). -/
theorem wK_height {nd : WNode} (h : WOK nd) (hD : 0 ≤ nd.2.2) :
    ∀ x ∈ convexHull ℝ (Set.range (wK nd)), x.2 ≤ nd.2.2 := by
  obtain ⟨h0, h1⟩ := h
  have hc : Convex ℝ {y : Pt | y.2 ≤ nd.2.2} := by
    intro y hy z hz α β hα hβ hab
    simp only [Set.mem_setOf_eq, Prod.snd_add, Prod.smul_snd, smul_eq_mul] at hy hz ⊢
    nlinarith
  refine fun x hx => convexHull_min ?_ hc hx
  rintro _ ⟨i, rfl⟩
  simp only [Set.mem_setOf_eq, wK, place]
  have : (contW nd.1 i).2 ≤ 1 := by
    fin_cases i <;> simp [contW] <;> linarith
  nlinarith

/-! ## Link to the 4.5 objects -/

theorem wNorm_eq {r : ℝ} (hr : 0 < r) (i : Fin 7) : wNorm r i = contW (r / (1 + r)) i := by
  have h1 : (1:ℝ) + r ≠ 0 := by linarith
  have h2 : r ≠ 0 := hr.ne'
  have h3 : r * 3 + r ^ 2 * 3 ≠ 0 := by positivity
  have h4 : (3:ℝ) + r * 3 ≠ 0 := by positivity
  fin_cases i <;> simp [wNorm, contW, whp, wzab, Hf, lx] <;> (try constructor) <;> field_simp <;> ring_nf <;>
    (try field_simp) <;> ring

theorem wCont_eq {r : ℝ} (hr : 0 < r) (wa Dw : ℝ) (i : Fin 7) :
    wCont r wa Dw i = wK (r / (1 + r), wa, Dw) i := by
  simp only [wCont, wK, place, wNorm_eq hr]

/-- The top-wall root of `[m, m+1]` and of `[m-1, m]` in the normalisation of `I_n`. -/
noncomputable def rtW (e : ℝ) : WNode := (1 / 2, wvP e 1, wvP e 0 - wvP e 1)
noncomputable def rtW' (e : ℝ) : WNode := (1 / 2, wvP e 2, wvP e 1 - wvP e 2)

theorem rtW_ok (e : ℝ) : WOK (rtW e) := ⟨by norm_num [rtW], by norm_num [rtW]⟩
theorem rtW'_ok (e : ℝ) : WOK (rtW' e) := ⟨by norm_num [rtW'], by norm_num [rtW']⟩

theorem WP_eq (e : ℝ) : WP e = wK (rtW e) := by
  funext i; rw [WP, wCont_eq one_pos]; norm_num [rtW]

theorem WL_eq (e : ℝ) : WL e = wK (wStep (rtW e) false) := by
  funext i; rw [WL, wCont_eq two_pos]; simp only [wStep, rtW, Bool.false_eq_true, if_false, sWs, sW]; norm_num

theorem WR_eq (e : ℝ) : WR e = wK (wStep (rtW e) true) := by
  funext i; rw [WR, wCont_eq (by norm_num)]; simp only [wStep, rtW, if_true, sWs, sW]; norm_num

/-! ### The wall root contact is the seam-Y root contact (kernel-checked identity in `e`) -/

def zeroRE (fuel : Nat) (os0 os1 ow0 ow1 : Bool) (e : RE) : Bool :=
  (RE.divs e).all (dsgn fuel os0 os1 ow0 ow1) && P2.isZeroP (RE.norm e).1

theorem zeroRE_sound {fuel : Nat} {os0 os1 ow0 ow1 : Bool} {e : RE} (h : zeroRE fuel os0 os1 ow0 ow1 e = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0)
    (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : RE.eval s w e = 0 := by
  unfold zeroRE at h
  rw [Bool.and_eq_true, List.all_eq_true] at h
  obtain ⟨hd, hz⟩ := h
  obtain ⟨-, he⟩ := RE.norm_sound s w e (fun d hd' => dsgn_sound (hd d hd') hs0 hs1 hw0 hw1 e0 e1 f0 f1)
  rw [he, P2.isZeroP_sound _ hz s w, zero_div]

def wCR : RP := ((wvPR RE.w 1 + (wvPR RE.w 0 - wvPR RE.w 1) * (1 - 1 / 2)), wvPR RE.w 0 - wvPR RE.w 1)

theorem wroot_chk : zeroRE F false false true false ((zYeR RE.w).1 - wCR.1) = true ∧
    zeroRE F false false true false ((zYeR RE.w).2 - wCR.2) = true := by
  constructor <;> decide +kernel

/-- Mutant: with the wall root moved to the left end `w_a`, the identity check computes `false`. -/
theorem wroot_mut : zeroRE F false false true false ((zYeR RE.w).1 - wvPR RE.w 1) = false := by decide +kernel

theorem wC_rtW (e : ℝ) : wC (rtW e) = (wvP e 1 + (wvP e 0 - wvP e 1) * (1 - 1 / 2), wvP e 0 - wvP e 1) := by
  simp [wC, rtW, place, hexW]

/-- `z_wall = z^Y`: the top-wall root contact of `[m, m+1]` is the seam-Y root contact of `I_n` (`0 < e ≤ 1`). -/
theorem wroot_eq_zY {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1) : wC (rtW e) = zYe e := by
  obtain ⟨h1, h2⟩ := wroot_chk
  have z1 := zeroRE_sound h1 (s := 0) (w := e) le_rfl zero_le_one he0.le he1 (by simp) (by simp)
    (fun _ => he0.ne') (by simp)
  have z2 := zeroRE_sound h2 (s := 0) (w := e) le_rfl zero_le_one he0.le he1 (by simp) (by simp)
    (fun _ => he0.ne') (by simp)
  have hz := evalP_zYeR 0 e RE.w
  simp only [evalP, Prod.ext_iff, RE.eval_w] at hz
  simp only [RE.eval_sub', hz.1, hz.2, wCR, RE.eval_add', RE.eval_mul', eval_wvPR, RE.eval_w] at z1 z2
  rw [wC_rtW]; ext
  · simp only; norm_num at z1 ⊢; linarith
  · simp only; linarith

/-! ### The hypotheses, proved -/

/-- The top-wall contacts of `[m, m+1]` and `[m-1, m]` (all nodes of the wall trees). -/
noncomputable def CWe (e : ℝ) : Set Pt := Set.range (fun p => wC (wNode (rtW e) p))
noncomputable def CWe' (e : ℝ) : Set Pt := Set.range (fun p => wC (wNode (rtW' e) p))

theorem wNode_cons (rt : WNode) (b : Bool) (t : List Bool) : wNode rt (b :: t) = wNode (wStep rt b) t := rfl

/-- **`CrossHyp.wTree`, proved.** -/
theorem wTree_holds {e : ℝ} (he0 : 0 < e) (he1 : e ≤ 1) : ∀ x ∈ CWe e,
    x = zYe e ∨ x ∈ convexHull ℝ (Set.range (WL e)) ∪ convexHull ℝ (Set.range (WR e)) := by
  rintro _ ⟨p, rfl⟩
  rcases p with _ | ⟨b, t⟩
  · left; exact wroot_eq_zY he0 he1
  · right
    have hm := wc_desc (rtW_ok e) [b] t
    simp only [List.singleton_append] at hm
    have e1 : wNode (rtW e) [b] = wStep (rtW e) b := rfl
    rw [e1] at hm
    cases b
    · left; rw [WL_eq]; exact hm
    · right; rw [WR_eq]; exact hm

/-- **`CrossHyp.wRoot_h` and `wBelow`, proved** (given `Dw_(m-1) ≥ 0`). -/
theorem wBelow_holds {e : ℝ} (hD : 0 ≤ wvP e 1 - wvP e 2) :
    (wC (rtW' e)).2 = wvP e 1 - wvP e 2 ∧
    ∀ x ∈ CWe' e, x = wC (rtW' e) ∨ x.2 ≤ (wvP e 1 - wvP e 2) * sW 1 ∨
      x.2 ≤ (wvP e 1 - wvP e 2) * (1 - sW 1) := by
  refine ⟨by simp [wC, rtW', place, hexW], ?_⟩
  rintro _ ⟨p, rfl⟩
  rcases p with _ | ⟨b, t⟩
  · left; rfl
  · right
    have hm := wc_desc (rtW'_ok e) [b] t
    simp only [List.singleton_append] at hm
    have e1 : wNode (rtW' e) [b] = wStep (rtW' e) b := rfl
    rw [e1] at hm
    have hok := wStep_ok (rtW'_ok e) b
    rw [sW_one]
    cases b
    · left
      have := wK_height hok (by simp only [wStep, rtW', Bool.false_eq_true, if_false, sWs]; nlinarith) _ hm
      show (wC (wNode (rtW' e) (false :: t))).2 ≤ _
      simp only [rtW', wStep, sWs, Bool.false_eq_true, if_false, if_true] at this ⊢; norm_num at this ⊢; linarith
    · right
      have := wK_height hok (by simp only [wStep, rtW', if_true, sWs]; nlinarith) _ hm
      show (wC (wNode (rtW' e) (true :: t))).2 ≤ _
      simp only [rtW', wStep, sWs, Bool.false_eq_true, if_false, if_true] at this ⊢; norm_num at this ⊢; linarith

/-- **`CrossHyp0.wInRoot`, proved**: all top-wall contacts of `[-1, 0]` are in the root wall hull. -/
theorem wInRoot_holds : ∀ x ∈ CWe 1, x ∈ convexHull ℝ (Set.range (WP 1)) := by
  rintro _ ⟨p, rfl⟩
  rw [WP_eq]
  have := wc_desc (rtW_ok 1) [] p
  simpa using this

/-! ## 4.5 with the Y and top-wall hypotheses discharged -/

/-- `CrossHyp` without `yTree`, `wTree`, `wRoot_h`, `wBelow`: what is left (P side, left wall, and the cross
facts `yAbove`, `wRootOff`). -/
structure CrossHypPL (e : ℝ) (CP CL CL' : Set Pt) : Prop where
  pTree : ∀ x ∈ CP, x = zPe e ∨ x ∈ convexHull ℝ (range2 (PL e)) ∪ convexHull ℝ (range2 (PR e))
  lTree : ∀ x ∈ CL, x = zPe e ∨ x ∈ convexHull ℝ (Set.range (LWL e)) ∪ convexHull ℝ (Set.range (LWR e))
  pRight : ∀ x ∈ CP, (Sa e).1 ≤ x.1
  lLeft : ∀ x ∈ CL', x.1 ≤ vvP e 1 - vvP e 2

/-- **L11 4.5, `n ≥ 1`**, for L8's seam-Y tree and the Lean top-wall trees. Remaining hypotheses: `CrossHypPL`
(P side, left wall), `yAbove` and `wRootOff`. -/
theorem crossFamily_contacts_YW {n : ℕ} (hn : 1 ≤ n) {CP CL CL' : Set Pt} (H : CrossHypPL (eN n) CP CL CL')
    (yAbove : ∀ x ∈ Set.range (zcY (rtN n)), wvP (eN n) 1 - wvP (eN n) 2 ≤ x.2)
    (wRootOff : wC (rtW' (eN n)) ∉ Set.range (zcY (rtN n))) :
    Set.range (zcY (rtN n)) ∩ CWe (eN n) ⊆ {zYe (eN n)} ∧ Set.range (zcY (rtN n)) ∩ CWe' (eN n) = ∅ ∧
      CL ∩ CP ⊆ {zPe (eN n)} ∧ CP ∩ CL' = ∅ := by
  obtain ⟨e0, e1⟩ := eN_range hn
  have he1 : eN n ≤ 1 := by
    have := one_lt_tau
    have : 1 / tau ^ 2 ≤ 1 := by rw [div_le_one (by positivity)]; nlinarith
    linarith
  have hD := (leftWall_side2 e0 e1).2.2.2.2.2
  obtain ⟨hr, hb⟩ := wBelow_holds hD.le
  exact crossFamily_contacts_Y hn ⟨wTree_holds e0 he1, H.pTree, H.lTree, yAbove, hr, hb, wRootOff, H.pRight,
    H.lLeft⟩

/-- **L11 4.5, `n = 0`**, same remaining hypotheses (no `n = 0` extra one left). -/
theorem crossFamily_contacts0_YW {CP CL CL' : Set Pt} (H : CrossHypPL (eN 0) CP CL CL')
    (yAbove : ∀ x ∈ Set.range (zcY (rtN 0)), wvP (eN 0) 1 - wvP (eN 0) 2 ≤ x.2)
    (wRootOff : wC (rtW' (eN 0)) ∉ Set.range (zcY (rtN 0))) :
    Set.range (zcY (rtN 0)) ∩ CWe (eN 0) ⊆ {zYe 1} ∧ Set.range (zcY (rtN 0)) ∩ CWe' (eN 0) = ∅ ∧
      CL ∩ CP ⊆ {zPe 1} ∧ CP ∩ CL' = ∅ := by
  have hD := leftWall_side1.2.2.2.2.2
  rw [eN_zero] at *
  obtain ⟨hr, hb⟩ := wBelow_holds hD.le
  have := crossFamily_contacts0_Y (CW := CWe 1) (CW' := CWe' 1)
    (by rw [eN_zero]; exact ⟨wTree_holds one_pos le_rfl, H.pTree, H.lTree, yAbove, hr, hb, wRootOff, H.pRight,
      H.lLeft⟩) wInRoot_holds
  simpa [eN_zero] using this

end SandpileL8.XFam
