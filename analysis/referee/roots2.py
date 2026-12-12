import numpy as np, cmath, math
def M(a,b,c): return 0.5*np.array([[c+a,b],[b,c-a]])
def rho(A): return complex(A[0,0]-A[1,1], 2*A[0,1]), A[0,0]+A[1,1]
def ford(c,k,side=1): r=1/k**2; return M(side*r,2*c,2+r)
def perp(q): return np.array([-q[1],q[0]])
def analyse(A):
    A1,A2,A3=A
    B1=A2-A3; B2=A3-A1
    T=-np.linalg.solve(B2,B1)
    Q=B1+T.T@B2@T; Q=(Q+Q.T)/2
    w,V=np.linalg.eigh(Q)
    # null directions of Q: e = cos t v0 + sin t v1 with w0 cos^2 + w1 sin^2 = 0
    t=math.atan(math.sqrt(-w[0]/w[1]))
    for s in (1,-1):
        e=math.cos(t)*V[:,0]+s*math.sin(t)*V[:,1]
        x1=e; x2=T@e; x3=np.zeros(2)
        X=[x1,x2,x3]
        # q_i = p_k - p_j  (edge opposite vertex i = contact of pieces j,k is x_i)  -> piece i's edge: between x_j and x_k
        # here x_k is contact of pieces (i,j); piece 1's edge joins x3 (1,2) and x2 (3,1)
        edges={0:x2-x3,1:x1-x3,2:x1-x2}   # piece1: x2-x3, piece2: x1-x3 (x3=(1,2), x1=(2,3)), piece3: x1-x2
        # Lemma 7.5: A_i - alpha_i q_i^perp q_i^perp^T constant
        # solve for alphas: A1 - a1 P1 = A2 - a2 P2 => linear in a1,a2 (3 eqs)
        P=[np.outer(perp(edges[i]),perp(edges[i])) for i in range(3)]
        Mx=np.array([[P[0][0,0],-P[1][0,0]],[P[0][1,1],-P[1][1,1]],[P[0][0,1],-P[1][0,1]]])
        rhs=np.array([(A1-A2)[0,0],(A1-A2)[1,1],(A1-A2)[0,1]])
        al,res,_,_=np.linalg.lstsq(Mx,rhs,rcond=None)
        Bm=A1-al[0]*P[0]
        z,t2=rho(Bm)
        angs=[math.degrees(math.acos(np.dot(X[(i+1)%3]-X[i],X[(i+2)%3]-X[i])/np.linalg.norm(X[(i+1)%3]-X[i])/np.linalg.norm(X[(i+2)%3]-X[i]))) for i in range(3)]
        print('  shape: angles', [round(a,3) for a in angs], 'alphas', np.round(al,4), 'resid', np.round(res,12),
              'B^- circle centre', np.round(z,4), 'signed r', round(t2-2,4))
for c in [(0,1/2,1,1,2,1),(0,1/3,1/2,1,3,2)]:
    a,m,b,ka,km,kb=c
    A=[ford(a,ka),ford(m,km),ford(b,kb)]
    print('Ford triple',c,[ (np.round(rho(x)[0],4), round(rho(x)[1]-2,4)) for x in A])
    analyse(A)
