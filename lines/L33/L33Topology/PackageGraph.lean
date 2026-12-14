import L33Topology.Package
import L33Topology.LemmaT

/-!
# The modelling package, step 2: the gap graph `G σ` (NOTES sec. 5.1)

For node `σ`, vertices `z_ab, z_am, z_mb, S(a), S(m), S(b)` (`vv`) and edges (`EE`), in `LemmaT`'s numbering:
`E0` a's arc, `E1 = Γ_a^{(m)}`, `E2`, `E3` the seam over `[S(a), S(m)]`, `[S(m), S(b)]`, `E4 = Γ_b^{(m)}`, `E5` b's arc,
`E6 = A1 = Γ_m^{(a)}`, `E7 = A2 = Γ_m^{(b)}`, `E8` m's arc.

**`gapGraph`**: under the three inputs (`FillLPS` (c), `FillPairs` (b), `SeamInput` (a)) these form a `PlaneGraph`.
`arc` is `chain_isArc` / `isArc_graph` / the per-fill input; `v_inj` and `meet` reduce to the arc-pair statements
by label bookkeeping: each edge is a union of fill arcs (labels `AA i`) and a seam piece (`PP i`).
-/

open Set Function

namespace L33.Pkg

open L33.G3 L33.Seam L33.Contact

/-! ## Words -/

section words
variable (σ : List Bool)

theorem rep_append_ne_self (j : ℕ) (d b : Bool) : List.replicate j d ++ b :: σ ≠ σ := fun h => by
  have := congrArg List.length h; simp at this; omega

theorem rep_append_inj {j j' : ℕ} {d b b' : Bool}
    (h : List.replicate j d ++ b :: σ = List.replicate j' d ++ b' :: σ) : j = j' ∧ b = b' := by
  have hl := congrArg List.length h; simp at hl
  subst hl
  have := List.append_cancel_left h
  simp at this; exact ⟨rfl, this⟩

theorem deep_inj {j j' : ℕ} {d d' b b' : Bool}
    (h : List.replicate (j + 1) d ++ b :: σ = List.replicate (j' + 1) d' ++ b' :: σ) : d = d' ∧ b = b' := by
  have hd : d = d' := by
    have := congrArg List.head? h; simpa [List.replicate_succ] using this
  subst hd
  exact ⟨rfl, (rep_append_inj σ h).2⟩

/-- The contact labels of the six vertices (junk on the seam vertices). -/
def labK : Fin 6 → List Bool := ![σ, false :: σ, true :: σ, σ, σ, σ]

theorem deep_ne_labK (j : ℕ) (d b : Bool) (k : Fin 6) : List.replicate (j + 1) d ++ b :: σ ≠ labK σ k := by
  intro h
  have := congrArg List.length h
  fin_cases k <;> simp [labK] at this <;> omega

theorem labK_inj {k k' : Fin 6} (hk : k < 3) (hk' : k' < 3) (h : labK σ k = labK σ k') : k = k' := by
  fin_cases k <;> fin_cases k' <;> simp_all [labK] <;>
    first | exact (ne_cons_self _ _ h) | exact (ne_cons_self _ _ h.symm)

end words

/-! ## Edge bookkeeping (pure data) -/

/-- Arm/middle kind of the single-arc edges. -/
def AK : Fin 9 → Option (Option Bool) :=
  ![some (some false), none, none, none, none, some (some true), none, none, some none]

/-- Chain type `(d, b)` of the chain edges: arcs `d`-arms of the nodes `d^j :: b :: σ`. -/
def chainT : Fin 9 → Option (Bool × Bool) :=
  ![none, some (false, false), none, none, some (true, true), none, some (true, false), some (false, true), none]

/-- Contact vertices of an edge. -/
def CC : Fin 9 → Finset (Fin 6) := ![{0, 1}, {1}, ∅, ∅, {2}, {0, 2}, {1}, {2}, {1, 2}]

/-- Whether the edge has a seam part, and its range `[xK lo, xK hi]`. -/
def hasS : Fin 9 → Bool := ![false, true, true, true, true, false, true, true, false]
def lo : Fin 9 → Fin 6 := ![3, 3, 3, 4, 5, 3, 4, 4, 3]
def hi : Fin 9 → Fin 6 := ![3, 3, 4, 5, 5, 3, 4, 4, 3]

theorem AK_inj : ∀ i j : Fin 9, ∀ κ, AK i = some κ → AK j = some κ → i = j := by decide
theorem chainT_inj : ∀ i j : Fin 9, ∀ x, chainT i = some x → chainT j = some x → i = j := by decide
theorem CC_lt : ∀ i : Fin 9, ∀ k ∈ CC i, k < 3 := by decide
theorem CC_sub : ∀ i : Fin 9, CC i ⊆ {LemmaT.src i, LemmaT.tgt i} := by decide
theorem lohi_mem : ∀ i : Fin 9, hasS i = true → 3 ≤ lo i ∧ lo i ≤ hi i := by decide

/-- The seam pieces of two distinct edges are either separated or meet in one shared seam vertex. -/
theorem seam_pairs : ∀ i j : Fin 9, i ≠ j → hasS i = true → hasS j = true →
    (∃ a ∈ ({lo i, lo j} : Finset (Fin 6)), ∃ b ∈ ({hi i, hi j} : Finset (Fin 6)), b < a) ∨
    (∃ k ∈ ({LemmaT.src i, LemmaT.tgt i} : Finset (Fin 6)) ∩ {LemmaT.src j, LemmaT.tgt j},
      (lo i = k ∨ lo j = k) ∧ (hi i = k ∨ hi j = k)) := by decide

/-! ## The objects -/

section objects
variable (F : Frame) (root : St) (Fl : Fills) (σ : List Bool)

noncomputable def xK : Fin 6 → ℝ :=
  ![0, 0, 0, (S (nd root σ)).re, (S (nd root (true :: σ))).re, (Sb (nd root σ)).re]

noncomputable def vv : Fin 6 → ℂ :=
  ![zc F root σ, zc F root (false :: σ), zc F root (true :: σ), S (nd root σ), S (nd root (true :: σ)),
    Sb (nd root σ)]

noncomputable def EE : Fin 9 → Set ℂ :=
  ![Fl.arc (σ, some false), chainSet Fl root false (false :: σ),
    graphOn Fl.f (xK root σ 3) (xK root σ 4), graphOn Fl.f (xK root σ 4) (xK root σ 5),
    chainSet Fl root true (true :: σ), Fl.arc (σ, some true), chainSet Fl root true (false :: σ),
    chainSet Fl root false (true :: σ), Fl.arc (σ, none)]

def AA : Fin 9 → Set Lab :=
  ![{(σ, some false)}, range (clab false (false :: σ)), ∅, ∅, range (clab true (true :: σ)), {(σ, some true)},
    range (clab true (false :: σ)), range (clab false (true :: σ)), {(σ, none)}]

noncomputable def PP (i : Fin 9) : Set ℂ :=
  if hasS i then graphOn Fl.f (xK root σ (lo i)) (xK root σ (hi i)) else ∅

def Labs (A : Set Lab) : Set (List Bool) := ⋃ a ∈ A, ends a

end objects

/-! ## Facts about the objects -/

section facts
variable {F : Frame} {root : St} {Fl : Fills} {σ : List Bool}

theorem zc_labK {k : Fin 6} (hk : k < 3) : zc F root (labK σ k) = vv F root σ k := by
  fin_cases k <;> first | rfl | (simp at hk)

theorem AA_cases {i : Fin 9} {a : Lab} (ha : a ∈ AA σ i) :
    (∃ κ, AK i = some κ ∧ a = (σ, κ)) ∨
      (∃ d b j, chainT i = some (d, b) ∧ a = (List.replicate j d ++ b :: σ, some d)) := by
  fin_cases i <;> simp only [AA, Fin.zero_eta, Fin.isValue, Fin.mk_one, Matrix.cons_val, mem_singleton_iff,
    mem_range] at ha <;>
    first
    | exact Or.inl ⟨_, rfl, ha⟩
    | (obtain ⟨j, rfl⟩ := ha; exact Or.inr ⟨_, _, j, rfl, rfl⟩)
    | exact ha.elim

theorem Labs_cases {i : Fin 9} {ℓ : List Bool} (h : ℓ ∈ Labs (AA σ i)) :
    (∃ k ∈ CC i, ℓ = labK σ k) ∨
      (∃ d b j, chainT i = some (d, b) ∧ ℓ = List.replicate (j + 1) d ++ b :: σ) := by
  simp only [Labs, mem_iUnion, exists_prop] at h
  obtain ⟨a, ha, hℓ⟩ := h
  rcases AA_cases ha with ⟨κ, hκ, rfl⟩ | ⟨d, b, j, hT, rfl⟩
  · left
    fin_cases i <;> simp [AK] at hκ <;> subst hκ <;>
      simp only [ends, lsrc, ltgt, mem_insert_iff, mem_singleton_iff] at hℓ <;>
      rcases hℓ with rfl | rfl <;> first
      | exact ⟨0, by decide, rfl⟩ | exact ⟨1, by decide, rfl⟩ | exact ⟨2, by decide, rfl⟩
  · simp only [ends, lsrc, ltgt, mem_insert_iff, mem_singleton_iff] at hℓ
    rcases hℓ with rfl | rfl
    · cases j with
      | zero =>
        left
        fin_cases i <;> simp [chainT] at hT <;> obtain ⟨rfl, rfl⟩ := hT <;> first
        | exact ⟨1, by decide, rfl⟩ | exact ⟨2, by decide, rfl⟩
      | succ j => exact Or.inr ⟨d, b, j, hT, rfl⟩
    · exact Or.inr ⟨d, b, j, hT, by simp [List.replicate_succ]⟩

theorem AA_disjoint {i j : Fin 9} (hij : i ≠ j) : Disjoint (AA σ i) (AA σ j) := by
  rw [Set.disjoint_left]
  intro a hi hj
  rcases AA_cases hi with ⟨κ, hκ, rfl⟩ | ⟨d, b, n, hT, rfl⟩ <;>
    rcases AA_cases hj with ⟨κ', hκ', e⟩ | ⟨d', b', n', hT', e⟩
  · simp only [Prod.mk.injEq, true_and] at e; subst e; exact hij (AK_inj i j κ hκ hκ')
  · simp only [Prod.mk.injEq] at e; exact rep_append_ne_self σ n' d' b' e.1.symm
  · simp only [Prod.mk.injEq] at e; exact rep_append_ne_self σ n d b e.1
  · simp only [Prod.mk.injEq, Option.some.injEq] at e
    obtain ⟨e1, rfl⟩ := e
    obtain ⟨-, rfl⟩ := rep_append_inj σ e1
    exact hij (chainT_inj i j _ hT hT')

theorem Labs_inter {i j : Fin 9} (hij : i ≠ j) {ℓ : List Bool} (h1 : ℓ ∈ Labs (AA σ i))
    (h2 : ℓ ∈ Labs (AA σ j)) : ∃ k ∈ CC i ∩ CC j, ℓ = labK σ k := by
  rcases Labs_cases h1 with ⟨k, hk, rfl⟩ | ⟨d, b, n, hT, rfl⟩ <;>
    rcases Labs_cases h2 with ⟨k', hk', e⟩ | ⟨d', b', n', hT', e⟩
  · have e' := labK_inj σ (CC_lt i k hk) (CC_lt j k' hk') e
    subst e'
    exact ⟨_, Finset.mem_inter.mpr ⟨hk, hk'⟩, rfl⟩
  · exact absurd e.symm (deep_ne_labK σ n' d' b' k)
  · exact absurd e (deep_ne_labK σ n d b k')
  · obtain ⟨rfl, rfl⟩ := deep_inj σ e
    exact absurd (chainT_inj i j _ hT hT') hij

/-- Arc-label part of an intersection. -/
theorem decomp_meet (hc : FillLPS F root Fl) (hb : FillPairs F root Fl) {A A' : Set Lab} {P P' : Set ℂ}
    (hAA : Disjoint A A') (hP : P ⊆ seam root Fl) (hP' : P' ⊆ seam root Fl) :
    ((⋃ a ∈ A, Fl.arc a) ∪ P) ∩ ((⋃ a ∈ A', Fl.arc a) ∪ P') ⊆
      zc F root '' (Labs A ∩ Labs A') ∪ (P ∩ P') := by
  rintro p ⟨h1 | h1, h2 | h2⟩
  · simp only [mem_iUnion, exists_prop] at h1 h2
    obtain ⟨a, ha, hpa⟩ := h1
    obtain ⟨a', ha', hpa'⟩ := h2
    have hne : a ≠ a' := fun e => Set.disjoint_left.mp hAA ha (e ▸ ha')
    obtain ⟨ℓ, ⟨hℓ1, hℓ2⟩, rfl⟩ := arc_meet hc hb hne ⟨hpa, hpa'⟩
    refine Or.inl ⟨ℓ, ⟨?_, ?_⟩, rfl⟩ <;> simp only [Labs, mem_iUnion, exists_prop]
    exacts [⟨a, ha, hℓ1⟩, ⟨a', ha', hℓ2⟩]
  · simp only [mem_iUnion, exists_prop] at h1
    obtain ⟨a, -, hpa⟩ := h1
    exact absurd (hP' h2) (Set.disjoint_left.mp (hb.seam a) hpa)
  · simp only [mem_iUnion, exists_prop] at h2
    obtain ⟨a, -, hpa⟩ := h2
    exact absurd (hP h1) (Set.disjoint_left.mp (hb.seam a) hpa)
  · exact Or.inr ⟨h1, h2⟩

theorem graphOn_self (f : ℝ → ℝ) (x : ℝ) : graphOn f x x = {⟨x, f x⟩} := by
  ext p
  simp only [graphOn, mem_Icc, mem_ofPred_eq, mem_singleton_iff]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    have e : p.re = x := le_antisymm h2 h1
    apply Complex.ext
    · simp [e]
    · simp [h3, e]
  · rintro rfl; simp

theorem nd_true_valid (hroot : Valid root) : Valid (nd root (true :: σ)) := (nd_valid root hroot _).1

theorem xK_lt (hroot : Valid root) : xK root σ 3 < xK root σ 4 ∧ xK root σ 4 < xK root σ 5 := by
  constructor
  · show (S (nd root σ)).re < (S (nd root (true :: σ))).re
    have h := S_re_lt_Sb_re (nd_valid root hroot (false :: σ)).1
    rw [nd_cons, Sb_gStep_false, S_gStep_false, ← nd_cons] at h
    exact h
  · show (S (nd root (true :: σ))).re < (Sb (nd root σ)).re
    have h := S_re_lt_Sb_re (nd_valid root hroot (true :: σ)).1
    rwa [nd_cons, Sb_gStep_true, ← nd_cons] at h

theorem xK_mono (hroot : Valid root) {k k' : Fin 6} (hk : 3 ≤ k) (h : k < k') : xK root σ k < xK root σ k' := by
  obtain ⟨h1, h2⟩ := xK_lt (σ := σ) hroot
  fin_cases k <;> fin_cases k' <;> simp_all <;> first | linarith | (revert hk h; decide)

theorem xK_le (hroot : Valid root) {k k' : Fin 6} (hk : 3 ≤ k) (h : k ≤ k') : xK root σ k ≤ xK root σ k' := by
  rcases h.lt_or_eq with h | rfl
  · exact (xK_mono hroot hk h).le
  · exact le_rfl

/-- The seam vertices, independent of the frame. -/
noncomputable def svK (root : St) (σ : List Bool) : Fin 6 → ℂ :=
  ![0, 0, 0, S (nd root σ), S (nd root (true :: σ)), Sb (nd root σ)]

theorem vv_eq_svK {k : Fin 6} (hk : 3 ≤ k) : vv F root σ k = svK root σ k := by
  fin_cases k <;> first | rfl | (simp at hk)

/-- The seam vertices are on the seam: `svK k = (xK k, f (xK k))`. -/
theorem svK_seam (hs : SeamInput root Fl) {k : Fin 6} (hk : 3 ≤ k) :
    svK root σ k = ⟨xK root σ k, Fl.f (xK root σ k)⟩ := by
  fin_cases k
  · simp at hk
  · simp at hk
  · simp at hk
  · show S (nd root σ) = _; apply Complex.ext <;> simp [xK, hs.onS σ]
  · show S (nd root (true :: σ)) = _; apply Complex.ext <;> simp [xK, hs.onS (true :: σ)]
  · show Sb (nd root σ) = _; apply Complex.ext <;> simp [xK, hs.onSb σ]

theorem vv_seam (hs : SeamInput root Fl) {k : Fin 6} (hk : 3 ≤ k) :
    vv F root σ k = ⟨xK root σ k, Fl.f (xK root σ k)⟩ := by
  rw [vv_eq_svK hk, svK_seam hs hk]

theorem xK_range (hroot : Valid root) (hs : SeamInput root Fl) {k : Fin 6} (hk : 3 ≤ k) :
    xK root σ k ∈ Icc (S root).re (Sb root).re := by
  fin_cases k
  · simp at hk
  · simp at hk
  · simp at hk
  · exact (S_mem_seam hroot hs σ).1
  · exact (S_mem_seam hroot hs (true :: σ)).1
  · exact (Sb_mem_seam hroot hs σ).1

theorem PP_seam (hroot : Valid root) (hs : SeamInput root Fl) (i : Fin 9) : PP root Fl σ i ⊆ seam root Fl := by
  unfold PP
  split_ifs with h
  · obtain ⟨h3, -⟩ := lohi_mem i h
    have h4 : 3 ≤ hi i := by have := lohi_mem i h; exact le_trans this.1 this.2
    rintro p ⟨⟨hp1, hp2⟩, hp3⟩
    exact ⟨⟨(xK_range hroot hs h3).1.trans hp1, hp2.trans (xK_range hroot hs h4).2⟩, hp3⟩
  · exact empty_subset _

/-- Each edge is its arcs plus its seam part. -/
theorem EE_decomp (hs : SeamInput root Fl) (i : Fin 9) :
    EE root Fl σ i = (⋃ a ∈ AA σ i, Fl.arc a) ∪ PP root Fl σ i := by
  have hpt : ∀ (d : Bool) (β : List Bool) (k : Fin 6), 3 ≤ k → qpt root d β = svK root σ k →
      chainSet Fl root d β = (⋃ a ∈ range (clab d β), Fl.arc a) ∪ graphOn Fl.f (xK root σ k) (xK root σ k) := by
    intro d β k hk e
    rw [graphOn_self, ← svK_seam hs hk, ← e, chainSet, biUnion_range, insert_eq, union_comm]
  have e3 : qpt root false (false :: σ) = svK root σ 3 := by
    show S (nd root (false :: σ)) = S (nd root σ); rw [nd_cons]; rfl
  have e5 : qpt root true (true :: σ) = svK root σ 5 := by
    show Sb (nd root (true :: σ)) = Sb (nd root σ); rw [nd_cons, Sb_gStep_true]
  have e4a : qpt root true (false :: σ) = svK root σ 4 := by
    show Sb (nd root (false :: σ)) = S (nd root (true :: σ)); rw [nd_cons, nd_cons, Sb_gStep_false]
  have e4b : qpt root false (true :: σ) = svK root σ 4 := rfl
  fin_cases i
  · simp [EE, AA, PP, hasS]
  · exact hpt false _ 3 (by decide) e3
  · simp [EE, AA, PP, hasS, lo, hi]
  · simp [EE, AA, PP, hasS, lo, hi]
  · exact hpt true _ 5 (by decide) e5
  · simp [EE, AA, PP, hasS]
  · exact hpt true _ 4 (by decide) e4a
  · exact hpt false _ 4 (by decide) e4b
  · simp [EE, AA, PP, hasS]

/-- Seam parts of distinct edges meet only in shared seam vertices. -/
theorem PP_inter (hroot : Valid root) (hs : SeamInput root Fl) {i j : Fin 9} (hij : i ≠ j) :
    PP root Fl σ i ∩ PP root Fl σ j ⊆
      vv F root σ '' ↑(({LemmaT.src i, LemmaT.tgt i} : Finset (Fin 6)) ∩ {LemmaT.src j, LemmaT.tgt j}) := by
  rintro p ⟨h1, h2⟩
  unfold PP at h1 h2
  by_cases hi' : hasS i = true
  swap; · simp [hi'] at h1
  by_cases hj' : hasS j = true
  swap; · simp [hj'] at h2
  simp only [hi', hj', ite_true] at h1 h2
  obtain ⟨⟨a1, b1⟩, c1⟩ := h1
  obtain ⟨⟨a2, b2⟩, -⟩ := h2
  have l1 := lohi_mem i hi'
  have l2 := lohi_mem j hj'
  rcases seam_pairs i j hij hi' hj' with ⟨a, ha, b, hb, hba⟩ | ⟨k, hk, hlo, hhi⟩
  · exfalso
    have ha3 : 3 ≤ a := by
      simp only [Finset.mem_insert, Finset.mem_singleton] at ha; rcases ha with rfl | rfl <;> tauto
    have hb3 : 3 ≤ b := by
      simp only [Finset.mem_insert, Finset.mem_singleton] at hb
      rcases hb with rfl | rfl
      · exact l1.1.trans l1.2
      · exact l2.1.trans l2.2
    have := xK_mono (σ := σ) hroot hb3 hba
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> linarith
  · have hk3 : 3 ≤ k := by rcases hlo with rfl | rfl <;> tauto
    have hge : xK root σ k ≤ p.re := by rcases hlo with h | h <;> rw [← h] <;> assumption
    have hle : p.re ≤ xK root σ k := by rcases hhi with h | h <;> rw [← h] <;> assumption
    have hre : p.re = xK root σ k := le_antisymm hle hge
    refine ⟨k, hk, ?_⟩
    rw [vv_seam hs hk3]
    apply Complex.ext
    · exact hre.symm
    · simp only; rw [c1, hre]

end facts


/-! ## The graph -/

section graph
variable {F : Frame} {root : St} {Fl : Fills} {σ : List Bool}

theorem vv_seam_mem (hroot : Valid root) (hs : SeamInput root Fl) {k : Fin 6} (hk : 3 ≤ k) :
    vv F root σ k ∈ seam root Fl := by
  rw [vv_seam hs hk]
  exact ⟨xK_range hroot hs hk, rfl⟩

theorem vv_contact_mem (hc : FillLPS F root Fl) {k : Fin 6} (hk : k < 3) : ∃ a, vv F root σ k ∈ Fl.arc a := by
  fin_cases k
  · exact ⟨(σ, some false), (hc.arc (σ, some false)).left_mem⟩
  · exact ⟨(σ, some false), (hc.arc (σ, some false)).right_mem⟩
  · exact ⟨(σ, some true), (hc.arc (σ, some true)).right_mem⟩
  · simp at hk
  · simp at hk
  · simp at hk

theorem vv_inj (hroot : Valid root) (hc : FillLPS F root Fl) (hb : FillPairs F root Fl) (hs : SeamInput root Fl) :
    Injective (vv F root σ) := by
  intro k k' h
  by_cases hk : k < 3 <;> by_cases hk' : k' < 3
  · rw [← zc_labK hk, ← zc_labK hk'] at h
    exact labK_inj σ hk hk' (hb.zc_inj h)
  · obtain ⟨a, ha⟩ := vv_contact_mem (σ := σ) hc hk
    rw [h] at ha
    exact absurd (vv_seam_mem hroot hs (not_lt.mp hk')) (Set.disjoint_left.mp (hb.seam a) ha)
  · obtain ⟨a, ha⟩ := vv_contact_mem (σ := σ) hc hk'
    rw [← h] at ha
    exact absurd (vv_seam_mem hroot hs (not_lt.mp hk)) (Set.disjoint_left.mp (hb.seam a) ha)
  · push Not at hk hk'
    rw [vv_seam hs hk, vv_seam hs hk'] at h
    have hre := congrArg Complex.re h
    simp only at hre
    rcases lt_trichotomy k k' with h' | h' | h'
    · exact absurd hre (xK_mono hroot hk h').ne
    · exact h'
    · exact absurd hre (xK_mono hroot hk' h').ne'

theorem EE_arc (hF : F.Good) (hroot : Valid root) (hc : FillLPS F root Fl) (hb : FillPairs F root Fl)
    (hs : SeamInput root Fl) (i : Fin 9) :
    IsArc (EE root Fl σ i) (vv F root σ (LemmaT.src i)) (vv F root σ (LemmaT.tgt i)) := by
  have ch := chain_isArc hF hroot hc hb hs
  have hx := xK_lt (σ := σ) hroot
  have hcont : ∀ {a b : Fin 6}, 3 ≤ a → 3 ≤ b → ContinuousOn Fl.f (Icc (xK root σ a) (xK root σ b)) :=
    fun ha hb' => hs.cont.mono (Icc_subset_Icc (xK_range hroot hs ha).1 (xK_range hroot hs hb').2)
  fin_cases i
  · exact hc.arc (σ, some false)
  · show IsArc (chainSet Fl root false (false :: σ)) (zc F root (false :: σ)) (S (nd root σ))
    have := ch false (false :: σ)
    rwa [show qpt root false (false :: σ) = S (nd root σ) by
      show S (nd root (false :: σ)) = _; rw [nd_cons]; rfl] at this
  · have := isArc_graph hx.1 (hcont (a := 3) (b := 4) (by decide) (by decide))
    rwa [← vv_seam (F := F) hs (k := 3) (by decide), ← vv_seam (F := F) hs (k := 4) (by decide)] at this
  · have := isArc_graph hx.2 (hcont (a := 4) (b := 5) (by decide) (by decide))
    rwa [← vv_seam (F := F) hs (k := 4) (by decide), ← vv_seam (F := F) hs (k := 5) (by decide)] at this
  · show IsArc (chainSet Fl root true (true :: σ)) (zc F root (true :: σ)) (Sb (nd root σ))
    have := ch true (true :: σ)
    rwa [show qpt root true (true :: σ) = Sb (nd root σ) by
      show Sb (nd root (true :: σ)) = _; rw [nd_cons, Sb_gStep_true]] at this
  · exact hc.arc (σ, some true)
  · show IsArc (chainSet Fl root true (false :: σ)) (S (nd root (true :: σ))) (zc F root (false :: σ))
    have := (ch true (false :: σ)).symm
    rwa [show qpt root true (false :: σ) = S (nd root (true :: σ)) by
      show Sb (nd root (false :: σ)) = _; rw [nd_cons, nd_cons, Sb_gStep_false]] at this
  · exact (ch false (true :: σ)).symm
  · exact hc.arc (σ, none)

theorem EE_meet (hroot : Valid root) (hc : FillLPS F root Fl) (hb : FillPairs F root Fl) (hs : SeamInput root Fl)
    {i j : Fin 9} (hij : i ≠ j) :
    EE root Fl σ i ∩ EE root Fl σ j ⊆
      vv F root σ '' ↑(({LemmaT.src i, LemmaT.tgt i} : Finset (Fin 6)) ∩ {LemmaT.src j, LemmaT.tgt j}) := by
  rw [EE_decomp hs, EE_decomp hs]
  refine (decomp_meet hc hb (AA_disjoint hij) (PP_seam hroot hs i) (PP_seam hroot hs j)).trans ?_
  rintro p (⟨ℓ, ⟨h1, h2⟩, rfl⟩ | hp)
  · obtain ⟨k, hk, rfl⟩ := Labs_inter hij h1 h2
    rw [Finset.mem_inter] at hk
    refine ⟨k, ?_, (zc_labK (CC_lt i k hk.1)).symm⟩
    rw [Finset.coe_inter, Set.mem_inter_iff]
    exact ⟨Finset.mem_coe.mpr (CC_sub i hk.1), Finset.mem_coe.mpr (CC_sub j hk.2)⟩
  · exact PP_inter hroot hs hij hp

/-- **The gap graph `G σ`** built from the fill family and the seam (NOTES sec. 5.1). -/
noncomputable def gapGraph (hF : F.Good) (hroot : Valid root) (hc : FillLPS F root Fl) (hb : FillPairs F root Fl)
    (hs : SeamInput root Fl) (σ : List Bool) : PlaneGraph LemmaT.src LemmaT.tgt where
  v := vv F root σ
  E := EE root Fl σ
  v_inj := vv_inj hroot hc hb hs
  arc := EE_arc hF hroot hc hb hs
  meet := fun _ _ hij => EE_meet hroot hc hb hs hij

end graph

end L33.Pkg
