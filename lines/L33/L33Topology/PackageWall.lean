import L33Topology.Package
import L33Topology.WallG3
import L33Topology.WallStrip

/-!
# The modelling package, step 4 (i): wall fill family and wall chains

The same construction as `Package.lean` on the wall tree (`Wall.WSt`, `wStep`): node state `wnd σ = wNode σ.reverse
root`, contact `wzc σ = wz (wnd σ)`, and the wall segment `wseg root` (`η = 0`, `ξ ∈ [w_a, w_b]`) in the role of the
seam. The fill of a wall node is indexed by the node, with corners `wzc σ`, `wzc (false :: σ)`, `wzc (true :: σ)`;
that these are the LPS wall contacts is the wall contact identification (`wall_contact`, `wall_child`, L10 sec. 2.0 /
6.6), used by the real-configuration witness.

Inputs, as named Props:
* `WFillLPS` (c): each wall arc is an arc between its contacts; arcs of one fill meet only at shared contacts; each arc
  lies in its node's hexagon `whex` (LPS 5.5 / 7.1 for the wall family).
* `WFillPairs` (b): arcs of distinct wall nodes meet only at shared contacts; distinct wall nodes have distinct
  contacts (L11 (G2c-side) for the wall family). That no wall arc meets the wall segment is **proved**
  (`warc_off_wseg`, from `WFillLPS.hex` and `whex_strip`: wall hexagons lie in `η ≥ Dw/3 > 0`).

**`wchain_isArc`**: a wall chain (`d`-arms of the nodes `d^j :: β`) is an arc from `wzc β` to `(w_a, 0)` (`d = false`)
or `(w_b, 0)` (`d = true`).
-/

open Set Function Filter Topology Metric

namespace L33.Pkg

open L33.Wall

section wnodes
variable (root : WSt)

noncomputable def wnd (σ : List Bool) : WSt := wNode σ.reverse root

theorem wnd_cons (b : Bool) (σ : List Bool) : wnd root (b :: σ) = wStep (wnd root σ) b := by
  unfold wnd; rw [List.reverse_cons, wNode_append]; rfl

theorem wnd_valid (hroot : root.Valid) (σ : List Bool) :
    (wnd root σ).Valid ∧ root.wa ≤ (wnd root σ).wa ∧ (wnd root σ).wb ≤ root.wb :=
  let h := wNode_valid σ.reverse root hroot
  ⟨h.1, h.2.1, h.2.2.1⟩

noncomputable def wzc (σ : List Bool) : ℂ := wz (wnd root σ)

end wnodes

section winputs
variable (root : WSt) (Fl : Fills)

/-- **(c) LPS, per wall fill.** -/
structure WFillLPS : Prop where
  arc : ∀ a : Lab, IsArc (Fl.arc a) (wzc root (lsrc a)) (wzc root (ltgt a))
  meet : ∀ (σ : List Bool) (k k' : Option Bool), k ≠ k' →
    Fl.arc (σ, k) ∩ Fl.arc (σ, k') ⊆ wzc root '' (ends (σ, k) ∩ ends (σ, k'))
  hex : ∀ a : Lab, Fl.arc a ⊆ whex (wnd root a.1)

/-- **(b) pairs of wall fills.** -/
structure WFillPairs : Prop where
  meet : ∀ a a' : Lab, a.1 ≠ a'.1 → Fl.arc a ∩ Fl.arc a' ⊆ wzc root '' (ends a ∩ ends a')
  zc_inj : Injective (wzc root)

end winputs

section wchain
variable {root : WSt} {Fl : Fills}

/-- Wall arcs lie strictly above the wall line (`whex_strip`, (B1) as exact algebra). -/
theorem warc_im_pos (hroot : root.Valid) (hc : WFillLPS root Fl) (a : Lab) {p : ℂ} (hp : p ∈ Fl.arc a) :
    0 < p.im := by
  have hv := (wnd_valid root hroot a.1).1
  obtain ⟨-, h, -⟩ := whex_strip hv (hc.hex a hp)
  have := hv.2.2
  have : 0 < ((wnd root a.1).wb - (wnd root a.1).wa) / 3 := by linarith
  linarith

/-- **No wall arc meets the wall segment** (proved; formerly an input). -/
theorem warc_off_wseg (hroot : root.Valid) (hc : WFillLPS root Fl) (a : Lab) :
    Disjoint (Fl.arc a) (wseg root) :=
  Set.disjoint_left.mpr fun _ hp hw => (warc_im_pos hroot hc a hp).ne' hw.2

theorem warc_meet (hc : WFillLPS root Fl) (hb : WFillPairs root Fl) {a a' : Lab} (h : a ≠ a') :
    Fl.arc a ∩ Fl.arc a' ⊆ wzc root '' (ends a ∩ ends a') := by
  obtain ⟨σ, k⟩ := a
  obtain ⟨σ', k'⟩ := a'
  by_cases hs : σ = σ'
  · subst hs
    exact hc.meet σ k k' (fun e => h (by rw [e]))
  · exact hb.meet _ _ hs

theorem warc_inter_subset (hc : WFillLPS root Fl) (hb : WFillPairs root Fl) {a a' : Lab} (h : a ≠ a')
    {L : Set (List Bool)} (hL : ends a ∩ ends a' ⊆ L) : Fl.arc a ∩ Fl.arc a' ⊆ wzc root '' L :=
  (warc_meet hc hb h).trans (image_mono hL)

/-- The wall endpoint of the `d`-chain from node `β`: `(w_a, 0)` for `d = false`, `(w_b, 0)` for `d = true`. -/
noncomputable def wqpt (root : WSt) : Bool → List Bool → ℂ
  | false, β => wA (wnd root β)
  | true, β => wB (wnd root β)

theorem wqpt_cons (root : WSt) (d : Bool) (β : List Bool) : wqpt root d (d :: β) = wqpt root d β := by
  cases d
  · show wA (wnd root (false :: β)) = wA (wnd root β); rw [wnd_cons]; rfl
  · show wB (wnd root (true :: β)) = wB (wnd root β); rw [wnd_cons]; rfl

theorem wqpt_rep (root : WSt) (d : Bool) (β : List Bool) :
    ∀ n, wqpt root d (List.replicate n d ++ β) = wqpt root d β
  | 0 => rfl
  | n + 1 => by
    rw [List.replicate_succ, List.cons_append, wqpt_cons, wqpt_rep root d β n]

theorem wqpt_mem_wseg (hroot : root.Valid) (d : Bool) (β : List Bool) : wqpt root d β ∈ wseg root := by
  obtain ⟨hv, h1, h2⟩ := wnd_valid root hroot β
  have := hv.2.2
  cases d
  · exact ⟨⟨h1, by show (wnd root β).wa ≤ root.wb; linarith⟩, rfl⟩
  · exact ⟨⟨by show root.wa ≤ (wnd root β).wb; linarith, h2⟩, rfl⟩

/-- The wall chain set. -/
noncomputable def wchainSet (Fl : Fills) (root : WSt) (d : Bool) (β : List Bool) : Set ℂ :=
  insert (wqpt root d β) (⋃ j, Fl.arc (clab d β j))

theorem wchainSet_cons (Fl : Fills) (root : WSt) (d : Bool) (β : List Bool) :
    wchainSet Fl root d β = Fl.arc (β, some d) ∪ wchainSet Fl root d (d :: β) := by
  unfold wchainSet
  rw [wqpt_cons]
  ext p
  simp only [mem_insert_iff, mem_iUnion, mem_union]
  have e : ∀ j, clab d β (j + 1) = clab d (d :: β) j := fun j => by
    simp only [clab, List.replicate_succ', List.append_assoc, List.singleton_append]
  constructor
  · rintro (h | ⟨j, hj⟩)
    · exact Or.inr (Or.inl h)
    · cases j with
      | zero => exact Or.inl hj
      | succ j => exact Or.inr (Or.inr ⟨j, by rwa [e] at hj⟩)
  · rintro (h | h | ⟨j, hj⟩)
    · exact Or.inr ⟨0, h⟩
    · exact Or.inl h
    · exact Or.inr ⟨j + 1, by rwa [e]⟩

/-- **A wall chain is an arc** from `wzc β` to its wall endpoint. -/
theorem wchain_isArc (hroot : root.Valid) (hc : WFillLPS root Fl) (hb : WFillPairs root Fl)
    (d : Bool) (β : List Bool) : IsArc (wchainSet Fl root d β) (wzc root β) (wqpt root d β) := by
  have hA : ∀ j, IsArc (Fl.arc (clab d β j)) (wz (wNode (List.replicate j d ++ β).reverse root))
      (wz (wNode (List.replicate (j + 1) d ++ β).reverse root)) := fun j => hc.arc (clab d β j)
  choose γ hγi hγr using hA
  have hrng : ∀ j, range (γ j) = Fl.arc (clab d β j) := hγr
  have hq : ∀ n, wA (wNode (List.replicate n d ++ β).reverse root) = wqpt root d β ∨
      wB (wNode (List.replicate n d ++ β).reverse root) = wqpt root d β := by
    intro n
    have := wqpt_rep root d β n
    cases d
    · exact Or.inl this
    · exact Or.inr this
  have hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) =
      {wz (wNode (List.replicate (n + 1) d ++ β).reverse root)} := by
    intro n
    rw [hrng, hrng]
    apply Subset.antisymm
    · refine (warc_inter_subset hc hb (chain_label_ne d β (by omega))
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
    refine (warc_inter_subset hc hb (chain_label_ne d β (by omega)) (L := ∅) ?_).trans (by simp)
    rintro ℓ ⟨h1, h2⟩
    rw [ends_clab] at h1 h2
    simp only [mem_insert_iff, mem_singleton_iff] at h1 h2
    exfalso
    rcases h1 with rfl | rfl <;> rcases h2 with h2 | h2 <;>
      (have := congrArg List.length h2; simp at this; omega)
  have hhex : ∀ n, range (γ n) ⊆ whex (wNode (List.replicate n d ++ β).reverse root) := fun n => by
    rw [hrng]; exact hc.hex (clab d β n)
  have hqγ : ∀ n, wqpt root d β ∉ range (γ n) := fun n h => by
    rw [hrng] at h
    exact disjoint_left.mp (warc_off_wseg hroot hc _) h (wqpt_mem_wseg hroot d β)
  obtain ⟨Γ, hΓi, hΓr, -⟩ := wall_concat_arc_chain hroot (fun n => (List.replicate n d ++ β).reverse)
    (fun n => by simp) hq hγi hcons hfar hhex hqγ
  have e : insert (wqpt root d β) (⋃ n, range (γ n)) = wchainSet Fl root d β := by
    simp only [wchainSet, hrng]
  exact ⟨Γ, hΓi, hΓr.trans e⟩

end wchain

end L33.Pkg
