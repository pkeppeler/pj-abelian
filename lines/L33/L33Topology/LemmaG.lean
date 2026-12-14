import L33Topology.LemmaGInit
import L33Topology.LemmaGStep
import L33Topology.Nested

/-!
# C4: Lemma G (lines/L10/NOTES.md sec. 11.3, Steps 0-4)

The quadrant `Q` (here: the closed region `filledHull ∂Q` of the Jordan curve `∂Q` of the initial
plane graph) is the union of the corner and the closed regions of the listed pieces: the band `B`,
`Y_0`, `P_0`, and on each side, for every step `k = 0, 1, 2, ...` (that is `n = -1, -2, ...`), the
three pieces `G^Y(n, n+1)`, `G_W(n, n+1)`, `Y_n` (Y side) and `G^P(n, n+1)`, `G^L(n, n+1)`, `P_n`
(P side). Each piece is bounded by a Jordan curve, and the insides of the pieces are pairwise
disjoint.
-/

open Set Function Filter Topology Metric TauCeti

namespace L33.LemmaG

/-- The hypotheses of one step (`LemmaGStep.step`). -/
structure StepHyps (G : PlaneGraph LemmaGStep.src LemmaGStep.tgt) : Prop where
  ha : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty
  hb : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty
  hc : (G.EU {8, 9} ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty
  strip : ∃ Sg : Set ℂ, Convex ℝ Sg ∧ IsClosed Sg ∧ G.EU {1, 2, 7} ⊆ Sg ∧
    Disjoint (G.E 9 \ {G.v 1}) Sg

/-- The three pieces cut off in one step: `G^Y(n, n+1)`, `G_W(n, n+1)`, `Y_n`. -/
def stepPiece (G : PlaneGraph LemmaGStep.src LemmaGStep.tgt) : Fin 3 → Set ℂ :=
  ![G.EU {3, 4, 6}, G.EU {1, 2, 7}, G.EU {6, 7, 8, 9}]

theorem iUnion_fin3 (f : Fin 3 → Set ℂ) : (⋃ j, f j) = f 0 ∪ f 1 ∪ f 2 := by
  ext p
  simp only [mem_iUnion, mem_union, Fin.exists_fin_succ, Fin.succ_zero_eq_one,
    Fin.succ_one_eq_two, IsEmpty.exists_iff, or_false]
  tauto

/-- **One side of Lemma G** (Steps 2-3 on the Y side, Step 4 on the P side). -/
theorem side {G : ℕ → PlaneGraph LemmaGStep.src LemmaGStep.tgt} (hG : ∀ k, StepHyps (G k))
    (hmatch : ∀ k, (G (k + 1)).EU {0, 1, 2, 3, 4, 5} = (G k).EU {0, 5, 8, 9})
    {O : ℂ} (hO : ∀ k, (G k).v 0 = O) {ε : ℕ → ℝ}
    (hball : ∀ k, (G k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall O (ε k))
    (hε : Tendsto ε atTop (𝓝 0)) :
    (∀ k j, IsJordanCurve (stepPiece (G k) j)) ∧
      filledHull ((G 0).EU {0, 1, 2, 3, 4, 5}) =
        insert O (⋃ k, ⋃ j, filledHull (stepPiece (G k) j)) ∧
      (∀ k j, inside (stepPiece (G k) j) ⊆ inside ((G 0).EU {0, 1, 2, 3, 4, 5})) ∧
      (∀ k j k' j', (k, j) ≠ (k', j') →
        Disjoint (inside (stepPiece (G k) j)) (inside (stepPiece (G k') j'))) := by
  choose Sg hS1 hS2 hS3 hS4 using fun k => (hG k).strip
  have S := fun k =>
    LemmaGStep.step (G k) (hG k).ha (hG k).hb (hG k).hc (hS1 k) (hS2 k) (hS3 k) (hS4 k)
  set R : ℕ → Set ℂ := fun k => (G k).EU {0, 1, 2, 3, 4, 5} with hR
  have hRsucc : ∀ k, R (k + 1) = (G k).EU {0, 5, 8, 9} := hmatch
  have hsplit : ∀ k, filledHull (R k) =
      (⋃ j, filledHull (stepPiece (G k) j)) ∪ filledHull (R (k + 1)) := by
    intro k
    obtain ⟨-, -, -, -, -, hc, -⟩ := S k
    rw [iUnion_fin3, hRsucc]
    exact hc
  have hRO : ∀ k, O ∈ R k := fun k => by
    rw [← hO k]; exact (G k).subset_EU (i := 0) (by decide) ((G k).src_mem 0)
  have hRmono : ∀ k, inside (R (k + 1)) ⊆ inside (R k) := by
    intro k; rw [hRsucc]; exact (S k).2.2.2.2.2.2.2.2.2.1
  have hPin : ∀ k j, inside (stepPiece (G k) j) ⊆ inside (R k) := by
    intro k j
    obtain ⟨-, -, -, -, -, -, s1, s2, s3, -⟩ := S k
    fin_cases j
    exacts [s1, s2, s3]
  have hPR : ∀ k j, Disjoint (inside (stepPiece (G k) j)) (inside (R (k + 1))) := by
    intro k j
    rw [hRsucc]
    obtain ⟨-, -, -, -, -, -, -, -, -, -, -, -, d1, -, d2, d3⟩ := S k
    fin_cases j
    exacts [d1, d2, d3]
  have hPP : ∀ k j j', j ≠ j' →
      Disjoint (inside (stepPiece (G k) j)) (inside (stepPiece (G k) j')) := by
    intro k j j' hjj
    obtain ⟨-, -, -, -, -, -, -, -, -, -, d01, d02, -, d12, -, -⟩ := S k
    fin_cases j <;> fin_cases j' <;>
      first
      | exact absurd rfl hjj
      | exact d01 | exact d02 | exact d12 | exact d01.symm | exact d02.symm | exact d12.symm
  have hcov := nested_cover hsplit hRO hball hε
  have hmono0 : ∀ k, inside (R k) ⊆ inside (R 0) := by
    intro k
    induction k with
    | zero => exact subset_rfl
    | succ k ih => exact (hRmono k).trans ih
  refine ⟨fun k j => ?_, ?_, fun k j => (hPin k j).trans (hmono0 k),
    nested_disjoint hRmono hPin hPR hPP⟩
  · obtain ⟨-, h1, h2, h3, -⟩ := S k
    fin_cases j
    exacts [h1, h2, h3]
  · ext p
    by_cases hp : p = O
    · subst hp
      exact ⟨fun _ => mem_insert _ _, fun _ => subset_filledHull (hRO 0)⟩
    · constructor
      · intro h
        exact Or.inr (hcov.subset ⟨h, hp⟩).1
      · rintro (h | h)
        · exact absurd h hp
        · exact (hcov.symm.subset ⟨h, hp⟩).1

/-- The pieces of Lemma G. -/
inductive Piece
  | band
  | y0
  | p0
  | ystep (k : ℕ) (j : Fin 3)
  | pstep (k : ℕ) (j : Fin 3)

/-- The boundary curve of each piece. -/
def curve (G₀ : PlaneGraph LemmaGInit.src LemmaGInit.tgt)
    (GY GP : ℕ → PlaneGraph LemmaGStep.src LemmaGStep.tgt) : Piece → Set ℂ
  | .band => G₀.EU {3, 4, 5, 7}
  | .y0 => G₀.EU {1, 9, 10}
  | .p0 => G₀.EU {2, 7, 11, 12}
  | .ystep k j => stepPiece (GY k) j
  | .pstep k j => stepPiece (GP k) j

/-- **Lemma G (C4).** -/
theorem lemmaG (G₀ : PlaneGraph LemmaGInit.src LemmaGInit.tgt)
    (hband : (G₀.E 7 ∩ inside (G₀.EU {0, 1, 2, 3, 4, 5, 6})).Nonempty)
    (hseam : (G₀.E 8 ∩ inside (G₀.EU {0, 1, 2, 6, 7})).Nonempty)
    (hY0 : (G₀.EU {9, 10} ∩ inside (G₀.EU {0, 1, 8})).Nonempty)
    (hP0 : (G₀.EU {11, 12} ∩ inside (G₀.EU {2, 6, 7, 8})).Nonempty)
    (GY GP : ℕ → PlaneGraph LemmaGStep.src LemmaGStep.tgt)
    (hGY : ∀ k, StepHyps (GY k)) (hGP : ∀ k, StepHyps (GP k))
    (hY0match : (GY 0).EU {0, 1, 2, 3, 4, 5} = G₀.EU {0, 8, 9, 10})
    (hP0match : (GP 0).EU {0, 1, 2, 3, 4, 5} = G₀.EU {6, 8, 11, 12})
    (hYmatch : ∀ k, (GY (k + 1)).EU {0, 1, 2, 3, 4, 5} = (GY k).EU {0, 5, 8, 9})
    (hPmatch : ∀ k, (GP (k + 1)).EU {0, 1, 2, 3, 4, 5} = (GP k).EU {0, 5, 8, 9})
    (hYO : ∀ k, (GY k).v 0 = G₀.v 0) (hPO : ∀ k, (GP k).v 0 = G₀.v 0)
    {εY εP : ℕ → ℝ}
    (hYball : ∀ k, (GY k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall (G₀.v 0) (εY k))
    (hPball : ∀ k, (GP k).EU {0, 1, 2, 3, 4, 5} ⊆ closedBall (G₀.v 0) (εP k))
    (hεY : Tendsto εY atTop (𝓝 0)) (hεP : Tendsto εP atTop (𝓝 0)) :
    (∀ π, IsJordanCurve (curve G₀ GY GP π)) ∧
      filledHull (G₀.EU {0, 1, 2, 3, 4, 5, 6}) =
        insert (G₀.v 0) (⋃ π, filledHull (curve G₀ GY GP π)) ∧
      Pairwise (Disjoint on fun π => inside (curve G₀ GY GP π)) := by
  obtain ⟨_, hJB, hJY0, hJP0, _, _, hcov, hdisj⟩ := LemmaGInit.init G₀ hband hseam hY0 hP0
  obtain ⟨sYJ, sYcov, sYin, sYd⟩ := side hGY hYmatch hYO hYball hεY
  obtain ⟨sPJ, sPcov, sPin, sPd⟩ := side hGP hPmatch hPO hPball hεP
  rw [hY0match] at sYcov sYin
  rw [hP0match] at sPcov sPin
  refine ⟨fun π => ?_, ?_, ?_⟩
  · cases π with
    | band => exact hJB
    | y0 => exact hJY0
    | p0 => exact hJP0
    | ystep k j => exact sYJ k j
    | pstep k j => exact sPJ k j
  · have hOQ : G₀.v 0 ∈ filledHull (G₀.EU {0, 1, 2, 3, 4, 5, 6}) :=
      subset_filledHull (G₀.subset_EU (i := 0) (by decide) (G₀.src_mem 0))
    ext p
    constructor
    · intro hp
      rw [hcov] at hp
      rcases hp with (((h | h) | h) | h) | h
      · exact Or.inr (mem_iUnion.mpr ⟨.band, h⟩)
      · exact Or.inr (mem_iUnion.mpr ⟨.y0, h⟩)
      · exact Or.inr (mem_iUnion.mpr ⟨.p0, h⟩)
      · rw [sYcov] at h
        rcases h with h | h
        · exact Or.inl h
        · obtain ⟨k, hk⟩ := mem_iUnion.mp h
          obtain ⟨j, hj⟩ := mem_iUnion.mp hk
          exact Or.inr (mem_iUnion.mpr ⟨.ystep k j, hj⟩)
      · rw [sPcov] at h
        rcases h with h | h
        · exact Or.inl h
        · obtain ⟨k, hk⟩ := mem_iUnion.mp h
          obtain ⟨j, hj⟩ := mem_iUnion.mp hk
          exact Or.inr (mem_iUnion.mpr ⟨.pstep k j, hj⟩)
    · rintro (rfl | hp)
      · exact hOQ
      · obtain ⟨π, hπ⟩ := mem_iUnion.mp hp
        rw [hcov]
        cases π with
        | band => exact Or.inl (Or.inl (Or.inl (Or.inl hπ)))
        | y0 => exact Or.inl (Or.inl (Or.inl (Or.inr hπ)))
        | p0 => exact Or.inl (Or.inl (Or.inr hπ))
        | ystep k j =>
          refine Or.inl (Or.inr ?_)
          rw [sYcov]
          exact Or.inr (mem_iUnion.mpr ⟨k, mem_iUnion.mpr ⟨j, hπ⟩⟩)
        | pstep k j =>
          refine Or.inr ?_
          rw [sPcov]
          exact Or.inr (mem_iUnion.mpr ⟨k, mem_iUnion.mpr ⟨j, hπ⟩⟩)
  · -- each piece lies in one of the five first regions
    set I0 : Fin 5 → Set ℂ := ![inside (G₀.EU {3, 4, 5, 7}), inside (G₀.EU {1, 9, 10}),
      inside (G₀.EU {2, 7, 11, 12}), inside (G₀.EU {0, 8, 9, 10}),
      inside (G₀.EU {6, 8, 11, 12})] with hI0
    let top : Piece → Fin 5
      | .band => 0
      | .y0 => 1
      | .p0 => 2
      | .ystep _ _ => 3
      | .pstep _ _ => 4
    have hsub : ∀ π, inside (curve G₀ GY GP π) ⊆ I0 (top π) := by
      intro π
      cases π with
      | band => exact subset_rfl
      | y0 => exact subset_rfl
      | p0 => exact subset_rfl
      | ystep k j => exact sYin k j
      | pstep k j => exact sPin k j
    intro π π' hne
    by_cases ht : top π = top π'
    · cases π <;> cases π' <;> simp only [top] at ht <;>
        try (first | exact absurd rfl hne | exact absurd ht (by decide))
      · rename_i k j k' j'
        exact sYd k j k' j' (fun h => hne (by simp_all))
      · rename_i k j k' j'
        exact sPd k j k' j' (fun h => hne (by simp_all))
    · exact (hdisj ht).mono (hsub π) (hsub π')

end L33.LemmaG
