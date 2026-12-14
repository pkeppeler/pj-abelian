import L33Topology.PackageGraph

/-!
# The modelling package, step 3: `hstruct` (A.5), `hL`, `hR`, `hseam`, and Lemma T (iv) (NOTES sec. 5.2)

With `G σ = gapGraph … σ`:
* `gap_hL`, `gap_hR`: `J (false :: σ) = (G σ).EU {6, 2, 1}` and `J (true :: σ) = (G σ).EU {7, 3, 4}`, from
  "chain = first arc ∪ shifted chain" (`chainSet_cons`) and "graph over `[x₁, x₃]` = over `[x₁, x₂]` ∪ over `[x₂, x₃]`";
* `gap_hstruct` (A.5): `J σ` lies in the descendants' hexagons and `σ`'s seam rectangle;
* `gap_hseam`: `J σ` meets the root seam arc (at `S(a_σ)`);
* **`cover_limit_pkg`**: Lemma T (iv) for the built graphs. The inputs left are the three Props (`FillLPS` (c),
  `FillPairs` (b), `SeamInput` (a)) and the group D placements `NodeHyps` (`hA1`, `hA2`, `hfillA`, `hfillD`).
-/

open Set Function

namespace L33.Pkg

open L33.G3 L33.Seam L33.Contact L33.LemmaTIter

theorem graphOn_union (f : ℝ → ℝ) {a b c : ℝ} (hab : a ≤ b) (hbc : b ≤ c) :
    graphOn f a c = graphOn f a b ∪ graphOn f b c := by
  ext p
  simp only [graphOn, mem_Icc, mem_union, mem_ofPred_eq]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    rcases le_total p.re b with h | h
    · exact Or.inl ⟨⟨h1, h⟩, h3⟩
    · exact Or.inr ⟨⟨h, h2⟩, h3⟩
  · rintro (⟨⟨h1, h2⟩, h3⟩ | ⟨⟨h1, h2⟩, h3⟩)
    · exact ⟨⟨h1, h2.trans hbc⟩, h3⟩
    · exact ⟨⟨hab.trans h1, h2⟩, h3⟩

theorem graphOn_mono (f : ℝ → ℝ) {a b a' b' : ℝ} (ha : a' ≤ a) (hb : b ≤ b') :
    graphOn f a b ⊆ graphOn f a' b' := fun _ ⟨⟨h1, h2⟩, h3⟩ => ⟨⟨ha.trans h1, h2.trans hb⟩, h3⟩

section cover
variable {F : Frame} {root : St} {Fl : Fills}
  (hF : F.Good) (hroot : Valid root) (hc : FillLPS F root Fl) (hb : FillPairs F root Fl) (hs : SeamInput root Fl)

theorem EU_six (G : PlaneGraph LemmaT.src LemmaT.tgt) :
    G.EU {0, 1, 2, 3, 4, 5} = G.E 0 ∪ G.E 1 ∪ G.E 2 ∪ G.E 3 ∪ G.E 4 ∪ G.E 5 := by
  simp only [G.EU_insert, G.EU_singleton]; ext p; simp only [mem_union]; tauto

theorem EU_three (G : PlaneGraph LemmaT.src LemmaT.tgt) (i j k : Fin 9) :
    G.EU {i, j, k} = G.E i ∪ G.E j ∪ G.E k := by
  simp only [G.EU_insert, G.EU_singleton]; ext p; simp only [mem_union]; tauto

theorem xK_child_false (σ : List Bool) :
    xK root (false :: σ) 3 = xK root σ 3 ∧ xK root (false :: σ) 5 = xK root σ 4 := by
  constructor
  · show (S (nd root (false :: σ))).re = (S (nd root σ)).re; rw [nd_cons]; rfl
  · show (Sb (nd root (false :: σ))).re = (S (nd root (true :: σ))).re; rw [nd_cons, nd_cons, Sb_gStep_false]

theorem xK_child_true (σ : List Bool) :
    xK root (true :: σ) 3 = xK root σ 4 ∧ xK root (true :: σ) 5 = xK root σ 5 := by
  constructor
  · rfl
  · show (Sb (nd root (true :: σ))).re = (Sb (nd root σ)).re; rw [nd_cons, Sb_gStep_true]

include hF hc hb hs in
/-- **`hL`** for the built graphs. -/
theorem gap_hL (σ : List Bool) :
    (gapGraph hF hroot hc hb hs (false :: σ)).EU {0, 1, 2, 3, 4, 5} = (gapGraph hF hroot hc hb hs σ).EU {6, 2, 1} := by
  rw [EU_six, EU_three]
  show EE root Fl (false :: σ) 0 ∪ EE root Fl (false :: σ) 1 ∪ EE root Fl (false :: σ) 2 ∪
    EE root Fl (false :: σ) 3 ∪ EE root Fl (false :: σ) 4 ∪ EE root Fl (false :: σ) 5 =
    EE root Fl σ 6 ∪ EE root Fl σ 2 ∪ EE root Fl σ 1
  simp only [EE, Matrix.cons_val, Fin.isValue]
  obtain ⟨e3, e5⟩ := xK_child_false (root := root) σ
  obtain ⟨l1, l2⟩ := xK_lt (σ := false :: σ) hroot
  rw [chainSet_cons Fl root true (false :: σ), chainSet_cons Fl root false (false :: σ),
    ← e3, ← e5, graphOn_union Fl.f l1.le l2.le]
  ext p; simp only [mem_union]; tauto

include hF hc hb hs in
/-- **`hR`** for the built graphs. -/
theorem gap_hR (σ : List Bool) :
    (gapGraph hF hroot hc hb hs (true :: σ)).EU {0, 1, 2, 3, 4, 5} = (gapGraph hF hroot hc hb hs σ).EU {7, 3, 4} := by
  rw [EU_six, EU_three]
  show EE root Fl (true :: σ) 0 ∪ EE root Fl (true :: σ) 1 ∪ EE root Fl (true :: σ) 2 ∪
    EE root Fl (true :: σ) 3 ∪ EE root Fl (true :: σ) 4 ∪ EE root Fl (true :: σ) 5 =
    EE root Fl σ 7 ∪ EE root Fl σ 3 ∪ EE root Fl σ 4
  simp only [EE, Matrix.cons_val, Fin.isValue]
  obtain ⟨e3, e5⟩ := xK_child_true (root := root) σ
  obtain ⟨l1, l2⟩ := xK_lt (σ := true :: σ) hroot
  rw [chainSet_cons Fl root true (true :: σ), chainSet_cons Fl root false (true :: σ),
    ← e3, ← e5, graphOn_union Fl.f l1.le l2.le]
  ext p; simp only [mem_union]; tauto

theorem AA_node {σ : List Bool} {i : Fin 9} {a : Lab} (ha : a ∈ AA σ i) : ∃ w, a.1 = w ++ σ := by
  rcases AA_cases ha with ⟨κ, -, rfl⟩ | ⟨d, b, j, -, rfl⟩
  · exact ⟨[], rfl⟩
  · exact ⟨List.replicate j d ++ [b], by simp⟩

include hF hc hb in
/-- **`hstruct` (A.5)** for the built graphs. -/
theorem gap_hstruct (σ : List Bool) :
    J (gapGraph hF hroot hc hb hs) σ ⊆ (⋃ q, F.hexF (gNode tau (σ.reverse ++ q) root)) ∪
      seamRect (gNode tau σ.reverse root) := by
  intro p hp
  have hp' : ∃ i : Fin 9, p ∈ EE root Fl σ i := by
    simp only [J, PlaneGraph.EU, mem_iUnion] at hp
    obtain ⟨i, -, hi⟩ := hp
    exact ⟨i, hi⟩
  obtain ⟨i, hpi⟩ := hp'
  rw [EE_decomp hs] at hpi
  rcases hpi with hpi | hpi
  · simp only [mem_iUnion, exists_prop] at hpi
    obtain ⟨a, ha, hpa⟩ := hpi
    obtain ⟨w, hw⟩ := AA_node ha
    refine Or.inl (mem_iUnion.mpr ⟨w.reverse, ?_⟩)
    have := hc.hex a hpa
    rwa [hw, nd, List.reverse_append] at this
  · right
    unfold PP at hpi
    split_ifs at hpi with h
    · obtain ⟨h3, h34⟩ := lohi_mem i h
      have hlo : xK root σ 3 ≤ xK root σ (lo i) := xK_le hroot (le_refl _) h3
      have hhi : xK root σ (Pkg.hi i) ≤ xK root σ 5 := xK_le hroot (h3.trans h34) (Fin.le_last _)
      exact hs.rect σ (graphOn_mono Fl.f hlo hhi hpi)
    · exact hpi.elim

include hF hc hb in
/-- **`hseam`** for the built graphs: `J σ` meets the root seam arc at `S(a_σ)`. -/
theorem gap_hseam (σ : List Bool) :
    (J (gapGraph hF hroot hc hb hs) σ ∩ (gapGraph hF hroot hc hb hs []).EU {2, 3}).Nonempty := by
  refine ⟨S (nd root σ), ?_, ?_⟩
  · have h := (gapGraph hF hroot hc hb hs σ).tgt_mem 1
    exact (gapGraph hF hroot hc hb hs σ).subset_EU (i := 1) (by decide) h
  · rw [(gapGraph hF hroot hc hb hs []).EU_insert, (gapGraph hF hroot hc hb hs []).EU_singleton]
    show S (nd root σ) ∈ EE root Fl [] 2 ∪ EE root Fl [] 3
    simp only [EE, Matrix.cons_val, Fin.isValue]
    obtain ⟨l1, l2⟩ := xK_lt (σ := []) hroot
    rw [← graphOn_union Fl.f l1.le l2.le]
    exact S_mem_seam hroot hs σ

include hF hc hb hs in
/-- **Lemma T (iv) for the built gap graphs.** Inputs: `FillLPS` (c), `FillPairs` (b), `SeamInput` (a), and the
group D placements `NodeHyps` at every node. A.5, A.6 and the E bookkeeping (`hL`, `hR`, `hseam`) are proved. -/
theorem cover_limit_pkg (hG : ∀ σ, NodeHyps (gapGraph hF hroot hc hb hs σ)) :
    inside (J (gapGraph hF hroot hc hb hs) []) = ⋃ σ, cells (gapGraph hF hroot hc hb hs) σ :=
  Frame.cover_limit hF hG (gap_hL hF hroot hc hb hs) (gap_hR hF hroot hc hb hs) hroot
    (gap_hstruct hF hroot hc hb hs) (gap_hseam hF hroot hc hb hs)

end cover

end L33.Pkg
