import L33Topology.PlaneGraph

/-!
# C4, one induction step of Lemma G (lines/L10/NOTES.md sec. 11.3, Step 2)

The plane graph of one step on the Y side (the P side is the same graph with the left wall).

Vertices (`Fin 7`): `0 = corner (0, 0)`, `1 = (w_n, 0)`, `2 = (w_{n+1}, 0)`, `3 = z_{n,n+1}`,
`4 = S(n+1)`, `5 = S(n)`, `6 = z_{n-1,n}`.

Edges (`Fin 10`):
| i | NOTES name | from → to |
|---|---|---|
| 0 | top wall [0, w_n] | corner → (w_n, 0) |
| 1 | top wall [w_n, w_{n+1}] | (w_n, 0) → (w_{n+1}, 0) |
| 2 | Gamma^W_{Y_{n+1}}(n) | (w_{n+1}, 0) → z_{n,n+1} |
| 3 | Gamma^S_{Y_{n+1}}(n) | z_{n,n+1} → S(n+1) |
| 4 | seam S([n, n+1]) | S(n+1) → S(n) |
| 5 | seam from S(n) to the corner | S(n) → corner |
| 6 | cut (a) = Gamma^S_{Y_n}(n+1) | z_{n,n+1} → S(n) |
| 7 | cut (b) = Gamma^W_{Y_n}(n+1) | z_{n,n+1} → (w_n, 0) |
| 8 | first half of cut (c) = Gamma^S_{Y_n}(n-1) | S(n) → z_{n-1,n} |
| 9 | second half of cut (c) = Gamma^W_{Y_n}(n-1) | z_{n-1,n} → (w_n, 0) |

Regions: `R_{n+1} = E0 ∪ ... ∪ E5`, `G^Y(n, n+1) = E3 ∪ E4 ∪ E6`, `G_W(n, n+1) = E1 ∪ E2 ∪ E7`,
`Y_n = E6 ∪ E7 ∪ E8 ∪ E9`, `R_n = E0 ∪ E5 ∪ E8 ∪ E9`.
-/

open Set Function TauCeti

namespace L33.LemmaGStep

/-- Edge sources. -/
def src : Fin 10 → Fin 7 := ![0, 1, 2, 3, 4, 5, 3, 3, 5, 6]
/-- Edge targets. -/
def tgt : Fin 10 → Fin 7 := ![1, 2, 3, 4, 5, 0, 5, 1, 6, 1]

variable (G : PlaneGraph src tgt)

theorem single {i : Fin 10} {x y : ℂ} (h : IsArc (G.E i) x y) : IsArc (G.EU {i}) x y := by
  rw [G.EU_singleton]; exact h

theorem e0 : IsArc (G.E 0) (G.v 0) (G.v 1) := G.arc 0
theorem e1 : IsArc (G.E 1) (G.v 1) (G.v 2) := G.arc 1
theorem e2 : IsArc (G.E 2) (G.v 2) (G.v 3) := G.arc 2
theorem e3 : IsArc (G.E 3) (G.v 3) (G.v 4) := G.arc 3
theorem e4 : IsArc (G.E 4) (G.v 4) (G.v 5) := G.arc 4
theorem e5 : IsArc (G.E 5) (G.v 5) (G.v 0) := G.arc 5
theorem e6 : IsArc (G.E 6) (G.v 3) (G.v 5) := G.arc 6
theorem e7 : IsArc (G.E 7) (G.v 3) (G.v 1) := G.arc 7
theorem e8 : IsArc (G.E 8) (G.v 5) (G.v 6) := G.arc 8
theorem e9 : IsArc (G.E 9) (G.v 6) (G.v 1) := G.arc 9

theorem jordan_R : IsJordanCurve (G.EU {0, 1, 2, 3, 4, 5}) := by
  -- corner → w_n → w_{n+1} → z → S(n+1), and corner → S(n) → S(n+1)
  have p := G.isArc_insert (G.isArc_insert (G.isArc_insert (single G (e0 G)) (e1 G) (by decide)
    (by decide)) (e2 G) (by decide) (by decide)) (e3 G) (by decide) (by decide)
  have q := G.isArc_insert (single G (e5 G).symm) (e4 G).symm (by decide) (by decide)
  have h := p.isJordanCurve_union q (by
    have := G.inter_EU_subset_of_disjoint (S := {3, 2, 1, 0}) (T := {4, 5})
      (W := {0, 4}) (by decide) (by decide)
    simpa using this)
  rw [← G.EU_union] at h
  have e : G.EU ({3, 2, 1, 0} ∪ {4, 5}) = G.EU {0, 1, 2, 3, 4, 5} := congrArg G.EU (by decide)
  rwa [e] at h

/-- **Lemma G, Step 2, one step.** Hypotheses beyond the plane graph:
* `ha`, `hb`, `hc`: cuts (a), (b), (c) meet the inside of `R_{n+1}` (NOTES: "(a) leaves S(n)
  ... into the Y side", "(b) leaves (w_n, 0) ... into η > 0", "cut (c) ... enters"; derivable
  from the local picture by `L33.meets_inside_of_local_sides`);
* `hSg` (referee 3a B1 fix, from (B1)): `G_W(n, n+1)` lies in a closed convex set `Sg` (the strip
  `w_n ≤ ξ ≤ w_{n+1}`) that the wall chain of (c), minus `(w_n, 0)`, misses.
Conclusion: the five curves are Jordan curves; the closed region of `R_{n+1}` is the union of the
closed regions of `G^Y(n, n+1)`, `G_W(n, n+1)`, `Y_n`, `R_n`; their insides lie in the inside of
`R_{n+1}` and are pairwise disjoint. -/
theorem step
    (ha : (G.E 6 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hb : (G.E 7 ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    (hc : (G.EU {8, 9} ∩ inside (G.EU {0, 1, 2, 3, 4, 5})).Nonempty)
    {Sg : Set ℂ} (hSgc : Convex ℝ Sg) (hSgcl : IsClosed Sg) (hGW : G.EU {1, 2, 7} ⊆ Sg)
    (hSg9 : Disjoint (G.E 9 \ {G.v 1}) Sg) :
    IsJordanCurve (G.EU {0, 1, 2, 3, 4, 5}) ∧ IsJordanCurve (G.EU {3, 4, 6}) ∧
      IsJordanCurve (G.EU {1, 2, 7}) ∧ IsJordanCurve (G.EU {6, 7, 8, 9}) ∧
      IsJordanCurve (G.EU {0, 5, 8, 9}) ∧
      filledHull (G.EU {0, 1, 2, 3, 4, 5}) = filledHull (G.EU {3, 4, 6}) ∪
        filledHull (G.EU {1, 2, 7}) ∪ filledHull (G.EU {6, 7, 8, 9}) ∪
        filledHull (G.EU {0, 5, 8, 9}) ∧
      inside (G.EU {3, 4, 6}) ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) ∧
      inside (G.EU {1, 2, 7}) ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) ∧
      inside (G.EU {6, 7, 8, 9}) ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) ∧
      inside (G.EU {0, 5, 8, 9}) ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) ∧
      Disjoint (inside (G.EU {3, 4, 6})) (inside (G.EU {1, 2, 7})) ∧
      Disjoint (inside (G.EU {3, 4, 6})) (inside (G.EU {6, 7, 8, 9})) ∧
      Disjoint (inside (G.EU {3, 4, 6})) (inside (G.EU {0, 5, 8, 9})) ∧
      Disjoint (inside (G.EU {1, 2, 7})) (inside (G.EU {6, 7, 8, 9})) ∧
      Disjoint (inside (G.EU {1, 2, 7})) (inside (G.EU {0, 5, 8, 9})) ∧
      Disjoint (inside (G.EU {6, 7, 8, 9})) (inside (G.EU {0, 5, 8, 9})) := by
  have hJ := jordan_R G
  have mem1 : G.v 1 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 0) (by decide) (G.tgt_mem 0)
  have mem3 : G.v 3 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 3) (by decide) (G.src_mem 3)
  have mem5 : G.v 5 ∈ G.EU {0, 1, 2, 3, 4, 5} := G.subset_EU (i := 5) (by decide) (G.src_mem 5)
  have v1notGY : G.v 1 ∉ G.EU {4, 3} :=
    G.v_notMem_EU (k := 1) (j := 0) (Or.inr rfl) (by decide) (by decide)
  -- Cut (a): from z (3) to S(n) (5).
  have A₁ : IsArc (G.EU {4, 3}) (G.v 3) (G.v 5) :=
    G.isArc_insert (single G (e3 G)) (e4 G) (by decide) (by decide)
  have B₁ : IsArc (G.EU {5, 0, 1, 2}) (G.v 3) (G.v 5) :=
    G.isArc_insert (G.isArc_insert (G.isArc_insert (single G (e2 G).symm) (e1 G).symm (by decide)
      (by decide)) (e0 G).symm (by decide) (by decide)) (e5 G).symm (by decide) (by decide)
  have hJ₁ : G.EU ({4, 3} ∪ {5, 0, 1, 2}) = G.EU {0, 1, 2, 3, 4, 5} := congrArg G.EU (by decide)
  have hin₁ : G.EU {6} \ {G.v 3, G.v 5} ⊆ inside (G.EU ({4, 3} ∪ {5, 0, 1, 2})) := by
    rw [hJ₁]
    exact G.relintChain_subset_inside hJ (single G (e6 G)) (by decide) (by decide) mem3 mem5
      (by rw [G.EU_singleton]; exact ha)
  obtain ⟨_, hrest1, hd₁, hu₁, hc₁, hfa₁, -⟩ :=
    G.crosscutChain A₁ B₁ (single G (e6 G)) (by decide) (by decide) hin₁
  rw [hJ₁] at hu₁ hc₁ hfa₁
  -- the relative interior of an edge or chain ending at `(w_n, 0)` cannot lie inside `G^Y`
  have notGY : ∀ (S₀ : Finset (Fin 10)) (x : Fin 7), IsArc (G.EU S₀) (G.v x) (G.v 1) →
      ¬ (G.EU S₀ \ {G.v x, G.v 1} ⊆ inside (G.EU ({6} ∪ {4, 3}))) := by
    intro S₀ x harc hsub
    have hcl : closure (G.EU S₀ \ {G.v x, G.v 1}) ⊆ filledHull (G.EU ({6} ∪ {4, 3})) := by
      have hJY : IsJordanCurve (G.EU ({6} ∪ {4, 3})) := by
        obtain ⟨h, -⟩ := G.crosscutChain A₁ B₁ (single G (e6 G)) (by decide) (by decide) hin₁
        exact h
      exact closure_minimal (hsub.trans sdiff_subset) hJY.isClosed.isClosed_filledHull
    have := hcl harc.right_mem_closure_relint
    exact v1notGY (hfa₁ ▸ ⟨this, mem1⟩)
  -- Cut (b): from z (3) to (w_n, 0) (1), in the rest after (a).
  have A₂ : IsArc (G.EU {1, 2}) (G.v 3) (G.v 1) :=
    G.isArc_insert (single G (e2 G).symm) (e1 G).symm (by decide) (by decide)
  have B₂ : IsArc (G.EU {0, 5, 6}) (G.v 3) (G.v 1) :=
    G.isArc_insert (G.isArc_insert (single G (e6 G)) (e5 G) (by decide) (by decide)) (e0 G)
      (by decide) (by decide)
  have hJ₂ : G.EU ({1, 2} ∪ {0, 5, 6}) = G.EU ({6} ∪ {5, 0, 1, 2}) := congrArg G.EU (by decide)
  have hr7 : G.EU {7} \ {G.v 3, G.v 1} ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) :=
    G.relintChain_subset_inside hJ (single G (e7 G)) (by decide) (by decide) mem3 mem1
      (by rw [G.EU_singleton]; exact hb)
  have hin₂ : G.EU {7} \ {G.v 3, G.v 1} ⊆ inside (G.EU ({1, 2} ∪ {0, 5, 6})) := by
    rw [hJ₂]
    have hd6 : Disjoint (G.EU {7} \ {G.v 3, G.v 1}) (G.EU {6}) := by
      rw [disjoint_left]
      rintro p ⟨hp, hpe⟩ hp6
      have := G.inter_EU_subset_of_disjoint (S := {7}) (T := {6}) (W := {3, 1}) (by decide)
        (by decide) ⟨hp, hp6⟩
      apply hpe; simpa using this
    have hsub : G.EU {7} \ {G.v 3, G.v 1} ⊆
        inside (G.EU ({6} ∪ {4, 3})) ∪ inside (G.EU ({6} ∪ {5, 0, 1, 2})) := by
      intro p hp
      have hpR := hr7 hp
      rw [← hu₁] at hpR
      rcases hpR with h | h
      · exact h
      · exact absurd h.1 (hd6.notMem_of_mem_left hp)
    obtain ⟨hJY, -⟩ := G.crosscutChain A₁ B₁ (single G (e6 G)) (by decide) (by decide) hin₁
    rcases (single G (e7 G)).isPreconnected_relint.subset_or_subset
      (isOpen_inside hJY.isClosed) (isOpen_inside hrest1.isClosed) hd₁ hsub with h | h
    · exact absurd h (notGY {7} 3 (single G (e7 G)))
    · exact h
  obtain ⟨_, hrest2, hd₂, hu₂, hc₂, -, -⟩ :=
    G.crosscutChain A₂ B₂ (single G (e7 G)) (by decide) (by decide) hin₂
  rw [hJ₂] at hu₂ hc₂
  -- Cut (c): from S(n) (5) through z_{n-1,n} (6) to (w_n, 0) (1).
  have A₃ : IsArc (G.EU {7, 6}) (G.v 5) (G.v 1) :=
    G.isArc_insert (single G (e6 G).symm) (e7 G) (by decide) (by decide)
  have B₃ : IsArc (G.EU {0, 5}) (G.v 5) (G.v 1) :=
    G.isArc_insert (single G (e5 G)) (e0 G) (by decide) (by decide)
  have T₃ : IsArc (G.EU {9, 8}) (G.v 5) (G.v 1) :=
    G.isArc_insert (single G (e8 G)) (e9 G) (by decide) (by decide)
  have hJ₃ : G.EU ({7, 6} ∪ {0, 5}) = G.EU ({7} ∪ {0, 5, 6}) := congrArg G.EU (by decide)
  have hrc : G.EU {9, 8} \ {G.v 5, G.v 1} ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) := by
    refine G.relintChain_subset_inside hJ T₃ (by decide) (by decide) mem5 mem1 ?_
    have e : G.EU {9, 8} = G.EU {8, 9} := congrArg G.EU (by decide)
    rw [e]; exact hc
  have hd6 : Disjoint (G.EU {9, 8} \ {G.v 5, G.v 1}) (G.EU {6}) := by
    rw [disjoint_left]
    rintro p ⟨hp, hpe⟩ hpj
    have := G.inter_EU_subset_of_disjoint (S := {9, 8}) (T := {6}) (W := {5, 1})
      (by decide) (by decide) ⟨hp, hpj⟩
    apply hpe; simpa using this
  have hd7 : Disjoint (G.EU {9, 8} \ {G.v 5, G.v 1}) (G.EU {7}) := by
    rw [disjoint_left]
    rintro p ⟨hp, hpe⟩ hpj
    have := G.inter_EU_subset_of_disjoint (S := {9, 8}) (T := {7}) (W := {5, 1})
      (by decide) (by decide) ⟨hp, hpj⟩
    apply hpe; simpa using this
  have hin₃ : G.EU {9, 8} \ {G.v 5, G.v 1} ⊆ inside (G.EU ({7, 6} ∪ {0, 5})) := by
    rw [hJ₃]
    obtain ⟨hJY, -⟩ := G.crosscutChain A₁ B₁ (single G (e6 G)) (by decide) (by decide) hin₁
    obtain ⟨hJW, -⟩ := G.crosscutChain A₂ B₂ (single G (e7 G)) (by decide) (by decide) hin₂
    -- first: inside the rest after (a)
    have hsub1 : G.EU {9, 8} \ {G.v 5, G.v 1} ⊆
        inside (G.EU ({6} ∪ {4, 3})) ∪ inside (G.EU ({6} ∪ {5, 0, 1, 2})) := by
      intro p hp
      have hpR := hrc hp
      rw [← hu₁] at hpR
      rcases hpR with h | h
      · exact h
      · exact absurd h.1 (hd6.notMem_of_mem_left hp)
    have h1 : G.EU {9, 8} \ {G.v 5, G.v 1} ⊆ inside (G.EU ({6} ∪ {5, 0, 1, 2})) := by
      rcases T₃.isPreconnected_relint.subset_or_subset (isOpen_inside hJY.isClosed)
        (isOpen_inside hrest1.isClosed) hd₁ hsub1 with h | h
      · exact absurd h (notGY {9, 8} 5 T₃)
      · exact h
    -- then: inside the rest after (b)
    have hsub2 : G.EU {9, 8} \ {G.v 5, G.v 1} ⊆
        inside (G.EU ({7} ∪ {1, 2})) ∪ inside (G.EU ({7} ∪ {0, 5, 6})) := by
      intro p hp
      have hpR := h1 hp
      rw [← hu₂] at hpR
      rcases hpR with h | h
      · exact h
      · exact absurd h.1 (hd7.notMem_of_mem_left hp)
    rcases T₃.isPreconnected_relint.subset_or_subset (isOpen_inside hJW.isClosed)
      (isOpen_inside hrest2.isClosed) hd₂ hsub2 with h | h
    · exfalso
      -- a point of the wall chain of (c) would lie in G_W ⊆ Sg
      obtain ⟨p, hp9, hpne⟩ := (e9 G).nonempty_relint
      have hp5 : p ≠ G.v 5 := by
        intro hp5
        exact G.v_notMem_EU (k := 5) (j := 5) (S := {9}) (Or.inl rfl) (by decide) (by decide)
          (by rw [G.EU_singleton, ← hp5]; exact hp9)
      have hp1 : p ≠ G.v 1 := fun h' => hpne (Or.inr h')
      have hpc : p ∈ G.EU {9, 8} \ {G.v 5, G.v 1} :=
        ⟨G.subset_EU (i := 9) (by decide) hp9, by rintro (h' | h') <;> contradiction⟩
      have hpW := (h hpc).1
      have hWSg : filledHull (G.EU ({7} ∪ {1, 2})) ⊆ Sg := by
        have e : G.EU ({7} ∪ {1, 2}) = G.EU {1, 2, 7} := congrArg G.EU (by decide)
        rw [e]
        exact (filledHull_subset_closedConvexHull ⟨G.v 1, G.subset_EU (i := 1) (by decide)
          (G.src_mem 1)⟩).trans (closedConvexHull_min hGW hSgc hSgcl)
      exact hSg9.notMem_of_mem_left ⟨hp9, hp1⟩ (hWSg hpW)
    · exact h
  obtain ⟨hY, hR, hd₃, hu₃, hc₃, -, -⟩ :=
    G.crosscutChain A₃ B₃ T₃ (by decide) (by decide) hin₃
  rw [hJ₃] at hu₃ hc₃
  obtain ⟨hJY, -⟩ := G.crosscutChain A₁ B₁ (single G (e6 G)) (by decide) (by decide) hin₁
  obtain ⟨hJW, -⟩ := G.crosscutChain A₂ B₂ (single G (e7 G)) (by decide) (by decide) hin₂
  -- normalise the finsets
  have nY : G.EU ({6} ∪ {4, 3}) = G.EU {3, 4, 6} := congrArg G.EU (by decide)
  have n1 : G.EU ({6} ∪ {5, 0, 1, 2}) = G.EU ({6} ∪ {5, 0, 1, 2}) := rfl
  have nW : G.EU ({7} ∪ {1, 2}) = G.EU {1, 2, 7} := congrArg G.EU (by decide)
  have nYn : G.EU ({9, 8} ∪ {7, 6}) = G.EU {6, 7, 8, 9} := congrArg G.EU (by decide)
  have nRn : G.EU ({9, 8} ∪ {0, 5}) = G.EU {0, 5, 8, 9} := congrArg G.EU (by decide)
  rw [nY] at hJY hd₁ hu₁ hc₁
  rw [nW] at hJW hd₂ hu₂ hc₂
  rw [nYn] at hY hd₃ hu₃ hc₃
  rw [nRn] at hR hd₃ hu₃ hc₃
  have s1 : inside (G.EU ({6} ∪ {5, 0, 1, 2})) ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) :=
    fun p hp => hu₁ ▸ Or.inl (Or.inr hp)
  have sY : inside (G.EU {3, 4, 6}) ⊆ inside (G.EU {0, 1, 2, 3, 4, 5}) :=
    fun p hp => hu₁ ▸ Or.inl (Or.inl hp)
  have s2 : inside (G.EU ({7} ∪ {0, 5, 6})) ⊆ inside (G.EU ({6} ∪ {5, 0, 1, 2})) :=
    fun p hp => hu₂ ▸ Or.inl (Or.inr hp)
  have sW : inside (G.EU {1, 2, 7}) ⊆ inside (G.EU ({6} ∪ {5, 0, 1, 2})) :=
    fun p hp => hu₂ ▸ Or.inl (Or.inl hp)
  have sYn : inside (G.EU {6, 7, 8, 9}) ⊆ inside (G.EU ({7} ∪ {0, 5, 6})) :=
    fun p hp => hu₃ ▸ Or.inl (Or.inl hp)
  have sRn : inside (G.EU {0, 5, 8, 9}) ⊆ inside (G.EU ({7} ∪ {0, 5, 6})) :=
    fun p hp => hu₃ ▸ Or.inl (Or.inr hp)
  refine ⟨hJ, hJY, hJW, hY, hR, ?_, sY, sW.trans s1, sYn.trans (s2.trans s1),
    sRn.trans (s2.trans s1), hd₁.mono_right sW, hd₁.mono_right (sYn.trans s2),
    hd₁.mono_right (sRn.trans s2), hd₂.mono_right sYn, hd₂.mono_right sRn, hd₃⟩
  rw [← hc₁, ← hc₂, ← hc₃]
  ext p; simp only [mem_union]; tauto

end L33.LemmaGStep
