import sympy as sp, pickle, re
exec(open("mirror.py").read().split("dX,dY=1-q,q")[0])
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
dX,dY=1-q,q; rr=1+r
Z=zY(rr,sXr*dX,sYr*dY)
D2=(6*t**2+10*t+4)*rr**2+(17*t**2+17*t+10)*rr+(6*t**2+10*t+4)
sc=t*(t+1)/D2*(sXr*dX*(rr*t+1)-sYr*dY*(rr+t))
V=[(q,'q'),(r,'r'),(t,'t')]
zx,zd=sp.fraction(sp.factor(sp.together(Z[0]))); zy,zd2=sp.fraction(sp.factor(sp.together(Z[1]))); assert sp.expand(zd-zd2)==0
scn,scd=sp.fraction(sp.factor(sp.together(sc)))
quad=6*r**2*t**2 + 10*r**2*t + 4*r**2 + 29*r*t**2 + 37*r*t + 18*r + 29*t**2 + 37*t + 18
Q=horner(quad,[(r,'r'),(t,'t')])
base="(r + t) * (r * t + 1) * (t ^ 2 + t + 1)"
assert sp.expand(zd-2*(r+t)*(r*t+1)*(t**2+t+1))==0
assert sp.expand(scd-(r+t)*(r*t+1)*(t**2+t+1)*quad)==0
out=f'''
theorem zY_child {{t r q : ℝ}} (ht : 0 < t) (hr : 0 < r) :
    YSide.zY t (1 + r) (sX r t * (1 - q)) (sY r t * q) (0, 0)
      = ({horner(zx,V)} / (2 * {base}), {horner(zy,V)} / (2 * {base})) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h4 : t + (1 + r) ≠ 0 := by positivity
  have h5 : 1 + (1 + r) * t ≠ 0 := by positivity
  have h6 : 1 + r ≠ 0 := by positivity
  simp only [YSide.zY, sX, sY, Kt]
  ext <;> dsimp only <;> field_simp <;> ring

theorem scY_child {{t r q : ℝ}} (ht : 0 < t) (hr : 0 < r) :
    YSide.scY t (1 + r) (sX r t * (1 - q)) (sY r t * q) = {horner(scn,V)} / ({base} * {Q}) := by
  have h1 : r + t ≠ 0 := by positivity
  have h2 : r * t + 1 ≠ 0 := by positivity
  have h3 : t ^ 2 + t + 1 ≠ 0 := by positivity
  have h7 : D2 t (1 + r) ≠ 0 := by unfold D2; positivity
  have h8 : {Q} ≠ 0 := by positivity
  have hD : D2 t (1 + r) = {Q} := by unfold D2; ring
  simp only [YSide.scY, cT, lamY, sX, sY, Kt, hD]
  field_simp
  ring
'''
open("ys_coord.lean","w").write(out)
