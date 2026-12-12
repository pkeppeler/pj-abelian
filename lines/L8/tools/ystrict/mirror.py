import sympy as sp, time
r,q,t,s,w=sp.symbols('r q t s w')
K=t**2+t+1
sXr=t**2*(r+t+1)/((r+t)*K); sYr=(r*t+t+1)/((r*t+1)*K)
def Spt(X,Y): return sp.Matrix([(X+Y)/2,(X-Y)/2])
def zY(rr,dX,dY):
    thX=t/(t+rr); thY=1/(1+rr*t); m=Spt(thX*dX,thY*dY); Sb=Spt(dX,dY)
    return sp.Matrix([m[0]+rr*m[1]+(Sb[1]-m[1])/rr,m[1]])
def hexY(rr,dX,dY,o):
    Z=o+zY(rr,dX,dY)
    D2=(6*t**2+10*t+4)*rr**2+(17*t**2+17*t+10)*rr+(6*t**2+10*t+4)
    sc=t*(t+1)/D2*(dX*(rr*t+1)-dY*(rr+t))
    H=[(0,0),(-1,-rr),(-2,-(2*rr+1)),(rr-1,-2*(rr+1)),(2*rr,-(rr+2)),(rr,-1)]
    return [Z+sc*sp.Matrix([h[1],h[0]]) for h in H]
def container(rr,dX,dY,o):
    Sa=o; Sb=o+Spt(dX,dY)
    Z,ca,zam,cm,zmb,cb=hexY(rr,dX,dY,o)
    A=ca+(Sa[1]-ca[1])*sp.Matrix([rr+1,1]); B=cb+(Sb[1]-cb[1])/(-rr)*sp.Matrix([rr+1,-rr])
    ax=(Sb[1]+Sb[0]-Sa[1]+Sa[0])/2; Ap=sp.Matrix([ax,Sa[1]+ax-Sa[0]])
    return [Sa,A,ca,Z,cb,B,Sb,Ap]
dX,dY=1-q,q; o=sp.zeros(2,1); Sm=Spt(sXr*dX,sYr*dY)
HP=container(r,dX,dY,o)
_HR=hexY(r/(1+r),(1-sXr)*dX,(1-sYr)*dY,Sm)
gRmb=_HR[4]
def orient(p,a,x): return (a[0]-p[0])*(x[1]-p[1])-(a[1]-p[1])*(x[0]-p[0])
# band 0 upper curve R4: Sb_xi - B_xi of right child = 0, linear in q
HR=container(r/(1+r),(1-sXr)*dX,(1-sYr)*dY,Sm)
cR4=sp.factor(sp.together((HR[6][0]-HR[5][0]).subs(r,s/(1-s))))
n,d=sp.fraction(cR4); P=sp.Poly(sp.expand(n),q); print('R4 q-degree',P.degree())
c1,c0=P.all_coeffs(); g1=sp.cancel(-c0/c1)
print('g1 ops', sp.count_ops(g1))
for name,expr in (("fanP_Sb_0", orient(HP[6],HP[7],HP[0])), ("S3_cb_B_gRmb", orient(HP[4],HP[5],gRmb))):
    T0=time.time()
    e=sp.together(expr.subs(r,s/(1-s)).subs(q,w*g1))
    nm,dn=sp.fraction(sp.factor(e))
    Pn=sp.Poly(sp.expand(nm),t,s,w)
    print(name,'num degrees t,s,w:',Pn.degree(t),Pn.degree(s),Pn.degree(w),'terms',len(Pn.terms()),'den',sp.factor(dn) if len(str(dn))<200 else str(dn)[:200], f'{time.time()-T0:.1f}s')
