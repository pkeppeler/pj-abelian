import L35Convergence.StepA.Burning

/-!
# L8 Phase B: least action and the burning test as "stabilisation topples every site once"

* `LegalSeq c u l u'`: toppling the sites of `l` in order, starting from odometer `u`, is legal for the
  configuration `c` (each toppled site has `c + Lap u ≥ 4` at that moment), and ends at odometer `u'`.
* **`least_action`**: if `o` is the least odometer (`OdoAdm`: `o ≥ 0`, `c + Lap o ≤ 3`) and a legal sequence from
  `0` ends at a stable `u'`, then `u' = o`. So every stabilisation has the same odometer `o`: the
  stabilisation odometer.
* **`burns_iff_odometer_one`**: for a stable `s` (`0 ≤ s ≤ 3` on the grid), `Burns s` holds iff the least odometer
  of `s + beta` is `1_G`. Equivalently (by `least_action`), iff stabilising `s + beta` topples every site exactly
  once.
* `burns_iff_stabilises_once`: the same with an explicit legal sequence ending at `1_G`.
-/

namespace SandpileL8.Grid

variable (W H : ℤ)

/-- Legal toppling sequence for configuration `c`, from odometer `u` to `u'`. -/
def LegalSeq (c : ℤ → ℤ → ℤ) : (ℤ → ℤ → ℤ) → List (ℤ × ℤ) → (ℤ → ℤ → ℤ) → Prop
  | u, [], u' => u' = u
  | u, p :: l, u' => InGrid W H p.1 p.2 ∧ 4 ≤ c p.1 p.2 + lap u p.1 p.2 ∧
      LegalSeq c (fun x y => u x y + delta p x y) l u'

/-- Along a legal sequence the odometer stays below the least odometer, is `≥ 0`, and vanishes off the grid. -/
theorem legal_le_odo {c o : ℤ → ℤ → ℤ} (ho : IsLeast {o | OdoAdm W H c o} o) :
    ∀ (l : List (ℤ × ℤ)) (u u' : ℤ → ℤ → ℤ), LegalSeq W H c u l u' →
      (∀ x y, u x y ≤ o x y) → (∀ x y, 0 ≤ u x y) → (∀ x y, ¬ InGrid W H x y → u x y = 0) →
      (∀ x y, u' x y ≤ o x y) ∧ (∀ x y, 0 ≤ u' x y) ∧ (∀ x y, ¬ InGrid W H x y → u' x y = 0) := by
  intro l
  induction l with
  | nil => intro u u' h hle hnn h0; rw [show u' = u from h]; exact ⟨hle, hnn, h0⟩
  | cons p l ih =>
    intro u u' h hle hnn h0
    obtain ⟨hpg, h4, hrest⟩ := h
    obtain ⟨z1, z2⟩ := p
    -- u < o at the toppled site
    have hlt : u z1 z2 < o z1 z2 := by
      rcases lt_or_eq_of_le (hle z1 z2) with h | h
      · exact h
      · exfalso
        have h3 := ho.1.2.2 z1 z2 hpg
        have := hle (z1 + 1) z2
        have := hle (z1 - 1) z2
        have := hle z1 (z2 + 1)
        have := hle z1 (z2 - 1)
        simp only [lap] at h4 h3
        linarith
    apply ih _ u' hrest
    · intro x y
      by_cases h : (x, y) = (z1, z2)
      · simp only [Prod.mk.injEq] at h; obtain ⟨rfl, rfl⟩ := h
        simp only [delta, if_pos rfl, ↓reduceIte]; omega
      · simp only [delta, if_neg h]; have := hle x y; omega
    · intro x y
      have := hnn x y
      have : 0 ≤ delta (z1, z2) x y := by unfold delta; split_ifs <;> omega
      linarith
    · intro x y hg
      have : (x, y) ≠ (z1, z2) := by
        intro h; simp only [Prod.mk.injEq] at h; obtain ⟨rfl, rfl⟩ := h; exact hg hpg
      simp only [delta, if_neg this, h0 x y hg]; rfl

/-- **Least action principle.** A legal toppling sequence from `0` that ends in a stable configuration has
odometer equal to the least odometer `o`. -/
theorem least_action {c o u' : ℤ → ℤ → ℤ} (ho : IsLeast {o | OdoAdm W H c o} o) {l : List (ℤ × ℤ)}
    (hl : LegalSeq W H c (fun _ _ => 0) l u') (hst : ∀ x y, InGrid W H x y → c x y + lap u' x y ≤ 3) :
    u' = o := by
  obtain ⟨hle, hnn, h0⟩ := legal_le_odo W H ho l _ u' hl (fun x y => (ho.1.2.1 x y |> fun h => by
    by_cases hg : InGrid W H x y
    · exact h hg
    · rw [ho.1.1 x y hg])) (fun _ _ => le_rfl) (fun _ _ _ => rfl)
  have hmem : OdoAdm W H c u' := ⟨h0, fun x y _ => hnn x y, hst⟩
  funext x y
  exact le_antisymm (hle x y) (ho.2 hmem x y)

/-- Indicator of the grid. -/
def oneG (x y : ℤ) : ℤ := if InGrid W H x y then 1 else 0

lemma lap_oneG {x y : ℤ} (hg : InGrid W H x y) : beta W H x y + lap (oneG W H) x y = 0 := by
  simp only [beta, lap, oneG, if_pos hg]
  split_ifs <;> omega

/-- A burning order is a legal toppling sequence for `s + beta` from `0` to `1_G`. -/
theorem legalFrom_to_seq {s : ℤ → ℤ → ℤ} :
    ∀ (l : List (ℤ × ℤ)) (D : Finset (ℤ × ℤ)), LegalFrom W H s D l → l.Nodup →
      (∀ p ∈ l, p ∉ D) → (∀ p ∈ l, InGrid W H p.1 p.2) → (∀ p ∈ D, InGrid W H p.1 p.2) →
      LegalSeq W H (fun x y => s x y + beta W H x y) (fun x y => if (x, y) ∈ D then 1 else 0) l
        (fun x y => if (x, y) ∈ D ∨ (x, y) ∈ l then 1 else 0) := by
  intro l
  induction l with
  | nil =>
    intro D _ _ _ _ _
    funext x y; simp
  | cons p l ih =>
    intro D hleg hnd hdisj hlg hDg
    obtain ⟨h4, hrest⟩ := hleg
    obtain ⟨z1, z2⟩ := p
    have hpD : (z1, z2) ∉ D := hdisj _ (List.mem_cons_self ..)
    refine ⟨hlg _ (List.mem_cons_self ..), ?_, ?_⟩
    · simp only [lap, nbInd, if_neg hpD] at h4 ⊢
      linarith
    · have hnd' := List.nodup_cons.1 hnd
      have e1 : (fun x y => (if (x, y) ∈ D then (1:ℤ) else 0) + delta (z1, z2) x y)
          = (fun x y => if (x, y) ∈ insert (z1, z2) D then 1 else 0) := by
        funext x y
        unfold delta
        simp only [Finset.mem_insert]
        split_ifs <;> simp_all
      have e2 : (fun x y => if (x, y) ∈ D ∨ (x, y) ∈ (z1, z2) :: l then (1:ℤ) else 0)
          = (fun x y => if (x, y) ∈ insert (z1, z2) D ∨ (x, y) ∈ l then 1 else 0) := by
        funext x y
        have hiff : ((x, y) ∈ D ∨ (x, y) ∈ (z1, z2) :: l) ↔ ((x, y) ∈ insert (z1, z2) D ∨ (x, y) ∈ l) := by
          simp only [Finset.mem_insert, List.mem_cons]
          tauto
        exact if_congr hiff rfl rfl
      rw [e1, e2]
      refine ih (insert (z1, z2) D) hrest hnd'.2 ?_ (fun q hq => hlg q (List.mem_cons_of_mem _ hq)) ?_
      · intro q hq hqD
        rcases Finset.mem_insert.1 hqD with h | h
        · exact hnd'.1 (h ▸ hq)
        · exact hdisj q (List.mem_cons_of_mem _ hq) h
      · intro q hq
        rcases Finset.mem_insert.1 hq with h | h
        · rw [h]; exact hlg _ (List.mem_cons_self ..)
        · exact hDg q h

/-- **Burning test = "stabilising `s + beta` topples every site exactly once".** For a stable `s`, `Burns s` holds
iff the least odometer of `s + beta` is `1_G`. -/
theorem burns_iff_odometer_one {s : ℤ → ℤ → ℤ} (hs : ∀ x y, InGrid W H x y → 0 ≤ s x y ∧ s x y ≤ 3) :
    Burns W H s ↔ IsLeast {o | OdoAdm W H (fun x y => s x y + beta W H x y) o} (oneG W H) := by
  have hmem : OdoAdm W H (fun x y => s x y + beta W H x y) (oneG W H) := by
    refine ⟨fun x y h => by simp [oneG, h], fun x y h => by simp [oneG, h], fun x y h => ?_⟩
    have := lap_oneG W H h
    have := (hs x y h).2
    simp only at this ⊢
    linarith
  constructor
  · intro hb
    -- the least odometer exists
    obtain ⟨o, ho⟩ := exists_least_odo W H ⟨_, hmem⟩
    obtain ⟨l, hnd, hl, hleg⟩ := hb
    have hseq := legalFrom_to_seq W H l ∅ hleg hnd (by simp) (fun p hp => (hl p).1 hp) (by simp)
    have e0 : (fun x y => if (x, y) ∈ (∅ : Finset (ℤ × ℤ)) then (1:ℤ) else 0) = fun _ _ => 0 := by
      funext x y; simp
    have e1 : (fun x y => if (x, y) ∈ (∅ : Finset (ℤ × ℤ)) ∨ (x, y) ∈ l then (1:ℤ) else 0) = oneG W H := by
      funext x y
      have hxl := hl (x, y)
      simp only at hxl
      simp only [Finset.notMem_empty, false_or, oneG]
      exact if_congr hxl rfl rfl
    rw [e0, e1] at hseq
    have := least_action W H ho hseq hmem.2.2
    rw [this]; exact ho
  · intro hleast
    rw [burns_iff_fscFree]
    intro F hne hsub
    by_contra hcon
    push_neg at hcon
    -- 1_G - 1_F is a smaller odometer
    have hadm : OdoAdm W H (fun x y => s x y + beta W H x y)
        (fun x y => oneG W H x y - (if (x, y) ∈ F then 1 else 0)) := by
      refine ⟨fun x y h => ?_, fun x y h => ?_, fun x y h => ?_⟩
      · have : (x, y) ∉ F := fun hm => h (hsub _ hm)
        simp [oneG, h, this]
      · by_cases hF : (x, y) ∈ F <;> simp [oneG, h, hF]
      · have hb := lap_oneG W H h
        have hn := nbInd_nonneg F x y
        have hsx := (hs x y h).2
        by_cases hp : (x, y) ∈ F
        · have hc := hcon (x, y) hp
          simp only [lap, nbInd, if_pos hp] at hb hc hn ⊢
          linarith
        · simp only [lap, nbInd, if_neg hp] at hb hn ⊢
          linarith
    obtain ⟨⟨x, y⟩, hp⟩ := hne
    have := hleast.2 hadm x y
    simp only [oneG, if_pos (hsub _ hp), if_pos hp] at this
    omega

end SandpileL8.Grid
