import SandpileL8.XFamFan

/-!
# L8: L11 sec. 4.5 as a conditional theorem (cross-family contact distinctness), named hypotheses

The certificates (`XFamCert`, `XFamFan`) are proved. What is NOT formalised is stated here as explicit hypotheses,
one structure field each, so 4.5 becomes a checklist. Contact sets are arbitrary sets of points: `CY` the seam-Y
contacts of `I_n`, `CW` the top-wall contacts of the wall node `[m, m+1]`, `CW'` those of `[m-1, m]`, `CP` the seam-P
contacts of `I_n`, `CL` the left-wall contacts of `[m, m+1]`, `CL'` those of `[m-1, m]` (all in the script's
normalisation of `I_n`, parameter `e = eN n`). Containers are taken as convex hulls of their vertex lists, which
contain the fan unions `U` (so each hypothesis below is implied by the corresponding `U` statement).

**Hypotheses (undischarged; source in L11):**
* `yTree`, `wTree`, `pTree`, `lTree` (tree nesting, L11 3.8 / Lemma Y (ii) for Y, `wall_hex_proof.py` and
  `alphaP_proof.py` for walls and P): every contact is the root contact or lies in one of the root's two child
  containers.
* `yAbove`, `wBelow` (L11 4.3, the line `η = S_η(m)`; `alpha_proof.py`): Y contacts of `I_n` have `η ≥ Dw_(m-1)`;
  non-root contacts of the wall node `[m-1, m]` have height at most their child container's height (`sW Dw`,
  `(1 - sW) Dw`), the root one has height `Dw_(m-1)`.
* `wRootOff` (`alpha_proof.py` + `yunit_contacts.py`): the root contact of `[m-1, m]` is not a Y contact of `I_n`.
* `pRight`, `lLeft` (L11 4.3, `alphaP_proof.py`): P contacts of `I_n` have `ξ ≥ S_ξ(m)`, left-wall contacts of
  `[m-1, m]` have `ξ ≤ Dv_(m-1)`.

**Conclusions (proved from the hypotheses and the certificates):** `CY ∩ CW ⊆ {z}`, `CY ∩ CW' = ∅`, `CP ∩ CL ⊆ {z_P}`,
`CP ∩ CL' = ∅`: contacts of different families coincide only at the shared contact.
For `n = 0` the same-node pair uses L8's fan unions `U` directly (`topWall_m1_L`, `topWall_m1_R`), with the hypotheses
`yTree0` (non-root Y contacts in the children's `U`, L8's fans) and `wInRoot` (`CW ⊆ conv(WP)`).
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide
open SandpileL8.CertPilot (orient)
open SandpileL8.YT (Uset fanP)

theorem side_eq (z p : Pt) : side z p = orient z (z.1 + 1, z.2 + 1) p := by simp [side, orient]

/-- Points of the convex hull of a vertex list strictly on one side of the `(1,1)` line through `z`. -/
theorem hull_side_pos {n : ℕ} {V : Fin n → Pt} {z : Pt} (h : ∀ i, 0 < side z (V i)) :
    ∀ x ∈ convexHull ℝ (Set.range V), 0 < side z x := by
  intro x hx
  have := hull_neg (W := V) (a := z) (b := (z.1 + 1, z.2 + 1)) (sg := -1)
    (fun i => by rw [← side_eq]; linarith [h i]) x hx
  rw [← side_eq] at this; linarith

theorem hull_side_neg {n : ℕ} {V : Fin n → Pt} {z : Pt} (h : ∀ i, side z (V i) < 0) :
    ∀ x ∈ convexHull ℝ (Set.range V), side z x < 0 := by
  intro x hx
  have := hull_neg (W := V) (a := z) (b := (z.1 + 1, z.2 + 1)) (sg := 1)
    (fun i => by rw [← side_eq]; linarith [h i]) x hx
  rw [← side_eq] at this; linarith

/-- Hull of a 7 × 7 vertex array (the P containers). -/
def range2 (V : Fin 7 → Fin 7 → Pt) : Set Pt := Set.range (fun ij : Fin 7 × Fin 7 => V ij.1 ij.2)

theorem hull2_side_neg {V : Fin 7 → Fin 7 → Pt} {z : Pt} (h : ∀ i j, side z (V i j) < 0) :
    ∀ x ∈ convexHull ℝ (range2 V), side z x < 0 := by
  have hc : Convex ℝ {y : Pt | side z y < 0} := by
    intro y hy w hw α β hα hβ hab
    simp only [Set.mem_setOf_eq, side_eq] at hy hw ⊢
    rw [orient_comb2 _ _ y w α β hab]
    rcases hα.lt_or_eq with hα' | hα'
    · nlinarith [mul_neg_of_pos_of_neg hα' hy, mul_nonpos_iff.mpr (Or.inl ⟨hβ, hw.le⟩)]
    · subst hα'; have : β = 1 := by linarith
      subst this; linarith
  intro x hx
  exact convexHull_min (by rintro _ ⟨ij, rfl⟩; exact h ij.1 ij.2) hc hx

/-- Same-node pair, generic: two families split at a common root contact `z` into child hulls on opposite sides. -/
theorem same_node {z : Pt} {A B : Set Pt} {SA SB : Set Pt} (hA : ∀ x ∈ A, x = z ∨ x ∈ SA)
    (hB : ∀ x ∈ B, x = z ∨ x ∈ SB) (pA : ∀ x ∈ SA, 0 < side z x) (nB : ∀ x ∈ SB, side z x < 0) :
    A ∩ B ⊆ {z} := by
  rintro x ⟨xa, xb⟩
  have hz : side z z = 0 := by simp [side]
  rcases hA x xa with rfl | ha
  · rfl
  · rcases hB x xb with rfl | hb
    · rfl
    · exact absurd (pA x ha) (not_lt.mpr (nB x hb).le)

/-- The named hypotheses of 4.5 at one unit interval (parameter `e`); `wr` is the root contact of the wall node
`[m-1, m]`. -/
structure CrossHyp (e : ℝ) (wr : Pt) (CY CW CW' CP CL CL' : Set Pt) : Prop where
  yTree : ∀ x ∈ CY, x = zYe e ∨ x ∈ convexHull ℝ (Set.range (YL e)) ∪ convexHull ℝ (Set.range (YR e))
  wTree : ∀ x ∈ CW, x = zYe e ∨ x ∈ convexHull ℝ (Set.range (WL e)) ∪ convexHull ℝ (Set.range (WR e))
  pTree : ∀ x ∈ CP, x = zPe e ∨ x ∈ convexHull ℝ (range2 (PL e)) ∪ convexHull ℝ (range2 (PR e))
  lTree : ∀ x ∈ CL, x = zPe e ∨ x ∈ convexHull ℝ (Set.range (LWL e)) ∪ convexHull ℝ (Set.range (LWR e))
  yAbove : ∀ x ∈ CY, wvP e 1 - wvP e 2 ≤ x.2
  wRoot_h : wr.2 = wvP e 1 - wvP e 2
  wBelow : ∀ x ∈ CW', x = wr ∨ x.2 ≤ (wvP e 1 - wvP e 2) * sW 1 ∨ x.2 ≤ (wvP e 1 - wvP e 2) * (1 - sW 1)
  wRootOff : wr ∉ CY
  pRight : ∀ x ∈ CP, (Sa e).1 ≤ x.1
  lLeft : ∀ x ∈ CL', x.1 ≤ vvP e 1 - vvP e 2

/-- Adjacent wall node: `CY ∩ CW' = ∅`. -/
theorem adj_top {e : ℝ} {wr : Pt} {CY CW CW' CP CL CL' : Set Pt} (H : CrossHyp e wr CY CW CW' CP CL CL')
    (hL : LeftWallSide e) : CY ∩ CW' = ∅ := by
  ext x; simp only [Set.mem_inter_iff, Set.mem_empty_iff_false, iff_false, not_and]
  intro hy hw
  have ha := H.yAbove x hy
  obtain ⟨h1, h2⟩ := wallStep hL
  rcases H.wBelow x hw with rfl | hb | hb
  · exact H.wRootOff hy
  · linarith
  · linarith

/-- Adjacent left-wall node: `CP ∩ CL' = ∅`. -/
theorem adj_left {e : ℝ} {wr : Pt} {CY CW CW' CP CL CL' : Set Pt} (H : CrossHyp e wr CY CW CW' CP CL CL')
    (hL : LeftWallSide e) : CP ∩ CL' = ∅ := by
  ext x; simp only [Set.mem_inter_iff, Set.mem_empty_iff_false, iff_false, not_and]
  intro hp hl
  have := H.pRight x hp; have := H.lLeft x hl; have := hL.2.2.2.2.1; linarith

/-- Same left-wall node: `CP ∩ CL ⊆ {z_P}`. -/
theorem same_left {e : ℝ} {wr : Pt} {CY CW CW' CP CL CL' : Set Pt} (H : CrossHyp e wr CY CW CW' CP CL CL')
    (hL : LeftWallSide e) : CL ∩ CP ⊆ {zPe e} := by
  obtain ⟨h1, h2, h3, h4, -, -⟩ := hL
  refine same_node H.lTree H.pTree ?_ ?_
  · rintro x (hx | hx)
    · exact hull_side_pos h1 x hx
    · exact hull_side_pos h2 x hx
  · rintro x (hx | hx)
    · exact hull2_side_neg h3 x hx
    · exact hull2_side_neg h4 x hx

/-- **L11 4.5, unit intervals `n ≥ 1`**, from the named hypotheses: contacts of different families coincide only at
the shared contact. -/
theorem crossFamily_contacts {n : ℕ} (hn : 1 ≤ n) {wr : Pt} {CY CW CW' CP CL CL' : Set Pt}
    (H : CrossHyp (eN n) wr CY CW CW' CP CL CL') :
    CY ∩ CW ⊆ {zYe (eN n)} ∧ CY ∩ CW' = ∅ ∧ CL ∩ CP ⊆ {zPe (eN n)} ∧ CP ∩ CL' = ∅ := by
  obtain ⟨e0, e1⟩ := eN_range hn
  have hL := leftWall_side2 e0 e1
  obtain ⟨tWL, tWR, tYL, tYR⟩ := topWall_side e0 e1
  refine ⟨same_node H.yTree H.wTree ?_ ?_, adj_top H hL, same_left H hL, adj_left H hL⟩
  · rintro x (hx | hx)
    · exact hull_side_pos tYL x hx
    · exact hull_side_pos tYR x hx
  · rintro x (hx | hx)
    · exact hull_side_neg tWL x hx
    · exact hull_side_neg tWR x hx

/-- Extra hypotheses at `n = 0` (fan unions instead of the `(1,1)` line for the seam-Y / top-wall pair). -/
structure CrossHyp0 (CY CW : Set Pt) : Prop where
  yTree0 : ∀ x ∈ CY, x = zYe 1 ∨ x ∈ Uset (YL 1) (fanP (-1)) ∨ x ∈ Uset (YR 1) (fanP 1)
  wInRoot : ∀ x ∈ CW, x ∈ convexHull ℝ (Set.range (WP 1))

/-- **L11 4.5, the unit interval `n = 0`**, from the named hypotheses. -/
theorem crossFamily_contacts0 {wr : Pt} {CY CW CW' CP CL CL' : Set Pt} (H : CrossHyp 1 wr CY CW CW' CP CL CL')
    (H0 : CrossHyp0 CY CW) :
    CY ∩ CW ⊆ {zYe 1} ∧ CY ∩ CW' = ∅ ∧ CL ∩ CP ⊆ {zPe 1} ∧ CP ∩ CL' = ∅ := by
  have hL := leftWall_side1
  refine ⟨?_, adj_top H hL, same_left H hL, adj_left H hL⟩
  rintro x ⟨hy, hw⟩
  rcases H0.yTree0 x hy with rfl | hU | hU
  · rfl
  · exact absurd (H0.wInRoot x hw) (topWall_m1_L hU)
  · exact absurd (H0.wInRoot x hw) (topWall_m1_R hU)

end SandpileL8.XFam
