import SandpileL8.YCrossTree

/-!
# L8: faithfulness of the Y-side tree objects to L10's construction

L10's construction (NOTES 1.1, 2.0, 2.1; `lines/L10/l10core.py`): on the unit interval `I_n = [-n-1, -n]` the Farey
intervals `[a, b]` (`a = p_a/k_a`, `b = p_b/k_b`, `p_b k_a - p_a k_b = 1`) are reached by Stern-Brocot steps; the seam
values `X, Y` at the mediant `m` are `X(a) + sX(r) dX`, `Y(a) + sY(r) dY` (`r = k_b/k_a`); the cumulative integrals
`I_X, I_Y` grow by `(b - a)` times the closed-form interval mean (`X(a) + thX(r) dX`, `Y(a) + thY(r) dY`); the Y piece
at `c` is the quadratic `Y_c = (1, 1 + 1/k_c^2, c, -I_η(c), -I_ξ(c) - S_η(c)/k_c^2, ·)` (`(a, b, cc, g_ξ, g_η, r0)`:
`u = a ξ²/2 + b η²/2 + cc ξη + g_ξ ξ + g_η η + r0`), `S = ((X+Y)/2, (X-Y)/2)`, `I = ((I_X+I_Y)/2, (I_X-I_Y)/2)`; the
contact `z_ab` is the critical point of `Y_a - Y_b`.

* **F1** `node_faithful`: the tree node `nodeY (rootN S(-1)) p` is `(k_b/k_a, X(b) - X(a), Y(b) - Y(a), S(a))` of L10's
  Farey interval at address `p` in `I_n` (`fdNode`), and the Farey invariant holds (`fd_inv`).
* **F2** `integral_consistent`: the cumulative integral is well defined on Farey points: going through the mediant gives
  the same `I(b)` as the closed-form mean over `[a, b]` (mean additivity of the closed-form moments).
* **F3** `contact_faithful`: `zcY (rootN S(-1) n) p` is the unique critical point of `Y_a - Y_b` for L10's pieces at
  the endpoints of the Farey interval at address `p`.
-/

namespace SandpileL8.YT

open SandpileL8.Checker SandpileL8.YTest SandpileL8.YPoints SandpileL8.YSide SandpileL8.YCross

/-! ## L10's Farey data by address -/

/-- `(p_a, k_a, p_b, k_b, X(a), X(b), Y(a), Y(b), I_X(a), I_Y(a))`. -/
structure FD where
  pa : ℤ
  ka : ℕ
  pb : ℤ
  kb : ℕ
  Xa : ℝ
  Xb : ℝ
  Ya : ℝ
  Yb : ℝ
  IXa : ℝ
  IYa : ℝ

namespace FD

noncomputable def r (d : FD) : ℝ := (d.kb : ℝ) / d.ka
noncomputable def ca (d : FD) : ℝ := (d.pa : ℝ) / d.ka
noncomputable def cb (d : FD) : ℝ := (d.pb : ℝ) / d.kb
noncomputable def dX (d : FD) : ℝ := d.Xb - d.Xa
noncomputable def dY (d : FD) : ℝ := d.Yb - d.Ya
/-- Closed-form interval means (L10 2.0). -/
noncomputable def mX (d : FD) : ℝ := d.Xa + thX d.r tau * d.dX
noncomputable def mY (d : FD) : ℝ := d.Ya + thY d.r tau * d.dY
/-- `I(b) = I(a) + (b - a) · mean`. -/
noncomputable def IXb (d : FD) : ℝ := d.IXa + (d.cb - d.ca) * d.mX
noncomputable def IYb (d : FD) : ℝ := d.IYa + (d.cb - d.ca) * d.mY
noncomputable def Xm (d : FD) : ℝ := d.Xa + sX d.r tau * d.dX
noncomputable def Ym (d : FD) : ℝ := d.Ya + sY d.r tau * d.dY

/-- L10's Stern-Brocot step (mediant `(p_a + p_b)/(k_a + k_b)`). -/
noncomputable def step (d : FD) (b : Bool) : FD :=
  if b then ⟨d.pa + d.pb, d.ka + d.kb, d.pb, d.kb, d.Xm, d.Xb, d.Ym, d.Yb,
      d.IXa + ((d.pa + d.pb : ℤ) / ((d.ka + d.kb : ℕ) : ℝ) - d.ca) * (d.Xa + thX (((d.ka + d.kb : ℕ) : ℝ) / d.ka) tau * (d.Xm - d.Xa)),
      d.IYa + ((d.pa + d.pb : ℤ) / ((d.ka + d.kb : ℕ) : ℝ) - d.ca) * (d.Ya + thY (((d.ka + d.kb : ℕ) : ℝ) / d.ka) tau * (d.Ym - d.Ya))⟩
  else ⟨d.pa, d.ka, d.pa + d.pb, d.ka + d.kb, d.Xa, d.Xm, d.Ya, d.Ym, d.IXa, d.IYa⟩

def Inv (d : FD) : Prop := 0 < d.ka ∧ 0 < d.kb ∧ d.pb * d.ka - d.pa * d.kb = 1

end FD

/-- The root of `I_n`: `[-n-1, -n]`, `X(-c) = X0 λ^c`, `Y(-c) = Y0 μ^c`; base integrals `IX0, IY0` at `-n-1` free. -/
noncomputable def fdRoot (n : ℕ) (IX0 IY0 : ℝ) : FD :=
  ⟨-((n : ℤ) + 1), 1, -(n : ℤ), 1, X0c * lam ^ (n + 1), X0c * lam ^ n, (1 - X0c) * mu ^ (n + 1), (1 - X0c) * mu ^ n,
    IX0, IY0⟩

noncomputable def fdNode (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) : FD := p.foldl FD.step (fdRoot n IX0 IY0)

theorem fdNode_snoc (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) (b : Bool) :
    fdNode n IX0 IY0 (p ++ [b]) = (fdNode n IX0 IY0 p).step b := by
  simp [fdNode, List.foldl_append]

theorem step_inv {d : FD} (h : d.Inv) (b : Bool) : (d.step b).Inv := by
  obtain ⟨h1, h2, h3⟩ := h
  cases b <;> simp only [FD.step, FD.Inv, Bool.false_eq_true, if_false, if_true] <;> push_cast <;>
    refine ⟨by omega, by omega, by linear_combination h3⟩

/-- The Farey invariant `p_b k_a - p_a k_b = 1` at every node. -/
theorem fd_inv (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) : (fdNode n IX0 IY0 p).Inv := by
  induction p using List.reverseRecOn with
  | nil => simp [fdNode, fdRoot, FD.Inv]
  | append_singleton p b ih => rw [fdNode_snoc]; exact step_inv ih b

theorem cb_sub_ca {d : FD} (h : d.Inv) : d.cb - d.ca = 1 / ((d.ka : ℝ) * d.kb) := by
  obtain ⟨h1, h2, h3⟩ := h
  have a : (0:ℝ) < d.ka := by exact_mod_cast h1
  have b : (0:ℝ) < d.kb := by exact_mod_cast h2
  have e : (d.pb : ℝ) * d.ka - d.pa * d.kb = 1 := by exact_mod_cast h3
  simp only [FD.cb, FD.ca]
  rw [div_sub_div _ _ b.ne' a.ne', div_eq_div_iff (by positivity) (by positivity)]
  linear_combination ((d.ka : ℝ) * d.kb) * e

/-! ## F1: the tree node is L10's Farey data -/

/-- `S(-n-1)` for the base point `S(-1)`. -/
theorem oN_seam (n : ℕ) :
    oN (Spt (X0c * lam) ((1 - X0c) * mu)) n = Spt (X0c * lam ^ (n + 1)) ((1 - X0c) * mu ^ (n + 1)) := by
  induction n with
  | zero => simp only [zero_add, pow_one]; rfl
  | succ n ih =>
    simp only [oN]; rw [ih]; simp only [Spt, dXn, dYn]
    ext <;> simp only <;> ring

/-- The node as L10 data: `(r, dX, dY, S(a))`. -/
noncomputable def FD.toNode (d : FD) : ℝ × ℝ × ℝ × Pt := (d.r, d.dX, d.dY, Spt d.Xa d.Ya)

theorem step_toNode {d : FD} (h : d.Inv) (b : Bool) : (d.step b).toNode = stepY d.toNode b := by
  obtain ⟨h1, h2, -⟩ := h
  have a : (0:ℝ) < d.ka := by exact_mod_cast h1
  have c : (0:ℝ) < d.kb := by exact_mod_cast h2
  cases b
  · simp only [FD.step, FD.toNode, stepY, Bool.false_eq_true, if_false, FD.r, FD.dX, FD.dY, FD.Xm, FD.Ym]
    push_cast
    refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext ?_ rfl)) <;> simp only
    · field_simp
    · ring
    · ring
  · simp only [FD.step, FD.toNode, stepY, if_true, FD.r, FD.dX, FD.dY, FD.Xm, FD.Ym]
    push_cast
    refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext ?_ ?_)) <;> simp only
    · field_simp
    · ring
    · ring
    · simp only [Sm, Spt]; ext <;> simp only <;> ring

/-- **F1.** With `S(-1)` as base point, node `p` of the tree of `I_n` is `(k_b/k_a, X(b) - X(a), Y(b) - Y(a), S(a))`
of L10's Farey interval at address `p`. -/
theorem node_faithful (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) :
    nodeY (rootN (Spt (X0c * lam) ((1 - X0c) * mu)) n) p = (fdNode n IX0 IY0 p).toNode := by
  induction p using List.reverseRecOn with
  | nil =>
    simp only [nodeY, List.foldl_nil, rootN, unitRoot, oN_seam, fdNode, fdRoot, FD.toNode, FD.r, FD.dX, FD.dY]
    push_cast
    refine Prod.ext (by norm_num) (Prod.ext ?_ (Prod.ext ?_ rfl)) <;> simp only <;> ring
  | append_singleton p b ih =>
    rw [nodeY_snoc, ih, fdNode_snoc, step_toNode (fd_inv n IX0 IY0 p)]

/-! ## F2: the cumulative integral is consistent on Farey points -/

theorem mean_add (t ka kb Xa dX : ℝ) (ht : 0 < t) (ha : 0 < ka) (hb : 0 < kb) :
    1 / (ka * (ka + kb)) * (Xa + thX ((ka + kb) / ka) t * (sX (kb / ka) t * dX))
      + 1 / ((ka + kb) * kb) * (Xa + sX (kb / ka) t * dX + thX (kb / (ka + kb)) t * ((1 - sX (kb / ka) t) * dX))
      = 1 / (ka * kb) * (Xa + thX (kb / ka) t * dX) := by
  unfold thX sX Kt
  have : t + kb / ka ≠ 0 := by positivity
  have : t + (ka + kb) / ka ≠ 0 := by positivity
  have : t + kb / (ka + kb) ≠ 0 := by positivity
  have : t ^ 2 + t + 1 ≠ 0 := by positivity
  field_simp
  ring

theorem mean_addY (t ka kb Ya dY : ℝ) (ht : 0 < t) (ha : 0 < ka) (hb : 0 < kb) :
    1 / (ka * (ka + kb)) * (Ya + thY ((ka + kb) / ka) t * (sY (kb / ka) t * dY))
      + 1 / ((ka + kb) * kb) * (Ya + sY (kb / ka) t * dY + thY (kb / (ka + kb)) t * ((1 - sY (kb / ka) t) * dY))
      = 1 / (ka * kb) * (Ya + thY (kb / ka) t * dY) := by
  unfold thY sY Kt
  have : 1 + kb / ka * t ≠ 0 := by positivity
  have : 1 + (ka + kb) / ka * t ≠ 0 := by positivity
  have : 1 + kb / (ka + kb) * t ≠ 0 := by positivity
  have : kb / ka * t + 1 ≠ 0 := by positivity
  have : t ^ 2 + t + 1 ≠ 0 := by positivity
  field_simp
  ring

/-- **F2.** At every node: the left child starts with `I(a)`, the right child starts with the left child's `I(m)`,
and the right child's `I(b)` equals the node's `I(b)`. So `I` is a well-defined function on the Farey points. -/
theorem integral_consistent {d : FD} (h : d.Inv) :
    (d.step false).IXa = d.IXa ∧ (d.step false).IYa = d.IYa ∧
    (d.step true).IXa = (d.step false).IXb ∧ (d.step true).IYa = (d.step false).IYb ∧
    (d.step true).IXb = d.IXb ∧ (d.step true).IYb = d.IYb := by
  have hL := cb_sub_ca (step_inv h false)
  have hR := cb_sub_ca (step_inv h true)
  have hD := cb_sub_ca h
  obtain ⟨h1, h2, -⟩ := h
  have a : (0:ℝ) < d.ka := by exact_mod_cast h1
  have b : (0:ℝ) < d.kb := by exact_mod_cast h2
  have ht : (0:ℝ) < tau := by have := one_lt_tau; linarith
  refine ⟨rfl, rfl, ?_, ?_, ?_, ?_⟩ <;>
    simp only [FD.step, Bool.false_eq_true, if_false, if_true] at hL hR ⊢ <;> push_cast at hL hR ⊢
  · simp only [FD.IXb, FD.mX, FD.ca, FD.cb, FD.r, FD.dX]; push_cast; ring
  · simp only [FD.IYb, FD.mY, FD.ca, FD.cb, FD.r, FD.dY]; push_cast; ring
  · simp only [FD.IXb, FD.mX, FD.r, FD.dX, FD.Xm] at hL hR hD ⊢
    simp only [FD.ca, FD.cb] at hL hR hD ⊢
    push_cast at hL hR hD ⊢
    have e := mean_add tau d.ka d.kb d.Xa (d.Xb - d.Xa) ht a b
    rw [hR]
    rw [show ((d.pa : ℝ) + d.pb) / (d.ka + d.kb) - d.pa / d.ka = 1 / (d.ka * (d.ka + d.kb)) by
      rw [← hL]] at *
    rw [hD]
    rw [show ((d.ka : ℝ) + d.kb) / d.ka = (d.ka + d.kb) / d.ka from rfl] at e
    have e2 : (d.kb : ℝ) / (d.ka + d.kb) = d.kb / (d.ka + d.kb) := rfl
    linear_combination e
  · simp only [FD.IYb, FD.mY, FD.r, FD.dY, FD.Ym] at hL hR hD ⊢
    simp only [FD.ca, FD.cb] at hL hR hD ⊢
    push_cast at hL hR hD ⊢
    have e := mean_addY tau d.ka d.kb d.Ya (d.Yb - d.Ya) ht a b
    rw [hR]
    rw [show ((d.pa : ℝ) + d.pb) / (d.ka + d.kb) - d.pa / d.ka = 1 / (d.ka * (d.ka + d.kb)) by
      rw [← hL]] at *
    rw [hD]
    linear_combination e

/-! ## F3: the contact is the critical point of `Y_a - Y_b` -/

/-- A quadratic `u = a ξ²/2 + b η²/2 + cc ξη + g_ξ ξ + g_η η + r0` (l10core's piece tuple). -/
structure Quad where
  a : ℝ
  b : ℝ
  cc : ℝ
  gx : ℝ
  ge : ℝ
  r0 : ℝ

def Quad.sub (p q : Quad) : Quad := ⟨p.a - q.a, p.b - q.b, p.cc - q.cc, p.gx - q.gx, p.ge - q.ge, p.r0 - q.r0⟩
def Quad.grad (p : Quad) (z : Pt) : Pt := (p.a * z.1 + p.cc * z.2 + p.gx, p.b * z.2 + p.cc * z.1 + p.ge)
noncomputable def Quad.ev (p : Quad) (z : Pt) : ℝ :=
  p.a * z.1 ^ 2 / 2 + p.b * z.2 ^ 2 / 2 + p.cc * z.1 * z.2 + p.gx * z.1 + p.ge * z.2 + p.r0

/-- `grad` is the gradient of `ev`. -/
theorem Quad.hasDeriv (p : Quad) (z v : Pt) (ε : ℝ) :
    p.ev (z.1 + ε * v.1, z.2 + ε * v.2) = p.ev z + ε * ((p.grad z).1 * v.1 + (p.grad z).2 * v.2)
      + ε ^ 2 * (p.a * v.1 ^ 2 / 2 + p.b * v.2 ^ 2 / 2 + p.cc * v.1 * v.2) := by
  simp only [Quad.ev, Quad.grad]; ring

/-- L10's Y piece at a Farey point `c = p/k` with seam point `S` and cumulative integral `I = (I_ξ, I_η)`. -/
noncomputable def yPiece (k c : ℝ) (S I : Pt) (R : ℝ) : Quad :=
  ⟨1, 1 + 1 / k ^ 2, c, -I.2, -I.1 - S.2 / k ^ 2, R + S.2 ^ 2 / (2 * k ^ 2)⟩

noncomputable def FD.pieceA (d : FD) (R : ℝ) : Quad := yPiece d.ka d.ca (Spt d.Xa d.Ya) (Spt d.IXa d.IYa) R
noncomputable def FD.pieceB (d : FD) (R : ℝ) : Quad := yPiece d.kb d.cb (Spt d.Xb d.Yb) (Spt d.IXb d.IYb) R

theorem crit_iff {d : FD} (h : d.Inv) (Ra Rb : ℝ) (z : Pt) :
    ((d.pieceA Ra).sub (d.pieceB Rb)).grad z = (0, 0) ↔ z = zY tau d.r d.dX d.dY (Spt d.Xa d.Ya) := by
  have hD := cb_sub_ca h
  obtain ⟨h1, h2, -⟩ := h
  have a : (0:ℝ) < d.ka := by exact_mod_cast h1
  have b : (0:ℝ) < d.kb := by exact_mod_cast h2
  set W := zY tau d.r d.dX d.dY (Spt d.Xa d.Ya) with hW
  have hpos : 0 < 1 / ((d.ka : ℝ) * d.kb) := by positivity
  have hne : d.ca - d.cb ≠ 0 := by intro h0; linarith
  -- the gradient, factored through the candidate `W`
  have g1 : (((d.pieceA Ra).sub (d.pieceB Rb)).grad z).1 = (d.ca - d.cb) * (z.2 - W.2) := by
    simp only [Quad.grad, Quad.sub, FD.pieceA, FD.pieceB, yPiece, Spt, hW, zY, FD.IXb, FD.IYb, FD.mX, FD.mY, FD.dX,
      FD.dY, thX, thY]
    ring
  have g2 : (((d.pieceA Ra).sub (d.pieceB Rb)).grad z).2 =
      (d.ca - d.cb) * (z.1 - W.1) + (1 / (d.ka : ℝ) ^ 2 - 1 / (d.kb : ℝ) ^ 2) * (z.2 - W.2) := by
    simp only [Quad.grad, Quad.sub, FD.pieceA, FD.pieceB, yPiece, Spt, hW, zY, FD.IXb, FD.IYb, FD.mX, FD.mY, FD.dX,
      FD.dY, FD.r, thX, thY]
    have hcb : d.cb = d.ca + 1 / ((d.ka : ℝ) * d.kb) := by linarith
    have ht : (0:ℝ) < tau := by have := one_lt_tau; linarith
    have : tau + (d.kb : ℝ) / d.ka ≠ 0 := by positivity
    have : 1 + (d.kb : ℝ) / d.ka * tau ≠ 0 := by positivity
    rw [hcb]
    field_simp
    ring
  constructor
  · intro hg
    have e1 := congrArg Prod.fst hg; have e2 := congrArg Prod.snd hg
    rw [g1] at e1; rw [g2] at e2
    simp only at e1 e2
    have y : z.2 = W.2 := by
      rcases mul_eq_zero.1 e1 with h | h
      · exact absurd h hne
      · linarith
    rw [y, sub_self, mul_zero, add_zero] at e2
    have x : z.1 = W.1 := by
      rcases mul_eq_zero.1 e2 with h | h
      · exact absurd h hne
      · linarith
    exact Prod.ext x y
  · rintro rfl
    refine Prod.ext ?_ ?_
    · rw [g1]; simp
    · rw [g2]; simp

/-- **F3.** The contact `zcY` of node `p` of the tree of `I_n` (base point `S(-1)`) is the unique critical point of
`Y_a - Y_b` for L10's pieces at the endpoints `a, b` of the Farey interval at address `p`, for every choice of the
base integrals and of the constants `R`. -/
theorem contact_faithful (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) (Ra Rb : ℝ) (z : Pt) :
    (((fdNode n IX0 IY0 p).pieceA Ra).sub ((fdNode n IX0 IY0 p).pieceB Rb)).grad z = (0, 0) ↔
      z = zcY (rootN (Spt (X0c * lam) ((1 - X0c) * mu)) n) p := by
  rw [crit_iff (fd_inv n IX0 IY0 p)]
  simp only [zcY, node_faithful n IX0 IY0 p, FD.toNode, hexY]
  constructor <;> intro h <;> rw [h] <;> ext <;> simp

/-! ## F4: the hexagon's apexes are given by LPS's tangent rule -/

theorem onLine_shift {x z d : ℝ × ℝ} (Z : ℝ × ℝ) (h : OnLine x z d) : OnLine (Z + x) (Z + z) d := by
  obtain ⟨l, rfl⟩ := h; exact ⟨l, by abel⟩

/-- Mediant `c_m`. -/
noncomputable def FD.cm (d : FD) : ℝ := ((d.pa + d.pb : ℤ) : ℝ) / ((d.ka + d.kb : ℕ) : ℝ)

theorem farey_m {d : FD} (h : d.Inv) :
    d.cm - d.ca = 1 / ((d.ka : ℝ) * ((d.ka + d.kb : ℕ) : ℝ)) ∧
    d.cb - d.cm = 1 / (((d.ka + d.kb : ℕ) : ℝ) * d.kb) := by
  have hL := cb_sub_ca (step_inv h false)
  have hR := cb_sub_ca (step_inv h true)
  simp only [FD.step, Bool.false_eq_true, if_false, if_true, FD.ca, FD.cb] at hL hR
  exact ⟨hL, hR⟩

/-- **F4.** For the node's hexagon `H = hexY` (vertices `[z_ab, c_a, z_am, c_m, z_mb, c_b]`), each apex lies on the
two LPS tangent lines (`tangentDirY`, LPS Thm 5.5 as in `Hexagon2.lean`) of its piece at its two contacts. -/
theorem hexagon_faithful {d : FD} (h : d.Inv) :
    let H := hexY tau d.r d.dX d.dY (Spt d.Xa d.Ya)
    let km : ℝ := ((d.ka + d.kb : ℕ) : ℝ)
    OnLine (H 1) (H 0) (tangentDirY d.ka d.ca d.kb d.cb) ∧ OnLine (H 1) (H 2) (tangentDirY d.ka d.ca km d.cm) ∧
    OnLine (H 3) (H 2) (tangentDirY km d.cm d.ka d.ca) ∧ OnLine (H 3) (H 4) (tangentDirY km d.cm d.kb d.cb) ∧
    OnLine (H 5) (H 4) (tangentDirY d.kb d.cb km d.cm) ∧ OnLine (H 5) (H 0) (tangentDirY d.kb d.cb d.ka d.ca) := by
  intro H km
  have hD := cb_sub_ca h
  obtain ⟨hm1, hm2⟩ := farey_m h
  obtain ⟨h1, h2, -⟩ := h
  have a : (0:ℝ) < d.ka := by exact_mod_cast h1
  have b : (0:ℝ) < d.kb := by exact_mod_cast h2
  have hkm : km = d.ka + d.kb := by simp [km]
  have m : (0:ℝ) < km := by rw [hkm]; positivity
  have one : (1:ℝ) ^ 2 = 1 := by norm_num
  have mone : (-1:ℝ) ^ 2 = 1 := by norm_num
  -- tangent directions
  have tab := halfDir_fordY a b one (by rw [hD])
  have tam := halfDir_fordY a m one (by rw [hm1])
  have tma := halfDir_fordY m a mone (by rw [show d.ca - d.cm = -(d.cm - d.ca) by ring, hm1]; ring)
  have tmb := halfDir_fordY m b one (by rw [hm2])
  have tbm := halfDir_fordY b m mone (by rw [show d.cm - d.cb = -(d.cb - d.cm) by ring, hm2]; ring)
  have tba := halfDir_fordY b a mone (by rw [show d.ca - d.cb = -(d.cb - d.ca) by ring, hD]; ring)
  rw [tab, tam, tma, tmb, tbm, tba]
  -- frame: `H i = Z + c (H_i swapped)`
  set Z := zY tau d.r d.dX d.dY (Spt d.Xa d.Ya)
  set c := scY tau d.r d.dX d.dY
  have hH : ∀ i, H i = Z + (c * (![(0, 0), (-1, -d.r), (-2, -(2 * d.r + 1)), (d.r - 1, -2 * (d.r + 1)),
      (2 * d.r, -(d.r + 2)), (d.r, -1)] i : ℝ × ℝ).2,
      c * (![(0, 0), (-1, -d.r), (-2, -(2 * d.r + 1)), (d.r - 1, -2 * (d.r + 1)), (2 * d.r, -(d.r + 2)),
        (d.r, -1)] i : ℝ × ℝ).1) := fun i => rfl
  have hr : d.r = (d.kb : ℝ) / d.ka := rfl
  have A := @apexY_a d.ka d.kb c a b
  have M := @apexY_m d.ka d.kb c a b
  have B := @apexY_b d.ka d.kb c a b
  simp only at A M B
  rw [← hr] at A M B
  rw [hkm]
  have z0 : H 0 = Z + (0, 0) := by rw [hH]; simp
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [z0, hH]; simpa using onLine_shift Z A.1
  · rw [hH, hH]; simpa using onLine_shift Z A.2
  · rw [hH, hH]
    have := onLine_shift Z M.1; simp only at this ⊢
    convert this using 2
  · rw [hH, hH]
    have := onLine_shift Z M.2; simp only at this ⊢
    convert this using 2
  · rw [hH, hH]
    have := onLine_shift Z B.1; simp only at this ⊢
    convert this using 2
  · rw [z0, hH]
    have := onLine_shift Z B.2; simp only at this ⊢
    convert this using 2

/-- F4 for the tree node: the node's own hexagon (`ZY`'s vertices) satisfies the LPS tangent rule for L10's Farey
data at address `p`. -/
theorem hexagon_faithful_node (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) :
    let rt := rootN (Spt (X0c * lam) ((1 - X0c) * mu)) n
    let d := fdNode n IX0 IY0 p
    let H := hexY tau (nodeY rt p).1 (nodeY rt p).2.1 (nodeY rt p).2.2.1 (nodeY rt p).2.2.2
    let km : ℝ := ((d.ka + d.kb : ℕ) : ℝ)
    OnLine (H 1) (H 0) (tangentDirY d.ka d.ca d.kb d.cb) ∧ OnLine (H 1) (H 2) (tangentDirY d.ka d.ca km d.cm) ∧
    OnLine (H 3) (H 2) (tangentDirY km d.cm d.ka d.ca) ∧ OnLine (H 3) (H 4) (tangentDirY km d.cm d.kb d.cb) ∧
    OnLine (H 5) (H 4) (tangentDirY d.kb d.cb km d.cm) ∧ OnLine (H 5) (H 0) (tangentDirY d.kb d.cb d.ka d.ca) := by
  intro rt d H km
  simp only [H, rt, node_faithful n IX0 IY0 p]
  exact hexagon_faithful (fd_inv n IX0 IY0 p)

/-! ## The chain: L10's contacts and hexagons satisfy (II) and interior-disjointness -/

/-- L10's hexagon of the Farey interval at address `p` in `I_n` (vertices on LPS's tangent lines by F4). -/
noncomputable def ZL (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) : Set Pt :=
  let d := fdNode n IX0 IY0 p
  convexHull ℝ (Set.range (hexY tau d.r d.dX d.dY (Spt d.Xa d.Ya)))

theorem ZL_eq (n : ℕ) (IX0 IY0 : ℝ) (p : List Bool) :
    ZL n IX0 IY0 p = ZY (rootN (Spt (X0c * lam) ((1 - X0c) * mu)) n) p := by
  simp only [ZL, ZY, node_faithful n IX0 IY0 p, FD.toNode]

/-- **(II) for L10's construction**: for distinct Farey intervals `(n, p) ≠ (m, p')` of the unit intervals `n, m ≥ 0`,
the critical points of `Y_a - Y_b` (L10's contacts) are distinct. -/
theorem l10_II (IX0 IY0 IX0' IY0' : ℝ) (n m : ℕ) (p p' : List Bool) (h : (n, p) ≠ (m, p')) (Ra Rb Ra' Rb' : ℝ)
    (z z' : Pt)
    (hz : (((fdNode n IX0 IY0 p).pieceA Ra).sub ((fdNode n IX0 IY0 p).pieceB Rb)).grad z = (0, 0))
    (hz' : (((fdNode m IX0' IY0' p').pieceA Ra').sub ((fdNode m IX0' IY0' p').pieceB Rb')).grad z' = (0, 0)) :
    z ≠ z' := by
  rw [contact_faithful] at hz hz'
  rw [hz, hz']
  exact yAll_II _ n m p p' h

/-- **Interior-disjointness for L10's hexagons**, all Farey intervals of all unit intervals `n ≥ 0`. -/
theorem l10_fills (IX0 IY0 IX0' IY0' : ℝ) (n m : ℕ) (p p' : List Bool) (h : (n, p) ≠ (m, p')) :
    interior (ZL n IX0 IY0 p) ∩ interior (ZL m IX0' IY0' p') = ∅ := by
  rw [ZL_eq, ZL_eq]
  exact yAll_fills _ n m p p' h

end SandpileL8.YT
