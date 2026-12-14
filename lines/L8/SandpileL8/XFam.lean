import SandpileL8.YReify
import SandpileL8.XSign

/-!
# L8: cross-family objects (L11 NOTES 4.3/4.5, `crosscontacts.py`): wall and P containers

Lean definitions with the same text as `lines/L11/crosscontacts.py`, in its normalisation (root `[m, m+1]` divided by
`lam^k`, parameter `e = tau^(-2n)`, `n = -m-1`):
* `Hf r`: the hexagon shape `H(r)`; `lx a b x`: the height at `x` of the line through `a`, `b`.
* Top wall: `wNorm r` is the normalised heptagon of L11 sec. 1.5 (`[(0,0), (1,0), (1, ·), c_b, z_ab, c_a, (0, ·)]`),
  `wCont r wa Dw` places it at `(wa, Dw)`; `wContact` is its contact; `sW r = (2+r)/(3(1+r))` the child split.
* P side: `pent b t r` (`b = false`: the X pentagon, `true`: the Y pentagon, in real coordinates), `pCont` the
  Minkowski container (49 sums, `pCont .. i j = o + dX X_i + dY Y_j`), `pContact` its contact.
* Seam roots in the normalisation: `Sa e = Spt(X0 lam, e Y0 mu)`, `dXe = X0 (1 - lam)`, `dYe e = e Y0 (1 - mu)`; the
  Y containers are L8's own `contY`, `contL`, `contR` (`YSide.lean`) at `r = 1`.
* Wall/left-wall positions `wvP e p = (tau X0 lam^p - e Y0 mu^p / tau)/2`, `vvP e p = (tau X0 lam^p + e Y0 mu^p/tau)/2`
  (`p = 1 - i` for the script's index `i`).
Each object has a reified mirror (`*R`, same text over `RE`) and an evaluation lemma.
-/

namespace SandpileL8.XFam

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify
open SandpileL8.CertPilot (orient)

/-! ## Real objects -/

noncomputable def lx (a b : Pt) (x : ℝ) : ℝ := a.2 + (b.2 - a.2) / (b.1 - a.1) * (x - a.1)

noncomputable def Hf (r : ℝ) : Fin 6 → Pt :=
  ![(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]

noncomputable def wzab (r : ℝ) : Pt := (1 / (1 + r), 1)
noncomputable def whp (r : ℝ) (h : Pt) : Pt :=
  ((wzab r).1 + 1 / (3 * (1 + r)) * h.1, (wzab r).2 + 1 / (3 * (1 + r)) * h.2)

noncomputable def wNorm (r : ℝ) : Fin 7 → Pt :=
  ![(0, 0), (1, 0), (1, lx (whp r (Hf r 5)) (whp r (Hf r 4)) 1), whp r (Hf r 5), wzab r, whp r (Hf r 1),
    (0, lx (whp r (Hf r 2)) (whp r (Hf r 1)) 0)]

noncomputable def wCont (r wa Dw : ℝ) (i : Fin 7) : Pt := (wa + Dw * (wNorm r i).1, Dw * (wNorm r i).2)
noncomputable def wContact (r wa Dw : ℝ) : Pt := (wa + Dw * (wzab r).1, Dw * (wzab r).2)
noncomputable def sW (r : ℝ) : ℝ := (2 + r) / (3 * (1 + r))

noncomputable def pzab (b : Bool) (t r : ℝ) : Pt :=
  if b then (1 / (1 + r * t), (r + t) / (1 + r * t)) else (t / (t + r), (r * t + 1) / (t + r))
noncomputable def pLf (b : Bool) (t r : ℝ) : ℝ := if b then r + t else r * t + 1
noncomputable def psh (b : Bool) (p : Pt) : Pt := if b then (2 * p.1, 2 * (p.2 + p.1)) else (2 * p.1, 2 * (p.2 - p.1))
noncomputable def phx (b : Bool) (t r : ℝ) (i : Fin 6) : Pt :=
  ((pzab b t r).1 + (psh b (t * (t + 1) / D2 t r * pLf b t r * (Hf r i).1,
      t * (t + 1) / D2 t r * pLf b t r * (Hf r i).2)).1,
   (pzab b t r).2 + (psh b (t * (t + 1) / D2 t r * pLf b t r * (Hf r i).1,
      t * (t + 1) / D2 t r * pLf b t r * (Hf r i).2)).2)
noncomputable def preal (b : Bool) (p : Pt) : Pt := if b then (p.1 / 2, (p.2 - p.1) / 2) else (p.1 / 2, (p.2 + p.1) / 2)
noncomputable def pentRaw (b : Bool) (t r : ℝ) : Fin 7 → Pt :=
  ![(0, 0), (1, 0), (1, lx (phx b t r 5) (phx b t r 4) 1), phx b t r 5, phx b t r 0, phx b t r 1,
    (0, lx (phx b t r 2) (phx b t r 1) 0)]
noncomputable def pent (b : Bool) (t r : ℝ) (i : Fin 7) : Pt := preal b (pentRaw b t r i)
noncomputable def pentZ (b : Bool) (t r : ℝ) : Pt := preal b (phx b t r 0)
noncomputable def pCont (t r : ℝ) (o : Pt) (dX dY : ℝ) (i j : Fin 7) : Pt :=
  (o.1 + dX * (pent false t r i).1 + dY * (pent true t r j).1, o.2 + dX * (pent false t r i).2 + dY * (pent true t r j).2)
noncomputable def pContact (t r : ℝ) (o : Pt) (dX dY : ℝ) : Pt :=
  (o.1 + dX * (pentZ false t r).1 + dY * (pentZ true t r).1, o.2 + dX * (pentZ false t r).2 + dY * (pentZ true t r).2)

def swap (p : Pt) : Pt := (p.2, p.1)

/-! ## The normalised family -/

noncomputable def Sa (e : ℝ) : Pt := Spt (X0c * lam) (e * (1 - X0c) * mu)
noncomputable def dXe : ℝ := X0c * (1 - lam)
noncomputable def dYe (e : ℝ) : ℝ := e * (1 - X0c) * (1 - mu)
noncomputable def wvP (e : ℝ) (p : ℕ) : ℝ := (tau * X0c * lam ^ p - e * (1 - X0c) * mu ^ p / tau) / 2
noncomputable def vvP (e : ℝ) (p : ℕ) : ℝ := (tau * X0c * lam ^ p + e * (1 - X0c) * mu ^ p / tau) / 2

/-- Top wall root `[m, m+1]` and its children. -/
noncomputable def WP (e : ℝ) : Fin 7 → Pt := wCont 1 (wvP e 1) (wvP e 0 - wvP e 1)
noncomputable def WL (e : ℝ) : Fin 7 → Pt := wCont 2 (wvP e 1) ((wvP e 0 - wvP e 1) * sW 1)
noncomputable def WR (e : ℝ) : Fin 7 → Pt :=
  wCont (1 / 2) (wvP e 1 + (wvP e 0 - wvP e 1) * sW 1) ((wvP e 0 - wvP e 1) * (1 - sW 1))
/-- Left wall children (coordinate swap of the top-wall heptagon). -/
noncomputable def LWL (e : ℝ) (i : Fin 7) : Pt := swap (wCont 2 (vvP e 1) ((vvP e 0 - vvP e 1) * sW 1) i)
noncomputable def LWR (e : ℝ) (i : Fin 7) : Pt :=
  swap (wCont (1 / 2) (vvP e 1 + (vvP e 0 - vvP e 1) * sW 1) ((vvP e 0 - vvP e 1) * (1 - sW 1)) i)
/-- Seam Y root and children (L8's containers at `r = 1`), and its contact. -/
noncomputable def YP (e : ℝ) : Fin 8 → Pt := contY tau 1 dXe (dYe e) (Sa e)
noncomputable def YL (e : ℝ) : Fin 8 → Pt := contL tau 1 dXe (dYe e) (Sa e)
noncomputable def YR (e : ℝ) : Fin 8 → Pt := contR tau 1 dXe (dYe e) (Sa e)
noncomputable def zYe (e : ℝ) : Pt := hexY tau 1 dXe (dYe e) (Sa e) 0
/-- Seam P children and the P root contact. -/
noncomputable def PL (e : ℝ) : Fin 7 → Fin 7 → Pt := pCont tau 2 (Sa e) (sX 1 tau * dXe) (sY 1 tau * dYe e)
noncomputable def PR (e : ℝ) : Fin 7 → Fin 7 → Pt :=
  pCont tau (1 / 2) (Sm tau 1 dXe (dYe e) (Sa e)) ((1 - sX 1 tau) * dXe) ((1 - sY 1 tau) * dYe e)
noncomputable def zPe (e : ℝ) : Pt := pContact tau 1 (Sa e) dXe (dYe e)

/-- The `(1,1)` line through a contact: `side z p = (p_η - z_η) - (p_ξ - z_ξ)`. -/
noncomputable def side (z p : Pt) : ℝ := (p.2 - z.2) - (p.1 - z.1)

/-! ## Reified mirrors -/

def lxR (a b : RP) (x : RE) : RE := a.2 + (b.2 - a.2) / (b.1 - a.1) * (x - a.1)
def HfR (r : RE) : Fin 6 → RP :=
  ![(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]
def wzabR (r : RE) : RP := (1 / (1 + r), 1)
def whpR (r : RE) (h : RP) : RP :=
  ((wzabR r).1 + 1 / (3 * (1 + r)) * h.1, (wzabR r).2 + 1 / (3 * (1 + r)) * h.2)
def wNormR (r : RE) : Fin 7 → RP :=
  ![(0, 0), (1, 0), (1, lxR (whpR r (HfR r 5)) (whpR r (HfR r 4)) 1), whpR r (HfR r 5), wzabR r, whpR r (HfR r 1),
    (0, lxR (whpR r (HfR r 2)) (whpR r (HfR r 1)) 0)]
def wContR (r wa Dw : RE) (i : Fin 7) : RP := (wa + Dw * (wNormR r i).1, Dw * (wNormR r i).2)
def sWR (r : RE) : RE := (2 + r) / (3 * (1 + r))

def pzabR (b : Bool) (t r : RE) : RP :=
  if b then (1 / (1 + r * t), (r + t) / (1 + r * t)) else (t / (t + r), (r * t + 1) / (t + r))
def pLfR (b : Bool) (t r : RE) : RE := if b then r + t else r * t + 1
def pshR (b : Bool) (p : RP) : RP := if b then (2 * p.1, 2 * (p.2 + p.1)) else (2 * p.1, 2 * (p.2 - p.1))
def phxR (b : Bool) (t r : RE) (i : Fin 6) : RP :=
  ((pzabR b t r).1 + (pshR b (t * (t + 1) / D2R t r * pLfR b t r * (HfR r i).1,
      t * (t + 1) / D2R t r * pLfR b t r * (HfR r i).2)).1,
   (pzabR b t r).2 + (pshR b (t * (t + 1) / D2R t r * pLfR b t r * (HfR r i).1,
      t * (t + 1) / D2R t r * pLfR b t r * (HfR r i).2)).2)
def prealR (b : Bool) (p : RP) : RP := if b then (p.1 / 2, (p.2 - p.1) / 2) else (p.1 / 2, (p.2 + p.1) / 2)
def pentRawR (b : Bool) (t r : RE) : Fin 7 → RP :=
  ![(0, 0), (1, 0), (1, lxR (phxR b t r 5) (phxR b t r 4) 1), phxR b t r 5, phxR b t r 0, phxR b t r 1,
    (0, lxR (phxR b t r 2) (phxR b t r 1) 0)]
def pentR (b : Bool) (t r : RE) (i : Fin 7) : RP := prealR b (pentRawR b t r i)
def pentZR (b : Bool) (t r : RE) : RP := prealR b (phxR b t r 0)
def pContR (t r : RE) (o : RP) (dX dY : RE) (i j : Fin 7) : RP :=
  (o.1 + dX * (pentR false t r i).1 + dY * (pentR true t r j).1, o.2 + dX * (pentR false t r i).2 + dY * (pentR true t r j).2)
def pContactR (t r : RE) (o : RP) (dX dY : RE) : RP :=
  (o.1 + dX * (pentZR false t r).1 + dY * (pentZR true t r).1, o.2 + dX * (pentZR false t r).2 + dY * (pentZR true t r).2)
def swapR (p : RP) : RP := (p.2, p.1)

def SptR (X Y : RE) : RP := ((X + Y) / 2, (X - Y) / 2)
def lamR : RE := (6 * RE.tau ^ 2 - 7 * RE.tau - 2) / 7
def muR : RE := (13 - 4 * RE.tau ^ 2) / 7
def X0R : RE := (RE.tau + 1) / (RE.tau ^ 2 + 1)
def SaR (e : RE) : RP := SptR (X0R * lamR) (e * (1 - X0R) * muR)
def dXeR : RE := X0R * (1 - lamR)
def dYeR (e : RE) : RE := e * (1 - X0R) * (1 - muR)
def wvPR (e : RE) (p : ℕ) : RE := (RE.tau * X0R * lamR ^ p - e * (1 - X0R) * muR ^ p / RE.tau) / 2
def vvPR (e : RE) (p : ℕ) : RE := (RE.tau * X0R * lamR ^ p + e * (1 - X0R) * muR ^ p / RE.tau) / 2

def WPR (e : RE) : Fin 7 → RP := wContR 1 (wvPR e 1) (wvPR e 0 - wvPR e 1)
def WLR (e : RE) : Fin 7 → RP := wContR 2 (wvPR e 1) ((wvPR e 0 - wvPR e 1) * sWR 1)
def WRR (e : RE) : Fin 7 → RP :=
  wContR (1 / 2) (wvPR e 1 + (wvPR e 0 - wvPR e 1) * sWR 1) ((wvPR e 0 - wvPR e 1) * (1 - sWR 1))
def LWLR (e : RE) (i : Fin 7) : RP := swapR (wContR 2 (vvPR e 1) ((vvPR e 0 - vvPR e 1) * sWR 1) i)
def LWRR (e : RE) (i : Fin 7) : RP :=
  swapR (wContR (1 / 2) (vvPR e 1 + (vvPR e 0 - vvPR e 1) * sWR 1) ((vvPR e 0 - vvPR e 1) * (1 - sWR 1)) i)
def YPR (e : RE) : Fin 8 → RP := contYR RE.tau 1 dXeR (dYeR e) (SaR e)
def YLR (e : RE) : Fin 8 → RP := contLR RE.tau 1 dXeR (dYeR e) (SaR e)
def YRR (e : RE) : Fin 8 → RP := contRR RE.tau 1 dXeR (dYeR e) (SaR e)
def zYeR (e : RE) : RP := hexYR RE.tau 1 dXeR (dYeR e) (SaR e) 0
def PLR (e : RE) : Fin 7 → Fin 7 → RP := pContR RE.tau 2 (SaR e) (sXR 1 RE.tau * dXeR) (sYR 1 RE.tau * dYeR e)
def PRR (e : RE) : Fin 7 → Fin 7 → RP :=
  pContR RE.tau (1 / 2) (SmR RE.tau 1 dXeR (dYeR e) (SaR e)) ((1 - sXR 1 RE.tau) * dXeR) ((1 - sYR 1 RE.tau) * dYeR e)
def zPeR (e : RE) : RP := pContactR RE.tau 1 (SaR e) dXeR (dYeR e)
def sideR (z p : RP) : RE := (p.2 - z.2) - (p.1 - z.1)

/-! ## Evaluation lemmas -/

section Eval
variable (s w : ℝ)

theorem eval_lxR (a b : RP) (x : RE) : RE.eval s w (lxR a b x) = lx (evalP s w a) (evalP s w b) (RE.eval s w x) := by
  simp [lxR, lx, evalP]

theorem evalP_HfR (r : RE) (i : Fin 6) : evalP s w (HfR r i) = Hf (RE.eval s w r) i := by
  fin_cases i <;> simp [HfR, Hf, evalP]

theorem evalP_whpR (r : RE) (h : RP) : evalP s w (whpR r h) = whp (RE.eval s w r) (evalP s w h) := by
  simp [whpR, whp, wzabR, wzab, evalP]

theorem evalP_wzabR (r : RE) : evalP s w (wzabR r) = wzab (RE.eval s w r) := by simp [wzabR, wzab, evalP]

theorem evalP_wNormR (r : RE) (i : Fin 7) : evalP s w (wNormR r i) = wNorm (RE.eval s w r) i := by
  have h := fun j => evalP_whpR s w r (HfR r j)
  simp only [evalP_HfR] at h
  fin_cases i <;> simp [wNormR, wNorm, h, evalP_wzabR] <;> (try simp [evalP]) <;> rw [eval_lxR, h, h] <;> simp

theorem evalP_wContR (r wa Dw : RE) (i : Fin 7) :
    evalP s w (wContR r wa Dw i) = wCont (RE.eval s w r) (RE.eval s w wa) (RE.eval s w Dw) i := by
  have h := evalP_wNormR s w r i
  simp only [evalP, Prod.ext_iff] at h
  simp [wContR, wCont, evalP, h.1, h.2]

theorem eval_sWR (r : RE) : RE.eval s w (sWR r) = sW (RE.eval s w r) := by simp [sWR, sW]

theorem evalP_pzabR (b : Bool) (t r : RE) : evalP s w (pzabR b t r) = pzab b (RE.eval s w t) (RE.eval s w r) := by
  cases b <;> simp [pzabR, pzab, evalP]

theorem eval_pLfR (b : Bool) (t r : RE) : RE.eval s w (pLfR b t r) = pLf b (RE.eval s w t) (RE.eval s w r) := by
  cases b <;> simp [pLfR, pLf]

theorem evalP_pshR (b : Bool) (p : RP) : evalP s w (pshR b p) = psh b (evalP s w p) := by
  cases b <;> simp [pshR, psh, evalP]

theorem evalP_prealR (b : Bool) (p : RP) : evalP s w (prealR b p) = preal b (evalP s w p) := by
  cases b <;> simp [prealR, preal, evalP]

theorem evalP_phxR (b : Bool) (t r : RE) (i : Fin 6) :
    evalP s w (phxR b t r i) = phx b (RE.eval s w t) (RE.eval s w r) i := by
  have hz := evalP_pzabR s w b t r
  have hH := evalP_HfR s w r i
  have hL := eval_pLfR s w b t r
  simp only [evalP, Prod.ext_iff] at hz hH
  have hs := fun p => evalP_pshR s w b p
  simp only [evalP, Prod.ext_iff] at hs
  simp only [phxR, phx, evalP, (hs _).1, (hs _).2, RE.eval_add', RE.eval_mul', RE.eval_div', hz.1, hz.2, hH.1, hH.2,
    hL, eval_cTR]
  simp [D2R, D2]

theorem evalP_pentR (b : Bool) (t r : RE) (i : Fin 7) :
    evalP s w (pentR b t r i) = pent b (RE.eval s w t) (RE.eval s w r) i := by
  have h := fun j => evalP_phxR s w b t r j
  unfold pentR pent
  rw [evalP_prealR]
  congr 1
  fin_cases i <;> simp [pentRawR, pentRaw, h] <;> (try simp [evalP]) <;> rw [eval_lxR, h, h] <;> simp

theorem evalP_pentZR (b : Bool) (t r : RE) : evalP s w (pentZR b t r) = pentZ b (RE.eval s w t) (RE.eval s w r) := by
  simp [pentZR, pentZ, evalP_prealR, evalP_phxR]

theorem evalP_pContR (t r : RE) (o : RP) (dX dY : RE) (i j : Fin 7) :
    evalP s w (pContR t r o dX dY i j)
      = pCont (RE.eval s w t) (RE.eval s w r) (evalP s w o) (RE.eval s w dX) (RE.eval s w dY) i j := by
  have h1 := evalP_pentR s w false t r i
  have h2 := evalP_pentR s w true t r j
  simp only [evalP, Prod.ext_iff] at h1 h2
  simp [pContR, pCont, evalP, h1.1, h1.2, h2.1, h2.2]

theorem evalP_pContactR (t r : RE) (o : RP) (dX dY : RE) :
    evalP s w (pContactR t r o dX dY)
      = pContact (RE.eval s w t) (RE.eval s w r) (evalP s w o) (RE.eval s w dX) (RE.eval s w dY) := by
  have h1 := evalP_pentZR s w false t r
  have h2 := evalP_pentZR s w true t r
  simp only [evalP, Prod.ext_iff] at h1 h2
  simp [pContactR, pContact, evalP, h1.1, h1.2, h2.1, h2.2]

@[simp] theorem eval_lamR : RE.eval s w lamR = lam := by simp [lamR, lam]
@[simp] theorem eval_muR : RE.eval s w muR = mu := by simp [muR, mu]
@[simp] theorem eval_X0R : RE.eval s w X0R = X0c := by simp [X0R, X0c]

theorem evalP_SaR (e : RE) : evalP s w (SaR e) = Sa (RE.eval s w e) := by simp [SaR, Sa, SptR, Spt, evalP]
@[simp] theorem eval_dXeR : RE.eval s w dXeR = dXe := by simp [dXeR, dXe]
theorem eval_dYeR (e : RE) : RE.eval s w (dYeR e) = dYe (RE.eval s w e) := by simp [dYeR, dYe]
theorem eval_wvPR (e : RE) (p : ℕ) : RE.eval s w (wvPR e p) = wvP (RE.eval s w e) p := by simp [wvPR, wvP]
theorem eval_vvPR (e : RE) (p : ℕ) : RE.eval s w (vvPR e p) = vvP (RE.eval s w e) p := by simp [vvPR, vvP]

theorem evalP_WPR (e : RE) (i : Fin 7) : evalP s w (WPR e i) = WP (RE.eval s w e) i := by
  simp [WPR, WP, evalP_wContR, eval_wvPR]
theorem evalP_WLR (e : RE) (i : Fin 7) : evalP s w (WLR e i) = WL (RE.eval s w e) i := by
  simp [WLR, WL, evalP_wContR, eval_wvPR, eval_sWR]
theorem evalP_WRR (e : RE) (i : Fin 7) : evalP s w (WRR e i) = WR (RE.eval s w e) i := by
  simp [WRR, WR, evalP_wContR, eval_wvPR, eval_sWR]
theorem evalP_LWLR (e : RE) (i : Fin 7) : evalP s w (LWLR e i) = LWL (RE.eval s w e) i := by
  have h := evalP_wContR s w 2 (vvPR e 1) ((vvPR e 0 - vvPR e 1) * sWR 1) i
  simp only [evalP, Prod.ext_iff] at h
  simp [LWLR, LWL, swapR, swap, evalP, h.1, h.2, eval_vvPR, eval_sWR]
theorem evalP_LWRR (e : RE) (i : Fin 7) : evalP s w (LWRR e i) = LWR (RE.eval s w e) i := by
  have h := evalP_wContR s w (1 / 2) (vvPR e 1 + (vvPR e 0 - vvPR e 1) * sWR 1) ((vvPR e 0 - vvPR e 1) * (1 - sWR 1)) i
  simp only [evalP, Prod.ext_iff] at h
  simp [LWRR, LWR, swapR, swap, evalP, h.1, h.2, eval_vvPR, eval_sWR]
theorem evalP_YPR (e : RE) (i : Fin 8) : evalP s w (YPR e i) = YP (RE.eval s w e) i := by
  simp [YPR, YP, evalP_contYR, evalP_SaR, eval_dYeR]
theorem evalP_YLR (e : RE) (i : Fin 8) : evalP s w (YLR e i) = YL (RE.eval s w e) i := by
  simp [YLR, YL, evalP_contLR, evalP_SaR, eval_dYeR]
theorem evalP_YRR (e : RE) (i : Fin 8) : evalP s w (YRR e i) = YR (RE.eval s w e) i := by
  simp [YRR, YR, evalP_contRR, evalP_SaR, eval_dYeR]
theorem evalP_zYeR (e : RE) : evalP s w (zYeR e) = zYe (RE.eval s w e) := by
  simp [zYeR, zYe, evalP_hexYR, evalP_SaR, eval_dYeR]
theorem evalP_PLR (e : RE) (i j : Fin 7) : evalP s w (PLR e i j) = PL (RE.eval s w e) i j := by
  simp [PLR, PL, evalP_pContR, evalP_SaR, eval_dYeR]
theorem evalP_PRR (e : RE) (i j : Fin 7) : evalP s w (PRR e i j) = PR (RE.eval s w e) i j := by
  simp [PRR, PR, evalP_pContR, evalP_SmR, evalP_SaR, eval_dYeR]
theorem evalP_zPeR (e : RE) : evalP s w (zPeR e) = zPe (RE.eval s w e) := by
  simp [zPeR, zPe, evalP_pContactR, evalP_SaR, eval_dYeR]
theorem eval_sideR (z p : RP) : RE.eval s w (sideR z p) = side (evalP s w z) (evalP s w p) := by
  simp [sideR, side, evalP]

end Eval

end SandpileL8.XFam
