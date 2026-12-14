import L33Topology.CornerBall

/-! Referee R30, sec. 15 (against L33 279f6e4).
1. The Frame refactor leaves the P-side hexagon definitionally unchanged (old definition of c83abe7 restated).
2. `hYball_of_scaling` and `hPball_of_scaling` are satisfiable: explicit toy instance with
   `O = 0`, `ℓ = 1/2`, `C₀ = 2`, `R k = {0}`, wall node `(1, 1, 0, ℓ^k)`, seam node `(0, 0, 1, ℓ^k/2, ℓ^k/2)`. -/

open Set Metric Filter Topology L33 L33.G3 L33.Wall L33.Corner L33.Contact

namespace R31

set_option linter.unusedSimpArgs false
set_option linter.unreachableTactic false
set_option linter.unusedTactic false

theorem swapH0 : swapH 0 = 0 := by apply Complex.ext <;> simp

theorem mk00 : ({ re := 0, im := 0 } : ℂ) = 0 := rfl

theorem hex_unchanged (s : St) :
    hex s = convexHull ℝ (range fun i => z tau s + (scale s : ℂ) * hexP s.r i) := rfl

theorem hexY_def (s : St) :
    hexY s = convexHull ℝ (range fun i => zY tau s + (scaleY s : ℂ) * swapC (hexP s.r i)) := rfl

noncomputable def wr (k : ℕ) : WSt := ⟨1, 1, 0, (1 / 2 : ℝ) ^ k⟩
noncomputable def sr (k : ℕ) : St := ⟨0, 0, 1, (1 / 2 : ℝ) ^ k / 2, (1 / 2 : ℝ) ^ k / 2⟩

theorem wr_valid (k : ℕ) : (wr k).Valid := ⟨one_pos, one_pos, by simp [wr]⟩
theorem sr_valid (k : ℕ) : Valid (sr k) := ⟨one_pos, by simp [sr], by simp [sr]⟩

theorem toyY :
    Tendsto (fun k : ℕ => (1 + 259 / 60) * (2 * (1 / 2 : ℝ) ^ k)) atTop (𝓝 0) ∧
      ∀ k, ({0} : Set ℂ) ⊆ closedBall 0 ((1 + 259 / 60) * (2 * (1 / 2 : ℝ) ^ k)) :=
  hYball_of_scaling (O := 0) (R := fun _ => {0}) (by norm_num) (by norm_num) (by norm_num) wr sr wr_valid sr_valid
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by
      intro p hp; rw [mem_singleton_iff] at hp; subst hp
      left; left; rw [mem_closedBall, dist_self]; positivity)

theorem toyP :
    Tendsto (fun k : ℕ => (1 + 259 / 60) * (2 * (1 / 2 : ℝ) ^ k)) atTop (𝓝 0) ∧
      ∀ k, ({0} : Set ℂ) ⊆ closedBall 0 ((1 + 259 / 60) * (2 * (1 / 2 : ℝ) ^ k)) :=
  hPball_of_scaling (O := 0) (R := fun _ => {0}) (by norm_num) (by norm_num) (by norm_num) wr sr wr_valid sr_valid
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by simp [wA, wr, S, sr, mk00, swapH0] <;> nlinarith [pow_pos (by norm_num : (0:ℝ) < 1/2) k, norm_nonneg ((1/2 : ℂ) ^ k)])
    (fun k => by
      intro p hp; rw [mem_singleton_iff] at hp; subst hp
      left; left; rw [mem_closedBall, dist_self]; positivity)

end R31

#print axioms R31.hex_unchanged
#print axioms R31.toyY
#print axioms R31.toyP
