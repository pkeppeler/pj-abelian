import SandpileL8.YSide
import SandpileL8.Checker.Glue

/-!
# Reified mirrors of the Y-side objects

Each `*R` builder is the definition in `YSide.lean` / `SeamCurve.lean` / `Contact.lean` / `ContactY.lean` with the same
text, over `RE` instead of `ℝ`. `evalP` reads a reified point; the `eval_*` lemmas say the mirror evaluates to the Lean
object. So any orientation of actual objects is `RE.eval` of a reified term, which the checker normalises.
-/

namespace SandpileL8.YReify

open SandpileL8.Checker SandpileL8.YSide

abbrev RP := RE × RE

noncomputable def evalP (s w : ℝ) (p : RP) : Pt := (RE.eval s w p.1, RE.eval s w p.2)

def KtR (t : RE) : RE := t ^ 2 + t + 1
def sXR (r t : RE) : RE := t ^ 2 * (r + t + 1) / ((r + t) * KtR t)
def sYR (r t : RE) : RE := (r * t + t + 1) / ((r * t + 1) * KtR t)
def D2R (t r : RE) : RE :=
  (6 * t ^ 2 + 10 * t + 4) * r ^ 2 + (17 * t ^ 2 + 17 * t + 10) * r + (6 * t ^ 2 + 10 * t + 4)
def cTR (t r : RE) : RE := t * (t + 1) / D2R t r
def lamYR (t r dX dY : RE) : RE := dX * (r * t + 1) - dY * (r + t)

def zYR (t r dX dY : RE) (o : RP) : RP :=
  (o.1 + (t / (t + r) * dX + 1 / (1 + r * t) * dY) / 2
      + r * ((t / (t + r) * dX - 1 / (1 + r * t) * dY) / 2)
      + ((dX - dY) / 2 - (t / (t + r) * dX - 1 / (1 + r * t) * dY) / 2) / r,
   o.2 + (t / (t + r) * dX - 1 / (1 + r * t) * dY) / 2)

def scYR (t r dX dY : RE) : RE := cTR t r * lamYR t r dX dY

def Hv (r : RE) : Fin 6 → RP :=
  ![(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]

def hexYR (t r dX dY : RE) (o : RP) (i : Fin 6) : RP :=
  let Z := zYR t r dX dY o
  let c := scYR t r dX dY
  (Z.1 + c * (Hv r i).2, Z.2 + c * (Hv r i).1)

def contYR (t r dX dY : RE) (o : RP) : Fin 8 → RP :=
  let Sa := o
  let Sb : RP := (o.1 + (dX + dY) / 2, o.2 + (dX - dY) / 2)
  let h := hexYR t r dX dY o
  let A : RP := ((h 1).1 + (Sa.2 - (h 1).2) * (r + 1), (h 1).2 + (Sa.2 - (h 1).2))
  let B : RP := ((h 5).1 + (Sb.2 - (h 5).2) / (-r) * (r + 1), (h 5).2 + (Sb.2 - (h 5).2) / (-r) * (-r))
  let ax := (Sb.2 + Sb.1 - Sa.2 + Sa.1) / 2
  let Ap : RP := (ax, Sa.2 + ax - Sa.1)
  ![Sa, A, h 1, h 0, h 5, B, Sb, Ap]

def SmR (t r dX dY : RE) (o : RP) : RP :=
  (o.1 + (sXR r t * dX + sYR r t * dY) / 2, o.2 + (sXR r t * dX - sYR r t * dY) / 2)

def contLR (t r dX dY : RE) (o : RP) : Fin 8 → RP := contYR t (1 + r) (sXR r t * dX) (sYR r t * dY) o
def contRR (t r dX dY : RE) (o : RP) : Fin 8 → RP :=
  contYR t (r / (1 + r)) ((1 - sXR r t) * dX) ((1 - sYR r t) * dY) (SmR t r dX dY o)
def hexLR (t r dX dY : RE) (o : RP) : Fin 6 → RP := hexYR t (1 + r) (sXR r t * dX) (sYR r t * dY) o
def hexRR (t r dX dY : RE) (o : RP) : Fin 6 → RP :=
  hexYR t (r / (1 + r)) ((1 - sXR r t) * dX) ((1 - sYR r t) * dY) (SmR t r dX dY o)

def orientR (p q x : RP) : RE := (q.1 - p.1) * (x.2 - p.2) - (q.2 - p.2) * (x.1 - p.1)

/-! ## Evaluation lemmas -/

section
variable (s w : ℝ)

@[simp] theorem eval_KtR (t : RE) : RE.eval s w (KtR t) = Kt (RE.eval s w t) := by simp [KtR, Kt]
@[simp] theorem eval_sXR (r t : RE) : RE.eval s w (sXR r t) = sX (RE.eval s w r) (RE.eval s w t) := by
  simp [sXR, sX]
@[simp] theorem eval_sYR (r t : RE) : RE.eval s w (sYR r t) = sY (RE.eval s w r) (RE.eval s w t) := by
  simp [sYR, sY]
@[simp] theorem eval_cTR (t r : RE) : RE.eval s w (cTR t r) = cT (RE.eval s w t) (RE.eval s w r) := by
  simp [cTR, cT, D2R, D2]
@[simp] theorem eval_lamYR (t r dX dY : RE) :
    RE.eval s w (lamYR t r dX dY) = lamY (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) := by
  simp [lamYR, lamY]

theorem evalP_zYR (t r dX dY : RE) (o : RP) :
    evalP s w (zYR t r dX dY o) = zY (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) := by
  simp [evalP, zYR, zY]

@[simp] theorem eval_scYR (t r dX dY : RE) :
    RE.eval s w (scYR t r dX dY) = scY (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) := by
  simp [scYR, scY]

theorem evalP_hexYR (t r dX dY : RE) (o : RP) (i : Fin 6) :
    evalP s w (hexYR t r dX dY o i)
      = hexY (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) i := by
  have hz := evalP_zYR s w t r dX dY o
  have h1 := congrArg Prod.fst hz
  have h2 := congrArg Prod.snd hz
  simp only [evalP] at h1 h2
  fin_cases i <;> simp [evalP, hexYR, hexY, Hv, h1, h2]

theorem evalP_contYR (t r dX dY : RE) (o : RP) (i : Fin 8) :
    evalP s w (contYR t r dX dY o i)
      = contY (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) i := by
  have g1 := evalP_hexYR s w t r dX dY o 1
  have g0 := evalP_hexYR s w t r dX dY o 0
  have g5 := evalP_hexYR s w t r dX dY o 5
  have a0 := congrArg Prod.fst g0; have b0 := congrArg Prod.snd g0
  have a1 := congrArg Prod.fst g1; have b1 := congrArg Prod.snd g1
  have a5 := congrArg Prod.fst g5; have b5 := congrArg Prod.snd g5
  simp only [evalP] at a0 b0 a1 b1 a5 b5
  fin_cases i <;> simp [evalP, contYR, contY, a0, b0, a1, b1, a5, b5]

theorem evalP_SmR (t r dX dY : RE) (o : RP) :
    evalP s w (SmR t r dX dY o) = Sm (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) := by
  simp [evalP, SmR, Sm]

theorem evalP_contLR (t r dX dY : RE) (o : RP) (i : Fin 8) :
    evalP s w (contLR t r dX dY o i)
      = contL (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) i := by
  simp [contLR, contL, evalP_contYR]

theorem evalP_contRR (t r dX dY : RE) (o : RP) (i : Fin 8) :
    evalP s w (contRR t r dX dY o i)
      = contR (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) i := by
  simp [contRR, contR, evalP_contYR, evalP_SmR]

theorem evalP_hexLR (t r dX dY : RE) (o : RP) (i : Fin 6) :
    evalP s w (hexLR t r dX dY o i)
      = hexL (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) i := by
  simp [hexLR, hexL, evalP_hexYR]

theorem evalP_hexRR (t r dX dY : RE) (o : RP) (i : Fin 6) :
    evalP s w (hexRR t r dX dY o i)
      = hexR (RE.eval s w t) (RE.eval s w r) (RE.eval s w dX) (RE.eval s w dY) (evalP s w o) i := by
  simp [hexRR, hexR, evalP_hexYR, evalP_SmR]

theorem eval_orientR (p q x : RP) :
    RE.eval s w (orientR p q x) = SandpileL8.CertPilot.orient (evalP s w p) (evalP s w q) (evalP s w x) := by
  simp [orientR, SandpileL8.CertPilot.orient, evalP]

end

open P2 in
theorem orient_frac {Xa Ya Wa Xb Yb Wb Xx Yx Wx : P2} {s w : ℝ} (ha : ev Wa s w ≠ 0) (hb : ev Wb s w ≠ 0)
    (hx : ev Wx s w ≠ 0) :
    SandpileL8.CertPilot.orient (ev Xa s w / ev Wa s w, ev Ya s w / ev Wa s w)
      (ev Xb s w / ev Wb s w, ev Yb s w / ev Wb s w) (ev Xx s w / ev Wx s w, ev Yx s w / ev Wx s w)
      = ev (crossP Xa Ya Wa Xb Yb Wb Xx Yx Wx) s w / (ev Wa s w ^ 2 * ev Wb s w * ev Wx s w) := by
  simp only [SandpileL8.CertPilot.orient, crossP, ev_sub, ev_mul]
  field_simp
  ring


end SandpileL8.YReify
