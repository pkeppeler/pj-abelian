import L33Topology.ContactY

/-!
# L10 Theorem 4: the invariant `Q` and `Λ_Y ≠ 0` (re-proved from L8)

**Re-proved from L8** `lines/L8/SandpileL8/Lambda.lean` (statements and proofs copied, L8 names kept, in
`namespace L33.Contact`): `Qf`, `Q_left`, `Q_right`, `Qs`, `Q_node`, `lam_ratio`, `X0c`, `rho0`, `rho0_eq`,
`rho0_mem`, `unit_rho`, `pow_two_mul_ge`, **`lamY_ne_zero`**. The corner constants it uses are re-proved from
L8 `Algebra.lean` (`lam`, `mu`, `mu_mul`, `mu_eq_inv`), `SeamCurve.lean` (`lam_eq`) and `Seam.lean` (`lam_mem`),
also with L8 names. Changes: `Kt_pos hr ht` becomes `Kt_pos ht` (L33's `Kt_pos` omits `hr`).

This is the sign input for the Y-side contact triangle: `Λ_Y ≠ 0` at every node of the tree started at a unit
interval `[-n-1, -n]`.
-/

namespace L33.Contact

open L33.Seam

/-! ## Corner constants (re-proved from L8 Algebra / SeamCurve / Seam) -/

/-- `lambda = (6 tau^2 - 7 tau - 2)/7` (X-mode level ratio). -/
noncomputable def lam : ℝ := (6 * tau ^ 2 - 7 * tau - 2) / 7

/-- `mu = (13 - 4 tau^2)/7` (Y-mode level ratio). -/
noncomputable def mu : ℝ := (13 - 4 * tau ^ 2) / 7

/-- `mu = 1/(tau^2 + tau + 1)`. -/
theorem mu_mul : mu * (tau ^ 2 + tau + 1) = 1 := by
  unfold mu
  linear_combination (-2 / 7 * tau - 3 / 7) * tau_root'

theorem mu_eq_inv : mu = 1 / (tau ^ 2 + tau + 1) := by
  rw [eq_div_iff (by nlinarith [one_lt_tau] : (0:ℝ) < tau ^ 2 + tau + 1).ne']
  exact mu_mul

/-- `lambda = tau^2/(tau^2 + tau + 1) = tau^2 mu`. -/
theorem lam_eq : lam = tau ^ 2 / (tau ^ 2 + tau + 1) := by
  have h := one_lt_tau
  rw [eq_div_iff (by nlinarith)]
  unfold lam
  linear_combination (3 / 7 * tau + 1 / 7) * tau_root'

theorem lam_mem : (0.51 : ℝ) < lam ∧ lam < 0.53 := by
  have h := tau_mem
  have hsq := mul_pos (sub_pos.2 h.1) (sub_pos.2 h.2)
  have hsq2 := sq_nonneg (tau - 1.7148059167)
  unfold lam
  constructor <;> nlinarith

/-! ## L8 Lambda.lean -/

noncomputable def Qf (t r rho : ℝ) : ℝ := rho * (r + t) / (r * t + 1)

theorem Q_left {t r rho : ℝ} (ht : 1 < t) (hr : 0 < r) :
    Qf t (1 + r) (rho * (sY r t / sX r t)) = Qf t r rho / t ^ 2 := by
  have hK := Kt_pos ht
  have h0 : 0 < sX r t := (seam_bounds hr ht).1.1
  unfold Qf
  unfold sX sY at *
  have h1 : r + t ≠ 0 := by linarith
  have h2 : r * t + 1 ≠ 0 := by nlinarith
  have h3 : (1 + r) * t + 1 ≠ 0 := by nlinarith
  have h4 : r + t + 1 ≠ 0 := by linarith
  have h5 : t ≠ 0 := by linarith
  have h6 : Kt t ≠ 0 := hK.ne'
  field_simp
  ring

theorem Q_right {t r rho : ℝ} (ht : 1 < t) (hr : 0 < r) :
    Qf t (r / (1 + r)) (rho * ((1 - sY r t) / (1 - sX r t))) = t ^ 2 * Qf t r rho := by
  have hK := Kt_pos ht
  rw [one_sub_sX hr ht, one_sub_sY hr ht]
  unfold Qf
  have h1 : r + t ≠ 0 := by linarith
  have h2 : r * t + 1 ≠ 0 := by nlinarith
  have h3 : r * t + r + t ≠ 0 := by nlinarith
  have h4 : r * t + r + 1 ≠ 0 := by nlinarith
  have h5 : t ≠ 0 := by linarith
  have h6 : Kt t ≠ 0 := hK.ne'
  have h7 : 1 + r ≠ 0 := by linarith
  have h8 : r / (1 + r) * t + 1 ≠ 0 := by positivity
  have h9 : r / (1 + r) + t ≠ 0 := by positivity
  field_simp
  ring

/-- `Q` of a tree state `(r, dX, dY)` at `t = tau`. -/
noncomputable def Qs (st : ℝ × ℝ × ℝ) : ℝ := Qf tau st.1 (st.2.2 / st.2.1)

/-- **`Q` along the tree**: `Q(node) · tau^(2 #left) = Q(root) · tau^(2 #right)`. -/
theorem Q_node : ∀ (p : List Bool) (r x y : ℝ), 0 < r → 0 < x → 0 < y →
    Qs (sbNode tau p (r, x, y)) * tau ^ (2 * p.count false) = Qs (r, x, y) * tau ^ (2 * p.count true) := by
  intro p
  induction p with
  | nil => intro r x y _ _ _; simp [sbNode]
  | cons b p ih =>
    intro r x y hr hx hy
    have ht := one_lt_tau
    have htp : (0:ℝ) < tau := by linarith
    obtain ⟨⟨a1, _⟩, ⟨a3, _⟩, ⟨b1, _⟩, ⟨b3, _⟩⟩ := seam_bounds hr ht
    have hstep : sbNode tau (b :: p) (r, x, y) = sbNode tau p (sbStep tau (r, x, y) b) := rfl
    rw [hstep]
    cases b with
    | false =>
      simp only [sbStep, Bool.false_eq_true, ite_false]
      have h := ih (1 + r) (sX r tau * x) (sY r tau * y) (by linarith) (mul_pos a1 hx) (mul_pos b1 hy)
      have e : Qs (1 + r, sX r tau * x, sY r tau * y) = Qs (r, x, y) / tau ^ 2 := by
        unfold Qs
        simp only
        have := a1.ne'; have := hx.ne'
        rw [show sY r tau * y / (sX r tau * x) = y / x * (sY r tau / sX r tau) by
          field_simp <;> ring]
        exact Q_left ht hr
      rw [e] at h
      have c1 : (false :: p).count false = p.count false + 1 := by simp
      have c2 : (false :: p).count true = p.count true := by simp
      rw [c1, c2]
      rw [show 2 * (List.count false p + 1) = 2 * List.count false p + 2 by ring, pow_add, ← mul_assoc, h]
      field_simp
    | true =>
      simp only [sbStep, ite_true]
      have h := ih (r / (1 + r)) ((1 - sX r tau) * x) ((1 - sY r tau) * y) (div_pos hr (by linarith))
        (mul_pos a3 hx) (mul_pos b3 hy)
      have e : Qs (r / (1 + r), (1 - sX r tau) * x, (1 - sY r tau) * y) = tau ^ 2 * Qs (r, x, y) := by
        unfold Qs
        simp only
        have := a3.ne'; have := hx.ne'
        rw [show (1 - sY r tau) * y / ((1 - sX r tau) * x) = y / x * ((1 - sY r tau) / (1 - sX r tau)) by
          field_simp <;> ring]
        exact Q_right ht hr
      rw [e] at h
      have c1 : (true :: p).count true = p.count true + 1 := by simp
      have c2 : (true :: p).count false = p.count false := by simp
      rw [c1, c2]
      rw [show 2 * (List.count true p + 1) = 2 * List.count true p + 2 by ring, pow_add, h]
      ring

/-- `Λ_Y = dX (rt+1)(1 - Q)` and `Λ_P = dX (rt+1)(1 + Q)`. -/
theorem lam_ratio {t r dX dY : ℝ} (hx : dX ≠ 0) (h : r * t + 1 ≠ 0) :
    lamY t r dX dY = dX * (r * t + 1) * (1 - Qf t r (dY / dX)) ∧
    lamP t r dX dY = dX * (r * t + 1) * (1 + Qf t r (dY / dX)) := by
  unfold lamY lamP Qf
  constructor <;> (field_simp <;> ring)

noncomputable def X0c : ℝ := (tau + 1) / (tau ^ 2 + 1)
noncomputable def rho0 : ℝ := (1 - X0c) * (1 - mu) / (X0c * (1 - lam))

theorem rho0_eq : rho0 = 2 + tau - tau ^ 2 := by
  have ht := one_lt_tau
  have hl := lam_mem
  have h1 : (1 - lam) ≠ 0 := by linarith
  have h2 : tau ^ 2 + 1 ≠ 0 := by positivity
  have h3 : tau + 1 ≠ 0 := by linarith
  have hX : rho0 = (tau ^ 2 - tau) * (1 - mu) / ((tau + 1) * (1 - lam)) := by
    unfold rho0 X0c; field_simp <;> ring
  rw [hX, div_eq_iff (mul_ne_zero h3 h1)]
  unfold mu lam
  linear_combination (-3 / 7 * tau ^ 2 + 4 / 7 * tau + 9 / 7) * tau_root'

/-- `tau^{-2} < ρ0 < 1`, in the form `1 < ρ0 tau^2` and `ρ0 < 1`. -/
theorem rho0_mem : 1 < rho0 * tau ^ 2 ∧ rho0 < 1 ∧ 0 < rho0 := by
  have ht := one_lt_tau
  have hm := tau_mem
  rw [rho0_eq]
  refine ⟨?_, ?_, ?_⟩
  · have e : (2 + tau - tau ^ 2) * tau ^ 2 = (3 * tau ^ 2 - tau + 2) / 4 := by
      linear_combination (1 / 4 - tau / 2) * tau_root'
    rw [e]; nlinarith
  · nlinarith
  · nlinarith

/-- On the unit interval `[-n-1, -n]`: `dX = X0 λ^n (1-λ)`, `dY = Y0 μ^n (1-μ)`, so `Q = ρ = ρ0 tau^{-2n}`,
i.e. `Q · tau^(2n) = ρ0` (with `r = 1`). -/
theorem unit_rho (n : ℕ) :
    Qs (1, X0c * lam ^ n * (1 - lam), (1 - X0c) * mu ^ n * (1 - mu)) * tau ^ (2 * n) = rho0 := by
  have ht := one_lt_tau
  have hl := lam_mem
  have hX : 0 < X0c := by unfold X0c; positivity
  have hlam : lam = tau ^ 2 * mu := by rw [lam_eq, mu_eq_inv]; ring
  have hmu : 0 < mu := by rw [mu_eq_inv]; positivity
  unfold Qs Qf rho0
  simp only
  rw [hlam, mul_pow, pow_mul]
  have h1 : (1 - tau ^ 2 * mu) ≠ 0 := by rw [← hlam]; linarith
  have h2 : tau ^ 2 ≠ 0 := by positivity
  have h3 : mu ≠ 0 := hmu.ne'
  have h4 : 1 * tau + 1 ≠ 0 := by linarith
  field_simp
  ring

lemma pow_two_mul_ge {a : ℝ} (ha : 1 ≤ a) : ∀ k : ℕ, 1 ≤ a ^ k := by
  intro k
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ]; nlinarith

/-- **L10 Theorem 4: `Λ_Y ≠ 0` at every node.** Start the Stern-Brocot recursion at a unit interval
(`r = 1`, increments `dX0, dY0 > 0`) whose `Q` satisfies `Q · tau^(2n) = ρ0` (as on `[-n-1, -n]`, `unit_rho`).
Then every node has `Q ≠ 1`, so `Λ_Y ≠ 0`. -/
theorem lamY_ne_zero {dX0 dY0 : ℝ} (hx : 0 < dX0) (hy : 0 < dY0) (n : ℕ)
    (hroot : Qs (1, dX0, dY0) * tau ^ (2 * n) = rho0) (p : List Bool) :
    Qs (sbNode tau p (1, dX0, dY0)) ≠ 1 ∧
      lamY tau (sbNode tau p (1, dX0, dY0)).1 (sbNode tau p (1, dX0, dY0)).2.1
        (sbNode tau p (1, dX0, dY0)).2.2 ≠ 0 := by
  have ht := one_lt_tau
  have hr := rho0_mem
  have hq := Q_node p 1 dX0 dY0 one_pos hx hy
  have hb := node_bounds ht p 1 dX0 dY0 one_pos hx hy
  have hQ1 : Qs (sbNode tau p (1, dX0, dY0)) ≠ 1 := by
    intro h1
    rw [h1, one_mul] at hq
    -- tau^(2(F+n)) = rho0 tau^(2T)
    have key : tau ^ (2 * (p.count false + n)) = rho0 * tau ^ (2 * p.count true) := by
      rw [← hroot, mul_add, pow_add, hq]; ring
    set A := p.count false + n
    set B := p.count true
    have hT : (1:ℝ) ≤ tau ^ 2 := by nlinarith
    rcases lt_trichotomy A B with h | h | h
    · obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_lt h
      rw [hk, show 2 * (A + k + 1) = 2 * A + 2 * k + 2 by ring, pow_add, pow_add] at key
      have hA : 0 < tau ^ (2 * A) := by positivity
      have hk' := pow_two_mul_ge (le_of_lt ht) (2 * k)
      have : rho0 * tau ^ 2 * tau ^ (2 * k) = 1 := by
        have := mul_left_cancel₀ hA.ne' (show tau ^ (2 * A) * 1 = tau ^ (2 * A) * (tau ^ (2 * k) * tau ^ 2 * rho0) by
          rw [mul_one]; linarith)
        linarith
      nlinarith
    · rw [h] at key
      have hB : 0 < tau ^ (2 * B) := by positivity
      have : rho0 = 1 := by nlinarith
      linarith
    · obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_lt h
      rw [hk, show 2 * (B + k + 1) = 2 * B + 2 * k + 2 by ring, pow_add, pow_add] at key
      have hB : 0 < tau ^ (2 * B) := by positivity
      have hk' := pow_two_mul_ge (le_of_lt ht) (2 * k)
      have : tau ^ (2 * k) * tau ^ 2 = rho0 := by
        exact mul_left_cancel₀ hB.ne' (show tau ^ (2 * B) * (tau ^ (2 * k) * tau ^ 2) = tau ^ (2 * B) * rho0 by
          linarith)
      nlinarith
  refine ⟨hQ1, ?_⟩
  have hr0 := hb.1
  have hx0 := hb.2.1
  have hlr := (lam_ratio (t := tau) (r := (sbNode tau p (1, dX0, dY0)).1)
    (dY := (sbNode tau p (1, dX0, dY0)).2.2) hx0.ne' (by nlinarith)).1
  rw [hlr]
  have : 0 < (sbNode tau p (1, dX0, dY0)).1 * tau + 1 := by nlinarith
  have h1 : 1 - Qf tau (sbNode tau p (1, dX0, dY0)).1
      ((sbNode tau p (1, dX0, dY0)).2.2 / (sbNode tau p (1, dX0, dY0)).2.1) ≠ 0 := by
    intro h; apply hQ1; unfold Qs; linarith
  exact mul_ne_zero (mul_ne_zero hx0.ne' this.ne') h1

end L33.Contact
