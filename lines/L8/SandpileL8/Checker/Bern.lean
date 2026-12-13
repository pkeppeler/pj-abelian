import SandpileL8.Checker.QT

/-!
# Reflective checker, part 2: univariate lists, the Bernstein-type basis, and the transform `bt`

* `peval c s = c_0 + c_1 s + ...` (Horner);
* `bv n q s = Σ_k q_k s^k (1-s)^(n-k)` (the basis without binomials, as `CertPilot.bern`);
* `bt n c`: integer transform of monomial coefficients into `bv`-coefficients, `q_k = Σ_{m ≤ k} C(n-m, k-m) c_m`,
  computed by the recursion `bt (n+1) (c :: rest) = c · binomRow (n+1) + (0 :: bt n rest)`;
* `bt_correct`: `bv n (bt n c) s = peval c s` whenever `c.length ≤ n + 1`.
-/

namespace SandpileL8.Checker

open QT

/-! ## Computation (kernel-reducible) -/

def addL : List QT → List QT → List QT
  | x :: xs, y :: ys => QT.add x y :: addL xs ys
  | xs, [] => xs
  | [], ys => ys

def binomRow : Nat → List Int
  | 0 => [1]
  | n + 1 => List.zipWith (· + ·) (0 :: binomRow n) (binomRow n ++ [0])

def zerosQT : Nat → List QT
  | 0 => [QT.zero]
  | n + 1 => QT.zero :: zerosQT n

def bt : Nat → List QT → List QT
  | n, [] => zerosQT n
  | 0, c :: _ => [c]
  | n + 1, c :: rest => addL ((binomRow (n + 1)).map (fun k => QT.smul k c)) (QT.zero :: bt n rest)

/-! ## Real-valued evaluation -/

noncomputable def peval : List QT → ℝ → ℝ
  | [], _ => 0
  | c :: cs, s => c.val + s * peval cs s

noncomputable def bv : ℕ → List ℝ → ℝ → ℝ
  | _, [], _ => 0
  | n, c :: q, s => c * (1 - s) ^ n + s * bv (n - 1) q s

/-! ## Lemmas on `bv` -/

theorem bv_nonneg (n : ℕ) (q : List ℝ) (hq : ∀ c ∈ q, 0 ≤ c) {s : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) :
    0 ≤ bv n q s := by
  induction q generalizing n with
  | nil => simp [bv]
  | cons c q ih =>
    simp only [bv]
    have h1 := hq c (List.mem_cons_self ..)
    have h2 := ih (n - 1) (fun d hd => hq d (List.mem_cons_of_mem _ hd))
    have h3 : 0 ≤ (1 - s) ^ n := pow_nonneg (by linarith) n
    positivity

theorem bv_pos (n : ℕ) (q : List ℝ) (hq : ∀ c ∈ q, 0 ≤ c) (hp : ∃ c ∈ q, 0 < c) {s : ℝ} (hs0 : 0 < s)
    (hs1 : s < 1) : 0 < bv n q s := by
  induction q generalizing n with
  | nil => obtain ⟨c, hc, _⟩ := hp; simp at hc
  | cons c q ih =>
    simp only [bv]
    have h1 := hq c (List.mem_cons_self ..)
    have hq' : ∀ d ∈ q, 0 ≤ d := fun d hd => hq d (List.mem_cons_of_mem _ hd)
    have h2 := bv_nonneg (n - 1) q hq' hs0.le hs1.le
    have h3 : 0 < (1 - s) ^ n := pow_pos (by linarith) n
    obtain ⟨d, hd, hdp⟩ := hp
    rcases List.mem_cons.1 hd with h | h
    · subst h
      have := mul_pos hdp h3
      have := mul_nonneg hs0.le h2
      linarith
    · have := ih (n - 1) hq' ⟨d, h, hdp⟩
      have := mul_pos hs0 this
      have := mul_nonneg h1 h3.le
      linarith

theorem bv_zero_left (n : ℕ) (c : ℝ) (q : List ℝ) : bv n (c :: q) 0 = c := by simp [bv]

/-- At `s = 1` only the last coefficient survives (`q.length = n + 1`). -/
theorem bv_one : ∀ (n : ℕ) (q : List ℝ), q.length = n + 1 → bv n q 1 = q.getLastD 0
  | _, [], h => by simp at h
  | 0, [c], _ => by simp [bv]
  | 0, _ :: _ :: _, h => by simp at h
  | n + 1, c :: q, h => by
    have hq : q.length = n + 1 := by simpa using h
    have ih := bv_one n q hq
    simp only [bv, Nat.add_sub_cancel, sub_self, one_mul, ih]
    cases q with
    | nil => simp at hq
    | cons d q' => simp

theorem bv_append_zero : ∀ (n : ℕ) (q : List ℝ) (s : ℝ), q.length = n + 1 →
    bv (n + 1) (q ++ [0]) s = (1 - s) * bv n q s
  | _, [], _, h => by simp at h
  | 0, [c], s, _ => by simp [bv]; ring
  | 0, _ :: _ :: _, _, h => by simp at h
  | n + 1, c :: q, s, h => by
    have hq : q.length = n + 1 := by simpa using h
    simp only [List.cons_append, bv, Nat.add_sub_cancel]
    rw [bv_append_zero n q s hq]
    ring

/-- `bv` is additive in the coefficient list (lists of any lengths, padded by zeros). -/
noncomputable def addR : List ℝ → List ℝ → List ℝ
  | x :: xs, y :: ys => (x + y) :: addR xs ys
  | xs, [] => xs
  | [], ys => ys

theorem bv_addR : ∀ (n : ℕ) (p q : List ℝ) (s : ℝ), bv n (addR p q) s = bv n p s + bv n q s
  | n, x :: xs, y :: ys, s => by
    simp only [addR, bv]; rw [bv_addR (n - 1) xs ys s]; ring
  | n, x :: xs, [], s => by simp [addR, bv]
  | n, [], ys, s => by cases ys <;> simp [addR, bv]

theorem map_val_addL : ∀ (p q : List QT), (addL p q).map QT.val = addR (p.map QT.val) (q.map QT.val)
  | x :: xs, y :: ys => by simp [addL, addR, map_val_addL xs ys]
  | x :: xs, [] => by simp [addL, addR]
  | [], ys => by cases ys <;> simp [addL, addR]

theorem bv_smul : ∀ (n : ℕ) (k : ℝ) (q : List ℝ) (s : ℝ), bv n (q.map (k * ·)) s = k * bv n q s
  | n, k, [], s => by simp [bv]
  | n, k, c :: q, s => by simp only [List.map_cons, bv]; rw [bv_smul (n - 1) k q s]; ring

theorem binomRow_length : ∀ n, (binomRow n).length = n + 1
  | 0 => rfl
  | n + 1 => by simp [binomRow, binomRow_length n]

/-- Partition of unity: `Σ_k C(n,k) s^k (1-s)^(n-k) = 1`. -/
theorem bv_binomRow : ∀ (n : ℕ) (s : ℝ), bv n ((binomRow n).map (fun k : Int => (k : ℝ))) s = 1
  | 0, s => by simp [binomRow, bv]
  | n + 1, s => by
    have hl := binomRow_length n
    have e : ((binomRow (n + 1)).map (fun k : Int => (k : ℝ)))
        = addR (0 :: (binomRow n).map (fun k : Int => (k : ℝ))) ((binomRow n).map (fun k : Int => (k : ℝ)) ++ [0]) := by
      simp only [binomRow]
      generalize binomRow n = l at hl ⊢
      clear hl
      suffices h : ∀ (a : List Int) (b : List Int), a.length = b.length →
          (List.zipWith (· + ·) a b).map (fun k : Int => (k : ℝ)) = addR (a.map (fun k : Int => (k : ℝ))) (b.map (fun k : Int => (k : ℝ))) by
        rw [h _ _ (by simp)]; simp
      intro a b hab
      induction a generalizing b with
      | nil => cases b <;> simp_all [addR]
      | cons x xs ih =>
        cases b with
        | nil => simp at hab
        | cons y ys =>
          simp only [List.zipWith_cons_cons, List.map_cons, addR, Int.cast_add]
          rw [ih ys (by simpa using hab)]
    rw [e, bv_addR, bv_append_zero n _ s (by simp [hl])]
    simp only [bv, zero_mul, zero_add, Nat.add_sub_cancel]
    rw [bv_binomRow n s]; ring

theorem bv_zeros : ∀ (n : ℕ) (s : ℝ), bv n ((zerosQT n).map QT.val) s = 0
  | 0, s => by simp [zerosQT, bv]
  | n + 1, s => by simp only [zerosQT, List.map_cons, val_zero, bv, zero_mul, zero_add, Nat.add_sub_cancel]; rw [bv_zeros n s]; ring

/-- **The transform is correct.** -/
theorem bt_correct : ∀ (n : ℕ) (c : List QT) (s : ℝ), c.length ≤ n + 1 → bv n ((bt n c).map QT.val) s = peval c s
  | n, [], s, _ => by simp [bt, peval, bv_zeros]
  | 0, [c], s, _ => by simp [bt, peval, bv]
  | 0, _ :: _ :: _, _, h => by simp at h
  | n + 1, c :: rest, s, h => by
    have hr : rest.length ≤ n + 1 := by simpa using h
    simp only [bt, map_val_addL, bv_addR, List.map_map]
    have e1 : (QT.val ∘ fun k : Int => QT.smul k c) = (fun x : ℝ => c.val * x) ∘ (fun k : Int => (k : ℝ)) := by
      funext k; simp [mul_comm]
    rw [e1, ← List.map_map, bv_smul, bv_binomRow]
    simp only [List.map_cons, val_zero, bv, zero_mul, zero_add, Nat.add_sub_cancel, peval]
    rw [bt_correct n rest s hr]; ring

end SandpileL8.Checker

namespace SandpileL8.Checker

/-! ## A faster transform: all binomial rows computed once -/

/-- `[binomRow n, binomRow (n-1), ..., binomRow 0]`. -/
def binomRows : Nat → List (List Int)
  | 0 => [binomRow 0]
  | n + 1 => binomRow (n + 1) :: binomRows n

/-- `bt` with the binomial rows supplied. -/
def btR : List (List Int) → List QT → List QT
  | [], _ => []
  | r :: _, [] => r.map (fun _ => QT.zero)
  | [r], c :: _ => r.map (fun k => QT.smul k c)
  | r :: r' :: rs, c :: rest => addL (r.map (fun k => QT.smul k c)) (QT.zero :: btR (r' :: rs) rest)

/-- Same transform, binomial rows computed once (`O(n^2)` instead of `O(n^3)`). -/
def btF (n : Nat) (c : List QT) : List QT := btR (binomRows n) c

theorem zerosQT_eq (n : Nat) : zerosQT n = (binomRow n).map (fun _ => QT.zero) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [zerosQT, ih]
    have h1 := binomRow_length n
    have h2 := binomRow_length (n + 1)
    apply List.ext_getElem
    · simp [h1, h2]
    · intro i hi1 hi2
      simp only [List.getElem_map]
      cases i <;> simp

theorem btF_eq : ∀ (n : Nat) (c : List QT), btF n c = bt n c
  | n, [] => by
    cases n with
    | zero => simp [btF, btR, binomRows, bt, zerosQT, binomRow, QT.zero]
    | succ n => simp only [btF, binomRows, btR, bt]; rw [zerosQT_eq]
  | 0, c :: rest => by
    simp only [btF, binomRows, btR, bt, binomRow, List.map_cons, List.map_nil]
    cases c; simp [QT.smul, Int.mul_def]
  | n + 1, c :: rest => by
    simp only [btF, binomRows, bt]
    have := btF_eq n rest
    simp only [btF] at this
    cases n with
    | zero => simp only [binomRows, btR] at this ⊢; rw [← this]
    | succ m => simp only [binomRows, btR] at this ⊢; rw [← this]

end SandpileL8.Checker
