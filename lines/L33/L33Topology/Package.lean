import L33Topology.G3
import L33Topology.GraphArc

/-!
# The modelling package, step 1: fill family, inputs, chains (NOTES sec. 5)

Nodes `σ : List Bool` in the cons convention; the node's state is `nd σ = gNode τ σ.reverse root`, its contact
`zc σ = F.zf (nd σ)` (generic frame `F`: P side `frameP`, Y side `frameY`).

A **fill family** gives, for each node `σ`, three sets ("arcs"), indexed by `(σ, k)`:
* `k = some false`: a's arc, from `zc σ` (`z_ab`) to `zc (false :: σ)` (`z_am`);
* `k = some true`: b's arc, from `zc σ` to `zc (true :: σ)` (`z_mb`);
* `k = none`: m's arc, from `zc (false :: σ)` to `zc (true :: σ)`.

Indexing the fill of `σ` by the node, with the node contacts `zc σ`, `zc (false :: σ)`, `zc (true :: σ)` as its
corners, is a **definition** here. That the LPS fill of the triple `(a, m, b)` has exactly these corners is the
contact identification (L10 Theorem 2 with L10 sec. 2.1 / L7 Lemma 4); it is used by the real-configuration witness,
not by the theorems.

The inputs, as three separately named Props:
* `FillLPS` (c), LPS per fill (A.1, A.3): each arc is an arc between its two contacts; the three arcs of one fill meet
  only at shared contacts; each arc lies in the node's hexagon.
* `FillPairs` (b), L11 certificates with the N 9.2 step: arcs of distinct nodes meet only at shared contacts; distinct
  nodes have distinct contacts; no arc meets the seam.
* `SeamInput` (a), L10 Theorem 1: the seam is the graph of a continuous `f` through every `S`, `Sb`, and over a node's
  range it lies in the node's seam rectangle.

Step 1 here: the chains `Γ` (N 7.4 (i)) are arcs (`chain_isArc`), which makes A.6 a theorem.
-/

open Set Function Filter Topology Metric

namespace L33.Pkg

open L33.G3 L33.Seam L33.Contact

/-! ## Nodes and labels -/

section nodes
variable (root : St)

/-- The state of node `σ`. -/
noncomputable def nd (σ : List Bool) : St := gNode tau σ.reverse root

theorem nd_nil : nd root [] = root := rfl

theorem nd_cons (b : Bool) (σ : List Bool) : nd root (b :: σ) = gStep tau (nd root σ) b := by
  unfold nd; rw [List.reverse_cons, gNode_append]; rfl

theorem nd_valid (hroot : Valid root) (σ : List Bool) : Valid (nd root σ) ∧ Sub (nd root σ) root :=
  node_valid_sub one_lt_tau _ root hroot

end nodes

/-- Arc labels: `(σ, some d)` is the `d`-arm of fill `σ`, `(σ, none)` its middle arc. -/
abbrev Lab := List Bool × Option Bool

/-- Source contact label. -/
def lsrc : Lab → List Bool
  | (σ, some _) => σ
  | (σ, none) => false :: σ

/-- Target contact label. -/
def ltgt : Lab → List Bool
  | (σ, some d) => d :: σ
  | (σ, none) => true :: σ

/-- The two contact labels of an arc. -/
def ends (a : Lab) : Set (List Bool) := {lsrc a, ltgt a}

/-! ## List facts -/

theorem ne_cons_self {α : Type*} (b : α) (l : List α) : l ≠ b :: l := fun h => by
  have := congrArg List.length h; simp at this

theorem ne_cons_cons_self {α : Type*} (b c : α) (l : List α) : l ≠ b :: c :: l := fun h => by
  have := congrArg List.length h; simp at this; omega

theorem length_rep_append {α : Type*} (j : ℕ) (d : α) (l : List α) :
    (List.replicate j d ++ l).length = j + l.length := by simp

/-! ## The fill family and the inputs -/

/-- A fill family over the tree of `root`, with a seam function. -/
structure Fills where
  arc : Lab → Set ℂ
  f : ℝ → ℝ

section inputs
variable (F : Frame) (root : St) (Fl : Fills)

/-- The contact of node `σ`. -/
noncomputable def zc (σ : List Bool) : ℂ := F.zf (nd root σ)

/-- The seam over the root's range. -/
noncomputable def seam : Set ℂ := graphOn Fl.f (S root).re (Sb root).re

/-- **(c) LPS, per fill** (A.1, A.3; LPS Thm 5.5 / Def 5.6, Thm 7.1). -/
structure FillLPS : Prop where
  arc : ∀ a : Lab, IsArc (Fl.arc a) (zc F root (lsrc a)) (zc F root (ltgt a))
  meet : ∀ (σ : List Bool) (k k' : Option Bool), k ≠ k' →
    Fl.arc (σ, k) ∩ Fl.arc (σ, k') ⊆ zc F root '' (ends (σ, k) ∩ ends (σ, k'))
  hex : ∀ a : Lab, Fl.arc a ⊆ F.hexF (nd root a.1)

/-- **(b) pairs of fills** (L11 2.5, 3.7-3.8, 4.1-4.2 with the N 9.2 strict-convexity step). -/
structure FillPairs : Prop where
  meet : ∀ a a' : Lab, a.1 ≠ a'.1 → Fl.arc a ∩ Fl.arc a' ⊆ zc F root '' (ends a ∩ ends a')
  zc_inj : Injective (zc F root)
  seam : ∀ a : Lab, Disjoint (Fl.arc a) (seam root Fl)

/-- **(a) the seam** (L10 Theorem 1). -/
structure SeamInput : Prop where
  cont : ContinuousOn Fl.f (Icc (S root).re (Sb root).re)
  onS : ∀ σ, (S (nd root σ)).im = Fl.f (S (nd root σ)).re
  onSb : ∀ σ, (Sb (nd root σ)).im = Fl.f (Sb (nd root σ)).re
  rect : ∀ σ, graphOn Fl.f (S (nd root σ)).re (Sb (nd root σ)).re ⊆ seamRect (nd root σ)

end inputs

/-! ## Arcs meet only at shared contacts -/

section meet
variable {F : Frame} {root : St} {Fl : Fills}

theorem arc_meet (hc : FillLPS F root Fl) (hb : FillPairs F root Fl) {a a' : Lab} (h : a ≠ a') :
    Fl.arc a ∩ Fl.arc a' ⊆ zc F root '' (ends a ∩ ends a') := by
  obtain ⟨σ, k⟩ := a
  obtain ⟨σ', k'⟩ := a'
  by_cases hs : σ = σ'
  · subst hs
    exact hc.meet σ k k' (fun e => h (by rw [e]))
  · exact hb.meet _ _ hs

theorem arc_inter_subset (hc : FillLPS F root Fl) (hb : FillPairs F root Fl) {a a' : Lab} (h : a ≠ a')
    {L : Set (List Bool)} (hL : ends a ∩ ends a' ⊆ L) : Fl.arc a ∩ Fl.arc a' ⊆ zc F root '' L :=
  (arc_meet hc hb h).trans (image_mono hL)

end meet

/-! ## Seam points -/

theorem S_gStep_false (s : St) : S (gStep tau s false) = S s := rfl

theorem Sb_gStep_true (s : St) : Sb (gStep tau s true) = Sb s := by
  apply Complex.ext <;> simp [Sb, gStep] <;> ring

theorem Sb_gStep_false (s : St) : Sb (gStep tau s false) = S (gStep tau s true) := by
  apply Complex.ext <;> simp [Sb, S, gStep] <;> ring

theorem S_rep_false (root : St) (β : List Bool) :
    ∀ n, S (nd root (List.replicate n false ++ β)) = S (nd root β)
  | 0 => rfl
  | n + 1 => by
    rw [List.replicate_succ, List.cons_append, nd_cons, S_gStep_false, S_rep_false root β n]

theorem Sb_rep_true (root : St) (β : List Bool) :
    ∀ n, Sb (nd root (List.replicate n true ++ β)) = Sb (nd root β)
  | 0 => rfl
  | n + 1 => by
    rw [List.replicate_succ, List.cons_append, nd_cons, Sb_gStep_true, Sb_rep_true root β n]

theorem S_re_le_Sb_re {s : St} (hs : Valid s) : (S s).re ≤ (Sb s).re := by
  simp only [S, Sb]; linarith [hs.2.1, hs.2.2]

theorem S_re_lt_Sb_re {s : St} (hs : Valid s) : (S s).re < (Sb s).re := by
  simp only [S, Sb]; linarith [hs.2.1, hs.2.2]

theorem S_mem_seam {root : St} {Fl : Fills} (hroot : Valid root) (hs : SeamInput root Fl) (σ : List Bool) :
    S (nd root σ) ∈ seam root Fl := by
  obtain ⟨hv, h1, h2, h3, h4⟩ := nd_valid root hroot σ
  refine ⟨⟨?_, ?_⟩, hs.onS σ⟩
  · simp only [S]; linarith
  · simp only [S, Sb]; linarith [hv.2.1, hv.2.2]

theorem Sb_mem_seam {root : St} {Fl : Fills} (hroot : Valid root) (hs : SeamInput root Fl) (σ : List Bool) :
    Sb (nd root σ) ∈ seam root Fl := by
  obtain ⟨hv, h1, h2, h3, h4⟩ := nd_valid root hroot σ
  refine ⟨⟨?_, ?_⟩, hs.onSb σ⟩
  · simp only [S, Sb]; linarith [hv.2.1, hv.2.2]
  · simp only [Sb]; linarith

/-! ## Chains (N 7.4 (i)); A.6 -/

/-- The seam endpoint of the `d`-chain from node `β`: `S` for `d = false`, `Sb` for `d = true`. -/
noncomputable def qpt (root : St) : Bool → List Bool → ℂ
  | false, β => S (nd root β)
  | true, β => Sb (nd root β)

theorem qpt_cons (root : St) (d : Bool) (β : List Bool) : qpt root d (d :: β) = qpt root d β := by
  cases d
  · show S (nd root (false :: β)) = S (nd root β); rw [nd_cons]; exact S_gStep_false _
  · show Sb (nd root (true :: β)) = Sb (nd root β); rw [nd_cons]; exact Sb_gStep_true _

theorem qpt_rep (root : St) (d : Bool) (β : List Bool) (n : ℕ) :
    qpt root d (List.replicate n d ++ β) = qpt root d β := by
  cases d
  · exact S_rep_false root β n
  · exact Sb_rep_true root β n

theorem qpt_mem_seam {root : St} {Fl : Fills} (hroot : Valid root) (hs : SeamInput root Fl) (d : Bool)
    (β : List Bool) : qpt root d β ∈ seam root Fl := by
  cases d
  · exact S_mem_seam hroot hs β
  · exact Sb_mem_seam hroot hs β

/-- The chain's `j`-th arc label: the `d`-arm of node `d^j :: β`. -/
def clab (d : Bool) (β : List Bool) (j : ℕ) : Lab := (List.replicate j d ++ β, some d)

/-- The chain set: its arcs and its seam endpoint. -/
noncomputable def chainSet (Fl : Fills) (root : St) (d : Bool) (β : List Bool) : Set ℂ :=
  insert (qpt root d β) (⋃ j, Fl.arc (clab d β j))

theorem ends_clab (d : Bool) (β : List Bool) (j : ℕ) :
    ends (clab d β j) = {List.replicate j d ++ β, List.replicate (j + 1) d ++ β} := rfl

theorem chainSet_cons (Fl : Fills) (root : St) (d : Bool) (β : List Bool) :
    chainSet Fl root d β = Fl.arc (β, some d) ∪ chainSet Fl root d (d :: β) := by
  unfold chainSet
  rw [qpt_cons]
  ext p
  simp only [mem_insert_iff, mem_iUnion, mem_union]
  constructor
  · rintro (h | ⟨j, hj⟩)
    · exact Or.inr (Or.inl h)
    · cases j with
      | zero => exact Or.inl hj
      | succ j =>
        refine Or.inr (Or.inr ⟨j, ?_⟩)
        have e : clab d β (j + 1) = clab d (d :: β) j := by
          simp only [clab, List.replicate_succ', List.append_assoc, List.singleton_append]
        rwa [e] at hj
  · rintro (h | h | ⟨j, hj⟩)
    · exact Or.inr ⟨0, h⟩
    · exact Or.inl h
    · refine Or.inr ⟨j + 1, ?_⟩
      have e : clab d β (j + 1) = clab d (d :: β) j := by
        simp only [clab, List.replicate_succ', List.append_assoc, List.singleton_append]
      rwa [e]

section chain
variable {F : Frame} {root : St} {Fl : Fills}

theorem chain_label_ne (d : Bool) (β : List Bool) {m n : ℕ} (h : m ≠ n) : clab d β m ≠ clab d β n := by
  intro e
  have := congrArg (fun a : Lab => a.1.length) e
  simp [clab] at this; exact h this

/-- **The chain is an arc** from `zc β` to its seam endpoint (A.6 as a theorem). -/
theorem chain_isArc (hF : F.Good) (hroot : Valid root) (hc : FillLPS F root Fl) (hb : FillPairs F root Fl)
    (hs : SeamInput root Fl) (d : Bool) (β : List Bool) :
    IsArc (chainSet Fl root d β) (zc F root β) (qpt root d β) := by
  have hA : ∀ j, IsArc (Fl.arc (clab d β j)) (F.zf (gNode tau (List.replicate j d ++ β).reverse root))
      (F.zf (gNode tau (List.replicate (j + 1) d ++ β).reverse root)) := fun j => hc.arc (clab d β j)
  choose γ hγi hγr using hA
  have hrng : ∀ j, range (γ j) = Fl.arc (clab d β j) := hγr
  have hq : ∀ n, S (gNode tau (List.replicate n d ++ β).reverse root) = qpt root d β ∨
      Sb (gNode tau (List.replicate n d ++ β).reverse root) = qpt root d β := by
    intro n
    have := qpt_rep root d β n
    cases d
    · exact Or.inl this
    · exact Or.inr this
  have hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) =
      {F.zf (gNode tau (List.replicate (n + 1) d ++ β).reverse root)} := by
    intro n
    rw [hrng, hrng]
    apply Subset.antisymm
    · refine (arc_inter_subset hc hb (chain_label_ne d β (by omega))
        (L := {List.replicate (n + 1) d ++ β}) ?_).trans ?_
      · rintro ℓ ⟨h1, h2⟩
        rw [ends_clab] at h1 h2
        simp only [mem_insert_iff, mem_singleton_iff] at h1 h2 ⊢
        rcases h2 with h2 | h2
        · exact h2
        · rcases h1 with h1 | h1
          · exfalso; rw [h1] at h2
            have := congrArg List.length h2; simp at this <;> omega
          · rw [h1] at h2; have := congrArg List.length h2; simp at this <;> omega
      · rintro p ⟨ℓ, hℓ, rfl⟩
        rw [mem_singleton_iff] at hℓ ⊢; rw [hℓ]; rfl
    · rintro p hp
      rw [mem_singleton_iff] at hp; subst hp
      exact ⟨(hc.arc (clab d β n)).right_mem, (hc.arc (clab d β (n + 1))).left_mem⟩
  have hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n)) := by
    intro m n hmn
    rw [hrng, hrng, disjoint_iff_inter_eq_empty, ← subset_empty_iff]
    refine (arc_inter_subset hc hb (chain_label_ne d β (by omega)) (L := ∅) ?_).trans (by simp)
    rintro ℓ ⟨h1, h2⟩
    rw [ends_clab] at h1 h2
    simp only [mem_insert_iff, mem_singleton_iff] at h1 h2
    exfalso
    rcases h1 with rfl | rfl <;> rcases h2 with h2 | h2 <;>
      (have := congrArg List.length h2; simp at this; omega)
  have hhex : ∀ n, range (γ n) ⊆ F.hexF (gNode tau (List.replicate n d ++ β).reverse root) := fun n => by
    rw [hrng]; exact hc.hex (clab d β n)
  have hqγ : ∀ n, qpt root d β ∉ range (γ n) := fun n h => by
    rw [hrng] at h
    exact disjoint_left.mp (hb.seam _) h (qpt_mem_seam hroot hs d β)
  obtain ⟨Γ, hΓi, hΓr, -⟩ := Frame.concat_arc_chain hF hroot (fun n => (List.replicate n d ++ β).reverse)
    (fun n => by simp) hq hγi hcons hfar hhex hqγ
  have e : insert (qpt root d β) (⋃ n, range (γ n)) = chainSet Fl root d β := by
    simp only [chainSet, hrng]
  exact ⟨Γ, hΓi, hΓr.trans e⟩

end chain

end L33.Pkg
