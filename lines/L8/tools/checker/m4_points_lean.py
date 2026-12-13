import pickle
import os
pass
d = pickle.load(open("m4_points.pkl", "rb"))
ws = pickle.load(open("m4_wsign.pkl", "rb"))
roles = d["roles"]
def ctor(role, i): return f".{role} {i}"
hx = "\n".join(f"  | {ctor(r,i)} => h{nm}X" for (r, i, nm) in roles)
hy = "\n".join(f"  | {ctor(r,i)} => h{nm}Y" for (r, i, nm) in roles)
hw = "\n".join(f"  | {ctor(r,i)} => h{nm}W" for (r, i, nm) in roles)
wsg = "\n".join(f"  | {ctor(r,i)} => {ws[(r,i)]}" for (r, i, nm) in roles)
woks = "\n".join(f"theorem wok_{r}{i} : wOK ({ctor(r,i)}) = true := by decide +kernel" for (r, i, nm) in roles)
oks = "\n".join(f"theorem ok_{r}{i} : roleOK ({ctor(r,i)}) = true := by decide +kernel" for (r, i, nm) in roles)
out = f'''import SandpileL8.YReify

/-!
# L8 M4: point lemmas for all 26 named points of `ystrict_proof.py` (34 roles)

A role is a container vertex (`P i`, `L i`, `R i`: `contY`, `contL`, `contR`), a hexagon vertex (`H i`: `hexY`), or a
grandchild contact (`HL i`, `HR i`: `hexL`, `hexR`). `ptObj` is the actual Lean object at `r = s/(1-s)`, `dX = 1 - q`,
`dY = q`. `pt_eq`: on `0 < s < 1`, `0 < q < 1`, `ptObj ρ s q = (X/W, Y/W)` with `ystrict_proof.py`'s homogeneous form
of the role's name (`hX`, `hY`, `hW`), once `roleOK ρ` is checked (one `decide +kernel` per role).
-/

namespace SandpileL8.YPoints

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify P2

inductive PR where
  | P : Fin 8 → PR
  | L : Fin 8 → PR
  | R : Fin 8 → PR
  | H : Fin 6 → PR
  | HL : Fin 6 → PR
  | HR : Fin 6 → PR

noncomputable def ptObj : PR → ℝ → ℝ → Pt
  | .P i, s, q => contY tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .L i, s, q => contL tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .R i, s, q => contR tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .H i, s, q => hexY tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .HL i, s, q => hexL tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .HR i, s, q => hexR tau (s / (1 - s)) (1 - q) q (0, 0) i

{chr(10).join(d["defs"])}

def rR : RE := RE.s / (1 - RE.s)
def La1 : RE := RE.lit La1_n La1_d
def La2 : RE := RE.lit La2_n La2_d
def La3 : RE := RE.lit La3_n La3_d
def Ra1 : RE := RE.lit Ra1_n Ra1_d
def Ra2 : RE := RE.lit Ra2_n Ra2_d
def Ra3 : RE := RE.lit Ra3_n Ra3_d
def SmL : RP := (RE.lit Smx_n Smx_d, RE.lit Smy_n Smy_d)

def mirror : PR → RP
  | .P i => contYR RE.tau rR (1 - RE.w) RE.w (0, 0) i
  | .L i => contYR RE.tau La1 La2 La3 (0, 0) i
  | .R i => contYR RE.tau Ra1 Ra2 Ra3 SmL i
  | .H i => hexYR RE.tau rR (1 - RE.w) RE.w (0, 0) i
  | .HL i => hexYR RE.tau La1 La2 La3 (0, 0) i
  | .HR i => hexYR RE.tau Ra1 Ra2 Ra3 SmL i

def hX : PR → P2
{hx}
  | _ => []
def hY : PR → P2
{hy}
  | _ => []
def hW : PR → P2
{hw}
  | _ => []

/-! ## Arguments -/

def argsOK : Bool :=
  stepOK (1 + rR) La1_n La1_d && stepOK (sXR rR RE.tau * (1 - RE.w)) La2_n La2_d &&
  stepOK (sYR rR RE.tau * RE.w) La3_n La3_d && stepOK (rR / (1 + rR)) Ra1_n Ra1_d &&
  stepOK ((1 - sXR rR RE.tau) * (1 - RE.w)) Ra2_n Ra2_d && stepOK ((1 - sYR rR RE.tau) * RE.w) Ra3_n Ra3_d &&
  stepOK (SmR RE.tau rR (1 - RE.w) RE.w (0, 0)).1 Smx_n Smx_d &&
  stepOK (SmR RE.tau rR (1 - RE.w) RE.w (0, 0)).2 Smy_n Smy_d

theorem argsOK_true : argsOK = true := by decide +kernel

theorem args_eval {{s q : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    RE.eval s q La1 = 1 + s / (1 - s) ∧ RE.eval s q La2 = sX (s / (1 - s)) tau * (1 - q) ∧
    RE.eval s q La3 = sY (s / (1 - s)) tau * q ∧ RE.eval s q Ra1 = s / (1 - s) / (1 + s / (1 - s)) ∧
    RE.eval s q Ra2 = (1 - sX (s / (1 - s)) tau) * (1 - q) ∧ RE.eval s q Ra3 = (1 - sY (s / (1 - s)) tau) * q ∧
    evalP s q SmL = Sm tau (s / (1 - s)) (1 - q) q (0, 0) := by
  have h := argsOK_true
  simp only [argsOK, Bool.and_eq_true] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩, h7⟩, h8⟩ := h
  have e1 := (stepOK_sound h1 hs0 hs1 hq0 hq1).1
  have e2 := (stepOK_sound h2 hs0 hs1 hq0 hq1).1
  have e3 := (stepOK_sound h3 hs0 hs1 hq0 hq1).1
  have e4 := (stepOK_sound h4 hs0 hs1 hq0 hq1).1
  have e5 := (stepOK_sound h5 hs0 hs1 hq0 hq1).1
  have e6 := (stepOK_sound h6 hs0 hs1 hq0 hq1).1
  have e7 := (stepOK_sound h7 hs0 hs1 hq0 hq1).1
  have e8 := (stepOK_sound h8 hs0 hs1 hq0 hq1).1
  have hSm := evalP_SmR s q RE.tau rR (1 - RE.w) RE.w (0, 0)
  have hSm1 := congrArg Prod.fst hSm
  have hSm2 := congrArg Prod.snd hSm
  simp only [evalP] at hSm1 hSm2
  rw [e7] at hSm1
  rw [e8] at hSm2
  simp only [rR, RE.eval_add', RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_one', RE.eval_s, RE.eval_w,
    RE.eval_tau, RE.eval_zero', eval_sXR, eval_sYR] at e1 e2 e3 e4 e5 e6 hSm1 hSm2
  refine ⟨e1.symm, e2.symm, e3.symm, e4.symm, e5.symm, e6.symm, ?_⟩
  simp only [evalP, SmL, RE.eval]
  rw [hSm1, hSm2]

theorem node_args (s q : ℝ) : evalP s q ((0, 0) : RP) = (0, 0) ∧ RE.eval s q rR = s / (1 - s) ∧
    RE.eval s q (1 - RE.w) = 1 - q ∧ RE.eval s q RE.w = q ∧ RE.eval s q RE.tau = tau := by
  simp [evalP, rR]

/-- The mirror of a role evaluates to the actual object. -/
theorem mirror_eval {{s q : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) (ρ : PR) :
    evalP s q (mirror ρ) = ptObj ρ s q := by
  obtain ⟨a1, a2, a3, a4, a5, a6, a7⟩ := args_eval hs0 hs1 hq0 hq1
  obtain ⟨n1, n2, n3, n4, n5⟩ := node_args s q
  cases ρ with
  | P i => simp only [mirror, ptObj]; rw [evalP_contYR, n1, n2, n3, n4, n5]
  | L i => simp only [mirror, ptObj, contL]; rw [evalP_contYR, n1, n5, a1, a2, a3]
  | R i => simp only [mirror, ptObj, contR]; rw [evalP_contYR, n5, a4, a5, a6, a7]
  | H i => simp only [mirror, ptObj]; rw [evalP_hexYR, n1, n2, n3, n4, n5]
  | HL i => simp only [mirror, ptObj, hexL]; rw [evalP_hexYR, n1, n5, a1, a2, a3]
  | HR i => simp only [mirror, ptObj, hexR]; rw [evalP_hexYR, n5, a4, a5, a6, a7]

def roleOK (ρ : PR) : Bool := stepOK (mirror ρ).1 (hX ρ) (hW ρ) && stepOK (mirror ρ).2 (hY ρ) (hW ρ)

/-- **Point lemma.** -/
theorem pt_eq {{ρ : PR}} (h : roleOK ρ = true) {{s q : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    ptObj ρ s q = (ev (hX ρ) s q / ev (hW ρ) s q, ev (hY ρ) s q / ev (hW ρ) s q) ∧ ev (hW ρ) s q ≠ 0 := by
  simp only [roleOK, Bool.and_eq_true] at h
  have e1 := stepOK_sound h.1 hs0 hs1 hq0 hq1
  have e2 := stepOK_sound h.2 hs0 hs1 hq0 hq1
  refine ⟨?_, e1.2⟩
  rw [← mirror_eval hs0 hs1 hq0 hq1 ρ]
  simp only [evalP]
  rw [e1.1, e2.1]

{oks}

/-! ## Signs of the weights -/

def wsg : PR → Int
{wsg}
  | _ => 1

def wOK (ρ : PR) : Bool := posOpen (mul (const (QS.ofInt (wsg ρ))) (hW ρ)) && decide (wsg ρ * wsg ρ = 1)

theorem wsg_pos {{ρ : PR}} (h : wOK ρ = true) {{s q : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    0 < (wsg ρ : ℝ) * ev (hW ρ) s q ∧ (wsg ρ : ℝ) * wsg ρ = 1 := by
  simp only [wOK, Bool.and_eq_true, decide_eq_true_eq] at h
  have := posOpen_sound h.1 hs0 hs1 hq0 hq1
  simp only [ev_mul, ev_const, QS.val_ofInt] at this
  exact ⟨this, by exact_mod_cast h.2⟩

{woks}

end SandpileL8.YPoints
'''
open("../../SandpileL8/YPoints.lean", "w").write(out)
