import SandpileL8.YTest
import SandpileL8.YLemmaY

/-!
# Lemma Y (ii)/(iii): bridge from test instances to the geometric layer

Small lemmas used by the generated relation proofs (`YL/L*.lean`): sign conversions from test instances
(`0 ≤ t · cross4 …`) to line functionals `lf a b u x` (definitionally `u · cross4 a b a x`), the half-plane certificate
lemmas for the outer regions `E` and the wedge `W`, distinctness of line points from strict orientations, and the
fan-level assembly lemmas `child_subset`, `piece_subset`, `fans_disjoint`, `piece_fan_disjoint`.
-/

/-- Dyadic box bounds from a case split on `s`, `w` (used by the generated relation proofs). -/
macro "bx" : tactic => `(tactic| first | (norm_num <;> linarith) | linarith)

namespace SandpileL8.YSide

open SandpileL8.CertPilot (orient)
open SandpileL8.YTest (cross4)

theorem np_test {t u : ℤ} (htu : t = -u) {X : ℝ} (h : 0 ≤ (t : ℝ) * X) : (u : ℝ) * X ≤ 0 := by
  subst htu; push_cast at h; linarith

theorem lf_self_left (a b : Pt) (sg : ℝ) : lf a b sg a = 0 := by simp only [lf, orient]; ring
theorem lf_self_right (a b : Pt) (sg : ℝ) : lf a b sg b = 0 := by simp only [lf, orient]; ring
theorem lf_self_left_nn (a b : Pt) (sg : ℝ) : 0 ≤ lf a b sg a := (lf_self_left a b sg).symm.le
theorem lf_self_right_nn (a b : Pt) (sg : ℝ) : 0 ≤ lf a b sg b := (lf_self_right a b sg).symm.le
theorem lf_self_left_np (a b : Pt) (sg : ℝ) : lf a b sg a ≤ 0 := (lf_self_left a b sg).le
theorem lf_self_right_np (a b : Pt) (sg : ℝ) : lf a b sg b ≤ 0 := (lf_self_right a b sg).le

theorem cr_eq_cross4 (a b v p : Pt) : cr (b - a) (p - v) = cross4 a b v p := by
  simp only [cr, cross4, Prod.fst_sub, Prod.snd_sub]

/-- `lf_nonpos_E` with the recession-direction facts in the tests' `cross4` form. -/
theorem lf_nonpos_E' {v P1 P2 a b : Pt} {u : ℤ} (hD : 0 < orient v P1 P2)
    (hP1 : lf a b (u : ℝ) P1 ≤ 0) (hP2 : lf a b (u : ℝ) P2 ≤ 0)
    (hd1 : (u : ℝ) * cross4 a b v P1 ≤ 0) (hd2 : (u : ℝ) * cross4 a b v P2 ≤ 0) :
    ∀ x, EReg v P1 P2 x → lf a b (u : ℝ) x ≤ 0 :=
  lf_nonpos_E hD hP1 hP2 (by rwa [cr_eq_cross4]) (by rwa [cr_eq_cross4])

theorem lf_nonpos_W' {v P1 P2 a b : Pt} {u : ℤ} (hD : 0 < orient v P1 P2)
    (hv : lf a b (u : ℝ) v ≤ 0)
    (hd1 : (u : ℝ) * cross4 a b v P1 ≤ 0) (hd2 : (u : ℝ) * cross4 a b v P2 ≤ 0) :
    ∀ x, WReg v P1 P2 x → lf a b (u : ℝ) x ≤ 0 :=
  lf_nonpos_W hD hv (by rwa [cr_eq_cross4]) (by rwa [cr_eq_cross4])

/-! Half-plane certificates: the region lies on the closed nonpositive side of one of its own boundary lines. -/

theorem hpE1 (v P1 P2 : Pt) : ∀ x, EReg v P1 P2 x → lf v P1 ((-1 : ℤ) : ℝ) x ≤ 0 := by
  rintro x ⟨h, -, -⟩; simp only [lf]; push_cast; linarith
theorem hpE2 (v P1 P2 : Pt) : ∀ x, EReg v P1 P2 x → lf v P2 ((1 : ℤ) : ℝ) x ≤ 0 := by
  rintro x ⟨-, h, -⟩; simp only [lf, orient] at h ⊢; push_cast; linarith
theorem hpE3 (v P1 P2 : Pt) : ∀ x, EReg v P1 P2 x → lf P1 P2 ((1 : ℤ) : ℝ) x ≤ 0 := by
  rintro x ⟨-, -, h⟩; simp only [lf]; push_cast; linarith
theorem hpW1 (v P1 P2 : Pt) : ∀ x, WReg v P1 P2 x → lf v P1 ((-1 : ℤ) : ℝ) x ≤ 0 := by
  rintro x ⟨h, -⟩; simp only [lf]; push_cast; linarith
theorem hpW2 (v P1 P2 : Pt) : ∀ x, WReg v P1 P2 x → lf v P2 ((1 : ℤ) : ℝ) x ≤ 0 := by
  rintro x ⟨-, h⟩; simp only [lf, orient] at h ⊢; push_cast; linarith

/-! Distinct points from orientations. -/

theorem ne12 {a b c : Pt} (h : 0 < orient a b c) : a ≠ b := ne_of_orient_pos h
theorem ne23 {a b c : Pt} (h : 0 < orient a b c) : b ≠ c :=
  ne_of_orient_pos (z := a) (by simp only [orient] at h ⊢; linarith)
theorem ne31 {a b c : Pt} (h : 0 < orient a b c) : c ≠ a :=
  ne_of_orient_pos (z := b) (by simp only [orient] at h ⊢; linarith)
theorem ne13 {a b c : Pt} (h : 0 < orient a b c) : a ≠ c := (ne31 h).symm
theorem ne21 {a b c : Pt} (h : 0 < orient a b c) : b ≠ a := (ne12 h).symm
theorem ne32 {a b c : Pt} (h : 0 < orient a b c) : c ≠ b := (ne23 h).symm

theorem orient_swap_pos {a b c : Pt} (h' : 0 < ((-1 : ℤ) : ℝ) * cross4 a b a c) : 0 < orient a c b := by
  simp only [orient, cross4] at h' ⊢; push_cast at h'; linarith

theorem orient_of_test {a b c : Pt} (h' : 0 < ((1 : ℤ) : ℝ) * cross4 a b a c) : 0 < orient a b c := by
  simp only [orient, cross4] at h' ⊢; push_cast at h'; linarith

/-! Disjointness with the tests' signs. -/

theorem separated_of' {τ1 τ2 : List Pt} {a b : Pt} {t1 t2 : ℤ} (ht : t2 = -t1) (h1s : t1 = 1 ∨ t1 = -1) (hab : a ≠ b)
    (h1 : ∀ y ∈ τ1, 0 ≤ lf a b (t1 : ℝ) y) (h2 : ∀ y ∈ τ2, 0 ≤ lf a b (t2 : ℝ) y) :
    Separated (Hull τ1) (Hull τ2) := by
  have hsg : (t1 : ℝ) ≠ 0 := by rcases h1s with rfl | rfl <;> norm_num
  refine separated_of hsg hab h1 ?_
  intro y hy; have := h2 y hy; subst ht; push_cast at this; exact this

theorem separated_symm {S T : Set Pt} (h : Separated S T) : Separated T S := by
  obtain ⟨a, b, sg, hsg, hab, h1, h2⟩ := h
  refine ⟨a, b, -sg, neg_ne_zero.mpr hsg, hab, fun y hy => ?_, fun y hy => ?_⟩
  · have := h2 y hy; simp only [lf] at this ⊢; linarith
  · have := h1 y hy; simp only [lf] at this ⊢; linarith

/-! Fan-level assembly. -/

theorem InU_subset_Hull {v : Pt} {Vs : List Pt} {y : Pt} (h : InU v Vs y) :
    ∃ i, ∃ hi : i + 1 < Vs.length, y ∈ Hull [v, Vs[i]'(by omega), Vs[i + 1]'hi] := by
  obtain ⟨i, hi, hT⟩ := h
  exact ⟨i, hi, fanTri_subset_Hull (by simp) (by simp) (by simp) hT⟩

/-- A piece with witness triple, separated from all closed complement regions of a strictly positive fan `P`. -/
theorem piece_subset (vP : Pt) (VsP : List Pt) (m : ℕ) (hlen : VsP.length = m + 1)
    (hstep : ∀ i (h : i + 1 < VsP.length), 0 < orient vP (VsP[i]'(by omega)) (VsP[i + 1]'h))
    (hwrap : (0:ℝ) < orient vP (VsP[m]'(by omega)) (VsP[0]'(by omega)))
    (τ : List Pt) (c : Pt) (hc : c ∈ Hull τ)
    (hE : ∀ j (h : j + 1 < VsP.length), SepCert (Hull τ) c (EReg vP (VsP[j]'(by omega)) (VsP[j + 1]'h)))
    (hW : SepCert (Hull τ) c (WReg vP (VsP[m]'(by omega)) (VsP[0]'(by omega)))) :
    ∀ y ∈ Hull τ, InU vP VsP y :=
  subset_InU_of_certs vP VsP m hlen hstep hwrap (Hull τ) (convex_Hull τ) c hc hE hW

/-- **Child fan inside parent fan** from per-triangle certificates. -/
theorem child_subset (vP : Pt) (VsP : List Pt) (m : ℕ) (hlen : VsP.length = m + 1)
    (hstep : ∀ i (h : i + 1 < VsP.length), 0 < orient vP (VsP[i]'(by omega)) (VsP[i + 1]'h))
    (hwrap : (0:ℝ) < orient vP (VsP[m]'(by omega)) (VsP[0]'(by omega)))
    (vC : Pt) (VsC : List Pt)
    (hcert : ∀ i (hi : i + 1 < VsC.length),
      (∀ j (h : j + 1 < VsP.length), SepCert (Hull [vC, VsC[i]'(by omega), VsC[i + 1]'hi])
        (c3 vC (VsC[i]'(by omega)) (VsC[i + 1]'hi)) (EReg vP (VsP[j]'(by omega)) (VsP[j + 1]'h))) ∧
      SepCert (Hull [vC, VsC[i]'(by omega), VsC[i + 1]'hi]) (c3 vC (VsC[i]'(by omega)) (VsC[i + 1]'hi))
        (WReg vP (VsP[m]'(by omega)) (VsP[0]'(by omega)))) :
    ∀ y, InU vC VsC y → InU vP VsP y := by
  intro y hy
  obtain ⟨i, hi, hH⟩ := InU_subset_Hull hy
  exact piece_subset vP VsP m hlen hstep hwrap _ _ (c3_mem_Hull (by simp) (by simp) (by simp))
    (hcert i hi).1 (hcert i hi).2 y hH

/-- Interiors of two fans are disjoint if their triangles are pairwise separated. -/
theorem fans_disjoint (vA : Pt) (VsA : List Pt) (vB : Pt) (VsB : List Pt)
    (h : ∀ i (hi : i + 1 < VsA.length) j (hj : j + 1 < VsB.length),
      Separated (Hull [vA, VsA[i]'(by omega), VsA[i + 1]'hi]) (Hull [vB, VsB[j]'(by omega), VsB[j + 1]'hj])) :
    interior {y | InU vA VsA y} ∩ interior {y | InU vB VsB y} = ∅ := by
  let A : Fin (VsA.length - 1) → Set Pt := fun i => Hull [vA, VsA[i.1]'(by omega), VsA[i.1 + 1]'(by omega)]
  let B : Fin (VsB.length - 1) → Set Pt := fun j => Hull [vB, VsB[j.1]'(by omega), VsB[j.1 + 1]'(by omega)]
  have hA : {y | InU vA VsA y} ⊆ ⋃ i, A i := by
    intro y hy; obtain ⟨i, hi, hH⟩ := InU_subset_Hull hy
    exact Set.mem_iUnion.mpr ⟨⟨i, by omega⟩, hH⟩
  have hB : {y | InU vB VsB y} ⊆ ⋃ j, B j := by
    intro y hy; obtain ⟨j, hj, hH⟩ := InU_subset_Hull hy
    exact Set.mem_iUnion.mpr ⟨⟨j, by omega⟩, hH⟩
  have := interior_inter_empty_of_sep A B (fun i j => h i.1 (by omega) j.1 (by omega))
  exact Set.subset_eq_empty (Set.inter_subset_inter (interior_mono hA) (interior_mono hB)) this

/-- Interior of a single piece and of a fan are disjoint if the piece is separated from every fan triangle. -/
theorem piece_fan_disjoint (τ : List Pt) (vB : Pt) (VsB : List Pt)
    (h : ∀ j (hj : j + 1 < VsB.length), Separated (Hull τ) (Hull [vB, VsB[j]'(by omega), VsB[j + 1]'hj])) :
    interior (Hull τ) ∩ interior {y | InU vB VsB y} = ∅ := by
  let A : Unit → Set Pt := fun _ => Hull τ
  let B : Fin (VsB.length - 1) → Set Pt := fun j => Hull [vB, VsB[j.1]'(by omega), VsB[j.1 + 1]'(by omega)]
  have hA : Hull τ ⊆ ⋃ i, A i := fun y hy => Set.mem_iUnion.mpr ⟨(), hy⟩
  have hB : {y | InU vB VsB y} ⊆ ⋃ j, B j := by
    intro y hy; obtain ⟨j, hj, hH⟩ := InU_subset_Hull hy
    exact Set.mem_iUnion.mpr ⟨⟨j, by omega⟩, hH⟩
  have := interior_inter_empty_of_sep A B (fun _ j => h j.1 (by omega))
  exact Set.subset_eq_empty (Set.inter_subset_inter (interior_mono hA) (interior_mono hB)) this

end SandpileL8.YSide
