import L35Convergence.StepA.Grid

/-!
# L8 Phase B: Le Borgne-Rossin `Ustar ≥ B` (lines/L9/NOTES.md sec. 1.1)

Route (L9, sec. 1.1, "Lean route without a stabilisation library"):
* `FSCFree s`: no nonempty `F ⊆ grid` has `s p < deg_F p` for all `p ∈ F` (forbidden subconfigurations).
* Lemma A (`le_of_fscFree`): if `V = 0` off the grid and `Lap V` is FSC-free, then `V ≤ U` for every
  admissible `U`.
* `fscFree_of_two_le`: every `s ≥ 2` on the grid is FSC-free (lexicographically least site of `F` has
  at most 2 neighbours in `F`). This replaces L9's Lemma C. It suffices because `w = Lap_0 (B 1_G) ≥ 2`.
* Lemma B(ii) (`fscFree_topple`): toppling an unstable site preserves FSC-freeness.
* The toppling loop from `u = 0` toward the least odometer `o` keeps `u ≤ o` and FSC-freeness. It
  terminates with `u = o`, so `w + Lap o` is FSC-free.
* Then `V = B 1_G + o` has `Lap V = w + Lap o`, and Lemma A gives `V ≤ Ustar`, hence `B ≤ Ustar` on the grid.
-/

namespace SandpileL8.Grid

variable (W H : ℤ)

/-- Number of the 4 neighbours of `(x, y)` lying in `F`. -/
def nbInd (F : Finset (ℤ × ℤ)) (x y : ℤ) : ℤ :=
  (if (x + 1, y) ∈ F then 1 else 0) + (if (x - 1, y) ∈ F then 1 else 0) +
    (if (x, y + 1) ∈ F then 1 else 0) + (if (x, y - 1) ∈ F then 1 else 0)

/-- `s` has no forbidden subconfiguration inside the grid. -/
def FSCFree (s : ℤ → ℤ → ℤ) : Prop :=
  ∀ F : Finset (ℤ × ℤ), F.Nonempty → (∀ p ∈ F, InGrid W H p.1 p.2) →
    ∃ p ∈ F, nbInd F p.1 p.2 ≤ s p.1 p.2

/-! ## Lemma A -/

/-- **Lemma A (comparison).** -/
theorem le_of_fscFree {V U : ℤ → ℤ → ℤ} (hV0 : ∀ x y, ¬ InGrid W H x y → V x y = 0)
    (hfree : FSCFree W H (lap V)) (hU : Admissible W H U) : ∀ x y, V x y ≤ U x y := by
  by_contra hcon
  push_neg at hcon
  obtain ⟨x1, y1, hlt⟩ := hcon
  have hg1 : InGrid W H x1 y1 := by
    by_contra hg
    rw [hV0 x1 y1 hg, hU.1 x1 y1 hg] at hlt
    exact lt_irrefl _ hlt
  have hne : (gridFinset W H).Nonempty := ⟨(x1, y1), (mem_gridFinset W H x1 y1).2 hg1⟩
  obtain ⟨⟨x0, y0⟩, hp0, hmax⟩ :=
    (gridFinset W H).exists_max_image (fun p => V p.1 p.2 - U p.1 p.2) hne
  have hmax' : ∀ a b, InGrid W H a b → V a b - U a b ≤ V x0 y0 - U x0 y0 :=
    fun a b h => hmax (a, b) ((mem_gridFinset W H a b).2 h)
  set m := V x0 y0 - U x0 y0 with hm
  have hm1 : 1 ≤ m := by have := hmax' x1 y1 hg1; omega
  set F := (gridFinset W H).filter (fun p => V p.1 p.2 - U p.1 p.2 = m) with hF
  have hFne : F.Nonempty := ⟨(x0, y0), Finset.mem_filter.2 ⟨hp0, rfl⟩⟩
  have hFsub : ∀ p ∈ F, InGrid W H p.1 p.2 :=
    fun p hp => (mem_gridFinset' W H p).1 (Finset.mem_filter.1 hp).1
  have key : ∀ a b, V a b - U a b ≤ m - 1 + (if (a, b) ∈ F then 1 else 0) := by
    intro a b
    by_cases hq : (a, b) ∈ F
    · rw [if_pos hq]
      have h : V a b - U a b = m := (Finset.mem_filter.1 hq).2
      omega
    · rw [if_neg hq]
      by_cases hg : InGrid W H a b
      · have h1 := hmax' a b hg
        have h2 : V a b - U a b ≠ m := fun h =>
          hq (Finset.mem_filter.2 ⟨(mem_gridFinset W H a b).2 hg, h⟩)
        omega
      · rw [hV0 a b hg, hU.1 a b hg]; omega
  obtain ⟨⟨x, y⟩, hpF, hdeg⟩ := hfree F hFne hFsub
  have hDp : V x y - U x y = m := (Finset.mem_filter.1 hpF).2
  have hl := hU.2 x y (hFsub _ hpF)
  have k1 := key (x + 1) y
  have k2 := key (x - 1) y
  have k3 := key x (y + 1)
  have k4 := key x (y - 1)
  simp only [lap, nbInd] at hl hdeg
  linarith

/-! ## FSC-freeness of configurations `≥ 2` -/

theorem fscFree_of_two_le {s : ℤ → ℤ → ℤ} (hs : ∀ x y, InGrid W H x y → 2 ≤ s x y) :
    FSCFree W H s := by
  intro F hne hsub
  obtain ⟨p1, hp1, hmin1⟩ := F.exists_min_image (fun p => p.2) hne
  have hne2 : (F.filter (fun p => p.2 = p1.2)).Nonempty := ⟨p1, Finset.mem_filter.2 ⟨hp1, rfl⟩⟩
  obtain ⟨⟨x, y⟩, hp0, hmin2⟩ := (F.filter (fun p => p.2 = p1.2)).exists_min_image (fun p => p.1) hne2
  have hp0F : (x, y) ∈ F := (Finset.mem_filter.1 hp0).1
  have hy : y = p1.2 := (Finset.mem_filter.1 hp0).2
  refine ⟨(x, y), hp0F, ?_⟩
  have hl : (x - 1, y) ∉ F := by
    intro h
    have := hmin2 (x - 1, y) (Finset.mem_filter.2 ⟨h, hy⟩)
    simp only at this
    omega
  have hd : (x, y - 1) ∉ F := by
    intro h
    have := hmin1 (x, y - 1) h
    simp only at this
    omega
  have h2 := hs x y (hsub _ hp0F)
  simp only [nbInd, if_neg hl, if_neg hd]
  split_ifs <;> (try simp only at h2 ⊢) <;> omega

/-! ## Lemma B(ii): toppling preserves FSC-freeness -/

/-- Unit mass at `z`. -/
def delta (z : ℤ × ℤ) (x y : ℤ) : ℤ := if (x, y) = z then 1 else 0

lemma ind_erase {F : Finset (ℤ × ℤ)} {z : ℤ × ℤ} (hz : z ∈ F) (q : ℤ × ℤ) :
    (if q ∈ F then (1:ℤ) else 0) = (if q ∈ F.erase z then 1 else 0) + (if q = z then 1 else 0) := by
  by_cases hq : q = z
  · subst hq; simp [hz]
  · simp [Finset.mem_erase, hq]

theorem fscFree_topple {s s' : ℤ → ℤ → ℤ} {z1 z2 : ℤ} (hunst : 4 ≤ s z1 z2)
    (hs' : ∀ x y, s' x y = s x y + lap (delta (z1, z2)) x y) (hfree : FSCFree W H s) :
    FSCFree W H s' := by
  intro F hne hsub
  by_cases hzF : (z1, z2) ∈ F
  · by_cases hne' : (F.erase (z1, z2)).Nonempty
    · obtain ⟨⟨x, y⟩, hp, hdeg⟩ :=
        hfree (F.erase (z1, z2)) hne' (fun p hp => hsub p (Finset.mem_of_mem_erase hp))
      have hpz : (x, y) ≠ (z1, z2) := (Finset.mem_erase.1 hp).1
      refine ⟨(x, y), Finset.mem_of_mem_erase hp, ?_⟩
      have e1 := ind_erase hzF (x + 1, y)
      have e2 := ind_erase hzF (x - 1, y)
      have e3 := ind_erase hzF (x, y + 1)
      have e4 := ind_erase hzF (x, y - 1)
      rw [hs']
      simp only [nbInd, lap, delta] at hdeg ⊢
      rw [if_neg hpz]
      linarith
    · -- F = {z}
      refine ⟨(z1, z2), hzF, ?_⟩
      have honly : ∀ q ∈ F, q = (z1, z2) := by
        intro q hq
        by_contra hqz
        exact hne' ⟨q, Finset.mem_erase.2 ⟨hqz, hq⟩⟩
      have n1 : (z1 + 1, z2) ∉ F := fun h => by
        have := congrArg Prod.fst (honly _ h); simp at this
      have n2 : (z1 - 1, z2) ∉ F := fun h => by
        have := congrArg Prod.fst (honly _ h); simp at this
      have n3 : (z1, z2 + 1) ∉ F := fun h => by
        have := congrArg Prod.snd (honly _ h); simp at this
      have n4 : (z1, z2 - 1) ∉ F := fun h => by
        have := congrArg Prod.snd (honly _ h); simp at this
      rw [hs']
      have d1 : (z1 + 1, z2) ≠ (z1, z2) := by simp
      have d2 : (z1 - 1, z2) ≠ (z1, z2) := by simp
      have d3 : (z1, z2 + 1) ≠ (z1, z2) := by simp
      have d4 : (z1, z2 - 1) ≠ (z1, z2) := by simp
      simp only [nbInd, lap, delta, if_neg n1, if_neg n2, if_neg n3, if_neg n4, if_neg d1,
        if_neg d2, if_neg d3, if_neg d4, if_pos rfl]
      omega
  · obtain ⟨⟨x, y⟩, hp, hdeg⟩ := hfree F hne hsub
    have hpz : (x, y) ≠ (z1, z2) := fun h => hzF (h ▸ hp)
    refine ⟨(x, y), hp, ?_⟩
    rw [hs']
    have hpos : 0 ≤ lap (delta (z1, z2)) x y := by
      simp only [lap, delta, if_neg hpz]
      split_ifs <;> omega
    simp only at hdeg ⊢
    linarith

/-! ## The least odometer and the toppling loop -/

/-- Odometer class for the configuration `w`: zero off the grid, `≥ 0`, and `w + Lap o ≤ 3`. -/
def OdoAdm (w : ℤ → ℤ → ℤ) (o : ℤ → ℤ → ℤ) : Prop :=
  (∀ x y, ¬ InGrid W H x y → o x y = 0) ∧ (∀ x y, InGrid W H x y → 0 ≤ o x y) ∧
    (∀ x y, InGrid W H x y → w x y + lap o x y ≤ 3)

theorem odoAdm_min {w o1 o2 : ℤ → ℤ → ℤ} (h1 : OdoAdm W H w o1) (h2 : OdoAdm W H w o2) :
    OdoAdm W H w (fun x y => min (o1 x y) (o2 x y)) := by
  refine ⟨fun x y h => by simp [h1.1 x y h, h2.1 x y h],
    fun x y h => le_min (h1.2.1 x y h) (h2.2.1 x y h), fun x y h => ?_⟩
  rcases le_total (o1 x y) (o2 x y) with hle | hle
  · have hl := h1.2.2 x y h
    simp only [lap] at hl ⊢
    rw [min_eq_left hle]
    have := min_le_left (o1 (x + 1) y) (o2 (x + 1) y)
    have := min_le_left (o1 (x - 1) y) (o2 (x - 1) y)
    have := min_le_left (o1 x (y + 1)) (o2 x (y + 1))
    have := min_le_left (o1 x (y - 1)) (o2 x (y - 1))
    linarith
  · have hl := h2.2.2 x y h
    simp only [lap] at hl ⊢
    rw [min_eq_right hle]
    have := min_le_right (o1 (x + 1) y) (o2 (x + 1) y)
    have := min_le_right (o1 (x - 1) y) (o2 (x - 1) y)
    have := min_le_right (o1 x (y + 1)) (o2 x (y + 1))
    have := min_le_right (o1 x (y - 1)) (o2 x (y - 1))
    linarith

/-- Sum of a field over the grid. -/
def gsum (u : ℤ → ℤ → ℤ) : ℤ := ∑ p ∈ gridFinset W H, u p.1 p.2

theorem exists_least_odo {w : ℤ → ℤ → ℤ} (hne : ∃ o, OdoAdm W H w o) :
    ∃ o, IsLeast {o | OdoAdm W H w o} o := by
  classical
  have hnn : ∀ o, OdoAdm W H w o → 0 ≤ gsum W H o := fun o h =>
    Finset.sum_nonneg (fun p hp => h.2.1 p.1 p.2 ((mem_gridFinset' W H p).1 hp))
  obtain ⟨o0, h0⟩ := hne
  have hex : ∃ n : ℕ, ∃ o, OdoAdm W H w o ∧ gsum W H o = n :=
    ⟨(gsum W H o0).toNat, o0, h0, (Int.toNat_of_nonneg (hnn o0 h0)).symm⟩
  obtain ⟨o, ho, hS⟩ := Nat.find_spec hex
  refine ⟨o, ho, fun V hV => ?_⟩
  have hM := odoAdm_min W H ho hV
  have hterm : ∀ p ∈ gridFinset W H, min (o p.1 p.2) (V p.1 p.2) ≤ o p.1 p.2 :=
    fun p _ => min_le_left _ _
  have hle : gsum W H (fun x y => min (o x y) (V x y)) ≤ gsum W H o := Finset.sum_le_sum hterm
  have h0' := Int.toNat_of_nonneg (hnn _ hM)
  have hk : Nat.find hex ≤ (gsum W H (fun x y => min (o x y) (V x y))).toNat :=
    Nat.find_min' hex ⟨_, hM, h0'.symm⟩
  have hk' : ((Nat.find hex : ℕ) : ℤ) ≤ gsum W H (fun x y => min (o x y) (V x y)) := by
    have : ((Nat.find hex : ℕ) : ℤ) ≤
        (((gsum W H (fun x y => min (o x y) (V x y))).toNat : ℕ) : ℤ) := by exact_mod_cast hk
    rwa [h0'] at this
  have heq : gsum W H (fun x y => min (o x y) (V x y)) = gsum W H o := by linarith
  have hpt := (Finset.sum_eq_sum_iff_of_le hterm).1 heq
  intro x y
  by_cases hg : InGrid W H x y
  · have h3 : min (o x y) (V x y) = o x y := hpt (x, y) ((mem_gridFinset W H x y).2 hg)
    have h5 := min_le_right (o x y) (V x y)
    linarith
  · rw [ho.1 x y hg, hV.1 x y hg]

/-- Loop invariant. -/
def LoopInv (w o u : ℤ → ℤ → ℤ) : Prop :=
  (∀ x y, ¬ InGrid W H x y → u x y = 0) ∧ (∀ x y, InGrid W H x y → 0 ≤ u x y) ∧
    (∀ x y, u x y ≤ o x y) ∧ FSCFree W H (fun x y => w x y + lap u x y)

/-- **Toppling loop.** If `o` is the least odometer, the loop invariant at any `u` implies that
`w + Lap o` is FSC-free. Induction on `gsum (o - u)`. -/
theorem loop {w o : ℤ → ℤ → ℤ} (ho : IsLeast {o | OdoAdm W H w o} o) :
    ∀ n : ℕ, ∀ u, LoopInv W H w o u → gsum W H (fun x y => o x y - u x y) ≤ n →
      FSCFree W H (fun x y => w x y + lap o x y) := by
  -- stable case: u is an odometer, hence u = o
  have stable : ∀ u, LoopInv W H w o u → (∀ x y, InGrid W H x y → w x y + lap u x y ≤ 3) →
      FSCFree W H (fun x y => w x y + lap o x y) := by
    intro u hu hst
    have hmem : OdoAdm W H w u := ⟨hu.1, hu.2.1, hst⟩
    have hle := ho.2 hmem
    have heq : u = o := by
      funext x y
      exact le_antisymm (hu.2.2.1 x y) (hle x y)
    rw [← heq]
    exact hu.2.2.2
  -- toppling step
  have step : ∀ u, LoopInv W H w o u → ¬ (∀ x y, InGrid W H x y → w x y + lap u x y ≤ 3) →
      ∃ u', LoopInv W H w o u' ∧
        gsum W H (fun x y => o x y - u' x y) = gsum W H (fun x y => o x y - u x y) - 1 := by
    intro u hu hst
    push_neg at hst
    obtain ⟨z1, z2, hzg, hz4⟩ := hst
    have hz4' : 4 ≤ w z1 z2 + lap u z1 z2 := by omega
    -- u < o at z
    have hlt : u z1 z2 < o z1 z2 := by
      rcases lt_or_eq_of_le (hu.2.2.1 z1 z2) with h | h
      · exact h
      · exfalso
        have h3 := ho.1.2.2 z1 z2 hzg
        have := hu.2.2.1 (z1 + 1) z2
        have := hu.2.2.1 (z1 - 1) z2
        have := hu.2.2.1 z1 (z2 + 1)
        have := hu.2.2.1 z1 (z2 - 1)
        simp only [lap] at hz4' h3
        linarith
    refine ⟨fun x y => u x y + delta (z1, z2) x y, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
    · intro x y hg
      have : (x, y) ≠ (z1, z2) := by
        intro h; simp only [Prod.mk.injEq] at h; obtain ⟨rfl, rfl⟩ := h; exact hg hzg
      simp only [delta, if_neg this, hu.1 x y hg]; rfl
    · intro x y hg
      have := hu.2.1 x y hg
      have : 0 ≤ delta (z1, z2) x y := by unfold delta; split_ifs <;> omega
      linarith
    · intro x y
      by_cases h : (x, y) = (z1, z2)
      · simp only [Prod.mk.injEq] at h; obtain ⟨rfl, rfl⟩ := h
        simp only [delta, if_pos rfl]; omega
      · simp only [delta, if_neg h]; have := hu.2.2.1 x y; omega
    · apply fscFree_topple W H (s := fun x y => w x y + lap u x y) hz4' _ hu.2.2.2
      intro x y
      simp only [lap]
      ring
    · unfold gsum
      have e : ∀ p ∈ gridFinset W H, o p.1 p.2 - (u p.1 p.2 + delta (z1, z2) p.1 p.2)
          = (o p.1 p.2 - u p.1 p.2) - delta (z1, z2) p.1 p.2 := fun p _ => by ring
      rw [Finset.sum_congr rfl e, Finset.sum_sub_distrib]
      have hd : ∑ p ∈ gridFinset W H, delta (z1, z2) p.1 p.2 = 1 := by
        simp only [delta, Prod.mk.eta]
        rw [Finset.sum_ite_eq']
        rw [if_pos ((mem_gridFinset W H z1 z2).2 hzg)]
      rw [hd]
  intro n
  induction n with
  | zero =>
    intro u hu hS
    by_cases hst : ∀ x y, InGrid W H x y → w x y + lap u x y ≤ 3
    · exact stable u hu hst
    · exfalso
      obtain ⟨u', hu', hS'⟩ := step u hu hst
      have : 0 ≤ gsum W H (fun x y => o x y - u' x y) :=
        Finset.sum_nonneg (fun p _ => by have := hu'.2.2.1 p.1 p.2; simp only; omega)
      push_cast at hS
      omega
  | succ n ih =>
    intro u hu hS
    by_cases hst : ∀ x y, InGrid W H x y → w x y + lap u x y ≤ 3
    · exact stable u hu hst
    · obtain ⟨u', hu', hS'⟩ := step u hu hst
      exact ih u' hu' (by push_cast at hS ⊢; omega)

/-! ## Assembly: `Ustar ≥ B` -/

/-- `B 1_G`: the band on the grid, zero off it. -/
def Bg (x y : ℤ) : ℤ := if InGrid W H x y then B W x else 0

lemma B_nonpos {x : ℤ} (h1 : 0 ≤ x) (h2 : x ≤ W + 1) : B W x ≤ 0 := by
  unfold B; nlinarith [mul_nonneg h1 (sub_nonneg.2 h2)]

lemma Bg_ge {a b : ℤ} (h1 : 0 ≤ a) (h2 : a ≤ W + 1) : B W a ≤ Bg W H a b := by
  unfold Bg
  split_ifs
  · exact le_rfl
  · exact B_nonpos W h1 h2

lemma lap_Bg_ge_two {x y : ℤ} (hg : InGrid W H x y) : 2 ≤ lap (Bg W H) x y := by
  obtain ⟨hx1, hxW, _, _⟩ := id hg
  have e0 : Bg W H x y = B W x := by unfold Bg; rw [if_pos hg]
  have k1 := Bg_ge W H (a := x + 1) (b := y) (by linarith) (by linarith)
  have k2 := Bg_ge W H (a := x - 1) (b := y) (by linarith) (by linarith)
  have k3 := Bg_ge W H (a := x) (b := y + 1) (by linarith) (by linarith)
  have k4 := Bg_ge W H (a := x) (b := y - 1) (by linarith) (by linarith)
  have hB : B W (x + 1) + B W (x - 1) - 2 * B W x = 2 := by unfold B; ring
  simp only [lap]
  rw [e0]
  linarith

/-- **Le Borgne-Rossin: the least admissible potential satisfies `Ustar ≥ B` on the grid.**
Unconditional. It discharges the hypothesis of `band_rows` and `integrality_lemma`. -/
theorem Ustar_ge_B : ∀ x y, InGrid W H x y → B W x ≤ Ustar W H x y := by
  set w := lap (Bg W H) with hw
  -- the odometer class is nonempty: o = -Bg
  have hne : ∃ o, OdoAdm W H w o := by
    refine ⟨fun x y => -Bg W H x y, fun x y h => ?_, fun x y h => ?_, fun x y h => ?_⟩
    · simp [Bg, h]
    · obtain ⟨hx1, hxW, _, _⟩ := id h
      have := B_nonpos W (x := x) (by linarith) (by linarith)
      simp only [Bg, if_pos h]; linarith
    · simp only [hw, lap]; linarith
  obtain ⟨o, ho⟩ := exists_least_odo W H hne
  -- initial state u = 0
  have hinit : LoopInv W H w o (fun _ _ => 0) := by
    refine ⟨fun _ _ _ => rfl, fun _ _ _ => le_rfl, fun x y => ?_, ?_⟩
    · by_cases hg : InGrid W H x y
      · exact ho.1.2.1 x y hg
      · rw [ho.1.1 x y hg]
    · have e : (fun x y => w x y + lap (fun _ _ => (0:ℤ)) x y) = w := by
        funext x y; simp [lap]
      rw [e]
      exact fscFree_of_two_le W H (fun x y hg => lap_Bg_ge_two W H hg)
  have hfree := loop W H ho _ (fun _ _ => 0) hinit (Int.self_le_toNat _)
  -- V = Bg + o
  have hV0 : ∀ x y, ¬ InGrid W H x y → Bg W H x y + o x y = 0 := by
    intro x y hg; simp [Bg, hg, ho.1.1 x y hg]
  have hlapV : (lap (fun x y => Bg W H x y + o x y)) = (fun x y => w x y + lap o x y) := by
    funext x y; simp only [hw, lap]; ring
  have hle := le_of_fscFree W H (V := fun x y => Bg W H x y + o x y) hV0 (by rw [hlapV]; exact hfree)
    (Ustar_isLeast W H).1
  intro x y hg
  have h1 := hle x y
  have h2 := ho.1.2.1 x y hg
  simp only [Bg, if_pos hg] at h1
  linarith

/-- `band_rows` without the Le Borgne-Rossin hypothesis. -/
theorem band_rows' {yb : ℕ} (hyb : YbOK W yb) (hH : 2 * (yb : ℤ) ≤ H) :
    ∀ x y, InGrid W H x y → (yb : ℤ) ≤ y → y ≤ H + 1 - yb → Ustar W H x y = B W x :=
  band_rows W H hyb hH (Ustar_ge_B W H)

/-- L6's integrality lemma for the least potential, without the Le Borgne-Rossin hypothesis. -/
theorem integrality_lemma' {Φ : ℤ → ℤ → ℝ} (hΦ0 : ∀ x y, ¬ InGrid W H x y → Φ x y = 0)
    (hΦ : ∀ x y, InGrid W H x y → (B W x : ℝ) < Φ x y →
      3 < dxx Φ x y + (⌈dyy Φ x y⌉ : ℝ)) :
    ∀ x y, Φ x y ≤ Ustar W H x y :=
  integrality_lemma W H (Ustar_isLeast W H).1 (Ustar_ge_B W H) hΦ0 hΦ

end SandpileL8.Grid
