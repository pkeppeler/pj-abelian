import SandpileL8.XFamAsm

/-!
# L8: `CrossHyp.yTree` discharged from L8's Lemma Y nesting

The seam-Y contacts of `I_n` in the 4.5 normalisation are the contacts of L8's Y tree with root
`rtN n = (1, dXe, dYe (eN n), Sa (eN n))` (`YTree.lean`'s `nodeY`, `zcY`, `UY`). This root is real at level `-n`
(`rtN_real`: it has the same ratio `dY/dX` as `unitRoot n`), and its tree is the image of the placed tree
`rootN`-style under `x ↦ O + lam^n x` (`nodeY_aff`, `zcY_aff`: every node, contact and container is equivariant).

**`yTree_holds n`**: every contact of the tree is the root contact `zYe (eN n)` or lies in the convex hull of `YL` or
`YR` (the root's child containers). Proof: `zc_desc` (Lemma Y nesting along the tree, L8) puts a non-root contact in
the child's fan union `U`, and `Uset_sub_hull` puts `U` inside the hull of the container's vertices. No new hypothesis.
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide
open SandpileL8.CertPilot (orient)
open SandpileL8.YT

/-- A closed fan triangle lies in the convex hull of any set containing its three vertices. -/
theorem fanTri_hull {S : Set Pt} {v a b x : Pt} (hv : v ∈ S) (ha : a ∈ S) (hb : b ∈ S) (hx : FanTri v a b x) :
    x ∈ convexHull ℝ S := by
  obtain ⟨α, β, γ, h0, h1, h2, hs, rfl⟩ := hx
  have hc := convex_convexHull ℝ S
  have mv := subset_convexHull ℝ S hv
  have ma := subset_convexHull ℝ S ha
  have mb := subset_convexHull ℝ S hb
  have e : ((α * v.1 + β * a.1 + γ * b.1, α * v.2 + β * a.2 + γ * b.2) : Pt) = α • v + β • a + γ • b := by
    ext <;> simp
  rw [e]
  rcases (add_nonneg h0 h1).lt_or_eq with hp | hz
  · have hy : (α / (α + β)) • v + (β / (α + β)) • a ∈ convexHull ℝ S :=
      hc mv ma (div_nonneg h0 hp.le) (div_nonneg h1 hp.le) (by field_simp)
    have := hc hy mb hp.le h2 (by linarith)
    convert this using 1
    rw [smul_add, smul_smul, smul_smul, mul_div_cancel₀ _ hp.ne', mul_div_cancel₀ _ hp.ne']
  · have hα : α = 0 := by linarith
    have hβ : β = 0 := by linarith
    have hγ : γ = 1 := by linarith
    subst hα hβ hγ; simpa using mb

theorem mem_rot_drop {L : List Pt} {k : ℕ} {y : Pt} (h : y ∈ (L.rotate k).dropLast) : y ∈ L :=
  (List.mem_rotate).mp (List.mem_of_mem_dropLast h)

/-- A container's fan union lies in the convex hull of its vertices. -/
theorem Uset_sub_hull (C : Fin 8 → Pt) (f : FanSpec) (hf : fanOK f) : Uset C f ⊆ convexHull ℝ (Set.range C) := by
  intro x hx
  obtain ⟨i, hi, hT⟩ := hx
  have hlen := polyOf_length_ge C f hf
  have hk : f.2 < (polyOf C f.1).length := by have := hf.1; omega
  have inR : ∀ y ∈ polyOf C f.1, y ∈ Set.range C := fun y hy => by
    rcases hd : f.1 with _ | d <;> rw [hd] at hy
    · exact List.mem_ofFn.1 hy
    · exact List.mem_ofFn.1 (List.mem_of_mem_eraseIdx hy)
  apply fanTri_hull _ _ _ hT
  · show (polyOf C f.1).getD f.2 (0, 0) ∈ _
    rw [List.getD_eq_getElem _ _ hk]; exact inR _ (List.getElem_mem _)
  · exact inR _ (mem_rot_drop (List.getElem_mem _))
  · exact inR _ (mem_rot_drop (List.getElem_mem _))

/-! ## The normalised root of `I_n` -/

noncomputable def rtN (n : ℕ) : ℝ × ℝ × ℝ × Pt := (1, dXe, dYe (eN n), Sa (eN n))

theorem rtN_real (n : ℕ) : RealRoot (rtN n) (-(n : ℤ)) := by
  obtain ⟨h1, hx, hy, hQ⟩ := unitRoot_real n (0, 0)
  have hl := lam_mem
  have l0 : 0 < lam := by linarith
  have l1 : 0 < 1 - lam := by linarith
  have hmu : 0 < mu := by rw [mu_eq_inv]; have := one_lt_tau; positivity
  have hX : 0 < X0c := by unfold X0c; have := one_lt_tau; positivity
  have hX1 : X0c < 1 := by
    unfold X0c; have := one_lt_tau; rw [div_lt_one (by positivity)]; nlinarith
  have hmu1 : mu < 1 := by
    rw [mu_eq_inv, div_lt_one (by have := one_lt_tau; positivity)]; have := one_lt_tau; nlinarith
  have hy' : 0 < dYe (eN n) := by
    have a1 : 0 < 1 - X0c := by linarith
    have a2 : 0 < 1 - mu := by linarith
    unfold dYe eN; positivity
  refine ⟨one_pos, by unfold rtN dXe; simp only; positivity, by unfold rtN; simp only; exact hy', ?_⟩
  have hr : (rtN n).2.2.1 / (rtN n).2.1 = (unitRoot n (0, 0)).2.2.1 / (unitRoot n (0, 0)).2.1 := by
    have : (0:ℝ) < lam ^ n := by positivity
    simp only [rtN, unitRoot, dXe, dYe, eN, div_pow]
    field_simp; ring
  show Qf tau 1 ((rtN n).2.2.1 / (rtN n).2.1) = _
  rw [hr]; exact hQ

theorem zcY_rtN_nil (n : ℕ) : zcY (rtN n) [] = zYe (eN n) := rfl

theorem UY_rtN_L (n : ℕ) : UY (rtN n) (-(n : ℤ)) [false] = Uset (YL (eN n)) (fanP (-(n : ℤ) - 1)) := by
  have := UY_L (rt := rtN n) (j0 := -(n : ℤ)) []
  simpa [nodeY, jN, rtN, YL] using this

theorem UY_rtN_R (n : ℕ) : UY (rtN n) (-(n : ℤ)) [true] = Uset (YR (eN n)) (fanP (-(n : ℤ) + 1)) := by
  have := UY_R (rt := rtN n) (j0 := -(n : ℤ)) []
  simpa [nodeY, jN, rtN, YR] using this

/-- **`CrossHyp.yTree`, proved**: every Y contact of `I_n` is the root contact or in a child container's hull. -/
theorem yTree_holds (n : ℕ) : ∀ x ∈ Set.range (zcY (rtN n)),
    x = zYe (eN n) ∨ x ∈ convexHull ℝ (Set.range (YL (eN n))) ∪ convexHull ℝ (Set.range (YR (eN n))) := by
  rintro _ ⟨p, rfl⟩
  have h := rtN_real n
  rcases p with _ | ⟨b, s⟩
  · exact Or.inl rfl
  · right
    have hm := zc_desc h [b] s
    simp only [List.singleton_append] at hm
    cases b
    · rw [UY_rtN_L] at hm; exact Or.inl (Uset_sub_hull _ _ (fanP_ok _) hm)
    · rw [UY_rtN_R] at hm; exact Or.inr (Uset_sub_hull _ _ (fanP_ok _) hm)

/-- At `n = 0`, the `U`-level form used by `CrossHyp0.yTree0`, **proved**. -/
theorem yTree0_holds : ∀ x ∈ Set.range (zcY (rtN 0)),
    x = zYe 1 ∨ x ∈ Uset (YL 1) (fanP (-1)) ∨ x ∈ Uset (YR 1) (fanP 1) := by
  rintro _ ⟨p, rfl⟩
  have h := rtN_real 0
  have e0 : eN 0 = 1 := eN_zero
  rcases p with _ | ⟨b, s⟩
  · left; rw [zcY_rtN_nil, e0]
  · right
    have hm := zc_desc h [b] s
    simp only [List.singleton_append] at hm
    cases b
    · rw [UY_rtN_L, e0] at hm; left; simpa using hm
    · rw [UY_rtN_R, e0] at hm; right; simpa using hm

/-! ## Equivariance: the normalised tree is the placed tree, scaled -/

theorem stepY_aff (r a b c : ℝ) (o o' : Pt) (bb : Bool) :
    stepY (r, c * a, c * b, aff o c o') bb =
      ((stepY (r, a, b, o') bb).1, c * (stepY (r, a, b, o') bb).2.1, c * (stepY (r, a, b, o') bb).2.2.1,
        aff o c (stepY (r, a, b, o') bb).2.2.2) := by
  cases bb <;> simp only [stepY, Bool.false_eq_true, if_false, if_true, Sm_aff] <;> ext <;> simp <;> ring

theorem nodeY_aff (c : ℝ) (o : Pt) : ∀ (p : List Bool) (r a b : ℝ) (o' : Pt),
    nodeY (r, c * a, c * b, aff o c o') p =
      ((nodeY (r, a, b, o') p).1, c * (nodeY (r, a, b, o') p).2.1, c * (nodeY (r, a, b, o') p).2.2.1,
        aff o c (nodeY (r, a, b, o') p).2.2.2)
  | [], r, a, b, o' => rfl
  | bb :: p, r, a, b, o' => by
    simp only [nodeY, List.foldl_cons] at *
    rw [stepY_aff]
    exact nodeY_aff c o p _ _ _ _

theorem zcY_aff (c : ℝ) (o : Pt) (p : List Bool) (r a b : ℝ) (o' : Pt) :
    zcY (r, c * a, c * b, aff o c o') p = aff o c (zcY (r, a, b, o') p) := by
  simp only [zcY]; rw [nodeY_aff]; exact hexY_aff _ _ _ _ _ _ _ _

/-- The placed root `unitRoot n O'` (L8's `rootN` form) is the normalised root scaled by `lam^n`: its contacts are
`x ↦ O' - lam^n Sa + lam^n x` of the normalised ones, for every node. -/
theorem zcY_unitRoot (n : ℕ) (O' : Pt) (p : List Bool) :
    zcY (unitRoot n O') p =
      aff (O'.1 - lam ^ n * (Sa (eN n)).1, O'.2 - lam ^ n * (Sa (eN n)).2) (lam ^ n) (zcY (rtN n) p) := by
  have hl : 0 < lam := by have := lam_mem; linarith
  have e1 : X0c * lam ^ n * (1 - lam) = lam ^ n * dXe := by unfold dXe; ring
  have e2 : (1 - X0c) * mu ^ n * (1 - mu) = lam ^ n * dYe (eN n) := by
    unfold dYe eN; rw [div_pow]; field_simp
    try ring_nf
    try simp
  have e3 : O' = aff (O'.1 - lam ^ n * (Sa (eN n)).1, O'.2 - lam ^ n * (Sa (eN n)).2) (lam ^ n) (Sa (eN n)) := by
    simp [aff]
  rw [← zcY_aff]
  simp only [unitRoot, rtN]
  rw [e1, e2, ← e3]

/-! ## 4.5 with `yTree` (and `yTree0`) discharged -/

/-- `CrossHyp` without `yTree`, for the actual Y contact set `CY = range (zcY (rtN n))`. -/
structure CrossHypRest (e : ℝ) (wr : Pt) (CY CW CW' CP CL CL' : Set Pt) : Prop where
  wTree : ∀ x ∈ CW, x = zYe e ∨ x ∈ convexHull ℝ (Set.range (WL e)) ∪ convexHull ℝ (Set.range (WR e))
  pTree : ∀ x ∈ CP, x = zPe e ∨ x ∈ convexHull ℝ (range2 (PL e)) ∪ convexHull ℝ (range2 (PR e))
  lTree : ∀ x ∈ CL, x = zPe e ∨ x ∈ convexHull ℝ (Set.range (LWL e)) ∪ convexHull ℝ (Set.range (LWR e))
  yAbove : ∀ x ∈ CY, wvP e 1 - wvP e 2 ≤ x.2
  wRoot_h : wr.2 = wvP e 1 - wvP e 2
  wBelow : ∀ x ∈ CW', x = wr ∨ x.2 ≤ (wvP e 1 - wvP e 2) * sW 1 ∨ x.2 ≤ (wvP e 1 - wvP e 2) * (1 - sW 1)
  wRootOff : wr ∉ CY
  pRight : ∀ x ∈ CP, (Sa e).1 ≤ x.1
  lLeft : ∀ x ∈ CL', x.1 ≤ vvP e 1 - vvP e 2

theorem crossHyp_of_rest {n : ℕ} {wr : Pt} {CW CW' CP CL CL' : Set Pt}
    (H : CrossHypRest (eN n) wr (Set.range (zcY (rtN n))) CW CW' CP CL CL') :
    CrossHyp (eN n) wr (Set.range (zcY (rtN n))) CW CW' CP CL CL' :=
  ⟨yTree_holds n, H.wTree, H.pTree, H.lTree, H.yAbove, H.wRoot_h, H.wBelow, H.wRootOff, H.pRight, H.lLeft⟩

/-- **L11 4.5, `n ≥ 1`, for L8's actual seam-Y contacts of `I_n`**, with `yTree` proved. -/
theorem crossFamily_contacts_Y {n : ℕ} (hn : 1 ≤ n) {wr : Pt} {CW CW' CP CL CL' : Set Pt}
    (H : CrossHypRest (eN n) wr (Set.range (zcY (rtN n))) CW CW' CP CL CL') :
    Set.range (zcY (rtN n)) ∩ CW ⊆ {zYe (eN n)} ∧ Set.range (zcY (rtN n)) ∩ CW' = ∅ ∧
      CL ∩ CP ⊆ {zPe (eN n)} ∧ CP ∩ CL' = ∅ :=
  crossFamily_contacts hn (crossHyp_of_rest H)

/-- **L11 4.5, `n = 0`, for L8's actual seam-Y contacts of `I_0`**, with `yTree` and `yTree0` proved; the only
`n = 0` extra hypothesis left is `wInRoot`. -/
theorem crossFamily_contacts0_Y {wr : Pt} {CW CW' CP CL CL' : Set Pt}
    (H : CrossHypRest (eN 0) wr (Set.range (zcY (rtN 0))) CW CW' CP CL CL')
    (wInRoot : ∀ x ∈ CW, x ∈ convexHull ℝ (Set.range (WP 1))) :
    Set.range (zcY (rtN 0)) ∩ CW ⊆ {zYe 1} ∧ Set.range (zcY (rtN 0)) ∩ CW' = ∅ ∧
      CL ∩ CP ⊆ {zPe 1} ∧ CP ∩ CL' = ∅ := by
  have H1 := crossHyp_of_rest H
  rw [eN_zero] at H1
  exact crossFamily_contacts0 H1 ⟨yTree0_holds, wInRoot⟩

end SandpileL8.XFam
