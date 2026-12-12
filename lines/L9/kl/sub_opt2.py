import numpy as np, sys
from scipy.optimize import differential_evolution
N=161
xi=np.linspace(0,1,2*N-1); et=np.linspace(0,0.75,N)
X,E=np.meshgrid(xi,et); T=X*(1-X); XP=np.minimum(X,1-X)
b=X*(X-1); NEG=-1e9
def build(q):
    (g0,g1,g2,g3,a0,a1,a2,p0,p1,p2,r0,r1,r2,mY,mS,dl)=q
    G=g0+g1*E+g2*E**2+g3*E**3
    S=XP**2+G*XP                       # left/right side piece (mirror via XP)
    A=a0+a1*T+a2*T**2
    Y=E**2+A*E
    Pp=p0+p1*T+p2*T**2; R=r0+r1*T+r2*T**2
    P=E**2/2+Pp*E+R
    dS=XP<=E/mS+dl
    dY=E<=mY*XP+dl
    dP=(E>=mY*XP-dl)&(XP>=E/mS-dl)
    # Hessians (finite differences on analytic forms -> use analytic)
    Gpp=2*g2+6*g3*E
    hS_ok=(Gpp*XP>=-1e-12)                       # (2, G'' xi') b>=0
    App=-2*a1+a2*(2*(1-2*X)**2*1.0-4*T)          # d2/dxi2 of a1 t + a2 t^2 : t''=-2, (t^2)''=2t'^2+2t t''
    App=a1*(-2)+a2*(2*(1-2*X)**2-4*T)
    hY_ok=(App*E>=-1e-12)
    Ppp=p1*(-2)+p2*(2*(1-2*X)**2-4*T); Rpp=r1*(-2)+r2*(2*(1-2*X)**2-4*T)
    hP_ok=(Ppp*E+Rpp>=1-1e-12)
    return [(S,dS,hS_ok),(Y,dY,hY_ok),(P,dP,hP_ok)]
def evaluate(q, m=2e-3, verbose=False):
    pcs=build(q); pen=0.0
    vals=[np.where(d,f,NEG) for f,d,h in pcs]
    s=np.maximum.reduce(vals+[b])
    for f,d,h in pcs: pen+=np.sum(d&~h)*1e-2
    pen+=np.maximum(s[0],0).sum()+np.maximum(s[:,0],0).sum()
    # domain boundaries: in-domain cells with an out-of-domain 4-neighbour (interior of the half-rectangle)
    for i,(f,d,h) in enumerate(pcs):
        nb=np.zeros_like(d)
        nb[1:]|=~d[:-1]; nb[:-1]|=~d[1:]; nb[:,1:]|=~d[:,:-1]; nb[:,:-1]|=~d[:,1:]
        bd=d&nb
        oth=np.maximum.reduce([vals[j] for j in range(len(pcs)) if j!=i]+[b])
        bad=bd&(f>oth-m)&(f>b+1e-12)
        pen+=np.sum(np.maximum(f-oth+m,0)*bad)
    # bottom edge eta=3/4: top pieces <= b
    pen+=np.maximum(np.maximum.reduce([v[-1] for v in vals])-b[-1],0).sum()
    rows=np.where(((s-b)>m).any(1))[0]; top=et[rows.max()] if len(rows) else 0
    if verbose: print('pen %.3g top %.4f'%(pen,top))
    return -top+50*pen, top, pen
if __name__=="__main__":
    bounds=[(-1,0),(-3,2),(-3,3),(-3,3),(-2,0),(-4,1),(-6,6),(-2,1),(-6,3),(-8,8),(-1,0.5),(-6,3),(-8,8),(0.1,1.5),(0.8,3),(0,0.05)]
    f=lambda q: evaluate(q)[0]
    r=differential_evolution(f,bounds,seed=int(sys.argv[1]) if len(sys.argv)>1 else 0,maxiter=600,popsize=25,tol=1e-12,polish=False,workers=1)
    print(r.x.tolist()); evaluate(r.x,verbose=True); np.save('best2.npy',r.x)
