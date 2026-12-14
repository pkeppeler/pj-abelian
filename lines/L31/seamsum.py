"""L31: consistency check of conjecture S-sum (RECURSION.md, stated at 7f987c6 before this check).
Along the diagonal z_i = (column i, row i) from the corner, Delta^2 v(i) = v(i-1,i-1) - 2 v(i,i) + v(i+1,i+1), for
i = 1..N-1, N = min(xc - 1, c). Reports run-lengths, the positions whose value is not of the form 1 - 2k (odd,
<= 1), whether the 1 - 2k blocks are ordered (k non-increasing outward), and a numerical check of the telescoping
identity v(0,0) = sum i Delta^2 - (N - 1) v(N,N) + N v(N-1,N-1).
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/seamsum.py"""
import os,re,numpy as np,statistics
HD=os.environ.get('HTHIN_DIR','')
Ws=sorted(int(m.group(1)) for f in os.listdir(HD) if (m:=re.fullmatch(r'v(\d+)\.bin',f)))
def rle(a):
    out=[]
    for t in a:
        if out and out[-1][0]==t: out[-1][1]+=1
        else: out.append([t,1])
    return out
S=[]
for W in Ws:
    v=np.fromfile(os.path.join(HD,f'v{W}.bin'),dtype=np.int32).reshape(-1,W).astype(np.int64); c=v.shape[0]
    V=np.zeros((c+2,W+2),np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
    xc=W//2+1; N=min(xc-1,c); f=[int(V[i,i]) for i in range(N+1)]
    d2=[f[i-1]-2*f[i]+f[i+1] for i in range(1,N)]
    ident=f[0]==sum(i*t for i,t in zip(range(1,N),d2))-(N-1)*f[N]+N*f[N-1]
    off=sum(1 for t in d2 if not (t<=1 and t%2==1))
    R=rle(d2); blocks=[r for r in R if r[1]>=5 and r[0]<=1 and r[0]%2==1]
    vals=[b[0] for b in blocks]; ordered=all(a<=b for a,b in zip(vals,vals[1:]))
    S.append((W,off,len(R),N))
    print(f'W={W} N={N}: identity {ident}; off-pattern positions {off} ({off/(N-1):.1%}); runs {len(R)}; '
          f'long 1-2k blocks (len >= 5) values in order {vals[:12]}{" ..." if len(vals)>12 else ""} ordered {ordered}; first runs {[tuple(r) for r in R[:10]]}')
print(f'summary over {len(S)} widths: off-pattern share median {statistics.median(o/(N-1) for W,o,r,N in S):.1%}, '
      f'min {min(o/(N-1) for W,o,r,N in S):.1%}, max {max(o/(N-1) for W,o,r,N in S):.1%}; runs median {statistics.median(r for W,o,r,N in S)}')
