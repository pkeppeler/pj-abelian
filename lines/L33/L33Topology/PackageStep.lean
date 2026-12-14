import L33Topology.PackageCover
import L33Topology.PackageWall
import L33Topology.LemmaGStep

/-!
# The modelling package, step 4 (iii): the Lemma G step graphs (N 11.3 Step 2), Y side

Unit intervals `[n, n+1]`, `n = -(k+1)`, `k = 0, 1, …`: seam-side unit roots `U k : St` (frame `F`), top-wall unit
roots `W k : WSt`, seam fill families `SF k`, wall fill families `WF k`, and one seam function `f`.

The step graph `stepGraph k` (numbering of `LemmaGStep`): vertices `corner = 0`, `(w_n, 0) = wA (W k)`,
`(w_{n+1}, 0) = wB (W k)`, `z_{n,n+1} = F.zf (U k)`, `S(n+1) = Sb (U k)`, `S(n) = S (U k)`, `z_{n-1,n} = F.zf (U (k+1))`;
edges: the wall segments `[0, w_n]`, `[w_n, w_{n+1}]`; `Γ^W_{Y_{n+1}}(n)` = wall chain `true` of `W k`;
`Γ^S_{Y_{n+1}}(n)` = seam chain `true` of `U k`; the seam over `[S(n), S(n+1)]` and over `[0, S(n)]`; cut (a)
`Γ^S_{Y_n}(n+1)` = seam chain `false` of `U k`; cut (b) `Γ^W_{Y_n}(n+1)` = wall chain `false` of `W k`; cut (c)
`Γ^S_{Y_n}(n-1)`, `Γ^W_{Y_n}(n-1)` = the `true` chains of `U (k+1)`, `W (k+1)`.

Inputs (besides the per-unit Props of steps 1 and 4 (i)):
* `QUnits` (A.7, (a), contact identification): adjacency of consecutive units (`S(n)` and `(w_n, 0)` shared), the
  seam-Y and top-wall families have the same contact at `z_{n,n+1}`, one continuous seam `f` with `f 0 = 0`, (E3)
  `f > 0` on `(0, S(0)]`, and positivity of `w_n`, `S(n)`.
* `QPairs` (b), each field a named cross-family or cross-unit statement: (gamma_Y) seam fills of different units are
  disjoint; (alpha_Y) seam and wall fills meet only at the shared contact of their own unit; (E3)/(beta3) seam fills
  miss the top wall and wall fills miss the seam; (G2c-side)(2) seam fills miss the whole seam.
* Proved, not assumed ((B1) is exact algebra, `whex_strip`): wall fills of different units are disjoint (`wallB1`),
  and wall fills miss the top wall (`wallOffWall`).
-/

open Set Function

namespace L33.Pkg

open L33.G3 L33.Seam L33.Contact L33.Wall

/-- The data of one side of Lemma G. -/
structure QData where
  F : Frame
  U : ℕ → St
  W : ℕ → WSt
  SF : ℕ → Fills
  WF : ℕ → Fills
  f : ℝ → ℝ

section defs
variable (Q : QData)

/-- The seam from the corner to `S(0)`. -/
noncomputable def seamAll : Set ℂ := graphOn Q.f 0 (Sb (Q.U 0)).re

/-- The top wall from the corner to `(w_0, 0)`. -/
def wallAll : Set ℂ := graphOn (fun _ => 0) 0 (Q.W 0).wb

/-- **A.7, (a), contact identification**: how the units fit together, and the seam. -/
structure QUnits : Prop where
  hU : ∀ k, Valid (Q.U k)
  hW : ∀ k, (Q.W k).Valid
  sf : ∀ k, (Q.SF k).f = Q.f
  adjS : ∀ k, Sb (Q.U (k + 1)) = S (Q.U k)
  adjW : ∀ k, (Q.W (k + 1)).wb = (Q.W k).wa
  zid : ∀ k, wz (Q.W k) = Q.F.zf (Q.U k)
  wpos : ∀ k, 0 < (Q.W k).wa
  Spos : ∀ k, 0 < (S (Q.U k)).re
  cont : ContinuousOn Q.f (Icc 0 (Sb (Q.U 0)).re)
  f0 : Q.f 0 = 0
  E3 : ∀ ξ, 0 < ξ → ξ ≤ (Sb (Q.U 0)).re → 0 < Q.f ξ

/-- **(b) cross-family and cross-unit pair statements.** -/
structure QPairs : Prop where
  /-- (gamma_Y), L10 11.2 / L11. -/
  gammaY : ∀ k k' a a', k ≠ k' → Disjoint ((Q.SF k).arc a) ((Q.SF k').arc a')
  /-- (alpha_Y) with N 9.2: the pair at `z_{n,n+1}` meets only there. -/
  alphaSame : ∀ k a a', (Q.SF k).arc a ∩ (Q.WF k).arc a' ⊆ {Q.F.zf (Q.U k)}
  /-- (alpha_Y): seam-Y and top-wall fills of different units are disjoint. -/
  alphaDiff : ∀ k k' a a', k ≠ k' → Disjoint ((Q.SF k).arc a) ((Q.WF k').arc a')
  /-- (E3), (beta3): seam material is off the top wall. -/
  seamOffWall : ∀ k a, Disjoint ((Q.SF k).arc a) (wallAll Q)
  /-- (beta3), (B1): wall material is off the seam. -/
  wallOffSeam : ∀ k a, Disjoint ((Q.WF k).arc a) (seamAll Q)
  /-- (G2c-side)(2): seam fills miss the whole seam. -/
  seamOffSeam : ∀ k a, Disjoint ((Q.SF k).arc a) (seamAll Q)

/-- Vertices of step `k`. -/
noncomputable def stepV (k : ℕ) : Fin 7 → ℂ :=
  ![0, wA (Q.W k), wB (Q.W k), Q.F.zf (Q.U k), Sb (Q.U k), S (Q.U k), Q.F.zf (Q.U (k + 1))]

/-- Edges of step `k`. -/
noncomputable def stepE (k : ℕ) : Fin 10 → Set ℂ :=
  ![graphOn (fun _ => 0) 0 (Q.W k).wa, graphOn (fun _ => 0) (Q.W k).wa (Q.W k).wb,
    wchainSet (Q.WF k) (Q.W k) true [], chainSet (Q.SF k) (Q.U k) true [],
    graphOn Q.f (S (Q.U k)).re (Sb (Q.U k)).re, graphOn Q.f 0 (S (Q.U k)).re,
    chainSet (Q.SF k) (Q.U k) false [], wchainSet (Q.WF k) (Q.W k) false [],
    chainSet (Q.SF (k + 1)) (Q.U (k + 1)) true [], wchainSet (Q.WF (k + 1)) (Q.W (k + 1)) true []]

end defs

/-! ## Monotonicity along the units -/

section mono
variable {Q : QData} (hq : QUnits Q)
include hq

theorem Sb_U_le : ∀ k, (Sb (Q.U k)).re ≤ (Sb (Q.U 0)).re
  | 0 => le_rfl
  | k + 1 => by
    rw [hq.adjS k]
    exact (S_re_le_Sb_re (hq.hU k)).trans (Sb_U_le k)

theorem wb_W_le : ∀ k, (Q.W k).wb ≤ (Q.W 0).wb
  | 0 => le_rfl
  | k + 1 => by
    rw [hq.adjW k]
    exact (hq.hW k).2.2.le.trans (wb_W_le k)

end mono


/-! ## (B1) facts proved from `WFillLPS.hex` (formerly `QPairs` fields) -/

section wallfacts
variable {Q : QData} (hq : QUnits Q) (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k))
include hq

theorem W_order : ∀ k m, (Q.W (k + m + 1)).wb ≤ (Q.W k).wa
  | k, 0 => (hq.adjW k).le
  | k, m + 1 => by
    have := W_order k m
    have h2 := (hq.hW (k + m + 1)).2.2
    have h3 : (Q.W (k + (m + 1) + 1)).wb = (Q.W (k + m + 1)).wa := hq.adjW (k + m + 1)
    linarith

include wc in
theorem warc_re (k : ℕ) (a : Lab) {p : ℂ} (hp : p ∈ (Q.WF k).arc a) :
    (Q.W k).wa < p.re ∧ p.re < (Q.W k).wb :=
  subtree_strip (hq.hW k) a.1.reverse ((wc k).hex a hp)

include wc in
/-- (B1) **proved**: wall fills of different units are disjoint (disjoint open strips). -/
theorem wallB1 (k k' : ℕ) (a a' : Lab) (h : k ≠ k') : Disjoint ((Q.WF k).arc a) ((Q.WF k').arc a') := by
  rw [Set.disjoint_left]
  intro p h1 h2
  have r1 := warc_re hq wc k a h1
  have r2 := warc_re hq wc k' a' h2
  rcases Nat.lt_or_gt_of_ne h with hk | hk
  · obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_lt hk
    have := W_order hq k m; linarith
  · obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_lt hk
    have := W_order hq k' m; linarith

omit hq in
include wc in
/-- (B1) **proved**: wall fills miss the top wall (`η ≥ Dw/3 > 0`). -/
theorem wallOffWall (hW : ∀ k, (Q.W k).Valid) (k : ℕ) (a : Lab) : Disjoint ((Q.WF k).arc a) (wallAll Q) :=
  Set.disjoint_left.mpr fun _ hp hw => (warc_im_pos (hW k) (wc k) a hp).ne' hw.2

end wallfacts

/-! ## Arcs -/

theorem isArc_seg {a b : ℝ} (h : a < b) :
    IsArc (graphOn (fun _ => (0 : ℝ)) a b) ⟨a, 0⟩ ⟨b, 0⟩ :=
  isArc_graph h continuousOn_const

section arcs
variable {Q : QData} (hq : QUnits Q)
  (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
  (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
  (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k))
  (hF : Q.F.Good)

include hq hc hb hs wc wb hF in
theorem stepE_arc (k : ℕ) (i : Fin 10) :
    IsArc (stepE Q k i) (stepV Q k (LemmaGStep.src i)) (stepV Q k (LemmaGStep.tgt i)) := by
  have hSf : ∀ k, (Q.SF k).f = Q.f := hq.sf
  have ch := fun k => chain_isArc hF (hq.hU k) (hc k) (hb k) (hs k)
  have wch := fun k => wchain_isArc (hq.hW k) (wc k) (wb k)
  have ez : ∀ k, wzc (Q.W k) [] = Q.F.zf (Q.U k) := hq.zid
  fin_cases i
  · -- wall [0, w_n]
    have := isArc_seg (hq.wpos k)
    exact this
  · exact isArc_seg (hq.hW k).2.2
  · have := (wch k true []).symm
    rw [ez] at this; exact this
  · exact ch k true []
  · -- seam over [S(n), S(n+1)], from S(n+1) to S(n)
    have h := isArc_graph (S_re_lt_Sb_re (hq.hU k)) ((hs k).cont.mono (Icc_subset_Icc
      (S_mem_seam (hq.hU k) (hs k) []).1.1 (Sb_mem_seam (hq.hU k) (hs k) []).1.2))
    have e1 : (⟨(S (Q.U k)).re, (Q.SF k).f (S (Q.U k)).re⟩ : ℂ) = S (Q.U k) := by
      apply Complex.ext
      · rfl
      · exact ((hs k).onS []).symm
    have e2 : (⟨(Sb (Q.U k)).re, (Q.SF k).f (Sb (Q.U k)).re⟩ : ℂ) = Sb (Q.U k) := by
      apply Complex.ext
      · rfl
      · exact ((hs k).onSb []).symm
    rw [e1, e2, hSf] at h
    exact h.symm
  · -- seam over [0, S(n)], from S(n) to the corner
    have hle : (S (Q.U k)).re ≤ (Sb (Q.U 0)).re :=
      (S_re_le_Sb_re (hq.hU k)).trans (Sb_U_le hq k)
    have h := isArc_graph (hq.Spos k) (hq.cont.mono (Icc_subset_Icc le_rfl hle))
    have e1 : (⟨0, Q.f 0⟩ : ℂ) = 0 := by apply Complex.ext <;> simp [hq.f0]
    have e2 : (⟨(S (Q.U k)).re, Q.f (S (Q.U k)).re⟩ : ℂ) = S (Q.U k) := by
      apply Complex.ext
      · rfl
      · have := (hs k).onS []; rw [hSf] at this; exact this.symm
    rw [e1, e2] at h
    exact h.symm
  · exact ch k false []
  · have := wch k false []
    rw [ez] at this; exact this
  · have := (ch (k + 1) true []).symm
    have e : qpt (Q.U (k + 1)) true [] = S (Q.U k) := hq.adjS k
    rw [e] at this; exact this
  · have := wch (k + 1) true []
    rw [ez] at this
    have e : wqpt (Q.W (k + 1)) true [] = wA (Q.W k) := by
      show (⟨(Q.W (k + 1)).wb, 0⟩ : ℂ) = ⟨(Q.W k).wa, 0⟩; rw [hq.adjW k]
    rw [e] at this; exact this

end arcs


/-! ## Meet: bookkeeping -/

/-- Tree of a chain edge: `0 = U k`, `1 = W k`, `2 = U (k+1)`, `3 = W (k+1)`; `4` = not a chain. -/
def tr : Fin 10 → Fin 5 := ![4, 4, 1, 0, 4, 4, 0, 1, 2, 3]
/-- Chain direction. -/
def dd : Fin 10 → Bool := ![false, false, true, true, false, false, false, false, true, true]
/-- Base part: on the seam (`true`) or the wall (`false`), over indices `blo..bhi` of `xS` / `xW`. -/
def bk : Fin 10 → Bool := ![false, false, false, true, true, true, true, false, true, false]
def blo : Fin 10 → Fin 3 := ![0, 1, 2, 2, 1, 0, 1, 1, 1, 1]
def bhi : Fin 10 → Fin 3 := ![1, 2, 2, 2, 2, 1, 1, 1, 1, 1]
/-- Vertex of a base index. -/
def bv : Bool → Fin 3 → Fin 7
  | true => ![0, 5, 4]
  | false => ![0, 1, 2]
/-- Root-contact vertex of a tree. -/
def tv : Fin 5 → Fin 7 := ![3, 3, 6, 6, 0]

/-- Which pairs of trees may meet (at their common root contact). -/
def tmeet (t t' : Fin 5) : Bool := (t < 4 ∧ t' < 4 ∧ tv t = tv t')

theorem tr_same : ∀ i j : Fin 10, i ≠ j → tr i < 4 → tr i = tr j → dd i ≠ dd j := by decide
theorem tv_shared : ∀ i j : Fin 10, i ≠ j → tr i < 4 → tr j < 4 → tmeet (tr i) (tr j) = true →
    tv (tr i) ∈ ({LemmaGStep.src i, LemmaGStep.tgt i} : Finset (Fin 7)) ∩ {LemmaGStep.src j, LemmaGStep.tgt j} := by
  decide
theorem blo_le : ∀ i : Fin 10, blo i ≤ bhi i := by decide
theorem base_pairs : ∀ i j : Fin 10, i ≠ j → bk i = bk j →
    (∃ a ∈ ({blo i, blo j} : Finset (Fin 3)), ∃ b ∈ ({bhi i, bhi j} : Finset (Fin 3)), b < a) ∨
    (∃ m : Fin 3, (blo i = m ∨ blo j = m) ∧ (bhi i = m ∨ bhi j = m) ∧
      bv (bk i) m ∈ ({LemmaGStep.src i, LemmaGStep.tgt i} : Finset (Fin 7)) ∩ {LemmaGStep.src j, LemmaGStep.tgt j}) := by
  decide
theorem base_cross : ∀ i j : Fin 10, i ≠ j → bk i ≠ bk j → blo i = 0 → blo j = 0 →
    (0 : Fin 7) ∈ ({LemmaGStep.src i, LemmaGStep.tgt i} : Finset (Fin 7)) ∩ {LemmaGStep.src j, LemmaGStep.tgt j} := by
  decide

section meetdefs
variable (Q : QData) (k : ℕ)

noncomputable def famF : Fin 5 → Fills := ![Q.SF k, Q.WF k, Q.SF (k + 1), Q.WF (k + 1), Q.SF k]

/-- All the arcs of a tree. -/
noncomputable def Mat (t : Fin 5) : Set ℂ := if t < 4 then ⋃ a, (famF Q k t).arc a else ∅

/-- The chain arcs of an edge. -/
noncomputable def arcPart (i : Fin 10) : Set ℂ := if tr i < 4 then ⋃ j, (famF Q k (tr i)).arc (clab (dd i) [] j) else ∅

noncomputable def xS : Fin 3 → ℝ := ![0, (S (Q.U k)).re, (Sb (Q.U k)).re]
noncomputable def xW : Fin 3 → ℝ := ![0, (Q.W k).wa, (Q.W k).wb]

/-- The base part of an edge (wall segment, seam piece, or a chain's endpoint). -/
noncomputable def basePart (i : Fin 10) : Set ℂ :=
  if bk i then graphOn Q.f (xS Q k (blo i)) (xS Q k (bhi i)) else graphOn (fun _ => 0) (xW Q k (blo i)) (xW Q k (bhi i))

end meetdefs

section meet
variable {Q : QData} (hq : QUnits Q)
  (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
  (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
  (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k))
  (hp : QPairs Q)

include hq hs in
theorem stepE_decomp (k : ℕ) (i : Fin 10) : stepE Q k i = arcPart Q k i ∪ basePart Q k i := by
  have hSf := hq.sf
  have ch : ∀ (F : Fills) (root : St) (d : Bool), chainSet F root d [] =
      (⋃ j, F.arc (clab d [] j)) ∪ {qpt root d []} := fun F root d => by
    rw [chainSet, insert_eq, union_comm]
  have wch : ∀ (F : Fills) (root : WSt) (d : Bool), wchainSet F root d [] =
      (⋃ j, F.arc (clab d [] j)) ∪ {wqpt root d []} := fun F root d => by
    rw [wchainSet, insert_eq, union_comm]
  have pS : ∀ x : ℝ, ∀ p : ℂ, p.re = x → p.im = Q.f x → {p} = graphOn Q.f x x := fun x p h1 h2 => by
    rw [graphOn_self]; congr 1; apply Complex.ext <;> simp [h1, h2]
  have pW : ∀ x : ℝ, ∀ p : ℂ, p.re = x → p.im = 0 → {p} = graphOn (fun _ => (0 : ℝ)) x x := fun x p h1 h2 => by
    rw [graphOn_self]; congr 1; apply Complex.ext <;> simp [h1, h2]
  have onS : (S (Q.U k)).im = Q.f (S (Q.U k)).re := by rw [← hSf k]; exact (hs k).onS []
  have onSb : (Sb (Q.U k)).im = Q.f (Sb (Q.U k)).re := by rw [← hSf k]; exact (hs k).onSb []
  fin_cases i
  · simp [stepE, arcPart, basePart, tr, bk, blo, bhi, xW]
  · simp [stepE, arcPart, basePart, tr, bk, blo, bhi, xW]
  · show wchainSet _ _ true [] = _
    rw [wch]; congr 1
    exact pW _ _ rfl rfl
  · show chainSet _ _ true [] = _
    rw [ch]; congr 1
    exact pS _ _ rfl onSb
  · simp [stepE, arcPart, basePart, tr, bk, blo, bhi, xS]
  · simp [stepE, arcPart, basePart, tr, bk, blo, bhi, xS]
  · show chainSet _ _ false [] = _
    rw [ch]; congr 1
    exact pS _ _ rfl onS
  · show wchainSet _ _ false [] = _
    rw [wch]; congr 1
    exact pW _ _ rfl rfl
  · show chainSet _ _ true [] = _
    rw [ch]; congr 1
    show {Sb (Q.U (k + 1))} = _
    rw [hq.adjS k]; exact pS _ _ rfl onS
  · show wchainSet _ _ true [] = _
    rw [wch]; congr 1
    show {(⟨(Q.W (k + 1)).wb, 0⟩ : ℂ)} = _
    rw [hq.adjW k]; exact pW _ _ rfl rfl

end meet


section meet2
variable {Q : QData} (hq : QUnits Q)
  (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
  (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
  (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k))
  (hp : QPairs Q)

theorem ends_clab_nil_inter {d d' : Bool} (h : d ≠ d') (j j' : ℕ) :
    ends (clab d [] j) ∩ ends (clab d' [] j') ⊆ {[]} := by
  rintro ℓ ⟨h1, h2⟩
  rw [ends_clab] at h1 h2
  simp only [List.append_nil, mem_insert_iff, mem_singleton_iff] at h1 h2 ⊢
  have key : ∀ m m' : ℕ, List.replicate m d = List.replicate m' d' → m = 0 := by
    intro m m' e
    have hl := congrArg List.length e; simp at hl; subst hl
    cases m with
    | zero => rfl
    | succ m => have := congrArg List.head? e; simp [List.replicate_succ] at this; exact absurd this h
  rcases h1 with rfl | rfl <;> rcases h2 with e | e
  · rw [key _ _ e]; rfl
  · rw [key _ _ e]; rfl
  · exact absurd (key _ _ e) (Nat.succ_ne_zero _)
  · exact absurd (key _ _ e) (Nat.succ_ne_zero _)

include hq hc hb wc wb in
/-- Two chains of one tree in different directions meet only at the tree's root contact. -/
theorem same_tree (k : ℕ) {i j : Fin 10} (hij : i ≠ j) (ht : tr i < 4) (he : tr i = tr j) :
    arcPart Q k i ∩ arcPart Q k j ⊆ {stepV Q k (tv (tr i))} := by
  have hd := tr_same i j hij ht he
  have hj : tr j < 4 := he ▸ ht
  simp only [arcPart, if_pos ht, if_pos hj]
  rw [← he]
  rintro p ⟨h1, h2⟩
  simp only [mem_iUnion] at h1 h2
  obtain ⟨m, hm⟩ := h1
  obtain ⟨m', hm'⟩ := h2
  have hne : clab (dd i) [] m ≠ clab (dd j) [] m' := by
    intro e; simp only [clab, Prod.mk.injEq, Option.some.injEq] at e; exact hd e.2
  have hL := ends_clab_nil_inter hd m m'
  -- the four trees
  have key : ∀ t : Fin 5, t = tr i → p ∈ ({stepV Q k (tv t)} : Set ℂ) := by
    intro t ht'
    rw [← ht'] at hm hm' ht
    fin_cases t
    · obtain ⟨ℓ, hℓ, rfl⟩ := arc_inter_subset (hc k) (hb k) hne hL ⟨hm, hm'⟩
      rw [mem_singleton_iff] at hℓ ⊢; rw [hℓ]; rfl
    · obtain ⟨ℓ, hℓ, rfl⟩ := warc_inter_subset (wc k) (wb k) hne hL ⟨hm, hm'⟩
      rw [mem_singleton_iff] at hℓ ⊢; rw [hℓ]; exact hq.zid k
    · obtain ⟨ℓ, hℓ, rfl⟩ := arc_inter_subset (hc (k + 1)) (hb (k + 1)) hne hL ⟨hm, hm'⟩
      rw [mem_singleton_iff] at hℓ ⊢; rw [hℓ]; rfl
    · obtain ⟨ℓ, hℓ, rfl⟩ := warc_inter_subset (wc (k + 1)) (wb (k + 1)) hne hL ⟨hm, hm'⟩
      rw [mem_singleton_iff] at hℓ ⊢; rw [hℓ]; exact hq.zid (k + 1)
    · exact absurd ht (by decide)
  exact key _ rfl

theorem arcPart_sub (k : ℕ) (i : Fin 10) : arcPart Q k i ⊆ Mat Q k (tr i) := by
  unfold arcPart Mat
  split_ifs with h
  · exact iUnion_subset fun j => subset_iUnion (fun a => (famF Q k (tr i)).arc a) _
  · exact empty_subset _

include hq wc hp in
/-- Different trees meet only at a shared root contact (alpha_Y), else not at all (gamma_Y, B1). -/
theorem Mat_inter (k : ℕ) {t t' : Fin 5} (h : t ≠ t') (ht : t < 4) (ht' : t' < 4) :
    Mat Q k t ∩ Mat Q k t' ⊆ if tv t = tv t' then {stepV Q k (tv t)} else ∅ := by
  simp only [Mat, if_pos ht, if_pos ht']
  rintro p ⟨h1, h2⟩
  simp only [mem_iUnion] at h1 h2
  obtain ⟨a, ha⟩ := h1
  obtain ⟨a', ha'⟩ := h2
  have nk : k ≠ k + 1 := by omega
  fin_cases t <;> fin_cases t' <;> simp (config := { decide := true }) [famF, tv] at ha ha' h ht ht' ⊢
  · exact hp.alphaSame k a a' ⟨ha, ha'⟩
  · exact Set.disjoint_left.mp (hp.gammaY k (k + 1) a a' nk) ha ha'
  · exact Set.disjoint_left.mp (hp.alphaDiff k (k + 1) a a' nk) ha ha'
  · exact hp.alphaSame k a' a ⟨ha', ha⟩
  · exact Set.disjoint_left.mp (hp.alphaDiff (k + 1) k a' a nk.symm) ha' ha
  · exact Set.disjoint_left.mp (wallB1 hq wc k (k + 1) a a' nk) ha ha'
  · exact Set.disjoint_left.mp (hp.gammaY (k + 1) k a a' nk.symm) ha ha'
  · exact Set.disjoint_left.mp (hp.alphaDiff (k + 1) k a a' nk.symm) ha ha'
  · exact hp.alphaSame (k + 1) a a' ⟨ha, ha'⟩
  · exact Set.disjoint_left.mp (hp.alphaDiff k (k + 1) a' a nk) ha' ha
  · exact Set.disjoint_left.mp (wallB1 hq wc (k + 1) k a a' nk.symm) ha ha'
  · exact hp.alphaSame (k + 1) a' a ⟨ha', ha⟩

include hq wc hp in
theorem Mat_off (k : ℕ) (t : Fin 5) : Disjoint (Mat Q k t) (seamAll Q ∪ wallAll Q) := by
  unfold Mat
  split_ifs with ht
  · rw [disjoint_iUnion_left]
    intro a
    fin_cases t <;> simp only [famF] <;> rw [disjoint_union_right]
    · exact ⟨hp.seamOffSeam k a, hp.seamOffWall k a⟩
    · exact ⟨hp.wallOffSeam k a, wallOffWall wc hq.hW k a⟩
    · exact ⟨hp.seamOffSeam (k + 1) a, hp.seamOffWall (k + 1) a⟩
    · exact ⟨hp.wallOffSeam (k + 1) a, wallOffWall wc hq.hW (k + 1) a⟩
    · exact absurd ht (by decide)
  · simp

include hq in
theorem xS_range (k : ℕ) (m : Fin 3) : 0 ≤ xS Q k m ∧ xS Q k m ≤ (Sb (Q.U 0)).re := by
  have h1 := hq.Spos k
  have h2 := S_re_le_Sb_re (hq.hU k)
  have h3 := Sb_U_le hq k
  fin_cases m <;> simp [xS] <;> constructor <;> linarith

include hq in
theorem xW_range (k : ℕ) (m : Fin 3) : 0 ≤ xW Q k m ∧ xW Q k m ≤ (Q.W 0).wb := by
  have h1 := hq.wpos k
  have h2 := (hq.hW k).2.2
  have h3 := wb_W_le hq k
  fin_cases m <;> simp [xW] <;> constructor <;> linarith

include hq in
theorem xS_mono (k : ℕ) {m m' : Fin 3} (h : m < m') : xS Q k m < xS Q k m' := by
  have h1 := hq.Spos k
  have h2 := S_re_lt_Sb_re (hq.hU k)
  fin_cases m <;> fin_cases m' <;> simp_all [xS] <;> first | linarith | (revert h; decide)

include hq in
theorem xW_mono (k : ℕ) {m m' : Fin 3} (h : m < m') : xW Q k m < xW Q k m' := by
  have h1 := hq.wpos k
  have h2 := (hq.hW k).2.2
  fin_cases m <;> fin_cases m' <;> simp_all [xW] <;> first | linarith | (revert h; decide)

include hq in
theorem basePart_sub (k : ℕ) (i : Fin 10) : basePart Q k i ⊆ seamAll Q ∪ wallAll Q := by
  unfold basePart
  split_ifs
  · intro p ⟨⟨a1, a2⟩, a3⟩
    exact Or.inl ⟨⟨(xS_range hq k _).1.trans a1, a2.trans (xS_range hq k _).2⟩, a3⟩
  · intro p ⟨⟨a1, a2⟩, a3⟩
    exact Or.inr ⟨⟨(xW_range hq k _).1.trans a1, a2.trans (xW_range hq k _).2⟩, a3⟩

end meet2


section graph
variable {Q : QData} (hq : QUnits Q)
  (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
  (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
  (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k))
  (hp : QPairs Q) (hF : Q.F.Good)

include hq hs in
theorem bv_seam (k : ℕ) (m : Fin 3) : stepV Q k (bv true m) = ⟨xS Q k m, Q.f (xS Q k m)⟩ := by
  have onS : (S (Q.U k)).im = Q.f (S (Q.U k)).re := by rw [← hq.sf k]; exact (hs k).onS []
  have onSb : (Sb (Q.U k)).im = Q.f (Sb (Q.U k)).re := by rw [← hq.sf k]; exact (hs k).onSb []
  fin_cases m
  · apply Complex.ext <;> simp [stepV, bv, xS, hq.f0]
  · apply Complex.ext
    · rfl
    · exact onS
  · apply Complex.ext
    · rfl
    · exact onSb

theorem bv_wall (k : ℕ) (m : Fin 3) : stepV Q k (bv false m) = ⟨xW Q k m, 0⟩ := by
  fin_cases m
  · apply Complex.ext <;> simp [stepV, bv, xW]
  · rfl
  · rfl

include hq hs in
theorem base_meet (k : ℕ) {i j : Fin 10} (hij : i ≠ j) :
    basePart Q k i ∩ basePart Q k j ⊆
      stepV Q k '' ↑(({LemmaGStep.src i, LemmaGStep.tgt i} : Finset (Fin 7)) ∩ {LemmaGStep.src j, LemmaGStep.tgt j}) := by
  rintro p ⟨h1, h2⟩
  unfold basePart at h1 h2
  by_cases hk : bk i = bk j
  · rcases base_pairs i j hij hk with ⟨a, ha, b, hb', hba⟩ | ⟨m, hlo, hhi, hm⟩
    · exfalso
      simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb'
      cases hbi : bk i <;> rw [hbi] at hk <;> rw [hbi] at h1 <;> rw [← hk] at h2 <;>
        simp only [Bool.false_eq_true, ite_false, ite_true] at h1 h2 <;>
        obtain ⟨⟨a1, b1⟩, -⟩ := h1 <;> obtain ⟨⟨a2, b2⟩, -⟩ := h2
      · have := xW_mono hq k hba
        rcases ha with rfl | rfl <;> rcases hb' with rfl | rfl <;> linarith
      · have := xS_mono hq k hba
        rcases ha with rfl | rfl <;> rcases hb' with rfl | rfl <;> linarith
    · refine ⟨bv (bk i) m, hm, ?_⟩
      cases hbi : bk i <;> rw [hbi] at hk <;> rw [hbi] at h1 <;> rw [← hk] at h2 <;>
        simp only [Bool.false_eq_true, ite_false, ite_true] at h1 h2 <;>
        obtain ⟨⟨a1, b1⟩, c1⟩ := h1 <;> obtain ⟨⟨a2, b2⟩, -⟩ := h2
      · have hge : xW Q k m ≤ p.re := by rcases hlo with h | h <;> rw [← h] <;> assumption
        have hle : p.re ≤ xW Q k m := by rcases hhi with h | h <;> rw [← h] <;> assumption
        rw [bv_wall]; apply Complex.ext
        · exact (le_antisymm hle hge).symm
        · exact c1.symm
      · have hge : xS Q k m ≤ p.re := by rcases hlo with h | h <;> rw [← h] <;> assumption
        have hle : p.re ≤ xS Q k m := by rcases hhi with h | h <;> rw [← h] <;> assumption
        have hre := le_antisymm hle hge
        rw [bv_seam hq hs]; apply Complex.ext
        · exact hre.symm
        · simp only; rw [c1, hre]
  · -- seam against wall: only the corner
    have key : ∀ {x₁ x₂ y₁ y₂ : ℝ}, p ∈ graphOn Q.f x₁ x₂ → p ∈ graphOn (fun _ => (0 : ℝ)) y₁ y₂ →
        0 ≤ x₁ → x₂ ≤ (Sb (Q.U 0)).re → p = 0 := by
      rintro x₁ x₂ y₁ y₂ ⟨⟨a1, b1⟩, c1⟩ ⟨-, c2⟩ h0 hx
      have hf : Q.f p.re = 0 := by rw [← c1]; exact c2
      have hre : p.re = 0 := by
        by_contra hne
        have := hq.E3 p.re (lt_of_le_of_ne (h0.trans a1) (Ne.symm hne)) (b1.trans hx)
        linarith
      apply Complex.ext <;> simp [hre, c2]
    have hp0 : p = 0 ∧ blo i = 0 ∧ blo j = 0 := by
      cases hbi : bk i <;> cases hbj : bk j <;> rw [hbi, hbj] at hk <;> simp at hk <;>
        rw [hbi] at h1 <;> rw [hbj] at h2 <;> simp only [Bool.false_eq_true, ite_false, ite_true] at h1 h2
      · have e := key h2 h1 (xS_range hq k _).1 (xS_range hq k _).2
        subst e
        refine ⟨rfl, ?_, ?_⟩
        · by_contra hne
          have := xW_mono hq k (show (0 : Fin 3) < blo i from Fin.pos_iff_ne_zero.mpr hne)
          have := h1.1.1; simp [xW] at *; linarith
        · by_contra hne
          have := xS_mono hq k (show (0 : Fin 3) < blo j from Fin.pos_iff_ne_zero.mpr hne)
          have := h2.1.1; simp [xS] at *; linarith
      · have e := key h1 h2 (xS_range hq k _).1 (xS_range hq k _).2
        subst e
        refine ⟨rfl, ?_, ?_⟩
        · by_contra hne
          have := xS_mono hq k (show (0 : Fin 3) < blo i from Fin.pos_iff_ne_zero.mpr hne)
          have := h1.1.1; simp [xS] at *; linarith
        · by_contra hne
          have := xW_mono hq k (show (0 : Fin 3) < blo j from Fin.pos_iff_ne_zero.mpr hne)
          have := h2.1.1; simp [xW] at *; linarith
    obtain ⟨rfl, hi0, hj0⟩ := hp0
    exact ⟨0, base_cross i j hij hk hi0 hj0, rfl⟩

include hq hc hb hs wc wb hp in
theorem stepE_meet (k : ℕ) {i j : Fin 10} (hij : i ≠ j) :
    stepE Q k i ∩ stepE Q k j ⊆
      stepV Q k '' ↑(({LemmaGStep.src i, LemmaGStep.tgt i} : Finset (Fin 7)) ∩ {LemmaGStep.src j, LemmaGStep.tgt j}) := by
  rw [stepE_decomp hq hs, stepE_decomp hq hs]
  rintro p ⟨h1 | h1, h2 | h2⟩
  · -- arcs against arcs
    have ht : tr i < 4 := by
      by_contra h; simp [arcPart, h] at h1
    have ht' : tr j < 4 := by
      by_contra h; simp [arcPart, h] at h2
    by_cases he : tr i = tr j
    · have := same_tree hq hc hb wc wb k hij ht he ⟨h1, h2⟩
      rw [mem_singleton_iff] at this; subst this
      exact ⟨_, tv_shared i j hij ht ht' (by simp [tmeet, ht, ht', he]), rfl⟩
    · have := Mat_inter hq wc hp k he ht ht' ⟨arcPart_sub k i h1, arcPart_sub k j h2⟩
      split_ifs at this with hv
      · rw [mem_singleton_iff] at this; subst this
        exact ⟨_, tv_shared i j hij ht ht' (by simp [tmeet, ht, ht', hv]), rfl⟩
      · exact this.elim
  · exact absurd (basePart_sub hq k j h2)
      (Set.disjoint_left.mp (Mat_off hq wc hp k (tr i)) (arcPart_sub k i h1))
  · exact absurd (basePart_sub hq k i h1)
      (Set.disjoint_left.mp (Mat_off hq wc hp k (tr j)) (arcPart_sub k j h2))
  · exact base_meet hq hs k hij ⟨h1, h2⟩

end graph


section graph2
variable {Q : QData} (hq : QUnits Q)
  (hc : ∀ k, FillLPS Q.F (Q.U k) (Q.SF k)) (hb : ∀ k, FillPairs Q.F (Q.U k) (Q.SF k))
  (hs : ∀ k, SeamInput (Q.U k) (Q.SF k))
  (wc : ∀ k, WFillLPS (Q.W k) (Q.WF k)) (wb : ∀ k, WFillPairs (Q.W k) (Q.WF k))
  (hp : QPairs Q) (hF : Q.F.Good)

include hq hc hs wc hp in
theorem stepV_inj (k : ℕ) : Injective (stepV Q k) := by
  set B := seamAll Q ∪ wallAll Q
  have bS : ∀ m, stepV Q k (bv true m) ∈ B := fun m => by
    rw [bv_seam hq hs]
    exact Or.inl ⟨⟨(xS_range hq k m).1, (xS_range hq k m).2⟩, rfl⟩
  have bW : ∀ m, stepV Q k (bv false m) ∈ B := fun m => by
    rw [bv_wall]
    exact Or.inr ⟨⟨(xW_range hq k m).1, (xW_range hq k m).2⟩, rfl⟩
  have m0 : stepV Q k 0 ∈ B := bW 0
  have m1 : stepV Q k 1 ∈ B := bW 1
  have m2 : stepV Q k 2 ∈ B := bW 2
  have m4 : stepV Q k 4 ∈ B := bS 2
  have m5 : stepV Q k 5 ∈ B := bS 1
  have c3 : stepV Q k 3 ∈ Mat Q k 0 := by
    simp only [Mat, if_pos (show (0 : Fin 5) < 4 by decide)]
    exact mem_iUnion.mpr ⟨([], some false), (hc k).arc ([], some false) |>.left_mem⟩
  have c6 : stepV Q k 6 ∈ Mat Q k 2 := by
    simp only [Mat, if_pos (show (2 : Fin 5) < 4 by decide)]
    exact mem_iUnion.mpr ⟨([], some false), (hc (k + 1)).arc ([], some false) |>.left_mem⟩
  have n3 : stepV Q k 3 ∉ B := fun h => Set.disjoint_left.mp (Mat_off hq wc hp k 0) c3 h
  have n6 : stepV Q k 6 ∉ B := fun h => Set.disjoint_left.mp (Mat_off hq wc hp k 2) c6 h
  have n36 : stepV Q k 3 ≠ stepV Q k 6 := fun h => by
    have := Mat_inter hq wc hp k (t := 0) (t' := 2) (by decide) (by decide) (by decide) ⟨c3, h ▸ c6⟩
    simp [tv] at this
  -- coordinates of the base vertices
  have hw := hq.wpos k
  have hw2 := (hq.hW k).2.2
  have hS := hq.Spos k
  have hS2 := S_re_lt_Sb_re (hq.hU k)
  have hSb := Sb_U_le hq k
  have hSl := S_re_le_Sb_re (hq.hU k)
  have imS : 0 < (S (Q.U k)).im := by
    have e : (S (Q.U k)).im = Q.f (S (Q.U k)).re := by rw [← hq.sf k]; exact (hs k).onS []
    rw [e]; exact hq.E3 _ hS (hSl.trans hSb)
  have imSb : 0 < (Sb (Q.U k)).im := by
    have e : (Sb (Q.U k)).im = Q.f (Sb (Q.U k)).re := by rw [← hq.sf k]; exact (hs k).onSb []
    rw [e]; exact hq.E3 _ (hS.trans hS2) hSb
  intro a b h
  by_contra hab
  fin_cases a <;> fin_cases b <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] at hab h <;>
    first
    | exact hab trivial
    | exact hab rfl
    | exact n36 h | exact n36 h.symm
    | (rw [h] at n3; first | exact n3 m0 | exact n3 m1 | exact n3 m2 | exact n3 m4 | exact n3 m5)
    | (rw [← h] at n3; first | exact n3 m0 | exact n3 m1 | exact n3 m2 | exact n3 m4 | exact n3 m5)
    | (rw [h] at n6; first | exact n6 m0 | exact n6 m1 | exact n6 m2 | exact n6 m4 | exact n6 m5)
    | (rw [← h] at n6; first | exact n6 m0 | exact n6 m1 | exact n6 m2 | exact n6 m4 | exact n6 m5)
    | (have h1 := congrArg Complex.re h; have h2 := congrArg Complex.im h
       simp [stepV, wA, wB] at h1 h2; linarith)

/-- **The Lemma G step graph** of step `k` (`n = -(k+1)`), built from the unit data. -/
noncomputable def stepGraph (k : ℕ) : PlaneGraph LemmaGStep.src LemmaGStep.tgt where
  v := stepV Q k
  E := stepE Q k
  v_inj := stepV_inj hq hc hs wc hp k
  arc := stepE_arc hq hc hb hs wc wb hF k
  meet := fun _ _ hij => stepE_meet hq hc hb hs wc wb hp k hij

theorem stepGraph_v0 (k : ℕ) : (stepGraph hq hc hb hs wc wb hp hF k).v 0 = 0 := rfl

theorem EU_six' (G : PlaneGraph LemmaGStep.src LemmaGStep.tgt) :
    G.EU {0, 1, 2, 3, 4, 5} = G.E 0 ∪ G.E 1 ∪ G.E 2 ∪ G.E 3 ∪ G.E 4 ∪ G.E 5 := by
  simp only [G.EU_insert, G.EU_singleton]; ext p; simp only [mem_union]; tauto

theorem EU_four' (G : PlaneGraph LemmaGStep.src LemmaGStep.tgt) (a b c d : Fin 10) :
    G.EU {a, b, c, d} = G.E a ∪ G.E b ∪ G.E c ∪ G.E d := by
  simp only [G.EU_insert, G.EU_singleton]; ext p; simp only [mem_union]; tauto

/-- **`hYmatch`**: the region left after step `k` is the region cut at step `k + 1`. -/
theorem stepGraph_match (k : ℕ) :
    (stepGraph hq hc hb hs wc wb hp hF (k + 1)).EU {0, 1, 2, 3, 4, 5} =
      (stepGraph hq hc hb hs wc wb hp hF k).EU {0, 5, 8, 9} := by
  rw [EU_six', EU_four']
  show stepE Q (k + 1) 0 ∪ stepE Q (k + 1) 1 ∪ stepE Q (k + 1) 2 ∪ stepE Q (k + 1) 3 ∪ stepE Q (k + 1) 4 ∪
    stepE Q (k + 1) 5 = stepE Q k 0 ∪ stepE Q k 5 ∪ stepE Q k 8 ∪ stepE Q k 9
  simp only [stepE, Matrix.cons_val]
  have e1 : graphOn (fun _ => (0 : ℝ)) 0 (Q.W k).wa =
      graphOn (fun _ => (0 : ℝ)) 0 (Q.W (k + 1)).wa ∪ graphOn (fun _ => (0 : ℝ)) (Q.W (k + 1)).wa (Q.W (k + 1)).wb := by
    rw [← hq.adjW k]; exact graphOn_union _ (hq.wpos (k + 1)).le (hq.hW (k + 1)).2.2.le
  have e2 : graphOn Q.f 0 (S (Q.U k)).re =
      graphOn Q.f (S (Q.U (k + 1))).re (Sb (Q.U (k + 1))).re ∪ graphOn Q.f 0 (S (Q.U (k + 1))).re := by
    rw [← hq.adjS k, union_comm]; exact graphOn_union _ (hq.Spos (k + 1)).le (S_re_le_Sb_re (hq.hU (k + 1)))
  rw [e1, e2]
  ext p; simp only [mem_union]; tauto

end graph2

end L33.Pkg
