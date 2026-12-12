import sympy as sp, pickle
t,r,q,s,w=sp.symbols('t r q s w')
n,d=pickle.load(open("faith_rq.pkl","rb"))
D=pickle.load(open("ys_leaves.pkl","rb"))
Pred=sp.expand(sp.sympify(D["OUT"][("S3","gLmb","P")][1][0]["p"].replace('^','**')))
c0=sp.sympify(open("c0.txt").read()); c1=sp.sympify(open("c1.txt").read())
cub=2*t**3-t**2-3*t-2
def lq(c):
    c=sp.Rational(c); return f"({c.p}:ℝ)" if c.q==1 else f"({c.p}/{c.q}:ℝ)"
def horner(expr, vars_):
    expr=sp.expand(expr)
    if not vars_: return lq(expr)
    v,name=vars_[0]
    P=sp.Poly(expr,v); deg=P.degree()
    if deg<=0: return horner(expr, vars_[1:])
    cs=[horner(P.coeff_monomial(v**k), vars_[1:]) for k in range(deg+1)]
    e=cs[-1]
    for c in reversed(cs[:-1]): e=f"({c} + {name} * {e})"
    return e
nr=sp.rem(sp.expand(n),cub,t); kn=sp.quo(sp.expand(n),cub,t)
c0r=sp.rem(sp.expand(c0),cub,t); k0=sp.quo(sp.expand(c0),cub,t)
c1r=sp.rem(sp.expand(c1),cub,t); k1c=sp.quo(sp.expand(c1),cub,t)
Pn=sp.Poly(sp.expand(nr),r,q)
Mterms=[]; Msym=0
C0,C1=sp.symbols('C0 C1')
for (i,j),c in Pn.terms():
    Mterms.append(f"{horner(c,[(t,'t')])} * s ^ {i} * (1 - s) ^ {4-i} * (-(w * bc0r t s)) ^ {j} * bc1r t s ^ {2-j}")
    Msym+= c * s**i*(1-s)**(4-i) * (-w*c0r)**j * c1r**(2-j)
Msym=sp.expand(Msym)
h,rem=sp.div(sp.Poly(Msym,t),sp.Poly(cub,t)); assert sp.expand(rem.as_expr()-Pred/2)==0
h=h.as_expr()
k1,rem1=sp.div(sp.Poly(sp.expand(c1),t),sp.Poly(cub,t)); c1r=rem1.as_expr()
f=sp.factor(c1r); print(f)
fin=sp.expand(-8*c1r/s)
leaves=open("ys_leaves.lean").read().split("\n\n")
leaf=[L for L in leaves if "theorem ys0_S3_gLmb_P_0 " in L][0]
poly=leaf.split(":\n    0 < ",1)[1].split(" := by",1)[0]
dq=sp.factor_list(d)[1][-1][0]
out=open('ys_coord.lean').read()+f'''
/-! ## Faithfulness, one leaf end to end: `gLmb` vs `U_P`, test `orient(S(b), S(a), gLmb) > 0`, band 0

Chain: (1) `orient = Nrq / Drq` at general `t`, `r > 0` (`field_simp; ring`); (2) at `r = s/(1-s)`,
`q = w g1(s)` with `g1 = -c0/c1` (the band-0 top curve `R4 = Qm3` of `ystrict_proof.py`), `Nrq · (1-s)^4 c1^2 = M`
(`field_simp; ring`); (3) `M = p/2 + h · (2tau^3 - tau^2 - 3tau - 2)` (`linear_combination`), with `p` the leaf polynomial
of `ys0_S3_gLmb_P_0`; (4) `c1 > 0` on `(0,1)` at tau. -/

/-- Band-0 top curve `q = g1(s) = -c0/c1` (`BOUND[1]` = curve `R4` of `ystrict_proof.py`), coefficient `c0`. -/
noncomputable def bc0 (t s : ℝ) : ℝ := {horner(c0,[(s,'s'),(t,'t')])}
/-- Coefficient `c1` of the band-0 top curve. -/
noncomputable def bc1 (t s : ℝ) : ℝ := {horner(c1,[(s,'s'),(t,'t')])}
/-- `g1(s)` at tau. -/
noncomputable def g1 (s : ℝ) : ℝ := -bc0 tau s / bc1 tau s

theorem bc1_pos {{s : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) : 0 < bc1 tau s := by
  have e : bc1 tau s = s * (-({horner(fin,[(s,'s'),(t,'tau')])})) / 8 := by
    unfold bc1
    linear_combination ({horner(k1.as_expr(),[(s,'s'),(t,'tau')])}) * tau_root'
  rw [e]
  have ht := tau_mem
  have hs2 : 0 < s ^ 2 := by positivity
  have hs3 : s ^ 3 < s ^ 2 := by nlinarith
  have hs2' : s ^ 2 < s := by nlinarith
  apply div_pos _ (by norm_num)
  apply mul_pos hs0
  nlinarith [mul_pos hs0 (show (0:ℝ) < tau by linarith), mul_pos hs2 (show (0:ℝ) < tau by linarith),
    mul_pos (pow_pos hs0 3) (show (0:ℝ) < tau by linarith), mul_pos hs0 (pow_pos (show (0:ℝ) < tau by linarith) 2),
    mul_pos hs2 (pow_pos (show (0:ℝ) < tau by linarith) 2), mul_pos (pow_pos hs0 3) (pow_pos (show (0:ℝ) < tau by linarith) 2)]

/-- Numerator of `orient(S(b), S(a), gLmb)` over `Q[t, r, q]`. -/
noncomputable def Nrq (t r q : ℝ) : ℝ := {horner(n,[(r,'r'),(q,'q'),(t,'t')])}

/-- `Nrq`, `c0`, `c1` reduced mod the cubic (`t`-degree ≤ 2). -/
noncomputable def Nrqr (t r q : ℝ) : ℝ := {horner(nr,[(r,'r'),(q,'q'),(t,'t')])}
noncomputable def bc0r (t s : ℝ) : ℝ := {horner(c0r,[(s,'s'),(t,'t')])}
noncomputable def bc1r (t s : ℝ) : ℝ := {horner(c1r,[(s,'s'),(t,'t')])}

theorem Nrq_red (r q : ℝ) : Nrq tau r q = Nrqr tau r q := by
  unfold Nrq Nrqr; linear_combination ({horner(kn,[(r,'r'),(q,'q'),(t,'tau')])}) * tau_root'
theorem bc0_red (s : ℝ) : bc0 tau s = bc0r tau s := by
  unfold bc0 bc0r; linear_combination ({horner(k0,[(s,'s'),(t,'tau')])}) * tau_root'
theorem bc1_red (s : ℝ) : bc1 tau s = bc1r tau s := by
  unfold bc1 bc1r; linear_combination ({horner(k1c,[(s,'s'),(t,'tau')])}) * tau_root'

set_option maxHeartbeats 4000000 in
theorem gLmb0_rq {{t r q : ℝ}} (ht : 0 < t) (hr : 0 < r) :
    orient (YSide.contY t r (1 - q) q (0, 0) 6) (YSide.contY t r (1 - q) q (0, 0) 0) (YSide.gLmb t r (1 - q) q (0, 0))
      = Nrq t r q / (4 * (r + t) * (r * t + 1) * (t ^ 2 + t + 1) * ({horner(dq,[(r,'r'),(t,'t')])})) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h8 : ({horner(dq,[(r,'r'),(t,'t')])}) ≠ 0 := by positivity
  simp only [orient, YSide.contY, YSide.gLmb, YSide.hexL, YSide.hexY, zY_child ht hr, scY_child ht hr,
    Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Fin.isValue]
  unfold Nrq
  field_simp
  ring

/-- `M(t, s, w) = Nrqr(t, s/(1-s), w g1) (1-s)^4 c1^2`, written with the reduced `c0, c1` as atoms. -/
noncomputable def Mx (t s w : ℝ) : ℝ := {" + ".join(Mterms)}

set_option maxHeartbeats 4000000 in
theorem Nrq_band0 {{s w : ℝ}} (hs1 : s < 1) (hc1 : bc1 tau s ≠ 0) :
    Nrq tau (s / (1 - s)) (w * g1 s) * ((1 - s) ^ 4 * bc1 tau s ^ 2) = Mx tau s w := by
  have h : (1 - s) ≠ 0 := by linarith
  rw [bc1_red] at hc1 ⊢
  rw [Nrq_red]
  unfold Nrqr Mx g1
  rw [bc0_red, bc1_red]
  field_simp
  ring

set_option maxHeartbeats 4000000 in
theorem Mx_red (s w : ℝ) : Mx tau s w = ({poly}) / 2 := by
  unfold Mx bc0r bc1r
  linear_combination ({horner(h,[(s,'s'),(w,'w'),(t,'tau')])}) * tau_root'

/-- **One Y-side S3 leaf, end to end.** On band 0 (`0 < s < 1`, `0 < w ≤ 1`, `r = s/(1-s)`, `q = w g1(s)`), `gLmb` is
strictly on the inner side of the line `S(b) S(a)` of `U_P`: `orient(S(b), S(a), gLmb) > 0`. -/
theorem ys0_S3_gLmb_P_0_geom {{s w : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w) (hw1 : w ≤ 1) :
    0 < orient (YSide.contY tau (s / (1 - s)) (1 - w * g1 s) (w * g1 s) (0, 0) 6)
      (YSide.contY tau (s / (1 - s)) (1 - w * g1 s) (w * g1 s) (0, 0) 0)
      (YSide.gLmb tau (s / (1 - s)) (1 - w * g1 s) (w * g1 s) (0, 0)) := by
  have ht : 0 < tau := by have := tau_mem.1; linarith
  have hr : 0 < s / (1 - s) := div_pos hs0 (by linarith)
  rw [gLmb0_rq ht hr]
  apply div_pos _ (by positivity)
  have hc1 := bc1_pos hs0 hs1
  have hX : 0 < (1 - s) ^ 4 * bc1 tau s ^ 2 := mul_pos (pow_pos (by linarith) 4) (pow_pos hc1 2)
  have key := (Nrq_band0 (w := w) hs1 hc1.ne').trans (Mx_red s w)
  have leaf := ys0_S3_gLmb_P_0 hs0 hs1 hw0 hw1
  by_contra hn
  push_neg at hn
  have := mul_nonpos_of_nonpos_of_nonneg hn hX.le
  linarith
'''
open("ys_faith.lean","w").write(out)
print(len(out))
