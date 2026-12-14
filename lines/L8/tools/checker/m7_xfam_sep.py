"""L8: separating lines for the n = 0 cross-family check (XFamCert.chkFan), with L8's fans fanP 0 = (none,4),
fanP(-1) = (none,5), fanP 1 = (none,1). Reuses the object definitions of lines/L11/crosscontacts.py (exec of its
first part). Output: per fan triangle, the line (pool point a, pool point b, sign); the Lean lists sepYL, sepYR."""
import sys
import os
L11 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'L11')); sys.path.insert(0, L11)
src=open(L11+'/crosscontacts.py').read().split('# ---------------- (Y m, wall m-1)')[0]
src=src.replace('out = open(os.path.join(HERE, "crosscontacts.log"), "w")','import io; out = io.StringIO()')
src=src.split('log("=== top wall vs seam-Y, n = m, m <= -2')[0]
g={'__file__':L11+'/crosscontacts.py','__name__':'cc'}
exec(compile(src,'cc','exec'),g)
import sympy as sp
red,arbval,e=g['red'],g['arbval'],g['e']
def ev(p): return tuple(float(arbval(red(sp.together(sp.sympify(c).subs(e,1))))) for c in p)
for k in ("YP","YL","YR","WP","WL","WR"):
    print(k,[tuple(round(x,5) for x in ev(p)) for p in g[k]])
red=g['red']
def ev1(p): return (red(sp.together(sp.sympify(p[0]).subs(e, 1))), red(sp.together(sp.sympify(p[1]).subs(e, 1))))
E={k:[ev1(p) for p in g[k]] for k in ("YP","YL","YR","WP","WL","WR")}
def orient(a, b, c): return red(sp.together((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])))
def sgn(x): return 0 if x == 0 else (1 if arbval(x) > 0 else -1)
F={k:[ev(p) for p in g[k]] for k in ("YP","YL","YR","WP","WL","WR")}
def fan(V,c):
    Vs=[V[(c+j)%len(V)] for j in range(1,len(V))]
    return [[V[c],Vs[j],Vs[j+1]] for j in range(len(Vs)-1)]
def fi(V,c):
    n=len(V); Vs=[(c+j)%n for j in range(1,n)]
    return [[c,Vs[j],Vs[j+1]] for j in range(len(Vs)-1)]
named=[(k,i) for k in ["YP","WP","WL","WR","YL","YR"] for i in range(len(F[k]))]
def of(A,B,p): return (B[0]-A[0])*(p[1]-A[1])-(B[1]-A[1])*(p[0]-A[0])
def sep(n1,n2):  # n1 weak side, n2 strict
    for a in named:
        for b in named:
            if a==b: continue
            A,B=F[a[0]][a[1]],F[b[0]][b[1]]
            for sg in (1,-1):
                if all(sg*of(A,B,F[k][i])>=-1e-12 for k,i in n1) and all(sg*of(A,B,F[k][i])<-1e-9 for k,i in n2):
                    EA,EB=E[a[0]][a[1]],E[b[0]][b[1]]
                    if all(sg*sgn(orient(EA,EB,E[k][i]))>=0 for k,i in n1) and all(sg*sgn(orient(EA,EB,E[k][i]))<0 for k,i in n2):
                        return (a,b,sg)
    return None
for W in ("WL","WR"):
    for j,pc in enumerate(fi(F["YP"],4)):
        print("YP",W,j,pc,sep([("YP",i) for i in pc],[(W,i) for i in range(7)]))
for nm,c in (("YL",5),("YR",1)):
    for j,pc in enumerate(fi(F[nm],c)):
        print(nm,"WP",j,pc,sep([("WP",i) for i in range(7)],[(nm,i) for i in pc]))
