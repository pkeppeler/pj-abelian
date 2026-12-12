import sympy as sp, re
s=sp.symbols('s')
def M(x,y): return sp.Matrix([x,y])
# Lean-mirrored definitions (polynomial forms in s)
def hexW(s):
    return [M(1-s,1),M(2*(1-s)/3,(3-s)/3),M((1-s)/3,(2-s)/3),M((2-s)/3,sp.Rational(1,3)),M((3-s)/3,(1+s)/3),M((3-2*s)/3,(s+2)/3)]
def contW(s):
    h=hexW(s); return [M(0,0),M(1,0),M(1,s/3),h[5],h[0],h[1],M(0,(1-s)/3)]
sW=(2-s)/3
AL=lambda p: (sW*p).applyfunc(sp.cancel)
AR=lambda p: (M(sW,0)+(1-sW)*p).applyfunc(sp.cancel)
sL=1/(2-s); sR=s/(1+s)
childL=[AL(p.subs(s,sL)) for p in contW(s)]
childR=[AR(p.subs(s,sR)) for p in contW(s)]
Z=hexW(s); V=contW(s)
def orient(p,q,x): return sp.cancel((q[0]-p[0])*(x[1]-p[1])-(q[1]-p[1])*(x[0]-p[0]))
t=sp.symbols('t')
def bern_coeffs(p):
    p=sp.Poly(sp.expand(p),s); n=max(p.degree(),0)
    q=sp.Poly(sp.expand(sp.cancel(p.as_expr().subs(s,t/(1+t))*(1+t)**n)),t)
    cs=[q.coeff_monomial(t**k) for k in range(n+1)]
    return n,cs
# Lean names of points
LZ=lambda j:f"hexW s {j}"; LV=lambda j:f"contW s {j}"; LL=lambda j:f"childL s {j}"; LR=lambda j:f"childR s {j}"
checks=[]  # (name, lean_expr, sympy_expr, kind) kind in nonneg/pos/zero
n=7
for i in range(n):
    checks.append((f"i_turn{i}", f"orient ({LV(i)}) ({LV((i+1)%n)}) ({LV((i+2)%n)})", orient(V[i],V[(i+1)%n],V[(i+2)%n]),'nonneg'))
for gname,pts,LP in (("Z",Z,LZ),("L",childL,LL),("R",childR,LR)):
    for j,p in enumerate(pts):
        for i in range(n):
            checks.append((f"ii_{gname}{j}_e{i}", f"orient ({LV(i)}) ({LV((i+1)%n)}) ({LP(j)})", orient(V[i],V[(i+1)%n],p),'nonneg'))
# (iii) separators: Z left of line z_am c_m? determine sign
zam,cm,zmb=Z[2],Z[3],Z[4]
def sepblock(a,b,La,Lb,other,Lo,label):
    for sg in (1,-1):
        ok=True
        for x in Z+other:
            pass
    # find sign
    for sg in (1,-1):
        zs=[sg*orient(a,b,x) for x in Z]; os_=[-sg*orient(a,b,x) for x in other]
        if all(bern_ok(e) for e in zs+os_):
            for j,x in enumerate(Z): checks.append((f"iii_{label}_Z{j}", f"{'' if sg==1 else '-'}orient ({La}) ({Lb}) ({LZ(j)})", zs[j],'nonneg'))
            for j,x in enumerate(other): checks.append((f"iii_{label}_O{j}", f"{'-' if sg==1 else ''}orient ({La}) ({Lb}) ({Lo(j)})", os_[j],'nonneg'))
            return sg
    raise Exception('no sep '+label)
def bern_ok(e):
    e=sp.factor(sp.together(e))
    if e==0: return True
    nm,dn=sp.fraction(e)
    def sg(p):
        n,cs=bern_coeffs(p)
        if all(c>=0 for c in cs): return 1
        if all(c<=0 for c in cs): return -1
        return None
    a,b=sg(nm),sg(dn); return a is not None and b is not None and a*b==1
sepblock(zam,cm,LZ(2),LZ(3),childL,LL,"left")
sepblock(zmb,cm,LZ(4),LZ(3),childR,LR,"right")
# (iii') strict / exact incidences
for j,p in enumerate(childL):
    e=-orient(zam,cm,p)
    checks.append((f"iiis_L{j}", f"-orient ({LZ(2)}) ({LZ(3)}) ({LL(j)})", e, 'zero' if j in (3,4) else 'pos'))
for j,p in enumerate(childR):
    e=orient(zmb,cm,p)
    checks.append((f"iiis_R{j}", f"orient ({LZ(4)}) ({LZ(3)}) ({LR(j)})", e, 'zero' if j in (4,5) else 'pos'))
for j,p in enumerate(Z):
    checks.append((f"strip_Z{j}_lo", f"({LZ(j)}).1", p[0],'pos'))
    checks.append((f"strip_Z{j}_hi", f"1 - ({LZ(j)}).1", 1-p[0],'pos'))
for j,p in enumerate(childL): checks.append((f"iv_L{j}", f"(2 - s) / 3 - ({LL(j)}).1", sW-p[0],'nonneg'))
for j,p in enumerate(childR): checks.append((f"iv_R{j}", f"({LR(j)}).1 - (2 - s) / 3", p[0]-sW,'nonneg'))
for j,p in enumerate(Z): checks.append((f"v_Z{j}", f"({LZ(j)}).2 - 1 / 3", p[1]-sp.Rational(1,3),'nonneg'))

def lean_num(c):
    c=sp.Rational(c)
    return f"({c.p}:ℝ)" if c.q==1 else f"({c.p}:ℝ)/{c.q}"
out=[]; names={'nonneg':[], 'pos':[], 'zero':[]}
for name,lexpr,e,kind in checks:
    e=sp.factor(sp.together(e))
    nm,dn=sp.fraction(e)
    hyps="  have h1 : (2:ℝ) - s ≠ 0 := by linarith\n  have h2 : (1:ℝ) + s ≠ 0 := by linarith\n  have h3 : (1:ℝ) - s ≠ 0 := by linarith\n"
    unf="simp only [orient, hexW, contW, childL, childR, AL, AR, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons, Matrix.cons_val_three, Matrix.cons_val_four, Matrix.cons_val_succ, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.fst, Prod.snd]"
    if kind=='zero':
        assert e==0, name
        out.append(f"lemma wz_{name} {{s : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) : {lexpr} = 0 := by\n{hyps}  {unf}\n  field_simp\n  ring\n")
        names['zero'].append(name); continue
    if dn.is_number and dn<0: nm,dn=-nm,-dn
    n1,c1=bern_coeffs(nm); n2,c2=bern_coeffs(dn)
    if all(c<=0 for c in c1) and all(c<=0 for c in c2) and not(all(c>=0 for c in c1)):
        nm,dn=-nm,-dn; n1,c1=bern_coeffs(nm); n2,c2=bern_coeffs(dn)
    assert all(c>=0 for c in c1) and all(c>=0 for c in c2) and any(c>0 for c in c2), (name,e)
    if kind=='pos': assert any(c>0 for c in c1),(name,e)
    L1="["+", ".join(lean_num(c) for c in c1)+"]"; L2="["+", ".join(lean_num(c) for c in c2)+"]"
    rel = "≤" if kind=='nonneg' else "<"
    concl = (f"div_nonneg (bern_nonneg {n1} _ (by norm_num) hs0.le hs1.le) (bern_pos {n2} _ (by norm_num) (by norm_num) hs0 hs1).le"
             if kind=='nonneg' else
             f"div_pos (bern_pos {n1} _ (by norm_num) (by norm_num) hs0 hs1) (bern_pos {n2} _ (by norm_num) (by norm_num) hs0 hs1)")
    out.append(f"""lemma wz_{name} {{s : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) : 0 {rel} {lexpr} := by
{hyps}  have e : {lexpr} = bern {n1} {L1} s / bern {n2} {L2} s := by
    {unf}
    simp only [bern]
    field_simp
    ring
  rw [e]
  exact {concl}
""")
    names[kind].append(name)
open('wz_checks.lean','w').write("\n".join(out))
print(len(checks), {k:len(v) for k,v in names.items()})
