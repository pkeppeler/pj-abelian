import L35Convergence.NonVacuity
import SandpileA.Switch

/-!
# Barriers (NOTES 2.2)

* `Ustar_transpose`: `U*_{W,H}(x, y) = U*_{H,W}(y, x)` (both are least, by symmetry of `lap`).
* `phiy_le`: `2y(y - H - 1) ≤ U*` on the grid (L8's `phi_le` after transposing).
* `Ustar_ge`: `U* ≥ -(W+1)²/2` everywhere; hence `-1/2 ≤ u_n ≤ 0` (`un_bounds`).
* `un_ge_lowB`: `u_n(z) ≥ min 0 (max(2ξ_n(ξ_n - 1), 2η_n(η_n - ⌈ρn⌉/n)))` with `ξ_n = round(n z₀)/n`,
  `η_n = round(n z₁)/n`.
-/

namespace L35

open SandpileL8.Grid Filter Topology

variable (W H : ℤ)

lemma lap_transpose (U : ℤ → ℤ → ℤ) (x y : ℤ) : lap (fun a b => U b a) y x = lap U x y := by
  simp only [lap]; ring

lemma admissible_transpose {U : ℤ → ℤ → ℤ} (hU : Admissible W H U) :
    Admissible H W (fun a b => U b a) := by
  refine ⟨fun a b h => hU.1 b a fun h' => h ?_, fun a b h => ?_⟩
  · obtain ⟨h1, h2, h3, h4⟩ := h'; exact ⟨h3, h4, h1, h2⟩
  · rw [lap_transpose U b a]; exact hU.2 b a (by obtain ⟨h1, h2, h3, h4⟩ := h; exact ⟨h3, h4, h1, h2⟩)

theorem Ustar_transpose (x y : ℤ) : Ustar W H x y = Ustar H W y x := by
  have h1 := Ustar_isLeast W H
  have h2 := Ustar_isLeast H W
  have a1 : Admissible W H (fun a b => Ustar H W b a) := admissible_transpose H W h2.1
  have a2 : Admissible H W (fun a b => Ustar W H b a) := admissible_transpose W H h1.1
  have l1 := h1.2 a1 x y
  have l2 := h2.2 a2 y x
  simp only at l1 l2
  exact le_antisymm l1 l2

theorem phiy_le {x y : ℤ} (h : InGrid W H x y) : 2 * y * (y - H - 1) ≤ Ustar W H x y := by
  rw [Ustar_transpose]
  have := phi_le H W (Ustar_isLeast H W).1 y x (by obtain ⟨h1, h2, h3, h4⟩ := h; exact ⟨h3, h4, h1, h2⟩)
  simpa [phi] using this

theorem Ustar_ge (hW : 0 ≤ W) (x y : ℤ) : -((W + 1) ^ 2 : ℤ) ≤ 2 * Ustar W H x y := by
  by_cases h : InGrid W H x y
  · have := phi_le W H (Ustar_isLeast W H).1 x y h
    simp only [phi] at this
    nlinarith [sq_nonneg (2 * x - W - 1)]
  · rw [(Ustar_isLeast W H).1.1 x y h]; nlinarith

lemma Ustar_nonpos' (x y : ℤ) : Ustar W H x y ≤ 0 := (Ustar_isLeast W H).2 (admissible_zero W H) x y

theorem un_bounds (ρ : ℝ) (n : ℕ) (z : P2) : -(1 / 2 : ℝ) ≤ un ρ n z ∧ un ρ n z ≤ 0 := by
  unfold un
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn; simp
  have hn' : (0 : ℝ) < (n : ℝ) ^ 2 := by positivity
  set U := Ustar ((n : ℤ) - 1) (Hn ρ n) (round ((n : ℝ) * z 0)) (round ((n : ℝ) * z 1))
  have h1 := Ustar_ge ((n : ℤ) - 1) (Hn ρ n) (by omega) (round ((n : ℝ) * z 0)) (round ((n : ℝ) * z 1))
  have h2 := Ustar_nonpos' ((n : ℤ) - 1) (Hn ρ n) (round ((n : ℝ) * z 0)) (round ((n : ℝ) * z 1))
  simp only [sub_add_cancel] at h1
  have h1' : -((n : ℝ) ^ 2) ≤ 2 * (U : ℝ) := by exact_mod_cast h1
  have h2' : (U : ℝ) ≤ 0 := by exact_mod_cast h2
  constructor
  · rw [le_div_iff₀ hn']; linarith
  · exact div_nonpos_of_nonpos_of_nonneg h2' hn'.le

/-- `round(n a)/n`. -/
noncomputable def rd (n : ℕ) (a : ℝ) : ℝ := (round ((n : ℝ) * a) : ℝ) / n

lemma abs_rd_sub (n : ℕ) (hn : 0 < n) (a : ℝ) : |rd n a - a| ≤ 1 / (2 * n) := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have h := abs_sub_round ((n : ℝ) * a)
  unfold rd
  have e : (round ((n : ℝ) * a) : ℝ) / n - a = -(((n : ℝ) * a - round ((n : ℝ) * a)) / n) := by
    field_simp; ring
  rw [e, abs_neg, abs_div, abs_of_pos hn', div_le_div_iff₀ hn' (by positivity)]
  nlinarith

/-- The lower barrier for `u_n`. -/
noncomputable def lowB (ρ : ℝ) (n : ℕ) (z : P2) : ℝ :=
  min 0 (max (2 * rd n (z 0) * (rd n (z 0) - 1)) (2 * rd n (z 1) * (rd n (z 1) - ⌈ρ * n⌉ / n)))

theorem un_ge_lowB (ρ : ℝ) (n : ℕ) (hn : 0 < n) (z : P2) : lowB ρ n z ≤ un ρ n z := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hn2 : (0 : ℝ) < (n : ℝ) ^ 2 := by positivity
  unfold lowB un
  set x := round ((n : ℝ) * z 0)
  set y := round ((n : ℝ) * z 1)
  by_cases hg : InGrid ((n : ℤ) - 1) (Hn ρ n) x y
  · apply min_le_of_right_le
    have hx := phi_le ((n : ℤ) - 1) (Hn ρ n) (Ustar_isLeast _ _).1 x y hg
    have hy := phiy_le ((n : ℤ) - 1) (Hn ρ n) hg
    simp only [phi] at hx
    have hx' : (2 * x * (x - ((n : ℤ) - 1) - 1) : ℝ) ≤ Ustar ((n : ℤ) - 1) (Hn ρ n) x y := by
      exact_mod_cast hx
    have hy' : (2 * y * (y - Hn ρ n - 1) : ℝ) ≤ Ustar ((n : ℤ) - 1) (Hn ρ n) x y := by
      exact_mod_cast hy
    rw [le_div_iff₀ hn2]
    simp only [rd, Hn] at hx' hy' ⊢
    push_cast at hx' hy' ⊢
    rcases le_total (2 * ((x : ℝ) / (n : ℝ)) * ((x : ℝ) / (n : ℝ) - 1))
        (2 * ((y : ℝ) / (n : ℝ)) * ((y : ℝ) / (n : ℝ) - (⌈ρ * (n : ℝ)⌉ : ℝ) / (n : ℝ))) with h | h
    · rw [max_eq_right h]
      have : 2 * ((y : ℝ) / n) * ((y : ℝ) / n - ⌈ρ * n⌉ / n) * (n : ℝ) ^ 2
          = 2 * y * (y - (⌈ρ * n⌉ - 1) - 1) := by field_simp; ring
      rw [this]; exact hy'
    · rw [max_eq_left h]
      have : 2 * ((x : ℝ) / n) * ((x : ℝ) / n - 1) * (n : ℝ) ^ 2 = 2 * x * (x - (n - 1) - 1) := by
        field_simp; ring
      rw [this]; exact hx'
  · apply min_le_of_left_le
    rw [(Ustar_isLeast _ _).1.1 x y hg]; simp

end L35
