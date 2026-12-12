import sympy as sp, pickle
exec(open("mirror.py").read().split("dX,dY=1-q,q")[0])
def orient(p,a,x): return (a[0]-p[0])*(x[1]-p[1])-(a[1]-p[1])*(x[0]-p[0])
dX,dY=1-q,q; o=sp.zeros(2,1)
HP=container(r,dX,dY,o); HL=hexY(1+r,sXr*dX,sYr*dY,o)
e=sp.factor(sp.together(orient(HP[6],HP[0],HL[4])))
n,d=sp.fraction(e)
print("den",d); P=sp.Poly(sp.expand(n),t,r,q); print("num deg t,r,q",P.degree(t),P.degree(r),P.degree(q),len(P.terms()))
pickle.dump((n,d),open("faith_rq.pkl","wb"))
