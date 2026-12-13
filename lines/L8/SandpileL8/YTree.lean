import SandpileL8.YLAssemble
import SandpileL8.YAffine

/-!
# The Y-side tree: contact injectivity (II) and interior-disjoint fill hexagons

`fanP j`: the script's fan choice for a node whose invariant is `Q = rho0 tau^(2j)`; the left/right child containers of
such a node use `fanP (j - 1)` / `fanP (j + 1)` (the script's choices are consistent along the tree, checked in
`nodeFactsJ`). `nodeFactsJ`: `YStrict` and `LemmaY` for the normalised node with these fans.
-/

namespace SandpileL8.YT

open SandpileL8.Checker SandpileL8.YTest SandpileL8.YPoints SandpileL8.YSide

/-- Fan choice of the parent container of a node with `Q = rho0 tau^(2j)`. -/
def fanP (j : ℤ) : FanSpec :=
  if j ≤ -4 then fP0 else if 4 ≤ j then fP21 else if j = -3 then fP23 else if j = -2 then fP25 else
  if j = -1 then fP27 else if j = 0 then fP29 else if j = 1 then fP31 else if j = 2 then fP33 else fP35

theorem fans0 (j : ℤ) (h : j ≤ -4) : fanP j = fP0 ∧ fanP (j - 1) = fL0 ∧ fanP (j + 1) = fR0 := by
  refine ⟨?_, ?_, ?_⟩ <;> unfold fanP <;> split_ifs <;> first | rfl | omega

theorem fans21 (j : ℤ) (h : 4 ≤ j) : fanP j = fP21 ∧ fanP (j - 1) = fL21 ∧ fanP (j + 1) = fR21 := by
  refine ⟨?_, ?_, ?_⟩ <;> unfold fanP <;> split_ifs <;> first | rfl | omega

theorem nodeFactsJ {r q : ℝ} (j : ℤ) (hr : 0 < r) (hq0 : 0 < q) (hq1 : q < 1)
    (hj : Qf tau r (q / (1 - q)) = rho0 * tau ^ (2 * j)) :
    YStrict tau r q (fanP j) (fanP (j - 1)) (fanP (j + 1)) ∧ LemmaY tau r q (fanP j) (fanP (j - 1)) (fanP (j + 1)) := by
  have hs0 : 0 < r / (1 + r) := by positivity
  have hs1 : r / (1 + r) < 1 := by rw [div_lt_one (by linarith)]; linarith
  have hrs : r / (1 + r) / (1 - r / (1 + r)) = r := by field_simp
  have hr' : 0 < r / (1 + r) / (1 - r / (1 + r)) := by rw [hrs]; exact hr
  rw [← hrs] at hj
  have ht : 1 < tau := one_lt_tau
  have hrho : 0 < rho0 := rho0_mem.2.2
  rcases le_or_gt j (-4) with hj4 | hj4
  · obtain ⟨g0, g1, gQ⟩ := piece0_curve hs0 hs1
    have hlt : q < G0 (r / (1 + r)) := by
      by_contra hc; push_neg at hc
      rcases eq_or_lt_of_le hc with e | e
      · rw [e] at gQ
        have := hj.symm.trans gQ
        have := mul_left_cancel₀ hrho.ne' this
        have := zpow_right_injective₀ (by linarith : (0:ℝ) < tau) (by linarith : tau ≠ 1) this
        omega
      · have := Qf_lt hr' g0 hq1 e
        rw [hj, gQ] at this
        have := lt_of_mul_lt_mul_left this hrho.le
        have := (zpow_lt_zpow_iff_right₀ ht).1 this
        omega
    have hw0 : 0 < q / G0 (r / (1 + r)) := div_pos hq0 g0
    have hw1 : q / G0 (r / (1 + r)) < 1 := (div_lt_one g0).2 hlt
    have hw : P2.ev Qn0 (r / (1 + r)) (q / G0 (r / (1 + r))) / P2.ev Qd0 (r / (1 + r)) (q / G0 (r / (1 + r))) = q := by
      rw [piece0_param hs0 hs1 hw0.le hw1.le (fun _ => hw0.ne') (fun _ => hw1.ne)]; field_simp
    obtain ⟨e1, e2, e3⟩ := fans0 j hj4
    have h1 := ys0 _ _ hs0 hs1 hw0.le hw1.le (fun _ => hw0.ne') (fun _ => hw1.ne)
    have h2 := lyA0 _ _ hs0 hs1 hw0.le hw1.le (fun _ => hw0.ne') (fun _ => hw1.ne)
    rw [hrs, hw] at h1 h2
    rw [e1, e2, e3]; exact ⟨h1, h2⟩
  rcases le_or_gt 4 j with hj4' | hj4'
  · obtain ⟨g0, g1, gQ⟩ := piece21_curve hs0 hs1
    have hle : G21 (r / (1 + r)) ≤ q := by
      by_contra hc; push_neg at hc
      have := Qf_lt hr' hq0 g1 hc
      rw [hj, gQ] at this
      have := lt_of_mul_lt_mul_left this hrho.le
      have := (zpow_lt_zpow_iff_right₀ ht).1 this
      omega
    have hg1 : 0 < 1 - G21 (r / (1 + r)) := by linarith
    set w := (q - G21 (r / (1 + r))) / (1 - G21 (r / (1 + r))) with hwdef
    have hw0 : 0 ≤ w := div_nonneg (by linarith) hg1.le
    have hw1 : w < 1 := (div_lt_one hg1).2 (by linarith)
    have hw : P2.ev Qn21 (r / (1 + r)) w / P2.ev Qd21 (r / (1 + r)) w = q := by
      rw [piece21_param hs0 hs1 hw0 hw1.le (by simp) (fun _ => hw1.ne), hwdef]; field_simp; ring
    obtain ⟨e1, e2, e3⟩ := fans21 j hj4'
    have h1 := ys21 _ _ hs0 hs1 hw0 hw1.le (by simp) (fun _ => hw1.ne)
    have h2 := lyA21 _ _ hs0 hs1 hw0 hw1.le (by simp) (fun _ => hw1.ne)
    rw [hrs, hw] at h1 h2
    rw [e1, e2, e3]; exact ⟨h1, h2⟩
  obtain ⟨a, b⟩ : -3 ≤ j ∧ j ≤ 3 := ⟨by omega, by omega⟩
  interval_cases j
  · obtain ⟨g0, g1, gQ⟩ := piece23_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn23 (r / (1 + r)) 0 / P2.ev Qd23 (r / (1 + r)) 0 = q := by
      rw [piece23_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys23 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA23 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩
  · obtain ⟨g0, g1, gQ⟩ := piece25_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn25 (r / (1 + r)) 0 / P2.ev Qd25 (r / (1 + r)) 0 = q := by
      rw [piece25_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys25 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA25 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩
  · obtain ⟨g0, g1, gQ⟩ := piece27_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn27 (r / (1 + r)) 0 / P2.ev Qd27 (r / (1 + r)) 0 = q := by
      rw [piece27_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys27 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA27 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩
  · obtain ⟨g0, g1, gQ⟩ := piece29_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn29 (r / (1 + r)) 0 / P2.ev Qd29 (r / (1 + r)) 0 = q := by
      rw [piece29_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys29 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA29 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩
  · obtain ⟨g0, g1, gQ⟩ := piece31_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn31 (r / (1 + r)) 0 / P2.ev Qd31 (r / (1 + r)) 0 = q := by
      rw [piece31_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys31 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA31 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩
  · obtain ⟨g0, g1, gQ⟩ := piece33_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn33 (r / (1 + r)) 0 / P2.ev Qd33 (r / (1 + r)) 0 = q := by
      rw [piece33_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys33 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA33 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩
  · obtain ⟨g0, g1, gQ⟩ := piece35_curve hs0 hs1
    have hq := Qf_inj hr' hq0 hq1 g0 g1 (hj.trans gQ.symm)
    have hw : P2.ev Qn35 (r / (1 + r)) 0 / P2.ev Qd35 (r / (1 + r)) 0 = q := by
      rw [piece35_param hs0 hs1 le_rfl (by norm_num) (by simp) (by simp), hq]
    have h1 := ys35 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    have h2 := lyA35 _ 0 hs0 hs1 le_rfl zero_le_one (by simp) (by simp)
    rw [hrs, hw] at h1 h2
    exact ⟨h1, h2⟩

/-! ## Node facts in general position -/

/-- The fan union of a container `C` with fan choice `f`, as a set. -/
def Uset (C : Fin 8 → Pt) (f : FanSpec) : Set Pt :=
  {z | InU (fanOf (polyOf C f.1) f.2).1 (fanOf (polyOf C f.1) f.2).2 z}

def fanOK (f : FanSpec) : Prop := f.2 < 7 ∧ ∀ d, f.1 = some d → d < 8

theorem fanP_ok (j : ℤ) : fanOK (fanP j) := by
  unfold fanP fanOK; split_ifs <;> simp [fP0, fP21, fP23, fP25, fP27, fP29, fP31, fP33, fP35]

theorem polyOf_length_ge (C : Fin 8 → Pt) (f : FanSpec) (hf : fanOK f) : 7 ≤ (polyOf C f.1).length := by
  rcases h : f.1 with _ | d
  · simp [polyOf]
  · have := hf.2 d h
    simp only [polyOf, List.length_eraseIdx, List.length_ofFn]; split_ifs <;> omega

theorem Uset_aff (C : Fin 8 → Pt) (f : FanSpec) (hf : fanOK f) {o : Pt} {c : ℝ} (hc : c ≠ 0) :
    Uset (fun i => aff o c (C i)) f = aff o c '' Uset C f := by
  unfold Uset
  rw [polyOf_map, fanOf_map _ _ _ (by have := polyOf_length_ge C f hf; have := hf.1; omega)]
  exact InU_set_aff hc _ _

/-- The facts used by the tree argument at one node `(r, x, y, o)` with invariant exponent `j`. -/
def NF (r x y : ℝ) (o : Pt) (j : ℤ) : Prop :=
  let P := Uset (contY tau r x y o) (fanP j)
  let L := Uset (contL tau r x y o) (fanP (j - 1))
  let R := Uset (contR tau r x y o) (fanP (j + 1))
  let Z := convexHull ℝ (Set.range (hexY tau r x y o))
  (L ⊆ P ∧ R ⊆ P ∧ Z ⊆ P) ∧
  (interior L ∩ interior R = ∅ ∧ interior Z ∩ interior L = ∅ ∧ interior Z ∩ interior R = ∅) ∧
  (hexY tau r x y o 0 ∉ L ∧ hexY tau r x y o 0 ∉ R ∧ hexY tau r x y o 2 ∉ R ∧ hexY tau r x y o 4 ∉ L) ∧
  (hexL tau r x y o 2 ∈ interior P ∧ hexL tau r x y o 4 ∈ interior P ∧
    hexR tau r x y o 2 ∈ interior P ∧ hexR tau r x y o 4 ∈ interior P) ∧
  (hexL tau r x y o 2 ∉ R ∧ hexL tau r x y o 4 ∉ R ∧ hexR tau r x y o 2 ∉ L ∧ hexR tau r x y o 4 ∉ L) ∧
  (L ⊆ closure (interior L) ∧ R ⊆ closure (interior R))

theorem NF_norm {r q : ℝ} (j : ℤ) (hr : 0 < r) (hq0 : 0 < q) (hq1 : q < 1)
    (hj : Qf tau r (q / (1 - q)) = rho0 * tau ^ (2 * j)) : NF r (1 - q) q (0, 0) j := by
  obtain ⟨⟨VP, VL, VR, S1a, S1b, S2a, S2b, S3a, S3b, S3c, S3d, S4a, S4b, S4c, S4d⟩,
    ⟨A0, A1, A2, A3, A4, A5⟩⟩ := nodeFactsJ j hr hq0 hq1 hj
  exact ⟨⟨A0, A1, A2⟩, ⟨A3, A4, A5⟩, ⟨S1a, S1b, S2a, S2b⟩, ⟨S3a, S3b, S3c, S3d⟩, ⟨S4a, S4b, S4c, S4d⟩,
    InU_subset_closure_interior _ _ VL.1, InU_subset_closure_interior _ _ VR.1⟩

theorem NF_aff {r a b : ℝ} {o' : Pt} {j : ℤ} (h : NF r a b o' j) (o : Pt) {c : ℝ} (hc : c ≠ 0) :
    NF r (c * a) (c * b) (aff o c o') j := by
  have inj : Function.Injective (aff o c) := (affH o hc).injective
  have nmem : ∀ (S : Set Pt) (x : Pt), x ∉ S → aff o c x ∉ aff o c '' S :=
    fun S x hx => by rwa [inj.mem_set_image]
  have imem : ∀ (S : Set Pt) (x : Pt), x ∈ interior S → aff o c x ∈ interior (aff o c '' S) :=
    fun S x hx => by rw [interior_image_aff hc]; exact Set.mem_image_of_mem _ hx
  have iint : ∀ S T : Set Pt, interior S ∩ interior T = ∅ → interior (aff o c '' S) ∩ interior (aff o c '' T) = ∅ :=
    fun S T hST => by rw [interior_image_aff hc, interior_image_aff hc, ← Set.image_inter inj, hST, Set.image_empty]
  have icl : ∀ S : Set Pt, S ⊆ closure (interior S) → aff o c '' S ⊆ closure (interior (aff o c '' S)) :=
    fun S hS => by rw [closure_interior_image_aff hc]; exact Set.image_mono hS
  obtain ⟨⟨A0, A1, A2⟩, ⟨A3, A4, A5⟩, ⟨S1a, S1b, S2a, S2b⟩, ⟨S3a, S3b, S3c, S3d⟩, ⟨S4a, S4b, S4c, S4d⟩, C1, C2⟩ := h
  simp only [NF]
  rw [contY_aff_fun, contL_aff, contR_aff, hexY_aff_fun, hexL_aff, hexL_aff, hexR_aff, hexR_aff,
    Uset_aff _ _ (fanP_ok _) hc, Uset_aff _ _ (fanP_ok _) hc, Uset_aff _ _ (fanP_ok _) hc,
    convexHull_range_aff]
  exact ⟨⟨Set.image_mono A0, Set.image_mono A1, Set.image_mono A2⟩, ⟨iint _ _ A3, iint _ _ A4, iint _ _ A5⟩,
    ⟨nmem _ _ S1a, nmem _ _ S1b, nmem _ _ S2a, nmem _ _ S2b⟩, ⟨imem _ _ S3a, imem _ _ S3b, imem _ _ S3c, imem _ _ S3d⟩,
    ⟨nmem _ _ S4a, nmem _ _ S4b, nmem _ _ S4c, nmem _ _ S4d⟩, icl _ C1, icl _ C2⟩

/-- **Node facts at every real node**, in general position. -/
theorem nodeFacts {r x y : ℝ} (o : Pt) (j : ℤ) (hr : 0 < r) (hx : 0 < x) (hy : 0 < y)
    (hj : Qf tau r (y / x) = rho0 * tau ^ (2 * j)) : NF r x y o j := by
  have hc : 0 < x + y := by positivity
  have hq0 : 0 < y / (x + y) := div_pos hy hc
  have hq1 : y / (x + y) < 1 := (div_lt_one hc).2 (by linarith)
  have e : y / (x + y) / (1 - y / (x + y)) = y / x := by field_simp
  have h := NF_aff (NF_norm j hr hq0 hq1 (by rw [e]; exact hj)) o hc.ne'
  have ex : (x + y) * (1 - y / (x + y)) = x := by field_simp
  have ey : (x + y) * (y / (x + y)) = y := by field_simp
  rw [ex, ey, aff_zero] at h
  exact h

/-! ## The tree -/

/-- One Stern-Brocot step on `(r, dX, dY, origin)`: `false` = left child, `true` = right child (origin `S(m)`). -/
noncomputable def stepY (st : ℝ × ℝ × ℝ × Pt) (b : Bool) : ℝ × ℝ × ℝ × Pt :=
  if b then (st.1 / (1 + st.1), (1 - sX st.1 tau) * st.2.1, (1 - sY st.1 tau) * st.2.2.1,
    Sm tau st.1 st.2.1 st.2.2.1 st.2.2.2)
  else (1 + st.1, sX st.1 tau * st.2.1, sY st.1 tau * st.2.2.1, st.2.2.2)

/-- The node reached by path `p` from the root state. -/
noncomputable def nodeY (rt : ℝ × ℝ × ℝ × Pt) (p : List Bool) : ℝ × ℝ × ℝ × Pt := p.foldl stepY rt

/-- Exponent of the node's invariant: `Q(node) = rho0 tau^(2 jN)`. -/
def jN (j0 : ℤ) (p : List Bool) : ℤ := j0 + (p.count true : ℤ) - (p.count false : ℤ)

theorem nodeY_snoc (rt : ℝ × ℝ × ℝ × Pt) (p : List Bool) (b : Bool) :
    nodeY rt (p ++ [b]) = stepY (nodeY rt p) b := by
  simp [nodeY, List.foldl_append]

theorem jN_snoc (j0 : ℤ) (p : List Bool) (b : Bool) : jN j0 (p ++ [b]) = jN j0 p + (if b then 1 else -1) := by
  cases b <;> simp [jN, List.count_append] <;> ring

/-- A real root: `r > 0`, positive increments, `Q = rho0 tau^(2 j0)`. -/
def RealRoot (rt : ℝ × ℝ × ℝ × Pt) (j0 : ℤ) : Prop :=
  0 < rt.1 ∧ 0 < rt.2.1 ∧ 0 < rt.2.2.1 ∧ Qf tau rt.1 (rt.2.2.1 / rt.2.1) = rho0 * tau ^ (2 * j0)

theorem node_real {rt : ℝ × ℝ × ℝ × Pt} {j0 : ℤ} (h : RealRoot rt j0) (p : List Bool) :
    RealRoot (nodeY rt p) (jN j0 p) := by
  induction p using List.reverseRecOn with
  | nil => simpa [nodeY, jN] using h
  | append_singleton p b ih =>
    rw [nodeY_snoc, jN_snoc]
    obtain ⟨hr, hx, hy, hQ⟩ := ih
    set r := (nodeY rt p).1
    set x := (nodeY rt p).2.1
    set y := (nodeY rt p).2.2.1
    have ht := one_lt_tau
    have htp : (0:ℝ) < tau := by linarith
    obtain ⟨⟨a1, _⟩, ⟨a3, _⟩, ⟨b1, _⟩, ⟨b3, _⟩⟩ := seam_bounds hr ht
    cases b with
    | false =>
      simp only [stepY, Bool.false_eq_true, if_false, RealRoot]
      refine ⟨by linarith, mul_pos a1 hx, mul_pos b1 hy, ?_⟩
      have e : sY r tau * y / (sX r tau * x) = y / x * (sY r tau / sX r tau) := by field_simp; ring
      rw [e, Q_left ht hr, hQ]
      rw [show (2 * (jN j0 p + -1)) = 2 * jN j0 p - 2 by ring, zpow_sub₀ htp.ne',
        show (tau : ℝ) ^ (2 : ℤ) = tau ^ 2 by norm_cast]
      ring
    | true =>
      simp only [stepY, if_true, RealRoot]
      refine ⟨div_pos hr (by linarith), mul_pos a3 hx, mul_pos b3 hy, ?_⟩
      have e : (1 - sY r tau) * y / ((1 - sX r tau) * x) = y / x * ((1 - sY r tau) / (1 - sX r tau)) := by
        field_simp; ring
      rw [e, Q_right ht hr, hQ]
      rw [show (2 * (jN j0 p + 1)) = 2 * jN j0 p + 2 by ring, zpow_add₀ htp.ne',
        show (tau : ℝ) ^ (2 : ℤ) = tau ^ 2 by norm_cast]
      ring

/-- Container (fan union of the parent fan), contact `z_ab` and fill hexagon of node `p`. -/
noncomputable def UY (rt : ℝ × ℝ × ℝ × Pt) (j0 : ℤ) (p : List Bool) : Set Pt :=
  Uset (contY tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2) (fanP (jN j0 p))
noncomputable def zcY (rt : ℝ × ℝ × ℝ × Pt) (p : List Bool) : Pt :=
  hexY tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2 0
noncomputable def ZY (rt : ℝ × ℝ × ℝ × Pt) (p : List Bool) : Set Pt :=
  convexHull ℝ (Set.range (hexY tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2))

section Tree

variable {rt : ℝ × ℝ × ℝ × Pt} {j0 : ℤ}

theorem nf (h : RealRoot rt j0) (p : List Bool) :
    NF (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2 (jN j0 p) := by
  obtain ⟨hr, hx, hy, hQ⟩ := node_real h p
  exact nodeFacts _ _ hr hx hy hQ

theorem UY_L (p : List Bool) :
    UY rt j0 (p ++ [false]) =
      Uset (contL tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2) (fanP (jN j0 p - 1)) := by
  simp only [UY, nodeY_snoc, jN_snoc, stepY, Bool.false_eq_true, if_false]
  rw [show jN j0 p + -1 = jN j0 p - 1 by ring]; rfl

theorem UY_R (p : List Bool) :
    UY rt j0 (p ++ [true]) =
      Uset (contR tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2) (fanP (jN j0 p + 1)) := by
  simp only [UY, nodeY_snoc, jN_snoc, stepY, if_true]; rfl

theorem hexL_node (p : List Bool) (i : Fin 6) :
    hexL tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2 i =
      hexY tau (nodeY rt (p ++ [false])).1 (nodeY rt (p ++ [false])).2.1 (nodeY rt (p ++ [false])).2.2.1
        (nodeY rt (p ++ [false])).2.2.2 i := by
  simp only [nodeY_snoc, stepY, Bool.false_eq_true, if_false]; rfl

theorem hexR_node (p : List Bool) (i : Fin 6) :
    hexR tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2 i =
      hexY tau (nodeY rt (p ++ [true])).1 (nodeY rt (p ++ [true])).2.1 (nodeY rt (p ++ [true])).2.2.1
        (nodeY rt (p ++ [true])).2.2.2 i := by
  simp only [nodeY_snoc, stepY, if_true]; rfl

theorem zc_L (h : RealRoot rt j0) (p : List Bool) :
    zcY rt (p ++ [false]) = hexY tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2 2 := by
  rw [(hexY_child_contacts (node_real h p).1 _ _ _).1, hexL_node]; rfl

theorem zc_R (h : RealRoot rt j0) (p : List Bool) :
    zcY rt (p ++ [true]) = hexY tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2 4 := by
  rw [(hexY_child_contacts (node_real h p).1 _ _ _).2, hexR_node]; rfl

theorem sub_child (h : RealRoot rt j0) (p : List Bool) (b : Bool) : UY rt j0 (p ++ [b]) ⊆ UY rt j0 p := by
  obtain ⟨⟨A0, A1, -⟩, -⟩ := nf h p
  cases b
  · rw [UY_L]; exact A0
  · rw [UY_R]; exact A1

theorem sub_desc (h : RealRoot rt j0) (p s : List Bool) : UY rt j0 (p ++ s) ⊆ UY rt j0 p := by
  induction s using List.reverseRecOn with
  | nil => simp
  | append_singleton s b ih => rw [← List.append_assoc]; exact (sub_child h _ b).trans ih

theorem Z_sub (h : RealRoot rt j0) (p : List Bool) : ZY rt p ⊆ UY rt j0 p := (nf h p).1.2.2

theorem zc_mem_Z (p : List Bool) : zcY rt p ∈ ZY rt p := subset_convexHull ℝ _ ⟨0, rfl⟩

theorem zc_desc (h : RealRoot rt j0) (p s : List Bool) : zcY rt (p ++ s) ∈ UY rt j0 p :=
  sub_desc h p s (Z_sub h _ (zc_mem_Z _))

theorem int_desc (h : RealRoot rt j0) (p s : List Bool) : interior (UY rt j0 (p ++ s)) ⊆ interior (UY rt j0 p) :=
  interior_mono (sub_desc h p s)

theorem zc_gc (h : RealRoot rt j0) (q : List Bool) (x y : Bool) : zcY rt (q ++ [x, y]) ∈ interior (UY rt j0 q) := by
  obtain ⟨-, -, -, ⟨S3a, S3b, S3c, S3d⟩, -⟩ := nf h q
  have e : q ++ [x, y] = (q ++ [x]) ++ [y] := by simp
  rw [e]
  cases x <;> cases y
  · rw [zc_L h, ← hexL_node]; exact S3a
  · rw [zc_R h, ← hexL_node]; exact S3b
  · rw [zc_L h, ← hexR_node]; exact S3c
  · rw [zc_R h, ← hexR_node]; exact S3d

theorem zc_deep (h : RealRoot rt j0) (p s : List Bool) (hs : 2 ≤ s.length) : zcY rt (p ++ s) ∈ interior (UY rt j0 p) := by
  obtain ⟨s0, x, y, rfl⟩ : ∃ s0 x y, s = s0 ++ [x, y] := by
    rcases hr : s.reverse with _ | ⟨y, _ | ⟨x, t⟩⟩
    · have := congrArg List.length hr; rw [List.length_reverse] at this; simp only [List.length_nil] at this; omega
    · have := congrArg List.length hr; rw [List.length_reverse] at this
      simp only [List.length_cons, List.length_nil] at this; omega
    · refine ⟨t.reverse, x, y, ?_⟩
      have := congrArg List.reverse hr; rw [List.reverse_reverse] at this; rw [this]; simp
  rw [← List.append_assoc]
  exact int_desc h p s0 (zc_gc h _ x y)

theorem LR_disj (h : RealRoot rt j0) (p : List Bool) :
    interior (UY rt j0 (p ++ [false])) ∩ UY rt j0 (p ++ [true]) = ∅ ∧
    interior (UY rt j0 (p ++ [true])) ∩ UY rt j0 (p ++ [false]) = ∅ := by
  obtain ⟨-, ⟨A3, -, -⟩, -, -, -, C1, C2⟩ := nf h p
  rw [UY_L, UY_R]
  exact ⟨interior_inter_of_closure A3 C2, interior_inter_of_closure (by rw [Set.inter_comm]; exact A3) C1⟩

/-- `zcY (u ++ false :: s)` is not in the right sibling's container. -/
theorem zc_notin_R (h : RealRoot rt j0) (u s : List Bool) : zcY rt (u ++ false :: s) ∉ UY rt j0 (u ++ [true]) := by
  obtain ⟨-, -, ⟨-, -, S2a, -⟩, -, ⟨S4a, S4b, -, -⟩, -⟩ := nf h u
  rw [UY_R]
  rcases s with _ | ⟨b, _ | ⟨c, t⟩⟩
  · rw [zc_L h]; exact S2a
  · have e : u ++ [false, b] = (u ++ [false]) ++ [b] := by simp
    rw [e]
    cases b
    · rw [zc_L h, ← hexL_node]; exact S4a
    · rw [zc_R h, ← hexL_node]; exact S4b
  · intro hin
    have e : u ++ false :: b :: c :: t = (u ++ [false]) ++ (b :: c :: t) := by simp
    have hi := zc_deep h (u ++ [false]) (b :: c :: t) (by simp)
    rw [← e] at hi
    have : zcY rt (u ++ false :: b :: c :: t) ∈ interior (UY rt j0 (u ++ [false])) ∩ UY rt j0 (u ++ [true]) :=
      ⟨hi, by rw [UY_R]; exact hin⟩
    rw [(LR_disj h u).1] at this; exact this

theorem zc_notin_L (h : RealRoot rt j0) (u s : List Bool) : zcY rt (u ++ true :: s) ∉ UY rt j0 (u ++ [false]) := by
  obtain ⟨-, -, ⟨-, -, -, S2b⟩, -, ⟨-, -, S4c, S4d⟩, -⟩ := nf h u
  rw [UY_L]
  rcases s with _ | ⟨b, _ | ⟨c, t⟩⟩
  · rw [zc_R h]; exact S2b
  · have e : u ++ [true, b] = (u ++ [true]) ++ [b] := by simp
    rw [e]
    cases b
    · rw [zc_L h, ← hexR_node]; exact S4c
    · rw [zc_R h, ← hexR_node]; exact S4d
  · intro hin
    have e : u ++ true :: b :: c :: t = (u ++ [true]) ++ (b :: c :: t) := by simp
    have hi := zc_deep h (u ++ [true]) (b :: c :: t) (by simp)
    rw [← e] at hi
    have : zcY rt (u ++ true :: b :: c :: t) ∈ interior (UY rt j0 (u ++ [true])) ∩ UY rt j0 (u ++ [false]) :=
      ⟨hi, by rw [UY_L]; exact hin⟩
    rw [(LR_disj h u).2] at this; exact this

/-- `z_ab` of a node is outside both child containers (S1). -/
theorem zc_notin_child (h : RealRoot rt j0) (p : List Bool) (b : Bool) : zcY rt p ∉ UY rt j0 (p ++ [b]) := by
  obtain ⟨-, -, ⟨S1a, S1b, -, -⟩, -⟩ := nf h p
  cases b
  · rw [UY_L]; exact S1a
  · rw [UY_R]; exact S1b

end Tree

theorem list_cases : ∀ (p p' : List Bool), p ≠ p' →
    (∃ b s, p' = p ++ b :: s) ∨ (∃ b s, p = p' ++ b :: s) ∨
    (∃ u s s', p = u ++ false :: s ∧ p' = u ++ true :: s') ∨ (∃ u s s', p = u ++ true :: s ∧ p' = u ++ false :: s')
  | [], [], h => absurd rfl h
  | [], b :: s, _ => Or.inl ⟨b, s, rfl⟩
  | b :: s, [], _ => Or.inr (Or.inl ⟨b, s, rfl⟩)
  | b :: s, b' :: s', h => by
    by_cases hb : b = b'
    · subst hb
      have hs : s ≠ s' := fun e => h (by rw [e])
      rcases list_cases s s' hs with ⟨c, t, e⟩ | ⟨c, t, e⟩ | ⟨u, t, t', e1, e2⟩ | ⟨u, t, t', e1, e2⟩
      · exact Or.inl ⟨c, t, by rw [e]; rfl⟩
      · exact Or.inr (Or.inl ⟨c, t, by rw [e]; rfl⟩)
      · exact Or.inr (Or.inr (Or.inl ⟨b :: u, t, t', by rw [e1]; rfl, by rw [e2]; rfl⟩))
      · exact Or.inr (Or.inr (Or.inr ⟨b :: u, t, t', by rw [e1]; rfl, by rw [e2]; rfl⟩))
    · cases b <;> cases b'
      · exact absurd rfl hb
      · exact Or.inr (Or.inr (Or.inl ⟨[], s, s', rfl, rfl⟩))
      · exact Or.inr (Or.inr (Or.inr ⟨[], s, s', rfl, rfl⟩))
      · exact absurd rfl hb

/-- **(II) on the Y side, one real tree**: contacts `z_ab` of distinct nodes are distinct points. -/
theorem yTree_II {rt : ℝ × ℝ × ℝ × Pt} {j0 : ℤ} (h : RealRoot rt j0) :
    ∀ p p' : List Bool, p ≠ p' → zcY rt p ≠ zcY rt p' := by
  intro p p' hne heq
  rcases list_cases p p' hne with ⟨b, s, rfl⟩ | ⟨b, s, rfl⟩ | ⟨u, s, s', rfl, rfl⟩ | ⟨u, s, s', rfl, rfl⟩
  · have := zc_desc h (p ++ [b]) s; rw [List.append_assoc, List.singleton_append, ← heq] at this
    exact zc_notin_child h p b this
  · have := zc_desc h (p' ++ [b]) s; rw [List.append_assoc, List.singleton_append, heq] at this
    exact zc_notin_child h p' b this
  · have := zc_desc h (u ++ [true]) s'; rw [List.append_assoc, List.singleton_append, ← heq] at this
    exact zc_notin_R h u s this
  · have := zc_desc h (u ++ [false]) s'; rw [List.append_assoc, List.singleton_append, ← heq] at this
    exact zc_notin_L h u s this

/-- **Fill hexagons of distinct nodes have disjoint interiors** (one real tree). -/
theorem yTree_fills {rt : ℝ × ℝ × ℝ × Pt} {j0 : ℤ} (h : RealRoot rt j0) :
    ∀ p p' : List Bool, p ≠ p' → interior (ZY rt p) ∩ interior (ZY rt p') = ∅ := by
  have anc : ∀ p b s, interior (ZY rt p) ∩ interior (ZY rt (p ++ b :: s)) = ∅ := by
    intro p b s
    obtain ⟨-, ⟨-, A4, A5⟩, -⟩ := nf h p
    have hsub : ZY rt (p ++ b :: s) ⊆ UY rt j0 (p ++ [b]) := by
      have := (Z_sub h _).trans (sub_desc h (p ++ [b]) s)
      rwa [List.append_assoc, List.singleton_append] at this
    refine Set.subset_eq_empty (Set.inter_subset_inter_right _ (interior_mono hsub)) ?_
    cases b
    · rw [UY_L]; exact A4
    · rw [UY_R]; exact A5
  have split : ∀ u s s', interior (ZY rt (u ++ false :: s)) ∩ interior (ZY rt (u ++ true :: s')) = ∅ := by
    intro u s s'
    obtain ⟨-, ⟨A3, -, -⟩, -⟩ := nf h u
    have h1 : ZY rt (u ++ false :: s) ⊆ UY rt j0 (u ++ [false]) := by
      have := (Z_sub h _).trans (sub_desc h (u ++ [false]) s)
      rwa [List.append_assoc, List.singleton_append] at this
    have h2 : ZY rt (u ++ true :: s') ⊆ UY rt j0 (u ++ [true]) := by
      have := (Z_sub h _).trans (sub_desc h (u ++ [true]) s')
      rwa [List.append_assoc, List.singleton_append] at this
    refine Set.subset_eq_empty (Set.inter_subset_inter (interior_mono h1) (interior_mono h2)) ?_
    rw [UY_L, UY_R]; exact A3
  intro p p' hne
  rcases list_cases p p' hne with ⟨b, s, rfl⟩ | ⟨b, s, rfl⟩ | ⟨u, s, s', rfl, rfl⟩ | ⟨u, s, s', rfl, rfl⟩
  · exact anc p b s
  · rw [Set.inter_comm]; exact anc p' b s
  · exact split u s s'
  · rw [Set.inter_comm]; exact split u s' s

/-! ## Unit intervals -/

/-- Root of the unit interval `[-n-1, -n]` (L10: `r = 1`, increments `X0 λ^n (1-λ)`, `(1-X0) μ^n (1-μ)`), origin `o`. -/
noncomputable def unitRoot (n : ℕ) (o : Pt) : ℝ × ℝ × ℝ × Pt :=
  (1, X0c * lam ^ n * (1 - lam), (1 - X0c) * mu ^ n * (1 - mu), o)

theorem unitRoot_real (n : ℕ) (o : Pt) : RealRoot (unitRoot n o) (-(n : ℤ)) := by
  have hl := lam_mem
  have hX : 0 < X0c := by unfold X0c; have := one_lt_tau; positivity
  have hX1 : X0c < 1 := by
    unfold X0c; have := one_lt_tau; rw [div_lt_one (by positivity)]; nlinarith
  have hmu : 0 < mu := by rw [mu_eq_inv]; have := one_lt_tau; positivity
  have hmu1 : mu < 1 := by
    rw [mu_eq_inv, div_lt_one (by have := one_lt_tau; positivity)]; have := one_lt_tau; nlinarith
  have ht : (0:ℝ) < tau := by have := one_lt_tau; linarith
  have l1 : 0 < 1 - lam := by linarith
  have l0 : 0 < lam := by linarith
  have m1 : 0 < 1 - mu := by linarith
  have x1 : 0 < 1 - X0c := by linarith
  refine ⟨one_pos, by simp only [unitRoot]; positivity, by simp only [unitRoot]; positivity, ?_⟩
  have hu := unit_rho n
  unfold Qs at hu
  simp only [unitRoot]
  have hpos : (0:ℝ) < tau ^ (2 * n) := by positivity
  rw [show (2 * (-(n : ℤ))) = -((2 * n : ℕ) : ℤ) by push_cast; ring, zpow_neg, zpow_natCast, ← hu]
  field_simp

/-- **(II), Y side, unit interval `[-n-1, -n]`**: distinct nodes of its tree have distinct contacts. -/
theorem yUnit_II (n : ℕ) (o : Pt) : ∀ p p' : List Bool, p ≠ p' → zcY (unitRoot n o) p ≠ zcY (unitRoot n o) p' :=
  yTree_II (unitRoot_real n o)

/-- **Fill hexagons of the unit interval's tree have pairwise disjoint interiors.** -/
theorem yUnit_fills (n : ℕ) (o : Pt) :
    ∀ p p' : List Bool, p ≠ p' → interior (ZY (unitRoot n o) p) ∩ interior (ZY (unitRoot n o) p') = ∅ :=
  yTree_fills (unitRoot_real n o)

end SandpileL8.YT
