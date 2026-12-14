import SandpileL8.YCrossT
import SandpileL8.YAffine
import SandpileL8.Lambda

/-!
# L8 (b): different unit intervals, geometry (`yside_hex_proof.py` Part 4, per-triangle form)

`C = {η > 0, ξ + η > 0}` is the open cone of directions `(0°, 135°)`; `coneO o = o + C`, `coneK o` its closure.
For the unit interval `I_n = [-n-1, -n]` at `r = 1` with `dX_n = X0 λ^n (1-λ)`, `dY_n = (1-X0) μ^n (1-μ)`:

* (a) every container vertex of `I_n` is in `coneK (S(-n-1))`, so every fan triangle is (`fan_coneK`);
* (contacts) the three root contacts `z_ab, z_am, z_mb` of `I_n` are in `coneO (S(-n-1))`;
* (b) every fan triangle of `U(I_(n+1))` lies in `{η ≤ η(S(-n-1))}` or in `{ξ + η ≤ (ξ + η)(S(-n-1))}`, so `U(I_(n+1))`
  misses `coneO (S(-n-1))` (`S(-n-1)` is vertex 6 of `I_(n+1)`'s container) -- no boundary/Jordan argument;
* (c) `S(-n-1) - S(-n-2) ∈ C`, so `coneO (S(-n-1)) ⊆ coneO (S(-n-2))`.

The vertex signs are the kernel-checked tests of `YCrossT.lean` (`q ≤ 15/32` for (a) and the contacts, `q ≤ 1/4` for
(b), `1/8 ≤ q ≤ 1/4` for the one extra vertex of the `j = -1` fan); `q_n ≤ 15/32`, `q_(n+1) ≤ 1/4`, `q_1 ≥ 1/8` are
proved from `tau_mem`.
-/

namespace SandpileL8.YCross

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YPoints SandpileL8.YTest

def coneO (o : Pt) : Set Pt := {x | o.2 < x.2 ∧ o.1 + o.2 < x.1 + x.2}
def coneK (o : Pt) : Set Pt := {x | o.2 ≤ x.2 ∧ o.1 + o.2 ≤ x.1 + x.2}

theorem interior_coneK (o : Pt) : interior (coneK o) ⊆ coneO o := by
  intro x hx
  obtain ⟨ε, hε, hb⟩ := Metric.mem_nhds_iff.1 (mem_interior_iff_mem_nhds.1 hx)
  have h1 : (x.1, x.2 - ε / 2) ∈ coneK o := hb (by
    rw [Metric.mem_ball, Prod.dist_eq]; simp [Real.dist_eq, abs_of_pos hε]; linarith)
  have h2 : (x.1 - ε / 2, x.2) ∈ coneK o := hb (by
    rw [Metric.mem_ball, Prod.dist_eq]; simp [Real.dist_eq, abs_of_pos hε]; linarith)
  exact ⟨by linarith [h1.1], by linarith [h2.2]⟩

theorem coneO_disj_of_le {o x : Pt} (h : x.2 ≤ o.2 ∨ x.1 + x.2 ≤ o.1 + o.2) : x ∉ coneO o := by
  rintro ⟨h1, h2⟩; rcases h with h | h <;> linarith

/-! ## Fan triangles and half-planes -/

theorem fanTri_le {v a b x : Pt} (h : FanTri v a b x) (α β c : ℝ) (hv : α * v.1 + β * v.2 ≤ c)
    (ha : α * a.1 + β * a.2 ≤ c) (hb : α * b.1 + β * b.2 ≤ c) : α * x.1 + β * x.2 ≤ c := by
  obtain ⟨p, q, r, hp, hq, hr, hs, rfl⟩ := h
  have e : α * (p * v.1 + q * a.1 + r * b.1) + β * (p * v.2 + q * a.2 + r * b.2) =
      p * (α * v.1 + β * v.2) + q * (α * a.1 + β * a.2) + r * (α * b.1 + β * b.2) := by ring
  simp only
  rw [e]
  have h1 := mul_le_mul_of_nonneg_left hv hp
  have h2 := mul_le_mul_of_nonneg_left ha hq
  have h3 := mul_le_mul_of_nonneg_left hb hr
  have h4 : p * c + q * c + r * c = c := by rw [← add_mul, ← add_mul, hs, one_mul]
  linarith

theorem fanTri_coneK {v a b x o : Pt} (h : FanTri v a b x) (hv : v ∈ coneK o) (ha : a ∈ coneK o)
    (hb : b ∈ coneK o) : x ∈ coneK o := by
  refine ⟨?_, ?_⟩
  · have := fanTri_le h 0 (-1) (-o.2) (by linarith [hv.1]) (by linarith [ha.1]) (by linarith [hb.1]); linarith
  · have := fanTri_le h (-1) (-1) (-(o.1 + o.2)) (by linarith [hv.2]) (by linarith [ha.2]) (by linarith [hb.2])
    linarith

/-- Outer side of the cone boundary: all three vertices below the `η`-line, or all left of the `ξ + η`-line. -/
def OutTri (o v a b : Pt) : Prop :=
  (v.2 ≤ o.2 ∧ a.2 ≤ o.2 ∧ b.2 ≤ o.2) ∨
  (v.1 + v.2 ≤ o.1 + o.2 ∧ a.1 + a.2 ≤ o.1 + o.2 ∧ b.1 + b.2 ≤ o.1 + o.2)

theorem fanTri_out {v a b x o : Pt} (h : FanTri v a b x) (ho : OutTri o v a b) : x ∉ coneO o := by
  apply coneO_disj_of_le
  rcases ho with ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩
  · left; have := fanTri_le h 0 1 o.2 (by linarith) (by linarith) (by linarith); linarith
  · right; have := fanTri_le h 1 1 (o.1 + o.2) (by linarith) (by linarith) (by linarith); linarith

theorem InU_out {v : Pt} {Vs : List Pt} {o : Pt}
    (h : ∀ i (hi : i + 1 < Vs.length), OutTri o v (Vs[i]'(by omega)) (Vs[i + 1]'hi)) {x : Pt} (hx : InU v Vs x) :
    x ∉ coneO o := by
  obtain ⟨i, hi, hT⟩ := hx
  exact fanTri_out hT (h i hi)

theorem InU_coneK {v : Pt} {Vs : List Pt} {o : Pt} (hv : v ∈ coneK o) (hV : ∀ y ∈ Vs, y ∈ coneK o) {x : Pt}
    (hx : InU v Vs x) : x ∈ coneK o := by
  obtain ⟨i, hi, hT⟩ := hx
  exact fanTri_coneK hT hv (hV _ (List.getElem_mem _)) (hV _ (List.getElem_mem _))

theorem mem_polyOf {C : Fin 8 → Pt} {d : Option ℕ} {y : Pt} (h : y ∈ polyOf C d) : ∃ i, C i = y := by
  cases d with
  | none => exact List.mem_ofFn.1 h
  | some d =>
    exact List.mem_ofFn.1 (List.mem_of_mem_eraseIdx h)

/-- (a) for any fan with centre in range: the fan union is inside the closed cone when all vertices are. -/
theorem fan_coneK (C : Fin 8 → Pt) (d : Option ℕ) (k : ℕ) (hk : k < (polyOf C d).length) {o : Pt}
    (hC : ∀ i, C i ∈ coneK o) {x : Pt} (hx : InU (fanOf (polyOf C d) k).1 (fanOf (polyOf C d) k).2 x) :
    x ∈ coneK o := by
  refine InU_coneK ?_ ?_ hx
  · simp only [fanOf]
    rw [List.getD_eq_getElem _ _ hk]
    obtain ⟨i, hi⟩ := mem_polyOf (List.getElem_mem hk)
    rw [← hi]; exact hC i
  · intro y hy
    simp only [fanOf] at hy
    have := List.mem_rotate.1 (List.mem_of_mem_dropLast hy)
    obtain ⟨i, hi⟩ := mem_polyOf this
    rw [← hi]; exact hC i

/-! ## The three fan shapes of `U(I_(n+1))` -/

theorem fan6_eq (C : Fin 8 → Pt) :
    fanOf (polyOf C none) 6 = (C 6, [C 7, C 0, C 1, C 2, C 3, C 4, C 5]) := by
  simp [fanOf, polyOf, List.ofFn_succ, List.rotate, List.getD]

theorem fan55_eq (C : Fin 8 → Pt) :
    fanOf (polyOf C (some 5)) 5 = (C 6, [C 7, C 0, C 1, C 2, C 3, C 4]) := by
  simp [fanOf, polyOf, List.ofFn_succ, List.rotate, List.getD, List.eraseIdx]

theorem fan5_eq (C : Fin 8 → Pt) :
    fanOf (polyOf C none) 5 = (C 5, [C 6, C 7, C 0, C 1, C 2, C 3, C 4]) := by
  simp [fanOf, polyOf, List.ofFn_succ, List.rotate, List.getD]

/-- Vertex facts (b) relative to `C 6`. -/
structure OutFacts (C : Fin 8 → Pt) : Prop where
  y0 : (C 0).2 ≤ (C 6).2
  y1 : (C 1).2 ≤ (C 6).2
  y2 : (C 2).2 ≤ (C 6).2
  y3 : (C 3).2 ≤ (C 6).2
  y4 : (C 4).2 ≤ (C 6).2
  y5 : (C 5).2 ≤ (C 6).2
  s0 : (C 0).1 + (C 0).2 ≤ (C 6).1 + (C 6).2
  s1 : (C 1).1 + (C 1).2 ≤ (C 6).1 + (C 6).2
  s2 : (C 2).1 + (C 2).2 ≤ (C 6).1 + (C 6).2
  s7 : (C 7).1 + (C 7).2 ≤ (C 6).1 + (C 6).2

theorem fan6_out {C : Fin 8 → Pt} (F : OutFacts C) {x : Pt}
    (hx : InU (fanOf (polyOf C none) 6).1 (fanOf (polyOf C none) 6).2 x) : x ∉ coneO (C 6) := by
  rw [fan6_eq] at hx
  refine InU_out ?_ hx
  intro i hi
  simp only [List.length_cons, List.length_nil] at hi
  have hi' : i < 7 := by omega
  have := F.y0; have := F.y1; have := F.y2; have := F.y3; have := F.y4; have := F.y5
  have := F.s0; have := F.s1; have := F.s2; have := F.s7
  interval_cases i <;> simp only [OutTri, List.getElem_cons_succ, List.getElem_cons_zero] <;>
    first | (right; refine ⟨?_, ?_, ?_⟩ <;> linarith) | (left; refine ⟨?_, ?_, ?_⟩ <;> linarith)

theorem fan55_out {C : Fin 8 → Pt} (F : OutFacts C) {x : Pt}
    (hx : InU (fanOf (polyOf C (some 5)) 5).1 (fanOf (polyOf C (some 5)) 5).2 x) : x ∉ coneO (C 6) := by
  rw [fan55_eq] at hx
  refine InU_out ?_ hx
  intro i hi
  simp only [List.length_cons, List.length_nil] at hi
  have hi' : i < 7 := by omega
  have := F.y0; have := F.y1; have := F.y2; have := F.y3; have := F.y4; have := F.y5
  have := F.s0; have := F.s1; have := F.s2; have := F.s7
  interval_cases i <;> simp only [OutTri, List.getElem_cons_succ, List.getElem_cons_zero] <;>
    first | (right; refine ⟨?_, ?_, ?_⟩ <;> linarith) | (left; refine ⟨?_, ?_, ?_⟩ <;> linarith)

theorem fan5_out {C : Fin 8 → Pt} (F : OutFacts C) (s5 : (C 5).1 + (C 5).2 ≤ (C 6).1 + (C 6).2) {x : Pt}
    (hx : InU (fanOf (polyOf C none) 5).1 (fanOf (polyOf C none) 5).2 x) : x ∉ coneO (C 6) := by
  rw [fan5_eq] at hx
  refine InU_out ?_ hx
  intro i hi
  simp only [List.length_cons, List.length_nil] at hi
  have hi' : i < 7 := by omega
  have := F.y0; have := F.y1; have := F.y2; have := F.y3; have := F.y4; have := F.y5
  have := F.s0; have := F.s1; have := F.s2; have := F.s7
  interval_cases i <;> simp only [OutTri, List.getElem_cons_succ, List.getElem_cons_zero] <;>
    first | (right; refine ⟨?_, ?_, ?_⟩ <;> linarith) | (left; refine ⟨?_, ?_, ?_⟩ <;> linarith)

/-! ## Normalised vertex facts at `r = 1` from the kernel tests -/

noncomputable abbrev Cn (q : ℝ) : Fin 8 → Pt := contY tau 1 (1 - q) q (0, 0)
noncomputable abbrev Hn (q : ℝ) : Fin 6 → Pt := hexY tau 1 (1 - q) q (0, 0)

theorem ptP (i : Fin 8) (q : ℝ) : ptObj (.P i) (1 / 2) q = Cn q i := by simp only [ptObj]; norm_num
theorem ptH (i : Fin 6) (q : ℝ) : ptObj (.H i) (1 / 2) q = Hn q i := by simp only [ptObj]; norm_num
theorem Cn0 (q : ℝ) : Cn q 0 = (0, 0) := by simp [contY]

theorem lvalP (k : Bool) (i j : Fin 8) (q : ℝ) : lval k (.P i) (.P j) q = lfun k (Cn q i) - lfun k (Cn q j) := by
  simp only [lval, ptP]
theorem lvalH (k : Bool) (i : Fin 6) (j : Fin 8) (q : ℝ) :
    lval k (.H i) (.P j) q = lfun k (Hn q i) - lfun k (Cn q j) := by
  simp only [lval, ptP, ptH]

section Norm
variable {q : ℝ}

theorem tA (h0 : 0 < q) (h1 : q ≤ 15 / 32) {k : Bool} {a : Fin 8} {t : Cert}
    (h : LN 15 32 1 k (.P a) (.P 0) 0 0 t = true) (ha : roleOK (.P a) = true) (wa : wOK (.P a) = true) :
    0 ≤ lfun k (Cn q a) := by
  have := LN_sound h ha ok_P0 wa wok_P0 (by norm_num) (by norm_num) h0 (by norm_num; positivity)
    (by norm_num; linarith) (by norm_num; linarith)
  rw [lvalP, Cn0] at this
  cases k <;> simpa [lfun] using this

theorem tC (h0 : 0 < q) (h1 : q ≤ 15 / 32) {k : Bool} {a : Fin 6} {t : Cert}
    (h : LP 15 32 1 k (.H a) (.P 0) 0 0 t = true) (ha : roleOK (.H a) = true) (wa : wOK (.H a) = true) :
    0 < lfun k (Hn q a) := by
  have := LP_sound h ha ok_P0 wa wok_P0 (by norm_num) (by norm_num) h0 (by norm_num; positivity)
    (by norm_num; linarith) (by norm_num; linarith)
  rw [lvalH, Cn0] at this
  cases k <;> simpa [lfun] using this

theorem tB (h0 : 0 < q) (h1 : q ≤ 1 / 4) {k : Bool} {a : Fin 8} {t : Cert}
    (h : LN 1 4 (-1) k (.P a) (.P 6) 0 0 t = true) (ha : roleOK (.P a) = true) (wa : wOK (.P a) = true) :
    lfun k (Cn q a) ≤ lfun k (Cn q 6) := by
  have := LN_sound h ha ok_P6 wa wok_P6 (by norm_num) (by norm_num) h0 (by norm_num; positivity)
    (by norm_num; linarith) (by norm_num; linarith)
  rw [lvalP] at this
  push_cast at this; linarith

/-- Facts at `0 < q ≤ 15/32`. -/
theorem nA (h0 : 0 < q) (h1 : q ≤ 15 / 32) (i : Fin 8) : Cn q i ∈ coneK (0, 0) := by
  have Y := fun {a : Fin 8} {t : Cert} (h : LN 15 32 1 false (.P a) (.P 0) 0 0 t = true) ha wa =>
    (by simpa [lfun] using tA h0 h1 h ha wa : 0 ≤ (Cn q a).2)
  have S := fun {a : Fin 8} {t : Cert} (h : LN 15 32 1 true (.P a) (.P 0) 0 0 t = true) ha wa =>
    (by simpa [lfun] using tA h0 h1 h ha wa : 0 ≤ (Cn q a).1 + (Cn q a).2)
  fin_cases i
  · simp [Cn0, coneK]
  all_goals refine ⟨?_, ?_⟩
  all_goals simp only [Fin.isValue, Fin.mk_one, Fin.reduceFinMk, Prod.fst_zero, Prod.snd_zero, add_zero]
  · exact Y x_a1y ok_P1 wok_P1
  · exact S x_a1s ok_P1 wok_P1
  · exact Y x_a2y ok_P2 wok_P2
  · exact S x_a2s ok_P2 wok_P2
  · exact Y x_a3y ok_P3 wok_P3
  · exact S x_a3s ok_P3 wok_P3
  · exact Y x_a4y ok_P4 wok_P4
  · exact S x_a4s ok_P4 wok_P4
  · exact Y x_a5y ok_P5 wok_P5
  · exact S x_a5s ok_P5 wok_P5
  · exact Y x_a6y ok_P6 wok_P6
  · exact S x_a6s ok_P6 wok_P6
  · exact Y x_a7y ok_P7 wok_P7
  · exact S x_a7s ok_P7 wok_P7

/-- The three root contacts `z_ab = H 0`, `z_am = H 2`, `z_mb = H 4` are in the open cone, `0 < q ≤ 15/32`. -/
theorem nC (h0 : 0 < q) (h1 : q ≤ 15 / 32) (j : Fin 6) (hj : j = 0 ∨ j = 2 ∨ j = 4) : Hn q j ∈ coneO (0, 0) := by
  have Y := fun {a : Fin 6} {t : Cert} (h : LP 15 32 1 false (.H a) (.P 0) 0 0 t = true) ha wa =>
    (by simpa [lfun] using tC h0 h1 h ha wa : 0 < (Hn q a).2)
  have S := fun {a : Fin 6} {t : Cert} (h : LP 15 32 1 true (.H a) (.P 0) 0 0 t = true) ha wa =>
    (by simpa [lfun] using tC h0 h1 h ha wa : 0 < (Hn q a).1 + (Hn q a).2)
  rcases hj with rfl | rfl | rfl <;> refine ⟨?_, ?_⟩ <;>
    simp only [Fin.isValue, Prod.fst_zero, Prod.snd_zero, add_zero]
  · exact Y x_c0y ok_H0 wok_H0
  · exact S x_c0s ok_H0 wok_H0
  · exact Y x_c2y ok_H2 wok_H2
  · exact S x_c2s ok_H2 wok_H2
  · exact Y x_c4y ok_H4 wok_H4
  · exact S x_c4s ok_H4 wok_H4

/-- Facts (b) at `0 < q ≤ 1/4`. -/
theorem nB (h0 : 0 < q) (h1 : q ≤ 1 / 4) : OutFacts (Cn q) := by
  have Y := fun {a : Fin 8} {t : Cert} (h : LN 1 4 (-1) false (.P a) (.P 6) 0 0 t = true) ha wa =>
    (by simpa [lfun] using tB h0 h1 h ha wa : (Cn q a).2 ≤ (Cn q 6).2)
  have S := fun {a : Fin 8} {t : Cert} (h : LN 1 4 (-1) true (.P a) (.P 6) 0 0 t = true) ha wa =>
    (by simpa [lfun] using tB h0 h1 h ha wa : (Cn q a).1 + (Cn q a).2 ≤ (Cn q 6).1 + (Cn q 6).2)
  exact ⟨Y x_b0y ok_P0 wok_P0, Y x_b1y ok_P1 wok_P1, Y x_b2y ok_P2 wok_P2, Y x_b3y ok_P3 wok_P3,
    Y x_b4y ok_P4 wok_P4, Y x_b5y ok_P5 wok_P5, S x_b0s ok_P0 wok_P0, S x_b1s ok_P1 wok_P1, S x_b2s ok_P2 wok_P2,
    S x_b7s ok_P7 wok_P7⟩

/-- The extra vertex of the `j = -1` fan, `1/8 ≤ q ≤ 1/4`. -/
theorem nB5 (h0 : 1 / 8 ≤ q) (h1 : q ≤ 1 / 4) : (Cn q 5).1 + (Cn q 5).2 ≤ (Cn q 6).1 + (Cn q 6).2 := by
  have := LN_sound x_b5s ok_P5 ok_P6 wok_P5 wok_P6 (by norm_num) (by norm_num) (by linarith)
    (by norm_num; linarith) (by norm_num; linarith) (by norm_num; linarith)
  rw [lvalP] at this
  have : lfun true (Cn q 5) ≤ lfun true (Cn q 6) := by push_cast at this; linarith
  simpa [lfun] using this

end Norm

/-! ## The unit intervals: increments, bounds on `q_n`, origins -/

noncomputable def dXn (n : ℕ) : ℝ := X0c * lam ^ n * (1 - lam)
noncomputable def dYn (n : ℕ) : ℝ := (1 - X0c) * mu ^ n * (1 - mu)

theorem lam_b : (0.5199 : ℝ) < lam ∧ lam < 0.52 := by
  have := tau_mem; unfold lam; constructor <;> nlinarith
theorem mu_b : (0.1768 : ℝ) < mu ∧ mu < 0.1769 := by
  have := tau_mem; unfold mu; constructor <;> nlinarith
theorem X0_b : (0.6889 : ℝ) < X0c ∧ X0c < 0.6890 := by
  have := tau_mem; unfold X0c
  have hp : (0:ℝ) < tau ^ 2 + 1 := by positivity
  constructor
  · rw [lt_div_iff₀ hp]; nlinarith
  · rw [div_lt_iff₀ hp]; nlinarith

theorem dXn_pos (n : ℕ) : 0 < dXn n := by
  have := lam_b; have := X0_b; unfold dXn
  have : 0 < lam ^ n := pow_pos (by linarith) n
  have h1 : 0 < 1 - lam := by linarith
  have h2 : 0 < X0c := by linarith
  exact mul_pos (mul_pos h2 this) h1
theorem dYn_pos (n : ℕ) : 0 < dYn n := by
  have := mu_b; have := X0_b; unfold dYn
  have : 0 < mu ^ n := pow_pos (by linarith) n
  have h1 : 0 < 1 - mu := by linarith
  have h2 : 0 < 1 - X0c := by linarith
  exact mul_pos (mul_pos h2 this) h1

theorem mu_pow_le (n : ℕ) : mu ^ n ≤ lam ^ n := by
  have := lam_b; have := mu_b
  exact pow_le_pow_left₀ (by linarith) (by linarith) n

theorem prodB : (0.17 : ℝ) < X0c * (1 - lam) * lam ∧ X0c * lam * (1 - lam) < 0.173 ∧
    (1 - X0c) * (1 - mu) * mu < 0.0454 ∧ (0.316 : ℝ) < 7 * ((1 - X0c) * mu * (1 - mu)) := by
  obtain ⟨l1, l2⟩ := lam_b; obtain ⟨m1, m2⟩ := mu_b; obtain ⟨x1, x2⟩ := X0_b
  have a1 : (0.6889 * 0.48 : ℝ) < X0c * (1 - lam) := by nlinarith
  have a2 : X0c * (1 - lam) < (0.6890 * 0.4801 : ℝ) := by nlinarith
  have b1 : (0.3110 * 0.1768 : ℝ) < (1 - X0c) * mu := by nlinarith
  have b2 : (1 - X0c) * (1 - mu) < (0.3111 * 0.8232 : ℝ) := by nlinarith
  refine ⟨by nlinarith, by nlinarith, by nlinarith, by nlinarith⟩

/-- `q_n ≤ 15/32`. -/
theorem qA (n : ℕ) : dYn n / (dXn n + dYn n) ≤ 15 / 32 := by
  have hx := dXn_pos n; have hy := dYn_pos n
  rw [div_le_iff₀ (by linarith)]
  have := lam_b; have := mu_b; have := X0_b; have hp := mu_pow_le n
  have hm : 0 ≤ mu ^ n := pow_nonneg (by linarith) n
  unfold dXn dYn
  have e1 : 17 * ((1 - X0c) * (1 - mu)) ≤ 15 * (X0c * (1 - lam)) := by nlinarith
  have e2 : 0 ≤ (1 - X0c) * (1 - mu) := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hp e2, mul_le_mul_of_nonneg_right e1 (le_trans hm hp)]

/-- `q_n ≤ 1/4` for `n ≥ 1`. -/
theorem qB (n : ℕ) (hn : 1 ≤ n) : dYn n / (dXn n + dYn n) ≤ 1 / 4 := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  have hx := dXn_pos (k + 1); have hy := dYn_pos (k + 1)
  rw [div_le_iff₀ (by linarith)]
  have := lam_b; have := mu_b; have := X0_b; have hp := mu_pow_le k
  have hm : 0 ≤ mu ^ k := pow_nonneg (by linarith) k
  unfold dXn dYn
  rw [pow_succ, pow_succ]
  have e1 : 3 * ((1 - X0c) * (1 - mu) * mu) ≤ X0c * (1 - lam) * lam := by have := prodB; linarith
  have e2 : 0 ≤ (1 - X0c) * (1 - mu) * mu := by
    have : 0 ≤ (1 - X0c) * (1 - mu) := by nlinarith
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hp e2, mul_le_mul_of_nonneg_right e1 (le_trans hm hp)]

/-- `q_1 ≥ 1/8`. -/
theorem qC : 1 / 8 ≤ dYn 1 / (dXn 1 + dYn 1) := by
  have hx := dXn_pos 1; have hy := dYn_pos 1
  rw [le_div_iff₀ (by linarith)]
  have := lam_b; have := mu_b; have := X0_b
  unfold dXn dYn
  simp only [pow_one]
  have := prodB; linarith

theorem qpos (n : ℕ) : 0 < dYn n / (dXn n + dYn n) := by
  have := dXn_pos n; have := dYn_pos n; positivity

/-! ## Transport to every unit interval, and the origins `S(-n-1)` -/

theorem cont_norm {dX dY : ℝ} (hc : 0 < dX + dY) (o : Pt) (i : Fin 8) :
    contY tau 1 dX dY o i = aff o (dX + dY) (Cn (dY / (dX + dY)) i) := by
  rw [← contY_aff, aff_zero]
  congr 1 <;> field_simp

theorem hex_norm {dX dY : ℝ} (hc : 0 < dX + dY) (o : Pt) (i : Fin 6) :
    hexY tau 1 dX dY o i = aff o (dX + dY) (Hn (dY / (dX + dY)) i) := by
  rw [← hexY_aff, aff_zero]
  congr 1 <;> field_simp

theorem aff_coneK {o p : Pt} {c : ℝ} (hc : 0 ≤ c) (h : p ∈ coneK (0, 0)) : aff o c p ∈ coneK o := by
  obtain ⟨h1, h2⟩ := h
  simp only [Prod.fst_zero, Prod.snd_zero, add_zero] at h1 h2
  refine ⟨?_, ?_⟩ <;> simp only [aff]
  · nlinarith [mul_nonneg hc h1]
  · nlinarith [mul_nonneg hc h2]

theorem aff_coneO {o p : Pt} {c : ℝ} (hc : 0 < c) (h : p ∈ coneO (0, 0)) : aff o c p ∈ coneO o := by
  obtain ⟨h1, h2⟩ := h
  simp only [Prod.fst_zero, Prod.snd_zero, add_zero] at h1 h2
  refine ⟨?_, ?_⟩ <;> simp only [aff]
  · nlinarith [mul_pos hc h1]
  · nlinarith [mul_pos hc h2]

theorem aff_le_y {o a b : Pt} {c : ℝ} (hc : 0 ≤ c) (h : a.2 ≤ b.2) : (aff o c a).2 ≤ (aff o c b).2 := by
  simp only [aff]; nlinarith [mul_le_mul_of_nonneg_left h hc]

theorem aff_le_s {o a b : Pt} {c : ℝ} (hc : 0 ≤ c) (h : a.1 + a.2 ≤ b.1 + b.2) :
    (aff o c a).1 + (aff o c a).2 ≤ (aff o c b).1 + (aff o c b).2 := by
  simp only [aff]; nlinarith [mul_le_mul_of_nonneg_left h hc]

theorem aff_out {C : Fin 8 → Pt} {o : Pt} {c : ℝ} (hc : 0 ≤ c) (F : OutFacts C) :
    OutFacts (fun i => aff o c (C i)) :=
  ⟨aff_le_y hc F.y0, aff_le_y hc F.y1, aff_le_y hc F.y2, aff_le_y hc F.y3, aff_le_y hc F.y4, aff_le_y hc F.y5,
    aff_le_s hc F.s0, aff_le_s hc F.s1, aff_le_s hc F.s2, aff_le_s hc F.s7⟩

/-- The container of `I_n` (origin `o`) as the image of the normalised one. -/
noncomputable abbrev Cg (n : ℕ) (o : Pt) : Fin 8 → Pt := contY tau 1 (dXn n) (dYn n) o

theorem Cg_eq (n : ℕ) (o : Pt) :
    Cg n o = fun i => aff o (dXn n + dYn n) (Cn (dYn n / (dXn n + dYn n)) i) := by
  funext i; exact cont_norm (by have := dXn_pos n; have := dYn_pos n; linarith) o i

/-- (a), every unit interval. -/
theorem gA (n : ℕ) (o : Pt) (i : Fin 8) : Cg n o i ∈ coneK o := by
  rw [Cg_eq]
  exact aff_coneK (by have := dXn_pos n; have := dYn_pos n; linarith) (nA (qpos n) (qA n) i)

/-- Root contacts, every unit interval. -/
theorem gC (n : ℕ) (o : Pt) (j : Fin 6) (hj : j = 0 ∨ j = 2 ∨ j = 4) :
    hexY tau 1 (dXn n) (dYn n) o j ∈ coneO o := by
  have hc : 0 < dXn n + dYn n := by have := dXn_pos n; have := dYn_pos n; linarith
  rw [hex_norm hc]
  exact aff_coneO hc (nC (qpos n) (qA n) j hj)

/-- (b) vertex facts, `n ≥ 1`. -/
theorem gB (n : ℕ) (hn : 1 ≤ n) (o : Pt) : OutFacts (Cg n o) := by
  rw [Cg_eq]
  exact aff_out (by have := dXn_pos n; have := dYn_pos n; linarith) (nB (qpos n) (qB n hn))

theorem gB5 (o : Pt) : (Cg 1 o 5).1 + (Cg 1 o 5).2 ≤ (Cg 1 o 6).1 + (Cg 1 o 6).2 := by
  rw [Cg_eq]
  exact aff_le_s (by have := dXn_pos 1; have := dYn_pos 1; linarith) (nB5 qC (qB 1 le_rfl))

theorem six (dX dY : ℝ) (o : Pt) : contY tau 1 dX dY o 6 = (o.1 + (dX + dY) / 2, o.2 + (dX - dY) / 2) := rfl

/-- `S(-n-1)`, starting from `S(-1) = o`. -/
noncomputable def oN (o : Pt) : ℕ → Pt
  | 0 => o
  | n + 1 => ((oN o n).1 - (dXn (n + 1) + dYn (n + 1)) / 2, (oN o n).2 - (dXn (n + 1) - dYn (n + 1)) / 2)

/-- `S(b)` of `I_(n+1)` is `S(a)` of `I_n`. -/
theorem oN_six (o : Pt) (n : ℕ) : Cg (n + 1) (oN o (n + 1)) 6 = oN o n := by
  show contY tau 1 (dXn (n + 1)) (dYn (n + 1)) (oN o (n + 1)) 6 = oN o n
  rw [six]; simp only [oN]; ext <;> simp only <;> ring

theorem dY_lt_dX (n : ℕ) : dYn n < dXn n := by
  have h := qA n; have hx := dXn_pos n; have hy := dYn_pos n
  rw [div_le_iff₀ (by linarith)] at h
  linarith

/-- (c) `S(-n-1) - S(-n-2) ∈ C`, hence the cones increase. -/
theorem coneO_step (o : Pt) (n : ℕ) : coneO (oN o n) ⊆ coneO (oN o (n + 1)) := by
  rintro x ⟨h1, h2⟩
  have a := dY_lt_dX (n + 1); have b := dXn_pos (n + 1)
  simp only [oN]
  exact ⟨by linarith, by linarith⟩

theorem coneO_mono (o : Pt) {n m : ℕ} (h : n ≤ m) : coneO (oN o n) ⊆ coneO (oN o m) := by
  induction m, h using Nat.le_induction with
  | base => exact le_rfl
  | succ m _ ih => exact ih.trans (coneO_step o m)

end SandpileL8.YCross
