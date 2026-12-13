import SandpileL8.Checker.Bern

/-!
# Reflective checker, part 3: bivariate polynomials and the positivity criterion on `[0,1]^2`

`P : List (List QT)` is `Σ_i s^i Σ_j P_ij w^j` (`eval2`). `bern2 ds dw P` is the list over `j` of columns over `k`:
`P = Σ_j (Σ_k B_jk s^k (1-s)^(ds-k)) w^j (1-w)^(dw-j)` (`bern2_correct`).

`checkPos` is L11's `Cert2.positive` criterion on one cell: all coefficients `>= 0` (exact zeros allowed), one
coefficient `> 0`, and for each REQUIRED (closed) edge a positive coefficient on that edge, and for each required corner a
positive corner coefficient. `checkPos_sound`: then `P > 0` at every point of `[0,1]^2` that is not on a non-required edge.
`checkNN_sound`: all coefficients `>= 0` gives `P >= 0` on `[0,1]^2` (L11's `Cert2.nonneg`).
-/

namespace SandpileL8.Checker

open QT

/-! ## Computation -/

def transposeN (m : Nat) : List (List QT) → List (List QT)
  | [] => List.replicate m []
  | r :: rs => List.zipWith (· :: ·) r (transposeN m rs)

def bern2 (ds dw : Nat) (P : List (List QT)) : List (List QT) :=
  (transposeN (dw + 1) (P.map (btF dw))).map (btF ds)

theorem bern2_eq (ds dw : Nat) (P : List (List QT)) :
    bern2 ds dw P = (transposeN (dw + 1) (P.map (bt dw))).map (bt ds) := by
  have e1 : btF dw = bt dw := funext (btF_eq dw)
  have e2 : btF ds = bt ds := funext (btF_eq ds)
  rw [bern2, e1, e2]

def shapeOK (ds dw : Nat) (P : List (List QT)) : Bool :=
  decide (P.length ≤ ds + 1) && P.all (fun r => decide (r.length ≤ dw + 1))

def bshape (ds dw : Nat) (B : List (List QT)) : Bool :=
  B.length == dw + 1 && B.all (fun c => c.length == ds + 1)

/-- The strict criterion on a Bernstein matrix `B` (list over `j` of columns over `k`). -/
def critPos (ds dw : Nat) (B : List (List QT)) (rs0 rs1 rw0 rw1 : Bool) : Bool :=
  bshape ds dw B &&
  B.all (fun col => col.all QT.ok) &&
  B.any (fun col => col.any QT.pos) &&
  (!rs0 || B.any (fun col => (col.headD QT.zero).pos)) &&
  (!rs1 || B.any (fun col => (col.getLastD QT.zero).pos)) &&
  (!rw0 || (B.headD []).any QT.pos) &&
  (!rw1 || (B.getLastD []).any QT.pos) &&
  (!(rs0 && rw0) || ((B.headD []).headD QT.zero).pos) &&
  (!(rs0 && rw1) || ((B.getLastD []).headD QT.zero).pos) &&
  (!(rs1 && rw0) || ((B.headD []).getLastD QT.zero).pos) &&
  (!(rs1 && rw1) || ((B.getLastD []).getLastD QT.zero).pos)

def checkPos (ds dw : Nat) (P : List (List QT)) (rs0 rs1 rw0 rw1 : Bool) : Bool :=
  shapeOK ds dw P && critPos ds dw (bern2 ds dw P) rs0 rs1 rw0 rw1

def checkNN (ds dw : Nat) (P : List (List QT)) : Bool :=
  shapeOK ds dw P && (bern2 ds dw P).all (fun col => col.all QT.ok)

/-! ## Evaluation and correctness of `bern2` -/

noncomputable def eval2 : List (List QT) → ℝ → ℝ → ℝ
  | [], _, _ => 0
  | r :: rs, s, w => peval r w + s * eval2 rs s w

/-- `Σ_i s^i bv dw (R_i) w`. -/
noncomputable def evalR (dw : ℕ) : List (List QT) → ℝ → ℝ → ℝ
  | [], _, _ => 0
  | r :: rs, s, w => bv dw (r.map QT.val) w + s * evalR dw rs s w

theorem addL_length : ∀ (p q : List QT), (addL p q).length = max p.length q.length
  | x :: xs, y :: ys => by simp [addL, addL_length xs ys, Nat.succ_max_succ]
  | x :: xs, [] => by simp [addL]
  | [], ys => by cases ys <;> simp [addL]

theorem zerosQT_length : ∀ n, (zerosQT n).length = n + 1
  | 0 => rfl
  | n + 1 => by simp [zerosQT, zerosQT_length n]

theorem bt_length : ∀ (n : ℕ) (c : List QT), c.length ≤ n + 1 → (bt n c).length = n + 1
  | n, [], _ => by simp [bt, zerosQT_length]
  | 0, [c], _ => by simp [bt]
  | 0, _ :: _ :: _, h => by simp at h
  | n + 1, c :: rest, h => by
    have hr : rest.length ≤ n + 1 := by simpa using h
    simp [bt, addL_length, binomRow_length, bt_length n rest hr]

theorem bv_replicate_zero : ∀ (n k : ℕ) (s : ℝ), bv n (List.replicate k 0) s = 0
  | _, 0, _ => by simp [bv]
  | n, k + 1, s => by simp only [List.replicate_succ, bv, zero_mul, zero_add]; rw [bv_replicate_zero]; ring

theorem transposeN_length : ∀ (m : ℕ) (R : List (List QT)), (∀ r ∈ R, r.length = m) → (transposeN m R).length = m
  | m, [], _ => by simp [transposeN]
  | m, r :: rs, h => by
    simp only [transposeN, List.length_zipWith]
    rw [transposeN_length m rs (fun r' hr' => h r' (List.mem_cons_of_mem _ hr')), h r (List.mem_cons_self ..)]
    simp

theorem mem_zipWith_cons : ∀ (r : List QT) (T : List (List QT)) (col : List QT),
    col ∈ List.zipWith (· :: ·) r T → ∃ x c, c ∈ T ∧ col = x :: c
  | [], _, _, h => by simp at h
  | _ :: _, [], _, h => by simp at h
  | x :: xs, c :: cs, col, h => by
    simp only [List.zipWith_cons_cons, List.mem_cons] at h
    rcases h with h | h
    · exact ⟨x, c, List.mem_cons_self .., h⟩
    · obtain ⟨y, d, hd, he⟩ := mem_zipWith_cons xs cs col h
      exact ⟨y, d, List.mem_cons_of_mem _ hd, he⟩

theorem transposeN_col_length : ∀ (m : ℕ) (R : List (List QT)), (∀ r ∈ R, r.length = m) →
    ∀ col ∈ transposeN m R, col.length = R.length
  | m, [], _, col, hc => by simp [transposeN] at hc; rw [hc.2]; rfl
  | m, r :: rs, h, col, hc => by
    simp only [transposeN] at hc
    obtain ⟨x, c, hc', rfl⟩ := mem_zipWith_cons r (transposeN m rs) col hc
    simp only [List.length_cons]
    rw [transposeN_col_length m rs (fun r' hr' => h r' (List.mem_cons_of_mem _ hr')) c hc']

theorem map_peval_zipWith (s : ℝ) : ∀ (r : List QT) (T : List (List QT)), r.length = T.length →
    (List.zipWith (· :: ·) r T).map (fun col => peval col s)
      = addR (r.map QT.val) ((T.map (fun col => peval col s)).map (s * ·))
  | [], [], _ => by simp [addR]
  | x :: xs, c :: cs, h => by
    simp only [List.zipWith_cons_cons, List.map_cons, peval, addR]
    rw [map_peval_zipWith s xs cs (by simpa using h)]
  | [], _ :: _, h => by simp at h
  | _ :: _, [], h => by simp at h

theorem evalR_transpose (dw : ℕ) (s w : ℝ) : ∀ (R : List (List QT)), (∀ r ∈ R, r.length = dw + 1) →
    evalR dw R s w = bv dw ((transposeN (dw + 1) R).map (fun col => peval col s)) w
  | [], _ => by simp [evalR, transposeN, peval, bv_replicate_zero]
  | r :: rs, h => by
    have hrs : ∀ r' ∈ rs, r'.length = dw + 1 := fun r' hr' => h r' (List.mem_cons_of_mem _ hr')
    simp only [evalR, transposeN]
    rw [map_peval_zipWith s r _ (by rw [transposeN_length _ _ hrs, h r (List.mem_cons_self ..)]),
      bv_addR, bv_smul, evalR_transpose dw s w rs hrs]

theorem eval2_evalR (dw : ℕ) (s w : ℝ) : ∀ (P : List (List QT)), (∀ r ∈ P, r.length ≤ dw + 1) →
    eval2 P s w = evalR dw (P.map (bt dw)) s w
  | [], _ => by simp [eval2, evalR]
  | r :: rs, h => by
    simp only [eval2, List.map_cons, evalR]
    rw [bt_correct dw r w (h r (List.mem_cons_self ..)),
      eval2_evalR dw s w rs (fun r' hr' => h r' (List.mem_cons_of_mem _ hr'))]

theorem bern2_correct (ds dw : ℕ) (P : List (List QT)) (hs : P.length ≤ ds + 1)
    (hw : ∀ r ∈ P, r.length ≤ dw + 1) (s w : ℝ) :
    eval2 P s w = bv dw ((bern2 ds dw P).map (fun col => bv ds (col.map QT.val) s)) w := by
  have hR : ∀ r ∈ P.map (bt dw), r.length = dw + 1 := by
    intro r hr
    obtain ⟨r0, h0, rfl⟩ := List.mem_map.1 hr
    exact bt_length dw r0 (hw r0 h0)
  rw [eval2_evalR dw s w P hw, evalR_transpose dw s w _ hR, bern2_eq, List.map_map]
  congr 1
  apply List.map_congr_left
  intro col hcol
  simp only [Function.comp]
  have := transposeN_col_length (dw + 1) _ hR col hcol
  rw [bt_correct ds col s (by rw [this]; simpa using hs)]

/-! ## Soundness of the criteria -/

theorem map_headD {α β : Type*} (f : α → β) (d : α) : ∀ l : List α, (l.map f).headD (f d) = f (l.headD d)
  | [] => rfl
  | _ :: _ => rfl

theorem map_getLastD {α β : Type*} (f : α → β) (d : α) : ∀ l : List α, (l.map f).getLastD (f d) = f (l.getLastD d)
  | [] => rfl
  | [_] => rfl
  | x :: y :: l => by
    simp only [List.map_cons, List.getLastD_cons]
    exact map_getLastD f y l

/-- One-dimensional strict positivity at a point of `[0,1]`. -/
theorem bv_pos_at (n : ℕ) (q : List ℝ) (hl : q.length = n + 1) (hq : ∀ c ∈ q, 0 ≤ c) {s : ℝ} (hs0 : 0 ≤ s)
    (hs1 : s ≤ 1) (hint : 0 < s → s < 1 → ∃ c ∈ q, 0 < c) (h0 : s = 0 → 0 < q.headD 0)
    (h1 : s = 1 → 0 < q.getLastD 0) : 0 < bv n q s := by
  rcases eq_or_lt_of_le hs0 with h | h
  · subst h
    obtain ⟨c, q', rfl⟩ : ∃ c q', q = c :: q' := by
      cases q with
      | nil => simp at hl
      | cons c q' => exact ⟨c, q', rfl⟩
    rw [bv_zero_left]; simpa using h0 rfl
  rcases eq_or_lt_of_le hs1 with h' | h'
  · subst h'; rw [bv_one n q hl]; exact h1 rfl
  · exact bv_pos n q hq (hint h h') h h'

theorem imp1 {b : Bool} {P : Prop} (h : b = false ∨ P) (hb : b = true) : P := by
  rcases h with h | h
  · rw [hb] at h; exact absurd h (by decide)
  · exact h

theorem imp2 {b c : Bool} {P : Prop} (h : (b && c) = false ∨ P) (hb : b = true) (hc : c = true) : P := by
  rcases h with h | h
  · rw [hb, hc] at h; exact absurd h (by decide)
  · exact h

/-- Soundness of `critPos`. -/
theorem critPos_sound (ds dw : ℕ) (B : List (List QT)) (rs0 rs1 rw0 rw1 : Bool)
    (h : critPos ds dw B rs0 rs1 rw0 rw1 = true) {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w)
    (hw1 : w ≤ 1) (es0 : s = 0 → rs0 = true) (es1 : s = 1 → rs1 = true) (ew0 : w = 0 → rw0 = true)
    (ew1 : w = 1 → rw1 = true) :
    0 < bv dw (B.map (fun col => bv ds (col.map QT.val) s)) w := by
  simp only [critPos, bshape, Bool.and_eq_true, Bool.or_eq_true, Bool.not_eq_true', List.all_eq_true,
    List.any_eq_true, beq_iff_eq, decide_eq_true_eq] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨hBl, hcl⟩, hok⟩, hany⟩, hs0e⟩, hs1e⟩, hw0e⟩, hw1e⟩, c00⟩, c01⟩, c10⟩, c11⟩ := h
  -- column values
  set f := fun col : List QT => bv ds (col.map QT.val) s with hf
  have hcolnn : ∀ col ∈ B, 0 ≤ f col := fun col hc =>
    bv_nonneg ds _ (fun c hc' => by
      obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hc'
      exact QT.ok_sound (hok col hc x hx)) hs0 hs1
  have hcolpos : ∀ col ∈ B, (0 < s → s < 1 → ∃ x ∈ col, x.pos = true) → (s = 0 → (col.headD QT.zero).pos = true)
      → (s = 1 → (col.getLastD QT.zero).pos = true) → 0 < f col := by
    intro col hc hi h0 h1
    apply bv_pos_at ds _ (by simp [hcl col hc]) (fun c hc' => by
      obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hc'
      exact QT.ok_sound (hok col hc x hx)) hs0 hs1
    · intro a b
      obtain ⟨x, hx, hp⟩ := hi a b
      exact ⟨x.val, List.mem_map_of_mem hx, QT.pos_sound hp⟩
    · intro e
      have := map_headD QT.val QT.zero col
      rw [QT.val_zero] at this; rw [this]; exact QT.pos_sound (h0 e)
    · intro e
      have := map_getLastD QT.val QT.zero col
      rw [QT.val_zero] at this; rw [this]; exact QT.pos_sound (h1 e)
  have hf0 : f [] = 0 := by simp [hf, bv]
  obtain ⟨c0, B', rfl⟩ : ∃ c0 B', B = c0 :: B' := by
    cases B with
    | nil => simp at hBl
    | cons c0 B' => exact ⟨c0, B', rfl⟩
  have hlast : (c0 :: B').getLastD [] ∈ c0 :: B' := by
    cases B' with
    | nil => simp
    | cons d B'' => simp only [List.getLastD_cons]; exact List.mem_cons_of_mem _ List.getLastD_mem_cons
  apply bv_pos_at dw _ (by simpa using hBl) (fun v hv => by
      obtain ⟨col, hc, rfl⟩ := List.mem_map.1 hv; exact hcolnn col hc) hw0 hw1
  · intro _ _
    rcases eq_or_lt_of_le hs0 with e | e
    · obtain ⟨col, hc, hp⟩ := imp1 hs0e (es0 e.symm)
      exact ⟨f col, List.mem_map_of_mem hc, hcolpos col hc (fun a _ => absurd e.symm (ne_of_gt a))
        (fun _ => hp) (fun e' => by rw [← e] at e'; norm_num at e')⟩
    rcases eq_or_lt_of_le hs1 with e' | e'
    · obtain ⟨col, hc, hp⟩ := imp1 hs1e (es1 e')
      exact ⟨f col, List.mem_map_of_mem hc, hcolpos col hc (fun _ b => absurd e' (ne_of_lt b))
        (fun e'' => by rw [e''] at e'; norm_num at e') (fun _ => hp)⟩
    · obtain ⟨col, hc, x, hx, hp⟩ := hany
      exact ⟨f col, List.mem_map_of_mem hc, hcolpos col hc (fun _ _ => ⟨x, hx, hp⟩)
        (fun e'' => absurd e'' (ne_of_gt e)) (fun e'' => absurd e'' (ne_of_lt e'))⟩
  · intro ew
    have hw := ew0 ew
    simp only [List.map_cons, List.headD_cons]
    apply hcolpos c0 (List.mem_cons_self ..)
    · intro _ _; simpa using imp1 hw0e hw
    · intro e; simpa using imp2 c00 (es0 e) hw
    · intro e; simpa using imp2 c10 (es1 e) hw
  · intro ew
    have hw := ew1 ew
    rw [← hf0, map_getLastD]
    apply hcolpos _ hlast
    · intro _ _; exact imp1 hw1e hw
    · intro e; exact imp2 c01 (es0 e) hw
    · intro e; exact imp2 c11 (es1 e) hw

/-- **Soundness of the strict cell check.** -/
theorem checkPos_sound (ds dw : ℕ) (P : List (List QT)) (rs0 rs1 rw0 rw1 : Bool)
    (h : checkPos ds dw P rs0 rs1 rw0 rw1 = true) {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w)
    (hw1 : w ≤ 1) (es0 : s = 0 → rs0 = true) (es1 : s = 1 → rs1 = true) (ew0 : w = 0 → rw0 = true)
    (ew1 : w = 1 → rw1 = true) : 0 < eval2 P s w := by
  simp only [checkPos, shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨hl, hr⟩, hc⟩ := h
  rw [bern2_correct ds dw P hl hr]
  exact critPos_sound ds dw _ rs0 rs1 rw0 rw1 hc hs0 hs1 hw0 hw1 es0 es1 ew0 ew1

/-- **Soundness of the nonnegative cell check.** -/
theorem checkNN_sound (ds dw : ℕ) (P : List (List QT)) (h : checkNN ds dw P = true) {s w : ℝ} (hs0 : 0 ≤ s)
    (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) : 0 ≤ eval2 P s w := by
  simp only [checkNN, shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨hl, hr⟩, hc⟩ := h
  rw [bern2_correct ds dw P hl hr]
  apply bv_nonneg _ _ _ hw0 hw1
  intro v hv
  obtain ⟨col, hcol, rfl⟩ := List.mem_map.1 hv
  apply bv_nonneg _ _ _ hs0 hs1
  intro c hc'
  obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hc'
  exact QT.ok_sound (hc col hcol x hx)

end SandpileL8.Checker
