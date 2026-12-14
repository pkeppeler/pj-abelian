import L35Convergence.Gamma

/-!
# Lemma L (NOTES 2.3): local integer witnesses on growing balls give a global witness

Let `A` be a matrix, `R_j → ∞`, `v_j : ℤ² → ℤ` with `v_j(0) = 0`, `Lap v_j ≤ 3` at every point of the
ball `{|a| + |b| ≤ R_j}` and `v_j(y) ≥ p_j·y + q_A(y)` there, for some `p_j ∈ ℝ²`. Then `A ∈ Γ₃`.

(The ℓ¹ ball is contained in the Euclidean ball of the same radius, so the hypotheses here are weaker
than NOTES' and the lemma is at least as strong.)

Proof as in NOTES 2.3: subtract the integer linear part `⌊p_j⌋·y` (fractional slopes in `[0,1)²`),
bound `v_j` below by `q_A(y) - |y|₁` and above by induction on `|y|₁`, so each `v_j(y)` ranges in a finite
set. Instead of a diagonal subsequence we take a cluster point of `(v_j, p_j)` in the compact product
`∏_y [lo y, hi y] × [0,1]²` (Tychonoff); each inequality involves finitely many coordinates.
-/

namespace L35

open SandpileL8.Grid Filter Topology

/-- `|y|₁` for a lattice point. -/
def l1 (a b : ℤ) : ℤ := |a| + |b|

lemma lap_sub_linear (v : ℤ → ℤ → ℤ) (c d : ℤ) (a b : ℤ) :
    lap (fun x y => v x y - c * x - d * y) a b = lap v a b := by
  simp only [lap]; ring

/-- Coarse bound `|q_A(y)| ≤ M |y|₁²`. -/
noncomputable def Mbd (A : Mat2) : ℝ := (|A 0 0| + |A 0 1| + |A 1 0| + |A 1 1|) / 2 + 1

lemma Mbd_pos (A : Mat2) : 0 < Mbd A := by unfold Mbd; positivity

lemma qf_zv_ge (A : Mat2) (a b : ℤ) : -(Mbd A * ((l1 a b : ℤ) : ℝ) ^ 2) ≤ qf A (zv a b) := by
  rw [qf_zv]
  simp only [l1]; push_cast
  set α := |(a : ℝ)|; set β := |(b : ℝ)|
  have ha : 0 ≤ α := abs_nonneg _; have hb : 0 ≤ β := abs_nonneg _
  have sa : (a : ℝ) ^ 2 = α ^ 2 := (sq_abs _).symm
  have sb : (b : ℝ) ^ 2 = β ^ 2 := (sq_abs _).symm
  have sab : |(a : ℝ) * b| = α * β := abs_mul _ _
  set S := |A 0 0| + |A 0 1| + |A 1 0| + |A 1 1|
  have p1 := abs_nonneg (A 0 0); have p2 := abs_nonneg (A 0 1)
  have p3 := abs_nonneg (A 1 0); have p4 := abs_nonneg (A 1 1)
  have h1 : -(|A 0 0| * α ^ 2) ≤ A 0 0 * (a : ℝ) ^ 2 := by
    rw [sa]; nlinarith [neg_abs_le (A 0 0), sq_nonneg α]
  have h2 : -(|A 1 1| * β ^ 2) ≤ A 1 1 * (b : ℝ) ^ 2 := by
    rw [sb]; nlinarith [neg_abs_le (A 1 1), sq_nonneg β]
  have h3 : -((|A 0 1| + |A 1 0|) * (α * β)) ≤ (A 0 1 + A 1 0) * a * b := by
    have e : |(A 0 1 + A 1 0) * (a * b)| ≤ (|A 0 1| + |A 1 0|) * (α * β) := by
      rw [abs_mul, sab]
      exact mul_le_mul_of_nonneg_right (abs_add_le _ _) (by positivity)
    have := neg_abs_le ((A 0 1 + A 1 0) * (a * b))
    have e2 : (A 0 1 + A 1 0) * a * b = (A 0 1 + A 1 0) * (a * b) := by ring
    linarith
  have hab : 0 ≤ α * β := mul_nonneg ha hb
  have k1 : |A 0 0| * α ^ 2 ≤ S * α ^ 2 := mul_le_mul_of_nonneg_right (by simp only [S]; linarith) (sq_nonneg _)
  have k2 : |A 1 1| * β ^ 2 ≤ S * β ^ 2 := mul_le_mul_of_nonneg_right (by simp only [S]; linarith) (sq_nonneg _)
  have k3 : (|A 0 1| + |A 1 0|) * (α * β) ≤ S * (α * β) :=
    mul_le_mul_of_nonneg_right (by simp only [S]; linarith) hab
  have k4 : S * (α ^ 2 + α * β + β ^ 2) ≤ S * (α + β) ^ 2 :=
    mul_le_mul_of_nonneg_left (by nlinarith) (by simp only [S]; positivity)
  have k5 : 0 ≤ (α + β) ^ 2 := sq_nonneg _
  unfold Mbd
  nlinarith

/-- Lower bound `ℓ(r) = -(M r² + r)`. -/
noncomputable def lowL (A : Mat2) (r : ℤ) : ℝ := -(Mbd A * (r : ℝ) ^ 2 + r)

lemma lowL_anti (A : Mat2) {r s : ℤ} (hr : 0 ≤ r) (hrs : r ≤ s) : lowL A s ≤ lowL A r := by
  unfold lowL
  have : (r : ℝ) ≤ s := by exact_mod_cast hrs
  have h0 : (0 : ℝ) ≤ r := by exact_mod_cast hr
  have hM := Mbd_pos A
  have hsq : (r : ℝ) ^ 2 ≤ (s : ℝ) ^ 2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hsq hM.le]

/-- Upper bound by layers: `K(0) = 0`, `K(m+1) = 4K(m) + 3 - 3ℓ(m+1)`. -/
noncomputable def upK (A : Mat2) : ℕ → ℝ
  | 0 => 0
  | m + 1 => 4 * upK A m + 3 - 3 * lowL A (m + 1)

lemma l1_nonneg (a b : ℤ) : 0 ≤ l1 a b := by unfold l1; positivity

/-- A lattice point with `|y|₁ = m + 1` has a neighbour with `|y'|₁ = m`; the other three
neighbours of `y'` have `|z|₁ ≤ m + 1`. -/
lemma exists_down (a b : ℤ) (h : 0 < l1 a b) :
    ∃ a' b', l1 a' b' = l1 a b - 1 ∧
      ((a = a' + 1 ∧ b = b') ∨ (a = a' - 1 ∧ b = b') ∨ (a = a' ∧ b = b' + 1) ∨ (a = a' ∧ b = b' - 1)) := by
  unfold l1 at *
  rcases lt_trichotomy a 0 with ha | ha | ha
  · exact ⟨a + 1, b, by rw [abs_of_neg ha, abs_of_nonpos (by omega)]; ring, Or.inr (Or.inl ⟨by ring, rfl⟩)⟩
  · subst ha
    rcases lt_trichotomy b 0 with hb | hb | hb
    · exact ⟨0, b + 1, by simp only [abs_zero, zero_add]; rw [abs_of_neg hb, abs_of_nonpos (by omega : b + 1 ≤ 0)]; ring,
        Or.inr (Or.inr (Or.inr ⟨rfl, by ring⟩))⟩
    · subst hb; simp at h
    · exact ⟨0, b - 1, by simp only [abs_zero, zero_add]; rw [abs_of_pos hb, abs_of_nonneg (by omega : (0:ℤ) ≤ b - 1)],
        Or.inr (Or.inr (Or.inl ⟨rfl, by ring⟩))⟩
  · exact ⟨a - 1, b, by rw [abs_of_pos ha, abs_of_nonneg (by omega)]; ring, Or.inl ⟨by ring, rfl⟩⟩

lemma l1_nb_le (a b : ℤ) (da db : ℤ) (hd : |da| + |db| ≤ 1) : l1 (a + da) (b + db) ≤ l1 a b + 1 := by
  unfold l1
  have := abs_add_le a da; have := abs_add_le b db
  linarith

/-- Upper bound: if `Lap w ≤ 3` on the `ℓ¹`-ball of radius `R`, `w(0) = 0`, and `w ≥ ℓ(|y|₁)` there,
then `w(y) ≤ K(|y|₁)` on it. -/
lemma upper_bound (A : Mat2) (w : ℤ → ℤ → ℤ) (R : ℤ) (h0 : w 0 0 = 0)
    (hlap : ∀ a b, l1 a b ≤ R → lap w a b ≤ 3)
    (hlow : ∀ a b, l1 a b ≤ R → lowL A (l1 a b) ≤ w a b) :
    ∀ m : ℕ, ∀ a b, l1 a b = m → (m : ℤ) ≤ R → (w a b : ℝ) ≤ upK A m := by
  intro m
  induction m with
  | zero =>
    intro a b h _
    have : a = 0 ∧ b = 0 := by unfold l1 at h; constructor <;> cases abs_cases a <;> cases abs_cases b <;> omega
    rw [this.1, this.2, h0]; simp [upK]
  | succ m ih =>
    intro a b h hR
    obtain ⟨a', b', h', hnb⟩ := exists_down a b (by rw [h]; omega)
    have hm : l1 a' b' = m := by rw [h', h]; push_cast; ring
    have hup := ih a' b' hm (by omega)
    have hl := hlap a' b' (by rw [hm]; omega)
    simp only [lap] at hl
    have hlowz : ∀ da db : ℤ, |da| + |db| ≤ 1 → lowL A (m + 1) ≤ w (a' + da) (b' + db) := by
      intro da db hd
      have h1 := l1_nb_le a' b' da db hd
      have h2 := hlow (a' + da) (b' + db) (by rw [hm] at h1; omega)
      refine le_trans (lowL_anti A (l1_nonneg _ _) ?_) h2
      rw [hm] at h1; push_cast; exact h1
    have z1 := hlowz 1 0 (by norm_num); have z2 := hlowz (-1) 0 (by norm_num)
    have z3 := hlowz 0 1 (by norm_num); have z4 := hlowz 0 (-1) (by norm_num)
    simp only [add_zero, ← sub_eq_add_neg] at z1 z2 z3 z4
    have hl' : ((w (a' + 1) b' + w (a' - 1) b' + w a' (b' + 1) + w a' (b' - 1) - 4 * w a' b' : ℤ) : ℝ)
        ≤ 3 := by exact_mod_cast hl
    push_cast at hl'
    simp only [upK]
    push_cast
    rcases hnb with ⟨e1, e2⟩ | ⟨e1, e2⟩ | ⟨e1, e2⟩ | ⟨e1, e2⟩ <;> subst e1 e2 <;> linarith

/-- **Lemma L.** -/
theorem lemmaL {A : Mat2} {R : ℕ → ℤ} (hR : Tendsto R atTop atTop) {v : ℕ → ℤ → ℤ → ℤ}
    {p : ℕ → Fin 2 → ℝ} (h0 : ∀ j, v j 0 0 = 0)
    (hlap : ∀ j a b, l1 a b ≤ R j → lap (v j) a b ≤ 3)
    (hlow : ∀ j a b, l1 a b ≤ R j → p j 0 * a + p j 1 * b + qf A (zv a b) ≤ v j a b) :
    A ∈ Gamma3 := by
  -- normalised witnesses
  set fl : ℕ → Fin 2 → ℤ := fun j i => ⌊p j i⌋
  set v' : ℕ → ℤ → ℤ → ℤ := fun j x y => v j x y - fl j 0 * x - fl j 1 * y
  set p' : ℕ → Fin 2 → ℝ := fun j i => p j i - fl j i
  have hp'01 : ∀ j i, 0 ≤ p' j i ∧ p' j i ≤ 1 := fun j i =>
    ⟨by simp only [p', fl]; linarith [Int.floor_le (p j i)],
     by simp only [p', fl]; linarith [Int.lt_floor_add_one (p j i)]⟩
  have hlap' : ∀ j a b, l1 a b ≤ R j → lap (v' j) a b ≤ 3 := fun j a b h => by
    simp only [v']; rw [lap_sub_linear]; exact hlap j a b h
  have hlow' : ∀ j a b, l1 a b ≤ R j → p' j 0 * a + p' j 1 * b + qf A (zv a b) ≤ v' j a b := by
    intro j a b h
    have := hlow j a b h
    simp only [v', p']; push_cast; linarith
  have hpy : ∀ j a b, -((l1 a b : ℤ) : ℝ) ≤ p' j 0 * a + p' j 1 * b := by
    intro j a b
    simp only [l1]; push_cast
    have h1 := hp'01 j 0; have h2 := hp'01 j 1
    have e1 : -(|(a : ℝ)|) * 1 ≤ p' j 0 * a := by
      rcases le_total 0 (a : ℝ) with ha | ha
      · rw [abs_of_nonneg ha]; nlinarith
      · rw [abs_of_nonpos ha]; nlinarith
    have e2 : -(|(b : ℝ)|) * 1 ≤ p' j 1 * b := by
      rcases le_total 0 (b : ℝ) with hb | hb
      · rw [abs_of_nonneg hb]; nlinarith
      · rw [abs_of_nonpos hb]; nlinarith
    linarith
  have hlowL : ∀ j a b, l1 a b ≤ R j → lowL A (l1 a b) ≤ v' j a b := by
    intro j a b h
    have := hlow' j a b h; have := hpy j a b; have := qf_zv_ge A a b
    unfold lowL; linarith
  have h0' : ∀ j, v' j 0 0 = 0 := fun j => by simp [v', h0]
  -- the box
  set lo : ℤ × ℤ → ℤ := fun y => ⌊lowL A (l1 y.1 y.2)⌋
  set hi : ℤ × ℤ → ℤ := fun y => ⌈upK A (l1 y.1 y.2).toNat⌉
  have hbox : ∀ j y, l1 y.1 y.2 ≤ R j → lo y ≤ v' j y.1 y.2 ∧ v' j y.1 y.2 ≤ hi y := by
    intro j y h
    refine ⟨Int.floor_le_iff.2 (by have := hlowL j y.1 y.2 h; push_cast; linarith), ?_⟩
    have := upper_bound A (v' j) (R j) (h0' j) (hlap' j) (hlowL j) (l1 y.1 y.2).toNat y.1 y.2
      (Int.toNat_of_nonneg (l1_nonneg _ _)).symm (by rw [Int.toNat_of_nonneg (l1_nonneg _ _)]; exact h)
    exact Int.cast_le.1 (le_trans this (Int.le_ceil _))
  -- clamped sequence in a compact set
  set seq : ℕ → (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) :=
    fun j => (fun y => max (lo y) (min (hi y) (v' j y.1 y.2)), p' j)
  set S : Set ((ℤ × ℤ → ℤ) × (Fin 2 → ℝ)) :=
    (Set.univ.pi fun y => Set.Icc (lo y) (hi y)) ×ˢ (Set.univ.pi fun _ => Set.Icc (0 : ℝ) 1)
  have hS : IsCompact S :=
    (isCompact_univ_pi fun y => (Set.finite_Icc (lo y) (hi y)).isCompact).prod
      (isCompact_univ_pi fun _ => isCompact_Icc)
  have hseqS : ∀ j, seq j ∈ S := by
    intro j
    refine ⟨fun y _ => ⟨le_max_left _ _, ?_⟩, fun i _ => hp'01 j i⟩
    rcases le_total (lo y) (hi y) with h | h
    · exact max_le h (min_le_left _ _)
    · -- empty box cannot happen for large `j`, but the clamp still lands in `Icc`
      have : lo y ≤ hi y := by
        obtain ⟨j', hj'⟩ := (hR.eventually (eventually_ge_atTop (l1 y.1 y.2))).exists
        exact le_trans (hbox j' y hj').1 (hbox j' y hj').2
      exact max_le this (min_le_left _ _)
  obtain ⟨⟨V, P⟩, hVP, hcl⟩ := hS.exists_mapClusterPt (f := atTop) (u := seq)
    (tendsto_principal.2 (Eventually.of_forall hseqS))
  have hP01 : ∀ i, 0 ≤ P i ∧ P i ≤ 1 := fun i => hVP.2 i (Set.mem_univ _)
  -- frequently close on a finite set of coordinates
  have key : ∀ (T : Finset (ℤ × ℤ)) (δ : ℝ), 0 < δ → ∀ N : ℤ,
      ∃ j, N ≤ R j ∧ (∀ y ∈ T, V y = max (lo y) (min (hi y) (v' j y.1 y.2))) ∧
        ∀ i, |p' j i - P i| < δ := by
    intro T δ hδ N
    set U : Set ((ℤ × ℤ → ℤ) × (Fin 2 → ℝ)) :=
      {q | (∀ y ∈ T, q.1 y = V y) ∧ ∀ i, |q.2 i - P i| < δ}
    have hUo : IsOpen U := by
      have hU2 : U = {q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) | ∀ y ∈ T, q.1 y = V y} ∩
          {q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) | ∀ i, |q.2 i - P i| < δ} := rfl
      rw [hU2]
      refine IsOpen.inter ?_ ?_
      · have : {q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) | ∀ y ∈ T, q.1 y = V y} =
            ⋂ y ∈ T, {q | q.1 y = V y} := by ext; simp
        show IsOpen {q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) | ∀ y ∈ T, q.1 y = V y}
        rw [this]
        exact isOpen_biInter_finset fun y _ =>
          (isOpen_discrete ({V y} : Set ℤ)).preimage
            (f := fun q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) => q.1 y) ((continuous_apply y).comp continuous_fst)
      · have : {q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) | ∀ i, |q.2 i - P i| < δ} =
            ⋂ i, {q | |q.2 i - P i| < δ} := by ext; simp
        show IsOpen {q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) | ∀ i, |q.2 i - P i| < δ}
        rw [this]
        exact isOpen_iInter_of_finite fun i =>
          isOpen_lt (f := fun q : (ℤ × ℤ → ℤ) × (Fin 2 → ℝ) => |q.2 i - P i|) (by fun_prop)
            continuous_const
    have hU : U ∈ 𝓝 (V, P) := hUo.mem_nhds ⟨fun _ _ => rfl, fun i => by simp [hδ]⟩
    obtain ⟨j, hj1, hj2⟩ := ((hcl.frequently hU).and_eventually
      (hR.eventually (eventually_ge_atTop N))).exists
    exact ⟨j, hj2, fun y hy => (hj1.1 y hy).symm, hj1.2⟩
  have clamp_eq : ∀ j y, l1 y.1 y.2 ≤ R j → max (lo y) (min (hi y) (v' j y.1 y.2)) = v' j y.1 y.2 :=
    fun j y h => by rw [min_eq_right (hbox j y h).2, max_eq_right (hbox j y h).1]
  set w : ℤ → ℤ → ℤ := fun a b => V (a, b)
  refine ⟨w, fun a b => ?_, fun ε hε => ?_⟩
  · -- `Lap w ≤ 3`
    obtain ⟨j, hj, hT, -⟩ := key {(a, b), (a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)} 1 one_pos
      (l1 a b + 1)
    have hv : ∀ da db : ℤ, |da| + |db| ≤ 1 → (a + da, b + db) ∈
        ({(a, b), (a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)} : Finset (ℤ × ℤ)) →
        w (a + da) (b + db) = v' j (a + da) (b + db) := by
      intro da db hd hmem
      simp only [w]; rw [hT _ hmem]
      exact clamp_eq j _ (le_trans (l1_nb_le a b da db hd) hj)
    have e0 := hv 0 0 (by norm_num) (by simp)
    have e1 := hv 1 0 (by norm_num) (by simp)
    have e2 := hv (-1) 0 (by norm_num) (by simp [sub_eq_add_neg])
    have e3 := hv 0 1 (by norm_num) (by simp)
    have e4 := hv 0 (-1) (by norm_num) (by simp [sub_eq_add_neg])
    simp only [add_zero, ← sub_eq_add_neg] at e0 e1 e2 e3 e4
    have := hlap' j a b (by linarith)
    simp only [lap] at this ⊢
    rw [e0, e1, e2, e3, e4]; exact this
  · -- growth: `w(y) ≥ P·y + q_A(y) ≥ q_A(y) - |y|₁`
    have hwlow : ∀ a b, P 0 * a + P 1 * b + qf A (zv a b) ≤ (w a b : ℝ) := by
      intro a b
      apply le_of_forall_pos_lt_add
      intro δ hδ
      set δ' := δ / (2 * ((l1 a b : ℝ) + 1))
      have hl1 : (0 : ℝ) ≤ l1 a b := by exact_mod_cast l1_nonneg a b
      have hδ' : 0 < δ' := by positivity
      obtain ⟨j, hj, hT, hp⟩ := key {(a, b)} δ' hδ' (l1 a b)
      have e := hT (a, b) (by simp)
      rw [clamp_eq j (a, b) hj] at e
      have hv := hlow' j a b hj
      simp only [w]; rw [e]
      have hd0 := abs_lt.1 (hp 0); have hd1 := abs_lt.1 (hp 1)
      have hab : |(a : ℝ)| + |(b : ℝ)| = l1 a b := by simp [l1]
      have k0 : |(P 0 - p' j 0) * a| ≤ δ' * |(a : ℝ)| := by
        rw [abs_mul]; exact mul_le_mul_of_nonneg_right (by rw [abs_sub_comm]; exact (hp 0).le)
          (abs_nonneg _)
      have k1 : |(P 1 - p' j 1) * b| ≤ δ' * |(b : ℝ)| := by
        rw [abs_mul]; exact mul_le_mul_of_nonneg_right (by rw [abs_sub_comm]; exact (hp 1).le)
          (abs_nonneg _)
      have k2 : δ' * (|(a : ℝ)| + |(b : ℝ)|) < δ := by
        rw [hab]; simp only [δ']
        rw [div_mul_eq_mul_div, div_lt_iff₀ (by positivity)]; nlinarith
      have := le_abs_self ((P 0 - p' j 0) * a); have := le_abs_self ((P 1 - p' j 1) * b)
      nlinarith
    have hb : ∀ a b : ℤ, -(1 * (|(a : ℝ)| + |(b : ℝ)|) + 0) ≤ (w a b : ℝ) - qf A (zv a b) := by
      intro a b
      have := hwlow a b
      have h1 := hP01 0; have h2 := hP01 1
      have e1 : -(|(a : ℝ)|) ≤ P 0 * a := by
        rcases le_total 0 (a : ℝ) with ha | ha
        · rw [abs_of_nonneg ha]; nlinarith
        · rw [abs_of_nonpos ha]; nlinarith
      have e2 : -(|(b : ℝ)|) ≤ P 1 * b := by
        rcases le_total 0 (b : ℝ) with hb | hb
        · rw [abs_of_nonneg hb]; nlinarith
        · rw [abs_of_nonpos hb]; nlinarith
      linarith
    refine (eventually_of_linear_bound (by norm_num) le_rfl hb ε hε).mono fun q hq => ?_
    linarith

end L35
