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
  set D := orient v a b
  refine ⟨orient a b x / D, orient b v x / D, orient v a x / D, by positivity, by positivity, by positivity, ?_, ?_⟩
  · rw [orient_sum v a b x] at hD ⊢
    field_simp
    ring
  · have hD' : D ≠ 0 := hD.ne'
    simp only [D, orient] at hD' ⊢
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
    exact ((isOpen_lt continuous_const c1).inter (isOpen_lt continuous_const c2)).inter (isOpen_lt continuous_const c3)
  have hsub : O ⊆ {y | InU v Vs y} := by
    intro y ⟨g1, g2, g3⟩
    have hD : 0 < orient v a b := by rw [orient_sum v a b y]; linarith
    exact ⟨i, hi, fanTri_of_orient g1.le g2.le g3.le hD⟩
  exact interior_maximal hsub hO ⟨h1, h2, h3⟩

end SandpileL8.YSide
