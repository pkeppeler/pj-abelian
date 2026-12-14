import SandpileL8.YCrossTree

/-!
# L8: fill-level disjointness on the Y side, from the fill reduction (hypothesis)

The fill reduction (L11 NOTES 3.8, L10 8 / LPS Thm 7.1): the fill `F` of a node lies in its hexagon `Z` and meets
`∂Z` only at the node's three contacts `z_ab, z_am, z_mb`. This is a statement about LPS's fills, not about the
objects here, and is taken as the hypothesis `FillRed`. From it, `yAll_fills` (interior-disjoint hexagons) and the
fact that every contact is in the closure of its hexagon's interior (`contact_closure`, from `Λ_Y ≠ 0` at real
nodes), `fill_level`: fills of distinct nodes of all unit intervals meet only at points that are contacts of both.
With (II) (`yAll_II`) such a point is a single shared contact.
-/

namespace SandpileL8.YT

open SandpileL8.Checker SandpileL8.YTest SandpileL8.YPoints SandpileL8.YSide SandpileL8.YCross
open SandpileL8.CertPilot (orient)

theorem rho_pow_ne_one (j : ℤ) : rho0 * tau ^ (2 * j) ≠ 1 := by
  obtain ⟨h1, h2, h3⟩ := rho0_mem
  have ht := one_lt_tau
  intro e
  rcases le_or_gt j 0 with hj | hj
  · have : tau ^ (2 * j) ≤ 1 := zpow_le_one_of_nonpos₀ ht.le (by omega)
    have hp : 0 < tau ^ (2 * j) := zpow_pos (by linarith) _
    nlinarith
  · have : tau ^ (2 : ℤ) ≤ tau ^ (2 * j) := zpow_le_zpow_right₀ ht.le (by omega)
    have e2 : tau ^ (2 : ℤ) = tau ^ 2 := by norm_cast
    rw [e2] at this
    nlinarith

theorem scY_ne {r x y : ℝ} (hr : 0 < r) (hx : 0 < x) (j : ℤ) (hQ : Qf tau r (y / x) = rho0 * tau ^ (2 * j)) :
    scY tau r x y ≠ 0 := by
  have ht := one_lt_tau
  have hl := (lam_ratio (t := tau) (r := r) (dX := x) (dY := y) hx.ne' (by positivity)).1
  rw [hQ] at hl
  have hlam : lamY tau r x y ≠ 0 := by
    rw [hl]
    have := rho_pow_ne_one j
    have : 1 - rho0 * tau ^ (2 * j) ≠ 0 := fun h => this (by linarith)
    positivity
  have hc : 0 < cT tau r := by unfold cT D2; positivity
  unfold scY
  exact mul_ne_zero hc.ne' hlam

/-- The contact triangle `(z_ab, z_mb, z_am)` of a node is strictly positively oriented. -/
theorem contact_orient {r x y : ℝ} (o : Pt) (hr : 0 < r) (hs : scY tau r x y ≠ 0) :
    0 < orient (hexY tau r x y o 0) (hexY tau r x y o 4) (hexY tau r x y o 2) := by
  have e : orient (hexY tau r x y o 0) (hexY tau r x y o 4) (hexY tau r x y o 2) =
      scY tau r x y ^ 2 * (4 * r ^ 2 + 4 * r + 4) := by
    simp only [orient, hexY]
    simp only [Fin.isValue, Matrix.cons_val, Matrix.cons_val_zero]
    ring
  rw [e]
  have : 0 < scY tau r x y ^ 2 := by positivity
  positivity

theorem fanTri_convexHull {v a b x : Pt} {S : Set Pt} (hv : v ∈ S) (ha : a ∈ S) (hb : b ∈ S) (h : FanTri v a b x) :
    x ∈ convexHull ℝ S := by
  obtain ⟨α, β, γ, hα, hβ, hγ, hs, rfl⟩ := h
  have hc := convex_convexHull ℝ S
  have hv' := subset_convexHull ℝ S hv
  have ha' := subset_convexHull ℝ S ha
  have hb' := subset_convexHull ℝ S hb
  have := hc.sum_mem (t := Finset.univ) (w := ![α, β, γ]) (z := ![v, a, b])
    (by intro i _; fin_cases i <;> simp [hα, hβ, hγ]) (by simp [Fin.sum_univ_three, hs])
    (by intro i _; fin_cases i <;> simp [hv', ha', hb'])
  convert this using 1
  simp [Fin.sum_univ_three]
  ext <;> simp

/-- Each contact vertex (0, 2, 4) of a real node's hexagon is in the closure of the hexagon's interior. -/
theorem contact_closure {r x y : ℝ} (o : Pt) (hr : 0 < r) (hs : scY tau r x y ≠ 0) (i : Fin 6)
    (hi : i = 0 ∨ i = 2 ∨ i = 4) :
    hexY tau r x y o i ∈ closure (interior (convexHull ℝ (Set.range (hexY tau r x y o)))) := by
  set H := hexY tau r x y o
  have hpos := contact_orient o hr hs
  have hU := InU_subset_closure_interior (H 0) [H 4, H 2] (by
    intro j hj; simp only [List.length_cons, List.length_nil] at hj
    have : j = 0 := by omega
    subst this; simpa using hpos)
  have hsub : {z | InU (H 0) [H 4, H 2] z} ⊆ convexHull ℝ (Set.range H) := by
    rintro z ⟨j, hj, hT⟩
    simp only [List.length_cons, List.length_nil] at hj
    have : j = 0 := by omega
    subst this
    exact fanTri_convexHull ⟨0, rfl⟩ ⟨4, rfl⟩ ⟨2, rfl⟩ (by simpa using hT)
  have mem : H i ∈ {z | InU (H 0) [H 4, H 2] z} := by
    refine ⟨0, by simp, ?_⟩
    simp only [List.getElem_cons_zero, List.getElem_cons_succ]
    rcases hi with rfl | rfl | rfl
    · exact ⟨1, 0, 0, by norm_num, by norm_num, by norm_num, by norm_num, by ext <;> simp⟩
    · exact ⟨0, 0, 1, by norm_num, by norm_num, by norm_num, by norm_num, by ext <;> simp⟩
    · exact ⟨0, 1, 0, by norm_num, by norm_num, by norm_num, by norm_num, by ext <;> simp⟩
  exact closure_mono (interior_mono hsub) (hU mem)

/-- The three contacts of node `p`. -/
def contacts (rt : ℝ × ℝ × ℝ × Pt) (p : List Bool) : Set Pt :=
  {zcY rt p, zcY rt (p ++ [false]), zcY rt (p ++ [true])}

theorem contacts_closure {rt : ℝ × ℝ × ℝ × Pt} {j0 : ℤ} (h : RealRoot rt j0) (p : List Bool) :
    contacts rt p ⊆ closure (interior (ZY rt p)) := by
  obtain ⟨hr, hx, hy, hQ⟩ := node_real h p
  have hs := scY_ne hr hx _ hQ
  intro z hz
  simp only [contacts, Set.mem_insert_iff, Set.mem_singleton_iff] at hz
  rcases hz with rfl | rfl | rfl
  · exact contact_closure _ hr hs 0 (by simp)
  · rw [zc_L h]; exact contact_closure _ hr hs 2 (by simp)
  · rw [zc_R h]; exact contact_closure _ hr hs 4 (by simp)

theorem isClosed_ZY (rt : ℝ × ℝ × ℝ × Pt) (p : List Bool) : IsClosed (ZY rt p) :=
  (Set.finite_range _).isCompact_convexHull.isClosed

/-- **The fill reduction** (hypothesis, LPS): every fill lies in its hexagon and meets the hexagon's boundary only at
the node's three contacts. -/
def FillRed (o : Pt) (F : ℕ → List Bool → Set Pt) : Prop :=
  ∀ n p, F n p ⊆ ZY (rootN o n) p ∧ F n p ∩ frontier (ZY (rootN o n) p) ⊆ contacts (rootN o n) p

theorem not_interior_of_meet {o : Pt} {F : ℕ → List Bool → Set Pt} (hF : FillRed o F) {n m : ℕ} {p p' : List Bool}
    (h : (n, p) ≠ (m, p')) {x : Pt} (hx' : x ∈ F m p') : x ∉ interior (ZY (rootN o n) p) := by
  intro hi
  have hZ := (hF m p').1 hx'
  have hd := yAll_fills o n m p p' h
  by_cases hi' : x ∈ interior (ZY (rootN o m) p')
  · have : x ∈ interior (ZY (rootN o n) p) ∩ interior (ZY (rootN o m) p') := ⟨hi, hi'⟩
    rw [hd] at this; exact this
  · have hfr : x ∈ frontier (ZY (rootN o m) p') := by
      rw [frontier, (isClosed_ZY _ _).closure_eq]; exact ⟨hZ, hi'⟩
    have hc := contacts_closure (rootN_real o m) p' ((hF m p').2 ⟨hx', hfr⟩)
    obtain ⟨z, hz1, hz2⟩ := mem_closure_iff.1 hc _ isOpen_interior hi
    have : z ∈ interior (ZY (rootN o n) p) ∩ interior (ZY (rootN o m) p') := ⟨hz1, hz2⟩
    rw [hd] at this; exact this

/-- **Fill-level (1a)/(1b), Y side, all unit intervals `n ≥ 0`** (given the fill reduction): the fills of distinct
nodes meet only at points that are contacts of both nodes. -/
theorem fill_level {o : Pt} {F : ℕ → List Bool → Set Pt} (hF : FillRed o F) {n m : ℕ} {p p' : List Bool}
    (h : (n, p) ≠ (m, p')) : F n p ∩ F m p' ⊆ contacts (rootN o n) p ∩ contacts (rootN o m) p' := by
  rintro x ⟨hx, hx'⟩
  have n1 := not_interior_of_meet hF h hx'
  have n2 := not_interior_of_meet hF (Ne.symm h) hx
  have f1 : x ∈ frontier (ZY (rootN o n) p) := by
    rw [frontier, (isClosed_ZY _ _).closure_eq]; exact ⟨(hF n p).1 hx, n1⟩
  have f2 : x ∈ frontier (ZY (rootN o m) p') := by
    rw [frontier, (isClosed_ZY _ _).closure_eq]; exact ⟨(hF m p').1 hx', n2⟩
  exact ⟨(hF n p).2 ⟨hx, f1⟩, (hF m p').2 ⟨hx', f2⟩⟩

end SandpileL8.YT
