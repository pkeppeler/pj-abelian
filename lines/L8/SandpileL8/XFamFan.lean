import SandpileL8.XFamCert
import SandpileL8.YTree

/-!
# L8: the `m = -1` cross-family separations for L8's own fans, and the bundled 4.5 certificate statement

Needs `YTree` (`Uset`, `fanP`), so it is built in the `instances` CI job (shard 0), not in the default target.
* `inU_oct`: a point of the fan union from octagon vertex `k` lies in a triangle `(k, k+1+i, k+2+i)`.
* `topWall_m1_root`, `topWall_m1_L`, `topWall_m1_R`: at `n = 0` (`e = 1`), with `fanP 0 = (none, 4)`,
  `fanP (-1) = (none, 5)`, `fanP 1 = (none, 1)`, the Y root's `U` misses the top wall's child containers, and the Y
  children's `U` miss the top wall's root container (certificates `chkRoot_ok`, `chkYL_ok`, `chkYR_ok`).
* `crossFamily_certs n`: every certificate of L11 sec. 4.5 at the unit interval `I_n`.
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.CertPilot (orient)
open SandpileL8.YT (Uset fanP)

theorem cn_mod {α : Type*} (C : Fin 8 → α) (m : ℕ) : cn C (m % 8) = cn C m := by
  simp [cn, Nat.mod_mod]

/-- A point of the octagon fan from vertex `k` lies in a triangle `(k, k+1+i, k+2+i)`, `i < 6`. -/
theorem inU_oct {C : Fin 8 → Pt} {k : ℕ} (hk : k < 8) {x : Pt}
    (h : x ∈ Uset C (none, k)) : ∃ i < 6, FanTri (cn C k) (cn C (k + 1 + i)) (cn C (k + 2 + i)) x := by
  obtain ⟨i, hi, hT⟩ := h
  simp only [fanOf, polyOf, List.length_dropLast, List.length_rotate, List.length_ofFn] at hi hT
  refine ⟨i, by omega, ?_⟩
  simp only [List.getElem_dropLast, List.getElem_rotate, List.getElem_ofFn, List.length_ofFn] at hT
  have h1 : List.getD (List.ofFn C) k (0, 0) = cn C k := by
    rw [List.getD_eq_getElem _ _ (by simpa using hk), List.getElem_ofFn]
    simp [cn, Nat.mod_eq_of_lt hk]
  rw [h1] at hT
  convert hT using 2 <;> simp only [cn] <;> congr 2 <;> omega

/-! ### The `m = -1` theorems -/

theorem fR_eval (sp : Sep) (p : RP) (s w : ℝ) :
    RE.eval s w (fR sp p) = (sp.2.2 : ℝ) * orient (cn (YP 1) sp.1) (cn (YP 1) sp.2.1) (evalP s w p) := by
  simp only [fR, RE.eval_mul', eval_orientR, cn, evalP_YPR, eval_e1]
  rfl

theorem fanP_zero : fanP 0 = (none, 4) := by decide
theorem fanP_m1 : fanP (-1) = (none, 5) := by decide
theorem fanP_one : fanP 1 = (none, 1) := by decide

/-- `m = -1`: the top wall's child containers miss the seam Y root's `U` (L8's fan `fanP 0`). -/
theorem topWall_m1_root {x : Pt} (hx : x ∈ Uset (YP 1) (fanP 0)) :
    x ∉ convexHull ℝ (Set.range (WL 1)) ∧ x ∉ convexHull ℝ (Set.range (WR 1)) := by
  rw [fanP_zero] at hx
  have h := chkRoot_ok
  simp only [chkRoot, Bool.and_eq_true, List.all_eq_true, List.mem_range, List.mem_finRange, true_implies] at h
  obtain ⟨hV, hW⟩ := h
  have hv : ∀ m, 0 ≤ ((1 : Int) : ℝ) * orient (cn (YP 1) 0) (cn (YP 1) 1) (cn (YP 1) m) := by
    intro m
    have := N1_sound (hV (m % 8) (Nat.mod_lt _ (by norm_num)))
    rw [fR_eval] at this
    simpa [cn, evalP_YPR, eval_e1, Nat.mod_mod] using this
  obtain ⟨i, -, hT⟩ := inU_oct (by norm_num) hx
  have hx0 := fanTri_nonneg hT (hv _) (hv _) (hv _)
  have hneg : ∀ (W : Fin 7 → Pt), (∀ j, ((1 : Int) : ℝ) * orient (cn (YP 1) 0) (cn (YP 1) 1) (W j) < 0) →
      x ∉ convexHull ℝ (Set.range W) := fun W hW' hxW => by
    have := hull_neg hW' x hxW; linarith
  refine ⟨hneg _ (fun j => ?_), hneg _ (fun j => ?_)⟩
  · have := C1_sound (hW j).1; rw [RE.eval_neg', fR_eval, evalP_WLR, eval_e1] at this; linarith
  · have := C1_sound (hW j).2; rw [RE.eval_neg', fR_eval, evalP_WRR, eval_e1] at this; linarith

theorem fan_sep {C : Fin 8 → RP} {Cr : Fin 8 → Pt} {k : ℕ} (hk : k < 8) {W : Fin 7 → RP} {Wr : Fin 7 → Pt}
    {seps : List Sep} (h : chkFan C k W seps = true) (hC : ∀ i, evalP 0 0 (C i) = Cr i)
    (hW : ∀ j, evalP 0 0 (W j) = Wr j) {x : Pt} (hx : x ∈ Uset Cr (none, k)) :
    x ∉ convexHull ℝ (Set.range Wr) := by
  intro hxW
  obtain ⟨i, hi, hT⟩ := inU_oct hk hx
  simp only [chkFan, List.all_eq_true, List.mem_range, Bool.and_eq_true, List.mem_finRange, true_implies,
    List.mem_cons, List.mem_singleton, forall_eq_or_imp, forall_eq, List.not_mem_nil, false_implies,
    and_true] at h
  obtain ⟨hw, h0, h1, h2, -⟩ := h i hi
  set sp := seps.getD i (0, 0, 0)
  have hcn : ∀ n, evalP 0 0 (cn C n) = cn Cr n := fun n => hC _
  have hneg : ∀ n, C1 (-(fR sp (cn C n))) = true →
      (sp.2.2 : ℝ) * orient (cn (YP 1) sp.1) (cn (YP 1) sp.2.1) (cn Cr n) < 0 := by
    intro n hn
    have := C1_sound hn; rw [RE.eval_neg', fR_eval, hcn] at this; linarith
  have hx1 := fanTri_neg hT (hneg _ h0) (hneg _ h1) (hneg _ h2)
  have hx2 := hull_nonneg (W := Wr) (fun j => by
    have := N1_sound (hw j); rwa [fR_eval, hW] at this) x hxW
  linarith

/-- `m = -1`: the seam Y left child's `U` (fan `fanP (-1)`) misses the top-wall root container. -/
theorem topWall_m1_L {x : Pt} (hx : x ∈ Uset (YL 1) (fanP (-1))) : x ∉ convexHull ℝ (Set.range (WP 1)) := by
  rw [fanP_m1] at hx
  exact fan_sep (by norm_num) chkYL_ok (fun i => by rw [evalP_YLR, eval_e1])
    (fun j => by rw [evalP_WPR, eval_e1]) hx

/-- `m = -1`: the seam Y right child's `U` (fan `fanP 1`) misses the top-wall root container. -/
theorem topWall_m1_R {x : Pt} (hx : x ∈ Uset (YR 1) (fanP 1)) : x ∉ convexHull ℝ (Set.range (WP 1)) := by
  rw [fanP_one] at hx
  exact fan_sep (by norm_num) chkYR_ok (fun i => by rw [evalP_YRR, eval_e1])
    (fun j => by rw [evalP_WPR, eval_e1]) hx

/-- **The certificates of L11 sec. 4.5, for every unit interval** (Lean objects in L11's normalisation of `I_n`). -/
theorem crossFamily_certs (n : ℕ) :
    LeftWallSide (eN n) ∧
    (1 ≤ n → (∀ i, side (zYe (eN n)) (WL (eN n) i) < 0) ∧ (∀ i, side (zYe (eN n)) (WR (eN n) i) < 0) ∧
      (∀ i, 0 < side (zYe (eN n)) (YL (eN n) i)) ∧ (∀ i, 0 < side (zYe (eN n)) (YR (eN n) i))) ∧
    (n = 0 → (∀ x ∈ Uset (YP 1) (fanP 0), x ∉ convexHull ℝ (Set.range (WL 1)) ∧
        x ∉ convexHull ℝ (Set.range (WR 1))) ∧
      (∀ x ∈ Uset (YL 1) (fanP (-1)), x ∉ convexHull ℝ (Set.range (WP 1))) ∧
      (∀ x ∈ Uset (YR 1) (fanP 1), x ∉ convexHull ℝ (Set.range (WP 1)))) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · refine ⟨by rw [eN_zero]; exact leftWall_side1, fun h => absurd h (by norm_num), fun _ =>
      ⟨fun x hx => topWall_m1_root hx, fun x hx => topWall_m1_L hx, fun x hx => topWall_m1_R hx⟩⟩
  · obtain ⟨h0, h1⟩ := eN_range hn
    exact ⟨leftWall_side2 h0 h1, fun _ => topWall_side h0 h1, fun h => absurd h (by omega)⟩

end SandpileL8.XFam
