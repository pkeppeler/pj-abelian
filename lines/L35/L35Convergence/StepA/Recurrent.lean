import L35Convergence.StepA.Identity

/-!
# L8 Phase B: `e = Lap Ustar` is the identity (tier 1)

With "recurrent" read as FSC-free (forbidden-subconfiguration-free; equivalent to recurrence by the
Majumdar-Dhar burning theorem, NOT formalized here):
* `e_nonneg`, `e_le_three`: `e` is stable (`0 ≤ e ≤ 3` on the grid);
* `e_fscFree`: `e` is FSC-free;
* `identity_unique`: if `V` is an integer potential vanishing off the grid with `Lap V ≤ 3` and `Lap V`
  FSC-free, then `V = Ustar`. So `e` is the unique stable FSC-free configuration in the class of 0
  (the class `{Lap V : V integer, 0 off grid}`).
-/

namespace SandpileL8.Grid

variable (W H : ℤ)

lemma nbInd_nonneg (F : Finset (ℤ × ℤ)) (x y : ℤ) : 0 ≤ nbInd F x y := by
  unfold nbInd; split_ifs <;> omega

theorem e_le_three {x y : ℤ} (hg : InGrid W H x y) : lap (Ustar W H) x y ≤ 3 :=
  (Ustar_isLeast W H).1.2 x y hg

/-- `e = Lap Ustar ≥ 0`: otherwise lowering `Ustar` by one at that site stays admissible. -/
theorem e_nonneg {x0 y0 : ℤ} (hg : InGrid W H x0 y0) : 0 ≤ lap (Ustar W H) x0 y0 := by
  by_contra hneg
  push_neg at hneg
  have hU := (Ustar_isLeast W H).1
  have hadm : Admissible W H (fun x y => Ustar W H x y - delta (x0, y0) x y) := by
    refine ⟨fun x y h => ?_, fun x y h => ?_⟩
    · have : (x, y) ≠ (x0, y0) := by
        intro e; simp only [Prod.mk.injEq] at e; obtain ⟨rfl, rfl⟩ := e; exact h hg
      simp only [delta, if_neg this, hU.1 x y h]; rfl
    · have hl := hU.2 x y h
      by_cases hp : (x, y) = (x0, y0)
      · simp only [Prod.mk.injEq] at hp; obtain ⟨rfl, rfl⟩ := hp
        have d1 : (x + 1, y) ≠ (x, y) := by simp
        have d2 : (x - 1, y) ≠ (x, y) := by simp
        have d3 : (x, y + 1) ≠ (x, y) := by simp
        have d4 : (x, y - 1) ≠ (x, y) := by simp
        simp only [lap, delta, if_neg d1, if_neg d2, if_neg d3, if_neg d4, if_pos rfl, ↓reduceIte] at hneg ⊢
        linarith
      · have hd : 0 ≤ lap (delta (x0, y0)) x y := by
          simp only [lap, delta, if_neg hp]; split_ifs <;> omega
        simp only [lap, delta] at hl hd ⊢
        linarith
  have := (Ustar_isLeast W H).2 hadm x0 y0
  simp only [delta, if_pos rfl, ↓reduceIte] at this
  linarith

/-- `e = Lap Ustar` has no forbidden subconfiguration: otherwise `Ustar - 1_F` stays admissible. -/
theorem e_fscFree : FSCFree W H (lap (Ustar W H)) := by
  intro F hne hsub
  by_contra hcon
  push_neg at hcon
  have hU := (Ustar_isLeast W H).1
  set ind : ℤ → ℤ → ℤ := fun x y => if (x, y) ∈ F then 1 else 0 with hind
  have hadm : Admissible W H (fun x y => Ustar W H x y - ind x y) := by
    refine ⟨fun x y h => ?_, fun x y h => ?_⟩
    · have : (x, y) ∉ F := fun hm => h (hsub _ hm)
      simp only [hind, if_neg this, hU.1 x y h]; rfl
    · have hl := hU.2 x y h
      have hn := nbInd_nonneg F x y
      by_cases hp : (x, y) ∈ F
      · have hc := hcon (x, y) hp
        simp only [lap, nbInd, hind, if_pos hp] at hl hc hn ⊢
        linarith
      · simp only [lap, nbInd, hind, if_neg hp] at hl hn ⊢
        linarith
  obtain ⟨⟨x, y⟩, hp⟩ := hne
  have := (Ustar_isLeast W H).2 hadm x y
  simp only [hind, if_pos hp] at this
  linarith

/-- **Uniqueness.** Any integer potential `V`, zero off the grid, with `Lap V ≤ 3` and `Lap V` FSC-free,
equals `Ustar`. -/
theorem identity_unique {V : ℤ → ℤ → ℤ} (hV0 : ∀ x y, ¬ InGrid W H x y → V x y = 0)
    (hV3 : ∀ x y, InGrid W H x y → lap V x y ≤ 3) (hfree : FSCFree W H (lap V)) : V = Ustar W H := by
  funext x y
  exact le_antisymm (le_of_fscFree W H hV0 hfree (Ustar_isLeast W H).1 x y)
    ((Ustar_isLeast W H).2 ⟨hV0, hV3⟩ x y)

/-- **Identity characterisation (tier 1).** `e = Lap Ustar` is stable and FSC-free. It is the only
configuration of the form `Lap V` (`V` integer, zero off the grid) with these two properties. -/
theorem identity_char :
    (∀ x y, InGrid W H x y → 0 ≤ lap (Ustar W H) x y ∧ lap (Ustar W H) x y ≤ 3) ∧
    FSCFree W H (lap (Ustar W H)) ∧
    (∀ V : ℤ → ℤ → ℤ, (∀ x y, ¬ InGrid W H x y → V x y = 0) →
      (∀ x y, InGrid W H x y → 0 ≤ lap V x y ∧ lap V x y ≤ 3) → FSCFree W H (lap V) →
      lap V = lap (Ustar W H)) :=
  ⟨fun x y hg => ⟨e_nonneg W H hg, e_le_three W H hg⟩, e_fscFree W H,
    fun V h0 hs hf => by rw [identity_unique W H h0 (fun x y hg => (hs x y hg).2) hf]⟩

end SandpileL8.Grid
