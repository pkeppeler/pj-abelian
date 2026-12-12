import numpy as np
def M(a,b,c): return 0.5*np.array([[c+a,b],[b,c-a]])
def ford(c,k,side=1): r=1/k**2; return M(side*r,2*c,2+r)
def generic(z,r): return M(z[0],z[1],2+r)
def shape_roots(A):
    A1,A2,A3=A
    # x_k = contact of pieces i,j: B_k = A_i - A_j with (i,j,k) cyclic: B3=A1-A2, B1=A2-A3, B2=A3-A1
    B1=A2-A3; B2=A3-A1
    T=-np.linalg.solve(B2,B1)        # x2 = T e  (x3=0, x1=e)
    Q=B1+T.T@B2@T
    Q=(Q+Q.T)/2
    w=np.linalg.eigvalsh(Q)
    return w
for c in [(0,1/2,1,1,2,1),(0,1/3,1/2,1,3,2),(0,1/6,1/5,1,6,5)]:
    a,m,b,ka,km,kb=c
    print('Ford P-side', c, 'eig Q', shape_roots([ford(a,ka),ford(m,km),ford(b,kb)]))
# a generic mutually tangent triple not tangent to a common line: unit circles at triangle
import math
z=[(0,0),(2,0),(1,math.sqrt(3))]
print('3 equal circles', shape_roots([generic(p,1) for p in z]))
