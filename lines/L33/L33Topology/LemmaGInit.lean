import L33Topology.PlaneGraph

/-!
# C4, the first cuts of Lemma G (lines/L10/NOTES.md sec. 11.3, Steps 0, 1 and the starts of
Steps 2 and 4)

Vertices (`Fin 9`): `0 = corner (0, 0)`, `1 = (1/2, 0)`, `2 = S(0) = (1/2, β)`, `3 = (1/2, h)`,
`4 = (1/2, 3/4)`, `5 = (0, 3/4)`, `6 = (0, h)`, `7 = z^Y_{-1,0}`, `8 = z^P_{-1,0}`.

Edges (`Fin 13`):
| i | NOTES name | from → to |
|---|---|---|
| 0 | top wall | corner → (1/2, 0) |
| 1 | axis | (1/2, 0) → S(0) |
| 2 | axis | S(0) → (1/2, h) |
| 3 | axis | (1/2, h) → (1/2, 3/4) |
| 4 | side η = 3/4 of Q | (1/2, 3/4) → (0, 3/4) |
| 5 | left wall | (0, 3/4) → (0, h) |
| 6 | left wall | (0, h) → corner |
| 7 | the line η = h (Step 0) | (0, h) → (1/2, h) |
| 8 | the seam (Step 1) | corner → S(0) |
| 9 | Gamma^S_{Y_0}(-1) | S(0) → z^Y_{-1,0} |
| 10 | Gamma^W_{Y_0}(-1) | z^Y_{-1,0} → (1/2, 0) |
| 11 | Gamma^S_{P_0}(-1) | S(0) → z^P_{-1,0} |
| 12 | Gamma^L_{P_0}(-1) | z^P_{-1,0} → (0, h) |

Regions: `∂Q = E0 ∪ ... ∪ E6`; band `B = E3 ∪ E4 ∪ E5 ∪ E7`; cap `C = E0 ∪ E1 ∪ E2 ∪ E6 ∪ E7`;
`C_Y = E0 ∪ E1 ∪ E8`, `C_P = E2 ∪ E6 ∪ E7 ∪ E8`; `Y_0 = E1 ∪ E9 ∪ E10`,
`R^Y_0 = E0 ∪ E8 ∪ E9 ∪ E10`; `P_0 = E2 ∪ E7 ∪ E11 ∪ E12`, `R^P_0 = E6 ∪ E8 ∪ E11 ∪ E12`.
-/

open Set Function TauCeti

namespace L33.LemmaGInit

/-- Edge sources. -/
def src : Fin 13 → Fin 9 := ![0, 1, 2, 3, 4, 5, 6, 6, 0, 2, 7, 2, 8]
/-- Edge targets. -/
def tgt : Fin 13 → Fin 9 := ![1, 2, 3, 4, 5, 6, 0, 3, 2, 7, 1, 8, 6]

variable (G : PlaneGraph src tgt)

theorem single {i : Fin 13} {x y : ℂ} (h : IsArc (G.E i) x y) : IsArc (G.EU {i}) x y := by
  rw [G.EU_singleton]; exact h

theorem jordan_Q : IsJordanCurve (G.EU {0, 1, 2, 3, 4, 5, 6}) := by
  -- corner → (1/2,0) → S(0) → (1/2,h) → (1/2,3/4), and corner → (0,h) → (0,3/4) → (1/2,3/4)
  have p : IsArc (G.EU {3, 2, 1, 0}) (G.v 0) (G.v 4) :=
    G.isArc_insert (G.isArc_insert (G.isArc_insert (single G (G.arc 0)) (G.arc 1)
    (by decide) (by decide)) (G.arc 2) (by decide) (by decide)) (G.arc 3) (by decide) (by decide)
  have q : IsArc (G.EU {4, 5, 6}) (G.v 0) (G.v 4) :=
    G.isArc_insert (G.isArc_insert (single G (G.arc 6).symm) (G.arc 5).symm (by decide)
    (by decide)) (G.arc 4).symm (by decide) (by decide)
  have h := p.isJordanCurve_union q (by
    have := G.inter_EU_subset_of_disjoint (S := {3, 2, 1, 0}) (T := {4, 5, 6})
      (W := {0, 4}) (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({3, 2, 1, 0} ∪ {4, 5, 6}) = G.EU {0, 1, 2, 3, 4, 5, 6} := congrArg G.EU (by decide)
  rwa [e] at h

/-- **Lemma G, Steps 0 and 1, and the cuts of Y_0 and P_0.** Hypotheses beyond the plane graph:
* `hband` (Step 0): the line η = h meets the inside of `Q`;
* `hseam` ((E3), Step 1): the seam meets the inside of the cap `C`;
* `hY0`, `hP0` (Step 2 start, Step 4 start): the chains of Y_0 and of P_0 meet the insides of
  `C_Y` and `C_P`.
Conclusion: `Q = B ∪ Y_0 ∪ P_0 ∪ R^Y_0 ∪ R^P_0` (closed regions), the five boundaries are Jordan
curves, and their insides lie in the inside of `Q` and are pairwise disjoint. -/
theorem init
    (hband : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5, 6})).Nonempty)
    (hseam : (G.E 8 ∩ inside (G.EU {0, 1, 2, 6, 7})).Nonempty)
    (hY0 : (G.EU {9, 10} ∩ inside (G.EU {0, 1, 8})).Nonempty)
    (hP0 : (G.EU {11, 12} ∩ inside (G.EU {2, 6, 7, 8})).Nonempty) :
    IsJordanCurve (G.EU {0, 1, 2, 3, 4, 5, 6}) ∧ IsJordanCurve (G.EU {3, 4, 5, 7}) ∧
      IsJordanCurve (G.EU {1, 9, 10}) ∧ IsJordanCurve (G.EU {2, 7, 11, 12}) ∧
      IsJordanCurve (G.EU {0, 8, 9, 10}) ∧ IsJordanCurve (G.EU {6, 8, 11, 12}) ∧
      filledHull (G.EU {0, 1, 2, 3, 4, 5, 6}) = filledHull (G.EU {3, 4, 5, 7}) ∪
        filledHull (G.EU {1, 9, 10}) ∪ filledHull (G.EU {2, 7, 11, 12}) ∪
        filledHull (G.EU {0, 8, 9, 10}) ∪ filledHull (G.EU {6, 8, 11, 12}) ∧
      Pairwise (Disjoint on ![inside (G.EU {3, 4, 5, 7}), inside (G.EU {1, 9, 10}),
        inside (G.EU {2, 7, 11, 12}), inside (G.EU {0, 8, 9, 10}),
        inside (G.EU {6, 8, 11, 12})]) := by
  have hQ := jordan_Q G
  -- Step 0: the band, x = (0, h) (6), y = (1/2, h) (3).
  have A₀ : IsArc (G.EU {3, 4, 5}) (G.v 6) (G.v 3) :=
    G.isArc_insert (G.isArc_insert (single G (G.arc 5).symm) (G.arc 4).symm (by decide)
      (by decide)) (G.arc 3).symm (by decide) (by decide)
  have B₀ : IsArc (G.EU {2, 1, 0, 6}) (G.v 6) (G.v 3) :=
    G.isArc_insert (G.isArc_insert (G.isArc_insert (single G (G.arc 6)) (G.arc 0) (by decide)
      (by decide)) (G.arc 1) (by decide) (by decide)) (G.arc 2) (by decide) (by decide)
  have hJ₀ : G.EU ({3, 4, 5} ∪ {2, 1, 0, 6}) = G.EU {0, 1, 2, 3, 4, 5, 6} :=
    congrArg G.EU (by decide)
  have hin₀ : G.EU {7} \ {G.v 6, G.v 3} ⊆ inside (G.EU ({3, 4, 5} ∪ {2, 1, 0, 6})) := by
    rw [hJ₀]
    exact G.relintChain_subset_inside hQ (single G (G.arc 7)) (by decide) (by decide)
      (G.subset_EU (i := 6) (by decide) (G.src_mem 6))
      (G.subset_EU (i := 3) (by decide) (G.src_mem 3)) (by rw [G.EU_singleton]; exact hband)
  obtain ⟨hB, hC, hd₀, hu₀, hc₀, -, -⟩ :=
    G.crosscutChain A₀ B₀ (single G (G.arc 7)) (by decide) (by decide) hin₀
  rw [hJ₀] at hu₀ hc₀
  have nB : G.EU ({7} ∪ {3, 4, 5}) = G.EU {3, 4, 5, 7} := congrArg G.EU (by decide)
  have nC : G.EU ({7} ∪ {2, 1, 0, 6}) = G.EU {0, 1, 2, 6, 7} := congrArg G.EU (by decide)
  rw [nB] at hB hd₀ hu₀ hc₀
  rw [nC] at hC hd₀ hu₀ hc₀
  -- Step 1: the seam, x = corner (0), y = S(0) (2).
  have A₁ : IsArc (G.EU {1, 0}) (G.v 0) (G.v 2) :=
    G.isArc_insert (single G (G.arc 0)) (G.arc 1) (by decide) (by decide)
  have B₁ : IsArc (G.EU {2, 7, 6}) (G.v 0) (G.v 2) :=
    G.isArc_insert (G.isArc_insert (single G (G.arc 6).symm) (G.arc 7) (by decide) (by decide))
      (G.arc 2).symm (by decide) (by decide)
  have hJ₁ : G.EU ({1, 0} ∪ {2, 7, 6}) = G.EU {0, 1, 2, 6, 7} := congrArg G.EU (by decide)
  have hin₁ : G.EU {8} \ {G.v 0, G.v 2} ⊆ inside (G.EU ({1, 0} ∪ {2, 7, 6})) := by
    rw [hJ₁]
    exact G.relintChain_subset_inside hC (single G (G.arc 8)) (by decide) (by decide)
      (G.subset_EU (i := 0) (by decide) (G.src_mem 0))
      (G.subset_EU (i := 2) (by decide) (G.src_mem 2)) (by rw [G.EU_singleton]; exact hseam)
  obtain ⟨hCY, hCP, hd₁, hu₁, hc₁, -, -⟩ :=
    G.crosscutChain A₁ B₁ (single G (G.arc 8)) (by decide) (by decide) hin₁
  rw [hJ₁] at hu₁ hc₁
  have nCY : G.EU ({8} ∪ {1, 0}) = G.EU {0, 1, 8} := congrArg G.EU (by decide)
  have nCP : G.EU ({8} ∪ {2, 7, 6}) = G.EU {2, 6, 7, 8} := congrArg G.EU (by decide)
  rw [nCY] at hCY hd₁ hu₁ hc₁
  rw [nCP] at hCP hd₁ hu₁ hc₁
  -- Y_0: x = S(0) (2), y = (1/2, 0) (1).
  have AY : IsArc (G.EU {1}) (G.v 2) (G.v 1) := single G (G.arc 1).symm
  have BY : IsArc (G.EU {0, 8}) (G.v 2) (G.v 1) :=
    G.isArc_insert (single G (G.arc 8).symm) (G.arc 0) (by decide) (by decide)
  have TY : IsArc (G.EU {10, 9}) (G.v 2) (G.v 1) :=
    G.isArc_insert (single G (G.arc 9)) (G.arc 10) (by decide) (by decide)
  have hJY : G.EU ({1} ∪ {0, 8}) = G.EU {0, 1, 8} := congrArg G.EU (by decide)
  have hinY : G.EU {10, 9} \ {G.v 2, G.v 1} ⊆ inside (G.EU ({1} ∪ {0, 8})) := by
    rw [hJY]
    refine G.relintChain_subset_inside hCY TY (by decide) (by decide)
      (G.subset_EU (i := 8) (by decide) (G.tgt_mem 8))
      (G.subset_EU (i := 1) (by decide) (G.src_mem 1)) ?_
    have e : G.EU {10, 9} = G.EU {9, 10} := congrArg G.EU (by decide)
    rw [e]; exact hY0
  obtain ⟨hY, hRY, hdY, huY, hcY, -, -⟩ := G.crosscutChain AY BY TY (by decide) (by decide) hinY
  rw [hJY] at huY hcY
  have nY : G.EU ({10, 9} ∪ {1}) = G.EU {1, 9, 10} := congrArg G.EU (by decide)
  have nRY : G.EU ({10, 9} ∪ {0, 8}) = G.EU {0, 8, 9, 10} := congrArg G.EU (by decide)
  rw [nY] at hY hdY huY hcY
  rw [nRY] at hRY hdY huY hcY
  -- P_0: x = S(0) (2), y = (0, h) (6).
  have AP : IsArc (G.EU {7, 2}) (G.v 2) (G.v 6) :=
    G.isArc_insert (single G (G.arc 2)) (G.arc 7).symm (by decide) (by decide)
  have BP : IsArc (G.EU {6, 8}) (G.v 2) (G.v 6) :=
    G.isArc_insert (single G (G.arc 8).symm) (G.arc 6).symm (by decide) (by decide)
  have TP : IsArc (G.EU {12, 11}) (G.v 2) (G.v 6) :=
    G.isArc_insert (single G (G.arc 11)) (G.arc 12) (by decide) (by decide)
  have hJP : G.EU ({7, 2} ∪ {6, 8}) = G.EU {2, 6, 7, 8} := congrArg G.EU (by decide)
  have hinP : G.EU {12, 11} \ {G.v 2, G.v 6} ⊆ inside (G.EU ({7, 2} ∪ {6, 8})) := by
    rw [hJP]
    refine G.relintChain_subset_inside hCP TP (by decide) (by decide)
      (G.subset_EU (i := 2) (by decide) (G.src_mem 2))
      (G.subset_EU (i := 6) (by decide) (G.src_mem 6)) ?_
    have e : G.EU {12, 11} = G.EU {11, 12} := congrArg G.EU (by decide)
    rw [e]; exact hP0
  obtain ⟨hP, hRP, hdP, huP, hcP, -, -⟩ := G.crosscutChain AP BP TP (by decide) (by decide) hinP
  rw [hJP] at huP hcP
  have nP : G.EU ({12, 11} ∪ {7, 2}) = G.EU {2, 7, 11, 12} := congrArg G.EU (by decide)
  have nRP : G.EU ({12, 11} ∪ {6, 8}) = G.EU {6, 8, 11, 12} := congrArg G.EU (by decide)
  rw [nP] at hP hdP huP hcP
  rw [nRP] at hRP hdP huP hcP
  -- assembly
  refine ⟨hQ, hB, hY, hP, hRY, hRP, ?_, ?_⟩
  · rw [← hc₀, ← hc₁, ← hcY, ← hcP]
    ext p; simp only [mem_union]; tauto
  · set IB := inside (G.EU {3, 4, 5, 7})
    set IY := inside (G.EU {1, 9, 10})
    set IP := inside (G.EU {2, 7, 11, 12})
    set IRY := inside (G.EU {0, 8, 9, 10})
    set IRP := inside (G.EU {6, 8, 11, 12})
    have sCY : inside (G.EU {0, 1, 8}) ⊆ inside (G.EU {0, 1, 2, 6, 7}) :=
      fun p hp => hu₁ ▸ Or.inl (Or.inl hp)
    have sCP : inside (G.EU {2, 6, 7, 8}) ⊆ inside (G.EU {0, 1, 2, 6, 7}) :=
      fun p hp => hu₁ ▸ Or.inl (Or.inr hp)
    have sY : IY ⊆ inside (G.EU {0, 1, 8}) := fun p hp => huY ▸ Or.inl (Or.inl hp)
    have sRY : IRY ⊆ inside (G.EU {0, 1, 8}) := fun p hp => huY ▸ Or.inl (Or.inr hp)
    have sP : IP ⊆ inside (G.EU {2, 6, 7, 8}) := fun p hp => huP ▸ Or.inl (Or.inl hp)
    have sRP : IRP ⊆ inside (G.EU {2, 6, 7, 8}) := fun p hp => huP ▸ Or.inl (Or.inr hp)
    have d01 : Disjoint IB IY := hd₀.mono_right (sY.trans sCY)
    have d02 : Disjoint IB IP := hd₀.mono_right (sP.trans sCP)
    have d03 : Disjoint IB IRY := hd₀.mono_right (sRY.trans sCY)
    have d04 : Disjoint IB IRP := hd₀.mono_right (sRP.trans sCP)
    have d12 : Disjoint IY IP := (hd₁.mono_left sY).mono_right sP
    have d13 : Disjoint IY IRY := hdY
    have d14 : Disjoint IY IRP := (hd₁.mono_left sY).mono_right sRP
    have d23 : Disjoint IP IRY := ((hd₁.mono_left sRY).mono_right sP).symm
    have d24 : Disjoint IP IRP := hdP
    have d34 : Disjoint IRY IRP := (hd₁.mono_left sRY).mono_right sRP
    intro i j hij
    fin_cases i <;> fin_cases j <;>
      simp only [Function.onFun, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val,
        Matrix.cons_val_zero, Matrix.cons_val_one] <;>
      first
      | exact absurd rfl hij
      | exact d01 | exact d02 | exact d03 | exact d04 | exact d12 | exact d13 | exact d14
      | exact d23 | exact d24 | exact d34
      | exact d01.symm | exact d02.symm | exact d03.symm | exact d04.symm | exact d12.symm
      | exact d13.symm | exact d14.symm | exact d23.symm | exact d24.symm | exact d34.symm

end L33.LemmaGInit
