import L35Convergence.StepA.Recurrent
import L35Convergence.StepA.Switch

/-!
# L8 Phase B: tier 2, Dhar's burning test

* `beta`: boundary-degree vector (number of sink neighbours).
* `LegalFrom s D l`: toppling the sites of `l` in order, starting with the sites of `D` already toppled,
  is legal for `s + beta`. When `p` topples, its value is `s p + beta p + #(toppled neighbours) ≥ 4`.
* `Burns s`: some ordering of all grid sites, each toppling exactly once, is legal (Dhar's burning test).
  After it the configuration returns to `s` (`burn_returns`).
* **`burns_iff_fscFree`**: `Burns s ↔ FSCFree s`.
* **`identity_burns`**: `e = Lap Ustar` passes the burning test, so it is recurrent in Dhar's sense.
  With `e_equiv_zero` (`e` lies in the image of the reduced Laplacian) and `identity_char`, `e` is the
  identity of the sandpile group of the `W × H` grid.
* **`band_of_twos_iff`**: in the identity, a row that is part of the band (`Ustar = B`) and consists of 2s
  exists iff `H ≥ 2c(W) + 3`.
-/

namespace SandpileL8.Grid

variable (W H : ℤ)

/-- Boundary-degree vector: number of neighbours of `(x, y)` outside the grid. -/
def beta (x y : ℤ) : ℤ :=
  (if InGrid W H (x + 1) y then 0 else 1) + (if InGrid W H (x - 1) y then 0 else 1) +
    (if InGrid W H x (y + 1) then 0 else 1) + (if InGrid W H x (y - 1) then 0 else 1)

/-- Legal toppling sequence for `s + beta`, given the already toppled set `D`. -/
def LegalFrom (s : ℤ → ℤ → ℤ) : Finset (ℤ × ℤ) → List (ℤ × ℤ) → Prop
  | _, [] => True
  | D, p :: l => 4 ≤ s p.1 p.2 + beta W H p.1 p.2 + nbInd D p.1 p.2 ∧ LegalFrom s (insert p D) l

/-- **Dhar's burning test**: all grid sites topple, each exactly once, in a legal order. -/
def Burns (s : ℤ → ℤ → ℤ) : Prop :=
  ∃ l : List (ℤ × ℤ), l.Nodup ∧ (∀ p, p ∈ l ↔ InGrid W H p.1 p.2) ∧ LegalFrom W H s ∅ l

/-- Per-neighbour bound: off-grid + in `D` + in `F` is at most 1 when `D`, `F` are disjoint subsets of the grid. -/
lemma ind_three {D F : Finset (ℤ × ℤ)} (hD : ∀ q ∈ D, InGrid W H q.1 q.2)
    (hF : ∀ q ∈ F, InGrid W H q.1 q.2) (hDF : ∀ q ∈ D, q ∉ F) (a b : ℤ) :
    (if InGrid W H a b then (0:ℤ) else 1) + (if (a, b) ∈ D then 1 else 0) +
      (if (a, b) ∈ F then 1 else 0) ≤ 1 := by
  by_cases h1 : (a, b) ∈ D
  · have := hDF _ h1; have := hD _ h1; simp_all
  · by_cases h2 : (a, b) ∈ F
    · have := hF _ h2; simp_all
    · simp only [if_neg h1, if_neg h2]; split_ifs <;> omega

/-- Per-neighbour identity: off-grid + in `D` + in `grid \ D` is exactly 1 when `D ⊆ grid`. -/
lemma ind_split {D : Finset (ℤ × ℤ)} (a b : ℤ) :
    (if InGrid W H a b then (0:ℤ) else 1) + (if (a, b) ∈ D then 1 else 0) +
      (if (a, b) ∈ gridFinset W H \ D then 1 else 0) ≥ 1 := by
  by_cases h1 : (a, b) ∈ D
  · simp only [if_pos h1]; split_ifs <;> omega
  · by_cases hg : InGrid W H a b
    · have : (a, b) ∈ gridFinset W H \ D := Finset.mem_sdiff.2 ⟨(mem_gridFinset W H a b).2 hg, h1⟩
      simp only [if_pos hg, if_neg h1, if_pos this]; omega
    · simp only [if_neg hg]; split_ifs <;> omega

/-- Burning ⇒ FSC-free: the first site of `F` to topple has `s ≥ deg_F`. -/
theorem legal_no_fsc {s : ℤ → ℤ → ℤ} {F : Finset (ℤ × ℤ)} (hF : ∀ q ∈ F, InGrid W H q.1 q.2) :
    ∀ (l : List (ℤ × ℤ)) (D : Finset (ℤ × ℤ)), LegalFrom W H s D l →
      (∀ q ∈ l, InGrid W H q.1 q.2) → (∀ q ∈ D, InGrid W H q.1 q.2) →
      (∀ q ∈ D, q ∉ F) → (∀ q ∈ F, q ∈ D ∨ q ∈ l) → F.Nonempty →
      ∃ p ∈ F, nbInd F p.1 p.2 ≤ s p.1 p.2 := by
  intro l
  induction l with
  | nil =>
    intro D _ _ _ hDF hcov hne
    obtain ⟨q, hq⟩ := hne
    rcases hcov q hq with h | h
    · exact absurd hq (hDF q h)
    · simp at h
  | cons p l ih =>
    intro D hleg hl hD hDF hcov hne
    obtain ⟨h4, hrest⟩ := hleg
    by_cases hpF : p ∈ F
    · refine ⟨p, hpF, ?_⟩
      obtain ⟨x, y⟩ := p
      have i1 := ind_three W H hD hF hDF (x + 1) y
      have i2 := ind_three W H hD hF hDF (x - 1) y
      have i3 := ind_three W H hD hF hDF x (y + 1)
      have i4 := ind_three W H hD hF hDF x (y - 1)
      simp only [beta, nbInd] at h4 ⊢
      linarith
    · have hpg : InGrid W H p.1 p.2 := hl p (List.mem_cons_self ..)
      refine ih (insert p D) hrest (fun q hq => hl q (List.mem_cons_of_mem _ hq)) ?_ ?_ ?_ hne
      · intro q hq
        rcases Finset.mem_insert.1 hq with h | h
        · rw [h]; exact hpg
        · exact hD q h
      · intro q hq
        rcases Finset.mem_insert.1 hq with h | h
        · rw [h]; exact hpF
        · exact hDF q h
      · intro q hq
        rcases hcov q hq with h | h
        · exact Or.inl (Finset.mem_insert_of_mem h)
        · rcases List.mem_cons.1 h with h' | h'
          · exact absurd (h' ▸ hq) hpF
          · exact Or.inr h'

/-- FSC-free ⇒ burning: greedily topple a site of the remaining set `R = grid \ D` with `s ≥ deg_R`. -/
theorem fsc_legal {s : ℤ → ℤ → ℤ} (hfree : FSCFree W H s) :
    ∀ n : ℕ, ∀ D : Finset (ℤ × ℤ), D ⊆ gridFinset W H → (gridFinset W H \ D).card = n →
      ∃ l : List (ℤ × ℤ), l.Nodup ∧ (∀ p, p ∈ l ↔ p ∈ gridFinset W H \ D) ∧ LegalFrom W H s D l := by
  intro n
  induction n with
  | zero =>
    intro D _ hc
    refine ⟨[], List.nodup_nil, fun p => ?_, trivial⟩
    rw [Finset.card_eq_zero] at hc
    simp [hc]
  | succ n ih =>
    intro D hDsub hc
    have hne : (gridFinset W H \ D).Nonempty := by
      rw [← Finset.card_pos, hc]; omega
    obtain ⟨p, hpR, hdeg⟩ := hfree (gridFinset W H \ D) hne
      (fun q hq => (mem_gridFinset' W H q).1 (Finset.mem_sdiff.1 hq).1)
    have hpG := (Finset.mem_sdiff.1 hpR).1
    have hpD := (Finset.mem_sdiff.1 hpR).2
    have hsub' : insert p D ⊆ gridFinset W H := Finset.insert_subset hpG hDsub
    have hc' : (gridFinset W H \ insert p D).card = n := by
      have e : gridFinset W H \ insert p D = (gridFinset W H \ D).erase p := by
        ext q; simp only [Finset.mem_sdiff, Finset.mem_insert, Finset.mem_erase]; tauto
      rw [e, Finset.card_erase_of_mem hpR, hc]; rfl
    obtain ⟨l, hnd, hmem, hleg⟩ := ih (insert p D) hsub' hc'
    refine ⟨p :: l, ?_, fun q => ?_, ?_, hleg⟩
    · refine List.nodup_cons.2 ⟨fun h => ?_, hnd⟩
      have := (hmem p).1 h
      simp at this
    · simp only [List.mem_cons, hmem, Finset.mem_sdiff, Finset.mem_insert]
      constructor
      · rintro (rfl | ⟨h1, h2⟩)
        · exact ⟨hpG, hpD⟩
        · exact ⟨h1, fun h => h2 (Or.inr h)⟩
      · rintro ⟨h1, h2⟩
        by_cases hq : q = p
        · exact Or.inl hq
        · exact Or.inr ⟨h1, fun h => h.elim hq h2⟩
    · obtain ⟨x, y⟩ := p
      have j1 := ind_split W H (D := D) (x + 1) y
      have j2 := ind_split W H (D := D) (x - 1) y
      have j3 := ind_split W H (D := D) x (y + 1)
      have j4 := ind_split W H (D := D) x (y - 1)
      simp only [beta, nbInd] at hdeg ⊢
      linarith

/-- **Dhar's burning theorem (grid version):** `s` passes the burning test iff it is FSC-free. -/
theorem burns_iff_fscFree (s : ℤ → ℤ → ℤ) : Burns W H s ↔ FSCFree W H s := by
  constructor
  · rintro ⟨l, _, hmem, hleg⟩ F hne hsub
    exact legal_no_fsc W H hsub l ∅ hleg (fun q hq => (hmem q).1 hq) (by simp) (by simp)
      (fun q hq => Or.inr ((hmem q).2 (hsub q hq))) hne
  · intro hfree
    obtain ⟨l, hnd, hmem, hleg⟩ := fsc_legal W H hfree _ ∅ (Finset.empty_subset _) rfl
    refine ⟨l, hnd, fun p => ?_, hleg⟩
    rw [hmem p, Finset.sdiff_empty, mem_gridFinset']

/-- After every site topples once, the configuration returns to `s`: `s + beta + Lap(1_G) = s`. -/
theorem burn_returns (s : ℤ → ℤ → ℤ) {x y : ℤ} (hg : InGrid W H x y) :
    s x y + beta W H x y + lap (fun a b => if InGrid W H a b then 1 else 0) x y = s x y := by
  simp only [beta, lap, if_pos hg]
  split_ifs <;> omega

/-- **The identity passes the burning test** (recurrent in Dhar's sense). -/
theorem identity_burns : Burns W H (lap (Ustar W H)) :=
  (burns_iff_fscFree W H _).2 (e_fscFree W H)

/-- Reduced Laplacian of a function on the grid (values off the grid ignored). -/
def redLap (V : ℤ → ℤ → ℤ) (x y : ℤ) : ℤ :=
  (if InGrid W H (x + 1) y then V (x + 1) y else 0) + (if InGrid W H (x - 1) y then V (x - 1) y else 0) +
    (if InGrid W H x (y + 1) then V x (y + 1) else 0) + (if InGrid W H x (y - 1) then V x (y - 1) else 0)
    - 4 * V x y

/-- **`e` is equivalent to 0**: it lies in the image of the reduced Laplacian over `ℤ`. -/
theorem e_equiv_zero : ∀ x y, InGrid W H x y → lap (Ustar W H) x y = redLap W H (Ustar W H) x y := by
  intro x y _
  have h0 := (Ustar_isLeast W H).1.1
  simp only [lap, redLap]
  split_ifs <;> simp_all

/-- **Identity, all three properties.** `e = Lap Ustar` is stable, recurrent (burning test) and equivalent
to 0. It is the unique such configuration: any stable `Lap V` (`V` integer, 0 off the grid) passing the
burning test equals `e`. -/
theorem sandpile_identity :
    (∀ x y, InGrid W H x y → 0 ≤ lap (Ustar W H) x y ∧ lap (Ustar W H) x y ≤ 3) ∧
    Burns W H (lap (Ustar W H)) ∧
    (∀ x y, InGrid W H x y → lap (Ustar W H) x y = redLap W H (Ustar W H) x y) ∧
    (∀ V : ℤ → ℤ → ℤ, (∀ x y, ¬ InGrid W H x y → V x y = 0) →
      (∀ x y, InGrid W H x y → 0 ≤ lap V x y ∧ lap V x y ≤ 3) → Burns W H (lap V) →
      lap V = lap (Ustar W H)) :=
  ⟨(identity_char W H).1, identity_burns W H, e_equiv_zero W H,
    fun V h0 hs hb => (identity_char W H).2.2 V h0 hs ((burns_iff_fscFree W H _).1 hb)⟩

/-! ## The band of 2s in the identity -/

lemma lap_Ustar_symm (x y : ℤ) : lap (Ustar W H) x y = lap (Ustar W H) x (H + 1 - y) := by
  simp only [lap]
  rw [Ustar_symm W H (x + 1) y, Ustar_symm W H (x - 1) y, Ustar_symm W H x (y + 1),
    Ustar_symm W H x (y - 1), Ustar_symm W H x y,
    show H + 1 - (y + 1) = H + 1 - y - 1 by ring, show H + 1 - (y - 1) = H + 1 - y + 1 by ring]
  ring

/-- **Band of 2s.** In the identity of the `W × H` grid (`W, H ≥ 1`), there is a band row
(`Ustar = B`) consisting of 2s iff `H ≥ 2c(W) + 3`. -/
theorem band_of_twos_iff (hW : 1 ≤ W) (hH1 : 1 ≤ H) :
    (∃ y, 1 ≤ y ∧ y ≤ H ∧ ∀ x, 1 ≤ x → x ≤ W →
        Ustar W H x y = B W x ∧ lap (Ustar W H) x y = 2) ↔
      2 * (capC W : ℤ) + 3 ≤ H := by
  constructor
  · rintro ⟨y, h1, h2, hrow⟩
    have hsw : 2 * (capC W : ℤ) + 2 ≤ H :=
      (switch_iff W H hW hH1).1 ⟨y, h1, h2, fun x a b => (hrow x a b).1⟩
    have hb := (band_row_iff W H hW hsw h1 h2).1 (fun x a b => (hrow x a b).1)
    by_contra hlt
    have hH : H = 2 * (capC W : ℤ) + 2 := by omega
    obtain ⟨_, _, ⟨x, a, b, h3⟩⟩ := e_values W H hW hsw
    have hy : y = capC W + 1 ∨ y = H - capC W := by omega
    rcases hy with hy | hy
    · have := (hrow x a b).2; rw [hy, h3] at this; omega
    · have := (hrow x a b).2
      rw [hy, lap_Ustar_symm, show H + 1 - (H - (capC W : ℤ)) = capC W + 1 by ring, h3] at this
      omega
  · intro hH
    have hsw : 2 * (capC W : ℤ) + 2 ≤ H := by omega
    refine ⟨capC W + 2, by omega, by omega, fun x a b => ⟨?_, ?_⟩⟩
    · exact (band_row_iff W H hW hsw (by omega) (by omega)).2 ⟨by omega, by omega⟩ x a b
    · exact (e_values W H hW hsw).1 x _ ⟨a, b, by omega, by omega⟩ le_rfl (by omega)

end SandpileL8.Grid
