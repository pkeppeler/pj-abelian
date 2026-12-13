import pickle
CV = pickle.load(open("m4_cover.pkl", "rb"))
parts = open("m4_cover_parts.lean").read()
ks = sorted(CV)
imports = "".join(f"import SandpileL8.YT.Piece{k}\n" for k in ks)
fl = lambda k: ("true", "true") if k == 0 else (("false", "true") if k == 21 else ("false", "false"))
per = []
for k in ks:
    c = CV[k]; j = c["j"]
    if c["kind"] == "band0": rel = "w * gk s"; Xe = f"w * G{k} s"
    elif c["kind"] == "last": rel = "(1 - w) * gk s + w"; Xe = f"(1 - w) * G{k} s + w"
    else: rel = "gk s"; Xe = f"G{k} s"
    zrw = (f"show (2 * ({j} : ℤ)) = (({2*j} : ℕ) : ℤ) by norm_num, zpow_natCast" if j >= 0 else
           f"show (2 * ({j} : ℤ)) = -(({-2*j} : ℕ) : ℤ) by norm_num, zpow_neg, zpow_natCast")
    o0, o1 = fl(k)
    per.append(f'''
/-- The boundary curve of piece {k}. -/
noncomputable def G{k} (s : ℝ) : ℝ := ev gN{k} s (1 / 2) / ev gD{k} s (1 / 2)

/-- Piece {k}: the curve `g{k}(s) = gN{k}/gD{k}` has `Q = rho0 tau^({2*j})`, lies in `(0,1)`, and the piece's `q = Qn{k}/Qd{k}` is
`{rel.replace("gk s", f"g{k}(s)")}`. -/
theorem piece{k}_curve {{s : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) :
    0 < G{k} s ∧ G{k} s < 1 ∧ Qf tau (s / (1 - s)) (G{k} s / (1 - G{k} s)) = rho0 * tau ^ (2 * ({j} : ℤ)) := by
  have h := cover{k}_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨h1, h2⟩, _⟩ := h
  obtain ⟨g0, g1, _⟩ := gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)
  refine ⟨g0, g1, ?_⟩
  have e := (stepOK_sound h1 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2) (by norm_num : (1:ℝ) / 2 < 1)).1
  simp only [eQ{k}, rR, RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_add', RE.eval_pow', RE.eval_one',
    RE.eval_ofNat', RE.eval_s, RE.eval_tau, ev, ev_const, QS.val_one, div_one] at e
  simp only [RE.eval] at e
  rw [rho0_eq]
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  rw [{zrw}]
  unfold Qf G{k}
  linear_combination e

theorem piece{k}_param {{s w : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : {o0} = true → w ≠ 0) (f1 : {o1} = true → w ≠ 1) :
    ev Qn{k} s w / ev Qd{k} s w = {Xe} := by
  have h := cover{k}_ok
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨_, h2⟩, h3⟩ := h
  obtain ⟨_, _, hQd, _⟩ := piece_facts piece{k}_ok hs0 hs1 hw0 hw1 f0 f1
  have hN := gOK_indep h2 s w (1 / 2)
  have hgD : ev gD{k} s (1 / 2) ≠ 0 := (gOK_sound h2 hs0 hs1 (by norm_num : (0:ℝ) < 1 / 2)
    (by norm_num : (1:ℝ) / 2 < 1)).2.2
  have z := isZeroP_sound _ h3 s w
  simp only [ev_sub, ev_mul, ev_add, ev_varW, ev_const, QS.val_one] at z
  rw [hN.1, hN.2] at z
  unfold G{k}
  field_simp
  linear_combination z
''')
cases = []
out = f'''{imports}
/-!
# Covering: every real parameter lies on one of the 9 pieces of `ystrict_proof.py`

For `r > 0`, `0 < q < 1` with `RealParam r q` (`Q = rho0 tau^(2j)`, L10 Thm 4), and `s = r/(1+r)`: `q` is `Qn/Qd(s, w)`
of the piece for `j` (band 0 for `j ≤ -4`, the last band for `j ≥ 4`, the curve pieces for `j = -3, ..., 3`), with `w`
in that piece's domain (`cover`). Per piece, one kernel check (`cover*_ok`): the boundary curve `g(s) = gN/gD` satisfies
`Q(s, g) = rho0 tau^(2j)` (identity through `RE.norm`), `0 < g < 1`, and the piece's parametrisation is `w g`
(band 0), `(1-w) g + w` (last band) or `g` (curves). `Q` is strictly increasing in `q` (`Qf_lt`), which places `q`.
-/

namespace SandpileL8.YT

open SandpileL8.Checker SandpileL8.YTest SandpileL8.YSide P2

def rR : RE := RE.s / (1 - RE.s)

/-- The curve `g = gN/gD` is `w`-free and lies in `(0, 1)`. -/
def gOK (gN gD : P2) : Bool :=
  rowsLe 0 gN && rowsLe 0 gD &&
  ((posOpen gD && posOpen gN && posOpen (sub gD gN)) || (posOpen (neg gD) && posOpen (neg gN) && posOpen (sub gN gD)))

theorem ev_indep0 : ∀ (P : P2), rowsLe 0 P = true → ∀ s u v : ℝ, ev P s u = ev P s v
  | [], _, s, u, v => rfl
  | r :: rs, h, s, u, v => by
    simp only [rowsLe, List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at h
    have ih := ev_indep0 rs (by simpa [rowsLe] using h.2) s u v
    simp only [ev]
    rw [ih]
    rcases r with _ | ⟨c, _ | ⟨d, t⟩⟩
    · rfl
    · simp [evW]
    · simp at h

theorem gOK_indep {{gN gD : P2}} (h : gOK gN gD = true) (s u v : ℝ) :
    ev gN s u = ev gN s v ∧ ev gD s u = ev gD s v := by
  simp only [gOK, Bool.and_eq_true] at h
  exact ⟨ev_indep0 gN h.1.1 s u v, ev_indep0 gD h.1.2 s u v⟩

theorem gOK_sound {{gN gD : P2}} (h : gOK gN gD = true) {{s w : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w)
    (hw1 : w < 1) : 0 < ev gN s w / ev gD s w ∧ ev gN s w / ev gD s w < 1 ∧ ev gD s w ≠ 0 := by
  simp only [gOK, Bool.and_eq_true, Bool.or_eq_true] at h
  obtain ⟨_, h⟩ := h
  have bx := fun {{d}} (h : posOpen d = true) => posOpen_sound h hs0 hs1 hw0 hw1
  rcases h with ⟨⟨h1, h2⟩, h3⟩ | ⟨⟨h1, h2⟩, h3⟩
  · have a := bx h1; have b := bx h2; have c := bx h3
    rw [ev_sub] at c
    exact ⟨div_pos b a, (div_lt_one a).2 (by linarith), a.ne'⟩
  · have a := bx h1; have b := bx h2; have c := bx h3
    rw [ev_neg] at a b
    rw [ev_sub] at c
    exact ⟨div_pos_of_neg_of_neg (by linarith) (by linarith), (div_lt_one_of_neg (by linarith)).2 (by linarith),
      by linarith⟩

/-- `Q` is strictly increasing in `q` on `(0, 1)`. -/
theorem Qf_lt {{r q1 q2 : ℝ}} (hr : 0 < r) (h1 : 0 < q1) (h2 : q2 < 1) (h : q1 < q2) :
    Qf tau r (q1 / (1 - q1)) < Qf tau r (q2 / (1 - q2)) := by
  have ht : (0 : ℝ) < tau := by have := one_lt_tau; linarith
  unfold Qf
  have hc : 0 < (r + tau) / (r * tau + 1) := by positivity
  rw [mul_div_assoc, mul_div_assoc]
  apply mul_lt_mul_of_pos_right _ hc
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem Qf_inj {{r q1 q2 : ℝ}} (hr : 0 < r) (h1 : 0 < q1) (h1' : q1 < 1) (h2 : 0 < q2) (h2' : q2 < 1)
    (h : Qf tau r (q1 / (1 - q1)) = Qf tau r (q2 / (1 - q2))) : q1 = q2 := by
  rcases lt_trichotomy q1 q2 with c | c | c
  · exact absurd h (Qf_lt hr h1 h2' c).ne
  · exact c
  · exact absurd h (Qf_lt hr h2 h1' c).ne'

{parts}
{"".join(per)}
end SandpileL8.YT
'''
open("../../SandpileL8/YCover.lean", "w").write(out)
print("written")
