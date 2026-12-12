import numpy as np, sys
def solve(W, D=None, tol=1e-11, maxit=200000):
    n=W+1; D=D or int(1.5*n)-1
    x=np.arange(1,W+1); B=(x*(x-n)).astype(float)
    Bf=np.tile(B,(D,1))
    U=Bf.copy()
    ks=np.arange(-2,6)
    for it in range(maxit):
        P=np.zeros((D+2,W+2)); P[1:-1,1:-1]=U   # sink 0 all around (bottom row D+1 also 0: deep enough? use B there)
        P[-1,1:-1]=0.0
        Ax=(P[1:-1,2:]+P[1:-1,:-2])/2; Ay=(P[2:,1:-1]+P[:-2,1:-1])/2
        cand=np.min([np.maximum(Ax-(3-k)/2, Ay-k/2) for k in ks],axis=0)
        Un=np.maximum(Bf,cand)
        d=np.abs(Un-U).max(); U=Un
        if d<tol: break
    return U,B,it,d
if __name__=="__main__":
    W=int(sys.argv[1]); U,B,it,d=solve(W)
    np.save(f"UL_{W}.npy",U); print(W,it,d)
