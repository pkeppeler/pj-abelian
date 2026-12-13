import SandpileL8.YSide

/-!
# Geometric inference lemmas for the Y-side certificates

* `fanTri_of_orient`: three positive orientations put `x` in the convex hull `FanTri v a b` (barycentric coordinates).
* `strictIn_of_tri`: `x` strictly inside one fan triangle is in the interior of `U` (S3, "one triangle" certificates).
* `not_InU_of_line` (in `YSide.lean`): a separating line (S1, S2, S4, "line" certificates).
-/

namespace SandpileL8.YSide

open SandpileL8.CertPilot (orient)

theorem orient_sum (v a b x : Pt) : orient v a b = orient v a x + orient a b x + orient b v x := by
  simp only [orient]; ring

theorem fanTri_of_orient {v a b x : Pt} (h1 : 0 ≤ orient v a x) (h2 : 0 ≤ orient a b x) (h3 : 0 ≤ orient b v x)
    (hD : 0 < orient v a b) : FanTri v a b x := by
  have hs := orient_sum v a b x
  have hD' : orient v a b ≠ 0 := hD.ne'
  refine ⟨orient a b x / orient v a b, orient b v x / orient v a b, orient v a x / orient v a b,
    by positivity, by positivity, by positivity, ?_, ?_⟩
  · rw [div_add_div_same, div_add_div_same, div_eq_one_iff_eq hD', hs]; ring
  · simp only [orient] at hD' ⊢
    ext <;> field_simp <;> ring

theorem strictIn_of_tri {v : Pt} {Vs : List Pt} {i : ℕ} (hi : i + 1 < Vs.length) {x : Pt}
    (h1 : 0 < orient v (Vs[i]'(by omega)) x) (h2 : 0 < orient (Vs[i]'(by omega)) (Vs[i + 1]'hi) x)
    (h3 : 0 < orient (Vs[i + 1]'hi) v x) : StrictIn v Vs x := by
  set a := Vs[i]'(by omega)
  set b := Vs[i + 1]'hi
  let O : Set Pt := {y | 0 < orient v a y ∧ 0 < orient a b y ∧ 0 < orient b v y}
  have hO : IsOpen O := by
    have c1 : Continuous (fun y : Pt => orient v a y) := by unfold orient; fun_prop
    have c2 : Continuous (fun y : Pt => orient a b y) := by unfold orient; fun_prop
    have c3 : Continuous (fun y : Pt => orient b v y) := by unfold orient; fun_prop
    have k : Continuous (fun _ : Pt => (0 : ℝ)) := continuous_const
    have := ((isOpen_lt k c1).inter (isOpen_lt k c2)).inter (isOpen_lt k c3)
    convert this using 1
    ext y; simp [O, and_assoc]
  have hsub : O ⊆ {y | InU v Vs y} := by
    intro y ⟨g1, g2, g3⟩
    have hD : 0 < orient v a b := by rw [orient_sum v a b y]; linarith
    exact ⟨i, hi, fanTri_of_orient g1.le g2.le g3.le hD⟩
  exact interior_maximal hsub hO ⟨h1, h2, h3⟩

/-- **Two adjacent fan triangles across their diagonal** (S3 "two triangles" certificates): `x` strictly inside the
angle `(V_i, V_(i+2))` at `v` and strictly inside both outer edges is in the interior of `U`. (Case split on the side of
the diagonal `v V_(i+1)`; the script's extra test `orient(v, V_i, V_(i+2)) ≥ 0` is not needed.) -/
theorem strictIn_of_two {v : Pt} {Vs : List Pt} {i : ℕ} (hi : i + 2 < Vs.length) {x : Pt}
    (h1 : 0 < orient v (Vs[i]'(by omega)) x) (h2 : orient v (Vs[i + 2]'hi) x < 0)
    (h3 : 0 < orient (Vs[i]'(by omega)) (Vs[i + 1]'(by omega)) x)
    (h4 : 0 < orient (Vs[i + 1]'(by omega)) (Vs[i + 2]'hi) x) : StrictIn v Vs x := by
  set a := Vs[i]'(by omega)
  set b := Vs[i + 1]'(by omega)
  set c := Vs[i + 2]'hi
  let O : Set Pt := {y | 0 < orient v a y ∧ orient v c y < 0 ∧ 0 < orient a b y ∧ 0 < orient b c y}
  have hO : IsOpen O := by
    have k : Continuous (fun _ : Pt => (0 : ℝ)) := continuous_const
    have c1 : Continuous (fun y : Pt => orient v a y) := by unfold orient; fun_prop
    have c2 : Continuous (fun y : Pt => orient v c y) := by unfold orient; fun_prop
    have c3 : Continuous (fun y : Pt => orient a b y) := by unfold orient; fun_prop
    have c4 : Continuous (fun y : Pt => orient b c y) := by unfold orient; fun_prop
    have := (((isOpen_lt k c1).inter (isOpen_lt c2 k)).inter (isOpen_lt k c3)).inter (isOpen_lt k c4)
    convert this using 1
    ext y; simp [O, and_assoc]
  have hsub : O ⊆ {y | InU v Vs y} := by
    intro y ⟨g1, g2, g3, g4⟩
    rcases le_or_gt (orient v b y) 0 with g | g
    · have hb : 0 ≤ orient b v y := by simp only [orient] at g ⊢; linarith
      have hD : 0 < orient v a b := by rw [orient_sum v a b y]; linarith
      exact ⟨i, by omega, fanTri_of_orient g1.le g3.le hb hD⟩
    · have hc : 0 ≤ orient c v y := by simp only [orient] at g2 ⊢; linarith
      have hD : 0 < orient v b c := by rw [orient_sum v b c y]; linarith
      exact ⟨i + 1, hi, fanTri_of_orient g.le g4.le hc hD⟩
  exact interior_maximal hsub hO ⟨h1, h2, h3, h4⟩

/-- **Half-plane avoidance**: a point strictly beyond one edge of a nonnegatively oriented triangle is not in it. -/
theorem not_fanTri_of_edge {v a b x : Pt} (hD : 0 ≤ orient v a b)
    (h : orient v a x < 0 ∨ orient a b x < 0 ∨ orient b v x < 0) : ¬ FanTri v a b x := by
  rintro ⟨α, β, γ, hα, hβ, hγ, hs, rfl⟩
  have e1 : orient a b v = orient v a b := by simp only [orient]; ring
  have e2 : orient b v a = orient v a b := by simp only [orient]; ring
  have hα' : α = 1 - β - γ := by linarith
  subst hα'
  rcases h with h | h | h <;> simp only [orient] at h hD e1 e2 <;> nlinarith [mul_nonneg hγ hD, mul_nonneg hβ hD,
    mul_nonneg (by linarith : (0:ℝ) ≤ 1 - β - γ) hD]

/-- **Outside by per-triangle avoidance** (no winding argument): every fan triangle is nonnegatively oriented and the
point is strictly beyond one of its edges. -/
theorem not_InU_of_avoid {v x : Pt} {Vs : List Pt}
    (h : ∀ i (hi : i + 1 < Vs.length), 0 ≤ orient v (Vs[i]'(by omega)) (Vs[i + 1]'hi) ∧
      (orient v (Vs[i]'(by omega)) x < 0 ∨ orient (Vs[i]'(by omega)) (Vs[i + 1]'hi) x < 0 ∨
        orient (Vs[i + 1]'hi) v x < 0)) : ¬ InU v Vs x := by
  rintro ⟨i, hi, hT⟩
  exact not_fanTri_of_edge (h i hi).1 (h i hi).2 hT

end SandpileL8.YSide
