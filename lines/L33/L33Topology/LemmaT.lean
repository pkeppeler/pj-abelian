import L33Topology.PlaneGraph

/-!
# C2: Lemma T (ii)-(iii) (lines/L10/NOTES.md sec. 7.4, with the sec. 9.2 / 11.4 placements)

The plane graph of one Farey node `[a, b]` with mediant `m`.

Vertices (`Fin 6`): `0 = z_ab`, `1 = z_am`, `2 = z_mb`, `3 = S(a)`, `4 = S(m)`, `5 = S(b)`.

Edges (`Fin 9`), each an arc `src → tgt`:
| i | NOTES name | from → to |
|---|---|---|
| 0 | alpha_1(a), a's arc of fill(a, m, b) | z_ab → z_am |
| 1 | Gamma_a^{(m)} (rest of a's chain) | z_am → S(a) |
| 2 | seam S([a, m]) | S(a) → S(m) |
| 3 | seam S([m, b]) | S(m) → S(b) |
| 4 | Gamma_b^{(m)} (rest of b's chain) | z_mb → S(b) |
| 5 | alpha_1(b), b's arc of fill(a, m, b) | z_ab → z_mb |
| 6 | A1 = Gamma_m^{(a)} | S(m) → z_am |
| 7 | A2 = Gamma_m^{(b)} | S(m) → z_mb |
| 8 | A3 = m's arc of fill(a, m, b) | z_am → z_mb |

Curves: `J_ab = E0 ∪ ... ∪ E5`, `J_am = E6 ∪ E1 ∪ E2`, `J_mb = E7 ∪ E4 ∪ E3`,
fill boundary `F = E8 ∪ E0 ∪ E5`, patch boundary `P = E8 ∪ E6 ∪ E7`, and the intermediate faces
`J' = E6 ∪ E0 ∪ E5 ∪ E4 ∪ E3` (after cutting by A1) and `D = E7 ∪ E5 ∪ E0 ∪ E6` (after A2).
-/

open Set Function TauCeti

namespace L33.LemmaT

/-- Edge sources. -/
def src : Fin 9 → Fin 6 := ![0, 1, 3, 4, 2, 0, 4, 4, 1]
/-- Edge targets. -/
def tgt : Fin 9 → Fin 6 := ![1, 3, 4, 5, 5, 2, 1, 2, 2]

variable (G : PlaneGraph src tgt)

theorem e0 : IsArc (G.E 0) (G.v 0) (G.v 1) := G.arc 0
theorem e1 : IsArc (G.E 1) (G.v 1) (G.v 3) := G.arc 1
theorem e2 : IsArc (G.E 2) (G.v 3) (G.v 4) := G.arc 2
theorem e3 : IsArc (G.E 3) (G.v 4) (G.v 5) := G.arc 3
theorem e4 : IsArc (G.E 4) (G.v 2) (G.v 5) := G.arc 4
theorem e5 : IsArc (G.E 5) (G.v 0) (G.v 2) := G.arc 5
theorem e6 : IsArc (G.E 6) (G.v 4) (G.v 1) := G.arc 6
theorem e7 : IsArc (G.E 7) (G.v 4) (G.v 2) := G.arc 7
theorem e8 : IsArc (G.E 8) (G.v 1) (G.v 2) := G.arc 8

theorem single {i : Fin 9} {x y : ℂ} (h : IsArc (G.E i) x y) : IsArc (G.EU {i}) x y := by
  rw [G.EU_singleton]; exact h

/-- **Lemma T (ii)**: `J_ab` is a Jordan curve. -/
theorem jordan_J : IsJordanCurve (G.EU {0, 1, 2, 3, 4, 5}) := by
  -- P = E0 ∪ E1 ∪ E2 ∪ E3 from z_ab to S(b), Q = E5 ∪ E4 from z_ab to S(b)
  have p := G.isArc_insert (G.isArc_insert (G.isArc_insert (single G (e0 G)) (e1 G) (by decide)
    (by decide)) (e2 G) (by decide) (by decide)) (e3 G) (by decide) (by decide)
  have q := G.isArc_insert (single G (e5 G)) (e4 G) (by decide) (by decide)
  have h := p.isJordanCurve_union q (by
    have := G.inter_EU_subset_of_disjoint (S := {3, 2, 1, 0}) (T := {4, 5})
      (W := {0, 5}) (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({3, 2, 1, 0} ∪ {4, 5}) = G.EU {0, 1, 2, 3, 4, 5} := congrArg G.EU (by decide)
  rwa [e] at h

/-- **Lemma T (ii)-(iii)** (C2). Hypotheses beyond the plane graph (which encodes (A) + (G2c):
each named piece is a simple arc, and two of them meet only at a common endpoint):
* `hA1`, `hA2` (sec. 9.2, "A1 and A2 inside J_ab"): A1 and A2 meet the inside of `J_ab`;
  `L33.meets_inside_of_local_sides` derives this from the local picture at S(m);
* `hfillA` ((A) + (G2c)): int fill(a, m, b) (the inside of `F`) misses A1 and A2;
* `hfillD` (sec. 11.4, "int fill(a, m, b) is in D"): the inside of `F` meets the inside of `D`.
Conclusion: `J_ab`, `J_am`, `J_mb`, `F`, `P` are Jordan curves, and the inside of `J_ab` is the
union of the insides of `J_am`, `J_mb`, `F`, `P` and the relative interiors of A1, A2, A3, these
seven sets pairwise disjoint. -/
theorem lemmaT
    (hA1 : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hA2 : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hfillA : Disjoint (inside (G.EU {8, 5, 0})) (G.E 6 ∪ G.E 7))
    (hfillD : (inside (G.EU {8, 5, 0}) ∩ inside (G.EU {7, 6, 0, 5})).Nonempty) :
    IsJordanCurve (G.EU {0, 1, 2, 3, 4, 5}) ∧ IsJordanCurve (G.EU {6, 2, 1}) ∧
      IsJordanCurve (G.EU {7, 3, 4}) ∧ IsJordanCurve (G.EU {8, 5, 0}) ∧
      IsJordanCurve (G.EU {8, 7, 6}) ∧
      inside (G.EU {0, 1, 2, 3, 4, 5}) =
        inside (G.EU {6, 2, 1}) ∪ inside (G.EU {7, 3, 4}) ∪ inside (G.EU {8, 5, 0}) ∪
          inside (G.EU {8, 7, 6}) ∪ (G.E 6 \ {G.v 1, G.v 4}) ∪ (G.E 7 \ {G.v 2, G.v 4}) ∪
          (G.E 8 \ {G.v 1, G.v 2}) ∧
      Pairwise (Disjoint on ![inside (G.EU {6, 2, 1}), inside (G.EU {7, 3, 4}),
        inside (G.EU {8, 5, 0}), inside (G.EU {8, 7, 6}), G.E 6 \ {G.v 1, G.v 4},
        G.E 7 \ {G.v 2, G.v 4}, G.E 8 \ {G.v 1, G.v 2}]) := by
  have hJ := jordan_J G
  -- Step 1: cut J_ab by A1, from z_am (1) to S(m) (4).
  have A₁ : IsArc (G.EU {2, 1}) (G.v 1) (G.v 4) :=
    G.isArc_insert (single G (e1 G)) (e2 G) (by decide) (by decide)
  have B₁ : IsArc (G.EU {3, 4, 5, 0}) (G.v 1) (G.v 4) :=
    G.isArc_insert (G.isArc_insert (G.isArc_insert (single G (e0 G).symm) (e5 G) (by decide)
      (by decide)) (e4 G) (by decide) (by decide)) (e3 G).symm (by decide) (by decide)
  have hJ₁ : G.EU ({2, 1} ∪ {3, 4, 5, 0}) = G.EU {0, 1, 2, 3, 4, 5} := congrArg G.EU (by decide)
  have hin₁ : G.E 6 \ {G.v 1, G.v 4} ⊆ inside (G.EU ({2, 1} ∪ {3, 4, 5, 0})) := by
    rw [hJ₁, pair_comm]
    exact G.relint_subset_inside hJ (e6 G) (by decide) (by decide)
      (G.subset_EU (i := 2) (by decide) (G.tgt_mem 2))
      (G.subset_EU (i := 1) (by decide) (G.src_mem 1)) hA1
  obtain ⟨hJam, hJ', hd₁, hu₁, hfa₁, -⟩ :=
    G.crosscut A₁ B₁ (e6 G).symm (by decide) (by decide) hin₁
  -- Step 2: cut J' by A2, from z_mb (2) to S(m) (4).
  have A₂ : IsArc (G.EU {3, 4}) (G.v 2) (G.v 4) :=
    G.isArc_insert (single G (e4 G)) (e3 G).symm (by decide) (by decide)
  have B₂ : IsArc (G.EU {6, 0, 5}) (G.v 2) (G.v 4) :=
    G.isArc_insert (G.isArc_insert (single G (e5 G).symm) (e0 G) (by decide) (by decide))
      (e6 G).symm (by decide) (by decide)
  have hJ₂ : G.EU ({3, 4} ∪ {6, 0, 5}) = G.EU (insert 6 {3, 4, 5, 0}) := congrArg G.EU (by decide)
  have hr7J : G.E 7 \ {G.v 2, G.v 4} ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) := by
    rw [pair_comm]
    exact G.relint_subset_inside hJ (e7 G) (by decide) (by decide)
      (G.subset_EU (i := 2) (by decide) (G.tgt_mem 2))
      (G.subset_EU (i := 4) (by decide) (G.src_mem 4)) hA2
  have hr7 : G.E 7 \ {G.v 2, G.v 4} ⊆ inside (G.EU {6, 3, 4, 5, 0}) := by
    have h76 : Disjoint (G.E 7 \ {G.v 2, G.v 4}) (G.EU {6}) := by
      rw [pair_comm]; exact G.disjoint_relint (by decide) (by decide)
    have hsub : G.E 7 \ {G.v 2, G.v 4} ⊆
        inside (G.EU {6, 2, 1}) ∪ inside (G.EU {6, 3, 4, 5, 0}) := by
      intro p hp
      have hpJ := hr7J hp
      rw [← hJ₁, ← hu₁] at hpJ
      rcases hpJ with hp' | hp'
      · exact hp'
      · exact absurd (by rw [G.EU_singleton]; exact hp'.1) (h76.notMem_of_mem_left hp)
    have hc : IsPreconnected (G.E 7 \ {G.v 2, G.v 4}) := by
      rw [pair_comm]; exact (e7 G).isPreconnected_relint
    rcases hc.subset_or_subset (isOpen_inside hJam.isClosed) (isOpen_inside hJ'.isClosed) hd₁
      hsub with h | h
    · exfalso
      -- z_mb would lie in the closed filled hull of J_am, hence on its old boundary arc
      have hcl : closure (G.E 7 \ {G.v 2, G.v 4}) ⊆ filledHull (G.EU {6, 2, 1}) :=
        closure_minimal (h.trans sdiff_subset) hJam.isClosed.isClosed_filledHull
      have hz : G.v 2 ∈ closure (G.E 7 \ {G.v 2, G.v 4}) := by
        rw [pair_comm]; exact (e7 G).right_mem_closure_relint
      have hzJ : G.v 2 ∈ G.EU ({2, 1} ∪ {3, 4, 5, 0}) :=
        G.subset_EU (i := 4) (by decide) (G.src_mem 4)
      have : G.v 2 ∈ G.EU {2, 1} := hfa₁ ▸ ⟨hcl hz, hzJ⟩
      exact G.v_notMem_EU (j := 4) (Or.inl rfl) (by decide) (by decide) this
    · exact h
  have hin₂ : G.E 7 \ {G.v 2, G.v 4} ⊆ inside (G.EU ({3, 4} ∪ {6, 0, 5})) := by
    rw [hJ₂]; exact hr7
  obtain ⟨hJmb, hD, hd₂, hu₂, -, -⟩ :=
    G.crosscut A₂ B₂ (e7 G).symm (by decide) (by decide) hin₂
  -- Step 3: cut D by A3, from z_am (1) to z_mb (2).
  have A₃ : IsArc (G.EU {5, 0}) (G.v 1) (G.v 2) :=
    G.isArc_insert (single G (e0 G).symm) (e5 G) (by decide) (by decide)
  have B₃ : IsArc (G.EU {7, 6}) (G.v 1) (G.v 2) :=
    G.isArc_insert (single G (e6 G).symm) (e7 G) (by decide) (by decide)
  have hJ₃ : G.EU ({5, 0} ∪ {7, 6}) = G.EU (insert 7 {6, 0, 5}) := congrArg G.EU (by decide)
  have hF : IsJordanCurve (G.EU {8, 5, 0}) := by
    have h := A₃.isJordanCurve_union (single G (e8 G)) (by
      have := G.inter_EU_subset_of_disjoint (S := {5, 0}) (T := {8}) (W := {1, 2})
        (by decide) (by decide)
      simpa using this)
    rw [← G.EU_union] at h
    have e : G.EU ({5, 0} ∪ {8}) = G.EU {8, 5, 0} := congrArg G.EU (by decide)
    rwa [e] at h
  have hDeq : G.EU (insert 7 {6, 0, 5}) = G.EU {7, 6, 0, 5} := rfl
  have hFD : inside (G.EU {8, 5, 0}) ⊆ inside (G.EU (insert 7 {6, 0, 5})) := by
    refine subset_inside_of_isPreconnected hD hF.isConnected_filledHull_sdiff.isPreconnected
      ?_ ?_
    · have e : G.EU (insert 7 {6, 0, 5}) = (G.E 6 ∪ G.E 7) ∪ G.EU {5, 0} := by
        rw [show (insert 7 {6, 0, 5} : Finset (Fin 9)) = {7, 6} ∪ {5, 0} by decide, G.EU_union,
          G.EU_insert, G.EU_singleton, union_comm (G.E 7)]
      rw [e]
      refine disjoint_union_right.mpr ⟨hfillA, ?_⟩
      refine (disjoint_inside _).mono_right ?_
      rw [show (G.EU {8, 5, 0}) = G.E 8 ∪ G.EU {5, 0} from G.EU_insert 8 {5, 0}]
      exact subset_union_right
    · obtain ⟨p, hp1, hp2⟩ := hfillD
      exact ⟨p, hp1, hp2⟩
  have hr8 : G.E 8 \ {G.v 1, G.v 2} ⊆ inside (G.EU (insert 7 {6, 0, 5})) := by
    have hdisj : Disjoint (G.E 8 \ {G.v 1, G.v 2}) (G.EU (insert 7 {6, 0, 5})) :=
      G.disjoint_relint (by decide) (by decide)
    rcases subset_inside_or_subset_outside hD (e8 G).isPreconnected_relint hdisj with h | h
    · exact h
    · exfalso
      obtain ⟨p, hp⟩ := (e8 G).nonempty_relint
      have hpF : p ∈ closure (inside (G.EU {8, 5, 0})) := by
        rw [inside, hF.closure_filledHull_sdiff]
        refine subset_filledHull ?_
        rw [G.EU_insert]; exact Or.inl hp.1
      obtain ⟨w, hwO, hwI⟩ := mem_closure_iff.mp hpF _ (isOpen_outside hD) (h hp)
      exact (disjoint_inside_outside _).notMem_of_mem_left (hFD hwI) hwO
  have hin₃ : G.E 8 \ {G.v 1, G.v 2} ⊆ inside (G.EU ({5, 0} ∪ {7, 6})) := by
    rw [hJ₃]; exact hr8
  obtain ⟨hFJ, hP, hd₃, hu₃, -, -⟩ := G.crosscut A₃ B₃ (e8 G) (by decide) (by decide) hin₃
  -- Assembly.
  rw [hJ₁] at hu₁
  rw [hJ₂] at hu₂
  rw [hJ₃] at hu₃
  set IJ := inside (G.EU {0, 1, 2, 3, 4, 5})
  set Iam := inside (G.EU (insert 6 {2, 1}))
  set I' := inside (G.EU (insert 6 {3, 4, 5, 0}))
  set Imb := inside (G.EU (insert 7 {3, 4}))
  set ID := inside (G.EU (insert 7 {6, 0, 5}))
  set IF := inside (G.EU (insert 8 {5, 0}))
  set IP := inside (G.EU (insert 8 {7, 6}))
  set r6 := G.E 6 \ {G.v 1, G.v 4}
  set r7 := G.E 7 \ {G.v 2, G.v 4}
  set r8 := G.E 8 \ {G.v 1, G.v 2}
  have sMb : Imb ⊆ I' := fun p hp => hu₂ ▸ Or.inl (Or.inl hp)
  have sD : ID ⊆ I' := fun p hp => hu₂ ▸ Or.inl (Or.inr hp)
  have s7 : r7 ⊆ I' := fun p hp => hu₂ ▸ Or.inr hp
  have sF : IF ⊆ ID := fun p hp => hu₃ ▸ Or.inl (Or.inl hp)
  have sP : IP ⊆ ID := fun p hp => hu₃ ▸ Or.inl (Or.inr hp)
  have s8 : r8 ⊆ ID := fun p hp => hu₃ ▸ Or.inr hp
  have onCurve : ∀ (i : Fin 9) (S : Finset (Fin 9)) (x y : ℂ), i ∈ S →
      Disjoint (G.E i \ {x, y}) (inside (G.EU S)) := fun i S x y h =>
    ((disjoint_inside _).mono_right (G.subset_EU h)).symm.mono_left sdiff_subset
  have c6a : Disjoint r6 Iam := onCurve 6 _ _ _ (by decide)
  have c6' : Disjoint r6 I' := onCurve 6 _ _ _ (by decide)
  have c7b : Disjoint r7 Imb := onCurve 7 _ _ _ (by decide)
  have c7D : Disjoint r7 ID := onCurve 7 _ _ _ (by decide)
  have c8F : Disjoint r8 IF := onCurve 8 _ _ _ (by decide)
  have c8P : Disjoint r8 IP := onCurve 8 _ _ _ (by decide)
  have r67 : Disjoint r6 r7 := by
    have := G.disjoint_relint (i := 6) (S := {7}) (x := 1) (y := 4) (by decide) (by decide)
    rw [G.EU_singleton] at this
    exact this.mono_right sdiff_subset
  have r68 : Disjoint r6 r8 := by
    have := G.disjoint_relint (i := 6) (S := {8}) (x := 1) (y := 4) (by decide) (by decide)
    rw [G.EU_singleton] at this
    exact this.mono_right sdiff_subset
  have r78 : Disjoint r7 r8 := by
    have := G.disjoint_relint (i := 7) (S := {8}) (x := 2) (y := 4) (by decide) (by decide)
    rw [G.EU_singleton] at this
    exact this.mono_right sdiff_subset
  refine ⟨hJ, hJam, hJmb, hFJ, hP, ?_, ?_⟩
  · rw [← hu₁, ← hu₂, ← hu₃]
    ext p
    simp only [mem_union]
    tauto
  · have d01 : Disjoint Iam Imb := hd₁.mono_right sMb
    have d02 : Disjoint Iam IF := hd₁.mono_right (sF.trans sD)
    have d03 : Disjoint Iam IP := hd₁.mono_right (sP.trans sD)
    have d04 : Disjoint Iam r6 := c6a.symm
    have d05 : Disjoint Iam r7 := hd₁.mono_right s7
    have d06 : Disjoint Iam r8 := hd₁.mono_right (s8.trans sD)
    have d12 : Disjoint Imb IF := hd₂.mono_right sF
    have d13 : Disjoint Imb IP := hd₂.mono_right sP
    have d14 : Disjoint Imb r6 := c6'.symm.mono_left sMb
    have d15 : Disjoint Imb r7 := c7b.symm
    have d16 : Disjoint Imb r8 := hd₂.mono_right s8
    have d23 : Disjoint IF IP := hd₃
    have d24 : Disjoint IF r6 := c6'.symm.mono_left (sF.trans sD)
    have d25 : Disjoint IF r7 := c7D.symm.mono_left sF
    have d26 : Disjoint IF r8 := c8F.symm
    have d34 : Disjoint IP r6 := c6'.symm.mono_left (sP.trans sD)
    have d35 : Disjoint IP r7 := c7D.symm.mono_left sP
    have d36 : Disjoint IP r8 := c8P.symm
    have d45 : Disjoint r6 r7 := r67
    have d46 : Disjoint r6 r8 := r68
    have d56 : Disjoint r7 r8 := r78
    intro i j hij
    fin_cases i <;> fin_cases j <;>
      simp only [Function.onFun, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val,
        Matrix.cons_val_zero, Matrix.cons_val_one] <;>
      first
      | exact absurd rfl hij
      | exact d01 | exact d02 | exact d03 | exact d04 | exact d05 | exact d06
      | exact d12 | exact d13 | exact d14 | exact d15 | exact d16
      | exact d23 | exact d24 | exact d25 | exact d26
      | exact d34 | exact d35 | exact d36 | exact d45 | exact d46 | exact d56
      | exact d01.symm | exact d02.symm | exact d03.symm | exact d04.symm | exact d05.symm
      | exact d06.symm | exact d12.symm | exact d13.symm | exact d14.symm | exact d15.symm
      | exact d16.symm | exact d23.symm | exact d24.symm | exact d25.symm | exact d26.symm
      | exact d34.symm | exact d35.symm | exact d36.symm | exact d45.symm | exact d46.symm
      | exact d56.symm

end L33.LemmaT
