import SandpileL8.YLemmaY

/-!
# Affine covariance of the Y-side objects

Every Y-side object of a node `(r, c·a, c·b, aff o c o')` is the image of the node `(r, a, b, o')` under
`aff o c : x ↦ o + c x`, because all objects are linear in the increments and translate with the origin.
The geometric predicates (`orient` up to `c²`, `FanTri`, `InU`, interiors, convex hulls) are invariant under
`aff o c` for `c ≠ 0`. This lets the per-node results `YStrict`/`LemmaY` (stated at `o = 0`, `dX + dY = 1`) be used
at every tree node.
-/

namespace SandpileL8.YSide

open SandpileL8.CertPilot (orient)

/-- `x ↦ o + c x`. -/
def aff (o : Pt) (c : ℝ) (x : Pt) : Pt := (o.1 + c * x.1, o.2 + c * x.2)

theorem aff_zero (o : Pt) (c : ℝ) : aff o c (0, 0) = o := by simp [aff]

theorem zY_aff (t r a b c : ℝ) (o o' : Pt) : zY t r (c * a) (c * b) (aff o c o') = aff o c (zY t r a b o') := by
  simp only [zY, aff]; ext <;> simp only <;> ring

theorem scY_mul (t r a b c : ℝ) : scY t r (c * a) (c * b) = c * scY t r a b := by
  simp only [scY, lamY]; ring

theorem hexY_aff (t r a b c : ℝ) (o o' : Pt) (i : Fin 6) :
    hexY t r (c * a) (c * b) (aff o c o') i = aff o c (hexY t r a b o' i) := by
  simp only [hexY, scY_mul, zY_aff]; simp only [aff]; ext <;> simp only <;> ring

theorem contY_aff (t r a b c : ℝ) (o o' : Pt) (i : Fin 8) :
    contY t r (c * a) (c * b) (aff o c o') i = aff o c (contY t r a b o' i) := by
  have h1 : ∀ j, (hexY t r (c * a) (c * b) (o.1 + c * o'.1, o.2 + c * o'.2) j).1 = o.1 + c * (hexY t r a b o' j).1 :=
    fun j => by have := hexY_aff t r a b c o o' j; simp only [aff] at this; rw [this]
  have h2 : ∀ j, (hexY t r (c * a) (c * b) (o.1 + c * o'.1, o.2 + c * o'.2) j).2 = o.2 + c * (hexY t r a b o' j).2 :=
    fun j => by have := hexY_aff t r a b c o o' j; simp only [aff] at this; rw [this]
  simp only [contY, aff]
  fin_cases i <;> simp only [Fin.isValue, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Fin.mk_one, Fin.reduceFinMk] <;> ext <;> simp only [h1, h2] <;> ring

theorem Sm_aff (t r a b c : ℝ) (o o' : Pt) : Sm t r (c * a) (c * b) (aff o c o') = aff o c (Sm t r a b o') := by
  simp only [Sm, aff]; ext <;> simp only <;> ring

theorem orient_aff (o : Pt) (c : ℝ) (a b x : Pt) :
    orient (aff o c a) (aff o c b) (aff o c x) = c ^ 2 * orient a b x := by
  simp only [orient, aff]; ring

theorem polyOf_map (C : Fin 8 → Pt) (f : Pt → Pt) (d : Option ℕ) : polyOf (fun i => f (C i)) d = (polyOf C d).map f := by
  cases d with
  | none => simp [polyOf, List.map_ofFn]
  | some k => simp only [polyOf, ← List.eraseIdx_map, List.map_ofFn]; rfl

theorem fanOf_map (L : List Pt) (f : Pt → Pt) (k : ℕ) (hk : k < L.length) :
    fanOf (L.map f) k = (f (fanOf L k).1, (fanOf L k).2.map f) := by
  simp only [fanOf]
  rw [List.getD_eq_getElem _ _ (by simpa using hk), List.getD_eq_getElem _ _ hk]
  simp [List.map_dropLast, List.map_rotate]

theorem fanTri_aff {o : Pt} {c : ℝ} (hc : c ≠ 0) (v a b x : Pt) :
    FanTri (aff o c v) (aff o c a) (aff o c b) (aff o c x) ↔ FanTri v a b x := by
  constructor
  · rintro ⟨α, β, γ, hα, hβ, hγ, hs, h⟩
    refine ⟨α, β, γ, hα, hβ, hγ, hs, ?_⟩
    simp only [aff, Prod.mk.injEq] at h
    have e : α = 1 - β - γ := by linarith
    subst e
    obtain ⟨h1, h2⟩ := h
    ext
    · apply mul_left_cancel₀ hc; simp only; linear_combination h1
    · apply mul_left_cancel₀ hc; simp only; linear_combination h2
  · rintro ⟨α, β, γ, hα, hβ, hγ, hs, rfl⟩
    refine ⟨α, β, γ, hα, hβ, hγ, hs, ?_⟩
    have e : α = 1 - β - γ := by linarith
    subst e
    simp only [aff]; ext <;> simp only <;> ring

theorem InU_aff {o : Pt} {c : ℝ} (hc : c ≠ 0) (v : Pt) (Vs : List Pt) (x : Pt) :
    InU (aff o c v) (Vs.map (aff o c)) (aff o c x) ↔ InU v Vs x := by
  constructor
  · rintro ⟨i, hi, hT⟩
    simp only [List.getElem_map, List.length_map] at hi hT
    exact ⟨i, hi, (fanTri_aff hc _ _ _ _).1 hT⟩
  · rintro ⟨i, hi, hT⟩
    refine ⟨i, by simpa using hi, ?_⟩
    simp only [List.getElem_map]
    exact (fanTri_aff hc _ _ _ _).2 hT

/-- `aff o c` as a homeomorphism of the plane (`c ≠ 0`). -/
noncomputable def affH (o : Pt) {c : ℝ} (hc : c ≠ 0) : Pt ≃ₜ Pt where
  toFun := aff o c
  invFun := fun y => ((y.1 - o.1) / c, (y.2 - o.2) / c)
  left_inv := fun x => by simp only [aff]; ext <;> field_simp
  right_inv := fun y => by simp only [aff]; ext <;> field_simp
  continuous_toFun := by unfold aff; fun_prop
  continuous_invFun := by fun_prop

theorem aff_surj {o : Pt} {c : ℝ} (hc : c ≠ 0) (y : Pt) : ∃ x, aff o c x = y := (affH o hc).surjective y

theorem InU_set_aff {o : Pt} {c : ℝ} (hc : c ≠ 0) (v : Pt) (Vs : List Pt) :
    {y | InU (aff o c v) (Vs.map (aff o c)) y} = aff o c '' {y | InU v Vs y} := by
  ext y
  obtain ⟨x, rfl⟩ := aff_surj (o := o) hc y
  simp only [Set.mem_setOf_eq, Set.mem_image]
  constructor
  · intro h; exact ⟨x, (InU_aff hc v Vs x).1 h, rfl⟩
  · rintro ⟨x', hx', e⟩
    have : x' = x := (affH o hc).injective e
    subst this; exact (InU_aff hc v Vs x').2 hx'

theorem interior_image_aff {o : Pt} {c : ℝ} (hc : c ≠ 0) (S : Set Pt) :
    interior (aff o c '' S) = aff o c '' interior S :=
  ((affH o hc).image_interior S).symm

theorem StrictIn_aff {o : Pt} {c : ℝ} (hc : c ≠ 0) (v : Pt) (Vs : List Pt) (x : Pt) :
    StrictIn (aff o c v) (Vs.map (aff o c)) (aff o c x) ↔ StrictIn v Vs x := by
  unfold StrictIn
  rw [InU_set_aff hc, interior_image_aff hc]
  exact (affH o hc).injective.mem_set_image

/-- `aff o c` as an affine map. -/
noncomputable def affA (o : Pt) (c : ℝ) : Pt →ᵃ[ℝ] Pt where
  toFun := aff o c
  linear := c • LinearMap.id
  map_vadd' := fun p v => by
    simp only [aff, vadd_eq_add, LinearMap.smul_apply, LinearMap.id_coe, id_eq, Prod.fst_add, Prod.snd_add,
      Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ext <;> simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;> ring

theorem convexHull_range_aff (o : Pt) (c : ℝ) {n : ℕ} (P : Fin n → Pt) :
    convexHull ℝ (Set.range (fun i => aff o c (P i))) = aff o c '' convexHull ℝ (Set.range P) := by
  have h := AffineMap.image_convexHull (affA o c) (Set.range P)
  have e : ⇑(affA o c) = aff o c := rfl
  rw [e, ← Set.range_comp] at h
  exact h.symm

theorem contL_aff (t r a b c : ℝ) (o o' : Pt) :
    contL t r (c * a) (c * b) (aff o c o') = fun i => aff o c (contL t r a b o' i) := by
  funext i; simp only [contL]; rw [mul_left_comm, mul_left_comm (sY r t), contY_aff]

theorem contR_aff (t r a b c : ℝ) (o o' : Pt) :
    contR t r (c * a) (c * b) (aff o c o') = fun i => aff o c (contR t r a b o' i) := by
  funext i; simp only [contR]; rw [Sm_aff, mul_left_comm, mul_left_comm (1 - sY r t), contY_aff]

theorem contY_aff_fun (t r a b c : ℝ) (o o' : Pt) :
    contY t r (c * a) (c * b) (aff o c o') = fun i => aff o c (contY t r a b o' i) := by
  funext i; exact contY_aff t r a b c o o' i

theorem hexY_aff_fun (t r a b c : ℝ) (o o' : Pt) :
    hexY t r (c * a) (c * b) (aff o c o') = fun i => aff o c (hexY t r a b o' i) := by
  funext i; exact hexY_aff t r a b c o o' i

theorem hexL_aff (t r a b c : ℝ) (o o' : Pt) (i : Fin 6) :
    hexL t r (c * a) (c * b) (aff o c o') i = aff o c (hexL t r a b o' i) := by
  simp only [hexL]; rw [mul_left_comm, mul_left_comm (sY r t), hexY_aff]

theorem hexR_aff (t r a b c : ℝ) (o o' : Pt) (i : Fin 6) :
    hexR t r (c * a) (c * b) (aff o c o') i = aff o c (hexR t r a b o' i) := by
  simp only [hexR]; rw [Sm_aff, mul_left_comm, mul_left_comm (1 - sY r t), hexY_aff]

theorem closure_interior_image_aff {o : Pt} {c : ℝ} (hc : c ≠ 0) (S : Set Pt) :
    closure (interior (aff o c '' S)) = aff o c '' closure (interior S) := by
  rw [interior_image_aff hc]; exact ((affH o hc).image_closure _).symm

theorem orient_interp (p q y c : Pt) (ε : ℝ) :
    orient p q (y + ε • (c - y)) = (1 - ε) * orient p q y + ε * orient p q c := by
  simp only [orient, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, Prod.fst_sub, Prod.snd_sub,
    smul_eq_mul]; ring

/-- A strictly positive fan union is the closure of its interior. -/
theorem InU_subset_closure_interior (v : Pt) (Vs : List Pt)
    (hstep : ∀ i (h : i + 1 < Vs.length), 0 < orient v (Vs[i]'(by omega)) (Vs[i + 1]'h)) :
    {y | InU v Vs y} ⊆ closure (interior {y | InU v Vs y}) := by
  rintro y ⟨i, hi, hT⟩
  set a := Vs[i]'(by omega)
  set b := Vs[i + 1]'hi
  have hD := hstep i hi
  obtain ⟨h1, h2, h3⟩ := (fanTri_iff hD).1 hT
  let O : Set Pt := {z | 0 < orient v a z ∧ 0 < orient a b z ∧ 0 < orient b v z}
  have hO : IsOpen O := by
    have k : Continuous (fun _ : Pt => (0 : ℝ)) := continuous_const
    have := ((isOpen_lt k (continuous_orient v a)).inter (isOpen_lt k (continuous_orient a b))).inter
      (isOpen_lt k (continuous_orient b v))
    convert this using 1
    ext z; simp [O, and_assoc]
  have hsub : O ⊆ {z | InU v Vs z} := fun z ⟨g1, g2, g3⟩ => ⟨i, hi, fanTri_of_orient g1.le g2.le g3.le hD⟩
  have hOi : O ⊆ interior {z | InU v Vs z} := interior_maximal hsub hO
  set c := c3 v a b
  have e1 : orient v a c = orient v a b / 3 := by simp only [c, c3, orient]; ring
  have e2 : orient a b c = orient v a b / 3 := by simp only [c, c3, orient]; ring
  have e3 : orient b v c = orient v a b / 3 := by simp only [c, c3, orient]; ring
  have hnear : ∀ ε : ℝ, 0 < ε → ε ≤ 1 → y + ε • (c - y) ∈ interior {z | InU v Vs z} := by
    intro ε he0 he1
    apply hOi
    refine ⟨?_, ?_, ?_⟩ <;> rw [orient_interp]
    · rw [e1]; nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ 1 - ε) h1]
    · rw [e2]; nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ 1 - ε) h2]
    · rw [e3]; nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ 1 - ε) h3]
  have ht : Filter.Tendsto (fun n : ℕ => y + (1 / ((n : ℝ) + 1)) • (c - y)) Filter.atTop (nhds y) := by
    have h0 : Filter.Tendsto (fun n : ℕ => 1 / ((n : ℝ) + 1)) Filter.atTop (nhds 0) :=
      tendsto_one_div_add_atTop_nhds_zero_nat
    simpa using (h0.smul_const (c - y)).const_add y
  refine mem_closure_of_tendsto ht (Filter.Eventually.of_forall (fun n => ?_))
  have hn : (0:ℝ) < (n : ℝ) + 1 := by positivity
  exact hnear _ (by positivity) (by rw [div_le_one hn]; linarith [(Nat.cast_nonneg n : (0:ℝ) ≤ n)])

/-- `interior S ∩ T = ∅` when `interior S ∩ interior T = ∅` and `T ⊆ closure (interior T)`. -/
theorem interior_inter_of_closure {S T : Set Pt} (h : interior S ∩ interior T = ∅)
    (hT : T ⊆ closure (interior T)) : interior S ∩ T = ∅ := by
  ext y
  simp only [Set.mem_inter_iff, Set.mem_empty_iff_false, iff_false, not_and]
  intro hS hy
  have := hT hy
  rw [mem_closure_iff] at this
  obtain ⟨z, hz1, hz2⟩ := this (interior S) isOpen_interior hS
  have : z ∈ interior S ∩ interior T := ⟨hz1, hz2⟩
  rw [h] at this; exact this

end SandpileL8.YSide
