# Copy of lines/L31/recursion.py (orchestrator branch, merged at fa774a2) with a per-candidate hook (CAND_HOOK), for L29 hook_envelope.py.
"""L31: the proposed level recursion (RECURSION.md 2.7), from level 0 to the c-cell, with W as the only input.

Level 0/1 joint step (c is unknown, so P0 is a candidate too):
  P0 = tangent cell (-(W+1), b0)           b0 in a window around -(h L + 1)            (c = -b0 - 1)
  P1 = tangent cell (a1, b1), a1 = -(W+1) - (b0 + b1 - 1)/2     (zero-saddle chain P0-P1; b1 in a window)
  Y1 = tangent cell (ya, yb) in a window; r = critical point of (P1 - Y1) for the Y1 with the smallest |saddle|
       (the true rung joins non-tangent cells across defect lines; the triangle tolerates +-5 cells, sec. 2.7)
  z = P0-P1 cross point, r = P1-Y1 rung point, w = (0, -b1 + 1/2) P1's wall touch.
  Keep (b0, P1, Y1) iff
   (i)  on the triangle z-r-w shrunk by 3 cells, P1's tangency constant T(-b1) equals its least admissible constant
        max(rho1 - a1 x - b1 y) there, and the touch set contains a full 3x3 block (area touch); and
   (ii) the same for P0 on its own domain: rows z_y + 3 .. -b0 - 3, columns 3 .. W//2 - 3.
  Output: the surviving tuples and the c values they imply.
The only access to the solution is through ustar_hook(W): it returns v_inf (as an integer array with the boundary
row/column) computed by lines/L16/hs.c. L29's blind mode should replace it with the envelope minimum of the generated
pieces.
usage: python3 lines/L31/recursion.py W [workdir]"""
import sys, os, subprocess, tempfile, numpy as np
from fractions import Fraction as Fr
from scipy.ndimage import binary_erosion
here=os.path.dirname(os.path.abspath(__file__))
T=lambda n:n*(n+1)//2
CAND_HOOK=None
h=0.681397069933
# ---------------- HOOK: the only place the true solution enters ----------------
def ustar_hook(W, wd):
    """Return V[y, x] = v_inf(x, y) for y = 0..c+2, x = 0..W+1 (row 0 = g, columns 0 and W+1 = 0), from hs.c."""
    hs=os.path.join(wd,'hs')
    if not os.path.exists(hs): subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
    f=os.path.join(wd,f'v{W}.bin')
    if not os.path.exists(f):
        subprocess.run([hs,'scan','1',str(W),'0.75',os.path.join(wd,'scan.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
    V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
    return V
# ---------------------------------------------------------------------------------
def quad(fam,k,cell):
    a,b,e=cell
    return (Fr(-1,2),Fr(-k),Fr(1),Fr(1,2)+a,Fr(b),Fr(e)) if fam=='Y' else (Fr(0),Fr(-k),Fr(1,2),Fr(a),Fr(-1,2)+b,Fr(e))
def sad(q1,q2):
    A,B,C,D,E,G=[p-q for p,q in zip(q1,q2)]; det=4*A*C-B*B
    if det==0: return None
    x=(-2*C*D+B*E)/det; y=(-2*A*E+B*D)/det
    return A*x*x+B*x*y+C*y*y+D*x+E*y+G,(x,y)
def main(W, wd):
    L=W+1; V=ustar_hook(W,wd); H,Wp=V.shape
    Y,X=np.mgrid[0:H,0:Wp]
    rho0=V-(W+1)*X-(Y*(Y-1))//2            # P_0
    rho1=V-(W+1)*X-(Y*(Y-1))//2+X*Y        # P_1
    def touch_ok(rho,a,b,e,mask):
        ys,xs=np.nonzero(mask)
        if len(ys)<20: return False
        d=rho[ys,xs]-a*xs-b*ys; m=d.max()
        if m!=e: return False
        G=np.zeros(mask.shape,bool); G[ys[d==m],xs[d==m]]=True
        return binary_erosion(G,structure=np.ones((3,3))).any()
    def tri(z,r,w,sh=3.0):
        P=[np.array(p,float) for p in (z,r,w)]; cen=sum(P)/3
        P=[p+(cen-p)*sh/max(np.linalg.norm(cen-p),1e-9) for p in P]
        s=[(q[0]-p[0])*(Y-p[1])-(q[1]-p[1])*(X-p[0]) for p,q in zip(P,P[1:]+P[:1])]
        m=((s[0]>=0)&(s[1]>=0)&(s[2]>=0))|((s[0]<=0)&(s[1]<=0)&(s[2]<=0))
        m[0,:]=False; m[:,0]=False; m[:,W//2+1:]=False; return m
    b0c=-(h*L+1); b1c=-0.3233*L; yac=-0.2939*L; ybc=-0.4741*L
    survivors=[]; tested=0; from collections import Counter; stats=Counter(); p0only=[]; p1only=[]
    for b0 in range(int(round(b0c))-3,int(round(b0c))+4):
        a0=-(W+1); P0=(a0,b0,T(-b0))
        for b1 in range(int(round(b1c))-6,int(round(b1c))+7):
            if (b0+b1-1)%2: continue
            a1=a0-(b0+b1-1)//2; P1=(a1,b1,T(-b1))
            s=sad(quad('P',0,P0),quad('P',1,P1)); z=(float(s[1][0]),float(s[1][1]))
            w=(0.0,float(-b1)+0.5)
            best=None
            for ya in range(int(round(yac))-5,int(round(yac))+6):
                for yb in range(int(round(ybc))-5,int(round(ybc))+6):
                    Y1=(ya,yb,T(-ya-1)); s2=sad(quad('P',1,P1),quad('Y',1,Y1))
                    if not s2: continue
                    if best is None or abs(s2[0])<abs(best[0]): best=(s2[0],(ya,yb),(float(s2[1][0]),float(s2[1][1])))
            if best is None: continue
            tested+=1; ya,yb=best[1]; r=best[2]
            if CAND_HOOK is not None:
                Vc=CAND_HOOK(W,P0,P1,(ya,yb,T(-ya-1)),H,Wp)
                rho0=Vc-(W+1)*X-(Y*(Y-1))//2; rho1=Vc-(W+1)*X-(Y*(Y-1))//2+X*Y
            if True:
                if True:
                    if not (0<r[0]<W//2 and 0<r[1]<H): continue
                    okP1=touch_ok(rho1,a1,b1,T(-b1),tri(z,r,w))
                    m0=np.zeros((H,Wp),bool); y0=int(z[1])+3; y1=-b0-3
                    if y1>y0 and y1<H: m0[y0:y1+1,3:W//2-2]=True
                    okP0=touch_ok(rho0,a0,b0,T(-b0),m0)
                    stats[(okP0,okP1)]+=1
                    if okP0: p0only.append(-b0-1)
                    if okP1: p1only.append(-b0-1)
                    if not (okP0 and okP1): continue
                    survivors.append(dict(c=-b0-1,P0=(a0,b0),P1=(a1,b1),Y1_nearest=(ya,yb),rung_saddle=str(best[0]),z=z,r=r))
    cs=sorted(set(s_['c'] for s_ in survivors))
    print(f'W={W}: (b0, b1) pairs tested: {tested}; survivors: {len(survivors)}; implied c: {cs}; true c (from the hook): {H-3}')
    print('   test outcomes (P0 test, P1 test): counts', dict(stats))
    print('   c values passing the P0 test alone:', sorted(set(sv for sv in p0only)), ' passing the P1 test alone:', sorted(set(sv for sv in p1only)))
    for s_ in survivors[:12]: print('  ',s_)
    return survivors
if __name__=='__main__':
    W=int(sys.argv[1]); wd=sys.argv[2] if len(sys.argv)>2 else tempfile.mkdtemp(); os.makedirs(wd,exist_ok=True)
    main(W,wd)
